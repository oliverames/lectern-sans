#!/usr/bin/env python3
"""Build Lectern Sans, Lectern Sans UI and Lectern Sans UI 16 from open-licensed fonts.

    python build/build.py SOURCES_DIR OUT_DIR

SOURCES_DIR must hold these files from https://github.com/google/fonts (all SIL OFL 1.1):
    SourceSans3[wght].ttf  NotoSans[wdth,wght].ttf  OpenSans[wdth,wght].ttf
    PT_Sans-Web-Bold.ttf   PT_Sans-Web-Regular.ttf   FiraSans-SemiBold.ttf
    Cabin[wdth,wght].ttf   Commissioner[FLAR,VOLM,slnt,wght].ttf   Carlito-Bold.ttf
    Hind-SemiBold.ttf      Hind-Bold.ttf   Mukta-SemiBold.ttf   Mukta-Bold.ttf

plan.json      per character: donor font, size, width, height and vertical shift ('else' is the donor for accented
               letters that the first one doesn't have)
               (dy is in pixels at 18 px per em, in plan-16.json too)
metrics.json   advance widths (pixels at 18 px per em, on a grid of thirds) and left bearings for Lectern Sans UI, how
               far an accented letter's body sits from its plain letter's position, the size of the accents on capitals,
               and for Lectern Sans the overall tracking and the room to add on each side of a letter (font units)
plan-16.json, metrics-16.json   the ASCII characters again for Lectern Sans UI 16, fitted at 16 px per em
"""
import json, math, sys, unicodedata, os, re
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = sys.argv[1], sys.argv[2]
def load(name):
    return json.load(open(os.path.join(HERE, name), encoding='utf-8'))

PLAN, METRICS = load('plan.json'), load('metrics.json')
PLAN16, METRICS16 = {**PLAN, **load('plan-16.json')}, load('metrics-16.json')
VERSION = '1.300'
GRID = 3                            # the UI fonts' widths are whole thirds of a pixel: whole screen pixels at 18 (or 16) points on a 3x display
PX = 1000 / 18                      # font units per pixel at the reference size
CAP_SCALE = 670.6 / 654             # Source Sans capitals (654 units) -> 12.07 px at 18 px per em
COPYRIGHT = ('© 2023 Adobe (http://www.adobe.com/), with Reserved Font Name ‘Source’. '
             'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/latin-greek-cyrillic). '
             'Copyright 2020 The Open Sans Project Authors (https://github.com/googlefonts/opensans). '
             'Copyright (c) 2010, ParaType Ltd. (http://www.paratype.com/public), with Reserved Font Names "PT Sans", "PT Serif" and "ParaType". '
             'Digitized data copyright 2012-2016, The Mozilla Foundation and Telefonica S.A. '
             'Copyright (c) 2014 Indian Type Foundry. Copyright (c) 2014, Girish Dalvi, Ek Type. '
             'Copyright 2018 The Cabin Project Authors (https://github.com/impallari/Cabin). '
             'Copyright 2019 The Commissioner Project Authors (https://github.com/kosbarts/Commissioner). '
             'Copyright 2013 The Carlito Project Authors (https://github.com/googlefonts/carlito), with Reserved Font Name "Carlito". '
             'Modifications copyright 2026 Oliver Ames.')

def var(name, **axes):
    return instantiateVariableFont(TTFont(os.path.join(SRC, name)), axes)

def static(name):
    return TTFont(os.path.join(SRC, name))

def base_font():
    tt = var('SourceSans3[wght].ttf', wght=600)
    scale_upem(tt, round(1000 * CAP_SCALE)); tt['head'].unitsPerEm = 1000
    for t in ('STAT', 'fvar', 'gvar', 'avar', 'HVAR', 'MVAR'):
        if t in tt: del tt[t]
    return tt

