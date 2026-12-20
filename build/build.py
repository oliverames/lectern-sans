#!/usr/bin/env python3
"""Build Lectern Sans, Lectern Sans UI and Lectern Sans UI 16 from open-licensed fonts.

    python build/build.py SOURCES_DIR OUT_DIR

SOURCES_DIR must hold these files from https://github.com/google/fonts (all SIL OFL 1.1):
    SourceSans3[wght].ttf  NotoSans[wdth,wght].ttf  OpenSans[wdth,wght].ttf
    PT_Sans-Web-Bold.ttf   PT_Sans-Web-Regular.ttf   FiraSans-SemiBold.ttf

plan.json      per character: donor font, size, width, height and vertical shift
metrics.json   advance widths (pixels at 18 px per em) and left bearings for Lectern Sans UI
plan-16.json, metrics-16.json   the same for Lectern Sans UI 16, fitted at 16 px per em
"""
import json, sys, unicodedata, os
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
VERSION = '1.100'
PX = 1000 / 18                      # font units per pixel at the reference size
CAP_SCALE = 670.6 / 654             # Source Sans capitals (654 units) -> 12.07 px at 18 px per em
COPYRIGHT = ('© 2023 Adobe (http://www.adobe.com/), with Reserved Font Name ‘Source’. '
             'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/latin-greek-cyrillic). '
             'Copyright 2020 The Open Sans Project Authors (https://github.com/googlefonts/opensans). '
             'Copyright (c) 2010, ParaType Ltd. (http://www.paratype.com/public), with Reserved Font Names "PT Sans", "PT Serif" and "ParaType". '
             'Digitized data copyright 2012-2016, The Mozilla Foundation and Telefonica S.A. '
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

DONORS = {'pt': lambda: static('PT_Sans-Web-Bold.ttf'), 'ptr': lambda: static('PT_Sans-Web-Regular.ttf'),
          'fira': lambda: static('FiraSans-SemiBold.ttf')}
for _w in (500, 550, 575, 600, 625, 650, 700):       # s650 = Source Sans 3 at weight 650, n = Noto Sans, o = Open Sans
    DONORS[f's{_w}'] = lambda w=_w: var('SourceSans3[wght].ttf', wght=w)
    DONORS[f'n{_w}'] = lambda w=_w: var('NotoSans[wdth,wght].ttf', wght=w, wdth=100)
    DONORS[f'o{_w}'] = lambda w=_w: var('OpenSans[wdth,wght].ttf', wght=w, wdth=100)

def mix(tt, PLAN=PLAN):
    """Replace or reshape glyphs as plan.json says; accented letters follow their base letter."""
    glyf, hm, cmap = tt['glyf'], tt['hmtx'], tt.getBestCmap()
    cap = glyf['H'].yMax
    snapshot = base_font()          # untouched copy of the base, used as the 'self' donor
    loaded = {'self': snapshot}
    jobs = {}
    for ch, rule in PLAN.items():
        jobs[ord(ch)] = rule
    for code in cmap:
        d = unicodedata.normalize('NFD', chr(code))
        if len(d) > 1 and d[0] in PLAN and PLAN[d[0]]['dy'] == 0 and PLAN[d[0]]['scale'] == 1 and code not in jobs:
            jobs[code] = PLAN[d[0]]
    changed = 0
    for code, rule in jobs.items():
        name = cmap.get(code)
        if name is None: continue
        key = rule['font']
        donor = loaded.get(key) or loaded.setdefault(key, DONORS[key]())
        dname = donor.getBestCmap().get(code)
        if dname is None: continue
        gs = donor.getGlyphSet()
        k = rule['scale'] * cap / donor['glyf']['H'].yMax
        rec = DecomposingRecordingPen(gs); gs[dname].draw(rec)
        pen = TTGlyphPen(None)
        rec.replay(TransformPen(pen, (k * rule['sx'], 0, 0, k * rule.get('sy', 1), 0, rule['dy'] * PX)))
        glyf[name] = g = pen.glyph(); g.recalcBounds(glyf)
        old = snapshot['glyf'][name]; adv, lsb = snapshot['hmtx'][name]
        if g.numberOfContours > 0 and getattr(old, 'xMax', None) is not None and rule['scale'] == 1:
            # keep the base font's side bearings, so its spacing rhythm and kerning still fit the new shape
            g.coordinates.translate((old.xMin - g.xMin, 0)); g.recalcBounds(glyf)
            hm[name] = (g.xMax + (adv - old.xMax) if adv else 0, g.xMin)      # combining marks stay zero-width
        else:
            hm[name] = (round(donor['hmtx'][dname][0] * k * rule['sx']), getattr(g, 'xMin', 0))
        changed += 1
    return changed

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
                     (10, 'An open-licensed lookalike of the bitmap font on the fifth-generation iPod. Not affiliated with Apple, Adobe, Google, ParaType or Mozilla.'), (16, family), (17, 'Semibold')):
        nm.setName(val, nid, 3, 1, 0x409); nm.setName(val, nid, 1, 0, 0)
    tt['OS/2'].usWeightClass = 600; tt['head'].fontRevision = float(VERSION)

