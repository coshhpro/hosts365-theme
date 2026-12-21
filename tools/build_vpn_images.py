import re, math, random, cairosvg
LOGO=open('/home/claude/hosts365-theme/assets/brand/hosts365-logo.svg').read()
hosts=re.search(r'<path fill="#0B1424" d="([^"]+)"',LOGO).group(1)
d365=re.search(r'<path fill="#FFFFFF" d="([^"]+)"',LOGO).group(1)
MID='#0B1424'; COB='#2347E0'; SKY='#7D97FF'
def wordmark(x,y,w):
    s=w/481.5
    return f'<g transform="translate({x},{y}) scale({s})"><path fill="#FFFFFF" d="{hosts}"/><rect x="263.7" y="8.0" width="209.8" height="105.4" rx="24.0" fill="{COB}"/><path fill="#FFFFFF" d="{d365}"/></g>'
def shield(cx,cy,h):
    w=h*0.82; t=cy-h/2
    p=(f'M{cx},{t} C{cx+w*0.28},{t+h*0.10} {cx+w*0.42},{t+h*0.12} {cx+w/2},{t+h*0.13} '
       f'L{cx+w/2},{t+h*0.48} C{cx+w/2},{t+h*0.76} {cx+w*0.22},{t+h*0.92} {cx},{t+h} '
       f'C{cx-w*0.22},{t+h*0.92} {cx-w/2},{t+h*0.76} {cx-w/2},{t+h*0.48} L{cx-w/2},{t+h*0.13} '
       f'C{cx-w*0.42},{t+h*0.12} {cx-w*0.28},{t+h*0.10} {cx},{t} Z')
    lw=h*0.30; lh=h*0.24; lx=cx-lw/2; ly=cy-lh*0.05
    shackle=f'M{cx-lw*0.30},{ly} L{cx-lw*0.30},{ly-lh*0.42} A{lw*0.30},{lw*0.30} 0 0 1 {cx+lw*0.30},{ly-lh*0.42} L{cx+lw*0.30},{ly}'
    halo=f'<circle cx="{cx}" cy="{cy}" r="{h*0.95}" fill="url(#halo)"/>'
    return (halo+f'<g filter="url(#glow)"><path d="{p}" fill="url(#sg)"/></g>'
            f'<path d="{p}" fill="none" stroke="{SKY}" stroke-opacity=".55" stroke-width="{h*0.012}"/>'
            f'<path d="{shackle}" fill="none" stroke="#fff" stroke-width="{h*0.045}" stroke-linecap="round"/>'
            f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="{h*0.035}" fill="#fff"/>'
            f'<circle cx="{cx}" cy="{ly+lh*0.42}" r="{h*0.025}" fill="{COB}"/><rect x="{cx-h*0.009}" y="{ly+lh*0.42}" width="{h*0.018}" height="{lh*0.32}" rx="{h*0.009}" fill="{COB}"/>')
def defs():
    return (f'<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A5CFF"/><stop offset="1" stop-color="{COB}"/></linearGradient>'
            f'<radialGradient id="bgg" cx=".5" cy=".45" r=".65"><stop offset="0" stop-color="#16244A"/><stop offset="1" stop-color="{MID}"/></radialGradient>'
            f'<radialGradient id="halo"><stop offset="0" stop-color="#2347E0" stop-opacity=".45"/><stop offset="1" stop-color="#2347E0" stop-opacity="0"/></radialGradient><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur in="SourceGraphic" stdDeviation="40" result="b"/><feColorMatrix in="b" type="matrix" values="0 0 0 0 0.14  0 0 0 0 0.28  0 0 0 0 0.88  0 0 0 .9 0" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
def dots(W,H,step=26,seed=3):
    random.seed(seed); out=[]
    for y in range(step//2,H,step):
        for x in range(step//2,W,step):
            # soft blob "continents" via sin noise
            v=math.sin(x*0.011)+math.sin(y*0.017+1.3)+math.sin((x+y)*0.007+0.5)
            if v>0.6: out.append(f'<circle cx="{x}" cy="{y}" r="2.1" fill="{SKY}" fill-opacity=".22"/>')
    return ''.join(out)
def network(cx,cy,nodes,W):
    out=[]
    for (nx,ny,label) in nodes:
        mx=(cx+nx)/2; my=min(cy,ny)-abs(nx-cx)*0.25
        out.append(f'<path d="M{cx},{cy} Q{mx},{my} {nx},{ny}" fill="none" stroke="{SKY}" stroke-opacity=".55" stroke-width="2.2" stroke-dasharray="2 9" stroke-linecap="round"/>')
        out.append(f'<circle cx="{nx}" cy="{ny}" r="13" fill="{COB}" fill-opacity=".25"/><circle cx="{nx}" cy="{ny}" r="6" fill="{SKY}"/>')
        tw=len(label)*11.5+28
        out.append(f'<rect x="{nx-tw/2}" y="{ny+20}" width="{tw}" height="34" rx="17" fill="#fff" fill-opacity=".08" stroke="#fff" stroke-opacity=".14"/>'
                   f'<text x="{nx}" y="{ny+43}" text-anchor="middle" font-family="Inter" font-weight="500" font-size="17" fill="#E2E8F0">{label}</text>')
    return ''.join(out)
def chip(x,y,t):
    w=len(t)*10.6+40
    return f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="#fff" fill-opacity=".07" stroke="#fff" stroke-opacity=".16"/><text x="{x+w/2}" y="{y+29}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="18" fill="#fff">{t}</text>', w
def render(svg,name,W,H):
    cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{svg}</svg>'.encode(),write_to=name)

# HERO 1200x900
W,H=1200,900
nodes=[(190,250,'London'),(260,640,'Manchester'),(1000,230,'New York'),(1040,600,'Tokyo'),(600,120,'Amsterdam')]
svg=defs()+f'<rect width="{W}" height="{H}" rx="40" fill="url(#bgg)"/>'+dots(W,H)+network(600,470,nodes,W)+shield(600,450,360)
x=330; items=['WireGuard','No logs','5 devices']
tot=sum(len(t)*10.6+40 for t in items)+2*14; x=(W-tot)/2
for t in items:
    c,w=chip(x,790,t); svg+=c; x+=w+14
render(svg,'vpn-hero.png',W,H)

# PRODUCT 1200x1200 per plan
for slug,plan,sub in [('monthly','Monthly','Cancel any time'),('6-months','6 months','About £4.17 a month'),('annual','Annual','Best value · about £3.33 a month')]:
    W=H=1200
    s=defs()+f'<rect width="{W}" height="{H}" fill="url(#bgg)"/>'+dots(W,H,seed=5)+wordmark(90,90,300)
    s+=f'<text x="408" y="150" font-family="SG365" font-weight="500" font-size="44" fill="{SKY}">VPN</text>'
    s+=network(600,560,[(230,380,'London'),(980,360,'New York'),(1000,760,'Sydney'),(210,760,'Amsterdam')],W)+shield(600,520,400)
    s+=f'<text x="90" y="1000" font-family="SG365" font-weight="700" font-size="96" fill="#fff">{plan}</text>'
    s+=f'<text x="92" y="1058" font-family="Inter" font-weight="500" font-size="34" fill="#CBD5E1">{sub}</text>'
    s+=f'<text x="92" y="1112" font-family="Inter" font-weight="500" font-size="28" fill="{SKY}">WireGuard · 5 devices · 58 countries · No logs</text>'
    render(s,f'vpn-plan-{slug}.png',W,H)
print('ok')
