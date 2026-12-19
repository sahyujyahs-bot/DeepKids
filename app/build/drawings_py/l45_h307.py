"""Code-drawn diagrams for Science L5: forces (direction and size, flight, four forces, normal force, simple machines,
stretching springs), frontiers (human enhancement, synthetic life) and DNA and RNA.
python3 app/build/drawings_py/l45_h307.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURP, DK = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b6fc9', '#2a2f45'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def arr(x1, y1, x2, y2, col=INK, w=7, hs=20):
    a = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1); bx, by = x2 - math.cos(a) * hs * .8, y2 - math.sin(a) * hs * .8
    p = [(x2, y2), (bx - math.sin(a) * hs * .6, by + math.cos(a) * hs * .6), (bx + math.sin(a) * hs * .6, by - math.cos(a) * hs * .6)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def grid(x, y, w, h, st=30, col='#bcd3e6'):
    return ''.join(thin(x + i, y, x + i, y + h, col, 1.5) for i in range(0, w + 1, st)) + ''.join(thin(x, y + j, x + w, y + j, col, 1.5) for j in range(0, h + 1, st))
def paper(): return rect(40, 40, 720, 520, '#fdfdf5', 6) + grid(40, 40, 720, 520)
def sineh(x0, y0, L, amp, wlen, ph=0, step=5): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def foil(x=100, y=300, s=1, f='#c9ced8'):
    return g(path('M0,0 C0,-35 120,-60 300,-55 C460,-50 550,-15 600,0 C500,8 300,25 150,25 C50,22 0,15 0,0Z', f), x, y, s)
def plane_top(cx, cy, s=1, body='#e8593b', wing='#c9ced8', span=1.0):
    w = 150 * span
    b = path(f'M-10,-6 L-70,{-w} L-40,{-w} L30,-10Z', wing) + path(f'M-10,6 L-70,{w} L-40,{w} L30,10Z', wing)
    b += path('M-110,-6 L-130,-45 L-110,-45 L-80,-8Z', wing) + path('M-110,6 L-130,45 L-110,45 L-80,8Z', wing)
    b += el(0, 0, 130, 17, body)
    return g(b, cx, cy, s)
def BIG(x, y, s): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 64px sans-serif;fill:#1f2440">{s}</text>'
def sq(cx, cy, w, f, **k): return rect(cx - w / 2, cy - w / 2, w, w, f, 3)

# ---------- forces: direction and size ----------
U = 'sci.forces.direction-and-size.L5'
put(U, 'term.19', sq(400, 280, 260, '#ffe9a8') + T(400, 290, '130 × 130', 't') + T(400, 330, '= 16 900', 't') + T(400, 120, 'side 130', 's')
    + thin(270, 135, 530, 135, INK, 3) + thin(270, 125, 270, 145) + thin(530, 125, 530, 145) + T(400, 580, 'area of the square: 16 900', 's'))
put(U, 'term.26', thin(80, 200, 380, 300, INK, 9) + thin(80, 400, 380, 300, INK, 9) + thin(380, 300, 700, 300, INK, 9) + circ(380, 300, 20, YEL)
    + arr(160, 230, 250, 262, RED, 6, 18) + arr(160, 370, 250, 338, RED, 6, 18) + arr(500, 300, 600, 300, RED, 6, 18) + T(380, 360, 'junction', 's') + T(400, 100, 'two wires join into one', 't'))
put(U, 'term.27', thin(60, 300, 740, 300, INK, 9) + rect(280, 270, 240, 60, '#f4b942', 6) + T(400, 312, '3 A', 't') + arr(130, 250, 230, 250, RED, 6, 18) + arr(570, 250, 670, 250, RED, 6, 18) + T(400, 440, 'current in the wire: 3 amperes', 's'))
put(U, 'term.29', el(400, 300, 55, 170, '#c9ced8') + el(400, 300, 20, 150, '#8f8f98') + thin(150, 300, 650, 300, DK, 8) + arr(560, 300, 700, 300, RED, 8, 24)
    + '<path class="o n" d="M355,100 A60,28 0 0 1 445,100" marker-end="url(#a)"/>' + T(400, 76, 'spin', 's') + T(400, 560, 'the arrow runs along the axle', 's') + T(400, 40, 'spinning wheel', 't'))
# a dark ball with curved arrows pulled in
bl = circ(400, 300, 70, '#14162a') + ''.join(
    f'<path class="o n" d="M{400 + 250 * math.cos(math.radians(a)):.0f},{300 + 250 * math.sin(math.radians(a)):.0f} Q{400 + 200 * math.cos(math.radians(a + 40)):.0f},{300 + 200 * math.sin(math.radians(a + 40)):.0f} {400 + 95 * math.cos(math.radians(a + 70)):.0f},{300 + 95 * math.sin(math.radians(a + 70)):.0f}" marker-end="url(#a)" style="stroke:{RED}"/>' for a in range(0, 360, 60))
put(U, 'term.30', bl + T(400, 590, 'arrows bend inward', 's'), '#fff6e0')
river = lambda: path('M-10,150 C150,110 250,200 400,160 C550,120 650,180 810,140 L810,470 C650,510 550,430 400,470 C250,510 150,430 -10,470Z', '#b98a5a')
put(U, 'term.32', river() + arr(110, 310, 690, 310, BLUE, 12, 38) + T(400, 250, 'river flows east', 't') + T(400, 560, 'a long arrow shows the flow', 's'), '#a8c97a')
put(U, 'term.33', river() + arr(690, 310, 110, 310, RED, 12, 38) + arr(120, 220, 300, 220, BLUE, 5, 16) + T(210, 200, 'flow', 's') + T(400, 400, 'arrow against the flow', 't') + T(400, 560, 'pointing the other way: minus', 's'), '#a8c97a')
# summary: cart from above
put(U, 'summary', paper() + rect(330, 250, 120, 80, '#e8a73b', 8) + circ(345, 245, 12, DK) + circ(435, 245, 12, DK) + circ(345, 335, 12, DK) + circ(435, 335, 12, DK)
    + arr(450, 290, 640, 290, RED, 7) + arr(390, 250, 390, 100, BLUE, 7) + arr(390, 290, 640, 100, GREEN, 9, 26)
    + dashed([(640, 290), (640, 100)], GREY, 3) + dashed([(390, 100), (640, 100)], GREY, 3) + T(560, 330, 'east pull', 's') + T(300, 150, 'north pull', 's') + T(655, 215, 'goes', 't', 'start')
    + thin(110, 480, 410, 480, INK, 4) + ''.join(thin(110 + i * 30, 470, 110 + i * 30, 490, INK, 3) for i in range(11)) + T(260, 530, 'ruler on squared paper', 's'))
put(U, 'story.3', rect(110, 70, 580, 460, '#6b4a2a', 20) + rect(135, 95, 530, 410, '#2a3a30', 12)
    + arr(190, 200, 500, 200, '#f2f2f2', 8) + T(560, 210, 'river', 's', 'start') + arr(190, 320, 190, 220, '#f2f2f2', 8).replace('190,320', '190,320') + T(240, 330, 'paddling', 's', 'start')
    + arr(190, 460, 560, 330, '#ffd84a', 9) + T(560, 460, 'the sum', 's', 'start'))

# ---------- flight ----------
F = 'sci.forces.flight.L5'
put(F, 'term.9', paper() + foil(100, 310, 1) + T(400, 520, 'a wing outlined on squared paper', 's'))
put(F, 'term.14', foil(110, 320, 1, '#c9ced8') + arr(400, 290, 400, 120, GREEN, 9, 28) + arr(400, 330, 400, 500, RED, 9, 28) + T(470, 150, 'lift', 't', 'start') + T(470, 500, 'weight', 't', 'start') + T(400, 575, 'a wing held up against weight', 's'))
rw = path('M60,300 L740,300 L740,360 L60,360Z', '#6e6e78') + ''.join(rect(80 + i * 62, 326, 36, 8, '#f2f2f2', 2) for i in range(11))
put(F, 'term.15', rw + plane_top(180, 330, .5, span=.9).replace('<g', '<g', 1) + ''.join(thin(60 + i * 68, 372, 60 + i * 68, 392, INK, 3) for i in range(11)) + thin(60, 382, 736, 382, INK, 3) + T(400, 440, 'marks along the runway', 's') + T(400, 120, 'a plane on a long strip', 't'))
tun = rect(60, 220, 680, 160, '#bfe3f5', 20) + ''.join(arr(90, 250 + i * 50, 200, 250 + i * 50, BLUE, 5, 16) for i in range(3)) + foil(320, 305, .32, '#c9ced8') + ''.join(wl(sineh(500, 255 + i * 50, 200, 6, 80), BLUE, 3) for i in range(3))
put(F, 'term.21', tun + T(400, 440, 'air blows past a model wing', 's') + T(400, 100, 'a wind tunnel', 't'))
put(F, 'term.24', poly([(80, 460), (720, 460), (80, 150)], '#cfe8a8') + thin(80, 150, 720, 460, INK, 6) + arr(80, 500, 720, 500, BLUE, 5, 16) + arr(50, 150, 50, 460, RED, 5, 16) + T(400, 548, 'forward', 's') + T(30, 320, 'down', 's', 'middle').replace('<text', '<text transform="rotate(-90 30 320)"', 1)
    + T(480, 270, 'a glide', 't') + el(300, 285, 40, 10, '#e8593b', -25))
eng = path('M140,230 L600,200 L600,400 L140,370Z', '#c9ced8') + el(140, 300, 40, 70, '#8f8f98') + ''.join(thin(220 + i * 50, 230 + i * 2, 220 + i * 50, 370 - i * 2, STEEL, 12) for i in range(5)) + el(460, 300, 60, 60, '#f28c28') + path('M600,200 L720,250 L720,350 L600,400Z', '#8f8f98')
put(F, 'term.26', eng + arr(30, 275, 100, 275, BLUE, 6, 18) + arr(30, 325, 100, 325, BLUE, 6, 18) + arr(730, 270, 790, 270, RED, 6, 16) + arr(730, 330, 790, 330, RED, 6, 16) + T(400, 460, 'air in, fast air out', 's') + T(400, 120, 'a jet engine', 't'))
put(F, 'term.30', plane_top(330, 310, .8, '#fff6e0', '#bfe3f5', 1.7) + T(400, 560, 'sailplane: long wings', 's') + T(400, 70, 'a sailplane', 't'), '#bfe3f5')
put(F, 'term.35', plane_top(480, 300, .9, span=.8) + ''.join(f'<path d="M{690 + i * 30},{300 - 60 - i * 20} A{70 + i * 40},{70 + i * 40} 0 0 1 {690 + i * 30},{300 + 60 + i * 20}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round" transform="translate({-40 + i * 0},0)"/>' for i in range(3)).replace('', '') + T(400, 560, 'sound waves spread out ahead of the nose', 's'))
put(F, 'term.39', foil(130, 300, .95, '#c9ced8') + ''.join(f'<ellipse cx="400" cy="300" rx="{200 + i * 70}" ry="{80 + i * 50}" fill="none" stroke="{BLUE}" stroke-width="4" stroke-dasharray="14 9" opacity="{1 - i * .3}"/>' for i in range(2))
    + arr(560, 200, 640, 285, BLUE, 6, 18) + arr(240, 425, 160, 340, BLUE, 6, 18) + T(400, 110, 'air circling round the wing', 't') + T(400, 570, 'a ring of arrows around the wing', 's'))

# ---------- four forces ----------
Q = 'sci.forces.four-forces.L5'
def nuc(cx, cy, r, col): return circ(cx, cy, r, col)
put(Q, 'term.3', circ(400, 300, 130, '#ffd9c8') + circ(360, 270, 42, RED) + circ(440, 270, 42, BLUE) + circ(360, 335, 42, BLUE) + circ(440, 335, 42, RED)
    + f'<circle cx="400" cy="302" r="165" fill="none" stroke="{GREEN}" stroke-width="22"/><circle cx="400" cy="302" r="165" fill="none" stroke="{INK}" stroke-width="3" transform="scale(1)"/>'
    + T(400, 530, 'four particles held tight by the strong force', 's') + T(400, 70, 'a tiny nucleus', 't') + T(720, 300, 'red: proton', 's', 'end').replace('720', '740') + T(740, 330, 'blue: neutron', 's', 'end'))
put(Q, 'term.4', circ(190, 300, 80, BLUE) + T(190, 310, 'n', 't') + T(190, 430, 'neutron', 's') + arr(300, 300, 400, 300, INK, 6, 18) + circ(560, 300, 80, RED) + T(560, 310, 'p', 't') + T(560, 430, 'proton', 's')
    + circ(680, 180, 18, YEL) + T(680, 135, 'electron', 's') + arr(620, 235, 665, 195, INK, 3, 12) + T(400, 100, 'a neutron turns into a proton', 't') + T(400, 540, 'the weak force', 's'))
put(Q, 'term.5', ''.join(f'<circle cx="400" cy="300" r="{r}" fill="#9ccbee" opacity=".28"/>' for r in (200, 160, 120, 80, 45)) + circ(400, 300, 12, DK) + T(400, 80, 'an atom', 't') + T(400, 560, 'tiny nucleus in the middle of the fuzzy cloud', 's') + T(400, 195, 'cloud of electrons', 's') + thin(400, 288, 520, 380, INK, 3) + T(560, 400, 'nucleus', 's'))
put(Q, 'term.6', circ(400, 300, 26, '#f4a6b8') + circ(385, 295, 11, RED) + circ(415, 305, 11, BLUE) + f'<ellipse cx="400" cy="300" rx="170" ry="80" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 6" transform="rotate(-20 400 300)"/><ellipse cx="400" cy="300" rx="170" ry="80" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 6" transform="rotate(50 400 300)"/>'
    + circ(310, 365, 14, YEL) + circ(500, 220, 14, YEL) + T(400, 80, 'a small atom', 't') + T(400, 560, 'a nucleus with two electrons circling it', 's'))
put(Q, 'term.11', circ(400, 300, 190, '#ffe0c8') + ''.join(thin(*a, *b, INK, 5) for a, b in (((400, 180), (310, 390)), ((310, 390), (490, 390)), ((490, 390), (400, 180)))) + circ(400, 180, 34, RED) + circ(310, 390, 34, GREEN) + circ(490, 390, 34, BLUE)
    + T(400, 70, 'a proton', 't') + T(400, 570, 'three quarks joined by the strong force', 's'))
put(Q, 'term.13', circ(200, 300, 34, RED) + circ(600, 300, 34, BLUE) + thin(220, 380, 580, 380, INK, 5) + ''.join(thin(220 + i * 36, 366, 220 + i * 36, 394, INK, 4) for i in range(11)) + T(400, 430, 'ruler: how far apart', 's') + arr(240, 300, 330, 300, RED, 6, 16) + arr(560, 300, 470, 300, RED, 6, 16) + T(400, 90, 'two particles, a ruler between', 't'))
put(Q, 'term.14', circ(100, 270, 30, RED) + arr(140, 270, 480, 270, RED, 8, 26) + thin(100, 340, 700, 340, INK, 5) + ''.join(thin(100 + i * 50, 326, 100 + i * 50, 354, INK, 4) for i in range(13)) + thin(480, 295, 480, 400, GREY, 3) + T(480, 440, 'the force ends here', 's') + T(400, 90, 'how far a force reaches', 't'))
put(Q, 'term.15', circ(90, 300, 26, YEL) + ''.join(thin(90 + 34 * math.cos(a), 300 + 34 * math.sin(a), 90 + 56 * math.cos(a), 300 + 56 * math.sin(a), '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)])
    + ''.join(rect(cx - w / 2, 300 - w / 2, w, w, '#fff1a8' if i == 0 else '#fffbe0', 2) + (T(cx, 305 + 5, lbl, 's')) for i, (cx, w, lbl) in enumerate(((240, 70, '1'), (420, 140, '4'), (630, 210, '9'))))
    + T(240, 400, '1 step', 's') + T(420, 400, '2 steps', 's') + T(630, 400, '3 steps', 's') + T(400, 520, 'the same light covers 1, then 4, then 9 squares', 's') + T(400, 70, 'light thins out as it spreads', 't'))
def wavy(x1, y1, x2, y2, col=YEL, n=6, amp=14):
    L = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1)
    pts = [(x1 + i * math.cos(a) - amp * math.sin(2 * math.pi * n * i / L) * math.sin(a), y1 + i * math.sin(a) + amp * math.sin(2 * math.pi * n * i / L) * math.cos(a)) for i in range(0, int(L), 4)]
    return wl(pts, col, 6)
put(Q, 'term.18', circ(160, 330, 50, RED) + circ(640, 330, 50, BLUE) + circ(400, 280, 22, YEL) + arr(250, 280, 340, 280, INK, 4, 14) + arr(550, 330, 460, 305, INK, 4, 14) + T(400, 225, 'ball passed between', 's') + T(400, 100, 'a force carried across', 't') + T(160, 420, 'one', 's') + T(640, 420, 'the other', 's'))
put(Q, 'term.19', wavy(120, 300, 680, 300, YEL, 7, 30) + f'<polygon points="700,300 660,275 660,325" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + T(400, 110, 'a light particle: a photon', 't') + T(400, 480, 'a small wavy arrow', 's'))
put(Q, 'term.20', circ(230, 300, 100, STEEL) + T(230, 322, 'W', 't').replace('26px', '60px') + circ(570, 300, 100, '#d9b3e8') + T(570, 322, 'Z', 't') + T(400, 100, 'two heavy force carriers', 't') + T(400, 520, 'the W and the Z', 's'))
put(Q, 'term.21', rect(230, 270, 170, 80, RED, 6) + rect(400, 270, 170, 80, BLUE, 6) + T(315, 322, 'N', 't') + T(485, 322, 'S', 't')
    + ''.join(f'<path d="M315,270 C315,{270 - k * 55} 485,{270 - k * 55} 485,270" fill="none" stroke="{GREEN}" stroke-width="4"/><path d="M315,350 C315,{350 + k * 55} 485,{350 + k * 55} 485,350" fill="none" stroke="{GREEN}" stroke-width="4"/>' for k in (1, 2, 3))
    + T(400, 575, 'a bar magnet and its curved field lines', 's'))
def row_mag(y, n, x0=100):
    return ''.join(rect(x0 + i * 76, y, 66, 44, RED if i % 2 == 0 else BLUE, 4) for i in range(n))
put(Q, 'term.29', row_mag(170, 6) + row_mag(330, 7) + T(400, 150, 'a line of equal magnets', 's') + T(400, 310, 'one more magnet added', 's') + T(400, 460, 'each adds a little more pull', 's'))

# ---------- normal force ----------
N = 'sci.forces.normal-force.L5'
def mango(cx, cy, s=1): return g(path('M0,-40 C45,-45 60,10 30,40 C10,55 -30,50 -45,15 C-55,-20 -30,-40 0,-40Z', '#f2b01e') + path('M-5,-40 C0,-62 20,-68 30,-60 C20,-50 8,-44 0,-40Z', GREEN), cx, cy, s)
def table(y=400, x0=150, w=500): return rect(x0, y, w, 24, BROWN, 4) + rect(x0 + 30, y + 24, 22, 150, BROWN, 3) + rect(x0 + w - 52, y + 24, 22, 150, BROWN, 3)
def book(cx, cy, w=160, h=36): return rect(cx - w / 2, cy - h, w, h, '#4a7fd4', 4) + rect(cx - w / 2 + 6, cy - h + 6, w - 12, h - 12, '#f4efe0', 3)
put(N, 'term.1', mango(400, 380, 1.4) + arr(400, 130, 400, 290, RED, 9, 28) + T(400, 100, 'giver: Earth', 't') + T(400, 540, 'receiver: mango', 't'))
put(N, 'term.5', rect(250, 60, 300, 120, GREEN, 60) + thin(390, 170, 395, 215, BROWN, 6) + mango(395, 260, .9) + arr(395, 330, 395, 480, RED, 8, 26) + ground(520, '#c9b17a') + T(400, 580, 'pulled towards the ground', 's').replace('580', '575'))
put(N, 'term.6', table(380) + book(400, 380) + arr(400, 344, 400, 200, GREEN, 9, 28) + T(480, 250, 'push of the table', 's', 'start') + T(400, 580, 'one arrow, straight up', 's'))
put(N, 'term.10', rect(290, 250, 220, 120, '#e8a73b', 8) + arr(400, 380, 400, 520, RED, 9, 26) + arr(400, 250, 400, 110, GREEN, 9, 26) + T(430, 150, 'up: push of the floor', 's', 'start') + T(430, 500, 'down: pull of Earth', 's', 'start') + T(400, 580, 'the box drawn alone', 's'))
put(N, 'term.13', arr(400, 110, 400, 420, RED, 12, 34) + T(440, 220, 'pull of the Earth', 't', 'start') + T(440, 270, '5 newtons', 't', 'start'))
put(N, 'term.16', book(400, 340, 240, 60) + arr(400, 340, 400, 150, GREEN, 8, 24) + arr(400, 345, 400, 535, RED, 8, 24) + T(450, 190, 'push up', 's', 'start') + T(450, 500, 'pull down', 's', 'start') + T(400, 575, 'equal and opposite: the book stays still', 's').replace('575', '580'))
put(N, 'term.3', table(330, 40, 300).replace('150', '110') + rect(100, 270, 80, 60, '#f4efe0', 4) + T(140, 307, '1 kg', 's') + path('M420,520 L750,520 L750,300Z', '#cfe8a8') + g(rect(-40, -60, 80, 60, '#f4efe0', 4) + T(0, -22, '1 kg', 's'), 590, 420, 1, -32) + T(180, 130, 'on a table', 't') + T(580, 130, 'on a hill', 't') + T(400, 580, 'the same packet, the same pull of the Earth', 's'))
put(N, 'term.18', path('M200,450 L740,450 L740,138Z', '#c9b17a') + path('M40,450 A160,160 0 0 1 360,450Z', '#bfe3f5', extra='opacity=".7"') + thin(40, 450, 740, 450, INK, 5) + ''.join(thin(*pol(200, 450, 160, d), *pol(200, 450, 160 - (22 if d % 30 == 0 else 12), d), INK, 3) for d in range(-90, 91, 10))
    + f'<path d="M{pol(200, 450, 100, 90)[0]:.0f},450 A100,100 0 0 0 {pol(200, 450, 100, 60)[0]:.0f},{pol(200, 450, 100, 60)[1]:.0f}" fill="none" stroke="{RED}" stroke-width="6"/>' + T(330, 430, '30°', 't') + T(400, 540, 'a protractor reads 30 degrees', 's'))
put(N, 'term.7', ''.join(rect(160 + i * 160, 160 + j * 160, 160, 160, '#e9e1cc' if (i + j) % 2 else '#f4efe0', 0) for i in range(3) for j in range(2)) + rect(320, 320, 40, 40, 'none', 0, f'stroke="{RED}" stroke-width="6"') + T(400, 110, 'the corner of a floor tile', 't') + T(400, 520, 'a small square marks the right angle', 's'))
put(N, 'term.8', rect(80, 300, 300, 26, '#e8c98a', 3) + rect(110, 326, 22, 170, BROWN, 3) + rect(328, 326, 22, 170, BROWN, 3) + T(230, 270, 'table top', 's') + rect(500, 120, 40, 376, '#c98c6b', 2) + rect(540, 120, 190, 376, '#e8b89e', 2) + T(640, 310, 'wall', 's') + T(230, 560, 'surface: the flat top', 's') + T(640, 560, 'surface: the face', 's') + ground(496, '#c9b17a').replace('y="496"', 'y="496"'))
put(N, 'term.19', rect(560, 220, 220, 300, '#c9c9c0', 4) + path('M80,520 L560,520 L560,220Z', '#c9b17a') + g(rect(-60, -50, 120, 50, '#4aa3df', 6) + circ(-35, 8, 14, DK) + circ(35, 8, 14, DK), 318, 345, 1, -32) + T(670, 190, 'stage', 's') + T(400, 580, 'a cart pushed up the ramp to the stage', 's'))
put(N, 'term.21', paper() + rect(120, 120, 300, 390, '#ffffff', 3) + T(270, 330, 'page', 't') + rect(520, 240, 90, 90, '#e8593b', 3) + T(565, 375, 'stamp', 's') + T(400, 92, 'the same weight, a big area or a small one', 's'))
put(N, 'term.22', paper() + ''.join(rect(310 + 30 * 0, 0, 0, 0, 'none') for _ in range(0)) + rect(220, 240, 120, 120, '#ffd84a', 0) + thin(220, 390, 340, 390, INK, 4) + thin(220, 380, 220, 400) + thin(340, 380, 340, 400) + T(280, 425, '1 cm', 't') + T(560, 300, 'one square', 's') + T(560, 330, 'is 1 cm by 1 cm', 's'))
put(N, 'term.23', rect(340, 150, 120, 340, '#4a7fd4', 4) + rect(352, 162, 96, 316, '#f4efe0', 3) + circ(400, 320, 11, RED) + dashed([(400, 330), (400, 560)], RED, 4) + ground(490, '#c9b17a') + T(400, 100, 'a standing book', 't') + T(520, 320, 'middle of its weight', 's', 'start') + T(430, 540, 'straight down', 's', 'start'))
put(N, 'term.24', ''.join(rect(cx - 18, cy - 18, 36, 36, BROWN, 3) for cx, cy in ((220, 200), (580, 200), (220, 400), (580, 400))) + f'<rect x="220" y="200" width="360" height="200" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="12 9"/>' + rect(190, 170, 420, 260, 'none', 8, 'stroke-dasharray="3 0" opacity=".5"') + T(400, 520, 'dotted rectangle: the floor under the feet', 's') + T(400, 100, 'the table seen from above', 't'))
cb = rect(-60, -240, 120, 240, '#c98c6b', 4) + rect(-45, -225, 90, 100, '#e8b89e', 3) + circ(0, -120, 11, RED)
put(N, 'term.25', ground(500, '#c9b17a') + g(rect(-120, -240, 120, 240, '#c98c6b', 4) + rect(-105, -225, 90, 100, '#e8b89e', 3) + circ(-60, -120, 11, RED), 460, 500, 1, 40) + dashed([(491, 357), (491, 500)], RED, 4) + T(540, 440, 'weight falls', 's', 'start') + T(540, 470, 'past the edge', 's', 'start') + T(400, 100, 'the cupboard tips over', 't') + circ(460, 500, 8, INK))
put(N, 'term.28', rect(150, 110, 500, 380, GREEN, 60) + rect(180, 140, 440, 320, '#e8f4d8', 40) + circ(400, 300, 70, PURP) + circ(420, 290, 20, '#d9b3e8') + T(400, 570, 'cell wall outside, nucleus inside', 's') + T(170, 90, 'cell wall', 's', 'start') + T(400, 400, 'nucleus', 's').replace('400, 400', '400, 405'))
def atom(n_out, labels=True):
    b = ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 6"/>' for r in (80, 140, 200)) + circ(400, 300, 28, RED) + circ(390, 295, 9, BLUE)
    for r, n in ((80, 2), (140, 4), (200, n_out)):
        for k in range(n): x, y = pol(400, 300, r, k * 360 / n + 20 * r / 50); b += circ(x, y, 12, YEL)
    return b
put(N, 'term.30', atom(6) + T(400, 40, 'an atom: a core and dots around it', 't') + T(400, 585, 'core in the middle, electrons round it', 's'))
put(N, 'term.31', atom(8) + T(400, 40, 'electrons on the outside of an atom', 't') + T(400, 585, 'the outside layer meets other atoms', 's'))
put(N, 'term.32', circ(250, 300, 60, YEL) + BIG(250, 322, '−') + circ(550, 300, 60, YEL) + BIG(550, 322, '−') + arr(180, 300, 70, 300, RED, 9, 28) + arr(620, 300, 730, 300, RED, 9, 28) + T(400, 110, 'two electrons push each other apart', 't') + T(400, 500, 'like charges push apart', 's'))
put(N, 'term.33', circ(260, 300, 70, '#d9e8f7') + circ(540, 300, 70, '#d9e8f7') + circ(325, 300, 14, YEL) + circ(475, 300, 14, YEL) + arr(330, 380, 270, 380, RED, 7, 22) + arr(470, 380, 530, 380, RED, 7, 22) + T(400, 110, 'two atoms push apart', 't') + T(400, 480, 'the outer electrons repel each other', 's'))
put(N, 'term.36', path('M40,240 C200,240 280,400 400,400 C520,400 600,240 760,240', 'none', 8, '#4aa3df') + circ(400, 340, 50, '#555a70') + thin(40, 240, 20, 240, INK, 3) + thin(760, 240, 780, 240, INK, 3) + T(400, 150, 'a stretched sheet bent by a heavy ball', 's') + T(400, 520, 'the heavy ball makes a dip', 's'))
put(N, 'term.37', circ(110, 300, 80, BLUE) + path('M60,260 C100,240 130,280 110,320 C90,350 60,330 60,260Z', GREEN) + circ(690, 300, 36, '#d9d9d9') + circ(400, 300, 50, '#fff6e0') + BIG(400, 322, '?') + T(110, 420, 'Earth', 's') + T(690, 380, 'Moon', 's') + T(400, 130, 'what is between them?', 't'))
put(N, 'term.39', rect(0, 400, 800, 200, '#8b6b4a', 0) + rect(240, 400, 320, 40, '#b8b8b0', 3) + rect(340, 160, 120, 240, '#c98c6b', 3) + ''.join(arr(260 + k * 70, 445, 260 + k * 70, 520, RED, 5, 16) for k in range(5)) + T(400, 110, 'a narrow wall on a wide strip of concrete', 's') + T(620, 425, 'concrete', 's', 'start') + T(400, 570, 'the strip spreads the weight over more soil', 's'))
put(N, 'term.41', ground(380, '#c9b17a') + circ(320, 340, 40, RED) + arr(150, 340, 270, 340, INK, 7, 20) + circ(400, 340, 40, BLUE) + arr(460, 340, 600, 340, GREEN, 7, 20) + T(300, 440, 'rolling ball', 's') + T(520, 440, 'starts to roll', 's') + T(400, 100, 'a ball hits a second ball', 't'))

# ---------- DNA and RNA ----------
D = 'sci.genetics.dna-and-rna.L5'
def strand(pts, col, w=10): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def rungs(x0, x1, y, gap=44, step=26): return ''.join(thin(x, y - gap / 2, x, y + gap / 2, GREY, 5) for x in range(x0, x1 + 1, step))
def closed(x0, x1, y, gap=44, ca=BLUE, cb=ORG): return rungs(x0 + 10, x1 - 10, y, gap) + strand([(x0, y - gap / 2), (x1, y - gap / 2)], ca) + strand([(x0, y + gap / 2), (x1, y + gap / 2)], cb)
def fork(xj, y, xe, sp, gap=44): return closed(50, xj, y, gap) + strand([(xj, y - gap / 2), (xe, y - sp)], BLUE) + strand([(xj, y + gap / 2), (xe, y + sp)], ORG)
def blob(cx, cy, rx, ry, col, lab=None, c='s'): return el(cx, cy, rx, ry, col) + (T(cx, cy + 7, lab, c) if lab else '')
def helix(x0, y0, L, amp=60, wlen=200):
    a = sineh(x0, y0, L, amp, wlen); b = sineh(x0, y0, L, amp, wlen, math.pi)
    r = ''.join(thin(x, y0 + amp * math.sin(2 * math.pi * (x - x0) / wlen), x, y0 - amp * math.sin(2 * math.pi * (x - x0) / wlen), GREY, 5) for x in range(x0 + 20, x0 + L, 25))
    return r + strand(a, BLUE) + strand(b, ORG)
def sineh(x0, y0, L, amp, wlen, ph=0, step=5): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
put(D, 'term.4', helix(40, 300, 720, 80, 240) + T(400, 520, 'two strands twisting round each other', 's') + T(400, 90, 'DNA', 't'))
put(D, 'term.7', fork(300, 300, 700, 140) + strand([(330, 250), (720, 105)], GREEN, 7) + strand([(330, 350), (720, 495)], GREEN, 7) + T(180, 390, 'closed ladder', 's') + T(560, 520, 'new strands growing on each side', 's') + T(400, 60, 'copying DNA: the ladder opens like a zip', 's'))
bub = lambda x, y, w: strand([(x - w, y - 22), (x - w / 2, y - 58), (x + w / 2, y - 58), (x + w, y - 22)], BLUE) + strand([(x - w, y + 22), (x - w / 2, y + 58), (x + w / 2, y + 58), (x + w, y + 22)], ORG)
put(D, 'term.8', rungs(50, 750, 300) + strand([(40, 278), (170, 278)], BLUE) + strand([(40, 322), (170, 322)], ORG) + bub(230, 300, 60) + strand([(290, 278), (370, 278)], BLUE) + strand([(290, 322), (370, 322)], ORG) + bub(430, 300, 60) + strand([(490, 278), (570, 278)], BLUE) + strand([(490, 322), (570, 322)], ORG) + bub(630, 300, 60) + strand([(690, 278), (760, 278)], BLUE) + strand([(690, 322), (760, 322)], ORG)
    + T(400, 480, 'several small bubbles open along one long strand', 's'))
put(D, 'term.10', fork(330, 300, 740, 130) + blob(335, 300, 62, 78, PURP, 'helicase') + T(400, 520, 'an enzyme at the neck of the opening ladder', 's'))
put(D, 'term.11', strand([(60, 230), (740, 230)], BLUE) + strand([(60, 300), (470, 300)], GREEN) + ''.join(thin(x, 238, x, 292, GREY, 4) for x in range(80, 450, 26)) + blob(560, 265, 80, 80, PURP, 'polymerase') + T(250, 360, 'new strand grows behind', 's') + T(400, 120, 'an enzyme slides along the old strand', 's'))
put(D, 'term.12', strand([(60, 300), (740, 300)], BLUE) + rect(300, 290, 80, 20, RED, 4) + blob(520, 250, 80, 60, PURP, 'primase') + arr(470, 290, 390, 295, INK, 4, 14) + T(340, 360, 'short red piece', 's') + T(400, 100, 'an enzyme places a short piece on the strand', 's'))
put(D, 'term.13', strand([(60, 300), (740, 300)], BLUE) + rect(60, 288, 130, 24, RED, 4) + T(125, 360, 'primer', 't') + T(400, 100, 'a short red piece at the start of the strand', 's') + T(450, 420, 'the long strand follows after it', 's'))
put(D, 'term.14', fork(300, 300, 700, 140) + arr(100, 150, 660, 150, GREEN, 9, 28) + T(400, 110, 'one long unbroken arrow', 't') + T(400, 540, 'made in one go, along the open ladder', 's'))
sh = lambda x, y, d=1: arr(x, y, x + 60 * d, y, GREEN, 6, 18)
put(D, 'term.15', fork(300, 300, 700, 140) + ''.join(arr(660 - k * 70, 470 + 0, 600 - k * 70, 470, GREEN, 6, 16) for k in range(0, 5)) + T(400, 530, 'short arrows pointing back, against the opening', 's') + T(400, 60, 'the other side is made in pieces', 's'))
put(D, 'term.16', ''.join(arr(100 + k * 130, 300, 100 + k * 130 + 90, 300, GREEN, 8, 24) for k in range(5)) + T(400, 150, 'short pieces with small gaps', 't') + T(400, 440, 'gaps between the pieces', 's'))
put(D, 'term.17', arr(90, 300, 300, 300, GREEN, 8, 26) + arr(420, 300, 640, 300, GREEN, 8, 26) + blob(360, 215, 90, 55, PURP, 'ligase') + T(400, 440, 'the enzyme joins two arrows end to end', 's') + T(400, 100, 'gluing the pieces', 't'))
let = lambda x, y, c, ch: rect(x - 22, y - 22, 44, 44, c, 6) + T(x, y + 8, ch, 't')
put(D, 'term.18', ''.join(let(120 + k * 75, 420, col, ch) for k, (col, ch) in enumerate(((BLUE, 'A'), (ORG, 'T'), (None, ''), (GREEN, 'G'), (BLUE, 'A'), (ORG, 'T'), (YEL, 'C'), (GREEN, 'G'))) if col)
    + f'<rect x="248" y="398" width="44" height="44" rx="6" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
    + let(170, 230, RED, 'T') + T(170, 175, 'wrong: cut out', 's') + let(380, 230, GREEN, 'C') + T(380, 175, 'right: put in', 's') + arr(380, 262, 280, 385, INK, 4, 14)
    + blob(640, 320, 90, 60, PURP, 'polymerase') + arr(550, 340, 310, 410, INK, 4, 14) + T(400, 540, 'the enzyme fixes a wrong letter as it copies', 's'))
put(D, 'term.19', ''.join(let(80 + k * 75, 300, col, ch) for k, (col, ch) in enumerate(((BLUE, 'A'), (ORG, 'T'), (YEL, 'C'), (GREEN, 'G'), (BLUE, 'A'), (ORG, 'T'), (YEL, 'C'), (GREEN, 'G'), (BLUE, 'A'))))
    + f'<circle cx="{80 + 4 * 75}" cy="300" r="40" fill="none" stroke="{RED}" stroke-width="7"/>' + T(400, 460, 'one letter circled in red', 's') + T(400, 100, 'a single letter has changed', 't'))
put(D, 'term.20', g(path('M400,300 L250,120 L320,100 L420,230 L520,100 L590,120 L440,300 L590,480 L520,500 L420,370 L320,500 L250,480Z', '#f4a6b8') + circ(430, 300, 26, '#e8593b'), 0, -60, 1, 0).replace('scale(1)', 'scale(.7) translate(170 0)') + wl(sineh(100, 530, 600, 22, 90), BLUE, 5) + T(560, 120, 'chromosome', 't', 'start') + T(100, 470, 'thin DNA thread unwound', 's', 'start'))
put(D, 'term.24', strand([(40, 300), (760, 300)], BLUE) + strand([(300, 300), (460, 300)], YEL, 16) + T(380, 240, 'promoter', 't') + T(400, 420, 'a short bright stretch on a long strand', 's'))
put(D, 'term.25', closed(60, 330, 300, 52) + bub(400, 300, 80) + closed(480, 740, 300, 52).replace('', '') + wl(sineh(330, 300, 340, 20, 60), RED, 7).replace(f'{330}', '330') + T(400, 460, 'a bubble opens and an RNA strand trails out', 's') + T(560, 220, 'RNA', 't') + '')
put(D, 'term.26', closed(40, 260, 360, 44) + strand([(260, 338), (330, 300)], BLUE) + strand([(260, 382), (330, 420)], ORG) + el(400, 360, 110, 95, '#d9e8f7') + blob(400, 360, 55, 45, PURP, 'enzyme', 's') + strand([(450, 345), (560, 310), (650, 330), (740, 290)], RED, 8) + T(400, 520, 'an enzyme in a small bubble, RNA behind it', 's') + T(660, 270, 'RNA', 's'))
put(D, 'term.27', strand([(40, 300), (760, 300)], BLUE) + strand([(120, 300), (260, 300)], YEL, 16) + strand([(340, 300), (700, 300)], GREEN, 16) + T(190, 250, 'bright stretch', 's') + T(520, 250, 'gene', 't') + T(400, 420, 'the bright stretch comes in front of the gene', 's'))
put(D, 'term.28', strand([(40, 340), (760, 340)], BLUE) + strand([(380, 340), (700, 340)], GREEN, 16) + path('M170,340 L170,260 Q170,190 240,190 Q310,190 310,260 L310,340Z', PURP) + T(240, 275, 'protein', 's') + T(540, 300, 'gene', 't') + T(400, 460, 'a protein sits in front of the gene like a gate', 's'))
put(D, 'term.30', circ(400, 300, 220, '#f4e1c8') + circ(400, 300, 80, PURP) + T(400, 310, 'nucleus', 's') + T(400, 130, 'cell', 't') + T(400, 570, 'a smaller round room inside the cell', 's'))
sc_ = lambda x, y: circ(x - 20, y + 30, 14, 'none').replace('fill="none"', 'fill="none"') + circ(x + 20, y + 30, 14, 'none') + thin(x - 12, y + 18, x + 55, y - 55, INK, 6) + thin(x + 12, y + 18, x - 55, y - 55, INK, 6)
strip = lambda y, cols: ''.join(rect(60 + k * 90, y, 90, 56, c, 2) for k, c in enumerate(cols))
put(D, 'term.31', strip(250, (GREEN, GREY, BLUE, GREY, ORG, GREY, YEL, GREY)) + T(400, 480, 'grey pieces are cut out; coloured pieces are joined', 's') + T(400, 90, 'cutting and joining', 't') + sc_(285, 215))
put(D, 'term.32', rect(300, 250, 200, 80, GREY, 3) + sc_(400, 210) + T(400, 400, 'a grey section', 't') + T(400, 460, 'cut out and thrown away', 's'))
put(D, 'term.33', rect(300, 250, 200, 80, GREEN, 3) + T(400, 400, 'a coloured section', 't') + T(400, 460, 'kept and joined to the next', 's'))
bx = lambda x, y, lab, f: rect(x - 90, y - 50, 180, 100, f, 10) + T(x, y + 8, lab, 't')
put(D, 'term.44', bx(130, 220, 'DNA', '#bfe3f5') + bx(400, 220, 'RNA', '#f4c7d4') + bx(670, 220, 'protein', '#d6efb8') + arr(225, 220, 305, 220, INK, 6, 18) + arr(495, 220, 575, 220, INK, 6, 18)
    + '<path class="o n" d="M670,290 Q670,430 400,430 Q130,430 130,300" marker-end="url(#a)" stroke-dasharray="10 8"/>' + thin(370, 400, 430, 460, RED, 10) + thin(430, 400, 370, 460, RED, 10) + T(400, 520, 'the way back does not happen', 's'))
put(D, 'term.45', thin(40, 300, 330, 300, RED, 12) + blob(400, 300, 100, 85, PURP, 'enzyme') + strand([(470, 300), (760, 300)], BLUE) + T(180, 250, 'RNA in', 's') + T(640, 250, 'DNA out', 's') + T(400, 440, 'an enzyme that copies RNA into DNA', 's'))
spk = ''.join(thin(*pol(400, 300, 130, a), *pol(400, 300, 175, a), INK, 5) + circ(*pol(400, 300, 182, a), 11, RED) for a in range(0, 360, 30))
put(D, 'term.46', spk + circ(400, 300, 130, '#e8d9f4') + wl([(330, 300), (360, 250), (400, 330), (440, 260), (470, 300)], BLUE, 6) + T(400, 560, 'a virus with spikes and a thread inside', 's') + T(400, 50, 'a virus', 't'))
put(D, 'term.47', ''.join(thin(250 + k * 20, 292, 250 + k * 20, 330, GREY, 4) for k in range(13)) + strand([(60, 340), (740, 340)], RED, 9) + strand([(250, 282), (490, 282)], GREEN, 9) + T(150, 410, 'long RNA strand', 's') + T(370, 230, 'tiny strand pairs with it', 's'))
put(D, 'term.49', strand([(40, 340), (760, 340)], BLUE) + ''.join(thin(x, 340, x, 270, INK, 4) + poly([(x, 270), (x + 36, 282), (x, 294)], RED) for x in (150, 300, 450, 600)) + T(400, 450, 'small flags sit on the DNA strand', 's') + T(400, 150, 'marks on DNA', 't'))
put(D, 'term.50', rect(340, 340, 120, 50, ORG, 8) + T(400, 372, 'base', 's') + thin(400, 340, 400, 200, INK, 6) + poly([(400, 200), (500, 230), (400, 260)], RED) + T(400, 480, 'a tiny flag on one base', 's'))
put(D, 'term.53', el(400, 300, 300, 190, '#f4a6b8') + el(400, 300, 255, 150, '#fde0e6') + ''.join(rect(cx - 16, 150, 32, 85, '#f4a6b8', 14) + rect(cx - 16, 365, 32, 85, '#f4a6b8', 14) for cx in (230, 315, 400, 485, 570)) + el(400, 300, 255, 150, 'none', 0, '').replace('fill="none"', 'fill="none" stroke-width="5"') + T(400, 540, 'an outer wall and a folded inner wall', 's') + T(400, 70, 'mitochondrion', 't'))

# ---------- stretching springs and simple machines ----------
Sp = 'sci.forces.stretching-springs.L5'
put(Sp, 'term.15', rect(300, 80, 70, 440, '#fffdf0', 3) + ''.join(thin(300, 120 + k * 80, 340, 120 + k * 80, INK, 4) + T(250, 128 + k * 80, lab, 's', 'end') for k, lab in enumerate(('0', '100 g', '200 g', '300 g', '400 g'))) + T(540, 300, 'marks made with', 's') + T(540, 330, 'known weights of water', 's') + T(400, 570, 'a paper strip turned into a scale', 's'))
thr = lambda x, wcol, wsize, th: thin(x, 80, x, 330, INK, th) + rect(x - wsize / 2, 330, wsize, wsize, wcol, 6)
put(Sp, 'term.20', rect(80, 60, 640, 20, BROWN, 4) + thr(220, '#8f8f98', 50, 4) + thr(580, '#555a70', 110, 7) + T(220, 450, 'thin cotton', 't') + T(220, 490, 'a small weight', 's') + T(580, 520, 'nylon', 't') + T(580, 560, 'a bigger weight', 's'))
put(Sp, 'term.27', path('M120,230 L560,230 A50,70 0 0 1 560,370 L120,370 A50,70 0 0 1 120,230Z', '#e8a73b') + el(560, 300, 50, 70, '#f4c872') + circ(560, 300, 40, '#e8a73b') + T(400, 460, 'cut across the wire: the end is a circle', 's') + T(400, 120, 'a wire cut across', 't'))
put(Sp, 'term.37', wl([(250 + (8 + 1.1 * t) * math.cos(t * .9), 300 + (8 + 1.1 * t) * math.sin(t * .9)) for t in [k / 4 for k in range(0, 240)]], RED, 6) + T(250, 480, 'tiny coil spring', 's')
    + circ(550, 300, 85, '#c9ced8') + circ(550, 300, 25, '#f4efe0') + ''.join(thin(*pol(550, 300, 85, a), *pol(550, 300, 112, a), INK, 14) for a in range(0, 360, 45)) + T(550, 480, 'small wheel', 's') + T(400, 100, 'inside a watch', 't'))
put(Sp, 'term.30', circ(400, 300, 70, '#555a70') + f'<ellipse cx="400" cy="300" rx="200" ry="110" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="7 6"/>' + circ(600, 300, 20, YEL) + T(400, 110, 'in an atom', 't') + T(400, 520, 'a small dot circles a bigger ball', 's') )
M = 'sci.forces.simple-machines.L5'
tin = rect(130, 360, 320, 150, '#c9ced8', 6) + rect(120, 335, 340, 28, '#8f8f98', 8)
put(M, 'term.2', tin + path('M120,500 L120,520', 'none') + thin(250, 370, 700, 240, INK, 12) + circ(270, 365, 14, YEL) + arr(690, 150, 690, 225, RED, 8, 24) + T(560, 150, 'push down', 's') + T(400, 570, 'a spoon slipped under the lid of a tin', 's').replace('400', '400'))
put(M, 'term.30', rect(80, 270, 180, 60, '#e8593b', 22) + rect(260, 290, 380, 20, '#c9ced8', 4) + poly([(640, 280), (730, 300), (640, 320)], '#8f8f98') + T(170, 360, 'handle', 't') + T(450, 360, 'shaft', 't') + T(400, 170, 'a screwdriver', 't') + T(170, 240, 'wide: easy to turn', 's').replace('', '') )
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