def text_font():
    """Natural spacing and kerning, for large text."""
    tt = base_font(); n = mix(tt); hm = tt['hmtx']; cmap = tt.getBestCmap()
    letters = [c for c in METRICS['advance'] if len(c) == 1 and c.isascii() and c.isalpha()]
    track = round(sum(METRICS['advance'][c] * PX - hm[cmap[ord(c)]][0] for c in letters) / len(letters))
    for name in tt.getGlyphOrder():
        adv, lsb = hm[name]
        if adv >= 150:
            shift(tt, name, track // 2)
            hm[name] = (adv + track, getattr(tt['glyf'][name], 'xMin', lsb) if tt['glyf'][name].numberOfContours else lsb)
    names(tt, 'Lectern Sans'); return tt, n, track

def ui_font(family='Lectern Sans UI', PLAN=PLAN, METRICS=METRICS):
    """Whole-pixel advances and bearings of the reference at its pixel size, no kerning or ligatures."""
    PX = 1000 / METRICS['ppem']
    tt = base_font(); mix(tt, PLAN); glyf, hm, cmap = tt['glyf'], tt['hmtx'], tt.getBestCmap(); done = set()
    for ch, px in METRICS['advance'].items():
        name = cmap.get(ord(ch))
        if name is None or name in done: continue
        done.add(name); g = glyf[name]; new = round(px * PX)
        if g.numberOfContours == 0:
            hm[name] = (new, 0); continue
        if g.isComposite() and ch in METRICS['lsb']:      # flatten, so the fitted bearing can be applied
            rec = DecomposingRecordingPen(tt.getGlyphSet()); tt.getGlyphSet()[name].draw(rec)
            pen = TTGlyphPen(None); rec.replay(pen); glyf[name] = g = pen.glyph(); g.recalcBounds(glyf)
        elif g.isComposite(): g.recalcBounds(glyf)
        adv, lsb = hm[name]; ink = g.xMax - g.xMin; rsb = adv - g.xMax; room = new - ink
        if ch in METRICS['lsb']: left = METRICS['lsb'][ch]
        else: left = round(room * lsb / (lsb + rsb)) if (lsb > 0 and rsb > 0 and room > 0) else room // 2
        if g.isComposite():
            hm[name] = (new, lsb)            # components keep their own positions
        else:
            shift(tt, name, left - g.xMin); hm[name] = (new, left)
    drop = round(PX * METRICS['drop'])       # how far the reference sits below the baseline grid, in pixels
    for name in tt.getGlyphOrder():
        if glyf[name].numberOfContours > 0:
            glyf[name].coordinates.translate((0, -drop)); glyf[name].recalcBounds(glyf)
    for name in tt.getGlyphOrder():          # composites: refresh bounds after their parts moved
        if glyf[name].isComposite(): glyf[name].recalcBounds(glyf); hm[name] = (hm[name][0], glyf[name].xMin)
    for tag, drop in (('GPOS', {'kern'}), ('GSUB', {'liga', 'dlig'})):
        tb = tt[tag].table; idx = {i for i, fr in enumerate(tb.FeatureList.FeatureRecord) if fr.FeatureTag in drop}
        for sr in tb.ScriptList.ScriptRecord:
            for ls in [sr.Script.DefaultLangSys] + [l.LangSys for l in sr.Script.LangSysRecord]:
                if ls is not None:
                    ls.FeatureIndex = [i for i in ls.FeatureIndex if i not in idx]; ls.FeatureCount = len(ls.FeatureIndex)
    scale_upem(tt, 1008)                     # 56 units per pixel at 18 px (63 at 16), so every advance is a whole pixel
    for ch, px in METRICS['advance'].items():
        name = cmap.get(ord(ch))
        if name is not None: tt['hmtx'][name] = (px * 1008 // METRICS['ppem'], tt['hmtx'][name][1])
    names(tt, family); return tt, len(done)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    tt, n, track = text_font(); tt.save(os.path.join(OUT, 'LecternSans-Semibold.ttf'))
    print(f'Lectern Sans: {n} glyphs reshaped, tracking {track:+d}')
    tt, m = ui_font(); tt.save(os.path.join(OUT, 'LecternSansUI-Semibold.ttf'))
    print(f'Lectern Sans UI: {m} advances set')
    tt, m = ui_font('Lectern Sans UI 16', PLAN16, METRICS16); tt.save(os.path.join(OUT, 'LecternSansUI16-Semibold.ttf'))
    print(f'Lectern Sans UI 16: {m} advances set')
