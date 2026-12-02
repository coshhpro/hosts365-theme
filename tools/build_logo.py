import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
SRC='/home/claude/hosts365-theme/assets/fonts/space-grotesk-var.woff2'
def inst(w):
    f=TTFont(SRC); f.flavor=None
    return instantiateVariableFont(f,{'wght':w})
F500,F700=inst(500),inst(700)
def run(font,text,size,x,y,track=-0.03):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; s=size/upm
    hm=font['hmtx']; d=[]; minx=None
    for ch in text:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        tp=TransformPen(pen,(s,0,0,-s,x,y)); gs[g].draw(tp); d.append(pen.getCommands())
        bp=BoundsPen(gs); gs[g].draw(bp)
        x+=hm[g][0]*s+track*size
    return ' '.join(d), x
def bounds(font,text,size,track=-0.03):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; s=size/upm
    x=0; top=0; bot=0; xmin=None; xmax=0
    for ch in text:
        g=cmap[ord(ch)]; bp=BoundsPen(gs); gs[g].draw(bp)
        if bp.bounds:
            a,b,c,dd=bp.bounds
            xmin = x+a*s if xmin is None else xmin
            xmax=x+c*s; top=max(top,dd*s); bot=min(bot,b*s)
        x+=font['hmtx'][g][0]*s+track*size
    return xmin,xmax,top,bot,x
NAVY,COBALT,WHITE='#0B1424','#2347E0','#FFFFFF'
def lockup(text_col,tile_bg,tile_fg,pad=8):
    size=100
    # text 'hosts'
    hx0,hx1,ht,hb,_=bounds(F500,'hosts',size)
    tx0,tx1,tt,tb,_=bounds(F700,'365',size)
    cap=tt # digit height
    tpx,tpy=0.20*size,0.17*size
    base=pad+tpy+cap
    p1,_=run(F500,'hosts',size,pad-hx0,base)
    tile_x=pad+(hx1-hx0)+0.06*size
    tile_w=(tx1-tx0)+2*tpx; tile_h=cap+2*tpy
    p2,_=run(F700,'365',size,tile_x+tpx-tx0,base)
    W=tile_x+tile_w+pad; H=tile_h+2*pad
    desc=max(0,-hb)  # 'hosts' has no descenders
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="Hosts365">
<path fill="{text_col}" d="{p1}"/>
<rect x="{tile_x:.1f}" y="{pad:.1f}" width="{tile_w:.1f}" height="{tile_h:.1f}" rx="{0.24*size:.1f}" fill="{tile_bg}"/>
<path fill="{tile_fg}" d="{p2}"/>
</svg>'''
def icon(bg,fg,S=512):
    size=S*0.52
    tx0,tx1,tt,tb,_=bounds(F700,'365',size)
    w=tx1-tx0
    x=(S-w)/2-tx0; y=(S+tt)/2
    p,_=run(F700,'365',size,x,y)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}" role="img" aria-label="Hosts365">
<rect width="{S}" height="{S}" rx="{S*0.22:.0f}" fill="{bg}"/>
<path fill="{fg}" d="{p}"/>
</svg>'''
open('hosts365-logo.svg','w').write(lockup(NAVY,COBALT,WHITE))
open('hosts365-logo-inverse.svg','w').write(lockup(WHITE,WHITE,NAVY))
open('hosts365-icon.svg','w').write(icon(COBALT,WHITE))
print('ok')
