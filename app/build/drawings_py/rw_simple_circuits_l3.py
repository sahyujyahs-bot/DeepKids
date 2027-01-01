"""The pictures of sci.electricity.simple-circuits.L3: cards, every step, things needed, flashcards, story and a few more.
python3 app/build/drawings_py/rw_simple_circuits_l3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: the bump of a battery is plus, blue dots are electrons, red arrows are the way of the
electricity from plus to minus, yellow is energy or light."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, dashed, tube
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, BLK, CU, YEL, STL, WOOD, CARD, SKIN, GRN = '#d23c2a', '#2f6fb5', '#3b3f55', '#c9743a', '#f6c52e', '#c3cad6', '#d9b27c', '#c99a5e', '#b9774a', '#3f9b52'
def save(key, body, title='', foot='', bad=False):
    fs = lambda s, a: a if len(s) < 44 else a - 5 if len(s) < 54 else a - 9
    t = big(400, 50, title, fs(title, 33)) if title else ''
    f = big(400, 580, foot, fs(foot, 27), RED if bad else TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(body + t + f))
def sc(b, x, y, s=1, rot=0): return g(b, x, y, s, rot)
def arrow(x1, y1, x2, y2, w=7, col=RED, h=20):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def head(x, y, rot, col=RED, s=1): return sc(f'<polygon points="-16,-17 20,0 -16,17" fill="{col}"/>', x, y, s, rot)
def tick(x, y, s=1): return sc(circ(0, 0, 30, GRN) + line([(-13, 1), (-3, 12), (14, -11)], 7, 'stroke="#fff"'), x, y, s)
def cross(x, y, s=1): return sc(circ(0, 0, 30, RED) + line([(-11, -11), (11, 11)], 7, 'stroke="#fff"') + line([(11, -11), (-11, 11)], 7, 'stroke="#fff"'), x, y, s)
def q(x, y, n=70): return big(x, y, '?', n, RED)
def wire(pts, col=BLK, w=7):
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts); return path(d, w=w + 5, col=INK) + path(d, w=w, col=col)
def cwire(d, col=BLK, w=7): return path(d, w=w + 5, col=INK) + path(d, w=w, col=col)
def bare(x1, y1, x2, y2): return path(f'M{x1},{y1} L{x2},{y2}', w=7, col=CU)
def batt(x, y, s=1, flip=False, rot=0):  # AA battery, 150 x 46, the bump on the right
    b = rect(-75, -23, 142, 46, '#4a90d9', 7) + rect(67, -10, 10, 20, STL, 3) + rect(30, -23, 37, 46, '#f0b429', 5)
    b += big(48, 11, '+', 32) if not rot else line([(41, 0), (55, 0)], 5) + line([(48, -7), (48, 7)], 5)
    b += line([(-62, 0), (-46, 0)], 5) if not rot else line([(-54, -8), (-54, 8)], 5)
    if flip: b = rect(-67, -23, 142, 46, '#4a90d9', 7) + rect(-77, -10, 10, 20, STL, 3) + rect(-67, -23, 37, 46, '#f0b429', 5) + big(-48, 11, '+', 32) + line([(46, 0), (62, 0)], 5)
    return sc(b, x, y, s, rot)
def hold(x, y, s=1, flip=False): return sc(rect(-96, -33, 192, 66, '#2c3044', 8) + batt(0, 0, 1, flip), x, y, s)
def bulb(x, y, on=True, s=1, cut=False):  # origin at the tip; 130 high
    gl = '#ffef9a' if on else '#eef3f7'; fc = '#ff7a1a' if on else '#8a8f9c'
    b = ''.join(f'<line x1="0" y1="-138" x2="0" y2="-160" stroke="{YEL}" stroke-width="7" stroke-linecap="round" transform="rotate({a} 0 -84)"/>' for a in range(-120, 121, 40)) if on else ''
    b += f'<path class="o" d="M-18,-42 C-20,-54 -42,-62 -42,-88 A42,42 0 0 1 42,-88 C42,-62 20,-54 18,-42Z" fill="{gl}"/>'
    b += path('M-9,-42 L-15,-84 M9,-42 L15,-84', w=3, col=INK) + path('M-15,-84 q4,-14 8,0 q4,14 7,0 q4,-14 8,0 q3,10 7,0', w=4, col=fc)
    b += rect(-20, -44, 40, 32, STL, 3) + ''.join(line([(-20, k), (20, k - 4)], 2.5) for k in (-32, -22)) + poly([(-18, -12), (18, -12), (9, -5), (-9, -5)], '#2c3044') + rect(-7, -6, 14, 8, '#e0a33a', 3)
    return sc(b, x, y, s)
def bhold(x, y, on=True, s=1): return sc(bulb(0, -6, on) + rect(-62, -30, 124, 34, '#35907f', 8) + circ(-48, -13, 8, YEL) + circ(48, -13, 8, YEL), x, y, s)
def loop(on=True, gap=(), arrows=False, sw=None, n=1, flip=(), mid=None, bq=False):
    """battery holder(s) below, bulb holder above, a wire on each side; gap: 'b' by the battery, 'a' after the bulb, 'm' middle"""
    L, R, T, B = 130, 670, 250, 460; hw = 96 if n == 1 else 200
    r = [(400 + hw, B), (R, B), (R, T), (448, T)]; l = [(352, T), (L, T), (L, B), (400 - hw, B)]
    b = ''
    if 'b' in gap: b += bare(400 + hw, B, 400 + hw + 22, B) + wire([(R - 60, B), (R, B), (R, T), (448, T)], RED) + bare(R - 80, B, R - 60, B)
    else: b += wire(r, RED)
    if 'a' in gap: b += bare(352, T, 330, T) + wire([(250, T), (L, T), (L, B), (400 - hw, B)]) + bare(272, T, 250, T)
    elif 'm' in gap: b += wire([(352, T), (L, T), (L, T + 65)]) + bare(L, T + 65, L, T + 82) + wire([(L, B - 65), (L, B), (400 - hw, B)]) + bare(L, B - 65, L, B - 82)
    else: b += wire(l)
    if sw is not None: b += rect(R - 42, 300, 84, 126, CARD, 6) + circ(R, 322, 11, STL) + circ(R, 402, 11, STL) + sc(clip(0, 0, rot=0), R, 322, 1, 90 if sw else 140)
    if mid: b += mid
    if arrows: b += head(R, 330 if sw is None else 275, -90) + head(560, T, 180) + head(240, T, 180) + head(L, 360, 90) + head(230, B, 0) + head(600, B, 0)
    if n == 1: b += hold(400, B, 1, 0 in flip)
    else: b += hold(298, B, 1, 0 in flip) + hold(502, B, 1, 1 in flip)
    return b + bhold(400, T + 13, on, 1.15) + (q(510, 180) if bq else '')
def clip(x, y, col=STL, rot=0, s=1):  # a paper clip lying from (0,0) to (80,0)
    d = 'M12,-9 L70,-9 A9,9 0 0 1 70,11 L6,11 A13,13 0 0 1 6,-16 L60,-16'
    return sc(path(d, w=9, col=INK) + path(d, w=5, col=col), x, y, s, rot)
def socket(x, y, s=1): return sc(rect(-60, -60, 120, 120, '#ffffff', 12) + rect(-46, -46, 92, 92, '#eef0f4', 10) + circ(0, -22, 9, BLK) + circ(-22, 14, 8, BLK) + circ(22, 14, 8, BLK), x, y, s)
def plug(x, y, s=1, rot=0): return sc(''.join(rect(a, -12, 34, 9, '#e0a33a', 3) for a in (40,)) + rect(40, 8, 34, 9, '#e0a33a', 3) + rect(-40, -32, 84, 66, '#f3f4f8', 14) + cwire('M-40,0 L-95,0'), x, y, s, rot)
def point(x, y, s=1, rot=0, c=SKIN):  # a hand with one finger; the fingertip is at (x, y), pointing up
    return sc(f'<path class="o" d="M-10,8 A10,10 0 0 1 10,8 L10,56 C22,48 34,54 40,62 C50,92 42,118 34,140 L-22,140 C-36,118 -38,92 -30,72 C-24,62 -14,66 -10,72Z" fill="{c}"/>' + rect(-26, 138, 64, 40, '#e88a3a', 6) + line([(18, 62), (18, 84)], 3) + line([(30, 62), (30, 84)], 3), x, y, s, rot)
def face(x, y, s=1, hair='#2b2233', top='#e88a3a', long=True):
    return sc((rect(-38, -20, 76, 62, hair, 20) if long else '') + rect(-11, 24, 22, 26, SKIN, 4) + path('M-50,104 C-50,34 50,34 50,104Z', top, 4, INK) + circ(0, 0, 34, SKIN) + f'<path d="M-35,-4 A35,35 0 0 1 35,-4 C18,-16 -14,-18 -35,-4Z" fill="{hair}"/>' + dot(-12, 4, 4) + dot(12, 4, 4) + path('M-10,16 Q0,24 10,16', w=3, col=INK), x, y, s)
def spoon(x, y, s=1, c=STL): return sc(el(-48, 0, 26, 17, c) + rect(-24, -5, 90, 10, c, 5), x, y, s)
def coin(x, y, s=1): return sc(circ(0, 0, 34, STL) + circ(0, 0, 26, '#dfe4ec') + big(0, 11, '₹1', 28), x, y, s)
def foil(x, y, s=1): return sc(rect(-62, -14, 124, 28, '#dde3ec', 3) + ''.join(line([(k, -11), (k + 12, 11)], 2, 'stroke="#98a2b5"') for k in range(-50, 50, 22)), x, y, s)
def key(x, y, s=1): return sc(circ(-42, 0, 22, STL) + circ(-42, 0, 9, '#fff6e0') + rect(-20, -6, 82, 12, STL, 3) + rect(38, 6, 9, 16, STL, 2) + rect(53, 6, 9, 12, STL, 2), x, y, s)
def stick(x, y, s=1): return sc(rect(-66, -11, 132, 22, '#e7c48d', 11), x, y, s)
def ruler(x, y, s=1): return sc(rect(-72, -16, 144, 32, '#9ed3f0', 4) + ''.join(line([(k, -16), (k, -6 if k % 24 else 0)], 2.5) for k in range(-60, 72, 12)), x, y, s)
def band(x, y, s=1): return sc(path('M-44,0 C-44,-40 44,-34 44,0 C44,38 -40,34 -44,0Z', w=15, col=INK) + path('M-44,0 C-44,-40 44,-34 44,0 C44,38 -40,34 -44,0Z', w=9, col='#d9603b'), x, y, s)
def bangle(x, y, s=1): return sc(el(0, 0, 44, 36, 'none').replace('/>', ' style="stroke-width:16"/>') + f'<ellipse cx="0" cy="0" rx="44" ry="36" fill="none" stroke="#46b06a" stroke-width="9"/>', x, y, s)
def paper(x, y, s=1): return sc(rect(-32, -42, 64, 84, '#ffffff', 3), x, y, s)
def pencil(x, y, s=1, both=True): return sc(rect(-50, -9, 100, 18, '#f0b429', 0) + poly([(50, -9), (74, 0), (50, 9)], '#f0d9b0') + poly([(66, -3), (76, 0), (66, 3)], BLK) + (poly([(-50, -9), (-74, 0), (-50, 9)], '#f0d9b0') + poly([(-66, -3), (-76, 0), (-66, 3)], BLK) if both else rect(-64, -9, 14, 18, '#e88aa0', 3)), x, y, s)
def crayons(x, y): return ''.join(sc(pencil(0, 0, .8, False), x, y + k * 20).replace('#f0b429', c) for k, c in ((-1, RED), (0, BLUE), (1, GRN)))
def note(x, y): return pencil(x + 24, y + 34, .7, False) + rect(x - 46, y - 44, 74, 72, '#ffffff', 4) + ''.join(line([(x - 36, y + k), (x + 18, y + k)], 2.5, 'stroke="#9fb2c8"') for k in (-26, -10, 6))
def tape(x, y): return circ(x, y, 34, '#e9dfa8') + circ(x, y, 17, '#fff6e0') + rect(x, y + 20, 48, 13, '#e9dfa8', 2)
def swire(x, y, c=RED, n=1): return ''.join(cwire(f'M{x-50},{y+k*24-10} q25,-30 50,0 t50,0', c) + bare(x - 66, y + k * 24 - 6, x - 50, y + k * 24 - 10) + bare(x + 50, y + k * 24 - 10, x + 66, y + k * 24 - 6) for k in range(n))
def coilw(x, y): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{46-k*9}" ry="{32-k*7}" fill="none" stroke="{BLK}" stroke-width="6"/>' for k in range(3)) + cwire(f'M{x+46},{y} L{x+66},{y+22}', BLK, 5)
def pins(x, y): return ''.join(path(f'M{x+a},{y-4} L{x+a},{y+28}', w=5, col=INK) + el(x + a, y - 6, 17, 9, STL) for a in (-52, -14)) + clip(x + 8, y + 4, s=.75)
def cardb(x, y, s=1): return sc(rect(-52, -36, 104, 72, CARD, 4), x, y, s)
def cloth(x, y, c='#8fc1b5'): return path(f'M{x-56},{y-32} Q{x-20},{y-44} {x+10},{y-32} T{x+58},{y-30} L{x+52},{y+32} Q{x+10},{y+22} {x-20},{y+34} T{x-54},{y+30}Z', c, 4, INK)
def sponge(x, y): return path(f'M{x-58},{y+14} L{x-30},{y-22} L{x+62},{y-22} L{x+34},{y+14}Z', '#f4d04a', 4, INK) + path(f'M{x-58},{y+14} L{x+34},{y+14} L{x+62},{y-22} L{x+62},{y-2} L{x+34},{y+34} L{x-58},{y+34}Z', '#e0b52f', 4, INK) + el(x + 2, y - 4, 20, 8, '#fff6e0')
def torch(x, y, s=1, on=False): return sc((f'<polygon points="122,-44 300,-120 300,120 122,44" fill="#fff0a0" opacity=".9"/>' if on else '') + rect(-130, -30, 190, 60, '#8fa0b8', 8) + poly([(60, -30), (100, -50), (122, -50), (122, 50), (100, 50), (60, 30)], '#aab6c8') + rect(-40, -44, 44, 16, RED, 5), x, y, s)
def string(x, y): return path(f'M{x-50},{y} C{x-50},{y-60} {x+50},{y-50} {x+46},{y} C{x+42},{y+44} {x-44},{y+40} {x-34},{y+2} C{x-26},{y-26} {x+22},{y-26} {x+20},{y}', w=8, col='#b05aa0')
def scis(x, y): return path(f'M{x-10},{y} L{x+56},{y-26} M{x-10},{y} L{x+56},{y+26}', w=10, col=STL) + circ(x - 30, y - 16, 15, RED) + circ(x - 30, y + 16, 15, RED) + circ(x - 30, y - 16, 7, '#fff6e0') + circ(x - 30, y + 16, 7, '#fff6e0')
def people(x, y): return face(x - 42, y - 20, .8, long=False, top=BLUE) + face(x + 42, y - 20, .8)
def sbox(x, y): return rect(x - 62, y - 20, 124, 56, '#d98d5f', 4) + rect(x - 68, y - 38, 136, 22, '#e7a679', 4)
def cpaper(x, y): return sc(rect(-30, -40, 60, 72, RED, 2), x - 18, y, 1, -14) + sc(rect(-30, -40, 60, 72, YEL, 2), x, y) + sc(rect(-30, -40, 60, 72, GRN, 2), x + 20, y, 1, 14)
def glue(x, y): return rect(x - 18, y - 26, 36, 60, '#ffffff', 6) + poly([(x - 10, y - 26), (x + 10, y - 26), (x + 4, y - 46), (x - 4, y - 46)], BLUE)
def pswitch(x, y, closed=False, s=1): return sc(wire([(-130, 0), (-44, 0)], RED) + wire([(44, 0), (130, 0)]) + rect(-68, -42, 136, 84, CARD, 5) + bare(-60, 0, -42, 0) + bare(42, 0, 60, 0) + circ(-42, 0, 13, STL) + circ(42, 0, 13, STL) + clip(-42, 0, rot=0 if closed else -38, s=1.05), x, y, s)
def things(key, items, title='What you need'):
    n = len(items); c = n if n <= 3 else 2 if n == 4 else 3 if n <= 9 else 4; r = math.ceil(n / c); b = rect(24, 72, 752, 506, '#f3e2c0', 18); cw, ch = 752 / c, 506 / r
    k = 1 if c == 4 else 1.25 if c == 3 else 1.5
    k = min(k, ch / 135)
    for i, (f, lab) in enumerate(items):
        row = i // c; m = n - row * c if row == r - 1 and n % c else c
        x = 400 + (i % c - (m - 1) / 2) * cw; y = 72 + row * ch
        if r == 1: b += sc(f, x, 290, k * 1.15) + big(x, 440, lab, 26 if c == 2 else 24); continue
        b += sc(f, x, y + ch * .42, k) + big(x, y + ch - 14, lab, 23 if c > 2 else 26)
    save('flow.' + key, b, title)
B, BH = batt(0, 0, .85), hold(0, 0, .72); BU, BB = bhold(0, 48, False, .8), bulb(0, 58, False, .9)
# ------------------------------------------------------------- the opening
def stand(x, y, on, s=1, w=True):  # bulb standing on an upright battery
    b = batt(0, 75, 1.35, False, -90) + bulb(0, -28, on, 1.25)
    if w: b += cwire('M30,-64 C120,-64 120,-20 120,60 S110,190 20,186', RED) + bare(24, -64, 34, -64) + bare(6, 186, 22, 186)
    return sc(b, x, y, s)
save('hook', stand(230, 270, False, 1.05, False) + big(230, 515, 'It touches, but it is dark', 24) + sc(swire(0, 0), 570, 260, 1.9) + q(570, 400, 90) + big(570, 515, 'Where does the wire go?', 24))
save('intro.0', sc(B, 150, 190, 1.5) + sc(BB, 400, 190, 1.5) + swire(640, 190, RED) + spoon(150, 410, 1.4) + clip(340, 410, s=1.5) + foil(640, 410, 1.3) + ''.join(big(x, y, t, 27) for x, y, t in ((150, 290, 'battery'), (400, 310, 'torch bulb'), (640, 290, 'wire'), (150, 490, 'spoon'), (400, 490, 'paper clip'), (640, 490, 'foil'))))
save('intro.2', batt(210, 270, 1.7) + socket(590, 270, 1.7) + big(210, 400, '1.5 volts', 34) + big(590, 420, '230 volts', 34, RED) + tick(210, 140, 1.3) + cross(590, 120, 1.1), '', 'Our experiments use only small batteries')
save('summary', loop(True, arrows=True) + big(400, 530, 'battery', 26) + big(400, 300, 'bulb', 26), '', 'Out at plus, through the bulb, back in at minus')
# ------------------------------------------------------------- the cards
tower = lambda x: path(f'M{x-34},420 L{x},210 L{x+34},420 M{x-24},360 L{x+24},360 M{x-16},310 L{x+16},310 M{x-46},250 L{x+46},250', w=5, col=INK)
house = poly([(600, 320), (680, 250), (760, 320)], RED) + rect(612, 320, 136, 110, '#f3d9a4', 2) + socket(680, 376, .55)
save('expl.0.0', rect(0, 430, 800, 180, '#b9d79a', 0) + rect(36, 300, 120, 130, '#b9c3d3', 4) + rect(60, 220, 30, 80, '#8f9ab0', 2) + rect(106, 220, 30, 80, '#8f9ab0', 2) + tower(250) + tower(420) + path('M156,310 Q190,300 204,250 M296,250 Q335,290 374,250 M466,250 Q500,290 540,320 M540,320 Q570,330 612,340', w=4, col=INK) + path('M540,300 L540,430 M522,320 L558,320', w=7, col='#7a5636') + house + big(96, 470, 'power station', 24) + big(335, 470, 'tall towers', 24) + big(520, 470, 'pole', 24) + big(680, 470, 'your home', 24) + head(335, 290, 0, RED, .8) + head(500, 290, 20, RED, .7), 'How mains electricity gets to you')
save('expl.0.1', rect(150, 210, 450, 150, '#4a90d9', 20) + rect(600, 255, 34, 60, STL, 6) + rect(172, 230, 406, 110, '#e9c9a0', 10) + rect(340, 246, 260, 78, '#9db7a0', 8) + big(262, 296, 'chemicals', 27) + big(465, 296, 'other chemicals', 27) + arrow(650, 285, 730, 285) + arrow(60, 285, 140, 285) + big(672, 235, 'plus (+)', 25) + big(90, 235, 'minus (−)', 25) + big(690, 345, 'out', 27, RED) + big(95, 345, 'in', 27, RED), 'An AA battery, cut open', 'The chemicals do the pushing')
zig = ''.join(f'<rect x="120" y="{250+k*26}" width="{600}" height="16" fill="{RED}"/>' + (f'<rect x="{704 if k%2==0 else 120}" y="{250+k*26}" width="16" height="42" fill="{RED}"/>' if k < 9 else '') for k in range(10))
save('expl.0.2', f'<rect x="120" y="150" width="40" height="16" fill="{BLUE}"/>' + big(180, 168, 'AA battery: 1.5 volts', 30, BLUE, 'start') + big(120, 230, 'Wall socket: 230 volts', 30, RED, 'start') + zig, 'How hard do they push?', 'The red line is 150 times as long as the blue one')
def handf(x, y, wet): return sc(rect(-60, -34, 110, 68, SKIN, 26) + ''.join(rect(36, -34 + k * 17, 62, 16, SKIN, 8) for k in range(4)) + rect(-130, -30, 76, 60, '#e88a3a', 6), x, y) + (''.join(sc('<path class="o" d="M0,-18 C10,-4 13,3 13,9 A13,13 0 0 1 -13,9 C-13,3 -10,-4 0,-18Z" fill="#7cc4ee"/>', x + a, y + b) for a, b in ((-30, 56), (20, 62), (70, 54), (-10, -50), (50, -48))) if wet else '')
sw1 = lambda x, y: rect(x - 34, y - 46, 68, 92, '#ffffff', 8) + rect(x - 18, y - 28, 36, 56, '#dfe4ec', 5)
save('expl.1.0', handf(190, 220, True) + sw1(350, 220) + handf(190, 430, False) + sw1(350, 430) + cross(480, 220) + tick(480, 430) + big(530, 212, 'wet hand:', 28, INK, 'start') + big(530, 246, 'never', 28, RED, 'start') + big(530, 422, 'dried with a', 28, INK, 'start') + big(530, 456, 'towel first', 28, INK, 'start') + cloth(190, 520, '#f0b4c0'), 'Dry your hands before you touch a switch')
save('expl.1.1', rect(90, 180, 400, 60, '#3a7bd0', 20) + rect(470, 196, 120, 28, CU, 6) + rect(90, 380, 520, 60, '#3a7bd0', 20) + path('M320,378 L344,392 L336,410 L362,440 L400,440 L384,412 L398,396 L380,378Z', CU, 4, INK) + big(290, 160, 'plastic', 28) + big(530, 180, 'copper', 28) + big(360, 360, 'crack: the copper shows', 28, RED) + tick(690, 210) + cross(690, 410), 'The plastic keeps the electricity in', 'Cracked? Don’t touch. Tell a grown-up.', True)
save('expl.1.2', path('M0,130 Q400,180 800,130 M0,170 Q400,220 800,170', w=5, col=INK) + rect(90, 90, 24, 480, '#8a6a4a', 3) + rect(40, 130, 124, 16, '#8a6a4a', 2) + sc(poly([(0, -60), (44, 0), (0, 64), (-44, 0)], '#e2557a') + line([(0, -60), (0, 64)], 3) + line([(-44, 0), (44, 0)], 3) + path('M0,64 q20,30 -4,56 q-20,24 6,50', w=3, col=INK), 480, 190) + face(300, 400, 1.1) + line([(338, 470), (400, 340)], 18, f'stroke="{SKIN}"') + cross(580, 400, 1.3) + big(600, 480, 'Leave it there', 30, RED), '', 'Power lines can kill')
save('expl.1.3', circ(230, 290, 78, STL) + circ(230, 290, 58, '#e4e8ef') + big(230, 302, '+', 40) + sc(coin(0, 0), 560, 290, 3.0) + big(230, 440, 'button battery', 30) + big(560, 440, 'one-rupee coin', 30), 'As small as a coin, and very dangerous', 'Keep it away from babies', True)
save('expl.2.0', batt(400, 290, 3) + big(640, 140, 'the bump', 28) + big(640, 172, 'is plus (+)', 28) + arrow(646, 184, 624, 250, 5) + big(150, 140, 'the flat end', 28) + big(150, 172, 'is minus (−)', 28) + arrow(150, 184, 170, 226, 5), 'The two ends of a battery', 'Electricity goes out at one end and in at the other')
cut = f'<path class="o" d="M-70,110 C-76,60 -160,30 -160,-70 A160,160 0 0 1 160,-70 C160,30 76,60 70,110Z" fill="#eef6fb"/>' + rect(-78, 110, 156, 130, STL, 6) + ''.join(line([(-78, k), (78, k - 10)], 4) for k in (150, 185, 220)) + poly([(-70, 240), (70, 240), (34, 272), (-34, 272)], '#2c3044') + rect(-22, 270, 44, 24, '#e0a33a', 6)
cut += path('M0,280 L0,120 L-50,-40', w=8, col=RED) + path('M-50,-40 q12,-44 25,0 q12,44 25,0 q12,-44 25,0 q12,44 25,0', w=8, col='#ff7a1a') + path('M50,-40 L40,120 L76,140', w=8, col=RED)
save('expl.2.2', sc(cut, 360, 285, .9) + big(560, 150, 'filament, the thin wire', 26, INK, 'start')[:0] + ''.join(line([a, b_], 3) + big(b_[0] + 8, b_[1] + 9, t, 26, INK, 'start') for a, b_, t in (((405, 249), (560, 200), 'filament'), ((430, 447), (560, 420), 'metal side'), ((403, 519), (560, 490), 'dark ring'), ((380, 541), (560, 555), 'tip'))) + big(180, 300, 'glass', 26)[:0], 'A torch bulb, cut open')
def standbig(on, w): return sc(batt(0, 90, 1.55, False, -90) + bulb(0, -28, on, 1.7), 330, 300) + (cwire('M364,232 C520,232 520,300 520,420 S480,514 342,508', RED) + bare(364, 232, 352, 232) if w else '')
save('expl.3.0', standbig(False, False) + path('M330,262 L330,206 L306,130', w=6, col=RED, extra='stroke-dasharray="10 8"') + path('M354,130 L350,206 L364,226', w=6, col=RED, extra='stroke-dasharray="10 8"') + q(440, 250, 54) + big(490, 190, 'only air here,', 27, RED, 'start') + big(490, 224, 'no way on', 27, RED, 'start') + big(120, 290, 'way in at the tip', 27) + arrow(215, 280, 306, 268, 5) , '', 'There’s a way in, but no way back')
N = lambda x, y, n: circ(x, y, 21, '#ffffff') + big(x, y + 10, n, 27, RED)
save('expl.3.1', standbig(True, True) + head(516, 330, 92) + head(436, 236, 8) + N(282, 262, '1') + N(330, 60, '2') + N(428, 190, '3') + N(562, 340, '4') + N(430, 552, '5') + head(420, 512, 180), '', '')
save('expl.3.2', loop(True, arrows=True) + big(400, 530, 'battery in a holder', 26) + big(400, 305, 'bulb in a holder', 26), 'The same loop, with holders and two wires')
def mini(x, y, s, **k): return sc(sc(loop(**k), -400, -330), x, y, s)
save('expl.4.0', mini(210, 190, .52, on=False, gap='b') + mini(590, 190, .52, on=False, gap='a') + mini(400, 430, .52, on=False, gap='m') + big(210, 303, 'gap next to the battery', 25) + big(590, 303, 'gap after the bulb', 25) + big(400, 548, 'gap in the middle of the wire', 25), 'Where is the gap?')
save('expl.4.1', loop(False) + N(585, 420, '1') + N(560, 205, '2') + N(400, 318, '3') + N(240, 205, '4') + point(505, 492, .55, 0) + big(390, 550, 'start at plus', 27) , 'Follow the loop and check each place')
def sh(x, s=1): return path('M-120,0 C-210,0 -210,-170 0,-170 S210,-170 120,0', w=17, col=INK) + path('M-120,0 C-210,0 -210,-170 0,-170 S210,-170 120,0', w=11, col='#ff6a3a')
save('expl.5.0', mini(200, 280, .5, on=True) + head(200, 346, 0, RED, .6)[:0] + head(66, 300, 90, RED, .6) + head(334, 270, -90, RED, .6) + sc(sh(0) + batt(0, 0, 1.5) , 590, 360, .9) + ''.join(head(590 + 150 * math.cos(math.radians(a)), 275 - 76 * math.sin(math.radians(a)), r, '#8a1f12', .7) for a, r in ((20, 250), (55, 215), (90, 180), (125, 145), (160, 110))) + ''.join(path(f'M{540+k*50},175 q-10,-18 0,-34 t0,-34', w=5, col=RED) for k in range(3)) + big(200, 470, 'with a bulb:', 27) + big(200, 502, 'a little flows', 27) + big(590, 470, 'only a wire:', 27) + big(590, 502, 'a lot flows, it gets hot', 27, RED) + cross(740, 120), 'The short circuit', 'Never join the two ends with only a wire', True)
save('expl.5.1', rect(130, 170, 540, 260, '#e9ecf2', 18) + ''.join(rect(170 + k * 96, 215, 78, 170, '#ffffff', 8) + (rect(190 + k * 96, 236, 38, 64, BLK, 6) if k != 3 else rect(190 + k * 96, 300, 38, 64, RED, 6)) for k in range(5)) + big(497, 470, 'this one turned itself off', 27, RED), 'A box with MCBs, the switches that guard the wires')
save('expl.6.0', rect(30, 90, 360, 440, '#e3f2dc', 16) + rect(410, 90, 360, 440, '#fbe2d8', 16) + big(210, 135, 'lets electricity through', 27) + big(590, 135, 'stops it', 27) + spoon(210, 200, 1.3) + coin(140, 300) + key(290, 300, 1) + foil(210, 410, 1.3) + ruler(590, 200, 1.2) + band(510, 300, .9) + bangle(680, 300, .9) + stick(590, 410, 1.3) + big(210, 245, 'spoon', 24) + big(140, 362, 'coin', 24) + big(290, 362, 'key', 24) + big(210, 462, 'foil', 24) + big(590, 245, 'plastic ruler', 24) + big(510, 362, 'rubber band', 24) + big(680, 362, 'glass bangle', 24) + big(590, 462, 'wooden stick', 24) + big(210, 512, 'all of them metal', 25, GRN) + big(590, 512, 'none of them metal', 25, RED))
save('expl.6.1', rect(70, 180, 260, 64, '#3a7bd0', 22) + rect(310, 198, 100, 28, CU, 6) + big(190, 160, 'plastic', 27) + big(365, 180, 'copper', 27) + big(215, 290, 'a wire', 27) + cwire('M120,440 L300,440', BLK, 12) + rect(290, 380, 180, 120, '#f3f4f8', 24) + rect(470, 400, 90, 20, '#e0a33a', 4) + rect(470, 460, 90, 20, '#e0a33a', 4) + big(380, 360, 'plastic: hold it here', 27) + big(660, 448, 'metal pins', 27), 'Metal for electricity, plastic for your hand')
def ctest(y, on, scr):
    c = '#f08ab0'; b = clip(0, 0, c, 0, 2.2)
    if scr: b += line([(26, 24), (46, 24)], 11, f'stroke="{STL}"') + line([(118, 24), (138, 24)], 11, f'stroke="{STL}"')
    b += wire([(36, 110), (36, 54)], RED) + bare(36, 54, 36, 32) + wire([(128, 110), (128, 54)]) + bare(128, 54, 128, 32)
    return sc(b, 130, y) + bulb(560, y + 90, on, 1.1)
save('expl.6.2', ctest(150, False, False) + ctest(390, True, True) + big(420, 130, 'wires on the pink plastic', 27)[:0] + big(400, 292, 'on the plastic: dark', 27) + big(410, 540, 'on the scraped spots: it lights', 27), 'A steel clip with a plastic coat')
def wsw(x, on): return rect(x - 130, 150, 260, 300, '#ffffff', 16) + wire([(x, 560), (x, 400)], RED) + bare(x, 400, x, 380) + wire([(x, 130), (x, 200)]) + bare(x, 200, x, 222) + circ(x, 378, 13, '#e0a33a') + circ(x, 226, 13, '#e0a33a') + line([(x, 378), (x if on else x + 86, 240 if on else 260)], 15, f'stroke="{CU}"')
save('expl.7.0', wsw(200, False) + wsw(600, True) + big(200, 502, 'off', 32, RED, 'end')[:0] + big(110, 200, 'OFF', 30, RED) + big(510, 200, 'ON', 30, GRN) + big(130, 300, 'air', 27) + big(690, 300, 'they', 27)[:0] + big(532, 320, 'they', 26) + big(532, 350, 'touch', 26) , 'Inside the switch on the wall')
save('expl.7.1', mini(210, 280, .5, on=False, sw=False) + mini(590, 280, .5, on=True, sw=True) + big(210, 420, 'clip away: a gap', 28) + big(590, 420, 'clip on both pins', 28) + big(210, 456, 'the bulb is dark', 28) + big(590, 456, 'the bulb lights', 28), 'A paper clip as a switch')
def inside(way, seed=4):
    R = random.Random(seed); b = f'<rect x="40" y="130" width="720" height="340" fill="#f7d9bd" stroke="{INK}" stroke-width="5"/>'
    for r in range(3):
        for c in range(6): b += circ(100 + c * 120 + (r % 2) * 30 - 10, 190 + r * 110, 29, '#dd9a63')
    for r in range(3):
        for c in range(5):
            x, y = 165 + c * 120 + (r % 2) * 20, 245 + (r * 110 if r < 2 else -94); a = 180 if way else R.choice([0, 180]) if r == 2 else R.choice([0, 45, 90, 135, 180, 225, 270, 315])
            dx, dy = 40 * math.cos(math.radians(a)), 40 * math.sin(math.radians(a)); b += arrow(x, y, x + dx, y + dy, 4, BLUE, 12) + dot(x, y, 11, BLUE)
    return b
key2 = circ(190, 520, 18, '#dd9a63') + big(218, 529, 'atom (stays)', 26, INK, 'start') + dot(480, 520, 10, BLUE) + big(500, 529, 'electron (moves)', 26, INK, 'start')
save('expl.8.0', inside(False) + key2, 'Inside a copper wire, without a battery')
def dots(pts, step=34, r=8):
    b = ''
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = int(math.hypot(x2 - x1, y2 - y1) // step)
        for k in range(n): t = (k + .5) / n; b += dot(round(x1 + (x2 - x1) * t, 1), round(y1 + (y2 - y1) * t, 1), r, BLUE)
    return b
def eloop(on=True):
    L, R, T, B2 = 130, 670, 250, 460; P = [(304, B2), (L, B2), (L, T), (352, T)]; P2 = [(448, T), (R, T), (R, B2), (496, B2)]
    w = ''.join(path('M' + ' L'.join(f'{x},{y}' for x, y in p), w=30, col=INK) + path('M' + ' L'.join(f'{x},{y}' for x, y in p), w=23, col='#f7d9bd') for p in (P, P2))
    return w + dots(P) + dots(P2) + hold(400, B2) + bhold(400, T + 13, on, 1.15) + ''.join(dot(400 + a, 148 + (4 if a else 0), 5, BLUE) for a in (-12, 0, 12))
ear = arrow(90, 420, 90, 300, 5, BLUE) + arrow(190, 205, 310, 205, 5, BLUE) + arrow(500, 205, 620, 205, 5, BLUE) + arrow(712, 300, 712, 420, 5, BLUE)
save('expl.8.1', eloop() + ear + big(400, 345, 'electrons (blue) everywhere,', 26, BLUE) + big(400, 377, 'all drifting the same way', 26, BLUE), 'Join a battery, and they all start together', 'Very much enlarged, and really far more of them')
save('expl.8.2', rect(150, 220, 500, 70, '#dff0f7', 10) + ''.join(circ(185 + k * 66, 255, 30, [BLUE, GRN, YEL, RED][k % 4]) for k in range(8))[:-0 or None] + circ(70, 255, 30, '#b05aa0') + arrow(104, 255, 146, 255) + circ(720, 380, 30, RED) + path('M664,262 Q710,275 718,335', w=6, col=RED) + head(719, 340, 85, RED, .7) + big(90, 200, 'push one in', 27) + big(620, 440, 'and another', 27) + big(620, 472, 'one falls out', 27), 'A tube that’s full of marbles')
save('expl.9.0', eloop() + ear + ''.join(arrow(400 + 60 * math.sin(math.radians(a)), 140 - 60 * math.cos(math.radians(a)), 400 + 105 * math.sin(math.radians(a)), 140 - 100 * math.cos(math.radians(a)), 9, '#e8a317') for a in (-75, 75)) + big(180, 120, 'light and heat', 27, '#a86d00') + big(630, 120, 'go out here', 27, '#a86d00') + big(400, 345, 'the electrons go round', 26, BLUE) + big(400, 377, 'and come back', 26, BLUE), '', 'Energy leaves at the bulb. Electrons don’t.')
def cellbox(x, full): return rect(x - 130, 150, 260, 300, '#ffffff', 18) + rect(x - 30, 130, 60, 22, STL, 5) + ''.join(dot(x - 96 + (k % 6) * 24, 205 + (k // 6) * 42, 8, BLUE) for k in range(30)) + rect(x + 52, 180, 48, 240, '#f2f2f2', 6) + (rect(x + 52, 184, 48, 236, YEL, 6) if full else rect(x + 52, 404, 48, 16, YEL, 4))
save('expl.9.1', cellbox(210, True) + cellbox(590, False) + big(210, 490, 'new battery', 29) + big(590, 490, 'flat battery', 29) + dot(170, 538, 9, BLUE) + big(190, 548, 'electrons: the same', 26, BLUE, 'start') + rect(450, 526, 24, 24, YEL, 3) + big(486, 548, 'energy: nearly gone', 26, '#a86d00', 'start'), 'What is missing in a flat battery?')
def tl(x, y): return rect(x - 62, y - 8, 124, 16, '#fff7c0', 8) + ''.join(line([(x + k, y + 20), (x + k, y + 38)], 5, f'stroke="{YEL}"') for k in (-40, 0, 40))
bell = lambda x, y: path(f'M{x-34},{y+26} C{x-26},{y+6} {x-34},{y-34} {x},{y-36} C{x+34},{y-34} {x+26},{y+6} {x+34},{y+26}Z', YEL, 4, INK) + circ(x, y + 32, 9, CU) + path(f'M{x+48},{y-20} q14,16 0,34 M{x-48},{y-20} q-14,16 0,34', w=4, col=INK)
iron = lambda x, y: path(f'M{x-60},{y+28} L{x+62},{y+28} C{x+56},{y-10} {x+10},{y-18} {x-44},{y-14}Z', '#8fa0b8', 4, INK) + path(f'M{x-36},{y-16} C{x-30},{y-52} {x+24},{y-48} {x+28},{y-10}', w=10, col=BLK)
fridge = lambda x, y: rect(x - 34, y - 56, 68, 112, '#e6edf4', 8) + line([(x - 34, y - 18), (x + 34, y - 18)], 4) + line([(x + 20, y - 42), (x + 20, y - 30)], 5) + line([(x + 20, y - 4), (x + 20, y + 18)], 5)
fan = lambda x, y: ''.join(sc(el(0, -36, 14, 34, '#3fa79a'), x, y, 1, a) for a in (0, 120, 240)) + circ(x, y, 12, STL)
save('expl.10.0', ''.join(sc(f(0, 0), x, y, 1.25) + big(x, y + 102, a, 26) + big(x, y + 132, b, 26, RED) for f, a, b, x, y in ((tl, 'tube light', 'light', 150, 160), (bell, 'doorbell', 'sound', 400, 160), (iron, 'iron', 'heat', 650, 160), (fridge, 'fridge', 'cold', 270, 410), (fan, 'fan', 'movement', 530, 410))), '', '')
def twob(key, fl, title, foot, volts):
    b = batt(250, 400, 1.5) + batt(480, 400, 1.5, fl) + arrow(190, 330, 320, 330, 9) + (arrow(560, 330, 420, 330, 9) if fl else arrow(420, 330, 560, 330, 9))
    b += wire([(366 + 232 + 4, 400), (690, 400), (690, 250), (448, 250)], RED) + wire([(352, 250), (80, 250), (80, 400), (136, 400)]) + bhold(400, 264, not fl, 1.0) + big(365, 480, volts, 34, RED)
    save(key, b, title, foot)
twob('expl.11.0', False, 'Both push the same way', 'The bulb is brighter than with one battery', '1.5 + 1.5 = 3 volts')
twob('expl.11.1', True, 'They push against each other', 'Nothing moves, and the bulb is dark', '1.5 − 1.5 = 0 volts')
body = circ(170, 130, 46, SKIN) + el(170, 112, 30, 18, '#f0a8b8') + path('M130,180 L210,180 L204,360 L136,360Z', '#e88a3a', 4, INK) + path('M138,360 L134,530 L110,545 L160,545 L170,380 L180,545 L230,545 L206,530 L202,360Z', '#5a6fae', 4, INK) + path('M170,120 L170,360 L192,430 L196,535 L222,540', w=7, col=YEL) + big(260, 110, 'brain', 26, INK, 'start') + big(246, 560, 'toe', 26, INK, 'start') + big(228, 300, 'nerve', 26, INK, 'start')
nrv = rect(400, 180, 370, 300, '#e6f3fa', 14) + rect(400, 270, 370, 120, '#fbe3c0', 0) + ''.join(circ(430 + k * 56, 222, 16, RED) + big(430 + k * 56, 231, '+', 24, '#fff') for k in range(6) if k not in (2, 3)) + ''.join(circ(542 + k * 56, 330, 16, RED) + big(542 + k * 56, 339, '+', 24, '#fff') for k in range(2)) + arrow(542, 240, 542, 306, 5) + arrow(598, 240, 598, 306, 5) + big(585, 165, 'outside the nerve cell', 25) + big(480, 380, 'inside', 25) + arrow(480, 440, 700, 440, 7, '#a86d00') + big(590, 424, 'the signal moves on', 25, '#a86d00')
save('expl.12.0', body + nrv + big(585, 520, '+ is a charged particle', 25, RED), 'A signal from your brain to your toe')
def tmn(x, fold):
    b = path(f'M{x-20},520 C{x-20},440 {x-10},380 {x+10},300', w=8, col='#5a8a3a') + path(f'M{x+10},300 L{x+10},140', w=6, col='#5a8a3a')
    for k in range(6):
        y = 290 - k * 26; a = 72 if fold else 12
        b += sc(el(34, 0, 34, 9, '#57a84a'), x + 10, y, 1, -a) + sc(el(-34, 0, 34, 9, '#57a84a'), x + 10, y, 1, a)
    return b
save('expl.12.1', tmn(190, False) + tmn(570, True) + point(640, 120, .7, -110)[:0] + sc(point(0, 0, .8, -90), 600, 130) + arrow(540, 180, 540, 320, 6, '#e8a317') + big(180, 560, 'before', 29) + big(590, 560, 'after a touch', 29) + big(440, 240, 'signal', 26, '#a86d00'), 'A touch-me-not')
pile = ''.join(rect(290, 470 - k * 28, 220, 28, ['#c9743a', '#a9d6ee', '#aeb6c4'][k % 3], 4) for k in range(12)) + wire([(510, 484), (620, 484), (650, 420)], BLK) + wire([(400, 162), (400, 120), (560, 120), (650, 200)], RED)
save('expl.12.2', pile + ''.join(rect(60, 230 + k * 70, 40, 28, c, 4) + big(112, 254 + k * 70, t, 26, INK, 'start') for k, (c, t) in enumerate((('#aeb6c4', 'zinc'), ('#a9d6ee', 'salty cloth'), (CU, 'copper')))) + big(680, 250, 'the two ends', 26), 'Volta’s pile, the first battery')
# ------------------------------------------------------------- flashcards
save('term.0', fan(400, 330)[:0] + sc(line([(0, -190), (0, -20)], 9) + ''.join(el(a, 6, 110, 20, '#3fa79a') for a in (-130, 130)) + el(0, 26, 30, 52, '#3fa79a')[:0] + circ(0, 0, 34, STL) + path('M-90,70 C-40,100 40,100 90,70', w=6, col=RED) + head(92, 66, -40, RED, .8), 300, 290) + rect(20, 88, 760, 12, '#b9c3d3', 0) + wire([(300, 100), (690, 100), (690, 360)], RED) + sw1(690, 410) + head(500, 100, 180) + big(300, 440, 'fan', 28) + big(690, 500, 'switch', 28) + big(500, 150, 'electricity', 27, RED))
save('term.1', batt(400, 300, 3) + big(640, 430, 'plus', 30) + big(150, 430, 'minus', 30), 'A battery')
save('term.2', batt(400, 190, 1.7) + big(400, 280, 'one cell', 31) + batt(262, 420, 1.7) + batt(524, 420, 1.7) + big(400, 510, 'two cells joined: for scientists, a battery', 30))
save('term.3', batt(400, 320, 2.8) + arrow(640, 180, 628, 290) + arrow(150, 180, 176, 290) + big(620, 160, 'plus terminal', 30) + big(180, 160, 'minus terminal', 30) + big(620, 420, 'the bump', 27) + big(180, 420, 'the flat end', 27))
save('term.4', loop(True, arrows=True), 'A circuit: all the way round')
save('term.5', loop(True) + tick(400, 370, 1.3), 'Complete: no gap')
save('term.6', loop(False, 'b') + big(600, 540, 'gap', 32, RED) + cross(400, 360, 1.2), 'Broken: there’s a gap')
save('term.7', sc(bulb(0, 0, False), 330, 520, 3) + ''.join(line([a, b_], 3) + big(b_[0] + 8, b_[1] + 9, t, 29, INK, 'start') for a, b_, t in (((440, 210), (550, 170), 'glass'), ((372, 266), (550, 280), 'filament'), ((392, 430), (550, 420), 'metal side'), ((352, 522), (550, 530), 'tip'))))
save('term.8', pswitch(220, 330, False, 1.3) + pswitch(580, 330, True, 1.3) + bulb(220, 230, False, 1) + bulb(580, 230, True, 1) + big(220, 450, 'open: off', 31) + big(580, 450, 'closed: on', 31), 'A switch')
def testr(item, on, bq=False, title='', foot='', key=''):
    b = wire([(304, 240), (110, 240), (110, 450), (190, 450)], BLK) + wire([(680, 240), (700, 240), (700, 450), (620, 450)], RED) + wire([(496, 240), (560, 240)], RED)
    b += bare(190, 450, 262, 472) + bare(620, 450, 548, 472) + hold(400, 240) + bhold(620, 255, on, 1.1) + item + (q(740, 170) if bq else '')
    save(key, b, title, foot)
testr(sc(el(-120, 0, 52, 34, STL) + rect(-76, -9, 260, 18, STL, 9), 400, 480), True, False, 'Steel lets electricity through', 'A conductor closes the gap', 'term.9')
save('term.10', rect(70, 230, 440, 130, '#3a7bd0', 40) + rect(480, 262, 250, 66, CU, 12) + big(280, 200, 'plastic: the insulator', 31) + big(610, 235, 'copper', 31), 'Plastic keeps the electricity in')
save('term.11', socket(250, 300, 2) + sc(plug(0, 0, 1.8, 180), 520, 300) + sc(poly([(0, -50), (56, 46), (-56, 46)], YEL) + big(0, 36, '!', 60), 690, 170) + big(400, 490, '230 volts from the wall. It can kill.', 32, RED))
save('term.12', f'<rect x="120" y="170" width="40" height="16" fill="{BLUE}"/>' + big(180, 190, 'battery: 1.5 V', 31, BLUE, 'start') + big(120, 245, 'wall socket: 230 V', 31, RED, 'start') + sc(zig, 0, 10), 'Volts: how hard it pushes', 'The red line goes on and on: 150 times as long')
save('term.13', inside(True) + key2, 'Electrons drifting in a metal wire')
save('term.14', sc(sh(0) + batt(0, 0, 1.5), 400, 400, 1.35) + ''.join(path(f'M{330+k*70},150 q-12,-18 0,-34 t0,-30', w=6, col=RED) for k in range(3)) + cross(690, 160, 1.5) + big(400, 520, 'no bulb in the loop: it gets hot', 31, RED))
save('term.15', rect(-20, 220, 420, 70, '#3a7bd0', 20) + path('M180,218 L206,236 L196,258 L226,292 L270,292 L252,262 L268,240 L246,218Z', CU, 4, INK) + sc(handf(0, 0, False), 640, 400, 1, 180) + cross(470, 250, 1.4) + big(210, 190, 'bare copper', 30, RED) + big(590, 500, 'keep your hand away', 30), 'Electric shock')
# ------------------------------------------------------------- things needed
L = lambda *a: list(a)
W3 = (swire(0, -10, RED, 3), '3 wires')
things('a1', L((B, 'AA battery'), (BB, 'torch bulb'), (swire(0, 0), 'one wire'), (note(0, 0), 'notebook, pencil')))
things('a2', L((note(0, 0), 'big paper, pencil'), (crayons(0, 0), 'coloured pencils')))
things('a3', L((note(0, 0), 'notebook, pencil'), (paper(0, 0), 'paper for a poster')))
things('a4', L((torch(0, 0, .5), 'a torch that opens'), (cloth(0, 0), 'a cloth')))
things('a5', L((BH, 'battery in a holder'), (BU, 'bulb in a holder'), W3, (pins(0, 0), 'pins, paper clip'), (cardb(0, 0), 'cardboard'), (tape(0, 0), 'tape')))
things('a6', L((string(0, 0), 'string, 4 metres'), (people(0, 0), '2 people or more')))
things('e1', L((BH, 'battery'), (sc(BU, 0, 4, .72), 'bulb in holder'), W3, (tape(0, 0), 'tape'), (spoon(0, 0, .8), 'spoon'), (coin(0, 0, .9), 'coin'), (clip(-40, 0), 'plain clip'), (clip(-40, 0, '#f08ab0'), 'coated clip'), (foil(0, 0, .8), 'foil'), (key(0, 0, .8), 'key'), (stick(0, 0, .8), 'wooden stick'), (ruler(0, 0, .8), 'plastic ruler'), (band(0, 0, .7), 'rubber band'), (paper(0, 0, .8), 'paper'), (bangle(0, 0, .8), 'glass bangle'), (pencil(0, 0, .8), 'pencil')))
things('e2', L((BH, 'battery in a holder'), (BU, 'bulb in a holder'), W3, (coilw(0, 0), '2 metre wire')))
things('e3', L((hold(0, -26, .62) + hold(0, 24, .62), '2 batteries in holders'), (BU, 'bulb in a holder'), W3))
things('p1', L((BH, 'battery'), (BH, 'second battery'), (sc(BU, 0, 4, .8), 'bulb in a holder'), (coilw(0, 0), '2 metres of wire'), (pswitch(0, 0, False, .6), 'paper clip switch'), (sbox(0, 0), 'shoebox'), (cpaper(0, 0), 'coloured paper'), (glue(-30, 0) + scis(36, 0), 'glue, scissors'), (tape(0, 0), 'tape')))
things('c1', L((BH, 'battery in a holder'), (BU, 'bulb in a holder'), (swire(0, 0, RED, 2), '2 wires'), (rect(-70, -18, 140, 36, CARD, 3), 'thick cardboard'), (foil(-20, -14, .7) + tape(30, 14), 'foil, tape'), (clip(-50, -12) + pencil(0, 26, .8, False), 'paper clip, pencil')))
things('c2', L((BH, 'battery in a holder'), (BU, 'bulb in a holder'), (swire(0, 0, RED, 2), '2 wires'), (cardb(-16, -12, .9) + cardb(14, 12, .9), '2 cardboard squares'), (foil(-20, -14, .7) + tape(30, 14), 'foil, tape'), (sponge(0, 0), 'sponge with a hole')))
pc = lambda x, y, t, c='#ffffff', s=1, rot=0: sc(rect(-46, -62, 92, 124, c, 8) + big(0, 48, t, 21 if len(t) > 6 else 24), x, y, s, rot)
CB = lambda x, y, s=1: pc(x, y, 'battery', '#dcebfa', s) + batt(x, y - 16 * s, .5 * s)
CU_ = lambda x, y, s=1: pc(x, y, 'bulb', '#fff3c2', s) + bulb(x, y + 22 * s, True, .5 * s)
CW = lambda x, y, s=1: pc(x, y, 'wire', '#fff', s) + sc(swire(0, 0), x, y - 14 * s, .55 * s)
CS = lambda x, y, s=1: pc(x, y, 'spoon', '#fff', s) + spoon(x, y - 14 * s, .55 * s)
CG = lambda x, y, s=1: pc(x, y, 'GAP!', '#fbd0c8', s) + cross(x, y - 14 * s, .7 * s)
CR = lambda x, y, s=1: pc(x, y, 'stick', '#fbe2d8', s) + stick(x, y - 14 * s, .55 * s)
CX = lambda x, y, s=1: pc(x, y, 'switch', '#dff0dc', s) + sc(pswitch(0, 0, True, .33), x, y - 14 * s, s)
save('flow.g1', CB(150, 300, 1.5) + CW(315, 300, 1.5) + CU_(480, 300, 1.5) + CG(645, 300, 1.5), 'Build a loop, card by card')
save('flow.g2', rect(110, 150, 250, 330, '#cdeac6', 18) + rect(440, 150, 250, 330, '#f6c4ba', 18) + tick(235, 260, 2) + cross(565, 260, 2) + big(235, 420, 'SAFE', 44, '#226b33') + big(565, 420, 'DANGER', 44, RED))
# ------------------------------------------------------------- the steps
save('setup.a1.0', batt(190, 260, 1.7) + bulb(430, 340, False, 1.5) + swire(650, 270) + q(400, 480, 90) + big(190, 350, 'battery', 29) + big(430, 385, 'bulb', 29) + big(650, 350, 'wire', 29), 'How do they go together?')
save('setup.a1.1', sc(bulb(0, 0, False), 330, 500, 2.9) + ''.join(line([a, b_], 4) + big(b_[0] + 8, b_[1] + 10, t, 32, RED, 'start') for a, b_, t in (((392, 420), (530, 400), 'the side'), ((352, 502), (530, 510), 'the tip'))), 'The two metal parts of the bulb')
save('setup.a1.2', rect(60, 130, 320, 330, '#ffffff', 10) + rect(420, 130, 320, 330, '#ffffff', 10) + big(220, 320, 'your drawing', 30, '#8a93a6') + big(580, 320, 'your drawing', 30, '#8a93a6') + tick(220, 500, 1.1) + cross(580, 500, 1.1) + point(310, 350, .7) + point(670, 350, .7), 'Follow the path with your finger')
def sheet(extra): return rect(90, 90, 620, 430, '#ffffff', 8) + line([(400, 90), (400, 520)], 4) + line([(90, 210), (710, 210)], 4) + big(245, 160, 'Plugged into the wall', 27) + big(555, 160, 'Runs on batteries', 27) + extra
save('setup.a2.0', sheet(big(400, 560, 'My guess: ___ things', 31, RED)))
rem = lambda x, y: rect(x - 34, y - 90, 68, 180, '#3b3f55', 14) + circ(x, y - 62, 10, RED) + ''.join(circ(x + a, y + b, 8, '#dfe4ec') for a in (-14, 14) for b in (-30, -4, 22))
save('setup.a2.1', rect(60, 300, 150, 120, RED, 12) + rect(84, 190, 102, 110, '#dfe4ec', 10) + big(135, 462, 'mixer', 28) + cwire('M210,380 C260,420 270,300 310,300') + sc(plug(0, 0, .9, 0), 330, 300)[:0] + socket(340, 300, .9) + big(330, 400, 'a plug: wall', 28) + sc(rect(-60, -130, 120, 260, '#3b3f55', 18) + rect(-44, -70, 88, 150, '#8a93a6', 6) + batt(-20, 5, .8, False, -90) + batt(22, 5, .8, False, 90), 600, 290) + big(600, 462, 'a little door: batteries', 28), '', 'Look, but don’t touch the plug')
save('setup.a2.2', sheet(''.join(sc(f, x, y, .62) + big(x + 50, y + 9, t, 25, INK, 'start') for f, x, y, t in ((fan(0, 0), 140, 270, 'movement'), (fridge(0, 0), 140, 370, 'cold'), (tl(0, 0), 150, 465, 'light'), (circ(0, 0, 50, '#ffffff') + line([(0, 0), (0, -30)], 5) + line([(0, 0), (22, 10)], 5), 455, 270, 'movement'), (torch(0, 0, .55), 460, 370, 'light')))), 'What does each one make?')
save('setup.a3.0', rect(70, 120, 380, 390, '#ffffff', 8) + big(260, 180, 'Rule 1', 34, RED) + big(260, 250, 'Only grown-ups', 29) + big(260, 288, 'plug things in', 29) + big(260, 326, 'and pull them out.', 29) + big(260, 400, 'Why? It can kill.', 29, TEAL) + batt(610, 200, 1.1) + big(610, 265, '1.5 volts', 28) + socket(610, 380, 1) + big(610, 480, '230 volts', 28, RED), 'The first rule, with its reason')
tap = path('M-50,40 L-50,-20 Q-50,-50 -14,-50 L10,-50 L10,-24', w=16, col='#8fa0b8') + sc('<path class="o" d="M0,-18 C10,-4 13,3 13,9 A13,13 0 0 1 -13,9 C-13,3 -10,-4 0,-18Z" fill="#7cc4ee"/>', 10, 6)
save('setup.a3.1', rect(25, 100, 240, 400, '#fff', 14) + rect(280, 100, 240, 400, '#fff', 14) + rect(535, 100, 240, 400, '#fff', 14) + sc(tap, 100, 260, 1.2) + socket(190, 250, .8) + rect(290, 225, 220, 40, '#3a7bd0', 14) + path('M376,223 L392,236 L386,250 L402,267 L430,267 L420,248 L428,236 L416,223Z', CU, 4, INK) + rect(560, 300, 190, 60, '#f3f4f8', 10) + ''.join(rect(570 + k * 46, 250, 34, 54, BLK, 6) + cwire(f'M{587+k*46},250 L{587+k*46},{200-k*8}', BLK, 5) for k in range(4)) + big(145, 440, 'water near it', 27) + big(400, 440, 'a cracked wire', 27) + big(655, 440, 'too many plugs', 27), 'What could go wrong here?')
save('setup.a3.2', rect(160, 90, 480, 440, '#ffffff', 10) + big(400, 140, 'Our safety rules', 32, RED) + ''.join(big(200, 200 + k * 68, f'{k+1}.', 29, INK, 'start') + line([(330, 183 + k * 68), (600, 183 + k * 68)], 4, 'stroke="#9fb2c8"') + line([(330, 203 + k * 68), (540, 203 + k * 68)], 4, 'stroke="#9fb2c8"') for k in range(5)) + sc(tap, 275, 190, .4) + sc(rect(-40, -10, 80, 20, '#3a7bd0', 8) + rect(-8, -10, 18, 20, CU, 0), 275, 258, .7) + socket(275, 324, .36) + sc(poly([(0, -60), (44, 0), (0, 64), (-44, 0)], '#e2557a'), 275, 394, .38) + circ(275, 462, 18, STL) + big(275, 471, '+', 24), '', 'Write the reason after each rule')
TP = ((hold(0, 0, .001) + batt(0, 0, .75) , 'battery'), (batt(0, 0, .75), 'battery'), (path('M-34,0 l10,-22 l14,44 l14,-44 l14,44 l14,-44 l8,22', w=7, col='#8a93a6'), 'spring'), (rect(-60, -26, 120, 52, '#8fa0b8', 8), 'case'), (rect(-40, -6, 80, 22, BLK, 5) + rect(-16, -24, 40, 20, RED, 5), 'switch'), (bulb(0, 52, False, .85), 'bulb or LED'), (path('M-40,-44 L40,-44 L16,40 L-16,40Z', '#e8edf5', 4, INK), 'shiny cup'))
save('setup.a4.0', rect(30, 80, 740, 470, '#8fc1b5', 20) + ''.join(sc(f, x, y, 1.1) + big(x, y + 90, t, 27) for (f, t), (x, y) in zip(TP, ((130, 180), (310, 180), (490, 180), (670, 180), (190, 400), (400, 400), (610, 400)))), 'The parts of a torch')
save('setup.a4.1', rect(40, 90, 350, 440, '#e3f2dc', 16) + rect(410, 90, 350, 440, '#fbe2d8', 16) + big(215, 140, 'metal', 32, GRN) + big(585, 140, 'plastic or rubber', 32, RED) + q(215, 360, 110) + q(585, 360, 110), 'Which parts go where?', 'Electricity can go only through metal')
def tcut(red=True, fl=False, lit=True):
    b = rect(80, 220, 470, 150, '#dfe6ef', 12) + poly([(550, 220), (640, 170), (700, 170), (700, 420), (640, 420), (550, 370)], '#eef3f8') + rect(60, 220, 24, 150, '#8fa0b8', 6)
    b += path('M86,295 l8,-30 l12,60 l12,-60 l12,60 l8,-30', w=6, col='#8a93a6') + batt(236, 295, 1.28) + batt(436, 295, 1.28, fl) + sc(bulb(0, 0, lit), 538, 295, .9, 90) + rect(300, 196, 90, 22, RED, 6)
    if red: b += path('M560,272 L545,238 L96,238 L78,295', w=7, col=RED) + head(440, 238, 180) + head(180, 238, 180) + head(330, 295, 0, RED, .8)[:0]
    return b
save('setup.a4.2', tcut() + big(345, 180, 'switch', 27) + big(345, 410, 'two batteries', 27) + big(110, 410, 'spring', 27) + big(620, 460, 'bulb or LED', 27) + big(200, 205, 'metal case', 27), 'The loop inside a torch', 'From the front battery through the bulb, and back')
pinb = lambda plate, c: rect(200, 170, 400, 260, plate, 6) + cwire('M40,300 C90,260 130,330 290,300', RED) + cwire('M510,300 C640,330 700,260 760,300') + bare(270, 300, 310, 300) + bare(490, 300, 530, 300) + circ(310, 300, 30, STL) + circ(490, 300, 30, STL) + c
save('setup.a5.0', pinb(CARD, clip(310, 300, rot=-45, s=2.4)) + arrow(400, 470, 312, 470, 5) + arrow(400, 470, 488, 470, 5) + big(400, 515, '2 centimetres', 29) + big(660, 380, 'pin', 28) + line([(640, 372), (516, 314)], 3) + big(300, 150, 'paper clip', 28), 'Two pins and a clip')
save('setup.a5.1', loop(False, sw=False) + path('M600,368 Q606,420 650,420', w=6, col=RED) + head(654, 420, 0, RED, .7)[:0] + head(648, 418, -10, RED, .7) + big(400, 530, 'battery', 27) + big(530, 360, 'swing it', 27, RED) + q(520, 180), 'One loop with your switch')
save('setup.a5.2', pinb('#c3cad6', clip(310, 300, rot=-45, s=2.4)) + big(400, 410, 'steel plate', 30) + q(400, 530, 80), 'Would it still work?')
save('setup.a5.3', rect(50, 120, 330, 360, '#2c3366', 16) + rect(420, 120, 330, 360, '#2c3366', 16) + bulb(215, 380, True, 1.2) + bulb(510, 380, True, 1) + bulb(660, 380, True, 1) + big(215, 530, 'one flash: yes', 31) + big(585, 530, 'two flashes: no', 31), 'Talk with your light')
def ring(arrows=False, drop=False):
    b = ''; P = [(400 + 230 * math.sin(math.radians(a)), 310 - 175 * math.cos(math.radians(a))) for a in (0, 72, 144, 216, 288)]
    b += f'<ellipse cx="400" cy="310" rx="185" ry="130" fill="none" stroke="#b05aa0" stroke-width="9"/>'
    for k, (x, y) in enumerate(P): b += circ(x, y, 42, [RED, '#3fa79a', YEL, '#7a68c8', '#e88a3a'][k]) + circ(x, y, 24, '#2b2233') + ''.join(circ(400 + (x - 400) * .82 + s * (18 if abs(y - 310) > 90 else 0), 310 + (y - 310) * .78 + s * (18 if abs(y - 310) <= 90 else 0), 10, SKIN) for s in (-1, 1))
    b += big(400, 88, 'battery', 30, RED) + big(P[2][0] + 66, P[2][1] + 70, 'bulb', 30, '#a86d00')
    if arrows: b += ''.join(head(400 + 185 * math.sin(math.radians(a)), 310 - 130 * math.cos(math.radians(a)), a, BLUE, .9) for a in (36, 108, 180, 252, 324))
    return b
save('setup.a6.0', ring() + big(400, 318, 'the string', 28, '#8a3f7c'), '', 'Seen from above')
save('setup.a6.1', ring(True) + big(400, 300, 'the whole string', 27, BLUE) + big(400, 332, 'moves at once', 27, BLUE), '', 'Bulb, say ‘now’ when you feel it')
save('setup.a6.2', f'<ellipse cx="250" cy="300" rx="160" ry="110" fill="none" stroke="#b05aa0" stroke-width="10"/>' + big(250, 295, 'as long', 29, '#8a3f7c') + big(250, 328, 'as before', 29, '#8a3f7c') + face(600, 260, 1.6, long=False, top=RED) + sc('<path class="o" d="M0,-18 C10,-4 13,3 13,9 A13,13 0 0 1 -13,9 C-13,3 -10,-4 0,-18Z" fill="#7cc4ee"/>', 668, 226) + big(600, 490, 'the battery', 29, RED), 'What got used up?')
def tester0(key, ends, title, foot, bq=False):
    b = wire([(304, 230), (110, 230), (110, 450), (300, 450)], BLK) + wire([(496, 230), (560, 230)], RED) + wire([(680, 230), (710, 230), (710, 450), (500, 450)], RED) + bare(300, 450, 340, 450) + bare(500, 450, 460, 450) + hold(400, 230) + bhold(620, 245, False, 1.1)
    save(key, b + ends, title, foot)
tester0('setup.e1.0', big(400, 510, 'the gap', 31, RED) + big(400, 310, 'battery', 27) + big(620, 300, 'bulb', 27), 'Your tester', 'Touch the two ends together. Does the bulb light?')
TW = (spoon(0, 0, .8), coin(0, 0, .8), clip(-40, 0), clip(-40, 0, '#f08ab0'), foil(0, 0, .8), key(0, 0, .8), stick(0, 0, .8), ruler(0, 0, .8), band(0, 0, .7), paper(0, 0, .7), bangle(0, 0, .7), pencil(0, 0, .8))
save('setup.e1.1', ''.join(sc(f, 110 + (k % 6) * 116, 150 + (k // 6) * 110, .82) for k, f in enumerate(TW)) + rect(50, 350, 330, 170, '#fff3c2', 14) + rect(420, 350, 330, 170, '#dfe4ec', 14) + big(215, 400, 'will light', 32) + big(585, 400, 'won’t light', 32) + q(215, 490) + q(585, 490), 'Make two piles. What’s your guess?')
testr(rect(230, 466, 340, 50, '#ffffff', 12) + big(400, 503, 'the thing you test', 27), False, True, 'Press both ends on it', 'as far apart as your thumb is wide', 'setup.e1.2')
pclip = clip(0, 0, '#f08ab0', 0, 2.3)
save('setup.e1.3', clip(100, 200, STL, 0, 2.3) + sc(pclip, 490, 200) + sc(pclip + line([(28, 25), (48, 25)], 12, f'stroke="{STL}"') + line([(122, 25), (142, 25)], 12, f'stroke="{STL}"'), 300, 410) + big(200, 290, 'plain', 30) + big(590, 290, 'with a plastic coat', 30) + big(400, 505, 'scraped in two places', 30), 'Both are steel inside')
save('setup.e1.4', rect(50, 170, 330, 290, '#e3f2dc', 16) + rect(420, 170, 330, 290, '#fbe2d8', 16) + big(215, 225, 'conductors', 33, GRN) + big(585, 225, 'insulators', 33, RED) + big(215, 300, 'let electricity', 27) + big(215, 332, 'through', 27) + big(585, 300, 'stop it', 27) + q(215, 430) + q(585, 430), 'Sort again, by what the bulb did')
j = lambda x, y, n: N(x, y, n)
twist = lambda x, y: ''.join(line([(x - 6, y + k), (x + 6, y + k + 6)], 5, f'stroke="{CU}"') for k in (-14, -4, 6))
save('setup.e2.0', loop(True) + twist(130, 355) + j(560, 420, '1') + j(290, 205, '2') + j(180, 355, '3'), 'One loop with three wires', 'Follow it with your finger')
save('setup.e2.1', loop(False, 'a', bq=True).replace('#eef3f7', '#f4f0dc') + twist(130, 355) + j(290, 205, '2') + big(400, 360, 'guess first', 31, RED), 'Open one place at a time')
save('setup.e2.2', wire([(496, 240), (700, 240), (700, 150), (668, 150)], RED) + hold(400, 240) + bhold(620, 165, False, 1.05) + q(740, 110)+ cwire('M572,150 C480,120 330,100 180,130 C40,170 60,330 180,330 C300,330 260,430 400,430 C560,430 520,330 660,350 C780,380 720,540 560,530 C380,520 200,560 180,460 C170,400 230,300 262,262', BLK) + bare(262, 262, 276, 250) + big(450, 490, '2 metres of wire', 29) + big(190, 215, 'touch it', 27, RED) + big(190, 245, 'here', 27, RED)[:0] , '', '')
def cyc():
    b = circ(240, 300, 92, '#dfe4ec') + circ(590, 300, 56, '#dfe4ec') + circ(240, 300, 14, INK) + circ(590, 300, 12, INK); pts = [(240 + k * 25, 204 + k * 2.6) for k in range(15)] + [(240 + k * 25, 396 - k * 2.6) for k in range(15)] + [(240 - 97 * math.cos(math.radians(a)), 300 + 97 * math.sin(math.radians(a))) for a in range(-75, 80, 15)] + [(590 + 61 * math.cos(math.radians(a)), 300 + 61 * math.sin(math.radians(a))) for a in range(-75, 80, 22)]
    b += ''.join(circ(round(x, 1), round(y, 1), 8, '#6c7690') for x, y in pts)
    return b + line([(240, 300), (300, 400)], 14, f'stroke="{INK}"') + rect(272, 396, 64, 18, RED, 5) + arrow(340, 180, 480, 194, 7, BLUE) + arrow(480, 408, 340, 422, 7, BLUE) + arrow(226, 480, 320, 440, 6)[:0] + big(310, 460, 'pedal', 28) + big(600, 410, 'back wheel', 28)
save('setup.e2.3', cyc(), 'A cycle chain', 'Push the pedal, and all the links move together')
save('setup.e3.0', loop(True).replace('#ffef9a', '#f6e9b8') + big(400, 530, 'one battery, 1.5 volts', 29) + big(560, 170, 'a dim glow', 27, INK, 'start'), 'Remember how bright it is')
save('setup.e3.1', loop(False, n=2, bq=True) + bare(385, 460, 415, 460) + arrow(240, 400, 360, 400, 6) + arrow(440, 400, 560, 400, 6) + big(400, 530, 'red wire joined to black wire', 29), 'Both face the same way')
save('setup.e3.2', loop(False, n=2, flip=(1,), bq=True) + bare(385, 460, 415, 460) + big(500, 535, 'this one faces the other way', 29, RED), 'Turn one battery in its holder')
fist = lambda x, y, d: sc(rect(-34, -28, 62, 56, SKIN, 18) + ''.join(line([(24, k), (10, k)], 3) for k in (-12, 2, 16)) + rect(-100, -24, 68, 48, BLUE, 6), x, y, 1 if d > 0 else 1, 0 if d > 0 else 180)
bk = lambda x, y: rect(x - 60, y - 70, 120, 140, '#3f9b52', 6) + rect(x - 48, y - 58, 96, 116, '#57b86b', 4)
save('setup.e3.3', bk(360, 200) + fist(260, 165, 1) + fist(260, 240, 1) + arrow(450, 200, 600, 200, 9) + bk(400, 430) + fist(300, 430, 1) + fist(500, 430, -1) + big(680, 210, 'it moves', 29) + big(690, 440, 'it stays', 29), 'Two pushes on a book')
room = rect(60, 130, 400, 340, '#c98a5a', 4) + rect(84, 154, 352, 292, '#fff4d8', 2) + rect(84, 400, 352, 46, '#e8b7a0', 0) + rect(120, 200, 80, 80, '#bfe3f5', 2) + line([(160, 200), (160, 280)], 4) + line([(120, 240), (200, 240)], 4) + rect(290, 360, 130, 42, BLUE, 6) + rect(290, 344, 40, 24, '#fff', 5)
plan = lambda x, y, s: sc(rect(-130, -130, 260, 260, '#fff', 6) + line([(-80, 70), (-80, -60), (80, -60), (80, 70), (-80, 70)], 5) + rect(-36, 50, 72, 40, '#dcebfa', 4) + circ(0, -60, 24, '#fff3a8') + rect(58, -14, 44, 44, CARD, 4) + big(0, 118, 'my plan', 27), x, y, s)
save('setup.p1.0', room + plan(630, 300, 1), 'Day 1: the room and the plan', 'Battery, switch, bulb: one loop')
save('setup.p1.1', room + wire([(269, 176), (269, 100), (560, 100), (560, 205)], RED) + wire([(351, 176), (351, 76), (740, 76), (740, 520), (480, 520), (480, 455), (516, 455)], BLK) + wire([(560, 310), (560, 380), (726, 380), (726, 455), (708, 455)], RED) + sc(bhold(0, 0, True, .85), 310, 156, 1, 180) + rect(516, 200, 88, 120, CARD, 5) + circ(560, 222, 12, STL) + circ(560, 298, 12, STL) + clip(560, 222, rot=90) + hold(612, 455) + big(655, 265, 'switch', 27) + big(610, 560, 'battery', 27), '', '')
wavy = lambda x0, n, a, w: 'M' + ' L'.join(f'{x0+k*10},{340 - a*math.sin(k*10/w):.0f}' for k in range(n))
save('setup.c1.0', rect(60, 110, 680, 190, '#fff', 8) + rect(60, 330, 680, 190, '#fff', 8) + sc(path(wavy(110, 59, 50, 62), w=9, col='#8a93a6'), 0, -135) + path('M110,440 L190,380 L270,480 L350,380 L430,480 L510,390 L590,470 L690,400', w=9, col='#8a93a6'), 'Two ideas for a path', 'Which one is harder?')
def game(on, tx, ty):
    b = path('M180,400 ' + ' '.join(f'L{180+k*10},{380 - 45*math.sin(k*10/55):.0f}' for k in range(52)) + ' L690,500 L180,500Z', CARD, 4, INK) + path('M' + ' L'.join(f'{180+k*10},{380 - 45*math.sin(k*10/55):.0f}' for k in range(52)), w=15, col=INK) + path('M' + ' L'.join(f'{180+k*10},{380 - 45*math.sin(k*10/55):.0f}' for k in range(52)), w=10, col='#dde3ec')
    b += wire([(304, 140), (80, 140), (80, 380), (176, 380)], BLK) + wire([(496, 140), (532, 140)], RED) + hold(400, 140) + cwire(f'M642,140 C760,140 770,200 {tx+96},{ty-120}', RED) + bhold(587, 154, on, .98)
    return b + line([(tx + 20, ty - 30), (tx + 96, ty - 122)], 17, 'stroke="#f0b429"') + f'<circle cx="{tx}" cy="{ty-4}" r="24" fill="none" stroke="{INK}" stroke-width="9"/><circle cx="{tx}" cy="{ty-4}" r="24" fill="none" stroke="{STL}" stroke-width="5"/>'
save('setup.c1.1', sc(game(False, 440, 335) + big(310, 320, 'the gap', 29, RED) + arrow(366, 330, 434, 392, 5) + big(430, 478, 'foil path', 28) + big(590, 310, 'wand', 28) + big(400, 205, 'battery', 26), 30, 45, .93), '', 'Battery to foil, battery to bulb, bulb to wand')
save('setup.c1.2', sc(game(True, 440, 410), 30, 45, .93), '', 'They touch, the loop is closed, and the bulb lights')
def press(x, on): return rect(x - 130, 190, 260, 230, '#fff', 14) + rect(x - 40, 130 if not on else 158, 80, 70, RED, 10) + line([(x - 90, 290 if on else 262), (x + 90, 290 if on else 262)], 14, f'stroke="{CU}"') + rect(x - 110, 300, 60, 16, CU, 3) + rect(x + 50, 300, 60, 16, CU, 3) + path(f'M{x},{300 if on else 272} ' + ' '.join(f'l{(-1)**k*16},{(16 if not on else 12)}' for k in range(6)), w=6, col='#6c7690')
save('setup.c2.0', press(210, True) + press(590, False) + big(210, 470, 'pressed: metal touches', 27) + big(590, 470, 'let go: the spring', 27) + big(590, 502, 'opens the gap', 27), 'Inside a doorbell button')
lay = lambda y, c, h=26: path(f'M180,{y} L300,{y-60} L640,{y-60} L520,{y}Z', c, 4, INK) + path(f'M180,{y} L520,{y} L640,{y-60} L640,{y-60+h} L520,{y+h} L180,{y+h}Z', c, 4, INK)
save('setup.c2.1', lay(500, CARD) + lay(478, '#dde3ec', 8) + lay(350, '#f4d04a', 40) + el(410, 320, 62, 20, '#fff6e0') + lay(220, '#dde3ec', 8) + lay(196, CARD) + wire([(180, 482), (80, 482), (80, 540)], RED) + wire([(180, 224), (80, 224), (80, 290)]) + ''.join(big(664, y, t, 25, INK, 'start') for y, t in ((180, 'cardboard'), (212, 'foil'), (330, 'sponge'), (460, 'foil'), (492, 'cardboard'))), 'The layers, pulled apart')
save('setup.c2.2', rect(0, 470, 800, 140, '#e7cfa2', 0) + rect(90, 430, 260, 16, CARD, 2) + rect(90, 446, 60, 18, '#f4d04a', 2) + rect(290, 446, 60, 18, '#f4d04a', 2) + rect(90, 464, 260, 16, CARD, 2) + path('M180,200 L250,200 L250,350 C290,362 330,380 330,428 L180,428Z', '#7a68c8', 4, INK) + rect(174, 110, 82, 100, '#5a6fae', 6) + wire([(350, 438), (424, 438)], RED) + hold(510, 438, .9) + wire([(596, 438), (678, 452)], RED) + wire([(774, 452), (788, 452), (788, 530), (380, 530), (380, 472), (350, 472)]) + bhold(725, 466, True, 1), 'Step on it, and the bulb lights')
save('setup.g1.0', CB(400, 200, 1.3) + ''.join(sc(rect(-46, -62, 92, 124, TEAL, 8) + rect(-34, -50, 68, 100, '#8fc1b5', 5), 180 + k * 100, 430) for k in range(5)) + sc(rect(-46, -62, 92, 124, '#b9c3d3', 8), 690, 190) + sc(rect(-46, -62, 92, 124, '#b9c3d3', 8), 682, 182) + big(690, 290, 'the pile', 27) + big(380, 535, '5 cards in your hand', 29))
save('setup.g1.1', rect(30, 110, 440, 420, '#e3f2dc', 16) + rect(490, 110, 280, 420, '#fbe2d8', 16) + big(250, 155, 'for your own loop', 28) + big(630, 155, 'for the others', 28) + CW(110, 260) + CU_(250, 260) + CS(390, 260) + CX(250, 430) + CG(565, 330) + CR(700, 330), 'Which card goes where?')
save('setup.g1.2', CB(400, 190, 1.15) + CW(590, 240, 1.15) + CU_(590, 440, 1.15) + CW(400, 490, 1.15)[:0] + CS(400, 480, 1.15) + CW(210, 440, 1.15) + head(487, 200, 15) + head(590, 340, 90) + head(495, 470, 170) + head(305, 470, 190) + CX(210, 240, 1.15) + head(210, 340, -90) + head(310, 205, -15), 'A full loop')
save('setup.g1.3', CX(150, 300, 1.7) + pswitch(530, 200, False, 1.2) + pswitch(530, 410, True, 1.2) + big(530, 290, 'open: a gap', 28) + big(530, 500, 'closed: no gap', 28), 'What does a real switch do?')
save('setup.g2.0', rect(110, 150, 250, 300, '#cdeac6', 18) + rect(440, 150, 250, 300, '#f6c4ba', 18) + big(235, 320, 'SAFE', 48, '#226b33') + big(565, 320, 'DANGER', 48, RED), 'Hold up one of them', 'Then say why')
save('setup.g2.1', rect(25, 110, 240, 380, '#fff', 14) + rect(280, 110, 240, 380, '#fff', 14) + rect(535, 110, 240, 380, '#fff', 14) + socket(145, 210, .75) + batt(145, 320, .9) + sc(tap, 400, 270, 1.5) + rect(555, 245, 130, 44, '#3a7bd0', 14) + rect(672, 256, 74, 22, CU, 4) + big(145, 430, 'wall or battery?', 27) + big(400, 430, 'any water?', 27) + big(655, 430, 'bare metal?', 27), 'Three questions to ask')
save('setup.g2.2', batt(210, 280, 1.6) + socket(590, 270, 1.6) + big(210, 400, '1.5 volts', 34) + big(590, 420, '230 volts', 34, RED), 'What’s the difference?')
# ------------------------------------------------------------- spotted, story, game cards
save('spot.5', rect(70, 150, 660, 230, '#b9834e', 10) + rect(100, 176, 600, 180, '#8d6238', 6) + torch(290, 266, 1) + sc(rect(-50, -32, 100, 64, YEL, 5) + rect(-50, 10, 100, 22, RED, 3), 510, 266)  + batt(630, 240, .75) + batt(630, 300, .75) + big(290, 345, 'torch', 24, '#fff') + big(630, 345, 'batteries', 24, '#fff') + rect(70, 380, 660, 150, '#d19a62', 10) + rect(330, 440, 140, 26, STL, 12) + big(510, 340, 'matches', 24, '#fff') , 'A kitchen drawer')
save('spot.6', hold(400, 300, 2) + wire([(592, 300), (690, 300), (690, 450)], RED) + wire([(208, 300), (110, 300), (110, 450)]) + bare(690, 450, 690, 485) + bare(110, 450, 110, 485) + big(650, 200, 'red: plus', 29, RED) + big(140, 200, 'black: minus', 29), 'A battery holder')
night = f'<rect width="800" height="600" fill="#2a2f4d"/>'; candle = lambda x, y: f'<circle cx="{x}" cy="{y-60}" r="120" fill="#ffd76a" opacity=".25"/>' + rect(x - 14, y - 40, 28, 90, '#fff4dc', 4) + path(f'M{x},{y-92} C{x+18},{y-66} {x+14},{y-46} {x},{y-46} C{x-14},{y-46} {x-18},{y-66} {x},{y-92}Z', '#ffb02e', 3, INK)
tab = f'<rect y="430" width="800" height="180" fill="#8d5f3b"/>'
win = lambda x: rect(x, 60, 190, 190, '#14182e', 6) + ''.join(line([(x + 18 + k * 30, 74 + (k % 3) * 22), (x + 8 + k * 30, 116 + (k % 3) * 22)], 4, 'stroke="#8fa6d8"') + line([(x + 24 + k * 30, 158 + (k % 2) * 24), (x + 14 + k * 30, 200 + (k % 2) * 24)], 4, 'stroke="#8fa6d8"') for k in range(6)) + line([(x + 95, 60), (x + 95, 250)], 7)
tumbler = lambda x, y: sc(path('M-36,-38 L36,-38 L27,38 L-27,38Z', STL, 4, INK), x, y)
sums = sc(rect(-120, -70, 240, 140, '#ffffff', 4) + line([(0, -70), (0, 70)], 4) + ''.join(big(x, y, t, 27) for x, y, t in ((-60, -28, '7 + 5'), (-60, 10, '= 12'), (-60, 50, '9 + 8'), (48, -28, '6 + 7'))), 235, 510)
save('story.0', night + win(60) + win(305) + face(210, 300, 1.7, top='#d9688a') + face(690, 322, 1.35, top='#3fa79a', long=False) + tab + sums + sc(pencil(0, 0, 1.1, False), 345, 528, 1, 140) + circ(378, 500, 17, SKIN) + ''.join(tumbler(540, 500 - k * 66) for k in range(4)) + circ(588, 420, 15, SKIN))
save('story.2', night + tab + candle(690, 410) + face(150, 250, 1.5, top='#d9688a') + torch(400, 470, 1) + rect(210, 440, 36, 60, '#8fa0b8', 6) + sc(batt(0, 0, 1.2), 330, 555) + sc(batt(0, 0, 1.2), 560, 548, 1, 8))
save('story.3', night + sc(tcut(False, True, False), 0, 10) + arrow(170, 440, 310, 440, 9) + arrow(520, 440, 380, 440, 9))
cap = sc(el(0, 70, 150, 40, '#8fa0b8') + rect(-150, 0, 300, 72, '#8fa0b8', 0) + el(0, 0, 150, 40, '#5b667c') + path('M-50,0 C-50,-30 50,-30 50,-10 C50,14 -46,8 -46,-20 C-46,-50 46,-50 46,-30 C46,-6 -40,-14 -40,-44 C-40,-72 40,-72 40,-50', w=12, col='#aab3c4') + ''.join(circ(a, b_, r, c) for a, b_, r, c in ((-44, -18, 14, '#dff0e0'), (-20, -2, 11, '#a9d8c0'), (36, -24, 12, '#dff0e0'), (40, -6, 9, '#a9d8c0'), (-30, -46, 10, '#dff0e0'))), 330, 400)
brush = sc(rect(-10, -14, 230, 28, '#3fa79a', 12) + ''.join(rect(-6 + k * 12, 12, 9, 30, '#fff', 2) for k in range(6)), 400, 320, 1, -24)
save('story.4', night + tab + candle(120, 400) + cap + brush + sc(rect(-46, -40, 120, 84, '#f2c84b', 30) + rect(66, -34, 90, 72, '#f2c84b', 8), 600, 228, 1, -24))
save('story.5', night + f'<rect width="800" height="150" fill="#59608c"/><ellipse cx="470" cy="76" rx="170" ry="52" fill="#fff6c8"/><polygon points="300,86 640,86 268,452 232,430" fill="#fff0a0" opacity=".35"/>' + tab + sc(torch(0, 0, .8), 200, 480, 1, -58) + ''.join(sc(path('M-36,-44 L36,-44 L28,44 L-28,44Z', STL, 4, INK), x, y, 1, r) for x, y, r in ((470, 520, 80), (570, 490, -70), (660, 530, 100), (560, 560, 90))) + face(700, 260, 1.2, top='#3fa79a', long=False))
save('card.bulb', bulb(400, 520, True, 3.2))
save('card.switch', pswitch(400, 300, True, 2.4))
