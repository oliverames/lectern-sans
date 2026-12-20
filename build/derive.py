# Build a free, embeddable iPod-lookalike from Source Sans 3 (SIL OFL 1.1): weight 600 instance, scaled so the
# cap height matches the iPod font's, tracked to the iPod's average character width, and renamed (OFL reserved name).
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib.scaleUpem import scale_upem
SRC,DST,FAMILY=sys.argv[1],sys.argv[2],sys.argv[3]
WGHT=600; CAPSCALE=670.6/660; TRACK=int(sys.argv[4]) if len(sys.argv)>4 else -14
tt=instantiateVariableFont(TTFont(SRC),{'wght':WGHT})
scale_upem(tt,round(1000*CAPSCALE)); tt['head'].unitsPerEm=1000
hm=tt['hmtx']; glyf=tt['glyf']
for n in tt.getGlyphOrder():
    adv,lsb=hm[n]
    if adv==0: continue                      # leave combining marks alone
    g=glyf[n]
    if g.numberOfContours>0: g.coordinates.translate((TRACK//2,0)); g.recalcBounds(glyf)
    elif g.isComposite():
        pass
    hm[n]=(max(adv+TRACK,0), lsb+(TRACK//2 if g.numberOfContours>0 else 0))
for n in tt.getGlyphOrder():
    g=glyf[n]
    if g.isComposite(): g.recalcBounds(glyf); hm[n]=(hm[n][0],g.xMin)
ps=FAMILY.replace(' ','')
name=tt['name']
for rec in list(name.names):
    if rec.nameID in (1,2,3,4,6,16,17,21,22,25): name.removeNames(nameID=rec.nameID)
for nid,val in ((1,FAMILY+' Semibold'),(2,'Regular'),(3,f'{FAMILY} Semibold 1.000'),(4,FAMILY+' Semibold'),(6,ps+'-Semibold'),(16,FAMILY),(17,'Semibold'),
                (10,'Modified version of Source Sans 3 by Adobe (weight 600 instance, rescaled and respaced). Not affiliated with Adobe.')):
    name.setName(val,nid,3,1,0x409); name.setName(val,nid,1,0,0)
tt['OS/2'].usWeightClass=600
for t in ('STAT','fvar','gvar','avar','HVAR','MVAR'):
    if t in tt: del tt[t]
tt.save(DST); print('saved',DST,len(tt.getGlyphOrder()),'glyphs, cap',tt['OS/2'].sCapHeight)
