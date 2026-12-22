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
| **Lectern Sans UI** | Menu and list text. The letters are the iPod's size and weight and are spaced evenly for today's sharper screens, and a menu item comes out about as long as it did on the iPod, within about three pixels in the ones I checked. |
| **Lectern Sans UI 16** | The older, smaller look of the iPod photo. It's the same idea, fitted to that iPod's 16-pixel menu text. |
| **Lectern Sans** | Headlines and anything large. It has nearly the same letter shapes, with a few adjusted for large sizes, along with kerning. |

## Why this exists

I wanted the look of the 2005 iPod's interface in an app I could sell, and none of the obvious routes were open to me.

The original typeface, Podium Sans, is a small bitmap font that Apple shipped in the iPod's firmware, so it's Apple's artwork and it isn't mine to redistribute. The one reconstruction I found online has no license and describes itself as a modified Myriad, which is Adobe's commercial font. Tracing a copy for myself would have left me in a legal grey area that I didn't want sitting inside a paid app.

So I built the closest thing I could out of fonts that are already free. I scored open-licensed typefaces against the real iPod bitmaps, pixel by pixel at the iPod's own size, and Source Sans 3 at weight 600 came out closest overall. Then I went character by character, through a range of weights and widths of each font, and kept whichever one matched best while still looking even next to its neighbors.

## How close is it?

I measure the letter shapes as the share of the iPod's ink that a font puts in the wrong place, at 18 pixels, which is the size of the iPod's menu text, or at 16 pixels for Lectern Sans UI 16. Each character is lined up with the iPod's before I compare them, and zero would be a pixel-perfect copy.

| | 1.1 | 1.2 | 1.3 |
|---|---|---|---|
| Lectern Sans UI | 13% | 7% | 7% |
| Lectern Sans UI 16, against the iPod photo | 11% | 7% | 7% |

These figures cover the 94 printable ASCII characters. Many accented letters and symbols outside ASCII are further off. Among the ASCII characters, the capital R, @ and % are the furthest off in both fonts.

I stopped copying the iPod's letter spacing in 1.3. The iPod gave every letter a width in whole pixels, so some gaps came out wider than others, and at 18 pixels you couldn't really tell. 1.2 copied those gaps almost exactly, and in an app that drew the font at more than three times that size, the unevenness was easy to see: the two t's in "Settings" nearly touched, and the c in "Backlight" sat closer to the k than to the a.

Now I space the letters so the white between them looks the same all the way along a word. I measured that space in six open-licensed fonts, for pairs of lowercase letters, pairs of capitals and a capital followed by a lowercase letter, and took the average as the target. Then I worked out the space on each side of each letter that comes closest to it without letting any two letters from A to Z touch. This is how far a typical pair of lowercase letters is from that target, in pixels with the text at 18 pixels, and pairs that turn up more often in English count for more:

| | 1.2 | 1.3 |
|---|---|---|
| Lectern Sans UI | 0.38 | 0.10 |
| Lectern Sans UI 16 | 0.31 | 0.16 |
| Lectern Sans | 0.21 | 0.10 |

