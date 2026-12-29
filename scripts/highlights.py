"""Generate the profile's upstream PR highlights from the same snapshot as the log."""

from collections import Counter, defaultdict

USER = "RahulAdyaa"
ROWS = 8  # Full table rows. Older projects move to the line below the table.
CHANGES = 4  # Pull requests spelled out in each row.
NAMED = 8  # Projects named in the introduction.

# Display names. A project missing here uses its repository name.
NAMES = {
    "mne-tools/mne-python": "MNE-Python",
    "prometheus-operator/prometheus-operator": "Prometheus Operator",
    "qutip/qutip": "QuTiP",
}

# Plain-language notes on individual changes, with a link to the test where there is
# one. A change without a note shows its pull request title. Counts, statuses and
# ordering always come from GitHub.
NOTES = {
    "scikit-learn-contrib/MAPIE/pull/1078": (
        "Got the automated tests running again on the newest Python release.",
        None,
    ),
    "mne-tools/mne-python/pull/14681": (
        "Made the docs check catch mistyped directives anywhere in a file, not only at the start.",
        None,
    ),
    "aeon-toolkit/aeon/pull/4171": (
        "Kept matching patterns from different channels instead of dropping them as duplicates.",
        None,
    ),
    "aeon-toolkit/aeon/pull/4169": (
        "Stopped large values from becoming `nan` when a scaled logit transform is reversed.",
        None,
    ),
    "aeon-toolkit/aeon/pull/4160": (
        "Made the SFA transform give the same output with and without Numba.",
        None,
    ),
    "aeon-toolkit/aeon/pull/4157": (
        "Removed rounding noise that made two classifiers irreproducible, "
        "and turned their result checks back on.",
        None,
    ),
    "apache/parquet-java/pull/4031": (
        "Added tests that run `geospatial-stats` through the Parquet command line.",
        None,
    ),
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


def project_name(repo):
    return NAMES.get(repo, repo.split("/")[1])


def merged_projects(rows):
    # Latest merge first, both across projects and within each one.
    projects = defaultdict(list)
    for row in sorted(rows, key=lambda r: r["date"], reverse=True):
        if row["state"] == "Merged":
            projects[row["repo"]].append(row)
    return projects


def contributes_to(rows):
    """Name the projects that merged my work, most merged first."""
    projects = sorted(merged_projects(rows).items(), key=lambda p: -len(p[1]))
    links = [f"[{project_name(repo)}]({changes[0]['url']})" for repo, changes in projects]
    if len(links) > NAMED:
        shown = NAMED - 1
        links[shown:] = [f"[{len(links) - shown} more](#-open-source)"]
    return " and ".join(filter(None, [", ".join(links[:-1]), *links[-1:]]))


def describe(repo, changes):
    lines = []
    for row in changes[:CHANGES]:
        link = f"[#{row['number']}]({row['url']})"
        note = NOTES.get(row["url"].removeprefix("https://github.com/"))
        text = row["title"]
        if note:
            text = note[0]
            if note[1]:
                link += f" · [test](https://github.com/{repo}/blob/{note[1]})"
        lines.append(f"{text} {link}")
    if len(changes) > CHANGES:
        search = f"https://github.com/{repo}/pulls?q=is%3Apr+is%3Amerged+author%3A{USER}"
        lines.append(f"[{len(changes) - CHANGES} more merged]({search})")
    return "<br>".join(lines)


def render(rows):
    alt, graphic = numbers(rows)
    projects = list(merged_projects(rows).items())
    open_counts = Counter(row["repo"] for row in rows if row["state"] in {"Open", "Draft"})
    lines = [
        '<a href="activity/README.md"><img src="activity/upstream.svg" width="100%" '
        f'alt="My pull requests to other projects. {alt}." /></a>',
    ]
    if projects:
        lines.extend(["", "| Project | What I changed |", "| --- | --- |"])
        for repo, changes in projects[:ROWS]:
            latest = changes[0]["day"].replace(" ", "&nbsp;")
            # Keep the status under the name. A third column is cut off on phones.
            status = f"{len(changes)}&nbsp;merged"
            if open_counts[repo]:
                status += f" · {open_counts[repo]}&nbsp;open"
            name = f"**{project_name(repo)}**<br><sub>{status}<br>{latest}</sub>"
            lines.append(f"| {name} | {describe(repo, changes)} |")
    if projects[ROWS:]:
        older = [
            f"{project_name(repo)} " + ", ".join(f"[#{r['number']}]({r['url']})" for r in changes)
            for repo, changes in projects[ROWS:]
        ]
        lines.extend(["", "Also merged in " + " · ".join(older)])
    return "\n".join(lines), graphic
