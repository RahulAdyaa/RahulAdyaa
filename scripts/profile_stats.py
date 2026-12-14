"""Refresh the calendar and project languages with the workflow's GitHub token."""

import json
import os
from pathlib import Path
import subprocess

from activity import USER, clean, profile
import contributions

PROJECTS = {
    "HomeAtlas": "HomeAtlas",
    "Punjabi-News-Sentiment-Analysis": "Punjabi News Sentiment",
    "KnowBase": "KnowBase",
    "taskforge": "TaskForge",
    "TerraNode": "TerraNode",
    "Retriv": "Retriv",
}


def query(fields):
    document = "query($login:String!) { user(login:$login) { " + fields + " } }"
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", "graphql", "-f", f"query={document}",
         "-f", f"login={USER}"],
        check=True, stdout=subprocess.PIPE, text=True, timeout=40,
    )
    result = json.loads(result.stdout)
    if result.get("errors"):
        raise ValueError("Incomplete profile data")
    return result["data"]["user"]


def languages():
    fields = """
      visibility
      languages(first:3, orderBy:{field:SIZE, direction:DESC}) {
        totalSize edges { size node { name } }
      }
    """
    projects = query("\n".join(
        f'p{i}: repository(name:"{name}") {{ {fields} }}' for i, name in enumerate(PROJECTS)
    ))
    lines = ["| Project | Top languages by file size |", "| --- | --- |"]
    for i, (repo, label) in enumerate(PROJECTS.items()):
        project = projects[f"p{i}"]
        if not project or project["visibility"] != "PUBLIC":
            continue
        data = project["languages"]
        if not data["totalSize"]:
            continue
        shares = []
        for edge in data["edges"]:
            percent = 100 * edge["size"] / data["totalSize"]
            if percent >= 1:
                shares.append(f'{clean(edge["node"]["name"])}&nbsp;{percent:.0f}%')
        if shares:
            lines.append(f"| [{label}](https://github.com/{USER}/{repo}) | {' · '.join(shares)} |")
    if len(lines) == 2:
        raise ValueError("No language data available")
    return "\n".join(lines)


def update(root):
    readme = root / "README.md"
    text = readme.read_text()
    # The two queries are independent. A temporary failure must not erase a good
    # snapshot or stop the separate public event feed from being published.
    errors = (subprocess.SubprocessError, KeyError, TypeError, ValueError)
    try:
        data = query(contributions.QUERY)["contributionsCollection"]
        alt, graphic = contributions.render(data["contributionCalendar"])
    except errors:
        print("::warning::GitHub calendar unavailable. Keeping the previous calendar.")
    else:
        block = f"[![{alt}](activity/contributions.svg)](https://github.com/{USER}?tab=overview)"
        text = profile(text, block, "<!-- calendar:start -->", "<!-- calendar:end -->")
        (root / "activity/contributions.svg").write_text(graphic)

    try:
        table = languages()
    except errors:
        print("::warning::GitHub language data unavailable. Keeping the previous breakdown.")
    else:
        text = profile(text, table, "<!-- languages:start -->", "<!-- languages:end -->")
    readme.write_text(text)


if __name__ == "__main__":
    # A local owner token may expose contributions that visitors cannot see.
    if os.environ.get("GITHUB_ACTIONS") != "true":
        raise SystemExit("Use the Update public activity workflow with the repository token.")
    update(Path(__file__).resolve().parents[1])
