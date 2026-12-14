"""Generate the profile's upstream PR highlights from the same snapshot as the log."""

from collections import defaultdict

# Notes on individual fixes. Counts, statuses and ordering always come from GitHub.
NOTES = {
    "fastmachinelearning/hls4ml/pull/1663": (
        "Fixed the output shape of PyTorch `einsum` layers.",
        "8fd21151f8a77f590e7ad2c1cb67b67bd09e294a/test/pytest/test_pytorch_api.py#L1095-L1141",
    ),
    "prometheus-operator/prometheus-operator/pull/9081": (
        "Kept unsupported flags out of Rocket.Chat alert configs.",
        "a6f982ebd379d54ce99c968153b823a2c7c2c794/pkg/alertmanager/amcfg_test.go#L5600-L5618",
    ),
    "aeon-toolkit/aeon/pull/4159": (
        "Stopped training time limits from leaking into later runs.",
        "bde2d3bc189cde284d4c4a1db6595d90a65892ee/aeon/classification/hybrid/tests/test_hc.py#L145",
    ),
    "aeon-toolkit/aeon/pull/4158": (
        "Isolated the RehabPile test files.",
        "2c5e135ac0be0f8db5dedbfc92c477f77d5950aa/aeon/datasets/tests/test_rehabpile_loader.py#L98-L112",
    ),
    "qutip/qutip/pull/3138": (
        "Fixed an MPI startup crash after importing `loky`.",
        "d9f94e80021cd5f2469e2eff6c6de30354c99ada/tests/solver/test_parallel.py#L227-L254",
    ),
}


def numbers(rows):
    metrics = [
        (len(rows), "Pull requests", "#a4d8f7"),
        (sum(r["state"] == "Merged" for r in rows), "Merged", "#a4d8f7"),
        (sum(r["state"] in {"Open", "Draft"} for r in rows), "Open", "#a4d8f7"),
        (len({r["repo"] for r in rows}), "Projects", "#a4d8f7"),
    ]
    alt = ", ".join(
        f"{n} {label.lower().removesuffix('s') if n == 1 else label.lower()}" for n, label, _ in metrics
    )
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 138" width="960" height="138" '
        'font-family="Arial, sans-serif" fill="white" role="img" text-anchor="middle">',
        f"<title>Upstream contributions. {alt}</title>",
        '<rect width="960" height="138" rx="18" fill="#102740"/>',
        '<path stroke="#314963" stroke-width="1.5" d="M240 31V107 M480 31V107 M720 31V107"/>',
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
        by_project = defaultdict(list)
        for row in merged:
            by_project[row["repo"]].append(row)
        lines.extend(["| Project | What I changed | Status |", "| --- | --- | --- |"])
        for repo, changes in list(by_project.items())[:4]:
            name = {
                "qutip/qutip": "QuTiP",
                "prometheus-operator/prometheus-operator": "Prometheus Operator",
            }.get(repo, repo.split("/")[1])
            descriptions = []
            for row in changes[:4]:
                link = f"[#{row['number']}]({row['url']})"
                note = NOTES.get(row["url"].removeprefix("https://github.com/"))
                text = row["title"]
                if note:
                    text = note[0]
                    link += f" · [test](https://github.com/{repo}/blob/{note[1]})"
                descriptions.append(f"{text} {link}")
            status = f"{len(changes)}&nbsp;merged"
            if repo in links:
                status += f"<br>{len(links[repo])}&nbsp;open"
            lines.append(f"| **{name}** | {'<br>'.join(descriptions)} | {status} |")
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
