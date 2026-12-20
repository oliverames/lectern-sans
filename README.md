<p align="center">
  <img src="assets/icon.png" width="80" height="80" alt="Lectern Sans">
</p>

<h1 align="center">Lectern Sans</h1>

<p align="center">
  <strong>A free, embeddable typeface that reads like the classic iPod interface</strong>
</p>

<p align="center">
  <code>3 fonts</code> &bull;
  <code>2,478 glyphs</code> &bull;
  <code>SIL OFL 1.1</code>
</p>

<p align="center">
  <a href="https://github.com/oliverames/lectern-sans/releases/latest">
    <img src="https://img.shields.io/github/v/release/oliverames/lectern-sans?style=flat-square&color=f5a542" alt="Latest release">
  </a>
  <a href="OFL.txt">
    <img src="https://img.shields.io/badge/license-OFL_1.1-f5a542?style=flat-square" alt="License">
  </a>
  <a href="https://www.buymeacoffee.com/oliverames">
    <img src="https://img.shields.io/badge/Buy_Me_a_Coffee-support-f5a542?style=flat-square&logo=buy-me-a-coffee&logoColor=white" alt="Buy Me a Coffee">
  </a>
</p>

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/comparison-dark.png">
    <img src="assets/comparison-light.png" width="800" alt="Three lines of text set in the iPod's original bitmap font, and the same three lines set in Lectern Sans UI at the same size">
  </picture>
</p>

Lectern Sans is a set of three free fonts that set text the way the iPod's menus did. They're assembled from open-licensed typefaces, so you can bundle them in a free or paid app without paying anyone or asking permission, as long as the license text goes along with them.

| Font | Use it for |
|------|------------|
| **Lectern Sans UI** | Menu and list text. Every character has the iPod's exact width and position, so a line comes out the same length as it did on the iPod. |
| **Lectern Sans UI 16** | The older, smaller look of the iPod photo. It's the same idea, fitted to that iPod's 16-pixel menu text. |
| **Lectern Sans** | Headlines and anything large. It has the same letter shapes with natural spacing and kerning. |

## Why this exists

I wanted the look of the 2005 iPod's interface in an app I could sell, and none of the obvious routes were open to me.

The original typeface, Podium Sans, is a small bitmap font that Apple shipped in the iPod's firmware, so it's Apple's artwork and it isn't mine to redistribute. The one reconstruction I found online has no license and describes itself as a modified Myriad, which is Adobe's commercial font. Tracing a copy for myself would have left me in a legal grey area that I didn't want sitting inside a paid app.

So I built the closest thing I could out of fonts that are already free. I scored open-licensed typefaces against the real iPod bitmaps, pixel by pixel at the iPod's own size, and Source Sans 3 at weight 600 came out closest overall. Then I went character by character, through every weight of each font, and kept whichever one matched best.

## How close is it?

I measure the difference as the share of the iPod's ink that a font puts in the wrong place, at 18 pixels, which is the size of the iPod's menu text. Zero would be a pixel-perfect copy.

| | Each character on its own | Whole lines of text |
|---|---|---|
| Lectern Sans 1.0 | 25% | about 100% |
| Lectern Sans UI 1.1 | 11% | 13% |
| Lectern Sans UI 16, against the iPod photo at 16 pixels | 10% | 11% |

The whole-line number was so high for 1.0 because its spacing drifted, and by the end of a line the letters were sitting in the wrong places. In 1.1 the eight test lines I use come out at exactly the iPod's width, and three more lines with accents, curly quotes, Greek and Cyrillic do too.

It still isn't a replica. The asterisk, semicolon, @ and the tail of the y are the furthest off, and you'll see small differences in curves at large sizes. Getting closer than this would mean redrawing letters by hand against Apple's bitmaps, and that's the line I didn't want to cross.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/specimen-dark.png">
    <img src="assets/specimen-light.png" width="720" alt="Lectern Sans specimen">
  </picture>
</p>

## Used in

