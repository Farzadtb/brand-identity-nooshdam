# Nooshdam: brand identity for a Persian herbal tea

Strategy, logo, colours, packaging, voice and a landing page for a **fictional** herbal tea brand.

![Three packs with the same cup and a different dot](images/05-packaging.png)

## The idea

The name starts with the Persian letter ن: a bowl with one dot. The logo keeps both, so the letter is also a cup. The dot stands for the ingredient and changes colour with every blend.

![From the letter to the symbol](images/03-logo.png)

## What is inside

| File | Content |
| --- | --- |
| [`strategy.md`](strategy.md) | Position, audience, messages, voice and what still has to be tested |
| [`guidelines/nooshdam-guidelines.pdf`](guidelines/nooshdam-guidelines.pdf) | Brand guidelines, 7 pages |
| [`logo/`](logo) | Logo, wordmark and symbol as SVG |
| [`website/`](website) | Responsive landing page with search-friendly structure |
| `build_logo.py` | Draws the logo from a few numbers |
| `check_colors.py` | Tests the contrast of every text colour pair (WCAG AA) |

## Rebuild it

```bash
pip install playwright && playwright install chromium
python build.py
python check_colors.py
```

## About this project

This is a self-initiated sample project, not client work. There is no company, product or sales result behind it, and the audience is an assumption. The name has had no trademark check. The project was made with the help of an AI assistant (Claude).

Fonts: [Figtree](https://github.com/erikdkennedy/figtree) and [Vazirmatn](https://github.com/rastikerdar/vazirmatn), both under the SIL Open Font License. The licence texts are in `website/fonts/`.