STATIC = {'pt': 'PT_Sans-Web-Bold', 'ptr': 'PT_Sans-Web-Regular', 'fira': 'FiraSans-SemiBold',
          'HindSemiBold': 'Hind-SemiBold', 'HindBold': 'Hind-Bold', 'MuktaSemiBold': 'Mukta-SemiBold',
          'MuktaBold': 'Mukta-Bold', 'CarlitoBold': 'Carlito-Bold'}
VARIABLE = {'s': 'SourceSans3[wght].ttf', 'n': 'NotoSans[wdth,wght].ttf', 'o': 'OpenSans[wdth,wght].ttf',
            'cabin': 'Cabin[wdth,wght].ttf', 'comm': 'Commissioner[FLAR,VOLM,slnt,wght].ttf'}
CACHE = {}

def donor_font(key):
    """s650 = Source Sans 3 at weight 650, n615-92 = Noto Sans at weight 615 and width 92, o = Open Sans, comm = Commissioner."""
    if key not in CACHE:
        if key in STATIC: CACHE[key] = static(STATIC[key] + '.ttf')
        else:
            family, wght, wdth = re.fullmatch(r'([a-z]+)(\d+)-?(\d*)', key).groups()
            axes = {a.axisTag: a.defaultValue for a in static(VARIABLE[family])['fvar'].axes}
            axes['wght'] = int(wght)
            if 'wdth' in axes: axes['wdth'] = int(wdth or 100)
            CACHE[key] = var(VARIABLE[family], **axes)
    return CACHE[key]

def base_letter(ch, plan):
    """The planned letter that an accented character is built on, or None."""
    d = unicodedata.normalize('NFD', ch)
    if len(d) > 1 and d[0] in plan and (plan[d[0]]['dy'] == 0 or d[0].isalpha()) and plan[d[0]]['scale'] == 1: return d[0]

def is_mark(code): return 0x300 <= code <= 0x36f      # combining marks keep the shape and anchors of the base font

def flatten(tt, origin):
    """Turn composites into plain outlines, so a letter and its mark move together."""
    glyf, gs = tt['glyf'], tt.getGlyphSet(); drawn = {}
    for name in tt.getGlyphOrder():
        if glyf[name].isComposite():
            rec = DecomposingRecordingPen(gs); gs[name].draw(rec); drawn[name] = TTGlyphPen(None); rec.replay(drawn[name])
    for name, pen in drawn.items(): glyf[name] = pen.glyph(); glyf[name].recalcBounds(glyf)
    cmap = tt.getBestCmap(); bars = cmap[0x2016]
    shift(tt, bars, tt['hmtx'][bars][1] - glyf[bars].xMin)
    for code, name in cmap.items():
        b = cmap.get(ord(unicodedata.normalize('NFD', chr(code))[0]))
        if name in drawn and name not in origin and b in origin: origin[name] = origin[b]

def bounds(tt):
    """Left bearings, x-height, cap height and clipping bounds, from the outlines as they ended up."""
    glyf, hm, o = tt['glyf'], tt['hmtx'], tt['OS/2']; inked = [n for n in tt.getGlyphOrder() if glyf[n].numberOfContours]
    for name in inked: glyf[name].recalcBounds(glyf); hm[name] = (hm[name][0], glyf[name].xMin)
    o.sxHeight, o.sCapHeight = glyf['x'].yMax, glyf['H'].yMax
    o.usWinAscent = max(o.usWinAscent, *(glyf[n].yMax for n in inked)); o.usWinDescent = max(o.usWinDescent, *(-glyf[n].yMin for n in inked))