It isn't a replica, and you'll see small differences in curves at large sizes. Getting much closer would mean redrawing letters by hand against Apple's bitmaps, and that's the line I didn't want to cross. If you do want the iPod's exact letter widths, [version 1.2](https://github.com/oliverames/lectern-sans/releases/tag/v1.2.0) has them.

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

- Use Lectern Sans UI at 18 points or a multiple of it. At that size every letter starts exactly on a screen pixel on a 3x iPhone. At other sizes, and on most 2x screens, letters can land between pixels. When I rendered text that way on a Mac, each letter was nudged to the nearest pixel and the gaps varied a little, and I'd expect the same on iOS. Use `.custom(_:fixedSize:)` if you don't want Dynamic Type to change the size.
- Lectern Sans UI 16 does the same at 16 points, for the iPod photo's look. Use each UI font at its own size, because their widths differ.
- The iPod had no kerning and no ligatures, so the UI fonts have neither. Leave tracking at zero.
- The iPod set its lines 19 pixels apart at 18 pixels. The font's own line height is larger, so set the line spacing yourself if you want to match it.
- Put text on whole-pixel positions. The half-pixel drop that the iPod's own text had is already built into the UI font.
- Switch to Lectern Sans for headlines, because it has kerning and the UI fonts don't.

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

Those counts are for Lectern Sans UI. Lectern Sans is the same except that its k comes from Noto Sans, and Lectern Sans UI 16 has its own list for the 94 printable ASCII characters. The fit covers the accented Latin, Greek, Cyrillic, curly quotes, dashes and currency signs that the iPod's font shares with Lectern Sans. 405 characters have an entry of their own, including every printable ASCII character. Each entry names a source font and weight and adjusts its width and height, and symbols like + and = get a new size and position too. The full list is in [build/plan.json](build/plan.json). Accented letters follow their base letter, which brings the total to 1,047 reshaped glyphs. In Lectern Sans, the letters start from Source Sans 3's side spacing, and then A to Z, a to z and their accented forms are adjusted one by one so that letters from different fonts sit evenly together.

The reference I measured against is the 18-pixel Podium Sans bitmap inside Apple's iPod firmware 1.3 for the fifth-generation iPod, which I downloaded from Apple's own servers. That firmware holds Podium Sans at this one size and in this one weight, so there's no bold or second size to match. Two kinds of numbers in this project come from that file:

- Widths: in Lectern Sans UI, the digits, punctuation, symbols and word space that the iPod had keep its widths, apart from ∆, which shares its shape with the Greek Delta. So do 190 of the 672 letters the two fonts share. The other 482 have widths of their own as of 1.3, and the average is set so that a line of text stays about as long as the iPod's. They're listed in [build/metrics.json](build/metrics.json), except for Ĳ and ŉ, which are put together from other letters. I changed two things on purpose in 1.2. iOS puts a narrow space before AM and PM, and the iPod's font gives that character no width at all, so I made it as wide as a normal space. I also gave 16 combining accents no width, so they sit over the letter before them.
- Positions: the same file lists where each shape sits within its width. For digits, punctuation and symbols that's where it best overlaps the iPod's, and for letters it's where the spacing comes out even. It also has the size of the accents on capitals, which the iPod drew small.

Lectern Sans UI 16 is fitted the same way against the 16-pixel Podium Sans bitmap from the iPod photo's firmware 1.2.1. I got that file from an archive of old Apple system fonts, not from Apple directly. It only covers the 95 ASCII characters, so that's as far as the 16-pixel measurements go. Its ASCII digits, punctuation and symbols keep the iPod photo's widths, and 36 of the 52 letters have new ones. Its shapes are listed in [build/plan-16.json](build/plan-16.json) and its widths in [build/metrics-16.json](build/metrics-16.json).

The widths and positions I took from the iPod are measurements. They're the only thing here that comes from Apple's font, and I've listed them so you can decide for yourself whether you're comfortable with that. If you aren't, use Lectern Sans, which takes much less from it: an overall spacing that started from the iPod's average letter width, the width of its word space, and the width and positions of its digits.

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

## What changed in 1.3

- Letters are spaced much more evenly in all three fonts, and pairs like "tt" have more room. In Lectern Sans UI, so do "uf" and "ck", and pairs that were too far apart, like "ee" and "ed", are closer together.
- No two letters from A to Z touch anymore, in any of the fonts. A few pairs, like "Rx" and "ry", did in the UI fonts, and Lectern Sans joined "ff" and "ft" into ligatures. It has no ligatures now, so "ff" and "ft" are spaced like any other letters.
- The UI fonts no longer copy the iPod's whole-pixel letter widths. Most letters have a new width, so check any layout that depends on an exact one. Digits, ASCII punctuation and spaces between words are the same as in 1.2. Some symbols outside ASCII changed by a third of a pixel, including the curly quotes and bullet in Lectern Sans UI 16.
- The capital R is narrower, and the lowercase s is a little wider because it looked small in words like "Reset". The v is slightly narrower.
- Lowercase letters are closer to one weight. In Lectern Sans UI, the e was lighter than the letters around it, and the b, d, p and q were heavier.
- Capitals line up at the same height, and so do lowercase letters without tall stems. B, D, P and R stood up to half a pixel taller than H in Lectern Sans UI.
- Accented letters in the UI fonts are at least as wide as their plain letter. Some, like é, were a pixel narrower than e.

## What changed in 1.2

- Letter spacing is much closer to the iPod's in the two UI fonts. Pairs like "ck" no longer run together, and there's no need to add tracking.
- Lowercase stem widths are more even. In Lectern Sans and Lectern Sans UI the k doesn't look as thin next to a c anymore, and in Lectern Sans UI 16 it doesn't look too heavy.
- Every printable ASCII character was fitted again, and five more open-licensed fonts are in the mix: Hind, Mukta, Cabin and Commissioner, plus Carlito in Lectern Sans UI 16 only.
- Lowercase letters with tall stems are closer to the same height, and so are the digits.
- Accents on capitals are smaller in the two UI fonts, closer to how the iPod drew them.
- The space before AM and PM in times that iOS formats now shows up in Lectern Sans UI.
- Every character in the UI fonts became a whole number of pixels wide, including the ones the iPod never had. That changed again in 1.3.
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
- Lectern Sans UI was built at 1,008 units per em, so every width was a whole number of pixels at 18 pixels, and it carries the iPod's half-pixel baseline drop.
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
