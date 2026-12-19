"""Code-drawn card fronts (batch h347: caring for the environment, evolution, healthy food, forces, habitats).
python3 app/build/drawings_py/card_h347.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
def d(slug):
    def deco(fn):
        out[slug] = wrap(fn()); return fn
    return deco
def path(dd, f='none', w=None, extra=''):
    m = re.search(r'style="([^"]*)"', extra)
    st = ';'.join(x for x in ((f'stroke-width:{w}' if w else ''), m.group(1) if m else '') if x)
    extra = re.sub(r'style="[^"]*"', '', extra)
    return f'<path class="o" d="{dd}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def ring(cx, cy, rx, ry, t, f, rot=0):
    ix, iy = rx - t, ry - t
    dd = (f'M{cx-rx},{cy} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0 Z '
          f'M{cx-ix},{cy} a{ix},{iy} 0 1,0 {2*ix},0 a{ix},{iy} 0 1,0 {-2*ix},0 Z')
    return f'<path class="o" d="{dd}" fill="{f}" fill-rule="evenodd" transform="rotate({rot} {cx} {cy})"/>'
def ground(y=470, f='#d9b77a'): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{f}"/><line x1="0" y1="{y}" x2="800" y2="{y}" class="o"/>'
def sky(y=470, f='#bfe3f5'): return f'<rect x="0" y="0" width="800" height="{y}" fill="{f}"/>'
def water(y=380, f='#4aa3df'):
    b = f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{f}"/>'
    for x in range(40, 800, 140): b += line([(x, y + 14), (x + 30, y + 4), (x + 60, y + 14), (x + 90, y + 4)], 3, 'stroke="#ffffff"')
    return b + f'<line x1="0" y1="{y}" x2="800" y2="{y}" class="o"/>'
def bowl(cx, cy, w, f='#f4efe0', h=None):
    h = h or w * .5
    return path(f'M{cx-w},{cy} L{cx+w},{cy} Q{cx+w*.95},{cy+h} {cx},{cy+h} Q{cx-w*.95},{cy+h} {cx-w},{cy} Z', f)
def plate(cx=400, cy=400, rx=300, ry=110, f='#f4efe0'):
    return el(cx, cy, rx, ry, f) + el(cx, cy, rx - 50, ry - 25, '#fffdf5', 0, 'style="stroke-width:2.5"')
def spoon(x, y, rot=0):
    return g(rect(-6, 0, 12, 90, '#c9ced8', 6) + el(0, -8, 22, 30, '#c9ced8'), x, y, 1, rot)
def star(cx, cy, r1, r2, n, f):
    pts = [(cx + (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n - math.pi / 2), cy + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n - math.pi / 2)) for i in range(2 * n)]
    return poly([(round(x), round(y)) for x, y in pts], f)

# ---------- caring for the environment ----------
@d('kite-tangle')
def _():
    b = ''
    cols = ['#e8593b', '#4aa3df', '#f6c744']
    ps = ['M120,300 C220,80 330,520 440,260 C520,60 640,420 700,250', 'M150,380 C250,160 360,480 470,330 C560,200 600,480 680,330',
          'M200,200 C280,500 330,120 420,330 C500,520 560,150 650,360', 'M240,330 C320,230 370,420 460,230 C540,330 560,200 620,270']
    for i, p in enumerate(ps): b += f'<path class="o n" d="{p}" style="stroke:{cols[i % 3]};stroke-width:7"/>'
    b += poly([(110, 150), (170, 100), (230, 150), (170, 260)], '#e8593b') + line([(170, 100), (170, 260)], 3) + line([(130, 150), (210, 150)], 3)
    return b
@d('rubber-band')
def _(): return ring(400, 300, 230, 130, 26, '#f28c28', -10) + ring(400, 320, 150, 90, 20, '#e8593b', 40)
@d('mask')
def _():
    b = ring(150, 310, 70, 120, 14, '#f4efe0') + ring(650, 310, 70, 120, 14, '#f4efe0')
    b += rect(190, 190, 420, 240, '#7ec4e8', 40)
    for y in (240, 290, 340, 390): b += f'<line class="o" x1="205" y1="{y}" x2="595" y2="{y}" style="stroke-width:3;stroke:#4a8fb8"/>'
    return b
@d('bag-peels')
def _():
    b = path('M260,200 C240,160 270,130 300,150 L300,200 M540,200 C560,160 530,130 500,150 L500,200', 'none', 8)
    b += path('M240,200 L560,200 L590,500 Q400,540 210,500 Z', '#f4f8fb', 5)
    b += path('M290,240 C240,230 230,290 280,300 C300,270 330,260 290,240 Z', '#f28c28', 4) + path('M340,230 C400,200 460,230 440,270 C400,260 360,270 340,230 Z', '#e9c24a')
    b += path('M470,250 C520,230 550,280 520,310 C500,290 480,290 470,250 Z', '#f28c28') + el(400, 380, 55, 30, '#a9794a', 10) + el(320, 430, 40, 24, '#7ab648', -20) + el(480, 440, 45, 26, '#e9c24a', 20)
    return b
@d('bag-floating')
def _():
    b = path('M300,230 C280,170 330,120 370,170 M500,230 C520,170 470,120 430,170', 'none', 10)
    b += path('M280,230 L520,230 L540,380 Q400,420 260,380 Z', '#f4f8fb', 5)
    b += water(330, '#4aa3df').replace('<rect', '<rect fill-opacity=".75"', 1)
    return b + line([(120, 480), (160, 470), (200, 480)], 4, 'stroke="#ffffff"') + line([(560, 500), (600, 490), (640, 500)], 4, 'stroke="#ffffff"')
@d('bottle-cap')
def _():
    pts = []
    for i in range(48):
        r = 190 if i % 2 == 0 else 165
        a = i * math.pi / 24
        pts.append((round(400 + r * math.cos(a)), round(300 + r * math.sin(a))))
    return poly(pts, '#e8593b') + circ(400, 300, 135, '#f26a4b') + circ(400, 300, 95, '#e8593b') + el(340, 240, 40, 18, '#ffd6c8', -35)
@d('broken-bottle')
def _():
    b = ground(470, '#d9b77a')
    b += path('M330,470 L330,260 Q330,220 360,190 L370,110 L420,100 L430,150 L470,190 L470,260 L470,470 Z', '#4caf6a')
    b += poly([(370, 110), (385, 70), (400, 112), (415, 60), (430, 112), (445, 80), (470, 130), (420, 100)], '#4caf6a')
    b += el(355, 330, 10, 70, '#b9e8c6')
    b += poly([(520, 460), (580, 380), (620, 460)], '#7fd49a') + poly([(220, 465), (270, 400), (300, 465)], '#7fd49a') + poly([(600, 470), (660, 430), (700, 470)], '#4caf6a')
    return b
@d('soggy-newspaper')
def _():
    b = path('M180,180 Q250,140 330,170 Q420,130 500,175 Q600,150 640,200 Q660,300 620,380 Q640,440 560,470 Q470,500 400,460 Q320,500 240,470 Q160,430 190,350 Q150,260 180,180 Z', '#d8d2bf')
    for y in (230, 270, 310, 350, 390): b += f'<line class="o" x1="230" y1="{y}" x2="{560 - (y % 3) * 20}" y2="{y + 6}" style="stroke-width:5;stroke:#8f8f98"/>'
    b += rect(240, 190, 140, 24, '#8f8f98', 3) + el(300, 530, 14, 22, '#4aa3df') + el(480, 545, 12, 20, '#4aa3df') + el(380, 560, 10, 16, '#4aa3df')
    return b
@d('banana-peel')
def _():
    b = ground(520, '#d9b77a')
    for rot in (0, 120, 240):
        b += g(path('M0,0 C-70,-40 -80,-170 0,-230 C80,-170 70,-40 0,0 Z', '#f6c744') + line([(0, -20), (0, -200)], 3) + el(0, -222, 12, 14, '#7a5a3a'), 400, 330, 1, rot)
    b += circ(400, 330, 26, '#e8d9a0') + el(300, 330, 1, 1, '#000')
    return b
@d('fishing-net')
def _():
    b = '<defs><clipPath id="nc"><path d="M130,200 Q300,100 500,160 Q700,180 680,380 Q600,520 380,500 Q150,490 130,200 Z"/></clipPath></defs>'
    b += '<g clip-path="url(#nc)"><rect x="100" y="100" width="620" height="440" fill="#bfe3f5"/>'
    for i in range(-10, 30):
        b += f'<line x1="{100 + i * 40}" y1="100" x2="{100 + i * 40 + 440}" y2="540" style="stroke:#1f7a6a;stroke-width:5"/>'
        b += f'<line x1="{100 + i * 40}" y1="540" x2="{100 + i * 40 + 440}" y2="100" style="stroke:#1f7a6a;stroke-width:5"/>'
    b += '</g>' + path('M130,200 Q300,100 500,160 Q700,180 680,380 Q600,520 380,500 Q150,490 130,200 Z', 'none', 6)
    return b + circ(180, 170, 26, '#e8593b') + circ(640, 190, 26, '#e8593b') + circ(600, 480, 26, '#e8593b')
@d('chips-packet')
def _():
    b = path('M250,120 L550,120 L580,150 L570,450 L550,480 L250,480 L230,450 L220,150 Z', '#e8593b', 5)
    for x in range(250, 550, 20): b += f'<line class="o" x1="{x}" y1="120" x2="{x}" y2="150" style="stroke-width:3"/><line class="o" x1="{x}" y1="450" x2="{x}" y2="480" style="stroke-width:3"/>'
    b += el(400, 300, 120, 100, '#f6c744') + el(370, 280, 50, 36, '#e9a62e', 20) + el(440, 320, 50, 36, '#e9a62e', -20)
    return b + text(400, 430, 'CHIPS', 't')
@d('thread-spool')
def _():
    b = rect(260, 150, 280, 40, '#c8a46a', 10) + rect(260, 410, 280, 40, '#c8a46a', 10) + rect(300, 190, 200, 220, '#f4efe0', 10)
    for y in range(205, 410, 20): b += f'<line class="o" x1="300" y1="{y}" x2="500" y2="{y}" style="stroke-width:2.5;stroke:#b8b0a0"/>'
    b += path('M500,330 C600,350 640,450 560,500 C500,540 400,520 360,560', 'none', 4, 'style="stroke-width:4"')
    return b
@d('cloth-bag')
def _():
    b = path('M290,230 C280,60 520,60 510,230', 'none', 10)
    b += rect(220, 220, 360, 290, '#f2d28a', 14) + leaf(330, 215, 40, 18, -50) + leaf(470, 215, 40, 18, 230)
    b += path('M360,215 C350,180 380,170 390,215 Z', '#e8593b') + circ(300, 330, 30, '#7ab648') + circ(500, 400, 22, '#f28c28')
    b += line([(240, 440), (560, 440)], 3, 'stroke="#c9a458"')
    return b
@d('bin-lid')
def _():
    b = ground(520, '#d9b77a') + path('M270,230 L530,230 L500,520 L300,520 Z', '#4caf6a')
    b += path('M250,190 Q400,150 550,190 L540,235 L260,235 Z', '#2f8f52') + rect(370, 150, 60, 20, '#2f8f52', 8)
    for x in (340, 400, 460): b += f'<line class="o" x1="{x}" y1="270" x2="{x - 10 if x < 400 else x + 10 if x > 400 else x}" y2="490" style="stroke-width:4"/>'
    return b
@d('drain-plastic')
def _():
    b = ground(60, '#bdbdc5').replace('<line', '<line style="stroke:none"') + rect(110, 160, 580, 300, '#8f8f98', 10)
    for x in range(150, 680, 55): b += rect(x, 195, 34, 230, '#2a2d3e', 6)
    b += path('M200,330 C220,260 330,250 360,320 C340,380 230,390 200,330 Z', '#f4f8fb') + path('M420,250 C480,200 560,230 540,310 C500,330 440,320 420,250 Z', '#e8593b')
    b += rect(540, 330, 40, 110, '#7ec4e8', 14) + rect(550, 310, 20, 24, '#e8593b', 4)
    return b
@d('kite-sky')
def _():
    b = sky(600, '#bfe3f5') + el(150, 110, 70, 30, '#ffffff') + el(640, 160, 80, 30, '#ffffff')
    b += poly([(400, 60), (500, 200), (400, 340), (300, 200)], '#e8593b') + line([(400, 60), (400, 340)], 3) + line([(300, 200), (500, 200)], 3)
    b += path('M400,340 C380,400 430,430 400,480 C370,520 430,540 410,580', 'none', 5)
    for i, (x, y) in enumerate(((395, 400), (405, 460), (392, 520))): b += poly([(x - 18, y), (x + 18, y), (x, y + 24)], ['#f6c744', '#4aa3df', '#7ab648'][i]).replace('<polygon', '<polygon', 1)
    return b

# ---------- evolution ----------
@d('flat-teeth')
def _():
    b = path('M120,330 Q400,260 680,330 L680,520 L120,520 Z', '#f4a6b8')
    for i in range(5):
        x = 150 + i * 105
        b += path(f'M{x},330 L{x+95},330 L{x+90},230 L{x+5},230 Z', '#fffdf5')
        b += f'<line class="o" x1="{x+15}" y1="245" x2="{x+80}" y2="245" style="stroke-width:3;stroke:#8f8f98"/>'
    return b
@d('dino-prints')
def _():
    def pr(cx, cy, s=1):
        return g(poly([(-30, 20), (0, -80), (30, 20)], '#7a5a3a') + poly([(-80, 0), (-60, -70), (-30, 10)], '#7a5a3a') + poly([(30, 10), (60, -70), (80, 0)], '#7a5a3a') + el(0, 40, 36, 28, '#7a5a3a'), cx, cy, s)
    b = ground(60, '#e5c88e').replace('<line', '<line style="stroke:none"')
    b += g(pr(0, 0), 140, 400, .9) + g(pr(0, 0), 400, 250, .9) + g(pr(0, 0), 660, 400, .9)
    b += line([(190, 520), (610, 520)], 4) + arrow(190, 520, 610, 520)
    return b
@d('amber-insect')
def _():
    b = path('M180,330 C170,170 340,100 470,130 C650,150 680,330 600,440 C500,540 260,520 180,330 Z', '#f2a516', 6)
    b += path('M230,300 C240,200 330,150 420,160', 'none', 6, 'style="stroke:#ffd88a;stroke-width:12;opacity:.7"')
    b += g(el(0, 0, 80, 40, '#6b3a1a') + el(-90, 0, 28, 24, '#6b3a1a') + line([(-70, -20), (-60, -70)]) + line([(-10, -35), (0, -85)]) + line([(40, -35), (60, -80)]) + line([(-70, 20), (-60, 70)]) + line([(-10, 36), (0, 85)]) + line([(40, 35), (60, 80)]), 430, 320, 1, -10)
    return b
@d('rasam-pot')
def _():
    b = path('M200,260 L600,260 L570,500 Q400,540 230,500 Z', '#c9ced8', 5) + el(400, 262, 200, 40, '#e8593b') + el(400, 262, 170, 28, '#f28c28', 0, 'style="stroke-width:2"')
    b += ring(180, 330, 40, 40, 12, '#c9ced8') + ring(620, 330, 40, 40, 12, '#c9ced8')
    b += el(340, 262, 20, 10, '#7ab648', 20) + el(450, 270, 22, 10, '#7ab648', -15) + dot(400, 255, 6, '#2a2d3e') + dot(360, 280, 5, '#2a2d3e') + dot(480, 255, 5, '#2a2d3e')
    for x in (320, 400, 480): b += line([(x, 200), (x - 14, 160), (x + 10, 120)], 4, 'stroke="#b8b8c8"')
    return b
@d('duckling-swim')
def _():
    b = water(360, '#4aa3df') + el(400, 360, 180, 48, '#f6c744') + circ(520, 250, 72, '#f6c744') + path('M580,255 L660,275 L580,295 Z', '#f28c28') + dot(535, 235, 9)
    b += path('M300,330 Q360,230 430,330 Z', '#e9a62e') + line([(220, 400), (260, 392), (300, 400)], 4, 'stroke="#ffffff"') + line([(480, 410), (540, 400), (600, 410)], 4, 'stroke="#ffffff"')
    b += line([(215, 340), (180, 300)], 5)
    return b
@d('earth-hot')
def _():
    b = circ(400, 300, 230, '#5a3a30')
    for p in ('M250,230 C320,260 360,200 440,260 C500,300 540,260 570,320', 'M280,370 C340,330 400,400 470,350 C520,320 560,380 520,430', 'M400,90 C390,150 430,180 410,240'): b += f'<path d="{p}" fill="none" stroke="#f28c28" stroke-width="12" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#f6c744" stroke-width="4" stroke-linecap="round"/>'
    return b + circ(400, 300, 230, 'none')
@d('earth-oceans')
def _():
    b = circ(400, 300, 230, '#4aa3df') + el(310, 230, 70, 45, '#a9794a', -20) + el(500, 350, 80, 50, '#a9794a', 15) + el(360, 410, 40, 25, '#a9794a')
    b += el(480, 200, 70, 24, '#ffffff', -10) + el(300, 330, 60, 20, '#ffffff', 10)
    return b + circ(400, 300, 230, 'none')
@d('trilobite')
def _():
    b = ''
    b += path('M170,300 C170,160 340,120 400,150 C460,120 630,160 630,300 C630,440 460,480 400,450 C340,480 170,440 170,300 Z', '#8a7a9a')
    b += path('M170,300 C170,230 220,190 280,180 C320,220 320,380 280,420 C220,410 170,370 170,300 Z', '#6a5a7a')
    for x in range(330, 620, 42): b += f'<path class="o n" d="M{x},{150 + (x-330)*.0} Q{x+20},300 {x},{450 - 0}" style="stroke-width:4"/>'
    b += line([(400, 150), (400, 450)], 4) + circ(230, 250, 18, '#fff6e0') + dot(226, 250, 7) + circ(230, 350, 18, '#fff6e0') + dot(226, 350, 7)
    for y in (200, 260, 340, 400): b += line([(400 + (y - 300) * .3, y), (400, y)], 0)
    return b
@d('first-land-plants')
def _():
    b = ground(430, '#a9a090')
    for x, h in ((200, 220), (330, 300), (470, 250), (600, 200)):
        b += line([(x, 430), (x, 430 - h * .45), (x - 40, 430 - h * .75)], 9, 'stroke="#5fae4a"') + line([(x, 430 - h * .45), (x + 40, 430 - h * .8)], 9, 'stroke="#5fae4a"')
        b += circ(x - 40, 430 - h * .78, 17, '#9bd36a') + circ(x + 40, 430 - h * .83, 17, '#9bd36a')
    return b
@d('first-dinosaur')
def _():
    b = ground(470, '#d9b77a')
    b += path('M130,330 C260,310 320,250 450,260 C520,200 560,200 600,215 L650,245 L600,285 C570,300 540,300 520,300 C510,340 470,380 440,390 L450,470 L400,470 L380,390 C330,390 300,360 270,350 C230,360 160,360 130,330 Z', '#7ab648')
    b += line([(450, 390), (430, 470)], 14, 'stroke="#2f7a38"') + dot(590, 238, 9) + line([(450, 330), (520, 340)], 8) + path('M620,255 L650,245', 'none')
    b += line([(400, 470), (440, 470)], 8)
    return b
@d('first-flower')
def _():
    b = path('M400,600 C400,520 420,450 400,370', 'none', 14, 'style="stroke:#5fae4a;stroke-width:14"') + leaf(330, 500, 70, 24, -30) + leaf(480, 470, 70, 24, 20)
    for rot in range(0, 360, 45): b += g(el(0, -85, 42, 80, '#f4a6b8'), 400, 280, 1, rot)
    return b + circ(400, 280, 42, '#f6c744') + dot(385, 270, 5, '#e9a62e') + dot(415, 290, 5, '#e9a62e')

# ---------- food ----------
def heap(cx, cy, rx, ry, f, n=0, seed=1):
    return el(cx, cy, rx, ry, f)
FOODBG = '#fff6e0'
@d('dal')
def _(): return plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#e8b830') + el(400, 270, 150, 24, '#f2c94a', 0, 'style="stroke-width:2"') + el(340, 262, 20, 9, '#7ab648', 20) + dot(430, 270, 5, '#a9501a') + dot(380, 285, 5, '#a9501a') + dot(470, 258, 5, '#a9501a')
@d('milk')
def _():
    b = path('M290,120 L510,120 L480,520 L320,520 Z', '#f4f8fb', 5) + path('M297,200 L503,200 L480,520 L320,520 Z', '#ffffff') + el(400, 200, 103, 16, '#ffffff')
    return b + line([(320, 150), (330, 280)], 6, 'stroke="#d8e6f2"')
@d('curd')
def _(): return plate() + bowl(400, 270, 190, '#f4efe0') + el(400, 270, 190, 40, '#fffdf5') + path('M310,265 Q360,240 400,265 Q440,290 490,265', 'none', 4, 'style="stroke:#e8dcc0;stroke-width:5"') + el(400, 265, 190, 40, 'none')
@d('egg-whole')
def _(): return ground(480, '#e8d9a0') + el(330, 330, 120, 150, '#fff6e0', -10) + el(500, 360, 105, 135, '#e0b27a', 12) + el(290, 280, 20, 40, '#ffffff', -10)
@d('egg-boiled')
def _():
    b = plate()
    for cx, rot in ((300, -8), (500, 8)):
        b += g(path('M-100,40 C-100,-120 100,-120 100,40 C100,110 -100,110 -100,40 Z', '#fffdf5') + circ(0, 30, 52, '#f6c744') + el(-15, 15, 14, 10, '#fff1a8'), cx, 330, 1, rot)
    return b
@d('fish-raw')
def _():
    b = path('M120,300 C220,170 450,150 580,300 C450,450 220,430 120,300 Z', '#8fb4c8') + poly([(570, 300), (700, 200), (680, 300), (700, 400)], '#6a94ac')
    b += path('M300,175 C340,100 420,110 440,170 Z', '#6a94ac') + path('M300,420 C340,490 400,480 420,420 Z', '#6a94ac')
    for i in range(4): b += path(f'M{250+i*70},210 Q{290+i*70},300 {250+i*70},390', 'none', 3, 'style="stroke-width:3;stroke:#6a94ac"')
    return b + circ(210, 290, 20, '#fff6e0') + dot(205, 290, 9) + path('M165,320 Q190,340 230,330', 'none', 4)
@d('fish-fry')
def _():
    b = plate() + path('M180,370 C260,270 440,260 520,370 C440,460 260,460 180,370 Z', '#d9902e') + poly([(510, 370), (600, 300), (590, 370), (600, 440)], '#c47a20')
    for i in range(4): b += path(f'M{270+i*50},300 Q{295+i*50},370 {270+i*50},440', 'none', 3, 'style="stroke-width:3;stroke:#a9601a"')
    b += circ(230, 355, 12, '#fff6e0') + dot(228, 355, 5) + path('M620,300 L720,320 L660,390 Z', '#f6e050')
    return b
@d('paneer')
def _():
    b = plate()
    for x, y, r in ((300, 340, -8), (430, 320, 10), (370, 400, 4), (500, 400, -6), (260, 410, 12)):
        b += g(poly([(-45, -35), (45, -35), (60, -15), (60, 30), (-45, 30)], '#fffdf5') + poly([(-45, -35), (-30, -52), (60, -52), (60, -15), (45, -35)], '#f4efe0') + poly([(45, -35), (60, -52), (60, -15)], '#e8dcc0'), x, y, 1, r)
    return b
@d('groundnuts')
def _():
    def shell(x, y, r): return g(path('M-90,0 C-90,-45 -35,-45 -20,-20 C0,-35 90,-45 90,0 C90,45 0,40 -20,20 C-35,45 -90,45 -90,0 Z', '#d9ae6a') + line([(-60, -8), (-50, 12)], 3) + line([(30, -12), (40, 10)], 3) + line([(0, -20), (0, 20)], 3), x, y, 1, r)
    b = shell(300, 220, -15) + shell(500, 330, 12) + shell(300, 420, 8)
    for x, y in ((520, 190), (580, 230), (190, 330), (440, 470)): b += el(x, y, 28, 22, '#e8a89a', 30)
    return b
@d('rice')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + path('M215,270 C240,130 560,130 585,270 Z', '#ffffff')
    for x, y, r in ((330, 215, 20), (420, 190, -30), (480, 235, 40), (370, 250, -10), (440, 255, 60)): b += el(x, y, 14, 5, '#f0ead8', r, 'style="stroke-width:2"')
    return b
@d('ragi-mudde')
def _():
    return plate() + circ(400, 330, 105, '#5a3a2a') + el(370, 295, 34, 22, '#7a5a42', -20) + bowl(620, 380, 70, '#c9ced8') + el(620, 380, 70, 14, '#e8b830')
@d('chapati')
def _():
    b = plate() + circ(400, 370, 150, '#e6c68a') + circ(400, 370, 118, '#f0d49a', ) + circ(400, 335, 140, '#e6c68a')
    b = plate() + el(400, 340, 190, 110, '#ecd193')
    for x, y in ((320, 320), (420, 300), (480, 360), (360, 380), (520, 320)): b += el(x, y, 20, 10, '#b8873a', 10)
    return b
@d('jowar-roti')
def _():
    b = plate() + el(400, 340, 190, 110, '#f0e0b8')
    for x, y in ((330, 320), (430, 300), (480, 370), (360, 385)): b += el(x, y, 20, 9, '#c9a458', 10)
    return b + el(400, 340, 190, 110, 'none')
@d('thepla')
def _():
    b = plate() + path('M200,380 C200,220 600,220 600,380 Z', '#d6b86a')
    for x, y, c in ((300, 330, '#5a8a3a'), (380, 290, '#5a8a3a'), (450, 340, '#5a8a3a'), (520, 310, '#5a8a3a'), (350, 355, '#8f6a2a'), (480, 275, '#8f6a2a')): b += el(x, y, 14, 6, c, 20, 'style="stroke-width:2"')
    return b
@d('idli')
def _():
    b = plate()
    for x, y in ((300, 360), (430, 330), (360, 420)):
        b += path(f'M{x-85},{y} C{x-85},{y-90} {x+85},{y-90} {x+85},{y} C{x+85},{y+30} {x-85},{y+30} {x-85},{y} Z', '#fffdf5') + el(x - 20, y - 35, 24, 10, '#ffffff', -20, 'style="stroke:none"')
    return b + bowl(600, 330, 70, '#e8f0e0') + el(600, 330, 70, 14, '#7ab648')
@d('potato')
def _():
    b = ground(480, '#d9b77a')
    for x, y, rx, ry, r in ((300, 340, 130, 90, -15), (520, 370, 110, 80, 20)):
        b += el(x, y, rx, ry, '#c9985a', r)
    for x, y in ((260, 330), (350, 360), (500, 350), (560, 395)): b += el(x, y, 8, 5, '#7a5a3a')
    return b
@d('carrot')
def _():
    b = path('M300,180 C330,130 390,140 420,160 L650,420 C660,450 640,470 610,460 Z', '#f28c28') + path('M300,180 C330,130 390,140 420,160 L650,420 C660,450 640,470 610,460 Z', 'none')
    b = path('M330,150 C380,130 430,150 450,190 L640,500 C645,520 625,525 610,515 L340,260 C300,220 300,170 330,150 Z', '#f28c28')
    for i in range(5): b += line([(360 + i * 50, 200 + i * 50), (400 + i * 50, 200 + i * 50)], 4)
    for rot in (-40, -10, 25): b += g(el(0, -60, 20, 60, '#5fae4a'), 360, 160, 1, rot)
    return b
@d('tomato')
def _():
    b = circ(400, 330, 190, '#e8593b') + el(330, 250, 40, 22, '#ff9a86', -35)
    for rot in range(0, 360, 72): b += g(el(0, -40, 18, 44, '#5fae4a'), 400, 170, 1, rot)
    return b + circ(400, 175, 14, '#3f8a38')
@d('jalebi')
def _():
    b = plate()
    for cx, cy in ((310, 340), (490, 330), (400, 410)):
        for r, c in ((60, '#f28c28'), (36, '#fffdf5'), (30, '#f28c28'), (12, '#fffdf5')): pass
        b += circ(cx, cy, 70, '#f28c28') + circ(cx, cy, 50, '#fff6e0') + circ(cx, cy, 36, '#f28c28') + circ(cx, cy, 16, '#fff6e0')
        b += f'<path d="M{cx-70},{cy} A70,70 0 0 1 {cx+70},{cy}" fill="none" stroke="#c9650f" stroke-width="3"/>'
    return b
@d('sambar')
def _():
    b = plate() + bowl(400, 270, 200, '#c9ced8') + el(400, 270, 200, 42, '#d9702a') + el(400, 270, 165, 26, '#e88a3a', 0, 'style="stroke-width:2"')
    b += el(330, 262, 30, 10, '#f6a830', 0) + el(430, 275, 28, 10, '#f6a830', 0) + el(480, 258, 40, 8, '#7ab648', -10) + circ(380, 280, 8, '#c9503a') + circ(460, 285, 7, '#c9503a')
    return b
@d('rajma')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#a8402a')
    for x, y, r in ((330, 260, 20), (380, 280, -30), (430, 255, 40), (480, 275, 10), (350, 290, 60), (450, 285, -50)): b += el(x, y, 17, 10, '#7a2a1a', r, 'style="stroke-width:2"')
    return b
@d('chana-sundal')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#e8d19a')
    for x, y in ((320, 262), (370, 280), (420, 258), (470, 278), (350, 255), (440, 285), (390, 262)): b += circ(x, y, 13, '#d9b36a')
    b += el(500, 268, 30, 7, '#ffffff', 10) + el(300, 275, 20, 6, '#ffffff', -10) + el(400, 275, 24, 6, '#5fae4a', 5)
    return b
@d('moong-dal')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#8bbf4e')
    for x, y, r in ((320, 262, 20), (370, 282, -30), (420, 258, 40), (470, 278, 10), (350, 255, 60), (440, 285, -50), (400, 270, 0)): b += el(x, y, 14, 9, '#5f9a30', r, 'style="stroke-width:2"')
    return b
@d('curd-rice')
def _():
    return plate() + bowl(400, 270, 190, '#c9ced8') + path('M215,270 C240,130 560,130 585,270 Z', '#fffdf5') + circ(380, 195, 9, '#e8593b') + circ(420, 205, 9, '#e8593b') + circ(400, 185, 9, '#e8593b') + el(340, 220, 24, 8, '#5fae4a', 30) + el(470, 230, 24, 8, '#5fae4a', -30)
@d('dosa')
def _():
    b = plate() + path('M160,380 C260,280 480,230 640,300 C560,380 340,430 160,380 Z', '#e0a85a')
    b += path('M200,375 C300,310 480,270 620,305', 'none', 3, 'style="stroke-width:3;stroke:#b8782a"') + bowl(680, 440, 50, '#e8f0e0') + el(680, 440, 50, 10, '#7ab648')
    return b
@d('puttu')
def _():
    b = plate() + rect(300, 240, 200, 210, '#fffdf5', 12) + el(400, 240, 100, 24, '#ffffff')
    for y in (300, 360): b += f'<line class="o" x1="300" y1="{y}" x2="500" y2="{y}" style="stroke-width:3;stroke:#c9a458"/>'
    return b + el(400, 240, 100, 24, 'none') + el(400, 440, 70, 8, '#d9b36a') + el(420, 232, 60, 10, '#f4efe0') + el(600, 400, 120, 36, '#f6c744', 15)
@d('sweet-potato')
def _():
    b = ground(480, '#d9b77a')
    for x, y, rx, ry, r in ((320, 330, 190, 70, -12), (470, 400, 180, 65, 8)): b += el(x, y, rx, ry, '#b06a9a', r)
    return b + line([(200, 350), (230, 330)], 4, 'stroke="#8a4a7a"') + line([(380, 390), (420, 410)], 4, 'stroke="#8a4a7a"')
@d('beans-thoran')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#6aa83a')
    for x, y, r in ((320, 262, 20), (370, 280, -30), (420, 258, 40), (470, 278, 10), (350, 255, 60), (440, 285, -50)): b += el(x, y, 22, 7, '#4a8a2a', r, 'style="stroke-width:2"')
    for x, y in ((330, 275), (400, 265), (460, 262), (430, 282)): b += el(x, y, 14, 6, '#ffffff', 20, 'style="stroke-width:2"')
    return b
@d('palak')
def _():
    b = ''
    for x, y, rot in ((300, 330, -30), (420, 300, 0), (520, 340, 30)):
        b += g(path('M0,-210 C120,-170 110,10 0,60 C-110,10 -120,-170 0,-210 Z', '#3f9a42') + line([(0, 60), (0, -190)], 4) + line([(0, 100), (0, 60)], 10, 'stroke="#7ab648"'), x, y + 110, 1, rot)
    return b
@d('cucumber')
def _():
    b = path('M130,360 C130,280 600,200 680,280 C700,330 650,420 570,440 C400,480 130,440 130,360 Z', '#4a9a40') + el(400, 340, 6, 1, '#fff')
    for x, y in ((250, 350), (360, 370), (470, 340), (560, 360)): b += el(x, y, 8, 4, '#8bc86a', 0, 'style="stroke-width:2"')
    b += circ(600, 130, 80, '#cfe8a8') + circ(600, 130, 62, '#e8f4c8') + circ(300, 150, 70, '#cfe8a8') + circ(300, 150, 54, '#e8f4c8')
    for cx, cy in ((600, 130), (300, 150)):
        for i in range(6): b += circ(cx + 26 * math.cos(i), cy + 26 * math.sin(i), 6, '#fffdf5').replace('class="o"', 'class="o" style="stroke-width:2"')
    return b
@d('orange')
def _():
    b = circ(330, 340, 170, '#f28c28') + el(270, 270, 36, 20, '#ffbf7a', -35) + leaf(380, 170, 50, 22, -30) + circ(330, 180, 7, '#7a5a3a')
    b += circ(600, 330, 130, '#f28c28') + circ(600, 330, 108, '#ffd88a')
    for i in range(8): b += line([(600, 330), (600 + 108 * math.cos(i * math.pi / 4), 330 + 108 * math.sin(i * math.pi / 4))], 3, 'stroke="#f28c28"')
    return b + circ(600, 330, 14, '#fff6e0')
@d('payasam')
def _():
    b = plate() + path('M240,250 L560,250 L540,420 Q400,460 260,420 Z', '#c9ced8') + el(400, 250, 160, 36, '#f4e6c0') + el(400, 250, 130, 22, '#fff1d0', 0, 'style="stroke-width:2"')
    for x, y, r in ((350, 245, 20), (440, 252, -20), (400, 262, 50)): b += el(x, y, 18, 9, '#e8d19a', r, 'style="stroke-width:2"')
    return b + circ(380, 240, 7, '#6a3a2a') + circ(450, 240, 7, '#6a3a2a') + circ(410, 258, 7, '#6a3a2a')
@d('gulab-jamun')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#f2b34a')
    for x, y in ((330, 255), (410, 245), (480, 262), (370, 280), (440, 285)): b += circ(x, y, 34, '#7a3a1a') + el(x - 10, y - 12, 10, 5, '#b8683a', -30, 'style="stroke:none"')
    return b
@d('rasgulla')
def _():
    b = plate() + bowl(400, 270, 190, '#c9ced8') + el(400, 270, 190, 40, '#f2e0a8')
    for x, y in ((330, 255), (410, 245), (480, 262), (370, 280), (440, 285)): b += circ(x, y, 34, '#fffdf5') + el(x - 10, y - 12, 10, 5, '#ffffff', -30, 'style="stroke:none"')
    return b
@d('murukku')
def _():
    b = plate()
    for cx, cy in ((300, 350), (480, 320), (400, 420)):
        b += circ(cx, cy, 80, '#e8a83a') + circ(cx, cy, 58, '#fff6e0') + circ(cx, cy, 48, '#e8a83a') + circ(cx, cy, 26, '#fff6e0') + circ(cx, cy, 16, '#e8a83a')
    return b
@d('fizzy-drink')
def _():
    b = path('M290,170 L510,170 L480,520 L320,520 Z', '#f4f8fb', 5) + path('M298,230 L502,230 L480,520 L320,520 Z', '#6a3a2a') + el(400, 230, 102, 14, '#c9a458')
    for x, y, r in ((360, 320, 12), (430, 380, 10), (390, 450, 14), (450, 290, 8), (350, 410, 8)): b += circ(x, y, r, '#c9a458')
    b += line([(430, 230), (500, 80)], 12, 'stroke="#e8593b"')
    for x, y, r in ((340, 120, 12), (410, 90, 9), (460, 140, 8)): b += circ(x, y, r, 'none')
    return b
@d('samosa')
def _():
    b = path('M130,470 L400,100 L670,470 Z', '#d9902e') + path('M130,470 L400,100 L400,470 Z', '#e8a83a') + path('M130,470 L670,470', 'none')
    for x, y in ((330, 380), (400, 300), (470, 400), (400, 420), (520, 440), (280, 440)): b += el(x, y, 14, 8, '#b8681a', 20, 'style="stroke-width:2"')
    return b

# ---------- forces ----------
@d('lemon-half')
def _():
    b = el(400, 320, 200, 150, '#f6e050', -10) + el(400, 320, 165, 118, '#fff6b8', -10)
    for i in range(8): b += g(line([(0, 0), (150, 0)], 3, 'stroke="#e8c830"'), 400, 320, 1, i * 45 - 10)
    b += circ(400, 320, 14, '#fff6b8') + el(400, 520, 14, 22, '#f6e050') + el(330, 480, 11, 18, '#f6e050') + el(470, 490, 11, 18, '#f6e050')
    return b
def autobody(c='#2f8f52'):
    return (path('M-150,30 L-150,-70 Q-140,-150 -10,-150 Q110,-150 130,-80 L150,-20 L150,30 Z', '#f6c744')
            + path('M-130,-70 Q-125,-125 -20,-125 L-20,-60 L-130,-60 Z', '#2a2d3e') + path('M60,-120 Q110,-115 118,-75 L60,-75 Z', '#2a2d3e')
            + path('M-160,30 L160,30 L165,80 L-160,80 Z', c) + circ(-90, 90, 34, '#2a2d3e') + circ(-90, 90, 14, '#c9ced8') + circ(110, 92, 30, '#2a2d3e') + circ(110, 92, 12, '#c9ced8')
            + circ(160, 10, 10, '#fff6b8'))
@d('auto')
def _(): return ground(480, '#cfcfd6') + g(autobody(), 400, 340, 1.9)
@d('autos-row')
def _(): return ground(470, '#cfcfd6') + g(autobody(), 130, 360, .68) + g(autobody(), 400, 370, .68) + g(autobody(), 670, 360, .68)
@d('mango-falling')
def _():
    b = sky(600, '#bfe3f5') + path('M0,140 C200,120 400,160 560,100 L800,80', 'none', 20, 'style="stroke:#7a5a3a;stroke-width:22"')
    b += leaf(220, 100, 80, 30, 20) + leaf(380, 150, 80, 30, -10) + leaf(560, 80, 80, 30, 30) + leaf(680, 120, 70, 26, -20)
    b += line([(300, 150), (300, 210)], 6) + el(300, 270, 55, 70, '#f6a830', 10) + el(280, 240, 14, 28, '#ffd88a', 10)
    b += line([(500, 120), (500, 170)], 6) + el(500, 230, 55, 70, '#7ab648', -5)
    b += g(el(0, 0, 55, 70, '#f6c744') + el(-20, -30, 14, 24, '#fff1a8'), 420, 450, 1, 20) + line([(420, 340), (420, 370)], 4) + line([(380, 330), (380, 360)], 4)
    return b
@d('paper-boat')
def _():
    b = sky(600, '#e6eef2') + rect(0, 380, 800, 220, '#8f8f98', 0) + rect(0, 400, 800, 170, '#4aa3df', 0)
    for x in range(40, 800, 140): b += line([(x, 440), (x + 40, 425), (x + 80, 440)], 4, 'stroke="#ffffff"') + line([(x + 50, 500), (x + 90, 485), (x + 130, 500)], 4, 'stroke="#ffffff"')
    b += poly([(220, 360), (580, 360), (520, 440), (280, 440)], '#fffdf5') + poly([(400, 140), (470, 360), (330, 360)], '#fffdf5') + line([(400, 140), (400, 360)], 3)
    return b
@d('soap-bubble')
def _():
    b = ''
    for cx, cy, r, c in ((360, 280, 170, '#bfe3f5'), (590, 190, 70, '#f4d6f0'), (620, 400, 50, '#d6f4d8')):
        b += circ(cx, cy, r, c).replace('class="o"', 'class="o" style="fill-opacity:.55"') + el(cx - r * .4, cy - r * .45, r * .22, r * .12, '#ffffff', -40, 'style="stroke:none"')
        b += f'<path d="M{cx - r * .8},{cy + r * .2} A{r * .82},{r * .82} 0 0 0 {cx - r * .1},{cy + r * .8}" fill="none" stroke="#f4a6b8" stroke-width="6" stroke-linecap="round"/>'
    return b
@d('clothes-clip')
def _():
    b = line([(60, 150), (740, 150)], 6) + path('M180,160 L620,160 L640,520 L160,520 Z', '#4aa3df')
    for x in (230, 330, 430, 530): b += f'<line x1="{x}" y1="300" x2="{x}" y2="500" stroke="#7ec4e8" stroke-width="10"/>'
    b += g(path('M-30,-110 L30,-110 L35,10 L-35,10 Z', '#f6c744') + path('M-35,10 L35,10 L28,110 L-28,110 Z', '#f6c744') + circ(0, 10, 16, '#c9ced8'), 400, 160, 1)
    return b
@d('rice-sack')
def _():
    b = path('M260,160 Q230,300 230,450 Q400,520 570,450 Q570,300 540,160 Q400,200 260,160 Z', '#e0c48a') + path('M270,160 Q400,110 530,160 Q400,200 270,160 Z', '#cdb078')
    b += line([(270, 175), (530, 175)], 8, 'stroke="#7a5a3a"') + el(400, 340, 110, 70, '#fff6e0') + text(400, 355, 'RICE', 't')
    return b

# ---------- habitats ----------
@d('shark')
def _():
    b = water(100, '#9ad0ec').replace('<line', '<line style="stroke:none"')
    b += path('M100,320 C220,230 440,200 560,280 L700,200 L670,300 L720,400 L560,330 C420,420 220,420 100,320 Z', '#8f9aaa') + path('M130,330 C250,380 420,390 540,330 C420,420 220,420 130,330 Z', '#fff6e0')
    b += poly([(330, 240), (400, 120), (440, 250)], '#7a8598') + poly([(330, 370), (270, 440), (400, 380)], '#7a8598')
    b += circ(210, 300, 12, '#ffffff') + dot(208, 300, 6)
    for x in (260, 280, 300): b += line([(x, 330), (x + 8, 350)], 3)
    return b
@d('camel')
def _():
    b = ground(470, '#e8c98a') + path('M250,200 C300,120 360,200 400,240 C470,120 540,140 560,240 C600,250 600,330 570,370 L580,450 L540,450 L520,380 L330,380 L330,450 L290,450 L260,360 Q220,300 250,200 Z', '#c9985a')
    b = ground(470, '#e8c98a') + path('M170,300 C150,240 200,180 250,190 C290,120 380,120 400,200 C430,110 540,100 560,220 C600,260 620,330 580,380 L590,450 L550,450 L530,390 L400,400 L395,460 L355,460 L350,390 L270,380 L275,450 L235,450 L215,370 C180,350 160,330 170,300 Z', '#c9985a')
    b = ground(470, '#e8c98a') + path('M130,200 C150,170 190,170 200,200 L210,250 C260,280 300,170 360,200 C380,120 420,120 440,200 C480,180 580,200 640,260 L650,380 L620,470 L580,470 L560,400 L400,410 L400,470 L360,470 L340,400 L260,400 L250,470 L210,470 L210,320 C180,320 160,290 160,270 L130,260 Z', '#c9985a')
    return b + dot(150, 225, 7) + line([(450, 200), (450, 200)], 1)

def pondscene(): return sky(330, '#bfe3f5') + water(330, '#4aa3df')
def desertscene(): return sky(380, '#fde9b0') + ground(380, '#e8c98a')
def fish(x, y, s=1, rot=0, c='#f28c28'): return g(el(0, 0, 90, 46, c) + poly([(80, 0), (140, -40), (140, 40)], c) + circ(-50, -8, 9, '#fff6e0') + dot(-52, -8, 4), x, y, s, rot)
def camelbody():
    return (path('M60,40 C40,-10 110,-60 170,-40 C200,-110 270,-110 285,-30 C330,-60 400,-40 430,20 L440,110 L400,200 L365,200 L370,110 L240,110 L245,200 L205,200 L190,110 L150,110 L145,200 L105,200 L90,110 C60,110 40,80 60,40 Z', '#c9985a')
            + path('M60,40 L30,-40 C20,-90 70,-110 100,-70 L120,-20', '#c9985a') + dot(70, -70, 6))
@d('camel')
def _(): return ground(470, '#e8c98a') + sky(470, '#fde9b0').replace('<rect', '<rect', 1) + ground(470, '#e8c98a') + g(camelbody(), 190, 230, 1.35)

@d('hab-fish-sand')
def _():
    b = desertscene() + fish(400, 420, 1.2, -15)
    return b + line([(250, 330), (230, 300)], 4) + line([(560, 330), (580, 300)], 4) + circ(650, 80, 50, '#f6c744')
@d('hab-camel-pond')
def _(): return pondscene() + g(camelbody(), 200, 190, 1.1) + water(390, '#4aa3df').replace('<rect', '<rect fill-opacity=".92"', 1) if False else pondscene() + g(camelbody(), 200, 150, 1.1) + f'<rect x="0" y="430" width="800" height="170" fill="#4aa3df"/>' + line([(60, 500), (100, 488), (140, 500)], 4, 'stroke="#ffffff"') + line([(560, 520), (600, 508), (640, 520)], 4, 'stroke="#ffffff"') + f'<line x1="0" y1="430" x2="800" y2="430" class="o"/>'
@d('hab-lotus-sand')
def _():
    b = desertscene()
    b += path('M400,470 C400,420 395,380 400,330', 'none', 12, 'style="stroke:#5fae4a;stroke-width:12"')
    for rot in range(-60, 61, 30): b += g(el(0, -60, 36, 70, '#f4a6b8'), 400, 340, 1, rot)
    b += leaf(310, 470, 60, 18, -10) + leaf(500, 470, 60, 18, 10) + el(200, 520, 40, 8, '#c9a458') + circ(660, 90, 50, '#f6c744')
    return b + path('M330,420 L330,470 M470,430 L470,470', 'none', 3) + line([(300, 425), (260, 440), (280, 470)], 4, 'stroke="#8a6a3a"') + text(400, 570, 'dry sand', 's')
@d('hab-cactus-pond')
def _():
    b = pondscene() + f'<rect x="0" y="330" width="800" height="270" fill="#4aa3df"/>' + line([(60, 400), (100, 388), (140, 400)], 4, 'stroke="#ffffff"')
    b += f'<line x1="0" y1="330" x2="800" y2="330" class="o"/>'
    b += rect(360, 110, 80, 400, '#4a9a40', 36) + rect(230, 230, 40, 120, '#4a9a40', 20) + rect(230, 300, 170, 36, '#4a9a40', 18) + rect(530, 180, 40, 150, '#4a9a40', 20) + rect(400, 270, 170, 36, '#4a9a40', 18)
    for x, y in ((380, 160), (420, 220), (380, 300), (420, 380), (250, 260), (550, 220)): b += line([(x, y), (x + 14, y - 10)], 3) + line([(x, y), (x - 14, y - 10)], 3)
    return b + circ(400, 100, 22, '#f4a6b8')
@d('hab-frog-desert')
def _():
    b = desertscene()
    b += path('M240,450 C220,330 360,290 460,320 C560,330 590,420 540,460 C500,490 280,500 240,450 Z', '#7ab648') + circ(330, 310, 36, '#7ab648') + circ(440, 305, 36, '#7ab648') + circ(330, 305, 15, '#fff6e0') + circ(440, 300, 15, '#fff6e0') + dot(330, 305, 7) + dot(440, 300, 7)
    b += path('M300,400 Q380,440 470,400', 'none', 5) + path('M240,450 L180,490 L250,495 Z', '#7ab648') + path('M540,450 L610,490 L520,500 Z', '#7ab648')
    for x, y in ((330, 370), (420, 360), (500, 390)): b += circ(x, y, 12, '#5a9a3a')
    return b + circ(670, 90, 50, '#f6c744')
@d('hab-palm-forest')
def _():
    b = '<rect width="800" height="600" fill="#2f6a3a"/>' + ground(480, '#4a3a2a')
    for x in (60, 180, 640, 740): b += rect(x - 25, 50, 50, 430, '#3a5a2a', 6) + el(x, 70, 70, 50, '#1f5a2a')
    b += path('M420,480 C400,380 440,300 410,200', 'none', 28, 'style="stroke:#a9794a;stroke-width:28"')
    for rot in (-80, -40, 0, 40, 80): b += g(path('M0,0 C60,-80 160,-60 200,20 C140,-30 60,-30 0,0 Z', '#7ab648'), 410, 190, 1, rot - 20)
    return b + circ(395, 215, 22, '#7a5a3a') + circ(430, 215, 22, '#7a5a3a')
@d('hab-moss-rock')
def _():
    b = desertscene() + path('M130,470 C120,320 300,240 450,250 C610,260 690,350 670,470 Z', '#9a8a7a')
    for x, y in ((260, 300), (360, 270), (470, 275), (570, 320), (320, 340)): b += circ(x, y, 34, '#4a9a40') + circ(x + 20, y - 14, 22, '#5fae4a')
    return b + circ(690, 80, 50, '#f6c744')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
