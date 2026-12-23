"""Refresh Rahul's public activity with Python 3 and the GitHub CLI."""

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlencode

import highlights
import spark

USER = "RahulAdyaa"
PROFILE = f"{USER}/{USER}".lower()
IST = timezone(timedelta(hours=5, minutes=30))
START = "<!-- activity:start -->"
END = "<!-- activity:end -->"
# These two sit inside a sentence. A comment at the start of a line would turn
# the rest of that line into raw HTML, so keep text before the first marker.
MERGED_START = "<!-- merged:start -->"
MERGED_END = "<!-- merged:end -->"
REPO = r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+"


def pages(endpoint):
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", "--paginate", "--slurp", endpoint],
        check=True,
        stdout=subprocess.PIPE,
        text=True,
        timeout=120,
    )
    return json.loads(result.stdout)


def public_prs():
    # GitHub caps each search at 1,000 results. Advance the creation cutoff for
    # older results and include the boundary second so ties are never skipped.
    base = f"author:{USER} is:pr is:public -repo:{USER}/{USER}"
    cutoff = ""
    prs = {}
    total = None
    while True:
        query = urlencode({"q": base + cutoff, "sort": "created", "order": "desc", "per_page": 100})
        results = pages("search/issues?" + query)
        if not results or any(p["incomplete_results"] for p in results):
            raise RuntimeError("Incomplete PR search. Keeping the previous profile.")
        if total is None:
            total = results[0]["total_count"]
        items = [item for page in results for item in page["items"]]
        for item in items:
            match = re.fullmatch(rf"https://github\.com/({REPO})/pull/(\d+)", item["html_url"])
            if (
                not match
                or match[1].lower() == PROFILE
                or item["user"]["login"].lower() != USER.lower()
            ):
                raise ValueError("Unexpected repository or author in public PR search")
            prs[item["html_url"]] = item
        if total and len(prs) == total:
            return prs
        if len(items) < 1000 or cutoff == " created:<=" + items[-1]["created_at"]:
            raise RuntimeError("Missing or partial PR list. Keeping the previous profile.")
        cutoff = " created:<=" + items[-1]["created_at"]


def clean(text):
    # PR and issue titles are user input. Don't render mentions, images, HTML or links.
    text = " ".join(text.split())
    text = re.sub(r"^(?:\[(?:BUG|DOC|MNT|ENH)\]|(?:fix|feat|docs|test)(?:\([^)]*\))?:|GH-\d+:)\s*", "", text)
    text = text[:107].rstrip() + "…" if len(text) > 110 else text
    return re.sub(r"([\\`*_~\[\]|])", r"\\\1", escape(text, quote=False)).replace("@", "&#64;")


def pr_state(pr):
    if pr["pull_request"]["merged_at"]:
        return "Merged"
    if pr["state"] == "closed":
        return "Closed"
    return "Draft" if pr.get("draft") else "Open"


def when(timestamp):
    return (
        datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(IST)
    )


@dataclass(frozen=True)
class Entry:
    at: str
    key: str
    action: str
    url: str
    title: str = ""

    def link(self, short=False):
        owner, name, *path = self.url.removeprefix("https://github.com/").split("/")
        label = name if short else f"{owner}/{name}"
        if path and path[0] in ("issues", "pull", "discussions"):
            label += " #" + path[1].split("#")[0]
        if path and path[0] in ("commit", "compare"):
            label += " " + path[1].split("...")[-1][:7]
        return f"[{label}]({self.url})"


