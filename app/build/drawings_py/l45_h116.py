"""Code-drawn diagrams for Science L5 units: compass and Earth, electromagnets, poles, biomimicry.
python3 app/build/drawings_py/l45_h116.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, caterpillar, cocoon, leaf, INK
from l45_h4 import rect, path, thin, T, sc, pol, sine, wl, tube, drop, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN
from l45_h115 import arr, bulb, tag

out = {}
CE, EM, UP, UB = ('sci.magnets.compass-and-earth.L5', 'sci.magnets.electromagnets.L5', 'sci.magnets.poles.L5', 'sci.making-things.biomimicry.L5')
COPPER, PAPER, DARK, SOIL = '#d98a3a', '#fffdf5', '#2f3550', '#a9794a'
def put(uid, key, body, bgc='#fff6e0'): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def dash(d, col=GREY, w=3): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def needle(x, y, r, ang=0):
    return g(poly([(0, -r), (-r * .18, 0), (r * .18, 0)], RED) + poly([(0, r), (-r * .18, 0), (r * .18, 0)], '#e9e4d4'), x, y, 1, ang) + dot(x, y, 5)
def compass(x, y, r, ang=0): return circ(x, y, r, PAPER) + T(x, y - r + 28, 'N', 's') + needle(x, y, r * .72, ang)
def bar(x, y, w=200, h=60, flip=False):
    l, r = ('S', 'N') if flip else ('N', 'S')
    return rect(x, y, w / 2, h, BLUE if flip else RED, 6) + rect(x + w / 2, y, w / 2, h, RED if flip else BLUE, 6) + T(x + w / 4, y + h / 2 + 9, l, 't') + T(x + 3 * w / 4, y + h / 2 + 9, r, 't')
def clip(x, y, s=1, rot=0): return g(tube('M-9,-14 V12 a9,9 0 0 0 18,0 V-18 a14,14 0 0 0 -28,0 V14', 4, STEEL), x, y, s, rot)
def cell(x, y): return rect(x - 45, y - 20, 90, 40, '#6a7b9c', 6) + rect(x + 45, y - 8, 12, 16, '#c9ced8', 3) + T(x - 20, y + 8, '+ −', 's')
def wire(d, col=COPPER): return tube(d, 6, col)
def loop(L, Tp, R, B, gt=0, gb=0):
    cx = (L + R) / 2
    top = f'M{cx - gt / 2},{Tp} H{L} V{B} H{cx - gb / 2} M{cx + gb / 2},{B} H{R} V{Tp} H{cx + gt / 2}' if gt and gb else f'M{L},{Tp} H{R} V{B} H{L} Z'
    return wire(top)
def coil(x0, y0, n, dx, ry, col=COPPER):
    return ''.join(f'<ellipse cx="{x0 + i * dx}" cy="{y0}" rx="{dx * .7}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="10"/>' for i in range(n)) \
        + ''.join(f'<ellipse cx="{x0 + i * dx}" cy="{y0}" rx="{dx * .7}" ry="{ry}" fill="none" stroke="{col}" stroke-width="5"/>' for i in range(n))
def earth(cx, cy, R, flow=False):
    b = circ(cx, cy, R, '#8a5a34') + circ(cx, cy, R * .96, '#e8863b') + circ(cx, cy, R * .55, YEL) + circ(cx, cy, R * .19, RED)
    if flow:
        for k in range(3):
            a = 100 + k * 120
            x0, y0 = pol(cx, cy, R * .4, a); x1, y1 = pol(cx, cy, R * .4, a + 70)
            b += f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{R*.4:.0f},{R*.4:.0f} 0 0 1 {x1:.0f},{y1:.0f}" marker-end="url(#a)"/>'
    return b
def lead(x0, y0, x1, y1, s, a='start'): return thin(x0, y0, x1, y1, INK, 2.5) + tag(x1 + (8 if a == 'start' else -8), y1 + 7, s, a)
def plate(x, y, r=110): return circ(x, y, r, '#f3ece0') + circ(x, y, r * .72, '#fffdf5')
def fieldloops(cx, cy, hw, ks, arrows=True):
    b = ''.join(f'<path d="M{cx - hw},{cy} C{cx - hw - 60 * k},{cy + sg * 120 * k} {cx + hw + 60 * k},{cy + sg * 120 * k} {cx + hw},{cy}" fill="none" stroke="#5b6b8c" stroke-width="3.5"/>' for k in ks for sg in (-1, 1))
    return b + (''.join(poly([(cx - 10, cy + sg * 90 * k - 10), (cx + 14, cy + sg * 90 * k), (cx - 10, cy + sg * 90 * k + 10)], '#5b6b8c') for k in ks for sg in (-1, 1)) if arrows else '')
def twowires(same, bow=0):
    d = 'M{x},90 C{x2},230 {x2},370 {x},510'
    b = ''
    for x, up, x2 in ((250, True, 250 + bow), (550, same, 550 - bow)):
        b += tube(d.format(x=x, x2=x2), 12, COPPER) + arr(x, 330 if up else 270, x, 250 if up else 350, INK, 5)
    return b
def stool(x, y, legs, short=None, rot=0):
    b = rect(-70, -10, 140, 24, '#c9a06a', 6)
    for i, lx in enumerate(legs):
        b += rect(lx - 7, 14, 14, 110 - (18 if short == i else 0), '#8b6b4a', 3)
    return g(b, x, y, 1, rot)
LEGS = ((50, -1, 'A'), (0, 1, 'A'), (-50, -1, 'A'), (50, 1, 'B'), (0, -1, 'B'), (-50, 1, 'B'))
def foot(lx, sg, r=95): return (lx + (35 if lx > 0 else -35 if lx < 0 else 0), sg * r)
def legs6(x, y, s, mode, body='bug'):
    b = ''
    for lx, sg, grp in LEGS:
        down = mode == 'both' or grp == mode
        fx, fy = foot(lx, sg, 95 if down else 70)
        col = (RED if grp == 'A' else BLUE) if mode == 'both' else (RED if down else '#c9ced8')
        b += thin(lx, 0, fx, fy, INK, 12 if down else 8) + thin(lx, 0, fx, fy, col, 6 if down else 3) + (circ(fx, fy, 9, col) if down else '')
    b += (el(0, 0, 95, 36, '#8b5a2b') + circ(105, 0, 22, '#8b5a2b') + thin(120, -10, 160, -40, INK, 4) + thin(120, 10, 160, 40, INK, 4)
          if body == 'bug' else rect(-95, -32, 190, 64, '#5b6b8c', 10) + rect(-60, -18, 40, 36, RED, 4))
    return sc(b, x, y, s)
def triangle(x, y, s, mode):
    pts = [(x + foot(lx, sg)[0] * s, y + foot(lx, sg)[1] * s) for lx, sg, grp in LEGS if grp == mode]
    return f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="{RED}" fill-opacity=".2" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>'
# ---- compass and Earth ----
put(CE, 'term.3', loop(160, 160, 640, 450, 140, 100) + bulb(400, 160, 34) + cell(400, 450)
    + ''.join(thin(*pol(400, 160, 50, a), *pol(400, 160, 74, a), YEL, 6) for a in (-70, -35, 0, 35, 70))
    + arr(240, 305, 240, 360, INK, 4) + tag(400, 560, 'Bulb glows: current is flowing'))
put(CE, 'term.4', rect(80, 235, 300, 70, '#e8d6a8', 8) + coil(110, 270, 10, 28, 60) + T(230, 175, 'coil: 20 turns', 't')
    + compass(590, 270, 90, -35) + tag(590, 400, 'needle moves') + tag(230, 360, 'card tube'))
put(CE, 'term.10', circ(400, 300, 200, '#f3ece0') + T(400, 80, 'N', 't') + T(400, 540, 'S', 't') + T(650, 310, 'E', 't') + T(150, 310, 'W', 't')
    + poly([(270, 260), (440, 260), (510, 300), (440, 340), (270, 340)], BLUE) + circ(340, 300, 16, PAPER) + arr(520, 300, 590, 300, RED, 7)
    + tag(400, 585, 'Bow points east: heading is east'))
def lead_pol(cx, cy, r, a, x, y, s): return lead(*pol(cx, cy, r, a), x, y, s)
put(CE, 'term.15', earth(260, 290, 200) + arr(260, 290, 260, 470, INK, 4) + tag(260, 555, 'ground to centre: about 6,370 km')
    + lead_pol(260, 290, 198, 55, 560, 130, 'crust') + lead_pol(260, 290, 140, 70, 560, 215, 'mantle')
    + lead_pol(260, 290, 85, 110, 560, 330, 'outer core') + lead(268, 295, 560, 410, 'inner core'))
put(CE, 'term.16', earth(300, 300, 230, True) + tag(640, 250, 'liquid iron') + tag(640, 282, 'churns round') + tag(400, 585, "The churning makes the Earth's field"))
put(CE, 'term.17', circ(400, 300, 250, YEL) + circ(400, 300, 105, RED) + ''.join(thin(330 + 35 * i, 240, 330 + 35 * i, 360, '#b8402e', 2.5) for i in range(5))
    + T(400, 305, 'solid', 't') + lead(560, 130, 650, 90, 'liquid') + tag(400, 585, 'A solid ball inside the liquid (1936)'))
def swave():
    qx, qy, cx, cy, R, rc = 400, 90, 400, 300, 200, 110
    b = earth(cx, cy, R) + circ(qx, qy, 14, '#ffd84a')
    for a in (40, 80, 100, -40, -80, -100):
        b += thin(qx, qy + 10, *pol(cx, cy, R, a), BLUE, 4)
    for a in (150, -150, 170, -170):
        x, y = pol(cx, cy, R, a); dx, dy = x - qx, y - qy
        t0 = next(t / 200 for t in range(200) if math.hypot(qx + dx * t / 200 - cx, qy + dy * t / 200 - cy) < rc)
        ex, ey = qx + dx * t0, qy + dy * t0
        b += thin(qx, qy + 10, ex, ey, BLUE, 4) + thin(ex - 10, ey - 10, ex + 10, ey + 10, RED, 5) + thin(ex - 10, ey + 10, ex + 10, ey - 10, RED, 5)
    return b
put(CE, 'term.18', swave() + tag(400, 575, 'No S wave reaches the far side') + tag(620, 120, 'S waves from a quake'))
put(CE, 'term.20', sc(circ(0, 0, 150, DARK) + circ(0, 0, 128, '#fff6e0') + ''.join(thin(0, 0, *pol(0, 0, 128, a), GREY, 3) for a in range(0, 360, 30)) + circ(0, 0, 14, GREY), 480, 320)
    + rect(270, 295, 85, 50, GREY, 8) + wire('M270,320 H190 V250') + circ(190, 220, 28, '#ffe66b')
    + ''.join(thin(*pol(190, 220, 36, a), *pol(190, 220, 56, a), YEL, 5) for a in (-60, -30, 0, 30, 60)) + '<path class="o n" d="M440,170 A150,150 0 0 1 600,260" marker-end="url(#a)"/>'
    + tag(290, 395, 'dynamo') + tag(190, 150, 'lamp lights') + tag(560, 140, 'wheel turns') + tag(400, 565, 'The turning wheel spins the dynamo'))
def wind(l1, l2):
    bow = lambda k: (f'M{480 - 60 * k},{300 - 90 * k} C{480 - 130 * k},{300 - 60 * k} {480 - 130 * k},{300 + 60 * k} {480 - 60 * k},{300 + 90 * k} '
                     f'C{540 + 140 * k},{300 + 150 * k} {560 + 140 * k},{300 + 60 * k} {600 + 160 * k},300 C{560 + 140 * k},{300 - 60 * k} {540 + 140 * k},{300 - 150 * k} {480 - 60 * k},{300 - 90 * k}Z')
    fl = ''.join(f'<path d="{bow(k)}" fill="none" stroke="#5b6b8c" stroke-width="4"/>' for k in (.45, .65, .85))
    wd = ''.join(f'<path class="o n" style="stroke:{ORG};stroke-width:5" d="M110,{y} C250,{y} 260,{y + d * .6} 400,{y + d}" marker-end="url(#a)"/>' for y, d in ((230, -100), (300, 0), (370, 100)))
    return circ(30, 300, 90, '#ffd84a') + wd + fl + circ(545, 300, 36, BLUE) + tag(*l1) + tag(*l2)
put(CE, 'term.24', wind((230, 560, 'Squeezed on the Sun side'), (610, 130, 'stretched tail')))
put(CE, 'term.25', wind((250, 70, 'Solar wind flows round'), (520, 565, "The field turns it aside")))
put(CE, 'term.28', rect(40, 70, 720, 470, '#d8c79a', 14) + dash('M400,80 V530', INK, 3) + T(400, 52, 'N', 't') + T(400, 580, 'S', 't') + thin(400, 380, 400, 250, '#4b4b55', 18)
    + circ(400, 385, 14, '#5a3a22') + tag(430, 270, 'shortest shadow', 'start') + tag(430, 130, 'north-south line', 'start')
    + sc(circ(0, 0, 36, '#ffd84a') + ''.join(thin(*pol(0, 0, 46, a), *pol(0, 0, 62, a), '#f2a516', 5) for a in range(0, 360, 45)), 400, 480) + tag(470, 490, 'Sun at midday', 'start'))
put(CE, 'term.36', ''.join(arr(60, y, 740, y, '#9aa6c0', 4) for y in (110, 190, 410, 490)) + rect(180, 245, 440, 110, '#cfe8c8', 55) + ''.join(rect(235 + i * 52, 285, 34, 34, DARK, 4) for i in range(7))
    + wl([(620 + k, 300 + 14 * math.sin(k / 12)) for k in range(0, 100, 4)], GREY, 5) + tag(400, 395, 'chain of magnetite grains') + tag(400, 565, 'The chain lines up with the field'))
put(CE, 'expl.0', rect(40, 440, 720, 40, BROWN, 6) + ''.join(f'<path d="M60,{y} C250,{y - 30} 550,{y + 30} 740,{y + 10}" fill="none" stroke="#9aa6c0" stroke-width="4" stroke-dasharray="10 8"/>' for y in (150, 230, 310))
    + poly([(340, 440), (460, 440), (400, 385)], GREY) + g(poly([(0, -14), (-130, 0), (0, 14)], RED) + poly([(0, -14), (130, 0), (0, 14)], '#e9e4d4'), 400, 365, 1, 5)
    + tag(400, 565, "Needle lies along the Earth's field") + tag(180, 120, 'field lines'))
put(CE, 'expl.2', loop(100, 150, 430, 440, 130, 90) + bulb(265, 150, 30) + cell(265, 440) + g(coil(-56, 0, 5, 28, 40), 430, 300, 1, 90) + compass(640, 300, 90, -50)
    + tag(640, 420, 'needle swings') + tag(265, 530, 'one AA cell') + tag(430, 105, 'coil'))
def nail(x, y, col, rot=0): return g(rect(-110, -8, 200, 16, col, 4) + rect(90, -16, 14, 32, col, 4) + poly([(-110, -8), (-135, 0), (-110, 8)], col), x, y, 1, rot)
put(CE, 'expl.8', rect(30, 70, 360, 260, '#fff', 14) + rect(410, 70, 360, 260, '#fff', 14)
    + nail(200, 170, '#f25a2c') + ''.join(thin(*pol(200, 170, 60, a), *pol(200, 170, 78, a), YEL, 4) for a in (-120, -90, -60, 60, 90, 120)) + rect(60, 240, 8, 28, GREY, 2) + arr(64, 272, 64, 300, INK, 4)
    + tag(210, 112, 'Hot nail') + tag(210, 320, 'pin drops') + nail(590, 170, '#9aa6b8') + rect(450, 176, 8, 28, GREY, 2) + tag(590, 112, 'Cool nail') + tag(590, 315, 'pin stays')
    + arr(400, 345, 400, 400, INK, 5) + circ(400, 480, 80, RED) + tag(400, 490, 'core') + tag(650, 470, 'too hot to') + tag(650, 500, 'store magnetism'))
def mini_earth(x, y, inner):
    return circ(x, y, 70, '#e8863b') + circ(x, y, 44, YEL) + (circ(x, y, inner, RED) if inner else '')
put(CE, 'expl.10', thin(90, 430, 710, 430, INK, 5) + arr(640, 430, 730, 430, INK, 5) + ''.join(mini_earth(x, 280, r) for x, r in ((130, 0), (300, 8), (470, 16), (640, 26)))
    + T(300, 385, '?', 't') + tag(130, 480, 'young Earth') + tag(640, 480, 'now') + tag(400, 100, 'The inner core starts as a speck and grows')
    + tag(130, 150, 'all liquid') + tag(640, 150, 'solid ball'))
LAYERS = (('#6b4a3a', True), ('#8b5a3a', True), ('#5a3a2c', False), ('#7a5240', False), ('#6b4a3a', True), ('#4f3428', False))
put(CE, 'expl.11', ''.join(rect(120, 130 + i * 62, 440, 62, c, 2) + arr(340, 180 + i * 62, 340, 148 + i * 62, '#fff6e0', 5) if up else rect(120, 130 + i * 62, 440, 62, c, 2) + arr(340, 148 + i * 62, 340, 180 + i * 62, '#fff6e0', 5) for i, (c, up) in enumerate(LAYERS))
    + compass(670, 190, 75, 0) + tag(670, 300, 'field today') + tag(120, 100, 'newer lava', 'start') + tag(120, 530, 'older lava', 'start') + tag(450, 575, 'Arrow: which way the rock was magnetised'))
TABLE = rect(60, 70, 680, 440, '#c9a06a', 16)
put(CE, 'setup.e1.1', TABLE + rect(380, 70, 40, 440, '#f2e8b8', 0) + compass(400, 300, 120, 15) + tag(400, 565, 'Needle leans a little: read the angle')
    + tag(520, 130, 'tape line', 'start') + tag(90, 130, 'N mark on the line', 'start'))
put(CE, 'setup.e1.2', TABLE + compass(400, 300, 110, 4) + circ(610, 300, 55, STEEL) + tag(610, 395, 'steel lid') + bar(100, 280, 140, 40) + tag(170, 350, 'weak magnet') + tag(400, 565, 'Steel on one side, magnet on the other'))
put(CE, 'setup.e1.3', wire('M300,200 V140 H510') + wire('M590,140 H720 V330 H460') + wire('M380,330 H90 V200') + coil(90, 200, 8, 26, 34) + bulb(550, 140, 30) + cell(420, 330)
    + compass(195, 450, 70, -45) + tag(195, 140, '20-turn coil') + tag(550, 390, 'one AA cell') + tag(600, 470, 'close the loop for 3 s'))
put(CE, 'setup.e2.0', plate(400, 300, 200) + compass(400, 300, 70, 0) + thin(400, 230, 400, 130, RED, 10) + poly([(400, 110), (380, 140), (420, 140)], RED)
    + ''.join(rect(520 + i * 22, 260, 18, 130, '#9aa6b8', 3) for i in range(3)) + rect(505, 300, 100, 24, '#f2e8b8', 2) + tag(400, 80, 'bow arrow') + tag(640, 250, 'nails') + tag(400, 575, 'Paper plate ship from above'))
put(CE, 'setup.e2.1', rect(60, 70, 680, 440, '#f3ece0', 12) + T(400, 115, 'N', 't') + T(400, 495, 'S', 't') + T(710, 310, 'E', 't') + T(90, 310, 'W', 't') + ''.join(arr(*a, INK, 5) for a in ((400, 280, 400, 130), (400, 320, 400, 470), (440, 300, 650, 300), (360, 300, 150, 300)))
    + plate(400, 300, 70) + thin(400, 300, 400, 235, RED, 8) + tag(400, 565, 'Turn the ship to point at each mark'))
def ruled(y0, rows): return ''.join(rect(120 + c * 140, y0 + 60 * r_, 140, 60, '#fff', 0) for r_ in range(rows + 1) for c in range(4))
put(CE, 'setup.e2.2', ruled(120, 4) + ''.join(T(190 + c * 140, 160, h, 's') for c, h in enumerate(('heading', 'no steel', 'with steel', 'error')))
    + ''.join(T(190, 220 + r_ * 60 + 10, h, 't') for r_, h in enumerate('NESW')) + tag(400, 520, 'Subtract: with steel minus without'))
# ---- electromagnets ----
def foil(x, y, h=200, rot=0): return g(rect(-10, 0, 20, h, '#d6dbe6', 3), x, y, 1, rot)
put(EM, 'intro', rect(60, 80, 300, 14, DARK, 3) + rect(440, 80, 300, 14, DARK, 3) + foil(210, 94, 180) + foil(600, 94, 180, -16) + bar(110, 310, 200, 60) + bar(500, 310, 200, 60)
    + arr(618, 130, 606, 230, INK, 4) + tag(210, 420, 'no current: still') + tag(600, 420, 'current: it leans') + tag(400, 560, 'A magnet pushes a strip that carries current'))
put(EM, 'term.0', wire('M70,300 H730') + ''.join(circ(110 + i * 80, 300, 14, BLUE) + T(110 + i * 80, 308, '−', 's') for i in range(8)) + arr(250, 200, 560, 200, INK, 6) + tag(400, 160, 'charges moving along the wire') + tag(400, 450, 'moving charges are a current'))
put(EM, 'term.1', bar(280, 270, 240, 60) + fieldloops(400, 300, 120, (1.0, 1.7, 2.4)) + tag(400, 575, 'The field loops from N round to S'))
put(EM, 'term.2', compass(400, 330, 150, 60) + wire('M400,110 V545') + arr(520, 500, 520, 400, INK, 5) + tag(400, 80, 'wire over a compass') + tag(400, 585, 'current in the wire turns the needle'))
def big(x, y, s, size=100): return f'<text x="{x}" y="{y}" class="t" text-anchor="middle" style="font-size:{size}px">{s}</text>'
put(EM, 'term.12', circ(400, 290, 110, BLUE) + big(400, 325, '−') + tag(400, 470, 'electron: a tiny negative charge'))
def electron(x, y, r=24): return circ(x, y, r, BLUE) + big(x, y + r * .4, '−', r * 1.6)
put(EM, 'term.13', rect(60, 230, 680, 140, '#d6dbe6', 16) + ''.join(electron(150 + i * 165, 300) for i in range(4)) + tag(400, 200, 'foil strip') + tag(400, 440, 'electrons inside the metal can move'))
put(EM, 'term.14', ''.join(dot(60 + i * 90, 90 + j * 90, 5) for i in range(9) for j in range(6)) + f'<circle cx="400" cy="300" r="130" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>'
    + electron(530, 300) + arr(530, 265, 530, 175, RED, 6) + arr(500, 300, 430, 300, GREEN, 6) + tag(570, 160, 'moving', 'start') + tag(570, 340, 'push in', 'start') + tag(400, 575, 'A field turns a moving charge in a circle'))
put(EM, 'term.19', ''.join(tube(f'M{x},90 V510', 12, COPPER) for x in (280, 520)) + tag(400, 565, 'two straight wires, side by side'))
put(EM, 'term.20', twowires(True) + arr(300, 300, 380, 300, GREEN, 8) + arr(500, 300, 420, 300, GREEN, 8) + tag(400, 565, 'Same way: they pull together') + tag(250, 60, 'current up') + tag(550, 60, 'current up'))
put(EM, 'term.21', twowires(False) + arr(380, 300, 300, 300, RED, 8) + arr(420, 300, 500, 300, RED, 8) + tag(400, 565, 'Opposite ways: they push apart') + tag(250, 60, 'current up') + tag(550, 60, 'current down'))
put(EM, 'expl.10', sc(twowires(True, 50), 0, 60, .6) + sc(twowires(False, -50), 400, 60, .6)
    + tag(200, 105, 'same way') + tag(600, 105, 'opposite ways') + tag(200, 480, 'bow towards each other') + tag(600, 480, 'bow apart'))
put(EM, 'term.23', loop(150, 130, 650, 450, 120, 120) + bulb(400, 130, 32) + cell(400, 450) + rect(640, 230, 20, 150, '#d6dbe6', 4) + tag(400, 380, 'cell') + tag(560, 310, 'foil strip', 'end') + tag(400, 560, 'a ring: cell, bulb, strip'))
put(EM, 'term.24', coil(150, 300, 10, 45, 80) + wire('M60,300 H110') + wire('M560,300 H740') + tag(400, 450, 'a wire wound in a spiral (a coil)'))
def ring_halves(cx, cy, ro=110, ri=64):
    left = f'M{cx - 4},{cy - ro} A{ro},{ro} 0 0 0 {cx - 4},{cy + ro} L{cx - 4},{cy + ri} A{ri},{ri} 0 0 1 {cx - 4},{cy - ri} Z'
    right = f'M{cx + 4},{cy - ro} A{ro},{ro} 0 0 1 {cx + 4},{cy + ro} L{cx + 4},{cy + ri} A{ri},{ri} 0 0 0 {cx + 4},{cy - ri} Z'
    return path(left, COPPER) + path(right, '#e8c27a')
put(EM, 'term.26', ring_halves(400, 300) + rect(252, 280, 40, 40, DARK, 4) + rect(508, 280, 40, 40, DARK, 4) + tag(260, 360, 'brush') + tag(540, 360, 'brush') + tag(400, 470, 'a ring cut into two halves'))
def speaker(sound):
    b = rect(150, 170, 110, 75, '#5b6b8c', 6) + rect(150, 355, 110, 75, '#5b6b8c', 6) + rect(150, 255, 190, 90, '#9aa6b8', 6)
    b += rect(300, 240, 70, 18, COPPER, 3) + rect(300, 342, 70, 18, COPPER, 3) + poly([(370, 240), (560, 140), (560, 460), (370, 360)], '#f3ece0')
    b += tag(205, 150, 'magnet') + lead(335, 235, 420, 120, 'coil') + tag(560, 120, 'cone')
    if sound:
        b += ''.join(f'<path d="M{590 + 45 * k},{300 - 60 - 25 * k} Q{630 + 45 * k},300 {590 + 45 * k},{300 + 60 + 25 * k}" fill="none" stroke="{BLUE}" stroke-width="5"/>' for k in range(3))
    return b
put(EM, 'term.31', speaker(False) + tag(400, 560, 'A loudspeaker cut open'))
put(EM, 'expl.16', speaker(True) + tag(400, 560, 'The coil pushes the cone: sound leaves'))
FOIL = '#d6dbe6'
def tape(x, y): return f'<rect x="{x - 14}" y="{y - 10}" width="28" height="20" fill="#f2e08a" stroke="{INK}" stroke-width="2"/>'
def pencil(x0, x1, y): return rect(min(x0, x1), y - 8, abs(x1 - x0), 16, YEL, 3) + poly([(x1, y - 8), (x1 + (14 if x1 > x0 else -14), y), (x1, y + 8)], '#e9c9a0')
def book_stack(x, y, w=160): return ''.join(rect(x, y + i * 38, w, 38, c, 3) for i, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f28c28')))
put(EM, 'setup.e1.0', book_stack(40, 380) + book_stack(600, 380) + pencil(80, 330, 370) + pencil(720, 470, 370)
    + tube('M310,376 C330,560 490,560 490,376', 14, FOIL) + tape(310, 376) + tape(490, 376) + tag(400, 585, 'foil strip') + tag(400, 100, 'Hang the foil in a loose U'))
put(EM, 'setup.e1.1', loop(120, 130, 680, 470, 130, 100) + bulb(400, 130, 32) + cell(400, 470) + '<rect x="100" y="270" width="40" height="60" fill="#fff6e0"/>' + dot(120, 330, 8) + dot(120, 270, 8) + thin(120, 330, 160, 290, INK, 5)
    + tube('M680,200 V400', 18, FOIL) + tape(680, 200) + tape(680, 400) + tag(180, 300, 'switch', 'start') + tag(640, 300, 'foil strip', 'end') + tag(400, 560, 'Tape over every bare metal part') + tag(400, 215, 'bulb'))
def foil_scene(gap, blocks):
    top = 275 + 40 * gap
    b = pencil(60, 190, 140) + pencil(740, 610, 140) + tube('M150,146 C200,320 600,320 650,146', 14, FOIL) + tape(150, 146) + tape(650, 146)
    b += rect(700, 275, 50, 240, '#e8d6a8', 4) + ''.join(thin(700, 275 + 40 * i, 725, 275 + 40 * i, INK, 3) + T(680, 283 + 40 * i, str(i), 's', 'end') for i in range(6))
    b += ''.join(rect(310, top + 40 * j, 180, 40, '#7a8aa3', 4) for j in range(blocks)) + T(400, top + 28, 'magnet', 's')
    return b + thin(400, 275, 400, top, INK, 3) + tag(412, 275 + 20 * gap + 8, f'{gap} cm', 'start')
put(EM, 'setup.e2.0', foil_scene(1, 1) + tag(400, 520, 'Ruler behind the strip: magnet 1 cm below'))
put(EM, 'setup.e2.1', foil_scene(1, 2) + tag(400, 540, 'Two magnets stacked'))
put(EM, 'setup.e2.2', foil_scene(2, 1) + tag(400, 540, 'One magnet, 2 cm below'))
# ---- poles ----
def sheets(x, y, w, n): return ''.join(rect(x, y + i * 9, w, 9, '#fff', 1) for i in range(n))
def xmark(x, y, s=1): return sc(f'<path d="M-30,-30 L30,30 M30,-30 L-30,30" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>', x, y, s)
def hang(n, x=400, y0=330, gap=42): return ''.join(clip(x + (6 if i % 2 else -6), y0 + i * gap, 1.1, 0) for i in range(n))
def bez(p, t): u = 1 - t; return tuple(u ** 3 * p[0][k] + 3 * u * u * t * p[1][k] + 3 * u * t * t * p[2][k] + t ** 3 * p[3][k] for k in (0, 1))
def chains(cx, cy, hw, ks, n=22):
    pts = []
    for k in ks:
        for sg in (-1, 1):
            p = ((cx - hw, cy), (cx - hw - 90 * k, cy + sg * 100 * k), (cx + hw + 90 * k, cy + sg * 100 * k), (cx + hw, cy))
            pts += [bez(p, i / n) for i in range(n + 1)]
    return ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="#6b7184"/>' for x, y in pts)
def poles_bag(compass_on=False):
    b = bar(300, 270, 200, 60) + rect(100, 70, 600, 460, '#e8f4fb', 16, 'fill-opacity=".6"') + chains(400, 300, 100, (.6, 1.2, 1.8, 2.4))
    return b + (compass(400, 128, 50, 90) if compass_on else '')
put(UP, 'intro', bar(300, 90, 200, 60) + sheets(250, 160, 300, 6) + clip(400, 250, 1.3) + tag(400, 400, 'The pull goes through the paper') + tag(400, 450, 'clip hangs under the stack'))
put(UP, 'term.0', rect(60, 60, 680, 480, STEEL, 20) + rect(250, 150, 300, 270, '#fff', 4) + circ(400, 270, 40, '#ffd84a') + poly([(290, 400), (400, 340), (510, 400)], '#e8593b') + circ(400, 175, 28, RED) + tag(400, 480, 'fridge magnet holds the drawing'))
put(UP, 'term.1', bar(290, 210, 220, 60) + ''.join(clip(x + d, 315 + j * 42, 1.1, r) for x, d, r in ((300, -6, 12), (500, 6, -12)) for j in range(2)) + tag(400, 150, 'clips cluster at both ends') + tag(400, 520, 'the poles pull the strongest'))
put(UP, 'term.2', bar(300, 110, 200, 60) + clip(400, 400, 1.3) + arr(400, 360, 400, 215, GREEN, 8) + tag(400, 500, 'The clip jumps up to the pole'))
put(UP, 'term.3', bar(300, 110, 200, 60) + clip(400, 400, 1.3) + arr(400, 285, 400, 185, INK, 4) + arr(400, 285, 400, 355, INK, 4) + tag(460, 280, 'gap', 'start') + tag(400, 500, 'The pull works across a gap'))
put(UP, 'term.5', bar(140, 270, 200) + bar(440, 270, 200) + arr(350, 300, 385, 300, GREEN, 6) + arr(430, 300, 395, 300, GREEN, 6) + tag(390, 200, 'unlike poles') + tag(390, 400, 'they pull together'))
put(UP, 'term.6', bar(140, 270, 200) + bar(440, 270, 200, 60, True) + arr(385, 300, 350, 300, RED, 6) + arr(395, 300, 430, 300, RED, 6) + tag(390, 200, 'like poles') + tag(390, 400, 'they push apart'))
put(UP, 'term.7', rect(120, 360, 170, 24, '#8f8f98', 6) + rect(120, 360, 85, 24, RED, 6) + bar(460, 330, 220, 70) + arr(205, 340, 205, 290, GREEN, 6) + arr(570, 310, 570, 130, GREEN, 6) + tag(205, 430, 'fridge magnet') + tag(570, 450, 'bar magnet') + tag(400, 560, 'longer arrow: stronger pull'))
put(UP, 'term.9', bar(300, 90, 200, 60) + hang(3, 400, 195) + tag(400, 470, 'a chain of three clips') + tag(400, 520, 'count the clips that hang'))
put(UP, 'term.10', bar(300, 90, 200, 60) + hang(2, 400, 195) + tag(520, 205, 'clip 1', 'start') + tag(520, 247, 'clip 2', 'start') + tag(400, 420, 'Clip 1 turns into a small magnet') + tag(400, 470, 'and holds clip 2'))
def slide(x_mag, label, arrow=False):
    b = rect(60, 380, 680, 56, '#e8d6a8', 4) + ''.join(thin(100 + 8 * i * 5, 380, 100 + 8 * i * 5, 395 if i % 5 else 410, INK, 2) for i in range(16))
    return b + clip(100, 340, 1.2, 90) + bar(x_mag, 300, 160, 56) + tag(100, 465, '0') + (arr(x_mag - 10, 328, x_mag - 90, 328, INK, 4) if arrow else '') + label
put(UP, 'term.11', slide(220, tag(400, 535, 'The magnet is 3 centimetres from the clip') + tag(220, 465, '3')))
put(UP, 'setup.e1.2', slide(580, tag(400, 535, 'Slide the magnet in until the clip jumps') + tag(600, 465, 'start about 15 cm away'), True))
put(UP, 'term.12', bar(280, 270, 240, 60) + fieldloops(400, 300, 120, (1.0, 1.7, 2.4)) + tag(400, 585, 'Arrows show the field round a magnet'))
put(UP, 'term.13', bar(280, 270, 240, 60) + fieldloops(400, 300, 120, (1.0, 1.7, 2.4), False) + tag(400, 585, 'Field lines loop round a bar magnet'))
put(UP, 'term.20', tube('M300,150 V300 A100,100 0 0 0 400,400', 44, RED) + tube('M400,400 A100,100 0 0 0 500,300 V150', 44, BLUE) + rect(270, 92, 260, 36, '#9aa6b8', 4)
    + tag(400, 520, 'horseshoe magnet with a bar across') + tag(560, 118, 'keeper bar', 'start'))
put(UP, 'term.22', bar(300, 400, 200, 60) + compass(400, 220, 90, 90) + tag(400, 520, 'The needle lies along the field') + tag(400, 100, 'compass beside a bar magnet'))
put(UP, 'term.32', bar(300, 90, 200, 60) + clip(400, 270, 1.4) + arr(330, 330, 330, 190, GREEN, 7) + arr(470, 230, 470, 360, RED, 7) + tag(310, 400, 'magnet pull', 'end') + tag(490, 400, 'gravity', 'start') + tag(400, 500, 'The clip hangs when the two pulls balance'))
put(UP, 'term.36', rect(60, 430, 680, 60, '#9aa6b8', 6) + ''.join(rect(90 + i * 68, 400, 50, 30, RED if i % 2 else BLUE, 3) for i in range(10)) + rect(130, 260, 540, 100, '#fff', 40) + ''.join(rect(180 + i * 90, 285, 50, 36, SKY, 6) for i in range(5))
    + ''.join(arr(x, 395, x, 368, GREEN, 5) for x in (190, 400, 610)) + tag(400, 180, 'a train floating above its track') + tag(400, 560, 'no wheels touch: a gap'))
put(UP, 'expl.0', poly([(260, 110), (540, 110), (510, 480), (290, 480)], '#e9f6ff') + poly([(268, 220), (532, 220), (511, 474), (289, 474)], '#9fd4f2') + clip(300, 360, 1.3, 8) + rect(130, 300, 110, 120, '#7a8aa3', 8) + arr(330, 420, 330, 300, GREEN, 6)
    + tag(185, 280, 'magnet') + tag(400, 175, 'water') + tag(400, 575, 'The magnet lifts the clip through the wall'))
put(UP, 'expl.9', bar(80, 170, 220, 50) + bar(80, 230, 220, 50, True) + rect(60, 160, 20, 130, '#9aa6b8', 3) + rect(300, 160, 20, 130, '#9aa6b8', 3) + tag(190, 330, 'iron keepers on the ends') + tag(190, 365, 'N beside S')
    + sc(circ(0, 0, 34, '#ffd84a') + ''.join(thin(*pol(0, 0, 44, a), *pol(0, 0, 60, a), '#f2a516', 5) for a in range(0, 360, 45)), 590, 130) + bar(480, 300, 220, 50) + xmark(590, 325, 1.6) + tag(590, 400, 'not in hot sun') + tag(400, 565, 'Store in pairs with keepers'))
put(UP, 'term.17', poly([(250, 300), (310, 210), (420, 190), (530, 240), (560, 340), (470, 410), (330, 400)], '#3b3f4a') + thin(555, 300, 640, 270, '#9aa6b8', 7) + circ(644, 268, 8, '#9aa6b8') + tag(400, 480, 'lodestone: a rock that holds an iron pin'))
def mound(spiky):
    if spiky:
        pts = [(270, 430)] + [p for i in range(11) for p in ((282 + i * 22, 330 - 55 * (1 - abs(i - 5) / 5.5) * (1 + .3 * (i % 2))), (293 + i * 22, 410))] + [(530, 430)]
        return poly(pts, '#262a38')
    return poly([(200, 440), (400, 300), (600, 440)], '#3b3f4a') + ''.join(dot(260 + (i * 47) % 280, 420 - (i * 31) % 80 * .6 + 10, 3, '#6b7184') for i in range(30))
put(UP, 'term.23', bar(250, 430, 300, 70) + mound(True) + tag(400, 560, 'Dark liquid stands up in spikes') + tag(400, 150, 'it follows the field'))
put(UP, 'term.35', bar(300, 90, 200, 50) + mound(False) + ''.join(dot(380 + i * 20, 190 + (i % 3) * 25, 4, '#3b3f4a') for i in range(5)) + tag(400, 540, 'A magnet picks dark sand out of a heap'))
put(UP, 'term.34', rect(180, 250, 440, 270, '#4aa3df', 16) + rect(180, 300, 440, 60, '#2b2f3a', 0) + bar(520, 90, 160, 60) + xmark(430, 390, 2) + tag(400, 220, 'bank card with a dark stripe') + tag(400, 575, 'Keep magnets away from the stripe'))
put(UP, 'term.21', poles_bag() + tag(400, 560, 'Filings in a bag make chains over a magnet'))
put(UP, 'setup.e2.0', rect(100, 150, 600, 300, '#e8f4fb', 16) + ''.join(dot(130 + (i * 97) % 540, 180 + (i * 53) % 240, 3.5, '#6b7184') for i in range(110)) + tag(400, 520, 'A thin layer of filings, flat on the table'))
put(UP, 'setup.e2.2', poles_bag() + tag(400, 560, 'Chains from pole to pole, thickest at the ends'))
put(UP, 'setup.e2.3', poles_bag(True) + tag(400, 560, 'The compass points along a chain'))
put(UP, 'setup.e1.0', rect(40, 300, 720, 280, '#c9a06a', 12) + rect(560, 60, 200, 150, '#e8d6a8', 6) + rect(590, 90, 40, 80, '#2b2f3a', 6) + rect(650, 110, 90, 56, '#4aa3df', 4)
    + bar(80, 330, 120, 40) + bar(80, 400, 150, 50, True) + bar(80, 480, 100, 36) + ''.join(T(60 + 0, y, c, 't', 'end') for y, c in ((360, 'A'), (435, 'B'), (510, 'C')))
    + rect(420, 340, 110, 80, '#e8593b', 6) + clip(450, 380, 1, 40) + clip(500, 380, 1, 70) + rect(300, 520, 260, 36, '#e8d6a8', 3) + tag(430, 545, 'ruler') + tag(670, 235, 'phone, card') + tag(670, 265, 'far away') + tag(475, 450, 'clips'))
put(UP, 'setup.e1.1', bar(300, 90, 200, 60) + hang(3, 400, 195) + tag(400, 470, 'Hang clips in a chain and count'))
put(UP, 'setup.e1.3', bar(300, 90, 200, 60) + sheets(250, 160, 300, 6) + clip(400, 250, 1.3) + tag(400, 400, 'Lift a stack of paper by the magnet') + tag(400, 450, 'a clip hangs under the stack'))
# ---- biomimicry ----
def top_tripod(x, y, s):
    b = ''.join(thin(0, 0, *pol(0, 0, 95, a), INK, 12) + thin(0, 0, *pol(0, 0, 95, a), RED, 6) + circ(*pol(0, 0, 95, a), 9, RED) for a in (0, 120, 240)) + circ(0, 0, 22, DARK)
    return sc(b, x, y, s)
put(UB, 'roots.0', top_tripod(140, 300, 1) + triangle(400, 300, .85, 'A') + legs6(400, 300, .85, 'A') + triangle(660, 300, .85, 'A') + legs6(660, 300, .85, 'A', 'robot')
    + f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in (pol(140, 300, 95, 0), pol(140, 300, 95, 120), pol(140, 300, 95, 240)))}" fill="{RED}" fill-opacity=".2" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>'
    + tag(140, 450, 'tripod') + tag(400, 450, 'cockroach') + tag(660, 450, 'robot') + tag(400, 540, 'Each stands on three points: a triangle') + tag(400, 80, 'seen from above'))
def tripod(feet, ground):
    b = ground + ''.join(tube(f'M400,260 L{fx},{fy}', 10, '#6a7b9c') + circ(fx, fy, 8, INK) for fx, fy in feet) + rect(350, 200, 100, 70, '#4a5068', 10) + circ(400, 235, 22, '#9aa6b8')
    return b
FLAT = '<rect class="o" x="-10" y="470" width="820" height="150" fill="#c9b17a"/>'
put(UB, 'term.0', tripod(((260, 470), (400, 480), (540, 470)), FLAT) + f'<ellipse cx="400" cy="475" rx="150" ry="14" fill="{RED}" fill-opacity=".25"/>' + tag(400, 140, 'three feet') + tag(400, 565, 'Three points always touch the floor'))
UNEVEN = '<polygon class="o" points="-10,620 -10,470 310,470 310,515 480,515 480,440 810,440 810,620" fill="#c9b17a"/>'
put(UB, 'term.6', tripod(((240, 470), (395, 515), (610, 440)), UNEVEN) + tag(400, 140, 'uneven ground') + tag(400, 575, 'A tripod stands firm on uneven ground'))
put(UB, 'term.7', legs6(400, 280, 1.3, 'both') + circ(160, 520, 12, RED) + tag(185, 527, 'one set of three', 'start') + circ(430, 520, 12, BLUE) + tag(455, 527, 'the other set', 'start') + tag(400, 70, 'Two sets of three legs take turns'))
put(UB, 'expl.3', triangle(200, 300, .85, 'A') + legs6(200, 300, .85, 'A') + triangle(600, 300, .85, 'B') + legs6(600, 300, .85, 'B') + tag(200, 470, 'first set down') + tag(600, 470, 'second set down') + tag(400, 560, 'Always a triangle on the ground'))
def rhex_leg(x): return tube(f'M{x},300 C{x - 70},320 {x - 70},390 {x},410', 14, '#f28c28')
put(UB, 'term.1', rect(230, 230, 340, 80, '#5b6b8c', 14) + circ(540, 270, 16, RED) + ''.join(rhex_leg(x) for x in (290, 400, 510)) + '<rect class="o" x="-10" y="425" width="820" height="200" fill="#e8d6a8"/>'
    + tag(400, 180, 'RHex: six springy legs') + tag(130, 395, 'C-shaped leg') + tag(400, 575, 'It walks on sand and rubble'))
put(UB, 'term.3', '<rect class="o" x="-10" y="440" width="820" height="180" fill="#c9b17a"/>' + rect(130, 330, 200, 60, '#e8593b', 12) + circ(180, 408, 32, DARK) + circ(280, 408, 32, DARK) + circ(180, 408, 12, GREY) + circ(280, 408, 12, GREY)
    + circ(420, 394, 46, YEL) + dash('M280,408 H470', INK, 3) + tag(480, 400, 'axle height', 'start') + tag(480, 340, 'pencil', 'start') + tag(400, 160, 'The pencil is taller than the wheel radius') + tag(400, 560, 'so the toy car stops'))
def lerp(p, q, f): return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
def cube(x, y, a, n=1, cols=('#f6c744', '#e8a42a', '#fbe08a')):
    dx, dy = a * .87, a * .5
    bl, bf, br, tl, tf, tr, tb = (x - dx, y - dy), (x, y), (x + dx, y - dy), (x - dx, y - a - dy), (x, y - a), (x + dx, y - a - dy), (x, y - a - 2 * dy)
    b = poly([bl, bf, tf, tl], cols[1]) + poly([bf, br, tr, tf], cols[0]) + poly([tl, tf, tr, tb], cols[2])
    def ln(p, q): return thin(p[0], p[1], q[0], q[1], INK, 2.5)
    for i in range(1, n):
        f = i / n
        for p, q in ((bl, bf), (bf, br)):
            m = lerp(p, q, f); b += ln(m, (m[0], m[1] - a))
        for p, q in ((bl, bf), (bf, br)):
            b += ln((p[0], p[1] - a * f), (q[0], q[1] - a * f))
        b += ln(lerp(tl, tb, f), lerp(tf, tr, f)) + ln(lerp(tl, tf, f), lerp(tb, tr, f))
    return b
put(UB, 'term.10', cube(200, 420, 70) + cube(560, 450, 140, 2) + tag(200, 490, '1 unit long') + tag(560, 520, '2 units long: 8 small cubes') + tag(400, 80, 'Double the sides: 8 times the weight') + tag(400, 575, '2 x 2 x 2 = 8'))
put(UB, 'term.11', circ(400, 300, 190, '#4aa3df') + circ(400, 300, 140, '#fff6e0') + lead(520, 190, 640, 120, 'ring of plastic', 'start') + lead(400, 300, 480, 400, 'hole') + tag(400, 585, 'The cut end of a straw is a ring'))
def web():
    spokes = [pol(400, 300, 250 + (14 if k % 3 == 0 else -10 if k % 3 == 1 else 0), 30 * k) for k in range(12)]
    b = ''.join(thin(400, 300, x, y, INK, 3) for x, y in spokes) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in spokes)}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    sp = [pol(400, 300, 26 + a / 360 * 22, a) for a in range(0, 360 * 9 + 1, 15)]
    return b + f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in sp)}" fill="none" stroke="#c98f3a" stroke-width="3"/>' + circ(400, 300, 8, DARK)
put(UB, 'term.21', web() + lead(*pol(400, 300, 250, 60), 700, 120, 'frame') + lead(*pol(400, 300, 120, 270), 90, 80, 'spoke', 'end') + lead(*pol(400, 300, 175, 215), 100, 560, 'sticky spiral'))
put(UB, 'term.26', leaf(400, 380, 300, 130, -8, '#5fae4a') + caterpillar(400, 330, 1.7, '#fffdf5', '#8b5a2b') + tag(400, 130, 'A silkworm eats mulberry leaves') + tag(400, 560, 'it grows fat, then spins a cocoon'))
put(UB, 'term.27', cocoon(200, 320, 100, 135) + tube('M270,230 C380,90 470,300 560,170 S700,200 640,330', 5, '#fffdf5') + rect(590, 330, 100, 90, '#c9a06a', 8) + rect(570, 320, 140, 16, '#8b6b4a', 4) + rect(570, 414, 140, 16, '#8b6b4a', 4)
    + tag(200, 500, 'one cocoon') + tag(640, 480, 'reel') + tag(400, 80, 'One cocoon unwinds into one long thread') + tag(400, 565, 'several hundred metres'))
def chain(pts, cols, r=13): return ''.join(circ(x, y, r, cols[i % len(cols)]) for i, (x, y) in enumerate(pts))
put(UB, 'term.33', chain([(60 + i * 24, 300 + 70 * math.sin(i / 3.2)) for i in range(30)], ('#e8593b', '#4aa3df', '#7ab648', '#f6c744')) + tag(400, 130, 'A silk protein: a very long chain') + tag(400, 520, 'many small units joined end to end'))
put(UB, 'term.18', el(210, 310, 90, 120, '#fffdf5') + circ(210, 330, 42, '#f6c744') + cocoon(570, 310, 90, 120) + big(390, 330, '=', 70) + tag(210, 500, 'egg white') + tag(570, 500, 'silk') + tag(400, 100, 'Both are made of protein'))
put(UB, 'term.23', rect(180, 90, 440, 18, DARK, 4) + tube('M300,108 V400', 5, '#fffdf5') + tube('M500,108 V400', 5, '#9aa6b8') + rect(250, 400, 100, 70, '#8b6b4a', 6) + rect(450, 400, 100, 70, '#8b6b4a', 6)
    + tag(300, 520, 'silk thread') + tag(500, 520, 'steel wire') + tag(400, 70, 'Same thickness, about the same strength'))
def spinneret(title, bottom):
    b = path('M110,200 L420,265 L420,335 L110,400 Z', '#fff1c9') + rect(420, 265, 120, 70, '#fff1c9', 0) + poly([(540, 265), (580, 285), (580, 315), (540, 335)], '#fff1c9')
    for k in range(7):
        b += wl([(130 + t, 240 + k * 22 + 16 * math.sin(t / 7 + k)) for t in range(0, 130, 4)], '#c98f3a', 3)
    for k in range(4):
        b += thin(260, 285 + k * 16, 540, 285 + k * 16, '#c98f3a', 3)
    return b + thin(580, 300, 740, 300, '#c98f3a', 6) + tag(210, 440, 'thick liquid') + tag(400, 215, 'narrowing tube') + tag(660, 340, 'solid thread') + tag(400, 80, title) + tag(400, 560, bottom)
put(UB, 'term.25', spinneret('Silk is drawn through a narrowing tube', 'tangled chains line up on the way'))
put(UB, 'expl.13', spinneret('Inside a silk gland', 'chains line up, so the liquid becomes a strong thread'))
put(UB, 'term.15', rect(330, 70, 140, 30, DARK, 6) + ''.join(tube(d, 26, SKY) for d in ('M360,100 C290,170 290,270 350,330', 'M440,100 C510,170 510,270 450,330', 'M400,100 V250')) + circ(400, 350, 76, RED) + poly([(375, 285), (400, 272), (425, 285), (410, 295), (390, 295)], GREEN)
    + tag(400, 500, 'Soft fingers hold a ripe tomato') + tag(400, 540, 'without bruising it'))
def bricks():
    b = ''
    for r_ in range(9):
        for c in range(-1, 8):
            x = 80 + c * 88 + (44 if r_ % 2 else 0)
            if x < 60 or x + 84 > 740: continue
            b += f'<rect x="{x}" y="{150 + r_ * 34}" width="84" height="30" rx="3" fill="{"#f4b8c8" if r_ == 5 else "#fff"}" stroke="#7a3d7a" stroke-width="3"/>'
    return b
put(UB, 'expl.17', bricks() + wl([(400, 130), (395, 170), (410, 200), (392, 235), (405, 270), (395, 300), (402, 330)], RED, 7) + tag(400, 100, 'crack') + tag(110, 125, 'chalk bricks', 'start') + tag(400, 520, 'pink row: soft layer') + tag(400, 560, 'The crack stops at the soft layer'))
def scissors(x, y): return thin(x - 40, y + 60, x + 40, y - 60, INK, 8) + thin(x + 40, y + 60, x - 40, y - 60, INK, 8) + circ(x - 40, y + 70, 20, RED) + circ(x + 40, y + 70, 20, RED)
put(UB, 'setup.e1.0', ''.join(rect(120, 200 + i * 26, 440, 22, ('#f6c744', '#e8593b')[i % 2], 10) for i in range(8)) + dash('M500,170 V430', INK, 3) + scissors(500, 190) + tag(320, 470, 'eight straws, all the same length') + tag(400, 80, 'Cut them all together'))
put(UB, 'setup.e1.3', '<rect class="o" x="-10" y="470" width="820" height="150" fill="#c9b17a"/>' + circ(265, 468, 16, GREY) + stool(190, 330, (-50, 0, 50), None, -5) + stool(600, 330, (-55, -20, 20, 55), 3)
    + f'<path class="o n" style="stroke:{RED}" d="M690,300 A70,40 0 0 1 700,360" marker-end="url(#a)"/>' + tag(190, 540, 'three legs: tilts, then stays still') + tag(600, 540, 'four legs: rocks') + tag(400, 100, 'Does it rock, or tilt and stay?'))
put(UB, 'setup.e2.1', rect(180, 360, 440, 150, '#9aa6b8', 18) + rect(240, 340, 320, 24, '#c9ced8', 6) + rect(300, 410, 200, 70, '#e8f4fb', 8) + T(400, 455, 'g', 't') + cube(400, 340, 70) + tag(400, 570, 'Weigh each cube three times'))
def squares(x, n): return ''.join(f'<rect x="{x + i * 40}" y="{140 + j * 40}" width="40" height="40" fill="#f6c744" stroke="{INK}" stroke-width="2"/>' for i in range(n) for j in range(n))
put(UB, 'setup.e2.2', rect(60, 90, 680, 400, '#fff', 8) + ''.join(thin(60 + 40 * i, 90, 60 + 40 * i, 490, '#c9d6e8', 1.5) for i in range(1, 17)) + ''.join(thin(60, 90 + 40 * j, 740, 90 + 40 * j, '#c9d6e8', 1.5) for j in range(1, 10))
    + squares(100, 2) + squares(260, 3) + squares(460, 4) + tag(140, 330, '2 x 2: 4 squares') + tag(320, 330, '3 x 3: 9 squares') + tag(540, 330, '4 x 4: 16 squares') + tag(400, 560, 'Count the squares each cube covers'))
# ---- magnets and materials ----
MM = 'sci.magnets.magnets-and-materials.L5'
put(MM, 'term.10', circ(400, 300, 190, '#d9a441') + circ(400, 300, 120, '#d6dbe6') + big(400, 335, '10', 90) + f'<circle cx="400" cy="300" r="132" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="10 8"/>'
    + lead(500, 230, 540, 70, 'copper and nickel', 'end') + tag(400, 575, 'A ten-rupee coin: silver-coloured centre'))
put(MM, 'expl.10', bar(300, 70, 200, 60) + circ(400, 280, 90, '#d6dbe6') + ''.join(thin(*pol(400, 280, 90, a), *pol(400, 280, 60, a + 25), '#9aa6b8', 4) for a in range(0, 360, 40)) + arr(400, 185, 400, 140, GREEN, 5)
    + circ(600, 440, 100, '#d6dbe6') + circ(600, 440, 62, '#d9a441') + big(600, 465, '1', 60) + dash('M470,330 L520,380', INK, 3) + tag(180, 330, 'foil ball') + tag(600, 580, 'a coin hides inside') + tag(190, 400, 'the magnet lifts it'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
