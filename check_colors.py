"""Contrast of every colour pair the brand allows for text (WCAG 2.2, level AA)."""

COLORS = {
    "Plum": "#3a1736", "Verbena": "#d9e48a", "Rose": "#f2a7b5",
    "Saffron": "#f3ab2c", "Mint": "#a9d8c4", "Steam": "#f4f1f6", "White": "#ffffff",
}
PAIRS = [  # text, background
    ("Plum", "White"), ("Plum", "Steam"), ("Plum", "Verbena"), ("Plum", "Rose"),
    ("Plum", "Saffron"), ("Plum", "Mint"), ("White", "Plum"), ("Verbena", "Plum"),
]
AA = 4.5


def luminance(color: str) -> float:
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


if __name__ == "__main__":
    assert abs(contrast("#000000", "#ffffff") - 21) < 1e-9
    failed = False
    for text, background in PAIRS:
        ratio = contrast(COLORS[text], COLORS[background])
        failed |= ratio < AA
        print(f"{text:<8} on {background:<8} {ratio:5.1f}  {'pass' if ratio >= AA else 'FAIL'}")
    raise SystemExit(failed)
