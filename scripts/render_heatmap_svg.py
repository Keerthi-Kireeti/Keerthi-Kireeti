import html
import json
from datetime import date, datetime, timedelta
from pathlib import Path


DATA = Path("data/contributions.json")
OUT = Path("contrib-heatmap.svg")
PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]


def escape(value):
    return html.escape(str(value), quote=True)


def main():
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    days = {item["date"]: item for item in payload["days"]}

    end = date.today()
    start = end - timedelta(days=364)
    start -= timedelta(days=start.weekday())

    width, height = 860, 230
    left, top = 28, 34
    box = 11
    gap = 3
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<rect width="860" height="230" rx="14" fill="#0d1117"/>',
        '<style>@keyframes reveal{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:translateY(0)}}.box{animation:reveal .45s ease-out both}</style>',
    ]

    day_labels = {"Mon": 1, "Wed": 3, "Fri": 5}
    for label, row in day_labels.items():
        y = top + row * (box + gap) + 9
        parts.append(f'<text x="2" y="{y}" fill="#8b949e" font-family="monospace" font-size="9">{label}</text>')

    week = 0
    last_month = None
    cursor = start
    while cursor <= end:
        if cursor.day <= 7 and cursor.month != last_month:
            x = left + week * (box + gap)
            parts.append(f'<text x="{x}" y="20" fill="#8b949e" font-family="monospace" font-size="10">{month_names[cursor.month - 1]}</text>')
            last_month = cursor.month
        cursor += timedelta(days=7)
        week += 1

    cursor = start
    week = 0
    while cursor <= end:
        for row in range(7):
            day = cursor + timedelta(days=row)
            if day > end:
                break
            key = day.isoformat()
            item = days.get(key)
            level = item["level"] if item else 0
            count = item["count"] if item else 0
            x = left + week * (box + gap)
            y = top + row * (box + gap)
            delay = (week + row) * 0.018
            title = f"{count} contributions on {key}"
            parts.append(
                f'<rect class="box" style="animation-delay:{delay:.3f}s" x="{x}" y="{y}" width="{box}" height="{box}" rx="2" '
                f'fill="{PALETTE[min(level, 5)]}"><title>{escape(title)}</title></rect>'
            )
        cursor += timedelta(days=7)
        week += 1

    footer_y = 208
    total = payload["total"]
    parts.append(
        f'<text x="28" y="{footer_y}" fill="#c9d1d9" font-family="monospace" font-size="13">'
        f'{total:,} contributions in the last year</text>'
    )
    legend_x = 708
    parts.append(f'<text x="{legend_x}" y="{footer_y}" fill="#8b949e" font-family="monospace" font-size="10">Less</text>')
    for i, color in enumerate(PALETTE):
        parts.append(f'<rect x="{legend_x + 38 + i * 14}" y="{footer_y - 10}" width="11" height="11" rx="2" fill="{color}"/>')
    parts.append('<text x="816" y="208" fill="#8b949e" font-family="monospace" font-size="10">More</text>')
    parts.append("</svg>")
    OUT.write_text("\n".join(parts), encoding="utf-8")


if __name__ == "__main__":
    main()