Lectern Sans is included in [PodTunes](https://apps.apple.com/app/id6840256769), an iPhone app. You can read more about the app at [podtunesapp.com](https://www.podtunesapp.com/).

## Install

Download `LecternSans-Semibold.ttf`, `LecternSansUI-Semibold.ttf` and `LecternSansUI16-Semibold.ttf` from the [latest release](https://github.com/oliverames/lectern-sans/releases/latest), double-click each one, and choose Install in Font Book. They show up in font menus as Lectern Sans, Lectern Sans UI and Lectern Sans UI 16.

## Use it in an iOS app

1. Add the font files to your app target.
2. List them under `UIAppFonts` ("Fonts provided by application") in `Info.plist`.
3. Reference each one by its PostScript name: `LecternSansUI-Semibold`, `LecternSansUI16-Semibold` or `LecternSans-Semibold`.

```swift
Text("Now Playing")
    .font(.custom("LecternSansUI-Semibold", size: 18))
```

Then copy the contents of [OFL.txt](OFL.txt) into your app's acknowledgements screen, because the license asks that its text travel with the font.

### Getting the iPod look

- Lectern Sans UI matches the iPod pixel for pixel in width at 18 pixels, and at multiples of it. On a 2x or 3x screen that's 18 points. Other sizes still look right, but the widths won't land on whole pixels.
- Lectern Sans UI 16 does the same at 16 pixels, for the iPod photo's look. Use each UI font at its own size, because their widths differ.
- The iPod had no kerning and no ligatures, so the UI fonts have neither. Leave tracking at zero.
- Put text on whole-pixel positions. The half-pixel drop that the iPod's own text had is already built into the UI font.
- Switch to Lectern Sans above about 30 points, because the iPod's whole-pixel spacing starts to look uneven when it's blown up.

## Where every piece comes from

All the letter shapes come from five typefaces published under the SIL Open Font License. No outline in either font was traced or drawn from Apple's bitmaps.

| Source | License | What it supplies |
|--------|---------|------------------|
| [Source Sans 3](https://github.com/adobe-fonts/source-sans) (Adobe) | OFL 1.1 | The base font at weight 600, plus other weights from 550 to 700 for 47 characters |
| [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic) (The Noto Project Authors) | OFL 1.1 | 54 characters |
| [Open Sans](https://github.com/googlefonts/opensans) (The Open Sans Project Authors) | OFL 1.1 | 60 characters |
| [PT Sans](https://github.com/google/fonts/tree/main/ofl/ptsans) (ParaType) | OFL 1.1 | 21 characters |
| [Fira Sans](https://github.com/google/fonts/tree/main/ofl/firasans) (The Mozilla Foundation and Telefonica) | OFL 1.1 | 29 characters |

The fit covers every character the iPod's font has that Lectern Sans also has, which includes accented Latin, Greek, Cyrillic, curly quotes, dashes and currency signs. 440 characters are changed from plain Source Sans 3, 85 of them among the 94 printable ASCII characters. Each change is a different source font or weight, a width adjustment of up to 10%, a height adjustment of up to 5%, or, for symbols like + and =, a new size and position. The full list is in [build/plan.json](build/plan.json). Accented letters follow their base letter, which brings the total to 927 reshaped glyphs. Swapped letters keep Source Sans 3's own side spacing in Lectern Sans, so it still reads evenly at large sizes.

The reference I measured against is the 18-pixel Podium Sans bitmap inside Apple's iPod firmware 1.3 for the fifth-generation iPod, which I downloaded from Apple's own servers. That firmware holds Podium Sans at this one size and in this one weight, so there's no bold or second size to match. Two kinds of numbers in this project come from that file:

- Advance widths: Lectern Sans UI gives 847 characters the same width, in whole pixels, that the iPod gave them. They're listed in [build/metrics.json](build/metrics.json).
- Left bearings: for 846 characters, the UI font places each shape where it best overlaps the iPod's.

Lectern Sans UI 16 is fitted the same way against the 16-pixel Podium Sans bitmap from the iPod photo's firmware 1.2.1. I got that file from an archive of old Apple system fonts, not from Apple directly. It only covers the 95 ASCII characters, so that's as far as the 16-pixel widths and positions go, and its shapes are listed in [build/plan-16.json](build/plan-16.json) and its widths in [build/metrics-16.json](build/metrics-16.json).

Widths and positions are measurements. They're the only thing here that comes from Apple's font, and I've listed them so you can decide for yourself whether you're comfortable with that. If you aren't, use Lectern Sans, which only uses the iPod's average letter width to set its overall spacing.

Apple's firmware, the bitmaps and the reconstruction I compared against aren't in this repository. The two iPod lines in the image at the top are a rendering of the original at its real size, shown for comparison in the same way a screenshot would be.

## Build it yourself

One script builds all three fonts from the five source fonts, which you can get from [Google Fonts](https://github.com/google/fonts/tree/main/ofl).

```bash
pip install fonttools
```

```bash
python build/build.py path/to/source-fonts fonts
```

The script's header lists the exact files it expects. If you publish a modified copy, give it a new name that doesn't include "Source", "PT Sans" or "ParaType", because the license reserves those names.

## What changed in 1.1

- Measured against the fifth-generation iPod's 18-pixel bitmaps. 1.0 was measured against the iPod photo's smaller 16-pixel ones.
- 440 characters reshaped, 85 of them ASCII, including the @, the M, the digits, quotation marks and maths symbols. Accented letters follow their base letter, for 927 reshaped glyphs in all.
- The fit reaches past ASCII to accented Latin, Greek, Cyrillic, curly quotes, dashes, the ellipsis, the bullet and currency signs.
- Each character is picked from every weight of the source fonts between 500 and 700, with its width and height adjusted separately.
- Maths symbols such as + < = > and ~ are larger and sit lower, where the iPod drew them.
- Added Lectern Sans UI, with the iPod's exact width for 847 characters, fitted positions for 846, and no kerning or ligatures.
- Lectern Sans UI is built at 1,008 units per em, so every width is a whole number of pixels at 18 pixels, and it carries the iPod's half-pixel baseline drop.
- Added Lectern Sans UI 16, fitted to the iPod photo's 16-pixel menu text, with exact widths and positions for the 95 ASCII characters.
- All three fonts are about 1% larger than 1.0, so capitals are exactly as tall as the iPod's at 18 pixels.
- Lectern Sans keeps Source Sans 3's kerning and side spacing, with its overall spacing set from the iPod's average letter width.
- `OFL.txt` now carries the copyright notices of all five source fonts, and the fonts' own copyright field does too.
- `build/build.py` replaces `build/derive.py` and builds all three fonts from the plan and metrics files beside it.
- New comparison image, refreshed specimens, and README sections on provenance and rendering.

## License

Lectern Sans is licensed under the [SIL Open Font License 1.1](OFL.txt), the same license as all five of its sources. You can use it, bundle it, modify it and share it, including in commercial products. You can't sell the font files on their own, and modified versions have to stay under the same license.

The copyright notices for each source font are at the top of [OFL.txt](OFL.txt). This project isn't affiliated with or endorsed by Apple, Adobe, Google, ParaType or Mozilla, and iPod is a trademark of Apple Inc. I'm not a lawyer, so read the license yourself before you ship.

---

<p align="center">
  <a href="https://www.buymeacoffee.com/oliverames">
    <img src="https://img.shields.io/badge/Buy_Me_a_Coffee-support-f5a542?style=for-the-badge&logo=buy-me-a-coffee&logoColor=white" alt="Buy Me a Coffee">
  </a>
</p>

<p align="center">
  <sub>
    Built by <a href="https://ames.consulting">Oliver Ames</a> in Vermont
    &bull; <a href="https://github.com/oliverames">GitHub</a>
    &bull; <a href="https://linkedin.com/in/oliverames">LinkedIn</a>
    &bull; <a href="https://bsky.app/profile/oliverames.bsky.social">Bluesky</a>
  </sub>
</p>
