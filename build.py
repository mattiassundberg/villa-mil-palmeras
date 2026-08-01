#!/usr/bin/env python3
"""Build site/index.html from src/villa-src.html.

Inlines the fonts (assets/fonts/embedded-fonts.css) and every photo
(assets/photos-optimized/<name>.jpg) referenced as %%IMG:<name>%% so the
output is a single self-contained HTML file.
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).parent

def main() -> None:
    html = (ROOT / "src" / "villa-src.html").read_text()
    html = html.replace("%%FONTSCSS%%", (ROOT / "assets" / "fonts" / "embedded-fonts.css").read_text())

    def img(m: re.Match) -> str:
        data = (ROOT / "assets" / "photos-optimized" / f"{m.group(1)}.jpg").read_bytes()
        return "data:image/jpeg;base64," + base64.b64encode(data).decode()

    html = re.sub(r"%%IMG:([a-z0-9-]+)%%", img, html)

    def logo(m: re.Match) -> str:
        data = (ROOT / "assets" / "logo" / f"{m.group(1)}.png").read_bytes()
        return "data:image/png;base64," + base64.b64encode(data).decode()

    html = re.sub(r"%%LOGO:([a-z0-9-]+)%%", logo, html)
    assert "%%" not in html, "unresolved placeholder"

    out = ROOT / "site" / "index.html"
    out.write_text(html)
    print(f"built {out} ({out.stat().st_size // 1024} KB)")

if __name__ == "__main__":
    main()
