"""Code-drawn diagrams for Science units: spinning L4, swings-and-pendulums L4, cause-and-effect L4, chance L4, entropy L4, order-and-chaos L4.
python3 app/build/drawings_py/l45_h520.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
SP, SW, CA, CH, EN, OC = 'sci.motion.spinning.L4', 'sci.motion.swings-and-pendulums.L4', 'sci.order-chaos.cause-and-effect.L4', 'sci.order-chaos.chance.L4', 'sci.order-chaos.entropy.L4', 'sci.order-chaos.order-and-chaos.L4'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def dcirc(cx, cy, r, col=INK, w=3): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def arc(cx, cy, r, d0, d1, mk=True):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1-d0) > 180 else 0} {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def tang(cx, cy, r, deg, L=60, col=None):
    """arrow starting at point on circle (clockwise from top) going along the tangent"""
    x, y = pol(cx, cy, r, deg); a = math.radians(deg); dx, dy = math.cos(a), math.sin(a)
    return arrow(round(x), round(y), round(x + dx * L), round(y + dy * L))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def earth(x, y, r):
    return circ(x, y, r, '#4aa3df') + path(f'M{x-r*.5},{y-r*.5} q{r*.3},{-r*.2} {r*.5},{r*.1} q{-r*.1},{r*.4} {-r*.4},{r*.35}z', GREEN, 3) + path(f'M{x+r*.15},{y+r*.3} q{r*.4},{-r*.1} {r*.45},{r*.15} q{-r*.2},{r*.3} {-r*.45},{r*.1}z', GREEN, 3)
def moon(x, y, r): return circ(x, y, r, '#c9ced8') + dot(x - r * .3, y - r * .2, r * .18, '#a0a6b4') + dot(x + r * .3, y + r * .3, r * .22, '#a0a6b4')
def glow(x, y, r, col='#ffe27a'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".55"/><circle cx="{x}" cy="{y}" r="{r*.75}" fill="{col}" opacity=".6"/>'
def fist(x, y, s=1, rot=0):
    b = rect(-28, -22, 56, 44, '#e9b48a', 14) + ''.join(thin(-14 + k * 14, -22, -14 + k * 14, -8, INK, 3) for k in range(3))
    return g(b, x, y, s, rot)
def bag(x, y, s=1, f='#c98a4b'):
    b = path('M-26,-14 Q-34,26 -22,34 L22,34 Q34,26 26,-14Z', f) + path('M-14,-14 Q0,-44 14,-14', 'none', 4) + ''.join(circ(dx, dy, 7, YEL) for dx, dy in ((-9, 8), (8, 12), (-2, 22), (10, 24)))
    return g(b, x, y, s)
def coin(x, y, r=14, f=YEL): return circ(x, y, r, f) + circ(x, y, r * .6, f).replace('class="o"', 'class="o n" style="stroke-width:2"')
def stopwatch(x, y, r=60, deg=6):
    hx, hy = pol(x, y, r - 12, deg)
    b = rect(x - 9, y - r - 22, 18, 20, STEEL, 3) + circ(x, y, r, '#fff') + ''.join(thin(*pol(x, y, r - 4, k * 30), *pol(x, y, r - 14, k * 30), INK, 3) for k in range(12))
    return b + f'<line class="o" x1="{x}" y1="{y}" x2="{hx:.0f}" y2="{hy:.0f}" style="stroke-width:4"/>' + dot(x, y, 6, RED)
def pend(px, py, L, deg, br=22, f=ORG, ghost=False):
    bx, by = pol(px, py, L, deg); by = py + L * math.cos(math.radians(deg)); bx = px + L * math.sin(math.radians(deg))
    if ghost: return f'<line x1="{px}" y1="{py}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{INK}" stroke-width="3" opacity=".4"/><circle cx="{bx:.0f}" cy="{by:.0f}" r="{br}" fill="{f}" stroke="{INK}" stroke-width="3" opacity=".4"/>'
    return thin(px, py, round(bx), round(by), INK, 4) + circ(round(bx), round(by), br, f)
def pbx(px, py, L, deg): return (round(px + L * math.sin(math.radians(deg))), round(py + L * math.cos(math.radians(deg))))
def hook(x, y): return path(f'M{x},{y-30} L{x},{y} q0,22 -16,22', 'none', 7, STEEL)

# ================= SPINNING =================
# term.0 stone on a string from above
cx, cy, R = 400, 320, 190
b = dcirc(cx, cy, R, GREY, 4) + ''.join(tang(cx, cy, R, d, 62) for d in (60, 150, 240, 330))
sx, sy = pol(cx, cy, R, 10)
b += thin(cx, cy, round(sx), round(sy), INK, 5) + circ(round(sx), round(sy), 24, '#8f8f98') + dot(cx, cy, 9, RED)
b += T(cx, cy + 40, 'centre') + T(round(sx) + 40, round(sy) - 40, 'stone', 's', 'start') + T(round(cx + 70), round(cy - 120), 'string')
put(SP, 'term.0', b)

# term.1 merry-go-round from above
cx, cy, R = 400, 310, 220
b = circ(cx, cy, R, '#f4d9a8') + circ(cx, cy, R - 60, '#fbe9c4')
for k in range(8):
    a = k * 45 + 22
    hx, hy = pol(cx, cy, R - 30, a)
    ar = math.radians(a); b += el(round(hx), round(hy), 30, 14, '#8b5a2b', a) + circ(round(hx + 34 * math.cos(ar)), round(hy + 34 * math.sin(ar)), 11, '#8b5a2b')
b += thin(cx, cy, cx + R, cy, INK, 5) + dot(cx, cy, 11, RED) + T(cx - 5, cy - 24, 'centre') + T(cx + 140, cy - 12, 'radius')
put(SP, 'term.1', b)

# term.2 radius with tape; tight and wide bend
cx, cy, R = 230, 300, 150
b = circ(cx, cy, R, '#cfe8f7') + rect(cx, cy - 14, R, 28, YEL, 3)
for k in range(11): b += thin(cx + k * R / 10, cy - 14, cx + k * R / 10, cy - (3 if k % 2 else -4) - 3 + 6 * 0 + (-0), INK, 2)
b += dot(cx, cy, 9, RED) + T(cx + R / 2, cy - 30, 'radius') + T(cx + R / 2, cy + 46, '40 centimetres')
b += circ(610, 170, 50, '#cfe8f7') + T(610, 252, 'tight bend') + circ(610, 400, 100, '#cfe8f7') + T(610, 536, 'wide bend')
b += T(cx, 540, 'a circle', 's')
put(SP, 'term.2', b)

# term.3 grinding wheel, tangent, sparks
cx, cy, R = 300, 360, 190
b = thin(60, 170, 740, 170, '#d96a3a', 4) + circ(cx, cy, R, '#a8afc0') + circ(cx, cy, R - 55, '#c9ced8') + circ(cx, cy, 24, STEEL) + dot(cx, cy, 8)
b += arc(cx, cy, R - 30, -50, 40) + path('M262,86 L330,86 L322,150 L270,150Z', '#6b5a4a') + rect(268, 150, 54, 16, STEEL, 3)
for k, (sx_, sy_) in enumerate(((380, 160), (450, 150), (520, 163), (590, 156), (660, 160))): b += poly([(sx_, sy_ - 11), (sx_ + 4, sy_ - 3), (sx_ + 13, sy_), (sx_ + 4, sy_ + 3), (sx_, sy_ + 11), (sx_ - 4, sy_ + 3), (sx_ - 13, sy_), (sx_ - 4, sy_ - 3)], '#ffd84a')
b += T(560, 215, 'tangent', 't')
put(SP, 'term.3', b)

# term.6 coin leaves a turntable
cx, cy, R = 280, 320, 170
a0 = 60; x0, y0 = pol(cx, cy, R, a0)
b = circ(cx, cy, R, '#e9eef5') + dcirc(cx, cy, R - 40, GREY, 3) + dot(cx, cy, 8, GREY) + arc(cx, cy, R - 80, -60, 40)
b += tang(cx, cy, R, a0, 250) + circ(round(x0), round(y0), 20, YEL) + T(cx, cy + 70, 'turntable') + T(560, 360, 'goes straight on', 's', 'start')
put(SP, 'term.6', b)

# term.7 taut string, bag and hand
b = thin(190, 300, 640, 300, INK, 5) + fist(150, 300, 1.4) + bag(660, 318, 1.5)
b += arrow(300, 255, 540, 255) + arrow(520, 345, 280, 345)
b += T(430, 235, 'the string pulls the hand') + T(380, 395, 'the string pulls the bag')
put(SP, 'term.7', b)

# term.8 car on a bend, friction at the wheel
b = path('M386,557 A400,400 0 0 0 363,17', 'none', 120, '#9aa0ad', 'stroke-linecap="butt"').replace('class="o"', 'class="n"') + '<path d="M386,557 A400,400 0 0 0 363,17" fill="none" stroke="#9aa0ad" stroke-width="120"/>'
b = '<path d="M386,557 A400,400 0 0 0 363,17" fill="none" stroke="#9aa0ad" stroke-width="130"/>' + '<path d="M386,557 A400,400 0 0 0 363,17" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="14 12"/>'
b += dashed([(480 - 40 * math.sin(math.radians(t)) * 0 - 0, 300)], GREY) if False else ''
for wx, wy in ((438, 232), (522, 232), (438, 340), (522, 340)): b += rect(wx - 9, wy - 22, 18, 44, '#2a2f45', 4)
b += rect(445, 205, 70, 160, RED, 18) + rect(455, 232, 50, 34, '#bfe3f5', 6) + rect(455, 322, 50, 20, '#bfe3f5', 6)
b += arrow(430, 232, 340, 232) + T(330, 212, 'friction', 's', 'end') + T(480, 120, 'road ahead', 's') + arrow(480, 190, 470, 150) if False else ''
b += arrow(428, 232, 330, 232) + T(330, 205, 'friction', 's', 'end') + T(300, 70, 'road ahead', 's', 'end') + dot(80, 300, 8, INK) + T(100, 335, 'middle of the bend', 's', 'start')
put(SP, 'term.8', b)

# term.9 gravity Earth, Moon, stone
b = dcirc(300, 360, 350, GREY, 3) + sun(80, 80, 32) + earth(300, 380, 110) + moon(600, 180, 28) + circ(300, 150, 16, '#8f8f98')
b += arrow(300, 180, 300, 262) + arrow(566, 202, 430, 282) + T(390, 215, 'gravity') + T(300, 120, 'stone') + T(600, 140, 'Moon') + T(300, 530, 'Earth') + T(80, 150, 'Sun') + T(690, 575, 'not to scale', 's', 'end')
put(SP, 'term.9', b)

# term.10 Sun, Earth, Moon rings
b = dcirc(400, 300, 220, GREY, 3) + sun(400, 300, 45) + dcirc(620, 300, 60, GREY, 3) + earth(620, 300, 24) + moon(680, 300, 11)
b += T(400, 390, 'Sun', 't') + T(620, 395, 'Earth') + T(722, 270, 'Moon', 's', 'start') + T(400, 100, 'Earth\'s path round the Sun') + T(540, 215, 'Moon\'s path', 's', 'end') + T(400, 575, 'not to scale', 's')
put(SP, 'term.10', b)

# term.11 heavy stone and light bag
b = ''
for cx, kind in ((200, 'stone'), (600, 'bag')):
    b += dcirc(cx, 280, 130, GREY, 3) + thin(cx, 280, cx + 130, 280, INK, 4) + fist(cx, 280, .8)
    b += circ(cx + 130, 280, 34, '#8f8f98') if kind == 'stone' else bag(cx + 130, 285, .9)
b += arrow(cx - 480 + 330, 235, 215, 235) if False else ''
b += arrow(318, 235, 200, 235) + arrow(718, 235, 680, 235) + T(200, 105, 'heavy stone') + T(600, 105, 'light bag') + T(260, 190, 'big pull', 's') + T(698, 190, 'small pull', 's') + T(400, 520, 'heavy pulls more', 't')
put(SP, 'term.11', b)

# term.12 count turns
cx, cy, R = 280, 320, 170
a = 30; x1, y1 = pol(cx, cy, R, a)
b = dcirc(cx, cy, R, GREY, 4) + thin(cx, cy, round(x1), round(y1), INK, 4) + bag(round(x1), round(y1), 1) + fist(cx, cy, .8)
b += thin(cx - 14, cy - R - 24, cx + 14, cy - R + 24, RED, 7) + T(cx, cy - R - 38, 'start') + arc(cx, cy, R + 38, 50, 110)
for k, yy in enumerate((170, 300, 430)): b += circ(640, yy, 44, '#fff') + T(640, yy + 10, str(k + 1), 't') + (arrow(640, yy + 48, 640, yy + 82) if k < 2 else '')
b += T(640, 85, 'turns', 't')
put(SP, 'term.12', b)

# term.15 one trip in one second
cx, cy, R = 270, 330, 170
x1, y1 = pol(cx, cy, R, -40)
b = dcirc(cx, cy, R, GREY, 4) + thin(cx, cy, round(x1), round(y1), INK, 4) + bag(round(x1), round(y1), 1) + fist(cx, cy, .8) + tang(cx, cy, R, -40, 70)
b += stopwatch(630, 280, 80, 6) + T(630, 410, '1 second', 't') + T(400, 570, 'one trip in 1 second', 't')
put(SP, 'term.15', b)

# ================= SWINGS =================
# roots.0 bars trade places
px, py, L = 400, 40, 260
b = thin(300, py, 500, py, INK, 8) + path(f'M{px-174},{py+193} Q{px},{py+L+107} {px+174},{py+193}', 'none', 3, GREY, 'stroke-dasharray="8 7"')
for deg, hh, ss, cxx in ((-42, 140, 5, 206), (0, 5, 140, 400), (42, 140, 5, 594)):
    bx, by = pbx(px, py, L, deg)
    b += thin(px, py, bx, by, INK, 3) + glow(bx, by + 30, 46) + bag(bx, by + 30, 1.1)
    base = 538
    b += rect(cxx - 85, base - 165, 170, 210, '#fff', 8).replace('class="o"', 'class="o" style="stroke-width:2"')
    b += rect(cxx - 62, base - hh, 40, hh, BLUE, 3) + rect(cxx + 22, base - ss, 40, ss, ORG, 3)
    b += T(cxx - 42, base + 28, 'height', 's') + T(cxx + 42, base + 28, 'speed', 's')
put(SW, 'roots.0', b)

# term.1 pivot
b = rect(120, 100, 560, 34, '#8b5a2b', 6) + rect(150, 134, 26, 430, '#8b5a2b', 4) + rect(624, 134, 26, 430, '#8b5a2b', 4)
for hx in (300, 500):
    b += path(f'M{hx},134 L{hx},150', 'none', 6, STEEL) + circ(hx, 164, 12, STEEL).replace('class="o"', 'class="o n"') 
    for k in range(7): b += el(hx, 190 + k * 38, 9, 16, STEEL) if k % 2 == 0 else el(hx, 190 + k * 38, 4, 16, STEEL)
b += rect(260, 460, 280, 24, '#d9a066', 4) + f'<ellipse cx="400" cy="152" rx="170" ry="40" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="10 8"/>' + T(400, 70, 'pivot', 't') + arrow(400, 80, 400, 108) if False else ''
b += rect(260, 460, 280, 24, '#d9a066', 4) + f'<ellipse cx="400" cy="156" rx="190" ry="46" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="10 8"/>' + T(400, 58, 'pivot', 't') + T(400, 560, 'the chains hang from the hooks', 's')
put(SW, 'term.1', b)

# term.2 bob
b = thin(300, 90, 500, 90, INK, 8) + rect(250, 70, 300, 24, '#8b5a2b', 4) + hook(400, 160).replace(f'M400,130', 'M400,130') + thin(400, 182, 400, 280, INK, 3)
b += path('M370,280 Q400,262 430,280 L470,330 Q490,470 400,495 Q310,470 330,330Z', '#bfe3f5', 4, None, 'opacity=".85"') + thin(385, 280, 415, 280, INK, 6)
for dx, dy in ((-26, 360), (22, 355), (0, 400), (-28, 425), (26, 420)): b += coin(400 + dx, dy, 24)
b += T(560, 400, 'bob', 't', 'start') + arrow(555, 385, 475, 385) + T(560, 300, 'thread', 's', 'start') + arrow(555, 290, 410, 230) + T(130, 380, 'five coins', 's', 'start') + arrow(250, 385, 345, 385)
put(SW, 'term.2', b)

# term.3 one period
px, py, L = 330, 70, 380
b = thin(260, py, 400, py, INK, 8) + thin(px, py, px, py + L + 20, GREY, 2) + pend(px, py, L, -30, 24, ORG) + pend(px, py, L, 30, 24, ORG)
b += T(*[v for v in (pbx(px, py, L, -30)[0], pbx(px, py, L, -30)[1] + 60)], '1', 't') + T(pbx(px, py, L, 30)[0], pbx(px, py, L, 30)[1] + 60, '2', 't')
b += f'<path class="o n" d="M{pbx(px,py,L+70,-26)[0]},{pbx(px,py,L+70,-26)[1]} A{L+70},{L+70} 0 0 0 {pbx(px,py,L+70,26)[0]},{pbx(px,py,L+70,26)[1]}" marker-end="url(#a)"/>'
b += f'<path class="o n" d="M{pbx(px,py,L-110,26)[0]},{pbx(px,py,L-110,26)[1]} A{L-110},{L-110} 0 0 1 {pbx(px,py,L-110,-26)[0]},{pbx(px,py,L-110,-26)[1]}" marker-end="url(#a)"/>'
b += T(px, 330, 'back to 1', 's').replace('330', '330') + stopwatch(650, 300, 70, 12) + T(650, 410, 'one period', 't') + T(650, 440, '(1 to 2 and back to 1)', 's').replace('class="s"', 'class="s" style="font-size:18px"')
put(SW, 'term.3', b)

# term.4 amplitude
px, py, L = 400, 60, 340
ex, ey = pbx(px, py, L, 28)
b = thin(300, py, 500, py, INK, 8) + dashed([(px, py), (px, py + L + 90)], GREY, 3) + pend(px, py, L, 28, 26, ORG, True) + pend(px, py, L, 0, 26, ORG)
b += dashed([(ex, ey + 30), (ex, py + L + 90)], GREY, 3) + arrow(round((px + ex) / 2), py + L + 80, ex - 2, py + L + 80) + arrow(round((px + ex) / 2), py + L + 80, px + 2, py + L + 80) + T(round((px + ex) / 2), py + L + 125, 'amplitude', 't') + T(px - 30, py + 190, 'middle', 's', 'end')
put(SW, 'term.4', b)

# term.6 two forms of energy
def cricket(x, y, r=40): return circ(x, y, r, '#c0392b') + f'<path d="M{x-r*.8},{y-r*.3} Q{x},{y-r*.8} {x+r*.8},{y-r*.3}" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="5 5"/>'
b = rect(60, 520, 680, 50, '#c9b17a', 4) + glow(230, 270, 78) + dashed([(70, 420), (140, 330), (230, 270)], GREY, 3) + cricket(230, 270) + ''.join(thin(120 - k * 12, 270 + k * 30 - 30, 170 - k * 12, 270 + k * 30 - 30, INK, 3) for k in range(3))
b += rect(570, 330, 40, 190, '#8b5a2b', 3) + rect(545, 316, 90, 22, '#8b5a2b', 4) + glow(590, 270, 78) + cricket(590, 270) + T(230, 175, 'moving', 't') + T(590, 175, 'high up', 't')
put(SW, 'term.6', b)

# term.7 height energy
b = thin(40, 560, 760, 560, INK, 4)
for hx, hy, bagy, gl in ((170, 140, 290, True), (600, 330, 480, False)):
    b += rect(hx - 20, hy - 12, 140, 18, '#8b5a2b', 3) if False else ''
    b += rect(hx - 60, hy - 20, 120, 20, '#8b5a2b', 3) + thin(hx, hy, hx, bagy - 66, INK, 4)
    if gl: b += glow(hx, bagy - 15, 70)
    b += bag(hx, bagy, 1.5)
b += dashed([(240, 335), (500, 335)], GREY, 3) if False else ''
b += dashed([(180, 330), (470, 330)], GREY, 3) + dashed([(610, 520), (470, 520)], GREY, 3) + rect(430, 330, 30, 190, YEL, 3) + ''.join(thin(430, 330 + k * 19, 444 if k % 2 else 450, 330 + k * 19, INK, 2) for k in range(1, 10))
b += T(400, 580, 'height energy', 't').replace('y="580"', 'y="590"') if False else ''
b += T(400, 60, 'height energy', 't') + T(445, 440, 'height', 's', 'end') .replace('x="445"', 'x="420"') + arrow(400, 520, 400, 337) 
put(SW, 'term.7', b)

# term.8 movement energy
b = path('M150,200 Q400,720 650,200', 'none', 3, GREY, 'stroke-dasharray="8 7"') + thin(250, 110, 550, 110, INK, 8)
b += ''.join(thin(300 - k * 14 - 90 + 90, 450 + k * 22 - 22, 340 - k * 14 - 90 + 90 - 0, 450 + k * 22 - 22, INK, 4) for k in range(3))
b += ''.join(thin(310 + k * 0 - 90 * 0 - 60, 455 + (k - 1) * 20, 360 - 0, 455 + (k - 1) * 20, INK, 4) for k in range(0))
b = path('M150,200 Q400,720 650,200', 'none', 3, GREY, 'stroke-dasharray="8 7"')
b += glow(400, 468, 78) + ''.join(thin(200 + k * 12, 440 + k * 24, 330 + k * 12, 440 + k * 24, INK, 4) for k in range(3)) + bag(400, 470, 1.3)
b += ''.join(thin(535 + k * 0, 330 + (k - 1) * 16, 555, 330 + (k - 1) * 16, INK, 4) for k in range(3)) + bag(578, 336, .7)
b += T(400, 90, 'movement energy', 't')
put(SW, 'term.8', b)

# term.9 total stays the same
b = circ(235, 105, 12, BLUE) + T(255, 112, 'height', 's', 'start') + circ(420, 105, 12, ORG) + T(440, 112, 'movement', 's', 'start')
for yy, f, lab in ((170, 1, 'top of swing'), (290, .5, 'on the way down'), (410, 0, 'bottom')):
    b += T(190, yy + 8, lab, 's', 'end')
    if f > 0: b += rect(210, yy - 28, 500 * f, 56, BLUE, 4)
    if f < 1: b += rect(210 + 500 * f, yy - 28, 500 * (1 - f), 56, ORG, 4)
b += thin(210, 475, 710, 475, INK, 3) + thin(210, 465, 210, 485, INK, 3) + thin(710, 465, 710, 485, INK, 3) + T(460, 520, 'total stays the same', 't')
put(SW, 'term.9', b)

# term.10 damping
base = 290
pts = [(60 + i, base - 160 * math.exp(-i / 190) * math.cos(2 * math.pi * i / 95)) for i in range(0, 541, 4)]
b = thin(50, base, 620, base, GREY, 2) + '<polyline points="' + ' '.join(f'{60+i},{base-160*math.exp(-i/190):.0f}' for i in range(0, 541, 20)) + f'" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>'
b += '<polyline points="' + ' '.join(f'{60+i},{base+160*math.exp(-i/190):.0f}' for i in range(0, 541, 20)) + f'" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>'
b += '<polyline points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts) + f'" fill="none" stroke="{ORG}" stroke-width="6" stroke-linejoin="round"/>'
b += thin(650, 100, 750, 100, INK, 8) + thin(700, 100, 700, 400, INK, 4) + circ(700, 425, 26, ORG) + T(700, 490, 'stopped', 's') + T(300, 520, 'each swing is a little smaller', 's') + T(300, 70, 'damping', 't')
put(SW, 'term.10', b)

# term.12 short and long pendulums
b = thin(80, 70, 700, 70, INK, 8)
b += pend(200, 70, 170, 0, 26, ORG) + pend(560, 70, 380, 0, 26, BLUE) + T(130, 330, 'short', 't', 'end') + T(490, 330, 'long', 't', 'end')
for k in range(8): b += circ(60 + k * 46, 530, 12, ORG)
for k in range(5): b += circ(440 + k * 70, 530, 12, BLUE)
b += T(230, 575, 'many beats', 's') + T(580, 575, 'few beats', 's') + T(400, 490, 'in the same time', 's')
put(SW, 'term.12', b)

# term.13 pendulum clock escapement
cx, cy = 400, 390
tp = []
for i in range(16):
    a0 = i * 22.5
    tp += [pol(cx, cy, 152, a0), pol(cx, cy, 118, a0 + 22.5)]
b = thin(400, 190, 400, 560, '#8b5a2b', 9) + circ(400, 570, 30, ORG)
b += '<polygon class="o" points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in tp) + f'" fill="{STEEL}"/>' + circ(cx, cy, 116, STEEL) + circ(cx, cy, 36, '#a8afc0') + dot(cx, cy, 9)
for k in range(8): b += thin(*[round(v) for v in pol(cx, cy, 40, k * 45 + 22)], *[round(v) for v in pol(cx, cy, 112, k * 45 + 22)], INK, 4) if False else ''
an = path('M338,272 L356,226 Q400,168 444,226 L462,272', 'none', 16, '#6b5a4a') + path('M322,282 L346,262 L350,290Z', '#d9a066', 3) + path('M478,282 L454,262 L450,290Z', '#d9a066', 3) + circ(400, 200, 12, RED)
b += f'<g transform="rotate(5 400 200)">{an}</g>' + arc(cx, cy, 188, 40, 80) + T(590, 400, 'one tooth moves on', 's', 'start')
b += T(190, 190, 'anchor', 's') + arrow(230, 200, 330, 225) + T(210, 470, 'toothed wheel', 's') + T(560, 540, 'pendulum rod', 's', 'start') + arrow(555, 530, 410, 500)
put(SW, 'term.13', b)

# term.14 centre of mass
hexp = [(400 + 40 * math.cos(math.radians(k * 60 + 30)), 380 + 40 * math.sin(math.radians(k * 60 + 30))) for k in range(6)]
b = poly([(round(x), round(y)) for x, y in hexp], YEL) + circ(400, 380, 14, '#f4d9a8') + circ(400, 380, 5, INK) + rect(110, 285, 580, 40, '#f2d27a', 4)
for k in range(0, 59): b += thin(120 + k * 9.8, 285, 120 + k * 9.8, 297 if k % 5 else 305, INK, 2)
b += dot(400, 305, 13, RED) + arrow(400, 335, 400, 520) + T(470, 505, 'weight pulls down', 's', 'start') + T(400, 150, 'centre of mass', 't') + arrow(400, 170, 400, 280) + T(250, 395, 'pencil', 's', 'end') + arrow(255, 390, 350, 382)
put(SW, 'term.14', b)

# ================= CHANCE =================
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
def die(x, y, n, s=60, f='#fff', rot=0):
    b = rect(-s / 2, -s / 2, s, s, f, s * .18) + ''.join(dot(dx * s * .26, dy * s * .26, s * .07) for dx, dy in PIPS[n])
    return g(b, x, y, 1, rot)
def coinHT(x, y, r, face='H', f=YEL):
    return circ(x, y, r, f) + circ(x, y, r * .78, f).replace('class="o"', 'class="o n" style="stroke-width:2"') + T(x, y + r * .3, face, 't').replace('class="t"', f'class="t" style="font-size:{int(r*.85)}px"')
def tally(x, y, groups, extra=0, row=6, gap=86, rowgap=60, w=4):
    b = ''
    for k in range(groups + (1 if extra else 0)):
        gx, gy = x + (k % row) * gap, y + (k // row) * rowgap
        n = 5 if k < groups else extra
        for i in range(min(n, 4)): b += thin(gx + i * 12, gy, gx + i * 12, gy + 38, INK, w)
        if n == 5: b += thin(gx - 8, gy + 32, gx + 48, gy + 6, INK, w)
    return b
def paper(x, y, w, h, lines=0, f='#fffdf5'):
    b = rect(x, y, w, h, f, 4)
    for k in range(lines): b += thin(x + 14, y + 40 + k * 36, x + w - 14, y + 40 + k * 36, '#b8c7e0', 2)
    return b
def pencil(x, y, L=170, rot=0):
    b = rect(0, -9, L - 36, 18, YEL, 2) + poly([(L - 36, -9), (L, 0), (L - 36, 9)], '#f4d9a8') + poly([(L - 14, -3), (L, 0), (L - 14, 3)], INK) + rect(-14, -9, 16, 18, PINK, 3)
    return g(b, x, y, 1, rot)
def cap(x, y, s=1): return g(f'<path class="o" d="M-40,-8 L-30,22 L30,22 L40,-8Z" fill="#4aa3df"/><ellipse class="o" cx="0" cy="-8" rx="40" ry="11" fill="#2f7fb6"/>', x, y, s)
def towel(x, y, w, h): return rect(x, y, w, h, '#f4a6b8', 10) + ''.join(thin(x + 10, y + h * k / 4, x + w - 10, y + h * k / 4, '#fff6e0', 4) for k in (1, 2, 3))
def magnifier(x, y, r=70, rot=-45): return g(circ(0, 0, r, '#e8f4fb').replace('fill="#e8f4fb"', 'fill="#e8f4fb" fill-opacity=".6"') + rect(r - 4, -9, 80, 18, '#8b5a2b', 6), x, y, 1, rot)
def raindrop(x, y, s=1): return g('<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="#4aa3df"/>', x, y, s)

# term.0 chance of rain
b = rect(70, 80, 300, 210, '#d8e6f3', 12) + circ(110, 125, 25, '#ffd84a') + ''.join(el(x, y, w, h, '#7d8595') for x, y, w, h in ((220, 170, 80, 36), (170, 215, 60, 28), (290, 220, 62, 28), (250, 125, 60, 30)))
b += ''.join(thin(x, y, x - 8, y + 30, BLUE, 4) for x, y in ((200, 245), (240, 250), (280, 250)))
b += T(220, 330, 'cloudy sky over Chennai') + thin(120, 460, 680, 460, INK, 6) + T(120, 500, 'never') + T(680, 500, 'always') + raindrop(395, 420, 1.5) + T(395, 535, 'chance of rain today', 't')
put(CH, 'term.0', b)

# term.1 0..1 line
xs = {0: 100, .25: 250, .5: 400, .75: 550, 1: 700}
b = thin(100, 360, 700, 360, INK, 6)
for v, lab in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')): b += thin(xs[v], 340, xs[v], 380, INK, 5) + T(xs[v], 420, lab, 't')
b += coinHT(400, 270, 46, 'H') + arrow(400, 320, 400, 345) if False else coinHT(400, 280, 46, 'H') + sun(700, 270, 36) + T(100, 300, 'never', 't') + T(700, 480, 'always', 't') + T(400, 500, 'a coin toss: half', 's')
put(CH, 'term.1', b)

# term.2 idlis
b = el(400, 420, 330, 100, '#6fae4a') + thin(400, 330, 400, 500, '#4c8a34', 3)
for k, (ix, eaten) in enumerate(((190, 1), (330, 1), (470, 1), (610, 0))):
    b += path(f'M{ix-55},{400} Q{ix-55},{330} {ix},{330} Q{ix+55},{330} {ix+55},{400} Q{ix},{430} {ix-55},{400}Z', ORG if eaten else '#fffdf5')
b += T(330, 570, 'eaten', 's') + T(610, 570, 'left', 's') + T(400, 100, '3', 'x').replace('class="x"', 'class="t" style="font-size:90px"') + thin(350, 150, 450, 150, INK, 6) + T(400, 250, '4', 'x').replace('class="x"', 'class="t" style="font-size:90px"')
put(CH, 'term.2', b)

# term.3 grid 100
b = ''
for r in range(10):
    for c in range(10): b += rect(80 + c * 40, 90 + r * 40, 40, 40, BLUE if r < 7 else '#fffdf5', 0).replace('class="o"', 'class="o" style="stroke-width:2"')
b += T(520, 260, '70 per cent', 't', 'start') + T(520, 300, 'of the squares', 's', 'start') + T(520, 430, '30 per cent', 't', 'start') + T(520, 465, 'are white', 's', 'start')
put(CH, 'term.3', b)

# term.5 slips in bowl and die
b = path('M90,330 L430,330 Q420,480 260,490 Q100,480 90,330Z', STEEL) + el(260, 330, 170, 28, '#e6e9f0')
for k, (sx_, sy_, rr) in enumerate(((190, 335, -10), (260, 345, 8), (330, 335, 15), (210, 380, 12), (290, 395, -8), (240, 440, 4))):
    b += g(rect(-34, -22, 68, 44, '#fffdf5', 3) + T(0, 10, str(k + 1), 't'), sx_, sy_, 1, rr)
b += T(260, 540, 'six slips', 's')
for k in range(6): b += die(560 + (k % 2) * 100, 170 + (k // 2) * 100, k + 1, 76)
b += T(610, 530, 'six faces', 's')
put(CH, 'term.5', b)

# term.7 cap on towel
b = towel(70, 330, 360, 150) + cap(250, 320, 1.6) + arrow(250, 260, 250, 220) if False else towel(70, 340, 360, 150) + cap(250, 330, 1.6) + T(250, 240, 'open side up', 's') + arrow(250, 255, 250, 290)
b += paper(500, 150, 230, 340, 7) + tally(530, 190, 2, 3, 3, 60, 64, 4) + pencil(520, 530, 190, -8) + T(615, 130, 'tally sheet', 's')
put(CH, 'term.7', b)

# term.8 tally sheet
b = paper(130, 70, 540, 380, 0) + tally(170, 120, 4, 2, 3, 150, 90, 6) + thin(170, 380, 630, 380, '#b8c7e0', 2) + T(300, 425, 'total: 22', 't') + pencil(180, 525, 230, 6) + T(570, 540, 'groups of five', 's')
put(CH, 'term.8', b)

# term.10 range 24 to 38
sx = lambda v: 100 + (v - 20) * 30
b = rect(sx(24), 300, sx(38) - sx(24), 40, '#9ed3f0', 3) + thin(100, 320, 700, 320, INK, 6)
for v in range(20, 41, 2): b += thin(sx(v), 306, sx(v), 334, INK, 3) + T(sx(v), 375, str(v), 's')
b += poly([(sx(31), 285), (sx(31) - 14, 255), (sx(31) + 14, 255)], RED) + T(sx(31), 235, '31') + thin(sx(24), 180, sx(38), 180, INK, 4) + thin(sx(24), 168, sx(24), 192, INK, 4) + thin(sx(38), 168, sx(38), 192, INK, 4) + T(sx(31), 155, 'range', 't') + T(sx(31), 460, 'from 24 to 38', 's')
put(CH, 'term.10', b)

# term.11 two tosses
b = rect(40, 470, 720, 30, '#c9b17a', 4)
for x0, lab in ((60, 'first toss'), (440, 'second toss')):
    b += dashed([(x0 + 40 + k * 10, 440 - 300 * (1 - ((k - 14) / 14) ** 2)) for k in range(0, 29)], GREY, 3) + coinHT(x0 + 180, 150, 34, 'H' if x0 < 400 else 'T') + coinHT(x0 + 40, 455, 22, 'H', '#e0b020') + T(x0 + 160, 560, lab, 't')
put(CH, 'term.11', b)

# term.12 gambler
b = ''.join(coinHT(110 + k * 115, 230, 48, 'H') for k in range(5)) + circ(685, 230, 48, '#fffdf5').replace('class="o"', 'class="o" stroke-dasharray="8 6"') + T(685, 255, '?', 't').replace('class="t"', 'class="t" style="font-size:64px"')
b += arrow(685, 295, 600, 395) + T(400, 450, 'tails must come next?', 't') + thin(200, 440, 600, 440, RED, 9) + T(400, 530, 'the coin does not remember', 's')
put(CH, 'term.12', b)

# term.13 streak of sixes
import random
rr = random.Random(5)
b = ''.join(die(60 + (k * 137) % 680, 120 + (k * 59) % 200, rr.choice([1, 2, 3, 4, 5]), 56, '#f1ece0', rr.randint(-30, 30)) for k in range(12))
b += rect(80, 300, 640, 150, '#c9b17a', 8) + ''.join(die(170 + k * 150, 375, 6, 100) for k in range(4)) + T(400, 500, 'streak', 't') + T(400, 545, 'four sixes in a row', 's')
put(CH, 'term.13', b)

# term.19 half-life bars
b = ''
for x0, h, lab in ((150, 220, 'start'), (400, 110, 'one half-life'), (650, 55, 'two half-lives')):
    b += rect(x0 - 55, 450 - h, 110, h, BLUE, 4) + T(x0, 495, lab, 's')
b += thin(60, 450, 740, 450, INK, 4) + arrow(215, 300, 335, 300) + arrow(465, 300, 585, 300) + T(275, 280, 'half', 's') + T(525, 280, 'half again', 's') + T(400, 90, 'what is left', 't')
put(CH, 'term.19', b)

# term.20 energy in rolling ball and hot tea
b = rect(40, 440, 720, 30, '#c9b17a', 4) + circ(220, 395, 45, RED) + ''.join(thin(70, 365 + k * 28, 140 - k * 10, 365 + k * 28, INK, 4) for k in range(3)) + T(200, 330, 'a rolling ball', 's')
b += path('M520,320 L640,320 L625,440 Q580,455 535,440Z', '#fffdf5') + path('M640,340 Q690,345 680,385 Q672,410 632,405', 'none', 7) + rect(520, 320, 120, 14, '#8b5a2b', 6)
b += ''.join(f'<path d="M{x},300 q-14,-22 0,-44 q14,-22 0,-44" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>' for x in (550, 580, 610)) + T(580, 150, 'hot tea', 's') + T(400, 540, 'energy', 't')
b += T(220, 250, '', 's')
put(CH, 'term.20', b)

# term.21 atom cloud
b = '<defs><radialGradient id="cl"><stop offset="0" stop-color="#4aa3df" stop-opacity=".95"/><stop offset=".45" stop-color="#4aa3df" stop-opacity=".45"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient></defs>'
b += f'<circle cx="400" cy="300" r="230" fill="url(#cl)"/>' + f'<circle cx="400" cy="300" r="220" fill="none" stroke="#4aa3df" stroke-width="10" opacity=".25"/>' + dot(400, 300, 14, INK)
b += T(400, 60, 'where an electron may be', 't') + T(400, 565, 'chances only', 't') + T(470, 300, 'middle', 's', 'start') + T(600, 230, 'fainter: less likely', 's', 'start')
put(CH, 'term.21', b)

# term.22 dominoes
b = rect(40, 470, 720, 30, '#c9b17a', 4)
for k, ang in enumerate((62, 48, 34, 20, 8, 0, 0)):
    x0 = 150 + k * 90
    b += g(rect(-24, -110, 24, 110, '#fffdf5', 3) + dot(-12, -85, 4) + dot(-12, -55, 4) + dot(-12, -25, 4), x0 + 24, 470, 1, ang)
b += thin(60, 330, 140, 400, '#8b5a2b', 8) + T(80, 300, 'tap', 's') + ''.join(arrow(180 + k * 90, 330 - k * 8, 230 + k * 90, 330 - k * 8) if k < 4 else '' for k in range(5)) + T(400, 560, 'one thing leads to the next', 's')
put(CH, 'term.22', b)

# term.24 string of dice results
rr = random.Random(11)
b = ''
for r in range(2):
    for c in range(8 if r == 0 else 7):
        n = rr.randint(1, 6)
        b += rect(50 + c * 88, 120 + r * 100, 70, 70, '#fffdf5', 8) + T(85 + c * 88, 170 + r * 100, str(n), 't')
b += rect(50, 320, 70, 70, '#fffdf5', 8) + T(85, 370, '?', 't') if False else ''
b += die(120, 450, 4, 90, '#fff', -8) + T(400, 480, 'what comes next?', 't') + rect(666, 220, 70, 70, '#fffdf5', 8).replace('class="o"', 'class="o" stroke-dasharray="8 6"') + T(701, 270, '?', 't')
put(CH, 'term.24', b)

# term.25 phone die gear
def gear(x, y, r, n=10, f=STEEL):
    pts = []
    for i in range(n * 2):
        a = i * math.pi / n
        rr_ = r if i % 2 == 0 else r * .78
        pts += [(x + rr_ * math.cos(a - .12), y + rr_ * math.sin(a - .12)), (x + rr_ * math.cos(a + .12), y + rr_ * math.sin(a + .12))]
    return poly([(round(px_), round(py_)) for px_, py_ in pts], f) + circ(x, y, r * .35, CREAM)
b = gear(250, 240, 190) + rect(160, 70, 200, 400, '#2a2f45', 30) + rect(176, 110, 168, 310, '#e8f4fb', 6) + die(260, 260, 5, 110) + T(260, 370, 'roll', 's')
b += rect(510, 130, 200, 310, '#fffdf5', 8) + ''.join(T(610, 190 + k * 52, str(n), 't') for k, n in enumerate((4, 2, 6, 1, 5))) + T(610, 105, 'the numbers', 's') + T(260, 540, 'a fixed rule inside', 's') + arrow(375, 280, 495, 280)
put(CH, 'term.25', b)

# term.26 pi
b = circ(200, 200, 90, '#cfe8f7') + f'<circle cx="200" cy="200" r="90" fill="none" stroke="{RED}" stroke-width="7"/>' + thin(110, 200, 290, 200, INK, 4) + T(200, 340, 'width', 's') + thin(110, 320, 290, 320, INK, 4) + thin(110, 310, 110, 330, INK, 4) + thin(290, 310, 290, 330, INK, 4)
b += T(520, 150, 'the string round the edge', 's') + T(520, 180, 'laid out straight:', 's')
b += thin(100, 450, 665, 450, RED, 9)
for k in range(1, 4): b += thin(100 + 180 * k, 430, 100 + 180 * k, 470, INK, 3) if k < 4 else ''
b += thin(100, 430, 100, 470, INK, 3) + T(190, 510, 'width', 's') + T(370, 510, 'width', 's') + T(550, 510, 'width', 's') + T(632, 410, 'a bit more', 's') + T(400, 570, 'about 3 times', 't')
put(CH, 'term.26', b)

# term.27 62 out of 100
b = paper(100, 70, 480, 420, 0) + tally(140, 110, 12, 2, 5, 90, 70, 4) + f'<ellipse cx="340" cy="440" rx="170" ry="34" fill="none" stroke="{RED}" stroke-width="6"/>'
b += T(340, 450, '62 out of 100', 't') + cap(690, 400, 1.4) + T(690, 460, 'bottle cap', 's')
put(CH, 'term.27', b)

# term.29 evidence
b = paper(90, 100, 400, 360, 0) + tally(120, 140, 10, 2, 4, 90, 70, 4) + T(290, 440, '100 tosses: 62', 's') + magnifier(480, 300, 100, -40) + cap(620, 490, 1.2) + T(400, 560, 'evidence', 't')
put(CH, 'term.29', b)

# term.31 spoon of dal
b = path('M130,300 L670,300 L640,500 Q400,560 160,500Z', STEEL) + el(400, 300, 270, 40, '#e8b640') + rect(110, 290, 40, 18, STEEL, 6) + rect(650, 290, 40, 18, STEEL, 6)
b += f'<path class="o" d="M330,150 q70,-40 140,0 q-10,70 -70,70 q-60,0 -70,-70Z" fill="{STEEL}" transform="rotate(-15 400 170)"/>' + ''.join(el(385 + k * 18, 150 + (k % 2) * 12, 9, 6, '#e8b640', k * 20) for k in range(4))
b += path('M460,205 L560,300', 'none', 10, STEEL) if False else thin(500, 150, 640, 40, INK, 10)
b += ''.join(f'<path d="M{x},230 q-14,-20 0,-40 q14,-20 0,-40" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round" transform="translate(0 40)"/>' for x in (300, 400, 500)) if False else ''
b += ''.join(f'<path d="M{x},255 q-14,-20 0,-40" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>' for x in (230, 570)) + T(400, 580, 'one spoon from the whole pot', 's') + T(120, 220, 'steam', 's')
put(CH, 'term.31', b)

# term.34 beans
rr = random.Random(3)
b = path('M470,140 L760,140 L730,330 Q615,360 500,330Z', '#e8d6b4') + ''.join(el(500 + (k * 53) % 240, 170 + (k * 37) % 140, 16, 10, '#a0522d', (k * 40) % 180) for k in range(30)) + T(615, 110, 'big bowl', 's')
b += el(180, 470, 140, 50, '#fffdf5') + ''.join(el(100 + (k % 6) * 30, 445 + (k // 6) * 28, 13, 9, '#a0522d', (k * 50) % 180) for k in range(12)) + T(180, 560, '12 beans on the plate', 's')
b += path('M60,200 Q120,260 180,200 L170,260 Q120,300 70,260Z', STEEL) + thin(120, 120, 120, 70, INK, 1) if False else ''
b += arrow(300, 380, 460, 330) + T(380, 430, 'times 8', 't') + T(580, 450, 'about 96', 't') + T(580, 490, '12 x 8 = 96', 's')
b += el(110, 305, 75, 34, STEEL) + rect(180, 297, 130, 14, STEEL, 6) + ''.join(el(70 + (k % 6) * 15, 295 + (k // 6) * 17, 10, 7, '#a0522d', (k * 50) % 180) for k in range(12)) + T(120, 265, 'one spoon', 's')
put(CH, 'term.34', b)

# term.36 water molecule
b = thin(260, 300, 190, 180, INK, 5) + thin(260, 300, 330, 180, INK, 5) + circ(260, 300, 85, RED) + circ(190, 180, 48, '#fff') + circ(330, 180, 48, '#fff')
b += T(260, 315, 'O', 't') + T(190, 190, 'H', 't') + T(330, 190, 'H', 't') + T(260, 430, 'oxygen (red), hydrogen (white)', 's')
b += raindrop(610, 290, 4.5) + T(610, 490, 'one drop holds', 's') + T(610, 520, 'a huge number of them', 's') + dashed([(430, 300), (530, 330)], GREY, 3)
put(CH, 'term.36', b)

# term.37 rice grains and circle
rr = random.Random(7)
cxr, cyr, rrr = 260, 300, 150
b = rect(60, 100, 400, 400, '#fffdf5', 6) + f'<circle cx="{cxr}" cy="{cyr}" r="{rrr}" fill="none" stroke="{INK}" stroke-width="5"/>'
ins = tot = 0
for k in range(70):
    x, y = rr.uniform(80, 440), rr.uniform(120, 480)
    inside = (x - cxr) ** 2 + (y - cyr) ** 2 < (rrr - 8) ** 2; outside = (x - cxr) ** 2 + (y - cyr) ** 2 > (rrr + 8) ** 2
    if not (inside or outside): continue
    tot += 1; ins += inside
    b += el(round(x), round(y), 9, 4, '#e8a63a' if inside else '#f4ead0', rr.randint(0, 180))
b += T(630, 270, f'inside the circle: {ins}', 's') + T(630, 310, f'all grains: {tot}', 's') + T(630, 360, 'the share inside', 's') + T(630, 390, 'is about the share of', 's') + T(630, 420, 'paper the circle covers', 's')
put(CH, 'term.37', b)

# expl.4 notebook
b = paper(120, 40, 560, 520, 12, '#fffdf5') + ''.join(circ(120, 80 + k * 70, 9, '#6b4a3a') for k in range(7)) + T(160, 110, 'I predict 24 to 38', 't', 'start') + tally(170, 160, 10, 0, 5, 100, 70, 4) + T(160, 420, '50 tosses', 's', 'start') + T(160, 480, 'I got 33', 't', 'start') + f'<polyline points="400,470 420,495 460,445" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
put(CH, 'expl.4', b)

# term.15 bacterium in curd
b = path('M70,330 L330,330 Q320,470 200,480 Q80,470 70,330Z', '#fffdf5') + el(200, 330, 130, 24, '#fffdf5') + thin(130, 322, 150, 322, INK, 1) + circ(250, 335, 8, 'none').replace('class="o"', 'class="o n" style="stroke-width:4;stroke:#e8593b"')
b += T(200, 535, 'a bowl of curd', 's') + dashed([(258, 330), (360, 250)], GREY, 3) + dashed([(258, 340), (360, 380)], GREY, 3)
bx, by = 580, 300
b += circ(bx, by, 215, '#f6f0e0') if False else f'<circle cx="{bx}" cy="{by}" r="205" fill="#f6f0e0" stroke="{INK}" stroke-width="5"/>'
for k in range(5): b += wl([(bx - 70 + k * 35, by - 52), (bx - 78 + k * 35 + 6, by - 82), (bx - 70 + k * 35, by - 108)], '#3b7a2c') if False else ''
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
for k in range(6):
    xx = bx - 100 + k * 40
    b += wl([(xx, by - 46), (xx - 8, by - 68), (xx + 4, by - 86)], '#3b7a2c', 4) + wl([(xx, by + 46), (xx + 8, by + 68), (xx - 4, by + 86)], '#3b7a2c', 4)
b += el(bx, by, 130, 52, '#9bd36b') + dot(bx - 40, by - 8, 6, '#3b7a2c') + dot(bx + 40, by + 10, 6, '#3b7a2c') + T(bx, by + 140, 'bacterium', 't') + T(bx, 75, 'zoomed in a lot', 's')
put(CH, 'term.15', b)

# term.16 beads from two parents / term.17 / term.18 (chance)
def strand(x, y, cols, n=8, gap=62, r=22):
    return thin(x - 20, y, x + gap * (n - 1) + 20, y, INK, 3) + ''.join(circ(x + k * gap, y, r, cols[k % len(cols)] if not isinstance(cols[0], list) else cols[k]) for k in range(n))
mom, dad = ['#e86fa0', '#f4a6b8', '#c0408a', '#f08ab0'], ['#4aa3df', '#2f7fb6', '#7cc4ee', '#1f5f9a']
b = strand(60, 120, [mom[k % 4] for k in range(8)]) if False else ''
b = thin(70, 120, 560, 120, INK, 3) + ''.join(circ(80 + k * 62, 120, 22, mom[k % 4]) for k in range(8)) + T(310, 70, 'from the mother', 's')
b += thin(70, 250, 560, 250, INK, 3) + ''.join(circ(80 + k * 62, 250, 22, dad[k % 4]) for k in range(8)) + T(310, 205, 'from the father', 's')
b += arrow(310, 290, 310, 345) + thin(70, 440, 560, 440, INK, 3) + ''.join(circ(80 + k * 62, 440, 22, (mom if k % 2 == 0 else dad)[(k // 2) % 4]) for k in range(8)) + T(310, 500, 'half from each parent', 't')
put(CH, 'term.16', b)

# term.17 zoom
b = ''.join(circ(150 + k * 250, 290, 105, '#fffdf5') for k in range(3)) + arrow(262, 290, 288, 290) + arrow(512, 290, 538, 290)
b += el(150, 340, 80, 22, STEEL) + el(150, 308, 40, 15, '#fffdf5', -15) + T(150, 140, 'a grain of rice', 's')
b += ''.join(el(400 + (k % 4) * 34 - 50, 250 + (k // 4) * 34, 14, 9, '#f2e6c4', (k * 31) % 90) for k in range(16)) + T(400, 140, 'zoomed in', 's')
rr = random.Random(2)
b += ''.join(circ(round(650 + rr.uniform(-80, 80) * (1 if True else 1)), round(290 + rr.uniform(-80, 80)), 6, '#4aa3df') for k in range(70)) + T(650, 140, 'atoms', 't')
b += T(150, 450, 'grain on a steel plate', 's') + T(650, 450, 'far more than we can count', 's') + T(400, 540, 'zoom in again and again', 's')
put(CH, 'term.17', b)

# term.18 banana
banana = path('M-120,-20 Q-40,70 100,-10 Q112,-18 118,-6 Q40,110 -110,12 Q-130,-4 -120,-20Z', YEL) + dot(112, -10, 5, '#6b4a3a')
b = el(250, 400, 200, 40, '#fffdf5') + g(banana, 250, 340, 1.2) + ''.join(poly([(x, y - 11), (x + 4, y - 3), (x + 13, y), (x + 4, y + 3), (x, y + 11), (x - 4, y + 3), (x - 13, y), (x - 4, y - 3)], '#ffd84a') for x, y in ((150, 250), (270, 235), (380, 270)))
b += T(250, 470, 'a banana: a few tiny sparks', 's') + dcirc(250, 340, 5, INK, 1)
b += f'<circle cx="610" cy="300" r="150" fill="#f6f0e0" stroke="{INK}" stroke-width="5"/>' + circ(560, 300, 52, '#9aa0ad') + ''.join(poly([(x + dx, y + dy) for dx, dy in ((0, -9), (3, -3), (9, 0), (3, 3), (0, 9), (-3, 3), (-9, 0), (-3, -3))], '#ffd84a') for x, y in ((640, 250), (665, 310), (630, 355)))
b += arrow(600, 280, 640, 255) + T(610, 480, 'one radioactive atom', 't').replace('y="480"', 'y="500"') + T(610, 125, 'zoomed in', 's') + T(560, 308, 'atom', 's')
put(CH, 'term.18', b)

# ================= ENTROPY =================
def egg(x, y, s=1, cracked=False):
    b = el(0, 0, 40, 52, '#fffdf5')
    if cracked: b += f'<polyline points="-36,-8 -18,6 -4,-14 12,8 26,-10 38,2" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return g(b, x, y, s)
def broken_egg(x, y, s=1):
    return g(path('M-60,6 Q-70,-40 -10,-44 Q50,-60 66,-12 Q82,34 20,40 Q-40,52 -60,6Z', '#fffdf5') + circ(2, -2, 22, '#f2a516'), x, y, s)
def plate(x, y, rx=140, ry=40): return el(x, y, rx, ry, '#e9eef5') + el(x, y, rx * .7, ry * .65, '#fff').replace('class="o"', 'class="o n" style="stroke-width:2"')
def sarr(x1, y1, x2, y2, col=INK, w=4, hs=12):
    a = math.atan2(y2 - y1, x2 - x1); ca, sa = math.cos(a), math.sin(a)
    ex, ey = x2 - ca * hs * .7, y2 - sa * hs * .7
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2:.0f},{y2:.0f} {x2-ca*hs-sa*hs*.55:.0f},{y2-sa*hs+ca*hs*.55:.0f} {x2-ca*hs+sa*hs*.55:.0f},{y2-sa*hs-ca*hs*.55:.0f}" fill="{col}"/>'
def wave_arrow(x1, y1, x2, y2, col=ORG, amp=7, wl_=36, w=5):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    pts = [(x1 + ux * t - uy * amp * math.sin(2 * math.pi * t / wl_), y1 + uy * t + ux * amp * math.sin(2 * math.pi * t / wl_)) for t in range(0, int(L - 8), 4)]
    return wl(pts, col, w) + sarr(x1 + ux * (L - 8), y1 + uy * (L - 8), x2, y2, col, w, 14)
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cup(x, y, s=1, f='#fffdf5', tea='#b8743a'):
    return g(path('M-50,-60 L50,-60 L40,50 Q0,66 -40,50Z', f) + path('M-47,-40 L47,-40 L41,48 Q0,62 -41,48Z', tea, 0, None) .replace('class="o"', '') + path('M50,-40 Q92,-36 82,6 Q76,32 44,28', 'none', 7), x, y, s)
def steam(x, y, n=3, col=GREY): return ''.join(f'<path d="M{x+k*26},{y} q-12,-18 0,-36 q12,-18 0,-36" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>' for k in range(n))
def cross(x, y, r=26): return thin(x - r, y - r, x + r, y + r, RED, 9) + thin(x - r, y + r, x + r, y - r, RED, 9)

# term.0
b = plate(580, 400) + broken_egg(580, 390, 1.1) + egg(170, 380, 1.5) + sarr(270, 300, 450, 300, INK, 16, 40) + sarr(450, 450, 270, 450, GREY, 8, 24) + cross(360, 450, 24) + T(400, 80, 'one way only', 't')
put(EN, 'term.0', b)

# term.1 carrom
b = rect(110, 70, 580, 380, '#d9a066', 10) + rect(135, 95, 530, 330, '#f0cf93', 4) + ''.join(circ(x, y, 22, '#2a2f45') for x, y in ((135, 95), (665, 95), (135, 425), (665, 425)))
b += circ(385, 260, 32, '#fff') + circ(425, 260, 32, '#2a2f45').replace('fill="#2a2f45"', 'fill="#2a2f45"') + path('M370,215 Q300,160 230,170', 'none', 5, INK, 'marker-end="url(#a)"') + path('M440,305 Q510,360 580,350', 'none', 5, INK, 'marker-end="url(#a)"')
b += sarr(330, 510, 190, 510, INK, 6, 22) + sarr(470, 510, 610, 510, INK, 6, 22) + T(400, 520, 'both ways', 't') if False else ''
b += sarr(380, 510, 230, 510, INK, 6, 22) + sarr(420, 510, 570, 510, INK, 6, 22) + T(400, 565, 'both ways', 't')
put(EN, 'term.1', b)

# term.2 molecule and dust speck
def water(x, y, s=1): return g(thin(0, 0, -70, -60, INK, 5) + thin(0, 0, 70, -60, INK, 5) + circ(0, 0, 55, RED) + circ(-70, -60, 30, '#fff') + circ(70, -60, 30, '#fff'), x, y, s)
b = water(190, 330, 1.6) + T(190, 530, 'a water molecule', 's') + circ(640, 220, 22, '#a0826a') + dot(640, 220, 2.5, INK) + T(640, 290, 'dust speck', 's') + dashed([(650, 222), (340, 280)], GREY, 2) + dashed([(642, 224), (340, 420)], GREY, 2)
b += T(640, 360, 'the molecule is far', 's') + T(640, 390, 'smaller than the speck', 's')
put(EN, 'term.2', b)

# term.3 collision
b = rect(110, 70, 580, 380, '#d9a066', 10) + rect(135, 95, 530, 330, '#f0cf93', 4)
b += dashed([(150, 330), (372, 268)], GREY, 3) + dashed([(660, 190), (428, 250)], GREY, 3) + circ(385, 260, 30, '#fff') + circ(430, 252, 30, '#2a2f45') + sarr(365, 245, 270, 150, INK, 6, 20) + sarr(448, 270, 560, 360, INK, 6, 20)
b += T(400, 520, 'collision', 't') + T(180, 355, 'came from', 's') + T(640, 170, 'came from', 's')
put(EN, 'term.3', b)

# term.4 arrangements
b = ''
for r, row in enumerate(('HHT', 'HTH', 'THH')):
    for c, ch in enumerate(row):
        b += coinHT(260 + c * 140, 150 + r * 140, 50, ch, YEL if ch == 'H' else '#c9ced8')
b += T(400, 570, 'arrangements', 't') + T(110, 160, 'row 1', 's') + T(110, 300, 'row 2', 's') + T(110, 440, 'row 3', 's')
put(EN, 'term.4', b)

# term.5 coin toss, two equal outcomes
palm = rect(-70, -14, 140, 28, '#e9b48a', 12) + ''.join(rect(-62 + k * 34, -44, 28, 36, '#e9b48a', 12) for k in range(4))
b = g(palm, 400, 330, 1.2) + coinHT(400, 130, 56, 'H') + dashed([(250, 330 - 4 * (k - 6) ** 2 * 0 - 0) for k in range(0)] or [(300 + k * 5, 320 - 190 * (1 - ((k - 10) / 10) ** 2)) for k in range(0, 21)], GREY, 3)
b += rect(180, 430, 200, 90, '#cfe8f7', 6) + rect(420, 430, 200, 90, '#cfe8f7', 6) + T(280, 485, 'heads', 't') + T(520, 485, 'tails', 't') + T(400, 570, 'one in two', 't')
put(EN, 'term.5', b)

# term.6 balance
b = thin(400, 190, 400, 470, INK, 8) + rect(320, 470, 160, 24, '#8b5a2b', 6) + path('M170,260 L630,160', 'none', 10, '#8b5a2b') + circ(400, 210, 14, STEEL)
for px, py, kind in ((170, 260, 'l'), (630, 160, 'r')):
    b += thin(px, py, px - 80, py + 130, INK, 3) + thin(px, py, px + 80, py + 130, INK, 3) + path(f'M{px-95},{py+130} L{px+95},{py+130} Q{px+80},{py+180} {px},{py+185} Q{px-80},{py+180} {px-95},{py+130}Z', STEEL)
b += ''.join(el(x, y, 36, 20, '#7d8595') for x, y in ((120, 340), (170, 330), (220, 345))) + ''.join(thin(x, 360, x - 6, 385, BLUE, 4) for x in (130, 170, 210))
b += ''.join(thin(630 + math.cos(k * math.pi / 3) * 28, 258 + math.sin(k * math.pi / 3) * 28, 630 - math.cos(k * math.pi / 3) * 28, 258 - math.sin(k * math.pi / 3) * 28, '#7cc4ee', 5) for k in range(3))
b += T(170, 480, 'likely', 't') + T(630, 380, 'unlikely', 't') + T(170, 520, 'rain clouds', 's') + T(630, 420, 'one snowflake', 's')
b += thin(755, 380, 755, 570, '#8b5a2b', 9) + ''.join(path(f'M755,380 Q{755+d*22},{352+abs(d)*8} {755+d*38},{395+abs(d)*14}', 'none', 6, '#3b8a3a') for d in (-1, -.5, .5, 1))
put(EN, 'term.6', b)

# term.7 tea in tumbler, many arrangements
b = path('M250,110 L470,110 L440,420 Q360,440 280,420Z', '#fffdf5') + path('M262,160 L458,160 L436,415 Q360,432 284,415Z', '#b8743a') + f'<path d="M280,230 Q330,190 380,240 T450,230" fill="none" stroke="#f2dcb8" stroke-width="12" stroke-linecap="round"/><path d="M290,320 Q340,280 400,330 T440,320" fill="none" stroke="#f2dcb8" stroke-width="10" stroke-linecap="round"/>'
rr = random.Random(4)
for k, cx_ in enumerate((560, 560, 560)):
    cy_ = 150 + k * 140
    b += circ(cx_ + 100 * (k % 2) - 50, cy_, 56, '#e6c08a')
    for j in range(14): b += dot(round(cx_ + 100 * (k % 2) - 50 + rr.uniform(-38, 38) * .9), round(cy_ + rr.uniform(-38, 38) * .9), 5, '#fffdf5' if j % 2 else '#7a4a24')
b += T(360, 500, 'many hidden arrangements,', 's') + T(360, 530, 'one look', 's')
put(EN, 'term.7', b)

# term.8 mixing
rr = random.Random(9)
b = ''
for x0 in (50, 450):
    b += rect(x0, 130, 300, 300, '#d8ecf8', 8)
for k in range(28): b += dot(round(60 + rr.uniform(0, 100)), round(145 + rr.uniform(0, 100)), 7, RED) + dot(round(240 + rr.uniform(0, 100)) - 0 if False else round(190 + rr.uniform(0, 100)), round(320 + rr.uniform(0, 100)), 7, BLUE)
for k in range(28): b += dot(round(465 + rr.uniform(0, 270)), round(145 + rr.uniform(0, 270)), 7, RED) + dot(round(465 + rr.uniform(0, 270)), round(145 + rr.uniform(0, 270)), 7, BLUE)
b += sarr(335, 280, 440, 280, INK, 10, 28) + T(200, 470, 'apart', 't') + T(600, 470, 'spread out', 't') + T(400, 560, 'mixing', 't')
put(EN, 'term.8', b)

# term.9 dosa heat to air
b = rect(430, 0, 370, 600, '#d8ecf8', 0).replace('class="o"', '') + el(170, 410, 150, 38, '#3a3a45') + el(170, 380, 130, 30, '#e87a3b') + el(170, 372, 105, 22, '#f2c26b') + thin(310, 400, 410, 460, '#3a3a45', 14)
b += ''.join(wave_arrow(110 + k * 60, 330, 190 + k * 110 - 0 if False else 330 + k * 60, 190 - k * 20) for k in range(3)) + T(170, 520, 'hot tawa', 's') + T(600, 520, 'cooler air', 's') + T(400, 70, 'heat', 't')
put(EN, 'term.9', b)

# term.10 hot cup, cool cup with particle arrows
b = cup(210, 330, 1.7, '#e6e9f0', '#e8793b').replace('<g', '<g') + cup(590, 330, 1.7, '#e6e9f0', '#7cc4ee')
rr = random.Random(5)
for k in range(6):
    x, y = 150 + (k % 3) * 60, 330 + (k // 3) * 50 + 20
    b += dot(x, y, 5, RED) + sarr(x, y, x + 46, y - 30 + (k % 2) * 40, INK, 3, 11)
for k in range(6):
    x, y = 530 + (k % 3) * 60, 330 + (k // 3) * 50 + 20
    b += dot(x, y, 5, BLUE) + sarr(x, y, x + 16, y - 8 + (k % 2) * 14, INK, 3, 8)
b += steam(180, 190, 3, '#b8b8c0') + T(210, 520, 'hot', 't') + T(590, 520, 'cool', 't') + T(400, 580, 'in hot tea the tiny pieces move faster', 's')
put(EN, 'term.10', b)

# term.11 energy forms
b = cup(150, 290, 1.1, '#fffdf5', '#b8743a') + steam(120, 190, 3) + circ(430, 330, 50, RED) + ''.join(thin(250 + k * 0, 300 + k * 24, 330, 300 + k * 24, INK, 4) for k in range(3)) if False else ''
b = cup(140, 300, 1.1, '#fffdf5', '#b8743a') + steam(100, 190, 3) + sarr(215, 330, 250, 330, ORG, 8, 18)
b += ''.join(thin(260, 295 + k * 28, 320, 295 + k * 28, INK, 4) for k in range(3)) + circ(400, 322, 48, RED) + sarr(470, 322, 520, 322, ORG, 8, 18)
b += thin(560, 300, 560, 380, INK, 7) + thin(700, 300, 700, 380, INK, 7) + path('M560,340 Q630,300 700,340 Q630,380 560,340Z', PINK, 5) if False else ''
b += thin(590, 310, 590, 390, INK, 8) + thin(730, 310, 730, 390, INK, 8) + wl([(590, 350), (630, 330), (660, 370), (690, 330), (730, 350)], '#e8593b', 6) + sarr(540, 350, 585, 350, ORG, 8, 18) if False else ''
b += thin(590, 310, 590, 390, INK, 8) + thin(740, 310, 740, 390, INK, 8) + thin(590, 350, 740, 350, '#e8593b', 7) + sarr(540, 350, 580, 350, ORG, 8, 18)
b += path('M110,480 Q110,505 140,505 L690,505 Q710,505 710,480', 'none', 5) + thin(410, 505, 410, 525, INK, 5) + T(410, 570, 'energy', 't') + T(140, 440, 'hot tea', 's') + T(400, 440, 'rolling ball', 's') + T(665, 440, 'stretched band', 's')
put(EN, 'term.11', b)

# term.12 heat leaving the cup
b = cup(330, 330, 1.9, '#fffdf5', '#b8743a') + steam(300, 200, 3) + wave_arrow(450, 300, 640, 260) + wave_arrow(440, 360, 650, 360) + wave_arrow(440, 430, 640, 480) + wave_arrow(250, 220, 130, 150) + wave_arrow(220, 330, 90, 330) + wave_arrow(240, 440, 110, 500)
b += rect(690, 120, 22, 220, '#fff', 11) + circ(701, 345, 26, RED) + rect(696, 200, 10, 140, RED, 0).replace('class="o"', '') + T(701, 400, '', 's') + T(701, 95, 'thermometer', 's') + T(400, 570, 'heat leaving', 't')
put(EN, 'term.12', b)

# term.13 tea cools, room warms
b = rect(40, 90, 330, 400, '#fbe4cc', 12) + cup(205, 330, 1.5, '#fffdf5', '#e8793b') + steam(175, 200, 3) + T(205, 530, 'hot tea', 's')
b += rect(430, 90, 330, 400, '#fff0dc', 12) + cup(595, 330, 1.5, '#fffdf5', '#c9d8e4') + ''.join(wave_arrow(595 + (x * 0), 330, 595 + x, 330 + y, ORG, 6, 30, 4) for x, y in ((140, -170), (160, -50), (160, 80), (130, 170), (-140, -170), (-160, -50), (-160, 80), (-130, 170)) ) + T(595, 530, 'cool tea, warmer room', 's')
b += sarr(375, 290, 425, 290, INK, 8, 20)
put(EN, 'term.13', b)

# term.14 mess vs crystal
b = ''
rr = random.Random(8)
for k in range(7): b += g(rect(-45, -30, 90, 60, '#fffdf5', 3) + thin(-35, -12, 35, -12, '#b8c7e0', 2) + thin(-35, 4, 20, 4, '#b8c7e0', 2), 190 + rr.randint(-50, 60), 380 + rr.randint(-50, 20), 1, rr.randint(-50, 50))
b += g(rect(-9, -60, 18, 120, '#4aa3df', 4), 150, 410, 1, 70) + g(rect(-9, -60, 18, 120, '#e8593b', 4), 260, 440, 1, -30) + g(path('M-40,-30 L40,-30 L32,30 L-32,30Z', '#fffdf5') , 235, 330, 1, 100) + ''.join(thin(250 + k * 6, 345 + k * 10, 270 + k * 8, 358 + k * 12, '#b8743a', 3) for k in range(0))
cube = poly([(560, 330), (640, 290), (720, 330), (640, 370)], '#fff') + poly([(560, 330), (640, 370), (640, 470), (560, 430)], '#dde6f2') + poly([(640, 370), (720, 330), (720, 430), (640, 470)], '#c3d3e8')
b += cube + T(400, 400, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(130, 520, 'a messy pile', 's') + T(640, 520, 'a salt crystal', 's') + T(400, 90, 'disorder?', 't')
put(EN, 'term.14', b)

# term.16 salt crystal and lattice
b = rect(0, 0, 800, 600, '#1f2440', 0).replace('class="o"', '')
cube = poly([(120, 280), (220, 230), (330, 280), (220, 330)], '#fff') + poly([(120, 280), (220, 330), (220, 450), (120, 400)], '#d0dcec') + poly([(220, 330), (330, 280), (330, 400), (220, 450)], '#a9bcd6')
lat = f'<circle cx="560" cy="300" r="200" fill="#2a2f45" stroke="#fff6e0" stroke-width="5"/>' + ''.join(circ(470 + c * 60, 210 + r * 60, 22, '#fffdf5' if (r + c) % 2 else '#7fd1a6') for r in range(4) for c in range(4))
b += cube + dashed([(330, 300), (400, 270)], '#fff6e0', 3) + dashed([(330, 390), (400, 400)], '#fff6e0', 3) + lat
b += T(225, 520, 'salt crystal', 't').replace('class="t"', 'class="t" style="font-size:26px"') + T(560, 545, 'tiny balls in neat rows', 's') + T(560, 60, 'zoomed in', 's')
b = b.replace('class="t"', 'class="t"')
put(EN, 'term.16', b)

# term.17 fridge
b = rect(250, 80, 200, 440, '#e6e9f0', 12) + rect(250, 80, 200, 150, '#e6e9f0', 12) + thin(250, 230, 450, 230, INK, 4) + rect(270, 110, 22, 80, STEEL, 6) + rect(270, 260, 22, 80, STEEL, 6) + rect(300, 100, 60, 60, '#bfe3f5', 6) + T(330, 210, 'cold', 's')
b += ''.join(wave_arrow(450, 140 + k * 100, 650, 100 + k * 100, ORG, 6, 30, 4) for k in range(4)) + ''.join(wave_arrow(250, 150 + k * 140, 110, 120 + k * 140, ORG, 6, 30, 4) for k in range(3))
b += T(350, 570, 'fridge', 't') + T(690, 300, 'surroundings', 's') + T(110, 570, 'warmer kitchen air', 's') if False else T(350, 570, 'fridge', 't') + T(640, 560, 'surroundings: the kitchen air', 's')
put(EN, 'term.17', b)

# term.18 photon
env = lambda x: math.exp(-((x - 400) / 110) ** 2)
b = sun(110, 300, 55) + earth(690, 300, 50) + thin(180, 300, 640, 300, GREY, 2) + wl([(x, 300 - 55 * env(x) * math.sin((x - 400) / 9)) for x in range(220, 600, 3)], '#f2a516', 6) + circ(480, 300, 16, '#fff3a0') + sarr(520, 395, 620, 395, INK, 5, 16) + T(400, 460, 'a photon of light', 't') + T(110, 400, 'Sun', 's') + T(690, 400, 'Earth', 's')
put(EN, 'term.18', b)

# term.19 Earth radiates infrared
rr = random.Random(6)
b = rect(0, 0, 800, 600, '#1f2440', 0).replace('class="o"', '') + ''.join(dot(rr.randint(380, 790), rr.randint(10, 590), 2.5, '#fff6e0') for k in range(30)) + earth(200, 300, 130)
b += ''.join(wave_arrow(330 + k * 0, 220 + k * 40, 620, 200 + k * 50, '#ff8a6b', 7, 36, 5) for k in range(4)) + T(500, 150, 'infrared: heat we cannot see', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
b += el(700, 480, 40, 22, '#fff') + circ(700, 480, 12, '#4a6fa5') + dot(700, 480, 5, INK) + thin(654, 520, 746, 440, RED, 7) + T(700, 550, 'invisible to the eye', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(EN, 'term.19', b)

# term.20 two boxes with door and a small imagined creature
b = rect(80, 150, 290, 330, '#f6dcd6', 8) + rect(430, 150, 290, 330, '#d6e8f5', 8) + rect(370, 150, 60, 330, '#8b8f9a', 0) + rect(370, 300, 60, 90, '#fff6e0', 0).replace('class="o"', '')
rr = random.Random(12)
for k in range(10):
    x, y = rr.randint(105, 345), rr.randint(180, 450); b += dot(x, y, 8, RED) + sarr(x, y, x + rr.choice([-1, 1]) * 40, y + rr.randint(-30, 30), RED, 3, 9)
for k in range(10):
    x, y = rr.randint(455, 695), rr.randint(180, 450); b += dot(x, y, 8, BLUE) + sarr(x, y, x + rr.choice([-1, 1]) * 12, y + rr.randint(-8, 8), BLUE, 3, 6)
b += circ(400, 345, 26, '#c8a8e0') + dot(392, 338, 4) + dot(408, 338, 4) + path('M390,355 Q400,362 410,355', 'none', 3) + T(225, 125, 'fast red dots', 's') + T(575, 125, 'slow blue dots', 's') + T(400, 540, 'a tiny imagined creature at the door', 's')
put(EN, 'term.20', b)

# term.22 arrow of time
b = sarr(70, 330, 730, 330, INK, 12, 34) + egg(150, 240, 1.2) + egg(400, 240, 1.2, True) + plate(650, 250, 110, 32) + broken_egg(650, 240, .75)
b += T(140, 420, 'past', 't') + T(660, 420, 'future', 't') + T(400, 480, 'time goes this way', 's') + T(400, 110, 'the egg breaks one way only', 's')
put(EN, 'term.22', b)

# term.23 footprint
b = rect(0, 380, 800, 220, '#e6c88e', 0).replace('class="o"', '') + f'<path d="M0,400 Q200,350 400,400 T800,390 L800,300 L0,300Z" fill="#bfe3f5" stroke="{INK}" stroke-width="4"/><path d="M0,380 Q200,345 400,385 T800,372" fill="none" stroke="#fff" stroke-width="9" opacity=".8"/>'
foot = path('M0,-70 Q40,-70 42,-20 Q46,40 22,70 Q0,80 -22,70 Q-44,30 -40,-20 Q-38,-70 0,-70Z', '#c9a46a') + ''.join(circ(x, y, 9, '#c9a46a') for x, y in ((-34, -88), (-14, -96), (8, -94), (26, -84), (40, -66)))
b += g(foot, 250, 480, 1.1) + g(foot.replace('#c9a46a', 'none').replace('class="o"', 'class="o" stroke-dasharray="8 7" style="stroke-width:3"'), 560, 480, 1.1) + T(250, 585, 'the footprint', 's') + T(560, 585, 'the foot that made it', 's') + T(400, 70, 'record', 't')
put(EN, 'term.23', b)

# term.24 very small bright dot at the start of a long line
rr = random.Random(21)
b = rect(0, 0, 800, 600, '#1f2440', 0).replace('class="o"', '') + ''.join(dot(rr.randint(10, 790), rr.randint(10, 590), 2, '#fff6e0') for k in range(40))
b += thin(100, 300, 720, 300, '#fff6e0', 4) + sarr(560, 300, 740, 300, '#fff6e0', 4, 20) + glow(100, 300, 40, '#ffd84a') + dot(100, 300, 9, '#fff3a0') + T(100, 380, 'the start', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(560, 350, 'time goes on', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
b += T(210, 230, 'very small, very hot', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(EN, 'term.24', b)

# term.25 mango falls
tree = thin(150, 560, 150, 280, '#6b4a3a', 24) + ''.join(el(150 + dx, 230 + dy, 70, 50, '#4c9a3c') for dx, dy in ((0, 0), (-60, 40), (60, 40), (0, -40))) + ''.join(el(150 + dx, 270 + dy, 14, 18, '#f2a516') for dx, dy in ((-60, 20), (20, 60), (70, 10)))
b = rect(0, 540, 800, 60, '#b98a4e', 0) + tree + g(el(0, 0, 38, 50, '#f2a516', 15) + path('M2,-48 q20,-22 36,-10 q-12,22 -36,10z', GREEN, 3), 480, 190, 1) + sarr(480, 255, 480, 520, INK, 10, 34) + T(580, 400, 'gravity', 't') + T(150, 600, '', 's') + T(400, 70, 'a ripe mango falls', 's')
put(EN, 'term.25', b)

# term.26 black hole
rr = random.Random(17)
b = rect(0, 0, 800, 600, '#14172e', 0).replace('class="o"', '') + ''.join(dot(rr.randint(10, 790), rr.randint(10, 590), 2.2, '#fff6e0') for k in range(30))
b += ''.join(f'<path d="M{x-12},{y+8} Q{x},{y-14} {x+12},{y+8}" fill="none" stroke="#fff6e0" stroke-width="3" transform="rotate({a} 400 300)"/>' for x, y, a in ((400, 80, 0), (400, 80, 40), (400, 80, 110), (400, 80, 200), (400, 80, 250)))
b += '<ellipse cx="400" cy="300" rx="215" ry="205" fill="none" stroke="#ffb347" stroke-width="30" opacity=".35"/><ellipse cx="400" cy="300" rx="190" ry="180" fill="none" stroke="#ffd84a" stroke-width="14"/><ellipse cx="400" cy="300" rx="175" ry="168" fill="none" stroke="#fff" stroke-width="5"/>' + '<circle cx="400" cy="300" r="150" fill="#000"/>'
b += T(400, 560, 'black hole', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#14172e"')
put(EN, 'term.26', b)

# term.27 steam engine
b = rect(60, 380, 130, 120, '#6b4a3a', 6) + path('M90,380 Q125,300 160,380Z', '#ff8a3b') + rect(220, 250, 280, 130, '#8f8f98', 40) + rect(430, 160, 40, 100, '#6b6f7a', 4) + ''.join(el(450 + k * 18, 120 - k * 30, 24 + k * 6, 14, '#d4d6dd') for k in range(2)) + circ(640, 320, 90, STEEL) + ''.join(thin(640, 320, *[round(v) for v in pol(640, 320, 90, k * 60)], INK, 5) for k in range(6)) + circ(640, 320, 14, '#6b6f7a') + thin(500, 320, 560, 320, INK, 10)
b += sarr(130, 340, 215, 340, RED, 22, 40) + sarr(500, 380, 560, 420, INK, 8, 24) + sarr(700, 230, 760, 180, '#c9ced8', 16, 32) + T(130, 540, 'heat in', 's') + T(700, 480, 'turns the wheel', 's') + T(680, 140, 'waste heat out', 's') + T(130, 225, 'fire', 's')
put(EN, 'term.27', b)

# term.28 scooter exhaust
b = rect(0, 480, 800, 120, '#9aa0ad', 0).replace('class="o"', '') + circ(500, 410, 70, '#2a2f45') + circ(500, 410, 30, STEEL) + path('M330,350 Q330,260 420,260 L560,260 Q620,260 640,320 L650,400 L440,400 L440,350Z', '#4aa3df') + rect(300, 330, 140, 40, '#c9ced8', 8) + rect(420, 360, 40, 30, '#2a2f45', 4)
b += rect(195, 395, 250, 22, '#8f8f98', 10) + rect(190, 390, 18, 32, '#5a5a66', 4) + ''.join(wave_arrow(180 - k * 0, 400 + (k - 1) * 30, 60, 380 + (k - 1) * 50, ORG, 6, 30, 4) for k in range(3)) + ''.join(el(70 + k * 20, 300 - k * 30, 34 + k * 6, 24 + k * 4, '#c9ced8') for k in range(3))
b += rect(240, 450, 20, 90, '#fff', 10) + circ(250, 555, 20, RED) + T(250, 440, '', 's') + T(500, 540, 'scooter', 's') if False else ''
b += T(400, 90, 'waste heat', 't') + T(120, 470, 'hot exhaust pipe', 's', 'start')
put(EN, 'term.28', b)

# term.29 wheel that never runs forever
b = thin(300, 330, 230, 540, '#8b5a2b', 14) + thin(300, 330, 370, 540, '#8b5a2b', 14) + circ(300, 300, 130, '#e6c88e') + circ(300, 300, 95, CREAM) + ''.join(thin(300, 300, *[round(v) for v in pol(300, 300, 125, k * 45)], INK, 6) for k in range(8)) + circ(300, 300, 18, STEEL) + arc(300, 300, 160, 20, 130)
b += cross(300, 300, 110) + T(300, 120, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"')
b += path('M560,420 L640,420 L650,520 L550,520Z', '#d9534f') + rect(590, 395, 40, 26, '#d9534f', 4) + T(600, 490, 'FUEL', 's') if False else path('M560,420 L640,420 L650,520 L550,520Z', '#d9534f') + rect(590, 395, 40, 26, '#d9534f', 4) + T(600, 575, 'empty fuel can', 's') + cross(600, 470, 36)
b += T(300, 580, 'never made', 't') if False else T(300, 590, 'never made', 't')
put(EN, 'term.29', b)

# term.30 kolam at dawn and evening
def kolam(cx, cy, broken=False):
    b = rect(cx - 170, cy - 170, 340, 340, '#4a4a55', 8)
    rr_ = random.Random(3)
    for r in range(3):
        for c in range(3):
            x, y = cx - 80 + c * 80, cy - 80 + r * 80
            if broken and (r + c) % 2 == 0: continue
            b += f'<circle cx="{x}" cy="{y}" r="34" fill="none" stroke="#fffdf5" stroke-width="6"' + (' stroke-dasharray="20 22"' if broken else '') + '/>'
    for r in range(4):
        for c in range(4): b += dot(cx - 120 + c * 80 if False else cx - 120 + c * 80, cy - 120 + r * 80, 4, '#fffdf5')
    if broken:
        for k in range(14): b += dot(round(cx + rr_.uniform(-150, 150)), round(cy + rr_.uniform(-150, 150)), 2.5, '#fffdf5')
    return b
b = kolam(200, 300) + kolam(600, 300, True) + sarr(380, 300, 420, 300, INK, 8, 18) + T(200, 70, 'dawn', 't') + T(600, 70, 'evening', 't') + T(400, 560, 'the same spot, a day later', 's')
put(EN, 'term.30', b)

# term.31 bosons
b = glow(250, 280, 90) + glow(550, 280, 90) + circ(250, 280, 52, '#ffd84a') + circ(550, 280, 52, '#ffd84a') + T(400, 300, '=', 't').replace('class="t"', 'class="t" style="font-size:72px"')
b += T(400, 460, 'bosons: exactly alike', 't') + T(400, 520, 'named after Satyendra Nath Bose', 's') + T(250, 400, 'same shape', 's') + T(550, 400, 'same brightness', 's')
put(EN, 'term.31', b)

# term.32 Moon orbit
b = dcirc(400, 300, 190, GREY, 3) + earth(400, 300, 80) + moon(400 + 190 * math.cos(math.radians(-40)), 300 + 190 * math.sin(math.radians(-40)), 26) + sarr(560, 195, 600, 260, INK, 6, 18)
b += T(400, 560, 'orbit', 't') + T(400, 420, 'Earth', 's') + T(560, 150, 'Moon', 's') + T(400, 70, 'the Moon goes round the Earth', 's') + T(690, 560, 'not to scale', 's', 'end')
put(EN, 'term.32', b)

# term.33 electron cloud
b = '<defs><radialGradient id="cl"><stop offset="0" stop-color="#4a6fa5" stop-opacity=".95"/><stop offset=".5" stop-color="#4aa3df" stop-opacity=".4"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient></defs><circle cx="400" cy="300" r="240" fill="url(#cl)"/>' + dot(400, 300, 14, INK)
b += T(400, 60, 'electron cloud', 't') + T(400, 560, 'darker means the electron is more likely there', 's') + T(470, 305, 'middle', 's', 'start')
put(EN, 'term.33', b)

# term.35 tyre cut open
b = f'<circle cx="320" cy="300" r="210" fill="#2a2f45" stroke="{INK}" stroke-width="5"/><circle cx="320" cy="300" r="160" fill="#d8ecf8" stroke="{INK}" stroke-width="5"/><circle cx="320" cy="300" r="60" fill="#c9ced8" stroke="{INK}" stroke-width="5"/>'
b += ''.join(sarr(*[round(v) for v in pol(320, 300, 85, k * 40)], *[round(v) for v in pol(320, 300, 148, k * 40)], '#e8593b', 6, 16) for k in range(9))
b += rect(310, 505, 20, 50, STEEL, 3) + path('M330,540 Q400,590 470,540 L560,540', 'none', 8, INK) + rect(560, 470, 130, 24, STEEL, 6) + rect(610, 400, 30, 75, '#e8593b', 6) + rect(590, 385, 70, 18, INK, 6)
b += T(320, 60, 'air pushes out on every side', 't') + T(320, 355, 'wheel', 's') + T(625, 580, 'pump', 's')
put(EN, 'term.35', b)

# ================= ORDER AND CHAOS =================
def kadai(x, y, s=1, rot=0):  # upturned: dome seen from the side, flat rim at the bottom
    return g(path('M-150,0 Q-140,-170 0,-175 Q140,-170 150,0Z', '#7d8595') + rect(-185, -6, 370, 14, '#5d6575', 6) + path('M-150,-30 Q-140,-150 0,-155', 'none', 3, '#b4bac8'), x, y, s, rot)
def marble(x, y, r=14, f='#e8593b'): return circ(x, y, r, f) + dot(x - r * .3, y - r * .3, r * .22, '#fff')

# term.0 four panels sunrise
b = ''
for k, (sx_, lab) in enumerate(((22, 'summer'), (58, 'rains'), (118, 'autumn'), (152, 'winter'))):
    x0 = 20 + k * 195
    b += rect(x0, 110, 175, 330, '#cfe8f7', 8) + circ(x0 + sx_, 380, 24, '#ffd84a') + rect(x0, 380, 175, 60, '#5a9a4a', 8) + thin(x0 + 88, 380, x0 + 88, 330, '#6b4a3a', 8) + circ(x0 + 88, 318, 22, '#3f8a3a') + T(x0 + 88, 480, lab, 't')
b += T(400, 70, 'the Sun rises at a slightly new spot each season', 's') + T(400, 560, 'order: the same pattern every year', 's')
put(OC, 'term.0', b)

# term.1 marble on upturned kadai: chaos
b = kadai(400, 450, 1.3) + marble(400, 222, 16) + ''.join(sarr(400 + dx * 0, 240, 400 + dx, 240 + dy, '#ffd84a', 6, 18) + T(400 + dx * 1.18, 240 + dy * 1.22 + 8, '?', 't') for dx, dy in ((-130, 30), (-70, 70), (70, 70), (130, 30), (0, 80)))
b += T(400, 560, 'chaos: which way will it go?', 't')
put(OC, 'term.1', b)

# term.2 swing at rest
b = rect(150, 90, 500, 24, '#8b5a2b', 6) + thin(170, 114, 120, 520, '#8b5a2b', 14) + thin(630, 114, 680, 520, '#8b5a2b', 14) + thin(330, 114, 330, 400, INK, 4) + thin(470, 114, 470, 400, INK, 4) + rect(310, 400, 180, 22, '#d9a066', 4)
b += path('M200,330 Q400,520 600,330', 'none', 3, GREY, 'stroke-dasharray="8 7"') + path('M260,380 Q400,470 540,380', 'none', 3, GREY, 'stroke-dasharray="8 7"') + path('M330,420 Q400,445 470,420', 'none', 3, GREY, 'stroke-dasharray="8 7"')
b += sarr(400, 500, 400, 440, INK, 6, 18) + T(400, 540, 'comes to rest here', 's') + T(400, 580, 'predictable', 't') + T(690, 300, 'smaller', 's', 'end') + T(690, 325, 'and smaller', 's', 'end')
put(OC, 'term.2', b)

# term.3 system
b = path('M200,300 L600,300 Q580,480 400,500 Q220,480 200,300Z', STEEL) + el(400, 300, 200, 36, '#e6e9f0') + marble(400, 440, 28) + f'<ellipse cx="400" cy="395" rx="260" ry="190" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="12 9"/>'
b += T(400, 130, 'system', 't') + T(400, 175, 'everything inside the dotted line', 's') + T(400, 95, 'a bowl and a marble', 's')
put(OC, 'term.3', b)

# term.4 slope and gravity
b = poly([(100, 500), (700, 500), (700, 250)], '#c9985a') + f'<line x1="100" y1="500" x2="700" y2="250" stroke="{INK}" stroke-width="4"/>' + marble(312, 391, 28) + sarr(330, 405, 460, 460, INK, 8, 26) + sarr(312, 430, 312, 520, RED, 6, 20)
b = poly([(100, 520), (700, 520), (700, 270)], '#c9985a') + marble(340, 372, 28) + sarr(360, 384, 500, 442, INK, 8, 26) + sarr(340, 405, 340, 480, RED, 6, 20)
b += T(520, 405, 'along the slope', 's') + T(400, 570, 'rule: gravity pulls down', 't') + T(380, 470, 'gravity', 's', 'start')
put(OC, 'term.4', b)

# term.5 spoon falls
tile = ''.join(rect(x, 470 + y, 100, 70, '#e6d6b8' if (x // 100 + y // 70) % 2 else '#d3b88e', 0).replace('class="o"', 'class="o" style="stroke-width:2"') for x in range(0, 800, 100) for y in (0, 70))
b = tile + g(el(0, -40, 26, 38, STEEL) + rect(-6, -2, 12, 120, STEEL, 6), 400, 190, 1, 12) + dashed([(398, 60), (398, 150)], GREY, 3) + sarr(500, 180, 500, 450, INK, 10, 32) + T(570, 330, 'gravity', 't') + T(400, 70, 'a spoon falls to the floor', 's')
put(OC, 'term.5', b)

# term.6 dome
b = kadai(400, 470, 1.5) + marble(400, 193, 20) + T(400, 560, 'dome', 't') + T(400, 90, 'an upturned kadai', 's')
put(OC, 'term.6', b)

# term.7 tiny gap, big difference
b = kadai(400, 400, 1.3) + marble(388, 172, 14) + marble(412, 172, 14, BLUE) + sarr(380, 190, 190, 330, INK, 8, 26) + sarr(420, 190, 610, 330, INK, 8, 26)
b += T(400, 100, 'two marbles a hair apart', 's') + T(400, 520, 'tiny start gap,', 't') + T(400, 556, 'big difference', 't')
put(OC, 'term.7', b)

# term.8 doubling strips
b = ''
for k in range(10):
    w = 1.3 * 2 ** k
    y = 50 + k * 52
    b += T(55, y + 28, str(k + 1), 's') + (circ(100, y + 18, 4, ORG) if k == 0 else rect(90, y, w, 34, ORG if k < 9 else RED, 3))
b += T(500, 140, 'each strip is twice as long', 's') + T(500, 100, 'doubling', 't')
put(OC, 'term.8', b)

# term.9 pencil at 15 cm
b = rect(60, 300, 680, 70, '#f2d27a', 4)
for k in range(0, 61): b += thin(70 + k * 10.5, 300, 70 + k * 10.5, 322 if k % 5 == 0 else 312, INK, 2)
for k in range(0, 61, 5): b += T(70 + k * 10.5, 345, str(k // 4 if k % 4 == 0 else ''), 's') if False else ''
for n in (0, 5, 10, 15, 20, 25, 30): b += T(70 + n * 21, 358, str(n), 's')
b = rect(60, 300, 680, 70, '#f2d27a', 4) + ''.join(thin(70 + k * 4.2 * 0 + k * 21 / 2, 300, 70 + k * 21 / 2, 322 if k % 2 == 0 else 312, INK, 2) for k in range(0, 61)) + ''.join(T(70 + n * 21, 358, str(n), 's') for n in (0, 5, 10, 15, 20, 25))
b += g(rect(0, -9, 140, 18, YEL, 2) + poly([(140, -9), (178, 0), (140, 9)], '#f4d9a8') + poly([(166, -3), (178, 0), (166, 3)], INK), 70 + 15 * 21 - 178, 281, 1, 0)
b += f'<circle cx="150" cy="150" r="100" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' if False else ''
b += f'<circle cx="400" cy="140" r="95" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + thin(330, 190, 470, 190, INK, 3) + ''.join(thin(340 + k * 26, 190, 340 + k * 26, 215 if k == 2 else 205, INK, 3) for k in range(0, 6)) + poly([(300, 130), (420, 120), (420, 160), (300, 150)], YEL) if False else ''
b += f'<circle cx="590" cy="130" r="90" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + ''.join(thin(530 + k * 24, 180, 530 + k * 24, 205 if k % 2 else 215, INK, 3) for k in range(6)) + poly([(535, 100), (600, 150), (590, 165), (530, 120)], YEL) + T(590, 280, 'zoomed in', 's') + thin(520, 140, 400, 290, GREY, 2) if False else ''
b += f'<circle cx="400" cy="130" r="90" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + ''.join(thin(330 + k * 28, 175, 330 + k * 28, 205, INK, 3) for k in range(6)) + poly([(350, 90), (410, 150), (402, 168), (342, 108)], YEL) + T(400, 250, 'zoomed in: between two marks', 's') + dashed([(320, 213), (230, 300)], GREY, 2) + dashed([(480, 213), (570, 300)], GREY, 2) if False else ''
b += f'<circle cx="400" cy="120" r="90" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>' + ''.join(thin(330 + k * 28, 160, 330 + k * 28, 192, INK, 3) for k in range(6)) + poly([(375, 195), (365, 60), (385, 60)], YEL) + T(400, 235, 'zoomed in', 's') + dashed([(340, 205), (230, 300)], GREY, 2) + dashed([(460, 205), (570, 300)], GREY, 2) + T(400, 450, 'never perfectly exact', 't')
put(OC, 'term.9', b)

# term.10 0.506
b = T(400, 170, '0.506', 'x').replace('class="x"', 'class="t" style="font-size:150px"') + ''.join(sarr(x, 230, x, 330, INK, 5, 16) for x in (415, 505, 595)) + ''.join(rect(x - 70, 340, 140, 64, '#fffdf5', 6) + T(x, 383, lab, 's') for x, lab in ((415, 'first place'), (505 + 0, 'second place'), (595 + 0, 'third place'))) if False else ''
b = T(400, 190, '0.506', 'x').replace('class="x"', 'class="t" style="font-size:150px"')
b += ''.join(sarr(x, 220, x, 320, INK, 5, 16) + rect(x - 44, 330, 88, 44, '#fffdf5', 6) + T(x, 360, lab, 's') for x, lab in ((410, 'first'), (500, 'second'), (590, 'third')))
b += T(500, 415, 'decimal places', 's') + T(150, 270, 'point', 's') + sarr(180, 250, 305, 200, INK, 4, 14) + rect(140, 470, 520, 36, '#f2d27a', 4) + ''.join(thin(150 + k * 10, 470, 150 + k * 10, 488 if k % 10 else 498, INK, 2) for k in range(0, 51)) + T(400, 545, 'a tiny ruler: smaller and smaller marks', 's')
put(OC, 'term.10', b)

def house(x, y, f='#e8b86a'): return rect(x, y, 90, 70, f, 3) + poly([(x - 10, y), (x + 45, y - 45), (x + 100, y)], RED) + rect(x + 35, y + 25, 22, 45, '#6b4a3a', 2)
def palm(x, y, h=200, lean=0):
    top = (x + lean, y - h)
    return path(f'M{x},{y} Q{x+lean*.3},{y-h*.6} {top[0]},{top[1]}', 'none', 12, '#8b5a2b') + ''.join(path(f'M{top[0]},{top[1]} Q{top[0]+d*50+lean*.4},{top[1]-30+abs(d)*10} {top[0]+d*80+lean*.8},{top[1]+40+abs(d)*8}', 'none', 8, '#3b8a3a') for d in (-1, -.5, .5, 1))

# term.15 weather today
b = rect(0, 0, 800, 600, '#cfe8f7', 0).replace('class="o"', '') + sun(130, 130, 48) + el(300, 150, 80, 32, '#fff') + el(350, 135, 50, 26, '#fff') + rect(0, 400, 800, 200, '#8f8f98', 0) + house(100, 330) + house(300, 330, '#b8d4a0') + house(500, 330, '#f4a6b8') + thin(690, 400, 690, 300, '#6b4a3a', 14) + circ(690, 270, 55, '#3f8a3a')
b += rect(520, 40, 150, 110, '#fffdf5', 8) + rect(520, 40, 150, 28, RED, 8) + T(595, 128, '14', 't').replace('class="t"', 'class="t" style="font-size:48px"') + T(595, 62, 'one day', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + T(400, 560, 'weather: one day, one place', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"')
put(OC, 'term.15', b)

# term.16 rainfall bars
b = thin(110, 460, 700, 460, INK, 5) + thin(110, 460, 110, 90, INK, 5) + rect(190, 130, 130, 330, BLUE, 3) + rect(430, 438, 130, 22, BLUE, 3) + T(255, 505, 'June', 't') + T(495, 505, 'January', 't') + T(60, 280, '', 's')
b += f'<text class="s" transform="translate(62 330) rotate(-90)" text-anchor="middle">rainfall</text>' + palm(715, 460, 170, -20) + T(400, 570, 'Kochi: much more rain in June', 's') + T(255, 110, 'heavy rain', 's')
put(OC, 'term.16', b)

# term.17 cyclone
b = rect(0, 0, 800, 600, '#4aa3df', 0).replace('class="o"', '') + path('M650,0 L800,0 L800,600 L640,600 Q690,300 650,0Z', '#5a9a4a')
spir = ''
for arm in range(3):
    pts = [(330 + (30 + t * 5.2) * math.cos(math.radians(arm * 120 + t * 14)), 300 + (30 + t * 5.2) * math.sin(math.radians(arm * 120 + t * 14))) for t in range(0, 48)]
    spir += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="#fff" stroke-width="{34}" stroke-linecap="round" opacity=".92"/>'
b += circ(330, 300, 260, '#e9f2f8').replace('class="o"', 'class="o" opacity=".55"') + spir + circ(330, 300, 36, '#1d6aa5') + T(330, 590, 'cyclone', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"') + T(720, 300, 'coast', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"') + T(330, 30, '', 's')
put(OC, 'term.17', b)

# term.18 monsoon
b = rect(0, 0, 800, 600, '#aab4c4', 0).replace('class="o"', '') + ''.join(el(60 + k * 130, 90 + (k % 2) * 40, 100, 50, '#5a6070') for k in range(7)) + rect(0, 520, 800, 80, '#c9b17a', 0) + rect(0, 470, 800, 60, '#4a6fa5', 0)
b += ''.join(palm(250 + k * 160, 520, 190, 60 + k * 6) for k in range(4)) + ''.join(thin(x, 180 + (x % 90), x + 30, 280 + (x % 90), '#e6f2fb', 4) for x in range(20, 800, 40))
b += sarr(30, 420, 230, 380, INK, 10, 30) + T(130, 450, 'wind from the sea', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(580, 590, 'monsoon', 't')
put(OC, 'term.18', b)

# term.19 honey and water
def jar(x, fill, label):
    return rect(x - 110, 150, 220, 300, fill, 20) + rect(x - 100, 126, 200, 26, '#e6e9f0', 6) + T(x, 500, label, 't')
b = jar(220, '#f2a516', 'honey') + jar(580, '#d8ecf8', 'water')
b += g(rect(-8, -170, 16, 330, STEEL, 6) + el(0, 175, 24, 14, STEEL), 220, 290, 1, 4) + g(rect(-8, -170, 16, 330, STEEL, 6) + el(0, 175, 24, 14, STEEL), 580, 290, 1, 12)
b += path('M520,330 Q580,380 640,330', 'none', 5, '#7cc4ee') + arc(580, 380, 60, -80, 90) + arc(580, 380, 60, 100, 260) + T(220, 80, 'thick: the spoon stands', 's') + T(580, 80, 'thin: swirls easily', 's')
put(OC, 'term.19', b)

# term.20 attractor bowl
b = path('M110,150 L690,150 Q660,520 400,540 Q140,520 110,150Z', '#e6e9f0') + el(400, 150, 290, 36, '#cfd6e2')
rr = random.Random(30)
for k in range(8):
    ang = math.radians(20 + k * 40)
    x0, y0 = 400 + 270 * math.cos(ang), 150 + 28 * math.sin(ang)
    pts = [(x0 + (400 - x0) * t ** .8 + 35 * math.sin(t * 9 + k) * (1 - t), y0 + (505 - y0) * t ** 1.3) for t in [i / 24 for i in range(25)]]
    b += dashed(pts, GREY, 3) + circ(round(x0), round(y0 + 6), 12, ['#e8593b', '#4aa3df', '#7ab648', '#f6c744'][k % 4])
b += circ(400, 505, 12, INK) + T(400, 580, 'attractor: they all end here', 't') + T(400, 90, 'marbles let go from different places', 's')
put(OC, 'term.20', b)

# term.22 three bodies
b = circ(190, 220, 100, '#ffd84a') + earth(560, 160, 52) + moon(520, 440, 28)
for (x1, y1, x2, y2) in ((290, 240, 500, 180), (500, 180, 290, 240), (230, 320, 500, 420), (500, 420, 230, 320), (540, 225, 525, 405), (545, 405, 560, 225)): pass
b += sarr(300, 205, 480, 168, INK, 5, 16) + sarr(490, 150, 310, 187, INK, 5, 16) + sarr(255, 305, 480, 420, INK, 5, 16) + sarr(500, 410, 275, 295, INK, 5, 16) + sarr(552, 225, 540, 405, INK, 5, 16) + sarr(530, 405, 545, 225, INK, 5, 16)
b += T(190, 360, 'Sun', 't') + T(600, 100, 'Earth', 't') + T(400, 500, 'Moon', 't') if False else T(190, 360, 'Sun', 't') + T(640, 100, 'Earth', 't') + T(610, 460, 'Moon', 't') + T(400, 570, 'three bodies, each pulling the other two', 's') + T(400, 560, '', 's')
put(OC, 'term.22', b)

# term.23 orbit
b = dcirc(400, 300, 190, GREY, 3) + earth(400, 300, 80) + moon(400 + 190 * math.cos(math.radians(-40)), 300 + 190 * math.sin(math.radians(-40)), 26) + sarr(560, 195, 600, 260, INK, 6, 18) + T(400, 560, 'orbit', 't') + T(400, 420, 'Earth', 's') + T(560, 150, 'Moon', 's')
put(OC, 'term.23', b)

def heron(x, y, s=1, flip=1):
    b = thin(-8, 40, -10, 110, '#6b6f7a', 5) + thin(10, 40, 12, 110, '#6b6f7a', 5) + el(0, 20, 52, 28, '#a9b4c8', -8) + path('M30,10 Q60,-20 40,-50 Q30,-80 52,-96', 'none', 9, '#a9b4c8') + circ(54, -98, 12, '#a9b4c8') + poly([(64, -100), (104, -92), (64, -92)], '#f2a516') + dot(56, -102, 2.5) + el(-14, 22, 34, 14, '#8fa0bd', -8)
    return g(b, x, y, s)
# term.24 herons
b = rect(0, 0, 800, 600, '#d8ecf8', 0).replace('class="o"', '') + rect(0, 380, 800, 220, '#7cc4ee', 0) + ''.join(thin(x, 380, x + (x % 20 - 10), 290 - (x % 40), '#4c8a34', 6) for x in range(30, 800, 22))
for i, (hx, hy, sc_) in enumerate(((130, 400, .9), (250, 430, 1), (360, 415, .95), (470, 440, 1.05), (590, 410, .9), (690, 435, 1), (200, 500, 1.1), (520, 515, 1.1))): b += heron(hx, hy, sc_ if i % 2 else sc_)
b += rect(200, 20, 400, 50, '#fffdf5', 8) + T(400, 55, 'population of herons: 8', 't')
put(OC, 'term.24', b)

# term.25 jar of rice, three beans on top
rr = random.Random(41)
def jarrice(x, y, beans):
    s = rect(x - 90, y, 180, 330, '#e8f4fb', 14) + ''.join(el(x - 80 + rr.randint(0, 160), y + 20 + rr.randint(0, 300), 7, 3, '#f2e6c4', rr.randint(0, 180)) for k in range(150) if True)
    return s + ''.join(el(bx, by, 22, 14, '#a0222a', rr.randint(-20, 20)) for bx, by in beans) + rect(x - 96, y - 20, 192, 24, '#8f8f98', 6)
b = jarrice(220, 200, ((190, 220), (225, 218), (255, 222))) + T(220, 170, 'after shaking', 's') + T(220, 570, 'beans on top', 's') + arc(220, 380, 130, 40, 100)
b += jarrice(590, 200, ((570, 440), (610, 470), (585, 400))) + T(590, 170, 'at the start', 's') + T(590, 570, 'beans buried in the rice', 's') + sarr(330, 330, 450, 330, INK, 8, 24) if False else ''
b = jarrice(590, 200, ((570, 228), (602, 226), (632, 230))) + T(590, 165, 'after shaking', 's') + T(590, 570, 'beans end up on top', 's') + sarr(330, 340, 460, 340, INK, 8, 24) + T(395, 310, 'shake', 's')
b += jarrice(210, 200, ((190, 440), (235, 480), (205, 400))) + T(210, 165, 'at the start', 's') + T(210, 570, 'beans buried inside', 's')
put(OC, 'term.25', b)

# term.29 drop vs pool
b = el(160, 430, 100, 30, '#e9b48a') + raindrop(160, 390, 1.6) + T(160, 500, 'one drop', 't') + sarr(280, 360, 400, 360, INK, 8, 24)
b += el(590, 420, 190, 60, '#c9ced8') + el(590, 410, 170, 44, '#7cc4ee') + ''.join(path(f'M{500+k*40},{400+(k%2)*14} q18,-10 36,0', 'none', 3, '#fff') for k in range(5)) + T(590, 520, 'many drops: wet', 't')
put(OC, 'term.29', b)

# term.30 one cell
b = circ(300, 300, 210, '#fde7c8') + circ(300, 300, 190, '#e8f4e0').replace('class="o"', 'class="o" style="stroke-width:3"') + circ(300, 300, 70, '#c8a8e0')
b += ''.join(el(300 + 120 * math.cos(a), 300 + 120 * math.sin(a), 14, 8, '#8fd1a6', a * 60) for a in [k * math.pi / 3 + .3 for k in range(6)])
b += T(300, 90, 'skin', 't') + sarr(300, 100, 300, 105, INK, 1, 1) + T(300, 310, 'middle', 's') + T(300, 220, 'jelly', 's').replace('y="220"', 'y="190"') + T(670, 160, 'skin', 's', 'start') + sarr(665, 165, 505, 190, INK, 4, 14) if False else ''
b = circ(300, 300, 210, '#fde7c8') + circ(300, 300, 190, '#e8f4e0').replace('class="o"', 'class="o" style="stroke-width:3"') + circ(300, 300, 70, '#c8a8e0') + ''.join(el(round(300 + 125 * math.cos(a)), round(300 + 125 * math.sin(a)), 14, 8, '#8fd1a6', a * 57) for a in [k * math.pi / 3 + .3 for k in range(6)])
b += T(640, 140, 'skin', 't', 'start') + sarr(635, 135, 490, 175, INK, 4, 14) + T(640, 300, 'middle', 't', 'start') + sarr(635, 295, 375, 300, INK, 4, 14) + T(640, 460, 'jelly', 't', 'start') + sarr(635, 455, 450, 410, INK, 4, 14)
b += el(680, 540, 70, 28, '#9bd36b') + T(680, 590, 'a bacterium, for size', 's') + T(300, 570, 'one living cell', 's')
put(OC, 'term.30', b)

# term.32 salt and colour
b = ''.join(rect(60 + (k % 3) * 70, 280 + (k // 3) * 0 - (k % 2) * 10 + 60, 56, 56, '#fff', 4) + poly([(60 + (k % 3) * 70, 340 - (k % 2) * 10), (72 + (k % 3) * 70, 328 - (k % 2) * 10), (128 + (k % 3) * 70, 328 - (k % 2) * 10), (116 + (k % 3) * 70, 340 - (k % 2) * 10)], '#e6e9f0') for k in range(3)) if False else ''
b = ''.join(rect(70 + k * 75, 360 + (k % 2) * -15, 60, 60, '#fff', 4) + poly([(70 + k * 75, 360 + (k % 2) * -15), (86 + k * 75, 344 + (k % 2) * -15), (146 + k * 75, 344 + (k % 2) * -15), (130 + k * 75, 360 + (k % 2) * -15)], '#e6e9f0') for k in range(3)) + T(185, 470, 'salt', 't') + T(185, 120, 'tiny cubes', 's')
b += path('M460,180 L700,180 L685,470 Q580,490 475,470Z', '#d8ecf8') + path('M468,230 L692,230 L685,466 Q580,486 475,466Z', '#9fd0ec') + f'<path d="M540,260 Q590,300 580,370 Q570,430 520,420 Q490,380 520,330 Q540,290 540,260Z" fill="#e8593b" opacity=".6"/>' + circ(570, 215, 8, '#e8593b') + T(580, 530, 'red colour', 't') + T(580, 120, 'spreading in water', 's')
put(OC, 'term.32', b)

# term.33 stripes vs spots
b = rect(60, 60, 680, 200, '#f2c26b', 8) + ''.join(poly([(90 + k * 70, 60), (125 + k * 70, 60), (112 + k * 70, 160), (118 + k * 70, 260), (92 + k * 70, 260), (98 + k * 70, 160)], '#2a2f45') for k in range(9) if 90 + k * 70 < 700)
b += rect(60, 330, 680, 200, '#f2c26b', 8) + ''.join(circ(100 + (k % 9) * 72, 380 + (k // 9) * 90 + (k % 2) * 10, 24, '#f2c26b').replace('fill="#f2c26b"', 'fill="#6b4a2a"') for k in range(18)) + T(400, 300, 'stripes', 't') + T(400, 580, 'spots', 't')
put(OC, 'term.33', b)

# term.34 food to energy to run
b = el(170, 400, 130, 40, '#e9eef5') + el(170, 380, 85, 30, '#fffdf5') + ''.join(el(135 + k * 22, 365, 12, 8, '#fff') for k in range(5)) + path('M150,335 Q250,300 220,380 Q160,410 130,370Z', '#f2c42a') + T(170, 480, 'rice and banana', 's') + T(170, 120, 'food', 't')
b += sarr(310, 350, 500, 350, ORG, 14, 40) + path('M390,300 Q370,250 395,230 Q400,255 420,240 Q440,280 410,300Z', '#f2a516') + T(400, 400, 'energy', 's')
b += rect(500, 460, 280, 30, '#c8553a', 8) + ''.join(thin(520 + k * 60, 460, 505 + k * 60, 490, '#fff', 4) for k in range(5)) + path('M545,458 L545,370 Q545,350 570,346 L615,340 Q645,385 690,395 Q745,402 752,430 L752,458Z', '#4aa3df') + ''.join(thin(585 + k * 14, 352 + k * 8, 600 + k * 14, 366 + k * 8, '#fff', 4) for k in range(3)) + rect(545, 446, 207, 14, '#fff', 4) + T(640, 560, 'running shoe on a track', 's') + T(640, 120, 'energy to run', 't')
put(OC, 'term.34', b)

# term.35 open system body
b = f'<path d="M300,120 Q430,100 520,180 Q580,300 500,420 Q400,500 300,430 Q230,300 300,120Z" fill="#fde7c8" stroke="{INK}" stroke-width="5" stroke-dasharray="26 12"/>'
b += sarr(80, 230, 270, 260, GREEN, 12, 32) + T(150, 195, 'food in', 't') + sarr(80, 380, 270, 340, BLUE, 12, 32) + T(150, 430, 'air in', 't') + wave_arrow(520, 300, 720, 280, ORG, 8, 36, 6) + T(640, 240, 'heat out', 't') + T(400, 300, 'a body', 't') + T(400, 560, 'open system: things and heat pass through', 's')
put(OC, 'term.35', b)

# term.36 edge of chaos
b = thin(60, 330, 740, 330, INK, 6) + sarr(700, 330, 745, 330, INK, 6, 22)
for k in range(5): b += circ(100 + k * 55, 290, 16, STEEL) + thin(80 + k * 55, 306, 120 + k * 55, 306, INK, 3)
b += thin(70, 306, 340, 306, INK, 5)
rr = random.Random(44)
pts = [(520, 330)]
for k in range(40): pts.append((pts[-1][0] + rr.randint(-28, 28) * 1.0 + 4, 300 + rr.randint(-70, 70)))
b += wl([(min(max(x, 480), 730), y) for x, y in pts], RED, 4) + T(190, 240, 'order', 't') + T(620, 240, 'chaos', 't') + poly([(405, 400), (390, 440), (420, 440)], '#7ab648') + dashed([(405, 150), (405, 390)], GREEN, 4) + T(405, 480, 'edge of chaos', 't') + T(190, 380, 'same track, same wheels', 's') + T(620, 380, 'a tangle', 's')
put(OC, 'term.36', b)

# term.37 rta
b = sun(400, 300, 70)
for k, (lab, col) in enumerate((('summer', '#f2c42a'), ('rains', '#4aa3df'), ('autumn', '#e8793b'), ('winter', '#cfe8f7'))):
    a = k * 90 + 45; x, y = pol(400, 300, 200, a)
    b += circ(round(x), round(y), 46, col) + T(round(x), round(y) + 8, lab, 's')
b += dcirc(400, 300, 200, GREY, 3) + ''.join(arc(400, 300, 232, k * 90 + 70, k * 90 + 110) for k in range(4)) + T(400, 575, 'rta: the steady order of the seasons', 's') + T(400, 130, '', 's')
put(OC, 'term.37', b)

# term.40 salt grain, particles
b = rect(70, 280, 100, 100, '#fff', 4) + poly([(70, 280), (100, 255), (200, 255), (170, 280)], '#e6e9f0') + poly([(170, 280), (200, 255), (200, 355), (170, 380)], '#c3d3e8') + T(135, 440, 'a grain of salt', 's')
b += f'<circle cx="555" cy="300" r="210" fill="#2a2f45" stroke="{INK}" stroke-width="5"/>' + ''.join(circ(430 + c * 52, 175 + r * 52, 18, '#fffdf5' if (r + c) % 2 else '#7fd1a6') for r in range(5) for c in range(5)) + magnifier(300, 330, 40, -45) if False else ''
b += f'<circle cx="555" cy="300" r="210" fill="#2a2f45" stroke="{INK}" stroke-width="5"/>' + ''.join(circ(440 + c * 56, 185 + r * 56, 19, '#fffdf5' if (r + c) % 2 else '#7fd1a6') for r in range(5) for c in range(5)) + dashed([(205, 270), (400, 160)], GREY, 3) + dashed([(205, 365), (400, 440)], GREY, 3)
b += T(555, 560, 'tiny particles in neat rows', 's') + T(555, 55, 'particles', 't')
put(OC, 'term.40', b)

# term.42 pendulum and double pendulum
px, py, L = 330, 70, 380
b = thin(240, py, 420, py, INK, 8) + path(f'M{px-170},{py+330} Q{px},{py+440} {px+170},{py+330}', 'none', 3, GREY, 'stroke-dasharray="8 7"') + pend(px, py, L, -26, 28, ORG, True) + pend(px, py, L, 26, 28, ORG, True) + pend(px, py, L, 0, 28, ORG)
b += T(px, 520, 'a swinging weight: pendulum', 't')
b += thin(590, 120, 680, 120, INK, 6) + thin(635, 120, 590, 210, INK, 4) + circ(590, 210, 14, ORG) + thin(590, 210, 650, 290, INK, 4) + circ(650, 290, 16, BLUE) + T(640, 350, 'double pendulum', 's') + T(640, 380, 'much harder to predict', 's')
put(OC, 'term.42', b)

# term.43 water molecule
b = water(300, 330, 1.7) + raindrop(640, 330, 3.2) + T(300, 540, 'water molecule', 't') + T(300, 80, 'oxygen (red), hydrogen (white)', 's') + T(640, 460, 'a drop of water', 's')
put(OC, 'term.43', b)

# term.45 seed with shoot, pebble
b = rect(0, 380, 800, 220, '#a9794a', 0).replace('class="o"', '') + ''.join(dot(60 + (k * 97) % 700, 410 + (k * 53) % 170, 4, '#8a5f36') for k in range(30))
b += el(210, 370, 62, 36, '#c9a46a') + path('M210,340 Q205,290 215,255', 'none', 9, '#7ab648') + el(190, 245, 28, 14, '#7ab648', -25) + el(240, 245, 28, 14, '#7ab648', 25)
b += el(590, 375, 70, 38, '#8f8f98') + el(575, 362, 24, 10, '#a8afc0') + sarr(260, 300, 260, 270, INK, 1, 1) if False else ''
b += el(590, 375, 70, 38, '#8f8f98') + el(575, 362, 24, 10, '#a8afc0') + sarr(300, 330, 330, 300, GREEN, 8, 20) if False else ''
b += el(590, 378, 70, 38, '#8f8f98') + el(575, 365, 24, 10, '#a8afc0') + sarr(290, 300, 340, 250, GREEN, 8, 22) + T(210, 470, 'seed', 't') + T(590, 470, 'pebble', 't') + T(400, 80, 'only the seed grows', 's')
put(OC, 'term.45', b)

# ================= FLAT-LAYS (objects only) =================
def flatlay(items, cols=None):
    n = len(items); cols = cols or (3 if n <= 6 else 4); rows = math.ceil(n / cols)
    cw, ch_ = 760 / cols, 560 / rows; sc_ = 1 if cols == 3 else .85
    b = rect(15, 15, 770, 570, '#ecd9b0', 18).replace('class="o"', 'class="o" style="stroke-width:3"')
    for k, (draw, lab) in enumerate(items):
        cx_, cy_ = 20 + cw * (k % cols) + cw / 2, 20 + ch_ * (k // cols) + ch_ / 2 - 12
        b += g(draw, cx_, cy_, sc_) + T(cx_, cy_ + 92 * sc_ + 18, lab, 's').replace('class="s"', 'class="s" style="font-size:19px"')
    return b
def o_turntable(): return rect(-70, 20, 140, 30, '#8b5a2b', 8) + el(0, 10, 85, 30, '#c9ced8') + el(0, 4, 85, 30, '#e6e9f0') + circ(0, 4, 6, INK).replace('<circle', '<circle') 
def o_plate(): return rect(-85, -35, 170, 80, '#c9ced8', 10) + thin(-60, -15, -20, -15, '#fff', 5)
def o_coins(n): return ''.join(coinHT(-60 + (k % 3) * 60, -28 + (k // 3) * 56, 24, '1' if False else '', YEL).replace('<text', '<text opacity="0"') for k in range(n))
def o_marker(): return g(rect(-55, -11, 90, 22, '#e8593b', 6) + rect(35, -8, 22, 16, INK, 3), 0, 0, 1, -20)
def o_chalk(): return g(rect(-50, -9, 100, 18, '#fff', 4), 0, 0, 1, 15)
def o_card(txt): return rect(-70, -45, 140, 90, '#fffdf5', 8) + T(0, 8, txt, 's')
def o_cloth(): return path('M-85,-40 Q-40,-55 0,-40 T85,-40 L85,45 Q40,60 0,45 T-85,45Z', '#b8743a') + ''.join(thin(-70 + k * 24, -30, -70 + k * 24, 36, '#8a5a2a', 2) for k in range(7))
def o_cardboard(): return ''.join(g(rect(-65, -12, 130, 24, '#d9a066', 3), 0, -35 + k * 32, 1, k * 4 - 4) for k in range(3))
def o_bands(): return ''.join(f'<ellipse cx="{-30 + k * 60}" cy="0" rx="48" ry="24" fill="none" stroke="#e8793b" stroke-width="9" transform="rotate({k*20-10} {-30+k*60} 0)"/>' for k in range(2))
def o_handle(): return rect(-70, -45, 40, 100, '#b4bac8', 8) + rect(-50, -8, 110, 22, '#b4bac8', 10)
def o_ruler(L=160): return rect(-L / 2, -22, L, 44, '#f2d27a', 4) + ''.join(thin(-L / 2 + 8 + k * (L - 16) / 30, -22, -L / 2 + 8 + k * (L - 16) / 30, -10 if k % 5 else -2, INK, 1.5) for k in range(31))
def o_paper(rows=0): return rect(-55, -70, 110, 140, '#fffdf5', 4) + ''.join(thin(-45, -50 + k * 14, 45, -50 + k * 14, '#b8c7e0', 2) for k in range(rows if rows else 8))
def o_pencil(): return g(rect(-60, -8, 100, 16, YEL, 2) + poly([(40, -8), (62, 0), (40, 8)], '#f4d9a8') + poly([(55, -2), (62, 0), (55, 2)], INK) + rect(-70, -8, 12, 16, PINK, 3), 0, 0, 1, -15)
def o_elastic(): return '<circle cx="0" cy="0" r="38" fill="none" stroke="#b05ac0" stroke-width="12"/>' + '<circle cx="0" cy="0" r="38" fill="none" stroke="#1f2440" stroke-width="2"/>'
def o_cap(): return cap(0, 0, 1.4)
def o_towel(): return towel(-85, -45, 170, 90)
def o_tray(): return rect(-90, -50, 180, 100, '#6bb0d8', 10) + rect(-76, -38, 152, 76, '#9fd0ec', 6)
def o_coin(): return coinHT(0, 0, 40, '')
def o_clip(): return path('M-50,-12 L40,-12 Q60,-12 60,0 Q60,12 40,12 L-30,12 Q-45,12 -45,0 Q-45,-6 -30,-6 L30,-6', 'none', 5, '#8f8f98')
def o_bowl(): return path('M-80,-10 L80,-10 Q70,50 0,56 Q-70,50 -80,-10Z', STEEL) + el(0, -10, 80, 14, '#e6e9f0') + ''.join(g(rect(-14, -9, 28, 18, '#fffdf5', 2), -40 + k * 26, -14 + (k % 2) * 6, 1, k * 15 - 20) for k in range(4))
def o_cup(): return path('M-45,-55 L45,-55 L33,55 L-33,55Z', '#e8f4fb')
def o_plate_turn(): return o_turntable()

put(SP, 'flow.e2', flatlay([(o_turntable(), 'turntable'), (o_plate(), 'smooth flat steel plate'), (o_coins(6), '6 one-rupee coins'), (o_marker(), 'marker or chalk'), (o_card('a helper'), 'someone to help')]))
put(SP, 'flow.c1', flatlay([(o_turntable() , 'turntable'), (o_plate(), 'flat steel plate'), (o_coins(3), '3 one-rupee coins'), (o_cloth(), 'rough cloth pieces'), (o_cardboard(), 'cardboard strips'), (o_card('a helper'), 'someone to help')]))
put(CA, 'flow.e1', flatlay([(o_bands(), '2 rubber bands'), (o_handle(), 'door handle'), (o_ruler(), '30 cm ruler'), (o_card('a helper'), 'to measure or pull'), (o_paper(7) + g(o_pencil(), 40, 40, .8), 'paper and pencil'), (o_elastic(), 'hair elastic')]))
put(CH, 'flow.e1', flatlay([(o_cap(), 'bottle cap'), (o_towel(), 'folded towel'), (o_tray(), 'tray or box lid'), (o_paper(10), 'tally sheet, 10 rows'), (g(o_pencil(), 0, 0, 1), 'pencil'), (o_ruler(150), 'ruler')]))
put(CH, 'flow.a1', flatlay([(o_coin(), 'coin'), (o_paper(6) + g(o_paper(6), 30, 20, .9, 8), 'two sheets of paper'), (o_pencil() + g(o_pencil(), 0, 28, 1, 0), 'two pencils'), (o_cloth().replace('#b8743a', '#7cc4ee'), 'folded cloth')], 2))
put(CH, 'flow.ch1', flatlay([(o_paper(6), 'paper'), (o_pencil(), 'pencil'), (o_clip(), 'paper clip'), (o_bowl(), 'bowl and slips'), (o_cup(), 'clean plastic cup'), (o_paper(8), 'tally sheet'), (o_cap(), 'bottle cap')]))

# ================= SCENES (no people) =================
def mango_tree(x, y, s=1):
    b = path('M-20,0 L-14,-150 Q-10,-230 -40,-290 L-10,-290 Q10,-230 14,-150 L22,0Z', '#6b4a3a') + thin(0, -230, 150, -280, '#6b4a3a', 20)
    b += ''.join(el(dx, dy, 70, 48, '#3f8a3a') for dx, dy in ((-30, -330), (50, -320), (-90, -290), (130, -300), (190, -290), (20, -370))) + ''.join(el(dx, dy, 12, 16, '#f2a516') for dx, dy in ((-60, -280), (90, -270), (180, -255)))
    return g(b, x, y, s)
# swings story.0
b = rect(0, 0, 800, 600, '#cfe8f7', 0).replace('class="o"', '') + rect(0, 150, 800, 330, '#fffdf5', 0) + thin(60, 330, 420, 330, '#fff', 14) + thin(60, 330, 420, 330, '#b8c7e0', 3)
b += rect(0, 480, 800, 120, '#c9a46a', 0) + rect(560, 160, 240, 320, '#f4d9a8', 0) + poly([(540, 160), (800, 160), (800, 110), (580, 110)], '#b8503a') + ''.join(rect(570 + k * 100, 180, 26, 300, '#8b5a2b', 4) for k in range(3))
b += mango_tree(300, 520, 1.1) + thin(432, 190, 432, 450, '#c9985a', 4) + thin(470, 190, 470, 450, '#c9985a', 4) + rect(425, 450, 52, 14, '#d9a066', 3)
b += T(110, 320, 'chalk mark', 's') + T(690, 90, 'verandah', 's')
put(SW, 'story.0', b)

# swings story.6 bell
b = rect(0, 0, 800, 600, '#ffb347', 0).replace('class="o"', '') + rect(0, 0, 800, 220, '#f28c28', 0).replace('class="o"', '') + rect(0, 520, 800, 80, '#6b4a3a', 0)
b += thin(0, 90, 800, 90, '#5a3a2a', 26) + ''.join(el(60 + k * 130, 150 + (k % 2) * 30, 50, 22, '#3f8a3a', 20 if k % 2 else -20) for k in range(7))
px, py, L = 400, 100, 300
b += path(f'M{px-160},{py+255} Q{px},{py+L+90} {px+160},{py+255}', 'none', 3, '#5a3a2a', 'stroke-dasharray="8 7"') + thin(px, py, px + 70, py + 292, '#5a3a2a', 3)
bx, by = px + 70, py + 292
b += g(path('M-28,0 Q-30,-50 0,-56 Q30,-50 28,0Z', '#d4a017') + el(0, 4, 32, 8, '#b8860b') + circ(0, 18, 8, '#b8860b'), bx, by, 1, -14) + T(400, 580, 'a brass bell swinging in the evening breeze', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#5a3a2a"')
put(SW, 'story.6', b)

# chance story.3 raindrops on harbour water
b = rect(0, 0, 800, 600, '#8f98a8', 0).replace('class="o"', '') + rect(0, 250, 800, 350, '#6b7a94', 0).replace('class="o"', '')
b += ''.join(thin(x, 20 + (x % 70), x - 10, 90 + (x % 70), '#d8e2ee', 3) for x in range(20, 800, 36))
b += path('M0,250 L800,250 L800,300 L0,300Z', '#8a8a92') + ''.join(rect(k * 90, 250, 90, 50, '#a0a0a8', 0).replace('class="o"', 'class="o" style="stroke-width:3"') for k in range(9))
b += path('M470,330 L700,330 L670,380 Q580,400 500,380Z', '#2f7fb6') + thin(590, 330, 590, 230, INK, 6) + poly([(590, 232), (650, 320), (590, 320)], '#fffdf5')
rr = random.Random(23)
for k in range(16):
    x, y = rr.randint(40, 760), rr.randint(400, 570); w = rr.randint(25, 55)
    b += f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.28:.0f}" fill="none" stroke="#e6edf6" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="{w*.5:.0f}" ry="{w*.14:.0f}" fill="none" stroke="#e6edf6" stroke-width="3"/>'
b += T(400, 585, 'rain on the harbour: where will the next drop land?', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(CH, 'story.3', b)

# chance term.14 coincidence: phone rings, thought of friend, calendar
b = rect(70, 340, 330, 40, '#c9985a', 6) + g(rect(-50, -90, 100, 180, '#2a2f45', 16) + rect(-40, -70, 80, 130, '#e8f4fb', 4) + T(0, 0, 'Asha', 's'), 235, 270, 1, -6) + ''.join(f'<path d="M{x},{y} q18,-14 36,0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for x, y in ((310, 180), (320, 150)))
b += path('M120,70 Q80,70 80,105 Q80,140 130,140 Q150,140 165,130 L185,150 L185,128 Q210,120 210,100 Q210,70 170,70Z', '#fff') + T(145, 112, 'Asha?', 's')
b += rect(460, 90, 300, 330, '#fffdf5', 8) + rect(460, 90, 300, 40, RED, 8)
for r in range(5):
    for c in range(6): b += (rect(478 + c * 46, 150 + r * 52, 38, 40, '#fffdf5', 4) if (r, c) != (3, 3) else rect(478 + c * 46, 150 + r * 52, 38, 40, '#f6c744', 4)).replace('class="o"', 'class="o" style="stroke-width:2"')
b += T(610, 440, 'many days with no call', 's') + T(610, 470, 'then one day it fits', 's') + T(235, 440, 'phone rings', 's') + T(400, 560, 'a coincidence', 't')
put(CH, 'term.14', b)

# term.14 banked railway curve seen end-on
b = rect(0, 480, 800, 120, '#9a7a4a', 0).replace('class="o"', '') + poly([(120, 520), (680, 520), (680, 430), (120, 470)], '#b4a688')
b += g(rect(-120, -110, 240, 120, '#4aa3df', 10) + ''.join(rect(-95 + k * 62, -88, 44, 44, '#e8f4fb', 4) for k in range(3)) + circ(-80, 20, 20, '#2a2f45') + circ(80, 20, 20, '#2a2f45'), 400, 435, 1, -6)
b += rect(140, 440, 30, 50, '#8f8f98', 4) + rect(630, 405, 30, 50, '#8f8f98', 4) + sarr(700, 440, 560, 440, RED, 10, 30) + T(640, 405, 'push of the track', 's') + T(160, 160, 'middle of the bend', 's', 'start') + sarr(250, 190, 150, 190, INK, 6, 20) + T(600, 340, 'outer rail', 's', 'start') + T(150, 540, 'inner rail', 's').replace('y="540"', 'y="560"') + T(400, 90, 'the outer rail is higher', 't')
put(SP, 'term.14', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
