"""Draw the year returned by GitHub's contribution calendar, Sunday first."""

from datetime import date, timedelta

QUERY = """
contributionsCollection {
  contributionCalendar {
    totalContributions
    weeks { contributionDays { date contributionCount contributionLevel } }
  }
}
"""
LEVELS = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
STYLE = """<style>
text {font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;fill:#919eac}
.panel {fill:#0d1117;stroke:#30363d}
.divider {stroke:#30363d}
.value {fill:#f0f6fc;font-size:44px;font-weight:650}
.label {fill:#bac5d1;font-size:24px}
.l0 {fill:#1c242e} .l1 {fill:#0e512f} .l2 {fill:#087438}
.l3 {fill:#26a641} .l4 {fill:#39d353}
@media (prefers-color-scheme:light) {
  text {fill:#59636e}
  .panel {fill:#fff;stroke:#d1d9e0}
  .divider {stroke:#d1d9e0}
  .value {fill:#1f2328} .label {fill:#424a53}
  .l0 {fill:#eff2f5} .l1 {fill:#aceebb} .l2 {fill:#4ac26b}
  .l3 {fill:#2da44e} .l4 {fill:#116329}
}
</style>"""


def days_from(calendar):
    days = []
    for week in calendar["weeks"]:
        for cell in week["contributionDays"]:
            day = date.fromisoformat(cell["date"])
            count = cell["contributionCount"]
            level = LEVELS.index(cell["contributionLevel"])
            if type(count) is not int or count < 0 or bool(count) != bool(level):
                raise ValueError("Invalid contribution count or level")
            if days and day != days[-1][0] + timedelta(days=1):
                raise ValueError("Missing or duplicate day in contribution calendar")
            days.append((day, count, level))
    if not 365 <= len(days) <= 372 or sum(n for _, n, _ in days) != calendar["totalContributions"]:
        raise ValueError("Incomplete annual contribution calendar")
    return days


def streaks(counts):
    # An unfinished day doesn't break yesterday's streak.
    longest = run = 0
    for count in (counts if counts[-1] else counts[:-1]):
        run = run + 1 if count else 0
        longest = max(longest, run)
    return run, longest


def date_label(day):
    return f"{day.day} {MONTHS[day.month - 1]} {day.year}"


def render(calendar):
    days = days_from(calendar)
    start, end = days[0][0], days[-1][0]
    counts = [n for _, n, _ in days]
    current, best = streaks(counts)
    window = f"{date_label(start)} – {date_label(end)}"
    metrics = [
        ("Contributions", f"{sum(counts):,}"),
        ("Active days", str(sum(n > 0 for n in counts))),
        ("Current streak", f"{current} day" + ("s" if current != 1 else "")),
        ("Longest streak", f"{best} day" + ("s" if best != 1 else "")),
    ]
    alt = window + ". " + ", ".join(f"{label} {value}" for label, value in metrics) + "."
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1064 352" width="1064" height="352" '
        'role="img" aria-labelledby="title" font-size="19">',
        f'<title id="title">{alt}</title>',
        STYLE,
        '<rect class="panel" x="1" y="1" width="1062" height="350" rx="20" stroke-width="2"/>',
        '<path class="divider" stroke-width="1.5" d="M266 26v68M532 26v68M798 26v68M28 120h1008"/>',
        '<g text-anchor="middle">',
    ]
    for i, (label, value) in enumerate(metrics):
        x = 133 + 266 * i
        svg += [
            f'<text class="value" x="{x}" y="58">{value}</text>',
            f'<text class="label" x="{x}" y="93">{label}</text>',
        ]
    svg.append("</g>")
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        svg.append(f'<text x="64" y="{181 + 18 * row}" text-anchor="end">{name}</text>')

    offset = (start.weekday() + 1) % 7
    columns = (offset + len(days) + 6) // 7
    pitch = 18 if columns <= 53 else 17
    left = 1034 - ((columns - 1) * pitch + 14)
    for i, (day, count, level) in enumerate(days):
        column, row = divmod(i + offset, 7)
        x, y = left + column * pitch, 167 + row * 18
        # Don't let a partial month at the left crowd out the first full month.
        if (day.day == 1 or (i == 0 and day.day <= 7)) and column < columns - 1:
            svg.append(f'<text x="{x}" y="153">{MONTHS[day.month - 1]}</text>')
        svg.append(
            f'<rect class="l{level}" x="{x}" y="{y}" width="14" height="14" rx="3">'
            f'<title>{day.isoformat()} · {count}</title></rect>'
        )
    svg += [
        f'<text x="29" y="328" font-size="21">{window}</text>',
        '<text x="856" y="327" text-anchor="end">Less</text>',
        '<text x="1034" y="327" text-anchor="end">More</text>',
    ]
    for level in range(5):
        svg.append(f'<rect class="l{level}" x="{870 + level * 20}" y="313" width="14" height="14" rx="3"/>')
    return alt, "\n".join(svg + ["</svg>", ""])
