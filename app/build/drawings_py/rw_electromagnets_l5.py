"""The pictures of sci.magnets.electromagnets.L5: cards, steps, things needed, flashcards and the story model.
python3 app/build/drawings_py/rw_electromagnets_l5.py <out dir>   writes <key>.svg; render with render_svg.js, add with
app/build/add_drawing.py. Everywhere: orange arrow = current (plus to minus), blue = field (north to south), green = push."""
import math, os, random, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed
from l5_two_strands import big
O = sys.argv[1]
CUR, FLD, PSH, N, S, CU, FOIL, WHITE, SKIN, WOOD, GREY, YEL, RED, TEAL = '#d9700a', '#2f6fb5', '#1f8a4c', '#e0483a', '#3f7fd0', '#c77a35', '#dfe5ee', '#ffffff', '#b9744a', '#d8b07a', '#8f98aa', '#ffd84d', '#c62f23', '#0f6b63'
def save(key, title, body, foot=None, good=True):
    t = big(400, 52, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 23, TEAL if good else RED) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def copy(a, *bs):
    for b in bs: shutil.copy(f'{O}/{a}.svg', f'{O}/{b}.svg')
def arrow(x1, y1, x2, y2, col=CUR, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = 13 + w; p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def arc(cx, cy, rx, ry, a0, a1, col=FLD, w=7, head=True):
    P = lambda a: (round(cx + rx * math.cos(math.radians(a)), 1), round(cy + ry * math.sin(math.radians(a)), 1)); pts = [P(a0 + (a1 - a0) * i / 40) for i in range(41)]
    b = line(pts, w, f'stroke="{col}"')
    if head: (x1, y1), (x2, y2) = pts[-4], pts[-1]; b += arrow(x1, y1, x2, y2, col, w)
    return b
def ln(x1, y1, x2, y2, col=CU, w=7): return line([(x1, y1), (x2, y2)], w, f'stroke="{col}"')
def wire(*pts, col=CU, w=7): return line(list(pts), w, f'stroke="{col}"')
def lab(x, y, s, size=25, col=INK, a='middle'): return ''.join(big(x, y + i * size * 1.2, t, size, col, a) for i, t in enumerate(s.split('|')))
def rot(b, x, y, a): return f'<g transform="rotate({a} {x} {y})">{b}</g>'
def at(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def tube(pts, w, col): return line(pts, w + 7) + line(pts, w, f'stroke="{col}"')
def no(x, y, r): return ln(x - r, y - r, x + r, y + r, RED, 12) + ln(x - r, y + r, x + r, y - r, RED, 12)
def shade(c): return {N: '#b9362b', S: '#2c62a8'}.get(c, '#5c6478')
# --- things
def batt(x, y, L=120, flip=False):  # lying, plus on the right
    b = rect(-L / 2, -24, L - 14, 48, '#4a4f66', 6) + rect(L / 2 - 46, -24, 32, 48, '#e8a13a', 4) + rect(L / 2 - 14, -11, 14, 22, GREY, 2) + big(L / 2 - 30, 9, '+', 28) + big(-L / 2 + 20, 7, '−', 28, WHITE)
    return at(f'<g transform="scale({-1 if flip else 1} 1)">{b}</g>', x, y) if not flip else at(rot(b, 0, 0, 180), x, y)
def bulb(x, y, on=False, s=1):
    b = (''.join(ln(44 * math.cos(a), -34 + 44 * math.sin(a), 60 * math.cos(a), -34 + 60 * math.sin(a), '#e8a317', 5) for a in [math.radians(k) for k in range(-210, 31, 40)]) if on else '')
    return at(b + circ(0, -34, 32, YEL if on else WHITE) + path('M-12,-8 L-8,-34 L0,-26 L8,-34 L12,-8', w=3, col='#c96a12' if on else INK) + rect(-16, -4, 32, 26, GREY, 4), x, y, s)
def switch(x, y, closed=False):
    return rect(x - 52, y - 24, 104, 48, '#efe2c4', 6) + dot(x - 32, y, 9, '#b98a2a') + dot(x + 32, y, 9, '#b98a2a') + (ln(x - 32, y, x + 32, y, GREY, 8) if closed else ln(x - 32, y, x + 22, y - 38, GREY, 8))
def disc(x, y, col=GREY, t='', rx=70, h=30, ry=22, fs=27):  # a flat round magnet, top middle at x,y
    return f'<path class="o" d="M{x - rx},{y} L{x - rx},{y + h} A{rx},{ry} 0 0 0 {x + rx},{y + h} L{x + rx},{y} Z" fill="{shade(col)}"/>' + el(x, y, rx, ry, col) + (big(x, y + fs * .36, t, fs, WHITE) if t else '')
def barm(x, y, w=180, h=54, l='N'):
    r = 'S' if l == 'N' else 'N'; c = {'N': N, 'S': S}
    return rect(x - w / 2, y - h / 2, w / 2, h, c[l], 4) + rect(x, y - h / 2, w / 2, h, c[r], 4) + big(x - w / 4, y + 11, l, 32, WHITE) + big(x + w / 4, y + 11, r, 32, WHITE)
def comp(x, y, a=0, r=40, glass=True):  # needle: red end points a degrees clockwise from up
    n = poly([(x - r * .17, y), (x, y - r * .78), (x + r * .17, y)], N) + poly([(x - r * .17, y), (x, y + r * .78), (x + r * .17, y)], WHITE)
    return circ(x, y, r, '#fdfaf0') + rot(n, x, y, a) + dot(x, y, 4)
def books(x, y, n=4, w=150): return ''.join(rect(x - w / 2 + (k % 2) * 8, y - 28 * (k + 1), w, 28, ['#c9584a', '#4d82b8', '#6aa564', '#d9a441'][k % 4], 4) for k in range(n))
def pencil(x1, y1, x2, y2): # tip at x2
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d, o: (round(x2 - d * math.cos(a) - o * math.sin(a), 1), round(y2 - d * math.sin(a) + o * math.cos(a), 1)); L = math.hypot(x2 - x1, y2 - y1)
    return poly([q(L, 9), q(22, 9), q(22, -9), q(L, -9)], '#f2c230') + poly([q(22, 9), (x2, y2), q(22, -9)], '#f0dcb4') + poly([q(8, 3.4), (x2, y2), q(8, -3.4)], INK)
def face(x, y, hair='#2b2320', s=1): return at(circ(0, 0, 36, SKIN) + f'<path d="M-37,-4 C-42,-50 42,-50 37,-4 C18,-24 -18,-24 -37,-4Z" fill="{hair}"/>' + dot(-12, 2, 4) + dot(12, 2, 4) + path('M-11,15 Q0,24 11,15', w=3), x, y, s)
# --- the foil strip over a magnet, seen from the front and a little from above. y goes away from the viewer
KX, KY = .62, .5
def strip(x0, y0, s=1, sw=0, half=120, sag=95, col=FOIL, dash=False, w=13):
    th = math.radians(sw); pts = []
    for i in range(33):
        x = -half + half * i / 16; h = sag * (1 - (x / half) ** 2); d = math.sin(th) * h; z = sag - math.cos(th) * h
        pts.append((round(x0 + s * (x - KX * d), 1), round(y0 - s * (z - KY * d), 1)))
    return dashed(pts, '#8a93a6', 4) if dash else tube(pts, w * s, col)
def rig(x0, y0, s=1, sw=0, cur=1, pole='N', field=True, push=True, n=1, gap=62, sag=95, names=False, mark=None, half=120, pen=True, plain=False, curw=8):
    """sw > 0: swung towards the viewer. y0 is the lowest point of the hanging strip"""
    c = GREY if plain else {'N': N, 'S': S}[pole]; b = ''
    for k in range(n - 1, -1, -1): b += disc(x0, y0 + s * (gap + 34 * k), c, '' if k else (mark or ('' if plain else pole)), 72 * s, 30 * s, 22 * s, 27 if s > .8 else 25)
    if field:
        for dx in (-38, 38):
            a, e = (gap - 12, -40) if pole == 'N' else (-40, gap - 14); b += arrow(x0 + s * dx, y0 + s * a, x0 + s * dx, y0 + s * e, FLD, 7)
    if sw: b += strip(x0, y0, s, 0, half, sag, dash=True)
    b += strip(x0, y0, s, sw, half, sag)
    if pen: b += pencil(x0 - s * (half + 90), y0 - s * sag, x0 - s * (half - 12), y0 - s * sag) + pencil(x0 + s * (half + 90), y0 - s * sag, x0 + s * (half - 12), y0 - s * sag)
    if cur: b += arrow(x0 - s * 58 * cur, y0 - s * (sag + 34), x0 + s * 58 * cur, y0 - s * (sag + 34), CUR, curw)
    if push and sw:
        k = 1 if sw > 0 else -1; h = math.sin(math.radians(abs(sw))) * sag; z = sag - math.cos(math.radians(sw)) * sag
        x, y = x0 - k * s * KX * h, y0 - s * (z - k * KY * h); b += arrow(x - k * 8, y + k * 6, x - k * (8 + 105 * s * KX), y + k * (6 + 105 * s * KY), PSH, 10)
    if names: b += big(x0, y0 - s * (sag + 52), 'current', 26, CUR) + big(x0 + s * 62, y0 + 8, 'field', 26, FLD, 'start') + big(x0 - s * 160, y0 + s * 64, 'push', 26, PSH)
    return b
# --- hands
def skin(strokes):  # one shape out of thick strokes
    return ''.join(line(p, w + 9) for p, w in strokes) + ''.join(line(p, w, f'stroke="{SKIN}"') for p, w in strokes)
def lefthand(x, y, s=1, names=True, arrows=True):  # first finger up, second right, thumb to the viewer
    b = skin([([(-6, 190), (0, 90)], 74), ([(0, 80), (4, 10)], 82), ([(-4, -20), (-6, -150)], 34), ([(24, 0), (165, -4)], 34)])
    b += skin([([(28, 44), (70, 44)], 32), ([(28, 78), (62, 78)], 30)]) + skin([([(-14, 52), (-62, 84), (-112, 122)], 36)])
    b += path('M-20,60 Q-4,44 10,40', w=3)
    if arrows: b += arrow(-6, -176, -6, -250, FLD, 9) + arrow(192, -4, 270, -4, CUR, 9) + arrow(-136, 141, -204, 196, PSH, 9)
    if names: b += lab(20, -214, 'first finger:|field', 26, FLD, 'start') + lab(196, 46, 'second finger:|current', 26, CUR, 'start') + lab(-214, 118, 'thumb:|push', 26, PSH)
    return at(b, x, y, s)
def grip(x, y, s=1, col=CU, rod=None, up=True):  # a right hand round an upright wire, seen from the front
    b = skin([([(-250, 40), (-90, 12)], 78), ([(-70, 0), (-20, 0)], 120)]) + (rod or ln(0, -190, 0, 190, INK, 22) + ln(0, -190, 0, 190, col, 15))
    for k in range(4): b += skin([([(-44, -42 + 32 * k), (40 - 3 * k, -42 + 32 * k)], 24)])
    return at(b + skin([([(-56, -50), (-26, -84), (-20, -140)], 28)]), x, y, s)
def ring2(x, y, r, n=True):  # field circle round an upright wire, the near side runs to the right
    return arc(x, y, r, r * .3, 200, 20, FLD, 6) + arc(x, y, r, r * .3, 200, 380, FLD, 4, False).replace('stroke-linecap="round"', 'stroke-dasharray="3 9" stroke-linecap="round"') if n else ''
def ring_circuit(x=0, y=0, closed=False, names=True, foil=True):
    w = wire((110, 190), (110, 150), (190, 150)) + wire((190, 150), (300, 150)) + wire((300, 150), (470, 150), (520, 220)) + wire((700, 220), (740, 260), (740, 440), (230, 440)) + wire((230, 440), (110, 440), (110, 410))
    b = f'<rect x="40" y="82" width="350" height="420" rx="14" fill="#fbf3de" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>' + w
    b += rot(batt(110, 245, 110), 110, 245, -90) + rot(batt(110, 355, 110), 110, 355, -90) + bulb(205, 150, closed, .8) + switch(310, 150, closed) + bulb(250, 440, closed)
    b += strip(610, 320, .76, 0, 120, 130)
    if names: b += lab(172, 290, '2 batteries', 25, INK, 'start') + big(205, 204, 'bulb 1', 25) + big(318, 204, 'switch', 25) + big(250, 494, 'bulb 2', 25) + big(610, 195, 'foil strip', 26) + lab(565, 420, '30 centimetres or more', 24, TEAL) + arrow(480, 385, 396, 385, TEAL, 5) + arrow(480, 385, 610, 385, TEAL, 5)
    return b
# ================= cards
def electron(x, y, r=13): return circ(x, y, r, '#a8c8ee') + ln(x - 6, y, x + 6, y, INK, 3)
b = wire((230, 150), (620, 150), (620, 430), (180, 430), (180, 150), (230, 150), w=26) + batt(400, 150, 170, True) + bulb(400, 430, True, 1.25)
for p in ((590, 150), (520, 150), (620, 230), (620, 300), (620, 370), (560, 430), (490, 430), (310, 430), (240, 430), (180, 380), (180, 310), (180, 240), (230, 150)): b += electron(*p)
b += arrow(140, 200, 140, 390, CUR, 9) + big(70, 300, 'current', 27, CUR) + arrow(662, 200, 662, 390, '#4a72a8', 6) + lab(728, 290, 'elec-|trons', 27, '#4a72a8') + big(310, 112, 'plus', 25) + big(490, 112, 'minus', 25)
save('expl.0.0', 'A current in a ring', b, 'The current arrow goes from plus to minus. Electrons go the other way.')
b = ''
def fl(k, m=1): # one field line from N (right end) over the top to S
    return [(round(400 + (100 + 0) * math.cos(t) + (k * 62) * math.cos(t) * math.sin(t) ** .8 * 1.0, 1), round(310 - m * (k * 74) * math.sin(t), 1)) for t in [math.pi * i / 30 for i in range(31)]]
for k in (1, 2, 3):
    for m in (1, -1):
        p = fl(k, m); b += line(p, 5, f'stroke="{FLD}"') + arrow(*p[14], *p[16], FLD, 5)
b += barm(400, 310, 200, 58, 'S')
for (x, y), a in (((400, 310 - 222), -90), ((400, 310 + 222), -90)): b += comp(x, y, a, 32)
for k, m, i in ((2, 1, 7), (2, 1, 23), (2, -1, 7), (2, -1, 23)):
    p = fl(k, m); x, y = p[i]; (x1, y1), (x2, y2) = p[i - 1], p[i + 1]; b += comp(x, y, math.degrees(math.atan2(x2 - x1, -(y2 - y1))), 30)
save('expl.0.1', '', b + lab(112, 300, 'blue lines:|the field', 27, FLD) + lab(690, 300, 'compass:|the red end|points north', 25), None)
b = disc(400, 400, N, 'N', 170, 62, 48, 44) + ''.join(arrow(x, y, x, y - 190, FLD, 9) for x, y in ((290, 385), (345, 412), (455, 412), (510, 385), (400, 365)))
save('expl.0.2', 'A flat magnet, north face up', b + lab(650, 260, 'The field|points up', 28, FLD) + lab(140, 440, 'south face|is below', 26, S), None)
def over(x, a, cur, above=True):
    w = ln(x, 500, x, 120, INK, 17) + ln(x, 500, x, 120, CU, 11) + (arrow(x + 34, 480, x + 34, 420, CUR, 8) if cur else '')
    c = comp(x, 300, a, 105); return c + w if above else w + c
save('expl.1.0', 'A wire over a compass, seen from above', over(210, 0, False) + over(590, -50, True) + big(210, 548, 'no current', 28) + big(590, 548, 'current on', 28, CUR) + big(400, 130, 'north', 25) + arrow(400, 200, 400, 145, INK, 5))
save('expl.1.1', 'Same current, seen from above', over(210, -50, True) + over(590, 50, True, False) + big(210, 548, 'wire above the compass', 27) + big(590, 548, 'wire under the compass', 27))
b = path('M400,170 C330,170 330,450 400,450', w=22, col=INK) + path('M400,170 C330,170 330,450 400,450', w=14, col='#9c6fb3') + pencil(90, 310, 710, 310) + path('M400,170 C470,170 470,450 400,450', w=22, col=INK) + path('M400,170 C470,170 470,450 400,450', w=14, col='#d9a0ec')
save('expl.2.0', 'A bangle around a pencil', b + arrow(515, 230, 515, 390, FLD, 9) + arrow(285, 390, 285, 230, FLD, 9) + lab(620, 210, 'in front:|one way', 27, FLD) + lab(180, 400, 'behind:|the other way', 27, FLD))
b = rect(190, 90, 420, 440, '#f6ead0', 10) + ''.join(comp(400 + 150 * math.cos(math.radians(a)), 310 + 150 * math.sin(math.radians(a)), a + 0, 36) for a in range(0, 360, 45)) + circ(400, 310, 22, CU) + dot(400, 310, 7)
b += arc(400, 310, 92, 92, 20, -60, FLD, 7) + arc(400, 310, 92, 92, 200, 120, FLD, 7)
save('expl.2.1', 'Compasses around a wire, from above', b + lab(100, 290, 'The wire|comes up|through|the card', 26) + lab(700, 290, 'Every red|end points|along the|circle', 26))
save('expl.2.2', 'The right-hand rule', ring2(440, 190, 120) + grip(440, 350, 1.05) + arrow(500, 290, 500, 140, CUR, 9) + lab(620, 130, 'thumb:|current', 28, CUR) + lab(645, 300, 'fingers and|circle: field', 28, FLD) + big(140, 470, 'right hand', 27))
b = ''.join(f'<circle cx="290" cy="315" r="{r}" fill="none" stroke="{FLD}" stroke-width="{w}" opacity="{o}"/>' for r, w, o in ((48, 11, 1), (118, 7, .75), (210, 4, .5))) + circ(290, 315, 15, CU)
for y, r, t, d in ((180, 210, '0.6 microteslas', 'at 10 centimetres'), (300, 118, '6 microteslas', 'at 1 centimetre'), (420, 48, '30 microteslas', 'at 2 millimetres')):
    a = math.asin(max(-1, min(1, (y - 315) / r))) if abs(y - 315) < r else math.radians(60); b += ln(290 + r * math.cos(a), 315 + r * math.sin(a), 530, y, INK, 3) + big(540, y + 2, t, 27, FLD, 'start') + big(540, y + 32, d, 24, INK, 'start')
save('expl.3.0', 'A wire with 0.3 amperes, seen from its end', b, 'The Earth: 40 to 50 microteslas in India')
def kid(x, c, k): return face(x, 170) + rect(x - 34, 208, 68, 130, c, 20) + tube([(x + 20 * k, 236), (x + 92 * k, 246)], 18, SKIN) + tube([(x - 14, 340), (x - 16, 430)], 20, '#4a4f66') + tube([(x + 14, 340), (x + 16, 430)], 20, '#4a4f66') + rect(x - 40, 440, 80, 16, '#c9584a', 6) + circ(x - 24, 466, 11, GREY) + circ(x + 24, 466, 11, GREY)
save('expl.4.0', 'You push, and both of you roll', ln(60, 480, 740, 480, INK, 5) + kid(308, '#4d82b8', 1) + kid(492, '#d9a441', -1) + arrow(230, 520, 110, 520, PSH, 10) + arrow(570, 520, 690, 520, PSH, 10))
b = tube([(90, 200), (710, 200)], 16, CU) + comp(400, 400, 60, 90) + arrow(330, 250, 330, 310, PSH, 10) + arrow(470, 310, 470, 250, PSH, 10)
b += arrow(110, 160, 230, 160, CUR, 9) + big(170, 135, 'current', 27, CUR) + lab(185, 290, 'the current|pushes|the needle', 27, PSH) + lab(620, 290, 'the needle|pushes|the wire', 27, PSH)
save('expl.4.1', 'The push goes both ways', b)
def pair(a, b_, t1, t2): return at(a, 0, 0) + b_ + big(205, 520, t1, 27) + big(595, 520, t2, 27)
b = rig(205, 330, .88, 0, 0, 'N', field=False, push=False) + rig(595, 330, .88, 45, 1, 'N', field=False, push=False) + bulb(205, 180, False, .8) + bulb(480, 170, True, .8)
save('expl.4.2', 'The foil strip over a magnet', pair(b, '', 'switch open: still', 'current on: it swings'))
b = batt(400, 380, 300) + path('M252,380 C170,380 180,190 400,190 C620,190 630,380 552,380', w=26, col=INK) + path('M252,380 C170,380 180,190 400,190 C620,190 630,380 552,380', w=18, col=FOIL)
b += ''.join(path(f'M{x},165 q14,-16 0,-32 q-14,-16 0,-32', w=7, col=RED) for x in (320, 400, 480)) + no(400, 300, 90)
save('expl.5.0', 'Never do this', b + big(630, 190, 'foil', 27) + big(660, 130, 'hot!', 32, RED) + big(400, 460, 'battery', 27), 'Foil from end to end is a short circuit', False)
save('expl.5.1', 'The ring for the foil test', ring_circuit(closed=True), 'One bulb on each side of the foil')
save('expl.6.0', 'The push goes across both', rig(430, 330, 1.35, 42, 1, 'N', names=False) + big(430, 118, 'current', 30, CUR) + big(510, 340, 'field', 30, FLD, 'start') + big(205, 430, 'push', 30, PSH) + lab(165, 520, 'towards you', 25, PSH), None)
save('expl.6.1', 'Your left hand', lefthand(370, 330, .98))
def two(key, title, r1, r2, t1, t2, foot=None): save(key, title, rig(205, 320, .88, **r1) + rig(595, 320, .88, **r2) + lab(205, 500, t1, 25) + lab(595, 500, t2, 25) + ln(400, 100, 400, 530, '#d8ccb0', 4), foot)
a = dict(sw=42, cur=1, pole='N')
two('expl.7.0', 'Swap the battery wires', a, dict(sw=-42, cur=-1, pole='N'), 'current to the right:|towards you', 'current to the left:|away from you')
two('expl.7.1', 'Turn the magnet over', a, dict(sw=-42, cur=1, pole='S'), 'north face up:|towards you', 'south face up:|away from you')
two('expl.7.2', 'Change both', a, dict(sw=42, cur=-1, pole='S'), 'at the start:|towards you', 'both changed:|towards you again')
def small(x, y, cw=7, n=1, L=60, m=1, half=62):
    mag = ''.join(disc(x + dx, y + 60 + 20 * k, GREY, '', 30, 18, 9) for k in range(n - 1, -1, -1) for dx in ((0,) if m == 1 else (-32, 32)))
    st = tube([(x - half, y + 24), (x + half, y + 24)], 9, FOIL); return mag + st + arrow(x - 42, y, x + 42, y, CUR, cw) + arrow(x - half - 8, y + 30, x - half - 8 - L * .78, y + 30 + L * .62, PSH, 9)
b = ''
for k, (t, kw) in enumerate((('more current', dict(cw=15)), ('two magnets', dict(n=2)), ('more foil in the field', dict(m=2)))):
    y = 105 + 155 * k; b += small(235, y) + small(540, y, L=105, **{k_: v for k_, v in kw.items()}) + lab(700, y + 32, t.replace(' foil in ', ' foil|in ') if k == 2 else t.replace(' ', '|'), 25)
save('expl.8.0', 'Three ways to a bigger push', b, 'Orange: current. Green: push.')
def col(x, top, num, unit, sub, c): return rect(x - 88, 130, 176, 320, '#fffaf0', 14) + top + big(x, 320, num, 42, c) + big(x, 356, unit, 25) + lab(x, 395, sub, 23)
b = col(118, disc(118, 225, GREY, '', 42, 20, 13) + ''.join(arrow(118 + d, 210, 118 + d, 150, FLD, 6) for d in (-24, 0, 24)), '0.03', 'teslas', '1 cm above|the magnet', FLD) + big(221, 335, '×', 40)
b += col(324, bulb(290, 215, True, .8) + bulb(358, 215, True, .8), '0.2', 'amperes', 'what two bulbs|let through', CUR) + big(427, 335, '×', 40)
b += col(530, tube([(460, 180), (600, 180)], 10, FOIL) + disc(530, 215, GREY, '', 34, 18, 10) + ln(496, 152, 564, 152, INK, 4) + ln(496, 142, 496, 162, INK, 4) + ln(564, 142, 564, 162, INK, 4), '0.02', 'metres', 'foil above|the magnet', INK) + big(632, 335, '=', 40)
b += big(718, 325, '0.00012', 33, PSH) + big(718, 362, 'newtons', 25)
save('expl.8.1', 'How we work out the push', b, 'field × current × length = push')
b = ''
for k, (t, v, L, c) in enumerate((('the push on the strip', '0.00012 newtons', 300, PSH), ('weight of the whole strip', '0.00018 newtons', 450, GREY), ('weight of a grain of rice', '0.0002 newtons', 500, '#e6d9b0'))):
    y = 140 + 135 * k; b += big(90, y, t, 27, INK, 'start') + rect(90, y + 16, L, 46, c, 6) + big(104 + L, y + 48, v, 25, INK, 'start') if L < 460 else big(90, y, t, 27, INK, 'start') + rect(90, y + 16, L, 46, c, 6) + big(90 + L / 2, y + 48, v, 25)
save('expl.8.2', 'Is that a big push?', b)
def flat(x, along):
    b = tube([(x - 130, 300), (x + 130, 300)], 16, FOIL) + arrow(x - 70, 250, x + 70, 250, CUR, 9)
    if along: return ''.join(arrow(x - 150, y, x + 150, y, FLD, 5) for y in (345, 385)) + f'<g>{b}</g>' + lab(x, 440, 'The field runs|along the strip.|No push', 27)
    return ''.join(arrow(x + d, 405, x + d, 325, FLD, 6) for d in (-90, -30, 30, 90)) + b + arrow(x - 118, 314, x - 190, 376, PSH, 11) + lab(x, 440, 'The field goes up|through the strip.|Big push', 27)
save('expl.9.0', 'Across the field, and along it', flat(215, False) + flat(590, True) + ln(400, 110, 400, 530, '#d8ccb0', 4) + big(215, 220, 'current', 26, CUR) + big(590, 220, 'current', 26, CUR))
b = ''
for x, a, L, t in ((140, 90, 130, 'straight across:|full push'), (400, 45, 92, 'slanting:|about 7 tenths'), (660, 0, 0, 'along the field:|no push')):
    b += ''.join(arrow(x - 105, y, x + 105, y, FLD, 4) for y in (150, 210, 270)); t_ = math.radians(a); dx, dy = 78 * math.cos(t_), 78 * math.sin(t_)
    b += tube([(x - dx, 210 + dy), (x + dx, 210 - dy)], 10, FOIL) + arrow(x - dx * .6, 210 + dy * .6, x + dx * .6, 210 - dy * .6, CUR, 6) + lab(x, 340, t, 25) + (rect(x - 65, 420, L, 34, PSH, 5) if L else '') + f'<rect x="{x - 65}" y="420" width="130" height="34" rx="5" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 6"/>'
save('expl.9.1', 'A wire in a field, seen from above', b + big(400, 500, 'how big the push is', 26, PSH), 'Blue: field. Orange: current in the wire.')
def sheet(x, y, w, h): return rect(x, y, w, h, FOIL, 8)
b = sheet(80, 190, 640, 170); R = random.Random(4)
for k in range(6):
    for j in range(2): x, y = 170 + 95 * k + 30 * j, 235 + 78 * j; b += arrow(x - 14, y, x - 50, y, '#4a72a8', 5) + arrow(x, y + 13, x, y + 46, PSH, 6) + electron(x, y)
b += arrow(250, 140, 550, 140, CUR, 10) + big(400, 118, 'current', 28, CUR) + lab(400, 420, 'Blue arrows: the way the electrons go|Green arrows: the push on each one', 27)
save('expl.10.0', 'Electrons in the foil, from above', b, 'The field comes up at you, out of the page')
def jig(x, on):
    b = sheet(x - 165, 150, 330, 230); R = random.Random(8)
    dirs = [0, 180, 90, 270, 45, 225, 135, 315]; pos = [(x - 115 + 76 * (k % 4), 210 + 100 * (k // 4)) for k in range(8)]
    for (px, py), a in zip(pos, dirs):
        t = math.radians(180 if on else a); ux, uy = math.cos(t), math.sin(t); gx, gy = -uy * -1, ux * -1  # push on a minus charge in a field that comes out of the page
        b += arrow(px + 14 * ux, py + 14 * uy, px + 38 * ux, py + 38 * uy, '#4a72a8', 4) + arrow(px + 14 * gx, py + 14 * gy, px + 36 * gx, py + 36 * gy, PSH, 5) + electron(px, py, 12)
    return b
save('expl.10.1', 'Why it needs a battery', jig(205, False) + jig(595, True) + lab(205, 430, 'no battery:|electrons go every way,|the pushes cancel out', 25) + lab(595, 430, 'with a battery:|they drift one way,|the pushes add up', 25), 'Blue: how they move. Green: the push.')
b = f'<circle cx="400" cy="305" r="165" fill="none" stroke="{GREY}" stroke-width="5" stroke-dasharray="10 10"/>' + dot(400, 305, 6)
for a in (0, 90, 180, 270):
    t = math.radians(a); x, y = 400 + 165 * math.cos(t), 305 + 165 * math.sin(t); b += arrow(x, y, x - 90 * math.cos(t), y - 90 * math.sin(t), PSH, 9) + arrow(x, y, x + 95 * math.sin(t), y - 95 * math.cos(t), INK, 7) + circ(x, y, 17, '#f0a79b') + big(x, y + 9, '+', 26)
save('expl.11.0', 'A free charge in a magnetic field', b + lab(125, 180, 'black:|the way|it moves', 27) + lab(690, 420, 'green:|the push', 27, PSH))
b = f'<circle cx="400" cy="310" r="190" fill="none" stroke="#b9c3d3" stroke-width="34"/><circle cx="400" cy="310" r="190" fill="none" stroke="{RED}" stroke-width="5"/>'
for a in range(0, 360, 20): b += rot(rect(400 + 168, 310 - 17, 44, 34, '#5b86c0', 5), 400, 310, a)
save('expl.11.1', 'The big ring near Geneva, from above', b + arc(400, 310, 130, 130, 200, 330, RED, 7) + lab(400, 300, 'protons fly round|in a thin pipe', 26) + lab(110, 130, 'blue:|magnets', 27, '#3f6ba8') + lab(690, 130, '27 kilometres|all the way|round', 25))
b = ''.join(dot(x, y, 5, FLD) for x in range(60, 760, 62) for y in range(110, 540, 62) if not (150 < y < 240 and (60 < x < 260 or 540 < x < 740)))
b += path('M400,540 L400,420', w=6, col=GREY) + arc(545, 400, 145, 145, 180, 325, RED, 7) + arc(255, 400, 145, 145, 0, -145, '#4a72a8', 7)
b += circ(470, 277, 18, '#f0a79b') + big(470, 286, '+', 26) + electron(330, 277, 18) + lab(640, 190, 'plus turns|this way', 27, RED) + lab(160, 190, 'minus turns|that way', 27, '#4a72a8') + rect(440, 445, 300, 76, '#fff6e0', 8) + lab(590, 478, 'dots: field lines that|come straight at you', 25, FLD) + big(400, 572, 'both start here', 25)
save('expl.11.2', 'Plus and minus turn in opposite directions', b)
b = circ(500, 320, 62, '#5f9ed6') + path('M462,300 Q480,280 510,296 Q530,320 500,340 Q470,336 462,300Z', '#6fae62', 3)
for k in (1, 1.7): b += path(f'M510,258 C{560 + 90 * k},{258 - 70 * k} {560 + 90 * k},{382 + 70 * k} 510,382', w=4, col=FLD) + path(f'M490,258 C{440 - 62 * k},{258 - 50 * k} {440 - 62 * k},{382 + 50 * k} 490,382', w=4, col=FLD)
for y0, k in ((130, -1), (190, -1), (450, 1), (510, 1)): b += path(f'M60,{y0} C220,{y0} 300,{y0 + 20 * k} 420,{y0 + 22 * k} S640,{y0 + 30 * k} 740,{y0 + 34 * k}', w=4, col='#d79a1e', extra='stroke-dasharray="4 14" stroke-linecap="round"') + arrow(700, y0 + 32 * k, 742, y0 + 34 * k, '#d79a1e', 5)
p = []
for i in range(60): t = i / 59; x = 560 + 90 * math.sin(math.pi * (1 - t) * .5) * 1 - 48 * t; y = 320 - 66 * t - 10; p.append((round(x + 9 * math.cos(i * .9) * (1 - .5 * t), 1), round(y + 7 * math.sin(i * .9), 1)))
b += line(p, 4, f'stroke="{RED}"') + el(500, 258, 30, 9, '#5fe08a') + lab(270, 300, 'most go|around', 26, '#a8700a') + lab(690, 440, 'some slide|along a line', 25, RED) + arrow(690, 412, 640, 300, RED, 4) + big(360, 236, 'green ring', 24, PSH) + arrow(425, 232, 466, 250, PSH, 4) + big(110, 325, 'from the Sun', 26, '#a8700a')
save('expl.12.0', 'Particles from the Sun meet the Earth', b, 'Blue lines: the field of the Earth')
def bow(x1, x2, b1, b2, up1, up2, t):
    b = path(f'M{x1},130 Q{x1 + b1},290 {x1},450', w=19, col=INK) + path(f'M{x1},130 Q{x1 + b1},290 {x1},450', w=12, col=CU) + path(f'M{x2},130 Q{x2 + b2},290 {x2},450', w=19, col=INK) + path(f'M{x2},130 Q{x2 + b2},290 {x2},450', w=12, col=CU)
    ar = lambda x, up: arrow(x, 400, x, 320, CUR, 8) if up else arrow(x, 320, x, 400, CUR, 8)
    return b + ar(x1 - (34 if b1 > 0 else 74), up1) + ar(x2 + (34 if b2 < 0 else 74), up2) + lab((x1 + x2) / 2, 495, t, 27)
b = bow(140, 270, 62, -62, 1, 1, 'same direction:|they pull together') + bow(530, 660, -62, 62, 1, 0, 'opposite directions:|they push apart')
save('expl.13.0', 'Two wires with currents', b, 'Orange arrows: the currents')
b = f'<circle cx="270" cy="300" r="250" fill="none" stroke="{FLD}" stroke-width="5" opacity=".55" clip-path="url(#k)"/><clipPath id="k"><rect x="20" y="80" width="760" height="450"/></clipPath>' + f'<circle cx="270" cy="300" r="110" fill="none" stroke="{FLD}" stroke-width="5"/>' + arrow(374, 262, 360, 235, FLD, 6) + arrow(520, 300, 520, 215, FLD, 9)
b += circ(270, 300, 30, CU) + dot(270, 300, 9) + circ(520, 300, 30, CU) + dot(520, 300, 9) + arrow(486, 300, 405, 300, PSH, 11) + big(270, 372, 'wire 1', 27) + big(560, 372, 'wire 2', 27) + lab(660, 215, 'field of|wire 1', 27, FLD) + big(445, 345, 'push', 27, PSH)
save('expl.13.1', 'The two wires, seen from their ends', b, 'The dots mean: the current comes towards you')
b = ''.join(tube([(70, y), (730, y)], 10, CU) for y in (190, 400)) + arrow(90, 160, 210, 160, CUR, 8) + arrow(90, 440, 210, 440, CUR, 8) + big(290, 168, '1 ampere', 26, CUR) + big(290, 450, '1 ampere', 26, CUR) + ln(620, 205, 620, 385, INK, 4) + ln(606, 205, 634, 205, INK, 4) + ln(606, 385, 634, 385, INK, 4) + big(700, 305, '1 metre', 26)
b += ln(340, 220, 540, 220, INK, 4) + ln(340, 210, 340, 230, INK, 4) + ln(540, 210, 540, 230, INK, 4) + big(440, 252, '1 metre of wire', 24) + arrow(440, 262, 440, 318, PSH, 10) + lab(300, 320, 'pull: 0.0000002|newtons', 26, PSH)
save('expl.14.0', 'One ampere, from 1948 to 2019', b)
b = circ(400, 310, 205, '#d9deea') + ''.join(arc(x, y, 30, 30, 200, -110, CUR, 6) for x, y in [(400 + 82 * i + 41 * (j % 2), 310 + 72 * j) for j in range(-2, 3) for i in range(-2, 3)] if math.hypot(x - 400, y - 310) < 168)
save('expl.15.0', 'The end of a round magnet, as Ampère thought', b, 'Every small loop of current goes round the same way')
b = barm(400, 180, 420, 80) + arrow(400, 250, 400, 320, INK, 7) + barm(210, 410, 210, 80) + barm(590, 410, 210, 80)
save('expl.15.1', 'Break a magnet in two', b, 'Each half has a north and a south pole')
# loop between the poles: front view in perspective. left side carries the current towards the viewer
def poles(y=300, h=230, x1=95, x2=705, w=110): return rect(x1 - w / 2, y - h / 2, w, h, N, 8) + rect(x2 - w / 2, y - h / 2, w, h, S, 8) + big(x1, y + 16, 'N', 46, WHITE) + big(x2, y + 16, 'S', 46, WHITE)
L1, L2, R1, R2 = (230, 400), (330, 220), (570, 400), (510, 220)
def loopw(): return tube([(380, 400), L1, L2, R2, R1, (430, 400)], 13, CU)
b = poles() + arrow(165, 300, 222, 300, FLD, 7) + arrow(590, 300, 645, 300, FLD, 7) + loopw() + arrow(345, 262, 290, 362, CUR, 8) + arrow(520, 362, 488, 262, CUR, 8) + arrow(262, 300, 262, 150, PSH, 12) + arrow(552, 320, 552, 480, PSH, 12)
save('expl.16.0', 'A loop between two magnets', b + big(262, 130, 'pushed up', 27, PSH) + big(560, 515, 'pushed down', 27, PSH) + big(400, 340, 'current', 26, CUR) + big(190, 275, 'field', 25, FLD) + big(400, 455, 'to the battery', 24) + arrow(400, 436, 404, 412, INK, 3))
def endon(x, y, a, L=78, arrows=True, sw=False, names=True):  # a: degrees turned with the clock from flat; red edge starts on the left
    t = math.radians(a); dx, dy = L * math.cos(t), L * math.sin(t); r, l = (x - dx, y - dy), (x + dx, y + dy); k = -1 if sw else 1
    b = ln(*r, *l, INK, 12) + ln(*r, *l, '#d8b07a', 6) + circ(x, y, 10, YEL) + circ(*r, 15, RED) + circ(*l, 15, '#3f6fc0')
    if arrows: b += (arrow(r[0], r[1] - 20 * k, r[0], r[1] - 82 * k, PSH, 9) + arrow(l[0], l[1] + 20 * k, l[0], l[1] + 82 * k, PSH, 9))
    return b
b = endon(150, 290, 0) + endon(400, 290, 50) + endon(650, 290, 90) + lab(150, 480, 'flat: it turns', 26) + lab(400, 480, 'slanting:|it still turns', 26) + lab(650, 480, 'upright:|only stretched', 26) + arc(150, 290, 40, 40, 200, 320, INK, 5) + arc(400, 290, 40, 40, 250, 380, INK, 5)
save('expl.16.1', 'The loop, seen from its end', b)
b = poles(230, 210) + tube([(385, 400), (385, 330), (240, 330), (310, 130), (500, 130), (560, 330), (415, 330), (415, 400)], 12, CU)
b += path('M394,372 A30,30 0 0 0 394,432 Z', '#e0a05a') + path('M406,372 A30,30 0 0 1 406,432 Z', '#e0a05a') + rect(318, 386, 44, 32, '#3b3f52', 4) + rect(438, 386, 44, 32, '#3b3f52', 4) + wire((318, 406), (262, 406), (262, 500), (340, 500)) + wire((482, 402), (550, 402), (550, 500), (460, 500)) + batt(400, 500, 130, True)
save('expl.17.0', 'The parts of a simple motor', b + big(400, 235, 'loop of wire', 27) + lab(125, 430, 'two brushes|(stand still)', 26) + arrow(215, 424, 312, 408, INK, 3) + lab(660, 420, 'split ring|(turns with|the loop)', 26) + arrow(585, 405, 440, 378, INK, 3) + big(400, 560, 'battery', 25))
def ringA(x, a, tl, tr):
    b = rot(path(f'M{x - 7},215 A85,85 0 0 0 {x - 7},385 L{x - 7},350 A50,50 0 0 1 {x - 7},250 Z', '#e0a05a') + path(f'M{x + 7},215 A85,85 0 0 1 {x + 7},385 L{x + 7},350 A50,50 0 0 0 {x + 7},250 Z', '#b7cf9a'), x, 300, a)
    l, r = ('A', 'B') if a == 0 else ('B', 'A')
    return b + rect(x - 152, 275, 58, 50, '#3b3f52', 5) + rect(x + 94, 275, 58, 50, '#3b3f52', 5) + big(x - 123, 311, '+', 34, WHITE) + big(x + 123, 311, '−', 34, WHITE) + big(x - 68, 310, l, 28) + big(x + 68, 310, r, 28)
save('expl.17.1', 'The split ring, seen from the end', ringA(205, 0, '', '') + ringA(595, 180, '', '') + big(205, 180, 'now', 28) + big(595, 180, 'half a turn later', 28) + lab(205, 440, 'plus brush on half A', 26) + lab(595, 440, 'plus brush on half B', 26) + arrow(372, 300, 428, 300, INK, 7), 'Dark blocks: the brushes. They stand still.')
def coilb(x, y, a): return rot(rect(x - 16, y - 78, 32, 46, CU, 5) + ''.join(ln(x - 16, y - 72 + 11 * k, x + 16, y - 72 + 11 * k, '#7a451b', 3) for k in range(4)), x, y, a)
b = path('M85,210 A125,125 0 0 0 85,390 L125,360 A80,80 0 0 1 125,240 Z', N) + path('M325,210 A125,125 0 0 1 325,390 L285,360 A80,80 0 0 0 285,240 Z', S) + ''.join(coilb(205, 300, a) for a in (0, 120, 240)) + circ(205, 300, 30, GREY) + arc(205, 300, 104, 104, -125, -55, INK, 6) + big(78, 308, 'N', 30) + big(332, 308, 'S', 30)
for k in range(8): b += rot(rect(595 - 40, 300 - 142, 80, 30, N if k % 2 else S, 4), 595, 300, 45 * k)
b += ''.join(coilb(595, 300, a) for a in range(0, 360, 60)) + circ(595, 300, 30, GREY) + arc(595, 300, 172, 172, -115, -65, INK, 6)
save('expl.18.0', 'What turns, and what stands still?', b + lab(205, 460, 'with brushes: the coil turns,|the magnets stand still', 24) + lab(595, 490, 'brushless: the magnets turn,|the coils stand still', 24), 'Orange-brown: coils of wire. Red and blue: magnets.')
def fan(x, y, s, c): return at(''.join(rot(f'<path class="o" d="M18,-12 L150,-22 Q166,0 150,16 L18,12Z" fill="{c}"/>', 0, 0, a) for a in (20, 140, 260)) + circ(0, 0, 36, '#e7ddc8'), x, y, s)
save('expl.18.1', 'Two ceiling fans', fan(205, 260, .95, '#b98a5a') + fan(595, 260, .95, '#dfe5ee') + big(205, 455, 'older fan', 28) + big(595, 455, 'BLDC fan', 28) + big(205, 510, '75 watts', 38, RED) + big(595, 510, '30 watts', 38, PSH))
b = rect(150, 170, 90, 70, '#4a4f66', 6) + rect(150, 370, 90, 70, '#4a4f66', 6) + rect(120, 170, 34, 270, '#4a4f66', 4) + rect(150, 272, 110, 66, '#9aa3b5', 4) + ''.join(rect(208 + 13 * k, 246, 11, 22, CU, 2) + rect(208 + 13 * k, 342, 11, 22, CU, 2) for k in range(5)) + poly([(276, 250), (470, 130), (470, 480), (276, 360)], '#f2ead8') + arrow(300, 305, 390, 305, PSH, 9) + arrow(390, 305, 300, 305, PSH, 9)
b += ''.join(path(f'M{520 + 42 * k},{220 - 14 * k} Q{560 + 42 * k},305 {520 + 42 * k},{390 + 14 * k}', w=6, col='#7fa7cf') for k in range(4))
save('expl.19.0', 'A loudspeaker, cut open', b + big(160, 150, 'ring magnet', 26) + big(210, 480, 'coil', 27, CU) + arrow(222, 458, 236, 372, CU, 4) + big(430, 520, 'cone', 27) + big(620, 480, 'sound', 27, '#3f6ba8') + big(372, 275, 'in and out', 25, PSH))
b = ''.join(rect(x - 150, 150, 300, 300, '#5b6378', 26) + ''.join(circ(x + i * 125, 300 + j * 125, 9, '#fbf3de') for i in (-1, 1) for j in (-1, 1)) for x in (210, 590))
b += circ(210, 300, 135, '#3b3f52') + circ(210, 300, 108, '#e6dcc4') + circ(210, 300, 40, '#b9b3a2') + circ(590, 300, 135, '#9aa3b5') + ''.join(rot(rect(578, 168, 24, 60, '#5b6378', 2), 590, 300, k) for k in (0, 90, 180, 270)) + circ(590, 300, 78, '#3b3f52') + circ(590, 300, 52, GREY)
save('expl.19.1', 'A loudspeaker, front and back', b + big(210, 490, 'from the front', 26) + big(590, 490, 'from the back', 26) + big(210, 385, 'cone', 26) + big(590, 308, 'magnet', 24, WHITE), 'The coil is hidden between the cone and the magnet')
b = at(lefthand(0, 0, 1, False), 190, 330, .66) + at(f'<g transform="scale(-1 1)">{lefthand(0, 0, 1, False)}</g>', 610, 330, .66)
save('expl.20.0', 'The names decide which hand', b + lab(200, 520, 'our names:|left hand', 26) + lab(600, 520, 'plus and minus swapped:|right hand', 26) + lab(400, 110, 'Blue: field. Orange: current arrow.|Green: push, towards you both times', 24))
def wu(x, mir, t): return circ(x, 270, 42, '#9c8fc9') + (arc(x, 270, 74, 20, -20, 200, INK, 5) if mir else arc(x, 270, 74, 20, 200, -20, INK, 5)) + ''.join(arrow(x + d, 322, x + d * 1.5, 402, '#4a72a8', 6) for d in (-44, -15, 15, 44)) + arrow(x, 220, x, 140, '#4a72a8', 6) + lab(x, 450, t, 26)
save('expl.20.1', "Wu's test and its mirror picture", wu(200, False, 'what Wu saw') + wu(600, True, 'the same in a mirror:|nobody has ever seen this') + ln(400, 110, 400, 490, '#9fc3dd', 12) + big(400, 525, 'mirror', 25), 'Blue: electrons. Black: the way the atom spins.')
b = ''.join(ln(x - 6, y - 6, x + 6, y + 6, FLD, 4) + ln(x - 6, y + 6, x + 6, y - 6, FLD, 4) for x in range(50, 790, 70) for y in range(110, 540, 62)) + f'<path class="o" d="M620,310 C560,262 420,258 300,286 L180,300 L110,236 L140,310 L110,384 L180,320 L300,334 C420,362 560,358 620,310Z" fill="#8fa3b8"/>' + poly([(430, 268), (360, 190), (370, 274)], '#7c90a6') + poly([(430, 352), (360, 430), (370, 346)], '#7c90a6') + dot(575, 292, 5) + dot(575, 328, 5)
b += ''.join(big(x, 252, '+', 32, RED) + big(x, 400, '−', 36, '#3f6ba8') for x in (450, 500, 550)) + arrow(650, 310, 745, 310, INK, 8) + big(695, 285, 'swims', 25)
save('expl.21.0', 'A shark in the field of the Earth, from above', b, 'Crosses: field lines that go down, away from you')
b = f'<path class="o" d="M60,250 C250,190 480,190 700,300 C600,390 350,440 60,430Z" fill="#8fa3b8"/>' + path('M600,352 Q520,330 470,372', w=6) + circ(500, 268, 13, WHITE) + dot(502, 268, 7) + ''.join(ln(x, 270, x - 10, 370, INK, 5) for x in (190, 225, 260, 295)) + ''.join(dot(x, y, 5) for x, y in ((560, 268), (585, 282), (610, 290), (640, 296), (560, 295), (590, 306), (620, 312), (650, 312), (575, 325), (605, 330), (635, 326), (545, 318)))
save('expl.21.1', 'The head of a shark', b + lab(600, 150, 'little holes|filled with jelly', 27) + arrow(600, 192, 604, 270, INK, 4))
def espin(x, y, s=1): return at(''.join(path(f'M{6 * k},-22 C{95 * k},-120 {95 * k},120 {6 * k},22', w=5, col=FLD) + path(f'M{12 * k},-16 C{150 * k},-190 {150 * k},190 {12 * k},16', w=4, col=FLD) for k in (1, -1)) + arrow(0, -30, 0, -95, FLD, 6) + circ(0, 0, 26, '#a8c8ee') + ln(-9, 0, 9, 0, INK, 4) + big(0, -112, 'N', 30, N) + big(0, 70, 'S', 30, S), x, y, s)
save('expl.22.0', 'An electron is a tiny magnet', espin(330, 310, 1.45) + big(620, 350, '?', 130, RED) + lab(620, 420, 'What makes|it one?', 28), 'Blue lines: the field around the electron')
b = f'<circle cx="400" cy="310" r="185" fill="none" stroke="#b9c3d3" stroke-width="56"/><circle cx="400" cy="310" r="185" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 8"/>'
for k, a in enumerate(range(0, 360, 60)):
    t = math.radians(a); x, y = 400 + 185 * math.cos(t), 310 + 185 * math.sin(t); b += circ(x, y, 15, '#f0c36a') + rot(arrow(x, y + 24, x, y - 30, INK, 5), x, y, a + 10 + 22 * k)
save('expl.22.1', 'Muons in the ring magnet, from above', b + lab(400, 300, '15 metres|across', 27) + lab(105, 130, 'grey: the|ring magnet', 25) + lab(700, 130, 'yellow: muons', 25))
# ================= opening, summary, roots, story
b = rig(205, 330, .88, 0, 0, 'N', field=False, push=False, plain=True) + rig(595, 330, .88, 0, 0, 'N', field=False, push=False, plain=True) + wire((492, 240), (455, 200), (455, 150), (735, 150), (735, 200), (698, 240)) + bulb(492, 150, True, .7) + batt(595, 150, 100) + bulb(698, 150, True, .7)
save('hook', '', b + lab(205, 500, 'no battery:|nothing happens', 28) + lab(595, 500, 'with a battery:|the strip jumps. Why?', 28) + ln(400, 300, 400, 540, '#d8ccb0', 4))
b = ln(400, 200, 400, 480, INK, 14) + rect(310, 480, 180, 24, WOOD, 6) + ln(190, 185, 610, 215, INK, 12) + ''.join(ln(x, y, x - 75, y + 130, INK, 3) + ln(x, y, x + 75, y + 130, INK, 3) + path(f'M{x - 90},{y + 130} A90,34 0 0 0 {x + 90},{y + 130} Z', '#e7ddc8') for x, y in ((190, 185), (610, 215)))
b += tube([(130, 306), (250, 306)], 8, FOIL) + rot(el(610, 333, 34, 11, '#fffdf2'), 610, 333, -8)
save('intro.0', 'Which one is heavier?', b + big(190, 400, 'the foil strip', 27) + big(610, 430, 'one grain of rice', 27))
save('summary', 'The Jumping Foil Test', at(ring_circuit(names=False), 0, 0) + disc(610, 372, GREY, '', 52, 22, 15) + big(205, 204, 'bulb', 25) + big(318, 204, 'switch', 25) + lab(172, 290, '2 batteries', 25, INK, 'start') + big(250, 494, 'bulb', 25) + big(610, 195, 'foil strip', 26) + big(500, 400, 'magnet', 26), 'Press the switch. Which way will the strip go?')
save('roots.0', '', lefthand(370, 330, 1.02, False) + big(400, 120, 'up', 30, FLD) + big(706, 336, 'right', 30, CUR) + lab(85, 450, 'towards|you', 30, PSH))
def model(ring=False):
    return rect(60, 430, 680, 30, WOOD, 4) + rect(90, 220, 110, 210, N, 8) + rect(600, 220, 110, 210, S, 8) + big(145, 340, 'N', 44, WHITE) + big(655, 340, 'S', 44, WHITE)
b = model() + tube([(390, 380), (265, 380), (330, 260), (480, 260), (545, 380), (420, 380)], 13, CU) + rect(392, 384, 26, 46, GREY, 4) + wire((398, 386), (372, 408), (250, 408), (250, 505), (700, 505), (700, 445), (585, 445), (585, 408), (438, 408), (412, 386)) + batt(330, 505, 120) + bulb(460, 512, False, .8) + switch(590, 505) + ln(236, 380, 298, 266, '#e0b94a', 7)
save('story.2', "Rima baideo's model", b + lab(270, 120, 'straw: the way|the current will run', 25) + arrow(270, 165, 262, 300, INK, 4) + big(470, 230, 'loop of thick wire', 25) + big(330, 566, 'battery', 24) + big(460, 566, 'bulb', 24) + big(590, 566, 'switch', 24))
b = path('M392,170 A130,130 0 0 0 392,430 L392,370 A70,70 0 0 1 392,230 Z', '#e0a05a') + path('M408,170 A130,130 0 0 1 408,430 L408,370 A70,70 0 0 0 408,230 Z', '#e0a05a') + circ(400, 300, 52, GREY) + path('M150,470 Q235,420 262,300', w=22, col=INK) + path('M150,470 Q235,420 262,300', w=14, col='#d8b25a') + path('M650,470 Q565,420 538,300', w=22, col=INK) + path('M650,470 Q565,420 538,300', w=14, col='#d8b25a')
save('story.4', 'The end of the spindle', b + lab(400, 110, 'copper ring, cut in two', 27) + big(400, 308, 'spindle', 24) + big(150, 510, 'springy strip', 26) + big(650, 510, 'springy strip', 26))
# ================= steps
T_ = rect(30, 500, 740, 26, WOOD, 4)
b = T_ + books(140, 500, 5, 190) + books(660, 500, 5, 190) + pencil(60, 348, 290, 348) + pencil(740, 348, 510, 348) + tube([(290 + 220 * i / 24, 348 + 100 * (1 - ((i - 12) / 12) ** 2)) for i in range(25)], 11, FOIL) + rect(262, 334, 26, 28, '#f3e7a8', 3) + rect(512, 334, 26, 28, '#f3e7a8', 3)
b += ln(290, 300, 510, 300, INK, 4) + ln(290, 290, 290, 310, INK, 4) + ln(510, 290, 510, 310, INK, 4) + big(400, 282, '10 centimetres', 26) + lab(400, 180, 'foil ends folded over the pencil tips,|with a bit of tape', 26)
save('setup.e1.0', 'Hang up the strip', b + big(140, 555, 'books', 25) + big(660, 555, 'books', 25))
save('setup.e1.1', 'The ring', ring_circuit())
b = T_ + rect(300, 420, 200, 26, '#7aa6c9', 3) + rect(308, 446, 190, 26, '#c9584a', 3) + rect(300, 472, 200, 28, '#6aa564', 3) + disc(400, 395, GREY, 'A', 66, 24, 18) + strip(400, 335, 1.15, 0, 130, 95) + pencil(150, 226, 262, 226) + pencil(650, 226, 538, 226)
b += ln(520, 335, 520, 388, INK, 4) + ln(508, 335, 532, 335, INK, 4) + ln(508, 388, 532, 388, INK, 4) + big(545, 370, '1 centimetre', 26, INK, 'start') + big(185, 410, 'side A up', 26) + arrow(250, 402, 326, 398, INK, 4) + big(180, 480, 'notebooks', 26)
save('setup.e1.2', 'The magnet under the strip', b, 'The switch is still open')
b = rig(400, 340, 1.1, 0, 0, 'N', field=False, push=False, plain=True, mark='A') + arrow(300, 400, 200, 482, INK, 7) + arrow(520, 262, 610, 190, INK, 7) + arrow(400, 215, 400, 130, INK, 7) + big(160, 520, 'towards me', 28) + big(660, 175, 'away from me', 28) + big(400, 118, 'up', 28) + arrow(545, 380, 545, 460, INK, 7) + lab(600, 440, 'down, to|the magnet', 27, INK, 'start')
save('setup.e1.3', 'Words for the directions', b, 'Which way will it go?')
def pairb(x, sw): # two batteries end to end, wires to the ring
    c1, c2 = ('#c9584a', '#3f6fc0'); l, r = (c1, c2) if not sw else (c2, c1)
    top = f'M{x - 130},300 C{x - 190},300 {x - 150},170 {x - 70},150' if not sw else f'M{x - 130},300 C{x - 190},300 {x - 120},190 {x + 70},150'
    top2 = f'M{x + 130},300 C{x + 190},300 {x + 150},170 {x + 70},150' if not sw else f'M{x + 130},300 C{x + 190},300 {x + 120},190 {x - 70},150'
    return path(top, w=9, col=l if not sw else c2) + path(top2, w=9, col=r if not sw else c1) + batt(x - 66, 300, 128, True) + batt(x + 66, 300, 128, True) + big(x - 75, 130, 'to bulb 1', 24) + big(x + 75, 130, 'to bulb 2', 24)
save('setup.e1.4', 'Swap the two wires on the batteries', pairb(205, False) + pairb(595, True) + lab(205, 400, 'cases 1 and 2:|bulb 1 on plus', 27) + lab(595, 400, 'cases 3 and 4:|bulb 1 on minus', 27), 'Both bulbs stay in the ring')
b = rect(70, 90, 660, 440, '#fffdf6', 8) + strip(300, 320, 1.1, 0, 130, 100) + disc(300, 385, GREY, '', 70, 26, 20) + ''.join(f'<rect x="510" y="{y}" width="60" height="52" rx="6" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="8 6"/>' + big(585, y + 36, t, 27, c, 'start') for y, c, t in ((170, CUR, 'current'), (265, FLD, 'field'), (360, PSH, 'push')))
save('setup.e1.5', 'Draw your three arrows', b)
def rulerv(x, y, L=330, w=64):  # lying, pointing to the viewer, seen from above
    return rect(x - w / 2, y, w, L, '#f0d890', 4) + ''.join(ln(x - w / 2, y + 15 + k * 30, x - w / 2 + (26 if k % 5 == 0 else 15), y + 15 + k * 30, INK, 3) for k in range(int((L - 20) / 30) + 1)) + ''.join(big(x + 10, y + 24 + k * 30, str(k), 23) for k in range(0, int((L - 20) / 30) + 1, 5))
b = circ(360, 290, 78, GREY) + big(360, 340, 'magnet', 23, WHITE) + rulerv(500, 125) + tube([(130, 290), (680, 290)], 12, FOIL) + pencil(50, 290, 150, 290) + pencil(760, 290, 660, 290) + arrow(640, 380, 640, 470, INK, 6) + big(680, 510, 'towards you', 26) + big(200, 260, 'strip', 27) + lab(190, 440, 'The strip crosses|the ruler at 5', 27)
save('setup.e2.0', 'Seen from above', b); copy('setup.e2.0', 'setup.ch1.0')
b = ''
for x, n, gap, t in ((140, 1, 46, 'case a|one magnet,|1 centimetre'), (400, 2, 46, 'case b|two magnets,|1 centimetre'), (660, 1, 92, 'case c|one magnet,|2 centimetres')):
    b += strip(x, 230, .8, 0, 120, 110) + ''.join(disc(x, 230 + gap + 30 * k, GREY, '', 52, 24, 14) for k in range(n - 1, -1, -1)) + ln(x + 74, 232, x + 74, 230 + gap - 2, INK, 4) + ln(x + 64, 232, x + 84, 232, INK, 4) + ln(x + 64, 228 + gap, x + 84, 228 + gap, INK, 4) + lab(x, 430, t, 26)
save('setup.e2.1', 'The three cases', b, 'Which one will jump furthest?')
b = f'<path class="o" d="M310,130 Q400,60 490,130 Q400,200 310,130Z" fill="#fff"/>' + circ(400, 130, 30, '#7a4a2a') + dot(400, 130, 13) + dashed([(400, 175), (400, 350)], INK, 5) + arrow(400, 330, 400, 368, INK, 5) + circ(400, 392, 11, FOIL) + rect(190, 430, 420, 26, '#f0d890', 4) + ''.join(ln(205 + 20 * k, 430, 205 + 20 * k, 442, INK, 3) for k in range(20)) + big(440, 400, 'strip, seen from its end', 25, INK, 'start') + big(400, 492, 'ruler', 26)
save('setup.e2.2', 'Look straight down', b)
b = rect(60, 110, 430, 330, WHITE, 6) + ''.join(ln(60, y, 490, y, INK, 3) for y in (176, 264, 352)) + ''.join(ln(x, 110, x, 440, INK, 3) for x in (160, 270, 380)) + ''.join(big(x, 154, t, 25) for x, t in ((110, 'case'), (215, 'try 1'), (325, 'try 2'), (435, 'try 3'))) + ''.join(big(110, y, t, 30) for y, t in ((232, 'a'), (320, 'b'), (408, 'c')))
b += big(645, 170, 'example', 26) + big(645, 230, '12   15   13', 34) + big(645, 290, 'in order:', 25) + big(645, 345, '12   13   15', 34) + f'<circle cx="645" cy="333" r="32" fill="none" stroke="{RED}" stroke-width="6"/>' + lab(645, 405, 'the middle|number', 25, RED)
save('setup.e2.3', 'Find the middle number', b)
b = comp(210, 300, 0, 110) + wire((210, 480), (210, 110), (500, 110), (500, 110), (680, 110), (680, 230)) + wire((680, 360), (680, 500), (210, 500), (210, 480)) + bulb(400, 500, False, .9) + switch(570, 500) + wire((680, 230), (680, 360)) + rot(batt(680, 235, 110), 680, 235, 90) + rot(batt(680, 350, 110), 680, 350, 90) + big(400, 556, 'bulb', 25) + big(570, 556, 'switch', 25) + lab(590, 290, '2 batteries', 25, INK, 'end') + lab(425, 390, '30 centimetres|or more', 25, TEAL) + arrow(430, 350, 330, 350, TEAL, 5) + arrow(430, 350, 620, 350, TEAL, 5)
save('setup.a1.0', 'The wire lies along the needle', b + big(90, 180, 'wire', 26) + arrow(125, 172, 200, 172, INK, 4))
def side(x, above): # compass from the side
    c = rect(x - 110, 290, 220, 50, '#c9cfdb', 10) + rect(x - 98, 276, 196, 16, '#dff0fa', 6) + poly([(x - 75, 312), (x, 304), (x, 320)], WHITE) + poly([(x + 75, 312), (x, 304), (x, 320)], N); w = tube([(x - 165, 262 if above else 356), (x + 165, 262 if above else 356)], 11, CU); return c + w
save('setup.a1.1', 'First over, then under', side(205, True) + side(595, False) + lab(205, 430, 'the wire on top|of the glass', 27) + lab(595, 430, 'the wire under|the compass', 27), 'The compass seen from the side')
b = comp(400, 300, 0, 150) + ''.join(tube([(400 + d, 110), (400 + d, 490)], 8, CU) for d in (-100, -74, -48, 62, 88)) + wire((300, 110), (300, 90), (170, 90)) + wire((488, 490), (488, 520), (630, 520)) + big(140, 130, 'to the bulb', 25) + lab(660, 480, 'to the|batteries', 25) + lab(665, 250, '5 turns, with|the middle|left free', 27)
save('setup.a1.2', 'Five turns round the compass', b)
pr = pencil(0, 190, 0, -205)
save('setup.a2.0', 'The pencil is the wire', grip(400, 340, 1.05, rod=pr) + arrow(470, 270, 470, 130, CUR, 10) + lab(590, 170, 'current, along|your thumb', 28, CUR) + lab(610, 360, 'Which way do|your fingers go?', 28, FLD) + big(140, 480, 'right hand', 27))
copy('expl.6.1', 'setup.a2.1', 'setup.g1.1', 'term.9')
save('setup.a2.2', 'Strip 2', rig(330, 320, 1.15, 0, 1, 'S') + big(330, 115, 'current', 28, CUR) + big(415, 320, 'field', 28, FLD, 'start') + f'<rect x="590" y="220" width="120" height="110" rx="10" fill="none" stroke="{PSH}" stroke-width="6" stroke-dasharray="10 8"/>' + big(650, 298, '?', 64, PSH) + big(650, 372, 'push', 28, PSH), 'Current and field are given. Ask your hand.')
b = poly([(230, 440), (330, 190), (520, 190), (590, 440)], '#dcb98a') + line([(230, 440), (330, 190)], 15, f'stroke="{RED}"') + line([(590, 440), (520, 190)], 15, 'stroke="#3f6fc0"') + pencil(424, 130, 410, 510) + rect(90, 250, 90, 90, WHITE, 6) + big(135, 314, 'N', 52, N) + rect(640, 250, 90, 90, WHITE, 6) + big(685, 314, 'S', 52, S)
save('setup.a3.0', 'The cardboard loop, lying flat', b + big(210, 490, 'red edge', 27, RED) + big(620, 490, 'blue edge', 27, '#3f6fc0') + big(415, 560, 'the pencil points at you', 26))
b = ln(60, 120, 740, 120, GREY, 4) + big(400, 108, 'ceiling', 25) + ln(60, 430, 740, 430, GREY, 4) + big(400, 462, 'floor', 25) + endon(125, 275, 0, 66, False) + endon(310, 275, 50, 66, False) + endon(490, 275, 90, 66, False) + endon(665, 275, 115, 66, False) + ''.join(lab(x, 500, t, 25) for x, t in ((125, 'flat'), (310, 'slanting'), (490, 'upright'), (665, 'a little past|upright')))
save('setup.a3.1', 'Four moments, seen from the pencil', b)
save('setup.a3.2', 'A little past upright', endon(330, 310, 115, 140, False) + big(590, 340, '?', 130, RED) + lab(590, 410, 'What should the|arrows be now?', 27) + big(520, 165, 'red edge', 26, RED) + big(150, 470, 'blue edge', 26, '#3f6fc0'))
def q(x, y): return circ(x, y, 24, YEL) + big(x, y + 11, '?', 32)
def mixer(x, y, s=1): return at(poly([(-42, -110), (42, -110), (32, -10), (-32, -10)], '#dff0fa') + rect(-46, -124, 92, 16, '#4a4f66', 5) + rect(-52, -10, 104, 80, '#e7ddc8', 10) + circ(0, 34, 15, GREY) + ln(0, 34, 0, 22, INK, 4), x, y, s)
def car(x, y, s=1): return at(f'<path class="o" d="M-95,10 L-85,-20 L-45,-28 L-22,-62 L40,-62 L62,-26 L92,-16 L95,10Z" fill="#d9584a"/>' + circ(-52, 14, 20, '#3b3f52') + circ(52, 14, 20, '#3b3f52'), x, y, s)
def wash(x, y): return rect(x - 62, y - 80, 124, 150, WHITE, 8) + circ(x, y + 8, 40, '#dff0fa') + rect(x - 50, y - 68, 60, 14, GREY, 3)
b = rect(50, 90, 700, 440, '#fffdf6', 6) + ln(400, 90, 400, 530, INK, 5) + ln(50, 310, 750, 310, INK, 5) + fan(200, 210, .6, '#b98a5a') + mixer(560, 230, .8) + wash(200, 430) + car(560, 430) + q(340, 130) + q(700, 130) + q(340, 350) + q(700, 350)
save('setup.p1.0', 'What has a motor?', b)
b = rect(140, 100, 520, 400, '#e6eaf1', 14) + big(400, 160, 'CEILING FAN', 34) + ''.join(big(190, y, a, 28, INK, 'start') + big(610, y, c, 28, INK, 'end') for y, a, c in ((230, 'Voltage', '230 V'), (300, 'Power', '75 W'), (370, 'Blade width', '1200 mm'), (440, 'Speed', '380 turns a minute'))) + f'<ellipse cx="570" cy="290" rx="68" ry="34" fill="none" stroke="{RED}" stroke-width="7"/>'
save('setup.p1.1', '', b, 'An example. W is short for watts.')
b = ''
for x, t, u in ((105, '', 'watts'), (295, '', 'hours a day'), (485, '30', 'days'), (680, '1,000', '')): b += rect(x - 68, 220, 136, 90, WHITE if not t else '#f2ead8', 10) + big(x, 280, t or '?', 40, INK if t else RED) + big(x, 345, u, 25)
save('setup.p1.2', 'How many units in a month?', b + big(200, 280, '×', 42) + big(390, 280, '×', 42) + big(583, 280, '÷', 42) + big(400, 440, '=  ?  units', 42, TEAL), '1,000 watt-hours make one unit')
spk = rect(-60, -80, 120, 160, '#4a4f66', 10) + circ(0, 26, 42, '#9aa3b5') + circ(0, 26, 15, INK) + circ(0, -46, 20, '#9aa3b5')
b = rect(60, 85, 680, 460, '#fffdf6', 8) + big(400, 135, 'Motors in our home', 34) + fan(210, 250, .55, '#b98a5a') + mixer(580, 260, .75) + car(210, 440, .8) + at(spk, 580, 430, .6) + ''.join(big(x, y, '____ watts', 25) for x, y in ((210, 350), (580, 350), (210, 510), (580, 510)))
save('setup.p1.3', '', b)
b = rect(60, 90, 680, 420, '#fffdf6', 8) + ''.join(big(x, 135, a, 27) for x, a in ((250, 'my idea'), (530, 'three jumps'), (678, 'middle'))) + ''.join(ln(60, y, 740, y, INK, 3) for y in (155, 245, 335, 425)) + ln(440, 90, 440, 510, INK, 3) + ln(618, 90, 618, 510, INK, 3)
b += ''.join(big(95, y, n, 32) + ln(125, y + 6, 415, y + 6, GREY, 3) + ''.join(ln(462 + 48 * m, y + 6, 496 + 48 * m, y + 6, GREY, 3) for m in range(3)) + f'<circle cx="678" cy="{y - 8}" r="28" fill="none" stroke="{RED}" stroke-width="5"/>' for n, y in (('1', 210), ('2', 300), ('3', 390), ('4', 480)))
save('setup.ch1.1', 'Write your own ideas and test each', b, 'Change only one thing at a time')
b = rect(90, 170, 210, 130, '#7a4a2a', 8) + ''.join(ln(90 + 70 * k, 170, 90 + 70 * k, 300, '#4d2c17', 4) for k in (1, 2)) + ln(90, 235, 300, 235, '#4d2c17', 4) + poly([(80, 290), (310, 290), (330, 340), (60, 345)], FOIL) + tube([(90, 410), (310, 410)], 10, FOIL)
b += f'<path class="o" d="M500,190 L520,200 L540,190 L560,200 L580,190 L600,200 L620,190 L640,200 L660,190 L660,360 L640,350 L620,360 L600,350 L580,360 L560,350 L540,360 L520,350 L500,360Z" fill="#c05a9a"/>' + big(580, 285, 'chips', 32, WHITE) + no(580, 275, 105)
save('setup.ch1.2', 'Which foil can you use?', b + lab(200, 470, 'foil from a|chocolate bar: yes', 27) + lab(580, 440, 'shiny plastic:|no', 27))
b = ln(130, 470, 720, 470, INK, 5) + ln(130, 470, 130, 110, INK, 5) + ''.join(f'<rect x="{x}" y="{y}" width="110" height="{470 - y}" rx="4" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="8 8"/>' + lab(x + 55, 506, t, 25) for x, y, t in ((180, 130, 'first test'), (370, 130, 'one change'), (560, 130, 'best of all'))) + rot(big(80, 290, 'jump in millimetres', 25), 80, 290, -90)
save('setup.ch1.3', 'Draw your own bars', b)
def cards(x, y, n, c, t): return ''.join(rect(x + 5 * k, y - 5 * k, 170, 230, c, 12) for k in range(n)) + lab(x + 85 + 5 * n, y + 90, t, 27, WHITE)
b = cards(70, 190, 5, '#3f6ba8', '12|situation|cards') + cards(310, 190, 3, '#b8542f', '6|twist|cards') + rect(560, 130, 180, 310, WHITE, 6) + big(650, 168, 'score', 26) + ''.join(ln(575, 190 + 29 * k, 725, 190 + 29 * k, GREY, 3) for k in range(9)) + ln(650, 190, 650, 422, GREY, 3)
save('setup.g1.0', 'Ready to play', b)
def player(x, c): return face(x, 190) + rect(x - 42, 228, 84, 120, c, 22)
b = player(260, '#4d82b8') + player(540, '#d9a441') + tube([(295, 255), (335, 215), (335, 120)], 20, SKIN) + tube([(575, 255), (640, 262), (700, 262)], 20, SKIN) + rect(60, 350, 680, 30, WOOD, 6) + rect(325, 395, 150, 130, WHITE, 10) + lab(400, 432, 'current: …|field: …', 24) + big(400, 505, '?', 30, RED) + big(335, 100, 'up!', 28) + big(715, 235, 'right!', 28)
save('setup.g1.2', 'One, two, three, point!', b + big(160, 440, 'side by side', 26))
b = rect(140, 90, 520, 450, WHITE, 6) + ln(140, 150, 660, 150, INK, 4) + ''.join(ln(140, 150 + 43 * k, 660, 150 + 43 * k, GREY, 3) + big(190, 181 + 43 * (k - 0), str(k + 1) if k < 8 else '', 24) for k in range(9)) + ''.join(ln(x, 90 if x in (240, 450) else 150, x, 494, INK if x in (240, 450) else GREY, 3) for x in (240, 345, 450, 555)) + big(190, 130, 'round', 24) + big(345, 130, 'player 1', 25) + big(555, 130, 'player 2', 25) + big(195, 528, 'total', 24)
save('setup.g1.3', 'The score sheet', b, 'Two boxes each: before the twist, and after it')
# ================= things needed
I = dict(strip=tube([(-62, 0), (62, 0)], 9, FOIL), roll=rect(-60, -24, 120, 48, '#c9584a', 22) + rect(-52, 14, 104, 44, FOIL, 3), magnet=disc(0, -10, GREY, '', 50, 24, 16), magnets=disc(-34, 10, GREY, '', 34, 20, 11) + disc(36, -18, GREY, '', 34, 20, 11), batts=rect(-72, -46, 144, 40, '#3b3f52', 6) + batt(0, -26, 112) + rect(-72, 10, 144, 40, '#3b3f52', 6) + batt(0, 30, 112),
 bulbs=bulb(-32, 24, False, .85) + bulb(34, 24, False, .85), bulb1=bulb(0, 24, False, 1), clips=path('M-60,20 C-30,-60 20,70 60,-20', w=8, col='#c9584a') + rect(-78, 12, 28, 16, GREY, 3) + rect(50, -30, 28, 16, GREY, 3) + path('M-50,44 C-10,0 20,80 56,26', w=8, col='#3f6fc0'), pencils=pencil(-70, -44, 60, -44) + pencil(-70, -18, 60, -18) + books(0, 62, 2, 120), switch=switch(0, 0), tape=circ(-36, 0, 34, '#f3e7a8') + circ(-36, 0, 15, '#fbf3de') + rect(12, -8, 66, 18, '#7aa6c9', 2) + rect(16, 10, 66, 18, '#c9584a', 2) + rect(12, 28, 66, 18, '#6aa564', 2) + pencil(0, -40, 80, -28).replace('#f2c230', '#3f6fc0'),
 ruler=rect(-75, -18, 150, 36, '#f0d890', 4) + ''.join(ln(-66 + 12 * k, -18, -66 + 12 * k, -6, INK, 3) for k in range(12)), paper=rect(-44, -50, 74, 98, WHITE, 3) + ''.join(ln(-32, -28 + 20 * k, 18, -28 + 20 * k, GREY, 3) for k in range(4)) + pencil(64, -40, 44, 44), nb=rect(-50, -48, 78, 96, '#7aa6c9', 4) + rect(-50, -48, 14, 96, '#3f6ba8', 2) + pencil(64, -40, 44, 44), compass=comp(0, 0, 0, 48), wire=''.join(el(0, 0, 54 - 7 * k, 34 - 6 * k, 'none') for k in range(3)) + path('M54,0 Q72,24 80,40', w=6, col=INK), pens3=''.join(rot(rect(-9 + d, -50, 18, 100, c, 6) + poly([(-9 + d, 50), (9 + d, 50), (d, 68)], c), 0, 0, 0) for d, c in ((-34, CUR), (0, FLD), (34, PSH))), pens2=''.join(rect(-9 + d, -50, 18, 100, c, 6) + poly([(-9 + d, 50), (9 + d, 50), (d, 68)], c) for d, c in ((-20, RED), (20, '#3f6fc0'))), card=rect(-62, -40, 124, 80, '#dcb98a', 3), pencil=pencil(-66, 20, 66, -20), ptape=rect(-50, -48, 70, 92, WHITE, 3) + circ(40, 22, 28, '#f3e7a8') + circ(40, 22, 12, '#fbf3de'), torch=rect(-70, -16, 86, 32, '#c9584a', 6) + poly([(16, -16), (50, -32), (50, 32), (16, 16)], '#c9584a') + rect(50, -32, 12, 64, YEL, 3), calc=rect(-38, -56, 76, 112, '#4a4f66', 8) + rect(-28, -46, 56, 24, '#cfe3c8', 3) + ''.join(rect(-28 + 20 * (k % 3), -12 + 20 * (k // 3), 15, 14, '#e6eaf1', 3) for k in range(9)),
 set=at(ring_circuit(names=False), -90, -66, .22), rig=at(rig(0, 0, 1, 0, 0, push=False, field=False, plain=True), 0, 6, .42), rigb=at(strip(0, 0, 1, 0) + pencil(-210, -95, -108, -95) + pencil(210, -95, 108, -95), 0, 24, .5) + books(-64, 52, 2, 46) + books(64, 52, 2, 46), foilsc=rect(-66, -36, 80, 72, FOIL, 3) + circ(40, 34, 14, 'none') + circ(68, 34, 14, 'none') + ln(44, 20, 66, -40, GREY, 7) + ln(64, 20, 42, -40, GREY, 7))
def things(key, items):
    n = len(items); c = 4 if n > 6 else 3 if n > 4 else 2; r = math.ceil(n / c); W, H = 740 / c, 480 / r; b = ''
    for k, (i, t) in enumerate(items): x, y = 30 + W * (k % c + .5), 90 + H * (k // c + .38); b += at(I[i], x, y, 1 if c == 4 else 1.25) + lab(x, 90 + H * (k // c + .38) + (88 if c == 4 else 114), t, 23 if c == 4 else 25)
    save(key, "What you need", b)
things('flow.e1', [('strip', 'foil strip'), ('magnet', 'flat round|magnet'), ('batts', '2 batteries|in holders'), ('bulbs', '2 torch bulbs'), ('clips', '6 wires|with clips'), ('pencils', '2 pencils,|books'), ('switch', 'switch'), ('tape', 'tape, pen,|notebooks')])
I['nbs'] = rect(-50, -20, 100, 22, '#7aa6c9', 2) + rect(-46, 2, 100, 22, '#c9584a', 2) + rect(-50, 24, 100, 22, '#6aa564', 2)
things('flow.e2', [('rigb', 'strip, pencils, books'), ('set', 'the ring'), ('magnets', '2 magnets'), ('ruler', 'plastic ruler'), ('paper', 'pencil, paper'), ('nbs', 'notebooks')])
things('flow.a1', [('compass', 'compass'), ('batts', '2 batteries|in holders'), ('bulb1', 'torch bulb'), ('wire', 'long covered|wire'), ('clips', '3 wires|with clips'), ('switch', 'switch'), ('paper', 'pencil,|paper')])
things('flow.a2', [('paper', 'pencil, paper'), ('pens3', 'three pens')])
things('flow.a3', [('card', 'thin cardboard'), ('pencil', 'pencil'), ('pens2', 'red and blue pen'), ('ptape', 'paper and tape')])
things('flow.p1', [('nb', 'notebook, pencil'), ('torch', 'torch'), ('calc', 'calculator')])
things('flow.ch1', [('rigb', 'strip, pencils, books'), ('set', 'the ring'), ('magnets', '2 magnets'), ('foilsc', 'foil, scissors'), ('ruler', 'plastic ruler'), ('paper', 'pencil, paper')])
# ================= flashcards
copy('expl.2.2', 'term.4')
save('term.7', '', rig(420, 330, 1.4, 42, 1, 'N', field=False) + big(420, 110, 'current', 30, CUR) + big(200, 440, 'push', 30, PSH))
def pl(x, y): return circ(x, y, 40, '#f0a79b') + big(x, y + 17, '+', 50)
def mi(x, y): return circ(x, y, 40, '#a8c8ee') + big(x, y + 17, '−', 50)
save('term.12', '', pl(200, 190) + mi(600, 190) + arrow(260, 190, 350, 190, PSH, 10) + arrow(540, 190, 450, 190, PSH, 10) + mi(330, 420) + mi(470, 420) + arrow(272, 420, 180, 420, PSH, 10) + arrow(528, 420, 620, 420, PSH, 10) + big(400, 280, 'different kinds pull together', 28) + big(400, 515, 'the same kinds push apart', 28))
save('term.22', '', espin(400, 310, 1.6), 'A magnet by itself, though nothing turns')
save('term.23', '', ring_circuit(names=False, closed=True))
b = circ(400, 300, 170, 'none').replace('fill="none"', 'fill="none" stroke-width="44"') + f'<circle cx="400" cy="300" r="170" fill="none" stroke="#5b6378" stroke-width="32"/>' + tube([(240, 300), (560, 300)], 30, '#5b6378') + tube([(400, 300), (400, 460)], 30, '#5b6378') + circ(400, 300, 42, '#9aa3b5') + skin([([(212, 290), (246, 320)], 50)]) + skin([([(588, 290), (554, 320)], 50)]) + arrow(150, 370, 150, 200, PSH, 12) + arrow(650, 230, 650, 400, PSH, 12) + arc(400, 300, 232, 232, -120, -60, INK, 7)
save('term.25', '', b + big(120, 420, 'up', 30, PSH) + big(680, 445, 'down', 30, PSH))
b = wire((230, 170), (150, 170), (150, 420), (250, 420)) + wire((570, 170), (650, 170), (650, 420), (440, 420)) + wire((380, 420), (440, 420)) + tube([(230, 170), (570, 170)], 20, FOIL) + wire((240, 420), (330, 420)) + bulb(230, 420, True, 1.1) + batt(400, 420, 150, True) + bulb(560, 420, True, 1.1)
save('term.37', '', b + big(400, 130, 'foil lets the current through', 28))
key = circ(-150, 0, 46, '#d8b25a') + circ(-150, 0, 20, '#fbf3de') + rect(-106, -11, 250, 22, '#d8b25a', 3) + rect(100, 8, 18, 30, '#d8b25a', 2) + rect(128, 8, 16, 24, '#d8b25a', 2)
b = batt(400, 360, 250) + wire((274, 352), (250, 300), (268, 250), col=GREY) + wire((526, 352), (550, 300), (528, 250), col=GREY) + at(key, 400, 240) + ''.join(path(f'M{x},185 q14,-16 0,-32 q-14,-16 0,-32', w=7, col=RED) for x in (350, 420, 490))
save('term.47', '', b + no(400, 300, 100) + big(650, 180, 'hot!', 34, RED) + big(400, 470, 'a key across a battery', 28))
b = path('M392,170 A130,130 0 0 0 392,430 L392,370 A70,70 0 0 1 392,230 Z', '#e0a05a') + path('M408,170 A130,130 0 0 1 408,430 L408,370 A70,70 0 0 0 408,230 Z', '#e0a05a') + rect(170, 262, 92, 76, '#3b3f52', 6) + rect(538, 262, 92, 76, '#3b3f52', 6) + wire((170, 300), (70, 300)) + wire((630, 300), (730, 300)) + arc(400, 300, 165, 165, -120, -60, INK, 6)
save('term.27', '', b + big(216, 380, 'brush', 28) + big(584, 380, 'brush', 28) + big(400, 90, 'the ring turns, the brushes stand still', 28) + big(400, 480, 'copper ring, cut in two', 28), 'The brushes press on the ring and bring the current.')
b = ''.join(dot(x, y, 5, FLD) for x in range(60, 760, 62) for y in range(70, 500, 62)) + circ(360, 280, 150, 'none').replace('class="o"', f'stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"') + electron(510, 280, 24) + arrow(510, 245, 510, 120, INK, 8) + arrow(476, 280, 385, 280, PSH, 9) + rect(535, 130, 200, 46, '#fff6e0', 8) + big(635, 162, 'moves this way', 26) + rect(300, 300, 150, 44, '#fff6e0', 8) + big(375, 331, 'the push', 27, PSH) + rect(540, 262, 130, 44, '#fff6e0', 8) + big(605, 294, 'electron', 26, '#4a72a8')
save('term.14', '', b + big(400, 530, 'dots: field lines that come straight at you', 27, FLD))
b = circ(300, 300, 190, '#dff0fa') + ''.join(circ(x, y, 46, c) + (big(x, y + 14, '+', 44) if p else '') for x, y, c, p in ((250, 240, '#f0a79b', 1), (350, 245, '#c9cfdb', 0), (345, 350, '#f0a79b', 1), (250, 345, '#c9cfdb', 0)))
save('term.16', 'The middle of an atom', b + lab(640, 400, 'proton:|plus charge', 28, RED) + arrow(560, 395, 396, 358, INK, 4) + lab(640, 190, 'neutron:|no charge', 28) + arrow(570, 196, 402, 236, INK, 4))
b = rect(90, 110, 620, 360, '#e6eaf1', 16) + rect(120, 140, 430, 300, '#2b3150', 8) + circ(630, 220, 26, '#8fd07a') + circ(630, 310, 26, '#c9cfdb')
b += line([(140 + i * 4, round(260 - 70 * math.sin(i * 4 / 156 * 2 * math.pi), 1)) for i in range(98)], 8, 'stroke="#ff7a5c"') + ''.join(line(p, 5, 'stroke="#ffd84d"') for p in ([(179, 385), (335, 385)], [(179, 370), (179, 400)], [(335, 370), (335, 400)])) + arrow(257, 502, 257, 410, INK, 5)
save('term.39', '', b + big(400, 80, 'Microwaves in an oven', 32) + big(257, 535, 'one wave: about 12 centimetres', 27))
b = ''.join(rect(x, y, 50, 110, '#3b3f52', 10) for x in (150, 500) for y in (130, 360)) + rect(185, 100, 330, 400, '#f2c230', 40) + rect(225, 220, 150, 200, '#4a4f66', 8) + rot(batt(262, 320, 150), 262, 320, -90) + rot(batt(330, 320, 150), 330, 320, 90) + wire((375, 260), (410, 260), (410, 300), col=RED) + wire((375, 390), (410, 390), (410, 340), col='#3f6fc0') + rect(400, 285, 84, 70, '#c9cfdb', 12) + rect(484, 312, 26, 16, GREY, 3) + rect(225, 440, 150, 42, '#4a4f66', 6)
save('spot.3', 'A toy car, seen from below', b + big(675, 200, 'batteries', 27) + arrow(610, 196, 345, 255, INK, 4) + big(675, 330, 'motor', 27) + arrow(630, 322, 522, 320, INK, 4) + big(685, 468, 'battery cover', 27) + arrow(595, 462, 385, 462, INK, 4))
