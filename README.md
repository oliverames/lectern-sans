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
| **Lectern Sans UI** | Menu and list text. 835 characters have the iPod's exact width, including all of ASCII, and they're placed to line up with the iPod's as closely as possible, so a line comes out the same length as it did on the iPod. |
| **Lectern Sans UI 16** | The older, smaller look of the iPod photo. It's the same idea, fitted to that iPod's 16-pixel menu text. |
| **Lectern Sans** | Headlines and anything large. It has nearly the same letter shapes, with a few adjusted for large sizes, and natural spacing and kerning. |

## Why this exists

I wanted the look of the 2005 iPod's interface in an app I could sell, and none of the obvious routes were open to me.

The original typeface, Podium Sans, is a small bitmap font that Apple shipped in the iPod's firmware, so it's Apple's artwork and it isn't mine to redistribute. The one reconstruction I found online has no license and describes itself as a modified Myriad, which is Adobe's commercial font. Tracing a copy for myself would have left me in a legal grey area that I didn't want sitting inside a paid app.

So I built the closest thing I could out of fonts that are already free. I scored open-licensed typefaces against the real iPod bitmaps, pixel by pixel at the iPod's own size, and Source Sans 3 at weight 600 came out closest overall. Then I went character by character, through a range of weights and widths of each font, and kept whichever one matched best while still looking even next to its neighbors.

## How close is it?

I measure the difference as the share of the iPod's ink that a font puts in the wrong place, at 18 pixels, which is the size of the iPod's menu text. Zero would be a pixel-perfect copy.

| | Each character on its own | Whole lines of text |
|---|---|---|
| Lectern Sans UI 1.1 | 14% | 12% |
| Lectern Sans UI 1.2 | 7% | 7% |
| Lectern Sans UI 16 1.1, against the iPod photo at 16 pixels | 12% | 11% |
| Lectern Sans UI 16 1.2 | 7% | 7% |

These figures cover the 94 printable ASCII characters. Accented letters are further off, at about 13% on average for the Latin ones in Lectern Sans UI, down from 22% in 1.1.

I measured both versions again for this table with a stricter method than the one I used for 1.1, so the 1.1 numbers don't match the ones I published with it. The gaps between letters improved the most. I compared all 1,352 pairs of a letter followed by a lowercase letter at 18 pixels, and 210 of them were off by more than 0.35 of a pixel in 1.1. In 1.2 it's 8. In Lectern Sans UI 16 it went from 100 to 29.

It still isn't a replica. In Lectern Sans UI the %, @, 6 and ^ are the furthest off among the ASCII characters, and in Lectern Sans UI 16 it's the @, %, * and 6. Many accented letters and symbols outside ASCII are further off than those. You'll also see small differences in curves at large sizes. Some of what's left is the iPod rounding its letters to whole pixels, and copying that would make the letters look uneven on a modern screen. Getting much closer than this would mean redrawing letters by hand against Apple's bitmaps, and that's the line I didn't want to cross.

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

- Lectern Sans UI matches the iPod pixel for pixel in width at 18 pixels, and at multiples of it. On a 2x or 3x screen that's 18 points. At sizes like 17 or 20 points the letter widths aren't whole pixels. When I rendered them on a Mac, letters were nudged to the nearest pixel and the gaps came out slightly uneven, and I'd expect the same on iOS. Use `.custom(_:fixedSize:)` if you don't want Dynamic Type to change the size.
- Lectern Sans UI 16 does the same at 16 pixels, for the iPod photo's look. Use each UI font at its own size, because their widths differ.
- The iPod had no kerning and no ligatures, so the UI fonts have neither. Leave tracking at zero.
- The iPod set its lines 19 pixels apart at 18 pixels. The font's own line height is larger, so set the line spacing yourself if you want to match it.
- Put text on whole-pixel positions. The half-pixel drop that the iPod's own text had is already built into the UI font.
- Switch to Lectern Sans above about 30 points, because the iPod's whole-pixel spacing starts to look uneven when it's blown up.

## Where every piece comes from

All the letter shapes come from ten typefaces published under the SIL Open Font License. No outline in any of the fonts was traced or drawn from Apple's bitmaps.

