"""Code-drawn diagrams (molecules of life, energy currency, enzymes, light colour, invisible light, national identity...), flat style.
python3 app/build/drawings_py/l45_h309.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURPLE, WHITE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#8a4fb3', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=5): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def aa(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = 16
    p = [(x2, y2), (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)), (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))]
    return thin(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def bead(x, y, r=14, f=BLUE, lab=None):
    return circ(x, y, r, f) + (T(x, y + 7, lab, 's') if lab else '')
def chain(pts, f=BLUE, r=13, cols=None):
    b = wl(pts, INK, 4)
    return b + ''.join(circ(x, y, r, (cols[i % len(cols)] if cols else f)) for i, (x, y) in enumerate(pts))
def blood(y, x0=0, x1=800, h=50): return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" fill="#f4a49a" stroke="{INK}" stroke-width="4"/>'
def rbc(x, y, s=1): return g(el(0, 0, 40, 40, '#e0463b') + el(0, 0, 18, 18, '#b72f27'), x, y, s)
def cellb(cx, cy, rx, ry, f='#e6f3d6', n=True): return el(cx, cy, rx, ry, f) + (circ(cx + rx * .15, cy - ry * .1, min(rx, ry) * .3, '#c3a6e0') if n else '')
def hexring(cx, cy, r, f='#fff', col=INK, lab=None):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    return poly(pts, f) + (T(cx, cy + 7, lab, 's') if lab else '')
def pent(cx, cy, r, f='#fff', lab=None):
    pts = [(cx + r * math.cos(math.radians(72 * k - 90)), cy + r * math.sin(math.radians(72 * k - 90))) for k in range(5)]
    return poly(pts, f) + (T(cx, cy + 7, lab, 's') if lab else '')
def phosph(x, y, r=14): return thin(x, y - r, x, y - r, INK, 1) + circ(x, y, r, YEL)
def ladder(x0, y0, n, dx, h, cols):
    b = ''
    for i in range(n): b += thin(x0 + i * dx, y0, x0 + i * dx, y0 + h, cols[i % len(cols)], 8)
    return b
def helix(x0, y0, L, amp, cols, rungs=9, wlen=None):
    wlen = wlen or L / 1.5
    a = sine(x0, y0, L, amp, wlen); b = sine(x0, y0, L, amp, wlen, math.pi)
    s = ''
    for i in range(rungs):
        k = int(i * (len(a) - 1) / (rungs - 1)); s += thin(a[k][0], a[k][1], b[k][0], b[k][1], cols[i % len(cols)], 7)
    return s + wl(a, INK, 6) + wl(b, INK, 6)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
U = 'sci.life-chemistry.molecules-of-life.L5'
# term.0 water
put(U, 'term.0', title('A water molecule') + thin(340, 345, 300, 385, INK, 8) + thin(460, 345, 500, 385, INK, 8) + circ(400, 290, 100, '#e8593b') + circ(285, 410, 52, '#ffffff') + circ(515, 410, 52, '#ffffff')
   + T(400, 302, 'O', 't') + T(285, 420, 'H', 't') + T(515, 420, 'H', 't') + T(400, 150, 'oxygen (big)', 's') + T(400, 540, 'two hydrogens (small) joined to one oxygen', 's'))
# term.1 food with sugar rings
put(U, 'term.1', title('Food made of sugars') + el(180, 330, 110, 55, '#fff') + el(180, 320, 85, 38, '#f5f0e0') + ''.join(el(150 + i * 14, 315 + (i % 2) * 8, 8, 5, '#fffdf5', 20 * i) for i in range(6))
   + el(420, 330, 85, 85, '#e8b46a') + el(420, 330, 70, 70, '#f0c585') + el(630, 330, 70, 90, '#f6a52b', 20) + el(630, 330, 40, 60, '#f9c14a', 20)
   + T(180, 440, 'rice', 's') + T(420, 440, 'roti', 's') + T(630, 440, 'mango', 's')
   + hexring(180, 500, 30, '#fff') + hexring(420, 500, 30, '#fff') + hexring(630, 500, 30, '#fff') + T(400, 580, 'each has sugar rings inside', 's'))
# term.2 rasam with oil drops
put(U, 'term.2', title('Oil floats on rasam') + el(400, 340, 220, 70, '#e7e0d6') + path('M180,330 Q200,480 400,490 Q600,480 620,330Z', '#e7e0d6') + el(400, 330, 200, 55, '#c9552b')
   + ''.join(el(x, y, r, r * .6, '#f6c744') for x, y, r in ((300, 320, 22), (380, 340, 16), (450, 315, 26), (520, 340, 18), (350, 305, 12), (480, 350, 12))) + T(400, 560, 'golden drops of fat (oil) on top', 's'))
# term.3 chain of beads folded into a ball
cols = [BLUE, RED, YEL, GREEN, PURPLE, ORG]
pts = [(120 + i * 22, 190 + 10 * math.sin(i)) for i in range(16)]
ball = [(560 + 80 * math.cos(i * .75) * (1 - i / 38), 400 + 80 * math.sin(i * .75) * (1 - i / 38) + (i % 3) * 3) for i in range(30)]
put(U, 'term.3', title('A protein: a chain that folds') + chain(pts, cols=cols) + T(280, 160, 'a chain of beads', 's') + aa(400, 250, 470, 330) + chain(ball, cols=cols, r=12) + T(560, 540, 'folds into its shape', 's'))
# term.4 DNA ladder in a cell
put(U, 'term.4', title('DNA inside a cell') + cellb(400, 320, 330, 210, '#e6f3d6', False) + el(400, 300, 200, 110, '#d9c5ee') + ladder(260, 255, 15, 20, 90, [RED, BLUE, YEL, GREEN]) + wl([(250, 255), (550, 255)], INK, 5) + wl([(250, 345), (550, 345)], INK, 5)
   + T(400, 465, 'four colours of rungs', 's') + T(400, 560, 'cell', 's'))

# term.5 marigold garland
def marigold(x, y, r=26, f='#f6a52b'):
    return ''.join(el(x + math.cos(math.radians(a)) * r * .55, y + math.sin(math.radians(a)) * r * .55, r * .5, r * .3, f, a) for a in range(0, 360, 40)) + circ(x, y, r * .35, '#e8731b')
garl = [(90 + i * 62, 250 + 40 * math.sin(i * .6)) for i in range(11)]
put(U, 'term.5', title('A garland is many marigolds') + wl(garl, INK, 4) + ''.join(marigold(x, y) for x, y in garl) + T(400, 440, 'each flower is one unit', 's') + aa(400, 410, garl[5][0], garl[5][1] + 38))
put(U, 'term.6', title('One unit, and the whole garland') + marigold(170, 280, 70) + T(170, 400, 'one unit', 's')
   + wl([(330 + i * 55, 280 + 30 * math.sin(i * .6)) for i in range(8)], INK, 4) + ''.join(marigold(330 + i * 55, 280 + 30 * math.sin(i * .6), 22) for i in range(8)) + T(530, 400, 'many units joined', 's'))
# term.7 chain snipped in stomach
put(U, 'term.7', title('Digesting: snip the chain') + path('M160,130 Q60,300 190,500 Q400,570 610,500 Q740,300 640,130 Q400,90 160,130Z', '#f4b6a6')
   + wl([(250 + i * 50, 220) for i in range(7)], INK, 4) + ''.join(bead(250 + i * 50, 220, 15) for i in range(7)) + T(400, 175, 'a long chain', 's')
   + ''.join(thin(275 + i * 50, 190, 275 + i * 50, 250, RED, 5) for i in range(6))
   + ''.join(bead(260 + i * 55, 400 + 20 * (i % 2), 15) for i in range(6)) + T(400, 480, 'single beads', 's') + aa(400, 270, 400, 345))
# term.10 glucose + blood vessel
put(U, 'term.10', title('Glucose travels in the blood') + hexring(210, 220, 70, '#fff') + T(210, 330, 'glucose', 's') + rect(0, 390, 800, 130, '#f4a49a', 0) + T(400, 420, 'blood vessel', 's')
   + hexring(300, 470, 28) + hexring(480, 470, 28) + hexring(660, 470, 28) + aa(290, 230, 350, 330) + T(400, 570, 'carried round the body', 's'))
# term.11 sucrose
put(U, 'term.11', title('Two rings linked') + hexring(260, 300, 90, '#fff') + T(260, 310, 'glucose', 's') + pent(520, 300, 80, '#fff') + T(520, 310, 'fructose', 's') + thin(350, 300, 440, 300, INK, 10) + circ(395, 300, 12, RED)
   + T(400, 470, 'two sugar rings joined: table sugar', 's'))
# term.12 milk + two rings
def glass(cx, by, w=130, h=190, f='#fff', lvl=.75):
    x0, x1 = cx - w / 2, cx + w / 2; top = by - h * lvl
    return (path(f'M{x0-10},{by-h} L{x0},{by} L{x1},{by} L{x1+10},{by-h}Z', '#eaf6fb') + f'<path d="M{x0-10*lvl:.0f},{top:.0f} L{x0+2},{by-3} L{x1-2},{by-3} L{x1+10*lvl:.0f},{top:.0f}Z" fill="{f}"/>'
            + path(f'M{x0-10},{by-h} L{x0},{by} L{x1},{by} L{x1+10},{by-h}', 'none'))
put(U, 'term.12', title('Milk sugar') + glass(160, 450) + T(160, 500, 'milk', 's') + hexring(430, 280, 66, '#fff') + T(430, 288, 'glucose', 's') + hexring(640, 280, 66, '#e8f5ff') + T(640, 288, 'galactose', 's') + thin(496, 280, 574, 280, INK, 10) + T(535, 420, 'two rings linked: lactose', 's'))
# term.13 starch coil inside rice grain
coil = [(400 + (30 + 4 * i) * math.cos(i * .8), 300 + (18 + 2 * i) * math.sin(i * .8)) for i in range(24)]
put(U, 'term.13', title('Starch inside a grain of rice') + el(150, 300, 50, 110, '#fffdf5', 30) + path('M150,300 L330,170', 'none', 3) + path('M150,300 L330,430', 'none', 3) + circ(430, 300, 160, '#fffdf5')
   + wl([(400 + (14 + 5 * i) * math.cos(i * .7), 300 + (14 + 4 * i) * math.sin(i * .7)) for i in range(30)], INK, 4) + ''.join(bead(400 + (14 + 5 * i) * math.cos(i * .7), 300 + (14 + 4 * i) * math.sin(i * .7), 9, BLUE) for i in range(30))
   + T(400, 540, 'a coiled chain of sugar beads', 's') + T(150, 440, 'rice grain', 's'))
# term.15 parallel chains
put(U, 'term.15', title('Straight chains packed side by side') + ''.join(wl([(120, 150 + k * 60), (680, 150 + k * 60)], INK, 4) + ''.join(bead(130 + i * 28, 150 + k * 60, 11, GREEN if k % 2 else '#9fd36b') for i in range(20)) for k in range(5))
   + T(400, 500, 'together they make a strong fibre', 's'))
# term.18 ghee katori
def katori(cx, by, w=260, h=110, f='#fff3b0'):
    return path(f'M{cx-w/2},{by-h} Q{cx-w/2+10},{by} {cx},{by} Q{cx+w/2-10},{by} {cx+w/2},{by-h}Z', STEEL) + el(cx, by - h, w / 2, 20, '#e6e9ef') + el(cx, by - h + 4, w / 2 - 14, 14, f)
put(U, 'term.18', title('Ghee is solid fat') + katori(400, 420) + T(400, 500, 'solid ghee in a steel katori', 's') + ''.join(thin(300 + i * 50, 300, 300 + i * 50, 300, INK, 1) for i in range(1)))
# term.19 oil pouring
put(U, 'term.19', title('Oil is liquid fat') + g(path('M-40,-130 L40,-130 L40,-40 Q75,-10 75,30 L75,140 L-75,140 L-75,30 Q-75,-10 -40,-40Z', '#f4d35e') + rect(-34, -160, 68, 34, GREY, 4) + T(0, 90, 'oil', 's'), 260, 190, 1, 120)
   + path('M395,300 Q470,330 480,420', 'none', 14, '#f2a516') + el(480, 480, 150, 40, '#555566') + el(480, 462, 130, 26, '#f2c14e') + T(480, 560, 'pan', 's') + T(260, 420, 'at room temperature it flows', 's'))
# term.20 three tails to hub
tail = lambda x0, y0, a, L=210: wl([(x0 + t * math.cos(a) - 14 * math.sin(a) * math.sin(t / 14) * math.sin(a) * 0 + 12 * math.sin(t / 12) * -math.sin(a), y0 + t * math.sin(a) + 12 * math.sin(t / 12) * math.cos(a)) for t in range(0, L, 6)], '#f2a516', 10)
put(U, 'term.20', title('Three tails on one hub') + tail(330, 300, -.7) + tail(330, 300, 0) + tail(330, 300, .7) + rect(290, 255, 60, 90, '#c9b8e8', 14) + T(320, 308, 'hub', 's') + T(580, 150, 'fatty tails', 's') + aa(540, 160, 500, 215, INK, 3))
# term.21 head with two tails, two rows
def phl(x, y, flip=1, s=1):
    return g(wl([(-8, 20 * flip), (-8, 80 * flip), (-4, 100 * flip), (-8, 120 * flip), (-6, 140 * flip)], '#f2a516', 6) + wl([(8, 20 * flip), (8, 70 * flip), (12, 100 * flip), (8, 120 * flip), (10, 140 * flip)], '#f2a516', 6) + circ(0, 0, 22, '#4aa3df'), x, y, s)
put(U, 'term.21', title('A head and two tails') + ''.join(phl(120 + k * 70, 240, 1) for k in range(10)) + ''.join(phl(120 + k * 70, 400, -1) for k in range(10)) + T(400, 120, 'round head', 's') + T(400, 555, 'two tails, tails face tails', 's'))
# term.22 zoom to bilayer
put(U, 'term.22', title('A cell wall is a double sheet') + circ(210, 300, 120, '#e6f3d6') + circ(230, 300, 36, '#c3a6e0') + aa(310, 290, 400, 290, INK, 3)
   + circ(590, 300, 170, '#fff') + ''.join(phl(480 + k * 36, 240, 1, .7) for k in range(7)) + ''.join(phl(480 + k * 36, 360, -1, .7) for k in range(7)) + T(590, 520, 'heads out, tails in', 's') + T(210, 470, 'cell', 's'))
# term.23 lotus leaf
put(U, 'term.23', title('Rain rolls off a lotus leaf') + el(400, 380, 300, 90, '#4f9a3a') + el(400, 370, 280, 76, '#68b04a') + ''.join(thin(400, 370, 400 + 260 * math.cos(a), 370 + 66 * math.sin(a), '#4f9a3a', 3) for a in [k * .6 for k in range(11)])
   + ''.join(drop(x, y, s) for x, y, s in ((300, 340, .7), (450, 330, .8), (540, 380, .6))) + drop(650, 440, .8) + drop(680, 500, .7) + wl([(560, 380), (650, 420)], '#9fd3ef', 3) + wl([(340, 100), (340, 200)], '#9fd3ef', 4) + wl([(480, 90), (480, 190)], '#9fd3ef', 4) + ''.join(drop(x, y, .6) for x, y in ((340, 230), (480, 215)))
   + T(400, 560, 'water beads up and rolls away', 's'))
# term.24 cholesterol rings among phospholipids
def rings4(x, y, s=1):
    return g(hexring(0, 0, 22, '#f2c14e') + hexring(38, 22, 22, '#f2c14e') + hexring(0, 44, 22, '#f2c14e') + pent(62, -4, 18, '#f2c14e') .replace('<polygon', '<polygon') , x, y, s)
put(U, 'term.24', title('Four rings among the lipids') + ''.join(phl(90 + k * 70, 200, 1, .8) for k in range(10) if k not in (3, 4, 5)) + ''.join(phl(90 + k * 70, 400, -1, .8) for k in range(10) if k not in (3, 4, 5))
   + g(hexring(-22, 0, 24, '#e8593b') + hexring(24, 0, 24, '#e8593b') + hexring(70, 0, 24, '#e8593b') + pent(112, 0, 22, '#e8593b'), 340, 300, 1) + T(400, 520, 'four joined rings: cholesterol', 's'))
# term.26 bone with calcium
def bone(cx, cy, L=420, th=60):
    x0, x1 = cx - L / 2, cx + L / 2
    return (rect(x0 + 30, cy - th / 2, L - 60, th, '#f3ead2', 14) + ''.join(circ(x, y, 34, '#f3ead2') for x, y in ((x0 + 25, cy - 34), (x0 + 25, cy + 34), (x1 - 25, cy - 34), (x1 - 25, cy + 34)))
            + rect(x0 + 40, cy - th / 2 + 6, L - 80, th - 12, '#f3ead2', 12, 'stroke="none"'))
put(U, 'term.26', title('Calcium makes bone hard') + g(bone(0, 0), 400, 280, 1.5) + ''.join(circ(250 + i * 60, 280 + (i % 2) * 14 - 7, 12, '#9fd3ef') for i in range(6)) + T(400, 460, 'calcium', 't') + aa(400, 430, 400, 330, INK, 4))
# term.28 twenty beads
cl = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#8a4fb3', '#f4a6b8', '#2a9d8f', '#a9794a', '#8f8f98']
put(U, 'term.28', title('Twenty different beads') + wl([(90, 300), (710, 300)], INK, 5) + ''.join(circ(90 + i * 32.6, 300, 15, cl[i % 10] if i < 10 else cl[(i * 3 + 1) % 10]) for i in range(20)) + T(400, 400, 'twenty kinds of amino acid', 's'))
# term.30 straight chain beside folded
fold = [(560 + 90 * math.cos(i * .95 + 1) * (1 - i / 40), 330 + 90 * math.sin(i * .95 + 1) * (1 - i / 40)) for i in range(26)]
put(U, 'term.30', title('Same chain, two shapes') + wl([(70, 300), (330, 300)], INK, 4) + ''.join(bead(70 + i * 22, 300, 10, cl[i % 6]) for i in range(13)) + T(200, 360, 'straight chain', 's')
   + wl(fold, INK, 4) + ''.join(bead(x, y, 10, cl[i % 6]) for i, (x, y) in enumerate(fold)) + T(560, 480, 'folded shape', 's'))
# term.31 folded to tangled
tang = [(540 + 90 * math.sin(i * 1.7) + 20 * math.cos(i * .5), 300 + 70 * math.cos(i * 1.3) + 25 * math.sin(i)) for i in range(40)]
put(U, 'term.31', title('Heat unfolds a protein') + circ(160, 300, 70, '#4aa3df') + path('M120,300 Q160,240 200,300 Q160,360 120,300', 'none', 5, '#fff') + T(160, 420, 'folded', 's')
   + aa(250, 300, 410, 300) + T(330, 270, 'heat', 't')
   + wl(tang, '#4aa3df', 8) + T(540, 420, 'tangled thread', 's') + T(540, 480, 'it cannot work', 's'))
# term.32 enzyme pocket gripping starch
put(U, 'term.32', title('Enzyme pocket grips starch') + path('M170,330 Q170,250 320,250 Q340,330 400,335 Q460,330 480,250 Q630,250 630,330 L630,440 Q400,480 170,440Z', '#9fd3ef')
   + wl([(80, 200), (200, 200), (320, 215), (360, 285), (440, 285), (480, 215), (600, 200), (720, 200)], INK, 4) + ''.join(bead(x, y, 17, YEL) for x, y in ((100, 200), (160, 200), (220, 202), (290, 210), (360, 282), (440, 282), (510, 210), (570, 202), (640, 200), (700, 200)))
   + T(400, 530, 'enzyme (a protein) with a pocket', 's') + T(400, 130, 'starch chain', 's'))
# term.33 red blood cell with oxygen on haemoglobin
put(U, 'term.33', title('Oxygen rides on haemoglobin') + el(400, 300, 260, 210, '#e0463b') + el(400, 300, 100, 80, '#b72f27', 0, 'style="stroke-width:0"') + ''.join(g(circ(0, 0, 22, '#8c1f1a') + circ(0, -22, 12, '#9fd3ef') .replace('class="o"', 'class="o"'), x, y) for x, y in ((250, 230), (550, 230), (260, 380), (540, 380), (400, 170), (400, 435)))
   + T(400, 308, 'red blood cell', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"') + T(400, 570, 'blue balls: oxygen on small red shapes', 's'))
# term.35 antibody Y gripping germ
def Y(x, y, s=1, rot=0, f=GREEN):
    return g(wl([(0, 90), (0, 0)], INK, 22) + wl([(0, 0), (-50, -70)], INK, 22) + wl([(0, 0), (50, -70)], INK, 22) + wl([(0, 90), (0, 0)], f, 14) + wl([(0, 0), (-50, -70)], f, 14) + wl([(0, 0), (50, -70)], f, 14), x, y, s, rot)
put(U, 'term.35', title('An antibody grips a germ') + circ(400, 180, 75, '#c3a6e0') + ''.join(thin(400 + 75 * math.cos(a), 180 + 75 * math.sin(a), 400 + 95 * math.cos(a), 180 + 95 * math.sin(a), INK, 5) for a in [k * .5 for k in range(13)])
   + Y(400, 390, 1.7, 0) + T(400, 585, 'antibody (Y shape)', 's') + T(570, 190, 'germ', 's'))
# term.36 fountain
put(U, 'term.36', title('Like a fountain: the shape stays') + rect(250, 440, 300, 90, '#9fd3ef', 10) + rect(380, 300, 40, 140, STEEL, 6) + ''.join(wl([(400, 300), (400 + d * .35, 200), (400 + d, 330)], 'none', 1) for d in ()) 
   + ''.join(path(f'M400,300 Q{400 + d * .7},{150} {400 + d},{430}', 'none', 8, '#6fb8e8') for d in (-150, -90, 90, 150)) + path('M400,300 L400,180', 'none', 8, '#6fb8e8') + ''.join(drop(x, y, .6) for x, y in ((310, 330), (490, 330), (350, 260), (450, 260), (400, 160)))
   + T(150, 300, 'water arrives', 's') + T(650, 300, 'water leaves', 's') + aa(150, 330, 300, 460, INK, 4) + aa(500, 460, 650, 330, INK, 4) + T(400, 575, 'the water keeps changing; the fountain looks the same', 's'))
# term.37 twisted ladder
put(U, 'term.37', title('A twisted ladder: DNA') + helix(80, 300, 640, 90, [RED, BLUE, YEL, GREEN], 17, 320) + T(400, 480, 'four colours of rungs', 's'))
# term.38 strand leaving nucleus
put(U, 'term.38', title('A single strand leaves the centre') + cellb(330, 310, 290, 220, '#e6f3d6', False) + circ(260, 300, 110, '#d9c5ee') + helix(200, 300, 120, 30, [RED, BLUE, YEL, GREEN], 5, 80).replace('stroke-width="6"', 'stroke-width="4"')
   + wl(sine(330, 300, 330, 20, 70, 0, 6), PURPLE, 7) + aa(560, 300, 640, 300, INK, 5).replace('<line', '<line') + T(260, 440, 'centre of the cell', 's') + T(560, 360, 'single strand', 's').replace('y="360"', 'y="360"'))
# term.39 four beads A T G C
put(U, 'term.39', title('Four letters of DNA') + ''.join(circ(130 + i * 180, 300, 62, c) + T(130 + i * 180, 318, l, 't').replace('class="t"', 'class="t" style="font-size:52px"') for i, (l, c) in enumerate((('A', RED), ('T', BLUE), ('G', '#f6c744'), ('C', GREEN)))) + T(400, 450, 'A, T, G and C', 's'))
# term.40 triplets
trip = ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#8a4fb3', '#f28c28']
put(U, 'term.40', title('Read in groups of three') + wl([(80, 200), (720, 200)], INK, 4) + ''.join(circ(100 + i * 36, 200, 14, [RED, BLUE, '#f6c744', GREEN][(i * 7 + i // 3) % 4]) for i in range(18)) + ''.join(thin(80 + 108 * k + 108 - 18, 160, 80 + 108 * k + 108 - 18, 240, INK, 3) for k in range(0, 6) if k < 5)
   + ''.join(bead(100 + 108 * k + 36, 360, 24, trip[k]) + aa(100 + 108 * k + 36, 245, 100 + 108 * k + 36, 330, INK, 3) for k in range(6)) + T(400, 450, 'each group of three letters: one bead of a protein', 's'))
# term.42 carbon with four balls
put(U, 'term.42', title('Carbon holds four partners') + ''.join(thin(400, 300, 400 + 150 * math.cos(a), 300 + 150 * math.sin(a), INK, 10) for a in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4))
   + circ(400, 300, 70, '#555566') + T(400, 314, 'C', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:40px"') + ''.join(circ(400 + 150 * math.cos(a), 300 + 150 * math.sin(a), 38, '#fff') for a in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4))
   + T(400, 560, 'a carbon ball with four smaller balls', 's'))
# term.43 ribosome
put(U, 'term.43', title('A ribosome builds a protein') + el(400, 330, 160, 60, '#9fd3ef') + el(400, 250, 120, 70, '#6fb8e8') + wl([(60, 330), (180, 330), (400, 330), (740, 330)], PURPLE, 8) + T(150, 380, 'RNA tape', 's')
   + wl([(400, 250), (400, 180), (440, 130), (500, 110), (560, 90)], INK, 4) + ''.join(bead(x, y, 14, cl[i % 6]) for i, (x, y) in enumerate(((400, 200), (410, 160), (440, 130), (480, 112), (525, 100), (565, 88)))) + T(640, 160, 'growing chain', 's') + T(400, 520, 'two-part machine', 's'))
# term.45 four RBC with different tips
def tip(x, y, kind, col):
    return {'A': poly([(x - 10, y), (x + 10, y), (x, y - 22)], col), 'B': circ(x, y - 12, 11, col), 'AB': poly([(x - 10, y), (x, y - 22), (x + 10, y)], col) + circ(x + 18, y - 12, 9, '#4aa3df'), 'O': ''}[kind]
def rbc_tips(x, y, kind):
    b = rbc(x, y, 1.4) + T(x, y + 100, kind, 't')
    for a in range(0, 360, 45):
        px, py = x + 56 * math.cos(math.radians(a)), y + 56 * math.sin(math.radians(a))
        b += thin(px, py, x + 70 * math.cos(math.radians(a)), y + 70 * math.sin(math.radians(a)), INK, 3)
        if kind == 'A': b += poly([(x + 78 * math.cos(math.radians(a)) - 8, y + 78 * math.sin(math.radians(a))), (x + 78 * math.cos(math.radians(a)) + 8, y + 78 * math.sin(math.radians(a))), (x + 78 * math.cos(math.radians(a)), y + 78 * math.sin(math.radians(a)) - 14)], '#f6c744') if False else ''
    return b
def tipped(x, y, kind):
    b = rbc(x, y, 1.3)
    for k, a in enumerate(range(0, 360, 40)):
        ex, ey = x + 62 * math.cos(math.radians(a)), y + 62 * math.sin(math.radians(a)); mx, my = x + 76 * math.cos(math.radians(a)), y + 76 * math.sin(math.radians(a))
        c = {'A': '#f6c744', 'B': '#4aa3df', 'AB': ('#f6c744', '#4aa3df')[k % 2], 'O': None}[kind]
        b += thin(ex, ey, mx, my, INK, 3)
        if c: b += circ(mx + (mx - x) * .12, my + (my - y) * .12, 9, c)
    return b + T(x, y + 118, kind, 't')
put(U, 'term.45', title('Different sugar tips') + ''.join(tipped(120 + 187 * i, 290, k) for i, k in enumerate(('A', 'B', 'AB', 'O'))) + T(400, 520, 'same cell, different sugar tips on the surface', 's'))
# term.46 virus next to a cell
put(U, 'term.46', title('A virus is far smaller than a cell') + cellb(300, 300, 270, 220, '#e6f3d6', True) + circ(640, 300, 52, '#e8593b') + ''.join(thin(640 + 52 * math.cos(a), 300 + 52 * math.sin(a), 640 + 74 * math.cos(a), 300 + 74 * math.sin(a), INK, 5) + circ(640 + 78 * math.cos(a), 300 + 78 * math.sin(a), 7, YEL) for a in [k * math.pi / 6 for k in range(12)])
   + T(300, 560, 'a cell', 's') + T(640, 430, 'a virus', 's') + T(640, 460, '(not to scale)', 's'))
# term.48 folded vs misfolded
mis = [(130 + 280 * (i / 30) + 40 * math.sin(i * 2.3), 330 + 90 * math.cos(i * 1.7)) for i in range(31)]
put(U, 'term.48', title('Right fold, wrong fold') + circ(210, 300, 100, '#7ab648') + path('M150,300 Q210,220 270,300 Q210,380 150,300', 'none', 6, '#fff') + T(210, 450, 'folded correctly: works', 's')
   + wl([(480 + 60 * math.sin(i * 1.9) + 40 * math.cos(i * .7), 300 + 80 * math.cos(i * 1.4) + 20 * math.sin(i)) for i in range(36)], '#c0504a', 8) + T(560, 450, 'folded wrongly: does not work', 's'))

# ---- energy currency ----
E = 'sci.life-chemistry.energy-currency.L5'
def ball(x, y, r, f, lab=None, lc=INK):
    return circ(x, y, r, f) + (T(x, y + 7, lab, 's').replace('class="s"', f'class="s" style="fill:{lc};stroke:none"') if lab else '')
put(E, 'term.3', title('A molecule: balls joined by sticks') + ''.join(thin(*a, INK, 10) for a in ((400, 300, 300, 200), (400, 300, 520, 220), (400, 300, 330, 410), (400, 300, 500, 400), (520, 220, 620, 280))) + ball(400, 300, 46, '#555566', 'C', '#fff') + ball(300, 200, 32, WHITE, 'H') + ball(520, 220, 40, RED, 'O', '#fff') + ball(330, 410, 32, WHITE, 'H') + ball(500, 400, 32, WHITE, 'H') + ball(620, 280, 30, WHITE, 'H')
   + T(400, 530, 'each coloured ball is one kind of atom', 's'))
# term.17 oxygen from lung to muscle cell
put(E, 'term.17', title('Oxygen travels to a muscle cell') + path('M80,200 Q40,300 100,400 Q180,420 200,300 Q190,200 80,200Z', '#f4a6b8') + T(120, 440, 'lung', 's') + rect(250, 270, 330, 60, '#f4a49a', 30) + T(415, 360, 'blood', 's') + el(680, 300, 90, 110, '#f6d0b0') + T(680, 450, 'muscle cell', 's')
   + ''.join(circ(290 + i * 75, 300, 13, '#9fd3ef') for i in range(4)) + ''.join(circ(640 + 40 * (i % 2), 270 + 40 * i, 11, '#9fd3ef') for i in range(2)) + aa(150, 190, 260, 260, INK, 4) + T(150, 160, 'oxygen in', 's') + T(400, 540, 'blue dots: oxygen', 's'))
# term.21 dots hopping
put(E, 'term.21', title('Dots hop from blob to blob') + ''.join(el(120 + 185 * i, 330, 70, 60, [PINK, '#f6c744', '#9fd3ef', '#bde0a0'][i]) for i in range(4)) + ''.join(path(f'M{150 + 185 * i},270 Q{215 + 185 * i},170 {275 + 185 * i},270', 'none', 5, ORG) + circ(150 + 185 * i, 268, 9, ORG) for i in range(3)) + T(400, 500, 'the small dot passes from one to the next', 's'))
# term.22 chain of four blobs in membrane
put(E, 'term.22', title('Four blobs in a membrane') + ''.join(phl(30 + k * 36, 220, 1, .8) for k in range(22)) + ''.join(phl(30 + k * 36, 400, -1, .8) for k in range(22)) + ''.join(el(150 + 165 * i, 310, 60, 100, [PINK, '#f6c744', '#9fd3ef', '#bde0a0'][i]) for i in range(4))
   + ''.join(circ(215 + 165 * i, 290 - 50 * (i % 2) * 0, 8, ORG) + aa(215 + 165 * i, 230, 260 + 165 * i, 230, ORG, 3) for i in range(3)) + T(400, 535, 'dots pass along the line of blobs', 's'))
# term.28 molecule moving from leg muscle to heart
put(E, 'term.28', title('A small molecule travels from leg to heart') + path('M100,220 Q40,300 100,420 L200,420 Q230,300 180,220Z', '#f6d0b0') + T(140, 470, 'leg muscle', 's') + wl([(210, 340), (400, 340), (520, 260)], '#e0463b', 28) + wl([(210, 340), (400, 340), (520, 260)], '#f4a49a', 18)
   + path('M600,200 Q560,130 640,130 Q700,130 690,200 Q690,270 640,330 Q570,280 600,200Z', '#d9524b') + T(650, 380, 'heart', 's') + ''.join(circ(260 + 60 * i, 340 - (20 if i == 4 else 0), 12, YEL) for i in range(3)) + aa(290, 300, 440, 300, INK, 4) + T(400, 540, 'in the blood vessel', 's'))
# term.30 protons leaking through membrane
put(E, 'term.30', title('Protons leak through the membrane') + ''.join(phl(30 + k * 36, 260, 1, .8) for k in range(22) if k not in (10, 11, 12)) + ''.join(phl(30 + k * 36, 420, -1, .8) for k in range(22) if k not in (10, 11, 12)) + rect(375, 230, 110, 210, '#c9b8e8', 14)
   + ''.join(circ(100 + 60 * i, 150 + (i % 3) * 20, 13, ORG) + T(100 + 60 * i, 157, '+', 's') for i in range(11) if i not in (5, 6)) + ''.join(circ(430 + 20 * i, 160 + 140 * i, 13, ORG) + T(430 + 20 * i, 167 + 140 * i, '+', 's') for i in range(3)) + aa(430, 190, 430, 270, INK, 4)
   + T(400, 545, 'crowd of + on top, a few slip through to the other side', 's'))
# term.31 leaf zoom chloroplast
put(E, 'term.31', title('Inside a leaf: a green compartment') + path('M80,420 Q110,200 300,130 Q330,320 120,450Z', '#68b04a') + wl([(100, 440), (260, 210)], '#4f9a3a', 4) + circ(130, 330, 55, 'none') + aa(250, 330, 340, 330, INK, 3)
   + circ(570, 300, 190, '#fffdf5') + el(570, 300, 130, 70, '#7ab648') + ''.join(el(520 + 25 * i, 300, 11, 5, '#3f8a30') for i in range(5)) + T(570, 420, 'chloroplast', 's') + T(180, 490, 'leaf', 's'))
# term.32 bacterium with spinning enzyme
put(E, 'term.32', title('A tiny enzyme spins in the membrane') + rect(150, 190, 500, 220, '#fff1c9', 110) + rect(170, 205, 460, 190, '#fffdf5', 95) + T(400, 330, 'bacterium (a single cell)', 's')
   + circ(400, 190, 40, '#c9b8e8') + rect(386, 150, 28, 40, '#9fd3ef', 4) + path('M360,130 Q400,90 440,130', 'none', 5, ORG) + aa(440, 130, 452, 148, ORG, 4) + T(560, 120, 'spinning enzyme', 's') + T(400, 480, 'in the cell membrane', 's'))
put(E, 'term.35', title('Dots pass between two cells') + cellb(200, 300, 130, 170, '#e6f3d6') + cellb(600, 300, 130, 170, '#f6d0b0') + ''.join(circ(350 + 25 * i, 300 + (i % 2) * 12, 10, ORG) for i in range(4)) + aa(330, 330, 470, 330, INK, 5) + T(200, 520, 'cell', 's') + T(600, 520, 'next cell', 's'))
# ---- enzymes ----
Z = 'sci.life-chemistry.enzymes.L5'
beads6 = [(250, 150), (350, 130), (450, 220), (330, 300), (240, 230), (470, 150), (520, 300)]
put(Z, 'term.13', title('Far-apart beads meet at the pocket') + wl([(120 + i * 30, 470 + 6 * math.sin(i)) for i in range(0, 24)], INK, 4) + ''.join(bead(120 + i * 30, 470 + 6 * math.sin(i), 10, '#c9ced8') for i in range(24)) + T(400, 530, 'a string of beads', 's')
   + ''.join(bead(120 + i * 30, 470 + 6 * math.sin(i), 12, c) for i, c in ((3, RED), (11, BLUE), (20, GREEN))) + aa(400, 440, 400, 340, INK, 4)
   + path('M200,130 Q200,100 330,100 Q340,200 400,210 Q460,200 470,100 Q600,100 600,130 L600,280 Q400,310 200,280Z', '#9fd3ef') + circ(370, 215, 11, RED) + circ(400, 228, 11, BLUE) + circ(430, 215, 11, GREEN) + T(540, 200, 'pocket', 's'))
therm = lambda x, y, lvl: rect(x - 12, y - 90, 24, 150, WHITE, 12) + rect(x - 6, y + 60 - lvl, 12, lvl, RED, 4) + circ(x, y + 70, 24, RED)
put(Z, 'term.14', title('Too hot, and the shape is lost') + circ(150, 280, 90, '#4aa3df') + path('M90,280 Q150,200 210,280 Q150,360 90,280', 'none', 6, '#fff') + T(150, 420, 'folded enzyme', 's') + therm(400, 250, 110) + T(400, 420, 'heat', 's')
   + wl([(640 + 80 * math.sin(i * 1.7) + 20 * math.cos(i * .5), 280 + 70 * math.cos(i * 1.3) + 25 * math.sin(i)) for i in range(40)], '#4aa3df', 8) + T(640, 420, 'tangled chain', 's') + aa(255, 280, 335, 280, INK, 4) + aa(465, 280, 530, 280, INK, 4))
put(Z, 'term.19', title('The last product switches the first step off') + rect(40, 230, 150, 150, '#9fd3ef', 10) + circ(115, 245, 24, WHITE) + rect(190, 330, 60, 22, STEEL, 4) + rect(240, 345, 20, 40, STEEL, 4) + T(115, 410, 'tank with tap', 's') + thin(115, 221, 115, 190, INK, 3).replace('INK', INK)
   + ''.join(el(330 + 120 * i, 340, 42, 30, [PINK, YEL, GREEN, PURPLE][i]) for i in range(4)) + ''.join(aa(375 + 120 * i, 340, 410 + 120 * i, 340, INK, 4) for i in range(3))
   + wl([(690, 310), (690, 170), (330, 170), (330, 305)], RED, 5) + f'<polygon points="330,312 320,290 340,290" fill="{RED}"/>' + T(510, 140, 'last product loops back and stops the first step', 's') + T(510, 440, 'a chain of enzymes', 's'))
put(Z, 'term.38', title('A hill, and a particle halfway through') + path('M0,520 L180,520 Q400,40 620,520 L800,520Z', '#8f6a45') + dashed([(250, 510), (330, 430), (400, 400), (470, 430), (550, 510)], INK, 4) + circ(400, 400, 16, ORG) + T(400, 330, 'passing through', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"') + T(400, 575, 'a tiny particle can pass through a hill it cannot climb', 's'))
put(Z, 'term.41', title('Where does life begin?') + circ(110, 300, 44, RED) + ''.join(thin(110 + 44 * math.cos(a), 300 + 44 * math.sin(a), 110 + 62 * math.cos(a), 300 + 62 * math.sin(a), INK, 5) for a in [k * math.pi / 5 for k in range(10)])
   + el(290, 300, 36, 52, '#a9794a', 30) + rect(420, 270, 120, 60, '#fff1c9', 30) + rect(660, 340, 30, 90, '#8f6a45', 4) + circ(675, 290, 70, '#68b04a')
   + ''.join(T(x, 500, l, 's') for x, l in ((110, 'virus'), (290, 'seed'), (480, 'bacterium'), (675, 'tree'))) + ''.join(aa(x, 300, x + 40, 300, INK, 4) for x in (175, 350, 560))
   + T(400, 150, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(400, 575, 'a line from simple to big: where would you draw the line?', 's'))

# ---- light colour ----
C = 'sci.light.colour.L5'
def star(cx, cy, R, r, f=YEL, n=5, rot=-90):
    pts = [(cx + (R if k % 2 == 0 else r) * math.cos(math.radians(rot + 180 * k / n)), cy + (R if k % 2 == 0 else r) * math.sin(math.radians(rot + 180 * k / n))) for k in range(2 * n)]
    return poly(pts, f)
def house(x, y, s=1, f='#e8c9a0'):
    return g(rect(-22, -20, 44, 32, f, 2) + poly([(-28, -20), (0, -46), (28, -20)], '#b5483a'), x, y, s)
def earth_scene(y0=440):
    # curved ground, sky left orange right blue
    b = f'<defs><linearGradient id="sk" x1="0" x2="1"><stop offset="0" stop-color="#f28c28"/><stop offset=".45" stop-color="#f6c744"/><stop offset=".55" stop-color="#bfe3f5"/><stop offset="1" stop-color="#6fb5e8"/></linearGradient></defs>'
    b += '<rect width="800" height="600" fill="url(#sk)"/>'
    b += f'<path d="M-50,600 L-50,{y0 + 40} Q400,{y0 - 140} 850,{y0 + 40} L850,600Z" fill="#7ab648" stroke="{INK}" stroke-width="4"/>'
    return b
def town_on_curve(x, k=1):
    y = 440 + 40 - (1 - ((x - 400) / 450) ** 2) * 180  # matches the quadratic
    return y
def roots_scene(egret=False):
    y = lambda x: 480 - (1 - ((x - 400) / 450) ** 2) * 180 + 0
    b = earth_scene()
    b += ''.join(house(x, y(x) - 2, .9) for x in (130, 160, 190)) + ''.join(house(x, y(x) - 2, .9, '#fff') for x in (610, 640, 670))
    b += wl([(150, 330), (400, 295), (650, 330)], '#fffbe0', 12).replace('stroke-linecap="round"', 'stroke-linecap="round" opacity=".9"')
    b += T(160, 110, 'evening: orange sky', 's') + T(640, 110, 'day: blue sky', 's') + T(400, 260, 'one long beam of light through the air', 's')
    if egret:
        b += g(el(0, 0, 28, 12, '#fff') + circ(30, -10, 8, '#fff') + path('M0,0 Q-30,-40 -50,-30 Q-20,-10 0,0Z', '#fff') + path('M38,-12 L58,-8 L38,-6Z', ORG) + thin(-26, 6, -60, 20, INK, 3), 520, 190)
    return b
put(C, 'roots.0', roots_scene())
put(C, 'story.3', roots_scene(True))
def wavy(x0, y0, L, amp, wlen, col, ar=True):
    return wl(sine(x0, y0, L, amp, wlen), col, 6)
def dbl(x1, y1, x2, y2, col=INK, w=4): return aa(x1, y1, x2, y2, col, w) + aa(x2, y2, x1, y1, col, w)
put(C, 'term.15', title('Which way does the wave shake?') + wl(sine(40, 250, 320, 60, 80), BLUE, 6) + dbl(60, 150, 60, 350) + T(200, 420, 'shaking only up and down', 's')
   + circ(580, 250, 8, INK) + ''.join(dbl(580 - 100 * math.cos(math.radians(a)), 250 - 100 * math.sin(math.radians(a)), 580 + 100 * math.cos(math.radians(a)), 250 + 100 * math.sin(math.radians(a)), INK, 3) for a in range(0, 180, 30)) + T(580, 420, 'shaking in every direction', 's').replace('x="580"', 'x="580"') + T(580, 135, 'looking along the wave', 's') + T(400, 520, 'a filter can let only one way through', 's'))
put(C, 'term.30', title('An atom') + circ(400, 300, 20, RED) + el(400, 300, 150, 150, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="8 7"') + circ(400 + 150 * math.cos(.7), 300 - 150 * math.sin(.7), 16, BLUE) + T(400, 370, 'middle (nucleus)', 's') + T(400, 540, 'a small dot circles the middle', 's'))
put(C, 'term.13', title('Inside a drop') + drop(200, 300, 4.5) + circ(200, 320, 22, RED).replace('class="o"', 'class="o" style="stroke-width:3"') + circ(200 + 62 * math.cos(1), 320 - 62 * math.sin(1), 9, '#fff') + el(200, 320, 62, 62, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 6"')
   + circ(560, 300, 170, '#fff') + aa(330, 300, 380, 300, INK, 4) + circ(560, 300, 26, RED) + circ(560 + 100 * math.cos(.8), 300 - 100 * math.sin(.8), 11, BLUE) + el(560, 300, 100, 100, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 6"') + T(560, 520, 'zoom in: a ball with a smaller one circling', 's').replace('x="560"', 'x="520"'))

# ---- invisible light ----
V = 'sci.light.invisible-light.L5'
def nightbg(): return rect(-10, -10, 820, 620, '#1b2250', 0) + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(45))
def WT(x, y, s, c='s', a='middle'): return T(x, y, s, c, a).replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:#1b2250"')
def dish(x, y, s=1, rot=0, f='#dfe3ea'):
    return g(path('M-60,-30 Q0,50 60,-30 Q0,10 -60,-30Z', f) + thin(0, 5, 0, 50, INK, 5) + thin(0, 50, -25, 75, INK, 5) + thin(0, 50, 25, 75, INK, 5) + thin(0, -10, 0, -55, INK, 3) + circ(0, -58, 6, RED), x, y, s, rot)
def earthb(x, y, r=60): return circ(x, y, r, BLUE) + path(f'M{x-r*.5},{y-r*.2} Q{x-r*.2},{y-r*.8} {x+r*.2},{y-r*.4} Q{x},{y} {x-r*.5},{y-r*.2}Z', GREEN, 3)
# term.2 detector counts photons
put(V, 'term.2', title('A detector counts photons') + nightbg() + star(120, 200, 40, 17, YEL) + ''.join(thin(190 + 25 * k, 200, 205 + 25 * k, 200, '#fff6e0', 5) for k in range(0)) + ''.join(circ(260 + 60 * i, 200 + 25 * (i % 2), 7, '#fff6e0') for i in range(5)) + aa(250, 260, 560, 300, '#f6c744', 4)
   + g(poly([(-90, -50), (90, -50), (50, 70), (-50, 70)], STEEL) + rect(-45, 70, 90, 30, '#555566', 4), 640, 300, 1, -15) + WT(120, 130, 'faint star', 's') + WT(250, 140, 'photons (packets of light)', 's', 'start') + WT(640, 440, 'detector: counts each one', 's').replace('x="640"', 'x="620"'))
# term.7 microwave glow
put(V, 'term.7', nightbg().replace('#1b2250', '#10163a') + rect(-10, -10, 820, 620, '#3a2030', 0).replace('class="o"', 'class="o" style="stroke:none"') + ''.join(wl(sine(60 + 100 * (k % 4), 120 + 90 * k, 230, 14, 46), '#f28c28', 5) for k in range(5)) + title('').replace('t"', 't"')
   + WT(400, 60, 'A faint glow from the early universe', 't') + WT(400, 560, 'mostly microwaves: waves far longer than light', 's'))
# term.8 hot gas X-ray
put(V, 'term.8', nightbg() + circ(400, 300, 190, '#8a4fb3').replace('class="o"', 'class="o" opacity=".35" style="stroke:none"') + circ(400, 300, 120, '#c9a8f0').replace('class="o"', 'class="o" opacity=".5" style="stroke:none"') + circ(400, 300, 60, '#fff6e0').replace('class="o"', 'class="o" opacity=".6" style="stroke:none"')
   + ''.join(wl(sine(560, 300 + 40 * k, 150, 10, 25), '#c9a8f0', 4) for k in (-2, 0, 2)) + WT(400, 60, 'Gas millions of degrees hot', 't') + WT(660, 270, 'X-rays', 's').replace('x="660"', 'x="680"') + WT(400, 560, 'it shines in X-rays', 's'))
# term.9 gamma burst
put(V, 'term.9', nightbg() + ''.join(thin(170 + 70 * math.cos(a), 300 + 70 * math.sin(a), 170 + 140 * math.cos(a), 300 + 140 * math.sin(a), '#f6c744', 6) for a in [k * math.pi / 8 for k in range(16)]) + star(170, 300, 55, 25, '#fff6e0', 8) + el(170, 300, 28, 12, '#c9ced8', 20)
   + aa(330, 300, 560, 300, '#f6c744', 6) + earthb(660, 300, 55) + WT(170, 130, 'a far galaxy', 's') + WT(660, 400, 'Earth', 's') + WT(450, 270, 'gamma rays', 's') + WT(400, 560, 'a flash that lasts only a short time', 's'))
# term.10 light time travel
put(V, 'term.10', nightbg() + star(130, 300, 50, 22, YEL) + earthb(670, 300, 52) + aa(200, 300, 590, 300, '#f6c744', 5) + WT(130, 380, 'star', 's') + WT(670, 380, 'Earth', 's') + WT(400, 270, '100 light-years', 't') + WT(400, 480, 'the light took 100 years to arrive', 's') + WT(400, 520, 'so we see the star as it was 100 years ago', 's'))
# term.16 pupil 3 mm
put(V, 'term.16', title('In bright light the pupil is small') + circ(400, 280, 170, '#fff') + circ(400, 280, 110, '#7a5a3a') + circ(400, 280, 62, '#1f2440') + circ(375, 255, 12, '#fff') + thin(338, 330, 462, 330, RED, 6) + thin(338, 315, 338, 345, RED, 6) + thin(462, 315, 462, 345, RED, 6) + T(400, 475, 'the pupil is about 3 millimetres wide', 's') + T(400, 520, '(the black round opening in the eye)', 's'))
# term.17 Moon half degree
put(V, 'term.17', nightbg() + circ(80, 300, 14, '#fff6e0') + thin(80, 300, 640, 270, '#fff6e0', 3) + thin(80, 300, 640, 330, '#fff6e0', 3) + circ(660, 300, 55, '#fff2a8') + path('M140,300 Q165,297 140,300', 'none') + path('M120,310 A45,45 0 0 0 120,290', 'none', 3, '#f6c744') + WT(190, 250, 'half a degree', 's') + WT(80, 340, 'your eye', 's') + WT(660, 390, 'the Moon', 's') + WT(400, 520, 'the Moon looks only half a degree wide', 's'))
# term.18 arcminute
put(V, 'term.18', nightbg() + circ(90, 300, 12, '#fff6e0') + thin(90, 300, 640, 270, '#fff6e0', 3) + thin(90, 300, 640, 330, '#fff6e0', 3) + circ(660, 268, 9, YEL) + circ(660, 332, 9, YEL) + WT(90, 345, 'your eye', 's') + WT(190, 255, 'one arcminute', 's') + WT(400, 520, 'the eye can just tell two dots apart at this angle', 's') + WT(400, 560, '(one sixtieth of a degree)', 's'))
# term.21 roof aerial
put(V, 'term.21', title('A roof aerial catches radio waves') + rect(120, 340, 300, 190, '#e8c9a0', 4) + poly([(90, 340), (270, 200), (450, 340)], '#b5483a') + thin(270, 200, 270, 90, INK, 6) + ''.join(thin(270 - 50 + 0, 90 + 25 * k, 270 + 50, 90 + 25 * k, INK, 5) for k in range(3))
   + ''.join(wl(sine(520, 80 + 45 * k, 220, 8, 40), BLUE, 4) for k in range(3)) + aa(520, 130, 340, 100, INK, 3) + wl([(270, 200), (270, 400)], INK, 3) + rect(540, 380, 170, 120, '#555566', 10) + rect(555, 392, 140, 90, '#9fd3ef', 6) + wl([(270, 400), (270, 520), (540, 520), (540, 440)], INK, 4) + T(625, 540, 'TV', 's') + T(185, 115, 'aerial', 's'))
# term.24 electrons pushed to and fro
put(V, 'term.24', title('A radio wave pushes electrons to and fro') + rect(120, 270, 560, 60, STEEL, 30) + ''.join(circ(170 + 70 * i, 300, 13, YEL) + T(170 + 70 * i, 306, '-', 's') for i in range(8)) + ''.join(dbl(170 + 140 * i, 390, 235 + 140 * i, 390, RED, 4) for i in range(4))
   + wl(sine(60, 170, 680, 30, 140), BLUE, 5) + T(400, 480, 'the aerial is a metal rod: its electrons move with the wave', 's') + T(400, 530, 'a tiny to-and-fro current', 's'))
# term.25 xray wavelength vs atom
put(V, 'term.25', title('An X-ray wave is as small as an atom') + wl(sine(120, 220, 180, 28, 60), BLUE, 6) + dbl(120, 280, 180, 280) + T(150, 330, 'one wavelength', 's') + circ(560, 240, 70, '#c9a8f0') + circ(560, 240, 14, RED) + dbl(490, 340, 630, 340) + T(560, 390, 'an atom', 's') + T(400, 520, 'about the same size', 's'))
# term.26 hydrogen 21 cm
put(V, 'term.26', title('Cold hydrogen sends a 21 cm wave') + nightbg() + circ(180, 280, 110, '#8fb3e8').replace('class="o"', 'class="o" opacity=".5"') + WT(180, 290, 'cold hydrogen gas', 's') + wl(sine(320, 280, 400, 40, 100), '#f6c744', 6) + rect(340, 370, 100 * 2.1, 18, '#fff6e0', 3) + ''.join(thin(340 + 21 * k, 370, 340 + 21 * k, 380, INK, 2) for k in range(0, 22)) + WT(550, 425, '21 cm: about a ruler', 's') + WT(400, 560, 'a radio wave, not visible light', 's'))
# term.27 GMRT dishes
put(V, 'term.27', title('Many dishes work as one (thirty in all)') + ''.join(dish(x, y, .45) for x, y in ((400, 330), (330, 300), (470, 300), (250, 360), (550, 360), (180, 300), (620, 300), (400, 430), (330, 470), (470, 470), (400, 230), (260, 450), (540, 450))) + ''.join(wl(sine(60, 90 + 20 * k, 680, 5, 60), BLUE, 3) for k in range(2)) + T(400, 560, 'many dishes together: interferometry', 's'))
# term.28 black hole ring
put(V, 'term.28', nightbg() + circ(400, 300, 160, '#f28c28').replace('class="o"', 'class="o" opacity=".8" style="stroke:none"') + circ(400, 300, 105, '#f6c744').replace('class="o"', 'class="o" opacity=".7" style="stroke:none"') + circ(400, 300, 85, '#0b0f2a').replace('class="o"', 'class="o" style="stroke:none"') + WT(400, 60, 'A picture of a black hole\'s surroundings', 't') + WT(400, 300, 'dark centre', 's') + WT(400, 560, 'made from radio waves by telescopes across the Earth', 's'))
# term.30 pulsar
put(V, 'term.30', nightbg() + circ(220, 250, 55, '#c9d8f0') + ''.join(poly([(220 + 55 * math.cos(a + .2), 250 + 55 * math.sin(a + .2)), (220 + 190 * math.cos(a) + 0, 250 + 190 * math.sin(a)), (220 + 55 * math.cos(a - .2), 250 + 55 * math.sin(a - .2))], '#f6c744').replace('class="o"', 'class="o" opacity=".6" style="stroke:none"') for a in (-math.pi / 4, 3 * math.pi / 4))
   + WT(220, 350, 'pulsar: a spinning star', 's') + wl([(420, 430), (480, 430), (480, 340), (500, 340), (500, 430), (620, 430), (620, 340), (640, 340), (640, 430), (760, 430)], '#f6c744', 4) + dbl(490, 470, 630, 470, '#fff6e0', 3) + WT(560, 510, 'a pulse every 1.3 seconds', 's') + WT(400, 60, 'Jocelyn Bell noticed a steady pulse', 't'))
# term.35 cluster gas
put(V, 'term.35', nightbg() + el(400, 300, 300, 200, '#8a4fb3').replace('class="o"', 'class="o" opacity=".4" style="stroke:none"') + el(400, 300, 200, 130, '#c9a8f0').replace('class="o"', 'class="o" opacity=".4" style="stroke:none"')
   + ''.join(el(x, y, 26, 11, '#fff6e0', r).replace('class="o"', 'class="o" style="stroke-width:2"') for x, y, r in ((300, 260, 20), (400, 330, -30), (480, 250, 10), (360, 380, 40), (520, 340, 0), (250, 340, -10), (440, 190, 25))) + WT(400, 60, 'A cluster of galaxies', 't') + WT(400, 540, 'glowing gas between the galaxies shines in X-rays', 's'))
# term.38 neutrino
put(V, 'term.38', title('A neutrino is a tiny particle') + earthb(400, 300, 130) + ''.join(wl([(40, 220 + 55 * k), (760, 220 + 55 * k)], 'none', 1) for k in ()) + ''.join(thin(60, 210 + 50 * k, 740, 210 + 50 * k + 0, '#f6c744', 3) for k in range(3)) + ''.join(circ(100 + 40 * k, 210 + 50 * k, 7, ORG) for k in range(3)) + T(400, 520, 'it passes through the whole Earth almost untouched', 's'))
# term.39 underground detector
put(V, 'term.39', title('A detector deep underground') + rect(-10, 90, 820, 520, '#8f6a45', 0) + path('M-10,90 Q200,60 400,90 Q600,120 810,90 L810,100 L-10,100Z', GREEN) + rect(300, 430, 200, 110, '#9fd3ef', 14) + T(400, 490, 'detector', 's') + ''.join(thin(130 + 80 * k, 120, 130 + 80 * k + 60, 600, '#f6c744', 3) for k in range(3)) + thin(450, 120, 400, 430, '#f6c744', 3) + ''.join(circ(130 + 80 * k, 120, 7, ORG) for k in range(3)) + circ(450, 120, 7, ORG) + T(400, 580, 'most neutrinos pass; the detector catches only a few', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#5b4228"'))
# term.40 two black holes merging
put(V, 'term.40', nightbg() + ''.join(circ(400, 300, r, 'none').replace('fill="none"', f'fill="none" stroke="#9fd3ef" opacity="{.9 - r / 400:.2f}"').replace('class="o"', 'class="o" style="stroke-width:3;stroke:#9fd3ef"') for r in (110, 160, 210, 260, 310)) + circ(365, 300, 28, '#0b0f2a').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + circ(440, 300, 22, '#0b0f2a').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + path('M365,272 Q400,230 440,278', 'none', 3, '#fff6e0') + WT(400, 60, 'Two black holes merge', 't') + WT(400, 560, 'the ripples in space reached LIGO long after', 's'))
# term.41 energy gamma vs radio
put(V, 'term.41', title('Gamma ray: much more energy') + wl(sine(60, 190, 300, 20, 30, 0, 3), PURPLE, 4) + T(210, 260, 'gamma ray', 's') + wl(sine(430, 190, 300, 20, 150), BLUE, 5) + T(580, 260, 'radio wave', 's') + rect(100, 350, 110, 190, PURPLE, 4).replace('y="350"', 'y="350"') + rect(520, 510, 110, 30, BLUE, 4) + T(155, 340, 'energy', 's') + T(575, 500, 'energy', 's') + T(400, 580, 'one gamma ray carries far more energy than one radio wave', 's'))
# term.42 galaxies moving apart
def spiral(x, y, s=1): return g(el(0, 0, 60, 26, '#f6c744', 20) + el(0, 0, 32, 14, '#fff6e0', 20) + el(0, 0, 70, 12, '#c9a8f0', -35).replace('class="o"', 'class="o" opacity=".6"'), x, y, s)
put(V, 'term.42', nightbg() + spiral(270, 300) + spiral(530, 300) + aa(190, 300, 110, 300, '#f6c744', 5) + dbl(270, 400, 530, 400, '#fff6e0', 4) + WT(400, 440, '33 lakh light-years apart', 's')+ aa(610, 300, 690, 300, '#f6c744', 5) + WT(400, 200, 'moving apart at about 70 km every second', 's') + WT(400, 60, 'Galaxies moving apart', 't'))
# term.43 two numbers
put(V, 'term.43', title('Two good measurements disagree a little') + thin(100, 400, 700, 400, INK, 5) + ''.join(thin(100 + 40 * k, 392, 100 + 40 * k, 408, INK, 3) for k in range(16)) + circ(260, 400, 22, BLUE) + circ(540, 400, 22, ORG) + T(260, 330, '67', 't') + T(540, 330, '73', 't') + dbl(260, 450, 540, 450, RED, 4) + T(400, 500, 'a small gap: nobody knows why yet', 's') + T(260, 360, 'one way', 's') + T(540, 360, 'another way', 's'))
# term.44 Hanle dark sky
put(V, 'term.44', nightbg() + ''.join(f'<circle cx="{(k*131)%800}" cy="{(k*71)%330}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(70)) + path('M-10,600 L-10,420 L150,330 L300,400 L450,300 L600,380 L810,320 L810,600Z', '#3a4a6a') + g(path('M-40,0 A40,40 0 0 1 40,0Z', '#dfe3ea') + rect(-40, 0, 80, 40, '#c9ced8', 2), 450, 295, 1) + WT(400, 60, 'Hanle, Ladakh: a dark sky reserve', 't') + WT(400, 560, 'few lights nearby, so the stars show', 's'))
# term.45 dish vs mirror
put(V, 'term.45', title('Dish and mirror: both reflect') + dish(200, 330, 1.2).replace('rotate(0)', 'rotate(0)') + ''.join(aa(120 + 40 * k, 120, 150 + 40 * k, 270, BLUE, 3) for k in range(0, 2)) + T(200, 480, 'dish: radio waves to one spot', 's')
   + path('M520,200 Q640,330 520,460', 'none', 12, STEEL) + ''.join(wl([(740, y), (580 + 14 * abs(y - 330) / 20, y)], '#f6c744', 4) for y in (260, 300, 360, 400)) + circ(450, 330, 11, ORG) + ''.join(wl([(580 + 14, y), (450, 330)], '#f6c744', 2) for y in (260, 400)) + T(600, 520, 'mirror: light to one spot', 's'))

# ---- misc ----
def lamb(x, y, s=1):
    b = ''.join(thin(dx, 40, dx, 95, '#3a3340', 9) for dx in (-45, -20, 25, 50))
    b += ''.join(circ(cx, cy, r, '#fffdf5') for cx, cy, r in ((-40, 0, 38), (-5, -12, 42), (35, 0, 38), (0, 18, 38), (-30, 25, 30), (30, 25, 30)))
    b += el(78, -5, 22, 28, '#3a3340', -20) + el(62, -28, 9, 14, '#3a3340', 30) + el(95, -28, 9, 14, '#3a3340', -30) + dot(86, -10, 3, '#fff6e0')
    return g(b, x, y, s)
put('sci.how-we-know.science-and-right-wrong.L5', 'term.14', title('Two identical lambs') + rect(-10, 400, 820, 220, '#9ccc6a', 0) + lamb(220, 330, 1.3) + lamb(560, 330, 1.3) + T(400, 560, 'same in every way: clones', 's'))
def trout(x, y, s=1, rot=0):
    return g(poly([(-120, 0), (-170, -35), (-170, 35)], '#7a8a5a') + el(0, 0, 130, 42, '#8fa070') + ''.join(circ(-60 + 28 * k, -8 + 14 * (k % 2), 4, '#5b3c2a') for k in range(6)) + el(105, 10, 28, 10, '#8fa070') + circ(100, -8, 8, '#fff6e0') + dot(102, -8, 4) + el(35, 38, 30, 12, '#e8a060', 20), x, y, s, rot)
put('sci.how-we-know.science-and-right-wrong.L5', 'term.32', title('A trout rubs its lip on gravel') + rect(-10, 330, 820, 290, '#3f7fae', 0) + ''.join(thin(0, 340 + k * 40, 800, 340 + k * 40, '#6fb8e8', 3) for k in range(0)) + ''.join(el(40 + 55 * k + 20 * (j % 2), 520 + 28 * j, 24, 16, ['#a9a39a', '#8f8a82', '#c9c2b4'][(k + j) % 3]) for j in range(3) for k in range(14)) + trout(400, 455, 1.1, 10) + T(400, 585, 'gravel on the river bed', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#3f7fae"'))
# collagen rope, glycoprotein, rolling ball, sugarcane
put(U, 'term.34', title('Three strands twisted into one rope') + ''.join(wl([(90, 200 + 32 * k), (710, 200 + 32 * k)], c, 12) for k, c in enumerate((RED, BLUE, GREEN)))
   + rect(90, 360, 620, 70, '#e9b98a', 30) + ''.join(wl(sine(100, 395, 600, 14, 100, k * 2.1), c, 9) for k, c in enumerate((RED, BLUE, GREEN))) + T(400, 490, 'three strands twisted together: strong, like a rope', 's') + T(400, 150, 'three separate strands', 's'))
put(U, 'term.44', title('A protein with sugar branches') + circ(300, 400, 130, '#4aa3df') + path('M240,400 Q300,320 360,400 Q300,470 240,400', 'none', 6, '#fff') + wl([(300, 270), (300, 200), (260, 150)], INK, 4) + wl([(300, 200), (350, 150)], INK, 4) + hexring(300, 270, 0, '#fff')
   + ''.join(hexring(x, y, 24, c) for x, y, c in ((300, 235, '#f6c744'), (300, 190, '#f4a6b8'), (255, 145, '#7ab648'), (350, 145, '#f28c28'))) + T(470, 200, 'sugar chain with branches', 's', 'start') + T(300, 580, 'protein', 's') + aa(465, 195, 380, 195, INK, 3))
put(U, 'term.9', title('A rolling ball pushes another') + path('M0,430 L800,430 L800,600 L0,600Z', '#d9a666') + circ(200, 380, 50, RED) + aa(110, 300, 180, 300, INK, 5) + circ(420, 395, 35, BLUE) + aa(470, 340, 560, 340, INK, 3) + T(200, 480, 'moving ball', 's') + T(420, 480, 'ball at rest', 's') + T(400, 560, 'moving things carry energy they can pass on', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
