import random,re
W,H=1080,1440
def snowfall(n,seed,big=False):
    r=random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,H):.0f}" r="{r.uniform(1.5,6 if big else 4.5):.1f}" fill="#fff" opacity="{r.uniform(.35,.9):.2f}"/>' for _ in range(n))
def pine(x,y,s,fill,snow=True):
    t=f'<g transform="translate({x} {y}) scale({s})"><rect x="-10" y="0" width="20" height="40" fill="#2a1a12"/>'
    for i,(w,h) in enumerate([(120,90),(95,80),(70,70)]):
        yy=-i*60
        t+=f'<polygon points="0,{yy-h} {-w},{yy} {w},{yy}" fill="{fill}"/>'
        if snow: t+=f'<polygon points="0,{yy-h} {-w*0.45},{yy-h*0.55} {-w*0.2},{yy-h*0.48} 0,{yy-h*0.6} {w*0.25},{yy-h*0.47} {w*0.45},{yy-h*0.55}" fill="#eef4ff"/>'
    return t+'</g>'
defs='<defs><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter><filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="10"/></filter><filter id="bigglow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="40"/></filter></defs>'

def snowy():
    r=random.Random(3)
    s=f'<svg class="xmas" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{defs}<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1633"/><stop offset=".6" stop-color="#1d3a6e"/><stop offset="1" stop-color="#3b5d93"/></linearGradient></defs>'
    s+=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    s+=''.join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,560):.0f}" r="{r.uniform(.8,2):.1f}" fill="#fff" opacity="{r.uniform(.4,.9):.2f}"/>' for _ in range(90))
    s+='<circle cx="880" cy="330" r="120" fill="#fff6d8" opacity=".25" filter="url(#bigglow)"/><circle cx="880" cy="330" r="58" fill="#fff8e2"/><circle cx="902" cy="316" r="52" fill="#e8ecf4" opacity=".35"/>'
    # distant hills
    s+=f'<path d="M0 1010 Q200 930 420 990 T840 970 T1080 1000 V{H} H0 Z" fill="#cfdcf0"/>'
    for x,y,sc in [(70,1080,1.3),(200,1040,.9),(980,1070,1.4),(860,1030,.95),(1040,1000,.7),(20,990,.7)]:
        s+=pine(x,y,sc,'#173d2e')
    s+=f'<path d="M0 1120 Q300 1060 600 1110 T1080 1100 V{H} H0 Z" fill="#eef4ff"/>'
    # warm windows glow cottage at left distance
    s+='<g transform="translate(300 975)"><rect x="-40" y="-40" width="80" height="50" fill="#3a2a22"/><polygon points="-50,-40 0,-80 50,-40" fill="#eef4ff"/><rect x="-25" y="-28" width="16" height="16" fill="#ffcf5a"/><rect x="9" y="-28" width="16" height="16" fill="#ffcf5a"/><circle cx="0" cy="-20" r="60" fill="#ffcf5a" opacity=".18" filter="url(#glow)"/></g>'
    s+=f'<g>{snowfall(220,9,True)}</g></svg>'
    return s

def fireplace():
    s=f'<svg class="xmas" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{defs}'
    s+=f'<rect width="{W}" height="{H}" fill="#3b1810"/>'
    # bricks
    b=''
    for row in range(0,int(H/46)+1):
        off=0 if row%2==0 else 60
        for col in range(-1,10):
            x=col*120+off; y=row*46
            b+=f'<rect x="{x+3}" y="{y+3}" width="114" height="40" rx="3" fill="#6b2a1c" opacity="{0.55+0.25*((row*7+col*3)%5)/5:.2f}"/>'
    s+=f'<g>{b}</g>'
    s+=f'<rect width="{W}" height="{H}" fill="#1a0806" opacity=".35"/>'
    # firebox glow at bottom behind person
    s+='<rect x="190" y="1030" width="700" height="410" fill="#140604"/><ellipse cx="540" cy="1380" rx="420" ry="260" fill="#ff8a2a" opacity=".55" filter="url(#bigglow)"/><ellipse cx="540" cy="1400" rx="230" ry="150" fill="#ffd36a" opacity=".6" filter="url(#bigglow)"/>'
    # mantel
    s+='<rect x="0" y="470" width="1080" height="34" fill="#2b170e"/><rect x="0" y="466" width="1080" height="8" fill="#4a2a19"/>'
    # garland with lights on mantel
    r=random.Random(5)
    g=''
    for i in range(30):
        x=i*38; g+=f'<circle cx="{x}" cy="{462+r.uniform(-6,6):.0f}" r="{r.uniform(12,18):.0f}" fill="#1f5a36"/>'
    for i in range(16):
        x=20+i*70; c=['#ff3b3b','#ffd23f','#3ddc84','#4fb3ff'][i%4]
        g+=f'<circle cx="{x}" cy="{468+(i%2)*6}" r="6" fill="{c}"/><circle cx="{x}" cy="{468+(i%2)*6}" r="20" fill="{c}" opacity=".35" filter="url(#glow)"/>'
    s+=g
    # stockings on the right, under the issue text
    for x,c in [(790,'#c8102e'),(900,'#1f7a4d'),(1010,'#c8102e')]:
        s+=f'<g transform="translate({x} 504)"><rect x="-20" y="0" width="40" height="22" fill="#f6f1e4"/><path d="M-18 22 V96 q0 28 26 28 h40 q18 0 18-16 q0-18-20-20 h-26 V22 Z" fill="{c}"/></g>'
    s+=f'<g opacity=".6">{snowfall(40,4)}</g></svg>'
    return s

