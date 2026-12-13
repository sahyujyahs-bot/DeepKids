"""Code-drawn diagrams for Science units: simple machines L4, gene editing L4, medicine of tomorrow L4, albinism L4.
python3 app/build/drawings_py/l45_h30.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, caterpillar, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
PURP, WOOD, DARK = '#9b6bd3', '#c9a06a', '#2a2f45'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def wave(x0, y0, L, amp=7, wlen=26, vertical=False, col=ORG, w=4):
    pts = [(x0 + amp * math.sin(i / wlen * 2 * math.pi), y0 - i) if vertical else (x0 + i, y0 + amp * math.sin(i / wlen * 2 * math.pi)) for i in range(0, int(L) + 1, 3)]
    return wl(pts, col, w)
def carrow(x1, y1, x2, y2, col=RED, w=10):
    L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); hl = min(w * 1.7, L * .6); hw = w * 1.15
    return sc(f'<polygon class="o" points="0,{-w/2} {L-hl},{-w/2} {L-hl},{-hw} {L},0 {L-hl},{hw} {L-hl},{w/2} 0,{w/2}" fill="{col}"/>', x1, y1, 1, a)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def rope(pts, col='#8a6a3a', w=5): return wl(pts, col, w)
def wheel(cx, cy, r, f='#d9b36a'): return circ(cx, cy, r, f) + circ(cx, cy, r * .62, CREAM) + circ(cx, cy, max(4, r * .2), DARK)
def box(x, y, w, h, f=WOOD, label=''):
    return rect(x, y, w, h, f, 6) + (T(x + w / 2, y + h / 2 + 8, label, 's') if label else '')
def beam(x, y, w, h=26): return rect(x, y, w, h, '#8c5a2b', 4)
def gear(cx, cy, n, pitch=24, f='#d9b36a', rot=0):
    r = n * pitch / (2 * math.pi); h = 9; s = 2 * math.pi / n; pts = []
    for i in range(n):
        a = i * s + math.radians(rot)
        for da, rr in ((-.5, r - h), (-.2, r), (.2, r), (.5, r - h)):
            pts.append((cx + rr * math.cos(a + da * s), cy + rr * math.sin(a + da * s)))
    return poly([(round(x, 1), round(y, 1)) for x, y in pts], f) + circ(cx, cy, r * .3, CREAM) + circ(cx, cy, 5, DARK)
def curv(cx, cy, r, d0, d1, col=INK, w=3):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1-d0) > 180 else 0} {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'
def bolt(x, y, L, r=34, pitch=30, col='#b8bfcc', ridge='#b8bfcc'):
    b = rect(x, y - r * 1.5, r * 1.4, r * 3, '#9aa3b4', 6) + rect(x + r * 1.4, y - r, L, r * 2, col, 2)
    for k in range(int(L / pitch) - 1):
        xx = x + r * 1.4 + 12 + k * pitch
        b += f'<line x1="{xx}" y1="{y+r}" x2="{xx+pitch*.55}" y2="{y-r}" stroke="{ridge}" stroke-width="9" stroke-linecap="round"/><line x1="{xx}" y1="{y+r}" x2="{xx+pitch*.55}" y2="{y-r}" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".0"/>'
    return b

M = 'sci.forces.simple-machines.L4'
# term.1 flag raised
put(M, 'term.1', title('A fixed pulley') + ground(520, '#a8d08d') + rect(296, 110, 18, 410, '#b9b3a3', 3) + rect(300, 100, 130, 14, '#b9b3a3', 3) + wheel(430, 110, 30)
    + rope([(402, 110), (402, 400)]) + rope([(458, 110), (458, 400)]) + '<path d="M402,400 A28,28 0 0 0 458,400" fill="none" stroke="#8a6a3a" stroke-width="5"/>' + poly([(404, 160), (404, 230), (330, 195)], RED) + dot(402, 160, 5) + dot(402, 230, 5)
    + carrow(520, 200, 520, 340, BLUE, 12) + T(520, 180, 'pull down', 's') + carrow(250, 340, 250, 200, GREEN, 12) + T(250, 180, 'flag goes up', 's') + T(430, 560, 'rope over a wheel', 's'))
# term.2 movable pulley
put(M, 'term.2', title('A moving pulley') + beam(180, 90, 440) + rope([(300, 116), (300, 300)]) + rope([(500, 116), (500, 300)]) + wheel(400, 300, 100)
    + '<path d="M300,300 A100,100 0 0 0 500,300" fill="none" stroke="#8a6a3a" stroke-width="6"/>' + thin(400, 300, 400, 420, INK, 6)
    + box(340, 420, 120, 90, STEEL, 'load') + T(650, 190, 'two ropes', 's', 'start') + T(650, 218, 'share the load', 's', 'start') + thin(640, 195, 510, 190, INK, 2))
# term.3 block and tackle
put(M, 'term.3', title('Block and tackle') + beam(260, 90, 320) + rect(310, 116, 200, 16, '#8f8f98', 4) + rect(310, 330, 200, 16, '#8f8f98', 4)
    + rope([(330, 346), (330, 160)]) + rope([(390, 346), (390, 300)]) + rope([(390, 300), (420, 160)]) + rope([(420, 346), (420, 300)]) + rope([(420, 300), (390, 160)]) + rope([(480, 160), (480, 346)])
    + wheel(360, 160, 30) + wheel(450, 160, 30) + wheel(360, 316, 30) + wheel(450, 316, 30)
    + rope([(330, 160), (300, 200), (300, 430)]) + thin(400, 346, 400, 400, INK, 5) + box(330, 400, 140, 100, WOOD, 'heavy box')
    + carrow(240, 290, 240, 430, BLUE, 12) + T(240, 270, 'small pull', 's') + T(640, 250, 'four ropes', 's') + T(640, 278, 'hold the box', 's'))
# term.4 lever four times
put(M, 'term.4', title('A long arm: a small pull lifts a big load') + path('M370,450 L430,450 L400,400Z', '#8f8f98') + rect(110, 390, 580, 20, '#8c5a2b', 4, 'transform="rotate(-4 400 400)"')
    + box(300, 310, 80, 76, STEEL, 'big load') + carrow(640, 300, 640, 376, BLUE, 10) + T(640, 280, 'small pull', 's')
    + thin(340, 480, 400, 480, INK, 3) + thin(400, 480, 640, 480, INK, 3) + T(370, 515, '1 part', 's') + T(520, 515, '4 parts', 's') + T(400, 560, 'four times', 't'))
# term.6 apple lifted one metre
def apple(x, y, s=1, f=RED): return sc(circ(0, 0, 24, f) + path('M0,-22 Q4,-38 14,-42', 'none', 4) + el(12, -32, 12, 6, GREEN, -30), x, y, s)
put(M, 'term.6', title('Lifting a small apple by one metre') + rect(300, 100, 50, 420, '#f6e3a0', 3)
    + ''.join(thin(300, 520 - k * 42, 300 + (34 if k % 5 == 0 else 20), 520 - k * 42, INK, 3) for k in range(11)) + T(380, 530, '0', 's', 'start') + T(380, 112, '1 m', 's', 'start')
    + ground(520, '#a8d08d') + apple(200, 490) + f'<g opacity=".4">{apple(200, 90)}</g>' + carrow(200, 450, 200, 150, GREEN, 12) + T(480, 320, 'lifted 1 metre', 's', 'start'))
# term.7 spring balance
put(M, 'term.7', title('A spring balance reads 10 N') + thin(400, 90, 400, 130, INK, 6) + rect(350, 130, 100, 260, '#e8e0d0', 14)
    + ''.join(thin(450, 160 + k * 38, 430, 160 + k * 38, INK, 3) + T(468, 168 + k * 38, str(k * 5), 's', 'start') for k in range(0, 6))
    + rect(385, 150, 30, 230, '#cfd6e0', 6) + path('M425,236 L452,236', 'none', 8, RED) + T(330, 244, 'pointer', 's', 'end') + thin(336, 238, 420, 236, INK, 2)
    + thin(400, 390, 400, 430, INK, 6) + rect(388, 430, 24, 14, '#e8593b', 3) + rect(391, 442, 18, 24, '#bfe3f5', 3) + path('M391,466 Q350,480 352,520 L352,540 Q352,552 364,552 L436,552 Q448,552 448,540 L448,520 Q450,480 409,466Z', '#bfe3f5') + path('M352,505 Q400,495 448,505 L448,540 Q448,552 436,552 L364,552 Q352,552 352,540Z', '#4aa3df') + T(560, 244, '10 N', 't', 'start') + T(400, 586, 'a bottle of water', 's'))
# term.8 work in, useful out, warmth
put(M, 'term.8', title('Work in, useful work out, a little warmth') + rect(290, 200, 220, 200, '#d9d3c4', 14) + T(400, 312, 'machine', 't') + carrow(60, 300, 290, 300, BLUE, 40) + T(175, 250, 'work in', 's')
    + carrow(510, 270, 740, 270, GREEN, 34) + T(630, 225, 'useful work', 's') + wave(560, 400, 150, 9, 30, False, ORG, 4) + wave(520, 380, 60, 9, 24, False, ORG, 4) + wl([(420, 200), (430, 170), (410, 145), (420, 110)], ORG, 4) + T(400, 500, 'warmth leaves too', 's'))
# term.10 gears
put(M, 'term.10', title('Big gear turns once, small gear four times') + gear(250, 340, 40, 24, '#d9b36a') + gear(250 + 153 + 38 + 4, 340, 10, 24, '#f2a516', 18) + curv(250, 340, 112, -40, 40, BLUE) + T(250, 535, '40 teeth, 1 turn', 's')
    + curv(445, 340, 66, 50, -50, RED) + T(560, 440, '10 teeth, 4 turns', 's', 'start') + thin(555, 435, 470, 380, INK, 2))
# term.11 bolt and ruler: gap between threads
put(M, 'term.11', title('The gap between two threads') + bolt(90, 280, 520, 36, 52, '#b8bfcc', '#7d8799') + rect(160, 380, 520, 50, '#f6e3a0', 3)
    + ''.join(thin(152 + k * 52, 380, 152 + k * 52, 410, INK, 3) for k in range(0, 10)) + T(204, 470, '0', 's') + T(256, 470, '1', 's')
    + f'<path d="M204,360 L204,345 L256,345 L256,360" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>' + T(230, 330, 'gap', 's') + T(400, 540, 'turn once: the bolt moves one gap', 's'))
# term.12 bolt with spiral ridge coloured
put(M, 'term.12', title('One spiral ridge winds round the bolt') + bolt(100, 300, 500, 60, 56, '#b8bfcc', '#f28c28') + T(400, 440, 'the ridge is one long spiral', 's') + thin(460, 215, 460, 150, INK, 2) + T(460, 140, 'ridge', 's'))
# term.13 scissors
def tube(pts, w, col):
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
put(M, 'term.13', title('Scissors: levers and wedges') + el(120, 400, 44, 30, CREAM, -20) + el(120, 200, 44, 30, CREAM, 20)
    + tube([(330, 300), (150, 385)], 16, RED) + tube([(330, 300), (150, 215)], 16, BLUE)
    + poly([(318, 284), (340, 318), (630, 272)], RED) + poly([(318, 316), (340, 282), (630, 328)], BLUE) + circ(330, 300, 12, DARK)
    + T(110, 495, 'levers: the handles', 's', 'start') + T(110, 120, 'levers: the handles', 's', 'start') + T(520, 215, 'wedge: the blade', 's') + T(520, 405, 'wedge: the blade', 's'))
# term.14 belt drive
put(M, 'term.14', title('Two wheels joined by a loop of string') + circ(230, 320, 130, '#d9b36a') + circ(230, 320, 90, CREAM) + circ(230, 320, 10, DARK) + circ(560, 320, 60, '#d9b36a') + circ(560, 320, 36, CREAM) + circ(560, 320, 8, DARK)
    + thin(230, 190, 560, 260, '#8a6a3a', 5) + thin(230, 450, 560, 380, '#8a6a3a', 5) + curv(230, 320, 50, -50, 60, BLUE) + curv(560, 320, 100, -50, 60, BLUE)
    + T(230, 520, 'big wheel', 's') + T(560, 520, 'small wheel', 's') + T(560, 200, 'turns faster', 's'))
# term.15 dry pulley warm
put(M, 'term.15', title('Rope rubbing on a dry wooden pulley') + beam(230, 90, 340) + rect(386, 116, 28, 100, '#8c5a2b', 3) + circ(400, 290, 70, '#c9a06a') + circ(400, 290, 36, CREAM) + circ(400, 290, 10, DARK)
    + rope([(330, 290), (330, 520)], '#8a6a3a', 7) + rope([(470, 290), (470, 520)], '#8a6a3a', 7) + '<path d="M330,290 A70,70 0 0 1 470,290" fill="none" stroke="#8a6a3a" stroke-width="7"/>'
    + wave(340, 215, 70, 7, 24, True) + wave(460, 215, 70, 7, 24, True) + T(560, 260, 'rubbing makes', 's', 'start') + T(560, 288, 'small warmth', 's', 'start') + T(400, 565, 'dry rope on dry wood', 's'))
# expl.0 well bucket
def bucket(x, y, s=1): return sc(path('M-30,0 L30,0 L22,50 L-22,50Z', '#8f8f98') + path('M-30,0 Q0,-40 30,0', 'none', 3), x, y, s)
put(M, 'expl.0', title('Pull the rope down, the bucket comes up') + ground(300, '#a8d08d') + rect(250, 300, 300, 300, '#6b5a48', 0) + rect(280, 300, 240, 300, '#3b3a4a', 0)
    + rect(236, 270, 44, 40, '#b9b3a3', 4) + rect(520, 270, 44, 40, '#b9b3a3', 4) + rect(250, 130, 16, 150, '#8c5a2b', 3) + rect(534, 130, 16, 150, '#8c5a2b', 3) + rect(250, 118, 300, 16, '#8c5a2b', 3)
    + wheel(400, 190, 46) + rope([(354, 190), (354, 480)]) + rope([(446, 190), (446, 420)]) + bucket(354, 480) + carrow(690, 240, 690, 400, BLUE, 14) + T(690, 220, 'rope down 1 m', 's') + carrow(110, 440, 110, 300, GREEN, 14) + T(110, 280, 'bucket up 1 m', 's'))
# expl.1 three pulley set-ups
def setup(cx, n, pull, length):
    b = beam(cx - 90, 80, 180) + box(cx - 50, 340, 100, 70, WOOD, '100 N')
    xs = [cx - 40 + k * (80 / max(1, n - 1)) for k in range(n)] if n > 1 else [cx]
    for x in xs: b += rope([(x, 106), (x, 340)])
    return b + T(cx, 450, f'{n} rope' + ('s' if n > 1 else ''), 's') + T(cx, 490, f'pull {pull}', 's') + T(cx, 520, f'rope {length}', 's')
put(M, 'expl.1', title('More ropes: smaller pull, longer rope') + setup(150, 1, '100 N', '1 m') + setup(400, 2, '50 N', '2 m') + setup(650, 4, '25 N', '4 m') + T(400, 580, 'same box, lifted 1 m each time', 's'))
# expl.2 three equal products
def prod(x, f, d):
    return rect(x, 200, 220, 170, '#fff', 14) + T(x + 110, 260, f, 't') + T(x + 110, 300, '&#215;', 't') + T(x + 110, 340, d, 't')
put(M, 'expl.2', title('Different pushes and distances, the same work') + prod(30, '10 N', '0.1 m') + prod(290, '5 N', '0.2 m') + prod(550, '2.5 N', '0.4 m') + ''.join(T(x, 440, '= 1 joule', 't') for x in (140, 400, 660)))
# expl.3 pulley with work in/out and warmth
put(M, 'expl.3', title('Work in is more than useful work out') + wheel(400, 300, 90) + rope([(310, 300), (310, 480)], '#8a6a3a', 7) + rope([(490, 300), (490, 480)], '#8a6a3a', 7) + '<path d="M310,300 A90,90 0 0 1 490,300" fill="none" stroke="#8a6a3a" stroke-width="7"/>'
    + carrow(60, 260, 230, 260, BLUE, 12) + carrow(60, 340, 230, 340, BLUE, 12) + T(145, 225, 'work in', 's') + carrow(560, 300, 740, 300, GREEN, 34) + T(650, 255, 'useful work out', 's')
    + wave(380, 190, 70, 7, 24, True) + wave(420, 190, 70, 7, 24, True) + wave(320, 430, 60, 7, 24, True) + wave(480, 430, 60, 7, 24, True) + T(400, 560, 'warmth leaves from the axle and the rope', 's'))
# expl.4 bicycle chain
def tangent_chain(c1, r1, c2, r2):
    (x1, y1), (x2, y2) = c1, c2; d = math.hypot(x2 - x1, y2 - y1); ang = math.atan2(y2 - y1, x2 - x1); ph = math.asin((r1 - r2) / d); out_ = []
    for sg in (-1, 1):
        a = ang + sg * (math.pi / 2 - ph)
        out_.append(((x1 + r1 * math.cos(a), y1 + r1 * math.sin(a)), (x2 + r2 * math.cos(a), y2 + r2 * math.sin(a))))
    return out_
ch = tangent_chain((210, 310), 145, (610, 310), 30)
chain = ''.join(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#c9ced8" stroke-width="6" stroke-dasharray="9 7"/>' for a, b in ch)
put(M, 'expl.4', title('Pedal gear turns once, wheel gear turns four times') + chain + gear(210, 310, 40, 24, '#d9b36a') + gear(610, 310, 10, 24, '#f2a516', 9)
    + T(210, 530, 'pedal gear: 40 teeth', 's') + T(210, 562, '1 turn', 't') + T(610, 400, 'back-wheel gear: 10 teeth', 's') + T(610, 432, '4 turns', 't') + curv(210, 310, 112, -40, 40, BLUE) + curv(610, 310, 56, -60, 60, RED))
# expl.5 paper triangle -> spiral
put(M, 'expl.5', title('A sloping edge wound round becomes a spiral') + poly([(60, 470), (230, 470), (230, 200)], '#fff') + thin(60, 470, 230, 200, RED, 8) + T(150, 520, 'paper triangle', 's')
    + carrow(250, 340, 330, 340, GREY, 14) + rect(350, 140, 56, 330, '#f6c744', 6)
    + ''.join(f'<line x1="350" y1="{y+40}" x2="406" y2="{y}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>' for y in range(190, 460, 55)) + T(378, 520, 'pencil', 's')
    + bolt(480, 250, 260, 30, 40, '#b8bfcc', RED) + rect(520, 330, 240, 40, '#f6e3a0', 3) + ''.join(thin(530 + k * 40, 330, 530 + k * 40, 355, INK, 3) for k in range(0, 6)) + f'<path d="M574,310 L574,297 L614,297 L614,310" fill="none" stroke="{BLUE}" stroke-width="5"/>' + T(640, 420, 'a bolt: the same spiral', 's') + T(640, 450, 'gap between threads', 's'))
# expl.6 wedges
def wedge_panel(cx, tw, h, arr, lab):
    b = rect(cx - 150, 300, 110 + (0 if tw < 80 else -10), 160, '#c9a06a', 4) + rect(cx + 40 + (0 if tw < 80 else 10), 300, 110, 160, '#c9a06a', 4)
    b += poly([(cx - tw / 2, 240), (cx + tw / 2, 240), (cx, 240 + h)], '#b8bfcc') + carrow(cx, 150, cx, 220, RED, 14) + T(cx, 135, 'push down', 's')
    b += carrow(cx - tw / 2 - 5, 340, cx - tw / 2 - 5 - arr, 340, BLUE, 14) + carrow(cx + tw / 2 + 5, 340, cx + tw / 2 + 5 + arr, 340, BLUE, 14)
    return b + T(cx, 510, lab[0], 's') + T(cx, 540, lab[1], 's')
put(M, 'expl.6', title('A thin wedge pushes sideways harder') + wedge_panel(200, 40, 170, 60, ('thin wedge', 'big sideways push')) + wedge_panel(600, 130, 120, 25, ('thick wedge', 'smaller sideways push')) + thin(400, 100, 400, 560, INK, 2))
# expl.9 flagellum motor
put(M, 'expl.9', title('A tiny motor spins the bacterium\'s thread') + el(170, 430, 120, 55, '#9bd36b') + dot(120, 425, 5, '#3b7a2c') + dot(200, 440, 5, '#3b7a2c') + wl([(290, 430), (330, 400), (350, 360), (390, 340), (420, 300)], '#3b7a2c', 6)
    + '<circle cx="580" cy="320" r="190" fill="#fffdf5" class="o"/><path d="M330,420 L430,330" stroke="#1f2440" stroke-width="2" stroke-dasharray="6 5"/>'
    + f'<rect x="440" y="385" width="280" height="44" fill="#9bd36b" stroke="{INK}" stroke-width="4"/>'
    + rect(545, 360, 70, 16, '#f28c28', 4) + rect(545, 438, 70, 16, '#f28c28', 4) + rect(570, 370, 20, 70, STEEL, 2) + rect(572, 200, 16, 175, STEEL, 2) + wl([(580, 200), (580, 160), (620, 140)], '#3b7a2c', 8) + wl([(620, 140), (660, 120), (680, 100)], '#3b7a2c', 6)
    + T(580, 485, 'ring-shaped motor', 's') + T(640, 240, 'thread', 's', 'start') + T(715, 462, 'cell edge', 's', 'end'))

# ================= gene editing (L4) =================
G = 'sci.frontiers.gene-editing.L4'
BASE = {'A': '#f28c28', 'T': '#4aa3df', 'G': '#7ab648', 'C': '#e8593b'}
def helix(x0, y0, L, amp=34, wlen=110, rung=14, cols=None, w=5):
    cols = cols or [RED, BLUE, GREEN, YEL]; b = ''; k = 0
    for i in range(0, int(L) + 1, rung):
        y1 = amp * math.sin(2 * math.pi * i / wlen)
        b += f'<line x1="{x0+i}" y1="{y0+y1:.0f}" x2="{x0+i}" y2="{y0-y1:.0f}" stroke="{cols[k % len(cols)]}" stroke-width="7" stroke-linecap="round"/>'; k += 1
    return b + wl([(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen)) for i in range(0, int(L) + 1, 4)], INK, w) + wl([(x0 + i, y0 - amp * math.sin(2 * math.pi * i / wlen)) for i in range(0, int(L) + 1, 4)], '#6b6f8a', w)
def seq(x, y, letters, cell=46, mark=()):
    b = ''
    for i, ch in enumerate(letters):
        b += rect(x + i * cell, y, cell - 4, cell - 4, BASE.get(ch, '#ddd'), 6) + T(x + i * cell + (cell - 4) / 2, y + cell / 2 + 6, ch, 's')
    for i in mark: b += f'<rect x="{x+i*cell-5}" y="{y-5}" width="{cell+6}" height="{cell+6}" rx="10" fill="none" stroke="{RED}" stroke-width="6"/>'
    return b
def bact(cx, cy, rx=100, ry=44, col='#9bd36b'): return el(cx, cy, rx, ry, col) + dot(cx - rx * .4, cy - 6, 5, '#3b7a2c') + dot(cx + rx * .3, cy + 8, 5, '#3b7a2c')
def jelly(cx, cy, s=1, glow=False):
    b = ''
    if glow: b += f'<circle cx="0" cy="-10" r="95" fill="#7dff6a" opacity=".35"/>'
    b += ''.join(wl([(x, 20), (x + 8, 50), (x - 6, 80), (x + 6, 110)], '#bfa0e0', 5) for x in (-40, -14, 14, 40))
    b += path('M-62,20 A62,62 0 0 1 62,20 Q40,32 0,24 Q-40,32 -62,20Z', '#9ec8ff' if not glow else '#b6ff9a')
    return sc(b, cx, cy, s)
def fish(cx, cy, s=1, stripes=True):
    b = poly([(70, 0), (112, -34), (112, 34)], '#f6c744') + el(0, 0, 80, 38, '#e8f0f5')
    if stripes:
        for dx in (-40, -14, 12, 38): b += f'<path d="M{dx},-30 Q{dx+8},0 {dx},30" fill="none" stroke="#2b4a9a" stroke-width="7" stroke-linecap="round"/>'
    return sc(b + dot(-58, -8, 5), cx, cy, s)
def vial(x, y, w=70, h=130, f='#bfe3f5', level=.6, lc='#f4a6b8'):
    return rect(x - 6, y - 14, w + 12, 18, '#8f8f98', 4) + rect(x, y, w, h, f, 10) + rect(x + 3, y + h * (1 - level), w - 6, h * level - 3, lc, 8)
def cell(cx, cy, r, f='#f4b6c6', nuc='#9b6bd3'): return circ(cx, cy, r, f) + circ(cx + r * .1, cy, r * .38, nuc)
def rbc(cx, cy, r=60): return el(cx, cy, r, r, '#d9344a') + el(cx, cy, r * .42, r * .42, '#a82038')
def grain(cx, cy, s=1, rot=0): return sc(el(0, 0, 50, 24, '#f4ecd6') + path('M-30,0 Q0,-10 30,0', 'none', 2), cx, cy, s, rot)
def cross(cx, cy, r=24): return thin(cx - r, cy - r, cx + r, cy + r, RED, 9) + thin(cx - r, cy + r, cx + r, cy - r, RED, 9)
def scissor_shape(cx, cy, s=1, rot=0, col='#9b6bd3'):
    return sc(tube([(-20, 0), (-90, -42)], 14, col) + tube([(-20, 0), (-90, 42)], 14, col) + poly([(-30, -6), (-10, 6), (110, -18)], col) + poly([(-30, 6), (-10, -6), (110, 18)], '#7a4db5') + circ(-18, 0, 9, DARK) + el(-98, -46, 22, 14, CREAM, 30) + el(-98, 46, 22, 14, CREAM, -30), cx, cy, s, rot)

put(G, 'term.0', title('DNA: a long twisted ladder with four colours of rungs') + helix(50, 300, 700, 80, 220, 18))
put(G, 'term.1', title('A gene: a short stretch of the long ladder') + helix(40, 300, 720, 60, 180, 14) + f'<rect x="300" y="205" width="170" height="190" rx="24" fill="none" stroke="{RED}" stroke-width="8"/>' + T(385, 440, 'one gene', 't') + T(385, 175, 'picked out', 's') + T(400, 540, 'the rest of the DNA ladder', 's'))
put(G, 'term.2', title('A protein: a chain folded into a shape') + helix(60, 140, 360, 36, 120, 14) + T(240, 215, 'a gene', 's') + carrow(260, 240, 400, 360, GREY, 12)
    + wl([(420, 430), (480, 380), (520, 450), (580, 380), (620, 450), (680, 400), (700, 470), (640, 520), (560, 500), (500, 540), (440, 500)], '#9b6bd3', 18) + T(560, 575, 'protein', 's'))
put(G, 'term.3', title('Two rice grains, one with a new scent') + grain(240, 360, 2.2, -15) + grain(560, 360, 2.2, 15) + wave(540, 290, 90, 8, 26, True, PURP, 6) + wave(570, 290, 70, 8, 26, True, PURP, 6) + wave(600, 290, 90, 8, 26, True, PURP, 6) + T(240, 470, 'usual rice', 's') + T(560, 470, 'rice with a scent gene', 's'))
put(G, 'term.4', title('One letter of the DNA is circled') + seq(46, 250, 'ATGCCGATGCAT', 60, (5,)) + T(400, 420, 'a single letter', 't'))
put(G, 'term.9', title('Seedlings of different heights') + ground(470, '#a9794a') + ''.join(thin(80 + k * 80, 470, 80 + k * 80, 470 - h, '#3b7a2c', 8) + el(80 + k * 80 - 18, 470 - h, 26, 12, GREEN, -25) + el(80 + k * 80 + 18, 470 - h + 6, 26, 12, GREEN, 25) for k, h in enumerate((70, 90, 60, 80, 170, 75, 85, 65, 70)))
    + f'<circle cx="400" cy="{470-170}" r="60" fill="none" stroke="{RED}" stroke-width="7"/>' + T(400, 540, 'one stands taller', 't'))
put(G, 'term.11', title('A rod-shaped bacterium in a drop') + path('M400,130 C520,230 640,330 520,460 C440,540 260,520 230,400 C200,290 330,220 400,130Z', '#e0f3fb') + bact(400, 360, 100, 40) + T(400, 565, 'a drop of soil water', 's') + T(400, 290, 'bacterium', 's'))
put(G, 'term.12', title('A virus particle: a capsule with a thread of DNA') + path('M180,300 L330,300 A60,60 0 0 1 330,420 L180,420 A60,60 0 0 1 180,300Z', '#c9d7f0') + wl([(390, 380), (440, 400), (480, 350), (530, 400), (570, 340), (620, 410), (660, 360), (710, 420)], RED, 7) + T(260, 470, 'capsule', 's') + T(560, 460, 'DNA thread', 's'))
put(G, 'term.13', title('DNA cut in two, a short piece joined in') + ''.join(rect(40 + k * 40, 150, 36, 36, BASE[c], 4) for k, c in enumerate('ATGCAT')) + ''.join(rect(430 + k * 40, 150, 36, 36, BASE[c], 4) for k, c in enumerate('GCATG'))
    + scissor_shape(350, 168, .55, 90) + T(400, 250, 'cut', 's') + ''.join(rect(40 + k * 40, 330, 36, 36, BASE[c], 4) for k, c in enumerate('ATGCAT')) + ''.join(rect(280 + k * 40, 330, 36, 36, '#9b6bd3', 4) for k in range(3)) + ''.join(rect(400 + k * 40, 330, 36, 36, BASE[c], 4) for k, c in enumerate('GCATG'))
    + T(400, 440, 'short piece joined in', 's') + T(400, 520, 'cut, then join', 't'))
put(G, 'term.14', title('Insulin from a steel tank') + vial(200, 240, 100, 200, '#e0f3fb', .6, '#fff') + T(250, 340, 'insulin', 's') + rect(430, 220, 220, 260, '#c9ced8', 40) + ''.join(circ(480 + (k * 37) % 120, 300 + (k * 53) % 140, 8, '#fff') for k in range(7)) + thin(650, 300, 720, 300, INK, 10) + T(250, 500, 'a vial', 's') + T(540, 520, 'steel tank', 's'))
put(G, 'term.16', title('Under blue light, a green glow') + '<rect x="0" y="70" width="800" height="530" fill="#142a66"/>' + ''.join(f'<line x1="{x}" y1="70" x2="{x+40}" y2="200" stroke="#6bb8ff" stroke-width="10" opacity=".5"/>' for x in (100, 300, 500, 700)) + jelly(400, 330, 2.2, True))
put(G, 'term.18', title('A striped fish in a clear tank') + rect(100, 160, 600, 330, '#e4f4fb', 16) + rect(104, 300, 592, 186, '#bfe3f5', 12) + fish(400, 380, 1.6) + ''.join(circ(160 + k * 70, 440 + (k % 2) * 20, 5, '#fff') for k in range(8)) + T(400, 550, 'a zebrafish', 's'))
def pencil(x, y, s=1, rot=0):
    return sc(rect(-10, -22, 190, 44, '#f6c744', 4) + poly([(180, -22), (240, 0), (180, 22)], '#f2d3a0') + poly([(220, -6), (240, 0), (220, 6)], DARK) + rect(-40, -22, 34, 44, '#f4a6b8', 8), x, y, s, rot)
def beads(x, y, n, step=34, cols=None, r=13):
    cols = cols or [BASE[c] for c in 'ATGC']
    return wl([(x, y), (x + step * (n - 1), y)], INK, 5) + ''.join(circ(x + i * step, y, r, cols[i % 4]) for i in range(n))
put(G, 'term.15', title('A folded protein with a small pocket') + path('M250,220 Q300,130 420,170 Q560,130 600,260 Q660,380 540,450 Q420,520 300,450 Q190,380 250,220Z', '#c8aef0') + f'<path d="M420,260 Q470,290 450,340 Q400,330 420,260Z" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>' + T(520, 330, 'pocket', 's').replace('520', '540') + thin(520, 322, 460, 310, INK, 2) + T(400, 560, 'a folded protein', 's'))
put(G, 'term.17', title('Green light inside a cell') + circ(400, 310, 190, '#f4b6c6') + circ(340, 270, 60, '#9b6bd3') + ''.join(circ(480 + dx, 330 + dy, 20, '#7dff6a') for dx, dy in ((0, 0), (60, -40), (30, 60), (-30, 40), (80, 30))) + T(400, 560, 'a cell that glows green', 's'))
boll = ''.join(circ(400 + dx, 330 + dy, 56, '#fff') for dx, dy in ((-60, 0), (60, 0), (0, -50), (0, 40), (-30, -30), (30, 30))) 
put(G, 'term.20', title('A caterpillar on a cotton boll') + ground(500, '#a8d08d') + rect(392, 400, 16, 110, '#3b7a2c', 3) + ''.join(poly([(400, 400), (400 + 110 * math.cos(math.radians(a)), 400 + 110 * math.sin(math.radians(a)))] + [(400 + 70 * math.cos(math.radians(a + 25)), 400 + 70 * math.sin(math.radians(a + 25)))], '#7a5a2b') for a in (180, 220, 260, 300, 340, 0)) + boll.replace('400', '400')
    + caterpillar(345, 218, .8, '#f4a6b8', '#8b5a2b') + T(400, 570, 'a cotton boll and a caterpillar', 's'))
put(G, 'term.24', title('One letter changed, like a pencil edit') + seq(60, 250, 'ATGCCG', 56, ()) + rect(60 + 56 * 3, 250, 52, 52, '#fff', 6, 'stroke-dasharray="6 5"') + T(60 + 56 * 3 + 26, 285, 'T', 's') + f'<rect x="{60+56*3-5}" y="245" width="62" height="62" rx="10" fill="none" stroke="{RED}" stroke-width="6"/>' + pencil(430, 420, 1.3, -20) + T(240, 460, 'one letter changed', 's'))
put(G, 'term.25', title('Scissors made of protein, near DNA') + seq(120, 380, 'ATGCCGATGC', 56) + scissor_shape(400, 250, 1.2, 90) + T(400, 510, 'a DNA strip', 's') + T(560, 220, 'protein scissors', 's', 'start'))
put(G, 'term.26', title('A protein like tongs holds a short strand') + tube([(390, 330), (290, 200), (400, 110)], 26, '#9b6bd3') + tube([(410, 330), (510, 200), (400, 110)], 26, '#9b6bd3') + beads(330, 360, 5, 36) + T(400, 480, 'a short strand held in the tips', 's') + T(400, 540, 'tongs-shaped protein', 't'))
put(G, 'term.27', title('Short RNA beside long DNA') + helix(40, 160, 720, 40, 140, 16) + T(400, 250, 'long DNA', 's') + beads(280, 420, 7, 38) + T(400, 480, 'short RNA', 's'))
put(G, 'term.28', title('A short single strand, four colours of beads') + beads(80, 300, 11, 60, None, 22) + T(400, 400, 'one strand, four kinds of beads', 's'))
put(G, 'term.29', title('A cut at the wrong place') + seq(80, 330, 'ATGCCGATGCAT', 54) + scissor_shape(120 + 3 * 54, 230, 1.0, 90) + cross(380, 300, 30) + T(430, 262, 'wrong spot', 's') + T(400, 480, 'cut in the wrong spot', 't'))
put(G, 'term.30', title('Cells in a vial, and a needle') + vial(200, 250, 90, 170, '#e0f3fb', .55, '#f4b6c6') + ''.join(circ(225 + (k * 23) % 40, 330 + (k * 31) % 70, 7, '#d9344a') for k in range(8)) + rect(420, 340, 220, 44, '#e0f3fb', 6) + rect(380, 350, 40, 24, '#8f8f98', 3) + rect(640, 348, 18, 28, '#8f8f98', 3) + rect(656, 330, 14, 64, '#8f8f98', 4) + thin(380, 362, 300, 362, INK, 4) + T(245, 470, 'cells', 's') + T(520, 430, 'needle', 's'))
put(G, 'term.31', title('A round cell and a curved cell') + rbc(240, 300, 100) + path('M520,190 Q720,310 540,440 Q620,310 520,190Z', '#d9344a') + T(240, 490, 'round', 's') + T(590, 490, 'curved', 's'))
put(G, 'term.32', title('A red blood cell carrying oxygen') + rbc(400, 300, 150) + ''.join(circ(400 + dx, 300 + dy, 14, '#7dd3ff') + T(400 + dx, 306 + dy, 'O', 's').replace('class="s"', 'class="s" style="font-size:15px"') for dx, dy in ((-80, -60), (70, -70), (-90, 50), (80, 60), (0, 100))) + T(400, 520, 'oxygen dots', 's'))
put(G, 'term.33', title('A tiny ball of cells in a dish') + el(400, 380, 280, 110, '#e0f3fb') + el(400, 360, 250, 80, '#fff') + ''.join(circ(400 + dx, 350 + dy, 34, '#f4b6c6') for dx, dy in ((-36, -14), (36, -14), (0, 26), (0, -40), (-44, 30), (44, 30))) + T(400, 520, 'a petri dish', 's') + T(400, 240, 'ball of cells', 's'))
put(G, 'term.43', title('A steel tank with bubbles') + rect(280, 160, 220, 330, '#c9ced8', 50) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((330, 420, 12), (400, 360, 16), (450, 440, 10), (360, 300, 9), (430, 250, 13), (330, 220, 10), (460, 330, 8), (390, 450, 8), (300, 350, 7))) + tube([(500, 420), (600, 420), (600, 330)], 16, '#8f8f98') + tube([(380, 160), (380, 110)], 14, '#8f8f98') + T(390, 545, 'steel tank', 's'))
# expl.0 gene -> protein
put(G, 'expl.0', title('A stretch of letters tells how a protein is made') + seq(40, 140, 'ATGCCGATGCATTCGA', 44, ()) + f'<rect x="{40+5*44-6}" y="134" width="{5*44+6}" height="52" rx="12" fill="none" stroke="{RED}" stroke-width="7"/>' + T(400, 110, 'one stretch: the gene', 's')
    + carrow(370, 215, 430, 330, GREY, 14) + wl([(280, 460), (340, 410), (390, 480), (450, 410), (500, 480), (560, 430), (580, 500), (500, 540), (420, 520), (340, 540), (290, 500)], '#9b6bd3', 18) + T(430, 580, 'a small folded protein', 's'))
# expl.5 cut and paste between bacteria
put(G, 'expl.5', title('Cut a piece from one ring, paste it into the other') + bact(200, 250, 150, 110) + bact(600, 250, 150, 110)
    + '<circle cx="200" cy="250" r="60" fill="none" stroke="#1f2440" stroke-width="7"/>' + f'<path d="M244,208 A60,60 0 0 1 260,250" fill="none" stroke="{PURP}" stroke-width="12"/>' + '<circle cx="600" cy="250" r="60" fill="none" stroke="#1f2440" stroke-width="7"/>' + f'<path d="M644,208 A60,60 0 0 1 660,250" fill="none" stroke="{PURP}" stroke-width="12"/>'
    + scissor_shape(296, 150, .5, 50) + carrow(360, 250, 440, 250, PURP, 16) + T(200, 410, 'bacterium 1', 's') + T(600, 410, 'bacterium 2', 's') + T(400, 480, 'the cut piece is joined into the other ring', 's') + T(400, 550, 'cut, move, join', 't'))
# expl.6 tank -> vials
put(G, 'expl.6', title('Bacteria in a tank make insulin') + rect(80, 120, 260, 360, '#c9ced8', 50) + rect(100, 220, 220, 240, '#e0f3fb', 36) + ''.join(bact(150 + (k % 2) * 100 + (k // 2) * 15, 280 + (k // 2) * 70, 38, 20) for k in range(6)) + tube([(340, 440), (440, 440), (440, 500), (500, 500)], 16, '#8f8f98')
    + ''.join(vial(520 + k * 56, 440, 42, 80, '#e0f3fb', .7, '#fff') for k in range(4)) + T(210, 545, 'steel tank', 's') + T(620, 580, 'insulin vials', 's') + T(210, 100, 'each bacterium holds a tiny bottle of DNA', 's'))
# expl.12 guide protein
put(G, 'expl.12', title('A protein holds a guide, then cuts at the match') + bact(170, 140, 120, 55) + scissor_shape(400, 140, .7, 0) + seq(470, 124, 'GCATGC', 32) + T(400, 215, 'a bacterium\'s protein holding a guide', 's')
    + seq(60, 400, 'ATGCCGATGCATTCGAATGC', 34, ()) + scissor_shape(60 + 7 * 34 + 100, 335, .6, 90) + f'<rect x="{60+7*34-4}" y="394" width="{6*34+4}" height="42" rx="10" fill="none" stroke="{RED}" stroke-width="5"/>' + T(400, 500, 'it cuts the long DNA where the guide matches', 's'))
# expl.13 search along ribbon
put(G, 'expl.13', title('The protein slides along, looking for a match') + seq(40, 380, 'ATGCCGATGCATTCGAATGCAT', 32, ()) + rect(200, 120, 260, 70, '#fff', 8) + T(330, 165, '20-letter card', 's') + tube([(330, 190), (330, 260)], 12, '#9b6bd3') + circ(330, 290, 36, '#9b6bd3')
    + f'<rect x="{40+9*32-4}" y="374" width="40" height="46" rx="10" fill="none" stroke="{GREEN}" stroke-width="7"/>' + T(40 + 9 * 32 + 18, 470, 'match', 's') + f'<rect x="{40+17*32-4}" y="374" width="40" height="46" rx="10" fill="none" stroke="#9aa" stroke-width="4" stroke-dasharray="6 5"/>' + T(40 + 17 * 32 + 18, 470, 'nearly', 's')
    + carrow(390, 300, 500, 300, GREY, 12) + T(520, 308, 'slides along', 's', 'start'))

# ================= medicine of tomorrow (L4) =================
H = 'sci.frontiers.medicine-of-tomorrow.L4'
def germ(cx, cy, r=50, col=PURP, n=16):
    b = ''.join(thin(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n), cx + (r + 22) * math.cos(2 * math.pi * k / n), cy + (r + 22) * math.sin(2 * math.pi * k / n), INK, 4) + dot(cx + (r + 26) * math.cos(2 * math.pi * k / n), cy + (r + 26) * math.sin(2 * math.pi * k / n), 7, RED) for k in range(n))
    return b + circ(cx, cy, r, col)
def kidney(cx, cy, s=1, f='#c0583b'):
    return sc(path('M0,-100 C70,-100 105,-40 95,20 C85,80 30,100 0,80 C-20,70 -20,40 -42,30 C-85,20 -95,-25 -60,-70 C-40,-95 -20,-100 0,-100Z', f), cx, cy, s)
def eye(cx, cy, s=1, cloudy=False, lens=True):
    b = circ(0, 0, 110, '#fff') + path('M70,-70 Q170,0 70,70 Q95,0 70,-70Z', '#bfe3f5')
    if lens: b += el(62, 0, 18, 46, '#e8e0c8' if cloudy else '#d9f0ff')
    b += f'<path d="M-98,-50 A110,110 0 0 0 -98,50" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>' + rect(-150, -18, 52, 36, '#f4c08a', 6)
    return sc(b, cx, cy, s)
def petri(cx, cy, s=1): return sc(el(0, 20, 190, 70, '#e0f3fb') + el(0, 5, 170, 52, '#fff'), cx, cy, s)
def blobcell(cx, cy, r, f, nuc=PURP): return circ(cx, cy, r, f) + circ(cx + r * .15, cy, r * .35, nuc)
def tell(cx, cy, r=60): return circ(cx, cy, r, '#fff') + circ(cx, cy, r * .4, PURP)
put(H, 'summary', title('Only one bowl grows green shoots') + rect(60, 430, 680, 36, '#8c5a2b', 4) + ''.join(
    sc(path('M-90,0 A90,70 0 0 0 90,0 Z', '#c9ced8') + el(0, 0, 90, 14, '#bfe3f5') + circ(0, -2, 50, '#f2d9e8') + circ(0, -2, 34, '#fff') + circ(0, -2, 18, '#f2d9e8'), x, 340, 1) for x in (170, 400, 630))
    + ''.join(wl([(400 + dx, 335), (400 + dx + sh, 285), (400 + dx + sh * 1.2, 250)], '#3b7a2c', 7) for dx, sh in ((-20, -6), (0, 0), (20, 6), (-8, -3))) + T(400, 530, 'the onions in the three bowls', 's'))
bricks = lambda x, y, cols, rows, w=64, h=34, f='#f4b6c6': ''.join(rect(x + c * (w + 6) + (w // 2 + 3 if r % 2 else 0), y + r * (h + 6), w, h, f, 8) for r in range(rows) for c in range(cols))
put(H, 'term.0', title('Skin, zoomed in: small brick-like cells') + bricks(60, 150, 9, 7, 70, 44) + T(400, 560, 'each brick is one skin cell', 's'))
put(H, 'term.1', title('Muscle: long fibres lying side by side') + ''.join(tube([(60, 170 + k * 52), (740, 170 + k * 52)], 36, '#d9344a') for k in range(6)) + T(400, 540, 'each long fibre is a very long cell', 's'))
put(H, 'term.3', title('Inside a bone: soft red tissue') + sc(path('M-250,-30 Q-290,-60 -270,-90 Q-240,-100 -220,-60 L220,-60 Q240,-100 270,-90 Q290,-60 250,-30 L250,30 Q290,60 270,90 Q240,100 220,60 L-220,60 Q-240,100 -270,90 Q-290,60 -250,30Z', '#f2e6c9') + rect(-230, -42, 460, 84, '#f2e6c9', 0) + rect(-90, -42, 260, 84, '#e0584a', 30) + ''.join(circ(-40 + k * 60, (-14 if k % 2 else 14), 12, '#f4a6b8') for k in range(4)), 400, 300, 1) + T(400, 440, 'the cut shows soft red tissue', 's') + T(400, 520, 'bone marrow', 't'))
put(H, 'term.6', title('A virus is much smaller than a bacterium') + bact(250, 320, 180, 80) + germ(620, 320, 24, PURP, 12) + T(250, 450, 'bacterium', 's') + T(620, 450, 'virus', 's') + T(400, 540, 'drawn much larger than life', 's'))
put(H, 'term.7', title('A virus beside a cell') + blobcell(520, 320, 150, '#f4b6c6') + germ(190, 320, 50) + carrow(270, 320, 360, 320, GREY, 10) + T(190, 440, 'virus', 's') + T(520, 520, 'cell', 's'))
put(H, 'term.8', title('Curd and the bacteria that make it') + path('M130,330 L330,330 L300,470 Q230,490 160,470Z', '#e8e0d0') + el(230, 330, 100, 26, '#fffdf5') + T(230, 530, 'a jar of curd', 's') + bact(560, 320, 120, 46) + T(560, 410, 'rod-shaped bacterium', 's'))
put(H, 'term.9', title('White cells surround a germ') + germ(400, 320, 46, '#7dbf4a') + ''.join(circ(400 + 150 * math.cos(math.radians(a)), 320 + 150 * math.sin(math.radians(a)), 42, '#fff') + circ(400 + 150 * math.cos(math.radians(a)), 320 + 150 * math.sin(math.radians(a)), 16, PURP) for a in range(0, 360, 60)) + T(400, 560, 'white cells and a germ', 's'))
put(H, 'term.14', title('A strip of letters slides into a cell') + circ(560, 320, 170, '#f4b6c6') + circ(580, 330, 60, '#9b6bd3') + seq(60, 297, 'AUGCCG', 46) + carrow(340, 320, 420, 320, GREY, 12) + T(200, 390, 'a strip of letters', 's') + T(560, 540, 'a cell', 's'))
put(H, 'term.15', title('The DNA ladder lives inside a cell') + circ(400, 320, 210, '#f4b6c6') + circ(400, 320, 140, '#c8aef0') + helix(290, 320, 220, 50, 110, 14) + T(400, 580, 'a cell and its DNA', 's'))
houses = lambda: ''.join(sc(poly([(-30, 0), (30, 0), (30, -34), (0, -58), (-30, -34)], '#e9d9b8'), 90 + c * 110, 250 + r * 110) for c in range(6) for r in range(3))
put(H, 'term.16', title('A germ is stopped by a wall of protected homes') + ''.join(sc(poly([(-30, 0), (30, 0), (30, -34), (0, -58), (-30, -34)], '#8bd3a0' if c >= 2 else '#e9d9b8'), 90 + c * 110, 250 + r * 110) for c in range(6) for r in range(3)) + germ(80, 160, 18, '#7dbf4a', 10) + carrow(130, 160, 240, 160, RED, 10) + cross(270, 160, 18) + T(520, 150, 'green: protected', 's') + T(400, 580, 'protected homes block the germ', 's'))
put(H, 'term.17', title('A tiny parasite inside a red blood cell') + rbc(400, 310, 190) + circ(440, 300, 26, '#fff') + circ(440, 300, 12, PURP) + T(440, 250, 'parasite', 's') + T(400, 560, 'a red blood cell', 's'))
put(H, 'term.30', title('Immune cells approach a different-coloured kidney') + kidney(520, 320, 1.4, '#3b8f9a') + ''.join(tell(150 + k * 30, 220 + k * 90, 44) for k in range(3)) + ''.join(carrow(210 + k * 30, 220 + k * 90, 340, 240 + k * 50, GREY, 8) for k in range(3)) + T(520, 540, 'a kidney of a different colour', 's'))
flag = lambda x, y, c: thin(x, y, x, y - 40, INK, 4) + poly([(x, y - 40), (x + 26, y - 32), (x, y - 24)], c)
put(H, 'term.31', title('Cells carry small coloured flags') + ''.join(circ(x, 360, 80, '#f4b6c6') + ''.join(flag(x + dx, 360 - math.sqrt(80 ** 2 - dx ** 2), c) for dx, c in ((-40, RED), (0, BLUE), (40, YEL))) for x in (200, 560)) + T(400, 530, 'flags tell who the cell is', 's'))
put(H, 'term.33', title('One short stretch of the thread is coloured') + wl([(40, 300), (240, 280), (400, 300)], '#6b6f8a', 12) + wl([(400, 300), (540, 296)], RED, 14) + wl([(540, 296), (760, 300)], '#6b6f8a', 12) + T(470, 360, 'one short section', 's') + T(400, 500, 'a long thread of DNA', 's'))
put(H, 'term.34', title('One cell can become many kinds') + blobcell(160, 300, 70, '#f4e6a0', '#e8a03b') + carrow(240, 270, 400, 170, GREY, 8) + carrow(240, 300, 400, 300, GREY, 8) + carrow(240, 330, 400, 430, GREY, 8) + rbc(500, 170, 60) + rect(440, 270, 160, 60, '#f4b6c6', 10) + sc(''.join(thin(0, 0, 40 * math.cos(a), 40 * math.sin(a), INK, 5) for a in [k * math.pi / 3 for k in range(6)]) + circ(0, 0, 22, '#e0c3f5'), 520, 430) + T(500, 250, 'blood', 's') + T(520, 365, 'skin', 's') + T(520, 500, 'nerve', 's') + T(160, 400, 'stem cell', 's'))
put(H, 'term.35', title('Cells grow into a thin sheet of skin') + petri(400, 380, 1.5) + ''.join(rect(220 + k * 50, 360, 46, 20, '#f4b6c6', 5) for k in range(7)) + T(400, 570, 'a dish of growing cells', 's') + T(400, 200, 'a thin sheet of skin', 's'))
put(H, 'term.36', title('A tiny round clump of tissue') + petri(400, 330, 1.5) + ''.join(circ(400 + dx, 300 + dy, 20, '#f4b6c6') for dx, dy in ((-22, 0), (22, 0), (0, 24), (0, -24), (0, 0))) + T(400, 520, 'a small dish', 's') + T(400, 180, 'a tiny round clump', 's'))
put(H, 'term.37', title('A printer lays down a thin layer of cells') + ''.join(circ(150 + k * 46, 440, 20, '#f4b6c6') for k in range(11)) + poly([(350, 150), (450, 150), (415, 290), (385, 290)], '#c9ced8') + rect(300, 100, 200, 50, '#8f8f98', 8) + poly([(395, 290), (405, 290), (400, 330)], DARK) + ''.join(circ(150 + k * 46, 440 - 46, 20, '#f4b6c6') for k in range(2, 6)) + T(540, 210, 'the printer arm', 's', 'start') + T(400, 560, 'cells in a thin layer', 's'))
put(H, 'term.38', title('Red tubes branch through a kidney') + kidney(400, 320, 2.2, '#e8a798') + ''.join(wl(pts, RED, 6) for pts in ([(250, 330), (330, 330), (400, 280), (470, 220)], [(330, 330), (390, 360), (450, 380)], [(400, 280), (360, 220), (340, 170)], [(450, 380), (520, 400), (570, 380)], [(470, 220), (540, 230), (580, 260)], [(470, 220), (480, 160)])) + T(400, 570, 'a branching network of red tubes', 's'))
put(H, 'term.39', title('A gene in a cell is mended') + circ(400, 320, 220, '#f4b6c6') + helix(250, 320, 300, 50, 100, 14) + f'<rect x="380" y="250" width="70" height="140" rx="12" fill="none" stroke="{GREEN}" stroke-width="8"/>' + T(415, 440, 'mended', 's') + T(400, 580, 'a cell with a gene mended', 's'))
put(H, 'term.40', title('Molecular scissors cut along DNA') + helix(60, 400, 680, 50, 160, 16) + scissor_shape(400, 260, 1.3, 90) + T(400, 520, 'scissors made of protein', 's'))
put(H, 'term.41', title('A T cell attaches to a cancer cell') + circ(210, 320, 100, '#fff') + circ(210, 320, 40, PURP) + blobcell(590, 320, 120, '#e8a03b', '#9b3a1a') + ''.join(thin(310, 290 + k * 30, 470, 290 + k * 30, INK, 3) + circ(310, 290 + k * 30, 9, GREEN) + circ(470, 290 + k * 30, 9, GREEN) for k in range(3)) + T(210, 470, 'T cell', 's') + T(590, 500, 'cancer cell', 's'))
put(H, 'term.42', title('A capsule against a bacterium') + path('M130,260 L260,260 A50,50 0 0 1 260,360 L130,360 A50,50 0 0 1 130,260Z', '#f6c744') + carrow(340, 310, 460, 310, GREY, 12) + bact(580, 310, 120, 54, '#9bd36b') + cross(580, 310, 50) + T(190, 440, 'medicine capsule', 's') + T(580, 440, 'bacterium', 's'))
put(H, 'term.43', title('The bacterium\'s shield turns the medicine away') + bact(580, 320, 120, 54, '#9bd36b') + path('M440,230 Q500,320 440,410', 'none', 14, '#4aa3df') + path('M130,260 L240,260 A50,50 0 0 1 240,360 L130,360 A50,50 0 0 1 130,260Z', '#f6c744') + carrow(280, 310, 400, 310, GREY, 10) + curv(440, 320, 60, 40, 140, RED) + T(190, 440, 'medicine', 's') + T(580, 440, 'bacterium with a shield', 's'))
put(H, 'term.44', title('A phage on a bacterium') + bact(400, 480, 260, 80) + sc(poly([(-40, -60), (40, -60), (60, -10), (0, 30), (-60, -10)], '#c8aef0') + rect(-8, 30, 16, 60, '#9b6bd3', 2) + ''.join(thin(0, 90, dx, 130, INK, 5) for dx in (-60, -30, 30, 60)), 400, 220, 1.4) + T(400, 580, 'it clings to the bacterium', 's'))
put(H, 'term.48', title('Approval, then medicine') + rect(150, 150, 220, 300, '#fff', 8) + ''.join(thin(180, 200 + k * 40, 340, 200 + k * 40, INK, 4) for k in range(4)) + circ(310, 410, 30, RED) + path('M520,300 L620,300 L620,230 L520,230Z', '#f6c744') + rect(535, 190, 70, 30, '#8f8f98', 4) + rect(520, 230, 100, 190, '#f2d3a0', 14) + T(260, 500, 'document with a seal', 's') + T(570, 500, 'medicine bottle', 's'))
put(H, 'term.50', title('Treat, or enhance?') + circ(250, 300, 110, '#bfe3f5') + circ(250, 300, 70, '#e0f3fb') + circ(550, 300, 110, '#fde29a') + circ(550, 300, 70, '#fff3cf') + T(250, 480, 'treat', 't') + T(550, 480, 'enhance', 't') + T(400, 540, 'two lenses', 's'))
put(H, 'term.24', title('A small clear lens placed in the eye') + eye(380, 320, 1.4, False, False) + el(380 + 62 * 1.4, 320, 26, 64, '#d9f0ff', 0, 'stroke-dasharray="7 6"') + carrow(620, 140, 500, 280, GREY, 10) + T(640, 120, 'new clear lens', 's') + T(400, 560, 'an eye, side view', 's'))
put(H, 'term.25', title('A cloudy lens, and a new clear one') + eye(260, 320, 1.1, True) + T(260, 500, 'cloudy lens', 's') + el(620, 320, 40, 100, '#d9f0ff') + el(620, 320, 40, 100, '#d9f0ff') + T(620, 500, 'new clear lens', 's') + carrow(400, 320, 540, 320, GREY, 10))

# ================= albinism (L4) =================
A = 'sci.genetics.albinism.L4'
def salt_scene(clear_label, heap_label, title_s):
    heap = poly([(450, 470), (520, 330), (600, 400), (660, 300), (760, 470)], '#fff')
    b = rect(80, 400, 300, 70, '#2a2f45', 10) + ''.join(poly([(200 + 40 * k, 400), (216 + 40 * k, 372), (240 + 40 * k, 400)], '#eaf6ff') for k in range(1)) + poly([(200, 400), (222, 366), (248, 400)], '#eaf6ff')
    b += heap + ''.join(thin(x, y, x + dx, y + dy, '#e8a800', 4) for x, y, dx, dy in ((560, 100, -20, 190), (640, 100, 50, 150), (700, 100, 60, 90), (480, 120, 50, 160)))
    b += ''.join(thin(x, y, x + dx, y + dy, '#e8a800', 4) + f'<polygon points="{x+dx},{y+dy} {x+dx-8},{y+dy+4} {x+dx-4},{y+dy-8}" fill="#e8a800"/>' for x, y, dx, dy in ((540, 300, -70, -140), (600, 380, 20, -150), (660, 280, 110, -120)))
    return title(title_s) + b + T(230, 510, clear_label, 's') + T(600, 510, heap_label, 's') + thin(235, 380, 235, 340, INK, 2)
put(A, 'term.0', salt_scene('one clear salt grain', 'a white heap of grains', 'Many surfaces scatter light, so salt looks white'))
put(A, 'expl.0', salt_scene('one clear grain', 'a white heap', 'Clear grains in a heap look white'))
def melano(cx, cy, s=1, parcel='#6b3a1a', empty=False, nb=True):
    b = ''
    if nb:
        for dx, dy in ((-130, -40), (130, -40), (-100, 90), (100, 90), (0, -110)):
            b += rect(dx - 55, dy - 40, 110, 80, '#f4c9a8', 18)
    arms = [(-100, -30), (100, -30), (-80, 70), (80, 70), (0, -80)]
    b += ''.join(tube([(0, 0), (ax * .7, ay * .7), (ax, ay)], 12, '#c8aef0') for ax, ay in arms) + circ(0, 0, 40, '#c8aef0') + circ(0, 0, 16, PURP)
    for ax, ay in arms:
        if empty: b += circ(ax, ay, 12, '#fff', ) if False else circ(ax * 1.25, ay * 1.25, 13, '#fff')
        else: b += circ(ax * 1.25, ay * 1.25, 13, parcel)
    return sc(b, cx, cy, s)
put(A, 'term.3', title('A star-shaped cell hands brown parcels to its neighbours') + melano(400, 320, 1.3) + T(400, 560, 'the star-shaped cell and its neighbours', 's'))
put(A, 'expl.2', title('One melanocyte passes dark parcels to skin cells') + melano(400, 320, 1.4) + T(400, 565, 'dark parcels move into the cells around', 's'))
put(A, 'expl.5', title('Same cell, same arms: dark parcels, or empty pale ones') + melano(200, 320, .85) + melano(600, 320, .85, empty=True) + T(200, 535, 'dark parcels', 's') + T(600, 535, 'empty, pale parcels', 's') + thin(400, 120, 400, 560, INK, 2))
def skin_patch(x, y, n, dark):
    b = rect(x, y, 300, 220, '#f4c9a8' if not dark else '#a9794a', 10)
    for k in range(2): b += circ(x + 90 + k * 120, y + 190, 30, '#c8aef0') + circ(x + 90 + k * 120, y + 190, 10, PURP)
    for k in range(n): b += circ(x + 40 + (k * 53) % 230, y + 90 + (k * 37) % 70, 8, '#6b3a1a')
    return b
put(A, 'expl.3', title('Same number of cells, more dark parcels in darker skin') + skin_patch(60, 180, 5, False) + skin_patch(440, 180, 18, True) + T(210, 440, 'lighter skin: few parcels', 's') + T(590, 440, 'darker skin: many parcels', 's'))
put(A, 'term.6', title('DNA ladder inside a small round room') + circ(400, 320, 210, '#f4b6c6') + circ(400, 320, 130, '#c8aef0') + helix(310, 320, 180, 46, 90, 14) + T(400, 572, 'a cell: the small round room', 's'))
put(A, 'term.7', title('A gene: a coloured stretch of the DNA thread') + helix(40, 300, 720, 60, 170, 14) + f'<rect x="300" y="220" width="170" height="160" rx="22" fill="none" stroke="{RED}" stroke-width="8"/>' + T(385, 430, 'gene', 't'))
pts8 = [(260, 380), (300, 350), (340, 330), (370, 380), (400, 420), (440, 380), (480, 340), (520, 380), (560, 420), (590, 390), (620, 360)]
put(A, 'term.8', title('A cell folds a chain of beads') + beads(90, 150, 12, 38, None, 15) + carrow(400, 190, 400, 270, GREY, 12) + wl(pts8, INK, 5) + ''.join(circ(x, y, 14, BASE['ATGC'[k % 4]]) for k, (x, y) in enumerate(pts8)) + T(400, 560, 'a folded chain', 's'))
def drop(x, y, s=1, f=BLUE): return sc(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def leaf_s(cx, cy, s=1, f=GREEN): return sc(el(0, 0, 70, 36, f, -20) + thin(-60, 14, 60, -14, '#2f6a2a', 4), cx, cy, s)
put(A, 'term.1', title('Leaf, chilli and feather each carry a colour') + leaf_s(160, 260, 1.3) + el(400, 260, 80, 22, RED, -30) + rect(480, 190, 24, 18, '#3b7a2c', 4) + el(620, 270, 100, 20, '#1f2440', -30) + thin(550, 310, 690, 230, '#fff6e0', 3) + T(160, 420, 'curry leaf: green', 's') + T(400, 420, 'chilli: red', 's') + T(620, 420, 'crow feather: black', 's'))
put(A, 'term.23', title('A leaf catches light and makes sugar') + leaf_s(400, 340, 3.2) + ''.join(carrow(150 + k * 70, 80, 250 + k * 70, 220 + k * 20, '#f2a516', 8) for k in range(3)) + circ(130, 80, 40, '#ffd84a') + path('M600,320 C615,345 625,355 625,367 A25,25 0 0 1 575,367 C575,355 585,345 600,320Z', '#f6e3a0') + carrow(540, 340, 570, 340, GREY, 6) + T(600, 440, 'sugar', 's') + T(400, 560, 'sunlight in, sugar out', 's'))
put(A, 'term.24', title('A bean seed cut open') + path('M180,300 Q180,160 400,160 Q620,160 620,300 Q620,440 400,440 Q180,440 180,300Z', '#8b5a2b') + el(310, 300, 110, 100, '#f2e6c9') + el(490, 300, 110, 100, '#f2e6c9') + path('M400,230 L400,350', 'none', 6, '#7ab648') + wl([(400, 350), (380, 400)], '#d9a03b', 7) + T(310, 300, 'store', 's') + T(490, 300, 'store', 's') + T(400, 520, 'two fat halves hold the store', 's') + T(400, 95, 'tiny shoot', 's').replace('95', '125') + thin(400, 130, 400, 230, INK, 2) + T(380, 470, 'tiny root', 's', 'end'))
def seedling_tray(white_idx, n=7, fallen=None):
    b = rect(100, 350, 600, 130, '#a9794a', 8); gap = 600 // (n + 1)
    for k in range(n):
        col = '#fff' if k in white_idx else GREEN; x = 100 + gap * (k + 1)
        if k == fallen: b += sc(thin(0, 0, 0, -70, '#fff', 8) + el(-20, -70, 28, 13, col, -25) + el(20, -66, 28, 13, col, 25), x, 350, 1, 75); continue
        b += thin(x, 350, x, 280, '#fff' if k in white_idx else '#3b7a2c', 8) + el(x - 20, 280, 28, 13, col, -25) + el(x + 20, 284, 28, 13, col, 25)
    return b
put(A, 'term.25', title('Two white seedlings among green ones') + seedling_tray((2, 5)) + T(400, 540, 'a tray of seedlings', 's'))
put(A, 'term.26', title('A money plant leaf with cream and green patches') + el(400, 320, 220, 160, '#7ab648', -15) + path('M300,230 Q380,200 430,260 Q400,330 330,330 Q270,290 300,230Z', '#f6ecc0') + path('M470,340 Q540,330 580,390 Q520,430 470,410Z', '#f6ecc0') + thin(200, 400, 600, 240, '#2f6a2a', 4) + T(400, 560, 'cream patches, green patches', 's'))
put(A, 'term.28', title('Red onion, brinjal, pomegranate: each with its colour') + el(160, 280, 70, 80, '#b0488a') + path('M160,200 Q165,160 175,130', 'none', 6, '#3b7a2c') + el(400, 290, 55, 90, PURP, 20) + rect(390, 190, 30, 20, '#3b7a2c', 4) + circ(640, 290, 75, '#c0283a') + path('M620,215 L640,200 L660,215Z', '#8c3a1a')
    + ''.join(drop(x, 470, 1.3, c) for x, c in ((160, '#b0488a'), (400, PURP), (640, '#c0283a'))) + T(160, 540, 'red onion', 's') + T(400, 540, 'brinjal', 's') + T(640, 540, 'pomegranate', 's'))
put(A, 'term.29', title('A white brinjal and a purple brinjal') + rect(100, 400, 600, 40, '#c9a06a', 6) + ''.join(el(x, 320, 60, 90, c, 15) + rect(x - 32 + 4, 215, 40, 26, '#3b7a2c', 6) for x, c in ((260, '#f4f0e0'), (540, PURP))) + T(260, 490, 'white brinjal', 's') + T(540, 490, 'purple brinjal', 's'))
put(A, 'term.32', title('A line: Sun, Moon, Earth') + circ(110, 300, 80, '#ffd84a') + circ(450, 300, 36, '#c9ced8') + circ(660, 300, 80, '#4aa3df') + poly([(486, 270), (646, 294), (646, 306), (486, 330)], '#8c90a8') + T(110, 440, 'Sun', 's') + T(450, 380, 'Moon', 's') + T(660, 440, 'Earth', 's') + f'<ellipse cx="640" cy="300" rx="14" ry="30" fill="#1f2440" opacity=".6"/>' + T(400, 540, 'the Moon\'s shadow falls on the Earth', 's'))
put(A, 'term.34', title('A dry seed, a sprouting seed and a stone: which are alive?') + ground(480, '#a9794a') + el(150, 440, 50, 28, '#c9a06a') + el(400, 450, 50, 28, '#c9a06a') + wl([(400, 430), (400, 330), (440, 300)], '#7ab648', 8) + circ(640, 450, 40, '#9a9aa6') + T(400, 300, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"') + T(150, 540, 'dry seed', 's') + T(400, 540, 'sprouting seed', 's') + T(640, 540, 'stone', 's'))
put(A, 'term.30', title('A pale fish with no eyes in a dark well') + rect(0, 70, 800, 530, '#1a1f3a', 0) + fish(400, 320, 1.8, False).replace('#e8f0f5', '#f4d4d4').replace('#f6c744', '#f4c4c4') + T(400, 520, 'no eyes in the dark', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1a1f3a"'))
put(A, 'term.33', title('A cell turns food energy into dark pigment parcels') + circ(400, 320, 160, '#f4b6c6') + circ(400, 320, 60, PURP) + carrow(60, 280, 220, 300, GREEN, 18) + T(130, 240, 'food energy in', 's') + carrow(540, 330, 740, 340, '#6b3a1a', 18) + circ(700, 380, 22, '#6b3a1a') + T(640, 290, 'pigment parcel out', 's'))
put(A, 'expl.15', title('Five maize seedlings: day 5 and day 14') + seedling_tray((2,), 5, 2) + rect(100, 100, 250, 150, '#fff', 12) + T(225, 150, 'day 5', 't') + T(225, 200, 'all standing', 's') + rect(450, 100, 250, 150, '#fff', 12) + T(575, 150, 'day 14', 't') + T(575, 200, 'the white one falls', 's') + T(400, 540, 'on day 14 the white seedling has fallen', 's'))
put(A, 'expl.18', title('A red pomegranate and a white one, cut open') + ''.join(circ(x, 320, 130, c) + circ(x, 320, 90, i) + ''.join(circ(x + 40 * math.cos(math.radians(a)), 320 + 40 * math.sin(math.radians(a)), 14, sc_) for a in range(0, 360, 60)) + wl([(x + 100, 200), (x + 220, 150)], '#3b7a2c', 6) + leaf_s(x + 200, 150, .7) for x, c, i, sc_ in ((200, '#c0283a', '#f4e6d6', '#c0283a'), (580, '#f4ecd8', '#f4efe2', '#f4f0e0'))) + T(200, 510, 'red pomegranate', 's') + T(580, 510, 'white pomegranate', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
