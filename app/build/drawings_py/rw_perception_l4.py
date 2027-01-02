"""Drawings for sci.senses.perception.L4 (words and pictures written again, January 2027).
python3 app/build/drawings_py/rw_perception_l4.py <out dir>   writes <key>.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, INK
from l45_h4 import rect, path, thin, dashed, sc
from l5_two_strands import big, TEAL

out = {}
CREAM, WOOD, PAPER, BLACK = '#fff6e0', '#d9a860', '#ffffff', '#23232b'
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#cfe8f5', '#c9ced8'
SK = ('#b97a50', '#8d5a3a', '#d6a27a')
def put(k, b, bg=CREAM): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def rot(b, cx, cy, d): return f'<g transform="rotate({d} {cx} {cy})">{b}</g>'
def ar(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = [(x2, y2)] + [(x2 - 20 * math.cos(a + k), y2 - 20 * math.sin(a + k)) for k in (.45, -.45)]
    return thin(x1, y1, x2 - 12 * math.cos(a), y2 - 12 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in h)}" fill="{col}"/>'
def table(y=450): return rect(-10, y, 820, 170, WOOD, 0)
def sheet(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 4)
def phone(x, y, t='', s=1): return sc(rect(0, 0, 90, 150, BLACK, 14) + rect(9, 16, 72, 116, SKY, 4) + big(45, 84, t, 25), x, y, s)
def arm(x1, y1, x2, y2, col, skin):
    return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="27" stroke-linecap="round"/>' + circ(x2, y2, 17, skin)
def person(x, y, col, hair='short', skin=SK[0], look=0, mouth='smile', hc='#2a2024', s=1, h=190):
    """head and body from the front, (x, y) is the middle of the head"""
    b = ''
    if hair == 'long': b += rect(-56, -30, 112, 130, hc, 40)
    if hair == 'bun': b += circ(0, -66, 22, hc)
    b += rect(-62, 74, 124, h, col, 34) + rect(-16, 40, 32, 44, skin, 8) + circ(0, 0, 52, skin)
    b += path('M-52,-4 C-56,-70 56,-70 52,-4 C36,-30 -20,-34 -52,-4Z', hc)
    for k in (-1, 1): b += dot(k * 19 + look * 9, 6, 6)
    b += path({'smile': f'M{-14+look*8},26 Q{look*8},38 {14+look*8},26', 'o': f'M{-8+look*8},30 a9,10 0 1 0 18,0 a9,10 0 1 0 -18,0', 'flat': f'M{-12+look*8},30 L{12+look*8},30'}[mouth], '#7a2e22' if mouth == 'o' else 'none', 4)
    return sc(b, x, y, s)
def bubble(x, y, w, h, t, tx, ty, size=26, lines=None):
    b = f'<path class="o" d="M{x+w/2-18},{y+h-4} L{tx},{ty} L{x+w/2+18},{y+h-4}Z" fill="#fff"/>' + rect(x, y, w, h, '#fff', 22) + f'<rect x="{x+w/2-16}" y="{y+h-10}" width="32" height="10" fill="#fff"/>'
    L = lines or [t]
    return b + ''.join(big(x + w / 2, y + h / 2 + 9 + (i - (len(L) - 1) / 2) * (size + 6), l, size) for i, l in enumerate(L))
def think(x, y, rx, ry, pts): return ''.join(circ(a, b, r, '#fff') for a, b, r in pts) + el(x, y, rx, ry, '#fff')
def necker(x, y, s, o, w=7, col=BLACK):
    """square at the lower left with its corner at x, y and side s; the second one moved o to the right and o up"""
    L = [(x, y, x+s, y), (x+s, y, x+s, y+s), (x+s, y+s, x, y+s), (x, y+s, x, y)]
    L += [(a+o, b-o, c+o, e-o) for a, b, c, e in L] + [(a, b, a+o, b-o) for a, b in ((x, y), (x+s, y), (x+s, y+s), (x, y+s))]
    return ''.join(thin(*l, col, w) for l in L)
def box_low(x, y, s, o):  # lower square at the front: top and right side show
    return poly([(x, y), (x+o, y-o), (x+s+o, y-o), (x+s, y)], '#fde3b8') + poly([(x+s, y), (x+s+o, y-o), (x+s+o, y+s-o), (x+s, y+s)], '#e8c48a') + poly([(x, y), (x+s, y), (x+s, y+s), (x, y+s)], ORG)
def box_up(x, y, s, o):  # upper square at the front: left side and bottom show
    return poly([(x, y), (x+o, y-o), (x+o, y+s-o), (x, y+s)], '#fde3b8') + poly([(x, y+s), (x+s, y+s), (x+s+o, y+s-o), (x+o, y+s-o)], '#e8c48a') + poly([(x+o, y-o), (x+s+o, y-o), (x+s+o, y+s-o), (x+o, y+s-o)], ORG)
# ---- the side of a face, in centimetres from the top edge and from the fold (the same numbers as in activity a2)
PROF = [(0, 4.5), (4, 3), (6, 3), (8, 1), (9, 2.5), (10, 2), (11, 2.5), (12, 2), (13, 2.5), (15, 2), (17, 4), (21, 4.5)]
def smooth(p, t=.5):
    d = ''
    for i in range(len(p) - 1):
        p0, p1, p2, p3 = p[max(i-1, 0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        k = t / 3
        d += f' C{p1[0]+(p2[0]-p0[0])*k:.1f},{p1[1]+(p2[1]-p0[1])*k:.1f} {p2[0]-(p3[0]-p1[0])*k:.1f},{p2[1]-(p3[1]-p1[1])*k:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d
def side(cx, top, k, sg, gap=0): return [(cx + sg * (x * k + gap), top + y * k) for y, x in PROF]
def half(cx, top, k, sg, w, col, gap=0):
    p = side(cx, top, k, sg, gap); e = cx + sg * w * k
    return f'<path d="M{e},{top} L{p[0][0]},{p[0][1]}{smooth(p)} L{e},{top+21*k}Z" fill="{col}"/>'
def vase(cx, top, k, faces=BLACK, mid='#fff', w=9.5, edge=None):
    b = f'<rect x="{cx-w*k}" y="{top}" width="{2*w*k}" height="{21*k}" fill="{mid}"/>' + half(cx, top, k, -1, w, faces) + half(cx, top, k, 1, w, faces)
    if edge:
        for sg in (-1, 1):
            p = side(cx, top, k, sg); b += f'<path d="M{p[0][0]},{p[0][1]}{smooth(p)}" fill="none" stroke="{edge}" stroke-width="5"/>'
    return b + f'<rect x="{cx-w*k}" y="{top}" width="{2*w*k}" height="{21*k}" fill="none" stroke="{INK}" stroke-width="4"/>'
def pac(cx, cy, r, d, col=BLACK):  # a black circle with a slice of 60 degrees missing, opening towards d
    a, b = math.radians(d - 30), math.radians(d + 30)
    return f'<path d="M{cx},{cy} L{cx+r*math.cos(b):.2f},{cy+r*math.sin(b):.2f} A{r},{r} 0 1 1 {cx+r*math.cos(a):.2f},{cy+r*math.sin(a):.2f}Z" fill="{col}"/>'
def ghost(cx, cy, L, r):  # L = side of the triangle, r = half of it or less
    h = L * .866; P = [(cx, cy - h * 2 / 3, 90), (cx - L / 2, cy + h / 3, -30), (cx + L / 2, cy + h / 3, 210)]
    return ''.join(pac(x, y, r, d) for x, y, d in P)
def face(cx, cy, s=1, changed=False, rt=0):
    sk, dk = '#c68a5e', '#8a5535'
    b = rect(-50, 150, 100, 90, sk, 20) + path('M-120,20 C-150,-190 150,-190 120,20 L126,140 C110,170 90,150 92,110 L-92,110 C-90,150 -110,170 -126,140Z', '#2a2024')
    b += path('M-98,-30 C-98,-130 98,-130 98,-30 C98,90 62,170 0,172 C-62,170 -98,90 -98,-30Z', sk) + path('M-98,-36 C-96,-120 -20,-128 6,-112 C40,-128 96,-110 98,-36 C80,-70 40,-88 6,-92 C-30,-88 -80,-72 -98,-36Z', '#2a2024')
    eyes = ''
    for k in (-1, 1):
        x = k * 42
        eyes += f'<path d="M{x-30},-34 Q{x},-60 {x+30},-36" fill="none" stroke="#2a2024" stroke-width="9" stroke-linecap="round"/>' + path(f'M{x-28},2 Q{x},-28 {x+28},2 Q{x},18 {x-28},2Z', '#fff', 3) + circ(x, -4, 12, '#5a3520') + dot(x, -4, 6) + f'<path d="M{x-29},0 Q{x},-30 {x+29},0" fill="none" stroke="#1d1518" stroke-width="7"/>' + dot(x + 4, -8, 3, '#fff')
    mouth = path('M-42,104 Q0,92 42,104 Q0,150 -42,104Z', '#a8433a', 3) + path('M-32,106 Q0,100 32,106 Q0,124 -32,106Z', '#fff', 2)
    if changed: eyes, mouth = rot(eyes, 0, -18, 180), rot(mouth, 0, 116, 180)
    b += eyes + path('M-6,10 Q-22,62 -16,66 Q0,78 16,66', 'none', 5, dk) + mouth
    return f'<g transform="translate({cx} {cy}) rotate({rt}) scale({s})">{b}</g>'
def bus(x, y, s=1, col=RED): return sc(rect(-50, -56, 100, 50, col, 8) + ''.join(rect(-42 + 22 * i, -48, 17, 18, SKY, 2) for i in range(4)) + circ(-28, -6, 11, BLACK) + circ(28, -6, 11, BLACK), x, y, s)
def key(x, y, ring=False, s=1):
    b = circ(0, 0, 20, STEEL) + circ(0, 0, 8, CREAM) + rect(18, -7, 70, 14, STEEL, 3) + rect(64, 6, 9, 16, STEEL, 1) + rect(79, 6, 9, 12, STEEL, 1)
    if ring: b = f'<circle cx="-34" cy="0" r="30" fill="none" stroke="{INK}" stroke-width="17"/><circle cx="-34" cy="0" r="30" fill="none" stroke="{RED}" stroke-width="10"/>' + b
    return sc(b, x, y, s)
def player(x, y, shirt, s=1): return sc(circ(0, -58, 17, SK[0]) + path('M-17,-62 C-16,-86 16,-86 17,-62 Q0,-72 -17,-62Z', '#2a2024', 3) + rect(-20, -40, 40, 50, shirt, 10) + thin(-10, 12, -14, 48, INK, 9) + thin(10, 12, 14, 48, INK, 9) + thin(-20, -28, -38, -8, INK, 8) + thin(20, -28, 38, -8, INK, 8), x, y, s)
def gorilla(x, y, s=1): return sc(rect(-26, 40, 20, 46, '#3a3a42', 9) + rect(6, 40, 20, 46, '#3a3a42', 9) + el(0, 0, 46, 56, '#3a3a42') + path('M-40,-26 Q-74,10 -20,12', '#3a3a42', 6) + path('M40,-26 Q74,10 20,12', '#3a3a42', 6) + circ(0, -62, 30, '#3a3a42') + el(0, -56, 19, 17, '#8b8b93') + dot(-7, -62, 3) + dot(7, -62, 3) + dot(0, -50, 3), x, y, s)
def ball(x, y, r=13): return circ(x, y, r, ORG)
def brain(x, y, s=1): return sc(path('M-100,20 C-120,-50 -60,-90 -10,-80 C50,-95 110,-50 100,10 C100,50 50,62 20,56 C10,80 -20,80 -24,58 C-70,70 -100,50 -100,20Z', PINK) + ''.join(path(d, 'none', 4) for d in ('M-70,-20 Q-40,-50 -20,-20 T30,-30', 'M-60,25 Q-30,0 0,25 T60,10', 'M40,-50 Q70,-30 60,-5')), x, y, s)
def eye(x, y, s=1): return sc(path('M-60,0 Q0,-56 60,0 Q0,56 -60,0Z', '#fff') + circ(0, 0, 25, '#7a4a2a') + dot(0, 0, 12), x, y, s)
def flower(x, y, s=1, uv=False):
    b = path('M0,60 L0,230', 'none', 10, '#4c8a35')
    for k in range(10):
        a = k * 36
        b += rot(f'<path class="o" d="M-24,-34 Q-34,-104 0,-132 Q34,-104 24,-34Z" fill="{"#eef0f6" if uv else YEL}"/>' + ('<path d="M-22,-36 Q-30,-70 -24,-84 L24,-84 Q30,-70 22,-36Z" fill="#4a4658"/>' if uv else ''), 0, 0, a)
    return sc(b + circ(0, 0, 40, '#23212e' if uv else '#e0a02a'), x, y, s)
def bee(x, y, s=1): return sc(el(-6, -24, 24, 14, '#eef6fb', -30) + el(14, -26, 24, 14, '#eef6fb', 20) + el(0, 0, 34, 20, YEL) + thin(-8, -18, -8, 18, INK, 8) + thin(8, -18, 8, 18, INK, 8) + circ(38, -2, 13, '#5b4630'), x, y, s)
def clock(x, y, r, m0=0, m1=60, t=''):
    return circ(x, y, r, '#fff') + ''.join(thin(x + (r - 12) * math.sin(k * math.pi / 6), y - (r - 12) * math.cos(k * math.pi / 6), x + (r - 4) * math.sin(k * math.pi / 6), y - (r - 4) * math.cos(k * math.pi / 6), INK, 3) for k in range(12)) + big(x, y + 9, t, 24)
def katori(x, y, s=1): return sc(path('M-60,0 Q-54,56 0,58 Q54,56 60,0Z', STEEL) + el(0, 0, 60, 14, '#e6e9ee'), x, y, s)
def scissors(x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">' + poly([(-8, 0), (10, -96), (16, -96), (8, 4)], STEEL) + poly([(8, 0), (-10, -96), (-16, -96), (-8, 4)], STEEL) + f'<circle cx="-22" cy="26" r="17" fill="none" stroke="{INK}" stroke-width="15"/><circle cx="-22" cy="26" r="17" fill="none" stroke="{RED}" stroke-width="8"/><circle cx="22" cy="26" r="17" fill="none" stroke="{INK}" stroke-width="15"/><circle cx="22" cy="26" r="17" fill="none" stroke="{RED}" stroke-width="8"/>' + circ(0, -2, 5, GREY) + '</g>'
def pen(x, y, s=1, r=0, col=BLACK): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">' + rect(-9, -100, 18, 100, col, 4) + poly([(-9, 0), (9, 0), (0, 24)], '#f3d9a8') + dot(0, 20, 4, col if col != '#fff' else GREY) + '</g>'
def ruler(x, y, w, h=34, n=10): return rect(x, y, w, h, YEL, 3) + ''.join(thin(x + w * i / n, y, x + w * i / n, y + (16 if i % 5 == 0 else 10), INK, 3) for i in range(1, n))
def scooter(x, y, s=1): return sc(rect(-16, 86, 32, 70, BLACK, 12) + path('M-58,-20 C-62,60 -40,110 0,112 C40,110 62,60 58,-20 C40,-50 -40,-50 -58,-20Z', BLUE) + thin(-96, -46, 96, -46, INK, 12) + rect(-104, -56, 34, 20, BLACK, 8) + rect(70, -56, 34, 20, BLACK, 8) + circ(-26, 2, 17, '#fff7c9') + circ(26, 2, 17, '#fff7c9') + path('M-24,54 Q0,70 24,54', 'none', 7), x, y, s)
def tap(x, y, s=1): return sc(rect(-60, -14, 120, 26, STEEL, 10) + circ(-52, -36, 22, STEEL) + circ(52, -36, 22, STEEL) + dot(-52, -36, 7) + dot(52, -36, 7) + path('M-16,10 L-16,58 Q-16,78 0,78 Q16,78 16,58 L16,10Z', STEEL), x, y, s)
def cupboard(x, y, s=1): return sc(rect(-90, -100, 180, 210, '#c48a4a', 6) + thin(0, -100, 0, 30, INK, 4) + rect(-76, 40, 152, 52, '#d9a05a', 4) + rect(-26, 58, 52, 14, '#6b4020', 7) + circ(-26, -28, 11, '#fff3d0') + circ(26, -28, 11, '#fff3d0'), x, y, s)
def head4(ti): return big(400, 52, ti, 32)

# ===== opening and summary
SENT = ['FINISHED FILES ARE THE', 'RESULT OF YEARS OF', 'SCIENTIFIC STUDY COMBINED', 'WITH THE EXPERIENCE', 'OF YEARS']
def sent(y0, size, st, mark=False):
    b = ''; n = 0
    for i, l in enumerate(SENT):
        s = ''
        for w in l.split(' '):
            c = RED if w == 'OF' else '#2479b8'
            s += (''.join(f'<tspan fill="{c}" font-weight="900" text-decoration="underline">F</tspan>' if ch == 'F' else ch for ch in w) if mark else w) + ' '
        b += f'<text x="400" y="{y0 + i * st}" text-anchor="middle" style="font:700 {size}px monospace;fill:{INK}">{s.strip()}</text>'
    return b
put('hook', rect(50, 60, 700, 380, '#fff', 14) + sent(140, 41, 64) + big(400, 522, 'How many F’s are there?', 40))
put('intro.0', rect(50, 50, 700, 380, '#fff', 14) + sent(130, 41, 64, True) + big(400, 490, '3 F’s that most people find', 32, '#2479b8') + big(400, 545, '3 F’s in the word OF', 32, RED))
# ===== cards
put('expl.0', f'<rect width="800" height="260" fill="{SKY}"/><rect y="250" width="800" height="350" fill="#b9d48a"/>' + poly([(370, 250), (402, 250), (560, 600), (60, 600)], '#9a9aa2') + dashed([(386, 262), (320, 600)], '#fff', 5) + bus(386, 262, .42) + thin(386, 190, 386, 228, INK, 3) + big(386, 178, 'a real bus, far away', 28)
    + f'<path d="M820,640 L690,480" stroke="{INK}" stroke-width="78" stroke-linecap="round"/><path d="M820,640 L690,480" stroke="{SK[0]}" stroke-width="70" stroke-linecap="round"/>' + el(660, 444, 56, 22, SK[0], -8) + bus(652, 434, .42) + circ(706, 424, 13, SK[0]) + big(650, 366, 'a toy bus', 28) + big(650, 396, 'in your hand', 28))
t = .258
put('expl.0.0', thin(100, 300, 770, 300 - 670 * t, '#e0a02a', 4) + thin(100, 300, 770, 300 + 670 * t, '#e0a02a', 4) + circ(290, 300, 47, RED) + circ(630, 300, 132, RED) + eye(90, 300, .95) + big(90, 390, 'your eye', 28) + big(290, 390, 'small ball,', 27) + big(290, 422, 'close by', 27) + big(630, 496, 'big ball, far away', 28) + big(400, 70, 'Both just fit between the same two lines of light', 29))
put('expl.1', rect(150, 40, 500, 520, '#fff', 8) + necker(240, 250, 220, 100, 8)); put('summary', necker(300, 250, 150, 64, 8) + box_low(50, 270, 110, 46) + box_up(590, 270, 110, 46) + ar(290, 330, 222, 330) + ar(526, 330, 580, 330) + big(400, 90, 'One drawing, two cubes', 38) + big(400, 510, 'Which one do you see?', 32))
put('expl.1.0', necker(312, 240, 140, 62, 7) + box_low(40, 240, 140, 62) + box_up(560, 240, 140, 62) + ar(302, 300, 256, 300) + ar(524, 300, 552, 300) + big(140, 440, 'seen from above', 28) + big(140, 474, 'lower square in front', 24) + big(660, 440, 'seen from below', 28) + big(660, 474, 'upper square in front', 24) + big(400, 440, 'only lines', 28) + big(400, 90, 'The same twelve lines fit two boxes', 32))
put('expl.2', vase(400, 27, 26))
put('expl.2.0', vase(400, 90, 20, w=9.5) + big(400, 62, 'the vase', 32) + ar(400, 74, 400, 130, RED) + big(272, 170, 'a face', 30, '#fff').replace(f'fill:#fff', 'fill:#fff;stroke:none') + big(528, 170, 'a face', 30, '#fff').replace('fill:#fff', 'fill:#fff;stroke:none') + ar(140, 322, 366, 308, RED) + big(8, 300, 'the edge', 26, a='start') + big(8, 332, 'that both', 26, a='start') + big(8, 364, 'share', 26, a='start'))
put('expl.2.1', vase(205, 100, 17, '#efe6d2', ORG) + vase(595, 100, 17, TEAL, '#efe6d2') + big(205, 505, 'the vase is the figure', 28) + big(595, 505, 'the faces are the figure', 28) + big(205, 542, 'the rest is the ground', 25) + big(595, 542, 'the vase is now a gap', 25) + big(400, 60, 'Same edges, and the brain puts one part in front', 28))
DR = 'M330,212 C270,176 150,128 82,128 C50,130 50,160 78,172 C150,196 240,232 312,262 C230,244 130,236 74,250 C46,260 52,290 82,294 C170,300 262,322 332,352 C352,400 352,470 318,566 L640,566 C596,500 606,440 648,392 C668,372 684,352 685,332 C685,322 680,317 670,315 C685,309 694,294 691,270 C682,196 606,150 510,146 C436,144 374,172 330,212Z'  # one head, after the 1892 drawing: bill or ears to the left, the rabbit's mouth on the right
put('expl.3', path(DR, '#fff', 7) + circ(506, 236, 21, BLACK) + dot(506, 229, 6, '#fff') + path('M670,315 C652,313 638,318 630,326', 'none', 6) + ''.join(thin(x, y, x + d, y + 14, GREY, 4) for x, y, d in ((380, 420, 4), (430, 470, 4), (500, 500, 4), (440, 380, 6), (560, 460, 2), (520, 400, 4), (400, 520, 2), (560, 180, 16), (420, 190, -14), (600, 236, 12), (150, 156, 26), (210, 180, 26), (140, 272, 28), (210, 276, 28))) + big(190, 480, 'one drawing,', 30) + big(190, 516, 'two animals', 30))
SCR = rect(60, 40, 680, 440, BLACK, 20) + rect(84, 64, 632, 392, '#d8e3c8', 4)
TEAM = ''.join(player(x, y, c, 1.25) for x, y, c in ((160, 190, '#fff'), (300, 160, BLACK), (560, 170, '#fff'), (650, 210, BLACK), (190, 370, BLACK), (600, 380, '#fff')))
put('expl.4', SCR + TEAM + ball(222, 170, 15) + ball(540, 380, 15) + gorilla(400, 290, 1.55) + big(400, 536, 'Count how often the white team passes the ball', 30))
items = [(96, 52, ball(96, 52, 26)), (96, 168, player(96, 176, '#fff', .72)), (96, 300, player(96, 308, BLACK, .72)), (96, 428, gorilla(96, 430, .5)), (96, 540, rect(56, 512, 80, 60, '#d5b48a', 2) + thin(56, 542, 136, 542, INK, 3) + thin(96, 512, 96, 542, INK, 3))]
put('expl.4.0', ''.join(b for _, _, b in items) + ''.join(ar(160, y, 282, 300 + (y - 300) * .12, '#e0a02a', 4) for _, y, _ in items) + eye(350, 300, 1) + big(350, 390, 'the eye', 26) + big(350, 420, 'gets it all', 26) + ar(424, 290, 500, 290) + big(600, 165, 'attention picks:', 28) + rect(506, 190, 250, 200, '#fff', 20) + ball(570, 290, 28) + player(676, 300, '#fff', 1.15) + big(630, 440, 'only this is dealt', 26) + big(630, 472, 'with in detail', 26))
CUP = lambda x, y, s=1, c=RED: sc(path('M-44,-50 L44,-50 L34,54 L-34,54Z', c) + el(0, -50, 44, 11, '#b8402a'), x, y, s)
put('expl.5', person(190, 220, TEAL, 'long', look=1) + table(430) + arm(810, 250, 590, 270, BLUE, SK[1]) + CUP(540, 270) + ''.join(path(f'M{500+i*34},430 Q{494+i*34},395 {500+i*34},360', 'none', 5, '#c0793a') for i in range(3)) + rect(330, 400, 90, 34, STEEL, 16) + big(560, 130, 'You see the cup move,', 29) + big(560, 166, 'so you know at once', 29))
def shelf(x, ck):
    b = rect(x, 130, 270, 330, '#f3e3c4', 6) + rect(x + 14, 330, 242, 16, '#a9794a', 2) + rect(x + 14, 430, 242, 16, '#a9794a', 2)
    b += rect(x + 30, 262, 20, 68, RED, 2) + rect(x + 52, 272, 20, 58, BLUE, 2) + rect(x + 74, 258, 20, 72, GREEN, 2) + path(f'M{x+150},330 l-22,-34 l44,0Z', '#c0603a') + ''.join(el(x + 150 + k * 16, 276 - abs(k) * -4, 9, 24, GREEN, k * 26) for k in (-1, 0, 1)) + CUP(x + 216, 298, .58, YEL) + rect(x + 36, 388, 80, 42, PINK, 6) + circ(x + 190, 404, 26, ORG)
    return b + (circ(x + 196, 196, 36, '#fff') + thin(x + 196, 196, x + 196, 174, INK, 4) + thin(x + 196, 196, x + 212, 204, INK, 4) if ck else '')
put('expl.5.0', shelf(20, True) + rect(310, 190, 180, 210, '#b6b6bc', 4) + shelf(510, False) + big(155, 510, 'first', 30) + big(400, 510, 'a moment of grey', 26) + big(645, 510, 'then', 30) + big(400, 70, 'Which thing has gone?', 34))
def panel(x, b): return rect(x, 90, 246, 400, '#e3efd8', 8) + b
W1 = lambda x: person(x, 250, RED, 'long', SK[2], 1, s=.72, h=270)
MAP = lambda x, y: rect(x, y, 60, 44, '#fff', 3) + path(f'M{x+8},{y+34} L{x+24},{y+14} L{x+50},{y+28}', 'none', 3, RED)
put('expl.6', panel(14, W1(80) + person(196, 236, BLUE, 'short', SK[0], -1, s=.72, h=290) + MAP(112, 330)) + panel(277, person(330, 250, GREEN, 'short', SK[1], 1, s=.66, h=290) + person(480, 250, YEL, 'short', SK[0], 1, s=.66, h=290) + rect(296, 190, 206, 270, '#b0743c', 4) + rect(318, 214, 70, 220, '#c98a4c', 3) + rect(410, 214, 70, 220, '#c98a4c', 3)) + panel(540, W1(606) + person(722, 206, GREEN, 'short', SK[1], -1, s=.72, h=330, hc='#6b4a2a') + MAP(638, 330)) + big(137, 532, 'he asks the way', 26) + big(400, 532, 'a door comes past', 26) + big(663, 532, 'another man', 26) + big(400, 56, 'Did she notice?', 32))
put('expl.7', rect(130, 90, 540, 420, '#fff', 12) + ''.join(f'<text x="400" y="{190+i*105}" text-anchor="middle" style="font:700 66px sans-serif;fill:{INK}">{l}</text>' for i, l in enumerate(('PARIS', 'IN THE', 'THE SPRING'))) + big(400, 480, 'Read it aloud, once', 26))
words = [('PARIS', 110), ('IN', 225), ('THE', 330), ('THE', 455), ('SPRING', 640)]
put('expl.7.0', rect(20, 220, 760, 120, '#fff', 8) + ''.join(f'<text x="{x}" y="298" text-anchor="middle" style="font:700 50px sans-serif;fill:{INK}">{w}</text>' for w, x in words) + ''.join(path(f'M{a},208 Q{(a+b)/2},{208-(b-a)*.42} {b},208', 'none', 5, TEAL) for a, b in ((110, 330), (330, 640))) + ''.join(dot(x, 208, 12, TEAL) for x in (110, 330, 640)) + big(400, 60, 'Dots: the eyes rest. Curves: the eyes jump.', 30, TEAL) + ar(455, 420, 455, 352, RED) + big(455, 456, 'no stop here', 30, RED))
put('expl.7.1', person(170, 330, TEAL, 'long', look=1, h=240) + think(250, 130, 170, 82, ((206, 244, 9), (222, 222, 13))) + key(232, 130, True, 1.15) + rect(440, 400, 340, 20, '#a9794a', 2) + key(520, 378, False, 1) + rect(640, 318, 30, 82, BLUE, 3) + rect(674, 330, 30, 70, GREEN, 3) + CUP(742, 368, .58, '#f2e3c0') + ar(560, 300, 560, 346, RED) + big(560, 282, 'here', 30, RED) + big(590, 130, 'in her mind: a red ring', 29))
dots = ''.join(circ(70 + i * 52, 160 + j * 82, 14, INK) for i in range(6) for j in range(4)) + ''.join(circ(480 + i * 52, 150 + j * 52, 14, ORG if i % 2 == 0 else BLUE) for i in range(6) for j in range(6))
put('expl.9', rect(30, 110, 340, 342, '#fff', 8) + rect(440, 110, 340, 342, '#fff', 8) + dots + big(200, 505, 'closer together', 28) + big(200, 540, 'from side to side', 28) + big(610, 505, 'the same colour', 28) + big(610, 540, 'from top to bottom', 28) + big(400, 64, 'What do you see, rows or columns?', 33))
CAT = el(430, 360, 150, 92, ORG) + path('M560,400 Q680,420 660,300 Q650,270 630,290 Q650,370 556,350Z', ORG) + circ(300, 290, 76, ORG) + poly([(238, 250), (236, 172), (288, 216)], ORG) + poly([(312, 216), (362, 172), (362, 250)], ORG) + dot(274, 284, 9) + dot(326, 284, 9) + poly([(292, 306), (308, 306), (300, 316)], PINK) + path('M300,316 Q286,332 272,322 M300,316 Q314,332 328,322', 'none', 4) + ''.join(thin(x, 250 + k, x + 10, 290 + k, '#b5651d', 9) for x, k in ((400, 30), (450, 26), (500, 32))) + rect(330, 420, 34, 60, ORG, 12) + rect(500, 420, 34, 60, ORG, 12)
put('expl.9.0', rect(-10, 470, 820, 140, '#c9b17a', 0) + CAT + ''.join(rect(x, 90, 26, 400, '#55606e', 4) for x in range(60, 800, 92)) + rect(-10, 110, 820, 24, '#55606e', 2) + rect(-10, 452, 820, 24, '#55606e', 2) + big(400, 560, 'You see strips of a cat, and still one cat', 30))
for k in ('expl.9.1', 'term.11'): put(k, ghost(400, 352, 400, 92), '#ffffff')
put('expl.10', face(210, 260, 1.05) + face(590, 300, 1.05, rt=180) + big(210, 560, 'the right way up', 30) + big(590, 560, 'upside down', 30))
put('expl.10.0', scooter(150, 280, 1.05) + tap(405, 280, 1.15) + circ(645, 290, 108, '#eccb92') + ''.join(el(x, y, a, b, '#8a5a2c') for x, y, a, b in ((610, 262, 17, 20), (680, 260, 19, 17), (646, 336, 36, 11))) + big(150, 500, 'a scooter', 28) + big(405, 500, 'a tap', 28) + big(645, 500, 'a burnt chapati', 28) + big(400, 84, 'None of these has a face', 33))
put('expl.11', face(210, 300, 1.1, rt=180) + face(590, 300, 1.1, True, 180) + big(400, 572, 'Look first. Then turn your phone upside down.', 30))
def moth(x, y, s, over):
    O = 'M0,-120 L132,110 L-132,110Z'; cid = f'm{int(x)}'
    pat = [(-92, 92, 44, 26, 30), (88, 96, 46, 24, -30), (-42, -18, 34, 20, 60), (46, -8, 36, 20, -58), (0, 112, 38, 22, 0), (4, -102, 24, 20, 0)] if over else [(-54, 74, 34, 17, 20), (52, 74, 34, 17, -20), (-22, 20, 24, 15, 40), (24, 22, 24, 15, -40), (0, 60, 22, 14, 0), (0, -40, 16, 20, 0)]
    return f'<g transform="translate({x} {y}) scale({s})"><clipPath id="{cid}"><path d="{O}"/></clipPath><path d="{O}" fill="#b39a78"/><g clip-path="url(#{cid})">' + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{e}" fill="#55402c" transform="rotate({r} {a} {b})"/>' for a, b, c, e, r in pat) + '</g></g>'
BARK = lambda x, w: f'<clipPath id="b{x}"><rect x="{x}" y="100" width="{w}" height="380"/></clipPath><g clip-path="url(#b{x})"><rect x="{x}" y="100" width="{w}" height="380" fill="#a38a68"/>' + ''.join(f'<ellipse cx="{x+(i*97)%w}" cy="{100+(i*61)%380}" rx="{16+i%4*7}" ry="{34+i%5*9}" fill="{"#55402c" if i%3 else "#8a7050"}" transform="rotate({(i*37)%40-20} {x+(i*97)%w} {100+(i*61)%380})"/>' for i in range(34) if not (110 < (i * 97) % w < w - 110 and 90 < (i * 61) % 380 < 290)) + '</g>' + f'<rect x="{x}" y="100" width="{w}" height="380" fill="none" stroke="{INK}" stroke-width="4"/>'
put('expl.12.0', BARK(20, 370) + moth(205, 290, 1, False) + BARK(410, 370) + moth(595, 290, 1, True) + big(205, 525, 'dark patches inside,', 27) + big(205, 558, 'the edge shows', 27) + big(595, 525, 'dark patches run over', 27) + big(595, 558, 'the edge and break it up', 27) + big(400, 62, 'Two paper moths on bark', 33))
put('expl.14', rect(20, 20, 370, 480, '#eaf4dc', 12) + rect(410, 20, 370, 480, '#a9c4a0', 12) + flower(205, 190, 1.05) + flower(560, 250, 1, True) + bee(470, 440, 1.1) + thin(648, 112, 596, 146, INK, 4) + big(690, 68, 'light tips:', 24) + big(690, 98, 'send it back', 24) + thin(700, 388, 584, 276, INK, 4) + big(690, 414, 'dark middle:', 24) + big(690, 444, 'soaks it up', 24) + big(205, 545, 'for you', 31) + big(595, 545, 'for a honeybee', 31) + big(595, 580, 'the light here is ultraviolet', 24))
DOG = lambda x, y, s=1: sc(rect(-70, -20, 120, 56, '#b5793f', 24) + ''.join(rect(a, 24, 16, 46, '#b5793f', 6) for a in (-64, -38, 14, 34)) + path('M-68,-10 Q-104,-40 -96,-66', 'none', 11, '#b5793f') + path('M40,0 Q66,10 86,36 Q108,52 92,62 Q64,62 50,40Z', '#b5793f') + el(56, 14, 12, 24, '#7a4a22', 30) + dot(74, 32, 4) + circ(100, 56, 7, BLACK), x, y, s)
BAT = lambda x, y, s=1: sc(path('M0,-10 Q-40,-60 -110,-40 Q-96,-10 -100,20 Q-70,0 -56,24 Q-30,4 0,26 Q30,4 56,24 Q70,0 100,20 Q96,-10 110,-40 Q40,-60 0,-10Z', '#5a4a52') + el(0, 4, 18, 28, '#7a6670') + poly([(-16, -18), (-12, -46), (-2, -24)], '#7a6670') + poly([(16, -18), (12, -46), (2, -24)], '#7a6670') + dot(-6, -10, 3) + dot(6, -10, 3), x, y, s)
def snake(x, y, s=1): return sc(f'<path d="M-90,50 Q-60,0 -20,40 T40,10 Q60,-10 84,-20" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M-90,50 Q-60,0 -20,40 T40,10 Q60,-10 84,-20" fill="none" stroke="#6fa84a" stroke-width="26" stroke-linecap="round"/>' + el(98, -28, 32, 21, '#6fa84a', -14) + dot(108, -36, 5) + circ(120, -28, 4.5, RED), x, y, s)
def mouse(x, y, s=1): return sc(el(0, 0, 44, 32, RED, 0, 'opacity=".25"').replace('class="o"', '') + el(4, 2, 28, 17, '#9a8f8a') + circ(-20, -10, 9, '#c9a8a0') + dot(-20, 2, 3) + path('M30,6 Q50,16 56,0', 'none', 4), x, y, s)
def quad(items):
    b = ''
    for i, (bg, pic, t) in enumerate(items): x, y = 20 + (i % 2) * 390, 16 + (i // 2) * 292; b += rect(x, y, 370, 276, bg, 12) + pic + big(x + 185, y + 256, t, 26, '#fff' if bg in ('#3f4a6b', '#2f3648') else INK)
    return b
put('expl.14.0', quad([('#f4ecd6', DOG(140, 110, 1) + ''.join(path(f'M{258+k*30},{190-k*6} q-14,-20 0,-40 q14,-20 0,-40', 'none', 6, '#c98a3a') for k in range(3)), 'a dog: old smells'), ('#3f4a6b', BAT(520, 110, .95) + ''.join(path(f'M{600+k*26},{86-k*10} Q{622+k*26},118 {600+k*26},{150+k*10}', 'none', 5, '#ffe9a8') for k in range(3)) + sc(el(-12, -8, 16, 10, '#d8c8a8', -30) + el(12, -8, 16, 10, '#d8c8a8', 30) + el(0, 0, 6, 14, '#a08a68'), 726, 118), 'a bat: echoes'), ('#2f3648', snake(150, 410, .95) + mouse(326, 400, 1), 'a pit viper: warmth'), ('#a9c4a0', flower(530, 400, .58, True) + bee(660, 390, 1.1), 'a bee: ultraviolet')]))
def blot(x, y, s=1, c=TEAL):
    h = 'M0,-70 C30,-110 70,-90 74,-50 C130,-90 150,-20 104,0 C150,30 110,80 70,56 C60,100 20,96 0,60Z'
    return sc(f'<path d="{h}" fill="{c}"/><g transform="scale(-1 1)"><path d="{h}" fill="{c}"/></g>' + ''.join(dot(k * 62, -20, 15, RED) + dot(k * 46, 40, 10, YEL) for k in (-1, 1)) + dashed([(0, -130), (0, 130)], GREY, 3), x, y, s)
put('expl.16', rect(250, 160, 300, 270, '#fff', 4) + blot(400, 296, 1) + bubble(24, 40, 220, 76, 'a butterfly!', 300, 170, 28) + bubble(556, 40, 220, 76, 'a crab!', 500, 170, 28) + f'<path class="o" d="M130,484 L300,420 L170,484Z" fill="#fff"/><path class="o" d="M630,484 L500,420 L670,484Z" fill="#fff"/>' + rect(16, 480, 300, 76, '#fff', 22) + rect(500, 480, 270, 76, '#fff', 22) + big(166, 528, 'two people bowing!', 27) + big(635, 528, 'a pumpkin!', 28))
COIL = 'M-120,60 Q-150,-10 -60,-10 Q40,-10 20,40 Q0,76 -50,50 Q-90,20 -20,-30 Q50,-76 130,-30'
def coil(x, y, col, w=26, band=None): return f'<g transform="translate({x} {y})"><path d="{COIL}" fill="none" stroke="{INK}" stroke-width="{w+8}" stroke-linecap="round"/><path d="{COIL}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + (f'<path d="{COIL}" fill="none" stroke="{band}" stroke-width="{w}" stroke-dasharray="5 13"/>' if band else '') + '</g>'
LAMP = lambda x, y: poly([(x - 90, y + 190), (x + 90, y + 190), (x, y - 20)], '#fff1b0').replace('class="o"', 'opacity=".0"') + rect(x - 26, y - 30, 52, 62, '#fff4b8', 8) + rect(x - 34, y + 30, 68, 16, '#8a5a2c', 4) + rect(x - 30, y - 44, 60, 16, '#8a5a2c', 4) + path(f'M{x-22},{y-44} Q{x},{y-88} {x+22},{y-44}', 'none', 5) + path(f'M{x},{y+18} Q{x-14},{y+2} {x},{y-16} Q{x+14},{y+2} {x},{y+18}Z', ORG, 3)
put('expl.16.0', rect(20, 90, 370, 400, '#4a4a63', 8) + rect(22, 330, 366, 158, '#5c5668', 0) + coil(205, 340, '#3a3646', 28) + rect(410, 90, 370, 400, '#f9e7b4', 8) + rect(412, 330, 366, 158, '#dcb878', 0) + coil(580, 360, '#d8b06a', 28, '#a97a3a') + LAMP(700, 210) + big(205, 535, 'in the evening: a snake?', 28) + big(595, 535, 'with a lamp: a rope', 28) + big(400, 58, 'The same thing on the same path', 32))
def dress(x, y, s, cl, la): return sc(path('M-44,-120 L-20,-120 Q0,-100 20,-120 L44,-120 L54,-40 L96,130 L-96,130 L-54,-40Z', cl) + ''.join(f'<path d="M{-a},{y0} L{a},{y0} L{a2},{y0+17} L{-a2},{y0+17}Z" fill="{la}"/>' for y0, a, a2 in ((-84, 47, 49), (-36, 54, 59), (16, 67, 71), (62, 79, 83), (108, 90, 94))), x, y, s)
put('expl.17', person(150, 300, GREEN, 'bun', SK[1], 1, h=260) + person(650, 300, ORG, 'short', SK[2], -1, h=260) + rect(320, 230, 160, 290, BLACK, 18) + rect(334, 254, 132, 236, '#efe6d2', 4) + dress(400, 372, .62, '#9fb2d8', '#85694a') + arm(212, 420, 322, 440, GREEN, SK[1]) + arm(588, 420, 478, 440, ORG, SK[2]) + bubble(30, 50, 280, 110, '', 160, 226, 28, ['White', 'and gold!']) + bubble(490, 50, 280, 110, '', 640, 226, 28, ['Blue', 'and black!']))
put('expl.17.0', rect(14, 120, 236, 330, '#d6e4f5', 8) + rect(550, 120, 236, 330, '#fbe3a0', 8) + rect(284, 120, 232, 330, '#fff', 8) + dress(132, 290, 1, '#fbf7ee', '#d1a034') + dress(400, 290, 1, '#9fb2d8', '#85694a') + dress(668, 290, 1, '#2f4fa8', '#1d1b22') + ar(284, 290, 244, 290) + ar(516, 290, 556, 290) + big(400, 496, 'in the photo:', 26) + big(400, 528, 'pale blue and brown', 24) + big(132, 496, 'bluish light', 26) + big(132, 528, 'taken away', 26) + big(668, 496, 'yellowish light', 26) + big(668, 528, 'taken away', 26) + big(400, 72, 'One photo, two guesses about the light', 32))
put('expl.19', rect(20, 90, 370, 460, '#eef2f5', 10) + rect(410, 90, 370, 460, '#eaf4dc', 10) + clock(100, 200, 62, t='1 min') + clock(490, 200, 62, t='1 min') + rect(150, 440, 220, 24, '#a9794a', 4) + thin(170, 464, 170, 530, INK, 10) + thin(350, 464, 350, 530, INK, 10) + person(260, 270, TEAL, 'long', mouth='flat', s=.9, h=110) + person(640, 250, TEAL, 'long', s=.9, h=120) + rect(440, 440, 320, 24, '#a9794a', 4) + arm(600, 360, 540, 424, TEAL, SK[0]) + arm(686, 360, 720, 424, TEAL, SK[0]) + ''.join(circ(580 + i * 24, 426, 11, c) for i, c in enumerate((RED, YEL, GREEN, BLUE, ORG))) + big(205, 590, 'waiting', 28) + big(595, 590, 'busy with beads', 28) + big(400, 66, 'The clock counts the same minute for both', 31))
def tick(x, y): return path(f'M{x-14},{y} L{x-3},{y+12} L{x+18},{y-14}', 'none', 8, GREEN)
put('expl.20', rect(30, 90, 480, 400, '#eaf4dc', 12) + big(270, 136, 'stays the same', 30) + necker(80, 230, 74, 32, 5) + big(150, 350, 'the drawing', 25) + ruler(290, 230, 180) + big(380, 350, 'the distance', 25) + phone(110, 366, '60 s', .62) + big(222, 430, 'the time', 25) + rect(318, 384, 130, 58, '#fff', 18) + big(383, 421, '“Look...”', 24) + big(383, 474, 'the words', 25) + rect(540, 90, 230, 400, '#fbe0c8', 12) + big(655, 136, 'changes', 30) + rect(560, 190, 190, 90, '#fff', 10) + big(655, 244, 'just looking', 27) + big(655, 324, 'or', 27) + rect(560, 350, 190, 90, '#fff', 10) + big(655, 404, 'trying hard', 27) + big(400, 550, 'Only one thing changes', 33))
def row(y, a, b, c1, c2, n): return person(80, y, c1, 'short', s=.62, h=70) + person(170, y, c2, 'long', SK[1], s=.62, h=70) + rect(250, y - 34, 220, 90, '#fff', 12) + big(360, y + 20, a, 28) + ar(480, y + 10, 540, y + 10) + rect(552, y - 34, 220, 90, '#fff', 12) + big(662, y + 20, b, 28)
put('expl.20.0', big(360, 90, 'first', 30) + big(662, 90, 'then', 30) + row(190, 'just looking', 'trying', BLUE, GREEN, 1) + row(400, 'trying', 'just looking', ORG, RED, 2) + big(400, 556, 'Half of the people start with the other part', 29))
# ===== flashcards
put('term.0', person(140, 280, TEAL, 'bun', look=1, h=260) + person(470, 230, ORG, 'long', SK[2], -1, h=300) + ''.join(ar(410, 230 + k * 20, 206, 276 + k * 10, '#e0a02a', 4) for k in (-1, 0, 1)) + big(310, 190, 'light', 27) + rect(566, 60, 220, 250, '#fff', 20) + brain(676, 150, .85) + sc(person(0, 0, ORG, 'long', SK[2], h=40), 676, 140, .5) + big(676, 262, 'in her brain:', 25) + big(676, 292, 'my friend!', 25))
put('term.1', vase(400, 130, 14, w=9) + ar(266, 280, 210, 280) + ar(534, 280, 590, 280) + half(120, 150, 12, -1, 0, ORG) + f'<path class="o" d="M{120+4.5*12},150{smooth(side(120, 150, 12, 1))} L{120-4.5*12},{150+21*12}{smooth(side(120, 150, 12, -1)[::-1])}Z" fill="{ORG}"/>' + half(690, 150, 12, -1, 8, TEAL) + half(690, 150, 12, 1, 8, TEAL) + big(120, 460, 'a vase', 30) + big(690, 460, 'two faces', 30) + big(400, 480, 'one drawing', 30) + big(400, 70, 'Two readings of one drawing', 33))
DUCK = lambda x, y, s=1: sc(path('M-80,0 Q-96,-40 -70,-30 Q-30,-10 10,-16 Q20,-60 54,-62 Q90,-60 84,-26 Q80,0 70,20 Q40,62 -20,58 Q-70,50 -80,0Z', '#fff') + poly([(84, -42), (122, -34), (84, -22)], ORG) + dot(64, -42, 5) + path('M-40,8 Q-10,40 30,14', 'none', 5), x, y, s)
put('term.2', big(400, 90, '“I saw her duck.”', 46) + rect(30, 150, 355, 340, '#e3f2fa', 12) + rect(415, 150, 355, 340, '#f6ead0', 12) + f'<rect x="32" y="380" width="351" height="108" fill="{BLUE}" opacity=".5"/>' + DUCK(200, 340, 1.2) + f'<rect x="417" y="440" width="351" height="48" fill="{WOOD}"/>' + ''.join(thin(a, b, c, e, INK, 30) + thin(a, b, c, e, f, 22) for a, b, c, e, f in ((540, 440, 560, 380, '#3b4a78'), (560, 380, 520, 340, '#3b4a78'), (520, 336, 590, 290, TEAL), (590, 300, 640, 340, SK[0]))) + circ(640, 290, 34, SK[0]) + path('M606,286 C604,244 672,240 674,284 Q640,268 606,286Z', '#2a2024') + dot(654, 294, 5) + circ(700, 190, 16, RED) + path('M640,176 L676,184 M630,200 L674,198', 'none', 4) + big(208, 540, 'her pet bird', 30) + big(592, 540, 'she bends down quickly', 28))
put('term.5', sc(SCR + TEAM + ball(222, 170, 15) + ball(540, 380, 15) + gorilla(400, 290, 1.55), 80, 0, .8) + eye(400, 510, .95) + dashed([(372, 474), (270, 160)], RED, 5) + big(180, 520, 'eyes on the ball', 28, RED) + big(620, 520, 'gorilla not noticed', 28))
put('term.10', vase(205, 110, 17, '#efe6d2', ORG) + vase(595, 110, 17, TEAL, '#efe6d2') + big(205, 72, 'figure: the vase', 29) + big(595, 72, 'figure: the faces', 29) + big(205, 515, 'ground: the sides', 29) + big(595, 515, 'ground: the middle', 29))
put('term.12', scooter(400, 250, 1.9) + big(400, 585, 'Two lights and a line, and you see a face', 29))
# ===== the things you need
def things(title, L):
    b = head4(title); n = len(L); c = 4 if n > 6 else 3
    for i, (pic, t) in enumerate(L): x, y = 800 / c * (i % c + .5), 180 + 250 * (i // c); b += f'<g transform="translate({x} {y})">{pic}</g>' + big(x, y + 122, t, 25)
    return b
TRAY = rect(-95, -60, 190, 120, STEEL, 18) + rect(-80, -46, 160, 92, '#e9edf2', 10)
put('flow.e2', things('The Blink Tray', [(TRAY, 'a tray'), (sc(CUP(0, 0), 0, 0, 1), 'a big red cup'), (circ(0, 0, 24, '#fff') + dot(-7, 0, 4) + dot(7, 0, 4), 'a small button'), (rect(-76, -40, 30, 70, BLUE, 4) + rect(-34, -34, 46, 26, PINK, 4) + f'<circle cx="52" cy="-12" r="24" fill="none" stroke="{GREEN}" stroke-width="10"/>' + el(-14, 34, 42, 16, STEEL) + dot(52, 40, 12, ORG), 'eight small things'), (rect(-90, -64, 180, 128, '#c99a5a', 4), 'a big card'), (sheet(-50, -62, 84, 120) + pen(62, 24, .9, 10, YEL), 'paper and a pencil')]))
PH = lambda ch=False: rect(-66, -84, 132, 168, '#cfe3ee', 4) + '<clipPath id="ph"><rect x="-64" y="-82" width="128" height="164"/></clipPath><g clip-path="url(#ph)">' + face(0, -4, .5, ch) + '</g>'
put('flow.e3', things('Upside-Down Faces', [(PH(), 'a photo'), (PH(), 'the same photo again'), (rect(-70, -76, 124, 150, '#c99a5a', 4) + rect(-54, -60, 124, 150, '#d9ad6e', 4), 'two pieces of card'), (scissors(0, 26, .9), 'scissors (grown-up)'), (rect(-20, -50, 40, 90, BLUE, 6) + rect(-15, -78, 30, 30, '#fff', 4), 'a glue stick'), (phone(-85, -75, '3 s', .95) + pen(50, 30, .9, 10, YEL), 'stopwatch, pencil')]))
# ===== steps
put('setup.e1.0', sheet(70, 70, 400, 400) + necker(150, 220, 160, 64, 7) + rect(530, 130, 220, 280, '#fff', 12) + big(640, 176, 'my guess', 28) + big(640, 318, '?', 110, RED) + big(640, 390, 'flips', 28) + big(400, 540, 'How often will it flip in one minute?', 32))
k = 38
put('setup.e1.1', sheet(14, 110, 376, 350) + sheet(410, 110, 376, 350) + ''.join(f'<rect x="{x}" y="{y}" width="{5*k}" height="{5*k}" fill="none" stroke="{BLACK}" stroke-width="6"/>' for x, y in ((30, 230), (30 + 2 * k, 230 - 2 * k))) + big(125, 450, '5 cm', 26) + ar(224, 400, 300, 400, RED, 4) + big(292, 440, '2 cm right', 23, RED) + ar(324, 384, 324, 312, RED, 4) + big(342, 298, '2 cm up', 23, RED)
    + necker(456, 230, 5 * k, 2 * k, 6) + ''.join(thin(a, b, a + 2 * k, b - 2 * k, RED, 8) for a, b in ((456, 230), (456 + 5 * k, 230), (456 + 5 * k, 230 + 5 * k), (456, 230 + 5 * k))) + big(200, 76, '1. two squares', 31) + big(600, 76, '2. join the corners', 31) + big(400, 530, 'Then go over all twelve lines with a black pen', 30))
CUBE = lambda x, y, s=1: sc(sheet(0, 0, 150, 150) + necker(28, 54, 64, 28, 5), x, y, s)
def testers(p, q, extra=''): return p + q + table(440) + rot(CUBE(330, 330, 1), 405, 405, 0) + phone(640, 400, '60 s', .8) + sheet(520, 430, 96, 120) + big(568, 470, 'flips', 24) + extra
GIRL = lambda m='smile', l=1: person(150, 240, ORG, 'bun', SK[0], l, m, h=230)
MAN = lambda l=0: person(660, 220, BLUE, 'short', SK[1], l, h=250)
put('setup.e1.2', testers(GIRL('o'), MAN(-1), bubble(230, 70, 170, 84, '“Flip!”', 214, 226, 32)))
put('setup.e1.3', testers(GIRL('flat'), MAN(-1), think(300, 120, 110, 84, ((204, 186, 8), (222, 170, 12))) + box_low(252, 108, 70, 30)))
put('setup.e1.4', testers(person(150, 220, BLUE, 'short', SK[1], 1, h=250), person(660, 250, ORG, 'bun', SK[0], -1, h=230), bubble(440, 60, 200, 84, 'Ready? Go!', 630, 200, 28)))
def axes(x0, x1, y0, y1): return thin(x0, y0, x0, y1, INK, 5) + thin(x0, y1, x1, y1, INK, 5)
def emptybar(x, w, h, y, c): return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" opacity=".25"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>'
put('setup.e1.5', sheet(60, 90, 680, 440) + axes(130, 710, 120, 440) + ''.join(emptybar(160 + i * 190, 64, 180, 440, TEAL) + emptybar(232 + i * 190, 64, 180, 440, ORG) + big(228 + i * 190, 480, f'person {i+1}', 26) for i in range(3)) + big(290, 64, 'just looking', 28, TEAL) + big(520, 64, 'trying', 28, '#c2600c') + rot(big(0, 0, 'flips in a minute', 25), 0, 0, 0).replace('<g transform="rotate(0 0 0)">', '<g transform="translate(104 290) rotate(-90)">'))
BITS = lambda: rect(120, 20, 50, 20, BLUE, 4) + circ(60, 60, 16, GREEN) + rect(250, 24, 20, 54, YEL, 4) + el(70, 110, 30, 11, STEEL)
put('setup.e2.2', person(170, 170, GREEN, 'short', SK[1], 1, h=180) + table(330) + rect(260, 410, 420, 150, STEEL, 26) + rect(284, 428, 372, 114, '#e9edf2', 12) + rect(310, 444, 64, 22, BLUE, 4) + circ(330, 510, 17, GREEN) + rect(576, 440, 22, 58, YEL, 4) + el(420, 518, 34, 12, STEEL) + circ(632, 520, 12, '#fff') + arm(820, 200, 560, 290, ORG, SK[0]) + CUP(500, 300) + ar(480, 440, 480, 376, RED) + big(480, 130, 'No card: just take the cup away', 29))
DOTS = lambda: f'<rect x="-52" y="-32" width="104" height="36" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="9 7"/><rect x="-30" y="42" width="60" height="28" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="9 7"/>'
put('setup.e3.0', sc(PH(), 210, 290, 2.1) + sc(PH() + DOTS(), 590, 290, 2.1) + big(210, 76, 'stays as it is', 30) + big(590, 76, 'will be changed', 30) + big(400, 540, 'The dotted pieces will be cut out and turned', 30))
# a2: vase or faces
put('setup.a2.0', rect(50, 90, 210, 290, BLACK, 4) + rect(300, 90, 210, 290, '#fff', 4) + pen(600, 220, 1.3, 0, '#fff') + scissors(700, 210, 1.1) + ruler(300, 440, 300) + rect(660, 400, 50, 110, BLUE, 6) + rect(667, 366, 36, 36, '#fff', 4) + big(155, 420, 'black paper', 27) + big(405, 420, 'white paper', 27) + big(600, 300, 'white pencil', 24) + big(700, 340, 'grown-up', 24) + big(450, 510, 'ruler', 27) + big(685, 545, 'glue', 27))
K = 23.6
P2 = [(210 + x * K, 62 + y * K) for y, x in PROF]
NAMES = {8: 'nose', 10: 'upper lip', 12: 'lower lip', 15: 'chin'}
b = rect(210, 62, 14.8 * K, 21 * K, BLACK, 0) + thin(210, 62, 210, 62 + 21 * K, RED, 9) + f'<path d="M{P2[0][0]},{P2[0][1]}{smooth(P2)}" fill="none" stroke="#fff" stroke-width="4"/>' + ''.join(dot(x, y, 7, YEL) for x, y in P2)
b += big(196, 300, 'the fold', 27, RED, 'end') + big(385, 42, 'centimetres from the top, and from the fold', 25)
for (y, x), (px, py) in zip(PROF, P2):
    ly = py + (10 if 0 < y < 21 else 24 if y == 0 else -8); f = lambda v: str(int(v)) + ('½' if v % 1 else '') if v >= 1 else '0'
    lx = 332
    b += f'<text x="{lx}" y="{ly}" style="font:700 23px sans-serif;fill:#fff">{f(y)} down, {f(x)} across</text>' + (big(575, ly, NAMES[y], 25, a='start') if y in NAMES else '')
put('setup.a2.1', b)
MINI = lambda x, y, s: sc(rect(-130, -130, 260, 260, '#fff', 3) + vase(0, -126, 12, w=10), x, y, s)
put('setup.a2.2', person(170, 250, ORG, 'bun', look=1, h=340) + person(660, 240, GREEN, 'short', SK[1], -1, h=350) + MINI(410, 380, .9) + arm(232, 400, 300, 440, ORG, SK[0]) + bubble(210, 50, 330, 84, 'What do you see first?', 220, 214, 27))
# a3: three circles
def tri(cx, cy, L): h = L * .866; return [(cx - L / 2, cy + h / 2), (cx + L / 2, cy + h / 2), (cx, cy - h / 2)]
def stage(cx, n):
    L, r = 140, 38; P = tri(cx, 290, L); b = sheet(cx - 122, 150, 244, 290)
    if n == 1: b += dashed([P[0], P[1]], GREY, 3) + dashed([(cx, P[0][1]), P[2]], GREY, 3) + big(cx, P[0][1] + 42, '11 cm', 25) + big(cx + 8, 300, '9½ cm', 24, a='start')
    if n == 2: b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GREY}" stroke-width="4"/>' for x, y in P) + ''.join(thin(P[i][0], P[i][1], P[i][0] + (P[j][0] - P[i][0]) * r / L, P[i][1] + (P[j][1] - P[i][1]) * r / L, GREY, 4) for i in range(3) for j in range(3) if i != j)
    if n < 3: return b + ''.join(dot(x, y, 7, RED) for x, y in P)
    return b + pac(P[0][0], P[0][1], r, -30) + f'<circle cx="{P[1][0]}" cy="{P[1][1]}" r="{r}" fill="none" stroke="{GREY}" stroke-width="4"/>' + ''.join(thin(P[i][0], P[i][1], P[i][0] + (P[j][0] - P[i][0]) * r / L, P[i][1] + (P[j][1] - P[i][1]) * r / L, GREY, 4) for i in (1, 2) for j in range(3) if i != j) + f'<circle cx="{P[2][0]}" cy="{P[2][1]}" r="{r}" fill="none" stroke="{GREY}" stroke-width="4"/>' + pen(P[0][0] - 24, P[0][1] - 34, .6, 20)
put('setup.a3.0', stage(137, 1) + stage(400, 2) + stage(663, 3) + big(137, 110, '1. three dots', 28) + big(400, 110, '2. circles, lines', 28) + big(663, 110, '3. colour', 28) + big(400, 510, 'The slice in each circle stays white', 31))
CARD3 = lambda x, y, s: sc(sheet(-150, -150, 300, 300) + ghost(0, 10, 180, 44), x, y, s)
put('setup.a3.1', person(660, 230, GREEN, 'short', SK[1], -1, h=360) + person(140, 260, ORG, 'bun', look=1, h=330) + sheet(280, 270, 250, 260) + ghost(405, 412, 150, 37) + arm(200, 420, 330, 456, ORG, SK[0]) + bubble(190, 50, 400, 84, 'What do you see in the middle?', 200, 220, 26))
put('setup.a3.2', sheet(140, 40, 520, 470) + ghost(400, 300, 330, 80) + f'<path d="M840,170 L512,252" stroke="{INK}" stroke-width="48" stroke-linecap="round"/><path d="M840,170 L512,252" stroke="{SK[0]}" stroke-width="40" stroke-linecap="round"/>' + big(290, 560, 'What is under your finger?', 31))
put('setup.a4.0', cupboard(150, 190, 1.1) + tap(420, 190, 1.2) + scooter(660, 160, .95) + rect(60, 370, 230, 130, '#fff', 10) + ''.join(rect(80 + i * 48, 394, 34, 56, '#e6e9ee', 4) for i in range(2)) + circ(226, 424, 34, '#eef0f3') + circ(226, 404, 7, INK) + circ(212, 434, 6, INK) + circ(240, 434, 6, INK) + rect(360, 380, 150, 110, '#7a4a8a', 14) + path('M390,382 Q435,320 480,382', 'none', 8) + circ(406, 420, 9, YEL) + circ(464, 420, 9, YEL) + rect(404, 452, 62, 10, YEL, 4) + sheet(600, 370, 130, 150) + big(665, 410, 'my list', 24) + ''.join(thin(618, y, 712, y, GREY, 3) for y in (438, 466, 494)) + big(400, 568, 'Which of them seem to look at you?', 31))
put('setup.a4.2', cupboard(400, 250, 1.3) + person(130, 260, ORG, 'bun', look=1, h=330) + person(670, 250, GREEN, 'short', SK[1], -1, h=340) + sheet(170, 400, 90, 110) + sheet(540, 400, 90, 110) + big(400, 84, '?', 80, RED) + big(400, 560, 'Why do we see a face?', 31))
def info(x, pic, t, L): return rect(x, 70, 246, 450, '#fff', 14) + pic + big(x + 123, 290, t, 30) + ''.join(big(x + 123, 346 + i * 38, l, 24) for i, l in enumerate(L))
put('setup.a5.1', info(14, DOG(130, 170, .95), 'dog', ['smells far more', 'than we do,', 'sees fewer', 'colours']) + info(277, bee(394, 180, 1.9), 'honeybee', ['sees ultraviolet,', 'red looks dark,', 'smells with', 'her feelers']) + info(540, snake(652, 180, .82), 'pit viper', ['feels warmth', 'with two pits,', 'smells with', 'her tongue']))
put('setup.a6.1', person(150, 190, GREEN, 'short', SK[1], h=200) + person(370, 190, PINK, 'long', SK[2], h=200) + table(420) + rect(80, 440, 150, 76, '#fff', 6) + big(155, 488, 'CHAIR', 30) + rect(300, 440, 140, 76, '#fff', 6) + big(370, 488, 'RAIN', 30) + rect(500, 110, 270, 260, '#fff', 6) + thin(635, 110, 635, 370, INK, 3) + ''.join(thin(500, y, 770, y, INK, 3) for y in (200, 285)) + big(567, 150, 'after', 24) + big(567, 182, '10 times', 24) + big(702, 150, 'after', 24) + big(702, 182, '30 times', 24))
put('setup.a7.2', sheet(60, 70, 680, 420) + thin(300, 70, 300, 490, INK, 4) + thin(520, 70, 520, 490, INK, 4) + ''.join(thin(60, y, 740, y, INK, 4) for y in (160, 270, 380)) + big(410, 126, 'waiting', 30) + big(630, 126, 'busy', 30) + ''.join(big(180, y, f'person {i+1}', 28) for i, y in enumerate((226, 336, 446))) + big(400, 550, 'A real minute is 60 seconds', 31))
def beetle(x, y, s, f='#fff'): return sc(''.join(thin(0, a, k * 74, b, INK, 6) for k in (-1, 1) for a, b in ((-20, -44), (10, 10), (34, 58))) + el(0, 20, 48, 66, f) + thin(0, -44, 0, 86, INK, 4) + circ(0, -62, 24, f) + path('M-10,-84 Q-22,-104 -36,-100 M10,-84 Q22,-104 36,-100', 'none', 5), x, y, s)
CLOTH = lambda x, y, w, h: rect(x, y, w, h, '#f3d9a8', 4) + ''.join(path(f'M{x+2},{y+20+i*36} Q{x+w/4},{y+4+i*36} {x+w/2},{y+20+i*36} T{x+w-2},{y+20+i*36}', 'none', 9, '#a8632a' if i % 2 else '#3f7d6a') for i in range(int(h / 36)))
put('setup.c1.0', CLOTH(40, 70, 250, 420) + big(165, 535, 'your place', 29) + sheet(330, 110, 440, 300) + ''.join(beetle(405 + i * 145, 262, .8) for i in range(3)) + ''.join(pen(440 + i * 70, 470, .7, 80, c) for i, c in enumerate((ORG, GREEN, '#8a5a2c'))) + big(550, 535, 'three plans', 29))
put('setup.c1.1', beetle(260, 220, 1.5) + ruler(120, 400, 290, 40, 4) + ''.join(big(120 + i * 72.5, 476, str(i), 26) for i in range(5)) + big(440, 476, 'cm', 26, a='start') + scissors(660, 230, 1.3, 20) + big(655, 340, 'grown-up', 27) + ''.join(pen(560 + i * 70, 450, .8, 0, c) for i, c in enumerate((ORG, GREEN, '#8a5a2c'))) + big(630, 520, 'you', 27) + big(260, 550, 'about 4 cm long', 29))
SH = [('M-70,20 Q0,-50 70,20', 'a curve'), ('M-50,0 a50,50 0 1 0 100,0 a50,50 0 1 0 -100,0', 'a circle'), ('M-76,0 Q0,-60 76,0 Q0,60 -76,0Z', 'a pointed oval'), ('M-80,0 q20,-44 40,0 t40,0 t40,0 t40,0', 'a wavy line')]
put('setup.c2.0', ''.join(rect(30 + (i % 2) * 380, 80 + (i // 2) * 210, 360, 190, '#fff', 8) + f'<g transform="translate({210+(i%2)*380} {150+(i//2)*210})">{path(d, "none", 8)}</g>' + big(210 + (i % 2) * 380, 252 + (i // 2) * 210, t, 26) for i, (d, t) in enumerate(SH)) + big(400, 54, 'What could each of these be?', 32) + big(400, 556, 'Write down everything you think of', 30))
put('setup.c2.1', rect(200, 60, 390, 390, '#fff', 0) + ar(390, 490, 592, 490) + ar(400, 490, 198, 490) + big(395, 536, '10 cm', 30) + pen(690, 300, 1.6, 15) + big(690, 400, 'black pen', 26) + big(395, 262, 'your picture', 32, GREY))
put('setup.c2.2', sheet(60, 90, 680, 360) + thin(287, 90, 287, 450, INK, 4) + thin(513, 90, 513, 450, INK, 4) + thin(60, 190, 740, 190, INK, 4) + big(173, 150, 'first thing', 28) + big(400, 150, 'second thing', 28) + big(627, 150, 'something else', 27) + big(400, 530, 'What is the first thing you see?', 32))
put('setup.g1.3', sheet(40, 60, 460, 470) + big(270, 110, 'points for each card', 29) + ''.join(rect(66 + (i % 4) * 104, 140 + (i // 4) * 104, 92, 88, '#fff', 6) + big(84 + (i % 4) * 104, 168 + (i // 4) * 104, str(i + 1), 23, GREY) for i in range(12)) + big(270, 500, 'total: ____', 31) + rect(530, 130, 244, 300, '#eaf4dc', 14) + big(652, 180, 'to win', 31) + big(652, 244, '2 players: 18', 27) + big(652, 304, '3 players: 27', 27) + big(652, 364, '4 players: 36', 27))
put('setup.g2.3', sheet(100, 70, 600, 430) + thin(400, 70, 400, 500, INK, 4) + ''.join(thin(100, y, 700, y, INK, 4) for y in (150, 237, 324, 411)) + big(250, 122, 'player', 30) + big(550, 122, 'points', 30) + big(400, 556, '2 points for each second meaning', 30))
put('setup.p1.2', thin(20, 80, 780, 80, INK, 4) + ''.join(rect(32 + i * 126, 84, 106, 130, '#fff', 3) + blot(85 + i * 126, 150, .36, c) + rect(42 + i * 126, 228, 86, 46, '#fff', 3) + ''.join(thin(52 + i * 126, y, 118 + i * 126, y, GREY, 3) for y in (244, 258)) for i, c in enumerate((TEAL, RED, '#7a5aa8', BLUE, ORG, GREEN))) + ''.join(path(f'M{22+i*154},360 L{34+i*154},480 L{150+i*154},480 L{162+i*154},360', '#fff') + big(92 + i * 154, 520, t, 25) for i, t in enumerate(('animals', 'people', 'plants', 'things', 'nothing'))) + big(400, 574, 'How many answers go into each box?', 29))
# ===== worksheets and things to spot
NUM = lambda x, y, n: circ(x, y, 26, YEL) + big(x, y + 11, str(n), 32)
put('ws.ws-core.9', vase(400, 50, 24) + NUM(90, 120, 1) + ar(116, 124, 390, 180, RED) + NUM(90, 330, 2) + ar(116, 330, 230, 330, RED) + NUM(710, 440, 3) + ar(684, 436, 400 + 2.5 * 24 + 4, 50 + 13 * 24, RED))
put('ws.ws-stretch.12', ghost(400, 330, 360, 88) + NUM(70, 300, 1) + ar(92, 316, 160, 396, RED) + NUM(660, 200, 2) + ar(634, 212, 498, 268, RED) + NUM(400, 540, 3) + ar(400, 512, 400, 350, RED), '#ffffff')
put('spot.2', f'<rect width="800" height="600" fill="{SKY}"/>' + sc(''.join(dot(x, y, r, '#fff') for x, y, r in ((0, 0, 92), (90, -10, 84), (170, 20, 74), (-90, 10, 70), (-150, -10, 56), (-40, -40, 70), (40, -40, 72), (-196, 50, 30), (-206, 96, 24), (-196, 136, 20), (-70, 90, 40), (-20, 96, 36), (110, 96, 40), (160, 92, 36), (-110, -30, 50))), 420, 230) + ''.join(rect(x, y, w, 620 - y, c, 0) for x, y, w, c in ((0, 480, 150, '#d9a05a'), (150, 440, 120, '#c98a6a'), (270, 500, 170, '#e0b070'), (440, 460, 140, '#b98a8a'), (580, 490, 220, '#d9a878'))))
put('spot.3', rect(0, 0, 800, 600, '#3b4260', 0) + rect(440, 60, 250, 480, '#2c3149', 4) + thin(300, 110, 360, 110, INK, 12) + path('M330,110 Q330,140 320,150', 'none', 8) + path('M320,150 C250,170 230,210 226,300 L240,520 L410,520 L420,300 C416,210 390,170 320,150Z', '#59607f') + path('M320,160 L322,518', 'none', 4) + el(326, 104, 52, 18, '#6b7294') + path('M290,100 Q326,40 364,100', '#6b7294') + big(400, 574, 'a coat and a hat on a hook', 29, '#fff').replace('fill:#fff', 'fill:#fff;stroke:none'))
KOL = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="7"/>'
put('spot.6', ''.join(dot(200 + i * 100, 100 + j * 100, 9, '#fff') for i in range(5) for j in range(5)) + ''.join(KOL(250 + i * 100, 150 + j * 100, 70.7) for i in range(4) for j in range(4)), '#8a4a34')

import random
def blades(n, y0, y1, cols, seed):
    r = random.Random(seed); b = ''
    for _ in range(n): x = r.uniform(-20, 820); y = r.uniform(y0, y1); h = r.uniform(170, 300); b += f'<path d="M{x:.0f},{y:.0f} Q{x+r.uniform(-8,8):.0f},{y-h/2:.0f} {x+r.uniform(-34,34):.0f},{y-h:.0f}" fill="none" stroke="{r.choice(cols)}" stroke-width="{r.uniform(5,11):.0f}" stroke-linecap="round"/>'
    return b
GR = ('#e0b45c', '#cf9a3e', '#b98432', '#6b4a22', '#edc878')
def tiger(x, y, d=1):  # lying low, head up; d=-1: facing right. Her orange is close to the grass, and her stripes run like the stems
    o = '<g style="stroke:none"><path d="M90,40 C110,-40 210,-64 330,-52 C430,-60 500,-30 520,30 C530,80 500,104 430,106 L110,106 C80,100 80,70 90,40Z" fill="#cf913c"/>'
    o += '<circle cx="62" cy="0" r="62" fill="#cf913c"/><circle cx="16" cy="-52" r="20" fill="#cf913c"/><circle cx="106" cy="-52" r="20" fill="#cf913c"/><circle cx="16" cy="-52" r="11" fill="#54391c"/><circle cx="106" cy="-52" r="11" fill="#54391c"/><ellipse cx="62" cy="30" rx="36" ry="27" fill="#efdcb2"/><ellipse cx="36" cy="-18" rx="15" ry="8" fill="#efdcb2"/><ellipse cx="88" cy="-18" rx="15" ry="8" fill="#efdcb2"/></g>'
    o += ''.join(path(f'M{a},{b} q{e},{h / 2} {e / 2},{h}', 'none', w, '#3a2815') for a, b, e, h, w in ((140, -36, 10, 90, 9), (172, -50, -10, 110, 11), (206, -56, 8, 96, 8), (240, -56, -8, 124, 11), (276, -54, 10, 84, 9), (312, -52, -10, 120, 11), (350, -54, 8, 96, 8), (386, -54, -8, 120, 11), (422, -48, 10, 90, 9), (458, -34, -8, 100, 10), (490, -10, 8, 70, 8)))
    o += ''.join(path(e, 'none', 6, '#3a2815') for e in ('M62,-60 L62,-36', 'M46,-58 Q48,-46 54,-38', 'M78,-58 Q76,-46 70,-38', 'M2,-8 L22,-2', 'M2,14 L22,14', 'M122,-8 L102,-2', 'M122,14 L102,14')) + ''.join(f'<ellipse cx="{e}" cy="-6" rx="9" ry="7" fill="#e9c94a"/>' + dot(e, -6, 4) for e in (38, 86)) + f'<path d="M52,12 L72,12 L62,22Z" fill="#8a4a3a"/>'
    return f'<g transform="translate({x} {y}) scale({d} 1)">{o}</g>'
GR = GR + ('#4a3319', '#d9a850')
put('expl.12', blades(300, 330, 700, GR, 1) + tiger(150, 380) + blades(190, 560, 830, GR, 2), '#d2a04a')
put('term.14', blades(300, 330, 700, GR, 5) + tiger(660, 370, -1) + blades(150, 560, 850, GR, 9), '#d2a04a')
BK = random.Random(7)
put('spot.5', ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{BK.uniform(12,26):.0f}" ry="{BK.uniform(34,64):.0f}" fill="{BK.choice(("#55402c", "#8a7050", "#6f5840"))}" transform="rotate({BK.uniform(-14,14):.0f} {x} {y})"/>' for x in range(30, 800, 74) for y in range(40 + x % 3 * 30, 640, 122) if not (270 < x < 530 and 170 < y < 430)) + sc(moth(0, 0, 1, True), 400, 310, 1.1) + path('M394,182 Q370,150 346,150 M406,182 Q430,150 454,150', 'none', 4, '#55402c') + rect(285, 540, 230, 48, '#fff', 10) + big(400, 574, 'a moth at rest', 28), '#a38a68')
put('intro', quad([('#fff', necker(130, 110, 100, 44, 6), 'a cube flips'), ('#f6ead0', sc(TRAY, 595, 135, 1.25) + CUP(595, 128, .66) + circ(516, 160, 11, '#fff') + rect(645, 112, 44, 16, BLUE, 4) + circ(662, 164, 12, GREEN), 'something changes'), ('#e3f2fa', scooter(205, 388, .88), 'a scooter has a face'), ('#fff', CLOTH(430, 325, 330, 200) + beetle(600, 420, .5, '#dcae72'), 'a paper beetle hides')]))
CHILD = person(0, 0, ORG, 'bun', look=1, h=230)
put('setup.a5.2', rot(CHILD.replace('translate(0 0)', 'translate(250 250)'), 250, 400, 24) + table(450) + el(560, 470, 110, 26, '#fff') + el(560, 456, 64, 20, '#e0a02a') + ''.join(path(f'M{520-k*36},{430-k*22} q-16,-20 0,-40 q16,-20 0,-40', 'none', 6, '#c98a3a') for k in range(3)) + person(700, 200, GREEN, 'short', SK[1], -1, s=.9, h=160) + bubble(430, 40, 200, 84, 'A dog!', 650, 190, 30) + big(400, 560, 'Act it out, and let the others guess', 31))
put('flow.a1', things('Count the F’s', [(sheet(-60, -70, 90, 120) + sheet(-36, -50, 90, 120), 'two sheets of paper'), (pen(0, 40, 1.3, 20), 'a thick pen'), (phone(-45, -75, '15 s'), 'a stopwatch'), (pen(0, 40, 1.1, 20, YEL), 'a pencil')]))
put('flow.a2', things('Vase or Faces?', [(rect(-55, -76, 110, 150, BLACK, 3), 'black paper'), (sheet(-55, -76, 110, 150), 'white paper'), (ruler(-90, -14, 180), 'a ruler'), (pen(0, 40, 1.2, 15, '#fff'), 'a white pencil'), (scissors(0, 26, .9), 'scissors (grown-up)'), (rect(-20, -50, 40, 90, BLUE, 6) + rect(-15, -78, 30, 30, '#fff', 4), 'a glue stick')]))
SOCKET = rect(-62, -62, 124, 124, '#fff', 14) + circ(0, 0, 50, '#f3f1ea') + dot(0, -24, 11) + dot(-20, 14, 8) + dot(20, 14, 8)  # the Indian kind: one big hole above two small ones
put('flow.a4', things('Faces in Things', [(sheet(-80, -62, 84, 120) + pen(52, 24, .9, 10, YEL), 'paper and a pencil'), (phone(-45, -75, '0:00'), 'a timer'), (cupboard(0, 0, .74), 'a cupboard'), (tap(0, 0, 1.05), 'a tap'), (scooter(0, -28, .66), 'a scooter'), (SOCKET, 'a plug socket')]))

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, s in out.items(): open(os.path.join(o, k + '.svg'), 'w').write(s)
    print(len(out))