| Source | License | What it supplies |
|--------|---------|------------------|
| [Source Sans 3](https://github.com/adobe-fonts/source-sans) (Adobe) | OFL 1.1 | The base font at weight 600, plus 174 characters fitted one by one, most at other weights |
| [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic) (The Noto Project Authors) | OFL 1.1 | 109 characters |
| [Open Sans](https://github.com/googlefonts/opensans) (The Open Sans Project Authors) | OFL 1.1 | 72 characters |
| [PT Sans](https://github.com/google/fonts/tree/main/ofl/ptsans) (ParaType) | OFL 1.1 | 11 characters |
| [Fira Sans](https://github.com/google/fonts/tree/main/ofl/firasans) (The Mozilla Foundation and Telefonica) | OFL 1.1 | 9 characters |
| [Hind](https://github.com/google/fonts/tree/main/ofl/hind) (Indian Type Foundry) | OFL 1.1 | 4 characters |
| [Mukta](https://github.com/google/fonts/tree/main/ofl/mukta) (Ek Type) | OFL 1.1 | 4 characters |
| [Cabin](https://github.com/impallari/Cabin) (The Cabin Project Authors) | OFL 1.1 | 3 characters |
| [Commissioner](https://github.com/kosbarts/Commissioner) (The Commissioner Project Authors) | OFL 1.1 | 3 characters |
| [Carlito](https://github.com/googlefonts/carlito) (The Carlito Project Authors) | OFL 1.1 | 2 characters, in Lectern Sans UI 16 only |

Those counts are for Lectern Sans UI. Lectern Sans is the same except that its k comes from Noto Sans, and Lectern Sans UI 16 has its own list for the 94 printable ASCII characters. The fit covers the accented Latin, Greek, Cyrillic, curly quotes, dashes and currency signs that the iPod's font shares with Lectern Sans. 405 characters have an entry of their own, including every printable ASCII character. Each entry names a source font and weight and adjusts its width and height, and symbols like + and = get a new size and position too. The full list is in [build/plan.json](build/plan.json). Accented letters follow their base letter, which brings the total to 1,047 reshaped glyphs. Swapped letters keep Source Sans 3's own side spacing in Lectern Sans, with a little added where they were too tight.

The reference I measured against is the 18-pixel Podium Sans bitmap inside Apple's iPod firmware 1.3 for the fifth-generation iPod, which I downloaded from Apple's own servers. That firmware holds Podium Sans at this one size and in this one weight, so there's no bold or second size to match. Two kinds of numbers in this project come from that file:

- Advance widths: Lectern Sans UI gives 835 characters the same width, in whole pixels, that the iPod gave them. They're listed in [build/metrics.json](build/metrics.json). I changed two things on purpose. iOS puts a narrow space before AM and PM, and the iPod's font gives that character no width at all, so I made it as wide as a normal space. I also gave 16 combining accents no width, so they sit over the letter before them.
- Positions: the same file lists where each shape sits so it best overlaps the iPod's, along with the size of the accents on capitals, which the iPod drew small.

Lectern Sans UI 16 is fitted the same way against the 16-pixel Podium Sans bitmap from the iPod photo's firmware 1.2.1. I got that file from an archive of old Apple system fonts, not from Apple directly. It only covers the 95 ASCII characters, so that's as far as the 16-pixel widths and positions go, and its shapes are listed in [build/plan-16.json](build/plan-16.json) and its widths in [build/metrics-16.json](build/metrics-16.json).

Widths and positions are measurements. They're the only thing here that comes from Apple's font, and I've listed them so you can decide for yourself whether you're comfortable with that. If you aren't, use Lectern Sans, which takes much less from it: the iPod's average letter width to set its overall spacing, the width of its word space, and the width and positions of its digits.

Apple's firmware, the bitmaps and the reconstruction I compared against aren't in this repository. The three iPod lines in the image at the top are a rendering of the original at its real size, shown for comparison in the same way a screenshot would be.

## Build it yourself

One script builds all three fonts from the ten source fonts, which you can get from [Google Fonts](https://github.com/google/fonts/tree/main/ofl).

```bash
pip install fonttools
```

```bash
python build/build.py path/to/source-fonts fonts
```

The script's header lists the exact files it expects. If you publish a modified copy, give it a new name that doesn't include "Source", "PT Sans", "PT Serif", "ParaType" or "Carlito", because the license reserves those names.

## What changed in 1.2

- Letter spacing is much closer to the iPod's in the two UI fonts. Pairs like "ck" no longer run together, and there's no need to add tracking.
- Lowercase stem widths are more even. In Lectern Sans and Lectern Sans UI the k doesn't look as thin next to a c anymore, and in Lectern Sans UI 16 it doesn't look too heavy.
- Every printable ASCII character was fitted again, and five more open-licensed fonts are in the mix: Hind, Mukta, Cabin and Commissioner, plus Carlito in Lectern Sans UI 16 only.
- Lowercase letters with tall stems are closer to the same height, and so are the digits.
- Accents on capitals are smaller in the two UI fonts, closer to how the iPod drew them.
- The space before AM and PM in times that iOS formats now shows up in Lectern Sans UI.
- Every character in the UI fonts is a whole number of pixels wide, including the ones the iPod never had.
- In Lectern Sans, all ten digits are the same width, so a clock doesn't shift as it counts, and word spaces match the iPod's.
- Combining accents sit over their letters in all three fonts.

The [1.2 release notes](https://github.com/oliverames/lectern-sans/releases/tag/v1.2.0) have the full list, along with what to check if you're updating from 1.1.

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

Lectern Sans is licensed under the [SIL Open Font License 1.1](OFL.txt), the same license as all ten of its sources. You can use it, bundle it, modify it and share it, including in commercial products. You can't sell the font files on their own, and modified versions have to stay under the same license.

The copyright notices for each source font are at the top of [OFL.txt](OFL.txt). This project isn't affiliated with or endorsed by Apple or the makers of any of the source fonts, and iPod is a trademark of Apple Inc. I'm not a lawyer, so read the license yourself before you ship.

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
