"""Code-drawn diagrams for Science units: how babies grow, how bodies build themselves, immune system, kidneys,
messages in the body, skeleton, chemical reactions, kitchen science, reversible and irreversible, acids and bases, bonds (L5).
python3 app/build/drawings_py/l45_h301.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
TABLE = '#e9d3a8'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def dpath(d, col=INK, w=3, arr=False): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"' + (' marker-end="url(#a)"' if arr else '') + '/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def tablebg(): return f'<rect width="800" height="600" fill="{TABLE}"/>'
def atom(x, y, r, f, lab='', fs=None):
    return circ(x, y, r, f) + (f'<text x="{x}" y="{y + r * .36:.0f}" text-anchor="middle" style="font:700 {fs or int(r * 1.0)}px sans-serif;fill:#1f2440">{lab}</text>' if lab else '')
def Y(x, y, s=1, rot=0, f='#2d9a8a'):
    return g(f'<path class="o" d="M0,24 L0,0 M0,0 L-16,-22 M0,0 L16,-22" fill="none" style="stroke:{f};stroke-width:7"/><path d="M0,24 L0,0 M0,0 L-16,-22 M0,0 L16,-22" fill="none" stroke="{INK}" stroke-width="2" opacity=".0"/>', x, y, s, rot)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def spark(x, y, s=1, f=YEL): return g(f'<path class="o" d="M0,-20 L5,-5 L20,0 L5,5 L0,20 L-5,5 L-20,0 L-5,-5Z" fill="{f}"/>', x, y, s)

# ---------------- icons ----------------
def brain_ic(x, y, s=1):
    b = el(0, 0, 40, 30, '#f4b6c6')
    for d in ('M-28,-8 Q-14,-22 0,-8 Q12,-22 26,-6', 'M-32,6 Q-18,-4 -6,8 Q8,-2 30,8', 'M0,-28 L0,26'): b += f'<path d="{d}" fill="none" stroke="#c46f8a" stroke-width="2.5" stroke-linecap="round"/>'
    return g(b, x, y, s)
def hair_ic(x, y, s=1):
    b = path('M-30,28 Q0,12 30,28 L30,40 L-30,40Z', '#f2c9a0')
    for k in range(-2, 3): b += f'<path d="M{k*10},22 Q{k*10+14},-8 {k*10+4},-30" fill="none" stroke="#3a2a22" stroke-width="5" stroke-linecap="round"/>'
    return g(b, x, y, s)
def nail_ic(x, y, s=1):
    b = path('M-22,40 L-22,-10 Q-22,-34 0,-34 Q22,-34 22,-10 L22,40Z', '#f2c9a0') + path('M-14,-2 L-14,-14 Q-14,-26 0,-26 Q14,-26 14,-14 L14,-2Z', '#fde8ea')
    return g(b, x, y, s)
def bone_ic(x, y, s=1, rot=0):
    b = path('M-34,-8 Q-48,-20 -40,-28 Q-30,-34 -24,-22 L24,-22 Q30,-34 40,-28 Q48,-20 34,-8 L34,8 Q48,20 40,28 Q30,34 24,22 L-24,22 Q-30,34 -40,28 Q-48,20 -34,8Z', '#f4efe2').replace('-34,-8', '-34,-8')
    return g(b, x, y, s, rot)
def heart_ic(x, y, s=1):
    return g(path('M0,32 C-46,0 -36,-34 -14,-30 C-6,-28 0,-20 0,-18 C0,-20 6,-28 14,-30 C36,-34 46,0 0,32Z', '#e0485a') + path('M-6,-22 L-8,-40 L-18,-40 M8,-22 L12,-40 L22,-40', 'none'), x, y, s)
def muscle_ic(x, y, s=1):
    b = path('M-52,0 Q-30,-30 0,-28 Q30,-30 52,0 Q30,30 0,28 Q-30,30 -52,0Z', '#d9545a')
    for k in (-18, -6, 6, 18): b += f'<path d="M-40,{k*0.5} Q0,{k*1.5} 40,{k*0.5}" fill="none" stroke="#a83a40" stroke-width="2.5"/>'
    return g(b + thin(-70, 0, -52, 0, INK, 5) + thin(52, 0, 70, 0, INK, 5), x, y, s)
def stomach_ic(x, y, s=1):
    return g(path('M-14,-34 Q4,-34 10,-18 Q18,2 30,8 Q42,16 34,30 Q18,42 0,32 Q-22,22 -22,-4 Q-24,-20 -30,-26 Z', '#f0a29a') + path('M-30,-26 L-26,-40 M-14,-34 L-14,-40', 'none'), x, y, s)
def liver_ic(x, y, s=1):
    return g(path('M-48,-10 Q-30,-36 20,-30 Q48,-24 52,-4 Q40,28 -10,26 Q-40,22 -48,-10Z', '#a8603c') + path('M10,-28 Q8,0 24,24', 'none'), x, y, s)
def lungs_ic(x, y, s=1):
    b = path('M-6,-20 Q-40,-30 -42,10 Q-44,34 -16,32 Q-6,30 -6,10Z', '#f2a0b0') + path('M6,-20 Q40,-30 42,10 Q44,34 16,32 Q6,30 6,10Z', '#f2a0b0')
    return g(b + thin(0, -44, 0, -10, INK, 6) + thin(0, -10, -12, 4, INK, 4) + thin(0, -10, 12, 4, INK, 4), x, y, s)
def moon_ic(x, y, s=1):
    return g('<path class="o" d="M10,-28 A28,28 0 1 0 28,16 A22,22 0 0 1 10,-28Z" fill="#ffd84a"/>' + T(26, -20, 'z', 's') + T(40, -34, 'z', 's'), x, y, s)
def gut_ic(x, y, s=1):
    d = 'M-30,-30 L30,-30 Q44,-30 44,-16 Q44,-6 30,-6 L-30,-6 Q-44,-6 -44,6 Q-44,18 -30,18 L30,18 Q44,18 44,30 Q44,40 30,40 L-30,40'
    return g(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#f0b090" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>', x, y, s)
def lamp(x, y, on, s=1):
    b = path('M-14,14 L14,14 L12,26 L-12,26Z', GREY) + circ(0, -4, 22, '#ffe98a' if on else '#d8d8d8')
    if on: b = ''.join(thin(math.cos(a) * 30, -4 + math.sin(a) * 30, math.cos(a) * 40, -4 + math.sin(a) * 40, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)]) + b
    return g(b, x, y, s)
def helper(x, y, s=1):
    return g(circ(0, 0, 24, '#ffd84a') + dot(-8, -4, 3) + dot(8, -4, 3) + '<path d="M-8,8 Q0,15 8,8" fill="none" stroke="#1f2440" stroke-width="3" stroke-linecap="round"/>' + thin(-24, 4, -40, 14, INK, 5) + thin(24, 4, 40, 14, INK, 5), x, y, s)

# =========================================================
# how babies grow
# =========================================================
# =========================================================
# how babies grow
# =========================================================
U = 'sci.body.how-babies-grow.L5'
def fingers(x, y, degs, ln=70): return ''.join(f'<path d="M{x},{y} L{x + ln * math.cos(math.radians(d)):.0f},{y + ln * math.sin(math.radians(d)):.0f}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{x},{y} L{x + ln * math.cos(math.radians(d)):.0f},{y + ln * math.sin(math.radians(d)):.0f}" fill="none" stroke="#e8a0b0" stroke-width="14" stroke-linecap="round"/>' for d in degs)
put(U, 'term.6', title('An egg cell leaves the ovary')
    + el(270, 440, 230, 140, '#f4b6c6') + circ(430, 330, 46, '#fbd3dd')
    + f'<path d="M740,130 C660,90 580,130 520,180" fill="none" stroke="{INK}" stroke-width="42" stroke-linecap="round"/><path d="M740,130 C660,90 580,130 520,180" fill="none" stroke="#e8a0b0" stroke-width="34" stroke-linecap="round"/>'
    + fingers(500, 195, (110, 140, 170, 200), 72)
    + atom(440, 290, 36, '#fff3c9') + circ(440, 290, 14, '#f2c24a')
    + T(150, 560, 'ovary', 's') + T(640, 380, 'egg cell', 's') + arrow(600, 365, 482, 305) + T(690, 215, 'egg tube', 's') + T(350, 130, 'fringes', 's') + arrow(375, 140, 438, 188))
def spm(cx, cy, ang, R, head='#3f6fa6'):
    x, y = cx + R * math.cos(math.radians(ang)), cy + R * math.sin(math.radians(ang))
    return g(el(0, 0, 16, 10, head) + wl(sine(16, 0, 90, 7, 45), INK, 3), x, y, 1, ang)
put(U, 'term.8', title('Many sperm cells, one gets in')
    + circ(400, 320, 150, '#ffe4a8') + circ(400, 320, 118, '#fbd3dd') + circ(400, 320, 44, '#f2c24a')
    + ''.join(spm(400, 320, a, 172) for a in (25, 155, 205, 335)) + spm(400, 320, 245, 128)
    + T(400, 410, 'egg cell', 's') + arrow(400, 560, 400, 478) + T(400, 585, 'coat', 's') + T(190, 130, 'one is inside the coat', 's') + arrow(230, 142, 290, 232))
put(U, 'term.9', title('Two small round shapes move together')
    + circ(400, 320, 210, '#fbd3dd') + circ(270, 320, 42, '#f2c24a') + circ(530, 320, 42, '#3f6fa6') + arrow(325, 320, 360, 320) + arrow(475, 320, 440, 320)
    + T(270, 400, 'from egg', 's') + T(530, 400, 'from sperm', 's') + T(400, 190, 'one cell', 's'))
put(U, 'story.2', title('A week in the notebook')
    + rect(150, 80, 500, 470, '#fffdf5', 10) + ''.join(thin(190, 160 + k, 610, 160 + k, '#b9d3ee', 2) for k in range(0, 360, 40)) + thin(230, 80, 230, 550, '#e8593b', 3)
    + ''.join(T(185, 150 + i * 100, d, 's', 'start') + wl([(250 + k, 150 + i * 100 + 8 * math.sin(k / 14)) for k in range(0, 330, 6)], '#3a3f66', 3) + wl([(250 + k, 190 + i * 100 + 8 * math.sin(k / 12)) for k in range(0, 220, 6)], '#3a3f66', 3) for i, d in enumerate(('Tue', 'Wed', 'Thu', 'Fri'))) + rect(560, 70, 60, 30, '#f6c744', 2))
put(U, 'flow.a6', tablebg() + title('What you need')
    + rect(70, 130, 400, 300, '#fffdf5', 4) + thin(110, 190, 300, 190, '#b9d3ee', 4) + thin(110, 230, 340, 230, '#b9d3ee', 4) + T(270, 480, 'chart paper', 's')
    + rect(540, 290, 170, 120, '#7bb0d9', 8) + rect(526, 250, 198, 44, '#5a93c4', 8) + T(625, 480, 'box with a lid', 's'))

# =========================================================
# how bodies build themselves
# =========================================================
U = 'sci.body.how-bodies-build-themselves.L5'
def hexcells(cx, cy, R, r, f):
    b, dy = '', r * 1.74
    for j in range(-int(R / dy) - 1, int(R / dy) + 2):
        for i in range(-int(R / (2 * r)) - 1, int(R / (2 * r)) + 2):
            x = cx + i * 2 * r + (r if j % 2 else 0); y = cy + j * dy
            if math.hypot(x - cx, y - cy) <= R - r * .9: b += circ(x, y, r, f)
    return b
put(U, 'term.0', title('A tiny embryo and a grain of rice')
    + f'<path d="M180,250 C140,300 160,420 280,420" fill="none" stroke="{INK}" stroke-width="46" stroke-linecap="round"/><path d="M180,250 C140,300 160,420 280,420" fill="none" stroke="#f2b3a0" stroke-width="38" stroke-linecap="round"/>'
    + circ(190, 232, 40, '#f2b3a0') + dot(178, 224, 5) + thin(150, 340, 124, 350, INK, 7) + thin(160, 380, 134, 394, INK, 7)
    + path('M380,330 Q540,260 740,330 Q540,400 380,330Z', '#fffdf2') + thin(420, 330, 700, 330, '#e9e2c8', 3)
    + T(200, 510, 'embryo', 's') + T(560, 440, 'grain of rice', 's'))
def cellcircle(x, y, n, R=84):
    b = circ(x, y, R, '#ffe4a8')
    if n == 1: return b + circ(x, y, R - 8, '#f8c9d4') + circ(x, y, 20, '#f2c24a')
    if n == 2: pos, r = [(-R * .5, 0), (R * .5, 0)], R * .46
    if n == 4: pos, r = [(sx * R * .43, sy * R * .43) for sx in (-1, 1) for sy in (-1, 1)], R * .4
    if n == 8: pos, r = [(0, 0)] + [(R * .62 * math.cos(2 * math.pi * k / 7), R * .62 * math.sin(2 * math.pi * k / 7)) for k in range(7)], R * .27
    return b + ''.join(circ(x + px, y + py, r, '#f8c9d4') + circ(x + px, y + py, r * .3, '#f2c24a') for px, py in pos)
put(U, 'term.1', title('Same size, more and more cells')
    + ''.join(cellcircle(110 + i * 193, 300, n) + T(110 + i * 193, 440, f'{n} cell' + ('s' if n > 1 else ''), 's') for i, n in enumerate((1, 2, 4, 8))))
mb = ''
for j in range(5):
    for i in range(3):
        mb += circ(560 + (i - 1) * 36 + (18 if j % 2 else 0) - 9, 220 + j * 34, 19, '#7b3f8c') + dot(554 + (i - 1) * 36 + (18 if j % 2 else 0) - 9, 213 + j * 34, 4, '#b27ec2')
put(U, 'term.2', title('A ball of cells, like a mulberry')
    + circ(230, 320, 140, '#ffe4a8') + hexcells(230, 320, 140, 26, '#f8c9d4') + T(230, 520, 'ball of cells', 's')
    + thin(560, 200, 560, 160, '#3b7a2c', 7) + el(600, 180, 30, 14, '#5fae4a', -25) + mb + T(560, 520, 'mulberry', 's'))
put(U, 'term.3', title('Cells move into the groove')
    + el(400, 215, 250, 110, '#f8c9d4') + f'<line x1="400" y1="265" x2="400" y2="190" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><line x1="400" y1="265" x2="400" y2="190" stroke="#c46f8a" stroke-width="8" stroke-linecap="round"/>'
    + arrow(250, 160, 382, 200) + arrow(550, 160, 418, 200) + arrow(250, 260, 382, 242) + arrow(550, 260, 418, 242) + T(400, 330, 'groove', 's')
    + wl([(80, 450), (340, 450), (370, 470), (400, 500), (430, 470), (460, 450), (720, 450)], '#4aa3df', 14) + wl([(260, 530), (330, 530), (400, 518), (470, 530), (540, 530)], '#e8593b', 12)
    + arrow(180, 430, 330, 440) + arrow(620, 430, 470, 440) + arrow(400, 490, 300, 522) + arrow(400, 490, 500, 522) + T(400, 580, 'cells slip in and spread underneath', 's'))
def dosa(x, y, f, rx=210, ry=50, th=22): return f'<path class="o" d="M{x - rx},{y} v{th} A{rx},{ry} 0 0 0 {x + rx},{y + th} v{-th}Z" fill="{f}"/>' + el(x, y, rx, ry, f)
put(U, 'term.4', title('Three sheets, like three dosas')
    + dosa(330, 400, '#f6c744') + dosa(330, 300, '#e8593b') + dosa(330, 200, '#4aa3df')
    + T(640, 215, 'outer', 't') + T(640, 315, 'middle', 't') + T(640, 415, 'inner', 't'))
def layer_pic(key, col, lab, icons, sheet):
    put(U, key, title(sheet) + dosa(190, 300, col, 150, 44) + T(190, 410, lab, 's')
        + ''.join(ic(x, 280, 1.5) + T(x, 400, nm, 's') for (ic, nm), x in zip(icons, (440, 570, 700))) + arrow(350, 300, 380, 300))
layer_pic('term.5', '#4aa3df', 'top sheet', [(brain_ic, 'brain'), (hair_ic, 'hair'), (nail_ic, 'nail')], 'The top sheet makes')
layer_pic('term.6', '#e8593b', 'middle sheet', [(bone_ic, 'bone'), (heart_ic, 'heart'), (muscle_ic, 'muscle')], 'The middle sheet makes')
layer_pic('term.7', '#f6c744', 'bottom sheet', [(stomach_ic, 'stomach'), (liver_ic, 'liver'), (lungs_ic, 'lungs')], 'The bottom sheet makes')
put(U, 'term.8', title('A sheet folds into a tube')
    + wl([(70, 300), (210, 300)], INK, 30) + wl([(70, 300), (210, 300)], '#4aa3df', 20) + T(140, 400, 'flat sheet', 's')
    + arrow(235, 300, 295, 300)
    + wl([(320, 250), (345, 250), (360, 310), (400, 350), (440, 310), (455, 250), (480, 250)], INK, 30) + wl([(320, 250), (345, 250), (360, 310), (400, 350), (440, 310), (455, 250), (480, 250)], '#4aa3df', 20) + T(400, 440, 'bends into a U', 's')
    + arrow(505, 300, 565, 300)
    + f'<circle cx="670" cy="330" r="40" fill="#fff6e0" stroke-width="4"/><circle cx="670" cy="330" r="40" fill="none" stroke="#4aa3df" stroke-width="18"/><circle class="o" cx="670" cy="330" r="49" fill="none"/><circle class="o" cx="670" cy="330" r="31" fill="none"/>'
    + wl([(590, 255), (750, 255)], INK, 28) + wl([(590, 255), (750, 255)], '#f6c744', 18) + T(670, 440, 'closed tube', 's') + T(670, 215, 'covering sheet', 's'))
rungs = ''.join(thin(80 + i, 300 + 52 * math.sin(2 * math.pi * i / 170), 80 + i, 300 - 52 * math.sin(2 * math.pi * i / 170), ['#f2a516', '#7ab648', '#e8593b', '#4aa3df'][(i // 17) % 4], 5) for i in range(0, 641, 17))
put(U, 'term.10', title('A gene is one stretch of DNA')
    + rect(300, 215, 190, 170, '#ffe98a', 12, 'opacity=".9"') + rungs
    + wl(sine(80, 300, 640, 52, 170, 0, 4), '#4aa3df', 8) + wl(sine(80, 300, 640, 52, 170, math.pi, 4), '#e8593b', 8)
    + T(395, 430, 'one gene', 't') + wl([(300, 405), (300, 412), (490, 412), (490, 405)], INK, 4))
lamps = [(560, 130), (680, 130), (560, 240), (680, 240), (560, 350), (680, 350), (560, 460), (680, 460)]
lit = {0, 3, 4, 7}
put(U, 'term.11', title('One switch, many lamps')
    + ''.join(f'<path d="M190,300 C330,300 360,{ly + 10} {lx - 30},{ly + 10}" fill="none" stroke="{INK}" stroke-width="3.5"/>' for lx, ly in lamps)
    + rect(60, 220, 130, 160, '#fffdf5', 10) + rect(98, 250, 54, 100, '#c9ced8', 6) + rect(108, 262, 34, 40, '#e8593b', 4)
    + ''.join(lamp(lx, ly, i in lit, 1.3) for i, (lx, ly) in enumerate(lamps)) + T(125, 420, 'switch', 's') + T(620, 560, 'some on, some off', 's'))
legs = lambda x, y, s: thin(x, y, x + s * 30, y - 55, INK, 9) + thin(x + s * 30, y - 55, x + s * 8, y - 115, INK, 9) + thin(x + s * 8, y - 115, x + s * 36, y - 150, INK, 5) + thin(x + s * 8, y - 115, x - s * 16, y - 150, INK, 5) + thin(x + s * 8, y - 115, x + s * 10, y - 156, INK, 5)
put(U, 'term.13', title('A fly with legs for antennae')
    + el(400, 340, 170, 180, '#8a6a48') + el(285, 320, 82, 105, '#d63a2a', -12) + el(515, 320, 82, 105, '#d63a2a', 12)
    + ''.join(dot(285 + dx, 320 + dy, 5, '#a02818') for dx in (-30, 0, 30) for dy in (-45, -10, 25, 60)) + ''.join(dot(515 + dx, 320 + dy, 5, '#a02818') for dx in (-30, 0, 30) for dy in (-45, -10, 25, 60))
    + el(400, 430, 38, 26, '#6b4a2e') + legs(385, 230, -1) + legs(415, 230, 1)
    + dot(370, 255, 4) + dot(430, 255, 4) + T(400, 560, 'legs where antennae should be', 's'))
def toes(x, y, ang, f='#f4b6c6'):
    d = math.radians(ang); return ''.join(thin(x, y, x + 20 * math.cos(d + o), y + 20 * math.sin(d + o), INK, 12) + thin(x, y, x + 20 * math.cos(d + o), y + 20 * math.sin(d + o), f, 7) for o in (-.5, 0, .5))
put(U, 'term.15', title('The stump of a leg')
    + f'<path d="M40,220 L400,235 L400,385 L40,400Z" fill="#f4b6c6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + rect(40, 292, 360, 36, '#fffdf2', 4)
    + ''.join(circ(430 + dx, 310 + dy, r, '#fde8ea') for dx, dy, r in ((0, 0, 30), (-4, -30, 28), (-4, 30, 28), (34, -12, 22), (34, 14, 22), (62, 0, 18), (84, 0, 12)))
    + arrow(250, 450, 250, 395) + T(250, 490, 'stump', 's') + arrow(600, 450, 520, 340) + T(620, 490, 'smooth cone of pale cells', 's'))
def seg(x, w, f): return rect(x, 270, w, 70, f, 30)
put(U, 'term.16', title('Every part has its own address')
    + seg(80, 190, '#e8593b') + seg(250, 160, '#f28c28') + seg(390, 130, '#f6c744') + seg(500, 90, '#7ab648')
    + ''.join(thin(590, 285 + k * 20, 650, 275 + k * 30, INK, 18) + thin(590, 285 + k * 20, 650, 275 + k * 30, '#7ab648', 11) for k in (0, 1, 2))
    + T(175, 400, 'shoulder', 's') + T(330, 400, 'elbow', 's') + T(455, 400, 'wrist', 's') + T(620, 400, 'toes', 's'))
sky = ''.join(rect(-5, k * 40 - 5, 810, 44, c, 0).replace('class="o"', 'class="o" style="stroke:none"') for k, c in enumerate(('#3d3a78', '#52468a', '#6a4f90', '#8d5a8e', '#b36a86', '#d77f78', '#ee9a6a', '#f6b968')))
ropes = ''.join(f'<line class="o" x1="{400 + (k - 3.5) * 22}" y1="148" x2="{400 + (k - 3.5) * 30}" y2="470" style="stroke-width:11;stroke:{INK}"/><line x1="{400 + (k - 3.5) * 22}" y1="148" x2="{400 + (k - 3.5) * 30}" y2="470" stroke="{"#d63a2a" if k % 2 == 0 else "#ffffff"}" stroke-width="6"/>' for k in range(8))
put(U, 'story.0', sky + ''.join(f'<circle cx="{(k*131)%800}" cy="{(k*53)%90+10}" r="2.5" fill="#fff6e0"/>' for k in range(12)) + circ(120, 120, 34, '#fff3c9')
    + rect(-10, 470, 820, 150, '#b5865a', 0) + rect(540, 340, 260, 140, '#e9d3a8', 4) + rect(580, 390, 40, 90, '#8a5a3a', 2) + rect(660, 380, 50, 40, '#bfe3f5', 2) + poly([(530, 340), (800, 340), (800, 300), (570, 300)], '#c0554a')
    + f'<rect class="o" x="388" y="140" width="24" height="335" fill="#6b4a2e"/>' + ropes + f'<ellipse class="o" cx="400" cy="144" rx="42" ry="12" fill="#555a66"/>' + T(400, 570, 'eight ropes hang from the iron ring', 's'))
put(U, 'flow.a5', tablebg() + title('What you need')
    + ''.join(rect(90, 110 + k * 90, 560, 66, '#fffdf5', 2) for k in range(3)) + T(370, 410, 'paper strips', 's')
    + g(path('M0,0 L110,-70 L100,-84 L-4,-18Z', '#dfe4ee') + path('M0,0 L110,70 L100,84 L-4,18Z', '#dfe4ee') + circ(-30, -34, 26, 'none').replace('fill="none"', 'fill="none" style="stroke-width:12;stroke:#e8593b"') + circ(-30, 34, 26, 'none').replace('fill="none"', 'fill="none" style="stroke-width:12;stroke:#e8593b"') + circ(0, 0, 8, GREY), 480, 500, 1.1, 0) + T(600, 520, 'scissors', 's'))

# =========================================================
# immune system, balance, kidneys, messages
# =========================================================
def germ(x, y, r=44, f='#8fd16a'):
    b = ''.join(f'<line x1="{x + (r - 4) * math.cos(a):.0f}" y1="{y + (r - 4) * math.sin(a):.0f}" x2="{x + (r + 12) * math.cos(a):.0f}" y2="{y + (r + 12) * math.sin(a):.0f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return b + circ(x, y, r, f) + dot(x - 12, y - 8, 5) + dot(x + 12, y - 8, 5) + f'<path d="M{x-12},{y+10} Q{x},{y+20} {x+12},{y+10}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
def antibody(sx, sy, ax, ay, bx, by, w=7, f='#2d9a8a'):
    mx, my = (ax + bx) / 2, (ay + by) / 2
    ls = ((sx, sy, mx, my), (mx, my, ax, ay), (mx, my, bx, by))
    return ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round"/>' for x1, y1, x2, y2 in ls) + ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{f}" stroke-width="{w}" stroke-linecap="round"/>' for x1, y1, x2, y2 in ls)
U = 'sci.body.immune-system.L5'
gx = (200, 400, 600); gy = (210, 410)
ab = ''
for yy in gy:
    for x0, x1 in ((200, 400), (400, 600)): ab += antibody((x0 + x1) // 2, yy + 46, x0 + 50, yy, x1 - 50, yy)
for xx in gx[::2]: ab += antibody(xx - 46, (gy[0] + gy[1]) // 2, xx, gy[0] + 50, xx, gy[1] - 50)
put(U, 'term.6', title('Antibodies glue germs together') + ab + ''.join(germ(x, y) for x in gx for y in gy) + T(400, 570, 'each Y holds one germ with each arm', 's'))
def virus(x, y, s=1): return g(''.join(f'<line x1="{26 * math.cos(a):.0f}" y1="{26 * math.sin(a):.0f}" x2="{40 * math.cos(a):.0f}" y2="{40 * math.sin(a):.0f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + circ(40 * math.cos(a), 40 * math.sin(a), 5, RED) for a in [k * math.pi / 4 for k in range(8)]) + circ(0, 0, 28, '#c06a8a'), x, y, s)
def strip(x, y, pos):
    return rect(x - 20, y, 40, 90, '#fffdf5', 4) + thin(x - 12, y + 30, x + 12, y + 30, '#e8593b', 4) + (thin(x - 12, y + 55, x + 12, y + 55, '#e8593b', 4) if pos else '')
wx = [110 + k * 116 for k in range(6)]
put(U, 'term.8', title('Antibodies rise slowly; the test waits')
    + ''.join(rect(x - 50, 80, 100, 56, '#fff', 4) + T(x, 116, f'week {k + 1}', 's') for k, x in enumerate(wx)) + virus(wx[0], 190, .6)
    + wl([(wx[0], 400), (wx[1], 390), (wx[2], 350), (wx[3], 290), (wx[4], 250), (wx[5], 235)], '#2d9a8a', 6)
    + ''.join(Y(x, y, 1.0 + k * .12) for k, (x, y) in enumerate(zip(wx[1:], (370, 328, 268, 228, 212))))
    + ''.join(strip(x, 440, k >= 4) for k, x in enumerate(wx)) + T(400, 570, 'test strip turns positive only late', 's'))
put(U, 'term.13', title('A mast cell sends out signals')
    + rect(500, 70, 300, 520, '#f9d9c2', 0).replace('class="o"', 'class="o" style="stroke:none"') + T(670, 100, 'skin', 's')
    + circ(150, 310, 100, '#c9a0d8') + ''.join(dot(150 + 55 * math.cos(a), 310 + 55 * math.sin(a), 8, '#7b3f8c') for a in [k * math.pi / 3 for k in range(6)]) + circ(150, 310, 30, '#8a6ab0')
    + ''.join(circ(270 + k * 26, 250 + k * 14 + (k % 2) * 30, 7, '#7b3f8c') for k in range(0, 7, 1))
    + path('M440,80 L440,220 Q380,310 440,400 L440,560 L520,560 L520,400 Q580,310 520,220 L520,80Z', '#e87a7a')
    + ''.join(drop(560 + (k % 2) * 40, 270 + k * 40, .7) for k in range(3)) + arrow(530, 300, 600, 300)
    + T(150, 450, 'mast cell', 's') + T(300, 200, 'signals', 's') + T(470, 590, 'vessel widens', 's') + T(680, 480, 'fluid leaks out', 's'))
def tubes(x, y):
    b = rect(x, y + 40, 210, 14, '#a9794a', 3)
    for k, c in enumerate((RED, BLUE, YEL, GREEN)): b += rect(x + 12 + k * 48, y - 26, 26, 84, '#e8f6fb', 10) + rect(x + 14 + k * 48, y + 4, 22, 52, c, 8)
    return b
def milk_pot(x, y): return rect(x, y, 110, 70, STEEL, 10) + el(x + 55, y + 6, 55, 12, '#fff') + rect(x - 14, y + 16, 14, 8, STEEL, 3) + rect(x + 110, y + 16, 14, 8, STEEL, 3)
def curry(x, y):
    b = thin(x, y + 40, x + 10, y - 40, '#3b7a2c', 5)
    for k in range(5): b += el(x + 6 + (-1) ** k * 18, y + 30 - k * 18, 20, 8, '#4f9a3a', -30 * (-1) ** k)
    return b
fridge = (rect(260, 90, 300, 440, '#f3f5f8', 12) + rect(276, 106, 268, 408, '#e4f1f8', 4) + thin(276, 250, 544, 250, INK, 4) + thin(276, 390, 544, 390, INK, 4)
          + poly([(260, 90), (150, 130), (150, 500), (260, 530)], '#dfe6ee') + rect(158, 270, 12, 60, GREY, 3))
put(U, 'story.3', title('An old fridge, door open') + fridge + tubes(310, 160) + milk_pot(420, 305) + curry(340, 450) + T(410, 575, 'tubes, milk, curry leaves', 's'))
U = 'sci.body.keeping-balance.L5'
iron = g(path('M0,0 L270,0 Q262,-52 180,-92 L0,-92Z', '#c9ced8') + rect(-6, 0, 286, 18, '#8f95a3', 4)
    + f'<path d="M28,-92 Q28,-185 105,-185 Q170,-185 170,-92" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M28,-92 Q28,-185 105,-185 Q170,-185 170,-92" fill="none" stroke="#e8593b" stroke-width="22" stroke-linecap="round"/>'
    + circ(222, -40, 22, '#fff') + thin(222, -40, 232, -56, INK, 5) + circ(120, -62, 11, '#f6c744'), 90, 300)
put(U, 'flow.e3', tablebg() + rect(50, 330, 330, 26, '#d9d2c4', 4) + iron + T(215, 405, 'iron', 's') + T(215, 440, 'heat-proof place', 's')
    + rect(470, 90, 120, 210, '#2a2f45', 22) + rect(484, 120, 92, 150, '#fff6e0', 8) + T(530, 210, '0:00', 't') + T(530, 335, 'timer', 's')
    + rect(500, 390, 150, 110, '#fffdf5', 6) + thin(530, 390, 530, 500, '#e8593b', 3) + path('M670,470 L730,420 L742,432 L682,482Z', '#f6c744') + T(600, 545, 'notebook, pencil', 's'))
U = 'sci.body.kidneys-and-waste.L5'
put(U, 'term.17', rect(-10, 430, 820, 180, '#e9cf93', 0) + title('A desert rodent keeps her water')
    + path('M215,330 Q120,340 90,420 Q70,470 20,470', 'none', 9).replace('class="o"', 'class="o n"')
    + el(300, 340, 130, 85, '#d9b98a') + el(300, 350, 100, 50, '#e8cfa6') + drop(300, 345, 1.6) + el(240, 440, 60, 18, '#d9b98a', -8)
    + circ(430, 280, 58, '#d9b98a') + el(405, 228, 16, 30, '#d9b98a', -15) + dot(450, 270, 6) + circ(488, 292, 7, '#c0554a')
    + thin(488, 296, 540, 280, INK, 3) + thin(488, 300, 540, 310, INK, 3)
    + el(470, 350, 20, 12, '#d9b98a') + el(500, 346, 22, 11, '#f2d9a0', -20) + T(300, 520, 'water stays inside', 's') + T(300, 570, 'she hardly needs to drink', 's'))
U = 'sci.body.messages-in-the-body.L5'
put(U, 'term.8', title('The pituitary gland')
    + path('M60,60 Q400,-40 740,60 L740,150 Q400,90 60,150Z', '#f4b6c6') + path('M370,120 L370,250 L430,250 L430,120Z', '#e39ab0')
    + path('M300,230 Q290,370 370,380 L430,380 Q510,370 500,230 L470,260 Q400,300 330,260Z', '#f4efe2')
    + el(400, 322, 38, 28, '#e8593b') + arrow(600, 340, 462, 322) + T(640, 370, 'gland', 's')
    + circ(640, 450, 30, '#8bc34a') + T(640, 510, 'a pea, same size', 's') + T(150, 300, 'bone cup', 's') + arrow(200, 310, 292, 320) + T(520, 190, 'stalk', 's') + arrow(480, 190, 434, 190) + T(180, 110, 'brain above', 's'))
def hexr(cx, cy, r, f='#f2a516'): return poly([(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], f)
def ringmol(x, y, s=1):
    return g(poly([(44 + 26 * math.cos(math.radians(90 + 72 * k)), -36 - 26 * math.sin(math.radians(90 + 72 * k))) for k in range(5)], '#f2a516') + hexr(-26, 22, 26) + hexr(26, 22, 26) + hexr(0, -22, 26), x, y, s)
put(U, 'term.18', title('A small ring molecule gets in')
    + '<rect x="0" y="260" width="800" height="340" fill="#e3f4d8"/>' + f'<path d="M0,260 Q400,290 800,260" fill="none" stroke="{INK}" stroke-width="22"/><path d="M0,260 Q400,290 800,260" fill="none" stroke="#f4a6b8" stroke-width="14"/>'
    + ringmol(180, 160, 1.2) + arrow(250, 200, 330, 330) + ringmol(360, 360, .8)
    + circ(580, 440, 110, '#cfe8f7') + ''.join(f'<path d="M{480 + k * 20},{410 + (k % 2) * 40} q10,-30 20,0 q10,30 20,0" fill="none" stroke="#4aa3df" stroke-width="6" stroke-linecap="round"/>' for k in range(0, 5))
    + ''.join(f'<path d="M{490 + k * 24},{470 - (k % 2) * 30} q12,-34 24,0" fill="none" stroke="#e8593b" stroke-width="6" stroke-linecap="round"/>' for k in range(0, 4))
    + T(200, 245, 'small ring molecule', 's') + T(660, 240, 'cell skin', 's') + T(580, 580, 'coil of DNA', 's') + T(160, 480, 'inside the cell', 's'))
def bowl(x, y, r=60, f=STEEL): return f'<path class="o" d="M{x - r},{y} A{r},{r * .8} 0 0 0 {x + r},{y}Z" fill="{f}"/>' + el(x, y, r, 12, '#f2f4f8')
def rice(x, y, n=40, spread=70): return ''.join(el(x + spread * math.cos(k * 2.4) * math.sqrt(k / n), y + spread * .5 * math.sin(k * 2.4) * math.sqrt(k / n), 9, 4, '#fffdf2', (k * 37) % 180) for k in range(n))
put(U, 'flow.a4', tablebg() + title('What you need')
    + bowl(150, 200, 90) + rice(150, 192, 50, 70) + T(150, 280, 'rice', 's')
    + ''.join(bowl(110 + k * 110, 390, 44) for k in range(3)) + T(220, 450, 'small bowls', 's')
    + ''.join(rect(430 + k * 24, 130 + k * 14, 110, 66, '#fffdf5', 2) for k in range(3)) + T(520, 260, 'paper slips', 's')
    + rect(430, 360, 120, 90, '#e8593b', 28) + rect(580, 340, 120, 100, '#4aa3df', 28) + circ(660, 500, 34, '#f6c744') + T(560, 545, 'cushions, toys', 's'))
put(U, 'flow.c2', tablebg() + title('What you need')
    + rect(70, 120, 640, 60, '#fffdf5', 2) + rect(70, 210, 640, 60, '#fffdf5', 2) + T(390, 305, 'two long paper strips', 's')
    + rect(70, 350, 420, 54, '#f6c744', 4) + ''.join(thin(90 + k * 20, 350, 90 + k * 20, 350 + (28 if k % 5 == 0 else 16), INK, 3) for k in range(0, 20)) + T(280, 440, 'ruler', 's')
    + rect(520, 400, 190, 130, '#fffdf5', 4) + T(615, 565, 'sheet of paper', 's'))

# =========================================================
# skeleton
# =========================================================
U = 'sci.body.skeleton.L5'
put(U, 'term.5', title('Heart and gut work while we sleep')
    + heart_ic(220, 300, 3) + moon_ic(360, 190, 1.2) + T(220, 450, 'heart', 's') + gut_ic(580, 290, 2.2) + moon_ic(700, 170, 1.2) + T(580, 450, 'gut', 's'))
def arms(x0, n, y, ln, step=44, col='#e8593b'):
    return ''.join(thin(x0 + k * step, y, x0 + k * step + 8, y - ln, INK, 9) + thin(x0 + k * step, y, x0 + k * step + 8, y - ln, col, 4) + circ(x0 + k * step + 10, y - ln - 4, 9, col) for k in range(n))
def thick(y): return rect(60, y, 680, 40, '#d9b98a', 18)
def thinth(y, off=0): return f'<line x1="{60 + off}" y1="{y}" x2="{740 + off}" y2="{y}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' + ''.join(circ(80 + k * 40 + off, y, 6, '#4aa3df') for k in range(16))
put(U, 'term.7', title('Thick threads reach for thin threads')
    + thinth(140) + arms(100, 14, 250, 50) + thick(250) + T(400, 340, 'far apart', 's')
    + thinth(400, 30) + arms(100, 14, 500, 96) + thick(500) + T(400, 565, 'pulled closer', 's') + arrow(640, 372, 560, 372))
def tok(x, y, s=1): return ''.join(circ(x + k * 26 * s, y, 11 * s, c) for k, c in enumerate((GREEN, YEL, ORG)))
put(U, 'term.8', title('A fuel token lets go of the thin thread')
    + thinth(120) + thick(240) + thin(300, 240, 322, 135, INK, 14) + thin(300, 240, 322, 135, '#e8593b', 8) + circ(325, 122, 18, '#e8593b') + T(560, 190, 'arm holds on', 's')
    + thinth(370) + thick(520) + thin(300, 520, 295, 440, INK, 14) + thin(300, 520, 295, 440, '#e8593b', 8) + circ(292, 425, 18, '#e8593b') + tok(350, 440) + dpath('M342,440 L318,432', INK, 3, True)
    + T(560, 470, 'token arrives:', 's') + T(560, 497, 'arm lets go', 's'))
nose = path('M0,0 Q-30,60 -40,90 Q-10,100 20,96 Q30,70 4,40Z', '#f2c9a0') + circ(-10, 88, 6, '#c9906a')
ear = path('M0,0 Q-50,0 -50,60 Q-50,110 0,110 Q40,100 30,60 Q20,10 0,0Z', '#f2c9a0') + path('M-4,25 Q-28,40 -22,66 Q-16,90 0,86', 'none')
put(U, 'term.11', title('A smooth cap, like in the nose and ear')
    + rect(60, 250, 170, 70, '#f4efe2', 24) + circ(250, 285, 64, '#f4efe2') + f'<path d="M258,215 A72,72 0 0 1 258,355" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M258,215 A72,72 0 0 1 258,355" fill="none" stroke="#bfe3f5" stroke-width="22" stroke-linecap="round"/>'
    + T(160, 430, 'end of a bone', 's') + T(330, 160, 'smooth pale cap', 's') + arrow(350, 175, 335, 225)
    + g(nose, 510, 230, 1.4) + T(510, 430, 'nose', 's') + g(ear, 680, 220, 1.4) + T(680, 430, 'ear', 's'))
put(U, 'term.12', title('Inside a joint')
    + rect(250, 60, 300, 150, '#f4efe2', 30) + rect(250, 195, 300, 22, '#bfe3f5', 4) + rect(250, 217, 300, 22, '#fff3a8', 0) + rect(250, 239, 300, 22, '#bfe3f5', 4) + rect(250, 261, 300, 150, '#f4efe2', 30)
    + '<rect x="215" y="150" width="370" height="140" rx="30" fill="none" stroke="#d9546a" stroke-width="8" stroke-dasharray="14 8"/>'
    + T(130, 120, 'bone end', 's') + T(670, 120, 'bone end', 's') + T(110, 215, 'smooth cap', 's') + arrow(170, 215, 245, 206) + T(690, 232, 'thin liquid', 's') + arrow(640, 228, 556, 228) + T(670, 330, 'closed bag', 's') + arrow(640, 316, 588, 285))
put(U, 'term.13', title('A ring of bone turns round a peg')
    + f'<circle cx="400" cy="320" r="150" fill="none" stroke="{INK}" stroke-width="64"/><circle cx="400" cy="320" r="150" fill="none" stroke="#f4efe2" stroke-width="56"/>'
    + path('M365,455 L365,360 Q365,300 400,300 Q435,300 435,360 L435,455Z', '#e9dfc4')
    + path('M130,200 A190,190 0 0 1 300,110', 'none', 8, '#e8593b', 'marker-end="url(#a)"') + T(400, 575, 'top of the neck, seen from above', 's') + T(400, 330, 'peg', 's') + T(170, 110, 'ring turns', 's'))
put(U, 'flow.a2', tablebg() + title('What you need')
    + rect(70, 260, 300, 24, '#8a5a3a', 4) + thin(90, 284, 90, 480, '#8a5a3a', 14) + thin(350, 284, 350, 480, '#8a5a3a', 14) + T(220, 520, 'table', 's')
    + thin(540, 380, 540, 500, '#a9794a', 12) + thin(660, 380, 660, 500, '#a9794a', 12) + rect(520, 360, 160, 24, '#a9794a', 4) + thin(520, 360, 520, 240, '#a9794a', 12) + rect(510, 230, 24, 14, '#a9794a', 2) + T(600, 545, 'chair', 's')
    + f'<path class="o" d="M150,110 L290,110 L275,262 L165,262Z" fill="{STEEL}"/>' + f'<path d="M158,150 L282,150 L275,262 L165,262Z" fill="#8fd0f2" stroke="{INK}" stroke-width="4"/>' + T(220, 98, 'steel tumbler of water', 's'))
put(U, 'flow.a3', tablebg() + title('What you need')
    + rect(70, 140, 150, 110, '#fffdf5', 6) + thin(100, 140, 100, 250, '#e8593b', 3) + path('M240,230 L330,160 L342,172 L252,242Z', '#f6c744') + T(190, 290, 'notebook, pencil', 's')
    + rect(450, 90, 200, 400, '#a9794a', 6) + rect(468, 110, 70, 150, '#8a5a3a', 4) + rect(562, 110, 70, 150, '#8a5a3a', 4) + circ(500, 330, 12, '#f6c744') + T(550, 540, 'a door', 's'))
put(U, 'flow.a4', tablebg() + title('What you need')
    + el(190, 230, 100, 120, '#e8593b') + poly([(180, 345), (200, 345), (190, 365)], '#e8593b') + thin(190, 365, 190, 400, INK, 3) + T(190, 440, 'round balloon', 's')
    + rect(330, 210, 110, 24, STEEL, 6) + rect(380, 130, 24, 80, STEEL, 4) + path('M330,222 L300,222 Q290,222 290,236 L290,270 L326,270 L326,236Z', STEEL) + circ(392, 126, 18, '#e8593b') + drop(310, 320, .7) + T(380, 380, 'tap', 's')
    + rect(120, 480, 560, 50, '#f6c744', 4) + ''.join(thin(140 + k * 20, 480, 140 + k * 20, 480 + (26 if k % 5 == 0 else 14), INK, 3) for k in range(0, 27)) + T(400, 570, 'ruler', 's'))

# =========================================================
# chemistry-style helpers
# =========================================================
AC = {'H': '#ffffff', 'O': '#e8593b', 'C': '#8a8f9c', 'N': '#4aa3df', 'S': '#f6c744', 'Cl': '#7ab648', 'Na': '#b27ec2'}
def bond(a, b, w=9): return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
def dbond(a, b, w=5):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * 6, dx / L * 6
    return ''.join(f'<line x1="{a[0] + k * nx}" y1="{a[1] + k * ny}" x2="{b[0] + k * nx}" y2="{b[1] + k * ny}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>' for k in (-1, 1))
def mol(atoms, bonds, r=None):
    """atoms: {id: (el, x, y)}; bonds: [(a, b)] or (a, b, 2) for a double bond"""
    b = ''
    for bd in bonds:
        p, q = (atoms[bd[0]][1], atoms[bd[0]][2]), (atoms[bd[1]][1], atoms[bd[1]][2])
        b += dbond(p, q) if len(bd) > 2 else bond(p, q)
    for e, x, y in atoms.values():
        rr = r or (26 if e == 'C' else 20 if e == 'H' else 24)
        b += atom(x, y, rr, AC[e], e, int(rr * .95))
    return b
def water(x, y, s=1, rot=0):
    return g(mol({'o': ('O', 0, 0), 'a': ('H', -34, 30), 'b': ('H', 34, 30)}, [('o', 'a'), ('o', 'b')]), x, y, s, rot)
def glass(x, y, w, h, f, level=.75, extra=''):
    top = y + h * (1 - level)
    return f'<path d="M{x},{top} L{x + w * .06},{y + h} L{x + w * .94},{y + h} L{x + w},{top}Z" fill="{f}" stroke="none"/>' + f'<path class="o" d="M{x - 4},{y} L{x + w * .06},{y + h} L{x + w * .94},{y + h} L{x + w + 4},{y}" fill="none"/>' + extra
def lemon(x, y, s=1): return g(el(0, 0, 60, 44, '#ffe14a') + path('M58,0 L72,-4 L66,8Z', '#ffe14a') + path('M-58,0 L-72,-4 L-66,8Z', '#ffe14a') + dot(-20, -12, 3, '#e8c020') + dot(14, 10, 3, '#e8c020'), x, y, s)
def lemon_half(x, y, s=1):
    b = circ(0, 0, 50, '#ffe14a') + circ(0, 0, 40, '#fff3a8')
    for k in range(8): b += thin(0, 0, 40 * math.cos(k * math.pi / 4), 40 * math.sin(k * math.pi / 4), '#f0d040', 3)
    return g(b, x, y, s)
def flame(x, y, s=1): return g(path('M0,-60 C20,-30 36,-14 30,14 C26,34 -26,34 -30,14 C-34,-8 -14,-18 -8,-40 C0,-30 0,-48 0,-60Z', '#f28c28') + path('M0,-24 C10,-8 18,0 14,16 C10,28 -10,28 -14,16 C-18,2 -4,-6 0,-24Z', '#ffe14a'), x, y, s)
def jar(x, y, w, h, body='#e8f6fb', lid='#c9ced8'): return rect(x, y, w, h, body, 14) + rect(x - 4, y - 18, w + 8, 24, lid, 6)
def enzyme(x, y, s=1): return g(path('M-60,-40 C-30,-70 40,-70 60,-40 C70,-10 20,0 30,20 C40,50 -50,60 -60,30 C-70,10 -30,0 -60,-40Z', '#9b59b6') + dot(-14, -24, 5, '#fff') + dot(8, -30, 5, '#fff'), x, y, s)
def hexring(cx, cy, r, f='#fff3c9', w=4):
    pts = [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]
    return poly(pts, f)

# =========================================================
# chemical reactions
# =========================================================
U = 'sci.changes.chemical-reactions.L5'
put(U, 'summary', title('Changes you can see around you')
    + el(150, 440, 130, 44, '#fff') + el(150, 436, 98, 28, '#f6f2e8') + path('M110,430 Q150,380 190,430 Q150,440 110,430Z', '#a0703a') + T(150, 520, 'plate', 's')
    + glass(300, 330, 130, 130, '#cfe8f7', .85) + path('M330,400 Q365,360 400,400 Q365,410 330,400Z', '#fff3b8') + T(365, 495, 'apple in water', 's')
    + g(path('M0,0 L110,0 L110,12 L0,12Z', '#b5651d') + circ(0, 6, 14, '#8a4a10') + dot(30, 5, 3, '#5a2a08') + dot(70, 7, 4, '#5a2a08') + dot(90, 4, 3, '#d9884a'), 500, 530, 1, -6) + T(560, 585, 'rusty nail', 's')
    + rect(480, 430, 140, 8, '#e0b878', 3) + circ(480, 434, 11, '#b23a2a') + T(560, 475, 'matchstick', 's')
    + circ(590, 215, 125, '#fff') + poly([(590, 135), (520, 260), (660, 260)], '#fff3c9') + T(590, 125, 'fuel', 's') + T(500, 285, 'oxygen', 's') + T(682, 285, 'heat', 's')
    + circ(440, 330, 10, '#fff') + circ(410, 365, 6, '#fff'))
def clock2(x, y, r, fast):
    b = circ(x, y, r, '#fff') + thin(x, y, x, y - r * .6, INK, 5) + thin(x, y, x + r * .5, y + (r * .3 if fast else -r * .3), INK, 5) + dot(x, y, 5)
    return b + (''.join(thin(x + r + 12 + k * 10, y - 20 + k * 20, x + r + 36 + k * 10, y - 20 + k * 20, INK, 3) for k in range(3)) if fast else '')
brinjal = g(path('M-60,20 C-80,-20 -30,-50 30,-30 C80,-10 90,30 40,40 C0,48 -40,50 -60,20Z', '#6a3a8a') + path('M-60,20 L-76,2 L-52,-4Z', '#4f9a3a') + el(20, 10, 22, 10, '#e8d9a0', -10), 0, 0)
gate = ''.join(rect(30 + k * 36, 330, 14, 190, '#8a6a58', 2) for k in range(6)) + rect(20, 360, 230, 14, '#8a6a58', 2) + rect(20, 470, 230, 14, '#8a6a58', 2)
put(U, 'term.19', title('Fast change and slow change')
    + clock2(150, 160, 70, True) + T(150, 270, 'minutes', 's') + g(brinjal, 160, 410, 1) + T(160, 520, 'cut brinjal browns', 's')
    + clock2(560, 160, 70, False) + T(560, 270, 'years', 's') + g(gate, 440, 0, 1) + T(560, 570, 'iron gate rusts', 's'))
bead = lambda x, y, c: circ(x, y, 22, c)
put(U, 'term.26', title('A helper that stays unchanged')
    + bead(140, 200, RED) + bead(250, 200, BLUE) + helper(195, 310, 1.1) + T(195, 380, 'helper', 's') + arrow(300, 250, 380, 250)
    + bead(440, 200, RED) + bead(484, 200, BLUE) + helper(462, 290, 1.1) + T(462, 380, 'beads join', 's') + arrow(540, 250, 620, 250)
    + bead(690, 160, RED) + bead(734, 160, BLUE) + helper(700, 400, 1.1) + T(700, 470, 'helper steps away', 's') + T(700, 510, 'looking the same', 's') + T(400, 570, '', 's'))
put(U, 'term.38', title('Does something leave the log?')
    + f'<rect class="o" x="150" y="360" width="460" height="120" rx="20" fill="#a9794a"/>' + circ(610, 420, 62, '#c8975a') + circ(610, 420, 46, '#d9ad72') + circ(610, 420, 28, '#c8975a') + circ(610, 420, 10, '#a9794a')
    + ''.join(dpath(f'M{260 + k * 100},340 C{230 + k * 100},290 {290 + k * 100},260 {260 + k * 100},200 C{240 + k * 100},160 {290 + k * 100},130 {270 + k * 100},100', '#9aa6b5', 5) for k in range(3)) + T(400, 550, 'imagine a wisp of mist leaving', 's'))
put(U, 'story.2', title('Under the leaves')
    + rect(-10, 330, 820, 280, '#6b4a2e', 0) + ''.join(el(60 + k * 70, 380 + (k % 3) * 50, 30, 12, '#4a3220', k * 20) for k in range(11)) + ''.join(el(100 + k * 90, 540 - (k % 2) * 30, 34, 12, '#4a3220', -k * 20) for k in range(8))
    + ''.join(f'<path d="M{150 + k * 90},{390 + (k % 3) * 40} q40,-25 80,5 q30,15 70,-10 M{200 + k * 90},{410 + (k % 3) * 40} q20,-30 50,-14" fill="none" stroke="#fffdf5" stroke-width="3.5" stroke-linecap="round"/>' for k in range(0, 6))
    + poly([(40, 320), (440, 240), (480, 300), (80, 360)], '#7ab648') + ''.join(el(120 + k * 70, 320 - k * 14, 36, 14, ['#5fae4a', '#e8a33a', '#8a5a3a'][k % 3], -10) for k in range(5))
    + thin(520, 400, 300, 280, '#8a5a3a', 14) + T(620, 520, 'white threads of fungus', 's').replace('620', '600') + arrow(540, 495, 470, 440))

# =========================================================
# kitchen science
# =========================================================
U = 'sci.changes.kitchen-science.L5'
def bag(x, y, mould=False):
    b = rect(x, y, 120, 150, '#eef7fb', 10, 'fill-opacity=".8"') + circ(x + 60, y + 85, 42, '#e8c27a') + circ(x + 60, y + 85, 30, '#f0d194')
    if mould: b += ''.join(circ(x + 60 + dx, y + 85 + dy, r, '#6b8f6a') for dx, dy, r in ((-14, -8, 8), (10, 6, 10), (-6, 16, 6), (20, -14, 6)))
    return b + thin(x + 10, y + 10, x + 110, y + 10, INK, 6)
put(U, 'summary', title('Oil keeps pickle safe; air spoils chapati')
    + jar(60, 140, 190, 330, '#fbe7d0') + rect(64, 144, 182, 58, '#f6c744', 10, 'fill-opacity=".85"') + ''.join(el(100 + (k % 4) * 38, 270 + (k // 4) * 50, 22, 16, ['#e8a33a', '#d9532b'][k % 2]) for k in range(12))
    + T(155, 520, 'mango pickle, oil on top', 's') + ''.join(bag(300 + (k % 3) * 160, 130 + (k // 3) * 220, k == 4).replace('', '') for k in range(5)) + T(540, 590, 'five bags, one has gone mouldy', 's'))
BC = [RED, BLUE, GREEN, YEL, ORG, '#9b59b6']
def along(fn, n, r, cols=None, t0=0, t1=1, link=True):
    pts = [fn(t0 + (t1 - t0) * k / (n - 1)) for k in range(n)]
    cols = cols or BC
    b = wl(pts, INK, 5) if link else ''
    return b + ''.join(circ(x, y, r, cols[i % len(cols)]) for i, (x, y) in enumerate(pts))
fold = lambda t: (400 + 250 * math.sin(2 * math.pi * (1.5 * t) + .3), 330 + 150 * math.sin(2 * math.pi * (2.2 * t) + .9))
put(U, 'term.2', title('A long chain folds into a shape') + along(fold, 46, 13) + T(400, 560, 'one long chain, folded', 's'))
loopn = lambda t: (400 + 230 * math.cos(2 * math.pi * t), 320 + 160 * math.sin(2 * math.pi * t))
put(U, 'term.3', title('A necklace of amino acid beads') + along(loopn, 20, 24, ['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#9b59b6'], 0, .95, False) + wl([loopn(k / 200 * .95) for k in range(0, 201)], INK, 4) + along(loopn, 20, 24, ['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#9b59b6'], 0, .95, False) + T(400, 330, 'each bead: one amino acid', 's'))
put(U, 'term.9', title('Atoms joined by bonds')
    + mol({'c1': ('C', 280, 300), 'c2': ('C', 400, 250), 'o': ('O', 400, 130), 'h1': ('H', 150, 300), 'h2': ('H', 280, 190), 'h3': ('H', 280, 410), 'n': ('N', 520, 320), 'h4': ('H', 610, 250), 'h5': ('H', 610, 400)}, [('c1', 'c2'), ('c2', 'o', 2), ('c1', 'h1'), ('c1', 'h2'), ('c1', 'h3'), ('c2', 'n'), ('n', 'h4'), ('n', 'h5')])
    + T(400, 520, 'each line is a bond', 's'))
def nose_ic(x, y, s=1): return g(path('M0,-50 Q-8,10 -34,44 Q-16,56 6,52 Q30,54 34,44 Q16,10 12,-50Z', '#f2c9a0') + circ(-12, 40, 5, '#c9906a') + circ(18, 40, 5, '#c9906a'), x, y, s)
def tongue_ic(x, y, s=1):
    return g(path('M-60,-30 Q-60,60 0,70 Q60,60 60,-30Z', '#f08a99') + thin(0, -30, 0, 40, '#d9657a', 4) + ''.join(dot(-30 + (k % 3) * 30, -5 + (k // 3) * 24, 4, '#e8708a') for k in range(9)), x, y, s)
def eye_ic(x, y, s=1): return g(path('M-60,0 Q0,-50 60,0 Q0,50 -60,0Z', '#fff') + circ(0, 0, 24, '#6a8a3a') + circ(0, 0, 10, INK) + dot(-6, -8, 4, '#fff'), x, y, s)
put(U, 'term.10', title('Nose, tongue and eye all send in news')
    + nose_ic(150, 280, 1.6) + tongue_ic(400, 290, 1.5) + eye_ic(650, 290, 1.6)
    + arrow(120, 130, 140, 200) + arrow(400, 130, 400, 200) + arrow(650, 130, 650, 220)
    + T(150, 480, 'nose', 's') + T(400, 480, 'tongue', 's') + T(650, 480, 'eye', 's'))
put(U, 'term.11', title('A taste bud on the tongue')
    + g(tongue_ic(0, 0, 1), 200, 330, 2.1) + circ(560, 300, 170, '#fff').replace('fill="#fff"', 'fill="#fde8ea"')
    + path('M560,170 C610,190 640,260 620,330 C600,400 520,400 500,330 C480,260 510,190 560,170Z', '#f2a0b0') + path('M545,168 L575,168 L568,200 L552,200Z', '#fde8ea')
    + ''.join(el(560 + dx, 320 + dy, 11, 28, '#e8708a', 0) for dx, dy in ((-34, 10), (-12, 20), (12, 20), (34, 10))) + T(560, 140, 'pore', 's') + T(560, 500, 'one taste bud', 's') + dpath('M300,260 L420,230', INK, 3, False))
def chilli(x, y, s=1): return g(path('M-110,-10 C-60,-50 40,-40 100,30 C108,46 96,50 84,44 C30,10 -50,20 -110,-10Z', '#d63a2a') + path('M-110,-10 L-128,-22 L-116,-34 L-100,-18Z', '#4f9a3a'), x, y, s)
put(U, 'term.15', title('A chilli and its heat molecule') + chilli(280, 190, 1.4) + T(250, 330, 'chilli', 's') + arrow(420, 200, 480, 280) + g(hexring(0, 0, 50, '#ffe0d0') + atom(50, 0, 12, '#8a8f9c') + atom(-50, 0, 12, '#8a8f9c') + atom(25, 43, 12, '#8a8f9c') + atom(-25, 43, 12, '#8a8f9c') + atom(25, -43, 12, '#8a8f9c') + atom(-25, -43, 12, '#8a8f9c') + bond((50, 0), (120, 40)) + bond((120, 40), (180, 0)) + atom(120, 40, 14, '#e8593b') + atom(180, 0, 14, '#4aa3df'), 500, 400, 1.3) + T(600, 520, 'the molecule that burns', 's'))
put(U, 'term.16', title('A mint leaf and its cool molecule') + g(el(0, 0, 100, 56, '#5fae4a', -20) + thin(-90, 30, 90, -30, '#2f7a2a', 4) + ''.join(thin(-40 + k * 30, 14 - k * 9, -20 + k * 34, -26 - k * 9, '#2f7a2a', 3) for k in range(-1, 3)), 220, 220, 1.3) + T(220, 340, 'mint leaf', 's')
    + arrow(360, 220, 430, 280) + g(hexring(0, 0, 50, '#d8f0e0') + ''.join(atom(50 * math.cos(math.radians(60 * k)), 50 * math.sin(math.radians(60 * k)), 12, '#8a8f9c') for k in range(6)) + bond((50, 0), (110, -40)) + atom(110, -40, 14, '#e8593b'), 530, 400, 1.3) + T(600, 520, 'the molecule that feels cool', 's'))
put(U, 'term.25', title('A mould sends out tiny spores')
    + path('M130,360 Q130,280 220,280 L580,280 Q670,280 670,360 L670,520 L130,520Z', '#e8c27a') + ''.join(circ(250 + (k % 4) * 90 + (k // 4) * 25, 360 + (k // 4) * 45, 24 + (k % 3) * 5, '#6b8f6a') for k in range(8))
    + ''.join(dot(150 + k * 53 + (k % 3) * 20, 240 - (k % 4) * 45, 5, '#4a6a4a') for k in range(11)) + T(400, 575, 'bread mould and its spores', 's'))
put(U, 'term.26', title('An enzyme cuts a long molecule')
    + along(lambda t: (60 + 300 * t, 300), 8, 20, BC, 0, 1) + along(lambda t: (440 + 300 * t, 300), 8, 20, BC, 0, 1) + enzyme(400, 220, 1.1) + T(400, 400, 'enzyme', 's') + T(400, 520, 'one chain becomes two', 's'))
put(U, 'term.27', title('Oxygen reaches the oil')
    + jar(300, 250, 200, 260, '#fbe7d0') + rect(304, 254, 192, 250, '#f6c744', 10, 'fill-opacity=".85"') + T(400, 560, 'oil in a jar', 's')
    + ''.join(arrow(*a) + T(a[0] + (-24 if a[0] < 400 else 24), a[1] - 6, 'O₂', 's') for a in ((130, 180, 290, 260), (130, 330, 292, 330), (670, 180, 510, 260), (670, 330, 508, 330))))
put(U, 'term.28', title('Rice gone sour') + ''.join(dpath(f'M{330 + k * 70},230 C{300 + k * 70},190 {360 + k * 70},170 {330 + k * 70},120', '#7ab648', 6) for k in range(3)) + T(400, 100, 'sour smell', 's')
    + f'<path class="o" d="M200,300 A200,170 0 0 0 600,300Z" fill="#c9ced8"/>' + el(400, 300, 200, 30, '#fffdf2') + ''.join(el(280 + k * 24 + (k % 3) * 8, 290 + (k % 4) * 6, 12, 5, '#fffdf2', k * 35) for k in range(15)) + T(400, 560, 'bowl of old rice', 's'))
put(U, 'term.32', title('From sour to plain to soapy')
    + '<defs><linearGradient id="ph" x1="0" x2="1"><stop offset="0" stop-color="#f6c744"/><stop offset=".5" stop-color="#7ab648"/><stop offset="1" stop-color="#4aa3df"/></linearGradient></defs>'
    + f'<rect class="o" x="130" y="260" width="540" height="60" rx="30" fill="url(#ph)"/>' + lemon(100, 160, 1) + rect(640, 120, 100, 60, '#bfe3f5', 14) + T(690, 160, 'soap', 's') + T(150, 380, 'sour', 's') + T(400, 380, 'plain', 's') + T(650, 380, 'soapy', 's'))
put(U, 'term.36', title('Read the label')
    + jar(250, 130, 300, 400, '#f3e6c8') + rect(270, 260, 260, 220, '#fffdf5', 6) + T(400, 300, 'Ingredients', 's') + ''.join(thin(300, 340 + k * 36, 380 + (k % 3) * 40, 340 + k * 36, '#3a3f66', 4) for k in range(4)) + T(400, 570, 'a jar label', 's'))
put(U, 'term.37', title('Waves go into the food')
    + rect(120, 150, 560, 330, '#e6e9f0', 20) + rect(150, 180, 380, 270, '#2a2f45', 10) + rect(560, 190, 90, 250, '#c9ced8', 8) + circ(605, 230, 18, '#f6c744') + circ(605, 290, 18, '#e8593b')
    + bowl(340, 380, 80, '#fffdf5') + ''.join(wl([(260 + k * 60 + 12 * math.sin(i / 9), 200 + i) for i in range(0, 130, 4)], '#ffd84a', 5) for k in range(3)) + T(400, 540, 'microwave oven', 's'))
def plate(x, y, rx=200, ry=60): return el(x, y, rx, ry, '#fff') + el(x, y - 4, rx * .72, ry * .65, '#f6f2e8')
def food_pile(x, y):
    return el(x - 70, y - 20, 50, 26, '#e8c27a') + el(x + 10, y - 26, 44, 24, '#f6c744') + ''.join(circ(x + 70 + k * 12, y - 20 - (k % 2) * 8, 14, ['#e8593b', '#7ab648', '#f28c28'][k % 3]) for k in range(3))
put(U, 'term.40', title('A plate with a sparkle of vitamin') + plate(400, 360) + food_pile(400, 380) + spark(580, 200, 2) + spark(250, 180, 1.3) + spark(500, 130, 1) + T(400, 520, 'vitamin', 't').replace('class="t"', 'class="t"'))
cob = g(el(0, 0, 40, 130, '#f6c744') + ''.join(circ(-20 + (k % 3) * 20, -100 + (k // 3) * 22, 8, '#fbd95a') for k in range(30)) + path('M-30,120 Q-60,40 -50,-60 Q-20,40 0,120Z', '#7ab648') + path('M30,120 Q60,40 50,-60 Q20,40 0,120Z', '#5fae4a'), 0, 0, 1, 30)
put(U, 'term.41', title('Maize has niacin') + g(cob, 250, 320, 1.1) + T(250, 540, 'maize cob', 's') + rect(520, 250, 110, 200, '#8a5a3a', 20) + rect(545, 220, 60, 36, '#f4efe2', 6) + rect(530, 300, 90, 90, '#fffdf5', 4) + T(575, 355, 'niacin', 's').replace('class="s"', 'class="s" style="font-size:18px"') + T(575, 500, 'a small bottle', 's'))
potato = el(220, 330, 120, 80, '#c8975a', -10) + ''.join(dot(180 + k * 30, 300 + (k % 2) * 40, 5, '#8a6a3a') for k in range(4))
put(U, 'term.42', title('A potato holds chains of sugar units') + potato + T(220, 470, 'potato', 's')
    + arrow(360, 330, 440, 330) + ''.join(hexring(470 + k * 56, 270 + (k % 2) * 40, 26, '#ffe98a') for k in range(0, 5)) + wl([(470 + k * 56, 270 + (k % 2) * 40) for k in range(5)], INK, 4) + ''.join(hexring(470 + k * 56, 270 + (k % 2) * 40, 26, '#ffe98a') for k in range(5)) + T(600, 400, 'a chain of sugar units', 's'))
put(U, 'term.43', title('Food carries protein and vitamins') + plate(400, 370, 220, 70) + food_pile(400, 390)
    + T(150, 180, 'protein', 's') + arrow(190, 195, 330, 330) + T(650, 180, 'vitamins', 's') + arrow(620, 195, 500, 330) + spark(560, 270, 1.2))
put(U, 'term.44', title('Salt and milk carry minerals')
    + glass(470, 250, 170, 230, '#fffdf5', .85) + T(555, 520, 'milk', 's') + el(220, 430, 130, 30, '#fff') + ''.join(dot(180 + (k * 37) % 80, 420 + (k * 19) % 24, 3, '#fff').replace('fill="#fff"', 'fill="#c9ced8"') for k in range(14)) + path('M170,430 Q220,330 270,430Z', '#fffdf5') + T(220, 520, 'a pinch of salt', 's'))

# =========================================================
# reversible and irreversible
# =========================================================
U = 'sci.changes.reversible-and-irreversible.L5'
def twoatoms(x, y, c1, c2, l1='', l2=''): return bond((x - 28, y), (x + 28, y), 8) + atom(x - 28, y, 24, c1, l1) + atom(x + 28, y, 24, c2, l2)
put(U, 'term.1', title('Atoms swap partners')
    + twoatoms(150, 200, RED, BLUE) + twoatoms(150, 400, YEL, GREEN) + arrow(280, 300, 400, 300)
    + twoatoms(560, 200, RED, YEL) + twoatoms(560, 400, BLUE, GREEN) + T(150, 480, 'before', 's') + T(560, 480, 'after', 's'))
logs = rect(260, 400, 300, 50, '#8a5a3a', 14) + rect(260, 440, 300, 50, '#a9794a', 14) + g(rect(0, 0, 300, 50, '#8a5a3a', 14), 240, 420, 1, 0)
put(U, 'term.7', title('A fire needs air coming in')
    + logs + flame(400, 380, 2) + arrow(80, 480, 250, 460) + arrow(720, 480, 570, 460) + T(120, 440, 'air in', 's') + T(680, 440, 'air in', 's') + T(400, 560, 'wood burning', 's'))
put(U, 'term.9', title('Burning makes gas you cannot see')
    + logs + flame(400, 380, 1.8) + ''.join(dpath(f'M{330 + k * 70},250 C{310 + k * 70},200 {350 + k * 70},170 {330 + k * 70},110', '#6b7a90', 5, True) for k in range(3)) + T(400, 560, 'invisible gas rises', 's'))
put(U, 'term.17', title('A furnace glows at the bottom')
    + poly([(300, 110), (500, 110), (540, 470), (260, 470)], '#b0643a') + rect(240, 80, 320, 40, '#8a4a28', 6) + poly([(266, 400), (534, 400), (540, 470), (260, 470)], '#ff8a2a') + poly([(290, 430), (510, 430), (520, 470), (280, 470)], '#ffd84a')
    + rect(220, 470, 360, 40, '#8a8f9c', 6) + wl([(400, 80), (390, 40), (410, 10)], '#9aa6b5', 8) + T(400, 560, 'glowing metal at the base', 's'))
put(U, 'term.18', title('A long chain folds into a shape') + along(fold, 46, 13) + T(400, 560, 'one long chain, folded', 's'))
sug = lambda x, y: hexring(x, y, 26, '#ffe98a')
put(U, 'term.19', title('Rice grain, sugar-unit chain') + el(200, 300, 80, 44, '#fffdf2', -20) + T(200, 400, 'rice grain', 's') + arrow(300, 300, 380, 300)
    + wl([(430 + k * 60, 240 + (k % 2) * 50) for k in range(6)], INK, 4) + ''.join(sug(430 + k * 60, 240 + (k % 2) * 50) for k in range(6)) + T(580, 400, 'chain of sugar units', 's'))
put(U, 'term.23', title('An enzyme cuts a long molecule')
    + along(lambda t: (60 + 300 * t, 300), 8, 20, BC, 0, 1) + along(lambda t: (440 + 300 * t, 300), 8, 20, BC, 0, 1) + enzyme(400, 220, 1.1) + T(400, 400, 'enzyme', 's') + T(400, 520, 'one chain becomes two', 's'))
put(U, 'term.26', title('A tiny plus-charged dot hops across')
    + mol({'o': ('O', 190, 300), 'a': ('H', 150, 350), 'b': ('H', 230, 350)}, [('o', 'a'), ('o', 'b')]) + mol({'n': ('N', 610, 300), 'c': ('H', 570, 350), 'd': ('H', 650, 350)}, [('n', 'c'), ('n', 'd')])
    + dpath('M230,260 Q400,120 560,260', INK, 4, True) + circ(400, 190, 22, '#fff') + T(400, 200, '+', 't') + T(400, 440, 'a plus-charged dot moves', 's'))
box = lambda x, y, coins: rect(x, y, 260, 200, '#d9b98a', 10) + ''.join(circ(x + 40 + (k % 4) * 60, y + 50 + (k // 4) * 60, 22, '#f6c744' if c == 'H' else '#c9ced8') + T(x + 40 + (k % 4) * 60, y + 58 + (k // 4) * 60, c, 's') for k, c in enumerate(coins))
put(U, 'term.31', title('Coins: neat and mixed') + box(100, 170, 'HHHHHHHH') + T(230, 420, 'all heads', 's') + box(440, 170, 'HTTHTHHT') + T(570, 420, 'mixed up', 's'))
put(U, 'term.34', title('A potter\'s kiln')
    + path('M170,480 L170,280 A230,150 0 0 1 630,280 L630,480Z', '#c0653a') + path('M270,480 L270,300 A130,110 0 0 1 530,300 L530,480Z', '#3a2a22')
    + ''.join(el(300 + k * 66, 440 - (k % 2) * 0, 26, 36, '#d9884a') + el(300 + k * 66, 396, 18, 8, '#c0653a') for k in range(4)) + ''.join(el(330 + k * 66, 350, 22, 30, '#d9884a') for k in range(3)) + rect(150, 480, 500, 30, '#8a8f9c', 4) + T(400, 560, 'pots stacked inside', 's'))
put(U, 'term.35', title('A fired pot and a tile')
    + path('M170,230 Q110,300 170,420 Q220,470 280,420 Q340,300 280,230Z', '#c0653a') + el(225, 230, 55, 14, '#a9502a') + T(225, 520, 'fired pot', 's')
    + g(rect(0, 0, 220, 36, '#c0653a', 4) + rect(0, 0, 220, 14, '#d9884a', 4), 450, 360, 1, -8) + T(560, 520, 'tile', 's'))
put(U, 'term.37', title('A gene is one stretch of DNA')
    + rect(300, 215, 190, 170, '#ffe98a', 12, 'opacity=".9"') + rungs
    + wl(sine(80, 300, 640, 52, 170, 0, 4), '#4aa3df', 8) + wl(sine(80, 300, 640, 52, 170, math.pi, 4), '#e8593b', 8)
    + T(395, 430, 'gene', 't') + wl([(300, 405), (300, 412), (490, 412), (490, 405)], INK, 4))
put(U, 'term.39', title('A bridge pier in a river')
    + rect(-10, 330, 820, 280, '#4aa3df', 0) + ''.join(wl(sine(-10 + k * 40, 380 + k * 40, 300, 8, 60, k), '#bfe3f5', 4) for k in range(4)) + rect(-10, 280, 820, 60, '#c9b17a', 0).replace('y="280"', 'y="580"')
    + rect(320, 120, 160, 200, '#c9ced8', 6) + rect(300, 300, 200, 270, '#a9a39a', 4) + rect(250, 100, 300, 28, '#8f8f98', 4) + arrow(80, 420, 260, 420) + arrow(80, 500, 260, 500) + T(180, 595, 'water flows past a stone pier', 's').replace('x="180"', 'x="200"'))
put(U, 'term.40', title('A bottle becomes pellets, then something new')
    + g(path('M-30,-60 L30,-60 L30,-40 Q60,-20 60,20 L60,100 L-60,100 L-60,20 Q-60,-20 -30,-40Z', '#d8f0fa') + rect(-18, -90, 36, 34, '#4aa3df', 6), 130, 260, 1.1) + arrow(230, 300, 300, 300)
    + ''.join(el(380 + (k % 4) * 26, 360 - (k // 4) * 24, 10, 7, '#bfe3f5', k * 30) for k in range(12)) + arrow(500, 300, 570, 300)
    + g(path('M-60,-60 L60,-60 L44,70 L-44,70Z', '#e8593b') + el(0, -60, 60, 12, '#c0422a'), 660, 300, 1) + T(130, 470, 'bottle', 's') + T(400, 470, 'pellets', 's') + T(660, 470, 'new bucket', 's'))
put(U, 'term.41', title('A switch cover will not melt again')
    + rect(200, 150, 220, 320, '#f4efe2', 16) + rect(255, 220, 110, 180, '#e6e9f0', 10) + rect(275, 240, 70, 80, '#c9ced8', 6) + T(310, 520, 'switch cover', 's')
    + flame(580, 300, 1.4) + circ(580, 300, 100, 'none').replace('fill="none"', 'fill="none" style="stroke:#d63a2a;stroke-width:10"') + thin(510, 370, 650, 230, '#d63a2a', 10) + T(580, 520, 'cannot be melted again', 's'))
def pail(x, y, w=240, h=230, f='#c9ced8'): return f'<path class="o" d="M{x},{y} L{x + w},{y} L{x + w - 30},{y + h} L{x + 30},{y + h}Z" fill="{f}"/>'
put(U, 'story.2', title('Smooth mud, and hard red pieces')
    + pail(80, 220) + path('M92,300 L308,300 L292,450 L108,450Z', '#7e8794') + el(200, 300, 108, 14, '#97a0ad') + T(200, 500, 'smooth grey mud', 's')
    + pail(470, 220) + path('M482,300 L698,300 L682,450 L498,450Z', '#7bb6dc') + ''.join(poly([(520 + k * 36, 420 - (k % 2) * 6), (556 + k * 36, 410), (560 + k * 36, 440), (524 + k * 36, 446)], '#c0453a') for k in range(5)) + T(600, 500, 'five hard red pieces under water', 's'))
put(U, 'story.4', title('Red grit kneaded into grey clay')
    + rect(120, 330, 560, 40, '#a9794a', 6) + el(400, 320, 160, 60, '#8a9099') + ''.join(dot(300 + (k * 37) % 200, 300 + (k * 23) % 40, 5, '#c0453a') for k in range(24))
    + T(400, 440, 'red grit and grey clay', 's')
    + rect(640, 390, 120, 16, '#c9ced8', 6) + rect(690, 406, 20, 120, '#8f8f98', 4) + T(700, 560, 'potter\'s wheel', 's'))

# =========================================================
# acids and bases
# =========================================================
U = 'sci.chemistry.acids-and-bases.L5'
def kidney_ic(x, y, s=1): return g(path('M-10,-50 C-60,-50 -70,20 -30,50 C-10,64 4,40 -4,20 C-8,6 6,-4 16,-8 C40,-18 30,-50 -10,-50Z', '#b3504a'), x, y, s)
def blooddrop(x, y, s=1): return g(path('M0,-60 C30,-20 44,0 44,20 A44,44 0 0 1 -44,20 C-44,0 -30,-20 0,-60Z', '#d63a2a'), x, y, s)
def ion(x, y, sign, f, r=16): return circ(x, y, r, f) + T(x, y + 7, sign, 's')
put(U, 'summary', title('Cabbage water, lemon, soda and blood')
    + glass(60, 110, 100, 130, '#e8508a', .8) + glass(180, 110, 100, 130, '#9b59b6', .8) + glass(300, 110, 100, 130, '#3fae9a', .8) + T(110, 270, 'acid', 's') + T(230, 270, 'plain', 's') + T(350, 270, 'base', 's')
    + lemon(540, 160, 1.2) + el(660, 190, 56, 14, '#fffdf2') + path('M610,190 Q660,130 710,190Z', '#fffdf2') + T(540, 250, 'lemon', 's') + T(680, 250, 'baking soda', 's')
    + lungs_ic(170, 440, 1.8) + kidney_ic(610, 440, 1.6) + blooddrop(400, 440, 1.2) + arrow(260, 440, 340, 440) + arrow(540, 440, 460, 440) + T(170, 540, 'lungs', 's') + T(400, 540, 'blood', 's') + T(610, 540, 'kidneys', 's'))
put(U, 'term.1', title('Bases in water') + glass(90, 190, 220, 250, '#d8eef8', .8) + el(200, 210, 80, 14, '#fff') + dot(150, 330, 6, '#fff') + dot(210, 380, 6, '#fff') + dot(240, 320, 6, '#fff') + T(200, 480, 'baking soda in water', 's')
    + glass(490, 190, 220, 250, '#e4f0fb', .8) + ''.join(circ(520 + k * 40, 210 - (k % 2) * 22, 22 + (k % 3) * 4, '#fff').replace('fill="#fff"', 'fill="#fff" fill-opacity=".9"') for k in range(5)) + T(600, 480, 'soapy water', 's') + T(400, 560, 'both are bases', 's'))
put(U, 'term.2', title('Ash and water make an alkali')
    + bowl(130, 330, 100, '#b9bcc4') + el(130, 322, 90, 14, '#8a8f9c') + T(130, 420, 'ash of burnt plants', 's') + arrow(250, 300, 320, 300) + glass(340, 220, 110, 160, '#cfe8f7', .8) + T(395, 420, 'add water', 's') + arrow(470, 300, 540, 300)
    + rect(560, 220, 150, 130, '#fff', 8) + wl(sine(570, 280, 130, 8, 40), '#4aa3df', 4) + spark(700, 215, 1) + T(635, 420, 'cleans cloth', 's'))
def hdots(x, y, n, f='#e8593b'): return ''.join(ion(x + (k % 4) * 34, y + (k // 4) * 34, '+', f, 14) for k in range(n))
put(U, 'term.8', title('More H⁺ ions, more acid')
    + glass(70, 160, 240, 280, '#f6e0e0', .8) + hdots(120, 330, 3) + T(190, 480, 'few H⁺: weak sour', 's') + glass(480, 160, 240, 280, '#f2b8b8', .8) + hdots(520, 260, 16) + T(600, 480, 'many H⁺: more acid', 's').replace('class="s"', 'class="s"') + T(400, 560, 'H⁺ is a hydrogen ion', 's'))
put(U, 'term.9', title('A free H⁺ rides on a water molecule')
    + mol({'o': ('O', 300, 330), 'a': ('H', 240, 400), 'b': ('H', 360, 400), 'c': ('H', 300, 240)}, [('o', 'a'), ('o', 'b'), ('o', 'c')], 30) + T(540, 320, 'H₃O⁺', 't') + T(540, 370, 'hydronium', 's') + T(300, 500, 'extra H on a water molecule', 's').replace('x="300"', 'x="400"'))
put(U, 'term.10', title('Hydroxide ion') + mol({'o': ('O', 330, 300), 'h': ('H', 440, 330)}, [('o', 'h')], 40) + circ(270, 240, 20, '#fff') + T(270, 250, '−', 't') + T(400, 460, 'OH⁻: O and H together, one extra charge', 's') + T(400, 520, 'bases fill water with it', 's'))
grid = lambda x, y, nx, ny, hl, sz=26, f='#fff': ''.join(rect(x + (k % nx) * (sz + 6), y + (k // nx) * (sz + 6), sz, sz, '#e8593b' if k in hl else '#f6e9c0', 4) for k in range(nx * ny))
put(U, 'term.14', title('Vinegar: a few parts in a hundred') + grid(210, 110, 10, 10, {3, 17, 33, 46, 71}, 30) + T(400, 540, '5 of 100 squares are acetic acid, the rest water', 's').replace('x="400"', 'x="400"'))
put(U, 'term.15', title('Strong acid cleans steel')
    + mol({'h': ('H', 150, 300), 'c': ('Cl', 250, 300)}, [('h', 'c')], 32) + T(200, 380, 'HCl', 't')
    + g(rect(0, 0, 360, 200, '#c9ced8', 8) + ''.join(el(30 + k * 32, 60 + (k % 3) * 40, 20, 12, '#b5651d') for k in range(5)) + rect(180, 0, 180, 200, '#e6ebf2', 8).replace('class="o"', 'class="o" style="stroke:none"'), 360, 230, 1) + T(540, 480, 'rusty steel, then clean', 's') + arrow(300, 300, 350, 300))
put(U, 'term.16', title('A strong acid: every molecule splits')
    + ''.join(atom(120 + (k % 3) * 220, 190 + (k // 3) * 170, 26, '#fff', 'H⁺', 17) + atom(190 + (k % 3) * 220, 190 + (k // 3) * 170, 32, AC['Cl'], 'Cl⁻', 17) for k in range(6)) + T(400, 560, 'all split into ions', 's'))
put(U, 'term.17', title('A weak acid: about 1 in 75 splits')
    + ''.join(circ(110 + (k % 15) * 40, 190 + (k // 15) * 56, 15, '#e8593b' if k == 33 else '#f6e9c0') for k in range(75)) + T(400, 520, 'one in 75 has passed on its H⁺', 's'))
put(U, 'term.22', title('Blood stays near pH 7.4')
    + '<defs><linearGradient id="ph2" x1="0" x2="1"><stop offset="0" stop-color="#e8593b"/><stop offset=".5" stop-color="#7ab648"/><stop offset="1" stop-color="#4aa3df"/></linearGradient></defs>'
    + f'<rect class="o" x="90" y="260" width="620" height="50" rx="25" fill="url(#ph2)"/>' + ''.join(thin(90 + 620 / 14 * k, 316, 90 + 620 / 14 * k, 328, INK, 3) + T(90 + 620 / 14 * k, 352, str(k), 's').replace('class="s"', 'class="s" style="font-size:16px"') for k in range(0, 15, 2))
    + poly([(90 + 620 * 7.4 / 14, 250), (90 + 620 * 7.4 / 14 - 14, 215), (90 + 620 * 7.4 / 14 + 14, 215)], INK) + T(90 + 620 * 7.4 / 14, 195, 'blood 7.4', 's') + drop(220, 140, 1, '#e8593b') + T(220, 190, 'acid', 's') + drop(600, 140, 1, '#4aa3df') + T(600, 190, 'base', 's') + T(400, 470, 'a buffer resists the push', 's'))
put(U, 'term.23', title('At the balance point, half and half')
    + glass(280, 170, 240, 280, '#e8f2fa', .8) + ''.join(circ(330 + (k % 4) * 46, 330 + (k // 4) * 40, 16, '#e8593b' if k % 2 == 0 else '#4aa3df') for k in range(10)) + T(400, 500, 'red: acid, blue: partner base, equal numbers', 's') + T(400, 130, 'pH 4.76 for acetic acid', 's'))
put(U, 'term.24', title('More baking soda, more capacity')
    + glass(70, 210, 200, 220, '#e8f2fa', .6) + el(170, 330, 40, 10, '#fffdf2') + T(170, 470, 'small spoon', 's') + glass(500, 210, 200, 220, '#e8f2fa', .85) + path('M520,420 Q600,270 680,420Z', '#fffdf2') + T(600, 470, 'big heap', 's') + T(400, 120, 'a cup that holds more soda can fix more acid', 's'))
put(U, 'term.25', title('Titration: drop by drop')
    + rect(360, 70, 80, 260, '#e8f6fb', 10) + rect(375, 190, 50, 140, '#fff3b8', 4) + rect(385, 330, 30, 46, '#c9ced8', 6) + drop(400, 410, .8) + path('M300,430 L500,430 L470,540 L330,540Z', '#fffdf2') + T(400, 585, 'sour milk in a flask', 's') + T(560, 200, 'burette', 's').replace('x="560"', 'x="560"') + T(560, 230, 'drips in a base', 's'))
put(U, 'term.26', title('Fizzy water has carbonic acid')
    + glass(70, 180, 200, 260, '#d8eef8', .85) + ''.join(circ(110 + (k * 37) % 120, 230 + (k * 53) % 180, 7 + k % 3 * 2, '#fff') for k in range(12)) + T(170, 480, 'fizzy water', 's')
    + mol({'c': ('C', 560, 300), 'o1': ('O', 560, 190), 'o2': ('O', 470, 360), 'o3': ('O', 650, 360), 'h1': ('H', 420, 420), 'h2': ('H', 700, 420)}, [('c', 'o1', 2), ('c', 'o2'), ('c', 'o3'), ('o2', 'h1'), ('o3', 'h2')]) + T(560, 480, 'carbonic acid', 's'))
rbc = g(el(0, 0, 90, 90, '#d63a2a') + el(0, 0, 40, 40, '#b02a20') , 0, 0)
put(U, 'term.28', title('Haemoglobin makes blood red') + g(rbc, 260, 300, 1.6) + atom(560, 250, 30, '#b27ec2', 'Fe', 24) + T(560, 310, 'iron holds oxygen', 's') + T(260, 500, 'red blood cell', 's') + T(500, 500, 'in haemoglobin', 's').replace('x="500"', 'x="560"'))
def clock3(x, y, r): return circ(x, y, r, '#fff') + thin(x, y, x, y - r * .7, INK, 5) + thin(x, y, x + r * .45, y + r * .2, INK, 5) + dot(x, y, 4)
put(U, 'term.29', title('Kidneys work slowly') + kidney_ic(250, 290, 2.2) + clock3(560, 270, 90) + T(560, 410, 'hours and days', 's') + T(250, 440, 'kidney', 's'))
put(U, 'term.30', title('Curd holds lactic acid')
    + bowl(200, 280, 130, '#f4efe2') + el(200, 280, 130, 18, '#fffdf2') + T(200, 460, 'curd', 's')
    + mol({'c1': ('C', 450, 320), 'c2': ('C', 540, 270), 'c3': ('C', 630, 320), 'o1': ('O', 540, 170), 'o2': ('O', 630, 430), 'o3': ('O', 720, 280), 'h1': ('H', 540, 100), 'h2': ('H', 770, 330)}, [('c1', 'c2'), ('c2', 'c3'), ('c2', 'o1'), ('c3', 'o2', 2), ('c3', 'o3'), ('o1', 'h1'), ('o3', 'h2')], 24) + T(580, 520, 'lactic acid', 's'))
put(U, 'term.31', title('Lactate moves from muscle to muscle')
    + muscle_ic(170, 300, 1.8) + muscle_ic(630, 300, 1.8) + ''.join(circ(280 + k * 60, 300 - (k % 2) * 20, 12, '#e8593b') for k in range(4)) + arrow(250, 230, 550, 230) + T(400, 190, 'lactate', 's') + T(170, 400, 'muscle', 's') + T(630, 400, 'muscle', 's'))
put(U, 'term.32', title('Lemon juice is sour') + lemon_half(220, 300, 2) + glass(500, 200, 160, 220, '#fff3a8', .8) + T(220, 450, 'lemon', 's') + T(580, 460, 'citric acid in the juice', 's'))
put(U, 'term.34', title('Ghee smells of butyric acid')
    + jar(110, 210, 200, 230, '#f6d27a') + rect(114, 214, 192, 220, '#f6c744', 12, 'fill-opacity=".8"') + T(210, 490, 'ghee', 's')
    + sc(mol({'c1': ('C', 400, 380), 'c2': ('C', 480, 330), 'c3': ('C', 560, 380), 'c4': ('C', 640, 330), 'o1': ('O', 640, 230), 'o2': ('O', 720, 380), 'h': ('H', 770, 440)}, [('c1', 'c2'), ('c2', 'c3'), ('c3', 'c4'), ('c4', 'o1', 2), ('c4', 'o2'), ('o2', 'h')], 24), -50, 0, 1) + T(540, 480, 'a short chain with an acid end', 's'))
put(U, 'term.35', title('DNA: a nucleic acid') + wl(sine(80, 300, 640, 60, 200, 0, 4), '#4aa3df', 9) + wl(sine(80, 300, 640, 60, 200, math.pi, 4), '#e8593b', 9) + ''.join(thin(80 + i, 300 + 60 * math.sin(2 * math.pi * i / 200), 80 + i, 300 - 60 * math.sin(2 * math.pi * i / 200), '#f2a516', 5) for i in range(0, 641, 20)) + T(400, 460, 'DNA', 't') + T(400, 510, 'deoxyribonucleic acid', 's'))
put(U, 'term.38', title('A glass holds many molecules')
    + glass(70, 160, 260, 300, '#fff3d8', .8) + T(200, 500, 'vinegar glass', 's') + circ(580, 300, 160, '#fff3d8') + ''.join(circ(480 + (k * 47) % 200, 220 + (k * 71) % 160, 17, '#f2a516') + circ(480 + (k * 47) % 200 + 9, 220 + (k * 71) % 160 - 9, 7, '#e8593b') for k in range(12)) + dpath('M330,300 L420,300', INK, 3, True) + T(580, 500, 'acetic acid molecules', 's'))
put(U, 'term.41', title('Lemon juice and soda make a gas')
    + lemon_half(130, 230, 1.2) + T(130, 330, 'lemon juice', 's') + el(130, 440, 56, 14, '#fffdf2') + path('M90,440 Q130,380 170,440Z', '#fffdf2') + T(130, 500, 'baking soda', 's') + arrow(230, 340, 310, 340)
    + glass(330, 200, 200, 240, '#fff3a8', .7) + ''.join(circ(370 + (k * 41) % 120, 160 - (k % 3) * 30 + (k % 2) * 90, 10, '#fff') for k in range(9)) + T(430, 480, 'fizz', 's') + arrow(560, 260, 640, 200) + T(660, 170, 'carbon dioxide', 's').replace('x="660"', 'x="650"'))
put(U, 'term.42', title('All of it is matter') + glass(70, 200, 180, 220, '#cfe8f7', .8) + T(160, 470, 'water', 's') + el(400, 400, 70, 16, '#fffdf2') + path('M350,400 Q400,320 450,400Z', '#fffdf2') + T(400, 470, 'baking soda', 's') + rect(560, 270, 160, 150, '#e8c27a', 16) + T(640, 470, 'the cup', 's'))
put(U, 'term.44', title('Breath is fast, kidneys are slow')
    + lungs_ic(200, 280, 2.2) + clock3(200, 440, 50) + T(200, 540, 'seconds', 's') + kidney_ic(600, 280, 2) + clock3(600, 440, 50) + T(600, 540, 'hours', 's'))
put(U, 'term.39', title('A mole of baking soda: 84 g')
    + rect(190, 380, 420, 130, '#c9ced8', 18) + rect(250, 410, 140, 62, '#2a2f45', 8) + T(320, 453, '84 g', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
    + el(400, 350, 150, 22, '#e6e9f0') + path('M300,350 Q400,190 500,350Z', '#fffdf2') + T(400, 570, 'a heap of baking soda on a scale', 's'))

# =========================================================
# bonds
# =========================================================
U = 'sci.chemistry.bonds.L5'
put(U, 'summary', title('A dome of water on a coin')
    + el(300, 430, 200, 40, '#e0b84a') + el(300, 415, 200, 40, '#f6d56a') + path('M150,415 Q300,150 450,415Z', '#bfe3f5') + el(300, 415, 150, 22, '#a6d4ee')
    + rect(285, 70, 30, 60, '#fffdf5', 6) + circ(300, 142, 16, '#e8593b') + drop(300, 215, .7) + T(300, 520, 'five-rupee coin', 's')
    + circ(620, 330, 150, '#e8f6fb') + ''.join(g(mol({'o': ('O', 0, 0), 'a': ('H', -26, 24), 'b': ('H', 26, 24)}, [('o', 'a'), ('o', 'b')], 15), x, y, .8) for x, y in ((560, 270), (680, 280), (570, 380), (680, 390)))
    + dashed([(584, 300), (640, 300)], INK, 3) + dashed([(600, 360), (590, 380)], INK, 3) + dashed([(650, 310), (680, 380)], INK, 3) + dashed([(590, 400), (670, 400)], INK, 3) + T(620, 520, 'zoom in', 's') + dpath('M430,300 L480,300', INK, 3, True))
put(U, 'term.1', title('Iron wire: rows of atoms') + rect(60, 160, 680, 40, '#c9ced8', 20) + circ(400, 385, 175, '#fff') + ''.join(circ(250 + (k % 7) * 50 + (25 if (k // 7) % 2 else 0), 275 + (k // 7) * 44, 22, '#8a8f9c') for k in range(35)) + T(110, 245, 'thin iron wire', 's') + T(400, 590, 'iron atoms packed in rows', 's'))
put(U, 'term.2', title('H₂S: two H and one S') + mol({'s': ('S', 400, 270), 'a': ('H', 310, 350), 'b': ('H', 490, 350)}, [('s', 'a'), ('s', 'b')], 38) + T(400, 450, 'H₂S', 't') + T(400, 520, '2 hydrogen atoms, 1 sulphur atom', 's'))
put(U, 'term.3', title('Boiling keeps the O-H bonds')
    + path('M130,250 L130,400 Q130,450 180,450 L420,450 Q470,450 470,400 L470,250Z', '#c9ced8') + rect(120, 230, 360, 24, '#8f95a3', 8) + path('M140,300 L460,300 L460,400 Q460,440 420,440 L180,440 Q140,440 140,400Z', '#8fd0f2')
    + ''.join(circ(190 + k * 70, 270 - (k % 2) * 40, 12, '#fff') for k in range(4)) + wl([(240, 200), (230, 160), (250, 130)], '#9aa6b5', 5) + wl([(340, 200), (330, 160), (350, 130)], '#9aa6b5', 5)
    + g(mol({'o': ('O', 0, 0), 'a': ('H', -34, 30), 'b': ('H', 34, 30)}, [('o', 'a'), ('o', 'b')]), 620, 300, 1.2) + T(620, 440, 'each water molecule keeps', 's') + T(620, 470, 'its bonds as it boils', 's') + dpath('M470,290 L540,290', INK, 3, True))
put(U, 'term.4', title('Two atoms share electrons')
    + circ(290, 300, 90, '#ffe0d0') + circ(510, 300, 90, '#d6ecf9') + circ(400, 300, 0, '#fff') + atom(290, 300, 28, '#e8593b', 'A', 26) + atom(510, 300, 28, '#4aa3df', 'B', 26) + circ(390, 288, 11, '#f6c744') + circ(410, 312, 11, '#f6c744') + T(400, 210, 'shared electrons', 's') + arrow(400, 220, 400, 275) + T(400, 480, 'a bond is made of electrons', 's'))
put(U, 'term.5', title('Rubbed comb lifts paper')
    + g(rect(0, 0, 300, 50, '#2a6fa8', 8) + ''.join(thin(14 + k * 18, 50, 14 + k * 18, 80, '#2a6fa8', 6) for k in range(15)), 280, 250, 1, 0) + ''.join(T(310 + k * 52, 365, '−', 's') for k in range(5)) + ''.join(rect(330 + k * 50, 200 - (k % 2) * 14, 26, 18, '#fffdf5', 2) for k in range(4)) + T(450, 420, 'rubbing moves charge', 's'))
put(U, 'term.8', title('Four electron pairs round carbon')
    + ''.join(thin(400, 300, 400 + 150 * dx, 300 + 150 * dy, INK, 9) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)))
    + ''.join(atom(400 + 150 * dx, 300 + 150 * dy, 28, '#fff', 'H', 26) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))) + atom(400, 300, 44, '#8a8f9c', 'C', 38)
    + ''.join(circ(400 + 80 * dx - 12 * dy, 300 + 80 * dy + 12 * dx, 8, '#f6c744') + circ(400 + 80 * dx + 12 * dy, 300 + 80 * dy - 12 * dx, 8, '#f6c744') for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))) + T(400, 560, 'each pair: two shared electrons', 's'))
put(U, 'term.9', title('Oxygen in water has 2 lone pairs')
    + mol({'o': ('O', 400, 280), 'a': ('H', 310, 370), 'b': ('H', 490, 370)}, [('o', 'a'), ('o', 'b')], 40)
    + ''.join(circ(400 + dx - 10, 190 + dy, 8, '#f6c744') + circ(400 + dx + 10, 190 + dy, 8, '#f6c744') for dx, dy in ((-60, 0), (60, 0))) + T(400, 150, 'lone pairs', 's') + T(400, 480, 'two pairs not shared with H', 's'))
put(U, 'term.12', title('Ammonia, NH₃')
    + mol({'n': ('N', 250, 250), 'a': ('H', 170, 340), 'b': ('H', 250, 360), 'c': ('H', 330, 340)}, [('n', 'a'), ('n', 'b'), ('n', 'c')], 34) + T(250, 440, 'N and 3 H', 's')
    + rect(480, 180, 200, 260, '#e8c27a', 16) + rect(500, 220, 160, 100, '#fffdf5', 6) + T(580, 280, 'fertiliser', 's').replace('class="s"', 'class="s" style="font-size:20px"') + T(580, 490, 'made in huge amounts', 's'))
put(U, 'term.13', title('Soda water bubbles: CO₂')
    + mol({'c': ('C', 250, 260), 'a': ('O', 140, 260), 'b': ('O', 360, 260)}, [('c', 'a', 2), ('c', 'b', 2)], 34) + T(250, 350, 'O=C=O', 't') + glass(470, 180, 200, 260, '#d8eef8', .85) + ''.join(circ(510 + (k * 47) % 120, 230 + (k * 61) % 170, 8 + (k % 3) * 3, '#fff') for k in range(12)) + T(570, 480, 'soda water', 's'))
put(U, 'term.14', title('Oxygen pulls harder than hydrogen')
    + atom(280, 300, 80, '#e8593b', 'O', 56) + atom(520, 300, 50, '#fff', 'H', 36) + circ(400, 300, 12, '#f6c744') + arrow(450, 300, 350, 300).replace('', '') + T(280, 440, 'about 3.4', 's') + T(520, 440, 'about 2.2', 's') + T(400, 520, 'bigger number = stronger pull', 's'))
put(U, 'term.16', title('Water is bent, so it is polar')
    + mol({'o': ('O', 400, 250), 'a': ('H', 300, 340), 'b': ('H', 500, 340)}, [('o', 'a'), ('o', 'b')], 40) + T(400, 190, 'slightly −', 's') + T(260, 400, 'slightly +', 's') + T(540, 400, 'slightly +', 's') + T(400, 510, 'a bent shape, charge uneven', 's'))
put(U, 'term.17', title('Methane and oil are non-polar')
    + ''.join(thin(250, 300, 250 + 90 * dx, 300 + 90 * dy, INK, 8) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))) + ''.join(atom(250 + 90 * dx, 300 + 90 * dy, 22, '#fff', 'H', 20) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))) + atom(250, 300, 34, '#8a8f9c', 'C', 30) + T(250, 470, 'methane', 's')
    + circ(580, 300, 100, '#f6c744') + circ(580, 300, 70, '#fde68a') + T(580, 470, 'cooking oil', 's') + T(400, 100, 'charge spread evenly', 's'))
put(U, 'term.19', title('Cohesion pulls rain into round drops')
    + path('M400,120 C470,230 520,300 520,360 A120,120 0 0 1 280,360 C280,300 330,230 400,120Z', '#8fd0f2') + ''.join(circ(340 + (k % 3) * 60, 330 + (k // 3) * 46, 14, '#cfe8f7') for k in range(6)) + ''.join(dashed([(340 + (k % 3) * 60 + 18, 330 + (k // 3) * 46), (340 + (k % 3) * 60 + 42, 330 + (k // 3) * 46)], INK, 3) for k in range(6) if k % 3 < 2) + T(400, 540, 'water molecules hold on to each other', 's'))
put(U, 'term.21', title('Water clings to tissue fibres')
    + ''.join(f'<path d="M{80 + k * 44},120 q{(-1) ** k * 24},70 0,140 q{-(-1) ** k * 24},70 0,140" fill="none" stroke="#e8d9b8" stroke-width="12" stroke-linecap="round"/>' for k in range(10)) + ''.join(drop(120 + k * 80, 320, .7) for k in range(5)) + T(400, 540, 'adhesion: water sticks to the fibres', 's'))
put(U, 'term.23', title('Gravity pulls a coin down')
    + rect(-10, 500, 820, 120, '#c9b17a', 0) + circ(400, 150, 50, '#e0b84a') + T(400, 160, '₹', 't') + arrow(400, 215, 400, 460) + circ(400, 480, 0, '#fff') + T(520, 340, 'gravity', 's') + el(400, 505, 60, 10, '#a99160'))
put(U, 'term.26', title('A kettle needs heat to boil')
    + path('M200,300 L200,440 Q200,480 240,480 L420,480 Q460,480 460,440 L460,300Z', '#c9ced8') + path('M200,300 Q330,230 460,300Z', '#b0b6c4') + path('M460,330 L540,280 L555,296 L478,360Z', '#8f95a3') + wl([(540, 250), (555, 210), (535, 180)], '#9aa6b5', 6) + flame(330, 540, .7) + T(330, 120, 'heat in', 's') + T(600, 440, 'breaks the holds', 's') + T(600, 470, 'between molecules', 's'))
put(U, 'term.28', title('A plucked string vibrates') + thin(80, 300, 720, 300, '#c9ced8', 3) + wl(sine(80, 300, 640, 50, 640, 0, 4), INK, 5) + wl(sine(80, 300, 640, 36, 640, math.pi, 4), '#9aa6b5', 4) + T(400, 440, 'back and forth, over and over', 's'))
def skater(x, y, s=1):
    b = ''.join(thin(0, 0, k * 50, 40 + (k % 2) * 10, INK, 4) for k in (-2, -1, 1, 2)) + ''.join(thin(k * 50, 40, k * 80, 50, INK, 3) for k in (-2, -1, 1, 2))
    return g(b + el(0, -6, 18, 9, '#6b4a2e') + el(-22, -6, 14, 6, '#6b4a2e') + dot(-30, -8, 3, '#fff'), x, y, s)
put(U, 'term.30', title('A pond skater walks on water') + rect(-10, 330, 820, 280, '#4aa3df', 0) + wl(sine(-10, 335, 820, 6, 90), '#bfe3f5', 4) + skater(400, 290, 2) + ''.join(el(400 + k * 100, 340, 14, 5, '#8fd0f2') for k in (-2, -1, 1, 2)) + T(400, 520, 'water holds the surface up', 's'))
put(U, 'term.32', title('Soap carries oil away')
    + circ(400, 300, 70, '#f6c744') + ''.join(g(circ(0, 0, 14, '#4aa3df') + wl(sine(14, 0, 50, 6, 24), '#e8593b', 4), 400 + 110 * math.cos(a), 300 + 110 * math.sin(a), 1, math.degrees(a) + 180) for a in [k * math.pi / 5 for k in range(10)]) + T(400, 480, 'blue head loves water, red tail grips oil', 's') + T(400, 300, 'oil', 's'))
put(U, 'term.33', title('DNA: about 3 billion base pairs') + wl(sine(80, 300, 640, 60, 200, 0, 4), '#4aa3df', 9) + wl(sine(80, 300, 640, 60, 200, math.pi, 4), '#e8593b', 9) + ''.join(thin(80 + i, 300 + 60 * math.sin(2 * math.pi * i / 200), 80 + i, 300 - 60 * math.sin(2 * math.pi * i / 200), '#f2a516', 5) for i in range(0, 641, 20)) + T(400, 480, 'one full human set', 's'))
def basepair(x, y, l1, l2, c1, c2, dots):
    return poly([(x - 120, y - 40), (x - 40, y - 40), (x - 40, y + 40), (x - 120, y + 40)], c1) + poly([(x + 40, y - 40), (x + 120, y - 40), (x + 120, y + 40), (x + 40, y + 40)], c2) + T(x - 80, y + 8, l1, 't') + T(x + 80, y + 8, l2, 't') + ''.join(dashed([(x - 36, y - 20 + k * 20), (x + 36, y - 20 + k * 20)], INK, 4) for k in range(dots))
put(U, 'term.34', title('A pairs with T, G pairs with C') + basepair(400, 200, 'A', 'T', '#e8593b', '#4aa3df', 2) + basepair(400, 400, 'G', 'C', '#7ab648', '#f6c744', 3) + T(400, 540, 'dotted lines are weak holds', 's'))
put(U, 'term.36', title('A chain of amino acids') + along(fold, 40, 15, BC) + T(400, 560, 'hair: long chains of amino acids', 's'))
put(U, 'term.37', title('A receptor catches a molecule')
    + f'<path d="M0,420 Q400,450 800,420 L800,600 L0,600Z" fill="#e3f4d8" stroke="{INK}" stroke-width="5"/>' + path('M300,430 L300,360 Q400,300 500,360 L500,430Z', '#f4a6b8') + circ(400, 235, 30, '#f2a516') + arrow(400, 150, 400, 195) + T(400, 120, 'molecule from the air', 's') + T(400, 520, 'receptor in the nose', 's'))
put(U, 'term.38', title('Mirror images: spearmint and caraway')
    + thin(400, 100, 400, 500, '#9aa6b5', 4) + g(hexring(0, 0, 50, '#d8f0e0') + bond((50, 0), (110, -40)) + atom(110, -40, 14, '#e8593b'), 200, 300, 1.4) + g(hexring(0, 0, 50, '#d8f0e0') + bond((-50, 0), (-110, -40)) + atom(-110, -40, 14, '#e8593b'), 600, 300, 1.4) + T(200, 450, 'spearmint', 's') + T(600, 450, 'caraway', 's') + T(400, 540, 'same atoms, mirror shapes', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
