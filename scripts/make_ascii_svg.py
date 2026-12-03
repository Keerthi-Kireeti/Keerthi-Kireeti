import html
from pathlib import Path


OUT = Path("keerthi-ascii.svg")
SOURCE = Path("data/ascii-art.txt")


def main():
    rows = SOURCE.read_text(encoding="utf-8").splitlines()

    lines = []
    for row, text in enumerate(rows):
        delay = row * 0.035
        escaped = html.escape(text)
        lines.append(
            f'<text x="8" y="{18 + row * 4.15:.2f}" fill="#c9d1d9" font-family="monospace" '
            f'font-size="3.2" xml:space="preserve" opacity="0">'
            f'<animate attributeName="opacity" values="0;1" dur=".01s" begin="{delay:.3f}s" fill="freeze"/>'
            f'{escaped}</text>'
        )

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="370" height="390" viewBox="0 0 370 390" role="img">',
        '<rect width="370" height="390" rx="14" fill="#0d1117"/>',
        '<text x="14" y="12" fill="#8b949e" font-family="monospace" font-size="8">keerti@github</text>',
        *lines,
        '</svg>',
    ]
    OUT.write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
