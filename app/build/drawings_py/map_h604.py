"""Code-drawn set-up and 'spot it' pictures (batch h604): single objects, tables, simple tools and set-ups.
Tables and charts show only headings and made-up example marks, never real data.
python3 app/build/drawings_py/map_h604.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

RED, ORG, YEL, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
WOOD, TABLE, PAPER, GREY, W = '#c9a36a', '#e6c88f', '#fffdf5', '#c9d6df', '#ffffff'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def tx(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def D(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" ' + ('' if 'stroke="' in extra else f'stroke="{INK}" ') + f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def Ln(x1, y1, x2, y2, sw=4, col=INK, extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def arrow(x1, y1, x2, y2, col=INK, sw=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 18
    return (Ln(x1, y1, x2 - h * .6 * math.cos(a), y2 - h * .6 * math.sin(a), sw, col) +
            f'<polygon points="{x2},{y2} {x2 - h * math.cos(a - .45)},{y2 - h * math.sin(a - .45)} {x2 - h * math.cos(a + .45)},{y2 - h * math.sin(a + .45)}" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
def table(y=440): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{TABLE}"/>' + Ln(0, y, 800, y, 5)
def lines(x, y, w, n, gap=22, col='#9fb2c8'): return ''.join(Ln(x, y + i * gap, x + w, y + i * gap, 2.5, col) for i in range(n))
def grid(x, y, cw, heads, nrows, first=None, rh=60, hf='#f6e2a8'):
    """a table: header row of text, nrows blank rows; first = optional list of first-column labels"""
    hh = rh; s = ''
    tw = sum(cw)
    s += R(x, y, tw, hh + rh * nrows, PAPER, 6)
    s += f'<rect x="{x + 2}" y="{y + 2}" width="{tw - 4}" height="{hh - 2}" fill="{hf}"/>'
    xx = x
    for i, h in enumerate(heads):
        s += tx(xx + cw[i] / 2, y + hh / 2 + 8, h, 's'); xx += cw[i]
    xx = x
    for w in cw[:-1]: xx += w; s += Ln(xx, y, xx, y + hh + rh * nrows, 3)
    s += Ln(x, y + hh, x + tw, y + hh, 4)
    for r in range(1, nrows): s += Ln(x, y + hh + r * rh, x + tw, y + hh + r * rh, 3)
    if first:
        for r, t in enumerate(first): s += tx(x + cw[0] / 2, y + hh + r * rh + rh / 2 + 8, t, 's')
    return s + R(x, y, tw, hh + rh * nrows, 'none', 6)
def newsprint(x, y, w, h, rot=0, f='#ece6d6'):
    s = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">' + R(x, y, w, h, f, 3, 3)
    for i in range(int(h // 12)): s += Ln(x + 6, y + 10 + i * 12, x + w - 6 - (i % 3) * 10, y + 10 + i * 12, 2, '#8a8576')
    return s + '</g>'
def cup(x, y, w=110, h=130, liq=None, lvl=.6):
    # clear cup: trapezoid, top at y, bottom narrower
    t = w / 2; b = w * .36
    s = ''
    if liq:
        ly = y + h * (1 - lvl); tl = b + (t - b) * lvl
        s += P([(x - tl, ly), (x + tl, ly), (x + b, y + h), (x - b, y + h)], liq, 0, 'fill-opacity=".8"')
    s += P([(x - t, y), (x + t, y), (x + b, y + h), (x - b, y + h)], '#dff1fb', 4, 'fill-opacity=".35"')
    return s
def cardrect(x, y, w, h, rot, back=True, f='#4aa3df'):
    s = f'<g transform="rotate({rot} {x} {y})">' + R(x - w / 2, y - h / 2, w, h, f if back else W, 6)
    if back:
        s += R(x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16, 'none', 3, 2.5) + P([(x, y - 22), (x + 16, y), (x, y + 22), (x - 16, y)], YEL, 2.5)
    return s + '</g>'

# ============ 1. shelf: heavy sacks below, light packets above ============
U = 'sci.basic-needs.staying-safe.L1'
def sack(x, y, f):
    return (D(f'M{x - 52},{y} C{x - 66},{y - 40} {x - 44},{y - 72} {x - 18},{y - 80} L{x - 24},{y - 94} L{x + 24},{y - 94} L{x + 18},{y - 80} C{x + 44},{y - 72} {x + 66},{y - 40} {x + 52},{y}Z', f)
            + Ln(x - 24, y - 84, x + 24, y - 84, 4, '#8a5a2b') + D(f'M{x - 22},{y - 50} C{x - 6},{y - 40} {x + 6},{y - 60} {x + 22},{y - 50}', 'none', 3, 'opacity=".5"'))
body = R(60, 60, 680, 500, '#f3e6c4', 8) + R(60, 270, 680, 22, WOOD, 3) + R(60, 538, 680, 22, WOOD, 3)
body += R(60, 60, 680, 22, WOOD, 3)
for i, (x, f) in enumerate(((150, '#d9b77a'), (300, '#cfa66a'), (450, '#d9b77a'), (600, '#cfa66a'))): body += sack(x, 538, f)
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#f28c28', '#8a4fb3']
for k in range(6):
    x = 105 + k * 100
    body += R(x - 34, 212, 68, 58, cols[k], 6) + Ln(x - 34, 224, x + 34, 224, 3) + Ln(x - 34, 258, x + 34, 258, 3)
    if k % 2 == 0: body += R(x - 28, 150, 56, 62, cols[(k + 2) % 6], 6) + Ln(x - 28, 162, x + 28, 162, 3)
body += tx(400, 108, 'Light packets on top', 't') + tx(400, 320, 'Heavy sacks on the bottom row', 't')
put(U, 'spot.2', body)

# ============ 2. model arm with a bag ============
U = 'sci.body.bones-and-joints.L5'
body = table(440)
for i, (w, c) in enumerate(((190, '#8a4fb3'), (170, '#4aa3df'), (150, '#e8593b'))): body += R(40 + (190 - w) / 2, 440 - 40 * (i + 1), w, 40, c, 4)
ay = 276
body += R(100, ay, 300, 26, '#f2e3a8', 3) + R(400, ay, 300, 26, '#f2e3a8', 3)
for k in range(15): body += Ln(100 + k * 20, ay, 100 + k * 20, ay + (12 if k % 2 == 0 else 7), 2)
for k in range(15): body += Ln(400 + k * 20, ay, 400 + k * 20, ay + (12 if k % 2 == 0 else 7), 2)
body += R(384, ay - 4, 32, 34, '#e9d9b2', 2, 3, 'fill-opacity=".9"')
body += newsprint(230, ay - 30, 360, 26, 0, '#ece6d6') + R(300, ay - 40, 22, 56, RED, 4) + R(500, ay - 40, 22, 56, RED, 4)
body += Ln(690, ay + 26, 690, 380, 3) + D('M660,380 C660,360 720,360 720,380', 'none', 3)
body += R(655, 380, 70, 62, '#4aa3df', 8) + Ln(655, 398, 725, 398, 3)
body += tx(160, ay - 50, 'Ruler', 's') + tx(410, ay - 62, 'Rolled newspaper, tied', 's') + tx(600, ay + 80, 'Tape hinge', 's', 'middle') + arrow(560, ay + 62, 420, ay + 36, INK, 4)
body += tx(690, 480, 'Small bag', 's') + tx(400, 560, 'The arm stays straight', 't')
put(U, 'setup.ch1.2', body)

# ============ 3. 32 cards pile ============
U = 'sci.body.gut-and-bladder-health.L4'
body = table(380)
rn = random.Random(4)
for i in range(14): body += cardrect(400 + rn.uniform(-50, 50), 400 + rn.uniform(-30, 20) - i * 3, 150, 100, rn.uniform(-40, 40), True, ['#4aa3df', '#4aa3df', '#5fae4a'][i % 3] if False else '#4aa3df')
body += tx(400, 100, '32 cards, cut out and shuffled', 't') + tx(400, 140, 'one face-down pile', 's')
put(U, 'setup.g1.0', body)

# ============ 4. bar chart ============
U = 'sci.body.how-we-breathe.L3'
body = R(80, 60, 650, 490, PAPER, 8) + Ln(150, 110, 150, 460, 5) + Ln(150, 460, 710, 460, 5)
for v in range(1, 6): body += Ln(146, 460 - v * 60, 710, 460 - v * 60, 1.5, '#cdd6e0')
hs = [[2, 3, 2], [4, 5, 4], [3, 3, 4], [1, 2, 1]]; dc = [ORG, BLUE, GREEN]
for g in range(4):
    for d in range(3):
        x = 175 + g * 135 + d * 36; h = hs[g][d] * 60
        body += R(x, 460 - h, 32, h, dc[d], 2)
    body += tx(175 + g * 135 + 52, 502, f'Moment {g + 1}', 's')
for d in range(3): body += R(205 + d * 160, 82, 26, 22, dc[d], 3) + tx(240 + d * 160, 102, f'Day {d + 1}', 's', 'start')
body += tx(100, 290, 'Count', 's', 'middle').replace('<text', '<text transform="rotate(-90 100 290)"') + tx(400, 540, 'Example counts, 12 bars', 's')
put(U, 'setup.p2.1', body)

# ============ 5. tally chart ============
U = 'sci.changes.reversible-and-irreversible.L5'
body = R(50, 70, 700, 480, PAPER, 8)
cw = 60; x0 = 70; counts = {3: 1, 4: 3, 5: 7, 6: 5, 7: 3, 8: 1}
for i in range(11):
    x = x0 + i * cw; body += tx(x + cw / 2, 118, str(i), 't') + (Ln(x, 140, x, 530, 3) if i else '')
body += Ln(x0, 140, x0 + 11 * cw, 140, 5) + Ln(x0, 90, x0 + 11 * cw, 90, 0)
body += tx(400, 70 + 4, '', 's')
for col, n in counts.items():
    x = x0 + col * cw; g = 0; y = 160
    while n > 0:
        k = min(5, n)
        for j in range(min(k, 4)): body += Ln(x + 12 + j * 11, y, x + 12 + j * 11, y + 30, 3.5)
        if k == 5: body += Ln(x + 8, y + 26, x + 56, y + 4, 3.5)
        n -= k; y += 44
body += tx(400, 580, 'Heads out of 10 coins: a tally of 20 tosses (example marks)', 's')
put(U, 'setup.a1.2', body)

# ============ 6. cups with bubbles ============
U = 'sci.changes.reversible-and-irreversible.L5'
body = table(420)
rnb = random.Random(2)
for cx, name in ((160, 'Chalk'), (400, 'Eggshell'), (640, 'Pebble')):
    body += cup(cx, 230, 170, 190, '#f1ecb8', .72)
    if name == 'Chalk': body += R(cx - 40, 370, 80, 22, W, 5, 3, f'transform="rotate(-8 {cx} 380)"') + R(cx - 8, 355, 64, 20, '#f4f4ee', 5, 3, f'transform="rotate(12 {cx} 365)"')
    if name == 'Eggshell': body += D(f'M{cx - 36},375 Q{cx - 8},340 {cx + 20},372 Q{cx - 8},395 {cx - 36},375Z', '#f1e2c6', 3) + D(f'M{cx + 10},386 Q{cx + 30},362 {cx + 48},388Z', '#f1e2c6', 3)
    if name == 'Pebble': body += E(cx, 385, 38, 26, '#8d8f94', 4) + E(cx - 10, 378, 10, 5, '#b4b6ba', 0)
    if name != 'Pebble':
        for _ in range(14):
            bx = cx + rnb.uniform(-42, 42); by = rnb.uniform(260, 350); body += C(f'{bx:.0f}', f'{by:.0f}', rnb.choice([5, 7, 9]), 'none', 2.5, 'stroke-opacity=".8"')
    body += tx(cx, 485, name, 't')
body += tx(400, 80, 'Vinegar poured over each', 't') + tx(400, 124, 'bubbles from two of them', 's')
put(U, 'setup.a2.1', body)

# ============ 7. puffed packet ============
U = 'sci.chemistry.chemistry-of-earth-and-space.L4'
body = R(40, 470, 720, 24, WOOD, 3) + '<g transform="translate(80 40) scale(.8)">'
zig = lambda x0, x1, y, dy: ' '.join(f'{x0 + (x1 - x0) * i / 16:.0f},{y + (dy if i % 2 else 0)}' for i in range(17))
body += P([(260, 130 + (6 if i % 2 else 0)) for i in range(0)] or [(0, 0)], 'none', 0, 'opacity="0"')
body += (f'<path d="M250,150 L550,150 C590,200 600,300 560,420 L240,420 C200,300 210,200 250,150Z" fill="#f6c744" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
         f'<polyline points="{zig(250, 550, 128, 20)}" fill="#e8b723" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
         f'<polyline points="{zig(240, 560, 420, 20)}" fill="#e8b723" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
body += P([(400, 215), (418, 255), (460, 262), (428, 292), (438, 335), (400, 312), (362, 335), (372, 292), (340, 262), (382, 255)], RED, 4)
body += D('M270,200 C250,260 250,340 262,390', 'none', 6, 'stroke="#fff3b0" opacity=".8"') + '</g>'
body += tx(400, 540, 'A sealed packet, puffed up with gas', 't') + tx(400, 576, 'on a shop shelf', 's')
put(U, 'spot.0', body)

# ============ 8. paper divided: design / costs ============
U = 'sci.chemistry.metals-and-colours.L5'
body = R(100, 50, 600, 510, PAPER, 8) + Ln(400, 50, 400, 560, 6, RED)
body += tx(250, 110, 'Design', 't') + tx(550, 110, 'Costs', 't') + Ln(130, 130, 370, 130, 3) + Ln(430, 130, 670, 130, 3)
body += lines(430, 180, 240, 8, 44) + R(140, 160, 220, 380, 'none', 4, 3, 'stroke-dasharray="10 8"')
put(U, 'setup.c1.0', body)

# ============ 9. sunny sill and cupboard ============
U = 'sci.chemistry.reaction-speed.L5'
body = R(0, 0, 800, 600, '#f3e6c4', 0, 0)
body += R(40, 60, 330, 360, '#bfe3f5', 6) + Ln(205, 60, 205, 420, 5) + Ln(40, 240, 370, 240, 5) + C(110, 130, 40, '#ffd84a', 4)
for a in range(0, 360, 45): body += Ln(110 + 52 * math.cos(math.radians(a)), 130 + 52 * math.sin(math.radians(a)), 110 + 68 * math.cos(math.radians(a)), 130 + 68 * math.sin(math.radians(a)), 5, '#f2a516')
body += R(20, 420, 370, 26, WOOD, 4)
def cloth_on(x, y, rot=0, foil=True):
    s = f'<g transform="rotate({rot} {x} {y})">' + R(x - 60, y - 30, 120, 60, W, 5) + E(x - 20, y, 22, 16, '#f2c230', 3, 'fill-opacity=".9"') + E(x + 20, y + 4, 18, 14, '#f2c230', 3, 'fill-opacity=".9"')
    return s + R(x - 62, y - 30, 64, 60, '#c3c8d0', 4, 4, 'fill-opacity=".92"') + '</g>'
body += f'<g transform="translate(-60 -123) scale(1.3)">{cloth_on(205, 410, 0)}</g>' + tx(205, 500, 'Sunny window sill', 't')
body += R(470, 70, 290, 380, '#b9824a', 8) + Ln(615, 70, 615, 450, 5) + C(590, 270, 9, YEL, 3) + C(640, 270, 9, YEL, 3)
body += tx(615, 500, 'Closed cupboard, dark', 't') + tx(615, 538, 'the other cloth is inside', 's')
put(U, 'setup.p1.1', body)

# ============ 10. notebook page with three questions ============
U = 'sci.community.neighbourhood-and-help.L2'
body = R(130, 40, 540, 530, PAPER, 10) + Ln(190, 40, 190, 570, 4, '#e8593b')
for y in range(90, 560, 120)[:0]: pass
for i in range(3):
    y = 90 + i * 66
    body += C(230, y + 8, 22, YEL, 4) + tx(230, y + 18, '?', 't') + R(270, y - 8, 360 - i * 50, 14, '#c9d3e0', 7, 0) + R(270, y + 14, 260 - i * 30, 12, '#dbe3ee', 6, 0)
body += Ln(150, 292, 650, 292, 4, '#9fb2c8') + lines(210, 330, 430, 10, 24)
body += tx(400, 600 - 2, '', 's')
put(U, 'setup.p1.0', body)

# ============ 11. slips sorted into piles ============
U = 'sci.community.transport-and-communication.L4'
body = table(300)
piles = [(150, '2', '241806'), (400, '4', '479215'), (650, '7', '735098')]
for cx, d, num in piles:
    for i in range(5): body += R(cx - 60 + i * 2, 440 - i * 9, 120, 40, '#fffdf5', 4, 3, f'transform="rotate({(i - 2) * 2} {cx} 440)"')
    body += tx(cx, 410 - 3, num, 's') if False else ''
    body += R(cx - 60 + 8, 392, 120, 40, '#fffdf5', 4, 3) + tx(cx + 8, 420, ' '.join(num), 's')
    body += R(cx - 34, 480, 68, 60, YEL, 8) + tx(cx, 524, d, 't') + tx(cx, 372, f'starts with {d}', 's')
body += tx(400, 100, 'Sorted by the first digit', 't') + tx(400, 142, 'six-digit numbers made up for the game', 's')
put(U, 'setup.a1.1', body)

# ============ 12. Morse table ============
U = 'sci.community.transport-and-communication.L4'
M = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', '.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..'.split()))
body = R(30, 30, 740, 540, PAPER, 8) + tx(400, 76, 'Code table: short flash and long flash', 't')
body += R(80, 100, 20, 20, INK, 10, 0) + tx(112, 118, 'short', 's', 'start') + R(200, 104, 60, 14, INK, 7, 0) + tx(272, 118, 'long = three shorts', 's', 'start')
for i, (ch, code) in enumerate(M.items()):
    col, row = divmod(i, 7); x = 55 + col * 180; y = 170 + row * 56
    wd = lambda c: 12 if c == '.' else 24
    body += tx(x + 14, y + 10, ch, 't') + ''.join((C(x + 40 + sum(wd(c2) + 7 for c2 in code[:j]) + 6, y + 2, 6, INK, 0) if c == '.' else R(x + 40 + sum(wd(c2) + 7 for c2 in code[:j]), y - 4, 24, 12, INK, 6, 0)) for j, c in enumerate(code))
put(U, 'setup.a2.0', body)

# ============ 13. metro line board ============
U = 'sci.electricity.circuits.L5'
body = R(40, 130, 720, 300, '#2f4f8f', 24, 5) + R(60, 150, 680, 260, '#f2f6fb', 16, 3)
body += Ln(110, 280, 690, 280, 18, '#8a4fb3') + P([(700, 262), (700, 298), (730, 280)], '#8a4fb3', 4)
for i in range(7):
    x = 130 + i * 90; body += C(x, 280, 16, W, 5)
body += C(310, 280, 16, YEL, 5) + tx(310, 215, 'You are here', 't') + arrow(310, 225, 310, 256, INK, 4)
body += tx(400, 80, 'Line map on the platform', 't') + tx(400, 470, 'stops in a straight line', 's')
body += R(120, 430, 14, 90, '#8c93a6', 3) + R(666, 430, 14, 90, '#8c93a6', 3) + R(0, 520, 800, 80, '#d8d4c8', 0, 4) + R(0, 540, 800, 14, YEL, 0, 3)
put(U, 'spot.1', body)

# ============ 14. fan blade with dust ============
U = 'sci.electricity.static-and-charge.L3'
body = R(0, 0, 800, 600, '#e9f3fb', 0, 0)
body += R(40, 250, 120, 100, '#8c93a6', 14) + C(100, 300, 24, '#c9d6df', 4)
body += D('M160,270 C300,236 520,226 700,250 C730,264 730,332 700,346 C520,370 300,360 160,330Z', '#f4f1e8', 5)
dust = 'M165,272 ' + ' '.join(f'Q{165 + i * 22},{272 - (22 if i % 2 else 8) - 4:.0f} {175 + i * 22 + 11},{262 - (4 if i % 3 == 0 else 0) + 14 - 14 if False else 266}' for i in range(0))
rd = random.Random(8)
for i in range(30):
    x = 190 + i * 17 + rd.uniform(-3, 3); body += E(f'{x:.0f}', f'{250 - 6 * math.sin(i / 5) - (i * 0.3):.0f}', rd.uniform(13, 19), rd.uniform(9, 14), '#aeb0b4', 3)
body += tx(420, 420, 'A thick line of grey dust along the front edge', 't') + tx(420, 458, 'a ceiling fan blade, seen from below', 's')
body += tx(420, 160, 'dust', 's') + arrow(420, 172, 400, 218, INK, 4)
put(U, 'spot.2', body)

# ============ 15. table for four gaps ============
U = 'sci.energy.engines-and-fridges.L5'
body = grid(80, 100, [160, 180, 180, 180], ['Gap', 'Hot', 'Cold', 'Share'], 4, ['1', '2', '3', '4'], 70)
body += tx(400, 520, 'one row for each gap', 's')
put(U, 'setup.a3.0', body)

# ============ 16. cube in box in box ============
U = 'sci.energy.heat-moves.L5'
body = R(80, 70, 640, 460, '#c9a36a', 10) + R(130, 110, 540, 380, '#a77d44', 6, 0)
for r in range(0): pass
rn = random.Random(3); body += R(140, 120, 520, 360, '#ece6d6', 6, 3)
for i in range(12): body += (R(150 + (i % 4) * 124, 128 + (i // 4) * 118, 112, 100, '#4aa3df' if i == 5 else '#e8593b', 6, 3) if i in (5, 6) else newsprint(150 + (i % 4) * 124, 128 + (i // 4) * 118, 112, 100, rn.uniform(-8, 8), '#ece6d6' if i % 2 else '#e3ddc8'))
body += R(250, 190, 300, 220, '#d9b77a', 8) + R(270, 210, 260, 180, '#f3e6c4', 4, 3) + R(330, 252, 140, 96, '#9ad07a', 6)
body += Ln(330, 252, 360, 232, 4) + Ln(470, 252, 500, 232, 4) + Ln(360, 232, 500, 232, 4) + Ln(500, 232, 500, 328, 4)
body += tx(400, 306, 'cube', 's') + tx(400, 580, 'cube, in a box, in a bigger box, packed round with newspaper and cloth', 's')
put(U, 'setup.ch1.1', body)

# ============ 17. work table ============
U = 'sci.energy.work-and-power.L5'
body = grid(60, 70, [220, 160, 180, 140], ['Thing', 'Force', 'Movement', 'Work'], 6, None, 62)
body += tx(400, 565, 'six rows, one for each try', 's')
put(U, 'setup.a1.1', body)

# ============ 18. two trays ============
U = 'sci.environment.conservation.L3'
body = table(380) + newsprint(40, 330, 330, 210, -2) + newsprint(430, 330, 330, 210, 2)
for x, grass in ((205, False), (595, True)):
    body += P([(x - 150, 300), (x + 150, 300), (x + 120, 440), (x - 120, 440)], '#c9d6df', 5) + P([(x - 138, 308), (x + 138, 308), (x + 112, 428), (x - 112, 428)], '#7a5230', 3)
    if grass:
        rg = random.Random(1)
        for i in range(42):
            gx = x - 120 + rg.uniform(0, 240); gy = 320 + rg.uniform(0, 100); body += D(f'M{gx:.0f},{gy + 18:.0f} q{rg.uniform(-5, 5):.0f},-14 {rg.uniform(-9, 9):.0f},-24', 'none', 4, 'stroke="#3f8a3a"')
    body += tx(x, 495, 'Covered with grass' if grass else 'Bare soil', 't')
body += tx(400, 100, 'Two trays of dry soil on newspaper', 't')
put(U, 'setup.a5.0', body)

# ============ 19. biscuit in layers in shoebox ============
U = 'sci.evolution.fossils-and-extinction.L4'
body = R(90, 70, 620, 440, '#c9a36a', 14, 5) + R(120, 100, 560, 380, '#ece6d6', 8, 3)
for i in range(8): body += Ln(135, 120 + i * 46, 665, 120 + i * 46, 2, '#8a8576')
body += R(230, 170, 340, 240, '#e8593b', 22, 5) + ''.join(Ln(240 + i * 40, 174, 240 + i * 40, 406, 3, '#b7391f', 'opacity=".5"') for i in range(8))
body += R(285, 215, 230, 150, '#ece6d6', 8, 4) + Ln(295, 240, 505, 240, 2, '#8a8576') + Ln(295, 262, 490, 262, 2, '#8a8576')
body += C(400, 290, 50, '#e4b66a', 4) + ''.join(C(400 + 24 * math.cos(a), 290 + 24 * math.sin(a), 3, '#8a5a2b', 0) for a in [k * math.pi / 3 for k in range(6)])
body += tx(400, 548, 'The biscuit in layers of newspaper and cloth, inside a shoebox', 's')
put(U, 'setup.ch1.1', body)

# ============ 20. beads piles ============
U = 'sci.evolution.natural-selection.L4'
def pile(cx, base, n, f, seed):
    rr = random.Random(seed); s = ''
    for i in range(n):
        s += C(f'{cx + rr.uniform(-1, 1) * 44:.0f}', f'{base - 10 - i * 3 + rr.uniform(-8, 8):.0f}', 11, f, 3)
    return s
body = table(300) + pile(150, 400, 18, '#3b2f2f', 1) + pile(310, 400, 8, '#f1e3c4', 2)
body += tx(150, 440, 'Dark beads', 's') + tx(310, 440, 'Pale beads', 's')
body += grid(440, 130, [100, 100, 100], ['', 'Dark', 'Pale'], 3, None, 56, '#f6e2a8')
body += tx(490, 230, 'Start', 's') + tx(490, 286, 'Left', 's') + tx(490, 342, 'Share', 's')
put(U, 'setup.a3.2', body)

# ============ 21. banana cut across ============
U = 'sci.evolution.population-change.L5'
body = table(470)
pent = lambda r: ' '.join(f'{400 + r * math.cos(math.radians(-90 + 72 * i)):.0f},{300 + r * math.sin(math.radians(-90 + 72 * i)):.0f}' for i in range(5))
body += f'<polygon points="{pent(150)}" fill="{INK}" stroke="{INK}" stroke-width="78" stroke-linejoin="round"/><polygon points="{pent(150)}" fill="#f6c744" stroke="#f6c744" stroke-width="66" stroke-linejoin="round"/>'
body += f'<polygon points="{pent(128)}" fill="#fbf1c9" stroke="#fbf1c9" stroke-width="30" stroke-linejoin="round"/>'
rs = random.Random(6)
for ang in (-90 + 36, -90 + 36 + 120, -90 + 36 + 240):
    a = math.radians(ang)
    for _ in range(3):
        px = 400 + 32 * math.cos(a) + rs.uniform(-10, 10); py = 300 + 32 * math.sin(a) + rs.uniform(-10, 10); body += C(f'{px:.0f}', f'{py:.0f}', 3.5, '#3b2f2f', 0)
body += tx(400, 80, 'A banana cut across', 't') + tx(400, 530, 'only tiny dark specks where seeds would be', 's') + tx(400, 566, 'the bananas we eat have no big seeds', 's')
put(U, 'spot.2', body)

# ============ 22. idli batter and curd ============
U = 'sci.evolution.story-of-life.L4'
body = table(450)
body += P([(150, 190), (390, 190), (370, 450), (170, 450)], '#d3d9e0', 5) + E(270, 190, 120, 22, '#e9edf2', 5)
body += E(270, 172, 112, 28, '#fbf7ea', 4) + ''.join(C(f'{270 + 80 * math.cos(a) * r:.0f}', f'{168 + 14 * math.sin(a) * r:.0f}', s, 'none', 2.5) for a, r, s in ((0.3, .9, 8), (1.4, .5, 6), (2.4, .8, 9), (3.5, .6, 7), (4.4, .85, 6), (5.4, .4, 8), (0.9, .2, 5), (5.9, .85, 5)))
body += D('M156,175 q-14,-12 4,-20 q14,-10 18,6', 'none', 4) + D('M384,175 q14,-12 -4,-20 q-14,-10 -18,6', 'none', 4)
body += D('M510,330 L690,330 C690,410 640,450 600,450 C560,450 510,410 510,330Z', W, 5) + E(600, 330, 90, 16, '#fffdf5', 5) + tx(600, 497, 'Curd', 's')
body += tx(270, 497, 'Batter, risen', 's') + tx(400, 90, 'Risen idli batter, full of bubbles', 't')
put(U, 'spot.0', body)

# ============ 23. cups A and B in cupboard ============
U = 'sci.evolution.story-of-life.L4'
body = R(60, 40, 680, 520, '#b9824a', 12) + R(95, 75, 610, 450, '#2b2538', 6) + R(95, 430, 610, 18, WOOD, 3)
for cx, name in ((260, 'A'), (540, 'B')):
    body += f'<g transform="translate(0 100)">' + R(cx - 55, 225, 110, 105, '#dff1fb', 10, 4, 'fill-opacity=".9"') + D(f'M{cx - 70},230 Q{cx},190 {cx + 70},230 L{cx + 62},262 Q{cx},240 {cx - 62},262Z', '#f6c744', 4)
    body += R(cx - 18, 280, 36, 40, W, 6, 3) + tx(cx, 313, name, 't') + '</g>'
body += tx(400, 140, 'inside the closed cupboard', 't', 'middle').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b2538"') + tx(400, 590, 'Two cups, each covered with a cloth', 's')
put(U, 'setup.p1.1', body)

# ============ 24. ice cream tub ============
U = 'sci.food.food-safety.L5'
body = table(500)
body += P([(170, 220), (630, 220), (590, 480), (210, 480)], '#e8593b', 5) + R(180, 195, 440, 36, '#d94a2d', 8, 5) + E(400, 215, 220, 36, '#fbe3c4', 5)
rc = random.Random(9)
for i in range(46):
    x = 250 + rc.uniform(0, 300); y = 205 + rc.uniform(0, 22); s = rc.uniform(6, 13)
    body += P([(x, y - s * .5), (x + s, y), (x + s * .4, y + s * .6), (x - s * .8, y + s * .3)], '#e6f5fd', 2.5)
body += E(400, 360, 0, 0, 'none', 0) + tx(400, 420, 'ice cream', 't')
body += tx(400, 130, 'A rough layer of ice crystals on top', 't') + tx(400, 560, 'an open tub', 's')
put(U, 'spot.7', body)

# ============ 25. whey cloth bundle ============
U = 'sci.food.nutrients.L3'
body = R(0, 0, 800, 600, '#e9f3fb', 0, 0) + R(0, 480, 800, 120, TABLE, 0, 0) + Ln(0, 480, 800, 480, 5)
body += R(250, 60, 120, 40, '#a8b4c0', 6) + R(290, 90, 40, 70, '#a8b4c0', 6) + R(300, 150, 20, 14, '#8c93a6', 3)
body += Ln(310, 164, 310, 220, 4, INK, 'stroke-dasharray="4 8"') + Ln(310, 164, 310, 168, 8)
body += D('M295,170 q15,12 30,0 L318,200 L302,200Z', W, 4)
body += P([(285, 210), (335, 210), (375, 250), (330, 360), (290, 360), (245, 250)], '#f4efe0', 5) + D('M285,210 q25,16 50,0', 'none', 4)
for i in range(4): body += D(f'M{265 + i * 28},230 q6,60 {-6 + i * 3},120', 'none', 2, 'stroke="#c9c2ae"')
for y in (385, 430): body += D(f'M310,{y} q-10,14 0,22 q10,-8 0,-22Z', '#f4f4e8', 3)
body += E(310, 470, 90, 18, '#e0e4ea', 0).replace('cy="470"', 'cy="560"') if False else ''
body += P([(220, 470), (400, 470), (375, 540), (245, 540)], '#c9d6df', 5) + E(310, 470, 90, 14, '#f8f6e8', 5)
body += tx(520, 280, 'Cloth bundle of curd', 's') + tx(520, 312, 'hanging from the tap', 's') + tx(600, 530, 'Pale whey drips into a bowl', 's')
put(U, 'spot.1', body)

# ============ 26. book on table with equal arrows ============
U = 'sci.forces.balanced-forces.L4'
body = table(340) + R(250, 296, 300, 44, '#4aa3df', 4) + R(256, 302, 288, 32, '#fff6e0', 3, 0) + R(250, 296, 24, 44, '#2f7bb0', 4)
body += arrow(400, 150, 400, 284, RED, 10) + arrow(400, 484, 400, 352, GREEN, 10)
body += tx(430, 225, 'Book pulled down', 's', 'start') + tx(430, 430, 'Table pushes up', 's', 'start')
body += tx(400, 80, 'Two arrows, the same length', 't')
put(U, 'setup.a1.1', body)

# ============ 27. reel on pencil across book stacks ============
U = 'sci.forces.everyday-forces.L4'
body = table(440)
for x in (110, 570):
    for i, c in enumerate(('#8a4fb3', '#4aa3df', '#e8593b', '#5fae4a')[:3]): body += R(x, 440 - 38 * (i + 1), 130, 38, c, 3)
py = 440 - 38 * 3 - 4 - 4
body += R(150, py - 6, 540, 14, '#f2c230', 4) + P([(150, py - 6), (150, py + 8), (126, py + 1)], '#f0c9a0', 3) + R(690, py - 6, 20, 14, '#e8809a', 3)
body += R(380, py - 10 - 70, 90, 12, '#e8593b', 4) + R(380, py - 10 + 20, 90, 12, '#e8593b', 4).replace(f'y="{py + 10}"', f'y="{py + 10 - 6}"') if False else ''
body += R(350, py - 66, 80, 14, '#e8593b', 4) + R(350, py + 8, 80, 14, '#e8593b', 4)
body += R(366, py - 52, 48, 60, '#d9b77a', 0, 4) + ''.join(Ln(366, py - 46 + i * 9, 414, py - 40 + i * 9, 2.5, '#8a5a2b') for i in range(6))
body += tx(390, py - 90, 'Thread reel', 's') + tx(560, py - 40, 'Pencil', 's') + tx(400, 540, 'A reel on a pencil, across two stacks of books', 's')
put(U, 'setup.a2.0', body)

# ============ 28. two bands and a ruler ============
U = 'sci.forces.normal-force.L4'
body = table(300)
def band(x0, x1, y):
    return (f'<path d="M{x0},{y} C{x0 + 20},{y - 24} {x1 - 20},{y - 24} {x1},{y}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{x0},{y} C{x0 + 20},{y + 24} {x1 - 20},{y + 24} {x1},{y}" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>')
body += band(70, 330, 190) + band(330, 590, 190) + C(70, 190, 10, '#8c93a6') + C(330, 190, 10, '#8c93a6') + C(590, 190, 10, '#8c93a6')
body += R(60, 340, 580, 56, '#f2e3a8', 4)
for k in range(0, 29): body += Ln(70 + k * 20, 340, 70 + k * 20, 340 + (26 if k % 5 == 0 else 14), 2.5)
for k in range(0, 29, 5): body += tx(70 + k * 20, 428, str(k), 's')
body += Ln(70, 205, 70, 340, 2.5, INK, 'stroke-dasharray="6 6"') + Ln(330, 205, 330, 340, 2.5, INK, 'stroke-dasharray="6 6"') + Ln(590, 205, 590, 340, 2.5, INK, 'stroke-dasharray="6 6"')
body += tx(200, 120, 'Band 1', 's') + tx(460, 120, 'Band 2', 's') + tx(400, 520, 'Both stretched to the same length', 't')
put(U, 'setup.a1.1', body)

# ============ 29. orbit card wall ============
U = 'sci.gravity.orbits.L5'
body = R(0, 0, 800, 600, TABLE, 0, 0)
cx, cy, r = 400, 310, 190
a0, a1 = math.radians(-60), math.radians(210)
x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
body += f'<path d="M{x1:.0f},{y1:.0f} A{r},{r} 0 1 0 {x0:.0f},{y0:.0f}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="butt"/><path d="M{x1:.0f},{y1:.0f} A{r},{r} 0 1 0 {x0:.0f},{y0:.0f}" fill="none" stroke="#d9b77a" stroke-width="22" stroke-linecap="butt"/>'
for deg in (200, 100, 10, -40):
    a = math.radians(deg); body += R(cx + r * math.cos(a) - 14, cy + r * math.sin(a) - 8, 28, 16, '#e9e6d0', 2, 3, f'transform="rotate({deg + 90} {cx + r * math.cos(a):.0f} {cy + r * math.sin(a):.0f})" fill-opacity=".85"')
rr = r - 36
mx, my = cx + rr * math.cos(math.radians(200)), cy + rr * math.sin(math.radians(200))
body += C(f'{mx:.0f}', f'{my:.0f}', 18, '#4aa3df', 4) + C(f'{mx - 5:.0f}', f'{my - 6:.0f}', 5, W, 0)
body += arrow(mx + 8, my - 30, mx + 60, my - 70, RED, 7)
gx, gy = (x0 + x1) / 2 + 40, (y0 + y1) / 2 - 20
body += tx(cx, 575, 'Top view: the marble rolls fast along the inside of the card wall', 's') + tx(560, 100, 'the gap', 't') + arrow(590, 112, 604, 150, INK, 4)
body += tx(cx, 60, '', 's')
put(U, 'setup.a3.2', body)

# ============ 30. kitchen shelf ============
U = 'sci.health.diseases-of-modern-living.L5'
body = R(0, 0, 800, 600, '#f3e6c4', 0, 0) + R(60, 380, 680, 26, WOOD, 4) + R(110, 406, 20, 50, '#8a5a2b', 3) + R(670, 406, 20, 50, '#8a5a2b', 3)
body += R(60, 150, 680, 26, WOOD, 4)
def jar(x, y, w, h, f, lid):
    return R(x - w / 2, y - h, w, h, f, 10) + R(x - w / 2 - 3, y - h - 14, w + 6, 16, lid, 5) + R(x - w / 2 + 8, y - h * .65, w - 16, h * .3, W, 4, 3)
body += jar(140, 380, 80, 120, '#e8d0a0', '#e8593b') + jar(240, 380, 70, 100, '#f2e6c8', '#4aa3df') + jar(330, 380, 80, 130, '#dfa56a', '#8c93a6')
body += D('M420,380 L420,350 C420,320 500,320 500,350 L500,380Z', '#c9d6df', 5) + D('M520,380 L520,340 C520,300 620,300 620,340 L620,380Z', '#f2a516', 5)
body += E(670, 366, 56, 14, W, 4) + E(670, 352, 56, 14, '#9ad07a', 4) + E(670, 338, 56, 14, W, 4)
body += jar(150, 150, 80, 100, '#d9b77a', '#8a4fb3') + jar(260, 150, 60, 80, '#f2c0a0', '#f6c744') + D('M360,150 L360,115 C360,85 450,85 450,115 L450,150Z', '#e8809a', 5) + jar(520, 150, 90, 110, '#f6e8b0', '#5fae4a')
body += tx(400, 560, 'My kitchen shelf, as it is now', 't')
put(U, 'setup.ch2.0', body)

# ============ 31. lift buttons ============
U = 'sci.health.feelings-and-wellbeing.L5'
body = R(190, 40, 420, 530, '#c9d1da', 20, 5) + R(220, 70, 360, 70, '#1f2440', 10)
body += tx(400, 118, '3', 't').replace('class="t"', 'class="t" style="fill:#ff6a4a;stroke:#1f2440;font-size:44px"')
BR = {1: (1,), 2: (1, 2), 3: (1, 4), 4: (1, 4, 5), 5: (1, 5), 6: (1, 2, 4)}
dp = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2)}
for n in range(1, 7):
    row, col = divmod(n - 1, 2) ; bx = 270 + col * 190; by = 200 + row * 110
    body += C(bx, by, 32, '#f6f2e8', 5) + tx(bx, by + 12, str(n), 't')
    ox = bx + 48
    for d in range(1, 7):
        cc, rr_ = (0, d - 1) if d <= 3 else (1, d - 4)
        on = d in BR[n]
        body += C(ox + cc * 18, by - 18 + rr_ * 18, 5.5, INK if on else '#aab2bd', 0 if not on else 1.5)
body += tx(400, 600 - 8, '', 's')
put(U, 'spot.2', body)

# ============ 32. medicine shelf ============
U = 'sci.health.medicines-and-poisons.L4'
body = R(40, 60, 720, 500, '#f3e6c4', 8) + R(40, 290, 720, 22, WOOD, 3) + R(40, 538, 720, 22, WOOD, 3)
def bottle(x, y, w, h, f, cap, kind):
    s = R(x - w / 2, y - h, w, h, f, 10) + R(x - w / 4, y - h - 24, w / 2, 26, cap, 5) + R(x - w / 2 + 6, y - h * .72, w - 12, h * .5, W, 4, 3)
    ty = y - h * .72 + (h * .5) / 2
    s += P([(x, ty - 20), (x + 20, ty + 14), (x - 20, ty + 14)], YEL, 3) + tx(x, ty + 12, '!', 's')
    return s
for i, (f, c) in enumerate((('#b9824a', '#e8593b'), ('#4aa3df', '#fff6e0'), ('#5fae4a', '#1f2440'), ('#f28c28', '#8a4fb3'), ('#b9824a', '#f6c744'))):
    body += bottle(120 + i * 140, 290, 80, 120 + (i % 2) * 20, f, c, 0)
    body += bottle(120 + i * 140, 538, 80, 140 - (i % 3) * 20, ['#4aa3df', '#f28c28', '#b9824a', '#5fae4a', '#8a4fb3'][i], '#fff6e0', 0)
body += tx(400, 40, 'Each bottle has a small warning picture', 't') if False else ''
put(U, 'spot.2', body)

# ============ 33. spoon standing in sambar ============
U = 'sci.health.safe-at-home.L2'
body = table(520)
body += P([(180, 260), (620, 260), (590, 500), (210, 500)], '#c9d1da', 5) + R(160, 246, 480, 28, '#d9dfe6', 8) + R(116, 270, 44, 16, '#8c93a6', 5) + R(640, 270, 44, 16, '#8c93a6', 5)
body += E(400, 262, 220, 22, '#d26a1e', 4) + ''.join(E(f'{x}', f'{y}', 12, 6, c, 2) for x, y, c in ((300, 262, '#5fae4a'), (360, 270, '#e8a07a'), (480, 258, '#f6c744'), (520, 268, '#8a4fb3'), (420, 266, '#5fae4a')))
body += P([(412, 262), (426, 262), (440, 118), (432, 108), (416, 108)], '#e6ebf0', 4) + E(434, 76, 18, 30, '#e6ebf0', 4, 'transform="rotate(14 434 76)"')
body += tx(490, 110, 'Spoon handle above the rim', 's', 'start') + arrow(560, 124, 450, 190, INK, 4) + tx(400, 560, 'A steel spoon standing in a pot of sambar', 's')
put(U, 'spot.0', body)

# ============ 34. streetlight dusk ============
U = 'sci.how-we-know.asking-questions.L4'
body = '<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a7390"/><stop offset="1" stop-color="#c9b3a0"/></linearGradient></defs><rect width="800" height="600" fill="url(#dk)"/>'
for x, w, h in ((20, 120, 240), (150, 90, 180), (250, 130, 280), (560, 100, 200), (670, 120, 260), (460, 90, 150)):
    body += R(x, 480 - h, w, h, '#3a4062', 0, 4)
    for wx in range(x + 14, x + w - 20, 30):
        for wy in range(480 - h + 16, 460, 44): body += R(wx, wy, 14, 20, '#f6d56a' if (wx + wy) % 3 == 0 else '#4d5578', 2, 2)
body += R(0, 480, 800, 120, '#4a4a58', 0, 5) + ''.join(R(30 + i * 130, 540, 70, 10, '#e6e0cc', 3, 0) for i in range(6))
body += R(413, 130, 14, 350, '#2b2f46', 3, 3) + D('M420,140 q0,-30 55,-22', 'none', 10, 'stroke="#2b2f46"') + R(458, 112, 50, 16, '#2b2f46', 6, 3)
body += C(483, 142, 64, '#f6d56a', 0, 'opacity=".25"') + C(483, 142, 38, '#f6d56a', 0, 'opacity=".35"') + R(468, 128, 30, 12, '#fff3b0', 5, 3)
body += tx(400, 580, '', 's')
put(U, 'spot.3', body)

# ============ 35. kitchen window and cooker ============
U = 'sci.how-we-know.asking-questions.L4'
body = R(0, 0, 800, 600, '#f3e6c4', 0, 0) + R(40, 70, 360, 320, '#cfe7f4', 8) + Ln(220, 70, 220, 390, 6) + R(30, 390, 380, 20, WOOD, 4)
rd = random.Random(12)
for i in range(46):
    x = 55 + rd.uniform(0, 330); y = 85 + rd.uniform(0, 290); s = rd.uniform(3, 6)
    body += E(f'{x:.0f}', f'{y:.0f}', s, s * 1.3, '#f6fbff', 1.8, 'fill-opacity=".9"')
body += R(450, 380, 310, 190, '#c9d1da', 12) + R(470, 345, 270, 36, '#8c93a6', 6)
for x in (520, 690): body += C(x, 396, 18, '#2b2f46', 3) if False else ''
body += R(470, 345, 270, 36, '#a9b1bd', 6) + E(560, 345, 42, 8, '#2b2f46', 3) + E(660, 345, 42, 8, '#2b2f46', 3)
body += R(520, 410, 42, 30, '#aab2bd', 6) + C(720, 450, 12, '#2b2f46', 2) + C(680, 450, 12, '#2b2f46', 2)
body += R(512, 255, 96, 92, '#d9dfe6', 8) + R(504, 240, 112, 20, '#aab2bd', 6) + R(560, 222, 22, 20, '#2b2f46', 4) + R(490, 275, 24, 16, '#2b2f46', 4) + R(606, 275, 24, 16, '#2b2f46', 4)
for i in range(3): body += D(f'M{545 + i * 18},215 q-12,-22 4,-40 q14,-20 -2,-40', 'none', 4, 'stroke="#aab2bd"')
body += tx(220, 450, 'Tiny drops on the window glass', 't') + tx(220, 490, 'and a cooker on the stove', 's')
put(U, 'spot.8', body)

# ============ 36. paper strip with year marks ============
U = 'sci.ecology.populations.L4'
body = R(40, 220, 720, 130, '#f2e3a8', 6)
for k in range(0, 25):
    x = 80 + k * 27.5; body += Ln(f'{x:.1f}', 220, f'{x:.1f}', 220 + (50 if k % 4 == 0 else 28), 3)
    if k % 4 == 0: body += tx(f'{x:.0f}', 320, str(1900 + 5 * k), 's').replace('class="s"', 'class="s" style="font-size:19px"')
body += tx(400, 140, 'A paper strip: 1 centimetre for every 5 years', 't') + tx(400, 440, 'a mark every centimetre, from 1900 to 2020', 's')
put(U, 'setup.a3.0', body)

# ============ 37. cards and beans ============
U = 'sci.ecology.how-ecosystems-change.L5'
body = table(330)
rn = random.Random(11)
for i in range(12): body += cardrect(230 + rn.uniform(-26, 26), 440 - i * 4 + rn.uniform(-6, 6), 190, 130, rn.uniform(-12, 12), False, '#fff6e0') if False else cardrect(230 + rn.uniform(-26, 26), 440 - i * 4 + rn.uniform(-6, 6), 190, 130, rn.uniform(-12, 12), False)
body += tx(230, 540, '12 plan cards', 's')
body += P([(520, 400), (700, 400), (670, 500), (550, 500)], '#c9a36a', 5) + E(610, 400, 90, 16, '#8a5a2b', 4)
for _ in range(30):
    bx = 540 + rn.uniform(0, 140); by = 396 + rn.uniform(-6, 6); body += E(f'{bx:.0f}', f'{by:.0f}', 8, 5, '#e9dca8', 2, f'transform="rotate({rn.randint(0, 180)} {bx:.0f} {by:.0f})"')
body += tx(610, 540, 'Bowl of beans', 's') + tx(400, 120, 'Plan cards in a pile, beans beside them', 't')
put(U, 'setup.g2.0', body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
