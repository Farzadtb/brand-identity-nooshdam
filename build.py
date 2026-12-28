"""Rebuild the logo files, screenshots, page images and the PDF. Needs Playwright."""

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

import build_logo

ROOT = Path(__file__).parent
IMAGES = ROOT / "images"
NAMES = ["cover", "strategy", "logo", "color-and-type", "packaging", "voice", "website"]


def main() -> None:
    build_logo.build()
    IMAGES.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=os.environ.get("BROWSER_CHANNEL"))
        site = (ROOT / "website" / "index.html").as_uri()
        for name, width, height in (("desktop", 1280, 1000), ("phone", 390, 800)):
            page = browser.new_page(viewport={"width": width, "height": height},
                                    device_scale_factor=2)
            page.goto(site, wait_until="networkidle")
            page.screenshot(path=IMAGES / f"website-{name}.png")

        page = browser.new_page(viewport={"width": 1000, "height": 750}, device_scale_factor=2)
        page.goto((ROOT / "guidelines" / "guidelines.html").as_uri(), wait_until="networkidle")
        for number, (name, sheet) in enumerate(zip(NAMES, page.locator(".p").all()), start=1):
            sheet.screenshot(path=IMAGES / f"{number:02}-{name}.png")
        page.pdf(path=ROOT / "guidelines" / "nooshdam-guidelines.pdf",
                 prefer_css_page_size=True, print_background=True)
        browser.close()


if __name__ == "__main__":
    main()
