import html
from pathlib import Path


OUT = Path("info-card.svg")


def main():
    rows = [
        ("USER", "Keerthi Kireeti"),
        ("ROLE", "Founder & AI builder"),
        ("NOW", "Building brains for Bots"),
        ("WORK", "scrAm / PIVOT"),
        ("LANGS", "Python, TypeScript, JavaScript"),
        ("MODE", "Hackathons, startups, experiments"),
        ("STATUS", "Open to ambitious collaborations"),
    ]
    lines = []
    for index, (key, value) in enumerate(rows):
        y = 86 + index * 38
        delay = 0.25 + index * 0.12
        lines.append(
            f'<g opacity="0" style="animation:fade .35s ease-out {delay:.2f}s forwards">'
            f'<text x="28" y="{y}" fill="#39d353" font-family="monospace" font-size="13">{html.escape(key)}</text>'
            f'<text x="118" y="{y}" fill="#c9d1d9" font-family="monospace" font-size="13">{html.escape(value)}</text>'
            f'</g>'
        )

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="490" height="390" viewBox="0 0 490 390" role="img">',
        '<rect width="490" height="390" rx="14" fill="#0d1117"/>',
        '<style>@keyframes fade{to{opacity:1}}</style>',
        '<text x="28" y="44" fill="#c9d1d9" font-family="monospace" font-size="18">keerthi@github</text>',
        '<text x="28" y="64" fill="#8b949e" font-family="monospace" font-size="11">----------------------------</text>',
        *lines,
        '<text x="28" y="362" fill="#8b949e" font-family="monospace" font-size="11">$/build_the_unusual</text>',
        '</svg>',
    ]
    OUT.write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
