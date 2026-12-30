"""Disegni della home, generati come SVG: la fabbrica di Rossiglione e le piante dei tre progetti."""
import random
R,O,G,P,B,W,N='#e4472b','#f2b632','#0f5e52','#f4b6ae','#2a5caa','#fbfaf6','#14213b'
random.seed(7)
PAL=[R,O,G,P,B,O,R]
def rect(x,y,w,h,f,extra=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{f}"{extra}/>'
def fin(x,y,w,h,dmax=1.5):
    c=random.choice(PAL); d=round(x/1600*dmax+random.random()*.7,2)
    return f'<rect class="w" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" style="--c:{c};--d:{d}s"/>'
def fabbrica():
    s=[]
    # colline dietro la valle
    s.append(f'<path class="c1" fill="#6fae9d" d="M0 330 Q200 170 430 262 T860 214 T1260 236 T1600 150V760H0z"/><path class="c2" fill="{G}" d="M0 420 Q260 300 560 352 T1100 318 T1600 268V760H0z"/>')
    # gru con il telaio in acciaio
    s.append(f'<g fill="none" stroke="{N}" stroke-width="5"><path d="M1196 380V64M1222 380V64M1196 380l26-40-26-40 26-40-26-40 26-40-26-40 26-36M1110 64H1560M1222 30L1540 64M1209 26L1120 64"/><path d="M1196 64L1209 26L1222 64"/></g><rect x="1096" y="64" width="52" height="30" fill="{N}"/>')
    s.append(f'<clipPath id="cg"><path d="M1300 66H1600V340H1300z"/></clipPath><g clip-path="url(#cg)"><g class="gancio"><path d="M1450-80V158M1450 158L1376 190M1450 158L1524 190" stroke="{N}" stroke-width="3" fill="none"/><g fill="none" stroke="{R}" stroke-width="8"><path d="M1370 194H1530V226H1370zM1370 226l32-32 32 32 32-32 32 32 32-32"/></g></g></g>')
    # aereo
    s.append(f'<g class="aereo"><path fill="{W}" d="M0 20Q6 8 34 8H92L132-14H146L138 14Q134 24 116 26L34 32Q4 34 0 20z"/><path fill="{R}" d="M34 2H96V9H34zM128-14H146L141 2H124z"/><path fill="{N}" d="M-5 2H-1V38H-5zM40 32h5v12h-5zM36 42h13v7H36z"/></g>')
    # volta, corpo alto con camino, torre
    s.append(f'<path fill="{W}" d="M96 332A76 76 0 0 1 248 332z"/><path fill="{P}" d="M112 332A60 60 0 0 1 232 332z"/>')
    s.append(rect(560,176,26,74,R)+rect(560,176,26,14,W)+rect(352,240,252,92,W)+rect(604,262,84,70,'#e6e2d6')+rect(340,232,276,12,N))
    for i in range(9): s.append(fin(366+i*26,258,18,52))
    s.append(rect(800,176,74,156,W)+rect(792,168,90,12,N))
    for i in range(3): s.append(fin(816,196+i*42,42,28))
    # pannelli solari sul tetto
    for i in range(16):
        x=912+i*41
        s.append(f'<path class="sole" style="--d:{1+i*.07:.2f}s" fill="{B}" stroke="{W}" stroke-width="2" d="M{x} 330L{x+12} 300H{x+44}L{x+32} 330z"/>')
    # corpo lungo: vetrata alta, fascia, finestre basse, muro sul fiume
    s.append(rect(40,330,1560,232,W)+rect(40,330,1560,9,N)+rect(40,448,1560,6,'#d8d3c4')+rect(40,530,1560,32,'#d8d3c4'))
    x=62
    n=0
    while x<1580:
        if n%13==12: s.append(rect(x,339,20,191,'#e9e5da')); x+=32
        else: s.append(fin(x,354,24,82)); s.append(fin(x+2,466,20,46)); x+=32
        n+=1
    # torrente
    s.append(rect(0,562,1600,58,B)+f'<path stroke="#a9d0e4" stroke-width="4" d="M60 584H210M330 600H440M560 582H760M900 602H1010M1120 584H1330M1420 602H1540"/>')
    return '<svg class="fabbrica" viewBox="0 0 1600 620" preserveAspectRatio="xMaxYMax slice" aria-hidden="true" focusable="false">'+''.join(s)+'</svg>'
def tile(x,y,w,h,c,d,k=''): return f'<rect class="t{k}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{c}" style="--d:{d:.2f}s"/>'
def rossiglione():
    # i settori della pianta: due reparti divisi in campate, il corpo lungo, la fascia sul fiume
    s=[f'<path fill="none" stroke="{N}" stroke-width="6" d="M20 214V150H250V40H1580M250 40V214H20"/><path fill="none" stroke="{N}" stroke-width="4" stroke-dasharray="26 18" d="M50 182H284V74H1580"/>']
    for x,c in ((470,W),(1120,R)): s.append(f'<g class="cam">{rect(x,64,52,20,c)}{rect(x+55,64,16,20,N)}</g>')
    d=0
    for i in range(3): s.append(tile(352+i*92,108,88,100,R,d)); d+=.1
    for i in range(3): s.append(tile(640+i*62,108,58,136,P,d)); d+=.1
    for i in range(10):
        h=136 if i<9 else 90
        s.append(tile(830+i*68,108,64,h,G,d)); d+=.07
    for i in range(6): s.append(tile(290+i*56,214,52,66,W,d)); d+=.07
    for i in range(4): s.append(tile(930+i*150,284,136,36,B,d)); d+=.07
    return '<svg class="pianta" viewBox="0 0 1600 340" aria-hidden="true" focusable="false">'+''.join(s)+'</svg>'
def novi():
    s=[f'<path fill="#2b8272" d="M60 150L230 60L1130 20L1560 170V470H60z"/>',f'<rect x="110" y="212" width="1400" height="104" fill="{N}"/>',f'<path stroke="{W}" stroke-width="8" stroke-dasharray="70 46" d="M250 264H1400"/>']
    for i in range(5): s.append(rect(136,222+i*18,70,9,W)+rect(1414,222+i*18,70,9,W))
    for i in range(5): s.append(tile(1010+i*92,372,78,56,O,.9+i*.1))
    for i in range(3): s.append(tile(560+i*92,104,78,50,O,.5+i*.1))
    s.append(tile(610,364,120,72,R,.7)+tile(760,378,90,58,P,.8)+tile(470,372,100,60,W,.6))
    s.append(f'<g transform="rotate(-28 300 130)">{tile(250,92,96,72,P,.4)}</g>')
    for i,x in enumerate((930,1060,1190)): s.append(f'<g class="t" style="--d:{.8+i*.12:.2f}s"><circle cx="{x}" cy="128" r="40" fill="none" stroke="{W}" stroke-width="7"/><path stroke="{W}" stroke-width="8" d="M{x-13} 110V146M{x+13} 110V146M{x-13} 128H{x+13}"/></g>')
    s.append(f'<g class="decollo"><path fill="{W}" d="M0-11H120Q152-11 160 0Q152 11 120 11H0z"/><rect x="78" y="-92" width="34" height="184" rx="6" fill="{R}"/><rect x="2" y="-36" width="20" height="72" rx="4" fill="{R}"/><rect x="164" y="-26" width="6" height="52" fill="{W}"/></g>')
    return '<svg class="pianta" viewBox="0 0 1600 490" aria-hidden="true" focusable="false">'+''.join(s)+'</svg>'
def mornese():
    def griglia(x,y,c,r,cols,d0,w=26,h=26):
        return ''.join(tile(x+i*(w+3),y+j*(h+3),w,h,cols[(i*3+j*5)%len(cols)],d0+(i+j)*.05,' sol') for j in range(r) for i in range(c))
    blu=[B,B,B,'#3f74c4',B,'#214a8c']
    s=[f'<path fill="#fbd3cc" d="M40 330L500 20L960 60L930 560L820 780L120 890z"/>']
    s.append(f'<circle class="astro" cx="150" cy="130" r="74" fill="{O}"/>')
    s.append(f'<g transform="translate(196 292) rotate(11)">{griglia(0,0,5,17,blu,0)}</g>')
    s.append(f'<g transform="translate(560 78) rotate(-15)">{griglia(0,0,5,18,blu,.3)}</g>')
    s.append(f'<g transform="translate(262 650) rotate(-16)">{griglia(0,0,14,5,blu,.6)}</g>')
    s.append(f'<g transform="translate(690 640) rotate(-15)">{tile(0,0,140,92,R,1.2)}</g><g transform="translate(330 500) rotate(-16)">{tile(0,0,220,96,W,1)}</g>')
    for i in range(7): s.append(f'<circle class="t" style="--d:{1+i*.06:.2f}s" cx="{170+i*78}" cy="{868-i*21}" r="17" fill="{G}"/>')
    return '<svg class="pianta" viewBox="0 0 1000 900" aria-hidden="true" focusable="false">'+''.join(s)+'</svg>'
def casa():
    """Edificio con i quattro brevetti, uno per colore: ogni pezzo si monta da solo."""
    s=[rect(0,560,800,40,G),rect(170,120,460,440,W),''.join(rect(226+i*128,y,92,84,'#c3cad1') for y in (146,302,454) for i in range(3))]
    s.append(f'<g class="b b1" fill="none" stroke="{R}" stroke-width="16"><path class="sx" d="M400 84H112V560M112 236H170M112 388H170M112 236L170 84M112 388L170 236M112 560L170 388"/><path class="dx" d="M400 84H688V560M630 236H688M630 388H688M688 236L630 84M688 388L630 236M688 560L630 388"/></g>')
    s.append('<g class="b b2">'+''.join('<g>'+rect(186,y,428,24,B)+f'<path stroke="{W}" stroke-width="3" fill="none" d="M186 {y+22}'+''.join(f'l18 {-20 if k%2==0 else 20}' for k in range(23))+'"/></g>' for y in (256,408))+'</g>')
    s.append('<g class="b b3">'+rect(170,120,16,440,O)+rect(614,120,16,440,O)+rect(170,104,460,16,O)+'</g>')
    s.append('<g class="b b4">'+''.join(f'<g style="--d:{(k*3+i)*.05:.2f}s">'+rect(226+i*128,y,92,84,P)+f'<path stroke="{N}" stroke-width="3" fill="none" d="M{226+i*128} {y}h92v84h-92zM{272+i*128} {y}v84"/></g>' for k,y in enumerate((146,302,454)) for i in range(3))+'</g>')
    return svg('casa-brevetti',800,600,s)
def svg(c,w,h,s,r='xMidYMax meet'): return f'<svg class="{c}" viewBox="0 0 {w} {h}" preserveAspectRatio="{r}" aria-hidden="true" focusable="false">'+''.join(s)+'</svg>'
def finestre(x,y,n,r,w=24,h=40,g=12,d0=0): return ''.join(f'<rect class="w" x="{x+i*(w+g)}" y="{y+j*(h+g)}" width="{w}" height="{h}" style="--c:{random.choice(PAL)};--d:{d0+random.random():.2f}s"/>' for j in range(r) for i in range(n))
# ---------- aperture delle altre pagine
def ap_polo():
    # due territori che si accostano: colline e mare
    s=[f'<g class="sx"><path fill="{G}" d="M0 420V210Q150 60 330 170T700 130T800 210V420z"/><path fill="#6fae9d" d="M0 420V320Q220 190 440 290T800 270V420z"/><g transform="translate(236 -26)">'+rect(250,196,40,110,W)+rect(242,184,56,14,N)+rect(290,236,120,70,W)+f'<path fill="{R}" d="M282 238L350 204L418 238z"/>'+finestre(304,254,3,1,20,32,14)+'</g></g>',
       f'<g class="dx"><path fill="{B}" d="M800 420V230Q900 200 1000 230T1200 230T1400 230T1600 230V420z"/><path fill="#a9d0e4" d="M800 420V330Q900 300 1000 330T1200 330T1400 330T1600 330V420z"/><g transform="translate(-205 0)"><path fill="{R}" d="M1120 210H1390L1350 262H1160z"/>'+rect(1290,150,50,60,W)+rect(1300,110,18,40,N)+rect(1150,176,44,34,G)+rect(1198,176,44,34,P)+rect(1174,140,44,34,B)+'</g></g>']
    return svg('scena',1600,420,s,'xMidYMax slice')
def ap_inc():
    # un seme, un banco, una bottega, una fabbrica
    s=[rect(0,400,1600,20,N),f'<g class="su" style="--d:.1s"><circle cx="150" cy="362" r="38" fill="{G}"/></g>',
       f'<g class="su" style="--d:.45s">{rect(300,280,170,120,W)}<path fill="{B}" d="M286 280L385 214L484 280z"/>{finestre(322,304,3,1,28,44,18,.9)}</g>',
       f'<g class="su" style="--d:.8s">{rect(570,190,270,210,W)}{rect(560,176,290,16,N)}{finestre(596,212,6,3,24,42,16,1.2)}</g>',
       f'<g class="su" style="--d:1.15s">{rect(1400,20,44,150,R)}{rect(940,120,600,280,W)}<path fill="{B}" d="M940 120V60L1060 120V60L1180 120V60L1300 120z"/>{finestre(966,144,15,4,24,44,14,1.6)}</g>']
    return svg('scena',1600,420,s,'xMaxYMax slice')
def ap_terr():
    v=''.join(f'<path stroke="{W}" stroke-width="7" stroke-dasharray="4 17" stroke-linecap="round" fill="none" d="M{840+i*38} 420Q{930+i*34} {320-i*2} {1010+i*30} {262+i*3}"/>' for i in range(12))
    m=''.join(rect(560+i*22,72,13,18,W) for i in range(5))
    s=[f'<circle class="astro" cx="1290" cy="120" r="82" fill="{O}"/><path fill="{B}" d="M0 250H1600V420H0z"/><path class="c1" fill="#6fae9d" d="M0 520V250L170 120L330 240L470 150L700 290L900 160L1120 280L1330 190L1600 300V520z"/>',
       f'<g class="c2"><path fill="{G}" d="M0 560V330Q300 170 640 250T1200 250T1600 210V560z"/>{v}{m}{rect(560,88,101,170,W)}{rect(661,170,190,96,W)}<path fill="{R}" d="M651 172L756 128L861 172z"/>{finestre(590,112,1,2,38,40,26)}{finestre(684,196,5,1,18,34,14)}</g>',
       f'<g class="bici" fill="none" stroke="{N}" stroke-width="6"><circle cx="0" cy="0" r="28"/><circle cx="92" cy="0" r="28"/><path d="M0 0L28-44H76L92 0M28-44L44 0H0M44 0L76-44L72-58H88M20-52H36"/><path stroke="{R}" stroke-width="13" stroke-linecap="round" d="M28-60L54-98L76-62M34-54L52-28L44-2"/><circle cx="62" cy="-118" r="11" fill="{O}" stroke="none"/></g>',f'<path fill="{N}" d="M0 402H1600V420H0z"/>']
    return svg('scena',1600,420,s,'xMidYMax slice')
def ap_arch():
    random.seed(4);s=[rect(0,404,1600,16,N)];x=20;k=0
    while x<1580:
        w=random.choice((26,34,46,62));h=random.randint(170,360);c=PAL[k%5] if k%6 else W
        s.append(f'<g class="su" style="--d:{x/1600:.2f}s">{rect(x,404-h,w,h,c)}{rect(x,404-h+22,w,9,W if c!=W else R)}</g>');x+=w+6;k+=1
    return svg('scena',1600,420,s,'xMidYMax slice')
def ap_cont():
    s=[f'<g class="sx"><path fill="{O}" d="M260 40H900V300H470L380 390V300H260z"/>{rect(330,104,430,26,N)}{rect(330,156,500,26,N)}{rect(330,208,280,26,N)}</g><g class="dx"><path fill="{R}" d="M820 150H1400V350H1290V410L1210 350H820z"/>{rect(890,206,360,26,W)}{rect(890,258,440,26,W)}</g>']
    return svg('scena',1600,420,s,'xMidYMax meet')