def mix(tt, PLAN=PLAN):
    """Replace or reshape glyphs as plan.json says; accented letters follow their base letter."""
    glyf, hm, cmap = tt['glyf'], tt['hmtx'], tt.getBestCmap()
    cap = glyf['H'].yMax
    snapshot = base_font()          # untouched copy of the base, used as the 'self' donor
    loaded = {'self': snapshot}
    jobs = {}
    for ch, rule in sorted(PLAN.items()):
        if cmap.get(ord(ch)) not in {cmap.get(c) for c in jobs}: jobs[ord(ch)] = rule      # one rule per glyph, lowest code point first
    for code in cmap:
        letter = base_letter(chr(code), PLAN)
        if letter and code not in jobs and cmap[code] not in {cmap.get(c) for c in jobs}: jobs[code] = PLAN[letter]
    origin = {}                     # x of the donor's own origin after placement, so accents can follow their letter
    for code, rule in jobs.items():
        name = cmap.get(code)
        if name is None or is_mark(code): continue
        letter, main = base_letter(chr(code), PLAN), rule
        while rule:                 # 'else' is the next choice, for accented letters that the first donor doesn't have
            donor = loaded.get(rule['font']) or donor_font(rule['font']); dname = donor.getBestCmap().get(code)
            if dname: break
            rule = rule.get('else')
        if not rule: continue
        gs = donor.getGlyphSet()
        k = rule['scale'] * cap / donor['glyf']['H'].yMax
        rec = DecomposingRecordingPen(gs); gs[dname].draw(rec)
        pen = TTGlyphPen(None)
        rec.replay(TransformPen(pen, (k * rule['sx'], 0, 0, k * rule.get('sy', 1), 0, rule['dy'] * PX)))
        glyf[name] = g = pen.glyph(); g.recalcBounds(glyf)
        raw = getattr(g, 'xMin', 0)
        old = snapshot['glyf'][name]; adv, lsb = snapshot['hmtx'][name]
        if g.numberOfContours > 0 and getattr(old, 'xMax', None) is not None and rule['scale'] == 1:
            # keep the base font's side bearings, so its spacing rhythm and kerning still fit the new shape
            g.coordinates.translate((old.xMin - g.xMin, 0)); g.recalcBounds(glyf)
            hm[name] = (g.xMax + (adv - old.xMax) if adv else 0, g.xMin)      # combining marks stay zero-width
        else:
            hm[name] = (round(donor['hmtx'][dname][0] * k * rule['sx']), getattr(g, 'xMin', 0))
        origin[name] = getattr(g, 'xMin', 0) - raw
        b = cmap.get(ord(letter)) if letter and main == PLAN[letter] else None
        if b and b != name and b in origin:                    # an accented letter stands where its plain letter does
            if rule is not main:
                def left(q):
                    d = donor_font(q['font']) if q['font'] != 'self' else snapshot
                    return d['glyf'][d.getBestCmap()[ord(letter)]].xMin * q['scale'] * q['sx'] * cap / d['glyf']['H'].yMax
                origin[name] += round(left(rule) - left(main))
            g.coordinates.translate((origin[b] - origin[name], 0)); g.recalcBounds(glyf)
            origin[name] = origin[b]; wide = hm[b][0] + adv - snapshot['hmtx'][b][0]
            if chr(code) == 'ľ' or '\u031b' in unicodedata.normalize('NFD', chr(code)) or ('\u0370' <= letter <= '\u03ff' and letter.isupper()):
                wide = max(wide, g.xMax + adv - old.xMax)      # horns, side carons and Greek breathings need their own room
            hm[name] = (wide, g.xMin)
    return origin

def shift(tt, name, dx):
    g = tt['glyf'][name]
    if g.numberOfContours > 0 and dx:
        g.coordinates.translate((dx, 0)); g.recalcBounds(tt['glyf'])

def names(tt, family):
    nm = tt['name']; ps = family.replace(' ', '')
    for rec in list(nm.names):
        if rec.nameID in (0, 1, 2, 3, 4, 5, 6, 10, 16, 17, 21, 22, 25): nm.removeNames(nameID=rec.nameID)
    for nid, val in ((0, COPYRIGHT), (1, family + ' Semibold'), (2, 'Regular'), (3, f'{family} Semibold {VERSION}'),
                     (4, family + ' Semibold'), (5, 'Version ' + VERSION), (6, ps + '-Semibold'),
                     (10, 'An open-licensed lookalike of the bitmap font on the fifth-generation iPod. Not affiliated with Apple or with the makers of the fonts it is built from.'), (16, family), (17, 'Semibold')):
        nm.setName(val, nid, 3, 1, 0x409); nm.setName(val, nid, 1, 0, 0)
    tt['OS/2'].usWeightClass = 600; tt['head'].fontRevision = float(VERSION)