def event_entry(event, prs):
    if event.get("public") is not True or event["actor"]["login"].lower() != USER.lower():
        return None
    repo = event["repo"]["name"]
    if repo.lower() == PROFILE or not re.fullmatch(REPO, repo):
        return None
    at, key = event["created_at"], str(int(event["id"]))
    url = "https://github.com/" + repo
    kind = event["type"]
    data = event.get("payload") or {}
    action = data.get("action")
    if kind in {
        "IssuesEvent",
        "IssueCommentEvent",
        "PullRequestEvent",
        "PullRequestReviewEvent",
        "PullRequestReviewCommentEvent",
        "DiscussionEvent",
        "DiscussionCommentEvent",
    }:
        obj = data.get("issue") or data.get("pull_request") or data.get("discussion") or {}
        number = data.get("number") or obj.get("number")
        route = "pull" if kind.startswith("PullRequest") or "pull_request" in obj else "issues"
        if kind.startswith("Discussion"):
            route = "discussions"
        if number:
            url += f"/{route}/{int(number)}"
        title = prs.get(url, obj).get("title", "")
        if "Comment" in kind:
            anchor = {
                "PullRequestReviewCommentEvent": "discussion_r",
                "DiscussionCommentEvent": "discussioncomment-",
            }.get(kind, "issuecomment-")
            comment = data.get("comment") or {}
            if comment.get("id"):
                url += f"#{anchor}{int(comment['id'])}"
            verb = "Commented on"
        elif kind == "PullRequestReviewEvent":
            review = data.get("review") or {}
            if review.get("id"):
                url += f"#pullrequestreview-{int(review['id'])}"
            verb = "Reviewed"
        else:
            verb = {
                "opened": "Opened",
                "closed": "Closed",
                "merged": "Merged",
                "reopened": "Reopened",
                "ready_for_review": "Marked ready",
            }.get(action, "Updated")
            if verb == "Closed" and (
                prs.get(url, {}).get("pull_request", {}).get("merged_at") == at or obj.get("merged")
            ):
                verb = "Merged"
        return Entry(at, key, verb, url, clean(title))

    if kind == "PushEvent":
        head = data.get("head") or ""
        if re.fullmatch(r"[0-9a-f]{40}", head) and head != "0" * 40:
            before = data.get("before") or ""
            if re.fullmatch(r"[0-9a-f]{40}", before) and before != "0" * 40:
                url += f"/compare/{before}...{head}"
            else:
                url += "/commit/" + head
        return Entry(at, key, "Pushed to", url)
    if kind in ("CreateEvent", "DeleteEvent"):
        ref = data.get("ref_type")
        verb = "Created" if kind == "CreateEvent" else "Deleted"
        suffix = {"branch": " a branch in", "tag": " a tag in"}.get(ref, "")
        return Entry(at, key, verb + suffix, url)
    if kind == "ReleaseEvent":
        url += "/releases"
    verbs = {
        "WatchEvent": "Starred",
        "ForkEvent": "Forked",
        "PublicEvent": "Made public",
        "ReleaseEvent": "Released in",
        "CommitCommentEvent": "Commented on a commit in",
        "GollumEvent": "Edited the wiki in",
        "MemberEvent": "Updated collaborators in",
        "PullRequestReviewThreadEvent": "Updated a review in",
        "SponsorshipEvent": "Sponsored",
    }
    verb = verbs.get(kind, "Activity in")
    return Entry(at, key, verb, url)


def timeline(events, prs):
    entries = {}

    def add(entry):
        # Lifecycle events may arrive from both the user feed and search.
        # Prefer the authoritative timestamp from search over a delayed feed item.
        key = entry.key
        if "/pull/" in entry.url and entry.action in {"Opened", "Closed", "Merged"}:
            signature = entry.url + entry.action
            key = "pr-" + sha256(signature.encode()).hexdigest()[:20]
        entries[key] = replace(entry, key=key)

    for event in events:
        entry = event_entry(event, prs)
        if entry:
            add(entry)

    # Backfill openings and maintainer decisions, including personal repositories.
    for url, pr in prs.items():
        title = clean(pr["title"])
        add(Entry(pr["created_at"], "", "Opened", url, title))
        if pr["closed_at"]:
            add(Entry(pr["closed_at"], "", pr_state(pr), url, title))
    return list(entries.values())


def external(prs):
    return [
        pr
        for url, pr in prs.items()
        if not url.lower().startswith(f"https://github.com/{USER.lower()}/")
    ]


def summary(entries, prs):
    upstream = external(prs)
    counts = Counter(pr_state(pr) for pr in upstream)
    selected = {}
    for entry in entries:
        target = entry.url.partition("#")[0]
        if entry.action in {
            "Opened",
            "Merged",
            "Reopened",
            "Reviewed",
            "Pushed to",
            "Commented on",
            "Released in",
            "Marked ready",
            "Closed",
        }:
            selected.setdefault(target, entry)
        if len(selected) == 5:
            break

    lines = []
    if selected:
        for e in selected.values():
            date = when(e.at).strftime("%d %b").lstrip("0")
            lines.append(f"- <sub>{date}</sub> &nbsp; {e.action} {e.link(short=True)}")
        lines.append("")
    projects = len({pr["repository_url"] for pr in upstream})
    lines.append(
        f"[{len(upstream)} pull requests across {projects} projects](activity/README.md) · "
        f"[{counts['Merged']} merged](activity/README.md#merged) · "
        f"[{counts['Open'] + counts['Draft']} open](activity/README.md#open) · "
        f"[{counts['Closed']} closed](activity/README.md#closed-without-merging)"
    )
    if entries:
        latest = when(max(e.at for e in entries))
        month = latest.strftime("%Y-%m")
        total = sum(when(e.at).strftime("%Y-%m") == month for e in entries)
        noun = "event" if total == 1 else "events"
        lines.extend(["", f"[{latest:%B %Y} activity · {total} {noun}](activity/{month}.md)"])
    return "\n".join(lines)


def profile(source, block, start=START, end=END, gap="\n"):
    if source.count(start) != 1 or source.count(end) != 1 or source.index(start) > source.index(end):
        raise ValueError("Missing, duplicate or misplaced README markers")
    return source.partition(start)[0] + start + gap + block + gap + end + source.partition(end)[2]


