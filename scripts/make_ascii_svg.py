from io import BytesIO
from pathlib import Path

import requests
from PIL import Image, ImageOps


OUT = Path("keerthi-ascii.svg")
AVATAR = "https://avatars.githubusercontent.com/u/199803122?v=4"
RAMP = " .`:-=+*#%@"


def main():
    response = requests.get(AVATAR, timeout=30)
    response.raise_for_status()
    image = Image.open(BytesIO(response.content)).convert("RGB")
    image = ImageOps.fit(image, (100, 53), method=Image.Resampling.LANCZOS)
    gray = ImageOps.grayscale(image)
    pixels = list(gray.getdata())

    width, height = gray.size
    rows = []
    for y in range(height):
        line = ""
        for x in range(width):
            value = pixels[y * width + x]
            line += RAMP[value * (len(RAMP) - 1) // 255]
        rows.append(line)

    lines = []
    for row, text in enumerate(rows):
        delay = row * 0.035
        escaped = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        lines.append(
            f'<text x="14" y="{20 + row * 7}" fill="#c9d1d9" font-family="monospace" '
            f'font-size="5.5" xml:space="preserve" opacity="0">'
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