def drop_features(tt, tag, drop):
    tb = tt[tag].table; idx = {i for i, fr in enumerate(tb.FeatureList.FeatureRecord) if fr.FeatureTag in drop}
    for sr in tb.ScriptList.ScriptRecord:
        for ls in [sr.Script.DefaultLangSys] + [l.LangSys for l in sr.Script.LangSysRecord]:
            if ls is not None:
                ls.FeatureIndex = [i for i in ls.FeatureIndex if i not in idx]; ls.FeatureCount = len(ls.FeatureIndex)

def text_font():
    """Natural spacing and kerning, for large text."""
    # the taller B C D G P and lighter k of the 18 px bitmap are pixel rounding, and would look like mistakes at large sizes
    plan = {c: {**r, 'sy': 1} if c.isascii() and c.isupper() else r for c, r in PLAN.items()}
    plan['k'] = dict(font='n720-92', scale=1, sx=0.895, sy=0.994, dy=0)
    tt = base_font(); origin = mix(tt, plan); flatten(tt, origin); n = len(origin); hm = tt['hmtx']; cmap = tt.getBestCmap()
    drop_features(tt, 'GSUB', {'liga', 'dlig'})                    # ff and ft are spaced like any other letters
    parts = {'ł': 'l', 'ŧ': 't', 'Ŧ': 'T'}                         # letters that don't decompose to the one they are built on
    for char, (left, right) in METRICS['text_sides'].items():      # room to add or take away, so letters from different fonts sit evenly
        for name in {name for code, name in cmap.items() if unicodedata.normalize('NFD', parts.get(chr(code), chr(code)))[0] == char}:
            l, r = (left, right) if name == cmap[ord(char)] or char not in 'ij' else (max(0, left), max(0, right))      # accents wider than i need the room
            shift(tt, name, l); hm[name] = (hm[name][0] + l + r, 0)
    for ch, a, b in ('ŉ', None, 'n'), ('Ĳ', 'I', 'J'), ('ĳ', 'i', 'j'):
        left, right = METRICS['text_sides'][a][0] if a else 0, METRICS['text_sides'][b][1]
        shift(tt, cmap[ord(ch)], left); hm[cmap[ord(ch)]] = (hm[cmap[ord(ch)]][0] + left + right, 0)
    track = METRICS['text_tracking']
    for name in tt.getGlyphOrder():
        adv, lsb = hm[name]
        if adv >= 150:
            shift(tt, name, track // 2)
            hm[name] = (adv + track, getattr(tt['glyf'][name], 'xMin', lsb) if tt['glyf'][name].numberOfContours else lsb)
    for c in '0123456789':                   # one width for every digit, so a clock doesn't shift as it counts
        name = cmap[ord(c)]; shift(tt, name, METRICS['lsb'][c] - tt['glyf'][name].xMin); hm[name] = (round(METRICS['advance'][c] * PX), 0)
    for c in ' \u00a0\u202f': hm[cmap[ord(c)]] = (round(METRICS['advance'][' '] * PX), 0)
    bounds(tt); names(tt, 'Lectern Sans'); return tt, n, track

def fit_capital_marks(tt, marks, px):
    """Scale the accents on capitals about their base, by one size per accent: the iPod drew them small, to fit above the letter."""
    glyf, cmap = tt['glyf'], tt.getBestCmap()
    for code, name in cmap.items():
        d = unicodedata.normalize('NFD', chr(code))
        if len(d) != 2 or d[1] not in marks or not d[0].isupper(): continue
        g, top, (sx, sy, dy) = glyf[name], glyf[cmap[ord(d[0])]].yMax, marks[d[1]]
        starts = [0] + [e + 1 for e in g.endPtsOfContours]
        above = [i for a, b in zip(starts, starts[1:]) if min(y for _, y in g.coordinates[a:b]) > top for i in range(a, b)]
        if not above: continue
        xs, base = [g.coordinates[i][0] for i in above], min(g.coordinates[i][1] for i in above); mid = (min(xs) + max(xs)) / 2
        for i in above:
            x, y = g.coordinates[i]; g.coordinates[i] = (round(mid + (x - mid) * sx), round(base + (y - base) * sy + dy * px))
        g.recalcBounds(glyf)

def fill_16():
    """The iPod photo's font is ASCII only, so other characters take their 18 px width and place, scaled."""
    grid = lambda px: round(px * 16 / 18 * GRID) / GRID
    a, wide, lsb = dict(METRICS16['advance']), METRICS['advance'], dict(METRICS16['lsb'])
    for ch, px in wide.items():
        if ch in a: continue
        b = base_letter(ch, PLAN16)
        if b in a: a[ch] = a[b] + max(0, grid(px - wide[b]))
        else: a[ch] = max(1 / GRID, grid(px)) if px else 0
        if ch in METRICS['lsb']: lsb[ch] = METRICS['lsb'][ch] + round((a[ch] / 16 - px / 18) * 500)
    return {**METRICS16, 'advance': a, 'lsb': lsb, 'offset': METRICS['offset'], 'capital_marks': METRICS['capital_marks']}

def PAIRS(METRICS):
    """Characters set as two of the font's own, with offsets in pixels: letters the iPod drew that way, and Greek capitals with varia (from the letter's left edge)."""
    grave = {'Ὰ': ('Α', 6.7), 'Ὲ': ('Ε', 5.25), 'Ὴ': ('Η', 5.8), 'Ὶ': ('Ι', 2.3), 'Ὸ': ('Ο', 6.25), 'Ὺ': ('Υ', 6.18), 'Ὼ': ('Ω', 6.5)}
    return [('Ĳ', (('I', 0, 0), ('J', METRICS['advance']['I'], 0))), ('ŉ', (("'", -0.25, 1.25), ('n', 0, 0)))] + \
        [(ch, ((letter, 0, 0), ('uni0300.c', x * METRICS['ppem'] / 18, 0))) for ch, (letter, x) in grave.items()]

def ui_font(family='Lectern Sans UI', PLAN=PLAN, METRICS=METRICS):
    """Even optical spacing on a grid of a third of a pixel, no kerning or ligatures."""
    PX = 1000 / METRICS['ppem']
    tt = base_font(); origin = mix(tt, PLAN); flatten(tt, origin); glyf, hm, cmap = tt['glyf'], tt['hmtx'], tt.getBestCmap(); done = set()
    before = {name: getattr(glyf[name], 'xMin', 0) for name in origin}
    full = dict(METRICS['advance'])          # accented letters without a width of their own take their plain letter's, plus any room their accent adds
    for ch in map(chr, cmap):
        letter = base_letter(ch, PLAN)
        if ch in full or letter not in full or is_mark(ord(ch)): continue
        name, b = cmap[ord(ch)], cmap[ord(letter)]
        extra = 0 if letter.isascii() and '\u031b' not in unicodedata.normalize('NFD', ch) else (hm[name][0] - hm[b][0]) / PX
        if hm[name][0]: full[ch] = full[letter] + (math.ceil if '\u031b' in unicodedata.normalize('NFD', ch) else round)(extra * GRID) / GRID
    full['ŉ'], full['Ĳ'] = full['n'], full['I'] + full['J']      # drawn from two letters, see PAIRS
    METRICS = {**METRICS, 'advance': full}
    for ch, px in METRICS['advance'].items():
        name = cmap.get(ord(ch))
        if name is None or name in done or is_mark(ord(ch)): continue
        done.add(name); g = glyf[name]; new = round(px * PX)
        if g.numberOfContours == 0:
            hm[name] = (new, 0); continue
        letter = base_letter(ch, PLAN)
        follow = ch not in METRICS['lsb'] and letter in METRICS['lsb'] and name in origin and cmap.get(ord(letter)) in origin
        adv, lsb = hm[name]; ink = g.xMax - g.xMin; rsb = adv - g.xMax; room = new - ink
        if follow:                                        # accented letters sit exactly where their base letter does
            b = cmap[ord(letter)]
            moved = METRICS['lsb'][letter] - before[b] + origin[b]
            left = g.xMin - origin[name] + moved + round(METRICS['offset'].get(ch, 0) * PX)
        elif ch in METRICS['lsb']: left = METRICS['lsb'][ch]
        else: left = round(room * lsb / (lsb + rsb)) if (lsb > 0 and rsb > 0 and room > 0) else room // 2
        shift(tt, name, left - g.xMin); hm[name] = (new, left)
    for ch, parts in PAIRS(METRICS):
        pen = TTGlyphPen(None)
        edge = glyf[cmap[ord(parts[0][0])]].xMin / PX
        for c, x, y in parts:
            if len(c) > 1: x += edge
            glyf[cmap[ord(c)] if len(c) == 1 else c].draw(TransformPen(pen, (1, 0, 0, 1, round(x * PX), round(y * PX))), glyf)
        name = cmap[ord(ch)]; glyf[name] = pen.glyph(); glyf[name].recalcBounds(glyf); hm[name] = (hm[name][0], glyf[name].xMin)
    fit_capital_marks(tt, METRICS['capital_marks'], PX)
    drop = round(PX * METRICS['drop'])       # how far the reference sits below the baseline grid, in pixels
    for name in tt.getGlyphOrder():
        if glyf[name].numberOfContours > 0:
            glyf[name].coordinates.translate((0, -drop)); glyf[name].recalcBounds(glyf)
    drop_features(tt, 'GPOS', {'kern'}); drop_features(tt, 'GSUB', {'liga', 'dlig'})
    for sr in tt['GSUB'].table.ScriptList.ScriptRecord:      # Bulgarian and Serbian forms were never fitted, so every language gets the same letters
        if sr.ScriptTag == 'cyrl':
            for l in sr.Script.LangSysRecord:
                l.LangSys.FeatureIndex = [i for i in l.LangSys.FeatureIndex if tt['GSUB'].table.FeatureList.FeatureRecord[i].FeatureTag != 'locl']
                l.LangSys.FeatureCount = len(l.LangSys.FeatureIndex)
    scale_upem(tt, 60 * METRICS['ppem'])     # 60 units per pixel, so a third of a pixel is 20
    unit, done2 = 60 // GRID, set()
    for code, name in sorted(cmap.items()):  # every width is on the grid, fitted or not
        adv = tt['hmtx'][name][0]
        if name in done2 or not adv or is_mark(code): continue
        done2.add(name); px = METRICS['advance'].get(chr(code)); new = max(1, round(adv / unit if px is None else px * GRID)) * unit
        if px is None: shift(tt, name, (new - adv) // 2)
        tt['hmtx'][name] = (new, 0)
    bounds(tt); names(tt, family); return tt, len(done)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    tt, n, track = text_font(); tt.save(os.path.join(OUT, 'LecternSans-Semibold.ttf'))
    print(f'Lectern Sans: {n} glyphs reshaped, tracking {track:+d}')
    tt, m = ui_font(); tt.save(os.path.join(OUT, 'LecternSansUI-Semibold.ttf'))
    print(f'Lectern Sans UI: {m} advances set')
    tt, m = ui_font('Lectern Sans UI 16', PLAN16, fill_16()); tt.save(os.path.join(OUT, 'LecternSansUI16-Semibold.ttf'))
    print(f'Lectern Sans UI 16: {m} advances set')
