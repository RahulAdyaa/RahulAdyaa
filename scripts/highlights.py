"""Generate the profile's upstream PR highlights from the same snapshot as the log."""

from collections import defaultdict

# Notes on individual fixes. Counts, statuses and ordering always come from GitHub.
NOTES = {
    "prometheus-operator/prometheus-operator/pull/9081": (
        "Alertmanager rejected Rocket.Chat alerts because two unsupported flags appeared in the config. I left them out when unset.",
        "a6f982ebd379d54ce99c968153b823a2c7c2c794/pkg/alertmanager/amcfg_test.go#L5600-L5618",
    ),
    "aeon-toolkit/aeon/pull/4159": (
        "A time limit could carry over to the next training run. HIVE-COTE now copies the caller’s settings before changing them.",
        "bde2d3bc189cde284d4c4a1db6595d90a65892ee/aeon/classification/hybrid/tests/test_hc.py#L145",
    ),
    "aeon-toolkit/aeon/pull/4158": (
        "I gave the RehabPile test its own temporary directory so files from one run can’t affect the next.",
        "2c5e135ac0be0f8db5dedbfc92c477f77d5950aa/aeon/datasets/tests/test_rehabpile_loader.py#L98-L112",
    ),
    "qutip/qutip/pull/3138": (
        "Importing `loky` could crash a parallel job before it started. I fixed the resource tracker check and added two MPI tests.",
        "d9f94e80021cd5f2469e2eff6c6de30354c99ada/tests/solver/test_parallel.py#L227-L254",
    ),
}


def numbers(rows):
    metrics = [
        (len(rows), "Pull requests", "#8fb6ff"),
        (sum(r["state"] == "Merged" for r in rows), "Merged", "#c7a1ff"),
        (sum(r["state"] in {"Open", "Draft"} for r in rows), "Open", "#67e1c3"),
        (len({r["repo"] for r in rows}), "Projects", "#ffca85"),
    ]
    alt = ", ".join(
        f"{n} {label.lower().removesuffix('s') if n == 1 else label.lower()}" for n, label, _ in metrics
    )
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 138" width="960" height="138" '
        'font-family="Arial, sans-serif" fill="white" role="img" text-anchor="middle">',
        f"<title>Upstream contributions. {alt}</title>",
        '<rect width="960" height="138" rx="18" fill="#0d1835"/>',
        '<path stroke="#2c3c5d" stroke-width="1.5" d="M240 31V107 M480 31V107 M720 31V107"/>',
    ]
    for i, (n, label, color) in enumerate(metrics):
        x = 120 + i * 240
        svg.extend(
            [
                f'<text x="{x}" y="72" font-size="55" font-weight="bold" fill="{color}">{n}</text>',
                f'<text x="{x}" y="110" font-size="26" fill="#edf3ff">{label}</text>',
            ]
        )
    return alt, "\n".join(svg + ["</svg>", ""])


def render(rows):
    alt, graphic = numbers(rows)
    merged = sorted((r for r in rows if r["state"] == "Merged"), key=lambda r: r["date"], reverse=True)
    links = defaultdict(list)
    for row in sorted(rows, key=lambda r: r["number"], reverse=True):
        if row["state"] in {"Open", "Draft"}:
            draft = " (draft)" if row["state"] == "Draft" else ""
            links[row["repo"]].append(f"[#{row['number']}]({row['url']}){draft}")
    lines = [
        '<a href="activity/README.md"><img src="activity/upstream.svg" width="100%" '
        f'alt="My pull requests to other projects. {alt}." /></a>',
        "",
    ]
    if merged:
        lines.extend(["### Recently merged", "", "| Pull request | What changed |", "| --- | --- |"])
        for row in merged[:4]:
            repo = row["repo"]
            name = {
                "qutip/qutip": "QuTiP",
                "prometheus-operator/prometheus-operator": "Prometheus Operator",
            }.get(repo, repo.split("/")[1])
            link = f"[**{name}**&nbsp;#{row['number']}]({row['url']})"
            note = NOTES.get(row["url"].removeprefix("https://github.com/"))
            text = row["title"]
            if note:
                text = f"{note[0]} [Test](https://github.com/{repo}/blob/{note[1]})"
            lines.append(f"| {link} | {text} |")
        lines.append("")
    if links:
        total = sum(len(group) for group in links.values())
        label = "pull request" if total == 1 else "pull requests"
        lines.extend(
            [
                "<details>",
                f"<summary><b>{total} open {label}</b> grouped by project</summary>",
                "",
                "| Project | Pull requests |",
                "| --- | --- |",
            ]
        )
        for repo in sorted(links, key=lambda k: (-len(links[k]), k.lower())):
            lines.append(f"| [{repo}](https://github.com/{repo}) | {' · '.join(links[repo])} |")
        lines.extend(["", "</details>", ""])
    lines.append("[All pull requests and outcomes](activity/README.md#pull-requests-to-other-projects)")
    return "\n".join(lines), graphic
