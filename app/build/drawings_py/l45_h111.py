"""Code-drawn diagrams for Science units: friction L5, simple machines L5, stretching springs L5,
human enhancement L5, synthetic life L5.
python3 app/build/drawings_py/l45_h111.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, arrow, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title,
                    ground, sc, pol, wl, sine, drop, mango, coin, water, fish, barrow, tube)

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{CREAM}"/>' + body)
def cycle(x, y, s=1):
    """side view bicycle, wheels on y; returns the body at (x, y)"""
    b = ''.join(circ(dx, -55, 55, '#fff') + circ(dx, -55, 8, GREY) for dx in (-115, 115))
    b += line([(-115, -55), (-35, -55), (30, -125), (-50, -125), (-115, -55)]) + line([(-35, -55), (-50, -125)]) + line([(30, -125), (115, -55)])
    b += line([(-60, -135), (-40, -135)], 6) + line([(30, -125), (22, -160), (50, -166)]) + circ(-35, -55, 9, GREY)
    return sc(b, x, y, s)
def spring(x, y, h, w=34, n=8, col=INK, sw=5):
    """vertical coil from (x, y) down to (x, y + h)"""
    pts = [(x, y), (x, y + h * .06)] + [(x + (w if k % 2 else -w), y + h * (.06 + .88 * (k + .5) / n)) for k in range(n)] + [(x, y + h * .94), (x, y + h)]
    return wl(pts, col, sw)
def vruler(x, y, h, n=10, w=50, lab=True):
    b = rect(x, y, w, h, '#f6d57a', 3)
    for k in range(n + 1):
        yy = y + h * k / n; b += thin(x, yy, x + (w * .55 if k % 5 == 0 else w * .3), yy, INK, 2)
        if lab and k % 5 == 0: b += T(x + w * .75, yy + 7, str(k), 's')
    return b
def hruler(x, y, w, n=15, h=44, step=1):
    b = rect(x, y, w, h, '#f6d57a', 3)
    for k in range(n + 1):
        xx = x + w * k / n; b += thin(xx, y, xx, y + (h * .55 if k % 5 == 0 else h * .3), INK, 2)
        if k % 5 == 0: b += T(xx, y + h * .85, str(k * step), 's')
    return b
def bag(x, y, s=1, f='#e9c9a0'):
    return sc(thin(0, -30, 0, 0) + f'<path class="o" d="M-18,0 L18,0 L45,70 Q0,95 -45,70Z" fill="{f}"/>' + thin(-10, 4, 0, -30) + thin(10, 4, 0, -30), x, y, s)
def ceiling(x0, x1, y): return rect(x0, y - 24, x1 - x0, 24, GREY, 3)
def band(x, y, h, w=18, col='#e8593b'):
    return f'<path class="o" d="M{x-w},{y} L{x-w},{y+h} Q{x},{y+h+26} {x+w},{y+h} L{x+w},{y} Q{x},{y-26} {x-w},{y}Z" fill="none" style="stroke:{col};stroke-width:8"/>'
def cup(x, y, w=70, h=60, lvl=0): return (rect(x - w / 2, y, w, h, '#fff', 6) + (rect(x - w / 2 + 3, y + h * (1 - lvl), w - 6, h * lvl - 3, '#7cc4ee', 3) if lvl else '')
                                         + thin(x - w / 2, y, x + w / 2, y, INK, 3))
def balance(x, y, tilt=0, left='', right='', w=190):
    """beam balance centred at x, beam y; pans hang below each end"""
    a = math.radians(tilt); lx, ly = x - w * math.cos(a), y - w * math.sin(a); rx, ry = x + w * math.cos(a), y + w * math.sin(a)
    b = poly([(x - 60, y + 190), (x + 60, y + 190), (x, y + 10)], BROWN) + rect(x - 90, y + 180, 180, 16, BROWN, 4) + thin(lx, ly, rx, ry, INK, 9) + circ(x, y, 12, YEL)
    for px, py, items in ((lx, ly, left), (rx, ry, right)):
        b += thin(px, py, px - 50, py + 90, INK, 3) + thin(px, py, px + 50, py + 90, INK, 3) + f'<path class="o" d="M{px-65},{py+90} Q{px},{py+130} {px+65},{py+90}Z" fill="{STEEL}"/>' + sc(items, px, py + 90, 1)
    return b
def lever_bar(x1, y1, x2, y2, w=14, f='#b9803f'):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    return poly([(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)], f)
def tri(x, y, w=60, h=60, f=GREY): return poly([(x - w / 2, y + h), (x + w / 2, y + h), (x, y)], f)
def tablet(x, y, w, rows, hh=46, f='#fff'):
    """a small table: rows is a list of lists of strings, column width w"""
    b = ''
    for r, row in enumerate(rows):
        for c, s in enumerate(row): b += rect(x + c * w, y + r * hh, w, hh, '#fde9a8' if r == 0 else f, 2) + T(x + c * w + w / 2, y + r * hh + hh * .66, s, 's')
    return b
def water_mol(x, y, s=1):
    return sc(thin(-50, 58, 0, 0, INK, 8) + thin(50, 58, 0, 0, INK, 8) + circ(0, 0, 38, RED) + circ(-62, 62, 24, '#fff') + circ(62, 62, 24, '#fff'), x, y, s)
def hinge(x, y, s=1):
    b = rect(-90, -60, 90, 120, STEEL, 4) + rect(0, -60, 90, 120, STEEL, 4) + rect(-14, -70, 28, 140, GREY, 8)
    for yy in (-30, 30): b += circ(-55, yy, 8, '#fff') + circ(55, yy, 8, '#fff')
    return sc(b, x, y, s)
def oil_can(x, y, s=1):
    return sc(rect(-60, 0, 110, 90, YEL, 14) + poly([(50, 20), (130, -30), (140, -18), (60, 45)], GREY) + rect(-70, -20, 30, 14, GREY, 4), x, y, s)

# ---------- sci.forces.friction.L5 ----------
U1 = 'sci.forces.friction.L5'
def chappal(x, y, worn=False):
    heel = 12 if worn else 26
    b = f'<path class="o" d="M-130,0 L130,0 L130,-22 L-130,-{heel}Z" fill="#8a5a2b" transform="translate(0 0)"/>'
    b += f'<path class="o n" d="M-30,-20 Q10,-95 70,-22" style="stroke-width:12;stroke:#e8593b"/>'
    return sc(b, x, y)
put(U1, 'term.0', ground(400) + sc(chappal(0, 0), 400, 395) + arrow(500, 440, 300, 440) + T(400, 500, 'friction', 't') + T(400, 120, 'a chappal on the road', 's'))
def magnet(x, y, s=1): return sc(f'<path class="o n" d="M70,-60 L10,-60 A60,60 0 0 0 10,60 L70,60" style="stroke-width:34;stroke:#e8593b"/>' + rect(60, -80, 24, 40, '#fff', 2) + rect(60, 40, 24, 40, '#fff', 2), x, y, s)
def pin(x, y, s=1): return sc(thin(-50, 0, 40, 0, INK, 6) + circ(-55, 0, 10, STEEL), x, y, s)
put(U1, 'term.2', thin(100, 130, 330, 130, BROWN, 14) + mango(215, 235, .9) + arrow(215, 315, 215, 430) + T(215, 480, 'gravity pulls', 's')
    + magnet(470, 300) + pin(690, 300) + arrow(640, 410, 560, 410) + T(600, 455, 'magnet pulls', 's') + ground(520) + thin(400, 90, 400, 520, GREY, 2))
put(U1, 'term.3', ground(320) + rect(300, 180, 200, 140, '#d9a45a', 8) + T(400, 222, 'box', 't') + arrow(400, 250, 400, 400) + T(400, 440, 'gravity', 's')
    + arrow(400, 180, 400, 90) + T(400, 70, "table's push", 's') + arrow(300, 290, 130, 290) + T(215, 270, 'friction', 's') + arrow(500, 290, 600, 290) + T(560, 270, 'push', 's'))
put(U1, 'term.5', rect(150, 90, 500, 420, '#c98a46', 22) + rect(185, 125, 430, 350, '#f1dcaa', 8) + ''.join(circ(x, y, 26, '#2a2f45') for x, y in ((205, 145), (595, 145), (205, 455), (595, 455)))
    + circ(400, 300, 60, '#e8c98f') + circ(480, 300, 24, '#e8593b') + arrow(465, 300, 565, 300) + dashed([(450, 330), (250, 330)], INK, 4) + arrow(440, 360, 330, 360) + T(380, 405, 'friction', 's')
    + T(400, 560, 'coin slides right, friction pulls left', 's'))
put(U1, 'term.6', path('M-10,380 L260,380 Q320,380 340,430 Q400,470 460,430 Q480,380 540,380 L810,380 L810,500 L-10,500Z', '#e8805a')
    + ''.join(thin(20 + k * 60, 410 + (k % 2) * 30, 50 + k * 60, 410 + (k % 2) * 30, '#fff6e0', 3) for k in range(0, 13) if not 4 < k < 8) + circ(400, 408, 42, '#4aa3df')
    + arrow(470, 330, 600, 330) + T(540, 295, 'rolls', 's') + T(400, 540, 'the towel dips under the marble', 's') + T(400, 100, 'marble on a towel', 't'))
put(U1, 'term.7', ground(430) + circ(400, 320, 110, '#2a2f45') + circ(400, 320, 62, STEEL) + circ(400, 320, 14, GREY) + ''.join(thin(400, 320, *pol(400, 320, 60, a), GREY, 4) for a in range(0, 360, 60))
    + arrow(400, 475, 230, 475) + T(300, 520, 'wheel pushes road back', 's') + arrow(400, 405, 590, 405) + T(640, 360, 'road pushes', 's') + T(640, 386, 'wheel forward', 's'))
def oiled_hinge(label): return hinge(400, 360, 1.3) + oil_can(180, 80, 1.2) + drop(445, 150, 1.2, '#f2a516') + drop(445, 215, 1.0, '#f2a516') + T(400, 560, label, 's')
put(U1, 'term.8', oiled_hinge('a drop of oil on the hinge'))
def energy_bar(x, y, h, f): return rect(x, y - h, 50, h, f, 3)
put(U1, 'term.9', ground(500) + cycle(210, 500, .62) + cycle(590, 500, .62) + T(210, 540, 'slow', 't') + T(590, 540, 'fast', 't')
    + energy_bar(185, 330, 40, BLUE) + energy_bar(565, 330, 150, BLUE) + T(210, 365, 'movement', 's') + T(590, 365, 'movement', 's') + T(400, 60, 'energy of movement', 't'))
def heat(x, y, h=90, col=RED): return wl([(x + 9 * math.sin(i / 12), y - i) for i in range(0, h + 1, 4)], col, 5)
put(U1, 'term.10', f'<circle cx="400" cy="590" r="340" fill="#fff" stroke="{INK}" stroke-width="14"/>' + rect(330, 178, 140, 62, '#c9a06a', 8) + T(400, 218, 'brake pad', 's')
    + ''.join(heat(x, 250 - dy) for x, dy in ((280, 0), (320, -10), (480, -10), (520, 0))) + T(400, 330, 'wheel rim', 't') + T(400, 60, 'rubbing makes heat', 's'))
put(U1, 'term.11', ground(380) + f'<path class="o" d="M-150,0 L150,0 L150,-28 L-150,-10Z" fill="#8a5a2b" transform="translate(400 372)"/>'
    + f'<path class="o n" d="M370,355 Q410,270 470,350" style="stroke-width:12;stroke:#e8593b"/>' + dashed([(250, 362), (250, 344), (330, 344)], RED, 4)
    + T(270, 250, 'heel worn thin', 's', 'start') + arrow(280, 265, 262, 340))
put(U1, 'term.15', ground(440) + thin(150, 410, 150, 470, RED, 6) + T(150, 395, 'brake', 's') + dashed([(150, 455), (600, 455)], INK, 5) + cycle(660, 440, .55)
    + arrow(60, 420, 120, 420) + thin(600, 440, 600, 470, GREEN, 6) + T(520, 520, 'braking distance', 't'))
put(U1, 'term.16', rect(200, 80, 400, 440, '#fff', 12) + ''.join(circ(200, 120 + k * 50, 8, GREY) for k in range(8)) + rect(200, 80, 40, 440, '#4aa3df', 12)
    + T(420, 190, '4 + 5 + 6', 't') + T(420, 270, '= 15', 't') + T(420, 360, '15 ÷ 3 = 5', 't') + T(420, 450, 'the average', 's'))
put(U1, 'expl.0', thin(400, 90, 400, 540, GREY, 3) + rect(40, 250, 320, 110, '#f1dcaa', 8) + coin(120, 225, 34) + arrow(165, 225, 300, 225) + arrow(300, 395, 150, 395)
    + T(200, 160, 'touching the board', 's') + T(225, 440, 'friction slows it', 's') + mango(600, 230, .9) + arrow(600, 310, 600, 450) + T(600, 160, 'empty air', 's') + T(600, 500, 'nothing rubs it', 's'))
put(U1, 'expl.2', ground(420) + lever_bar(270, 335, 215, 150, 34, '#5a6aa8') + poly([(245, 325), (295, 335), (378, 418), (300, 420), (248, 372)], '#e8593b')
    + arrow(380, 455, 230, 455) + T(300, 505, 'foot pushes floor back', 's') + arrow(400, 380, 560, 380) + T(560, 340, 'floor pushes foot forward', 's') + T(400, 60, 'walking uses friction', 't'))
def mark(x, y, col): return circ(x, y, 15, col)
put(U1, 'expl.4', cycle(400, 500, 1.3) + mark(250, 500, GREEN) + mark(550, 500, GREEN) + mark(550, 358, GREEN) + mark(354, 452, GREEN) + mark(465, 284, GREEN)
    + mark(250, 429, RED) + mark(550, 429, RED) + mark(302, 429, RED) + mark(120, 90, GREEN) + T(145, 98, 'want friction: tyres, brakes, pedals, grips', 's', 'start')
    + mark(120, 140, RED) + T(145, 148, 'want less: axles, chain', 's', 'start'))
put(U1, 'expl.5', sc(cycle(0, 0, 1), 400, 215, .5) + heat(484, 150, 50) + heat(510, 150, 50)
    + T(240, 270, 'start', 't') + energy_bar(180, 520, 200, BLUE) + energy_bar(250, 520, 15, RED) + T(205, 555, 'movement', 's') + T(275, 585, 'heat', 's')
    + T(560, 270, 'braking', 't') + energy_bar(500, 520, 40, BLUE) + energy_bar(570, 520, 175, RED) + T(525, 555, 'movement', 's') + T(595, 585, 'heat', 's'))
def shake(x, y): return circ(x, y, 14, '#e8593b') + ''.join(thin(x + dx, y + dy, x + dx * 1.6, y + dy * 1.6, INK, 3) for dx, dy in ((-20, 0), (20, 0), (0, -20), (0, 20)))
put(U1, 'expl.6', title('Zoomed in: rough all over') + rect(80, 120, 640, 100, '#c9ced8', 4)
    + poly([(80, 220), (720, 220), (720, 250)] + [(x, y) for x, y in ((650, 300), (590, 255), (525, 268), (460, 252), (400, 300), (340, 255), (275, 268), (210, 252), (150, 300), (100, 255))], '#c9ced8')
    + poly([(80, 480), (720, 480), (720, 340)] + [(x, y) for x, y in ((650, 300), (590, 345), (525, 332), (460, 348), (400, 300), (340, 345), (275, 332), (210, 348), (150, 300), (100, 345))], '#e0a66a')
    + shake(150, 300) + shake(400, 300) + shake(650, 300) + T(400, 440, 'touching only at a few peaks', 's') + T(400, 520, 'atoms at the peaks shake and grip', 's'))
def step_path(): return 'M40,480 L40,420 Q120,456 200,420 L200,350 Q280,386 360,350 L360,280 Q440,316 520,280 L520,480Z'
put(U1, 'expl.7', f'<path class="o" d="{step_path()}" fill="#b9b4a8"/>' + rect(610, 410, 150, 70, '#b9b4a8', 4) + T(675, 520, 'new step', 's') + T(280, 520, 'old steps: worn dip', 's')
    + arrow(320, 200, 280, 380) + T(320, 180, 'dip made by feet', 's') + T(400, 60, 'friction wears stone', 't'))
def hull(x, y): return f'<path class="o" d="M{x-110},{y-20} L{x+110},{y-20} L{x+80},{y+35} L{x-80},{y+35}Z" fill="#c9a06a"/>' + thin(x, y - 20, x, y - 110, INK, 5) + poly([(x, y - 110), (x + 70, y - 40), (x, y - 40)], '#fff')
put(U1, 'expl.8', water(0, 250, 800, 350) + thin(400, 90, 400, 540, GREY, 3) + fish(210, 380, .5) + arrow(260, 460, 380, 460) + T(300, 505, 'drag pulls back', 's') + T(210, 160, 'gliding fish', 's')
    + hull(600, 280) + arrow(600, 320, 600, 410) + arrow(600, 250, 600, 150) + T(600, 130, 'upthrust', 's') + T(600, 450, 'gravity', 's') + T(600, 560, 'floating boat', 's'))
def towel_dip(x, y): return path(f'M{x-190},{y} L{x-90},{y} Q{x},{y+70} {x+90},{y} L{x+190},{y} L{x+190},{y+90} L{x-190},{y+90}Z', '#e8805a')
put(U1, 'expl.9', thin(400, 90, 400, 540, GREY, 3) + towel_dip(200, 380) + circ(200, 380, 40, BLUE) + T(200, 300, 'towel: a dip', 's') + T(200, 520, 'soft, so it squashes', 's')
    + rect(410, 380, 380, 90, '#d8d2c4', 2) + circ(600, 340, 40, BLUE) + T(600, 270, 'hard tile: no dip', 's') + T(600, 520, 'does not squash', 's'))
put(U1, 'story.4', ground(470) + rect(0, 440, 800, 32, STEEL, 2) + circ(300, 310, 130, '#2a2f45') + circ(300, 310, 75, STEEL) + circ(300, 310, 14, GREY) + ''.join(thin(300, 310, *pol(300, 310, 72, a), GREY, 4) for a in range(0, 360, 45))
    + path('M740,60 L740,300 Q740,330 700,350 L620,425', 'none', 22, '#c9ced8') + ''.join(dot(610 + 14 * k, 420 + (k % 2) * 6, 5, '#e0a64a') for k in range(4))
    + ''.join(drop(x, y, .45) for x, y in ((500, 150), (560, 230), (650, 170), (460, 330), (700, 260))) + T(660, 520, 'sand on the wet rail', 's') + T(500, 400, 'wheel', 's'))

# ---------- sci.forces.simple-machines.L5 ----------
U2 = 'sci.forces.simple-machines.L5'
put(U2, 'term.0', rect(480, 282, 260, 36, '#fff', 3) + lever_bar(215, 380, 640, 168, 24, STEEL) + lever_bar(215, 220, 640, 432, 24, STEEL) + circ(400, 300, 16, YEL)
    + circ(195, 395, 42, RED) + circ(195, 395, 20, CREAM) + circ(195, 205, 42, RED) + circ(195, 205, 20, CREAM) + T(600, 500, 'cutting card', 's'))
def ramp_icon(x, y): return poly([(x - 90, y + 70), (x + 90, y + 70), (x + 90, y - 50)], '#e0a66a')
def lever_icon(x, y): return lever_bar(x - 100, y + 20, x + 100, y - 30, 16) + tri(x, y + 6, 50, 64, GREY)
def wheel_icon(x, y): return circ(x, y, 70, '#fff') + ''.join(thin(x, y, *pol(x, y, 68, a), INK, 4) for a in range(0, 360, 60)) + circ(x, y, 12, GREY)
put(U2, 'term.1', ramp_icon(150, 300) + lever_icon(400, 300) + wheel_icon(650, 280) + T(150, 430, 'ramp', 't') + T(400, 430, 'lever', 't') + T(650, 430, 'wheel', 't'))
def seesaw(): return lever_bar(120, 320, 680, 320, 22) + tri(400, 335, 90, 110) + rect(100, 262, 70, 58, '#4aa3df', 6) + rect(630, 262, 70, 58, '#e8593b', 6) + ground(445)
put(U2, 'term.3', seesaw() + arrow(400, 170, 400, 320) + T(400, 140, 'the middle stand', 's'))
put(U2, 'term.17', seesaw() + arrow(400, 520, 400, 460) + T(400, 560, 'fulcrum', 't') + T(135, 235, 'one end', 's') + T(665, 235, 'other end', 's'))
def pencil_ruler(hexa, coins=(), table=False, cm=30):
    b = ''
    if table: b += ground(440)
    px, py = 400, 410
    b += (poly([pol(px, py, 30, a) for a in range(0, 360, 60)], YEL) if hexa else circ(px, py, 30, YEL)) + circ(px, py, 10, '#8a5a2b')
    if table: b += rect(330, 424, 140, 14, '#f6e6a3', 2)
    b += hruler(100, 322, 600, cm, 52)
    for cx, n in coins: b += ''.join(rect(cx - 24, 322 - 12 * k, 48, 12, '#f2c14e', 3) for k in range(1, n + 1))
    return b
put(U2, 'term.4', pencil_ruler(False) + T(400, 520, 'ruler on a pencil', 's'))
put(U2, 'term.6', f'<ellipse class="o" cx="400" cy="380" rx="200" ry="70" fill="{STEEL}"/>' + f'<ellipse class="o" cx="400" cy="380" rx="150" ry="48" fill="none"/>' + arrow(400, 140, 400, 330) + T(400, 110, 'push down', 't') + T(400, 500, 'tin lid', 's'))
put(U2, 'term.9', rect(110, 282, 520, 36, '#b9803f', 4) + circ(110, 300, 22, GREY) + ''.join(arrow(x, 400, x, 328) + T(x, 440, s, 's') for x, s in ((200, 'near'), (380, 'middle'), (590, 'far')))
    + T(110, 360, 'hinge', 's') + T(400, 100, 'same push, different place', 't'))
def beam_balance(items_l=''): return balance(400, 200, 0, items_l, items_l)
put(U2, 'term.11', beam_balance(coin(0, -18, 20)) + T(400, 80, 'level: both sides equal', 's'))
def steelyard(x, y, s=1):
    b = lever_bar(-250, 0, 300, 0, 16) + thin(0, 0, 0, -100, INK, 4) + circ(0, -105, 10, GREY) + thin(-230, 0, -230, 60, INK, 3) + sc(rect(-30, 0, 60, 60, '#e9c9a0', 8), -230, 60, 1)
    for k in range(1, 6): b += thin(60 + (k - 1) * 58, -10, 60 + (k - 1) * 58, -26, INK, 3) + T(60 + (k - 1) * 58, -36, str(k), 's')
    b += thin(190, 8, 190, 40, INK, 3) + circ(190, 62, 22, GREY)
    return sc(b, x, y, s)
put(U2, 'term.12', steelyard(330, 240, 1.0) + T(100, 400, 'load', 's') + T(520, 400, 'sliding weight', 's') + T(520, 150, 'marked long arm', 's'))
def crowbar(arrows=False):
    b = ground(500) + rect(560, 440, 80, 60, '#c0623c', 4) + poly([(660, 500), (660, 448), (700, 410), (770, 420), (780, 500)], '#b9b4a8') + lever_bar(140, 360, 705, 447, 16, STEEL)
    b += thin(140, 320, 600, 320, RED, 5) + thin(140, 310, 140, 330, RED, 5) + thin(600, 310, 600, 330, RED, 5) + T(370, 300, '100 cm', 's')
    b += thin(600, 392, 705, 392, RED, 5) + thin(705, 382, 705, 402, RED, 5) + T(660, 372, '10 cm', 's')
    if arrows: b += arrow(140, 210, 140, 300) + T(140, 190, '200 N', 's') + barrow(740, 400, 740, 260, GREEN, 24) + T(740, 240, '2,000 N', 's')
    return b
put(U2, 'term.14', crowbar() + T(600, 540, 'brick', 's'))
put(U2, 'term.19', lever_bar(150, 300, 650, 270, 16, STEEL) + lever_bar(150, 300, 650, 330, 16, STEEL) + circ(150, 300, 16, GREY) + circ(665, 300, 22, '#e8593b')
    + arrow(400, 200, 400, 278) + arrow(400, 400, 400, 322) + T(400, 170, 'fingers press', 's') + T(150, 360, 'fulcrum', 's') + T(640, 380, 'grip', 's'))
put(U2, 'term.20', ground(450) + path('M290,255 L570,255 L530,345 L330,345Z', STEEL) + path('M320,255 Q420,150 540,255Z', '#e0c27a') + lever_bar(300, 320, 90, 360, 14) + lever_bar(330, 345, 300, 450, 12) + lever_bar(550, 300, 590, 395, 14)
    + circ(590, 395, 55, '#2a2f45') + circ(590, 395, 24, STEEL) + T(420, 520, 'wheelbarrow of sand', 's'))
put(U2, 'term.21', ground(520) + rect(50, 440, 210, 90, '#b9b4a8', 6) + f'<ellipse class="o" cx="155" cy="440" rx="105" ry="22" fill="#4a4a60"/>' + poly([(470, 520), (500, 520), (490, 290), (480, 290)], BROWN) + poly([(450, 250), (470, 290), (500, 290), (520, 250), (500, 250), (485, 275), (470, 250)], BROWN)
    + lever_bar(130, 330, 570, 255, 18, '#8a5a2b') + circ(485, 275, 9, GREY) + thin(130, 330, 130, 440, INK, 3) + f'<path class="o" d="M105,440 L155,440 L150,480 L110,480Z" fill="{STEEL}"/>' + circ(570, 295, 28, '#8f8f98') + thin(570, 255, 570, 270, INK, 3)
    + T(400, 80, 'palmyra beam by a well', 't') + T(580, 350, 'stone', 's'))
put(U2, 'term.31', lever_bar(90, 300, 560, 300, 26, GREY) + f'<ellipse class="o" cx="330" cy="300" rx="60" ry="170" fill="#fff"/>' + ''.join(thin(330, 300, 330 + 58 * math.sin(math.radians(a)), 300 - 168 * math.cos(math.radians(a)), INK, 4) for a in range(0, 360, 45))
    + circ(330, 300, 22, GREY) + T(120, 360, 'rod', 's') + T(330, 520, 'wheel on a rod', 's'))
put(U2, 'term.32', ground(540) + rect(270, 470, 260, 70, '#b9b4a8', 6) + rect(290, 170, 18, 310, BROWN, 2) + rect(492, 170, 18, 310, BROWN, 2) + rect(280, 150, 240, 28, BROWN, 4) + thin(400, 178, 400, 215, INK, 5) + circ(400, 255, 42, STEEL) + circ(400, 255, 10, GREY)
    + thin(360, 255, 360, 430, '#8a5a2b', 5) + thin(440, 255, 440, 480, '#8a5a2b', 5) + rect(335, 430, 50, 45, '#c9ced8', 6) + arrow(440, 400, 440, 520) + T(465, 440, 'pull down', 's', 'start') + T(300, 110, 'rope over a pulley', 't', 'start'))
def gear(x, y, n, rot, ro=125, ri=103):
    pts = []
    for k in range(n):
        a = rot + k * 360 / n; w = 360 / n
        pts += [pol(x, y, ri, a - .45 * w), pol(x, y, ro, a - .25 * w), pol(x, y, ro, a + .25 * w), pol(x, y, ri, a + .45 * w)]
    return poly([(round(px), round(py)) for px, py in pts], STEEL) + circ(x, y, 22, GREY)
put(U2, 'term.33', gear(285, 300, 12, 90) + gear(515, 300, 12, 90 + 15) + T(400, 520, 'toothed wheels', 's'))
put(U2, 'term.34', ground(480) + poly([(110, 480), (520, 240), (520, 480)], '#e0a66a') + rect(520, 240, 230, 240, '#b9b4a8', 4) + sc(rect(-48, -46, 96, 30, '#4aa3df', 4) + circ(-28, -12, 12, '#2a2f45') + circ(28, -12, 12, '#2a2f45'), 294, 372, 1).replace('scale(1)', 'rotate(-30.3) scale(1)')
    + arrow(330, 300, 410, 255) + T(630, 210, 'platform', 's') + T(220, 540, 'ramp', 's'))
put(U2, 'term.35', ground(520) + rect(300, 260, 200, 260, '#b9803f', 6) + f'<ellipse class="o" cx="400" cy="260" rx="100" ry="28" fill="#e0c27a"/>' + thin(400, 290, 400, 400, INK, 4) + thin(400, 360, 330, 470, INK, 3) + poly([(372, 215), (428, 215), (400, 330)], STEEL)
    + arrow(400, 90, 400, 205) + T(400, 70, 'hit', 's') + T(560, 400, 'log splits', 's', 'start'))
put(U2, 'term.36', sc(f'<ellipse class="o" cx="0" cy="-200" rx="80" ry="26" fill="{STEEL}"/>' + thin(-45, -200, 45, -200, INK, 6) + rect(-34, -190, 68, 300, STEEL, 4) + ''.join(thin(-34, y + 14, 34, y - 14, INK, 4) for y in range(-150, 110, 34))
    + poly([(-34, 110), (34, 110), (0, 175)], STEEL), 400, 310, 1.0) + T(560, 330, 'spiral thread', 's', 'start'))
put(U2, 'term.37', oiled_hinge('a drop of oil on a hinge'))
put(U2, 'term.38', title('Work put in') + rect(110, 230, 500, 100, '#7ab648', 6) + rect(610, 230, 60, 100, RED, 6) + heat(640, 220, 70) + T(360, 290, 'useful work', 't') + T(640, 380, 'lost as heat', 's') + T(360, 420, 'most of it goes to the job', 's') + T(360, 460, 'a little is lost as heat', 's'))
put(U2, 'term.39', circ(400, 300, 190, '#fff') + ''.join(thin(400, 300, *pol(400, 300, 188, a), INK, 5) for a in range(0, 360, 45)) + circ(400, 300, 75, YEL) + f'<text x="400" y="340" text-anchor="middle" style="font:700 100px sans-serif;fill:#1f2440">?</text>')
put(U2, 'term.41', ground(450) + lever_bar(120, 330, 680, 330, 22) + tri(400, 345, 90, 105) + barrow(200, 130, 200, 300, BLUE, 28) + barrow(600, 300, 600, 130, GREEN, 28) + T(200, 105, 'work in', 't') + T(600, 105, 'work out', 't') + T(400, 520, 'the same amount', 's'))
put(U2, 'term.44', water_mol(400, 230, 2.4) + T(400, 500, 'three atoms joined', 's'))
def door(y, x_arrow, turn_w, label):
    return (rect(80, y - 14, 500, 28, '#b9803f', 4) + circ(80, y, 20, GREY) + arrow(x_arrow, y + 75, x_arrow, y + 20)
            + f'<path class="o n" d="M120,{y-36} A44,44 0 0 1 124,{y+36}" style="stroke-width:{turn_w}"/>' + T(610, y + 8, label, 's', 'start'))
put(U2, 'expl.1', door(130, 150, 3, 'small turn') + door(300, 330, 7, 'bigger turn') + door(470, 560, 12, 'biggest turn'))
put(U2, 'expl.2', pencil_ruler(False, ((250, 3), (550, 1)), cm=16) + T(250, 225, '3 x 4 = 12', 't') + T(550, 225, '1 x 12 = 12', 't') + T(250, 420, '4 cm', 's') + T(550, 420, '12 cm', 's') + T(400, 490, 'pencil at 8 cm', 's'))
put(U2, 'expl.3', sc(beam_balance(coin(0, -18, 20)), -50, 180, .5) + steelyard(500, 300, .75) + T(150, 500, 'two-pan balance', 's') + T(500, 500, 'steelyard', 's') + T(565, 420, 'sliding weight', 's'))
put(U2, 'expl.4', crowbar(True) + T(600, 540, 'brick', 's'))
put(U2, 'expl.15', circ(400, 300, 150, '#c98a46') + circ(400, 300, 40, STEEL) + thin(400, 318, 550, 318, BLUE, 8) + thin(400, 282, 440, 282, RED, 8) + dot(400, 300, 7)
    + T(475, 372, 'long arm: handle', 's') + T(480, 250, 'short arm: shaft', 's') + T(400, 520, 'end-on view of a screwdriver', 's'))
put(U2, 'expl.16', ground(450) + lever_bar(120, 330, 680, 330, 22) + tri(400, 345, 90, 105) + heat(400, 335, 70) + barrow(200, 130, 200, 300, BLUE, 30) + barrow(600, 300, 600, 160, GREEN, 22) + T(200, 105, 'work in', 't') + T(600, 135, 'work out', 't'))
put(U2, 'setup.e1.0', pencil_ruler(True, table=True) + T(400, 520, '15 cm mark over the pencil', 's') + T(400, 270, 'ruler', 's') + T(560, 440, 'tape', 's', 'start'))
put(U2, 'setup.e1.1', pencil_ruler(True, ((320, 3), (520, 1)), table=True) + T(320, 240, '3 coins', 's') + T(520, 240, '1 coin', 's') + arrow(560, 290, 640, 290) + arrow(480, 290, 420, 290)
    + thin(320, 490, 400, 490, RED, 5) + thin(320, 480, 320, 500, RED, 5) + thin(400, 480, 400, 500, RED, 5) + T(360, 535, '4 cm', 's'))
put(U2, 'setup.e1.2', tablet(130, 150, 135, [['', 'coins', 'cm', 'coins x cm'], ['left', '3', '4', '12'], ['right', '1', '12', '12']], 70) + f'<ellipse class="o n" cx="{130+135*3.5}" cy="255" rx="55" ry="28" style="stroke:{RED}"/>' + f'<ellipse class="o n" cx="{130+135*3.5}" cy="325" rx="55" ry="28" style="stroke:{RED}"/>' + T(400, 460, 'coins x distance on each side', 's'))
put(U2, 'setup.e2.0', rect(100, 130, 600, 340, '#fff', 8) + rect(180, 285, 440, 30, '#e0a66a', 6) + ''.join(circ(180 + 22 * k + 22, 300, 5, CREAM) for k in range(0, 19) if k != 4) + circ(290, 300, 14, '#f2c14e') + dot(190, 300, 9, RED) + dot(610, 300, 9, RED)
    + T(290, 360, 'pivot at 5 cm', 's') + T(190, 240, 'dot', 's') + T(610, 240, 'dot', 's') + T(400, 440, 'card taped to paper', 's'))
put(U2, 'setup.e2.2', tablet(110, 160, 145, [['pivot at', 'short arm', 'long arm', 'long ÷ short'], ['5 cm', '5', '15', '3'], ['8 cm', '8', '12', '1.5'], ['10 cm', '10', '10', '1']], 62) + T(400, 480, 'measure each time', 's'))

# ---------- sci.forces.stretching-springs.L5 ----------
U3 = 'sci.forces.stretching-springs.L5'
def weight(x, y, s, w=70, h=50): return rect(x - w / 2, y, w, h, '#8f8f98', 6) + T(x, y + h * .65, s, 's')
def band_cup(x, top, h, lvl=0.0):
    """band hanging from the ceiling at y=top with a cup at its lower end; returns the body and the y of the cup rim"""
    return thin(x, top - 24, x, top, INK, 5) + band(x, top, h) + thin(x, top + h + 26, x, top + h + 50, INK, 4) + cup(x, top + h + 50, 70, 60, lvl), top + h + 50
def scale_tube(x, y, ptr, nums=True, unit=''):
    """spring-scale tube: ring above y, tube from y to y+240, pointer on the slot at ptr (0..1)"""
    b = circ(x, y - 22, 16, GREY) + rect(x - 36, y, 72, 240, '#fff', 8) + rect(x - 8, y + 20, 16, 200, '#c9ced8', 4)
    for k in range(6):
        yy = y + 30 + k * 36; b += thin(x + 8, yy, x + 22, yy, INK, 3) + (T(x + 52, yy + 7, f'{k}{unit}', 's') if nums else '')
    return b + poly([(x - 10, y + 30 + ptr * 180 - 12), (x + 20, y + 30 + ptr * 180), (x - 10, y + 30 + ptr * 180 + 12)], RED) + thin(x, y + 240, x, y + 270, INK, 5)
put(U3, 'term.0', ceiling(60, 740, 120) + vruler(60, 140, 300, 10) + thin(200, 120, 200, 150, INK, 5) + band(200, 150, 100) + T(200, 480, 'before', 't')
    + vruler(440, 140, 300, 10) + thin(600, 120, 600, 150, INK, 5) + band(600, 150, 220) + bag(600, 400, .7) + thin(600, 376, 600, 392, INK, 3) + T(600, 480, 'after', 't'))
put(U3, 'term.1', ceiling(200, 600, 120) + vruler(240, 140, 360, 10) + thin(400, 120, 400, 160, INK, 5) + band(400, 160, 180) + T(400, 520, 'band on a hook, ruler beside', 's'))
def scale_with_bag(x, y, ptr): return scale_tube(x, y, ptr) + bag(x, y + 330, 1.1)
put(U3, 'term.2', scale_with_bag(400, 100, .55) + T(400, 560, 'bag on a spring scale', 's'))
put(U3, 'term.24', scale_with_bag(400, 100, .55) + T(400, 560, 'bag on a spring balance', 's'))
put(U3, 'term.12', scale_tube(400, 120, .45) + T(190, 120, 'ring', 's') + arrow(240, 125, 375, 102) + T(190, 310, 'pointer', 's') + arrow(250, 300, 388, 290) + T(640, 190, 'numbered marks', 's') + T(400, 520, 'tube scale', 't'))
put(U3, 'term.3', ceiling(60, 740, 120) + thin(220, 120, 220, 150, INK, 5) + band(220, 150, 230) + bag(220, 430, .7) + thin(220, 406, 220, 422, INK, 3) + T(220, 530, 'stretched by a bag', 's')
    + thin(580, 120, 580, 150, INK, 5) + band(580, 150, 100) + dashed([(500, 250), (660, 250)], RED, 4) + T(580, 340, 'back to the first length', 's'))
put(U3, 'term.6', rect(300, 110, 200, 380, '#fff', 10) + rect(304, 318, 192, 168, '#7cc4ee', 4) + ''.join(thin(300, 486 - v * .84, 350, 486 - v * .84, INK, 3) + T(420, 493 - v * .84, str(v), 's') for v in (100, 200, 300, 400)) + T(560, 300, 'millilitres', 's') + T(400, 540, 'measuring cup', 's'))
put(U3, 'term.7', tablet(180, 130, 220, [['water', 'stretch'], ['100 ml', '1 cm'], ['200 ml', '2 cm'], ['400 ml', '4 cm']], 70) + T(400, 480, 'double the water, double the stretch', 's'))
put(U3, 'term.8', ceiling(60, 740, 120) + ''.join(spring(x, 120, L, 30, 8) + weight(x, 120 + L, f'{n} N', 70, 46) for x, L, n in ((200, 120, 1), (400, 160, 2), (600, 200, 3))) + T(400, 520, 'more load, more stretch', 's'))
put(U3, 'term.9', thin(150, 450, 150, 120, INK, 5) + thin(150, 450, 650, 450, INK, 5) + ''.join(circ(x, y, 13, RED) for x, y in ((230, 408), (330, 335), (430, 278), (530, 205), (620, 150))) + T(150, 100, 'stretch', 's') + T(650, 490, 'pull', 's'))
put(U3, 'term.10', ceiling(60, 740, 120) + spring(250, 120, 120, 44, 6, INK, 12) + weight(250, 240, '1 N', 70, 46) + spring(550, 120, 230, 24, 10, INK, 4) + weight(550, 350, '1 N', 70, 46) + T(250, 340, 'thick: stretches less', 's') + T(550, 460, 'thin: stretches more', 's'))
pen = rect(140, 250, 440, 90, '#4aa3df', 20) + poly([(580, 250), (680, 296), (580, 340)], STEEL) + rect(100, 270, 40, 50, GREY, 6) + rect(250, 270, 240, 50, '#fff', 8)
put(U3, 'term.11', pen + wl([(260 + i * 20, 275 + (30 if i % 2 else 0) + (5 if i % 2 == 0 else -5)) for i in range(12)], INK, 5) + T(370, 210, 'coil spring', 's') + arrow(370, 222, 370, 280) + T(400, 440, 'inside a pen', 's'))
put(U3, 'term.13', rect(340, 100, 120, 400, '#fff', 6) + ''.join(thin(340, 140 + 90 * k, 400, 140 + 90 * k, INK, 4) + T(500, 148 + 90 * k, f'{k} N', 's') for k in range(4)) + T(400, 540, 'paper strip scale', 's'))
b14 = band_cup(300, 150, 120)[0]
put(U3, 'term.14', ceiling(60, 740, 120) + b14 + rect(460, 150, 80, 330, '#fff', 4) + thin(460, 320, 540, 320, RED, 6) + T(580, 328, '0', 't') + T(300, 520, 'empty cup, mark at 0', 's'))
put(U3, 'term.18', ceiling(280, 520, 120) + spring(400, 120, 170, 34, 7) + bag(400, 290, 1.2) + arrow(290, 420, 290, 320) + T(290, 460, 'spring pulls up', 's') + arrow(510, 350, 510, 450) + T(510, 490, 'weight pulls down', 's'))
b22, _ = band_cup(250, 150, 150)
put(U3, 'term.22', ceiling(60, 740, 120) + b22 + spring(550, 120, 200, 30, 8) + weight(550, 320, '1 N', 70, 46) + T(250, 520, 'band', 't') + T(550, 520, 'spring', 't'))
put(U3, 'term.23', balance(400, 200, 0, bag(0, -2, .7), rect(-30, -50, 60, 50, '#8f8f98', 6) + T(0, -18, '1 kg', 's')) + T(400, 80, 'bag of rice: level with 1 kg', 's'))
put(U3, 'term.25', thin(250, 100, 520, 100, BROWN, 14) + mango(400, 260, 1.4) + arrow(400, 370, 400, 500) + T(400, 550, 'falling: gravity pulls', 's'))
nugget = ''.join(el(dx, dy, 18, 12, '#f2c14e', ra) for dx, dy, ra in ((-14, -10, 10), (12, -8, -15), (0, -26, 5)))
tinyw = ''.join(circ(dx, -9, 9, STEEL) for dx in (-32, -12, 8, 28))
put(U3, 'term.26', balance(400, 200, 0, nugget, tinyw) + T(400, 80, 'a little gold, tiny weights', 's'))
def pull_arrows(x0, x1, y): return arrow(x0 - 8, y, x0 - 90, y) + arrow(x1 + 8, y, x1 + 90, y)
put(U3, 'term.28', rect(250, 170, 300, 60, STEEL, 6) + dashed([(250, 250), (250, 260), (558, 260), (558, 250)], RED, 3) + pull_arrows(250, 556, 200) + T(400, 300, 'steel: tiny stretch', 's')
    + rect(250, 360, 420, 60, '#e8805a', 6) + arrow(242, 390, 160, 390) + arrow(678, 390, 750, 390) + T(460, 470, 'rubber: big stretch', 's'))
put(U3, 'term.29', ''.join(wl([(x + 30 + i * 6, 300 + (14 if i % 2 else -14) * (1 if 0 < i < 9 else 0)) for i in range(10)], INK, 4) for x in range(110, 560, 110)) + ''.join(circ(x, 300, 32, BLUE) for x in range(110, 700, 110)) + T(400, 440, 'balls joined by tiny springs', 's'))
put(U3, 'term.31', water_mol(400, 230, 2.4) + T(400, 500, 'three atoms joined: a water molecule', 's'))
grid = ''.join(thin(150 + 100 * i, 150, 150 + 100 * i, 450, INK, 4) for i in range(6)) + ''.join(thin(150, 150 + 100 * j, 650, 150 + 100 * j, INK, 4) for j in range(4))
put(U3, 'term.32', grid + ''.join(circ(150 + 100 * i, 150 + 100 * j, 20, BLUE) for i in range(6) for j in range(4)) + T(400, 520, 'atoms joined by springs in a grid', 's'))
put(U3, 'term.33', el(400, 300, 170, 56, '#bfe3f5') + circ(260, 300, 70, '#e8805a') + circ(540, 300, 70, '#e8805a') + el(400, 300, 100, 48, '#bfe3f5', 0, 'style="stroke:none"') + ''.join(dot(340 + 40 * k, 300 + (-16 if k % 2 else 16) + (k % 3) * 4, 6, BLUE) for k in range(5)) + dot(260, 300, 10) + dot(540, 300, 10) + T(400, 450, 'shared electrons between two atoms', 's'))
put(U3, 'term.34', rect(100, 230, 600, 100, '#fff', 4) + rect(280, 230, 240, 100, '#cdeab0', 0) + ''.join(thin(100 + 100 * k, 230, 100 + 100 * k, 280, INK, 3) + T(100 + 100 * k, 360, str(k), 's') for k in range(7)) + T(400, 190, 'trust this middle part', 's') + T(160, 440, 'least sure', 's') + T(640, 440, 'least sure', 's'))
put(U3, 'term.35', ground(470) + poly([(250, 380), (500, 380), (540, 420), (620, 425), (620, 450), (250, 450)], '#4aa3df') + poly([(330, 380), (400, 320), (470, 320), (500, 380)], '#bfe3f5')
    + ''.join(circ(x, 460, 28, '#2a2f45') + circ(x, 460, 10, GREY) for x in (320, 540)) + wl([(135 + i * 9, 415 + (12 if i % 2 else -12)) for i in range(12)], INK, 5) + rect(235, 395, 14, 40, GREY, 3) + arrow(220, 330, 140, 330) + T(180, 300, 'pulled back', 's'))
def apple(x, y, s=1, ghost=False):
    b = circ(0, 0, 48, '#e8593b') + thin(0, -48, 6, -68, '#6b4a3a', 5) + el(28, -62, 24, 10, '#5fae4a', -20)
    return f'<g opacity="{.35 if ghost else 1}">{sc(b, x, y, s)}</g>'
put(U3, 'term.36', ground(540) + apple(300, 480, 1, True) + apple(300, 160) + arrow(300, 410, 300, 235) + thin(480, 160, 480, 480, INK, 3) + thin(460, 160, 500, 160, INK, 4) + thin(460, 480, 500, 480, INK, 4) + T(540, 330, '1 metre', 't', 'start'))
def stalk(x, bend, h=360):
    pts = f'M{x},520 Q{x + bend * .3},{520 - h * .6} {x + bend},{520 - h}'
    b = f'<path d="{pts}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="{pts}" fill="none" stroke="#7ab648" stroke-width="22" stroke-linecap="round"/>'
    for t in (.25, .5, .75):
        px = (1 - t) ** 2 * x + 2 * t * (1 - t) * (x + bend * .3) + t * t * (x + bend); py = (1 - t) ** 2 * 520 + 2 * t * (1 - t) * (520 - h * .6) + t * t * (520 - h)
        b += thin(px - 13, py, px + 13, py, INK, 3)
    return b
put(U3, 'term.38', ground(520) + stalk(150, -90) + stalk(400, 0) + stalk(650, 90) + arrow(80, 120, 230, 120) + T(155, 100, 'wind', 's') + T(400, 570, 'sways, then springs back straight', 's'))
bs, _ = band_cup(380, 150, 150, .5)
put(U3, 'summary', ceiling(60, 740, 120) + vruler(160, 140, 340, 10) + rect(450, 150, 100, 330, '#fff', 4) + bs + ''.join(thin(450, 190 + 70 * k, 500, 190 + 70 * k, INK, 4) + T(595, 198 + 70 * k, f'{k} N', 's') for k in range(4))
    + T(400, 540, 'band, cup of water, paper scale', 's'))
put(U3, 'expl.4', ceiling(60, 740, 120) + vruler(120, 140, 340, 10) + spring(400, 120, 250, 34, 9) + bag(400, 380, 1.1) + thin(460, 120, 490, 120, RED, 4) + thin(460, 370, 490, 370, RED, 4) + thin(475, 120, 475, 370, RED, 4) + T(520, 250, '7 cm', 't', 'start')
    + T(560, 400, '2 cm = 1 N', 's', 'start') + T(560, 450, '7 ÷ 2 = 3.5 N', 't', 'start'))
sardines = ''.join(sc(el(0, 0, 22, 9, '#b8c4d0') + poly([(20, 0), (32, -8), (32, 8)], '#b8c4d0') + dot(-12, -2, 2.5), bx, by, 1) for bx, by in ((0, 58), (-6, 78), (4, 96)))
put(U3, 'expl.5', scale_tube(400, 100, .55, True, ' kg') + bag(400, 370, 1.3) + sc(sardines, 400, 390, 1.3) + T(400, 560, 'bag of sardines: between 2 and 3 kg', 's'))
put(U3, 'expl.6', ceiling(60, 740, 120) + band(300, 150, 110) + thin(300, 124, 300, 150, INK, 5) + thin(300, 286, 300, 300, INK, 4) + cup(300, 300, 70, 60, .7) + rect(430, 150, 110, 350, '#fff', 4)
    + ''.join(thin(430, 190 + 80 * k, 490, 190 + 80 * k, INK, 4) + T(580, 198 + 80 * k, f'{k} N', 's') for k in range(4)) + ''.join(thin(430, 230 + 80 * k, 460, 230 + 80 * k, INK, 2) + T(500, 237 + 80 * k, f'{k + .5}', 's', 'start') for k in range(3)) + T(400, 560, 'halfway marks: 0.5, 1.5, 2.5 N', 's'))
def hspring(x0, x1, y, n=10, amp=26): return wl([(x0, y)] + [(x0 + (x1 - x0) * (k + .5) / n, y + (amp if k % 2 else -amp)) for k in range(n)] + [(x1, y)], INK, 5)
put(U3, 'expl.8', rect(40, 110, 30, 150, GREY, 3) + hspring(70, 440, 185, 10) + rect(440, 135, 22, 100, '#e8593b', 4) + dashed([(280, 110), (280, 260)], RED, 3) + arrow(430, 285, 330, 285) + T(330, 325, 'spring pulls it back', 's') + T(560, 190, 'stretched', 't')
    + rect(40, 360, 30, 150, GREY, 3) + hspring(70, 200, 435, 7) + rect(200, 385, 22, 100, '#e8593b', 4) + dashed([(280, 360), (280, 510)], RED, 3) + arrow(235, 535, 335, 535) + T(300, 575, 'spring pushes it back', 's') + T(560, 440, 'squashed', 't'))
def wire_stack(x, h, load, mode):
    b = rect(x - 40, 96, 80, 14, GREY, 3) + (thin(x, 110, x, 110 + h, INK, 4) if mode == 'straight' else '')
    if mode == 'neck':
        b += thin(x, 110, x, 110 + h * .45, INK, 4) + poly([(x - 2, 110 + h * .45), (x + 2, 110 + h * .45), (x + 1, 110 + h * .55), (x - 1, 110 + h * .55)], INK) + thin(x, 110 + h * .55, x, 110 + h, INK, 4)
    if mode == 'snap': b += thin(x, 110, x, 110 + h * .45, INK, 4) + thin(x, 110 + h * .6, x, 110 + h * .7, INK, 4)
    return b + weight(x, 110 + h + (120 if mode == 'snap' else 0), load, 80, 50)
put(U3, 'expl.10', wire_stack(150, 220, '1 N', 'straight') + wire_stack(400, 260, '2 N', 'neck') + wire_stack(650, 220, '3 N', 'snap') + T(150, 540, 'stretches', 's') + T(400, 540, 'thin neck forms', 's') + T(650, 540, 'snaps at the neck', 's'))
def axes(x0=150, y0=450, x1=650, y1=120, xl='pull', yl='stretch'): return thin(x0, y0, x0, y1, INK, 5) + thin(x0, y0, x1, y0, INK, 5) + T(x0, y1 - 20, yl, 's') + T(x1, y0 + 40, xl, 's')
put(U3, 'expl.11', axes() + thin(150, 450, 640, 170, BLUE, 8) + path('M150,450 C250,448 290,420 380,330 S520,200 640,190', 'none', 8, RED) + thin(200, 130, 250, 130, BLUE, 8) + T(262, 138, 'steel spring: straight line', 's', 'start') + thin(200, 175, 250, 175, RED, 8) + T(262, 183, 'rubber band: S-shaped', 's', 'start'))
def chalk_band(x, h, label, mark_ys):
    return (thin(x, 120, x, 150, INK, 5) + band(x, 150, h) + rect(x - 85, 150, 14, 260, '#2a5a44', 3) + ''.join(thin(x - 71, y, x - 40, y, '#fff', 3) for y in mark_ys)
            + thin(x, 150 + h + 26, x, 150 + h + 44, INK, 3) + bag(x, 150 + h + 44, .6) + T(x, 480, label, 's'))
put(U3, 'expl.12', ceiling(60, 740, 120) + chalk_band(180, 120, 'just hung', (296,)) + chalk_band(400, 134, 'after a minute', (296, 310)) + chalk_band(620, 150, 'after an hour', (296, 310, 326)) + T(400, 550, 'chalk marks show the slow creep', 's'))
def dial_scale(x, reading, label):
    return (thin(x, 120, x, 160, INK, 5) + circ(x, 230, 70, '#fff') + ''.join(thin(*pol(x, 230, 62, a), *pol(x, 230, 52, a), INK, 3) for a in range(-120, 121, 40)) + thin(x, 230, *pol(x, 230, 50, reading), RED, 6) + circ(x, 230, 8, RED)
            + thin(x, 300, x, 330, INK, 5) + bag(x, 330, 1.1) + T(x, 540, label, 's'))
put(U3, 'expl.13', ceiling(60, 740, 120) + thin(400, 90, 400, 520, GREY, 3) + dial_scale(200, 80, 'Earth: reads 1 kg') + dial_scale(600, -70, 'Moon: reads about 1/6 kg') + T(200, 470, 'same bag', 's') + T(600, 470, 'same bag', 's'))
def thick_wire(x, L, w, stretch, lab): return rect(x - 40, 96, 80, 14, GREY, 3) + thin(x, 110, x, 110 + L, INK, w) + weight(x, 110 + L, '1 N', 70, 46) + T(x, 110 + L + 90, lab, 's') + T(x, 110 + L + 120, stretch, 's')
put(U3, 'expl.14', thick_wire(150, 150, 4, 'stretches 0.5 mm', '1 m thin') + thick_wire(400, 300, 4, 'stretches 1 mm', '2 m thin') + thick_wire(650, 150, 14, 'stretches 0.25 mm', '1 m thick'))
put(U3, 'expl.15', thin(220, 340, 220, 500, INK, 14) + thin(580, 340, 580, 500, INK, 14) + path('M150,330 Q400,352 650,330 L650,308 Q400,330 150,308Z', '#c98a46') + rect(340, 260, 120, 40, '#4aa3df', 4) + thin(350, 280, 450, 280, '#fff', 3) + arrow(400, 400, 400, 340) + T(400, 440, "table's push up", 's') + T(400, 120, 'the table top bends a tiny bit', 't') + T(400, 560, '(bend drawn much bigger than real)', 's'))
put(U3, 'expl.16', path('M50,200 C130,80 210,320 290,170 S380,110 400,190', 'none', 6) + circ(205, 215, 30, 'none').replace('fill="none"', 'fill="none" style="stroke:#e8593b"') + arrow(240, 200, 450, 160) + T(220, 290, 'a smooth curve', 's')
    + circ(600, 160, 100, '#fff') + thin(520, 190, 680, 130, INK, 6) + T(600, 300, 'zoomed: nearly straight', 's')
    + circ(300, 440, 38, BLUE) + circ(500, 440, 38, BLUE) + hspring(338, 462, 440, 8, 18) + T(400, 530, 'two atoms joined, like a spring', 's'))
def graph_tri(): return axes(120, 450, 420, 150, 'stretch', 'pull') + poly([(120, 450), (360, 450), (360, 227)], '#f6c744') + thin(120, 450, 400, 190, BLUE, 6)
put(U3, 'expl.17', graph_tri() + T(300, 400, 'area = stored energy', 's') + poly([(520, 450), (590, 450), (590, 380)], '#f6c744') + T(555, 490, 'stretch 1', 's') + poly([(640, 450), (780, 450), (780, 310)], '#f6c744') + T(710, 490, 'stretch 2', 's') + T(655, 250, 'double the stretch,', 's') + T(655, 278, 'four times the area', 's'))
put(U3, 'expl.18', rect(60, 120, 480, 300, '#fff', 12) + T(300, 210, 'ceiiinosssttuv', 't') + arrow(300, 240, 300, 300) + T(300, 370, 'ut tensio sic vis', 't') + spring(650, 120, 200, 30, 7) + weight(650, 320, '', 70, 46) + T(650, 440, 'Hooke', 's') + T(300, 480, 'as the stretch, so the pull', 's'))
b0, _ = band_cup(400, 150, 110, .4)
put(U3, 'setup.e2.0', ceiling(60, 740, 120) + b0 + vruler(250, 140, 340, 10) + thin(300, 286, 520, 286, RED, 4) + T(540, 292, 'mark the end', 's', 'start') + T(400, 560, 'one band and a cup', 's'))
put(U3, 'setup.e2.1', ceiling(60, 740, 120) + thin(400, 96, 400, 150, INK, 5) + band(400, 150, 100) + band(400, 280, 100, 18, '#4aa3df') + thin(400, 406, 400, 440, INK, 4) + cup(400, 440, 70, 60, .5) + T(400, 560, 'two bands joined end to end', 's'))
put(U3, 'setup.e2.2', ceiling(60, 740, 120) + thin(400, 96, 400, 130, INK, 5) + thin(400, 130, 330, 160, INK, 4) + thin(400, 130, 470, 160, INK, 4) + band(330, 160, 150) + band(470, 160, 150, 18, '#4aa3df') + thin(330, 336, 400, 380, INK, 4) + thin(470, 336, 400, 380, INK, 4) + cup(400, 380, 70, 60, .5) + T(400, 560, 'two bands side by side, one cup', 's'))

# ---------- sci.frontiers.human-enhancement.L5 ----------
U4 = 'sci.frontiers.human-enhancement.L5'
def hill(x, y, w, h, f='#7ab648'): return f'<path class="o" d="M{x-w},{y} Q{x},{y-h*1.6} {x+w},{y} Z" fill="{f}"/>'
def binoculars(x, y, s=1):
    b = ''.join(rect(dx - 38, -90, 76, 150, '#4a4a60', 18) + rect(dx - 52, 40, 104, 70, '#2a2f45', 12) + circ(dx, 110, 36, SKY) for dx in (-60, 60)) + rect(-30, -40, 60, 30, GREY, 8)
    return sc(b, x, y, s)
put(U4, 'term.2', ground(500) + hill(620, 500, 220, 130) + hill(520, 500, 150, 70, '#5fae4a') + binoculars(180, 280, 1) + dashed([(250, 340), (540, 400)], INK, 4) + T(600, 330, 'far hill', 's') + T(180, 530, 'binoculars', 's'))
put(U4, 'term.3', f'<path d="M230,120 L230,300 C230,420 330,480 480,430" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="M230,120 L230,300 C230,420 330,480 480,430" fill="none" stroke="#3a3f5c" stroke-width="30" stroke-linecap="round"/>'
    + rect(210, 90, 40, 60, GREY, 6) + T(310, 540, 'running blade', 's') + rect(600, 90, 30, 250, GREY, 6) + path('M590,340 L690,340 Q730,345 730,385 L730,420 L560,420 Q560,360 590,340Z', '#c9a06a') + T(630, 480, 'everyday foot', 's'))
put(U4, 'term.12', rect(100, 110, 600, 370, '#c0623c', 4) + T(400, 170, 'SCHOOL', 't') + rect(350, 230, 100, 150, '#6b4a3a', 4) + circ(430, 310, 6, YEL) + rect(300, 380, 200, 100, STEEL, 2)
    + rect(240, 420, 60, 60, STEEL, 2) + rect(180, 450, 60, 30, STEEL, 2) + poly([(500, 380), (700, 480), (500, 480)], '#e0a66a') + T(210, 520, 'steps', 's') + T(620, 520, 'ramp', 's'))
def helix(x, y, L, amp=34, wlen=90, rungs=True, cols=(RED, BLUE, GREEN, YEL), horizontal=True):
    b = ''
    if rungs:
        for i, xx in enumerate(range(0, int(L) + 1, int(wlen / 4))):
            ph = 2 * math.pi * xx / wlen; y1, y2 = y + amp * math.sin(ph), y - amp * math.sin(ph)
            b += thin(x + xx, y1, x + xx, y2, cols[i % len(cols)], 7)
    return b + wl(sine(x, y, L, amp, wlen, 0, 4), INK, 6) + wl(sine(x, y, L, -amp, wlen, 0, 4), INK, 6)
put(U4, 'term.14', circ(400, 300, 220, '#d6ecc4') + circ(400, 300, 120, '#bfe3f5') + helix(300, 300, 200, 30, 80) + circ(380, 300, 26, 'none').replace('fill="none"', 'fill="none" style="stroke:#e8593b"') + T(400, 470, 'one small edit on one strand', 's') + T(400, 60, 'a cell', 't'))
put(U4, 'term.15', ''.join(circ(110 + 80 * k, 220, 28, BLUE) for k in range(8)) + ''.join(circ(110 + 80 * k, 400, 28, ORG if k == 4 else BLUE) for k in range(8)) + T(400, 330, 'copy with one bead changed', 's'))
def disc(x, y, s=1): return sc(el(0, 0, 18, 18, RED) + el(0, 0, 7, 7, '#b83a26'), x, y, s)
def bez(t): return tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d for a, b, c, d in ((80, 250, 550, 720), (300, 200, 400, 300)))
put(U4, 'term.17', tube('M80,300 C250,200 550,400 720,300', 120, '#f4a6b8') + ''.join(disc(*bez(.08 + .14 * k), 1.2) for k in range(7)) + arrow(300, 480, 500, 480) + T(400, 530, 'red discs flowing in a vessel', 's'))
def kidney(x, y, s=1): return sc(path('M0,-60 C70,-75 90,-5 55,45 C35,75 -10,65 -25,35 C-10,22 -12,10 -26,0 C-45,-22 -45,-52 0,-60Z', '#c0623c'), x, y, s)
def bone(x, y, L=260, s=1): return sc(rect(-L / 2, -16, L, 32, '#fff6e0', 10) + ''.join(circ(sx * L / 2, dy, 24, '#fff6e0') for sx in (-1, 1) for dy in (-14, 14)), x, y, s)
put(U4, 'term.18', kidney(150, 300, 1.4) + tube('M230,300 C330,300 360,240 450,240', 14, '#e8593b') + tube('M450,240 C520,240 560,320 560,410', 14, '#e8593b') + drop(330, 280, 1.1, '#e8593b') + bone(580, 440, 220) + T(150, 440, 'kidney', 's') + T(580, 510, 'bone', 's') + T(330, 220, 'a drop of signal', 's'))
put(U4, 'term.19', kidney(150, 250, 1.4) + ''.join(arrow(260, 230 + 30 * k, 360, 230 + 30 * k) for k in range(3)) + T(310, 360, 'message', 's') + bone(570, 250, 220) + ''.join(disc(480 + 40 * k, 360 + (k % 2) * 30, 1.1) for k in range(5)) + T(580, 440, 'new red discs', 's') + T(150, 380, 'kidney', 's'))
put(U4, 'term.20', rect(130, 230, 540, 140, '#fff6e0', 30) + ''.join(circ(sx, dy, 44, '#fff6e0') for sx in (130, 670) for dy in (240, 360)) + rect(290, 255, 240, 90, '#e8593b', 10) + ''.join(dot(310 + 22 * k, 285 + (k % 3) * 22, 6, '#b83a26') for k in range(10)) + T(410, 460, 'soft red marrow inside the bone', 's'))
def syringe(x, y, s=1): return sc(rect(-110, -24, 170, 48, '#fff', 8) + rect(-40, -18, 90, 36, '#bfe3f5', 4) + thin(60, 0, 140, 0, INK, 5) + thin(-110, 0, -150, 0, INK, 6) + rect(-170, -34, 14, 68, GREY, 4), x, y, s)
def no_sign(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{RED}" stroke-width="14"/>' + thin(x - r * .7, y - r * .7, x + r * .7, y + r * .7, RED, 14)
put(U4, 'term.21', syringe(250, 300, .9) + no_sign(250, 300, 140) + f'<ellipse class="o" cx="590" cy="300" rx="170" ry="120" fill="#e0a66a"/><ellipse class="o" cx="590" cy="300" rx="100" ry="58" fill="#7ab648"/><ellipse class="n" cx="590" cy="300" rx="135" ry="90" fill="none" stroke="#fff" stroke-width="3"/>' + T(590, 480, 'running track', 's') + T(250, 480, 'not allowed', 's'))
put(U4, 'setup.e2.1', rect(60, 90, 680, 420, '#a9d6a0', 14) + rect(110, 150, 280, 330, '#fff', 8) + ''.join(thin(130, 200 + 35 * k, 370, 200 + 35 * k, '#bfe3f5', 3) for k in range(8)) + T(250, 180, 'notebook', 's')
    + lever_bar(430, 450, 650, 170, 18, YEL) + poly([(645, 170), (660, 170), (655, 140)], '#e0a66a') + rect(450, 280, 120, 70, '#2a2f45', 12) + f'<text x="510" y="328" text-anchor="middle" style="font:700 26px sans-serif;fill:#fff6e0">0:30</text>' + T(510, 380, 'timer', 's') + rect(610, 330, 100, 120, '#fff', 6) + T(660, 480, 'puzzles', 's'))

# ---------- sci.frontiers.synthetic-life.L5 ----------
U5 = 'sci.frontiers.synthetic-life.L5'
GENES = (RED, BLUE, GREEN, YEL, ORG, PINK)
def loop(x, y, r, n=6, faded=(), lw=14):
    """a ring of DNA drawn as n coloured arcs"""
    b = ''
    for k in range(n):
        x0, y0 = pol(x, y, r, k * 360 / n + 4); x1, y1 = pol(x, y, r, (k + 1) * 360 / n - 4)
        b += f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" fill="none" stroke="{GENES[k % 6]}" stroke-width="{lw}" stroke-linecap="round"' + (' opacity=".25"' if k in faded else '') + '/>'
    return b
put(U5, 'term.0', circ(400, 300, 215, '#d6ecc4') + f'<circle cx="400" cy="300" r="215" fill="none" stroke="{INK}" stroke-width="12"/>' + loop(350, 270, 70, 6, (), 12)
    + ''.join(rect(x, y, 26, 26, '#4a4a60', 6) for x, y in ((470, 200), (520, 310), (440, 390), (330, 400), (250, 330), (470, 270)))
    + T(150, 140, 'skin', 's') + arrow(190, 150, 250, 180) + T(630, 140, 'DNA loop', 's') + arrow(580, 150, 410, 240) + T(660, 480, 'tiny machines', 's') + arrow(620, 460, 540, 340))
put(U5, 'term.1', helix(60, 300, 680, 70, 170) + T(400, 480, 'DNA: a twisted ladder', 't'))
put(U5, 'term.2', helix(30, 300, 740, 30, 80, True, (GREY, '#c9ced8')) + rect(300, 240, 200, 120, YEL, 10, 'opacity=".35"') + T(400, 410, 'one gene', 't') + T(400, 460, 'a short stretch of a long strand', 's') + arrow(400, 150, 400, 235) + T(400, 130, 'marked section', 's'))
spiral = [(400 + (8 + 11 * t) * math.cos(t * 1.5), 300 + (8 + 11 * t) * .85 * math.sin(t * 1.5)) for t in [i / 8 for i in range(130)]]
put(U5, 'term.3', wl(spiral, INK, 22) + wl(spiral, '#4aa3df', 14) + T(400, 560, 'one complete set of DNA: the genome', 's'))
RODS = (200, 150, 230, 180, 120, 260, 140, 100, 210, 160, 190, 90, 130, 240, 110, 80)
put(U5, 'term.4', ''.join(rect(62 + 42 * k, 430 - h, 30, h, GENES[k % 6], 8) for k, h in enumerate(RODS)) + T(400, 500, 'sixteen rods of different lengths', 's'))
put(U5, 'term.5', tube('M120,430 C90,250 260,300 260,400 S380,520 430,350 S520,130 610,250 S720,420 650,490', 18, '#e8805a') + T(400, 100, 'protein', 't') + T(400, 560, 'a long chain folded into a shape', 's'))
put(U5, 'term.6', water_mol(400, 230, 2.4) + T(400, 500, 'two small balls, one large', 's'))
def cotton(x, y): return ''.join(circ(x + dx, y + dy, 30, '#fff') for dx, dy in ((-30, 0), (30, 0), (0, -34), (0, 20))) + poly([(x - 45, y + 40), (x - 20, y + 110), (x + 20, y + 110), (x + 45, y + 40)], '#8a5a2b')
put(U5, 'term.7', rect(100, 250, 300, 190, '#4aa3df', 12) + f'<ellipse class="o" cx="100" cy="345" rx="40" ry="95" fill="#bfe3f5"/>' + ''.join(thin(130 + 50 * k, 255, 130 + 50 * k, 435, '#fff', 4) for k in range(5)) + cotton(600, 300) + T(260, 490, 'synthetic cloth', 's') + T(600, 480, 'cotton boll', 's'))
yeast = ''.join(el(x, y, 20, 16, '#f3e2b3') + circ(x + 20, y - 12, 8, '#f3e2b3') for x, y in ((360, 300), (430, 340), (400, 250), (450, 280), (350, 360)))
put(U5, 'term.8', rect(150, 90, 500, 410, '#b9803f', 10) + rect(180, 120, 440, 350, '#cfe8ff', 4) + circ(400, 280, 95, 'none') + circ(400, 280, 35, '#bfe3f5') + thin(300, 410, 500, 410, INK, 4) + thin(300, 400, 300, 420, INK, 4) + thin(500, 400, 500, 420, INK, 4) + T(400, 445, 'plan of a cell', 's') + T(400, 560, 'drawing board', 's'))
put(U5, 'term.9', rect(250, 100, 300, 380, STEEL, 40) + circ(400, 300, 110, '#fff') + yeast + thin(300, 480, 280, 540, INK, 8) + thin(500, 480, 520, 540, INK, 8) + T(400, 580, 'steel tank with yeast', 's'))
put(U5, 'term.10', rect(300, 70, 200, 440, STEEL, 40) + circ(400, 270, 80, '#efe3bd') + ''.join(circ(x, y, 7, '#fff') for x, y in ((370, 290), (420, 250), (440, 300), (390, 240))) + tube('M500,140 L640,140 L640,420', 14, GREY) + tube('M300,420 L160,420 L160,200', 14, GREY) + thin(330, 510, 310, 560, INK, 8) + thin(470, 510, 490, 560, INK, 8) + T(400, 590, 'tank with a window', 's'))
def strip(x, y, lc, rc): return rect(x, y, 230, 44, '#fff', 4) + rect(x, y, 34, 44, lc, 4) + rect(x + 196, y, 34, 44, rc, 4)
put(U5, 'term.11', strip(60, 200, RED, BLUE) + strip(250, 280, BLUE, GREEN) + strip(440, 200, GREEN, YEL) + strip(540, 360, YEL, ORG) + T(400, 520, 'ends match: blue to blue, green to green', 's'))
def letters(x, y, s): return ''.join(T(x + 60 * k, y, c, 't') for k, c in enumerate(s))
put(U5, 'term.12', rect(100, 200, 420, 60, '#fff', 6) + rect(280, 290, 420, 60, '#fff', 6) + rect(285, 190, 235, 170, GREEN, 10, 'opacity=".3"') + letters(130, 240, 'TTAGCCA') + letters(310, 330, 'GCCATGA') + T(400, 440, 'matching letters line up', 's'))
put(U5, 'term.13', circ(210, 300, 100, '#d6ecc4') + loop(210, 300, 55, 4, (), 12) + circ(580, 300, 190, '#d6ecc4') + loop(580, 300, 110, 12, (), 12) + T(210, 440, 'small cell', 's') + T(210, 470, 'few genes', 's') + T(580, 530, 'bigger cell: many genes', 's'))
put(U5, 'term.14', circ(400, 290, 200, '#d6ecc4') + loop(400, 290, 100, 8, (2, 5), 16) + T(400, 530, 'a few genes left out: still alive,', 's') + T(400, 560, 'but small and slow', 's'))
def vial(x, y, f): return f'<path class="o" d="M{x-40},{y} L{x-40},{y+200} A40,40 0 0 0 {x+40},{y+200} L{x+40},{y}" fill="#fff"/>' + f'<path d="M{x-37},{y+60} L{x-37},{y+200} A37,37 0 0 0 {x+37},{y+200} L{x+37},{y+60}Z" fill="{f}"/>' + thin(x - 46, y, x + 46, y, INK, 5)
put(U5, 'term.16', vial(190, 160, '#f6e04a') + vial(610, 160, '#4a7de0') + arrow(280, 300, 520, 300) + T(400, 270, 'colour change', 's') + T(190, 460, 'yellow', 's') + T(610, 460, 'blue', 's'))
cane = ''.join(rect(60 + 28 * k, 200 - 30 * (k % 2), 18, 300 + 30 * (k % 2), '#7ab648', 8) for k in range(3))
put(U5, 'term.17', cane + rect(250, 150, 260, 350, STEEL, 24) + rect(262, 250, 236, 238, '#d8e86a', 14) + T(380, 380, 'cane juice', 's') + rect(580, 380, 70, 120, RED, 8) + rect(590, 395, 50, 30, '#fff', 4) + path('M650,420 Q700,420 700,470 L690,470', 'none', 6) + T(615, 540, 'fuel pump', 's') + T(110, 540, 'cane', 's'))
put(U5, 'term.18', rect(80, 140, 380, 300, '#4aa3df', 12) + rect(100, 160, 350, 260, '#fff', 6) + ''.join(thin(130, 200 + 30 * k, 420, 200 + 30 * k, GREY, 3) for k in range(6)) + T(270, 480, 'a whole book of words', 's') + sc(vial(0, 0, '#f4a6b8'), 620, 300, .45) + T(620, 480, 'tiny tube of DNA', 's'))
def blocks_screen(copies=(), parasite=None):
    b = rect(100, 80, 600, 420, '#2a2f45', 24) + rect(125, 105, 550, 360, '#e8f0f5', 8)
    for i in range(9):
        for j in range(5): b += rect(150 + 58 * i, 130 + 66 * j, 42, 42, GENES[(i + 2 * j) % 6], 6)
    return b + ''.join(f'<rect x="{150+58*i+58}" y="{130+66*j}" width="42" height="42" rx="6" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="6 5"/>' for i, j in copies) + (parasite or '') + rect(340, 500, 120, 30, GREY, 4)
put(U5, 'term.19', blocks_screen(((1, 0), (4, 2), (6, 3), (2, 4))) + T(400, 570, 'some blocks copying themselves', 's'))
put(U5, 'expl.16', blocks_screen(((1, 0), (4, 2), (6, 3)), rect(150 + 58 * 2 + 30, 130 + 66 * 1 + 30, 22, 22, INK, 4)) + T(400, 570, 'a tiny block lives off one of them', 's'))
def flask(x, y, s=1, f='#bfe3f5'): return sc(f'<path class="o" d="M-30,-100 L-30,-30 L-90,70 Q-95,95 -70,95 L70,95 Q95,95 90,70 L30,-30 L30,-100Z" fill="{f}"/>' + rect(-38, -125, 76, 30, '#b9803f', 6), x, y, s)
put(U5, 'term.20', rect(150, 110, 500, 400, '#e8f4fa', 18) + rect(150, 110, 500, 60, '#c9ced8', 14) + flask(400, 340, 1.3) + rect(370, 120, 60, 40, YEL, 6) + f'<path class="o n" d="M385,120 L385,100 A15,15 0 0 1 415,100 L415,120"/>' + T(400, 560, 'flask sealed inside a locked box', 's'))
put(U5, 'term.21', el(240, 300, 120, 55, '#9bd36b') + wl(sine(360, 296, 120, 8, 40, 0, 4), '#3b7a2c', 4) + dot(190, 290, 6, '#3b7a2c') + f'<ellipse class="o" cx="620" cy="380" rx="140" ry="50" fill="#fff"/><ellipse cx="620" cy="375" rx="110" ry="30" fill="#f6e0a8"/>'
    + poly([(pol(620, 372, 22, a)) for a in range(0, 360, 60)], '#e8805a') + arrow(300, 340, 500, 370) + T(240, 420, 'bacterium', 's') + T(620, 470, 'dish with a chemical', 's'))
def yeast_cell(x, y, s=1): return sc(el(0, 0, 50, 40, '#f3e2b3') + circ(52, -30, 20, '#f3e2b3') + circ(-10, -5, 14, '#d9c28a'), x, y, s)
put(U5, 'expl.4', rect(60, 120, 230, 380, STEEL, 36) + circ(175, 280, 70, '#fff') + yeast_cell(175, 280, .7) + thin(110, 500, 95, 550, INK, 8) + thin(240, 500, 255, 550, INK, 8) + T(175, 580, 'factory tank', 's')
    + rect(400, 170, 330, 70, '#fff', 30) + rect(430, 176, 130, 58, '#e8593b', 22) + rect(700, 190, 60, 30, GREY, 4) + T(565, 160, 'insulin pen', 's') + rect(400, 330, 230, 150, '#fff', 12) + yeast_cell(515, 410, 1.2) + T(515, 520, 'made by yeast', 's') + arrow(290, 280, 400, 230))
put(U5, 'expl.9', circ(400, 330, 170, '#d6ecc4') + loop(400, 330, 80, 8, (), 14) + rect(60, 70, 280, 54, '#fff', 12) + T(200, 106, 'built life', 't') + arrow(200, 126, 330, 250) + rect(460, 70, 300, 54, '#fff', 12) + T(610, 106, 'swapped the instructions', 's') + arrow(610, 126, 480, 270))
put(U5, 'expl.11', circ(400, 300, 190, '#d6ecc4') + loop(400, 300, 90, 8, (1, 3, 5, 7), 16) + ''.join(T(*pol(400, 300, 90, k * 45 + 22.5), '?', 't') for k in (1, 3, 5, 7)) + T(400, 540, 'coloured parts known, blank parts unknown', 's'))
def basket(x, y): return path(f'M{x-80},{y} L{x+80},{y} L{x+60},{y+170} L{x-60},{y+170}Z', '#c9a06a') + ''.join(circ(x + dx, y - 10 + dy, 28, '#fff') for dx, dy in ((-40, -10), (20, -20), (0, -50), (45, 0)))
put(U5, 'expl.12', basket(170, 330) + T(170, 560, 'discarded designs', 's') + rect(350, 330, 400, 30, '#b9803f', 6) + thin(380, 360, 380, 500, INK, 8) + thin(720, 360, 720, 500, INK, 8)
    + ''.join(rect(380 + 70 * k, 270, 50, 60, '#bfe3f5', 8) + rect(384 + 70 * k, 285, 42, 22, '#fff', 3) + T(405 + 70 * k, 303, str(k + 1), 's') for k in range(5)) + T(550, 240, 'rows of labelled jars', 's') + T(550, 440, 'bench', 's'))
def petri(x, y, grow): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="150" ry="55" fill="#fff"/><ellipse cx="{x}" cy="{y-4}" rx="125" ry="38" fill="#f6e0a8"/>' + (''.join(dot(x + dx, y - 4 + dy, 6, '#3b7a2c') for dx, dy in ((-70, 0), (-30, 10), (10, -8), (50, 8), (80, -4), (-10, 18), (30, 20), (-50, -14))) if grow else '')
put(U5, 'expl.17', petri(200, 330, True) + rect(130, 140, 100, 120, '#bfe3f5', 12) + rect(160, 110, 40, 36, GREY, 4) + poly([(pol(180, 210, 24, a)) for a in range(0, 360, 60)], '#e8805a') + T(200, 420, 'with the chemical: it grows', 's')
    + petri(600, 330, False) + T(600, 420, 'no chemical: nothing grows', 's') + thin(400, 100, 400, 480, GREY, 3))
def bact(x, y, flip): return sc(el(0, 0, 110, 50, '#9bd36b') + wl(sine(110, 0, 70, 9, 35, 0, 4), '#3b7a2c', 4) + dot(-40, -8, 5, '#3b7a2c') + f'<path class="o n" d="M-40,10 A30,30 0 1 1 20,-20" marker-end="url(#a)" style="stroke-width:3"/>', x, y, flip)
put(U5, 'expl.18', bact(200, 300, 1) + '<g transform="translate(800 0) scale(-1 1)">' + bact(200, 300, 1) + '</g>' + thin(400, 90, 400, 520, RED, 8) + T(200, 440, 'one bacterium', 's') + T(600, 440, 'its mirror image', 's'))
put(U5, 'setup.e1.0', f'<ellipse class="o" cx="440" cy="410" rx="290" ry="90" fill="{STEEL}"/><ellipse class="o" cx="440" cy="405" rx="170" ry="50" fill="#f3dfa8"/>' + rect(480, 160, 200, 40, '#c9a06a', 18) + rect(440, 172, 40, 16, '#b9803f', 6) + rect(680, 172, 40, 16, '#b9803f', 6)
    + circ(150, 170, 80, STEEL) + el(150, 150, 66, 36, '#f3dfa8') + T(150, 285, 'bowl of dough', 's') + T(580, 135, 'rolling pin', 's') + T(440, 545, 'rolled dough: the one to compare against', 's'))
def bowl(x, y): return f'<path class="o" d="M{x-80},{y} Q{x},{y+110} {x+80},{y}Z" fill="{STEEL}"/>' + f'<path d="M{x-60},{y} Q{x},{y-45} {x+60},{y}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
put(U5, 'setup.e1.1', ''.join(bowl(160 + 240 * i, 190 + 190 * j) + T(160 + 240 * i, 190 + 190 * j + 110, f'test {3 * j + i + 1}', 's') for i in range(3) for j in range(2)) + T(400, 80, 'same flour in each bowl', 's'))
def pile(x, y, rots, f='#fff'): return ''.join(f'<g transform="translate({x} {y}) rotate({r})">{rect(-70, -n * 12, 140, 22, f, 3)}{thin(-55, -n * 12 + 11, 55, -n * 12 + 11, GREY, 2)}</g>' for n, r in enumerate(rots))
put(U5, 'setup.e2.1', rect(60, 100, 680, 400, '#c98a46', 14) + pile(230, 400, (-6, 4, -3, 8, -2, 5, -8)) + pile(570, 400, (5, -7, 3, -4, 7, -2, 6)) + T(230, 140, 'page one strips', 's') + T(570, 140, 'page two strips', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
