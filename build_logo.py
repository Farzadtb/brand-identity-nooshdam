"""Draw the logo files from a few numbers, so every version stays in proportion."""

from pathlib import Path

LOGO = Path(__file__).parent / "logo"
PLUM, VERBENA, PAPER = "#3a1736", "#d9e48a", "#ffffff"

R = 24          # radius of the round letters
WEIGHT = 11     # stroke width
ASCENDER = 80

END = WEIGHT / 2    # stems run on by half a stroke, level with the round letters
TIGHT, OPEN = 16, 21  # round next to round, stem next to stem

ARCH = f"V-{R} a{R} {R} 0 0 1 {2 * R} 0 V{END}"
RING = f"m0 -{R} a{R} {R} 0 1 0 {2 * R} 0 a{R} {R} 0 1 0 -{2 * R} 0"


def letter(name: str, x: float) -> tuple[str, float]:
    """Path of one letter starting at x on the baseline, and its width."""
    if name == "n":
        return f"M{x} {END} {ARCH}", 2 * R
    if name == "o":
        return f"M{x} 0 {RING}", 2 * R
    if name == "h":
        return f"M{x} {END} V-{ASCENDER} M{x} {END} {ARCH}", 2 * R
    if name in "da":
        top = ASCENDER if name == "d" else 2 * R + END
        return f"M{x} 0 {RING} M{x + 2 * R} {END} V-{top}", 2 * R
    if name == "m":
        r = 20
        arch = f"a{r} {r} 0 0 1 {2 * r} 0 V{END}"
        side = 2 * R - r
        return f"M{x} {END} V-{side} {arch} M{x + 2 * r} -{side} {arch}", 4 * r
    if name == "s":
        return f"M{x + 31} -37 a14.5 12 0 1 0 -14.5 13 a14.5 12 0 1 1 -14.5 13", 32
    raise ValueError(name)


def wordmark() -> tuple[str, float]:
    x, paths, word = 0.0, [], "nooshdam"
    for name, following in zip(word, word[1:] + " "):
        path, width = letter(name, x)
        paths.append(path)
        x += width
        if following != " ":
            stems = (name in "nhdam") + (following in "nhm")
            x += (TIGHT, (TIGHT + OPEN) / 2, OPEN)[stems]
    return " ".join(paths), x


def symbol(color: str, dot: str, weight: float = 13) -> str:
    """The Persian letter noon (ن): a cup with one dot above it."""
    return (f'<path d="M-40 -16 V0 A40 40 0 0 0 40 0 V-16" fill="none" stroke="{color}" '
            f'stroke-width="{weight}"/>'
            f'<circle cy="-16" r="11" fill="{dot}"/>')


def svg(box: str, body: str, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img" '
            f'aria-label="{title}">\n{body}\n</svg>\n')


def build() -> None:
    LOGO.mkdir(exist_ok=True)
    path, width = wordmark()
    half = WEIGHT / 2

    def word(color, move=""):
        return (f'<path {move}d="{path}" fill="none" stroke="{color}" stroke-width="{WEIGHT}"/>')

    word_box = f"{-half} {-ASCENDER - half} {width + WEIGHT} {ASCENDER + WEIGHT}"
    lock_box = f"-46 -{ASCENDER} {width + 134} {ASCENDER + WEIGHT}"
    for name, ink, dot in (("plum", PLUM, PLUM), ("light", PAPER, VERBENA)):
        (LOGO / f"symbol-{name}.svg").write_text(
            svg("-50 -40 100 100", symbol(ink, dot), "Nooshdam symbol"), encoding="utf-8")
        (LOGO / f"wordmark-{name}.svg").write_text(
            svg(word_box, word(ink), "Nooshdam"), encoding="utf-8")
        (LOGO / f"logo-{name}.svg").write_text(
            svg(lock_box, f'<g transform="translate(0 -40)">{symbol(ink, dot, 11)}</g>\n'
                + word(ink, 'transform="translate(82 0)" '), "Nooshdam"), encoding="utf-8")


if __name__ == "__main__":
    build()
