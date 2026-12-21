"""Code-drawn diagrams for Science L5 units: how diseases spread, medicines and poisons, sleep, national identity,
unity in diversity, energy currency.
python3 app/build/drawings_py/l45_h113.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, arrow, INK, ant

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, PURP = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#9b6fc9'
def put(uid, key, body, bgc='#fff6e0'): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def drop(x, y, s=1, f=BLUE): return sc(path('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', f), x, y, s)
def rod(x, y, rot=0, s=1, f=GREEN): return sc(rect(-26, -10, 52, 20, f, 10) + dot(-8, -2, 2.5) + dot(10, 2, 2.5), x, y, s, rot)
def coccus(x, y, r, f=ORG): return circ(x, y, r, f) + dot(x - r / 3, y - r / 4, r / 7)
def virus(x, y, r, f=PINK, n=12, spike=RED, odd=None):
    b = ''
    for k in range(n):
        a = k * 360 / n; x0, y0 = pol(x, y, r, a); x1, y1 = pol(x, y, r + r * .45, a)
        c = YEL if k == odd else spike
        b += thin(x0, y0, x1, y1, INK, 4) + circ(x1, y1, r * (.2 if k == odd else .14), c)
    return b + circ(x, y, r, f)
def cellb(x, y, rx, ry, f='#cfe8a8', nuc=True): return el(x, y, rx, ry, f) + (el(x - rx * .1, y, rx * .3, ry * .35, '#9b6fc9') if nuc else '')
def magn(x, y, r): return thin(x + r * .7, y + r * .7, x + r * 1.5, y + r * 1.5, INK, 14) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8f6ff" stroke="{INK}" stroke-width="7"/>'
def axes(x0, y0, x1, y1, lx, ly): return arrow(x0, y0, x1, y0) + arrow(x0, y0, x0, y1) + T(x1, y0 + 34, lx, 's', 'end') + T(x0 + 12, y1 - 8, ly, 's', 'start')
def cal(x, y, w, h, head, f='#ffffff'): return rect(x, y, w, h, f, 8) + rect(x, y, w, 46, RED, 8) + T(x + w / 2, y + 33, head, 's').replace('class="s"', 'class="s" fill="#fff"')
def house(x, y, w, h, f): return rect(x, y - h, w, h, f, 4) + poly([(x - 8, y - h), (x + w / 2, y - h - 36), (x + w + 8, y - h)], '#c0583b') + rect(x + w / 2 - 9, y - 30, 18, 30, '#8c5a2b', 3)
def tick(x, y, s=1): return sc(f'<polyline points="-26,0 -8,20 28,-26" fill="none" stroke="#2f9a45" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>', x, y, s)
def cross(x, y, s=1, col=RED): return sc(f'<path d="M-20,-20 L20,20 M20,-20 L-20,20" stroke="{col}" stroke-width="10" stroke-linecap="round"/>', x, y, s)
def dish(x, y, r): return circ(x, y, r, '#fdf3d0') + circ(x, y, r - 10, '#f7e4a8')

# ================= how diseases spread (L5) =================
U1 = 'sci.health.how-diseases-spread.L5'
put(U1, 'term.0', title('A germ and a drop of water') + rod(230, 330, 0, 3.2) + T(230, 490, 'germ: far too small to see', 's') + drop(560, 330, 4) + T(560, 490, 'drop of water', 's') + T(400, 540, 'one drop can hold many germs', 's'))
put(U1, 'term.1', title('A virus is far smaller than a cell') + cellb(480, 320, 250, 190) + virus(130, 320, 42) + T(130, 430, 'virus', 's') + T(480, 540, 'a cell of the body', 's'))
b = title('Bacteria, magnified') + f'<circle cx="400" cy="320" r="190" fill="#e8f6ff" stroke="{INK}" stroke-width="8"/>'
for x, y, r in ((320, 260, 20), (460, 250, -35), (350, 360, 60), (470, 370, 5), (400, 310, 100), (290, 330, -10)): b += rod(x, y, r, 1.5)
b += coccus(420, 240, 18) + coccus(340, 420, 18) + coccus(500, 320, 18) + thin(536, 456, 620, 540, INK, 16) + T(400, 575, 'a few kinds make us ill; many are helpful', 's')
put(U1, 'term.2', b)
put(U1, 'term.4', title('An outbreak at a school') + rect(150, 250, 300, 200, '#f2d9a8') + poly([(130, 250), (300, 170), (470, 250)], '#c0583b') + ''.join(rect(180 + k * 85, 290, 50, 60, SKY, 4) for k in range(3)) + rect(275, 380, 50, 70, '#8c5a2b', 4) + thin(300, 170, 300, 120) + poly([(300, 120), (350, 135), (300, 150)], ORG)
    + ''.join(circ(510 + (k % 6) * 40, 300 + (k // 6) * 44, 15, RED) for k in range(12)) + T(630, 250, '12 children ill', 's') + ground(450, '#9ccc6f'))
b = title('Endemic: a steady, low level') + axes(80, 470, 740, 130, 'time', 'cases')
for k in range(11): b += rect(105 + k * 58, 420, 38, 50, RED, 4)
b += thin(80, 420, 740, 420, GREY, 3) + T(400, 395, 'a few cases, always about the same', 's')
put(U1, 'term.6', b)
b = title('Doubling')
for k, n in enumerate((1, 2, 4, 8)):
    x0 = 70 + k * 190
    for j in range(n): b += rect(x0 + (j % 2) * 56 if n > 1 else x0 + 28, 400 - (j // 2) * 46 - 0, 46, 36, '#fffdf5', 3)
    b += T(x0 + 50, 470, str(n), 't')
b += ''.join(arrow(200 + k * 190, 410, 240 + k * 190, 410) for k in range(3))
put(U1, 'term.8', b)
pts = ' '.join(f'{100 + i * 6},{470 - 6 * (1.045 ** i - 1) * 4.6:.0f}' for i in range(0, 110) if 470 - 6 * (1.045 ** i - 1) * 4.6 > 130)
put(U1, 'term.9', title('Exponential growth') + axes(100, 470, 740, 110, 'time', 'cases') + f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' + T(240, 400, 'slow at first', 's') + T(600, 190, 'then very steep', 's', 'end'))
b = title('Incubation period') + cal(120, 110, 560, 320, 'days')
for r in range(3):
    for c in range(7): b += f'<rect x="{135 + c * 78}" y="{170 + r * 85}" width="72" height="75" rx="6" fill="#fffdf5" stroke="{GREY}" stroke-width="2"/>'
b += f'<rect x="{135 + 78}" y="{170 + 85 + 30}" width="{78 * 4 + 72}" height="30" rx="14" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + circ(135 + 114, 170 + 85 + 45, 30, BLUE) + circ(135 + 78 * 5 + 36, 170 + 85 + 45, 30, RED)
b += T(249, 365, 'caught', 's') + T(135 + 78 * 5 + 36, 365, 'ill', 's') + T(400, 510, 'days pass before any sign shows', 's')
put(U1, 'term.18', b)
b = rect(-10, 330, 820, 290, '#7fc4e8', 0) + rect(480, 290, 330, 60, '#a9794a', 4) + house(560, 290, 70, 60, '#f2d9a8') + house(660, 290, 70, 80, '#f2c9a8')
b += path('M60,400 L120,460 L300,460 L360,400Z', '#8c5a2b') + rect(150, 350, 150, 50, '#fffdf5', 4) + rect(190, 310, 60, 40, '#fffdf5', 4) + thin(220, 310, 220, 230) + poly([(220, 230), (275, 245), (220, 262)], YEL)
b += thin(210, 460, 210, 530, INK, 5) + path('M180,530 Q210,550 240,530', 'none') + T(220, 210, 'yellow flag', 's') + T(220, 580, 'waits outside the harbour', 's') + T(680, 270, 'harbour', 's')
put(U1, 'term.21', title('Quarantine: wait before landing') + b)
b = title('Public health keeps a village well') + ground(430, '#9ccc6f') + house(80, 430, 90, 70, '#f2d9a8') + house(200, 430, 90, 70, '#f2c9a8')
b += rect(340, 360, 140, 70, '#fffdf5', 4) + poly([(325, 360), (410, 310), (495, 360)], '#5aa469') + thin(410, 330, 410, 355, '#2f9a45', 6) + thin(398, 342, 422, 342, '#2f9a45', 6) + T(410, 460, 'clinic', 's')
b += rect(590, 230, 110, 70, BLUE, 12) + thin(610, 300, 600, 430, INK, 8) + thin(680, 300, 690, 430, INK, 8) + T(645, 275, 'water', 's').replace('class="s"', 'class="s"') + T(645, 460, 'clean water tank', 's')
b += path('M30,520 L770,520 L770,550 L30,550Z', '#9fb0c4') + ''.join(thin(40 + k * 90, 535, 100 + k * 90, 535, '#6a86a8', 4) for k in range(8)) + T(400, 590, 'covered drains', 's')
put(U1, 'term.26', b)
b = title('Testing the wastewater') + ground(400) + rect(40, 430, 460, 80, '#8f8f98', 0) + path('M40,470 L500,470 L500,510 L40,510Z', '#7a6a4a') + rect(120, 400, 80, 14, '#555a66', 2)
b += ''.join(thin(130 + k * 20, 402, 130 + k * 20, 412, '#2a2f45', 3) for k in range(4)) + T(270, 560, 'drain under the street', 's')
b += sc(path('M-24,-110 L24,-110 L24,70 A24,24 0 0 1 -24,70Z', '#eaf6ff') + rect(-24, -20, 48, 90, '#b99b52', 0) + rect(-30, -122, 60, 18, '#fffdf5', 4), 640, 300, 1.4) + T(640, 460, 'test tube', 's') + arrow(300, 400, 580, 330)
put(U1, 'term.29', b)
put(U1, 'term.30', title('A toxin: poison made by a living being') + coccus(250, 320, 80, '#b6d77a') + ''.join(circ(400 + k * 40, 300 + (k % 2) * 60, 10, PURP) for k in range(4)) + arrow(340, 320, 390, 320) + drop(640, 330, 3.2, PURP) + T(250, 440, 'bacterium', 's') + T(640, 470, 'toxin', 's'))
b = title('Biosafety levels 1 to 4')
for k in range(4):
    r = 190 - k * 42; b += f'<circle cx="400" cy="320" r="{r}" fill="{["#fdf3d0", "#fbe08a", "#f7a768", "#e8593b"][k]}" stroke="{INK}" stroke-width="5"/>'
b += rect(360, 280, 80, 80, '#f2d9a8', 4) + poly([(350, 280), (400, 245), (450, 280)], '#c0583b') + T(400, 590, 'four rings of protection', 's')
put(U1, 'term.32', b)
put(U1, 'term.33', title('A variant: one spike changed') + virus(210, 320, 80) + virus(590, 320, 80, odd=2) + T(210, 480, 'earlier form', 's') + T(590, 480, 'variant', 's') + T(400, 570, 'a small change in the genetic code', 's'))
tunnel = 'M300,200 L300,330 Q300,400 380,400 L600,400 Q640,400 640,450 L640,500'
b = title('Ants shield the nest') + rect(-10, 200, 820, 420, '#b88a5a', 0) + rect(-10, 120, 820, 80, '#9ccc6f', 0)
b += f'<path d="{tunnel}" fill="none" stroke="#6b4a2f" stroke-width="70" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="640" cy="520" rx="80" ry="45" fill="#6b4a2f"/>'
for x in (400, 560): b += sc(ant('#3a2418', '#3a2418', '#3a2418'), x, 400, .34) + el(x - 66, 392, 14, 8, '#fffdf5')
b += T(400, 100, 'nurses carry the young deeper in', 's') + T(400, 585, 'away from the entrance', 's')
put(U1, 'term.34', b)
b = title('Excess deaths') + axes(100, 480, 740, 110, '', 'deaths') + rect(220, 270, 120, 210, '#8fc1e8', 4) + rect(440, 190, 120, 290, RED, 4) + f'<rect x="440" y="270" width="120" height="3" fill="{INK}"/>' + thin(600, 190, 600, 270, INK, 5) + T(630, 240, 'the gap', 's', 'start') + T(280, 515, 'expected', 's') + T(500, 515, 'counted', 's')
put(U1, 'term.37', b)
put(U1, 'term.39', title('Smallpox: ended worldwide') + cal(220, 110, 360, 340, '1975') + tick(400, 300, 3.2) + T(400, 500, 'last natural case of the worse form', 's') + T(400, 530, 'of the disease', 's'))
b = title('Cholera spreads in dirty water') + path('M250,200 Q150,230 160,360 Q170,500 400,500 Q630,500 640,360 Q650,230 550,200Z', '#c07a4a') + rect(250, 160, 300, 56, '#c07a4a', 14) + path('M200,260 Q400,290 600,260 L610,360 Q600,480 400,480 Q200,480 190,360Z', '#8fc9ee')
for x, y, r in ((300, 340, 20), (400, 400, 70), (500, 330, -30), (470, 430, 10), (340, 430, -40)): b += rod(x, y, r, 1.2, '#7a9a3a')
put(U1, 'term.40', b + T(400, 560, 'bacteria in the water', 's'))
b = title('Evolution: germs change over generations')
for k in range(5): b += virus(110 + k * 145, 300, 38, ['#f4a6b8', '#f4b68c', '#f6d46a', '#b6d77a', '#8fc9ee'][k], 8 + k * 2)
b += arrow(80, 440, 720, 440) + T(400, 500, 'many generations', 's')
put(U1, 'term.42', b)
b = title('Genetic code: a long list of instructions') + thin(80, 300, 720, 300, INK, 5) + ''.join(circ(110 + k * 64, 300, 24, ['#f4a6b8', '#8fc9ee', '#f6d46a', '#b6d77a'][(k * 5) % 4] if k != 6 else RED) for k in range(11)) + thin(110 + 6 * 64, 360, 110 + 6 * 64, 400, INK, 3) + T(110 + 6 * 64, 440, 'one bead changed', 's')
put(U1, 'term.43', b)
# doubling tree
b = title('Doubling: 1, 2, 4, 8, 16, 32')
for r in range(6):
    n = 2 ** r; y = 110 + r * 78; xs = [70 + (k + .5) * 440 / n for k in range(n)]
    for x in xs: b += circ(x, y, 14 if n < 32 else 8, RED if r else '#8f3a2a')
    if r:
        pn = 2 ** (r - 1)
        for k in range(n): b += thin(70 + (k // 2 + .5) * 440 / pn, y - 78 + 14, xs[k], y - 14, INK, 2)
    b += T(550, y + 8, str(n), 't', 'start')
for k in range(8):
    x, y = 640 + (k % 4) * 36, 130 + (k // 4) * 36
    b += rect(x, y, 34, 34, '#d9b678' if (k + k // 4) % 2 else '#f7e9c8', 0) + ''.join(dot(x + 9 + (i % 4) * 5.5, y + 9 + (i // 4) * 7, 2, INK) for i in range(2 ** k) if k < 5)
b += T(712, 230, 'rice grains', 's') + T(712, 256, 'double too', 's')
put(U1, 'expl.1', b)

b = title('Tally sheet: S, N, R each round') + rect(130, 90, 540, 440, '#ffffff', 10)
for k, (l, c) in enumerate((('S', SKY), ('N', '#f6d46a'), ('R', '#b6d77a'))): b += rect(210 + k * 150, 115, 120, 60, c, 8) + T(270 + k * 150, 158, l, 't')
for r in range(5):
    y = 200 + r * 64; b += T(180, y + 38, str(r + 1), 't') + ''.join(f'<rect x="{210 + k * 150}" y="{y}" width="120" height="52" rx="6" fill="#fffdf5" stroke="{GREY}" stroke-width="2"/>' for k in range(3))
    b += ''.join(thin(228 + k * 150 + j * 18, y + 12, 228 + k * 150 + j * 18, y + 40, INK, 3) for k, n in enumerate((max(8 - 2 * r, 1), (r + 1) * 2 if r < 3 else 8 - r, r * 2)) for j in range(min(n, 5)))
put(U1, 'setup.e1.2', b)
pts = [(100 + k * 75, 470 - h) for k, h in enumerate((20, 70, 150, 250, 300, 240, 150, 70, 20))]
put(U1, 'setup.e1.3', title('New cases in each round: a hill') + axes(100, 470, 760, 110, '', 'new cases') + T(430, 548, 'rounds', 's') + f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>' + ''.join(circ(x, y, 10, RED) for x, y in pts) + ''.join(T(x, 500, str(k + 1), 's') for k, (x, y) in enumerate(pts)))
def net(edges, pts, red):
    return ''.join(thin(*pts[a], *pts[c], INK, 3) for a, c in edges) + ''.join(circ(x, y, 14, RED if k in red else '#8fc1e8') for k, (x, y) in enumerate(pts))
gp = [(70 + (k % 4) * 80, 190 + (k // 4) * 80) for k in range(16)]
ge = [(k, k + 1) for k in range(16) if k % 4 < 3] + [(k, k + 4) for k in range(12)]
hp = [(140, 330), (140 + 10, 200), (330, 300)] + [(50, 190), (110, 150), (190, 170), (230, 240), (240, 380), (320, 440), (390, 360), (370, 220), (60, 400), (120, 450), (200, 460), (390, 440)]
he = [(0, k) for k in (1, 3, 4, 5, 6, 7, 8, 9)] + [(2, k) for k in (1, 6, 7, 8, 9, 10, 11, 12, 13, 14)] + [(0, 2)]
put(U1, 'expl.5', title('The same germ, two kinds of network') + net(ge, gp, {0, 1, 4, 5}) + T(200, 545, 'even net: slow spread', 's') + thin(400, 100, 400, 560, GREY, 2) + net(he, [(410 + x * .85, y) for x, y in hp], {0, 1, 3, 4, 5, 6, 7, 8, 9}) + T(600, 545, 'a few big hubs: fast', 's') + T(200, 120, 'infection in red', 's'))

# ================= medicines and poisons (L5) =================
U2 = 'sci.health.medicines-and-poisons.L5'
def bottle(x, y, s=1, f='#4aa3df', lab='#fffdf5'): return sc(rect(-12, -100, 24, 34, '#d94a3a', 4) + path('M-12,-66 L12,-66 L12,-52 Q40,-40 40,-10 L40,60 Q40,70 30,70 L-30,70 Q-40,70 -40,60 L-40,-10 Q-40,-40 -12,-52Z', f) + rect(-30, -10, 60, 50, lab, 4), x, y, s)
def warn(x, y, s=1): return sc(poly([(0, -30), (30, 24), (-30, 24)], YEL) + T(0, 18, '!', 't'), x, y, s)
put(U2, 'term.1', title('Poison: kept out of reach') + rect(60, 270, 360, 20, '#8c5a2b', 4) + bottle(200, 182, 1.1) + warn(200, 180, .9) + poly([(90, 290), (130, 290), (90, 340)], '#8c5a2b') + poly([(350, 290), (390, 290), (390, 340)], '#8c5a2b') + T(240, 450, 'a high shelf, with a warning mark', 's') + T(600, 220, 'cleaning liquid', 's') + arrow(540, 230, 290, 200))
def salt(x, y): return path(f'M{x-60},{y} Q{x-30},{y-60} {x},{y-70} Q{x+30},{y-60} {x+60},{y}Z', '#ffffff') + ''.join(dot(x + dx, y - dy, 3, GREY) for dx, dy in ((-20, 15), (10, 30), (25, 12), (-5, 45)))
def leaf(x, y, s=1, f='#5fae4a'): return sc(path('M-60,0 Q0,-80 60,0 Q0,80 -60,0Z', f) + thin(-60, 0, 60, 0, INK, 3), x, y, s, -25)
put(U2, 'term.2', title('Everything is made of chemicals') + drop(160, 290, 3) + salt(400, 330) + leaf(640, 300, 1.4) + ''.join(T(x, 440, n, 's') + T(x, 470, 'a chemical', 's') for x, n in ((160, 'water'), (400, 'salt'), (640, 'leaf'))))
mush = sc(path('M-70,0 Q-70,-80 0,-80 Q70,-80 70,0Z', RED) + rect(-18, 0, 36, 70, '#f2e6c8', 8) + ''.join(circ(dx, dy, 9, '#ffffff') for dx, dy in ((-35, -30), (10, -52), (35, -20))), 150, 300, 1.2)
honey = sc(rect(-60, -50, 120, 120, '#e9a21b', 18) + rect(-68, -70, 136, 28, '#8c5a2b', 8) + rect(-40, -10, 80, 50, '#fffdf5', 4) + T(0, 28, 'honey', 's'), 400, 300, 1.1)
willow = f'<path d="M520,420 Q600,300 700,260" fill="none" stroke="#8c5a2b" stroke-width="10" stroke-linecap="round"/>' + ''.join(leaf(560 + k * 28, 360 - k * 28 + (k % 2) * 40, .45, '#8cc063') for k in range(5))
put(U2, 'term.3', title('Natural things, many effects') + mush + honey + willow + T(150, 440, 'mushroom', 's') + T(400, 440, 'honey', 's') + T(610, 460, 'willow', 's'))
b = title('A factory makes tablets') + rect(60, 250, 300, 180, '#b9c0cc') + poly([(60, 250), (140, 190), (140, 250)], '#b9c0cc') + poly([(140, 250), (220, 190), (220, 250)], '#b9c0cc') + rect(280, 130, 50, 120, '#9aa3b8') + rect(80, 300, 60, 50, SKY, 4) + rect(170, 300, 60, 50, SKY, 4)
b += f'<path d="M270,200 Q300,150 330,170 Q360,110 400,150" fill="none" stroke="{GREY}" stroke-width="14" stroke-linecap="round" opacity=".6"/>' + rect(360, 380, 400, 30, '#555a66', 14) + ''.join(circ(380 + k * 60, 425, 12, GREY) for k in range(7))
b += ''.join(el(440 + k * 90, 364, 24, 14, '#ffffff') + thin(440 + k * 90 - 20, 364, 440 + k * 90 + 20, 364, GREY, 2) for k in range(4)) + T(560, 480, 'tablets leave on a belt', 's')
put(U2, 'term.4', b)
put(U2, 'term.5', title('A bacterium makes a toxin') + rod(250, 320, 0, 4, '#b6d77a') + ''.join(circ(420 + k * 50, 290 + (k % 2) * 70, 11, PURP) for k in range(5)) + arrow(370, 320, 410, 320).replace('x2="410"', 'x2="400"') + T(250, 420, 'bacterium', 's') + T(540, 420, 'toxin: a poison', 's') + T(540, 450, 'made by a living being', 's'))
b = title('Screening: 96 wells, a few light up') + rect(110, 100, 580, 410, '#d8e0ee', 20)
for r in range(8):
    for c in range(12): b += circ(160 + c * 44, 150 + r * 46, 16, YEL if (r, c) in ((1, 3), (4, 9), (6, 5)) else '#eaf6ff')
put(U2, 'term.7', b + T(400, 560, 'most wells show nothing', 's'))
b = title('Mould grows on bread') + path('M100,470 L100,300 Q70,270 90,235 Q120,195 180,220 Q250,185 320,220 Q380,195 410,235 Q430,270 400,300 L400,470Z', '#c98a4a') + path('M122,450 L122,305 Q98,280 112,255 Q135,225 182,243 Q250,210 318,243 Q365,225 388,255 Q402,280 378,305 L378,450Z', '#f7e4b5')
b += ''.join(circ(200 + dx, 340 + dy, r, '#7d9a6e') for dx, dy, r in ((0, 0, 28), (30, -10, 22), (-25, 20, 20), (40, 30, 15))) + magn(520, 260, 120)
b += ''.join(thin(520 + dx, 260 + dy, 520 + dx * 1.5, 260 + dy * 1.5, '#5a7a4e', 6) + circ(520 + dx * 1.6, 260 + dy * 1.6, 9, '#7d9a6e') for dx, dy in ((0, -50), (45, -20), (50, 25), (0, 50), (-50, 30), (-50, -25)))
put(U2, 'term.12', b + circ(520, 260, 40, '#7d9a6e') + T(250, 520, 'a patch of mould on bread', 's') + T(560, 440, 'a microbe', 's'))
b = title('Microbes in one drop of water') + drop(140, 300, 4) + arrow(240, 300, 330, 300) + f'<circle cx="560" cy="310" r="190" fill="#e8f6ff" stroke="{INK}" stroke-width="8"/>'
for x, y, r in ((480, 250, 20), (620, 270, -35), (520, 400, 60), (640, 380, 5), (570, 320, 90)): b += rod(x, y, r, 1.6)
b += ''.join(coccus(x, y, 17) for x, y in ((470, 340), (600, 220), (680, 330), (540, 460), (520, 190)))
put(U2, 'term.13', b + T(140, 470, 'a drop', 's') + T(560, 560, 'rods and rounds, magnified', 's'))
b = title('Antibiotics do not work on viruses') + cellb(300, 330, 250, 160, '#cfe8a8') + virus(330, 168, 34) + arrow(330, 215, 330, 250) + T(300, 420, 'cell', 's')
b += sc(rect(-60, -24, 120, 48, '#ffffff', 24) + path('M0,-24 L0,24 L36,24 Q60,24 60,0 Q60,-24 36,-24Z', ORG), 650, 290, 1.1) + cross(650, 290, 2.6) + T(650, 390, 'antibiotic', 's') + T(650, 420, 'no effect', 's') + T(330, 90, 'virus enters', 's') 
put(U2, 'term.14', b.replace('T(330, 90', 'T(500, 150'))
b = title('A mould stops bacteria growing') + dish(400, 310, 220) + circ(400, 310, 195, '#f7e4a8') + circ(400, 310, 110, '#fdf3d0') + circ(400, 310, 55, '#7d9a6e') + ''.join(dot(400 + (110 + 30 + (k % 3) * 22) * math.cos(k * .6), 310 + (110 + 30 + (k % 3) * 22) * math.sin(k * .6), 5, '#c9a64a') for k in range(0, 40) if 140 < 140 + (k % 3) * 22 + 0)
put(U2, 'term.16', b + T(400, 305, 'mould', 's') + T(400, 440, 'clear ring', 's') + T(400, 580, 'where bacteria cannot grow', 's'))
b = title('Resistant: one survives the medicine')
for k in range(14):
    x, y = 90 + (k % 7) * 100, 170 + (k // 7) * 90; b += rod(x, y, (k * 40) % 90 - 30, 1.1, '#dfe8d0') + cross(x, y, .8)
b += rod(400, 430, 0, 2.4, '#3a5a2a') + T(400, 510, 'one resistant bacterium lives on', 's') + T(400, 335, 'the medicine kills the pale ones', 's')
put(U2, 'term.17', b)
b = title('Mutation: one small change in the genes') + ''.join(rect(60 + k * 56, 260, 50, 80, ['#f4a6b8', '#8fc9ee', '#f6d46a', '#b6d77a'][(k * 7) % 4], 6) for k in range(12) if k != 5) + rect(60 + 5 * 56, 260, 50, 80, RED, 6) + arrow(341, 420, 341, 360) + T(341, 460, 'changed spot', 's')
put(U2, 'term.19', b)
b = title('Colonies: each spot grew from one bacterium') + dish(400, 310, 220)
for k in range(34):
    a = k * 2.399; rr = 25 + 165 * math.sqrt(k / 34); b += circ(400 + rr * math.cos(a), 310 + rr * math.sin(a), 8 + (k * 7) % 9, '#f2c96a')
put(U2, 'term.21', b)
b = title('A plasmid passes to a neighbour') + rod(180, 320, 0, 3.6, '#b6d77a') + rod(620, 320, 0, 3.6, '#b6d77a') + f'<rect x="270" y="312" width="260" height="16" fill="#dfe8d0" stroke="{INK}" stroke-width="4"/>'
b += f'<circle cx="170" cy="325" r="30" fill="none" stroke="{RED}" stroke-width="9"/><circle cx="400" cy="320" r="15" fill="none" stroke="{RED}" stroke-width="7"/><circle cx="620" cy="325" r="30" fill="none" stroke="{RED}" stroke-width="9" stroke-dasharray="14 8"/>' + arrow(330, 262, 470, 262) + T(180, 460, 'bacterium', 's') + T(620, 460, 'neighbour', 's') + T(400, 500, 'small ring of genes (plasmid)', 's')
put(U2, 'term.22', b)
b = title('A virus lands on a bacterium') + rod(400, 480, 0, 6, '#b6d77a') + poly([(370, 150), (430, 150), (455, 195), (430, 240), (370, 240), (345, 195)], '#8fc9ee') + rect(388, 240, 24, 100, '#b9c0cc', 4)
b += ''.join(thin(400, 340, 400 + d * 70, 418, INK, 5) for d in (-1, -.5, .5, 1)) + T(400, 100, 'bacteriophage', 's') + T(400, 580, 'a virus that infects bacteria', 's')
put(U2, 'term.24', b)
b = title('Proteins: carry, build, mend') + cellb(400, 310, 300, 200, '#cfe8a8', False)
b += sc(poly([(-40, -30), (30, -40), (50, 30), (-30, 40)], BLUE), 250, 290, 1.5) + circ(430, 260, 55, ORG) + sc(path('M0,0 Q60,-40 90,20 Q50,70 0,50Z', PURP), 480, 320, 1.3)
b += T(250, 400, 'carry', 's') + T(430, 345, 'build', 's') + T(560, 440, 'mend', 's')
put(U2, 'term.25', b)
b = title('A protein key fits a gate') + rect(80, 340, 640, 190, '#f4a6b8', 40) + ''.join(thin(100 + k * 30, 380, 100 + k * 30, 510, '#e07a98', 3) for k in range(20)) + rect(340, 305, 40, 70, '#8f8f98', 4) + rect(420, 305, 40, 70, '#8f8f98', 4)
b += path('M385,250 L415,250 L415,330 L385,330Z', BLUE) + path('M350,220 L450,220 L450,255 L350,255Z', BLUE) + T(400, 190, 'key-shaped protein', 's') + T(400, 570, 'gate in the muscle cell', 's')
put(U2, 'term.26', b)
b = title('Poison builds up along a food chain')
for k, (w, h, n, lab) in enumerate(((80, 80, 2, 'plankton'), (120, 120, 6, 'small fish'), (160, 160, 14, 'big fish'), (200, 200, 30, 'bird'))):
    x = 40 + (0 if k == 0 else (80 + 120 + 160 if k == 3 else (80 + 120 if k == 2 else 80))) + k * 40; y = 460 - h
    b += rect(x, y, w, h, SKY, 8) + ''.join(dot(x + 12 + (j % max(int((w - 14) // 16), 1)) * 16, y + 14 + (j // max(int((w - 14) // 16), 1)) * 16, 5, RED) for j in range(n)) + T(x + w / 2, 495, lab, 's')
put(U2, 'term.33', b)
b = title('Arsenic: hidden in well water') + rect(-10, 250, 820, 360, '#c9b17a', 0) + rect(-10, 460, 820, 150, '#8fc9ee', 0) + thin(0, 460, 800, 460, INK, 3) + rect(310, 250, 30, 215, '#8f8f98', 0)
b += rect(290, 180, 70, 70, '#5a6a8a', 6) + thin(295, 195, 235, 140, INK, 9) + circ(232, 138, 12, '#5a6a8a') + rect(360, 215, 50, 14, '#5a6a8a', 4)
b += ''.join(circ(x, y, 10, RED) for x, y in ((150, 530), (260, 560), (520, 510), (660, 560))) + T(120, 450, 'water underground', 's') + arrow(600, 400, 530, 495) + T(640, 385, 'arsenic', 's') + T(400, 592, 'no colour, smell or taste', 's')
put(U2, 'term.36', b)
b = ''.join(circ(30 + k * 71 % 760, 40 + (k * 53) % 200, 2.4, '#fff6e0') for k in range(28)) + title('An industrial disaster').replace('class="t"', 'class="t" fill="#fff6e0"') + circ(660, 130, 40, '#fff6e0') + circ(678, 120, 36, '#27305a')
b += rect(-10, 480, 820, 130, '#1a2040', 0) + rect(40, 330, 150, 150, '#555a66') + rect(150, 220, 36, 110, '#6b6f7e') + rect(70, 360, 30, 30, '#f6d46a', 3) + rect(115, 360, 30, 30, '#f6d46a', 3)
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6}" fill="#8f8f98" stroke="{INK}" stroke-width="4"/>' for x, y, r in ((200, 190, 40), (290, 170, 55), (400, 200, 60), (520, 190, 55), (620, 230, 50)))
for x, w, h in ((300, 90, 70), (430, 100, 90), (570, 90, 70), (690, 80, 60)): b += rect(x, 480 - h, w, h, '#3a4270', 4) + rect(x + 15, 480 - h + 14, 20, 20, '#8fa0d8', 2) + poly([(x - 6, 480 - h), (x + w / 2, 480 - h - 28), (x + w + 6, 480 - h)], '#2a2f55')
put(U2, 'term.40', b + T(400, 560, 'a cloud drifts over a sleeping town', 's').replace('class="s"', 'class="s" fill="#fff6e0"'), '#27305a')

b = title('Evidence: counts in a notebook') + rect(100, 100, 340, 420, '#ffffff', 10) + ''.join(thin(130, 160 + k * 44, 410, 160 + k * 44, '#c9d2e0', 2) for k in range(8))
for r in range(5): b += ''.join(thin(140 + j * 16, 120 + r * 44 + 8, 140 + j * 16, 120 + r * 44 + 36, INK, 3) for j in range(2 + (r * 2) % 5)) + T(380, 150 + r * 44, str(2 + (r * 2) % 5), 's')
put(U2, 'term.43', b + magn(590, 290, 90) + T(590, 280, '12', 't') + T(590, 330, 'cases', 's').replace('class="s"', 'class="s" font-size="17"') + T(590, 470, 'look closely at the counts', 's'))
glass = path('M260,150 L540,150 L500,500 Q500,520 480,520 L320,520 Q300,520 300,500Z', '#e8f6ff') + path('M276,270 L524,270 L500,500 Q500,520 480,520 L320,520 Q300,520 300,500Z', '#8fc9ee') + thin(250, 270, 550, 270, RED, 5)
put(U2, 'term.44', title('Safety limit: no more than this') + glass + T(400, 255, 'limit: 10 \u00b5g in each litre', 's') + T(400, 570, 'for arsenic in drinking water', 's'))
b = title('From a spoon of soil to the very small') + sc(path('M-50,0 Q-50,-40 0,-40 Q50,-40 50,0 Q50,40 0,40 Q-50,40 -50,0Z', '#e8d9b0') + thin(50, 0, 140, 0, INK, 12) + path('M-40,-30 Q0,-90 40,-30Z', '#8c5a2b'), 90, 300, 1.2) + T(110, 420, 'a spoon of soil', 's')
b += arrow(200, 300, 250, 300) + f'<circle cx="360" cy="300" r="105" fill="#e8f6ff" stroke="{INK}" stroke-width="6"/>' + ''.join(rod(x, y, r, 1.0) for x, y, r in ((320, 260, 20), (400, 270, -30), (340, 340, 60))) + coccus(405, 340, 14) + coccus(300, 310, 12) + T(360, 450, 'bacteria', 's')
b += arrow(480, 300, 530, 300) + rod(640, 300, 0, 3.4, '#b6d77a') + virus(690, 210, 14, PINK, 8) + T(640, 440, 'a virus is much smaller', 's') + T(640, 470, 'than a bacterium', 's')
put(U2, 'expl.5', b)
def dishdots(x, y, n1, n2, c1, c2, seed):
    b = dish(x, y, 105)
    for k in range(n1 + n2):
        a = k * 2.399 + seed; rr = 78 * math.sqrt((k + .5) / (n1 + n2)); b += circ(x + rr * math.cos(a), y + rr * math.sin(a), 8, c1 if (k * 5 + seed * 3) % (n1 + n2) < n1 else c2)
    return b
b = title('Resistance spreads when medicine removes others')
b += dishdots(140, 280, 20, 4, '#8fc9ee', ORG, 1) + dishdots(400, 280, 4, 4, '#8fc9ee', ORG, 2) + dishdots(660, 280, 0, 24, '#8fc9ee', ORG, 3)
b += arrow(255, 280, 285, 280) + arrow(515, 280, 545, 280) + T(140, 430, 'before: a few orange', 's') + T(400, 430, 'medicine: most blue die', 's') + T(660, 430, 'later: orange fills it', 's')
put(U2, 'expl.7', b)
b = title('Test each cup on its own plate')
for k, l in enumerate('ABCD'):
    x = 110 + k * 190
    b += el(x, 390, 80, 30, '#ffffff') + path(f'M{x-60},385 Q{x-30},365 {x},385 Q{x+30},405 {x+60},385 Q{x+30},410 {x},420 Q{x-30},410 {x-60},385Z', '#e9f0ff') + path(f'M{x-30},200 L{x+30},200 L{x+22},290 L{x-22},290Z', '#b99b52') + T(x, 270, l, 't') + T(x, 470, 'plate ' + l, 's')
put(U2, 'setup.e1.1', b)

# ================= sleep (L5) =================
U3 = 'sci.health.sleep.L5'
def wl(pts, col=INK, w=6): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sun(x, y, r=34): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 22), y + math.sin(a) * (r + 22), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def moon(x, y, r=34): return path(f'M{x},{y-r} A{r},{r} 0 1 0 {x},{y+r} A{r*.65},{r} 0 1 1 {x},{y-r}Z', '#f7f1c8')
b = title('Rhythms repeat again and again')
b += sc(el(0, 0, 80, 24, '#d9b678') + rect(-80, 0, 160, 80, '#c0583b', 0) + el(0, 80, 80, 24, '#c0583b') + thin(-90, -90, -20, -20, INK, 8) + thin(90, -90, 20, -20, INK, 8), 140, 250) + ''.join(dot(60 + k * 40, 430, 8) for k in range(5)) + T(140, 520, 'drum beat', 's')
b += wl([(300 + i, 300 + 40 * math.sin(i / 25)) for i in range(0, 200, 4)], BLUE, 8) + thin(300, 410, 500, 410, GREY, 2) + T(400, 520, 'tide', 's') + thin(300, 250, 500, 250, GREY, 2)
b += wl([(560, 330), (600, 330), (615, 290), (630, 380), (650, 250), (670, 340), (690, 330), (740, 330)], RED, 7) + T(650, 520, 'heartbeat', 's')
put(U3, 'term.0', b)
put(U3, 'term.1', title('Body temperature: a 24-hour rhythm') + axes(100, 470, 760, 110, '', 'warmer') + wl([(110 + h / 24 * 630, 290 - 130 * math.cos(2 * math.pi * (h - 11) / 24)) for h in range(0, 25)], RED, 8) + ''.join(T(110 + k * 157, 505, l, 's') for k, l in enumerate(('6 am', 'noon', '6 pm', 'midnight', '6 am'))) + T(400, 150, 'warmest: late afternoon', 's') + T(670, 330, 'coolest:', 's') + T(670, 356, 'before dawn', 's'))

def helix(hl, x0=80, x1=720, y=300, amp=90):
    b = ''; n = 64
    s1 = [(x0 + (x1 - x0) * k / n, y + amp * math.sin(k / 5)) for k in range(n + 1)]; s2 = [(x, 2 * y - yy) for x, yy in s1]
    for k in range(1, n, 2): b += thin(s1[k][0], s1[k][1], s2[k][0], s2[k][1], '#8f8f98', 5)
    b += wl(s1, BLUE, 8) + wl(s2, PINK, 8)
    lo, hi = hl
    b += wl(s1[lo:hi], ORG, 12) + wl(s2[lo:hi], ORG, 12) + ''.join(thin(s1[k][0], s1[k][1], s2[k][0], s2[k][1], ORG, 7) for k in range(lo + 1, hi, 2))
    return b
put(U3, 'term.4', title('DNA: a twisted ladder') + helix((26, 40)) + T(400, 530, 'one short stretch is coloured', 's'))
put(U3, 'term.5', title('A gene: a stretch of DNA') + helix((26, 40)) + T(400, 530, 'gene', 't') + arrow(400, 495, 400, 470).replace('y2="470"', 'y2="450"'))
b = title('A protein: a chain folded into a shape')
pp = [(400 + 220 * math.cos(t) * (1 + .25 * math.sin(3 * t)), 320 + 140 * math.sin(2 * t + .5) * (1 + .2 * math.cos(5 * t))) for t in [k * 6.28 * 1.0 / 30 for k in range(31)]]
b += wl(pp, '#8f8f98', 4) + ''.join(circ(x, y, 15, ['#f4a6b8', '#8fc9ee', '#f6d46a', '#b6d77a'][k % 4]) for k, (x, y) in enumerate(pp))
put(U3, 'term.6', b + T(400, 560, 'beads on a chain, folded into one shape', 's'))
b = title('A neuron: a nerve cell') + ''.join(thin(210, 300, x, y, '#6b4a9a', 8) for x, y in ((90, 200), (80, 300), (100, 400), (130, 150), (130, 450))) + thin(250, 300, 650, 300, '#6b4a9a', 10) + ''.join(thin(650, 300, x, y, '#6b4a9a', 6) + circ(x, y, 10, PURP) for x, y in ((730, 230), (740, 300), (730, 370)))
b += el(230, 300, 62, 52, '#b79ae0') + circ(230, 300, 20, '#6b4a9a') + T(120, 500, 'branches', 's') + T(230, 400, 'cell body', 's') + T(500, 260, 'long tail', 's')
put(U3, 'term.7', b)
b = title('The SCN: a tiny master clock') + el(400, 290, 250, 150, '#f4b6c6') + ''.join(f'<path d="{d}" fill="none" stroke="#d68aa0" stroke-width="6" stroke-linecap="round"/>' for d in ('M230,220 Q300,150 380,210 Q450,150 540,220', 'M200,300 Q290,250 360,310 Q440,260 520,320 Q580,280 610,300', 'M260,370 Q330,330 400,380 Q470,340 530,380')) + el(560, 440, 70, 40, '#e9a0b8') + rect(430, 420, 50, 100, '#e9a0b8', 10)
b += circ(250, 372, 14, YEL) + thin(150, 420, 250, 440, '#8f8f98', 10) + thin(250, 440, 190, 480, '#8f8f98', 10) + thin(150, 480, 230, 420, '#8f8f98', 10)
b += T(190, 345, 'SCN', 't').replace('190', '300') + T(130, 520, 'eye nerves', 's') + T(400, 575, 'a tiny spot above where the eye nerves cross', 's')
put(U3, 'term.8', b)
b = title('Melatonin: a hormone in the blood') + el(200, 220, 44, 34, '#c78a5a') + T(200, 150, 'tiny gland', 's') + f'<path d="M230,240 C330,330 400,380 520,360 L740,350" fill="none" stroke="{INK}" stroke-width="64" stroke-linecap="round"/><path d="M230,240 C330,330 400,380 520,360 L740,350" fill="none" stroke="#e8593b" stroke-width="52" stroke-linecap="round"/>'
b += ''.join(circ(x, y, 9, YEL) for x, y in ((300, 290), (360, 335), (430, 365), (500, 362), (580, 358), (660, 352))) + T(480, 470, 'dots of hormone travel in the blood', 's')
put(U3, 'term.9', b)
def eye():
    return path('M470,300 Q470,170 330,170 Q210,170 210,300 Q210,430 330,430 Q470,430 470,300Z', '#ffffff') + path('M215,230 Q150,300 215,370 Q245,300 215,230Z', '#cfe8f8') + el(240, 300, 18, 60, '#b7d5ee') + '<path d="M452,222 Q494,300 452,378" fill="none" stroke="#e8593b" stroke-width="16" stroke-linecap="round"/>' + thin(470, 300, 560, 300, '#f6d46a', 24)
put(U3, 'term.10', title('The eye: light lands on the retina') + eye() + T(560, 200, 'retina', 's') + arrow(540, 210, 480, 250) + T(250, 130, 'lens', 's') + arrow(250, 145, 245, 250) + T(640, 345, 'nerve to the brain', 's') + T(330, 480, 'the back layer is coloured', 's'))
b = title('The retina: rods and cones') + rect(60, 470, 680, 60, '#f4a6b8', 6) + T(400, 515, 'nerve cells behind', 's')
for k in range(9):
    x = 100 + k * 70
    if k % 3 == 1: b += path(f'M{x-18},470 L{x-6},340 Q{x},300 {x+6},340 L{x+18},470Z', ['#e8593b', '#7ab648', '#4aa3df'][(k // 3) % 3])
    else: b += rect(x - 9, 290, 18, 180, '#9aa3b8', 8)
b += T(100, 270, 'rod', 's') + T(170, 270, 'cone', 's') + T(400, 120, 'light comes in from above', 's') + ''.join(arrow(150 + k * 130, 150, 150 + k * 130, 220) for k in range(5))
put(U3, 'term.11', b)
put(U3, 'term.14', title('Melatonin rises at night') + axes(100, 470, 760, 110, '', 'melatonin') + wl([(110 + h / 12 * 630, 440 - 280 * math.sin(math.pi * (h - 1.5) / 9) ** 1.5 if 1.5 <= h <= 10.5 else 440) for h in [k * .25 for k in range(0, 49)]], PURP, 8) + ''.join(T(110 + k * 315, 505, l, 's') for k, l in enumerate(('6 pm', 'midnight', '6 am'))) + T(400, 150, 'high in the dark hours', 's'))
def bucket(x, y, fill, w=170, h=210):
    ft = y + h - h * fill; wd = w - 50 * (ft - y) / h
    return path(f'M{x-w/2},{y} L{x+w/2},{y} L{x+w/2-25},{y+h} L{x-w/2+25},{y+h}Z', '#ffffff') + f'<polygon points="{x-wd/2},{ft} {x+wd/2},{ft} {x+w/2-25},{y+h} {x-w/2+25},{y+h}" fill="#8fc9ee" stroke="{INK}" stroke-width="4"/>'
put(U3, 'term.16', title('Adenosine fills up while awake') + bucket(400, 270, .6) + ''.join(drop(x, y, .6, BLUE) for x, y in ((350, 170), (400, 200), (450, 160))) + sun(130, 160) + T(130, 250, 'awake', 's') + T(400, 540, 'sleep pressure builds hour by hour', 's'))
put(U3, 'term.17', title('Sleep pressure: fills by day, drains by night') + bucket(200, 250, .8) + sun(200, 150, 26) + T(200, 520, 'awake: fills', 's') + bucket(600, 250, .15) + moon(600, 150, 26) + T(600, 520, 'asleep: drains', 's') + arrow(320, 360, 480, 360))
b = title('Caffeine fits where adenosine should') + rect(60, 330, 680, 220, '#cfe8a8', 40) + path('M150,330 L150,290 L240,290 L240,330Z', '#8f8f98') + path('M340,330 L340,290 L400,290 L400,330Z', '#8f8f98') + rect(240, 290, 100, 50, '#cfe8a8', 0).replace('class="o"', 'stroke="none"')
b += path('M245,255 L335,255 L335,325 L245,325Z', ORG) + T(290, 215, 'caffeine', 's') + T(290, 240, 'sits in the lock', 's')
b += path('M520,200 L610,200 L640,245 L610,290 L520,290 L490,245Z', BLUE) + cross(565, 245, 2) + T(565, 160, 'adenosine', 's') + T(565, 185, 'cannot get in', 's') + T(400, 590, 'neuron surface', 's')
put(U3, 'term.18', b)
def lamp(x, y, s=1): return sc(thin(0, 0, 0, 200, INK, 10) + rect(-25, -30, 50, 36, '#fff6c0', 6) + path('M-40,-30 L40,-30 L0,-60Z', '#555a66'), x, y, s)
b = ''.join(circ(30 + k * 71 % 760, 30 + (k * 53) % 180, 2.4, '#fff6e0') for k in range(24)) + rect(-10, 330, 820, 140, '#2a4a7a', 0) + rect(-10, 470, 820, 150, '#6b6a8a', 0)
b += f'<circle cx="190" cy="230" r="150" fill="#fff6c0" opacity=".3"/>' + lamp(190, 200, 1.1) + title('Light pollution: lamps spill into the dark').replace('class="t"', 'class="t" fill="#fff6e0"') + T(500, 540, 'a dark beach, lit by a lamp', 's').replace('class="s"', 'class="s" fill="#fff6e0"')
put(U3, 'term.22', b, '#1a2040')
def turtle(x, y, s=1, rot=0):
    b = ''.join(el(dx, dy, 34, 14, '#6b8a4a', r) for dx, dy, r in ((-40, -50, -40), (40, -50, 40), (-40, 50, 40), (40, 50, -40))) + el(0, -80, 22, 26, '#6b8a4a') + el(0, 0, 60, 70, '#4a6a3a') + path('M-30,-30 L30,-30 L40,10 L0,40 L-40,10Z', '#6b8a4a')
    return sc(b, x, y, s, rot)
b = rect(-10, 380, 820, 240, '#e8d29a', 0) + rect(560, 0, 260, 620, '#8fc9ee', 0) + ''.join(path(f'M{540+k*8},{y} Q{600},{y-20} {680},{y} T{820},{y}', 'none') for k, y in enumerate((300, 380, 460, 540))) + title('A hatchling crawls to the sea') + moon(420, 120, 30) + turtle(300, 450, .9, 90) + arrow(380, 450, 520, 450) + T(200, 570, 'hatchling', 's') + T(690, 130, 'waves', 's')
put(U3, 'term.23', b)
b = title('Magnetism: a compass needle turns') + rect(80, 270, 150, 60, RED, 6) + rect(230, 270, 150, 60, BLUE, 6) + T(155, 312, 'N', 't') + T(305, 312, 'S', 't') + circ(580, 300, 120, '#ffffff') + sc(poly([(0, -90), (16, 0), (-16, 0)], RED) + poly([(0, 90), (16, 0), (-16, 0)], '#c9ced8') + circ(0, 0, 8, INK), 580, 300, 1, -80)
put(U3, 'term.35', b + T(300, 390, 'bar magnet', 's') + T(580, 460, 'compass needle', 's') + T(580, 490, 'turns to the magnet', 's'))
b = title('A gene clock: a loop of about 24 hours') + sun(60, 300, 26) + T(60, 360, 'day', 's') + moon(740, 300, 26) + T(740, 360, 'night', 's')
boxes = ((130, 150, 'gene on'), (430, 150, 'protein builds up'), (430, 380, 'protein turns gene off'), (130, 380, 'protein fades away'))
for x, y, l in boxes: b += rect(x, y, 240, 90, '#ffffff', 14) + T(x + 120, y + 53, l, 's')
b += arrow(375, 195, 425, 195) + arrow(550, 245, 550, 375) + arrow(425, 425, 375, 425) + arrow(250, 375, 250, 245)
put(U3, 'expl.3', b)
b = title('Memory: fewer syllables after a day awake')
for r, (n, lab) in enumerate(((1, 'after a day awake'), (5, 'after a night asleep'))):
    y = 230 + r * 170
    for k in range(10): b += rect(90 + k * 64, y, 56, 80, YEL if k < n else '#e9e4d0', 8)
    b += T(400, y + 125, lab, 's')
put(U3, 'expl.12', b + sun(48, 270, 18) + moon(48, 440, 20))
# ================= energy currency (L5) =================
U5 = 'sci.life-chemistry.energy-currency.L5'
def pline(d, col=INK, w=5): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def mito():
    return el(0, 0, 200, 120, '#f2a05a') + el(0, 0, 182, 102, '#fbd8a8') + pline('M-150,-20 Q-130,-80 -110,-20 Q-90,-80 -70,-20 Q-50,-80 -30,-20 Q-10,-80 10,-20 Q30,-80 50,-20 Q70,-80 90,-20 Q110,-80 130,-20 L150,-10', '#c0583b') + pline('M-150,30 Q-130,90 -110,30 Q-90,90 -70,30 Q-50,90 -30,30 Q-10,90 10,30 Q30,90 50,30 Q70,90 90,30 Q110,90 130,30', '#c0583b')
def pc(x, y, r=26, lab='P'): return circ(x, y, r, '#f6d46a') + T(x, y + 8, lab, 't') + thin(x + r * .25, y - r * .62, x + r * .7, y - r * .62, RED, 4)
def hexa(x, y, r, f): return poly([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 60)], f)
def pent(x, y, r, f): return poly([(x + r * math.cos(math.radians(a - 90)), y + r * math.sin(math.radians(a - 90))) for a in range(0, 360, 72)], f)
def atp(x, y, n=3, s=1):
    b = hexa(0, 0, 36, '#f4a6b8') + pent(66, -10, 32, '#f4a6b8') + thin(100, 0, 130, 12, INK, 5) + pent(160, 20, 32, '#8fc9ee')
    b += ''.join(thin(192 + k * 62, 22, 222 + k * 62, 22, INK, 5) for k in range(n)) + ''.join(pc(222 + k * 62, 22) for k in range(n))
    return sc(b, x, y, s)
put(U5, 'term.4', title('ATP: the energy carrier') + atp(80, 240, 3, 1.5) + T(135, 350, 'adenine', 's') + T(320, 350, 'ribose', 's') + T(506, 350, 'three phosphates', 's') + T(400, 480, 'adenosine triphosphate', 's'))
b = title('ATP: three phosphates hang from the sugar') + hexa(200, 160, 40, '#f4a6b8') + pent(275, 150, 36, '#f4a6b8') + thin(305, 170, 345, 195, INK, 5) + pent(380, 205, 38, '#8fc9ee') + thin(380, 243, 380, 290, INK, 5)
b += thin(380, 290, 380, 430, INK, 5) + ''.join(pc(380, 315 + k * 70, 30) for k in range(3)) + T(220, 235, 'adenine', 's') + T(560, 250, 'ribose sugar', 's') + T(560, 385, 'three phosphates', 's')
put(U5, 'term.5', b)
b = title('A phosphate group') + ''.join(thin(400, 300, x, y, INK, 6) for x, y in ((400, 190), (400, 410), (290, 300), (510, 300))) + ''.join(circ(x, y, 28, RED) + T(x, y + 8, 'O', 's') for x, y in ((400, 190), (400, 410), (290, 300), (510, 300))) + circ(400, 300, 62, '#f6d46a') + T(400, 322, 'P', 't').replace('class="t"', 'class="t" style="font-size:46px"')
put(U5, 'term.6', b + T(400, 520, '1 phosphorus + 4 oxygen: carries a minus charge', 's'))
b = title('Like charges push apart') + ''.join(circ(x, 300, 52, '#f6d46a') + thin(x - 20, 300, x + 20, 300, RED, 9) for x in (160, 400, 640)) + ''.join(arrow(*a) for a in ((275, 300, 225, 300), (285, 300, 335, 300), (515, 300, 465, 300), (525, 300, 575, 300)))
put(U5, 'term.7', b + T(400, 440, 'three phosphates crowd together, all minus', 's'))
b = title('ATP loses a phosphate and becomes ADP') + atp(40, 160, 3, 1.1) + T(110, 260, 'ATP', 't') + atp(40, 360, 2, 1.1) + T(110, 460, 'ADP', 't') + pc(560, 390, 30) + arrow(440, 390, 510, 390) + T(560, 460, 'a loose P', 's')
put(U5, 'term.8', b)
b = title('Recharging: ADP takes a phosphate back') + atp(60, 180, 2, .8) + T(130, 250, 'ADP', 't') + pc(380, 190, 28) + T(380, 245, 'P', 's') + arrow(430, 190, 480, 190) + atp(500, 180, 3, .75) + T(610, 250, 'ATP', 't')
b += el(400, 420, 130, 40, '#ffffff') + el(400, 410, 90, 24, '#f2d9a8') + ''.join(dot(360 + k * 20, 405 + (k % 2) * 8, 6, '#fffdf5') for k in range(5)) + arrow(400, 370, 400, 300) + T(400, 500, 'energy from food', 's')
put(U5, 'term.9', b)
def stall(x, c, lab): return rect(x - 90, 250, 180, 130, '#c0583b', 6).replace('#c0583b', '#f2d9a8') + poly([(x - 110, 250), (x - 70, 190), (x + 70, 190), (x + 110, 250)], c) + rect(x - 90, 330, 180, 20, '#8c5a2b', 2) + T(x, 450, lab, 's')
b = title('Currency: everyone accepts it') + stall(160, RED, 'tea stall') + stall(640, YEL, 'banana stall') + circ(400, 300, 44, '#f6d46a') + circ(400, 300, 28, '#f2b630') + arrow(340, 260, 260, 260) + arrow(460, 340, 540, 340)
put(U5, 'term.10', b + T(400, 390, 'a coin', 's'))
b = title('Glucose: a ring of six corners') + hexa(200, 300, 90, '#f6d46a') + circ(155, 222, 20, RED) + T(155, 230, 'O', 's') + T(200, 420, 'glucose', 's') + el(600, 360, 140, 40, '#ffffff') + path('M470,360 Q480,250 600,250 Q720,250 730,360Z', '#fffdf5') + ''.join(dot(520 + k * 28 + (k % 2) * 6, 330 - (k % 3) * 16, 5, '#e8e0c8') for k in range(7)) + T(600, 450, 'a plate of rice', 's')
put(U5, 'term.11', b)
b = title('Two small stores inside a muscle') + rect(60, 160, 680, 300, '#f4a6b8', 60) + ''.join(thin(90 + k * 28, 190, 90 + k * 28, 430, '#e07a98', 3) for k in range(23))
b += sc(path('M-50,10 Q-60,-40 0,-50 Q60,-40 50,10 Q40,50 0,50 Q-40,50 -50,10Z', '#e0a050') + circ(0, 5, 18, '#f6d46a'), 250, 310, 1.2) + sc(rect(-40, -45, 80, 90, '#c9ced8', 8) + rect(-44, -60, 88, 20, '#8f8f98', 6), 550, 310, 1.2) + T(250, 500, 'ATP: coin purse', 's') + T(550, 500, 'phosphocreatine: small tin', 's')
put(U5, 'term.12', b)
b = title('Fat: a dense store of energy') + drop(160, 320, 3.2, '#f2c040') + T(160, 450, 'oil', 's') + sc(el(0, 0, 60, 40, '#d9b678') + pline('M-40,-10 Q0,-25 40,-10', '#a9794a', 3), 400, 320, 1.3, 20) + T(400, 450, 'groundnut', 's')
b += sc(el(0, 0, 90, 24, '#e8e8e8') + thin(80, 0, 150, -50, INK, 12) , 640, 330) + el(630, 318, 56, 16, '#f6e08a') + T(640, 450, 'ghee spoon', 's')
put(U5, 'term.14', b)
b = title('Cellular respiration') + cellb(400, 310, 180, 130, '#cfe8a8', False) + sc(mito(), 400, 310, .5)
for k, l in enumerate(('glucose', 'oxygen')): b += arrow(60, 260 + k * 90, 215, 290 + k * 60) + T(110, 245 + k * 130, l, 's')
for k, l in enumerate(('carbon dioxide', 'water', 'ATP')): b += arrow(585, 270 + k * 50, 625, 235 + k * 100) + T(632, 242 + k * 100, l, 's', 'start')
put(U5, 'term.16', b)
def bagw(x, y, s=1): return sc(path('M-50,60 L-40,-20 L40,-20 L50,60Z', '#c0583b') + pline('M-25,-20 Q-25,-55 0,-55 Q25,-55 25,-20', INK, 8), x, y, s)
b = title('Energy: it makes things happen') + bagw(150, 300, 1.3) + arrow(150, 190, 150, 130) + T(150, 440, 'lifting a bag', 's')
b += sc(path('M-50,0 L-40,70 Q0,85 40,70 L50,0Z', '#fffdf5') + pline('M50,20 Q85,20 80,50 Q75,70 45,60', INK, 6) + ''.join(pline(f'M{dx},-15 Q{dx+15},-45 {dx},-70', GREY, 6) for dx in (-20, 10)), 400, 300, 1.3) + T(400, 440, 'a hot cup', 's')
b += sc(circ(0, -10, 50, '#fff3a0') + rect(-22, 38, 44, 28, '#8f8f98', 4) + ''.join(thin(math.cos(a) * 62, -10 + math.sin(a) * 62, math.cos(a) * 80, -10 + math.sin(a) * 80, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)]), 650, 300, 1.2) + T(650, 440, 'a lit lamp', 's') + T(400, 530, 'all of these use energy', 's')
put(U5, 'term.0', b)
b = title('Cells have different shapes and jobs') + el(150, 300, 100, 50, '#f4a6b8') + el(150, 300, 70, 20, '#e07a98') + T(150, 400, 'muscle', 's')
b += ''.join(thin(400, 280, x, y, '#6b4a9a', 8) for x, y in ((340, 210), (460, 210), (330, 330), (470, 340))) + circ(400, 280, 36, '#b79ae0') + thin(400, 316, 400, 420, '#6b4a9a', 8) + T(400, 470, 'nerve', 's')
b += pline('M650,200 Q640,280 650,330', '#8c5a2b', 12) + ''.join(pline(f'M650,{y} L{650+dx},{y+30}', '#8c5a2b', 4) for y, dx in ((250, -40), (280, 45), (310, -45))) + el(650, 190, 40, 24, '#cfe8a8') + T(650, 400, 'root', 's')
put(U5, 'term.1', b)
b = title('Glycogen: glucose stored as branches') + el(400, 310, 300, 190, '#d9a0a0') + el(250, 250, 60, 40, '#b36a6a')
def branch(x, y, d, depth):
    if depth == 0: return circ(x, y, 9, '#f6d46a')
    x2, y2 = x + 85 * math.cos(d), y + 85 * math.sin(d)
    return thin(x, y, x2, y2, INK, 4) + branch(x2, y2, d - .5, depth - 1) + branch(x2, y2, d + .5, depth - 1)
b += branch(240, 330, -.15, 3) + T(400, 560, 'a branching chain of glucose, in a liver cell', 's')
put(U5, 'term.13', b)
put(U5, 'term.19', title('A mitochondrion, cut open') + sc(mito(), 400, 310, 1.5) + T(400, 540, 'smooth outside wall, folded inside wall', 's'))
def gate(x, y, h=130): return rect(x - 30, y - h / 2, 60, h, '#8f8f98', 14) + thin(x, y - h / 2 + 12, x, y + h / 2 - 12, '#f2a05a', 12)
def membrane_band(y, th=50): return rect(-10, y - th / 2, 820, th, '#f2a05a', 0)
b = title('A membrane: a thin wall with gates') + rect(-10, 70, 820, 500, '#f0e2b8', 0) + membrane_band(310) + ''.join(gate(130 + k * 180, 310) for k in range(4))
b += ''.join(dot(x, y, 9, BLUE) for x, y in ((90, 130), (260, 200), (440, 120), (620, 190), (180, 430), (560, 470), (700, 410))) + arrow(130, 200, 130, 245) + arrow(490, 430, 490, 375) + T(400, 105, 'inside the cell', 's') + T(400, 545, 'outside', 's') + T(670, 316, 'wall', 's')
put(U5, 'term.20', b)
b = title('Protons crowd on one side') + rect(-10, 70, 820, 500, '#f0e2b8', 0) + membrane_band(315, 50)
for k in range(14): b += T(60 + (k % 7) * 105, 130 + (k // 7) * 70, '+', 't').replace('class="t"', 'class="t" style="fill:#e8593b"')
b += T(400, 460, 'few protons on this side', 's') + T(400, 275, 'a crowd of protons', 's') + T(670, 320, 'membrane', 's').replace('class="s"', 'class="s" fill="#fff6e0"')
put(U5, 'term.23', b)
b = title('A dam: water high on one side') + rect(-10, 340, 820, 280, '#c9b17a', 0) + poly([(330, 170), (470, 170), (500, 400), (300, 400)], '#9aa3b8') + path('M-10,230 L330,230 L330,400 L-10,400Z', '#8fc9ee') + path('M470,360 L810,360 L810,400 L470,400Z', '#8fc9ee')
b += T(150, 200, 'water held high', 's') + T(650, 335, 'low', 's') + T(400, 520, 'a held-back crowd can do work when it flows', 's')
put(U5, 'term.24', b)
def synth(x, y, s=1): return sc(rect(-14, 0, 28, 60, '#8f8f98', 4) + el(0, -30, 62, 48, '#4aa3df') + el(0, 78, 50, 20, '#c0583b') + pline('M-44,30 Q-40,52 -10,56', INK, 5), x, y, s)
b = title('ATP synthase: a spinning enzyme') + membrane_band(390, 70) + synth(400, 280, 1.5) + T(400, 150, 'enzyme with a turning stalk', 's') + T(400, 540, 'inner membrane', 's')
put(U5, 'term.25', b)
b = title('Yeast makes the dough rise') + el(220, 420, 120, 30, '#c9ced8') + path('M110,420 Q110,330 220,330 Q330,330 330,420Z', '#f2e6c8') + T(220, 500, 'dough at first', 's') + el(520, 420, 120, 30, '#c9ced8') + path('M400,420 Q380,240 520,230 Q660,240 640,420Z', '#f2e6c8') + ''.join(circ(x, y, 8, '#fffdf5') for x, y in ((470, 330), (540, 300), (580, 360), (500, 380))) + T(520, 500, 'dough doubled', 's')
b += circ(700, 150, 34, '#e8d29a') + circ(716, 135, 12, '#e8d29a') + T(700, 215, 'a yeast cell', 's')
put(U5, 'term.27', b)
b = title('The sodium pump') + rect(-10, 70, 820, 500, '#f0e2b8', 0) + membrane_band(325, 70) + rect(340, 270, 120, 110, '#8f8f98', 20)
b += ''.join(circ(x, 100 + (k % 2) * 40, 18, ORG) + T(x, 108 + (k % 2) * 40, 'Na', 's').replace('class="s"', 'class="s" style="font-size:15px"') for k, x in enumerate((340, 400, 460))) + arrow(400, 255, 400, 190)
b += ''.join(circ(x, 470, 18, PURP) + T(x, 477, 'K', 's').replace('class="s"', 'class="s" style="font-size:15px"') for x in (370, 430)) + arrow(400, 400, 400, 445)
put(U5, 'term.34', b + T(620, 140, '3 sodium out', 's') + T(620, 470, '2 potassium in', 's') + T(130, 140, 'outside', 's') + T(130, 470, 'inside', 's'))
b = title('A food label: the energy line') + rect(250, 100, 300, 430, '#ffffff', 6) + T(400, 150, 'Nutrition facts', 's').replace('class="s"', 'class="s" style="font-size:24px"')
for k, (l, v) in enumerate((('Energy', '120 kcal'), ('Protein', '3 g'), ('Fat', '2 g'), ('Carbohydrate', '22 g'))):
    y = 220 + k * 70; b += thin(270, y - 30, 530, y - 30, GREY, 2) + T(280, y + 8, l, 's', 'start') + T(520, y + 8, v, 's', 'end')
b += f'<ellipse cx="400" cy="220" rx="150" ry="36" fill="none" stroke="{RED}" stroke-width="6"/>'
put(U5, 'term.37', b)
b = title('Ragi and groundnuts feed the body') + el(220, 400, 130, 40, '#c9ced8') + path('M100,400 Q100,290 220,290 Q340,290 340,400Z', '#8c5a2b') + ''.join(dot(150 + k * 22, 340 + (k % 3) * 18, 4, '#6b3a1a') for k in range(8)) + T(220, 480, 'ragi', 's')
b += ''.join(sc(el(0, 0, 36, 24, '#d9b678'), 510 + (k % 3) * 70, 360 + (k // 3) * 50, 1, 20 * (k % 2 - .5)) for k in range(6)) + T(580, 480, 'groundnuts', 's')
b += T(400, 160, 'both carry iron, zinc and phosphorus', 's')
put(U5, 'term.39', b)
b = title('One glucose, about 30 ATP') + rect(60, 250, 200, 110, '#bfe3a8', 8) + T(160, 318, 'glucose', 't') + arrow(280, 305, 360, 305) + T(320, 260, 'cell', 's') 
for k in range(30): b += circ(410 + (k % 6) * 54, 200 + (k // 6) * 54, 22, '#f6d46a') 
put(U5, 'expl.5', b + T(560, 510, 'about thirty ATP coins', 's'))
b = title('Three stores, three sizes') + sc(path('M-50,10 Q-60,-40 0,-50 Q60,-40 50,10 Q40,50 0,50Z', '#e0a050') + circ(0, 5, 14, '#f6d46a'), 130, 380, .9) + T(130, 480, 'ATP', 's') + T(130, 505, 'a tiny purse', 's')
b += rect(280, 340, 110, 100, '#c9ced8', 8) + rect(275, 322, 120, 22, '#8f8f98', 6) + T(335, 480, 'phosphocreatine', 's') + T(335, 505, 'a small tin', 's') + rect(500, 220, 250, 220, '#a9794a', 10) + rect(490, 200, 270, 30, '#8c5a2b', 8) + rect(610, 290, 30, 40, '#f6d46a', 4) + T(625, 480, 'glycogen and fat', 's') + T(625, 505, 'a large trunk', 's')
put(U5, 'expl.6', b)
b = title('Inside a mitochondrion') + sc(mito(), 400, 330, 1.35) + thin(170, 140, 235, 215, INK, 3) + T(170, 120, 'smooth outer wall', 's') + thin(640, 140, 520, 280, INK, 3) + T(640, 105, 'deeply folded', 's') + T(640, 130, 'inner wall', 's') + T(400, 560, 'the folds give room for many ATP makers', 's')
put(U5, 'expl.8', b)
steps = [(80 + k * 120, 190 + k * 55) for k in range(5)]
b = title('Energy released step by step') + ''.join(rect(x, y, 120, 520 - y, '#c9b17a', 2) for x, y in steps) + circ(130, 130, 28, '#f6d46a') + T(130, 138, 'C6', 's') + T(170, 138, 'glucose at the top', 's', 'start')
b += ''.join(circ(x + 60, y - 18, 14, '#f6d46a') for x, y in steps[1:4]) + ''.join(circ(x + 90, y - 18, 14, '#f6d46a') for x, y in steps[2:5]) + T(640, 330, 'ATP coins', 's') + T(640, 500, 'CO2 and water', 's') + T(400, 570, 'a little ATP at many steps', 's')
put(U5, 'expl.9', b)
b = title('ATP synthase makes ATP') + membrane_band(400, 80) + synth(380, 300, 1.7) + T(140, 330, 'H+', 's') + T(230, 330, 'H+', 's') + T(185, 295, 'many protons', 's') + arrow(185, 340, 300, 400) + T(600, 480, 'H+', 's') + arrow(580, 455, 470, 400) + circ(560, 240, 30, '#f6d46a') + T(560, 248, 'ATP', 's') + arrow(450, 260, 520, 245) + T(400, 560, 'protons flow through and turn the stalk', 's')
put(U5, 'expl.11', b)
b = title('ATP is used for many jobs') + circ(400, 300, 56, '#f6d46a') + T(400, 310, 'ATP', 't')
b += el(140, 200, 100, 46, '#f4a6b8') + el(140, 200, 70, 18, '#e07a98') + T(140, 290, 'muscle: energy', 's') + arrow(250, 270, 345, 285)
b += pline('M560,150 Q600,200 640,150 Q680,100 720,150', '#6b4a9a', 8) + ''.join(circ(x, y, 12, c) for x, y, c in ((565, 156, '#f4a6b8'), (610, 190, '#8fc9ee'), (655, 140, '#f6d46a'), (700, 128, '#b6d77a'))) + T(620, 250, 'RNA: adds the letter A', 's') + arrow(450, 270, 560, 215)
b += el(260, 480, 80, 50, '#cfe8a8') + el(540, 480, 80, 50, '#cfe8a8') + ''.join(dot(380 + k * 20, 480, 5, '#e8b020') for k in range(3)) + T(400, 565, 'signal passes to a neighbouring cell', 's') + arrow(400, 360, 400, 425)
put(U5, 'expl.17', b)
b = title('A burning groundnut: energy as one big flame') + sc(el(0, 0, 40, 28, '#d9b678'), 190, 440, 1, 20) + thin(190, 455, 190, 520, GREY, 5) + path('M190,420 Q130,350 180,300 Q185,340 215,320 Q200,260 240,230 Q250,310 260,340 Q270,380 230,420Z', '#f28c28') + path('M200,415 Q175,370 205,345 Q215,380 235,400Z', '#ffe66a') + T(190, 560, 'groundnut on a pin', 's')
b += cellb(590, 340, 150, 120, '#cfe8a8', False) + ''.join(thin(x, y, x + 6, y - 14, '#f2a516', 3) + circ(x, y, 5, '#ffe66a') for x, y in ((520, 300), (560, 360), (620, 310), (650, 380), (590, 400), (540, 340), (630, 350), (580, 320), (670, 330))) + T(590, 500, 'a cell: many tiny sparks', 's')
put(U5, 'expl.1', b)
b = title('The 60-second test: four blocks') + ''.join(rect(90 + k * 155, 290, 150, 60, ['#cfe8f8', '#9fd0f0', '#6fb8e8', '#4aa3df'][k], 8) + T(165 + k * 155, 328, '15 s', 's') + T(165 + k * 155, 450, '|||', 't') for k in range(4))
b += ''.join(rect(115 + k * 155, 170, 100, 50, '#ffffff', 25) + T(165 + k * 155, 203, 'now', 's') for k in range(4))
put(U5, 'setup.e1.1', b + T(400, 520, 'tally the squeezes in each block', 's'))
pts = [(150 + k * 110, 440 - h) for k, h in enumerate((60, 120, 170, 200, 220, 230))]
put(U5, 'setup.e2.3', title('Breaths against time') + axes(100, 470, 740, 110, '', 'breaths') + T(420, 545, 'time (minutes)', 's') + f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linejoin="round"/>' + ''.join(circ(x, y, 10, RED) for x, y in pts) + ''.join(T(x, 505, str(k), 's') for k, (x, y) in enumerate(pts)))

# ================= national identity and unity in diversity (L5) =================
U6 = 'sci.india.national-identity.L5'
U7 = 'sci.india.unity-in-diversity.L5'
def flag(x, y, w=180, h=120):
    b = rect(x, y, w, h / 3, '#ff9933', 0) + rect(x, y + h / 3, w, h / 3, '#ffffff', 0) + rect(x, y + 2 * h / 3, w, h / 3, '#138808', 0)
    cx, cy, r = x + w / 2, y + h / 2, h / 7
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#000080" stroke-width="3"/>' + ''.join(thin(cx, cy, cx + r * math.cos(k * math.pi / 12), cy + r * math.sin(k * math.pi / 12), '#000080', 1.5) for k in range(24)) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4"/>'
def pole(x, y0, y1): return rect(x - 5, y0, 10, y1 - y0, '#8f8f98', 3) + circ(x, y0 - 4, 8, YEL)
b = title('A flag and a red light: both carry meaning') + pole(130, 150, 520) + flag(135, 155, 200, 133) + T(240, 560, 'the flag: the nation', 's')
b += rect(560, 140, 90, 270, '#3a3f55', 14) + ''.join(circ(605, 190 + k * 80, 30, c) for k, c in enumerate((RED, '#5a4a2a', '#3a4a3a'))) + rect(597, 410, 16, 110, '#555a66', 2) + T(605, 560, 'red: stop', 's') + arrow(400, 290, 500, 290) + T(450, 250, 'meaning', 's')
put(U6, 'term.2', b)
b = title('A flag flies on a pole, with a rulebook') + pole(250, 110, 500) + flag(255, 115, 240, 160) + rect(480, 400, 140, 100, '#e8e0c8', 6) + rect(480, 400, 20, 100, '#c0583b', 4) + ''.join(thin(520, 430 + k * 20, 600, 430 + k * 20, GREY, 3) for k in range(3)) + T(550, 540, 'rules for the flag', 's')
put(U6, 'term.12', b)
b = title('A bank with a flag outside') + rect(200, 250, 400, 250, '#e8e0c8', 4) + poly([(180, 250), (400, 150), (620, 250)], '#b9c0cc') + ''.join(rect(230 + k * 80, 290, 40, 150, '#fffdf5', 4) for k in range(5)) + rect(340, 440, 120, 60, '#8c5a2b', 4) + pole(150, 200, 500) + flag(155, 205, 110, 73) + T(400, 560, 'a bank building, with a flag outside', 's')
put(U6, 'term.22', b)
sizes = ((90, 60), (130, 87), (170, 113), (270, 180))
b = title('Flags can be different sizes') + ''.join(flag(x, 440 - h - 40, w, h) + pole(x - 5, 440 - h - 60, 440) for x, (w, h) in zip((40, 160, 310, 500), sizes)) + ground(440, '#9ccc6f') + T(400, 570, 'one design, kept in set proportions', 's')
put(U6, 'term.39', b)
def temple(): return rect(-45, 20, 90, 110, '#f2c9a8', 4) + poly([(-50, 20), (0, -90), (50, 20)], '#e8593b') + circ(0, -96, 9, YEL) + rect(-12, 80, 24, 50, '#8c5a2b', 3)
def mosque(): return rect(-45, 40, 90, 90, '#e8e0c8', 4) + path('M-45,40 Q0,-40 45,40Z', '#5aa469') + thin(0, -10, 0, -40, INK, 4) + rect(-70, -20, 16, 150, '#e8e0c8', 4) + path('M-70,-20 L-54,-20 L-62,-45Z', '#5aa469') + rect(-12, 85, 24, 45, '#5a4a8a', 10)
def church(): return rect(-40, 10, 80, 120, '#f0e6d0', 4) + poly([(-46, 10), (0, -50), (46, 10)], '#c0583b') + thin(0, -50, 0, -100, INK, 5) + thin(-14, -80, 14, -80, INK, 5) + rect(-12, 80, 24, 50, '#8c5a2b', 10)
def gurdwara(): return rect(-48, 50, 96, 80, '#ffffff', 4) + path('M-40,50 Q0,-30 40,50Z', '#f6d46a') + thin(0, -10, 0, -60, INK, 4) + poly([(0, -60), (34, -48), (0, -36)], ORG) + rect(-12, 90, 24, 40, '#8c5a2b', 4)
def stupa(): return rect(-60, 110, 120, 20, '#c9ced8', 4) + path('M-50,110 Q-50,10 0,10 Q50,10 50,110Z', '#f2e6c8') + rect(-12, -30, 24, 40, '#f2e6c8', 3) + thin(0, -30, 0, -80, INK, 5) + thin(-18, -55, 18, -55, INK, 4)
def synagogue(): return rect(-45, 30, 90, 100, '#d9c9a8', 4) + poly([(-50, 30), (0, -20), (50, 30)], '#4a6fae') + poly([(0, 40), (14, 64), (-14, 64)], YEL) + poly([(0, 78), (14, 54), (-14, 54)], YEL) + rect(-12, 90, 24, 40, '#8c5a2b', 4)
b = title('Many places of worship') + ground(480, '#9ccc6f')
for k, (fn, lab) in enumerate(((temple, 'temple'), (mosque, 'mosque'), (church, 'church'), (gurdwara, 'gurdwara'), (stupa, 'stupa'), (synagogue, 'synagogue'))): b += sc(fn(), 80 + k * 128, 350, .95) + T(80 + k * 128, 540, lab, 's')
put(U7, 'term.3', b)
b = rect(-10, 380, 820, 240, '#7fc4e8', 0) + rect(-10, 280, 820, 100, '#a9d68a', 0) + title('A ship and a train arrive')
b += path('M80,470 L130,520 L360,520 L410,470Z', '#8c5a2b') + rect(150, 430, 180, 40, '#fffdf5', 4) + rect(200, 395, 80, 35, '#fffdf5', 4) + thin(240, 395, 240, 330, INK, 6) + flag(242, 330, 60, 40) + T(250, 575, 'a ship with a flag', 's')
b += thin(440, 330, 800, 330, INK, 6) + rect(480, 270, 90, 55, '#4aa3df', 6) + rect(575, 285, 80, 40, '#c0583b', 6) + rect(660, 285, 80, 40, '#c0583b', 6) + ''.join(circ(x, 332, 11, '#2a2f45') for x in (500, 550, 600, 640, 690, 725)) + T(620, 255, 'a train on a track', 's')
put(U7, 'term.19', b)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
