"""The pictures of the signs of life lesson (sci.what-is-life.signs-of-life.L1): cards, steps, story and two game cards.
python3 app/build/drawings_py/rw_signs_of_life_l1.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py (the card.* ones are the fronts of game cards, in app/content/media/cards)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path
from l5_two_strands import big, TEAL
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
RED, SKY, WAT, SOIL, STEEL, WOOD, SKIN, GR, DGR, TAN, OR = '#d23c2a', '#d9eef9', '#a9d7f2', '#8a5a36', '#cdd2dc', '#e6bd84', '#b97a50', '#63b04e', '#3f8a35', '#b07a3a', '#e8743b'
def save(key, title, body, foot='', bg='', size=33):
    open(f'{O}/{key}.svg', 'w').write(wrap(bg + body + (big(400, 50, title, size) if title else '') + (big(400, 578, foot, 27, TEAL) if foot else '')))
def arrow(x1, y1, x2, y2, w=7, col=RED):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 20 * math.cos(a + d), y2 - 20 * math.sin(a + d)); c = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, c) + line([p(.55), (x2, y2), p(-.55)], w, c)
def table(y=430): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{WOOD}"/>'
def q(x, y, s=70): return big(x, y, '?', s, RED)
def yes(x, y): return line([(x - 16, y), (x - 4, y + 14), (x + 20, y - 16)], 8, f'stroke="{DGR}"')
def no(x, y): return line([(x - 14, y - 14), (x + 14, y + 14)], 8, f'stroke="{RED}"') + line([(x + 14, y - 14), (x - 14, y + 14)], 8, f'stroke="{RED}"')
# ---- things ----
def leaf(x, y, L, ang, f=GR, w=.28, rib=DGR): return g(path(f'M0,0 Q{L*.4},{-L*w*1.4} {L},0 Q{L*.4},{L*w*1.4} 0,0Z', f, 3) + line([(4, 0), (L * .82, 0)], 2, f'stroke="{rib}"'), x, y, 1, ang)
def mint(x, y, s=1, rot=0, bare=False):
    b = line([(0, 0), (0, -190)], 8, f'stroke="{DGR}"')
    for k, L in ((-70, 62), (-115, 54), (-155, 44)):
        if bare and k == -70: continue
        b += leaf(0, k, L, -28, w=.36) + leaf(0, k, L, 208, w=.36)
    return g(b + leaf(0, -186, 36, -55, w=.36) + leaf(0, -186, 36, -125, w=.36), x, y, s, rot)
def droop(x, y, s=1, rot=0):
    b = path('M0,0 Q-2,-110 34,-128 Q84,-140 96,-70', w=8, col=DGR)
    for a, c, L, r in ((4, -84, 50, 80), (-2, -70, 46, 112), (34, -126, 50, 92), (62, -130, 50, 76), (88, -104, 46, 100), (96, -72, 42, 70), (96, -72, 42, 112)): b += leaf(a, c, L, r, '#7fa85a', .26)
    return g(b, x, y, s, rot)
def tej(x, y, L=190, ang=-20):
    b = line([(-34, 0), (0, 0)], 6, f'stroke="{TAN}"') + leaf(0, 0, L, 0, '#a98a4b', .3, '#6e5524')
    return g(b + path(f'M8,0 Q{L*.4},{-L*.2} {L*.85},-5', w=2, col='#6e5524') + path(f'M8,0 Q{L*.4},{L*.2} {L*.85},5', w=2, col='#6e5524'), x, y, 1, ang)
def paper(x, y, L=170, ang=-60):
    b = rect(-70, -5, 74, 10, '#f4f4f0', 2) + leaf(0, 0, L, 0, '#f4f4f0', .32, '#b5b5b5')
    return g(b + ''.join(line([(L * t, -L * .09), (L * t, L * .09)], 3, 'stroke="#8d8d95"') for t in (.25, .36, .47, .58, .69)), x, y, 1, ang)
def glass(x, y, w=130, h=180, water=120, back=''):
    lv = y + h - water
    return path(f'M{x-w/2},{y} L{x+w/2},{y} L{x+w*.4},{y+h} L{x-w*.4},{y+h}Z', '#f2f9fd') + back + f'<path d="M{x-w/2+6+ (1-water/h)*8},{lv} L{x+w/2-6-(1-water/h)*8},{lv} L{x+w*.4-4},{y+h-4} L{x-w*.4+4},{y+h-4}Z" fill="{WAT}" opacity=".6"/>'
def plate(x, y, rx=110, f=STEEL): return el(x, y, rx, rx * .34, f) + el(x, y - 3, rx * .76, rx * .23, '#e6e9ef', 0, 'style="stroke-width:2"')
def spoon(x, y, L=170, ang=-20, f=STEEL): return g(rect(0, -6, L * .66, 12, f, 6) + el(L * .8, 0, L * .2, L * .12, f), x, y, 1, ang)
def stone(x, y, s=1): return g(path('M-50,24 Q-58,-20 -14,-34 Q34,-40 50,-4 Q58,26 30,28 Z', '#9aa0aa') + line([(-20, -12), (4, -18)], 3), x, y, s)
def salt(x, y, s=1): return g(path('M-56,20 Q-20,-10 0,-34 Q20,-10 56,20Z', '#ffffff') + ''.join(rect(a, b, 7, 7, '#ffffff', 1, 'style="stroke-width:2"') for a, b in ((-20, 6), (0, -10), (14, 6), (-4, 8))), x, y, s)
def potato(x, y, s=1): return g(path('M-62,6 Q-66,-36 -16,-42 Q40,-48 62,-14 Q74,26 26,40 Q-40,48 -62,6Z', '#d0a568') + ''.join(path(f'M{a-8},{b} Q{a},{b+8} {a+8},{b}', w=4) for a, b in ((-28, -14), (16, -22), (34, 10), (-10, 18))), x, y, s)
def shell(x, y, s=1): return g(path('M-60,-20 Q-56,44 0,46 Q56,44 60,-20Z', '#7c4f2c') + el(0, -20, 60, 17, '#f6efe0') + line([(-30, 10), (-24, 24)], 3) + line([(10, 16), (14, 30)], 3), x, y, s)
def cloth(x, y, s=1): return g(rect(-60, -30, 120, 60, '#f6f1e4', 6) + line([(-60, 0), (60, 0)], 3) + ''.join(line([(-60, k), (60, k)], 5, 'stroke="#4aa3df"') for k in (-18, 15)), x, y, s)
def bag(x, y, s=1): return g(path('M-38,46 L-38,-44 L-26,-52 L-14,-44 L0,-52 L14,-44 L26,-52 L38,-44 L38,46Z', '#d9b98a') + line([(-38, 26), (38, 26)], 3), x, y, s)
def sock(x, y, s=1, f='#f0a3b5'): return g(path('M-20,-60 L24,-60 L24,0 Q66,8 62,34 Q58,46 30,44 L-10,40 Q-24,34 -20,0Z', f) + line([(-20, -42), (24, -42)], 4), x, y, s)
def pencil(x, y, ang=0, s=1): return g(rect(0, -9, 120, 18, '#f0b832', 2) + poly([(0, -9), (-26, 0), (0, 9)], '#f3dcb8') + dot(-21, 0, 5) + rect(112, -9, 16, 18, '#e78', 3), x, y, s, ang)
def scissors(x, y, ang=0, s=1): return g(line([(0, 0), (120, -26)], 13) + line([(0, 0), (120, 26)], 13) + line([(0, 0), (118, -25)], 7, f'stroke="{STEEL}"') + line([(0, 0), (118, 25)], 7, f'stroke="{STEEL}"') + circ(-34, -18, 20, '#fff6e0') + circ(-34, 18, 20, '#fff6e0') + dot(18, 0, 5), x, y, s, ang)
def tomato(x, y, s=1): return g(el(0, 0, 76, 66, '#e0402f') + poly([(0, -62), (-26, -76), (-10, -60), (-32, -50), (0, -54), (32, -50), (10, -60), (26, -76)], GR), x, y, s)
def halftom(x, y, s=1):
    b = circ(0, 0, 88, '#e0402f') + circ(0, 0, 74, '#f08a72')
    for k in range(4):
        b += g(el(42, 0, 24, 19, '#f3b04a', 0, 'style="stroke-width:2"') + ''.join(el(a, c, 7, 4.5, '#fff2cc', r, 'style="stroke-width:1.5"') for a, c, r in ((32, -6, 20), (46, -8, -10), (54, 3, 40), (40, 7, 0))), 0, 0, 1, k * 90 + 45)
    return g(b, x, y, s)
def knife(x, y, ang=0, s=1): return g(path('M0,-12 L150,-12 Q184,-6 190,12 L0,12Z', '#e3e7ee') + rect(-90, -13, 92, 26, '#4a4f60', 8), x, y, s, ang)
def doll(x, y, s=1): return g(circ(-34, -74, 18, '#d8a878') + circ(34, -74, 18, '#d8a878') + el(0, 46, 44, 52, '#d8a878') + circ(0, -40, 44, '#d8a878') + el(0, -28, 18, 13, '#f3e0c4') + dot(-15, -48, 5) + dot(15, -48, 5) + dot(0, -34, 4) + circ(-40, 30, 14, '#d8a878') + circ(40, 30, 14, '#d8a878') + el(-22, 96, 18, 12, '#d8a878') + el(22, 96, 18, 12, '#d8a878'), x, y, s)
def pot(x, y, s=1): return g(path('M-70,-90 L70,-90 L54,0 L-54,0Z', '#c8663c') + rect(-78, -108, 156, 24, '#d77a4c', 5), x, y, s)
def crow(x, y, s=1, fly=False):
    w = (path('M-10,-6 Q-30,-90 -86,-100 Q-60,-40 20,8Z', '#3a3f52') + path('M6,-8 Q40,-84 84,-84 Q60,-30 30,8Z', '#2a2e40')) if fly else path('M-40,0 Q0,-34 30,4 Q-10,30 -66,22Z', '#2a2e40')
    return g(poly([(-50, 6), (-104, 26), (-96, 38), (-44, 24)], '#2a2e40') + el(0, 8, 56, 28, '#3a3f52', -8) + circ(54, -18, 22, '#3a3f52') + poly([(73, -26), (106, -14), (73, -8)], '#555') + circ(60, -22, 5, '#fff') + dot(60, -22, 2.5) + w + ('' if fly else line([(-6, 34), (-6, 62)], 4) + line([(16, 32), (16, 62)], 4)), x, y, s)
def hen(x, y, s=1): return g(path('M-64,-36 Q-84,-64 -60,-76 Q-44,-60 -30,-28Z', '#8a4a26') + path('M-64,-30 Q-50,46 10,40 Q56,34 50,-20 L44,-60 Q30,-70 18,-54 Q0,-10 -64,-30Z', '#c5763c') + path('M22,-62 q2,-18 10,-8 q6,-14 12,0 q10,-4 4,12Z', RED) + poly([(48, -56), (68, -48), (47, -42)], '#f0b832') + dot(38, -52, 4) + path('M-34,-8 Q-4,-10 10,4 Q-14,26 -34,-8Z', '#a65c2c') + line([(-6, 40), (-6, 62)], 4) + line([(14, 38), (14, 62)], 4), x, y, s)
def chick(x, y, s=1): return g(el(0, 0, 26, 20, '#f6d14a') + circ(20, -20, 14, '#f6d14a') + poly([(33, -23), (44, -18), (32, -14)], OR) + dot(23, -23, 3) + line([(-4, 20), (-4, 32)], 3) + line([(8, 20), (8, 32)], 3), x, y, s)
def snail(x, y, s=1, out=True):
    b = (path('M-96,40 Q-60,16 20,18 L66,12 Q76,-20 92,-16 Q110,-8 100,20 Q92,42 60,42 Z', '#b9a890') + line([(90, -14), (84, -54)], 5) + line([(100, -10), (112, -48)], 5) + dot(84, -56, 6) + dot(112, -50, 6)) if out else ''
    return g(b + circ(-6, -14, 50, '#b97f46') + path('M-6,-14 q12,-10 18,4 q0,22 -22,20 q-26,-6 -20,-32 q12,-26 40,-16 q26,16 18,44', w=5, col='#6e4420'), x, y, s)
def frog(x, y, s=1): return g(el(0, 10, 66, 40, '#7fae45') + circ(44, -24, 15, '#7fae45') + circ(44, -26, 7, '#fff') + dot(46, -26, 4) + path('M40,2 Q58,6 64,-4', w=3) + path('M-50,16 Q-86,-20 -40,-10 Q-20,20 -56,46 L-20,48', '#6b9838') + path('M30,38 L34,58 L54,58', w=7, col='#6b9838'), x, y, s)
def tad(x, y, s=1, legs=0):
    b = path('M-30,0 Q-90,-26 -128,4 Q-90,18 -30,8Z', '#6a5a46')
    if legs: b += path('M-22,14 Q-52,24 -40,46 L-22,50', w=7, col='#6a5a46') + path('M-22,-12 Q-52,-24 -40,-44 L-22,-48', w=7, col='#6a5a46')
    return g(b + el(0, 2, 40, 28, '#4d4133') + circ(22, -8, 6, '#fff') + dot(23, -8, 3), x, y, s)
def cat(x, y, s=1): return g(path('M44,60 Q96,40 78,-6', w=12) + path('M44,60 Q96,40 78,-6', w=6, col='#e0a050') + el(0, 44, 44, 52, '#e0a050') + poly([(-34, -46), (-30, -88), (-4, -60)], '#e0a050') + poly([(34, -46), (30, -88), (4, -60)], '#e0a050') + circ(0, -34, 40, '#e0a050') + dot(-14, -40, 5) + dot(14, -40, 5) + poly([(-5, -28), (5, -28), (0, -21)], '#d66') + line([(-52, -30), (-22, -24)], 2) + line([(52, -30), (22, -24)], 2), x, y, s)
def kid(x, y, c=OR, s=1, la=(-50, 40), ra=(50, 40), bun=True, face='smile', bald=False):
    p = lambda a, b: (x + a * s, y + b * s)
    b = line([p(-14, 110), p(-14, 160)], 14 * s) + line([p(14, 110), p(14, 160)], 14 * s)
    for sg, e in ((-1, la), (1, ra)): b += line([p(sg * 24, 22), p(*e)], 17 * s) + line([p(sg * 24, 22), p(*e)], 10 * s, f'stroke="{SKIN}"') + circ(*p(*e), 9 * s, SKIN)
    if bun and not bald: b += circ(x - 30 * s, y - 2 * s, 11 * s, INK) + circ(x + 30 * s, y - 2 * s, 11 * s, INK)
    b += rect(x - 30 * s, y + 8 * s, 60 * s, 108 * s, c, 16) + circ(x, y - 24 * s, 34 * s, SKIN)
    if not bald: b += f'<path d="M{x-35*s},{y-24*s} A{35*s},{35*s} 0 0 1 {x+35*s},{y-24*s} Q{x},{y-50*s} {x-35*s},{y-24*s}Z" fill="{INK}"/>'
    m = el(x, y - 4 * s, 6 * s, 7 * s, '#7a2b20') if face == 'haa' else path(f'M{x-10*s},{y-8*s} Q{x},{y+2*s} {x+10*s},{y-8*s}', w=3)
    return b + dot(x - 12 * s, y - 20 * s, 3.6 * s) + dot(x + 12 * s, y - 20 * s, 3.6 * s) + m
def side(x, y, s=1, mouth='haa', c=OR):  # a child's head and shoulders, looking to the right
    b = path('M-70,150 Q-70,74 -10,72 Q52,74 54,150Z', c) + rect(-22, 44, 40, 44, SKIN, 6) + circ(0, 0, 62, SKIN) + path('M56,-12 Q76,4 60,12', SKIN) + f'<path d="M-64,20 A64,64 0 0 1 54,-34 Q10,-44 -6,-8 Q-26,0 -30,34 Q-54,44 -64,20Z" fill="{INK}"/>' + circ(-62, 30, 20, INK) + dot(36, -10, 6)
    return g(b + (el(54, 30, 9, 11, '#7a2b20') if mouth == 'haa' else path('M34,30 Q46,38 56,28', w=4)), x, y, s)
def palm(x, y, s=1, flip=1, f=SKIN):  # an open hand seen from above, fingers up
    b = rect(-30, 50, 60, 130, OR, 10)
    for a, c, L, r in ((-37, -20, 74, -14), (-13, -28, 88, -4), (13, -28, 86, 4), (37, -18, 70, 14)): b += g(rect(-12, -L, 24, L + 20, f, 12), a, c, 1, r)
    b += g(rect(-12, -66, 24, 76, f, 12), 48 * flip, 34, 1, 52 * flip) + path('M-50,-26 Q0,-40 50,-26 L46,40 Q36,72 0,72 Q-36,72 -46,40Z', f) + f'<path d="M-44,-20 Q0,-36 44,-20 L40,20 L-40,20Z" fill="{f}"/>'
    return g(b, x, y, s)
def arm(x, y, ang=0, col=OR, L=150):
    a = math.radians(ang); p = lambda d: (x - d * math.cos(a), y - d * math.sin(a))
    return line([p(L), p(28)], 46) + line([p(L), p(28)], 38, f'stroke="{col}"') + g(el(0, 0, 32, 22, SKIN) + path('M-4,-14 Q16,-34 30,-20', SKIN), x, y, 1, ang)
def tree(x, y, s=1): return g(rect(-14, -110, 28, 110, '#9a6a3c', 3) + circ(-44, -122, 46, '#5fae4a') + circ(44, -122, 46, '#5fae4a') + circ(0, -168, 58, '#5fae4a'), x, y, s)
def clock(x, y, s=1): return g(circ(0, 0, 50, '#fff') + line([(0, 0), (0, -34)], 5) + line([(0, 0), (22, 12)], 5) + dot(0, 0, 5), x, y, s)
def card(x, y, body, w=96, h=128, f='#fff'): return rect(x - w / 2, y - h / 2, w, h, f, 8) + body
def back(x, y, w=96, h=128): return rect(x - w / 2, y - h / 2, w, h, '#4f86c9', 8) + rect(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20, '#6fa0dc', 5, 'style="stroke-width:2"')
def label(x, y, body): return rect(x - 46, y - 40, 92, 80, '#fff', 4) + body
def chair(x, y, s=1): return g(''.join(line([(a, b), (c, d)], w, 'stroke="#8a5a2e"') for a, b, c, d, w in ((-20, -38, -20, 38, 8), (-20, 4, 22, 4, 9), (20, 4, 20, 38, 8), (-20, -34, 8, -34, 6), (-20, -18, 8, -18, 6), (8, -38, 8, 4, 6))), x, y, s)
def brick(x, y, s=1): return g(poly([(-46, -10), (-26, -28), (50, -28), (30, -10)], '#d9805c') + poly([(30, -10), (50, -28), (50, 8), (30, 26)], '#a84e30') + rect(-46, -10, 76, 36, '#c4633f', 2), x, y, s)
def L3(y, s=1): return label(150, y, tree(150, y + 36, .32)) + label(400, y, chair(400, y, .8)) + label(650, y, brick(650, y + 2, .8))
def seedling(x, y, s=1): return g(path('M0,0 Q-4,-40 0,-70', w=6, col=DGR) + leaf(0, -68, 44, -30) + leaf(0, -68, 44, 210), x, y, s)
def tomplant(x, y, s=1):
    b = path('M0,0 Q6,-100 0,-200', w=8, col=DGR)
    for k, r in ((-50, 1), (-90, -1), (-130, 1), (-170, -1)): b += leaf(2, k, 74, -20 if r > 0 else 200)
    return g(b + leaf(0, -198, 50, -90) + circ(-28, -50, 19, '#e0402f') + circ(30, -84, 17, '#e0402f') + circ(-26, -118, 14, '#f0a03a'), x, y, s)
def sun(x, y, r=40): return ''.join(line([(x + (r + 12) * math.cos(k * math.pi / 4), y + (r + 12) * math.sin(k * math.pi / 4)), (x + (r + 32) * math.cos(k * math.pi / 4), y + (r + 32) * math.sin(k * math.pi / 4))], 6, 'stroke="#e8a317"') for k in range(8)) + circ(x, y, r, '#f6c744')
def nest(x, y, s=1): return g(path('M-120,-20 Q-100,70 0,72 Q100,70 120,-20 Q0,24 -120,-20Z', '#8a5a36') + ''.join(line([(a, 10 + b), (a + 60, 34 - b)], 4, 'stroke="#5c3a20"') for a, b in ((-90, 0), (-40, 14), (10, 6), (30, -4))), x, y, s)
# ---- the opening and the words ----
save('hook', 'One of these is alive. How can we tell?', palm(230, 290, 1.25, 1) + leaf(194, 290, 124, -58, w=.42) + palm(570, 290, 1.25, -1) + spoon(524, 342, 170, -62) + big(230, 568, 'a mint leaf', 29) + big(570, 568, 'a steel spoon', 29), size=32)
save('term.3', '', side(250, 250, 1.35, 'haa') + palm(600, 300, 1.1, -1) + arrow(350, 292, 505, 292, 8, '#4a8fc0') + big(436, 180, 'air comes out', 26))
# ---- the cards ----
P = [(20 + 258 * (k % 3), 70 + 246 * (k // 3)) for k in range(6)]
def box(k, t, body): x, y = P[k]; return rect(x, y, 244, 232, '#ffffff', 12) + body(x + 122, y + 105) + big(x + 122, y + 218, t, 28, TEAL)
b = box(0, 'eats', lambda x, y: crow(x - 14, y + 2, 1) + el(x + 84, y + 54, 26, 9, '#e9cf9a'))
b += box(1, 'grows', lambda x, y: kid(x - 78, y + 24, '#7ab648', .32, bald=True) + kid(x - 18, y - 6, '#7ab648', .5) + kid(x + 62, y - 36, '#7ab648', .7))
b += box(2, 'moves', lambda x, y: crow(x, y + 16, .9, True))
b += box(3, 'breathes', lambda x, y: side(x - 44, y - 24, .68, 'haa') + arrow(x + 22, y + 4, x + 84, y - 18, 6, '#4a8fc0') + arrow(x + 90, y + 24, x + 28, y + 30, 6, '#4a8fc0'))
b += box(4, 'has young', lambda x, y: hen(x - 34, y - 6, 1) + chick(x + 50, y + 24, .85) + chick(x + 94, y + 24, .85))
b += box(5, 'feels', lambda x, y: cat(x - 30, y + 2, .85) + path(f'M{x+54},{y+10} Q{x+56},{y-32} {x+74},{y-34} Q{x+92},{y-32} {x+94},{y+10}Z', '#f0b832') + dot(x + 74, y + 16, 6) + line([(x + 44, y - 36), (x + 34, y - 46)], 4) + line([(x + 40, y - 18), (x + 26, y - 20)], 4))
save('expl.0.0', 'The signs of life', b)
def car(x, y, s=1): return g(path('M-80,20 L-80,-14 L-44,-20 L-24,-50 L34,-50 L54,-18 L82,-10 L82,20Z', RED) + path('M-34,-22 L-18,-42 L4,-42 L4,-22Z', SKY) + path('M12,-22 L12,-42 L30,-42 L42,-22Z', SKY) + circ(-44, 22, 18, '#4a4f60') + circ(46, 22, 18, '#4a4f60'), x, y, s)
b = rect(30, 76, 740, 490, '#ffffff', 12) + car(400, 140, .9) + crow(640, 128, .9) + big(400, 206, 'a toy car', 26) + big(640, 206, 'a crow', 26)
for k, t in enumerate(('moves', 'eats', 'grows', 'breathes', 'has young', 'feels')):
    y = 250 + k * 54; b += line([(30, y - 32), (770, y - 32)], 2, 'stroke="#b9c0cc"') + big(70, y + 8, t, 28, a='start') + (yes(400, y) if k == 0 else no(400, y)) + yes(640, y)
save('expl.1.0', 'One sign is not enough', b)
b = rect(-10, 90, 820, 420, WAT, 0) + ''.join(circ(80 + a * 24, 240 + c * 24 + (a % 2) * 8, 15, '#eef8fd') + dot(80 + a * 24, 240 + c * 24 + (a % 2) * 8, 5) for a in range(4) for c in range(3))
b += tad(330, 262, .9) + tad(540, 262, .9, 1) + el(690, 300, 92, 26, '#7ab648') + frog(690, 250, 1) + arrow(178, 262, 206, 262) + arrow(382, 262, 410, 262) + arrow(588, 250, 616, 250)
for x, t in ((116, 'eggs'), (310, 'a tadpole'), (510, 'legs grow'), (690, 'a frog')): b += big(x, 410, t, 27)
save('expl.2.0', 'How a tadpole becomes a frog', b)
b = halftom(120, 260, 1.05) + el(330, 262, 34, 21, '#fff2cc') + rect(440, 300, 110, 60, SOIL, 6) + seedling(495, 304, .9) + rect(610, 300, 170, 60, SOIL, 6) + tomplant(695, 302, .95) + arrow(222, 262, 276, 262) + arrow(376, 262, 436, 262) + arrow(556, 262, 606, 262)
for x, t in ((120, 'a cut tomato'), (330, 'one seed'), (495, 'a baby plant'), (695, 'a tomato plant')): b += big(x, 410, t, 25)
save('expl.2.1', 'A tomato seed grows into a plant', b)
b = rect(-10, 450, 820, 160, SOIL, 0) + sun(110, 150, 44) + path('M420,452 Q426,380 420,300', w=12, col=DGR) + leaf(420, 320, 230, -18, w=.42) + leaf(420, 340, 210, 198, w=.42) + path('M420,452 Q400,500 350,520 M420,452 Q430,510 440,540 M420,452 Q450,490 500,510', w=6, col='#efe0c0')
b += arrow(170, 190, 290, 262, 8, '#e8a317') + big(140, 262, 'sunlight', 28) + arrow(600, 130, 560, 220, 8, '#4a8fc0') + big(620, 112, 'air', 28) + arrow(300, 545, 392, 440, 8, '#2f6fb5') + big(190, 556, 'water', 28, '#ffffff') + big(618, 400, 'food is made in the leaves', 26) + arrow(600, 372, 570, 318, 6, INK)
save('expl.3.0', 'How a plant eats with no mouth', b)
b = leaf(40, 320, 330, -12, w=.5) + circ(560, 310, 190, '#9fd488') + arrow(300, 285, 362, 292, 7, INK)
for x, y, r in ((500, 220, 20), (620, 250, -30), (540, 330, 60), (650, 380, 10), (470, 400, -20)): b += g(el(0, 0, 36, 22, '#5fae4a') + el(0, 0, 24, 8, '#24401e'), x, y, 1, r)
save('expl.3.1', 'The tiny holes that a leaf breathes through', b + big(190, 480, 'a leaf', 28) + big(560, 540, 'the same leaf, made very big', 28), size=31)
def sill(x, t, toward):
    b = rect(x + 20, 120, 190, 290, SKY, 4) + line([(x + 115, 120), (x + 115, 410)], 6) + sun(x + 70, 180, 22) + rect(x, 410, 370, 20, WOOD, 3) + pot(x + 290, 410, .8)
    d = (172, 190, 205, 160) if toward else (-8, -30, 25, 8)
    b += path(f'M{x+290},322 Q{x+292},270 {x+290 - (24 if toward else -8)},200', w=7, col=DGR)
    for k, a in enumerate(d): b += leaf(x + 290 - (8 * (3 - k) * (1 if toward else -.3)), 210 + k * 28, 66, a, w=.45)
    return b + big(x + 190, 480, t, 28)
save('expl.3.2', 'The leaves turn to the light', sill(20, 'the first day', False) + sill(410, 'a few days later', True))
b = tree(120, 380, 1.35) + arrow(232, 260, 286, 260) + ''.join(rect(310, 210 + k * 36, 170, 30, '#d9a763', 3) + line([(325, 225 + k * 36), (460, 225 + k * 36)], 2, 'stroke="#9a6a3c"') for k in range(4)) + arrow(500, 260, 554, 260) + spoon(590, 330, 210, -50, '#c48a4a')
for x, t in ((120, 'a tree, alive'), (395, 'pieces of wood'), (670, 'a wooden spoon')): b += big(x, 450, t, 27)
save('expl.4.0', 'Where the wooden spoon comes from', b)
def shirt(x, y, s=1): return g(path('M-40,-70 L-100,-36 L-78,4 L-54,-10 L-54,84 L54,84 L54,-10 L78,4 L100,-36 L40,-70 Q0,-44 -40,-70Z', '#8fc3e8'), x, y, s)
def boll(x, y, s=1): return g(line([(0, 40), (0, 120)], 7, 'stroke="#7a5230"') + leaf(0, 90, 60, -20) + poly([(-46, 20), (0, 60), (46, 20), (20, 44), (0, 20), (-20, 44)], '#8a5a36') + circ(-24, 0, 28, '#fff') + circ(24, 0, 28, '#fff') + circ(0, -24, 30, '#fff') + circ(0, 14, 26, '#fff'), x, y, s)
b = boll(120, 230, 1.2) + arrow(226, 250, 280, 250) + el(390, 180, 50, 16, WOOD) + rect(346, 180, 88, 130, '#fbf6ea', 4) + ''.join(line([(346, 196 + k * 16), (434, 204 + k * 16)], 2, 'stroke="#b9b09a"') for k in range(7)) + el(390, 312, 50, 16, WOOD) + arrow(500, 250, 554, 250) + shirt(680, 240, 1)
for x, t in ((120, 'cotton plant'), (390, 'thread'), (680, 'a shirt')): b += big(x, 450, t, 27)
save('expl.4.2', 'Where the cotton shirt comes from', b)
b = ''
for k, (A, t, B, u) in enumerate(((lambda y: stone(150, y, 1.1) + dot(130, y - 4, 6, '#b5502f') + dot(168, y + 6, 6, '#b5502f'), 'rock', lambda y: spoon(560, y + 26, 170, -18), 'a steel spoon'), (lambda y: rect(70, y - 30, 160, 62, '#5a9fd6', 6) + path(f'M84,{y-6} q16,-14 32,0 t32,0 t32,0 t32,0', w=4, col='#ffffff'), 'sea water', lambda y: salt(640, y + 6, 1.1), 'salt'), (lambda y: path(f'M70,{y+30} Q150,{y-50} 230,{y+30}Z', '#e8cf95') + ''.join(dot(110 + j * 20, y + 18 - (j % 2) * 14, 3, '#a58a4a') for j in range(5)), 'sand', lambda y: circ(640, y, 36, '#cfe9f5') + path(f'M620,{y+12} Q640,{y-26} 660,{y+6}', w=7, col='#3f7fc0'), 'a glass marble'))):
    y = 140 + k * 158; b += A(y) + big(150, y + 72, t, 27) + arrow(290, y, 490, y) + B(y) + big(640, y + 72, u, 27)
save('expl.5.0', 'These things never came from a living being', b, size=32)
b = el(300, 310, 230, 150, '#f3e0b0') + el(300, 310, 196, 120, '#fffaf0', 0, 'style="stroke-width:2"') + path('M180,330 Q190,230 300,226 Q400,230 420,290 Q400,360 320,350', w=20, col='#3f8a35') + path('M180,330 Q190,230 300,226 Q400,230 420,290 Q400,360 320,350', w=13, col='#a8d88a')
b += arrow(590, 200, 424, 262, 6, INK) + big(660, 180, 'a tiny', 27) + big(660, 212, 'plant', 27) + arrow(590, 400, 300, 300, 6, INK) + big(672, 396, 'food for', 27) + big(672, 428, 'the plant', 27) + big(300, 510, 'A tomato seed cut open, made very big', 27)
save('expl.6.1', 'Who is resting inside a seed?', b)
def bags(x, kind):
    b = circ(x, 400, 112, '#eaf5df' if kind < 2 else '#efe2c6')
    for a, c in ((-56, -56), (0, -56), (56, -56), (-56, 0), (0, 0), (56, 0), (-56, 56), (0, 56), (56, 56)):
        if abs(a) + abs(c) > 100: a, c = a * .84, c * .84
        b += rect(x + a - 24, 400 + c - 24, 48, 48, '#8cc9ea', 14) if kind == 0 else path(f'M{x+a-22},{400+c-18} q22,16 44,0 q-10,18 0,38 q-22,-14 -44,0 q10,-18 0,-38Z', '#8cc9ea' if kind == 1 else '#fffaf0')
    return b
b = mint(140, 270, .95) + droop(370, 270, 1.15) + tej(590, 215, 190, -12) + bags(140, 0) + bags(400, 1) + bags(660, 2)
for x, t, u in ((140, 'full of water:', 'the leaf is firm'), (400, 'some water lost:', 'the leaf hangs'), (660, 'dried up:', 'no longer alive')): b += big(x, 546, t, 25) + big(x, 576, u, 25)
save('expl.7.0', 'The tiny bags inside a leaf', b)
b = glass(200, 230, 170, 250, 190, mint(200, 430, 1.35, bare=True)) + glass(590, 230, 170, 250, 190, mint(590, 430, 1.35, bare=True) + ''.join(path(f'M{590+a},{400 - c} q{d},18 {d*.6},52', w=4, col='#fff') + path(f'M{590+a},{400 - c} q{d},18 {d*.6},52', w=2.5, col='#8a7a5a') for a, c, d in ((-3, 0, -30), (3, 0, 30), (-3, 26, -44), (3, 26, 44), (0, -14, 8)))) + arrow(330, 350, 450, 350)
save('expl.7.1', 'The picked mint can grow roots', b + big(200, 540, 'the first day', 28) + big(590, 540, 'after one or two weeks', 28))
def mim(x, shut):
    b = path(f'M{x},470 Q{x+6},330 {x},150', w=6, col='#8a5a3a')
    for k in range(7):
        y = 170 + k * 42
        for sg in (-1, 1): b += leaf(x, y, 92, (-90 + sg * 24) if shut else (-90 + sg * 76), w=.13 if shut else .2)
    return b
save('expl.8.0', 'The touch-me-not plant', mim(180, False) + mim(560, True) + arm(690, 250, 180, L=130) + big(190, 530, 'before a touch', 28) + big(570, 530, 'after a touch', 28))
# ---- Three Plates ----
def row(items): return ''.join(f(x, y) + big(x, y + 78, t, 23) for f, x, y, t in items)
it = [(lambda x, y: potato(x, y, .8), 'potato'), (lambda x, y: spoon(x - 62, y + 20, 130, -18, '#c48a4a'), 'wooden spoon'), (lambda x, y: spoon(x - 62, y + 20, 130, -18), 'steel spoon'), (lambda x, y: salt(x, y + 6, .9), 'salt'), (lambda x, y: shell(x, y, .75), 'coconut shell'), (lambda x, y: cloth(x, y, .85), 'cotton cloth'), (lambda x, y: tej(x - 50, y + 12, 120, -14), 'dry tej patta'), (lambda x, y: stone(x, y, .85), 'stone'), (lambda x, y: glass(x, y - 14, 62, 62, 42, mint(x, y + 40, .5)), 'mint in water'), (lambda x, y: bag(x, y - 2, .9), 'paper bag')]
save('flow.a1', 'What you need', row([(f, 82 + 159 * (k % 5), 140 + 168 * (k // 5), t) for k, (f, t) in enumerate(it)]) + ''.join(plate(150 + 250 * k, 480, 100) for k in range(3)) + big(400, 566, 'three plates, each with a paper label', 27))
save('setup.a1.0', '', table(230) + L3(150) + ''.join(plate(150 + 250 * k, 320, 108) for k in range(3)) + big(150, 430, 'Alive', 31) + big(400, 430, 'Once alive', 31) + big(650, 430, 'Never alive', 31) + big(400, 530, 'a tree, a wooden chair and a brick on the labels', 26))
b = rect(40, 90, 440, 110, '#fff', 12) + big(260, 138, 'Is this thing', 30) + big(260, 176, 'alive now?', 30) + arrow(490, 145, 590, 145, 7, DGR) + big(540, 128, 'yes', 27, DGR) + plate(690, 140, 90) + big(690, 206, 'Alive', 29)
b += arrow(260, 206, 260, 284, 7, RED) + big(300, 254, 'no', 27, RED) + rect(40, 292, 440, 110, '#fff', 12) + big(260, 340, 'Was it ever part of', 30) + big(260, 378, 'a plant or an animal?', 30) + arrow(490, 347, 590, 347, 7, DGR) + big(540, 330, 'yes', 27, DGR) + plate(690, 342, 90) + big(690, 408, 'Once alive', 29)
b += arrow(260, 408, 260, 486, 7, RED) + big(300, 456, 'no', 27, RED) + plate(260, 520, 90) + big(450, 530, 'Never alive', 29)
save('setup.a1.1', 'Two questions for each thing', b)
save('setup.a1.2', 'Which plate for the potato?', table(330) + potato(400, 200, 1.5) + ''.join(plate(150 + 250 * k, 410, 100) for k in range(3)) + q(540, 220) + big(150, 500, 'Alive', 29) + big(400, 500, 'Once alive', 29) + big(650, 500, 'Never alive', 29))
# ---- Breath on a Steel Plate ----
def disc(x, y, rx=34, ry=110): return el(x, y, rx, ry, STEEL) + el(x - 6, y, rx * .7, ry * .8, '#e6e9ef', 0, 'style="stroke-width:2"')
save('flow.a2', 'What you need', circ(160, 280, 116, STEEL) + circ(160, 280, 88, '#e6e9ef') + cloth(400, 300, 1.3) + doll(645, 290, 1.25) + big(160, 490, 'a steel plate', 28) + big(400, 490, 'a dry cloth', 28) + big(645, 490, 'a doll or a toy', 28))
save('setup.a2.0', '', rect(150, 60, 220, 40, STEEL, 8) + rect(330, 60, 44, 90, STEEL, 8) + rect(190, 30, 70, 30, STEEL, 6) + f'<rect x="340" y="150" width="24" height="130" fill="{WAT}"/>' + el(380, 320, 170, 60, STEEL) + el(380, 314, 130, 42, '#e6e9ef') + path('M240,330 Q300,300 352,296 Q420,300 520,338', w=8, col=WAT) + arm(570, 330, 180) + cloth(640, 490, 1.1) + big(300, 500, 'Cool the plate, then wipe it dry', 29))
save('setup.a2.1', '', side(240, 250, 1.35) + disc(560, 290) + arm(600, 330, 180, L=230) + arrow(340, 292, 510, 292, 8, '#4a8fc0') + big(425, 250, 'haaa', 32) + big(400, 530, 'What do you see on the plate?', 30))
save('setup.a2.2', '', doll(260, 280, 1.5) + disc(430, 260) + arm(470, 300, 180, L=300) + big(400, 530, 'Does the doll make the same thing?', 30))
# ---- I Am Growing ----
save('flow.a3', 'What you need', rect(70, 140, 260, 340, '#ffffff', 4) + pencil(410, 200, 50, 1.3) + sock(640, 280, 1.5) + big(200, 530, 'a sheet of paper', 27) + big(440, 420, 'a pencil', 27) + big(640, 440, 'something you', 27) + big(640, 474, 'wore as a baby', 27))
def trace(x, y, s, col=RED): return f'<g transform="translate({x} {y}) scale({s})" opacity=".95"><path d="M-46,66 L-58,40 Q-110,6 -96,-10 Q-80,-20 -56,4 L-70,-84 Q-62,-106 -44,-90 L-32,-40 L-30,-116 Q-14,-134 2,-116 L2,-40 L14,-114 Q30,-130 42,-110 L34,-36 L58,-88 Q78,-96 78,-74 L58,20 L48,66" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="10 8"/></g>'
save('setup.a3.0', '', rect(200, 40, 400, 470, '#ffffff', 4) + palm(390, 300, 1.25, -1).replace(OR, '#7ab648') + pencil(492, 222, -40) + big(400, 84, 'today\'s date', 26, TEAL) + big(400, 560, 'Keep your hand still', 30))
save('setup.a3.1', 'Does it still fit?', kid(260, 220, '#7ab648', 1.9, (-52, 46), (74, -6)) + sock(432, 176, .8) + big(610, 190, 'a baby sock', 28))
save('setup.a3.2', 'What helped you grow?', kid(190, 400, '#7ab648', .75, bald=True) + kid(560, 210, '#7ab648', 1.9) + arrow(280, 430, 420, 400) + q(350, 370, 80) + big(190, 560, 'you as a baby', 28) + big(560, 560, 'you now', 28))
# ---- A Tomato Full of Young ----
bd = lambda: rect(110, 330, 580, 120, '#d9a763', 16)
save('flow.a4', 'What you need', tomato(150, 200, 1.1) + rect(320, 120, 420, 150, '#d9a763', 14) + knife(470, 195, 0) + spoon(90, 430, 210, -12) + plate(570, 420, 150) + big(150, 320, 'a ripe tomato', 27) + big(530, 320, 'a board, and a knife for the grown-up', 24) + big(190, 510, 'a spoon', 27) + big(570, 510, 'a plate', 27))
save('setup.a4.0', 'A grown-up cuts across the middle', bd() + tomato(330, 290, 1.5) + f'<line x1="200" y1="292" x2="460" y2="292" stroke="#ffffff" stroke-width="5" stroke-dasharray="12 9"/>' + knife(560, 292, 180, 1) + arm(700, 292, 180, '#5b7fc0', 160) + big(400, 520, 'sideways, like this, and not from top to bottom', 27))
save('setup.a4.1', 'Count the seeds from one spoon', plate(400, 360, 260) + ''.join(el(290 + 36 * (k % 7), 335 + 24 * (k // 7), 11, 7, '#fff2cc', k * 37 % 90, 'style="stroke-width:2"') for k in range(18)) + spoon(200, 200, 230, 14) + arm(590, 300, 150) + halftom(110, 470, .8))
save('setup.a4.2', 'What can one seed become?', el(200, 300, 90, 56, '#fff2cc') + arrow(330, 300, 480, 300, 9) + q(620, 350, 170) + big(200, 420, 'one tomato seed', 29))
# ---- Droopy Mint ----
save('flow.e1', 'What you need', plate(190, 190, 170) + droop(90, 180, .5, 76) + droop(180, 194, .5, 76) + big(190, 300, 'two droopy mint sprigs', 25) + tej(430, 190, 150, -12) + big(500, 300, 'a dry tej patta', 25) + paper(672, 226, 92, -50) + big(695, 300, 'a paper leaf', 25) + ''.join(glass(90 + k * 110, 350, 86, 130, 90) for k in range(3)) + big(200, 520, 'three glasses of water', 25) + plate(470, 440, 90) + big(470, 520, 'a dry plate', 25) + scissors(640, 430) + big(690, 520, 'scissors', 25))
save('setup.e1.0', 'Touch each leaf', plate(400, 330, 330) + droop(180, 300, .75, 76) + droop(200, 352, .75, 78) + tej(450, 290, 170, -6) + paper(510, 372, 140, 0) + big(250, 490, 'two mint sprigs', 27) + big(620, 490, 'tej patta and paper leaf', 27))
save('setup.e1.1', 'Which ones will the water change?', droop(120, 330, 1.25) + tej(330, 260, 180, -20) + paper(640, 340, 150, -60) + q(180, 440) + q(410, 440) + q(670, 440) + big(180, 510, 'the mint', 28) + big(410, 510, 'the tej patta', 28) + big(670, 510, 'the paper leaf', 28))
def cups(dy=0): return glass(120, 270, 130, 180, 130, droop(112, 420, 1.15)) + glass(310, 270, 130, 180, 130, g(tej(0, 0, 200, -72), 290, 400)) + glass(500, 270, 130, 180, 130, paper(490, 340, 170, -72)) + plate(690, 430, 100) + droop(640, 420, .6, 76)
save('setup.e1.2', 'Three in water, one on a dry plate', table(450) + cups() + big(120, 510, 'mint', 27) + big(310, 510, 'tej patta', 27) + big(500, 510, 'paper leaf', 27) + big(690, 510, 'mint', 27))
save('setup.e1.3', 'Wait for one hour', clock(400, 240, 3) + big(400, 470, 'The big hand goes round one time', 30))
save('setup.e1.4', 'Look at each one, then touch', table(450) + ''.join(glass(x, 270, 130, 180, 130) for x in (120, 310, 500)) + plate(690, 430, 100) + q(120, 230, 90) + q(310, 230, 90) + q(500, 230, 90) + q(690, 370, 90) + big(120, 510, 'mint', 27) + big(310, 510, 'tej patta', 27) + big(500, 510, 'paper leaf', 27) + big(690, 510, 'mint', 27))
b = rect(60, 80, 680, 440, '#ffffff', 8) + line([(330, 80), (330, 520)], 4) + line([(535, 80), (535, 520)], 4) + big(195, 128, 'Thing', 27) + big(432, 128, 'At the start', 27) + big(637, 128, 'After 1 hour', 27)
for k, t in enumerate(('mint in water', 'mint on the plate', 'tej patta in water', 'paper in water')): b += line([(60, 152 + k * 92), (740, 152 + k * 92)], 4) + big(195, 208 + k * 92, t, 26)
save('setup.e1.5', 'Draw or write what you saw', b)
# ---- Window Watch ----
save('setup.a5.1', 'One mark for each living thing', rect(180, 90, 440, 420, '#ffffff', 4) + ''.join(line([(250 + k * 40, 180), (244 + k * 40, 270)], 7) for k in range(4)) + line([(226, 262), (392, 186)], 7) + ''.join(line([(450 + k * 40, 180), (444 + k * 40, 270)], 7) for k in range(3)) + crow(390, 400, 1) + pencil(560, 440, 40), 'Four marks, and the fifth goes across them')
# ---- Mint Grows Roots ----
win = lambda: rect(120, 70, 560, 340, SKY, 4) + line([(400, 70), (400, 410)], 8) + rect(60, 430, 680, 30, WOOD, 4)
def two(h=''): return glass(400, 210, 180, 220, 150, mint(365, 410, 1.2, -4, True) + mint(435, 410, 1.2, 4, True) + h)
save('setup.p1.0', '', win() + two() + big(400, 520, 'No leaves under the water', 30))
save('setup.p1.1', '', glass(260, 190, 220, 300, 210, mint(215, 460, 1.5, -4, True) + mint(305, 460, 1.5, 4, True)) + el(330, 430, 84, 84, 'none', 0, 'style="stroke-width:10"') + line([(392, 492), (470, 560)], 16) + big(600, 300, 'Look at the stalks', 29) + big(600, 340, 'under the water', 29) + q(600, 440, 80))
save('setup.p1.2', '', glass(260, 190, 220, 300, 210, mint(215, 460, 1.5, -4, True) + mint(305, 460, 1.5, 4, True)) + arm(450, 400, 180, L=260) + big(610, 270, 'Hold your finger', 29) + big(610, 310, 'beside the stalk', 29))
save('setup.p1.3', '', pot(400, 470, 1.6) + el(400, 300, 104, 16, SOIL) + mint(400, 306, 1.1, 0, True) + big(400, 550, 'One sprig goes into a pot of soil', 30))
# ---- Make a Toy That Seems Alive ----
def crayon(x, y, f): return rect(x, y, 22, 92, f, 3) + poly([(x, y), (x + 11, y - 24), (x + 22, y)], f)
mat = lambda: rect(60, 110, 220, 160, '#d9b98a', 4) + line([(170, 110), (170, 270)], 3) + big(170, 312, 'paper or card', 26) + pencil(360, 200, -50, 1.1) + crayon(460, 160, RED) + crayon(490, 160, '#4aa3df') + crayon(520, 160, '#f6c744') + big(450, 312, 'pencil and crayons', 26) + circ(680, 190, 56, '#f2e6b8') + circ(680, 190, 26, '#fff6e0') + big(680, 312, 'tape', 26) + path('M90,440 q40,-60 80,0 t80,0 q20,-50 -40,-50', w=7, col='#c2437a') + big(170, 520, 'string or wool', 26) + line([(370, 460), (560, 390)], 14) + line([(372, 459), (558, 391)], 8, 'stroke="#f6c744"') + big(460, 520, 'a straw or a stick', 26) + scissors(660, 420, 0, .9) + big(690, 520, 'scissors', 26)
save('flow.c1', 'What you need', mat())
save('setup.c1.0', 'What will your toy do?', kid(400, 250, OR, 1.7, (-60, -4), (60, -4)) + circ(170, 170, 104, '#ffffff') + big(170, 160, 'move?', 31) + big(170, 200, 'eat?', 31) + circ(282, 224, 12, '#ffffff') + circ(630, 170, 104, '#ffffff') + big(630, 160, 'grow?', 31) + big(630, 200, 'breathe?', 31) + circ(518, 224, 12, '#ffffff'))
save('setup.c1.1', 'Build your toy', table(360) + rect(250, 400, 300, 120, '#ffffff', 4, 'transform="rotate(-4 400 460)"') + scissors(500, 440, 160, .9) + kid(200, 190, OR, 1.35, (60, 110), (80, 90)) + kid(600, 130, '#5b7fc0', 1.6, (-60, 120), (40, 110), False) + table(420).replace('height="200"', 'height="0"') + big(400, 560, 'A grown-up helps with the scissors', 29))
b = rect(150, 80, 500, 440, '#ffffff', 10)
for k, t in enumerate(('Does my toy move?', 'Does it eat?', 'Does it grow?', 'Does it breathe?', 'Does it have young?', 'Does it feel?')): b += big(190, 134 + k * 70, t, 30, a='start') + rect(560, 106 + k * 70, 42, 42, '#fff6e0', 5)
save('setup.c1.2', 'Check your toy for the signs of life', b)
# ---- Mother and Baby ----
def nestling(x, y, s=1): # a crow's young in the nest, from the side: bare pink skin, a few dark quills, the beak open upwards
    b = path('M14,40 Q28,-20 30,-44 L64,-30 Q66,10 44,54Z', '#d99c8c') + el(-10, 40, 70, 50, '#d99c8c') + poly([(56, -76), (74, -142), (92, -66)], '#4a4450') + poly([(66, -48), (134, -98), (84, -34)], '#4a4450') + poly([(70, -72), (78, -124), (120, -88), (80, -44)], '#e0503f')
    b += line([(56, -76), (72, -62), (66, -46)], 7, 'stroke="#f0c07a"') + circ(46, -56, 32, '#d99c8c') + circ(50, -62, 9, '#4a4f60') + dot(52, -64, 3) + path('M-48,24 Q-78,40 -50,66 Q-26,62 -14,40Z', '#c98a7a') + ''.join(line([(u, v), (u - 12, v + 9)], 4) for u, v in ((-20, 0), (-36, 8), (-2, 2), (-30, 38), (-42, 46), (24, -18), (28, 0)))
    return g(b + nest(0, 78, 1.1), x, y, s)
save('setup.g1.0', 'Get the 20 cards ready', card(170, 230, hen(170, 226, .62)) + card(300, 300, chick(298, 300, 1)) + card(170, 400, frog(170, 396, .6)) + card(300, 470, tad(322, 470, .6)) + rect(430, 130, 300, 340, '#ffffff', 4) + ''.join(f'<line x1="430" y1="{130 + k * 113}" x2="730" y2="{130 + k * 113}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' for k in (1, 2)) + f'<line x1="580" y1="130" x2="580" y2="470" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' + crow(500, 186, .5) + nestling(652, 194, .32) + tree(505, 348, .46) + ''.join(el(a, b, 5, 7, '#f0b030') for a, b in ((487, 292), (510, 280), (524, 296), (504, 304))) + seedling(655, 334, .9) + tomplant(505, 462, .42) + seedling(655, 455, .7) + scissors(700, 510, 180, .9))
G = [(150 + 125 * (k % 5), 134 + 113 * (k // 5)) for k in range(20)]
save('setup.g1.1', 'Turn over two cards', ''.join(back(x, y, 84, 106) if k not in (6, 13) else card(x, y, (hen(x, y - 4, .55) if k == 6 else tad(x + 18, y, .5)), 84, 106) for k, (x, y) in enumerate(G)), 'Do these two belong together?')
save('setup.g1.2', 'Count your pairs', ''.join(card(160 + k * 190, 240, '', 90, 120) + card(190 + k * 190, 270, '', 90, 120) for k in range(3)) + hen(188, 268, .55) + chick(0, 0, 0) + frog(378, 268, .5) + crow(566, 270, .42) + big(170, 400, '1', 44, RED) + big(365, 400, '2', 44, RED) + big(555, 400, '3', 44, RED) + big(400, 500, 'Two cards that belong together make one pair', 28))
# ---- Wiggle, Sit or Statue ----
wig = lambda x, y, s: ''.join(path(f'M{x+d*s},{y-20*s} q{16*s},{20*s} 0,{40*s} t0,{40*s}', w=6, col=RED) for d in (-90, 90))
def sit(x, y, c, s=1):
    k = kid(0, 0, c, 1, (-48, 74), (48, 74)); k = k[k.index('/>', k.index('/>') + 2) + 2:]
    return g(k + el(-36, 122, 44, 16, '#5a4a7a', 8) + el(36, 122, 44, 16, '#5a4a7a', -8), x, y, s)
save('setup.g2.0', 'The three moves', kid(140, 220, OR, 1.3, (-62, -46), (62, -46)) + wig(140, 260, 1.15) + sit(400, 274, '#7ab648', 1.3) + kid(660, 220, '#4aa3df', 1.3, (-34, 80), (34, 80)) + rect(600, 430, 120, 26, '#9aa0aa', 4) + ''.join(big(x, 504, t, 27) + big(x, 540, u, 27, TEAL) for x, t, u in ((140, 'Alive:', 'wiggle'), (400, 'Once alive:', 'sit down'), (660, 'Never alive:', 'freeze'))))
save('setup.g2.1', 'Listen, think, then move', kid(210, 200, '#5b7fc0', 1.7, (-44, 60), (78, 20), False) + card(372, 232, '', 84, 110) + back(372, 232, 84, 110) + kid(600, 260, OR, 1.3, (-44, 50), (44, 50)) + q(690, 190, 80) + big(210, 548, 'the caller reads a card', 27) + big(600, 548, 'you move, or you don\'t', 27))
save('setup.g2.2', 'Is the fan alive?', line([(400, 80), (400, 170)], 16) + ''.join(g(path('M30,-14 L230,-30 Q250,0 230,26 L30,14Z', '#c9a06a'), 400, 200, 1, a).replace('scale(1)', 'scale(1,.5)') for a in (0, 0)) + el(545, 200, 120, 16, '#c9a06a') + el(255, 200, 120, 16, '#c9a06a') + el(400, 200, 44, 26, '#8d93a3') + path('M180,262 Q400,330 620,262', w=6, col=RED) + line([(600, 284), (620, 262), (590, 260)], 6, f'stroke="{RED}"') + kid(400, 372, '#4aa3df', 1, (-28, 78), (28, 78)) + q(520, 420, 80), '', )
# ---- the story and around the house ----
def tulsi(x, y, s=1):
    b = path('M0,0 Q4,-80 0,-170', w=7, col='#6b4a2a')
    for k, L in ((-50, 56), (-90, 60), (-130, 50)): b += leaf(0, k, L, -24, w=.4) + leaf(0, k, L, 204, w=.4)
    b += leaf(0, -168, 40, -90, w=.4)
    return g(b, x, y, s)
save('story.2', '', path('M120,300 L680,300 L600,590 L200,590Z', '#c8663c') + el(400, 300, 284, 74, '#d77a4c') + el(400, 300, 250, 58, SOIL) + tulsi(430, 300, 1.2) + line([(290, 318), (270, 232)], 9, 'stroke="#c48a4a"') + path('M300,322 Q400,352 490,326 Q560,300 622,286', w=11, col='#8d93a3') + path('M300,322 Q400,352 490,326 Q560,300 622,286', w=7, col='#f4f8fb') + snail(660, 262, .9, False) + big(250, 210, 'the stick', 26) + big(400, 440, 'a thin silver line', 29, '#ffffff'))
save('spot.1', '', rect(300, 60, 440, 380, SKY, 4) + line([(520, 60), (520, 440)], 8) + rect(60, 440, 690, 30, WOOD, 4) + path('M340,170 L340,220 Q300,240 300,280 L300,436 L460,436 L460,280 Q460,240 420,220 L420,170Z', '#eef8fd') + f'<path d="M304,300 L456,300 L456,432 L304,432Z" fill="{WAT}" opacity=".7"/>' + path('M380,380 Q384,240 380,150 Q360,90 260,110 Q170,130 140,230', w=8, col=DGR) + ''.join(leaf(x, y, 84, a, w=.5) for x, y, a in ((380, 180, -30), (376, 130, -80), (300, 104, -110), (230, 120, 200), (160, 180, 150), (140, 230, 100))) + ''.join(path(f'M380,{y} q{d},16 {d*.7},50', w=4, col='#ffffff') for y, d in ((340, -40), (350, 40), (372, -22), (376, 24))) + big(400, 540, 'white roots in the water', 29))
save('spot.3', '', ''.join(rect(-10 + (k % 5) * 170 - (k // 5 % 2) * 80, 60 + (k // 5) * 76, 164, 70, '#c98a66', 3) for k in range(30)) + snail(360, 250, 1.4) + ''.join(dot(a, c, 6, '#8fc4e6') for a, c in ((120, 140), (620, 120), (700, 330), (90, 380), (540, 430))) + pot(660, 560, 1) + seedling(660, 455, 1.4))
# ---- fronts of the game cards ----
save('card.crowchick', '', nestling(390, 320, 1.75))
save('flow.a5', 'What you need', rect(60, 120, 320, 330, SKY, 4) + line([(220, 120), (220, 450)], 8) + line([(60, 285), (380, 285)], 8) + tree(140, 440, .9) + crow(300, 400, .5) + rect(40, 450, 360, 24, WOOD, 4) + big(220, 520, 'a window or balcony', 28) + rect(470, 170, 150, 200, '#ffffff', 4) + big(545, 420, 'paper', 28) + pencil(668, 330, -50) + big(700, 420, 'a pencil', 28))
save('flow.p1', 'What you need', mint(105, 400, 1.2, -8) + mint(185, 400, 1.2, 8) + big(145, 470, '2 mint sprigs', 27) + glass(400, 190, 150, 210, 140) + big(400, 470, 'a clear glass', 27) + big(400, 503, 'of water', 27) + pot(655, 400, 1.3) + el(655, 262, 84, 13, SOIL) + big(655, 470, 'a small pot with soil,', 27) + big(655, 503, 'if you have one', 27))
save('card.tumbler', '', path('M270,110 L530,110 L490,500 L310,500Z', STEEL) + el(400, 110, 130, 28, '#aab1bf') + line([(304, 170), (334, 460)], 10, 'stroke="#ffffff"'))
def askbox(x, y, x1, y1, x2, y2, w=180, h=52): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6) + rect(x, y, w, h, '#ffffff', 8)  # an empty box for a name, with a line to the part
save('ws.ws-core.13', 'What is on each plate?', ''.join(plate(x, 340, 125) + rect(x - 105, 430, 210, 60, '#ffffff', 8) for x in (135, 400, 665)) + potato(95, 318, .9) + mint(150, 345, .75, 28) + cloth(365, 325, .9) + spoon(355, 352, 160, -28, WOOD) + salt(625, 325, .9) + spoon(630, 352, 150, -24))
save('ws.ws-stretch.13', 'A land snail', line([(686, 338), (738, 356)], 9) + snail(380, 330, 3) + dot(536, 402, 11) + askbox(50, 90, 200, 142, 290, 205) + askbox(560, 70, 640, 122, 634, 160) + line([(680, 122), (712, 172)], 3) + askbox(445, 510, 536, 515, 536, 414))
