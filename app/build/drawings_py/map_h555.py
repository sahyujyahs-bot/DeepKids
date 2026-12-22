"""Code-drawn set-up and 'spot it' pictures (batch h555): objects, tools, set-ups, tables and plans (no people, no animals).
python3 app/build/drawings_py/map_h555.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK, el, circ, dot, line, poly, g

W, CREAM = '#ffffff', '#fff6e0'
RED, ORG, YEL, GRN, BLU, PUR = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
WATER, GLASS, STEEL, WOOD, PAPER, GREY = '#bfe3f5', '#e6f4fb', '#c9ced6', '#b98a55', '#fffdf5', '#d6d3c8'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, rx=0, sw=None, extra=''):
    st = f' style="stroke-width:{sw}"' if sw else ''
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"{st} {extra}/>'
def path(d, f='none', sw=None, extra=''):
    st = f' style="stroke-width:{sw}"' if sw else ''
    return f'<path class="o" d="{d}" fill="{f}"{st} {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=4, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 10 + w
    p = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s, sub=None): return T(400, 48, s, 't') + (T(400, 80, sub, 's') if sub else '')
def tumbler(x, y, w, h, water=None, fill=GLASS, taper=10):
    d = f'M{x},{y} L{x + taper},{y + h} L{x + w - taper},{y + h} L{x + w},{y}'
    b = ''
    if water:
        wy = y + h * (1 - water); xl = x + taper * (1 - water) if False else x + taper * (wy - y) / h; xr = x + w - taper * (wy - y) / h
        b += f'<polygon points="{xl:.1f},{wy:.1f} {xr:.1f},{wy:.1f} {x + w - taper},{y + h} {x + taper},{y + h}" fill="{WATER}"/>'
    return b, path(d, 'none')
def cube(x, y, s, f, tilt=0):
    return f'<g transform="rotate({tilt} {x + s / 2} {y + s / 2})">' + rect(x, y, s, s, f, 3, 3) + f'<polygon points="{x},{y} {x + s * .3},{y - s * .25} {x + s * 1.3},{y - s * .25} {x + s},{y}" class="o" fill="{f}" style="stroke-width:3;filter:brightness(1.08)"/>' + '</g>'
def table(x, y, cw, rh, rows, head=None, hf='#ffe9a8', cls='s'):
    b = ''
    cols = len(cw)
    allrows = ([head] if head else []) + rows
    yy = y
    for ri, r in enumerate(allrows):
        xx = x
        for ci, cell in enumerate(r):
            b += rect(xx, yy, cw[ci], rh, hf if head and ri == 0 else PAPER, 0, 3) + T(xx + cw[ci] / 2, yy + rh / 2 + 7, cell, cls)
            xx += cw[ci]
        yy += rh
    return b

# ---------- phone seeing the remote's infra-red ----------
def remote(x, y, s=1.0, rot=0):
    b = rect(-34, -150, 68, 300, '#3a3f55', 14) + circ(0, -126, 8, '#555b78')
    for i in range(3):
        for j in range(3): b += circ(-18 + 18 * j, -80 + 30 * i, 8, '#c9ced6')
    b += rect(-20, 20, 40, 18, RED, 6, 3) + rect(-20, 55, 40, 14, '#c9ced6', 6, 3) + rect(-20, 80, 40, 14, '#c9ced6', 6, 3)
    return g(b, x, y, s, rot)
def phone_remote(glow):
    b = rect(130, 100, 320, 460, '#2b2f45', 34) + rect(150, 135, 280, 390, '#10131f', 8)
    b += circ(290, 118, 6, '#555b78')
    # remote seen on screen (top of remote, dim)
    b += g(rect(-34, -40, 68, 200, '#2c3040', 14, 3) + circ(0, 50, 6, '#3b4056') + circ(0, 80, 6, '#3b4056'), 290, 330, 1.3, -18)
    gx, gy = 290 + 0 * 1.3 - 1.3 * 0, 330 - 52
    # tip of the remote on screen: rotate (0,-40)*1.3 by -18deg
    a = math.radians(-18); tx = 290 + (0 * math.cos(a) - (-40 * 1.3) * math.sin(a)); ty = 330 + (0 * math.sin(a) + (-40 * 1.3) * math.cos(a))
    if glow:
        for r, op in ((60, .18), (42, .3), (26, .55)): b += f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="{r}" fill="#d9b8ff" opacity="{op}"/>'
        b += f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="12" fill="#fff"/>'
        for k in range(8):
            a2 = k * math.pi / 4; b += ln(tx + 28 * math.cos(a2), ty + 28 * math.sin(a2), tx + 50 * math.cos(a2), ty + 50 * math.sin(a2), '#e6d0ff', 4)
    else:
        b += f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="16" fill="#a56cf0" opacity=".5"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="9" fill="#c79bff"/>'
    b += remote(640, 230, .5, 0) + T(640, 420, 'TV remote,', 's') + T(640, 450, 'button pressed', 's')
    b += T(640, 510, 'Phone screen:', 's') + T(640, 540, 'glow at the tip' if glow else 'blinking dot at the tip', 's') + arr(560, 495, 440, 300, INK, 5)
    return b
put('sci.senses.more-senses.L5', 'spot.1', phone_remote(False) + title('A blinking dot, seen by the phone'))
put('sci.what-is-real.perception-and-reality.L4', 'setup.a2.1', phone_remote(True) + title('A purple-white glow on the screen'))

# ---------- apple and potato cubes ----------
body = f'<ellipse class="o" cx="400" cy="360" rx="290" ry="150" fill="{W}"/><ellipse cx="400" cy="360" rx="225" ry="108" fill="none" stroke="{GREY}" stroke-width="4"/>'
import random
rn = random.Random(4)
spots = []
for _ in range(4000):
    if len(spots) >= 18: break
    x, y = rn.uniform(210, 570), rn.uniform(285, 405)
    if ((x - 400) / 215) ** 2 + ((y - 360) / 100) ** 2 < 1 and all(abs(x - a) > 56 or abs(y - b) > 40 for a, b in spots): spots.append((x, y))
for i, (x, y) in enumerate(sorted(spots, key=lambda p: p[1])):
    body += cube(x - 18, y - 16, 34, '#f4ecc4' if i % 2 else '#f2f0dc', rn.uniform(-14, 14))
body += T(400, 175, 'Cubes of apple and cubes of potato, mixed up', 's') + T(400, 560, 'Same size, same pale colour: cut and mixed by a helper', 's')
put('sci.senses.perception.L5', 'setup.a4.0', body + title('Mixed cubes on a plate'))

# ---------- half Moon ----------
cx, cy, R = 400, 330, 220
body = f'<clipPath id="hm"><path d="M{cx},{cy - R} A{R},{R} 0 0 1 {cx},{cy + R}Z"/></clipPath>'
body += circ(cx, cy, R, '#2b3355').replace('class="o"', 'class="o" style="stroke-dasharray:6 10"') if False else ''
body += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#242c52" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9"/>'
body += f'<g clip-path="url(#hm)"><circle cx="{cx}" cy="{cy}" r="{R}" fill="#f1ecd9"/>'
for x, y, rx, ry, rot in ((470, 250, 55, 38, 20), (520, 330, 40, 52, -10), (430, 400, 52, 32, 30), (505, 440, 30, 20, 0), (560, 270, 22, 30, 0)):
    body += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#a9a79c" transform="rotate({rot} {x} {y})"/>'
for x, y, r in ((455, 330, 14), (550, 390, 12), (415, 245, 10), (570, 330, 10), (495, 395, 9), (440, 460, 11)):
    body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2dccb" stroke="#8d8a7e" stroke-width="3"/>'
body += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="4" clip-path="url(#hm)"/></g>'
body += path(f'M{cx},{cy - R} A{R},{R} 0 0 1 {cx},{cy + R}', 'none')
body += T(640, 250, 'dark patches:', 's', 'start') + T(640, 278, 'smooth plains', 's', 'start') + arr(638, 285, 560, 320, INK, 4)
body += T(640, 420, 'round craters:', 's', 'start') + T(640, 448, 'bright, rough', 's', 'start') + arr(638, 440, 580, 395, INK, 4)
put('sci.sky.birth-of-solar-system.L4', 'spot.4', body + title('The half Moon after sunset'))

# ---------- squared paper 1, 2, 4 ----------
def grid(x, y, n, s=48):
    b = ''
    for i in range(n): b += rect(x + i * s, y, s, s, '#ffd8a8', 0, 3)
    return b
body = rect(40, 160, 720, 300, PAPER, 6) + ''.join(ln(60 + i * 24, 175, 60 + i * 24, 445, '#cfe3f5', 2) for i in range(29)) + ''.join(ln(55, 190 + i * 24, 745, 190 + i * 24, '#cfe3f5', 2) for i in range(11))
body += rect(70, 260, 48, 48, '#ffd8a8', 0, 3) + T(94, 340, '1', 't') + rect(250, 260, 96, 48, '#ffd8a8', 0, 3) + ln(298, 260, 298, 308, INK, 3) + T(298, 340, '2', 't')
body += rect(480, 260, 192, 48, '#ffd8a8', 0, 3) + ''.join(ln(528 + 48 * i, 260, 528 + 48 * i, 308, INK, 3) for i in range(3)) + T(576, 340, '4', 't')
body += T(400, 420, 'squares of the same size, side by side', 's') + T(400, 540, 'The same light covers 1, then 2, then 4 squares: it spreads thinner.', 's')
put('sci.sky.other-worlds.L4', 'setup.a2.2', body + title('A strip of squares: 1, 2, 4'))

# ---------- magnet field arrows ----------
body = rect(70, 100, 660, 450, PAPER, 8)
mx, my = 400, 325
for ang in range(0, 360, 30):
    for rad in (110, 190):
        a = math.radians(ang); px, py = mx + rad * math.cos(a) * 1.35, my - rad * math.sin(a) * 0.95
        rx, ry = px - mx, -(py - my)  # up positive
        r = math.hypot(rx, ry); rhx, rhy = rx / r, ry / r
        bx, by = 3 * rhx * rhx - 1, 3 * rhx * rhy  # dipole with m along +x (north on right)
        L = math.hypot(bx, by); bx, by = bx / L, by / L
        body += arr(px - 17 * bx, py + 17 * by, px + 17 * bx, py - 17 * by, '#3b4a7a', 4)
body += rect(310, 300, 90, 50, '#4aa3df', 4) + rect(400, 300, 90, 50, RED, 4) + T(355, 334, 'S', 't') + T(445, 334, 'N', 't')
body += T(400, 590, 'One arrow for each place the compass needle was marked', 's')
put('sci.sky.other-worlds.L5', 'setup.a3.1', body + title('Small arrows in a ring round the magnet'))

# ---------- the same dots, two pictures ----------
dots = [(70, 130), (190, 90), (300, 160), (120, 240), (250, 270), (330, 360), (90, 380), (210, 430), (60, 300)]
body = rect(30, 120, 350, 440, PAPER, 8) + rect(420, 120, 350, 440, PAPER, 8)
def L(ox, order): return ''.join(ln(ox + dots[a][0], 130 + dots[a][1] - 90 + 40, ox + dots[b][0], 130 + dots[b][1] - 90 + 40, '#3b4a7a', 4) for a, b in zip(order, order[1:]))
body += L(30, [0, 1, 2, 4, 3, 0]) + L(30, [4, 5, 7, 6, 8, 3]) + L(420, [0, 3, 8, 6, 7, 5, 4, 2, 1])
for ox in (30, 420):
    for x, y in dots: body += dot(ox + x, y + 80, 9, ORG).replace('<circle', '<circle stroke="#1f2440" stroke-width="3"')
body += T(205, 540, 'My joining', 's') + T(595, 540, 'Your joining', 's')
put('sci.sky.stars-and-galaxies.L4', 'setup.a1.2', body + title('Same dots, different pictures'))

# ---------- mango pickle jars in the sun ----------
def jar(x, y, w=130, h=190, lid='#d94a3b'):
    b = path(f'M{x - w / 2 + 12},{y - h} L{x - w / 2},{y - h + 40} L{x - w / 2},{y - 12} Q{x - w / 2},{y} {x - w / 2 + 14},{y} L{x + w / 2 - 14},{y} Q{x + w / 2},{y} {x + w / 2},{y - 12} L{x + w / 2},{y - h + 40} L{x + w / 2 - 12},{y - h}Z', '#fdecc4')
    b += path(f'M{x - w / 2 + 3},{y - h + 62} L{x - w / 2 + 3},{y - 14} Q{x - w / 2 + 3},{y - 3} {x - w / 2 + 16},{y - 3} L{x + w / 2 - 16},{y - 3} Q{x + w / 2 - 3},{y - 3} {x + w / 2 - 3},{y - 14} L{x + w / 2 - 3},{y - h + 62}Z', '#e8982a', 0, 'style="stroke:none"')
    for i, (dx, dy) in enumerate(((-30, -40), (10, -60), (30, -25), (-15, -90), (25, -105), (-35, -130), (0, -30))):
        b += f'<polygon points="{x + dx - 14},{y + dy - 8} {x + dx + 14},{y + dy - 12} {x + dx + 16},{y + dy + 10} {x + dx - 10},{y + dy + 12}" fill="#f5c04a" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    b += rect(x - w / 2 + 4, y - h - 22, w - 8, 26, lid, 6, 4)
    return b
body = f'<rect x="0" y="470" width="800" height="130" fill="#d9c9a5"/>' + ''.join(ln(0, 470 + 45 * i, 800, 470 + 45 * i, '#c4b38d', 3) for i in range(3)) + ''.join(ln(80 * i, 470, 80 * i - 20, 600, '#c4b38d', 3) for i in range(11))
body += ln(0, 470, 800, 470, INK, 4) + sun_at_(0) if False else ''
body += f'<circle cx="640" cy="150" r="48" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>' + ''.join(f'<line x1="{640 + math.cos(a) * 62:.0f}" y1="{150 + math.sin(a) * 62:.0f}" x2="{640 + math.cos(a) * 84:.0f}" y2="{150 + math.sin(a) * 84:.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
body += ln(0, 470, 800, 470, INK, 4) + jar(240, 540, 140, 230) + jar(430, 540, 120, 190, '#3f8a3a') + jar(580, 540, 100, 150)
body += T(300, 140, 'Strong Sun on the terrace', 's') + T(400, 585, 'Glass jars of mango pickle, ripening slowly in the sun', 's')
put('sci.sky.the-sun.L3', 'spot.4', body + title('Pickle cooked slowly by the Sun'))

# ---------- torch on books, pencil shadow ----------
body = rect(40, 450, 720, 40, '#e9d9b0', 0, 4) + rect(70, 420, 90, 30, '#5b8fd9', 3) + rect(80, 390, 80, 30, '#e8793b', 3) + rect(60, 360, 100, 30, '#5fae4a', 3)
body += g(rect(-60, -16, 120, 32, '#3a3f55', 10) + rect(60, -22, 30, 44, '#c9ced6', 6, 3) + circ(-30, 0, 5, '#f6c744'), 120, 335, 1, 6)
for a in (-8, 6, 18): body += ln(235, 350 + a * 1.5, 440, 355 + a * 1.2, '#ffd84a', 5, '10 10')
body += rect(445, 360, 22, 90, '#f6c744', 3, 4) + f'<polygon points="445,360 467,360 456,338" fill="#f1d3a0" class="o" style="stroke-width:3"/>'
body += f'<polygon points="467,450 467,440 690,446 690,450" fill="#6d7390" stroke="none"/>'
body += T(300, 270, 'Torch = the Sun', 's') + T(560, 420, 'Pencil', 's') + T(620, 520, 'Shadow on the paper', 's') + T(400, 575, 'Stack of books', 's') if False else ''
body += T(160, 300, 'Torch (the Sun)', 's') + T(456, 320, 'Pencil', 's') + T(600, 515, 'its shadow', 's') + arr(600, 490, 600, 458, INK, 4) + T(110, 520, 'books', 's')
put('sci.sky.the-sun.L5', 'setup.a2.3', body + title('A torch as the Sun on a cloudy day'))

# ---------- ceiling fan from below ----------
body = rect(60, 100, 680, 460, '#efe6cf', 10, 3)
cx, cy = 400, 330
for k in range(3):
    a = k * 120 - 90
    body += f'<g transform="rotate({a} {cx} {cy})"><path class="o" d="M{cx + 40},{cy - 26} L{cx + 190},{cy - 40} Q{cx + 215},{cy - 36} {cx + 215},{cy} Q{cx + 215},{cy + 36} {cx + 190},{cy + 40} L{cx + 40},{cy + 26}Z" fill="#c9a874"/>'
    body += f'<circle class="o" cx="{cx + 55}" cy="{cy}" r="7" fill="#8a6a3a" style="stroke-width:3"/></g>'
body += circ(cx, cy, 52, '#e8dfc8') + circ(cx, cy, 24, '#c9ced6')
# sticker on the blade pointing right (k=1: angle 30 deg -> use blade at -90+120=30)
a = math.radians(30)
body += circ(cx + 150 * math.cos(a), cy + 150 * math.sin(a), 15, RED)
body += T(660, 520, 'red sticker', 's', 'end') + arr(570, 497, cx + 150 * math.cos(a) + 12, cy + 150 * math.sin(a) + 10, INK, 4)
body += T(400, 590, 'The fan seen from below, turning at a steady speed', 's')
put('sci.sound.waves.L4', 'spot.0', body + title('Count the sticker passing a spot'))

# ---------- measuring tape ----------
body = rect(70, 280, 660, 90, '#ffe27a', 4, 4)
for i in range(0, 61):
    x = 90 + i * 10.5
    h = 38 if i % 10 == 0 else 24 if i % 5 == 0 else 14
    body += ln(x, 280, x, 280 + h, INK, 2.5)
    if i % 10 == 0: body += f'<text class="s" x="{x}" y="{280 + h + 24}" text-anchor="middle" style="font-size:18px">{i}</text>'
body += rect(40, 255, 40, 140, '#e8793b', 8, 4) + circ(55, 325, 6, INK) + rect(700, 255, 30, 140, '#c9ced6', 6, 4) if False else ''
body += circ(70, 325, 62, '#e8793b') + circ(70, 325, 18, '#fff6e0') + rect(700, 270, 36, 110, '#c9ced6', 6, 4)
body += ln(135, 300, 135, 440, RED, 5) + T(135, 475, 'Start mark', 's') + ln(715, 400, 715, 440, RED, 5) + T(715, 475, 'Ordinary mark', 's', 'end')
body += T(400, 160, 'Pull the tape straight from the start mark to the mark', 's') + T(400, 560, 'Read the distance on the tape, then write it down', 's')
put('sci.space-time.space.L4', 'setup.a2.2', body + title('Measure from the start mark'))

# ---------- three towns, one clock ----------
def clock(x, y, r, h=10, m=10):
    b = circ(x, y, r, W) + ''.join(ln(x + (r - 8) * math.sin(k * math.pi / 6), y - (r - 8) * math.cos(k * math.pi / 6), x + (r - 2) * math.sin(k * math.pi / 6), y - (r - 2) * math.cos(k * math.pi / 6), INK, 3) for k in range(12))
    ah, am = (h % 12 + m / 60) * math.pi / 6, m * math.pi / 30
    return b + ln(x, y, x + r * .5 * math.sin(ah), y - r * .5 * math.cos(ah), INK, 5) + ln(x, y, x + r * .75 * math.sin(am), y - r * .75 * math.cos(am), INK, 4) + dot(x, y, 4)
def town(x, y, name):
    b = ''
    for dx, dy, w, h, col in ((-48, 0, 44, 50, '#e8a07a'), (0, 8, 40, 42, '#f0c27b'), (46, 0, 44, 56, '#d98c7a')):
        b += rect(x + dx - w / 2, y - h, w, h, col, 3, 3) + f'<polygon points="{x + dx - w / 2 - 4},{y - h} {x + dx},{y - h - 22} {x + dx + w / 2 + 4},{y - h}" class="o" fill="#a0693a" style="stroke-width:3"/>'
    return b + T(x, y + 36, name, 's')
body = f'<rect x="0" y="470" width="800" height="130" fill="#b9d99a"/>' + ln(0, 470, 800, 470, INK, 4)
body += ln(60, 400, 740, 400, INK, 3, '3 9') if False else ''
for x, n in ((680, 'Ranipur'), (400, 'Kadal'), (120, 'Malai')):
    body += town(x, 500, n)
body += T(740, 588, 'east', 's', 'end') + T(60, 588, 'west', 's', 'start')
body += clock(400, 210, 85, 12, 0)
for x in (120, 400, 680): body += ln(400 + (x - 400) * .35, 300, x, 395, INK, 3, '6 8')
body += T(400, 350, 'one time for all', 't')
put('sci.space-time.time.L4', 'setup.a1.2', body + title('One big clock above all three towns'))

# ---------- honey jar ----------
body = '<ellipse cx="400" cy="548" rx="190" ry="20" fill="#e5d7b5"/>'
body += path('M300,200 L300,235 Q270,255 270,300 L270,500 Q270,545 315,545 L485,545 Q530,545 530,500 L530,300 Q530,255 500,235 L500,200Z', '#fff2c8')
body += path('M276,330 L276,500 Q276,540 316,540 L484,540 Q524,540 524,500 L524,330Z', '#f0b223', 0, 'style="stroke:none"')
body += '<path d="M276,470 L276,500 Q276,540 316,540 L484,540 Q524,540 524,500 L524,470 Q460,440 400,462 Q340,440 276,470Z" fill="#f7e8b0"/>'
import random as _r
rr = _r.Random(8)
for _ in range(60): body += dot(rr.uniform(300, 500), rr.uniform(475, 530), rr.uniform(2, 5), '#fff6d8')
body += rect(290, 160, 220, 44, '#c9503a', 8, 4)
body += g(rect(-9, -10, 18, 120, '#c9ced6', 8, 3) + el(0, -10, 34, 24, '#c9ced6'), 640, 545, 1, 82)
body += T(400, 120, 'Honey, clear on top', 's') + T(180, 470, 'cloudy and', 's') + T(180, 498, 'grainy here', 's') + arr(235, 480, 310, 500, INK, 4)
put('sci.states.crystals.L3', 'spot.3', body + title('A jar of honey in a cold month'))

# ---------- kettle with crust (cutaway) ----------
body = path('M200,200 Q190,420 230,470 Q300,520 400,520 Q500,520 570,470 Q610,420 600,200Z', '#e1e5ea')
body += path('M222,230 Q214,410 250,455 Q310,495 400,495 Q490,495 550,455 Q586,410 578,230Z', '#f4f6f8', 0, 'style="stroke-width:3"')
crust = 'M250,455 Q310,495 400,495 Q490,495 550,455 L540,440 '
xs = list(range(540, 255, -14))
rr = _r.Random(3)
crust += ' '.join(f'L{x},{440 - rr.randint(2, 20)}' for x in xs) + ' Z'
body += f'<path d="{crust}" fill="#fffdf5" class="o" style="stroke-width:3"/>'
for _ in range(25): body += dot(rr.uniform(280, 520), rr.uniform(450, 485), rr.uniform(2, 4), '#cfc9b6')
body += path('M200,200 Q300,170 400,170 Q500,170 600,200', 'none') + rect(190, 160, 420, 30, '#c9ced6', 10, 4)
body += path('M600,300 Q700,300 700,380 Q700,440 590,430', 'none', 12) + path('M200,260 Q130,250 110,200 L110,190', 'none', 10)
body += T(400, 330, 'inside a steel kettle', 's') + T(655, 500, 'rough white crust', 's') + arr(640, 485, 540, 462, INK, 4)
put('sci.states.dissolving.L4', 'spot.5', body + title('Scale left after boiling tap water'))

# ---------- tumbler with powder and spoon ----------
wat, gl = tumbler(280, 170, 240, 330, 0.72)
body = '<ellipse cx="400" cy="508" rx="170" ry="16" fill="#e5d7b5"/>' + wat + gl
body += '<path d="M288,500 Q340,440 400,455 Q460,440 512,500 Q500,508 400,508 Q300,508 288,500Z" fill="#fffdf5" stroke="#1f2440" stroke-width="3"/>'
for _ in range(40): body += dot(_r.Random(_).uniform(305, 495), _r.Random(_ + 99).uniform(470, 500), 3, '#e3dec9')
body += g(rect(-8, -190, 16, 190, '#c9ced6', 7, 3) + el(0, 8, 24, 16, '#c9ced6'), 440, 440, 1, -8)
body += T(640, 330, 'white powder', 's') + T(640, 360, 'still on the', 's') + T(640, 390, 'bottom', 's') + arr(600, 400, 520, 470, INK, 4)
body += T(160, 260, 'water', 's') + arr(200, 270, 275, 300, INK, 4)
put('sci.states.dissolving.L5', 'setup.a1.1', body + title('Stir after each spoon'))

# ---------- ice in a glass ----------
wat, gl = tumbler(250, 150, 300, 380, 0.82, 14)
body = '<ellipse cx="400" cy="538" rx="190" ry="16" fill="#e5d7b5"/>' + wat
sy = 150 + 380 * .18
def icecube(x, y, s, tilt):
    return f'<g transform="rotate({tilt} {x} {y})">' + rect(x - s / 2, y - s / 2, s, s, '#e8f6ff', 6, 4) + f'<rect x="{x - s / 2 + 8}" y="{y - s / 2 + 8}" width="{s * .3}" height="{s * .3}" rx="3" fill="#fff" stroke="none" opacity=".8"/></g>'
for x, y, t in ((350, sy + 40, -6), (450, sy + 52, 8)):
    body += icecube(x, y, 90, t)
body += f'<rect x="250" y="{sy:.0f}" width="300" height="380" fill="{WATER}" opacity=".0"/>' + ln(250 + 14 * .18, sy, 550 - 14 * .18, sy, '#4aa3df', 4)
body += gl
body += T(660, 220, 'a little above', 's') + T(660, 250, 'the water', 's') + arr(640, 262, 480, sy + 6, INK, 4)
body += T(660, 480, 'most of each', 's') + T(660, 510, 'cube is below', 's') + arr(610, 465, 500, sy + 70, INK, 4)
put('sci.states.floating-and-sinking.L5', 'spot.3', body + title('Ice cubes in a glass of water'))

# ---------- coconut oil, cold and warm ----------
def oiljar(x, y, solid):
    b = path(f'M{x - 85},{y - 170} L{x - 100},{y - 140} L{x - 100},{y - 14} Q{x - 100},{y} {x - 84},{y} L{x + 84},{y} Q{x + 100},{y} {x + 100},{y - 14} L{x + 100},{y - 140} L{x + 85},{y - 170}Z', '#f5fbff')
    if solid:
        b += path(f'M{x - 96},{y - 120} L{x - 96},{y - 14} Q{x - 96},{y - 4} {x - 84},{y - 4} L{x + 84},{y - 4} Q{x + 96},{y - 4} {x + 96},{y - 14} L{x + 96},{y - 120} Q{x + 40},{y - 128} {x},{y - 118} Q{x - 50},{y - 130} {x - 96},{y - 120}Z', '#fffaf0', 0, 'style="stroke:none"')
    else:
        b += path(f'M{x - 96},{y - 120} L{x - 96},{y - 14} Q{x - 96},{y - 4} {x - 84},{y - 4} L{x + 84},{y - 4} Q{x + 96},{y - 4} {x + 96},{y - 14} L{x + 96},{y - 120}Z', '#f6e7a8', 0, 'style="stroke:none"')
    return b + rect(x - 92, y - 196, 184, 30, '#e8793b', 6, 4)
body = ln(60, 400, 360, 400, INK, 5) + ln(440, 400, 740, 400, INK, 5)
body += oiljar(210, 400, True) + oiljar(590, 400, False)
body += T(210, 460, 'Cold shelf: thick, white', 's') + T(590, 460, 'Warm kitchen: clear, runs', 's')
body += T(400, 130, 'The same coconut oil', 's')
body += ''.join(dot(180 + 25 * i, 350 + (i % 2) * 14, 2.5, '#e9ddc2') for i in range(5))
put('sci.states.liquids-up-close.L5', 'spot.5', body + title('Coconut oil: cold and warm'))

# ---------- jelly cup with ruler ----------
body = path('M250,200 L270,480 Q272,500 292,500 L408,500 Q428,500 430,480 L450,200Z', '#eef7fb')
body += path('M258,250 L272,478 Q274,492 292,492 L408,492 Q426,492 428,478 L442,250Z', '#f6b6c2', 0, 'style="stroke:none"') + ln(258, 250, 442, 250, '#e08aa0', 3)
body += f'<circle cx="350" cy="370" r="64" fill="{BLU}" opacity=".35"/><circle cx="350" cy="370" r="38" fill="{BLU}" opacity=".45"/>' + dot(350, 370, 8, '#1f4f9a')
body += path('M250,200 L270,480 Q272,500 292,500 L408,500 Q428,500 430,480 L450,200', 'none')
body += rect(480, 190, 60, 330, '#ffe27a', 4, 4)
for i in range(0, 34):
    y = 190 + i * 10
    body += ln(480, y, 480 + (30 if i % 10 == 0 else 20 if i % 5 == 0 else 12), y, INK, 2.5)
for i in (0, 10, 20, 30): body += f'<text class="s" x="522" y="{190 + i * 10 + 6}" text-anchor="middle" style="font-size:16px">{i}</text>'
body += ln(350, 370, 350 + 64, 370, RED, 4) if False else ''
body += T(150, 360, 'blue colour', 's') + T(150, 390, 'spreading', 's') + arr(205, 372, 300, 372, INK, 4)
body += T(660, 350, 'ruler in', 's') + T(660, 380, 'millimetres', 's') + arr(620, 392, 548, 440, INK, 4)
body += T(400, 570, 'Measure from the side how far the colour has moved', 's')
put('sci.states.particles.L5', 'setup.p1.2', body + title('Colour spreading in still jelly'))

# ---------- bowl with two rings meeting; poster ----------
body = circ(210, 330, 150, '#c9ced6') + circ(210, 330, 128, WATER)
for cx_, cy_ in ((165, 330), (255, 330)):
    for r in (20, 45, 70, 95): body += f'<circle cx="{cx_}" cy="{cy_}" r="{r}" fill="none" stroke="#4a8fc0" stroke-width="3" opacity=".9"/>'
body = body.replace('opacity=".9"/>', 'opacity=".9" clip-path="url(#bw)"/>')
body = '<clipPath id="bw"><circle cx="210" cy="330" r="128"/></clipPath>' + body
body += dot(165, 330, 5, INK) + dot(255, 330, 5, INK) + T(210, 520, 'Day 4: two rings meet', 's')
body += rect(430, 130, 340, 400, PAPER, 6) + rect(450, 190, 140, 120, '#ffe9a8', 6, 3) + rect(610, 190, 140, 120, '#dbeefb', 6, 3)
body += T(520, 235, 'Ball', 's') + T(520, 265, 'world', 's') + T(680, 235, 'Ripple', 's') + T(680, 265, 'world', 's')
body += circ(520, 292, 8, ORG) + ''.join(f'<circle cx="680" cy="285" r="{r}" fill="none" stroke="#4a8fc0" stroke-width="3"/>' for r in (6, 14))
body += T(600, 170, 'My poster', 's') + rect(450, 340, 300, 70, '#ffffff', 6, 3) + T(600, 385, 'Both?  A puzzle  ?', 's') + T(600, 520, 'Day 5: the poster', 's')
put('sci.the-very-small.balls-and-ripples.L3', 'setup.p1.3', body + title('Rings meeting and a poster'))

# ---------- used-paper box and tally table ----------
body = rect(60, 380, 260, 20, '#c9a874', 4, 4) + rect(70, 400, 20, 150, '#a0693a', 3, 4) + rect(290, 400, 20, 150, '#a0693a', 3, 4)
body += rect(110, 440, 160, 100, '#cfa571', 6, 4) + path('M110,440 L270,440 L260,470 L120,470Z', '#e3c08a', 3) + T(190, 515, 'USED PAPER', 's')
body = body.replace(T(190, 515, 'USED PAPER', 's'), f'<text class="s" x="190" y="515" text-anchor="middle" style="font-size:17px">USED PAPER</text>')
body += rect(130, 410, 120, 40, W, 2, 3) if False else ''
body += rect(130, 350, 80, 30, '#fffdf5', 2, 3) + rect(180, 340, 80, 40, '#fffdf5', 2, 3) + T(190, 300, 'Box by the desk', 's') + T(190, 335, '', 's')
body += rect(380, 130, 380, 420, PAPER, 8)
body += table(400, 190, (160, 180), 44, [[f'Day {i}', ''] for i in range(1, 8)], ['Day', 'Sheets used'])
body += T(570, 580, 'Tally table for seven days', 's')
put('sci.waste.reduce-reuse-recycle.L4', 'setup.p1.0', body + title('A box for paper, and a tally table'))

# ---------- lift notice: wet, dry, hazardous ----------
body = rect(100, 110, 600, 440, '#ffffff', 14, 6) + rect(100, 110, 600, 70, GRN, 14, 6)
body = body.replace(rect(100, 110, 600, 70, GRN, 14, 6), rect(100, 110, 600, 70, '#3f8a3a', 14, 6))
body += f'<text class="t" x="400" y="158" text-anchor="middle" style="fill:#fff;stroke:#1f2440;font-size:30px">PLEASE SORT YOUR WASTE</text>'
for i, (col, name) in enumerate((('#5fae4a', 'WET'), ('#4aa3df', 'DRY'), ('#e8593b', 'HAZARDOUS'))):
    x = 215 + i * 185
    body += rect(x - 80, 210, 160, 270, col + '55', 12, 4)
    if i == 0:  # peel and leaf
        body += path(f'M{x - 40},330 Q{x - 10},270 {x + 40},300 Q{x + 20},360 {x - 40},330Z', '#7fcf52') + ln(x - 38, 328, x + 30, 303, INK, 3) + path(f'M{x - 30},400 q30,-40 70,0 q-10,30 -35,28 q-25,0 -35,-28Z', '#f2a23a')
    elif i == 1:  # bottle and paper
        body += rect(x - 50, 275, 40, 100, '#cfeaf6', 8, 4) + rect(x - 40, 255, 20, 22, '#4aa3df', 3, 3) + rect(x + 5, 330, 55, 75, '#fffdf5', 3, 3) + ln(x + 14, 350, x + 50, 350, INK, 3) + ln(x + 14, 368, x + 50, 368, INK, 3) + ln(x + 14, 386, x + 40, 386, INK, 3)
    else:  # battery with warning triangle
        body += rect(x - 30, 300, 60, 100, '#4b5470', 8, 4) + rect(x - 14, 286, 28, 16, '#c9ced6', 3, 3) + f'<text class="t" x="{x}" y="365" text-anchor="middle" style="fill:#fff;stroke:none;font-size:34px">+</text>'
        body += f'<polygon points="{x},228 {x + 28},276 {x - 28},276" class="o" fill="{YEL}" style="stroke-width:4"/>' + f'<text class="t" x="{x}" y="270" text-anchor="middle" style="font-size:24px;stroke:none">!</text>'
    body += f'<text class="t" x="{x}" y="{520}" text-anchor="middle" style="font-size:{22 if i == 2 else 28}px">{name}</text>'
put('sci.waste.sorting-waste.L3', 'spot.5', body)

# ---------- rain gauge jar with ruler ----------
body = path('M300,150 L300,500 Q300,520 320,520 L460,520 Q480,520 480,500 L480,150', '#eef7fb')
body += path('M303,470 L303,500 Q303,516 320,516 L460,516 Q477,516 477,500 L477,470Z', WATER, 0, 'style="stroke:none"') + ln(303, 470, 477, 470, '#4a8fc0', 4)
body += rect(500, 150, 56, 372, '#ffe27a', 4, 4)
for i in range(0, 37):
    y = 520 - i * 10
    body += ln(500, y, 500 + (30 if i % 10 == 0 else 22 if i % 5 == 0 else 12), y, INK, 2.5)
for i in (0, 10, 20, 30): body += f'<text class="s" x="538" y="{520 - i * 10 + 6}" text-anchor="middle" style="font-size:16px">{i}</text>'
body += T(640, 290, 'millimetres', 's') + arr(630, 300, 563, 355, INK, 3) if False else ''
body += ln(300, 470, 500, 470, RED, 4, '8 8') + T(160, 300, 'water about', 's') + T(160, 330, '5 mm deep', 's') + arr(200, 345, 300, 462, INK, 4)
body += T(640, 330, 'ruler in', 's') + T(640, 360, 'millimetres', 's') + T(400, 575, 'Read the line where the water ends', 's')
put('sci.water.rainwater-harvesting.L3', 'setup.a1.2', body + title('Measure the depth in the jar'))

# ---------- tumbler with cold water and ice, dry outside ----------
wat, gl = tumbler(290, 180, 220, 330, 0.8, 14)
body = rect(100, 510, 600, 30, '#c9a874', 0, 4) + wat
body = body.replace('<polygon', '<polygon', 1)
body += rect(290, 180, 220, 330, 'none', 0, 0, 'opacity="0"')
for x, y, t in ((350, 250, -10), (440, 270, 12), (400, 330, 4)): body += f'<g transform="rotate({t} {x} {y})">' + rect(x - 34, y - 34, 68, 68, '#e8f6ff', 6, 4) + '</g>'
body += f'<polygon points="290,180 304,510 496,510 510,180" fill="{STEEL}" opacity=".0"/>'
body = body.replace(wat, '')
body = rect(100, 510, 600, 30, '#c9a874', 0, 4) + path('M290,180 L304,510 L496,510 L510,180', STEEL) + f'<polygon points="{290 + 14 * .2},{180 + 330 * .2} {510 - 14 * .2},{180 + 330 * .2} 496,510 304,510" fill="#9fd0ee" opacity=".0"/>'
body += T(400, 300, 'steel', 's') if False else ''
body += path('M290,180 L304,510 L496,510 L510,180', 'none')
body += f'<ellipse cx="400" cy="180" rx="110" ry="16" fill="#4a8fc0" stroke="{INK}" stroke-width="4"/>'
for x, y, t in ((365, 168, -10), (430, 172, 14)): body += f'<g transform="rotate({t} {x} {y})">' + rect(x - 26, y - 38, 52, 52, '#e8f6ff', 6, 4) + '</g>'
body += T(610, 240, 'cold water', 's') + T(610, 270, 'and ice cubes', 's') + arr(570, 250, 510, 190, INK, 4)
body += T(180, 360, 'dry steel', 's') + T(180, 390, 'outside', 's') + arr(230, 372, 292, 372, INK, 4)
body += T(400, 580, 'Dry the outside first, then fill', 's')
put('sci.air.air-around-us.L5', 'setup.a2.0', body + title('A steel tumbler of iced water'))

# ---------- fan, screen with holes, tissue strip ----------
body = rect(40, 440, 720, 24, '#e9d9b0', 0, 4)
# fan on left
body += rect(90, 400, 40, 40, '#3a3f55', 4) + circ(110, 330, 70, '#c9ced6') if False else ''
body += rect(95, 392, 50, 50, '#3a3f55', 6) + rect(110, 300, 20, 100, '#3a3f55', 4) + circ(120, 280, 52, '#e8eef4') + circ(120, 280, 10, '#3a3f55')
for a in range(0, 360, 60): body += ln(120 + 10 * math.cos(math.radians(a)), 280 + 10 * math.sin(math.radians(a)), 120 + 48 * math.cos(math.radians(a)), 280 + 48 * math.sin(math.radians(a)), '#9aa3b2', 3)
body += rect(110, 250, 20, 60, 'none', 0, 0, 'opacity="0"')
for y in (230, 280, 330): body += arr(190, y, 330, y, '#4a8fc0', 5)
body += rect(360, 170, 24, 270, '#c9a874', 4, 4)
for y in (210, 260, 310, 360, 410): body += circ(372, y, 8, '#fff6e0').replace('class="o"', 'class="o" style="stroke-width:3"')
body += rect(375, 440, 130, 24, '#c9a874', 3, 4) if False else ''
body += rect(360, 440, 24, 24, '#a0693a', 2, 4) if False else ''
body += rect(540, 330, 14, 110, '#a0693a', 3, 4) + rect(500, 330, 100, 10, '#a0693a', 3, 4)
body += path('M520,340 Q570,360 610,430', 'none', 14, f'style="stroke:{INK};stroke-width:12"') if False else ''
body += f'<path d="M524,340 Q560,350 590,405" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M524,340 Q560,350 590,405" fill="none" stroke="#ffd1dc" stroke-width="14" stroke-linecap="round"/>'
for y in (230, 280, 330): body += arr(400, y, 470, y + (0 if y < 300 else 0), '#4a8fc0', 4) if False else ''
body += T(120, 190, 'fan', 's') + T(372, 140, 'screen with', 's') + T(372, 165, 'small holes', 's') + T(650, 270, 'tissue strip,', 's') + T(650, 300, 'pushed back', 's') + arr(620, 312, 575, 370, INK, 4)
body += T(400, 560, 'Air goes through the holes and bends the tissue away from the fan', 's')
put('sci.air.fresh-air-in-the-house.L5', 'setup.ch2.1', body + title('Does the breeze get through the screen?'))

# ---------- spider web in a window corner ----------
body = rect(60, 100, 680, 450, '#d7ecf7', 8, 6)
for x in (200, 340, 480, 620): body += rect(x - 8, 100, 16, 450, '#4b5470', 3, 4)
body += rect(60, 100, 680, 26, '#4b5470', 3, 4)
cx_, cy_ = 480, 126
import math as _m
body += '<clipPath id="win"><rect x="60" y="126" width="680" height="424"/></clipPath><g clip-path="url(#win)">'
rays = [100, 125, 150, 175, 200, 225, 250]
for a in rays: body += ln(cx_ - 8, cy_ + 4, cx_ - 8 + 330 * _m.cos(_m.radians(a)) * 1, cy_ + 4 + 330 * _m.sin(_m.radians(a)), '#ffffff', 3)
for r in (60, 110, 160, 210, 260):
    ps = [(cx_ - 8 + r * _m.cos(_m.radians(a)), cy_ + 4 + r * _m.sin(_m.radians(a))) for a in rays]
    body += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in ps)}" fill="none" stroke="#fff" stroke-width="2.5"/>'
fx, fy = cx_ - 8 + 160 * _m.cos(_m.radians(150)) * .95, cy_ + 4 + 160 * _m.sin(_m.radians(150)) * .95
body += el(fx, fy, 14, 8, '#4b5470') + el(fx - 6, fy - 10, 14, 6, '#e6f4fb', -30) + el(fx + 8, fy - 10, 14, 6, '#e6f4fb', 30)
body += '</g>' + T(650, 310, 'a small fly', 's') + T(650, 340, 'caught in the web', 's') + arr(600, 320, fx + 24, fy + 2, INK, 4)
body += T(120, 530, 'window grille', 's', 'start')
put('sci.animal-behaviour.foraging-and-survival.L3', 'spot.1', body + title('A web in the corner of a window grille'))

# ---------- bare wire and a feather ----------
body = rect(0, 0, 800, 600, '#9fd4f0') + '<ellipse cx="200" cy="180" rx="90" ry="26" fill="#fff"/><ellipse cx="270" cy="165" rx="60" ry="24" fill="#fff"/><ellipse cx="620" cy="120" rx="100" ry="28" fill="#fff"/>'
body += f'<circle cx="680" cy="470" r="0" fill="none"/>'
body += rect(70, 150, 30, 450, '#8a7a62', 3, 4) + rect(40, 190, 90, 12, '#8a7a62', 3, 4) + rect(700, 150, 30, 450, '#8a7a62', 3, 4) + rect(670, 190, 90, 12, '#8a7a62', 3, 4)
body += f'<path d="M85,196 Q400,300 715,196" fill="none" stroke="{INK}" stroke-width="5"/>'
fx_, fy_ = 470, 380
body += g(path('M0,-60 Q22,-30 18,10 Q10,40 0,60 Q-10,30 -18,5 Q-20,-30 0,-60Z', '#f2ede0', 3) + ln(0, -62, 0, 78, INK, 3) + ''.join(ln(0, y, s_ * 15, y - 10, INK, 1.5) for y in range(-35, 40, 14) for s_ in (-1, 1)), fx_, fy_, 1, 28)
body += T(400, 330, 'empty wire', 's', 'middle') + T(560, 480, 'one feather, drifting', 's', 'start')
put('sci.animal-behaviour.migration.L4', 'spot.5', body + title('The wire where the swallows sat'))

# ---------- Saptarishi and the Pole Star ----------
body = rect(40, 100, 720, 470, '#1f2a5c', 14)
rr = _r.Random(12)
for _ in range(45):
    x_, y_ = rr.uniform(60, 740), rr.uniform(120, 550)
    if not (y_ < 260 and x_ > 270 and x_ < 600) and not (y_ > 320 and y_ < 390 and x_ > 300 and x_ < 560): body += dot(x_, y_, rr.uniform(1.2, 2.5), '#cfd8ff')
st = {'Dubhe': (300, 457), 'Merak': (300, 500), 'Phecda': (366, 514), 'Megrez': (372, 452), 'Alioth': (440, 440), 'Mizar': (506, 452), 'Alkaid': (580, 492)}
order = ['Merak', 'Phecda', 'Megrez', 'Dubhe', 'Merak']
body += f'<polyline points="{" ".join(f"{st[n][0]},{st[n][1]}" for n in order)}" fill="none" stroke="#9fb4ff" stroke-width="3"/>'
body += f'<polyline points="{" ".join(f"{st[n][0]},{st[n][1]}" for n in ("Megrez", "Alioth", "Mizar", "Alkaid"))}" fill="none" stroke="#9fb4ff" stroke-width="3"/>'
body += ln(300, 500, 300, 215, '#ffd84a', 4, '10 8')
for n, (x, y) in st.items(): body += f'<circle cx="{x}" cy="{y}" r="9" fill="#fff8c9" stroke="#fff" stroke-width="2"/>'
body += f'<circle cx="300" cy="215" r="13" fill="#ffd84a" stroke="#fff" stroke-width="2"/>'
wt = lambda x, y, s_, a='start': f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:600 21px sans-serif;fill:#fff">{s_}</text>'
body += wt(325, 220, 'Dhruva, the Pole Star') + wt(318, 345, 'follow the line', 'start') + wt(318, 372, 'of the two end stars', 'start')
body += wt(450, 540, 'Saptarishi', 'start') + wt(500, 410, '', 'start')
body += wt(100, 445, 'two end', 'start') + wt(100, 472, 'stars', 'start') + arr(180, 468, 285, 478, '#fff', 4)
put('sci.animal-behaviour.migration.L5', 'setup.a2.1', body + f'<text class="t" x="400" y="48" text-anchor="middle">From the Saptarishi to Dhruva</text>')

# ---------- ball in a katori ----------
body = rect(60, 500, 680, 22, '#e9d9b0', 0, 4)
body += path('M230,330 Q230,470 400,470 Q570,470 570,330 Z', STEEL) + rect(220, 320, 360, 18, '#e1e5ea', 8, 4)
body += circ(400, 300, 62, '#e8793b') + f'<path d="M355,270 Q400,235 445,270" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>'
body += path('M230,330 Q230,470 400,470 Q570,470 570,330', 'none')
body += f'<path d="M285,235 A140,95 0 0 1 515,235" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>' + arr(130, 250, 250, 220, INK, 5) + arr(670, 250, 550, 220, INK, 5)
body = body.replace(arr(130, 250, 250, 220, INK, 5), '').replace(arr(670, 250, 550, 220, INK, 5), '')
body += f'<path d="M265,215 Q400,120 535,215" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + f'<polygon points="535,215 515,200 512,222" fill="{INK}"/><polygon points="265,215 285,200 288,222" fill="{INK}"/>'
body += T(400, 160, 'turns every way', 's') if False else T(400, 120, 'turns every way', 's')
body += T(610, 400, 'steel katori', 's') + T(180, 280, 'ball', 's') + arr(215, 290, 340, 300, INK, 4) + T(400, 560, 'Ball and socket: the ball turns in the cup', 's')
put('sci.body.bones-and-joints.L5', 'setup.a4.1', body + title('A ball resting in a katori'))

# ---------- flour packet with label ----------
body = path('M200,120 L600,120 L585,160 L600,200 L585,240 L600,280 L585,320 L600,360 L585,400 L600,440 L585,480 L600,520 L200,520 L215,480 L200,440 L215,400 L200,360 L215,320 L200,280 L215,240 L200,200 L215,160Z', '#f0c27b') if False else ''
body += path('M190,110 L610,110 L596,150 L610,190 L610,520 Q610,540 590,540 L210,540 Q190,540 190,520 L190,190 L204,150Z', '#f6dca0')
body += f'<text class="t" x="400" y="175" text-anchor="middle" style="font-size:44px">ATTA</text>' + T(400, 208, 'whole wheat flour', 's')
body += rect(230, 240, 340, 280, W, 4, 4) + T(400, 272, 'Nutrition per 100 g', 's')
rows = (('Energy', '... kcal'), ('Protein', '... g'), ('Carbohydrate', '... g'), ('Dietary fibre', '... g'), ('Fat', '... g'))
for i, (a, b) in enumerate(rows):
    y = 290 + i * 44
    body += ln(240, y, 560, y, INK, 2.5) + f'<text class="s" x="250" y="{y + 30}" style="font-size:19px">{a}</text>' + f'<text class="s" x="545" y="{y + 30}" text-anchor="end" style="font-size:19px">{b}</text>'
body += f'<rect x="236" y="{290 + 3 * 44 + 3}" width="328" height="38" rx="10" fill="none" stroke="{RED}" stroke-width="5"/>'
body += T(690, 460, 'read the', 's') + T(690, 490, 'fibre line', 's') + arr(650, 440, 570, 436, RED, 4)
put('sci.body.gut-and-bladder-health.L4', 'spot.1', body + title('The label on a pack of flour'))

# ---------- dark cap with salt line ----------
body = path('M150,380 Q150,180 400,170 Q650,180 650,380Z', '#27407a')
for k in range(-3, 4): body += f'<path d="M400,170 Q{400 + k * 80},250 {400 + k * 105},380" fill="none" stroke="#1d2f5e" stroke-width="3"/>'
body += circ(400, 172, 12, '#1d2f5e') + f'<path d="M150,380 Q150,172 400,162 Q650,172 650,380" fill="none" stroke="{INK}" stroke-width="4"/>'
body += path('M120,380 L680,380 Q720,380 720,420 Q720,450 680,452 Q400,500 120,452 Q80,450 80,420 Q80,380 120,380Z', '#27407a')
body += f'<path d="M92,418 Q130,404 180,420 Q240,436 300,418 Q360,402 420,420 Q480,438 540,420 Q600,404 660,420 Q700,430 710,415" fill="none" stroke="#f4f4ec" stroke-width="10" stroke-linecap="round"/>'
body += f'<path d="M120,380 L680,380 Q720,380 720,420 Q720,450 680,452 Q400,500 120,452 Q80,450 80,420 Q80,380 120,380Z" fill="none" stroke="{INK}" stroke-width="4"/>'
body += T(400, 560, 'wavy white line: salt left by dried sweat', 's') + arr(500, 530, 480, 462, INK, 4)
put('sci.body.kidneys-and-waste.L4', 'spot.0', body + title('A dark cap after a hot day'))

# ---------- fire extinguisher and hose reel ----------
body = rect(0, 460, 800, 140, '#e8dcc0') + rect(0, 0, 800, 460, '#f3ead0') + ln(0, 460, 800, 460, INK, 4)
body += rect(120, 190, 130, 270, '#ffffff', 0, 0, 'opacity="0"')
body += rect(130, 250, 110, 190, RED, 40, 4) + rect(155, 205, 60, 52, RED, 8, 4) + rect(150, 190, 80, 22, '#3a3f55', 6, 4)
body += path('M215,205 Q270,200 285,235 L285,300', 'none', 10) + circ(285, 305, 10, '#3a3f55')
body += rect(145, 330, 80, 70, W, 6, 3) + f'<text class="s" x="185" y="358" text-anchor="middle" style="font-size:15px">Fire</text><text class="s" x="185" y="380" text-anchor="middle" style="font-size:15px">extinguisher</text>'.replace('extinguisher', 'ext.') if False else ''
body += rect(150, 335, 70, 62, W, 6, 3) + ln(160, 355, 210, 355, INK, 3) + ln(160, 370, 210, 370, INK, 3) + ln(160, 385, 195, 385, INK, 3)
body += rect(100, 395, 170, 14, '#3a3f55', 5, 4) + rect(100, 296, 170, 14, '#3a3f55', 5, 4)
body += circ(500, 280, 130, '#e24a3a') + circ(500, 280, 105, '#f3ead0')
for r in (95, 80, 65, 50, 36): body += f'<circle cx="500" cy="280" r="{r}" fill="none" stroke="#2a8a4f" stroke-width="8"/>'
body += circ(500, 280, 22, '#3a3f55') + path('M520,380 Q600,430 640,380 Q660,340 610,330', 'none', 10) + rect(595, 320, 50, 26, '#3a3f55', 6, 4)
body += T(185, 520, 'Fire extinguisher', 's') + T(500, 520, 'Hose reel: coiled hose', 's')
put('sci.changes.fire.L3', 'spot.2', body + title('On the wall of a school or building'))

# ---------- street lights at night ----------
body = rect(0, 0, 800, 600, '#14183a')
rr = _r.Random(2)
for _ in range(40): body += dot(rr.uniform(0, 800), rr.uniform(70, 250), rr.uniform(1, 2.4), '#cfd8ff')
body += f'<polygon points="260,600 540,600 440,380 360,380" fill="#4a4d5e" stroke="none"/><polygon points="0,420 800,420 800,600 0,600" fill="#2b2f45" opacity=".0"/>'
body += f'<polygon points="0,600 360,380 440,380 800,600" fill="#3b3f55"/>' + ln(400, 600, 400, 380, '#f0e9c8', 6, '24 22')
for x, y, s_ in ((120, 400, 1.3), (300, 330, .8), (500, 330, .8), (680, 400, 1.3)):
    px = x
    body += f'<radialGradient id="gl{x}"><stop offset="0" stop-color="#ffb43a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb43a" stop-opacity="0"/></radialGradient><circle cx="{px + (30 * s_ if x < 400 else -30 * s_):.0f}" cy="{y - 150 * s_:.0f}" r="{140 * s_:.0f}" fill="url(#gl{x})"/>'
    d = 1 if x < 400 else -1
    body += rect(px - 5 * s_, y - 160 * s_, 10 * s_, 160 * s_ + 120, '#6b728f', 2, 3)
    body += path(f'M{px},{y - 160 * s_} L{px + d * 45 * s_},{y - 160 * s_}', 'none', 8) + g(rect(-22, -9, 44, 18, '#ffa726', 9, 3), px + d * 46 * s_, y - 152 * s_, 1)
body += T(400, 570, 'Orange-yellow glow of the old street lights', 's')
put('sci.chemistry-detectives.finding-out-whats-inside.L3', 'spot.1', body.replace(T(400, 570, 'Orange-yellow glow of the old street lights', 's'), f'<text class="s" x="400" y="575" text-anchor="middle" style="fill:#fff6e0;stroke:#14183a">Orange-yellow glow of the old street lights</text>') + f'<text class="t" x="400" y="48" text-anchor="middle" style="fill:#fff6e0;stroke:#14183a">A road at night</text>')

# ---------- bottle opening with bubbles ----------
body = rect(330, 330, 140, 250, '#bfe8f2', 20, 4)
body += path('M330,330 Q330,250 365,215 L365,160 L435,160 L435,215 Q470,250 470,330Z', '#cfeaf0')
body += path('M334,330 L466,330 L466,570 Q466,576 460,576 L340,576 Q334,576 334,570Z', '#e3b24a', 0, 'style="stroke:none"') + ln(334, 330, 466, 330, '#c0842a', 3)
body = body.replace(path('M334,330 L466,330 L466,570 Q466,576 460,576 L340,576 Q334,576 334,570Z', '#e3b24a', 0, 'style="stroke:none"'), f'<path d="M334,330 L466,330 L466,570 Q466,576 460,576 L340,576 Q334,576 334,570Z" fill="#e8b84a" opacity=".85"/>')
rr = _r.Random(6)
for _ in range(34): body += f'<circle cx="{rr.uniform(345, 455):.0f}" cy="{rr.uniform(260, 565):.0f}" r="{rr.uniform(3, 7):.1f}" fill="#fff6d8" stroke="#a8761f" stroke-width="2"/>'
body += g(rect(-48, -14, 96, 28, '#d94a3b', 8, 4) + ''.join(ln(-40 + i * 10, -14, -40 + i * 10, 14, '#a82a1f', 2) for i in range(9)), 400, 112, 1, -14)
for dx, dy in ((-30, 190), (-8, 175), (22, 192), (10, 150), (-18, 148)): body += circ(400 + dx, dy, 5, '#fff6d8').replace('class="o"', 'class="o" style="stroke-width:2.5"')
body += T(620, 150, 'cap lifted', 's') + arr(580, 150, 460, 125, INK, 4) + T(620, 330, 'a rush of', 's') + T(620, 360, 'small bubbles', 's') + arr(580, 360, 470, 400, INK, 4)
put('sci.chemistry.equilibrium.L5', 'spot.1', body + title('The moment the cap comes off'))

# ---------- blue bucket with grey ring ----------
body = '<ellipse cx="400" cy="548" rx="210" ry="22" fill="#e5d7b5"/>'
body += path('M190,200 L240,540 Q242,555 260,555 L540,555 Q558,555 560,540 L610,200Z', '#3f7fd4')
body += f'<ellipse cx="400" cy="200" rx="210" ry="38" fill="#2f66b0" stroke="{INK}" stroke-width="5"/><ellipse cx="400" cy="204" rx="196" ry="30" fill="#6fa6e8" stroke="none"/>'
body += path('M233,390 L226,368 Q400,420 574,368 L567,390 Q400,440 233,390Z', '#e8e8e2', 0, 'style="stroke:none"') + path('M207,298 Q400,350 593,298 L587,278 Q400,330 213,278Z', '#d8d8d0', 0, 'style="stroke:none"') if False else ''
body += f'<path d="M222,330 Q400,382 578,330 L581,352 Q400,404 219,352Z" fill="#dcdcd4" stroke="none" opacity=".95"/>'
body += path('M190,200 L240,540 Q242,555 260,555 L540,555 Q558,555 560,540 L610,200', 'none')
body += path('M190,200 Q150,170 175,130 Q300,40 400,60', 'none', 7) if False else f'<path d="M190,212 Q400,70 610,212" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
body += T(700, 400, 'pale grey ring', 's', 'middle') + T(700, 430, 'at the old', 's') + T(700, 460, 'water line', 's') + arr(660, 385, 585, 345, INK, 4)
body += T(400, 600 - 8, '', 's')
put('sci.chemistry.kinds-of-reactions.L4', 'spot.1', body + title('A bathroom bucket, dried'))

# ---------- leaves pressed between newspaper ----------
body = rect(60, 500, 680, 26, '#c9a874', 0, 4)
body += rect(150, 440, 500, 60, '#ece8dc', 3, 4) + ''.join(ln(165, 450 + i * 12, 630 - (i % 2) * 70, 450 + i * 12, '#9ea3b0', 3) for i in range(4))
body += rect(150, 400, 500, 40, '#e4dfd0', 3, 4) + ''.join(ln(165, 412 + i * 12, 620, 412 + i * 12, '#9ea3b0', 3) for i in range(2))
for k, (x, y, rot, col) in enumerate(((230, 400, -8, '#5fae4a'), (330, 396, 14, '#7fcf52'), (440, 402, -6, '#3f8a3a'), (540, 398, 20, '#9ad07a'))):
    body += f'<g transform="rotate({rot} {x} {y})"><path class="o" d="M{x - 40},{y} Q{x - 10},{y - 34} {x + 40},{y} Q{x - 10},{y + 34} {x - 40},{y}Z" fill="{col}" style="stroke-width:3"/>' + ln(x - 40, y, x + 36, y, INK, 2.5) + '</g>'
body += rect(150, 360, 500, 40, '#ece8dc', 3, 4) + ''.join(ln(165, 372 + i * 12, 600, 372 + i * 12, '#9ea3b0', 3) for i in range(2))
body += rect(190, 245, 420, 115, '#3a5a9a', 8, 4) + rect(190, 245, 420, 20, '#e8793b', 4, 4) + rect(210, 140, 380, 105, '#a0693a', 8, 4) + ln(210, 160, 590, 160, '#7d5028', 3)
body += f'<text class="s" x="400" y="215" text-anchor="middle" style="fill:#fff;stroke:#7d5028;font-size:22px">heavy books</text>'
body += T(400, 560, 'Leaves between sheets of newspaper, under heavy books', 's')
put('sci.classification.keys-and-kingdoms.L4', 'setup.p1.1', body + title('Pressing the leaves'))

# ---------- phone number in three chunks with notes ----------
def note(x, y, s_=1):
    return g(f'<ellipse class="o" cx="0" cy="0" rx="14" ry="10" fill="{INK}" transform="rotate(-20)"/><line class="o" x1="12" y1="-3" x2="12" y2="-50"/><path class="o n" d="M12,-50 q22,8 14,30"/>', x, y, s_)
body = rect(60, 190, 680, 280, PAPER, 14)
for cx_, digs in ((190, '987'), (400, '654'), (620, '3210')):
    body += rect(cx_ - 95, 290, 190, 110, '#ffe9a8', 12, 4) + f'<text class="t" x="{cx_}" y="365" text-anchor="middle" style="font-size:64px">{digs}</text>' + note(cx_ - 30, 255, 1) + note(cx_ + 30, 250, 1)
body += T(400, 455, 'Say it in three chunks, with a little tune', 's') + T(400, 540, 'a made-up number, for practice', 's')
put('sci.community.neighbourhood-and-help.L2', 'setup.a2.1', body + title('A phone number to sing'))

# ---------- school notice board with 1098 ----------
body = rect(0, 480, 800, 120, '#e8dcc0') + rect(0, 80, 800, 400, '#f3ead0') + ln(0, 480, 800, 480, INK, 4)
body += rect(110, 120, 580, 330, '#b98a55', 14, 6) + rect(130, 140, 540, 290, '#e9c98b', 8, 4)
cols = ['#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3']
for i, d in enumerate('1098'):
    pass
body += f'<text x="400" y="330" text-anchor="middle" style="font:800 150px sans-serif;stroke:{INK};stroke-width:10px;paint-order:stroke;stroke-linejoin:round">' + ''.join(f'<tspan fill="{c}">{d}</tspan>' for c, d in zip(('#e8593b', '#f6c744', '#5fae4a', '#4aa3df'), '1098')) + '</text>'
body += T(400, 395, 'Help for any child', 't') + circ(160, 160, 7, '#c9ced6') + circ(640, 160, 7, '#c9ced6') + circ(160, 410, 7, '#c9ced6') + circ(640, 410, 7, '#c9ced6')
body += rect(190, 180, 90, 60, W, 4, 3) + rect(520, 185, 90, 56, '#cfeaf6', 4, 3) if False else ''
put('sci.community.phones-and-internet.L2', 'spot.4', body + title('A notice board at school'))

# ---------- city glow on clouds ----------
body = rect(0, 0, 800, 600, '#171c40')
rr = _r.Random(21)
for _ in range(25): body += dot(rr.uniform(0, 800), rr.uniform(70, 200), rr.uniform(1, 2), '#cfd8ff')
body += '<radialGradient id="cg"><stop offset="0" stop-color="#ff9a3a" stop-opacity=".9"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient><ellipse cx="400" cy="400" rx="420" ry="230" fill="url(#cg)"/>'
for x, y, rx in ((200, 250, 140), (420, 230, 170), (620, 270, 130), (330, 320, 150), (560, 340, 140)):
    body += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#c98a6a" opacity=".55"/>'
body += rect(0, 470, 800, 130, '#0d0f26', 0, 0, 'style="stroke:none"')
rr = _r.Random(5); x = 10
while x < 780:
    w_ = rr.randint(40, 80); h_ = rr.randint(40, 110)
    body += f'<rect x="{x}" y="{470 - h_}" width="{w_}" height="{h_ + 5}" fill="#0d0f26"/>'
    for wy in range(470 - h_ + 10, 465, 18):
        for wx in range(x + 8, x + w_ - 10, 16):
            if rr.random() < .55: body += f'<rect x="{wx}" y="{wy}" width="7" height="9" fill="#ffc56b"/>'
    x += w_ + 4
body += T(400, 560, 'A city far away: its lights glow orange on the clouds', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#0d0f26"')
put('sci.day-night-seasons.day-and-night.L4', 'spot.5', body + f'<text class="t" x="400" y="48" text-anchor="middle" style="fill:#fff6e0;stroke:#171c40">The glow of a city on the clouds</text>')

# ---------- the seven rows of the table ----------
rows_ = [[str(i + 1), n] for i, n in enumerate((2, 8, 8, 18, 18, 32, 32))]
body = table(190, 120, (120, 200), 50, [[a, b] for a, b in rows_], ['Row', 'Length'], cls='s')
body += rect(190, 120 + 50 * 8, 320, 56, '#d9f0c8', 0, 4) + T(250, 120 + 50 * 8 + 37, 'Total', 't') + T(410, 120 + 50 * 8 + 37, str(sum(n for _, n in [(0, int(r[1])) for r in rows_])), 't')
body += T(640, 300, 'add the', 's') + T(640, 330, 'lengths', 's') + arr(600, 350, 520, 560 - 10, INK, 4) if False else T(640, 300, 'add the lengths', 's') + arr(640, 320, 520, 545, INK, 4)
put('sci.chemistry.elements.L5', 'setup.a1.2', body + title('Seven rows added together'))

# ---------- Dobereiner triads table (atomic weights, rounded to one decimal) ----------
tri = (('Lithium', 6.9, 'Sodium', 23.0, 'Potassium', 39.1), ('Calcium', 40.1, 'Strontium', 87.6, 'Barium', 137.3),
       ('Chlorine', 35.5, 'Bromine', 79.9, 'Iodine', 126.9), ('Sulfur', 32.1, 'Selenium', 79.0, 'Tellurium', 127.6))
rows_ = []
for a, wa, b, wb, c, wc in tri:
    av = (wa + wc) / 2
    rows_.append([f'{a} {wa:g}', f'{b} {wb:g}', f'{c} {wc:g}', f'{av:.1f}', f'{abs(wb - av):.1f}'])
body = table(30, 130, (170, 180, 180, 120, 110), 60, rows_, ['First', 'Middle', 'Last', 'Average', 'Gap'], cls='s')
body += T(400, 510, 'Average of the first and last weights, compared with the middle one', 's') + T(400, 545, 'Atomic weights rounded to one decimal place', 's')
put('sci.chemistry.elements.L5', 'setup.a3.1', body.replace("class=\"s\"", "class=\"s\" style=\"font-size:18px\"") + title('Is the middle the average?'))

# ---------- Colour Hunt notebook ----------
body = rect(70, 110, 660, 440, PAPER, 10, 5)
for y in (150, 160): pass
body += ''.join(circ(70, 140 + i * 50, 9, '#c9ced6') for i in range(8))
body += table(110, 150, (190, 150, 250), 60, [['', '', ''] for _ in range(5)], ['Where it is', 'Colour', 'What I think is behind it'], cls='s').replace('class="s"', 'class="s" style="font-size:19px"')
body += T(400, 590, 'Five rows, three columns', 's')
put('sci.chemistry.metals-and-colours.L5', 'setup.a3.0', body + title('The Colour Hunt page'))

# ---------- drum skin with black patch ----------
body = circ(400, 330, 210, '#c9a874') + circ(400, 330, 180, '#f1e4c2') + circ(400, 330, 140, '#ecdcb4').replace('class="o"', 'class="o" style="stroke-width:2.5"')
for k in range(16):
    a = k * math.pi / 8
    body += ln(400 + 190 * math.cos(a), 330 + 190 * math.sin(a), 400 + 215 * math.cos(a + .2), 330 + 215 * math.sin(a + .2), '#8a6a3a', 5)
body += circ(400, 330, 70, '#2b2b2e') + f'<ellipse cx="380" cy="305" rx="22" ry="12" fill="#fff" opacity=".12"/>'
body += T(670, 250, 'black patch', 's') + T(670, 280, 'at the centre', 's') + arr(640, 292, 475, 322, INK, 4)
body += T(130, 540, 'skin', 's') + arr(160, 520, 250, 440, INK, 4)
body += T(400, 590, 'Tap the patch: a clear note, not a thud', 's')
put('sci.sound.music.L4', 'spot.4', body + title('The face of the drum'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
