"""A two-week public event chart for GitHub's Markdown image renderer."""

from datetime import date, timedelta

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
COLORS = (
    "#4ae0d5",
    "#49d7e0",
    "#47cce7",
    "#45c3ed",
    "#47b9f7",
    "#4aaeff",
    "#55a3ff",
    "#629aff",
    "#7093ff",
    "#808aff",
    "#9083ff",
    "#a282ff",
    "#b08aff",
    "#c199ff",
)


def _label(day: date) -> str:
    return f"{day.day} {MONTHS[day.month - 1]}"


def render(days: dict[date, int]) -> str:
    """Show 14 local dates ending on the latest recorded day with activity."""
    last = max((day for day, n in days.items() if n > 0), default=None)
    panel = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 220" width="1000" height="220" '
        'role="img" aria-labelledby="title" font-family="Arial, sans-serif" fill="#fff">\n'
        '<rect width="1000" height="220" rx="19" fill="#0d1835"/>'
    )
    if last is None:
        return (
            panel + '\n<title id="title">No public activity recorded</title>\n'
            '<text x="500" y="120" font-size="30" text-anchor="middle">'
            "No public activity recorded</text>\n</svg>\n"
        )

    dates = [last - timedelta(days=i) for i in reversed(range(14))]
    counts = [days.get(day, 0) for day in dates]
    total, peak = sum(counts), max(counts)
    caption = f"{total:,} public event" + ("s" if total != 1 else "")
    start = dates[0]
    since = _label(start) + (f" {start.year}" if start.year != last.year else "")
    window = f"{since} – {_label(last)} {last.year}"
    description = ", ".join(f"{_label(d)} ({n})" for d, n in zip(dates, counts))
    parts = [
        panel,
        f'<title id="title">{caption} from {window}. Daily counts — {description}.</title>',
        f'<text x="36" y="45" font-weight="bold" font-size="32">{caption}</text>',
        f'<text x="964" y="44" fill="#c4d4ee" text-anchor="end" font-size="25">{window}</text>',
        '<g text-anchor="middle" font-size="22">',
    ]
    for i, (day, n) in enumerate(zip(dates, counts)):
        x = 71 + i * 66
        height = max(3, round(78 * n / peak))
        y = 164 - height
        if n:
            parts.append(
                f'<rect x="{x - 21}" y="{y}" width="42" height="{height}" '
                f'rx="{min(6, height / 2):g}" fill="{COLORS[i]}"/>'
            )
            size = 22 if n < 1000 else 16
            parts.append(f'<text x="{x}" y="{y - 8}" font-size="{size}" font-weight="bold">{n}</text>')
        else:
            parts.append(f'<rect x="{x - 21}" y="161" width="42" height="3" rx="1.5" fill="#41567b"/>')
        parts.append(f'<text x="{x}" y="198" fill="#c4d4ee">{day.day}</text>')
    parts.extend(["</g>", "</svg>"])
    return "\n".join(parts) + "\n"
