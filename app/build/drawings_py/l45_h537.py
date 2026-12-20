"""Code-drawn diagrams for batch h537 (flat style). python3 app/build/drawings_py/l45_h537.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

OUT = {}
def reg(uid, key):
    def d(f):
        OUT[f'{uid}__{key}.svg'] = wrap(f())
        return f
    return d

def rect(x, y, w, h, f, rx=0, extra=''):
    if 'stroke="none"' in extra: return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
def pth(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(d, col=INK, w=2.5, f='none'): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def hexpts(cx, cy, r, rot=0): return [(round(cx + r * math.cos(math.radians(60 * i + rot)), 1), round(cy + r * math.sin(math.radians(60 * i + rot)), 1)) for i in range(6)]
def sky(f='#bfe6f5', h=600): return f'<rect width="800" height="{h}" fill="{f}"/>'
def table(f='#e8c88e'): return f'<rect width="800" height="600" fill="{f}"/>'
def sun(x, y, r=40): 
    b = ''.join(f'<line x1="{x+(r+8)*math.cos(a*math.pi/6):.0f}" y1="{y+(r+8)*math.sin(a*math.pi/6):.0f}" x2="{x+(r+26)*math.cos(a*math.pi/6):.0f}" y2="{y+(r+26)*math.sin(a*math.pi/6):.0f}" stroke="#f2a900" stroke-width="5" stroke-linecap="round"/>' for a in range(12))
    return b + circ(x, y, r, '#ffd23f')
def cloud(x, y, s=1, f='#fff'):
    return g(el(-30, 8, 38, 26, f) + el(10, -6, 44, 34, f) + el(48, 10, 36, 24, f) + rect(-52, 8, 120, 26, f, 0, 'stroke="none"') , x, y, s)
def tree(x, y, s=1, f='#4a9a3c'):
    return g(rect(-14, -10, 28, 130, '#8b5a2b', 6) + circ(0, -50, 70, f) + circ(-50, -10, 45, f) + circ(50, -10, 45, f), x, y, s)
def palm(x, y, s=1):
    b = pth('M-8,140 Q0,60 6,0 L16,0 Q10,70 12,140 Z', '#a9794a')
    for a in (-160, -120, -60, -20, 20, 200):
        b += pth('M10,0 Q60,-40 110,-5 Q60,-20 10,6 Z', '#3f9a45', f'transform="rotate({a} 10 0)"')
    return g(b + circ(8, 8, 10, '#6b4a2a') + circ(22, 10, 10, '#6b4a2a'), x, y, s)
def ground(y=480, f='#9ccf6a'): return rect(-10, y, 820, 130, f, 0, 'stroke="none"') + f'<line x1="-10" y1="{y}" x2="810" y2="{y}" stroke="{INK}" stroke-width="4"/>'

# ---------- flat-lay items (each drawn at 0,0 centre) ----------
def phone(label='00:30'):
    return rect(-55, -95, 110, 190, '#33384d', 14) + rect(-45, -75, 90, 135, '#dff3ff', 4) + text(0, -2, label, 's') + circ(0, 78, 8, '#8a90a8')
def notebook_open():
    b = rect(-150, -100, 150, 200, '#fffdf5', 4) + rect(0, -100, 150, 200, '#fffdf5', 4)
    for y in range(-70, 90, 28): b += thin(f'M-130,{y} H-20 M20,{y} H130', '#9bb6d8', 2)
    return b + f'<line x1="0" y1="-100" x2="0" y2="100" stroke="{INK}" stroke-width="4"/>'
def pencil(L=170):
    return poly([(-L/2, -9), (L/2 - 30, -9), (L/2, 0), (L/2 - 30, 9), (-L/2, 9)], '#f2c53d') + poly([(L/2 - 30, -9), (L/2, 0), (L/2 - 30, 9)], '#f0d2a0') + poly([(L/2 - 12, -3.5), (L/2, 0), (L/2 - 12, 3.5)], INK) + rect(-L/2 - 14, -9, 14, 18, '#e8593b', 3)
def paper(w=190, h=250, col='#fffdf5'): return rect(-w/2, -h/2, w, h, col, 3)
def crayons(n=6):
    cols = ['#e8593b', '#f2a900', '#f2d83d', '#5fae4a', '#3b8fd9', '#8a5cc2']
    return rect(-80, -40, 160, 80, '#f0d2a0', 6) + ''.join(rect(-70 + i * 24, -30, 18, 60, cols[i % 6], 3) for i in range(n))
def cup(f='#cfd6e6', fill=None):
    b = el(0, 0, 50, 50, f) + el(0, 0, 38, 38, fill or '#7a5230')
    return b
def cup_soil(): return el(0, 0, 55, 55, '#cfd6e6') + el(0, 0, 43, 43, '#6b4528') + ''.join(dot(x, y, 4, '#523218') for x, y in ((-12, -10), (14, 6), (-4, 18), (10, -20)))
def sieve(): 
    b = circ(0, 0, 62, '#cfd6e6') + circ(0, 0, 50, '#f1f4fa')
    for i in range(-40, 41, 12): b += thin(f'M{i},-38 V38 M-38,{i} H38', '#9aa3b8', 1.8)
    return b
def jug_top(): return el(0, 0, 50, 50, '#bfe3f5') + el(0, 0, 38, 38, '#7cc4ee') + pth('M45,-12 Q75,0 45,12', 'none')
def bowl(f='#6b4528'): return circ(0, 0, 68, '#e8c88e') + circ(0, 0, 52, f)
def jar_top(): return circ(0, 0, 70, '#dff3ff') + circ(0, 0, 58, '#f5fbff') + thin('M-40,-20 Q-20,-45 10,-48', '#9cc', 3)
def lens(): return circ(-10, -10, 58, '#e8f7ff') + circ(-10, -10, 46, '#d4f0fb') + pth('M30,30 L82,82', 'none', 'style="stroke-width:12"') + thin('M-40,-30 Q-30,-45 -10,-48', '#fff', 5)
def seedpile(n=14, col='#b7c447', rx=9, ry=6):
    out = ''
    for i in range(n):
        a = i * 2.4; r = 8 + 5.5 * math.sqrt(i) * 2.2
        out += el(round(r * math.cos(a)), round(r * math.sin(a) * .8), rx, ry, col, i * 37 % 180)
    return out
def mango(col='#f2b21a', blush='#e8743b'):
    return pth('M-62,6 Q-52,-50 6,-50 Q70,-44 68,6 Q62,52 0,52 Q-52,50 -62,6 Z', col) + pth('M30,-44 Q64,-30 62,10 Q58,40 30,48 Q50,0 30,-44 Z', blush) + thin('M-10,-50 Q-12,-68 -24,-72', '#5a8a3a', 4) + leaf(-34, -72, 24, 10, -20)
def label(txt, w=110, f='#fffdf5'): return rect(-w/2, -17, w, 34, f, 4) + text(0, 8, txt, 's')
def place(items):
    return ''.join(g(b, x, y, s, r) for b, x, y, *rest in items for s, r in [(rest[0] if rest else 1, rest[1] if len(rest) > 1 else 0)])
def tag(x, y, s): return text(x, y, s, 's')

# 1
@reg('sci.nothing-and-forever.zero.L3', 'term.12')
def _():
    b = sky('#fff6e0')
    b += pth('M300,160 Q300,130 330,130 H470 Q500,130 500,160 V500 Q500,540 460,540 H340 Q300,540 300,500 Z', '#aeb8c9')
    b += pth('M326,175 H474 V492 Q474,515 452,515 H348 Q326,515 326,492 Z', '#fff6e0')
    for x, y in ((312, 300), (488, 380), (312, 440), (488, 230), (400, 524)): b += dot(x, y, 2.5, '#9aa3b8')
    b += pth('M345,230 H455 V490 Q455,498 447,498 H353 Q345,498 345,490 Z', '#e08a3c')
    b += thin('M385,205 Q370,180 390,160 M420,205 Q405,180 425,155', INK, 3)
    b += rect(325, 90, 150, 44, '#5b7fd1', 10)
    b += line([(300, 300), (230, 300)]) + text(100, 308, 'empty gap', 't', 'start')
    b += line([(400, 380), (560, 380)]) + text(570, 388, 'hot tea', 't', 'start')
    return b

@reg('sci.nothing-and-forever.zero.L3', 'flow.old1')
def _():
    return table() + place([(phone(), 140, 290, 1.5, -6), (notebook_open(), 500, 270, 1.2, -4), (pencil(240), 480, 520, 1.2, -8)])

# ---- symmetry
@reg('sci.patterns-symmetry.symmetry-in-nature.L3', 'term.14')
def _():
    book = rect(-110, -75, 220, 150, '#3b8fd9', 8) + rect(-110, -75, 26, 150, '#2c6aa8', 6) + rect(-60, -40, 120, 34, '#fff6e0', 4) + thin('M-50,20 H60 M-50,40 H30', '#fff6e0', 4)
    b = sky('#fff6e0') + rect(0, 380, 800, 220, '#e8c88e', 0, 'stroke="none"') + f'<line x1="0" y1="380" x2="800" y2="380" stroke="{INK}" stroke-width="4"/>'
    b += g(book, 560, 450, 1, 0).replace('<g ', '<g opacity=".3" stroke-dasharray="10 8" ', 1)
    b += g(book, 190, 450)
    b += arrow(330, 450, 440, 450)
    b += text(385, 500, 'slides, no turn', 's')
    return b

@reg('sci.patterns-symmetry.symmetry-in-nature.L3', 'term.15')
def _():
    b = rect(0, 0, 800, 600, '#8a5a1c', 0, 'stroke="none"')
    r = 62; w = r * math.sqrt(3)
    for row in range(-1, 8):
        for col in range(-1, 9):
            cx = col * w + (w / 2 if row % 2 else 0); cy = row * r * 1.5
            f = '#f2b21a' if (row + col) % 5 else '#e8982a'
            b += f'<polygon points="{" ".join(f"{x},{y}" for x, y in hexpts(cx, cy, r - 4, 30))}" fill="{f}" stroke="#a8761c" stroke-width="5" stroke-linejoin="round"/>'
    return b

@reg('sci.patterns-symmetry.symmetry-in-nature.L3', 'story.2')
def _():
    b = sky('#f3ead7') + rect(0, 470, 800, 130, '#c9b99a', 0, 'stroke="none"') + f'<line x1="0" y1="470" x2="800" y2="470" stroke="{INK}" stroke-width="4"/>'
    b += rect(40, 40, 330, 430, '#9aa7b8', 4) + rect(55, 55, 145, 415, '#bcc8d6') + rect(200, 55, 155, 415, '#bcc8d6') + rect(190, 230, 20, 36, '#e8593b', 6) + circ(200, 300, 0, '#000')
    b += pth('M470,400 L490,520 H640 L660,400 Z', '#c8643a') + rect(455, 385, 220, 30, '#b5532b', 6)
    for sx, sy in ((520, 330), (620, 340)): b += thin(f'M565,385 L{sx},{sy}', '#3f8a3a', 5)
    b += leaf(500, 350, 28, 13, -20) + leaf(630, 360, 28, 13, 20) + leaf(560, 380, 26, 12, 0)
    for cx, cy, ph in ((520, 310, 0), (600, 300, 12), (640, 345, 5), (560, 265, 20), (500, 360, 30)):
        for k in range(5):
            a = ph + k * 72
            b += el(round(cx + 20 * math.cos(math.radians(a - 90)), 1), round(cy + 20 * math.sin(math.radians(a - 90)), 1), 17, 13, '#f06aa6', a)
        b += circ(cx, cy, 7, '#fff1a8')
    return b

@reg('sci.patterns-symmetry.symmetry-in-nature.L3', 'story.4')
def _():
    b = rect(0, 0, 800, 600, '#cfe2ee', 0, 'stroke="none"') + el(400, 310, 360, 250, '#aeb8c9') + el(400, 300, 330, 225, '#e9f6fb')
    b += f'<polygon points="{" ".join(f"{x},{y}" for x, y in hexpts(400, 300, 62, 0))}" fill="#fff" fill-opacity=".7" stroke="{INK}" stroke-width="4"/>'
    for i in range(6):
        c = hexpts(400, 300, 107, 30)[i]
        b += f'<polygon points="{" ".join(f"{x},{y}" for x, y in hexpts(c[0], c[1], 62, 0))}" fill="#fff" fill-opacity=".7" stroke="{INK}" stroke-width="4"/>'
    rim = [(130, 300, 60, 40, 0), (190, 160, 55, 38, 40), (330, 105, 50, 34, 10), (480, 100, 55, 36, -10), (640, 160, 55, 40, -40), (680, 300, 55, 38, 70), (640, 440, 55, 38, 40), (490, 500, 55, 34, 5), (330, 500, 58, 38, -10), (180, 440, 55, 40, -35)]
    for x, y, rx, ry, r in rim: b += el(x, y, rx, ry, '#fff', r, 'fill-opacity=".6"')
    for cx, cy, col in ((350, 270, '#f06aa6'), (440, 330, '#4fb3e8'), (400, 215, '#f2d83d'), (500, 260, '#5fd08a'), (150, 290, '#a07ae0'), (660, 300, '#f06aa6')):
        b += thin(f'M{cx-24},{cy} Q{cx},{cy-22} {cx+24},{cy}', col, 6)
    b += text(400, 305, 'six sides', 's') + text(130, 340, 'lopsided', 's')
    return b

# ---- soil
@reg('sci.planet-earth.soil-and-crops.L3', 'term.14')
def _():
    b = sky('#cfeaf7') + pth('M0,200 L560,470 L800,470 V600 H0 Z', '#9ccf6a')
    b += pth('M0,200 L560,470 L800,470 L800,600 L0,600 Z', '#9ccf6a')
    b += pth('M0,260 L540,520 L800,520 V600 H0 Z', '#a9794a')
    b += pth('M150,262 L610,486 L560,520 L110,300 Z', '#7a4a22')
    b += pth('M190,290 L580,490', 'none', 'stroke="#b88a5a" stroke-width="16" style="stroke-linecap:round"')
    for x, y in ((250, 300), (340, 346), (430, 392), (520, 438)):
        b += thin(f'M{x},{y} q15,-8 30,0 q15,8 30,0', '#c7a070', 4)
    b += pth('M560,505 Q640,470 760,520 Q700,545 580,545 Z', '#b88a5a')
    for x, y in ((90, 210), (30, 215)): b += leaf(x, y, 22, 9, -10)
    b += arrow(380, 330, 470, 372) + text(180, 190, 'deep groove', 's', 'start') + text(560, 575, 'soil carried down', 's')
    return b

@reg('sci.planet-earth.soil-and-crops.L3', 'expl.9')
def _():
    b = sky('#cfeaf7') + sun(700, 90, 36)
    b += pth('M0,300 L440,433 V470 L500,470 L800,560 V600 H0 Z', '#8a5a30')
    b += pth('M0,300 L440,433 H500 L800,545 V560 L500,470 L440,470 V433 L0,300 Z', '#9ccf6a', 'opacity="0"')
    b += pth('M150,360 H450 V433 L150,345 Z', '#d6a56c') + thin('M200,372 q15,-8 30,0 t30,0 t30,0 t30,0 t30,0', '#fff6e0', 3) + thin('M0,300 L450,433', INK, 4)
    b += pth('M198,360 H450 V380 H225 Z', '#cfa070', 'opacity="0"')
    b += pth('M300,392 L440,433 V415 Q380,415 300,392 Z', '#7a4a22')
    for x, y, r in ((470, 440, 26), (470, 395, 26), (455, 420, 22), (490, 420, 22), (472, 360, 22)): b += el(x, y, r, r - 4, '#aab1be')
    b += pth('M520,478 L640,512 H600 L520,490 Z', '#d9ecf3')
    for x, yy in ((60, 313), (110, 328), (570, 482), (650, 506), (730, 530)):
        b += thin(f'M{x},{yy} V{yy-55}', '#3f8a3a', 6) + leaf(x - 16, yy - 45, 18, 8, -30) + leaf(x + 16, yy - 53, 18, 8, 30)
    b += text(470, 320, 'stone check dam', 's')
    b += text(280, 420, 'brown water slows', 's') + text(280, 560, 'soil settles here', 's')
    b += text(640, 340, 'plants grow', 's') + text(640, 366, 'in settled soil', 's')
    return b

@reg('sci.planet-earth.soil-and-crops.L3', 'flow.a6')
def _():
    return table() + place([(cup_soil(), 110, 150, 1.4), (cup_soil(), 110, 400, 1.4), (sieve(), 330, 160, 1.4), (jar_top(), 330, 410, 1.5), (bowl(), 590, 160, 1.3), (jug_top(), 590, 410, 1.7)])

# ---- photosynthesis / plants
@reg('sci.plants.photosynthesis.L3', 'story.2')
def _():
    b = sky('#cfeaf7') + sun(120, 90, 36) + ground(470, '#d9c28a')
    b += tree(400, 250, 1.5)
    b += rect(150, 360, 500, 150, '#c8643a', 0)
    for r in range(5):
        y = 360 + r * 30
        b += f'<line x1="150" y1="{y}" x2="650" y2="{y}" stroke="{INK}" stroke-width="2.5"/>'
        for x in range(150 + (r % 2) * 25, 650, 50): b += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+30}" stroke="{INK}" stroke-width="2.5"/>'
    b += rect(335, 380, 130, 130, '#4a4f68', 4)
    for x in range(355, 465, 22): b += f'<line x1="{x}" y1="380" x2="{x}" y2="510" stroke="#1f2440" stroke-width="6"/>'
    b += rect(335, 430, 130, 10, '#2c3048', 0) + rect(385, 438, 30, 28, '#f2b21a', 6) + thin('M392,438 v-12 a8,8 0 0 1 16,0 v12', INK, 4)
    b += rect(560, 250, 150, 60, '#fff6e0', 6) + rect(628, 310, 14, 60, '#8b5a2b') + text(635, 290, 'PRIVATE', 's')
    return b

@reg('sci.plants.plant-parts.L3', 'expl.16')
def _():
    b = rect(0, 0, 800, 600, '#3d4a7a', 0, 'stroke="none"')
    for x, y in ((40, 40), (380, 60), (450, 300), (780, 90), (300, 560), (700, 560), (120, 300), (560, 130)): b += dot(x, y, 2.5, '#fff6e0')
    spec = [(140, '#ffd23f', '#3f9a45', '#c9d96a', 'ground'), (400, '#ff5a3c', '#1b1b24', '#c98a6a', ''), (660, '#cfe8ff', '#f08a2c', '#6a8fbf', '')]
    for cx, star, pc, gc, _l in spec:
        r = 24 if star != '#ffd23f' else 28
        b += circ(cx - 60, 90, r, star)
        b += circ(cx, 380, 95, gc)
        for k in (-45, -15, 15, 45):
            ang = math.radians(k - 90); x = cx + 95 * math.cos(ang); y = 380 + 95 * math.sin(ang)
            b += g(thin('M0,0 V-30', INK, 4) + leaf(-12, -26, 14, 6, -35, pc) + leaf(12, -34, 14, 6, 35, pc), round(x), round(y), 1.4, k)
    b += text(140, 540, 'yellow star', 's') + text(400, 540, 'red star', 's') + text(660, 540, 'blue-white star', 's')
    b = b.replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#3d4a7a"')
    return b

@reg('sci.plants.plant-parts.L3', 'story.3')
def _():
    b = sky('#efe6cf') + ground(500, '#cfd6a0')
    b += thin('M400,520 V200', '#7f9a5a', 8) + thin('M400,330 Q330,300 300,250 M400,380 Q470,340 500,290', '#7f9a5a', 6)
    for cx, cy, r in ((400, 190, 90), (300, 230, 60), (505, 270, 60)):
        for k in range(18):
            a = k * 20; x = cx + r * .55 * math.cos(math.radians(a)); y = cy + r * .3 * math.sin(math.radians(a))
            b += thin(f'M{cx},{cy+r*.55} L{x:.0f},{y:.0f}', '#9aaa70', 3)
            b += circ(round(x), round(y), 12, '#fffdf5')
        b += circ(cx, cy, 14, '#fffdf5')
    for x, y in ((300, 150), (470, 160), (360, 100), (540, 230), (250, 210)):
        b += el(x, y, 11, 8, '#f2c53d') + thin(f'M{x-3},{y-7} v14 M{x+4},{y-7} v14', INK, 3) + el(x - 9, y - 12, 8, 5, '#dff3ff', -30) + el(x + 5, y - 13, 8, 5, '#dff3ff', 30)
    b += leaf(340, 470, 40, 14, -20, '#9ab57a') + leaf(470, 480, 40, 14, 20, '#9ab57a')
    return b

# ---- plant variety
@reg('sci.plants.plant-variety.L3', 'roots.0')
def _():
    b = sky('#d8f0fb') + sun(700, 80, 36) + ground(500)
    b += g(rect(-16, -40, 32, 330, '#8b5a2b', 6) + circ(0, -90, 110, '#3f8a3a') + circ(-90, -30, 70, '#4a9a3c') + circ(90, -30, 70, '#4a9a3c'), 250, 220)
    b += thin('M265,500 Q285,420 255,360 Q235,300 275,230', '#6a8a2a', 8)
    for y, x in ((470, 288), (400, 268), (330, 252), (270, 268)): b += leaf(x, y, 22, 9, -20, '#7bc24a')
    b += rect(450, 440, 8, 60, '#6a8a2a', 0) + circ(455, 440, 52, '#5fae4a') + circ(500, 460, 36, '#5fae4a') + circ(420, 460, 34, '#5fae4a')
    for x in (610, 650, 690): b += thin(f'M{x},500 V455', '#3f8a3a', 5) + leaf(x - 12, 452, 16, 7, -30) + leaf(x + 12, 446, 16, 7, 30)
    b += thin('M540,500 Q570,480 600,500 T660,505 T740,500', '#4aa04a', 6)
    for x, y, rot in ((560, 488, 30), (620, 502, -20), (700, 504, 20)): b += leaf(x, y, 16, 7, rot, '#6ac45a')
    for x in (120, 230, 360): b += f'<line x1="{x}" y1="70" x2="{x+60}" y2="190" stroke="#f2a900" stroke-width="3" opacity=".7"/>'
    b += text(250, 570, 'tree + vine', 's') + text(455, 570, 'shrub', 's') + text(650, 570, 'herb + creeper', 's')
    return b

@reg('sci.plants.plant-variety.L3', 'expl.16')
def _():
    b = table('#e8c88e')
    items = []
    items.append((el(0, -10, 34, 34, '#f2d83d') + ''.join(el(round(30 * math.cos(math.radians(a))), round(30 * math.sin(math.radians(a)) - 10), 17, 10, '#f2d83d', a) for a in (0, 90, 180, 270)) + circ(0, -10, 10, '#7a5a1a'), 'mustard flower'))
    items.append((rect(-26, -60, 52, 100, '#f2c53d', 14) + rect(-12, -86, 24, 28, '#e8a21a', 4) + rect(-26, -14, 52, 34, '#fff6e0', 3), 'oil'))
    items.append((circ(0, -52, 16, '#6b3a1a') + poly([(-14, -42), (14, -42), (3, 48), (-3, 48)], '#6b3a1a') + el(0, -52, 18, 6, '#6b3a1a', 0), 'clove'))
    items.append((pth('M-70,10 Q-10,-40 70,-14 Q10,40 -70,10 Z', '#6ac45a') + ''.join(circ(x, y, 6, '#4a9a3c') for x, y in ((-30, 8), (0, -2), (30, -10))), 'toor pod'))
    items.append((rect(-60, -40, 120, 80, '#a9794a', 6) + ''.join(thin(f'M{x},-36 q8,10 0,20 t0,20', '#7a5230', 3) for x in range(-48, 56, 14)), 'coir mat'))
    items.append((pth('M-40,40 Q-50,0 -20,-10 L20,-10 Q50,0 40,40 Z', '#8b5a2b') + ''.join(circ(x, y, 22, '#fffdf5') for x, y in ((-20, -22), (16, -26), (0, -48))), 'cotton boll'))
    items.append((''.join(rect(-14, y, 28, 56, '#b5a23a', 6) for y in (-52, 6)) + ''.join(f'<line x1="-14" y1="{y}" x2="14" y2="{y}" stroke="{INK}" stroke-width="4"/>' for y in (4, 62)), 'sugarcane'))
    pos = [(130, 140), (330, 140), (520, 140), (680, 140), (200, 410), (410, 410), (620, 410)]
    for (shape, name), (x, y) in zip(items, pos):
        b += g(shape, x, y, 1.25, 0) + text(x, y + (120 if y < 300 else 105), name, 's')
    return b

@reg('sci.plants.plant-variety.L3', 'expl.18')
def _():
    b = sky('#efe6cf') + ground(500, '#cfd6a0')
    b += rect(240, 380, 24, 120, '#7a5a2a', 6)
    for x, y, r in ((250, 300, 120), (170, 330, 75), (330, 330, 75), (200, 230, 80), (300, 220, 80), (250, 170, 70)): b += circ(x, y, r, '#4a8a3a')
    for x, y, r in ((130, 300, -30), (360, 300, 30), (250, 380, 0), (180, 380, -40), (320, 380, 40)): b += leaf(x, y, 50, 9, r, '#3f7a30')
    for x, y in ((250, 130), (190, 190), (310, 180), (250, 250), (170, 290), (330, 270), (230, 330), (290, 330), (200, 240), (110, 330), (390, 330)):
        for k in range(5):
            a = k * 72 + 10
            b += el(round(x + 15 * math.cos(math.radians(a))), round(y + 15 * math.sin(math.radians(a))), 13, 10, '#f06aa6', a)
        b += circ(x, y, 5, '#fff1a8')
    b += circ(600, 270, 130, '#fffdf5') + f'<path d="M545,285 Q600,245 655,285 Q600,320 545,285 Z" fill="#e8593b" stroke="{INK}" stroke-width="5"/>' + thin('M548,285 H652', INK, 4)
    b += f'<circle cx="600" cy="270" r="118" fill="none" stroke="#d93b2e" stroke-width="22"/><line x1="515" y1="185" x2="685" y2="355" stroke="#d93b2e" stroke-width="22" stroke-linecap="round"/>'
    return b

@reg('sci.plants.plant-variety.L3', 'expl.19')
def _():
    b = rect(0, 0, 400, 600, '#f6d27a', 0, 'stroke="none"') + rect(400, 0, 400, 600, '#bfe3c2', 0, 'stroke="none"') + f'<line x1="400" y1="0" x2="400" y2="600" stroke="{INK}" stroke-width="5"/>'
    b += rect(0, 440, 400, 160, '#7a7a85', 0) + sun(90, 90, 36)
    b += rect(400, 440, 400, 160, '#9aa0a8', 0) + g(rect(-12, -10, 24, 130, '#8b5a2b', 4) + circ(0, -60, 110, '#3f8a3a'), 600, 250)
    def therm(x, lvl, col):
        return rect(x - 20, 140, 40, 270, '#fffdf5', 20) + circ(x, 420, 34, col) + rect(x - 8, 410 - lvl, 16, lvl, col, 0, 'stroke="none"') + ''.join(f'<line x1="{x+20}" y1="{y}" x2="{x+34}" y2="{y}" stroke="{INK}" stroke-width="3"/>' for y in range(170, 400, 40))
    b += therm(230, 220, '#e8392e') + therm(640, 90, '#e8392e')
    b += text(200, 560, 'hot road, sun', 't') + text(600, 560, 'shade of a tree', 't')
    return b

@reg('sci.plants.plant-variety.L3', 'story.0')
def _():
    b = sky('#bfe6f5') + sun(680, 80, 34) + rect(-10, 380, 820, 220, '#3b8fd9', 0)
    for x in (80, 260, 420, 600): b += thin(f'M{x},430 q20,-8 40,0 t40,0', '#fff6e0', 3)
    def ship(x, y, s=1):
        h = pth('M-120,0 H120 L90,50 H-90 Z', '#8b5a2b')
        m = ''.join(rect(mx - 4, -190, 8, 190, '#6b4a2a') for mx in (-60, 40))
        sails = pth('M-60,-180 q50,60 0,150 h-50 z', '#fffdf5') + pth('M40,-180 q60,70 0,160 h-60 z', '#fffdf5') + poly([(40, -190), (80, -176), (40, -164)], '#e8593b')
        return g(m + sails + h + rect(-90, 8, 180, 8, '#a9794a', 0), x, y, s)
    b += ship(230, 400, 0.9) + ship(560, 360, 0.7)
    b += rect(0, 470, 800, 130, '#b5885a', 0)
    for x in range(0, 800, 60): b += f'<line x1="{x}" y1="470" x2="{x}" y2="600" stroke="{INK}" stroke-width="3" opacity=".5"/>'
    for x, y in ((70, 530), (150, 548), (110, 560), (640, 520), (700, 545), (560, 560)):
        b += pth(f'M{x-40},{y+20} Q{x-40},{y-30} {x},{y-34} Q{x+40},{y-30} {x+40},{y+20} Z', '#d9b87a') + thin(f'M{x-20},{y-30} h40', INK, 3)
    b += palm(740, 300, 1.1) + palm(30, 300, 0.9)
    return b

@reg('sci.plants.plant-variety.L3', 'story.5')
def _():
    b = rect(0, 0, 800, 600, '#c9b99a', 0, 'stroke="none"') + rect(70, 40, 660, 520, '#fffdf5', 6)
    b += rect(70, 40, 40, 520, '#f2e6c8', 0, 'opacity="0"')
    v = thin('M400,540 C380,440 440,380 400,300 C360,230 430,160 410,90', '#4a8a3a', 6)
    b += v
    for i, (x, y) in enumerate(((405, 470), (410, 390), (395, 300), (415, 220), (402, 140))):
        b += leaf(x + 55, y - 10, 50, 22, -15, '#6ac45a') + leaf(x - 55, y + 20, 50, 22, 15, '#6ac45a')
        b += thin(f'M{x},{y} Q{x+25},{y+5} {x+40},{y+30}', '#4a8a3a', 4)
    for x, y in ((470, 420), (330, 340), (470, 260), (340, 180)):
        b += thin(f'M{x},{y} v50', '#4a8a3a', 3) + ''.join(circ(x - 8 + 8 * (k % 3), y + 56 + 12 * (k // 3), 6, '#c9382e') for k in range(6))
    b += pth('M690,40 h40 v520 h-40 Q674,300 690,40 Z', '#8b5a2b') + thin('M700,70 v470 M714,60 v490', '#6b3a1a', 2)
    return b

@reg('sci.plants.plant-variety.L3', 'story.6')
def _():
    b = rect(0, 0, 800, 600, '#8a5a2c', 0, 'stroke="none"')
    b += pth('M60,120 Q230,90 400,130 Q570,90 740,120 V520 Q570,490 400,530 Q230,490 60,520 Z', '#e2c68a')
    b += f'<line x1="400" y1="130" x2="400" y2="530" stroke="{INK}" stroke-width="4"/>'
    import random
    rnd = random.Random(5)
    for side in (95, 430):
        for row in range(8):
            y = 175 + row * 42; x = side
            while x < side + 250:
                w = rnd.randint(20, 55)
                b += thin(f'M{x},{y} q{w//3},-14 {w//2},0 t{w//2},0 q-8,10 -{w//2},6', '#4a2a10', 3)
                x += w + 14
    b += rect(630, 380, 46, 150, '#fff6e0', 6) + rect(650, 355, 6, 25, INK, 0) + pth('M653,300 Q625,340 653,360 Q681,340 653,300 Z', '#f2a900') + pth('M653,325 Q643,345 653,355 Q663,345 653,325 Z', '#ffe27a')
    return b

@reg('sci.plants.plant-variety.L3', 'flow.a7')
def _():
    return table() + place([(paper(220, 300), 240, 300, 1, -5), (paper(220, 300), 270, 310, 1, 4), (pencil(260), 560, 160, 1.2, 20), (crayons(), 580, 410, 1.7, -4)])

@reg('sci.plants.plant-variety.L3', 'flow.a8')
def _():
    return table() + place([(paper(260, 340), 260, 300, 1, -4), (lens(), 580, 300, 2.0, 0)])

@reg('sci.plants.water-transport.L3', 'story.2')
def _():
    b = rect(0, 0, 800, 600, '#0f1a3a', 0, 'stroke="none"')
    b += pth('M330,0 L470,0 L560,600 H240 Z', '#f2d83d', 'opacity=".25" stroke="none"')
    b += rect(380, 0, 4, 80, INK) + rect(350, 70, 64, 60, '#f2a900', 10) + rect(360, 80, 44, 40, '#fff2b0', 4)
    for cx in (230, 570):
        for k in range(9):
            x = cx - 80 + k * 20
            b += thin(f'M{x},300 L{x+(k-4)*5},{200+ (k%3)*20}', '#fffdf5', 7) + el(x + (k - 4) * 5, 195 + (k % 3) * 20, 12, 9, '#fffdf5')
        b += pth(f'M{cx-110},300 H{cx+110} L{cx+90},520 H{cx-90} Z', '#3b6fd9') + rect(cx - 115, 290, 230, 26, '#6aa0ff', 8)
        b += thin(f'M{cx-80},340 q20,-8 40,0 t40,0 t40,0', '#bfe0ff', 3)
    return b

@reg('sci.plants.what-plants-need.L3', 'roots.0')
def _():
    b = sky('#fff6e0') + ground(470, '#e8c88e')
    b += pth('M0,0 H330 L200,470 H0 Z', '#ffe27a', 'opacity=".55" stroke="none"')
    def pot(x): return pth(f'M{x-60},400 L{x-48},480 H{x+48} L{x+60},400 Z', '#c8643a') + rect(x - 66, 385, 132, 22, '#b5532b', 6)
    b += pot(130)
    b += thin('M130,390 V320', '#4a9a3c', 9) + leaf(100, 318, 34, 15, -20, '#4fae3c') + leaf(160, 312, 34, 15, 20, '#4fae3c')
    b += pot(560)
    b += thin('M560,390 C560,300 580,220 560,130', '#d9e6a0', 8) + leaf(545, 128, 26, 11, -40, '#e6efb0') + leaf(585, 122, 26, 11, 40, '#e6efb0')
    b += g(rect(0, 0, 150, 120, '#c99a5a', 4) + f'<polygon points="0,0 20,-30 170,-30 150,0" fill="#dcb070" stroke="{INK}" stroke-width="4"/>' + text(75, 70, 'BOX', 's'), 640, 330, 1, 0)
    b += text(130, 540, 'in sunlight', 's') + text(570, 540, 'in the dark', 's')
    b += text(130, 580, 'short, green', 's') + text(570, 580, 'tall, pale', 's')
    return b

@reg('sci.plants.what-plants-need.L3', 'story.0')
def _():
    b = sky('#d6dbe6') + rect(0, 0, 330, 600, '#b9a58a') + rect(470, 0, 330, 600, '#a48d78')
    b += pth('M330,0 H470 V600 H330 Z', '#7e7a8a', 'opacity=".5" stroke="none"')
    b += pth('M0,520 H800 V600 H0 Z', '#6c6670')
    b += pth('M330,0 H470 V90 Z', '#ffe27a', 'opacity="0"')
    for x0, w in ((0, 330), (470, 330)):
        for r in range(5):
            for c in range(3):
                b += rect(x0 + 30 + c * 100, 50 + r * 95, 60, 60, '#3a4560', 4) + f'<line x1="{x0+30+c*100}" y1="{80+r*95}" x2="{x0+90+c*100}" y2="{80+r*95}" stroke="{INK}" stroke-width="3"/>'
    b += '<polygon points="470,250 800,140 800,320 470,430" fill="#ffd23f" fill-opacity=".85"/>'
    b += poly([(330, 600), (470, 600), (800, 600), (0, 600)], '#6c6670').replace('class="o"', 'class="o" style="stroke:none"')
    b += pth('M0,540 H800', 'none', 'stroke-width="3"') + text(400, 580, 'one stripe of sun', 's')
    return b

def papercup(x, y, s=1): return g(pth('M-45,0 L-36,90 H36 L45,0 Z', '#fffdf5') + thin('M-42,28 H42', '#3b8fd9', 8), x, y, s)
def seedling(x, y, h, lean, col, lc, n=2):
    b = thin(f'M{x},{y} Q{x+lean*.3},{y-h*.6} {x+lean},{y-h}', col, 7)
    for i in range(n): b += leaf(x + lean + (14 if i else -14), y - h + 6, 20, 9, 25 if i else -25, lc)
    return b

@reg('sci.plants.what-plants-need.L3', 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#f3ead7', 0, 'stroke="none"') + rect(60, 40, 680, 380, '#bfe6f5', 6) + f'<line x1="400" y1="40" x2="400" y2="420" stroke="{INK}" stroke-width="5"/>'
    b += rect(30, 420, 740, 40, '#a9794a', 4) + rect(30, 460, 740, 140, '#8b5a2b', 0, 'opacity="0"')
    b += papercup(250, 330, 1.0)
    for dx, lean, h in ((-20, -30, 150), (0, 40, 170), (22, 70, 140)): b += seedling(250 + dx, 335, h, lean, '#e6efb0', '#e6efb0')
    # spectacles
    b += f'<circle cx="480" cy="400" r="24" fill="#dff3ff" fill-opacity=".6" stroke="{INK}" stroke-width="5"/><circle cx="540" cy="400" r="24" fill="#dff3ff" fill-opacity=".6" stroke="{INK}" stroke-width="5"/>' + thin('M504,396 q12,-8 12,0 M456,398 L430,380 M564,398 L590,380', INK, 5)
    # button jar
    b += rect(630, 345, 100, 75, '#e9f6fb', 12) + rect(626, 330, 108, 20, '#cfd6e6', 6)
    for x, y, c in ((650, 400, '#e8593b'), (680, 405, '#3b8fd9'), (710, 400, '#f2d83d'), (665, 380, '#5fae4a'), (700, 380, '#8a5cc2')): b += circ(x, y, 10, c) + dot(x - 3, y, 1.5) + dot(x + 3, y, 1.5)
    return b

@reg('sci.plants.what-plants-need.L3', 'story.5')
def _():
    b = rect(0, 0, 800, 600, '#f3ead7', 0, 'stroke="none"') + rect(60, 40, 680, 380, '#bfe6f5', 6) + f'<line x1="400" y1="40" x2="400" y2="420" stroke="{INK}" stroke-width="5"/>' + sun(150, 130, 34)
    b += rect(30, 420, 740, 40, '#a9794a', 4)
    b += pth('M470,420 L690,420 L650,445 H510 Z', '#cfd6e6') + el(580, 410, 120, 26, '#e6ebf5') + el(580, 408, 100, 18, '#fffbe0') + ''.join(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#f2a900" stroke-width="4" stroke-linecap="round"/>' for x, y, x2, y2 in ((330, 200, 470, 360), (250, 220, 400, 380), (180, 250, 320, 395)))
    b += papercup(230, 330, 1.0)
    for dx, lean, h in ((-18, 60, 90), (0, 90, 100), (20, 110, 85)): b += seedling(230 + dx, 335, h, lean, '#4a9a3c', '#4fae3c', 2)
    return b

@reg('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'story.0')
def _():
    b = sky('#cfe8d0') + ground(520, '#7ab55a')
    b += pth('M330,540 Q350,300 330,60 L400,60 Q410,300 440,540 Z', '#8b5a2b')
    for x, y, r in ((230, 150, 80), (540, 150, 90), (400, 110, 90), (190, 250, 50)): b += circ(x, y, r, '#3f8a3a')
    b += thin('M360,540 C300,450 440,400 380,320 C330,260 430,200 370,120', '#5fae4a', 7)
    for x, y, rot in ((330, 430, -20), (420, 380, 20), (350, 300, -20), (415, 230, 25), (360, 170, -25)): b += leaf(x, y, 40, 16, rot, '#6ac45a')
    for x, y in ((350, 320), (400, 240), (330, 180)):
        for k in range(5): b += el(round(x + 14 * math.cos(math.radians(k * 72))), round(y + 14 * math.sin(math.radians(k * 72))), 14, 6, '#d9f0a0', k * 72)
        b += circ(x, y, 5, '#f2d83d')
    for x, y, r in ((300, 440, 20), (470, 470, -30), (270, 500, 40), (520, 520, 10)): b += el(x, y, 14, 6, '#d9f0a0', r)
    b += arrow(320, 340, 290, 430)
    return b

@reg('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'story.4')
def _():
    b = sky('#cfe8d0') + pth('M0,0 H800 V600 H0 Z', '#bfe0b0', 'opacity=".0"')
    b += pth('M320,600 Q340,300 310,0 L430,0 Q440,300 480,600 Z', '#8b5a2b')
    b += thin('M360,600 C300,500 460,430 380,340 C320,270 450,200 380,110 C350,60 400,20 390,0', '#5fae4a', 8)
    for x, y, rot in ((420, 520, 20), (320, 440, -20), (440, 340, 25), (330, 240, -20), (430, 150, 25), (340, 80, -25)): b += leaf(x, y, 60, 22, rot, '#6ac45a')
    for x, y, rot in ((430, 450, 10), (330, 350, -5), (450, 260, 8), (350, 170, -8)):
        b += g(thin('M0,0 V12', INK, 4) + pth('M-9,12 Q-12,90 -2,130 Q4,100 9,12 Z', '#6aae3a'), x, y, 1, rot)
    return b

SD = 'sci.seeds-and-life-cycles.seed-dispersal.L3'
@reg(SD, 'term.7')
def _():
    b = sky('#fff6e0') + rect(0, 460, 800, 140, '#c9a46a', 0)
    b += pth('M110,400 Q110,300 250,300 Q390,300 390,400 Z', '#e8593b') + circ(210, 340, 10, '#fff6e0') + circ(290, 350, 8, '#fff6e0') + circ(250, 320, 7, '#fff6e0') + circ(170, 380, 6, '#fff6e0')
    b += rect(215, 400, 70, 80, '#fff1c9', 14) + thin('M130,402 Q250,420 370,402', INK, 3)
    b += pth('M440,330 H730 Q750,330 750,350 V450 Q750,470 730,470 H460 Q440,470 440,450 Z', '#e8c88e')
    for x, y, r in ((520, 380, 36), (620, 410, 44), (690, 370, 30), (560, 440, 26)): b += circ(x, y, r, '#f6f6f6') + ''.join(dot(x + dx, y + dy, 3, '#9aa3a0') for dx, dy in ((-8, -5), (6, 8), (10, -9), (-5, 10)))
    b += text(250, 530, 'mushroom', 't') + text(595, 530, 'mould on bread', 't')
    return b

@reg(SD, 'term.16')
def _():
    b = sky('#fff6e0') + circ(400, 300, 230, '#f9d6e4') + circ(400, 300, 230, 'none')
    b = b.replace('fill="none"/>', 'fill="none"/>', 1)
    b += circ(400, 300, 170, '#fde9f1')
    b += f'<circle cx="400" cy="300" r="190" fill="none" stroke="#f06aa6" stroke-width="3" stroke-dasharray="1 0" opacity="0"/>'
    pts1, pts2 = [], []
    for i in range(0, 41):
        y = 140 + i * 8; x1 = 400 + 55 * math.sin(i * 0.4); x2 = 400 - 55 * math.sin(i * 0.4)
        pts1.append((round(x1), y)); pts2.append((round(x2), y))
        if i % 3 == 0: b += f'<line x1="{x1:.0f}" y1="{y}" x2="{x2:.0f}" y2="{y}" stroke="#f2a900" stroke-width="6" stroke-linecap="round"/>'
    b += line(pts1, 9, 'stroke="#3b8fd9"') + line(pts2, 9, 'stroke="#e8593b"')
    b += text(400, 560, 'DNA', 't')
    return b

@reg(SD, 'term.21')
def _():
    b = sky('#fff6e0')
    def banana(x, y, col):
        return g(pth('M-90,-20 Q0,100 100,-60 L110,-40 Q10,150 -100,10 Z', col) + rect(96, -78, 18, 26, '#6b4a2a', 4, 'transform="rotate(25 105 -65)"'), x, y)
    for x, col in ((130, '#5fae4a'), (400, '#c9d44a'), (670, '#f2d83d')): b += banana(x, 270, col).replace('<g ', '<g ', 1)
    b = b.replace('translate(130 270)', 'translate(130 270) scale(.7)').replace('translate(400 270)', 'translate(400 270) scale(.7)').replace('translate(670 270)', 'translate(670 270) scale(.7)')
    b += arrow(250, 250, 305, 250) + arrow(520, 250, 575, 250)
    b += text(130, 450, 'green', 's') + text(400, 450, 'yellow-green', 's') + text(670, 450, 'yellow', 's')
    return b

@reg(SD, 'term.24')
def _():
    b = rect(0, 0, 800, 600, '#8b5a2b', 0, 'stroke="none"')
    import random
    r = random.Random(3)
    for i in range(160):
        x = r.randint(-20, 800); y = r.randint(0, 600)
        b += thin(f'M{x},{y} q{r.randint(-6,6)},{r.randint(8,18)} {r.randint(-10,10)},{r.randint(24,38)}', r.choice(['#6b3a1a', '#a56a38', '#7a4522', '#b57a44']), 4)
    cx, cy = 400, 300
    b += circ(cx, cy, 90, '#6a4a2a')
    for k in range(26):
        a = k * 360 / 26
        b += poly([(round(cx + 80 * math.cos(math.radians(a - 8))), round(cy + 80 * math.sin(math.radians(a - 8)))), (round(cx + 135 * math.cos(math.radians(a))), round(cy + 135 * math.sin(math.radians(a)))), (round(cx + 80 * math.cos(math.radians(a + 8))), round(cy + 80 * math.sin(math.radians(a + 8))))], '#4a3220')
    b += circ(cx, cy, 82, '#5a3d22') + thin('M340,290 q20,-30 60,-30', '#7a5a3a', 4)
    for x, y in ((330, 330), (400, 350), (450, 280)): b += thin(f'M{x},{y} l8,8 M{x+8},{y} l-8,8', '#3a2412', 3)
    b += text(400, 560, 'a burr in the goat\'s coat', 't')
    return b

@reg(SD, 'term.27')
def _():
    b = sky('#cfeaf7') + sun(130, 110, 44) + cloud(640, 110, 1.6) + ground(470, '#a9794a')
    for x in range(660, 760, 14): b += f'<line x1="{x}" y1="180" x2="{x-12}" y2="215" stroke="#3b8fd9" stroke-width="5" stroke-linecap="round"/>'
    b += thin('M400,470 V300', '#3f8a3a', 9) + leaf(350, 340, 50, 20, -25) + leaf(450, 320, 50, 20, 25) + leaf(360, 400, 44, 17, -15) + leaf(445, 400, 44, 17, 15) + circ(400, 280, 24, '#6ac45a')
    b += arrow(190, 170, 340, 270) + arrow(640, 250, 460, 330)
    b += text(160, 235, 'sunlight', 's') + text(660, 300, 'rain', 's')
    b += text(400, 545, 'soil', 's')
    return b

@reg(SD, 'term.33')
def _():
    b = sky('#cfe8d0')
    for x, h, w in ((60, 400, 70), (200, 440, 60), (610, 420, 70), (740, 450, 60), (330, 360, 50), (500, 380, 50)):
        b += rect(x - 14, 600 - h, 28, h, '#7a5a3a', 4) + circ(x, 600 - h, w, '#3f8a3a')
    b += ground(540, '#6aa04a') 
    seed = pth('M0,0 C10,-6 20,-8 30,-6 C28,4 14,10 0,6 Z', '#8b5a2b') + circ(-4, 2, 10, '#6b3a1a') + pth('M5,-4 C80,-30 140,-10 160,20 C100,30 40,20 5,6 Z', '#d9b87a')
    b += g(seed, 300, 330, 1.1, -10)
    b += thin('M300,300 C250,260 330,230 290,170', INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="8 8"')
    b += thin('M520,420 q50,-30 20,-70 q-30,-40 -90,-10', INK, 3, 'none').replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="8 8"')
    b += text(400, 580, 'winged seed, slowly spinning', 's')
    return b

@reg(SD, 'expl.2')
def _():
    b = sky('#cfeaf7') + ground(430, '#9ccf6a') + rect(-10, 430, 820, 170, '#a9794a', 0, 'stroke="none"')
    b += tree(190, 240, 1.2) + text(190, 575, 'seedlings crowd under the tree', 's')
    for x in (90, 160, 230, 300):
        b += g(thin('M0,0 V-40', '#3f8a3a', 5) + leaf(-10, -44, 14, 6, -30) + leaf(10, -50, 14, 6, 30) + circ(-8, -48, 5, '#8a5aa0') + circ(8, -36, 4, '#8a5aa0') + g(el(0, 0, 10, 7, '#6b3a1a') + thin('M-6,-4 l-7,-7 M6,-4 l7,-7', INK, 2.5), 14, -22, 1, 20), x, 490, 1.9)
    b += rect(60, 470, 270, 4, '#a9794a', 0, 'opacity="0"')
    b += thin('M640,430 V330', '#3f8a3a', 8) + leaf(615, 330, 34, 14, -30) + leaf(665, 322, 34, 14, 30) + leaf(620, 372, 28, 12, -20) + leaf(662, 366, 28, 12, 20)
    b += text(640, 570, 'a healthy seedling far away', 's')
    return b

@reg(SD, 'expl.3')
def _():
    b = table('#f3ead7')
    # tomato
    t = circ(0, 0, 70, '#e8392e') + circ(0, 0, 50, '#f06a50') + ''.join(el(round(32 * math.cos(math.radians(a))), round(32 * math.sin(math.radians(a))), 10, 6, '#fff1a8', a) for a in range(0, 360, 60)) + pth('M-20,-70 L0,-52 L20,-70 L0,-80 Z', '#3f8a3a')
    pea = pth('M-100,-18 Q0,-40 100,-18 Q80,30 0,34 Q-80,30 -100,-18 Z', '#6ac45a') + ''.join(circ(x, 2, 20, '#a8e07a') for x in (-60, -20, 20, 60))
    drum = pth('M-110,-12 H110 L120,0 L110,14 H-110 Z', '#8ab04a') + ''.join(circ(x, 0, 10, '#e8e0b0') for x in (-70, -25, 20, 65))
    coco = circ(0, 0, 70, '#8b5a2b') + circ(0, 0, 52, '#fffdf5') + circ(0, 0, 30, '#cfd6e6')
    ber = el(0, 0, 55, 62, '#c9a24a') + el(0, 0, 40, 50, '#f2d890') + el(0, 0, 18, 26, '#8b5a2b')
    for sh, x, y, nm, sc in ((t, 140, 150, 'tomato', 0.9), (pea, 400, 150, 'pea pod', 1.0), (drum, 660, 150, 'drumstick', 0.7), (coco, 250, 400, 'coconut', 0.95), (ber, 550, 400, 'ber', 0.95)):
        b += g(sh, x, y, sc) + text(x, y + 118, nm, 's')
    return b

@reg(SD, 'expl.4')
def _():
    b = sky('#7fc4f0') + cloud(120, 90, 1.2) + ground(520, '#cfb27a')
    b += thin('M250,520 Q240,400 270,300', '#4a8a3a', 9) + leaf(230, 450, 60, 22, -30, '#a8c8a0') + leaf(300, 420, 60, 22, 30, '#a8c8a0')
    b += g(pth('M0,0 Q-55,-45 0,-110 Q55,-45 0,0 Z', '#a8d08a') + thin('M0,-100 V-10', INK, 3), 270, 300, 1, -10)
    b += g(pth('M0,0 Q-20,-40 -2,-90 Q22,-40 0,0 Z', '#8ab870'), 285, 245, 1, 35)
    for i, (x, y) in enumerate(((380, 230), (470, 170), (540, 250), (600, 120), (680, 200), (440, 330))):
        for k in range(14): b += f'<line x1="{x}" y1="{y}" x2="{x+30*math.cos(k*.45-1.5):.0f}" y2="{y+30*math.sin(k*.45-1.5)-10:.0f}" stroke="#fffdf5" stroke-width="2.5"/>'
        b += el(x, y + 4, 12, 8, '#8b5a2b', 20)
    b += text(560, 560, 'seeds drift on white silk', 's')
    return b

@reg(SD, 'expl.5')
def _():
    b = sky('#cfeaf7') + ground(500, '#9ccf6a')
    pod = pth('M-120,0 Q-60,-14 0,-8 Q60,-14 120,0 Q60,14 0,8 Q-60,14 -120,0 Z', '#8a9a3a')
    b += g(pod, 220, 380, 1, -30) + g(pod, 240, 400, 1, 10).replace('<g ', '<g opacity="0" ', 1) + g(pod, 250, 330, 0.9, 25)
    for x, y, r in ((300, 220, 20), (360, 170, -25), (210, 190, 50)):
        b += g(''.join(g(pth('M0,0 Q40,-14 80,-6 Q40,12 0,0 Z', '#e0c590'), 0, 0, 1, a) for a in (-90, 30, 150)) + circ(0, 0, 10, '#6b3a1a'), x, y, 1, r)
    # sal fruit
    sal = circ(0, 0, 12, '#8b5a2b') + ''.join(g(pth('M0,0 Q40,-14 120,-6 Q40,12 0,0 Z', '#e0c590'), 0, 0, 1, a) for a in (-72, 0, 72, 144, 216))
    b += g(sal, 600, 270, 1.0, 10)
    b += text(230, 560, 'drumstick: 3 wings', 's') + text(600, 480, 'sal: 5 wings, spinning', 's')
    return b

@reg(SD, 'expl.6')
def _():
    b = sky('#cfeaf7') + rect(0, 420, 800, 180, '#3b8fd9', 0)
    for x in (30, 200, 420, 640): b += thin(f'M{x},420 q25,-14 50,0 t50,0 t50,0', '#cfe8ff', 4)
    b += circ(200, 190, 130, '#8b5a2b') + circ(200, 190, 100, '#6b4a2a') + circ(200, 190, 74, '#fffdf5') + circ(200, 190, 40, '#cfd6e6')
    for a in range(0, 360, 20): b += f'<line x1="{200+100*math.cos(math.radians(a)):.0f}" y1="{190+100*math.sin(math.radians(a)):.0f}" x2="{200+124*math.cos(math.radians(a)):.0f}" y2="{190+124*math.sin(math.radians(a)):.0f}" stroke="#a9794a" stroke-width="3"/>'
    b += el(580, 430, 100, 40, '#8b5a2b') + pth('M480,430 Q580,360 680,430 Z', '#a9794a') + thin('M470,440 q30,-12 60,0 t60,0 t60,0 t60,0', '#fff6e0', 4)
    b += text(200, 410, 'husk, shell, seed', 's').replace('y="410"', 'y="395"') if 0 else text(200, 370, 'husk, shell, seed', 's')
    b += text(580, 560, 'floats on the sea', 's')
    return b

def fl_scissors(): return pth('M-60,-30 L50,10', 'none', 'style="stroke-width":8') if 0 else (thin('M-70,-34 L60,14 M-70,34 L60,-14', '#8a90a8', 10) + circ(-72, -34, 20, '#e8593b') + circ(-72, 34, 20, '#e8593b') + circ(-72, -34, 9, '#fff6e0') + circ(-72, 34, 9, '#fff6e0'))
def fl_clock(): return circ(0, 0, 60, '#fffdf5') + ''.join(f'<line x1="{52*math.sin(k*math.pi/6):.0f}" y1="{-52*math.cos(k*math.pi/6):.0f}" x2="{60*math.sin(k*math.pi/6):.0f}" y2="{-60*math.cos(k*math.pi/6):.0f}" stroke="{INK}" stroke-width="3"/>' for k in range(12)) + thin('M0,0 V-40 M0,0 L28,10', INK, 4) + thin('M0,0 L-30,-30', '#e8393e', 2.5)
def fl_cloth(col): return rect(-70, -50, 140, 100, col, 8) + thin('M-60,-40 H60 M-60,0 H60 M-60,40 H60', '#ffffff', 2).replace('stroke-linecap', 'opacity=".35" stroke-linecap')
def fl_clip(): return thin('M-40,20 V-30 a14,14 0 0 1 28,0 V30 a24,24 0 0 1 -48,0 V-10', '#8a90a8', 5)
def fl_spool(): return rect(-30, -40, 60, 80, '#c8643a', 6) + ''.join(thin(f'M-26,{y} H26', '#f2d83d', 6) for y in range(-30, 40, 12)) + rect(-38, -46, 76, 10, '#a9794a', 3) + rect(-38, 36, 76, 10, '#a9794a', 3)
def fl_cotton(): return ''.join(circ(x, y, 22, '#fffdf5') for x, y in ((-14, 0), (14, 0), (0, -16), (0, 14)))
def fl_hook(): return rect(-70, -22, 140, 44, '#33384d', 4) + ''.join(f'<line x1="{x}" y1="-14" x2="{x}" y2="14" stroke="#8a90a8" stroke-width="3"/>' for x in range(-60, 61, 10))
def fl_sock(): return pth('M-30,-70 H20 V10 L60,40 Q70,70 40,76 L-20,60 Q-30,40 -30,10 Z', '#f6a8c8') + ''.join(circ(x, y, 3, '#f06aa6') for x, y in ((-10, -50), (4, -30), (-8, -10), (10, 30), (36, 52)))
def fl_pot(): return circ(0, 0, 60, '#c8643a') + circ(0, 0, 46, '#6b4528')
def fl_plate(): return circ(0, 0, 62, '#cfd6e6') + circ(0, 0, 46, '#fffdf5')

@reg(SD, 'flow.e1')
def _():
    return table() + place([(fl_cloth('#e8393e'), 110, 130, 1.0, -4), (fl_cloth('#4a9a3c'), 300, 130, 1.0, 3), (fl_cloth('#8b5a2b'), 500, 130, 1.0, -3), (fl_scissors(), 700, 130, 0.9, 20), (fl_clock(), 140, 330, 1.1), (paper(180, 220), 400, 360, 1, -5), (pencil(200), 640, 330, 1, 25)])

@reg(SD, 'flow.a1')
def _():
    return table() + place([(fl_cotton(), 130, 150, 1.5), (circ(0, 0, 14, '#d9b21a'), 300, 150, 2.4), (rect(-75, -15, 150, 30, '#fffdf5', 2), 540, 150, 1.1, 10), (circ(0, 0, 26, '#f1eee2') + thin('M-14,-12 q10,8 22,2 M-8,10 q8,-4 14,-8', '#c9c5b8', 2), 140, 400, 1.4), (paper(200, 270), 420, 400, 1, 4), (pencil(220), 660, 400, 1.2, 70)])

@reg(SD, 'flow.a2')
def _():
    return table() + place([(fl_hook(), 170, 130, 1.4, -5), (fl_sock(), 450, 150, 1.2, 15), (lens(), 680, 150, 1.3), (pencil(250), 280, 340, 1.3, -10), (paper(220, 280), 520, 420, 1, 5)])

@reg(SD, 'flow.a3')
def _():
    return table() + place([(mango('#6aae3a', '#4a8a2a'), 190, 190, 1.5, -10), (mango(), 470, 190, 1.5, 10), (paper(200, 240), 230, 450, 0.8, -4).replace('x', 'x') if 0 else (paper(180, 220), 250, 450, 1, -4), (crayons(), 560, 450, 1.6, 6)])

@reg(SD, 'flow.a4')
def _():
    return table() + place([(fl_pot(), 150, 160, 1.7), (seedpile(0), 0, 0), (circ(0, 0, 70, '#6b4528') + circ(-12, -8, 36, '#7a5230'), 400, 160, 1.3), (fl_plate() + ''.join(el(x, y, 8, 5, '#c9b43a', r) for x, y, r in ((-14, -8, 20), (10, -12, -30), (0, 6, 60), (-10, 16, 0), (16, 6, 40))), 620, 150, 1.4), (el(0, 0, 14, 26, '#cfd6e6') + rect(-4, 20, 8, 70, '#cfd6e6', 3), 160, 410, 1.5, 40), (cup(fill='#7cc4ee'), 400, 410, 1.5), (rect(-70, -30, 140, 60, '#fffdf5', 3) + text(0, 8, 'water', 's'), 640, 410, 1, -6)])

@reg(SD, 'flow.p1')
def _():
    return table() + place([(seedpile(26, '#b7c447'), 130, 150, 1.4), (cup_soil(), 400, 150, 1.5), (cup_soil(), 400, 400, 1.5), (bowl(), 130, 400, 1.3), (jug_top(), 640, 150, 1.6), (rect(-70, -26, 140, 52, '#fffdf5', 3) + text(0, 8, 'crowded', 's'), 640, 340, 1, -5), (rect(-60, -26, 120, 52, '#fffdf5', 3) + text(0, 8, 'roomy', 's'), 640, 450, 1, 4)])

@reg(SD, 'flow.c1')
def _():
    return table() + place([(fl_clip(), 170, 150, 2.2, 30), (paper(200, 250), 380, 160, 0.9, -5), (rect(-70, -60, 140, 120, '#f6c8dc', 4) + thin('M-50,-30 q20,10 40,0 t40,0', '#e8a0c0', 3), 640, 150, 1.1, 6), (fl_spool(), 160, 420, 1.7), (phone('0:12.4'), 620, 430, 1.2, -6)])

SG = 'sci.seeds-and-life-cycles.seeds-and-germination.L3'
@reg(SG, 'story.2')
def _():
    b = rect(0, 0, 800, 600, '#8a7a68', 0, 'stroke="none"') + rect(40, 40, 720, 520, '#bfe3f5', 4)
    b += rect(40, 360, 720, 200, '#3b8fd9', 0) + rect(40, 330, 720, 34, '#cfe8ff', 0)
    for x in range(100, 760, 120): b += rect(x, 40, 16, 520, '#5a5f70', 4)
    b += rect(30, 40, 740, 14, '#5a5f70', 3) + rect(30, 546, 740, 14, '#5a5f70', 3)
    b += rect(395, 60, 10, 90, '#8a4a2a', 2) + circ(400, 70, 9, '#4a4f60')
    b += pth('M310,150 Q300,240 360,300 Q400,330 440,300 Q500,240 490,150 Z', '#fffdf5') + thin('M300,150 H500', INK, 6) + pth('M300,150 Q280,120 330,130 Q400,100 470,130 Q520,120 500,150 Z', '#fffdf5')
    b += thin('M345,200 q10,30 25,60 M440,210 q-12,30 -25,60', '#cfc9b8', 3)
    b += text(400, 520, 'cloth bundle, sea beyond', 's')
    return b

@reg(SG, 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#e8d6b0', 0, 'stroke="none"')
    b += pth('M200,300 H600 V470 Q600,520 550,520 H250 Q200,520 200,470 Z', '#cfd6e6')
    b += pth('M220,300 H580 V460 Q580,500 540,500 H260 Q220,500 220,460 Z', '#e9f6fb') + el(400, 345, 170, 26, '#cfc9c0') + thin('M280,345 q20,-14 40,0 t40,0 t40,0 t40,0', '#fffdf5', 5)
    b += g(el(0, 0, 190, 34, '#cfd6e6') + el(0, -6, 150, 18, '#aeb8c9') + el(60, -30, 60, 40, '#9aa3a8') + el(-40, -22, 40, 26, '#8a9298') + rect(-40, -44, 80, 26, '#8a9298', 8), 480, 210, 1, -14)
    b += rect(150, 290, 40, 20, '#8a90a8', 6, 'opacity="0"')
    b += text(300, 570, 'cloudy water, grey froth', 's')
    return b

@reg(SG, 'story.5')
def _():
    b = rect(0, 0, 800, 600, '#ffe9b0', 0, 'stroke="none"')
    b += pth('M60,150 Q400,70 740,150 L700,520 Q400,580 100,520 Z', '#fffdf5') + thin('M90,200 Q400,130 710,200 M100,300 Q400,240 700,300 M110,420 Q400,380 690,420', '#e8dfc8', 3)
    import random
    r = random.Random(11)
    for i in range(55):
        x = r.randint(150, 650); y = r.randint(200, 480)
        a = r.randint(0, 360)
        b += g(pth('M-12,0 Q-12,-9 0,-9 Q12,-9 12,0 Q12,9 0,9 Q-12,9 -12,0 Z', '#7bbf4e') + thin('M12,0 Q24,6 34,0', '#fffdf5', 4), x, y, 1, a)
    return b

@reg('sci.senses.more-senses.L3', 'story.4')
def _():
    b = rect(0, 0, 800, 600, '#e8d6b0', 0, 'stroke="none"') + rect(0, 0, 800, 330, '#bfe3f5', 0, 'stroke="none"')
    b += rect(0, 330, 800, 270, '#d9b87a', 0)
    b += g(el(0, 0, 160, 70, '#fde9d6', -4) + thin('M-120,-30 Q0,-60 120,-30 M-130,0 Q0,-30 130,0 M-110,30 Q0,10 110,30', '#f5c9a8', 4) + el(150, -10, 50, 40, '#fde9d6') + dot(170, -30, 6) + thin('M180,-20 q60,-30 90,-10 M185,-10 q70,-10 100,10', INK, 4), 380, 300, 1.0)
    b += circ(300, 360, 22, 'none') if 0 else ''
    b += g(thin('M0,0 q-30,40 -60,30 M0,10 q-30,60 -70,60', INK, 5), 520, 290)
    b += circ(480, 280, 36, 'none').replace('class="o"', 'class="o" style="stroke:#e8393e;stroke-dasharray:7 6"') + arrow(560, 210, 500, 262) + text(600, 195, 'balance organ', 's')
    for x, y in ((260, 480), (330, 520), (400, 470), (470, 540), (560, 500), (640, 470)): b += circ(x, y, 5, '#a9794a')
    b += text(400, 585, 'grains of sand', 's')
    return b

@reg('sci.patterns-symmetry.fractals-and-spirals.L3', 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#e8d6b0', 0, 'stroke="none"') + rect(0, 0, 800, 200, '#bfe3f5', 0, 'stroke="none"')
    b += pth('M0,200 Q300,260 420,330 Q560,420 800,430 V600 H0 Z', '#d9b87a', 'opacity="0"')
    b += pth('M0,230 Q250,230 400,320 Q560,420 800,430 V600 H0 Z', '#c9a46a')
    b += pth('M0,230 Q250,230 400,320 Q560,420 800,430 V470 Q560,470 380,370 Q230,285 0,280 Z', '#a98a5a')
    b += pth('M0,230 Q250,230 400,320 Q560,420 800,430', 'none', 'stroke="#6b8fb0" style="stroke-width:7"')
    b += el(470, 520, 110, 36, '#7cc4ee')
    b += g(rect(-90, -11, 180, 22, '#8b6a4a', 11) + rect(-40, -24, 14, 16, '#8b6a4a', 6) + rect(30, 8, 12, 24, '#8b6a4a', 6), 650, 520, 1, -8)
    b += g(el(0, 0, 40, 30, '#f0e8d8') + ''.join(thin(f'M{sx*34},{y} l{sx*30},{dy}', INK, 4) for sx in (-1, 1) for y, dy in ((-10, -22), (0, -4), (10, 18))) + el(sx := 0, 0, 0, 0, 'none') + dot(-12, -22, 6) + dot(12, -22, 6) + thin('M-14,-28 l-4,-12 M14,-28 l4,-12', INK, 3) + ''.join(thin(f'M{sx*38},{y} q{sx*30},{dy} {sx*50},{dy+14}', INK, 4) for sx in (-1, 1) for y, dy in ((-4, -6),)), 250, 300, 1, -20)
    b += arrow(330, 350, 400, 392) if 0 else ''
    b += text(400, 580, 'ghost crab on the curving wet edge', 's')
    return b

@reg('sci.senses.perception.L3', 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#1f2a55', 0, 'stroke="none"') + rect(0, 0, 800, 380, '#e8a870', 0, 'stroke="none"') + rect(0, 120, 800, 260, '#f0b890', 0, 'stroke="none"', ) 
    b += circ(520, 190, 90, '#fff6c8') + circ(490, 170, 14, '#e8dcaa') + circ(545, 215, 18, '#e8dcaa') + circ(530, 150, 9, '#e8dcaa')
    for x, w, h in ((40, 70, 220), (140, 90, 280), (240, 60, 190), (300, 70, 250), (560, 80, 260), (650, 90, 200), (720, 70, 300)): b += rect(x, 380 - h, w, h, '#4a4f68', 2)
    b += rect(0, 380, 800, 220, '#2a2f4a', 0, 'opacity="0"')
    b += rect(20, 20, 760, 560, 'none', 24, 'stroke="#5a5f70" style="stroke-width:30;fill:none"')
    for x in (130, 400, 690): b += rect(x - 14, 0, 28, 600, '#1f2440', 0, 'opacity=".55" stroke="none"') 
    b += rect(30, 470, 740, 100, '#3a4560', 0, 'opacity="0"')
    return b

@reg('sci.sky.exploring-space.L3', 'story.4')
def _():
    b = rect(0, 0, 800, 600, '#0f1a3a', 0, 'stroke="none"') + rect(0, 200, 800, 160, '#233a78', 0, 'stroke="none"')
    for y, c in ((330, '#2d4a8a'), ):
        b += rect(0, y, 800, 30, c, 0, 'stroke="none"')
    for x, y in ((60, 60), (200, 100), (620, 50), (740, 140), (120, 180), (420, 40)): b += dot(x, y, 2.5, '#fff6e0')
    for r, c, o in ((190, '#f28c28', .35), (140, '#f7a24a', .5), (90, '#ffb860', .7)): b += el(430, 250, r * 1.3, r * .65, c, 0, f'opacity="{o}" stroke="none"').replace('class="o"', '')
    b += pth('M0,420 H800 V600 H0 Z', '#14213f', 'stroke="none"').replace('class="o"', '')
    b += rect(0, 440, 800, 160, '#0d1530', 0, 'stroke="none"')
    for y in (455, 490, 530): b += thin(f'M-10,{y} q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', '#6a8fd0', 3)
    b += text(400, 585, 'glowing cloud above the beach', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#0d1530"')
    return b

@reg('sci.sky.history-of-astronomy.L3', 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#f3ead7', 0, 'stroke="none"')
    b += pth('M170,150 H630 L590,540 Q585,560 560,560 H240 Q215,560 210,540 Z', '#cfd6e6') + pth('M182,190 H618 L580,530 H220 Z', '#9ed3f0')
    b += thin('M200,190 q30,-10 60,0 t60,0 t60,0 t60,0 t60,0 t60,0', '#fff6e0', 4)
    b += pth('M310,200 L320,250 H480 L490,200 Z', '#e8393e') + thin('M330,214 H470', '#fff6e0', 4)
    b += rect(390, 232, 20, 6, '#fff6e0', 0, 'stroke="none"')
    b += thin('M400,252 V310', '#4a9ed9', 5) + thin('M390,285 q-10,10 0,22 M410,285 q10,10 0,22', '#4a9ed9', 3) + circ(400, 322, 6, '#4a9ed9') + circ(388, 340, 4, '#4a9ed9') + circ(412, 345, 4, '#4a9ed9')
    b += arrow(440, 440, 405, 345) + text(430, 470, 'water comes up', 's') + text(430, 498, 'through the hole', 's')
    b += rect(330, 296, 140, 10, 'none', 0, 'opacity="0"')
    return b

@reg('sci.sky.life-beyond-earth.L3', 'story.2')
def _():
    b = rect(0, 0, 800, 600, '#d9c8a8', 0, 'stroke="none"') + rect(0, 0, 800, 100, '#e9e2d0', 0, 'stroke="none"')
    b += pth('M100,200 H700 V430 Q700,470 660,470 H140 Q100,470 100,430 Z', '#cfd6e6') + rect(125, 225, 550, 215, '#aeb8c9', 14)
    for i in range(6):
        x = 135 + i * 90; hard = i < 3
        b += rect(x, 235, 78, 90, '#f6fbff' if hard else '#bfe0ee', 10) + rect(x, 335, 78, 90, '#f6fbff' if hard else '#bfe0ee', 10)
        if not hard: b += thin(f'M{x+10},255 q30,10 58,-4 M{x+10},355 q30,10 58,-4', '#fff', 5)
    b += text(240, 510, 'hard', 's') + text(560, 510, 'soft and slushy', 's')
    return b

@reg('sci.sky.life-beyond-earth.L3', 'story.4')
def _():
    b = rect(0, 0, 800, 600, '#7ec8f0', 0, 'stroke="none"') + rect(0, 0, 800, 90, '#cfeaf7', 0, 'stroke="none"')
    b += rect(0, 90, 800, 60, '#fff', 0) + rect(0, 150, 800, 450, '#a5dcf5', 0)
    for x in (150, 330, 520, 680): b += pth(f'M{x},150 q-20,200 15,420 H{x+34} q-10,-200 4,-420 Z', '#1f3a78')
    b += f'<line x1="0" y1="150" x2="800" y2="150" stroke="{INK}" stroke-width="4"/>'
    b += circ(340, 340, 85, '#fff6e0').replace('fill="#fff6e0"', 'fill="#fff6e0" fill-opacity=".9"')
    for x, y, r in ((310, 320, 18), (370, 350, 12), (340, 385, 14), (305, 370, 9)): b += el(x, y, r, r * .55, '#3fa04a', 20) + el(x - 3, y - 2, r * .4, r * .2, '#8fd07a', 20, 'stroke-width="0" ')
    b += text(340, 450, 'tiny microbes, enlarged', 's')
    b += text(400, 120, 'sea ice', 't') + text(580, 330, 'dark water channels', 's')
    return b

@reg('sci.sky.moon-phases.L3', 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#14213f', 0, 'stroke="none"')
    for x, y in ((60, 60), (700, 80), (400, 40), (220, 120), (610, 130)): b += dot(x, y, 2.5, '#fff6e0')
    b += pth('M130,170 L400,60 L670,170 Z', '#8a2a2a') + rect(150, 170, 500, 24, '#6b4a2a', 4) + rect(160, 194, 22, 330, '#8b2a2a', 3) + rect(618, 194, 22, 330, '#8b2a2a', 3)
    b += rect(150, 520, 500, 30, '#3a3a4a', 4)
    b += thin('M400,170 V270', '#f2a900', 4) + pth('M372,270 H428 L418,320 H382 Z', '#ffe27a') + circ(400, 296, 40, '#ffe27a').replace('fill="#ffe27a"', 'fill="#ffe27a" fill-opacity=".25" stroke="none"').replace('class="o"', '')
    b += el(400, 470, 140, 36, '#6b4a2a') + rect(262, 470, 276, 50, '#6b4a2a', 0, 'stroke="none"') + el(400, 520, 138, 12, '#4a3220')
    b += circ(400, 455, 80, '#d9a84a').replace('circle class', 'circle class') 
    b += f'<defs><clipPath id="m"><circle cx="400" cy="455" r="74"/></clipPath></defs><g clip-path="url(#m)"><circle cx="400" cy="455" r="74" fill="#f2d88a"/><circle cx="465" cy="425" r="75" fill="#2a2f4a"/></g>'
    b += circ(400, 455, 74, 'none')
    b += text(400, 590, 'a curved shadow creeps across the mirror', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#14213f"')
    return b

@reg('sci.sky.moons-asteroids-comets.L3', 'story.2')
def _():
    b = rect(0, 0, 800, 600, '#e8a060', 0, 'stroke="none"') + rect(0, 0, 800, 220, '#2f3a78', 0, 'stroke="none"')
    b += rect(0, 150, 800, 150, '#a86a8a', 0, 'stroke="none"', ) + rect(0, 260, 800, 100, '#f0a060', 0, 'stroke="none"')
    for x, y in ((70, 50), (250, 30), (520, 60), (700, 90), (140, 110)): b += dot(x, y, 2.5, '#fff6e0')
    b += f'<line x1="140" y1="230" x2="640" y2="70" stroke="#fffdf5" stroke-width="12" stroke-linecap="round"/><line x1="140" y1="230" x2="640" y2="70" stroke="#fffdf5" stroke-width="22" stroke-linecap="round" opacity=".3"/>'
    b += tree(560, 380, 1.2, '#2a3a30').replace('#8b5a2b', '#2a2418')
    for x, w, h in ((30, 120, 130), (170, 100, 90), (290, 90, 160), (660, 120, 110), (150, 60, 40)): b += rect(x, 520 - h, w, h, '#2a2a3a', 2)
    b += rect(0, 520, 800, 80, '#1f1f2e', 0, 'stroke="none"')
    return b

@reg('sci.sky.moons-asteroids-comets.L3', 'story.4')
def _():
    b = rect(0, 0, 800, 600, '#f3ead7', 0, 'stroke="none"') + rect(60, 40, 680, 520, '#fffdf5', 6)
    for y in range(80, 540, 32): b += thin(f'M80,{y} H720', '#cfe0f0', 2)
    b += circ(380, 290, 80, 'none').replace('class="o"', 'class="o" style="stroke:#33384d;stroke-width:5"')
    b += f'<ellipse cx="460" cy="290" rx="290" ry="85" transform="rotate(-18 460 290)" fill="none" stroke="#33384d" stroke-width="5"/>'
    for k in range(6):
        a = math.radians(180 + k * 55 + 10); x = 460 + 290 * math.cos(a); y = 290 + 85 * math.sin(a)
        xr = 460 + (x - 460) * math.cos(math.radians(-18)) - (y - 290) * math.sin(math.radians(-18)); yr = 290 + (x - 460) * math.sin(math.radians(-18)) + (y - 290) * math.cos(math.radians(-18))
        b += dot(round(xr), round(yr), 7, '#33384d')
    b += pencil(240).replace('fill', 'fill') if 0 else g(pencil(240), 620, 500, 1, 8)
    b += text(380, 295, 'Earth', 's') if 0 else ''
    return b

@reg('sci.sky.sun-moon-stars.L3', 'story.5')
def _():
    b = rect(0, 0, 800, 600, '#14213f', 0, 'stroke="none"') + rect(0, 380, 800, 220, '#1f3a78', 0, 'stroke="none"')
    for x, y in ((60, 60), (700, 80), (420, 40), (250, 120), (600, 160), (130, 200)): b += dot(x, y, 2.5, '#fff6e0')
    b += poly([(190, 160), (780, 300), (780, 520), (190, 200)], '#ffe27a').replace('class="o"', '').replace('fill="#ffe27a"', 'fill="#ffe27a" fill-opacity=".45"')
    b += poly([(150, 70), (210, 70), (225, 520), (135, 520)], '#fffdf5') + rect(145, 30, 70, 40, '#e8393e', 6) + rect(150, 100, 70, 6, '#e8393e', 0, 'stroke="none"') + rect(142, 250, 80, 6, '#e8393e', 0, 'stroke="none"') + rect(138, 400, 85, 6, '#e8393e', 0, 'stroke="none"') + circ(180, 100, 14, '#ffe27a')
    b += rect(100, 520, 160, 80, '#3a3a4a', 4)
    b += g(pth('M-80,0 H80 L60,40 H-60 Z', '#8b5a2b') + pth('M-10,0 V-90 L50,0 Z', '#fffdf5') + rect(-4, -100, 8, 100, '#6b4a2a', 0), 560, 420, 1, 0)
    for x in (300, 420, 540, 660): b += thin(f'M{x-60},470 q30,-10 60,0 t60,0', '#6a8fd0', 3)
    return b

@reg('sci.sky.the-sun.L3', 'story.2')
def _():
    b = rect(0, 0, 800, 600, '#d9c8a8', 0, 'stroke="none"') + rect(80, 120, 640, 400, '#fffdf5', 6)
    b += rect(240, 250, 120, 80, '#c8643a', 4)
    b += g(circ(0, 0, 80, '#dff3ff').replace('fill="#dff3ff"', 'fill="#dff3ff" fill-opacity=".7"') + circ(0, 0, 66, 'none').replace('class="o"', 'class="o" style="stroke-width:2"') + thin('M-40,-40 Q-20,-60 10,-62', '#fff', 6), 300, 230, 1, -14)
    b += rect(250, 296, 100, 10, '#6b3a1a', 0, 'opacity="0"')
    b += f'<polygon points="300,238 520,370 500,390 292,252" fill="#ffe27a" fill-opacity=".6"/>'
    b += circ(515, 380, 14, '#7a4a22') + circ(515, 380, 7, '#2a1a10') + thin('M515,365 q-10,-30 10,-50 q15,-20 -5,-50', '#9aa3a8', 5)
    b += rect(580, 400, 70, 100, '#cfd6e6', 10) + el(615, 400, 35, 8, '#aeb8c9')
    b += text(420, 560, 'light focused to a bright point', 's')
    return b

@reg('sci.sound.hearing.L3', 'story.3')
def _():
    b = rect(0, 0, 800, 600, '#d9c8a8', 0, 'stroke="none"')
    b += rect(120, 60, 560, 340, '#33384d', 14) + rect(140, 80, 520, 300, '#f6fbff', 4) + pth('M60,400 H740 L700,470 H100 Z', '#8a90a8')
    b += f'<line x1="200" y1="150" x2="620" y2="150" stroke="#2a9a4a" stroke-width="4" stroke-dasharray="10 6"/>' + text(220, 135, 'normal', 's', 'start')
    pts = [(220, 160), (270, 158), (320, 165), (380, 200), (440, 250), (500, 280), (560, 318)]
    b += line(pts, 3, 'stroke="#8a90a8"') + ''.join(circ(x, y, 11, '#3b8fd9') for x, y in pts)
    b += text(220, 365, 'LOW', 't', 'start') + text(560, 365, 'HIGH', 't')
    b += g(thin('M-60,0 a60,60 0 0 1 120,0', '#33384d', 9) + rect(-72, -4, 24, 48, '#e8393e', 8) + rect(48, -4, 24, 48, '#e8393e', 8), 400, 520, 0.9, 0)
    return b


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in OUT.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
