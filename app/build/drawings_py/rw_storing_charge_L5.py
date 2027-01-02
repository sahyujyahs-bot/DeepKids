"""The pictures of sci.electricity.storing-charge.L5: cards, every step, things needed, flashcards.
python3 app/build/drawings_py/rw_storing_charge_L5.py <out dir>   writes <slot key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: blue dot with a minus = electron, red ring with a plus = an electron is missing, grey = metal, yellow = insulator."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, thin
from l5_two_strands import big, TEAL
O = sys.argv[1]
BG, BLUE, RED, GREY, YEL, GREEN, PAPER, SKIN, WOOD, GOLD = '#fff6e0', '#2f6fb5', '#d23c2a', '#c3cad6', '#f6d25a', '#2f8f5b', '#fffef8', '#b97a4f', '#c9a06a', '#e8a317'
BLK = '#3b4256'
def save(key, *b): open(f'{O}/{key}.svg', 'w').write(wrap(''.join(b)))
def g(b, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def L(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def arrow(x1, y1, x2, y2, w=8, col=INK, h=20):
    a = math.atan2(y2 - y1, x2 - x1); ex, ey = x2 - h * .7 * math.cos(a), y2 - h * .7 * math.sin(a)
    t = [(x2, y2), (x2 - h * math.cos(a - .5), y2 - h * math.sin(a - .5)), (x2 - h * math.cos(a + .5), y2 - h * math.sin(a + .5))]
    return f'<line x1="{x1}" y1="{y1}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in t)}" fill="{col}"/>'
def e(x, y, r=12): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLUE}"/><rect x="{x - r * .55:.1f}" y="{y - r * .13:.1f}" width="{r * 1.1:.1f}" height="{r * .26:.1f}" fill="#fff"/>'
def pl(x, y, r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{RED}" stroke-width="3"/>' + thin(x - r * .5, y, x + r * .5, y, RED, 3.5) + thin(x, y - r * .5, x, y + r * .5, RED, 3.5)
def ball(x, y, s, r=38): return circ(x, y, r, BLUE if s == '-' else RED) + thin(x - r * .5, y, x + r * .5, y, '#fff', 7) + (thin(x, y - r * .5, x, y + r * .5, '#fff', 7) if s == '+' else '')
def wire(pts, col='#59627a', w=8): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def curve(d, col='#59627a', w=8): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def aa(x, y, s=1, rot=0, lab=True):  # minus on the left, plus (the bump) on the right; 150 long
    return g(rect(75, -9, 11, 18, GREY, 2) + rect(-75, -25, 150, 50, '#3d7dc4', 7) + rect(33, -25, 42, 50, GOLD, 7) + (thin(-62, 0, -48, 0, '#fff', 5) + thin(46, 0, 62, 0, INK, 5) + thin(54, -8, 54, 8, INK, 5) + L(-8, 9, '1.5 V', 24, '#fff') if lab else ''), x, y, s, rot)
def two(x, y, s=1): return g(aa(-82, 0) + aa(82, 0), x, y, s)  # minus end at x-157s, plus end at x+168s
def holder(x, y, s=1, legs=True):  # two batteries in a holder; the black wire's end at (x-230,y+80)s, the red wire's at (x+230,y+80)s
    b = curve('M-175,0 C-230,0 -230,20 -230,70', BLK) + curve('M178,0 C230,0 230,20 230,70', RED) + thin(-230, 70, -230, 92, '#c98a4a', 7) + thin(230, 70, 230, 92, '#c98a4a', 7)
    return g((b if legs else '') + rect(-178, -36, 358, 72, '#8b93a6', 8) + aa(-84, 0) + aa(82, 0) + (L(-205, -16, '−', 40, BLK) + L(206, -14, '+', 40, RED) if legs else ''), x, y, s)
def cap(x, y, s=1, legs=True, rot=0, txt=True, flip=False, ll=78, sl=52):  # x, y = middle of the bottom; the short striped leg on the left (flip: right)
    k = -1 if flip else 1
    b = (thin(-20 * k, 0, -20 * k, sl, '#8b93a6', 7) + thin(20 * k, 0, 20 * k, ll, '#8b93a6', 7) if legs else '') + rect(-46, -130, 92, 130, '#2b57a0', 8) + rect(-44 if not flip else 18, -127, 26, 124, '#dfe7f5', 5) + ''.join(thin(-36 * k if not flip else 26, a, -26 * k if not flip else 36, a, INK, 4) for a in (-105, -65, -25)) + el(0, -130, 46, 11, GREY)
    if txt: b += g(L(0, 0, '4700 µF', 21, '#fff'), 8 * k, -62, 1, -90)
    return g(b, x, y, s, rot)
def led(x, y, lit=0, s=1, ll=90, sl=64):  # x, y = flat bottom; the long leg on the left; lit 0..1
    gl = f'<circle cx="0" cy="-36" r="{60 + 50 * lit}" fill="#ff6a4a" opacity="{.12 + .3 * lit}"/>' if lit else ''
    return g(gl + thin(-13, 0, -13, ll, '#8b93a6', 6) + thin(13, 0, 13, sl, '#8b93a6', 6) + f'<path class="o" d="M-28,0 L-28,-45 A28,28 0 0 1 28,-45 L28,0Z" fill="{"#ff3b25" if lit > .6 else "#f0705c" if lit > .3 else "#d98a80" if lit else "#e9a49b"}"/>' + rect(-34, -6, 68, 13, '#d98a80', 3), x, y, s)
BANDS = {330: ('#e8731c', '#e8731c', '#7a4a24'), 1000: ('#7a4a24', '#111', '#d23c2a'), 2200: ('#d23c2a', '#d23c2a', '#d23c2a')}
def res(x, y, s=1, rot=0, n=1000): return g(thin(-85, 0, 85, 0, '#8b93a6', 6) + rect(-46, -17, 92, 34, '#ecd6a8', 13) + ''.join(f'<rect x="{a}" y="-15" width="10" height="30" fill="{c}"/>' for a, c in zip((-30, -10, 10), BANDS[n])), x, y, s, rot)
def clip(x, y, col, rot=0, s=1): return g(poly([(-7, 2), (7, 2), (15, -44), (-15, -44)], col) + thin(0, -44, 0, -56, '#59627a', 7), x, y, s, rot)  # its mouth at (x, y), pointing down
def light(x, y, lit=0, s=1, r=1000, gap=False, lab=True):  # plus clip - resistor - LED - minus clip; mouths of the clips at (x-250,y+110)s and (x+150,y+110)s
    b = curve('M-85,0 C-60,-26 -40,26 -13,4', '#59627a') + curve('M-250,54 C-250,20 -250,0 -215,0', RED) + curve('M13,-28 C50,-40 150,-30 150,54', BLK)
    b += (f'<rect x="-205" y="-26" width="116" height="52" rx="8" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' if gap else res(-147, 0, .9, 0, r)) + led(0, -90, lit, 1, 92, 62) + clip(-250, 110, RED) + clip(150, 110, BLK)
    if lab: b += L(-250, 142, '+', 38, RED) + L(150, 142, '−', 38, BLK)
    return g(b, x, y, s)
def clock(x, y, t=None, s=1, txt=None):
    a = math.radians((t or 0) * 6 - 90)
    return g(rect(-9, -72, 18, 16, GREY, 3) + circ(0, 0, 56, '#fff') + ''.join(thin(46 * math.cos(math.radians(k * 30)), 46 * math.sin(math.radians(k * 30)), 52 * math.cos(math.radians(k * 30)), 52 * math.sin(math.radians(k * 30)), INK, 3) for k in range(12)) + thin(0, 0, 40 * math.cos(a), 40 * math.sin(a), RED, 5) + dot(0, 0, 5) + (L(0, 92, txt, 27) if txt else ''), x, y, s)
def hand(x, y, s=1, rot=0, flip=1):  # a pointing hand, the tip of the first finger at (x, y), arm to the right
    b = rect(95, -24, 130, 62, '#4c9a8f', 10) + rect(28, -22, 84, 66, SKIN, 24) + rect(0, -19, 72, 21, SKIN, 10) + ''.join(rect(30, 0 + k * 14, 34, 17, SKIN, 8) for k in range(3))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s} {s * flip})">{b}</g>'
def pinch(x, y, s=1, rot=0, flip=1):  # thumb and finger meet at (x, y), arm to the right
    b = rect(110, -30, 130, 66, '#4c9a8f', 10) + rect(48, -30, 80, 66, SKIN, 26) + path('M66,-22 C40,-34 14,-22 0,-5', 'none', 30, INK) + path('M66,26 C40,38 16,24 0,6', 'none', 30, INK) + path('M66,-22 C40,-34 14,-22 2,-6', 'none', 23, SKIN) + path('M66,26 C40,38 16,24 2,7', 'none', 23, SKIN)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s} {s * flip})">{b}</g>'
def cross(x, y, r=40, w=13): return thin(x - r, y - r, x + r, y + r, RED, w) + thin(x - r, y + r, x + r, y - r, RED, w)
def tick(x, y, s=1): return line([(x - 20 * s, y), (x - 5 * s, y + 17 * s), (x + 24 * s, y - 22 * s)], 11, f'stroke="{GREEN}"')
def plate(x, y, h=220, w=34, f=GREY): return rect(x - w / 2, y - h / 2, w, h, f, 4)
def along(pts, step, off=0, r=12):
    out, acc = '', off
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d = math.hypot(x2 - x1, y2 - y1)
        while acc < d: out += e(x1 + (x2 - x1) * acc / d, y1 + (y2 - y1) * acc / d, r); acc += step
        acc -= d
    return out
def grid(x, y, n, cols, sx=32, sy=32, r=12, f=e): return ''.join(f(x + (i % cols) * sx, y + (i // cols) * sy, r) for i in range(n))
def sheet(x, y, w, h): return rect(x, y, w, h, PAPER, 5)
def table(x, y, ws, hh, rows, fs=25):
    w = sum(ws); b = sheet(x, y, w, hh * len(rows)); cx = x
    for i in range(1, len(rows)): b += thin(x, y + i * hh, x + w, y + i * hh, INK, 3)
    for k, cw in enumerate(ws):
        if k: b += thin(cx, y, cx, y + hh * len(rows), INK, 3)
        for i, r in enumerate(rows):
            if k < len(r) and r[k]: b += L(cx + cw / 2, y + i * hh + hh / 2 + 9, r[k], fs)
        cx += cw
    return b
def bow(x, y, s=1): return g(path('M0,-130 C80,-90 80,90 0,130', 'none', 11, '#8a5a2b') + line([(0, -130), (-70, 0), (0, 130)], 4, f'stroke="{INK}"') + arrow(-70, 0, 120, 0, 6, INK, 22), x, y, s)
def apple(x, y, s=1): return g(circ(0, 0, 24, '#e0402f') + thin(0, -22, 5, -36, '#7a4a24', 5) + el(17, -34, 11, 6, '#6fb04a', -20), x, y, s)
def bulbw(x, y):  # a lit bulb; the two wires end at its base, 48 to the left and right of (x, y)
    return f'<circle cx="{x}" cy="{y - 62}" r="78" fill="#ffd94a" opacity=".45"/>' + wire([(x - 36, y), (x + 36, y)], '#b9c0cd', 15) + circ(x, y - 62, 46, '#ffe680') + rect(x - 24, y - 24, 48, 44, '#8b93a6', 6) + path(f'M{x - 12},{y - 24} L{x - 20},{y - 66} l10,-14 l10,14 l10,-14 l10,14 L{x + 12},{y - 24}', 'none', 4)
def circuit(key, a, b, mode, foot=None, xtra=''):  # the two plates above, batteries (or a lamp) below; a, b = electrons on the left and right plate
    l, r, py, by = 330, 470, 190, 470; lx, rx = 110, 690
    left = [(l - 17, py), (lx, py), (lx, by), (243 if mode != 'lamp' else 360, by)]; right = [(568 if mode != 'lamp' else 440, by), (rx, by), (rx, py), (r + 17, py)]
    o = rect(l + 17, py - 110, r - l - 34, 220, '#fbe9a6', 0) + wire(left, '#b9c0cd', 15)
    if mode != 'one': o += wire(right, '#b9c0cd', 15)
    else: o += wire([(568, by), (rx, by), (rx, by - 70)], '#b9c0cd', 15) + wire([(r + 17, py), (rx - 40, py)], '#b9c0cd', 15) + cross(rx, 300, 26, 10)
    o += plate(l, py, 220, 64) + plate(r, py, 220, 64) + grid(l - 15, py - 92, a, 2, 30, 30, 11) + grid(r - 15, py - 92, b, 2, 30, 30, 11)
    o += L(400, 58, 'insulator', 27)
    if mode == 'lamp':
        o += along(left, 60, 30) + along(right, 60, 20) + bulbw(400, by) + L(400, by + 56, 'lamp', 27)
        o += arrow(66, 260, 66, 390, 9, BLUE, 26) + arrow(734, 390, 734, 260, 9, BLUE, 26)
    else:
        o += two(400, by, 1)
        if mode == 'both': o += along(left, 60, 30) + along(right, 60, 20) + arrow(66, 390, 66, 260, 9, BLUE, 26) + arrow(734, 260, 734, 390, 9, BLUE, 26)
        o += L(222, by + 52, '−', 46, BLUE) + L(590, by + 52, '+', 46, RED)
    save(key, o, xtra, L(400, 578, foot, 26, TEAL) if foot else '')

# ---------- opening ----------
save('hook', rect(20, 30, 370, 540, PAPER, 14), rect(410, 30, 370, 540, PAPER, 14), L(205, 76, 'both legs joined', 29), L(595, 76, 'only one leg joined', 29),
     *[wire([(cx - 22, 322), (cx - 22, 365), (cx - 145, 365), (cx - 145, 440), (cx - 118, 440)], BLK) + (wire([(cx + 22, 350), (cx + 22, 365), (cx + 145, 365), (cx + 145, 440), (cx + 126, 440)], RED) if k else wire([(cx + 126, 440), (cx + 145, 440), (cx + 145, 392)], RED)) + cap(cx, 270, 1.1, True, 0, False) + two(cx, 440, .75) for cx, k in ((205, 1), (595, 0))], L(205, 530, 'it fills up', 30, TEAL), L(595, 530, 'nothing goes in', 30, RED))
save('summary', rect(0, 410, 800, 200, WOOD, 0), light(470, 220, .8, 1.15, 1000, False, False), cap(400, 430, .85, True, 0, True, True, 74, 74), wire([(182, 346), (182, 480), (383, 492)], RED), wire([(643, 346), (643, 480), (417, 492)], BLK), aa(130, 550, 1, -6), aa(310, 560, 1, 4), L(590, 568, 'the batteries are gone', 27))

# ---------- cards ----------
save('expl.0.0', *[ball(300, y, a) + ball(500, y, b) + (arrow(245, y, 165, y, 9) + arrow(555, y, 635, y, 9) if k else arrow(350, y, 394, y, 9) + arrow(450, y, 406, y, 9)) + L(400, y + 74, t, 28) for y, a, b, k, t in ((90, '-', '-', 1, 'the same kind: push apart'), (270, '+', '+', 1, 'the same kind: push apart'), (450, '-', '+', 0, 'different kinds: pull together'))])
def hair(): return circ(190, 360, 118, '#c98d62') + path('M68,350 C50,200 130,180 190,190 C270,180 330,220 312,350 C290,290 250,270 190,275 C130,270 90,290 68,350Z', '#2b2f3f') + ''.join(path(f'M{190 + 24 * k},{200 + abs(k) * 6} q{14 + 5 * k},-50 {34 + 3 * k},-72', 'none', 6, '#2b2f3f') for k in range(-3, 4)) + dot(150, 360, 8) + dot(225, 360, 8) + path('M160,415 q28,20 56,0', 'none', 6)
save('expl.0.1', hair(), el(570, 250, 125, 150, '#f08a5a'), poly([(560, 400), (580, 400), (588, 420), (552, 420)], '#f08a5a'), curve('M570,420 C590,480 550,520 580,570', INK, 4), grid(510, 190, 12, 4, 40, 44, 14), *[e(x, y, 14) for x, y in ((330, 210), (375, 190), (420, 200))], arrow(320, 150, 440, 150, 9, BLUE, 24), *[pl(x, y, 14) for x, y in ((110, 290), (190, 232), (255, 285))], L(190, 540, 'hair: some are missing', 27), L(570, 60, 'balloon: too many', 27))
save('expl.1.0', poly([(270, 200), (270, 250), (200, 300), (200, 520), (500, 520), (500, 300), (430, 250), (430, 200)], '#dcecf3'), poly([(206, 380), (494, 380), (494, 514), (206, 514)], '#a9cfe6'), rect(285, 165, 130, 60, '#c79a5f', 6), thin(350, 70, 350, 460, '#59627a', 12), rect(325, 58, 50, 16, '#8b93a6', 3), *[rect(470, 320 + 44 * k, 110, 38, SKIN, 18) for k in range(4)], rect(560, 310, 130, 200, SKIN, 36), rect(660, 330, 150, 160, '#8b5a9f', 10), L(200, 95, 'nail', 29), arrow(238, 87, 335, 87, 5), L(130, 200, 'cork', 29), arrow(170, 192, 278, 192, 5), L(95, 345, 'glass', 29), arrow(135, 337, 194, 337, 5), L(95, 455, 'liquid', 29), arrow(140, 447, 222, 447, 5), L(620, 560, 'hand', 29))
def jar():
    return rect(230, 170, 340, 380, '#8b93a6', 10) + rect(246, 150, 308, 386, '#cfe6f0', 8) + rect(270, 190, 260, 322, '#8b93a6', 6) + rect(284, 190, 232, 308, BG, 4) + f'<rect x="250" y="146" width="300" height="42" fill="#cfe6f0"/>' + rect(240, 126, 320, 34, '#a5713f', 6) + thin(400, 60, 400, 470, '#c98a4a', 11) + circ(400, 52, 22, '#e0b04a') + line([(400, 468), (380, 484), (364, 497)], 7, 'stroke="#c98a4a"') + line([(400, 468), (420, 484), (436, 497)], 7, 'stroke="#c98a4a"')
save('expl.1.1', jar(), L(640, 62, 'metal rod', 28), arrow(570, 52, 430, 52, 5), L(695, 240, 'outer foil', 28), arrow(625, 232, 574, 232, 5), L(690, 330, 'glass', 28), arrow(645, 322, 562, 322, 5), L(690, 420, 'inner foil', 28), arrow(622, 412, 524, 412, 5), L(110, 150, 'lid', 28), arrow(138, 142, 234, 142, 5))
save('expl.2.0', rect(330, 90, 110, 400, GREY, 6), grid(358, 130, 16, 2, 54, 46, 16), e(640, 290, 20), arrow(606, 290, 540, 290, 9, BLUE, 24), arrow(462, 360, 570, 360, 13, RED, 30), L(640, 250, 'a new one', 28), L(590, 415, 'pushed back', 28, RED), L(385, 540, 'one metal plate', 28))
def wall(out): return rect(300, 90, 70, 380, GREY, 4) + rect(370, 90, 90, 380, '#cfe6f0', 0) + rect(460, 90, 70, 380, GREY, 4) + L(300, 62, 'inner foil', 26) + L(415, 522, 'glass', 27) + L(540, 62, 'outer foil', 26)
save('expl.2.1', wall(1), grid(335, 130, 8, 1, 30, 42, 15), grid(495, 155, 3, 1, 30, 110, 15), *[arrow(385, y, 447, y, 7, BLUE, 20) for y in (190, 300, 410)], *[rect(528, 230 + 40 * k, 70, 36, SKIN, 17) for k in range(4)], rect(580, 222, 70, 178, SKIN, 26), path('M640,300 C730,300 730,360 730,500', 'none', 50, INK), path('M640,300 C730,300 730,360 730,500', 'none', 42, SKIN), rect(540, 500, 280, 110, '#a5814f', 0), *[e(x, y, 14) for x, y in ((560, 290), (615, 300), (675, 303), (722, 360), (730, 430), (700, 550), (640, 560))], arrow(770, 360, 770, 470, 8, BLUE, 22), L(630, 200, 'hand', 27), L(600, 590, 'ground', 27, '#fff'))
save('expl.2.2', wall(0), grid(335, 130, 8, 1, 30, 42, 15), *[pl(495, 130 + 42 * k, 15) for k in range(8)], *[arrow(376, y, 412, y, 7, INK, 17) + arrow(454, y, 418, y, 7, INK, 17) for y in (150, 280, 410)], L(150, 270, 'too many', 28, BLUE), L(150, 305, 'electrons', 28, BLUE), L(665, 270, 'electrons', 28, RED), L(665, 305, 'missing', 28, RED))
_l, _r = [(243, 430), (100, 430), (100, 170), (352, 170)], [(448, 170), (700, 170), (700, 430), (568, 430)]
save('expl.3.0', wire(_l, '#b9c0cd', 15), wire(_r, '#b9c0cd', 15), along(_l, 60, 30), along(_r, 60, 30), bulbw(400, 170), two(400, 430), arrow(52, 360, 52, 220, 9, BLUE, 26), arrow(748, 220, 748, 360, 9, BLUE, 26), L(205, 500, 'minus: out', 28, BLUE), L(600, 500, 'plus: in', 28, RED), L(400, 226, 'bulb', 28))
save('expl.3.1', aa(250, 170, 1.5), L(600, 182, '1.5 volts', 36), g(two(0, 0), 260, 400, 1.15), L(600, 412, '3 volts', 36, RED))
save('expl.4.0', *[rect(x, 60, 236, 440, PAPER, 12) for x in (20, 282, 544)], L(138, 110, 'a jar', 30), L(400, 110, 'flat', 30), L(662, 110, 'rolled up', 30), g(rect(-80, -110, 160, 230, '#8b93a6', 6) + rect(-70, -120, 140, 232, YEL, 5) + rect(-56, -100, 112, 200, '#8b93a6', 4) + rect(-44, -100, 88, 188, PAPER, 3) + f'<rect x="-68" y="-122" width="136" height="24" fill="{YEL}"/>', 138, 310), rect(302, 250, 196, 30, '#8b93a6', 3), rect(302, 284, 196, 22, YEL, 2), rect(302, 310, 196, 30, '#8b93a6', 3), *[path('M' + ' L'.join(f'{662 + (r0 + 9.2 * t) * math.cos(t):.1f},{310 + (r0 + 9.2 * t) * math.sin(t):.1f}' for t in [i * .12 for i in range(70)]), 'none', w, c) for r0, w, c in ((10, 15, '#8b93a6'), (24, 11, GOLD), (36, 13, '#59627a'))], L(400, 550, 'grey is metal, yellow is insulator', 28))
save('expl.4.1', rect(150, 120, 150, 300, '#b8c0cf', 4), rect(300, 150, 330, 46, '#8b93a6', 2), rect(300, 196, 330, 20, YEL, 2), g(rect(0, 0, 330, 150, '#a6afbf', 2), 300, 216), rect(300, 366, 330, 20, YEL, 2), el(225, 120, 75, 20, '#d4dae5'), path('M180,120 a45,11 0 1 0 45,-10 a28,7 0 1 0 20,10', 'none', 4), thin(200, 420, 200, 510, '#8b93a6', 9), thin(250, 420, 250, 530, '#8b93a6', 9), L(715, 182, 'foil 1', 28), L(715, 218, 'insulator', 27, '#a87a00'), L(715, 300, 'foil 2', 28), L(450, 500, 'one leg from each foil', 28), L(400, 64, 'the foil, partly rolled off', 28))
save('expl.4.2', cap(300, 360, 2, True, 0, True), L(95, 180, 'stripe with', 27), L(95, 212, 'minus signs', 27), arrow(178, 190, 212, 190, 6), L(110, 470, 'minus leg,', 27, BLK), L(110, 502, 'shorter', 27, BLK), L(460, 490, 'plus leg, longer', 27, RED, 'start'))
save('expl.4.3', wire([(90, 300), (370, 300)], INK, 9), wire([(430, 300), (710, 300)], INK, 9), thin(370, 180, 370, 420, INK, 14), thin(430, 180, 430, 420, INK, 14), L(400, 130, 'the gap', 30), arrow(400, 142, 400, 190, 5), L(190, 360, 'wire', 28), L(610, 360, 'wire', 28), L(330, 470, 'plate', 28), L(480, 470, 'plate', 28))
circuit('expl.5.0', 12, 8, 'both')
def pair(y, a, b, t): return rect(190, y - 85, 170, 170, GREY, 5) + rect(390, y - 85, 170, 170, GREY, 5) + f'<rect x="362" y="{y - 85}" width="26" height="170" fill="{YEL}"/>' + grid(215, y - 62, a, 5 if a > 10 else 5, 30, 40 if a <= 10 else 42, 13) + grid(415, y - 62, b, 5, 30, 42, 13) + L(95, y + 10, t, 30) + L(675, y + 10, f'{a} + {b} = {a + b}', 32, TEAL)
save('expl.5.1', pair(170, 10, 10, 'before'), pair(430, 14, 6, 'after'), L(275, 60, 'one plate', 27), L(475, 60, 'other plate', 27))
circuit('expl.5.2', 10, 10, 'one')
circuit('expl.5.3', 12, 8, 'lamp')
def fill(x, n, back, t): return plate(x, 260, 260, 76) + grid(x - 17, 160, n, 2, 34, 34, 13) + arrow(x - 28, 445, x + 42, 445, 14, GOLD, 30) + (arrow(x + 42, 490, x + 42 - 24 - 46 * back, 490, 14, BLUE, 30) if back else '') + L(x, 90, t, 29)
save('expl.6.0', fill(140, 0, 0, 'neutral'), fill(400, 6, .35, 'half full'), fill(660, 12, 1, 'full'), L(400, 555, 'yellow: batteries push, blue: the plate pushes back', 25))
V = (0, 1.97, 2.64, 2.88, 2.96)
save('expl.6.1', thin(110, 480, 760, 480, INK, 5), thin(110, 120, 760, 120, RED, 4), L(600, 105, '3 volts: as much as the batteries', 24, RED), *[(rect(150 + 125 * i, 480 - 120 * v, 76, 120 * v, TEAL, 4) if v else '') + L(188 + 125 * i, (470 - 120 * v) if v < 2.5 else 480 - 120 * v + 34, f'{v:.1f}' if v else '0', 28, INK if v < 2.5 else '#fff') + L(188 + 125 * i, 518, str(5 * i), 29) for i, v in enumerate(V)], L(435, 566, 'seconds on the batteries', 27), g(L(0, 0, 'volts in the capacitor', 27), 65, 300, 1, -90))
save('expl.6.2', *[led(120 + 187 * i, 340, v, 1.05) + L(120 + 187 * i, 520, t, 28) for i, (v, t) in enumerate(((1, 'at once'), (.65, '5 seconds'), (.32, '10 seconds'), (.05, '15 seconds')))])
def pp(x, y, w, n, gap, col=GREY): return rect(x - w / 2, y - gap / 2 - 30, w, 30, col, 4) + rect(x - w / 2, y + gap / 2, w, 30, col, 4) + ''.join(e(x - w / 2 + w * (k + .5) / n, y + gap / 2 + 15, 13) + pl(x - w / 2 + w * (k + .5) / n, y - gap / 2 - 15, 13) for k in range(n))
save('expl.7.0', pp(180, 260, 150, 3, 60), pp(560, 260, 300, 6, 60), L(180, 400, 'small plates', 29), L(560, 400, 'twice as big', 29), L(180, 440, '3 electrons', 28, BLUE), L(560, 440, '6 electrons', 28, BLUE))
save('expl.7.1', pp(210, 260, 230, 3, 120), pp(590, 260, 230, 6, 60), L(210, 410, 'a wide gap', 29), L(590, 410, 'half as wide', 29), L(210, 450, '3 electrons', 28, BLUE), L(590, 450, '6 electrons', 28, BLUE))
save('expl.7.2', rect(210, 110, 230, 400, '#2b57a0', 12), rect(214, 116, 56, 388, '#dfe7f5', 8), *[thin(232, y, 252, y, INK, 7) for y in (170, 250, 330, 410)], el(325, 110, 115, 26, GREY), L(354, 270, '4700 µF', 36, '#fff'), L(354, 360, '16 V', 36, '#fff'), L(610, 250, 'how much it holds', 27), L(610, 282, 'for each volt', 27), arrow(490, 258, 446, 258, 5), L(610, 345, 'the most volts', 27), L(610, 377, 'it can take', 27), arrow(500, 350, 446, 350, 5))
def many(x, y, n, s=.8, sp=110): # n capacitors side by side; the striped legs on the black wire, the plain ones on the red one
    w = sp * (n - 1); b = ''
    for k in range(n): cx = x - w / 2 + k * sp; b += thin(cx - 20 * s, y, cx - 20 * s, y + 60, '#8b93a6', 6) + thin(cx + 20 * s, y, cx + 20 * s, y + 105, '#8b93a6', 6) + cap(cx, y, s, False)
    b += thin(x - w / 2 - 70, y + 60, x + w / 2 - 20 * s, y + 60, BLK, 8) + thin(x - w / 2 + 20 * s, y + 105, x + w / 2 + 70, y + 105, RED, 8)
    return b + ''.join(dot(x - w / 2 + k * sp - 20 * s, y + 60, 8, BLK) + dot(x - w / 2 + k * sp + 20 * s, y + 105, 8, RED) for k in range(n))
save('expl.7.3', many(400, 300, 2, 1.5, 230), L(140, 345, 'striped legs', 27, BLK), L(680, 445, 'plain legs', 27, RED))
def ladderm(x, h, t): return thin(x, 480, x, 480 - h, INK, 5) + thin(x - 14, 480, x + 14, 480, INK, 5) + thin(x - 14, 480 - h, x + 14, 480 - h, INK, 5) + t
save('expl.8.0', thin(40, 480, 760, 480, INK, 5), *[apple(175 + 52 * k, 150 - 40 * (k % 2), 1) for k in range(5)], ladderm(90, 330, L(75, 128, '1 metre', 25)), aa(230, 300, 1.2), L(245, 420, 'about 10,000 apples', 28), apple(660, 450, 1), ladderm(600, 7, ''), L(600, 440, '2 cm', 27), cap(660, 330, .9), L(640, 530, '1 apple', 28), L(230, 530, 'AA battery', 28))
save('expl.8.1', thin(60, 470, 770, 470, INK, 5), rect(90, 420, 380, 50, YEL, 3), rect(640, 70, 20, 400, YEL, 2), L(280, 392, '1 watt', 32, TEAL), L(280, 515, '5 seconds', 28), L(520, 130, '5,000 watts', 32, TEAL), L(650, 508, 'a thousandth', 26) + L(650, 540, 'of a second', 26), L(330, 572, 'both yellow areas: 5 joules', 28))
def box(x, y, w, h, t): return rect(x, y, w, h, PAPER, 12) + L(x + w / 2, y + h + 36, t, 26)
save('expl.9.0', box(20, 190, 170, 170, 'batteries'), aa(105, 245, .9), aa(105, 305, .9), arrow(196, 275, 232, 275, 9), box(238, 190, 150, 170, 'circuit'), L(313, 262, 'makes', 26), L(313, 298, '300 volts', 28, RED), arrow(394, 275, 430, 275, 9), box(436, 190, 130, 170, 'capacitor'), cap(501, 318, .78, True, 0, False, False, 34, 34), arrow(572, 275, 608, 275, 9), box(614, 190, 170, 170, 'glass tube'), f'<circle cx="699" cy="275" r="78" fill="#fff3a8"/>', rect(634, 255, 130, 40, '#ffffff', 18), *[thin(699 + 52 * math.cos(a), 275 + 52 * math.sin(a), 699 + 74 * math.cos(a), 275 + 74 * math.sin(a), GOLD, 5) for a in [math.radians(k) for k in (-120, -90, -60, 60, 90, 120)]])
save('expl.9.1', thin(50, 440, 770, 440, INK, 5), poly([(70, 440), (90, 385), (125, 325), (175, 275), (235, 245), (300, 232), (300, 440)], '#9cc4e8'), rect(300, 90, 8, 350, '#ffcf1a', 0), poly([(312, 440), (332, 385), (367, 325), (417, 275), (477, 245), (542, 232), (542, 440)], '#9cc4e8'), rect(542, 90, 8, 350, '#ffcf1a', 0), L(185, 400, 'filling', 28), L(425, 400, 'filling', 28), L(185, 485, 'about 4 seconds', 27), L(425, 485, 'about 4 seconds', 27), L(305, 72, 'flash', 30, '#a87a00'), L(547, 72, 'flash', 30, '#a87a00'), L(660, 560, 'time', 28), arrow(700, 550, 760, 550, 5), L(300, 550, 'a flash: a thousandth of a second', 26))
def camera(x, y, s=1): return g(rect(-85, -50, 170, 110, BLK, 12) + rect(-50, -74, 56, 28, BLK, 6) + circ(0, 8, 38, '#9fb0c8') + circ(0, 8, 20, '#4a6fa5') + rect(44, -38, 30, 18, '#fff3a8', 3), x, y, s)
def charger(x, y, s=1): return g(rect(-45, -45, 90, 100, '#fdfdfd', 12) + thin(-18, -47, -18, -76, '#8b93a6', 11) + thin(18, -47, 18, -76, '#8b93a6', 11) + curve('M0,57 C0,74 40,60 62,70', '#59627a', 6), x, y, s)
def tv(x, y, s=1): return g(rect(-95, -60, 190, 115, BLK, 6) + rect(-84, -49, 168, 92, '#8fb7cf', 3) + thin(-40, 57, -55, 80, INK, 7) + thin(40, 57, 55, 80, INK, 7), x, y, s)
def fan(x, y, s=1): return g(thin(0, -80, 0, -20, INK, 7) + ''.join(g(rect(20, -11, 95, 22, '#c9a06a', 8), 0, 0, 1, a) for a in (10, 130, 250)) + circ(0, 0, 30, '#8b93a6'), x, y, s)
save('expl.10.0', *[rect(a, b, 355, 265, PAPER, 12) + g(f(0, 0), a + 125, b + 125, .88) + cross(a + 302, b + 115, 30, 11) + L(a + 177, b + 248, t, 27) for a, b, f, t in ((30, 20, camera, 'camera and flash'), (415, 20, charger, 'charger'), (30, 310, tv, 'television'), (415, 310, fan, 'fan'))])
save('expl.10.1', rect(20, 40, 430, 510, PAPER, 12), rect(470, 40, 310, 510, PAPER, 12), aa(140, 140), aa(310, 140), cap(120, 360, .9), res(240, 300), led(365, 310, 0, .9), tick(235, 515, 1.3), L(235, 475, 'these parts are safe', 27), g(two(0, 0), 622, 300, .75), wire([(504, 300), (490, 300), (490, 180), (764, 180), (764, 300), (750, 300)], RED, 8), cross(625, 430, 38), L(625, 510, 'gets very hot', 27, RED), L(625, 150, 'only a wire', 27))
save('expl.11.0', ball(130, 110, '-', 30), ball(230, 110, '-', 30), arrow(92, 110, 50, 110, 7), arrow(268, 110, 310, 110, 7), L(180, 190, 'the same kind: push', 26), ball(560, 110, '-', 30), ball(700, 110, '+', 30), arrow(596, 110, 624, 110, 7), arrow(664, 110, 636, 110, 7), L(630, 190, 'different kinds: pull', 26), L(400, 290, '10 + 10 = 14 + 6', 38, TEAL), L(400, 332, 'the total stays the same', 26), ball(330, 460, '-', 46), L(460, 485, '?', 90, RED), L(400, 560, 'but what is it?', 28))
save('expl.11.1', path('M220,330 C200,220 320,150 430,170 C560,170 620,260 590,350 C560,440 420,470 330,440 C260,420 230,390 220,330Z', '#f0a72e'), path('M290,270 C340,210 430,210 470,230', 'none', 12, '#ffd98a'), *[line([(x, y), (x + dx, y + dy)], 6, 'stroke="#8a9a3a"') for x, y, dx, dy in ((250, 250, -60, -50), (300, 200, -30, -70), (380, 172, 5, -80), (470, 178, 45, -70), (555, 220, 70, -45), (595, 310, 80, 0), (570, 400, 65, 45), (225, 360, -75, 20))], L(405, 350, 'amber', 34), L(400, 530, 'dry grass sticks to it', 29))
def blocks(x, n): return ''.join(rect(x - 27 * n + 54 * i, 440 - 54 * (j + 1), 54, 54, YEL, 3) for i in range(n) for j in range(n))
save('expl.12.0', blocks(140, 1), blocks(360, 2), blocks(630, 3), thin(60, 442, 750, 442, INK, 5), *[L(x, 490, f'{n} volt' + 's' * (n > 1), 30) + L(x, 530, f'{n * n} block' + 's' * (n > 1), 28, TEAL) for x, n in ((140, 1), (360, 2), (630, 3))], L(400, 110, 'energy in the same capacitor', 30))
def mol(x, y): return f'<g transform="translate({x} {y})"><path class="o" d="M0,-20 L-14,-20 A26,20 0 0 0 -14,20 L0,20Z" fill="#ef8d7f"/><path class="o" d="M0,-20 L14,-20 A26,20 0 0 1 14,20 L0,20Z" fill="#8db7e6"/></g>'
save('expl.13.0', plate(110, 290, 400, 60), plate(690, 290, 400, 60), grid(110, 130, 8, 1, 30, 46, 15), *[pl(690, 130 + 46 * k, 15) for k in range(8)], *[mol(215 + 123 * i, 150 + 92 * j) for i in range(4) for j in range(4)], L(110, 540, 'minus plate', 27), L(690, 540, 'plus plate', 27), L(400, 540, 'molecules', 27))
save('expl.14.0', f'<rect x="0" y="0" width="800" height="600" fill="#dfe6f0"/>', path('M150,200 C90,200 90,120 170,120 C180,50 300,40 340,90 C400,30 520,40 550,100 C650,80 710,150 660,200Z', '#6a7288'), *[e(190 + 60 * k, 182, 15) for k in range(8)], rect(-10, 470, 820, 150, '#7fa35a', 0), *[pl(190 + 60 * k, 496, 15) for k in range(8)], L(400, 320, 'air: the insulator', 30), L(400, 130, 'cloud: one plate', 28, '#fff'), L(400, 560, 'ground: the other plate', 28))
def lipid(x, y, up): return thin(x - 7, y, x - 7, y + 62 * up, '#c99a2e', 5) + thin(x + 7, y, x + 7, y + 62 * up, '#c99a2e', 5) + circ(x, y, 16, YEL)
save('expl.15.0', rect(-10, 0, 820, 210, '#e2f0f6', 0), rect(-10, 385, 820, 230, '#f6e3dc', 0), *[lipid(30 + 41 * k, 225, 1) + lipid(30 + 41 * k, 375, -1) for k in range(19) if k not in (9, 10)], rect(374, 200, 74, 200, '#ef9a4a', 26), arrow(411, 440, 411, 150, 9, INK, 26), pl(411, 110, 22), *[pl(70 + 72 * k, 170, 15) for k in range(10) if k not in (4, 5)], *[e(70 + 72 * k, 425, 15) for k in range(10) if k not in (4, 5)], L(130, 60, 'outside', 30), L(130, 530, 'inside the cell', 30, INK), L(560, 110, 'an ion carried out', 26), L(560, 530, 'orange: a pump', 28), L(560, 310, '', 20))
def bee(x, y, s=1): return g(el(-20, -62, 46, 26, '#e8f3fb', -25) + el(40, -66, 46, 26, '#e8f3fb', 20) + el(0, 0, 82, 52, '#f2b32a') + rect(-28, -48, 20, 96, BLK, 6) + rect(18, -48, 20, 96, BLK, 6) + circ(88, -6, 32, BLK) + dot(98, -12, 6, '#fff') + line([(100, -36), (122, -62)], 5) + line([(88, -38), (98, -70)], 5) + ''.join(thin(a, 46, a - 6, 74, INK, 5) for a in (-30, 0, 30)), x, y, s)
save('expl.16.0', bee(400, 130, 1.1), *[pl(x, y, 14) for x, y in ((315, 200), (365, 218), (430, 218), (485, 190))], thin(400, 440, 400, 600, GREEN, 16), *[g(el(0, -72, 36, 62, '#e77fa8'), 400, 430, 1, a) for a in range(-120, 121, 40)], circ(400, 430, 42, '#f4c93a'), *[e(x, y, 14) for x, y in ((300, 395), (345, 335), (455, 335), (500, 395))], *[dot(x, y, 8, '#e0a010') for x, y in ((385, 300), (405, 275), (420, 310), (392, 250))], arrow(560, 330, 560, 230, 7), L(655, 290, 'pollen', 30), L(150, 190, 'a little positive', 27, RED), L(145, 440, 'a little negative', 27, BLUE))
def gridp(x0, y0, n, m, sp, hot=()): return ''.join(thin(x0 + sp * i, y0 - 30, x0 + sp * i, y0 + sp * (m - 1) + 30, TEAL, 6) for i in range(n)) + ''.join(thin(x0 - 30, y0 + sp * j, x0 + sp * (n - 1) + 30, y0 + sp * j, BLUE, 6) for j in range(m)) + ''.join(circ(x0 + sp * i, y0 + sp * j, 17, YEL) for i, j in hot)
PHONE = rect(150, 30, 420, 560, BLK, 34) + rect(172, 70, 376, 480, '#eef4f8', 8)
save('expl.17.0', PHONE, gridp(215, 120, 5, 6, 74, ((2, 2), (3, 2), (2, 3), (3, 3))), hand(405, 320, 1.15, 25), L(672, 150, 'lines under', 26), L(672, 182, 'the glass', 26))
save('expl.17.1', *[rect(70 + 170 * k, 180, 130, 26, GREY, 3) + rect(70 + 170 * k, 290, 130, 26, GREY, 3) + (''.join(e(92 + 170 * k + 29 * j, 303, 11) + pl(92 + 170 * k + 29 * j, 193, 11) for j in range(4)) if b else '') + L(135 + 170 * k, 400, str(b), 52, TEAL) for k, b in enumerate((1, 0, 0, 1))], L(400, 110, 'four of them, side by side', 29), L(400, 500, 'charged means 1, empty means 0', 30))
save('expl.18.0', rect(60, 90, 360, 400, '#f4f6fa', 18), path('M240,330 C120,250 150,150 240,210 C330,150 360,250 240,330Z', RED), line([(165, 262), (212, 262), (228, 228), (250, 292), (266, 262), (315, 262)], 7, 'stroke="#fff"'), curve('M180,490 C180,560 520,560 540,330', '#59627a', 6), curve('M300,490 C300,520 640,540 690,420', '#59627a', 6), rect(490, 220, 110, 120, '#fff', 14), rect(630, 310, 110, 120, '#fff', 14), L(615, 185, 'two pads for the chest', 26), L(240, 400, 'fills: some seconds', 27), L(240, 440, 'lets go: 1/100 second', 27))
def bus(x, y, s=1): return g(rect(-150, -100, 300, 130, '#3f9a78', 14) + ''.join(rect(-132 + 62 * k, -80, 48, 50, '#dff0f6', 4) for k in range(4)) + rect(-60, -128, 130, 28, GOLD, 5) + circ(-85, 32, 28, BLK) + circ(85, 32, 28, BLK), x, y, s)
save('expl.18.1', bus(390, 180), arrow(305, 190, 305, 74, 10, RED, 26), L(400, 30, 'capacitors on the roof', 25), L(150, 130, 'brakes', 32), L(672, 130, 'energy goes in', 25, RED), thin(20, 244, 780, 244, INK, 5), bus(390, 480), arrow(305, 372, 305, 490, 10, GREEN, 26), L(150, 430, 'starts', 32), L(672, 430, 'energy comes out', 25, GREEN), thin(20, 544, 780, 544, INK, 5))
save('expl.19.0', *[rect(x + 62, 130, 136, 300, c2, 0) + plate(x + 40, 280, 300, 46, c1) + plate(x + 220, 280, 300, 46, c1) + ''.join(e(x + 40, 160 + 48 * k, 14) + pl(x + 220, 160 + 48 * k, 14) for k in range(6)) + L(x + 130, 500, t, 28) for x, c1, c2, t in ((70, '#ffd94a', '#ffffff', 'in the charges'), (470, '#ffffff', '#ffd94a', 'in the gap'))], L(400, 70, 'yellow: here is the energy', 29))

# ---------- the Borrowed Glow Test ----------
save('setup.e1.0', light(440, 230, 0, 1.15), L(270, 205, 'resistor', 25), L(530, 120, 'LED', 27), holder(420, 470, .85))
save('setup.e1.1', holder(330, 440, .9), cap(330, 250, 1.15, False), curve('M307,250 C307,360 130,380 123,505', '#8b93a6', 7), curve('M353,250 C353,360 530,380 537,505', '#8b93a6', 7), dot(123, 510, 12, BLK), dot(537, 510, 12, RED), L(128, 300, 'striped leg', 27, BLK), L(540, 300, 'plain leg', 27, RED), clock(690, 150, 1, 1, '1 second'), L(690, 320, 'legs touch', 25), L(690, 350, 'the bare ends', 25), L(690, 380, 'of the wires', 25))
save('setup.e1.2', holder(400, 470, .85), cap(400, 330, .95, False), curve('M381,330 C381,400 215,410 205,535', '#8b93a6', 7), curve('M419,330 C419,400 590,410 596,535', '#8b93a6', 7), *[clock(150 + 250 * k, 90, t, .85, f'{t} second' + 's' * (t > 1)) for k, t in enumerate((1, 5, 20))])
save('setup.e1.3', many(400, 210, 2, 1, 150), wire([(255, 270), (190, 270), (190, 510)], BLK, 7), wire([(545, 315), (610, 315), (610, 510)], RED, 7), holder(400, 460, .85, False), wire([(249, 460), (190, 460)], BLK, 7), wire([(553, 460), (610, 460)], RED, 7), L(140, 560, 'all striped legs on minus', 25, BLK, 'start'), L(790, 560, 'all plain legs on plus', 25, RED, 'end'))
save('setup.e1.4', rect(15, 40, 360, 520, PAPER, 12), rect(390, 40, 395, 520, PAPER, 12), L(195, 84, '1. empty it', 30), L(587, 84, '2. only one leg', 30), cap(195, 290, 1, False), curve('M175,290 C175,360 90,360 90,440 L110,440', '#8b93a6', 7), curve('M215,290 C215,360 300,360 300,440 L280,440', '#8b93a6', 7), res(195, 440), clip(108, 440, '#59627a', 90, .7), clip(282, 440, '#59627a', -90, .7), L(195, 520, 'one minute', 28), holder(590, 450, .68), cap(520, 270, .95, False), curve('M502,270 C502,360 434,380 434,506', '#8b93a6', 7), thin(538, 270, 538, 335, '#8b93a6', 7), L(665, 330, 'touches', 26, RED), L(665, 360, 'nothing', 26, RED), arrow(612, 328, 552, 328, 5, RED, 16), L(500, 545, 'on minus', 26, BLK))
save('setup.e1.5', table(25, 60, (250, 120, 120, 120, 140), 76, [('I tried', 'run 1', 'run 2', 'run 3', 'middle'), ('charge 1 s',), ('charge 5 s',), ('charge 20 s',), ('two, 5 s',), ('one leg',)], 27), L(400, 560, 's means seconds', 26))

# ---------- beads ----------
def mat(a, b, road=None, cut=False):
    b_ = sheet(190, 30, 420, 540)
    up, dn = 'M150,210 C230,80 300,110 400,110 C500,110 570,80 650,210', 'M150,390 C230,520 300,490 400,490 C500,490 570,520 650,390'
    for d_ in (up, dn): b_ += curve(d_, '#d9cfb4', 34)
    b_ += thin(400, 165, 400, 435, INK, 14) + g(L(0, 0, 'insulator', 26), 378, 300, 1, -90)
    b_ += rect(325, 78, 150, 62, '#ffe7a8', 8) + L(400, 118, 'batteries', 27) + rect(340, 460, 120, 62, '#ffd3cb', 8) + L(400, 500, 'lamp', 27)
    def bead(x, y): return circ(x, y, 12, '#3d7dc4')
    def pt(cx, n): return circ(cx, 300, 108, '#fff') + circ(cx, 300, 84, '#eef1f6') + ''.join(bead(cx - 60 + 30 * (k % 5), 252 + 32 * (k // 5)) for k in range(n))
    return b_ + pt(112, a) + pt(688, b), bead
m, bead = mat(10, 10); save('setup.a3.0', m, L(92, 540, '10 beads', 28), L(708, 540, '10 beads', 28))
m, bead = mat(8, 11); save('setup.a3.1', m, bead(528, 100), arrow(235, 50, 320, 40, 7, BLUE, 20), arrow(480, 40, 565, 50, 7, BLUE, 20), g(rect(-70, -34, 150, 70, SKIN, 30) + ''.join(rect(-110 - 6 * (k % 2), -34 + 18 * k, 70, 18, SKIN, 9) for k in range(4)) + rect(70, -30, 260, 62, '#4c9a8f', 10), 430, 515))
m, bead = mat(6, 13); save('setup.a3.2', m, bead(520, 496), arrow(565, 555, 480, 565, 7, BLUE, 20), arrow(320, 565, 235, 555, 7, BLUE, 20), g(rect(-70, -34, 150, 70, SKIN, 30) + ''.join(rect(-110 - 6 * (k % 2), -34 + 18 * k, 70, 18, SKIN, 9) for k in range(4)) + rect(70, -30, 260, 62, '#4c9a8f', 10), 430, 80))
m, bead = mat(10, 10); save('setup.a3.3', m, g(rect(-90, -11, 170, 22, '#f0c040', 3) + poly([(80, -11), (80, 11), (110, 0)], '#f3dcb0') + rect(-108, -11, 20, 22, '#e77f7f', 4), 255, 118, 1, 62), L(120, 60, 'pencil', 28), arrow(165, 62, 222, 76, 5))

# ---------- rubber band ----------
def ruler(x, y, s=1): return rect(x, y, 420, 44, '#f4d98a', 3) + ''.join(thin(x + 20 + 38 * k, y, x + 20 + 38 * k, y + (20 if k % 3 == 0 else 12), INK, 3) + (L(x + 20 + 38 * k, y + 40, str(k), 20) if k % 3 == 0 else '') for k in range(11))
def fork(): # a hand seen from above, thumb below, first finger above, opening to the left at x = 250
    return rect(-20, 250, 120, 120, '#4c9a8f', 10) + path('M90,310 C130,200 190,190 250,180', 'none', 44, INK) + path('M90,310 C130,420 190,430 250,440', 'none', 46, INK) + rect(70, 240, 90, 140, SKIN, 40) + path('M100,300 C130,206 190,192 250,180', 'none', 36, SKIN) + path('M100,320 C130,416 190,428 250,440', 'none', 38, SKIN)
save('setup.a1.0', fork(), ruler(290, 340), path('M240,172 L424,300 L240,448', 'none', 8, '#c0472f'), path('M252,172 L424,300 L252,448', 'none', 8, '#c0472f'), circ(412, 300, 22, '#fff'), pinch(424, 300, 1.05), arrow(480, 210, 580, 210, 9, INK, 24), L(530, 180, 'pull slowly', 27), arrow(200, 90, 60, 90, 6, TEAL, 20), L(260, 60, 'keep this side free', 26, TEAL, 'start'), L(424, 430, '3 centimetres', 27), L(135, 520, 'hand on the floor', 26), L(310, 150, 'band', 26), arrow(424, 405, 424, 388, 4, INK, 12))
save('setup.a1.1', rect(-10, 400, 820, 220, WOOD, 0), circ(300, 376, 24, '#fff'), path('M288,368 l14,8 l12,-8 M292,386 l16,-4', 'none', 3), hand(328, 372, 1.1), arrow(260, 320, 150, 320, 8), L(205, 290, 'slowly', 28), clock(660, 150, 5, 1.1, '5 seconds'))

# ---------- touchscreen ----------
def phone(x, y, s=1): return g(rect(-75, -140, 150, 280, BLK, 18) + rect(-64, -118, 128, 236, '#fff', 4), x, y, s)
def spoon(x, y, s=1, rot=0): return g(el(0, 0, 24, 34, '#dfe4ec') + rect(-6, 32, 12, 110, '#dfe4ec', 5), x, y, s, rot)
def pencil(x, y, s=1, rot=0): return g(rect(-60, -9, 120, 18, GOLD, 2) + poly([(60, -9), (60, 9), (84, 0)], '#f3dcb0') + rect(-74, -9, 14, 18, '#e77f7f', 3), x, y, s, rot)
def pen(x, y, s=1, rot=0): return g(rect(-60, -9, 120, 18, '#3d7dc4', 6) + poly([(60, -7), (60, 7), (80, 0)], GREY) + rect(-60, -17, 50, 7, BLK, 3), x, y, s, rot)
def glove(x, y, s=1): return g(rect(-32, 20, 64, 36, '#b5462f', 5) + rect(-34, -20, 68, 48, '#e07a3a', 12) + ''.join(rect(-34 + 17 * k, -62, 17, 56, '#e07a3a', 8) for k in range(4)) + g(rect(0, -40, 18, 52, '#e07a3a', 9), 30, 10, 1, 35), x, y, s)
def foil(x, y, s=1): return g(poly([(-48, -34), (40, -42), (50, 30), (-38, 40)], '#dfe4ec') + line([(-30, -20), (-5, 5), (-20, 26)], 3) + line([(10, -30), (20, 0), (36, 14)], 3), x, y, s)
def cloth(x, y, s=1): return g(rect(-46, -38, 92, 76, '#a9c6e4', 6) + ''.join(thin(-46, a, 46, a, '#6f95bd', 3) for a in (-18, 2, 22)), x, y, s)
def cuc(x, y, s=1): return g(circ(0, 0, 38, '#3f8a46') + circ(0, 0, 31, '#dff0b8') + ''.join(el(15 * math.cos(a), 15 * math.sin(a), 5, 3, '#f6f3d0', math.degrees(a)) for a in [k * 1.05 for k in range(6)]), x, y, s)
save('setup.a2.0', phone(270, 300, 1.7), spoon(270, 230, 1.5, -60), g(rect(-60, -40, 120, 84, SKIN, 34) + ''.join(rect(-74, -38 + 20 * k, 60, 21, SKIN, 10) for k in range(4)) + rect(50, -34, 200, 72, '#4c9a8f', 10), 520, 345, 1, 12), L(600, 120, 'the round back', 27), L(600, 152, 'of the spoon', 27), arrow(490, 130, 315, 205, 5), L(600, 500, 'hold it in', 27), L(600, 532, 'your bare hand', 27))
save('setup.a2.1', PHONE, gridp(215, 120, 5, 6, 74), L(675, 130, 'green lines:', 26, TEAL), L(675, 162, 'up and down', 26, TEAL), L(675, 240, 'blue lines:', 26, BLUE), L(675, 272, 'across', 26, BLUE), L(675, 400, 'a crossing', 26), arrow(660, 372, 520, 348, 5))
save('setup.a2.2', phone(200, 300, 1.6), g(glove(0, 0, 1.9), 250, 320, 1, -25), phone(590, 300, 1.6), *[path(f'M{x},{y - 26} C{x + 14},{y - 6} {x + 18},{y + 2} {x + 18},{y + 9} A18,18 0 0 1 {x - 18},{y + 9} C{x - 18},{y + 2} {x - 14},{y - 6} {x},{y - 26}Z', '#7cc4ee') for x, y in ((550, 210), (630, 280), (565, 380))], L(200, 570, 'a thick glove', 28), L(590, 570, 'drops of water', 28))
save('setup.a1.2', table(60, 90, (190, 120, 120, 120, 130), 90, [('pull', 'try 1', 'try 2', 'try 3', 'middle'), ('3 cm',), ('6 cm',), ('9 cm',)], 29), L(400, 510, 'how far it flew, in centimetres', 28))

# ---------- project and challenge ----------
save('setup.p1.0', *[many(x, y, n, .68, 78) for x, y, n in ((120, 150, 1), (440, 150, 2), (180, 430, 3), (600, 430, 4))], L(120, 295, '1', 32), L(440, 295, '2', 32), L(180, 575, '3', 32), L(600, 575, '4', 32), L(700, 180, 'black: minus', 25, BLK), L(700, 215, 'red: plus', 25, RED))
save('setup.p1.1', '<rect width="800" height="600" fill="#59648c"/>', rect(-10, 450, 820, 170, '#a98f7a', 0), g(light(0, 0, 0, 1.1, 1000, False, False), 330, 270), clock(660, 160, 0, 1.2), cap(640, 440, .85), holder(330, 505, .68))
save('setup.p1.2', sheet(60, 20, 680, 560), *[thin(150 + 55 * k, 50, 150 + 55 * k, 490, '#cfe0ea', 2) for k in range(1, 11)], *[thin(150, 490 - 44 * k, 700, 490 - 44 * k, '#cfe0ea', 2) for k in range(1, 11)], arrow(150, 490, 715, 490, 5), arrow(150, 490, 150, 40, 5), *[L(150 + 110 * k, 525, str(k), 30) for k in range(1, 5)], L(425, 565, 'number of capacitors', 27), g(L(0, 0, 'seconds', 28), 105, 270, 1, -90))
save('setup.ch1.0', *[res(220, 120 + 170 * i, 1.5, 0, n) + L(580, 105 + 170 * i, f'{n:,} ohms', 32) + L(580, 145 + 170 * i, t, 25) for i, (n, t) in enumerate(((330, 'orange, orange, brown'), (1000, 'brown, black, red'), (2200, 'red, red, red')))])
save('setup.ch1.1', many(140, 230, 2, .95, 110), g(light(0, 0, 0, 1, 1000, True), 600, 230), *[res(200 + 200 * i, 510, .9, 0, n) + L(200 + 200 * i, 560, f'{n:,}', 27) for i, n in enumerate((330, 1000, 2200))], L(390, 440, 'one of these goes into the empty place', 26))
save('setup.ch1.2', table(40, 60, (210, 260, 250), 90, [('resistor', 'how bright?', 'how long?'), ('330 ohms',), ('1,000 ohms',), ('2,200 ohms',)], 29), L(400, 490, 'one table for one capacitor,', 27), L(400, 525, 'and one for two side by side', 27))

# ---------- game ----------
def bean(x, y, r=0): return el(x, y, 17, 11, '#9a4a2a', r)
def bowl(x, y): return ''.join(bean(x - 60 + 30 * k, y - 8 - (k % 2) * 9, 20 * k) for k in range(5)) + path(f'M{x - 90},{y} L{x + 90},{y} C{x + 80},{y + 80} {x - 80},{y + 80} {x - 90},{y}Z', '#6fa8a0')
def die(x, y, n, s=1): P_ = {1: [(0, 0)], 6: [(-22, -25), (-22, 0), (-22, 25), (22, -25), (22, 0), (22, 25)]}[n]; return g(rect(-48, -48, 96, 96, '#fff', 14) + ''.join(dot(a, b, 9) for a, b in P_), x, y, s)
save('setup.g1.0', sheet(30, 120, 740, 170), *[rect(54 + 87 * k, 160, 80, 80, '#eef4f8', 4) + L(94 + 87 * k, 212, str(k + 1), 32) for k in range(8)], L(400, 95, 'the boxes of one player', 29), bowl(400, 430), L(400, 555, 'dry beans', 28))
save('setup.g1.1', die(150, 290, 6, 1.3), sheet(300, 90, 470, 400), L(535, 180, '1: one bean leaks out', 30), thin(330, 215, 740, 215, '#9aa3b5', 3), L(535, 290, '6: if you flash now,', 30), L(535, 330, 'your points count double', 30), thin(330, 365, 740, 365, '#9aa3b5', 3), L(535, 430, '2, 3, 4, 5: nothing', 30))
save('setup.g1.2', table(110, 20, (160, 210, 210), 40, [('turn', 'player 1', 'player 2')] + [(str(k),) for k in range(1, 13)] + [('total',)], 25))

# ---------- things you need ----------
def coil(x, y): return path(f'M{x - 60},{y + 14} C{x - 20},{y - 60} {x + 20},{y + 60} {x + 60},{y - 14}', 'none', 7, RED) + clip(x - 62, y + 40, BLK, 0, .6) + clip(x + 62, y + 10, BLK, 0, .6)
def things(key, items, cols=4):
    b = ''; n = len(items); rows = -(-n // cols); h = 590 / rows
    for i, (d_, t) in enumerate(items):
        r = i // cols; k = cols if r < rows - 1 or n % cols == 0 else n % cols; x = 800 * (i % cols + .5) / k; y = h * (r + .45); b += g(d_, x, y) + L(x, y + h * .37, t, 24)
    save(key, b)
CAP = g(cap(0, 0, .8), 0, 20); LED = led(0, 10, 0, .72); HOLD = holder(0, 0, .42, False); STOP = clock(0, 0, 0, .9); PAP = sheet(-42, -55, 84, 110) + ''.join(thin(-28, a, 28, a, '#9aa3b5', 3) for a in (-30, -8, 14)) + pencil(30, 40, .8, -50)
GP = sheet(-50, -55, 100, 110) + ''.join(thin(-50, a, 50, a, '#a9cfe0', 2) + thin(a * .9, -55, a * .9, 55, '#a9cfe0', 2) for a in range(-44, 50, 22))
ROOM = rect(-60, -55, 120, 110, '#1c2340', 6) + circ(25, -22, 15, '#f6e7a8')
things('flow.e1', [(g(CAP, -42, 0) + g(CAP, 42, 0), '2 capacitors'), (LED, 'red LED'), (res(0, 0), '1,000 ohms'), (HOLD, '2 AA, holder'), (coil(0, 0), 'clip wires'), (STOP, 'stopwatch'), (ROOM, 'dark room'), (PAP, 'pencil, paper')])
things('flow.p1', [(''.join(g(cap(0, 0, .55), -66 + 44 * k, 10) for k in range(4)), '4 capacitors'), (LED, 'red LED'), (res(0, 0), '1,000 ohms'), (HOLD, '2 AA, holder'), (coil(0, 0), 'clip wires'), (STOP, 'stopwatch'), (GP, 'graph paper'), (rect(-80, 10, 160, 28, '#f4d98a', 3) + pencil(0, -20, .9), 'ruler, pencil')])
things('flow.ch1', [(g(CAP, -42, 0) + g(CAP, 42, 0), '2 capacitors'), (LED, 'red LED'), (res(0, -45, .85, 0, 330) + res(0, 0, .85, 0, 1000) + res(0, 45, .85, 0, 2200), '3 resistors'), (HOLD, '2 AA, holder'), (coil(0, 0), 'clip wires'), (STOP, 'stopwatch')], 3)
things('flow.a1', [(f'<ellipse cx="0" cy="0" rx="74" ry="34" fill="none" stroke="#c0472f" stroke-width="13"/>', 'thick rubber band'), (circ(0, 0, 26, '#fff') + path('M-12,-8 l14,8 l12,-8 M-8,10 l16,-4', 'none', 3), 'soft paper ball'), (rect(-105, -20, 210, 40, '#f4d98a', 3) + ''.join(thin(-90 + 15 * k, -20, -90 + 15 * k, -4, INK, 3) for k in range(13)), 'ruler'), (circ(0, 0, 46, '#f0c040') + circ(0, 0, 18, '#fff') + rect(40, 24, 66, 22, '#fff3c0', 2), 'measuring tape')], 2)

# ---------- flashcards ----------
def copy(key, src): open(f'{O}/{key}.svg', 'w').write(open(f'{O}/{src}.svg').read())
save('term.1', ball(300, 170, '-'), ball(500, 170, '-'), arrow(245, 170, 165, 170, 9), arrow(555, 170, 635, 170, 9), L(400, 250, 'push', 30), ball(300, 400, '-'), ball(500, 400, '+'), arrow(350, 400, 394, 400, 9), arrow(450, 400, 406, 400, 9), L(400, 480, 'pull', 30))
for a, b in (('term.0', 'expl.4.1'), ('term.5', 'expl.3.0'), ('term.6', 'expl.3.1'), ('term.10', 'expl.7.2'), ('term.11', 'expl.7.0'), ('term.12', 'expl.1.1'), ('term.24', 'expl.13.0'), ('term.25', 'expl.4.2'), ('term.33', 'expl.8.1')): copy(a, b)
save('term.4', rect(150, 180, 500, 50, '#8b93a6', 4), rect(150, 234, 500, 110, YEL, 3), rect(150, 348, 500, 50, '#8b93a6', 4), L(400, 216, 'metal', 29, '#fff'), L(400, 300, 'insulator', 34), L(400, 384, 'metal', 29, '#fff'))
save('term.8', rect(20, 120, 240, 340, PAPER, 12), rect(280, 120, 240, 340, PAPER, 12), rect(540, 120, 240, 340, PAPER, 12), apple(140, 200, 1.3), arrow(140, 380, 140, 250, 9), L(140, 435, 'lift', 30), rect(330, 250, 140, 70, '#8b93a6', 12), *[path(f'M{360 + 40 * k},230 q-14,-20 0,-38 q14,-18 0,-36', 'none', 6) for k in range(3)], poly([(370, 380), (385, 335), (400, 360), (415, 330), (432, 380)], '#f08a2a'), L(400, 435, 'warm', 30), bulbw(660, 320), L(660, 435, 'light', 30))
save('term.9', thin(100, 500, 700, 500, INK, 5), apple(400, 470, 1.4), apple(400, 130, 1.4), arrow(400, 420, 400, 190, 9), ladderm(250, 350, ''), thin(236, 500, 264, 500, INK, 5), thin(250, 480, 250, 500, INK, 5), L(165, 320, '1 metre', 30), L(570, 320, 'about 1 joule', 32, TEAL))
save('term.14', res(400, 270, 3, 0, 1000), L(400, 420, 'the rings show how many ohms', 29))
save('term.16', aa(390, 270, 3), L(200, 400, 'minus end', 29), L(590, 400, 'plus end', 29))
save('term.27', rect(20, 60, 370, 480, PAPER, 12), rect(410, 60, 370, 480, PAPER, 12), many(205, 260, 1, .9), many(595, 260, 2, .9, 110), led(130, 440, 0, .65), res(280, 440, .7), led(520, 440, 0, .65), res(670, 440, .7), L(205, 110, '1 capacitor', 29, RED), L(595, 110, '2 capacitors', 29, RED), L(205, 528, 'the same', 27), L(595, 528, 'the same', 27))
def sine(y, n, col): return path(' '.join(f'{"M" if i == 0 else "L"}{60 + 680 * i / 240:.1f},{y - 60 * math.sin(2 * math.pi * n * i / 240):.1f}' for i in range(241)), 'none', 6, col)
save('term.29', sine(170, 2, RED), L(400, 275, 'microwave: long waves', 29), sine(400, 22, '#7a4fc0'), L(400, 510, 'light: far shorter (not to scale)', 29))
save('term.34', ball(400, 300, '-', 54), *[arrow(400 + 190 * math.cos(a), 300 + 190 * math.sin(a), 400 + 90 * math.cos(a), 300 + 90 * math.sin(a), 7, RED, 22) + pl(round(400 + 215 * math.cos(a)), round(300 + 215 * math.sin(a)), 15) for a in [math.radians(45 * k) for k in range(8)]], L(140, 560, 'plus is pulled in from all sides', 27, INK, 'start'))
save('term.35', f'<circle cx="400" cy="290" r="170" fill="none" stroke="#9aa3b5" stroke-width="4" stroke-dasharray="8 9"/>', circ(400, 290, 50, '#ef8d7f'), L(400, 302, 'centre', 24), *[e(400 + 170 * math.cos(a), 290 + 170 * math.sin(a), 18) for a in [math.radians(k) for k in (20, 110, 200)]], f'<circle cx="{400 + 170 * math.cos(math.radians(-70)):.0f}" cy="{290 + 170 * math.sin(math.radians(-70)):.0f}" r="19" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="6 5"/>', L(590, 130, 'one is missing', 28, RED), L(400, 540, 'so the atom is positive', 29))
save('spot.4', rect(0, 0, 800, 60, '#e6dcc4', 0), thin(0, 60, 800, 60, INK, 4), rect(388, 60, 24, 150, GREY, 2), poly([(352, 62), (448, 62), (425, 100), (375, 100)], '#f4f4f0'), *[g(rect(0, -14, 290, 28, '#b98a54', 10), 400 + d, 330, 1, r) for d, r in ((50, 4), (-50, 176))], rect(305, 285, 190, 84, '#f4f4f0', 34), poly([(345, 285), (455, 285), (428, 205), (372, 205)], '#dfe4ec'), arrow(540, 215, 448, 245, 7), L(550, 200, 'under this cover', 27, INK, 'start'), L(550, 234, 'is the capacitor', 27, INK, 'start'), L(400, 420, 'motor', 27), L(150, 400, 'blade', 27), L(400, 520, 'Only look. An electrician may open it, nobody else.', 27, RED))
save('term.18', L(400, 62, 'A wall socket: about 230 volts', 34), rect(170, 110, 330, 380, '#fdfdfb', 24), rect(200, 140, 180, 320, '#f1f1ec', 14), circ(290, 225, 24, BLK), circ(245, 340, 17, BLK), circ(335, 340, 17, BLK), rect(405, 215, 66, 150, '#f1f1ec', 10), rect(414, 224, 48, 66, '#dfe4ec', 6), dot(438, 335, 6, RED), L(438, 405, 'switch', 24), cross(630, 260, 62, 20), L(630, 380, 'never touch it,', 27, RED), L(630, 414, 'never poke it', 27, RED))
save('term.28', L(400, 62, 'The condenser of a ceiling fan', 34), g(curve('M-30,-118 C-40,-190 -130,-170 -170,-215', RED) + curve('M30,-118 C40,-190 130,-170 170,-215', BLK) + rect(-85, -120, 170, 300, '#f7f7f3', 22) + rect(-85, -120, 170, 46, '#dfe4ec', 14) + L(0, 10, '2.5 µF', 34) + L(0, 62, '440 V', 30), 290, 340), L(520, 290, 'another word', 29, INK, 'start'), L(520, 328, 'for capacitor', 29, INK, 'start'), L(400, 568, 'It helps the motor to start', 27, TEAL))
_em = lambda a, b, n=240: ' '.join(f'{"M" if i == 0 else "L"}{90 + 560 * i / n + a * math.sin(4 * math.pi * i / n):.1f},{300 - b * math.sin(4 * math.pi * i / n):.1f}' for i in range(n + 1))
_ems = lambda a, b, col: ''.join(thin(90 + 560 * i / 32, 300, round(90 + 560 * i / 32 + a * math.sin(math.pi * i / 8), 1), round(300 - b * math.sin(math.pi * i / 8), 1), col, 3) for i in range(33))
save('term.30', L(400, 62, 'An electromagnetic wave', 34), _ems(-62, -48, '#7aa7dc'), path(_em(-62, -48), 'none', 6, BLUE), _ems(0, 130, '#eda89e'), path(_em(0, 130), 'none', 6, RED), arrow(60, 300, 750, 300, 5), L(230, 140, 'electric: up and down', 27, RED, 'start'), L(200, 500, 'magnetic: towards you and away from you', 27, BLUE, 'start'), L(400, 568, 'Both move along together', 27, TEAL))
save('term.31', L(400, 62, 'A helium atom', 34), *[f'<circle cx="400" cy="300" r="{r}" fill="{BLUE}" opacity=".09"/>' for r in range(30, 200, 17)], circ(400, 300, 15, RED), thin(414, 290, 590, 190, INK, 3), L(600, 170, 'nucleus,', 27, INK, 'start'), L(600, 202, 'positive', 27, INK, 'start'), L(400, 535, 'the two electrons are somewhere in the blue cloud', 27, BLUE), L(400, 572, 'The nucleus is really far smaller than drawn', 24, TEAL))
save('term.32', L(130, 70, 'Gravity', 34), circ(400, 310, 92, '#4f97cf'), path('M345,262 q30,-26 62,-10 q10,26 -14,44 q-34,10 -48,-34 Z M412,322 q34,-16 52,8 q-4,36 -34,44 q-26,-16 -18,-52 Z', '#6fb04a', 3), *[apple(round(400 + 218 * math.cos(a)), round(310 + 205 * math.sin(a)), 1.1) + arrow(400 + 178 * math.cos(a), 310 + 166 * math.sin(a), 400 + 108 * math.cos(a), 310 + 108 * math.sin(a), 8, RED, 24) for a in [math.radians(k) for k in (-90, -25, 35, 90, 145, 205)]], L(400, 578, 'The Earth pulls every apple to its middle', 27, TEAL))
save('term.7', aa(390, 270, 2.6), L(400, 420, 'an AA battery pushes with 1.5 volts', 29))
save('term.26', holder(400, 260, 1.5), L(400, 480, 'two AA batteries in a holder: 3 volts', 29))