def archived(path):
    # Read only the rendered event rows. Never store API responses or comment bodies.
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        if line.startswith("- "):
            match = re.fullmatch(
                r"- \d\d:\d\d &nbsp; (.+?) \[[^\]]+\]\((https://github\.com/[^)\s]+)\)"
                r"(?: — (.*))? <!-- (\S+) ([a-z0-9-]+) -->",
                line,
            )
            if not match:
                raise ValueError(f"Unrecognised activity record in {path}")
            action, url, title, at, key = match.groups()
            yield Entry(at, key, action, url, title or "")


def month_log(name, entries):
    month = datetime.strptime(name, "%Y-%m")
    lines = [f"# {month:%B %Y}", "", "[All months](README.md) · Times in India (UTC+05:30)"]
    day = None
    for entry in entries:
        local = when(entry.at)
        if day != local.date():
            day = local.date()
            lines.extend(["", f"### {day.day} {day:%B}", ""])
        title = f" — {entry.title}" if entry.title else ""
        lines.append(
            f"- {local:%H:%M} &nbsp; {entry.action} {entry.link()}{title} "
            f"<!-- {entry.at} {entry.key} -->"
        )
    return "\n".join(lines) + "\n"


def index(months, prs):
    lines = [
        "# Public activity",
        "",
        "[Profile](../README.md)",
        "",
        " · ".join(
            f"[{datetime.strptime(m, '%Y-%m'):%B %Y}]({m}.md)" for m in sorted(months, reverse=True)
        ),
        "",
        "![Daily public events over the two weeks ending on my last active day](fortnight.svg)",
        "",
        "These logs collect [public GitHub events](https://docs.github.com/en/rest/activity/events) "
        "as they appear. GitHub can delay events or omit them. The feed covers up to 300 events "
        "from the past 30 days. I also check the current state of my public pull requests.",
        "",
        "## Pull requests to other projects",
    ]
    for state in ("Merged", "Open", "Closed"):
        group = [
            pr
            for pr in external(prs)
            if pr_state(pr) == state or (state == "Open" and pr_state(pr) == "Draft")
        ]
        label = "Closed without merging" if state == "Closed" else state
        lines += ["", f"### {label}", ""]
        if not group:
            lines.append("None yet.")
            continue
        for pr in sorted(group, key=lambda p: p["closed_at"] or p["created_at"], reverse=True):
            url = pr["html_url"]
            repo = url.removeprefix("https://github.com/").split("/pull/")[0]
            prefix = "Draft · " if pr_state(pr) == "Draft" else ""
            lines.append(f"- {prefix}[{repo} #{pr['number']}]({url}) — {clean(pr['title'])}")
    return "\n".join(lines) + "\n"


def update(root, events, prs):
    directory = root / "activity"
    records = {e.key: e for path in directory.glob("????-??.md") for e in archived(path)}
    records.update({e.key: e for e in timeline(events, prs)})
    ordered = sorted(records.values(), key=lambda e: (e.at, e.key), reverse=True)
    readme = root / "README.md"
    rows = [
        {
            "repo": pr["html_url"].removeprefix("https://github.com/").split("/pull/")[0],
            "url": pr["html_url"],
            "state": pr_state(pr),
            "date": pr["closed_at"] or pr["created_at"],
            "day": when(pr["closed_at"] or pr["created_at"]).strftime("%d %b %Y").lstrip("0"),
            "number": pr["number"],
            "title": clean(pr["title"]),
        }
        for pr in external(prs)
    ]
    spotlight, numbers = highlights.render(rows)
    source = profile(readme.read_text(), summary(ordered, prs))
    source = profile(source, spotlight, "<!-- upstream:start -->", "<!-- upstream:end -->")
    # Rewording the introduction may remove its markers. Don't stop other updates.
    projects = highlights.contributes_to(rows)
    if projects and (MERGED_START in source or MERGED_END in source):
        source = profile(source, projects, MERGED_START, MERGED_END, gap="")
    output = {
        readme: source,
        directory / "upstream.svg": numbers,
        directory / "fortnight.svg": spark.render(Counter(when(e.at).date() for e in ordered)),
    }
    monthly = defaultdict(list)
    for entry in ordered:
        monthly[when(entry.at).strftime("%Y-%m")].append(entry)
    for name, group in monthly.items():
        output[directory / f"{name}.md"] = month_log(name, group)
    output[directory / "README.md"] = index(monthly, prs)

    directory.mkdir(exist_ok=True)
    for path, text in output.items():
        if not path.exists() or path.read_text() != text:
            path.write_text(text)
            print(f"Updated {path.relative_to(root)}")


if __name__ == "__main__":
    feed = pages(f"users/{USER}/events/public?per_page=100")
    events = [event for page in feed for event in page]
    update(Path(__file__).resolve().parents[1], events, public_prs())