def tree():
    r=random.Random(11)
    s=f'<svg class="xmas" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{defs}<defs><radialGradient id="room" cx="70%" cy="45%" r="80%"><stop offset="0" stop-color="#5a2a16"/><stop offset=".55" stop-color="#2e140c"/><stop offset="1" stop-color="#120705"/></radialGradient></defs>'
    s+=f'<rect width="{W}" height="{H}" fill="url(#room)"/>'
    # window with snow at left top
    s+='<g transform="translate(70 470)"><rect width="230" height="300" fill="#1d3a6e"/><g fill="#fff" opacity=".8">'+''.join(f'<circle cx="{r.uniform(0,230):.0f}" cy="{r.uniform(0,300):.0f}" r="{r.uniform(1.5,3.5):.1f}"/>' for _ in range(40))+'</g><rect x="110" width="10" height="300" fill="#2b170e"/><rect y="145" width="230" height="10" fill="#2b170e"/><rect width="230" height="300" fill="none" stroke="#2b170e" stroke-width="14"/></g>'
    # big tree on the right
    tx,ty=850,1300
    t=f'<g transform="translate({tx} {ty})"><rect x="-30" y="-10" width="60" height="70" fill="#3a2214"/>'
    tiers=[(330,330),(280,300),(230,270),(170,240)]
    yy=0
    for i,(w,h) in enumerate(tiers):
        t+=f'<polygon points="0,{yy-h} {-w},{yy} {w},{yy}" fill="{["#0f4a2e","#13573a","#176444","#1b7050"][i]}"/>'
        yy-=190
    top=yy-60
    t+='</g>'
    s+=t
    # ornaments & lights on tree
    orn=''
    for i in range(70):
        lvl=r.random(); y=ty-lvl*880; half=330*(1-lvl)*0.92
        x=tx+r.uniform(-half,half)
        c=r.choice(['#ff3b3b','#ffd23f','#3ddc84','#4fb3ff','#ffffff','#ff8c2b'])
        if i%3==0: orn+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(10,16):.0f}" fill="{c}"/><circle cx="{x-4:.0f}" cy="{y-4:.0f}" r="3" fill="#fff" opacity=".7"/>'
        else: orn+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{c}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="18" fill="{c}" opacity=".35" filter="url(#glow)"/>'
    s+=orn
    s+=f'<path transform="translate({tx} {ty-950}) scale(.9)" fill="#ffd23f" d="M0,-66 L19,-24 L64,-21 L30,9 L40,54 L0,30 L-40,54 L-30,9 L-64,-21 L-19,-24 Z"/><circle cx="{tx}" cy="{ty-950}" r="90" fill="#ffd23f" opacity=".35" filter="url(#bigglow)"/>'
    # presents bottom left
    for x,w,h,c,rb in [(60,150,120,'#c8102e','#ffd23f'),(200,120,90,'#1f7a4d','#f6f1e4')]:
        s+=f'<g transform="translate({x} {H-h-10})"><rect width="{w}" height="{h}" fill="{c}"/><rect x="{w/2-8}" width="16" height="{h}" fill="{rb}"/><rect y="{h/2-8}" width="{w}" height="16" fill="{rb}"/></g>'
    s+='</svg>'
    return s
SCENES={'Snowy night':snowy(),'Fireplace':fireplace(),'Christmas tree':tree()}
