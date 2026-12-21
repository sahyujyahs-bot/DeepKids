"""Code-drawn diagrams for Science units: insects L4, levels of life L4, family tree of life L4, direction and size (forces) L4.
python3 app/build/drawings_py/l45_h22.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK, ant, butterfly, pupa

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, BROWN, DG, PUR, WHITE = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#a9794a', '#3b7a2c', '#8a4fb0', '#ffffff'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def cross(x, y, s=22): return thin(x - s, y - s, x + s, y + s, RED, 9) + thin(x - s, y + s, x + s, y - s, RED, 9)
def tick(x, y, s=1): return f'<polyline points="{x-22*s},{y} {x-6*s},{y+18*s} {x+24*s},{y-20*s}" fill="none" stroke="{DG}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
def hexa(cx, cy, r, f, rot=0):
    pts = [(cx + r * math.sin(math.radians(60 * k + rot)), cy - r * math.cos(math.radians(60 * k + rot))) for k in range(6)]
    return poly(pts, f)
def flower(cx, cy, r, n, col, ctr='#f6c744', pr=None, cr=None):
    pr = pr or r * .55; b = ''
    for k in range(n):
        x, y = pol(cx, cy, r * .6, k * 360 / n); b += el(round(x), round(y), pr * .62, pr, col, k * 360 / n)
    return b + circ(cx, cy, cr or r * .3, ctr)
def leafy(x, y, s=1, rot=0, col='#5fae4a'):
    return sc(el(0, 0, 40, 18, col) + thin(-34, 0, 34, 0, INK, 2), x, y, s, rot)
def stem(pts, w=7, col='#5fae4a'):
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def bee(x, y, s=1, rot=0, flipx=False, pollen=False, col='#f6c744', dark=INK):
    b = el(10, -34, 30, 13, '#dff1ff', -30) + el(-14, -36, 28, 12, '#dff1ff', -15)
    for lx in (14, 30, 44): b += thin(lx, 14, lx + 6, 34)
    b += el(-22, 0, 40, 27, col)
    for sx in (-34, -14): b += f'<ellipse cx="{sx}" cy="0" rx="6" ry="25" fill="{dark}"/>'
    b += el(24, 0, 25, 23, '#c98a2b') + circ(56, -2, 15, '#3a2a20') + dot(60, -6, 3, WHITE) + line([(60, -14), (72, -30)], 3) + line([(52, -14), (58, -32)], 3)
    if pollen: b += circ(10, 30, 11, '#ffd21a')
    return sc(b, x, y, s * (-1 if flipx else 1), rot) if not flipx else f'<g transform="translate({x} {y}) rotate({rot}) scale({-s} {s})">{b}</g>'
def fly(x, y, s=1, rot=0, col='#5b6b73', flipx=False):
    b = el(-8, -26, 38, 15, '#dff1ff', -25) + el(12, -26, 30, 12, '#dff1ff', -10)
    for lx in (0, 16, 30): b += thin(lx, 14, lx + 8, 34)
    b += el(-18, 0, 38, 22, col) + el(22, 0, 22, 19, col) + circ(48, -2, 14, col) + circ(53, -5, 7, RED) + thin(-40, 0, -4, 0, INK, 2)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flipx else s} {s})">{b}</g>'
def beetle(x, y, s=1, rot=0, col='#2f3a4a'):
    b = ''.join(thin(lx, 10, lx + dx, 34) + thin(lx, -10, lx + dx, -34) for lx, dx in ((-15, -8), (5, 4), (22, 14)))
    b += el(0, 0, 38, 26, col) + thin(0, -25, 0, 25, '#9fb4cc', 2) + circ(44, 0, 12, '#1d2230') + thin(52, -6, 64, -16, INK, 3) + thin(52, 6, 64, 16, INK, 3)
    return sc(b, x, y, s, rot)
def moth(x, y, s=1, col='#a08060'):
    b = el(-34, -20, 38, 22, col, -20) + el(34, -20, 38, 22, col, 20) + el(-26, 20, 26, 16, '#8a6c4c', 25) + el(26, 20, 26, 16, '#8a6c4c', -25) + el(0, 4, 7, 34, '#5a4630')
    b += thin(-4, -28, -20, -58, INK, 3) + thin(4, -28, 20, -58, INK, 3) + thin(-20, -58, -30, -52, INK, 2) + thin(20, -58, 30, -52, INK, 2)
    return sc(b, x, y, s)
def plate(x, y, r): return circ(x, y, r, WHITE) + circ(x, y, r * .78, '#f1ecdf')
def hexcomb(x0, y0, cols, rows, r, fills=None):
    b = ''; w = math.sqrt(3) * r
    for row in range(rows):
        for c in range(cols):
            b += hexa(x0 + c * w + (w / 2 if row % 2 else 0), y0 + row * r * 1.5, r, fills(row, c) if fills else '#f2b01e')
    return b
def larva(cx, cy, s=1): return f'<path d="M{cx-12*s},{cy+4*s} A{13*s},{13*s} 0 1 1 {cx+10*s},{cy+8*s}" fill="none" stroke="{INK}" stroke-width="{8*s+4}" stroke-linecap="round"/><path d="M{cx-12*s},{cy+4*s} A{13*s},{13*s} 0 1 1 {cx+10*s},{cy+8*s}" fill="none" stroke="#fffdf0" stroke-width="{8*s}" stroke-linecap="round"/>'
def cloud(x, y, s=1, f=WHITE): return sc(circ(-30, 6, 24, f) + circ(0, -8, 32, f) + circ(32, 6, 24, f) + rect(-30, 6, 62, 24, f, 0).replace('class="o"', 'class="o" stroke="none"'), x, y, s)
def spider(x, y, s=1):
    b = ''
    for k in range(4):
        for sg in (-1, 1): b += line([(0, 0), (sg * (28 + k * 6), -22 + k * 14), (sg * (62 + k * 5), -10 + k * 26)], 4)
    return sc(b + el(0, 0, 24, 20, '#5a4a40') + circ(0, -24, 13, '#5a4a40'), x, y, s)

U1 = 'sci.animals.insects.L4'
# ---- insects ----
def pumpkin_flower(cx, cy, s=1):
    b = ''.join(el(*[round(v) for v in (cx + math.sin(math.radians(a)) * 62 * s, cy - math.cos(math.radians(a)) * 62 * s)], 34 * s, 56 * s, '#ffc21a', a) for a in range(0, 360, 72))
    return b + circ(cx, cy, 36 * s, '#f28c28') + circ(cx, cy, 17 * s, '#c96a14')
put(U1, 'intro', sc(stem([(120, 600), (200, 460), (330, 420)]), 0, 0) + leafy(160, 480, 1.6, -30) + leafy(300, 520, 1.3, 20) + pumpkin_flower(400, 310, 2.0)
    + bee(420, 195, 1.9, 20, False, True) + circ(660, 450, 80, '#f28c28') + stem([(660, 372), (680, 330)], 10, '#3b7a2c'))
put(U1, 'roots.0', ''.join(dashed(p, GREY, 3) for p in (((400, 300), (160, 130)), ((400, 300), (650, 130)), ((400, 300), (160, 470)), ((400, 300), (650, 470))))
    + sc(stem([(0, 40), (0, -10)], 14, BROWN) + circ(0, -40, 36, '#6bb04a') + circ(-30, -20, 26, '#6bb04a') + circ(30, -20, 26, '#6bb04a') + ''.join(dot(x, y, 5, PINK) for x, y in ((-20, -45), (12, -30), (26, -52), (-40, -18))), 160, 130, 1.2)
    + fly(650, 130, 1.0, 0, '#3aa64a') + ''.join(sc(ant(), 120 + k * 50, 470 + (k % 2) * 8, .22) for k in range(3)) + sc(''.join(leafy(k * 22 - 20, 20 - (k % 3) * 14, .6, k * 40, '#b08a3a') for k in range(6)), 650, 470, 1.2)
    + plate(400, 300, 105) + el(400, 300, 60, 42, '#f0a020', -30) + el(380, 280, 20, 12, '#f6c744', -30) + T(400, 440, 'a mango, and who is linked to it', 's'))
def ant_head():
    b = ''.join(f'<path class="o n" d="M{sg*28},-52 Q{sg*60},-120 {sg*95},-165 L{sg*165},-150" style="stroke-width:6"/>' for sg in (-1, 1))
    b += ''.join(circ(sg * 165, -150, 7, '#6b4a3a') for sg in (-1, 1))
    b += el(0, 0, 100, 85, '#8a5a44') + el(-45, -12, 22, 28, '#1f2440') + el(45, -12, 22, 28, '#1f2440')
    b += path('M-30,70 Q-70,115 -20,128 Q-20,100 -5,78Z', '#c9a07a') + path('M30,70 Q70,115 20,128 Q20,100 5,78Z', '#c9a07a')
    return b
put(U1, 'term.0', sc(ant_head(), 400, 360, 1.5) + T(150, 90, 'antennae', 't') + thin(190, 105, 250, 170, INK, 3))
put(U1, 'term.1', rect(30, 90, 380, 400, '#fff1c9', 20) + hexcomb(62, 140, 5, 5, 36, lambda r, c: '#f2b01e') + ''.join(bee(90 + (k % 4) * 82 + (k // 4) * 20, 160 + (k // 4) * 110 - 10 * (k % 2), .5, 0, k % 2 == 0) for k in range(12))
    + rect(440, 90, 330, 400, '#e7d7b5', 14) + ''.join(thin(440, 150 + k * 80, 770, 150 + k * 80, '#cdb98d', 3) for k in range(4)) + fly(600, 290, 1.6)
    + T(220, 540, 'bees: crowded together', 's') + T(605, 540, 'housefly: alone', 's'))
put(U1, 'term.2', rect(0, 100, 800, 500, '#a9794a', 0) + rect(0, 70, 800, 30, '#7ab648', 0)
    + ''.join(f'<path d="{d}" fill="none" stroke="#6b4a2a" stroke-width="30" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#f0d9a8" stroke-width="22" stroke-linecap="round"/>' for d in ('M400,100 L400,200 Q400,260 250,270 L150,330', 'M400,200 Q420,270 560,290 L660,360', 'M250,270 L260,420 Q270,490 380,500', 'M560,290 L540,430'))
    + ''.join(el(x, y, rx, ry, '#f0d9a8') for x, y, rx, ry in ((150, 345, 75, 42), (660, 375, 80, 45), (380, 505, 90, 48), (540, 450, 60, 38)))
    + ''.join(sc(ant(), x, y, .13, r) for x, y, r in ((150, 345, 0), (190, 360, 180), (660, 365, 0), (630, 390, 160), (700, 380, 20), (380, 500, 0), (420, 515, 190), (340, 500, 10), (540, 450, 0), (400, 160, 90), (400, 230, 90), (330, 270, 20)))
    + ''.join(el(x, y, 7, 11, WHITE) for x, y in ((520, 455), (545, 460), (560, 450))) + T(150, 410, 'chamber', 's') + T(430, 150, 'tunnel', 's', 'start') + T(690, 445, 'larvae', 's'))
put(U1, 'term.3', hexcomb(40, 90, 10, 7, 45, lambda r, c: '#f2b01e' if (r + c) % 3 else '#e59f10') + ''.join(bee(400 + 175 * math.cos(math.radians(a)), 330 + 150 * math.sin(math.radians(a)), .75, 0, math.cos(math.radians(a)) < 0) for a in range(0, 360, 45))
    + el(400, 330, 105, 38, '#f6c744') + ''.join(f'<ellipse cx="{x}" cy="330" rx="7" ry="36" fill="{INK}"/>' for x in (350, 385, 420)) + el(500, 330, 30, 28, '#c98a2b') + circ(530, 326, 17, '#3a2a20')
    + el(450, 288, 40, 15, '#dff1ff', -15) + T(400, 570, 'queen: longer body, ringed by workers', 's'))
put(U1, 'term.4', ''.join(rect(20 + k * 260, 150, 240, 300, '#efe3c6', 16) for k in range(3)) + ground(470, '#a9794a')
    + sc(ant(), 150, 330, .5) + el(60, 308, 15, 11, '#d9a15b') + sc(ant(), 410, 330, .5) + el(318, 305, 11, 22, WHITE, 70) + sc(ant(), 600, 340, .32, 180) + sc(ant(), 720, 340, .32)
    + T(140, 520, 'crumb', 's') + T(400, 520, 'larva', 's') + T(655, 520, 'antennae touch', 's'))
put(U1, 'term.5', hexcomb(60, 100, 6, 5, 62, lambda r, c: '#f2b01e') + ''.join(circ(60 + c * 107.3 + (53.6 if r % 2 else 0), 100 + r * 93, 42, '#c98f10') + larva(60 + c * 107.3 + (53.6 if r % 2 else 0), 100 + r * 93, 1.2) for r in range(5) for c in range(6) if not (r % 2 and c == 5)) + T(400, 575, 'a larva in each open cell', 's'))
put(U1, 'term.6', path('M270,70 Q230,300 330,420 L330,520 L470,520 L470,420 Q570,300 530,70 Q400,140 270,70Z', '#ffd0e0') + path('M330,420 Q300,420 300,460 L330,520 L470,520 L500,460 Q500,420 470,420Z', '#f4a6b8')
    + el(400, 500, 17, 14, '#fff6a0') + circ(400, 500, 6, WHITE) + thin(370, 120, 370, 440, '#b04a6a', 3) + thin(430, 120, 430, 440, '#b04a6a', 3)
    + bee(380, 105, 1.0, 85, False) + f'<path d="M390,165 Q396,300 400,485" fill="none" stroke="{INK}" stroke-width="5"/>' + T(600, 500, 'nectar drop', 's') + thin(560, 495, 425, 500, INK, 3) + T(650, 220, 'tongue', 's') + thin(610, 230, 420, 260, INK, 3))
put(U1, 'term.8', ''.join(el(*[round(v) for v in (360 + math.sin(math.radians(a)) * 100, 380 - math.cos(math.radians(a)) * 100)], 70, 100, RED, a) for a in (-80, -40, 0, 40, 80)) + circ(360, 380, 18, '#8a1c1c')
    + f'<path d="M360,380 Q420,300 540,230" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M360,380 Q420,300 540,230" fill="none" stroke="#f4a6b8" stroke-width="14" stroke-linecap="round"/>'
    + ''.join(circ(430 + k * 20, 330 - k * 24 + (k % 2) * 14, 8, '#ffd21a') for k in range(5)) + circ(552, 220, 12, '#8a1c1c')
    + T(630, 110, 'pollen knobs', 't') + arrow(630, 125, 460, 300))
put(U1, 'term.9', ''.join(circ(400 + math.sin(math.radians(a)) * 100, 300 - math.cos(math.radians(a)) * 100, 52, '#c43a3a') + ''.join(dot(400 + math.sin(math.radians(a)) * 100 + dx, 300 - math.cos(math.radians(a)) * 100 + dy, 3, '#8a1c1c') for dx, dy in ((-18, -10), (8, -22), (16, 12), (-10, 20), (0, 0))) for a in range(0, 360, 72))
    + circ(400, 300, 30, '#f4a6b8') + ''.join(circ(x, y, 9, '#ffd21a') for x, y in ((330, 255), (455, 330), (390, 190), (470, 240))) + T(400, 500, 'stigma tips, sticky and velvety', 's') + T(400, 540, 'with pollen grains stuck on', 's'))
put(U1, 'term.10', ''.join(pumpkin_flower(x, y, 1.0) for x, y in ((170, 400), (630, 400))) + dashed([(250, 380), (330, 300), (480, 300), (560, 380)], GREY, 4) + bee(400, 250, 1.1, 0) + T(400, 550, 'bee carries pollen flower to flower', 's'))
put(U1, 'term.11', ''.join(stem([(x, 600), (x, 470)]) + flower(x, 450, 72, 6, c) for x, c in ((100, '#ffb3c6'), (250, '#ffd21a'), (400, '#fff'), (550, '#e8593b'), (700, '#c78bd9')))
    + bee(100, 340, .8, 0) + fly(250, 340, .95, 0) + butterfly(400, 350, .8) + moth(550, 360, .6) + beetle(700, 355, .85)
    + ''.join(T(x, 570, s, 's') for x, s in ((100, 'bee'), (250, 'fly'), (400, 'butterfly'), (550, 'moth'), (700, 'beetle'))))
put(U1, 'term.12', ''.join(stem([(x, 600), (x, 380)]) + flower(x, 340, 100, 12, '#ffc21a', '#6b4a2a', 36, 34) for x in (290, 490, 690))
    + stem([(80, 600), (80, 470)]) + circ(80, 440, 38, '#f28c28') + circ(80, 420, 20, '#f08a1c') + dashed([(80, 380), (130, 190), (290, 170), (490, 170), (690, 170)], GREY, 4) + bee(180, 150, .9, -5) + T(80, 570, 'marigold', 's', 'middle'))
put(U1, 'term.13', flower(400, 150, 150, 5, '#a44fd0', '#ffd21a', 60, 30) + stem([(400, 20), (400, 80)], 8, DG)
    + ''.join(dot(400 + dx, 300 + dy, 7, '#ffd21a') for dx, dy in ((-30, 0), (10, 20), (40, -10), (-10, 60), (30, 80), (-40, 100), (0, 120), (50, 130))) + bee(400, 440, 1.8, 0, False, False, '#1c2a4a', '#0e1630').replace('#c98a2b', '#2a3a6a') + T(400, 570, 'a carpenter bee shakes the flower', 's'))
put(U1, 'term.14', ''.join(thin(0, y, 800, y, '#c9b8a0', 3) for y in range(60, 600, 90)) + ''.join(thin(x, 0, x, 600, '#c9b8a0', 3) for x in range(0, 800, 120))
    + f'<rect width="800" height="600" fill="#e8dcc0" opacity=".5"/>' + moth(400, 300, 1.8, '#8a7a60')
    + ''.join(sc(ant('#222', '#222', '#222'), x, y, .22, r) for x, y, r in ((250, 250, 140), (230, 340, 190), (330, 190, 100), (480, 190, 80), (570, 250, 40), (590, 340, 10))) + T(400, 560, 'six ants, one moth', 's'))
put(U1, 'term.15', ground(330, '#a9794a') + '<rect x="0" y="0" width="800" height="330" fill="#d8ecc0"/>' + f'<path d="M0,330 L800,330" stroke="{INK}" stroke-width="5"/>' + rect(60, 250, 480, 70, '#8a6a4a', 14) + path('M540,250 L620,262 L600,290 L650,300 L610,320 L540,320Z', '#8a6a4a')
    + ''.join(thin(x, y, x + 8, y + 18, '#5a4a2a', 3) for x, y in ((120, 262), (220, 270), (320, 258))) + ''.join(f'<path d="{d}" fill="none" stroke="#f0d9a8" stroke-width="24" stroke-linecap="round"/>' for d in ('M300,330 L320,430 L480,470', 'M500,330 L520,400 L640,430'))
    + ''.join(el(x, y, 15, 8, '#f6e8cc', r) + circ(x + 16 * (1 if r < 90 else -1), y, 6, '#e9d4a8') for x, y, r in ((330, 440, 10), (400, 455, -10), (470, 470, 5), (550, 410, 5), (600, 425, -5)))
    + T(300, 200, 'dead branch', 't') + T(560, 560, 'termites below', 's'))
def fly_scene(x0, onf):
    return rect(x0, 110, 330, 380, '#efe3c6', 16)
put(U1, 'term.16', fly_scene(30, 1) + fly_scene(440, 0) + plate(195, 340, 110) + circ(160, 340, 28, '#f0a020') + ''.join(dot(200 + k * 14, 330 + (k % 3) * 14, 5, '#8a4a1a') for k in range(4)) + fly(210, 270, 1.4, 0, '#3aa64a') + cross(195, 130, 20)
    + ''.join(sc(stem([(0, 0), (0, 90)], 6), 520 + k * 60, 380) + ''.join(circ(520 + k * 60 + (j % 3) * 14 - 14, 380 + (j // 3) * 12 - 10, 7, '#ffd47a') for j in range(6)) for k in range(3)) + fly(600, 320, 1.4, 0, '#3aa64a') + tick(605, 150, 1)
    + T(195, 540, 'on spoiled food', 's') + T(605, 540, 'on mango flowers', 's'))

# ---- insects: explainers ----
def antdots():
    return ''
def numbered_ant():
    b = sc(ant('#8a5a44', '#8a5a44', '#8a5a44'), 0, 0, 1)
    tips = {(-1, -78): 0, (-1, -30): 1, (-1, 25): 2}
    cols = (RED, BLUE, DG); lab = ''
    for sg in (-1, 1):
        for i, x in enumerate((-78, -30, 25)):
            lab += circ(x, sg * 82, 15, cols[i]) + T(x, sg * 82 + 7, str(i * 2 + (1 if sg < 0 else 2)), 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    return b + lab
put(U1, 'expl.0', sc(numbered_ant(), 250, 260, 1.15) + T(110, 85, 'antennae', 's') + thin(120, 95, 110, 140, INK, 3) + T(250, 490, 'ant: 6 legs in 3 pairs', 't')
    + spider(650, 270, 1.4) + T(650, 490, 'spider: 8 legs', 't') + cross(715, 150, 24) + thin(480, 90, 480, 530, GREY, 3))
def panel(x, y, w, h, f='#efe3c6'): return rect(x, y, w, h, f, 14)
put(U1, 'expl.2', panel(20, 20, 370, 260, '#cfe8f7') + panel(410, 20, 370, 260, '#cfe8f7') + panel(20, 320, 370, 260, '#a9794a') + panel(410, 320, 370, 260, '#a9794a')
    + ''.join(sc(ant('#222', '#222', '#222'), x, y, .17, r) + el(x + 4, y - 14, 20, 8, '#dff1ff', -20) + el(x + 22, y - 12, 20, 8, '#dff1ff', 10) for x, y, r in ((110, 100, -10), (210, 70, 5), (300, 120, 10), (150, 180, 0), (280, 190, -5)))
    + rect(410, 190, 370, 90, '#7ab648', 0) + sc(ant('#222', '#222', '#222'), 590, 175, .42) + el(480, 172, 36, 11, '#dff1ff', -25) + el(520, 205, 36, 11, '#dff1ff', 15) + arrow(560, 120, 530, 160).replace('<line', '<line')
    + el(205, 455, 90, 50, '#f0d9a8') + sc(ant('#222', '#222', '#222'), 205, 452, .27) + ''.join(el(x, 488, 7, 10, WHITE) for x in (140, 160, 250, 270)) + rect(175, 340, 60, 26, '#8f8f98', 10) + f'<path d="M205,366 L205,410" stroke="#f0d9a8" stroke-width="22"/>'
    + ''.join(f'<path d="{d}" fill="none" stroke="#f0d9a8" stroke-width="22" stroke-linecap="round"/>' for d in ('M600,340 L600,410 L480,450', 'M600,410 L700,450')) + ''.join(el(x, y, 62, 28, '#f0d9a8') for x, y in ((470, 470), (700, 480), (590, 515)))
    + ''.join(sc(ant('#222', '#222', '#222'), x, y, .12, r) for x, y, r in ((450, 470, 0), (485, 475, 0), (680, 480, 180), (715, 480, 0), (570, 515, 0), (605, 515, 180), (600, 380, 90)))
    + T(205, 255, '1 winged ants fly out', 's') + T(595, 255, '2 queen sheds wings', 's') + T(205, 560, '3 sealed hole: eggs', 's') + T(595, 570, '4 nest of workers', 's'))
put(U1, 'expl.3', bee(250, 300, 2.6, 0, True, True) + T(200, 520, 'pollen on the hind leg', 's') + thin(215, 495, 224, 400, INK, 3)
    + hexcomb(500, 120, 4, 5, 40, lambda r, c: '#f2b01e') + T(615, 530, 'comb: six-sided cells', 's'))
put(U1, 'expl.4', ''.join(path(d, '#ffb3c6') for d in ('M400,330 Q250,330 190,130 Q290,200 380,300Z', 'M400,330 Q550,330 610,130 Q510,200 420,300Z')) + stem([(400, 560), (400, 420)], 12, '#5fae4a') + path('M360,450 Q360,380 400,370 Q440,380 440,450Z', '#8bc46a')
    + path('M392,370 L392,200 Q400,185 408,200 L408,370Z', '#f4d6a0') + ''.join(path('M0,0', '#fff') for _ in range(0)) + el(400, 190, 22, 12, '#f2e6a0')
    + thin(300, 320, 300, 230, INK, 5) + thin(500, 320, 500, 230, INK, 5) + el(300, 220, 12, 24, YEL) + el(500, 220, 12, 24, YEL)
    + circ(400, 415, 20, '#fff3b0') + dot(400, 415, 7, '#f6c744') + dot(397, 170, 7, '#ffd21a') + f'<path d="M397,177 Q412,260 400,395" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 4"/>'
    + T(170, 190, 'anthers', 's') + T(170, 218, 'with pollen', 's') + T(640, 110, 'sticky stigma', 's') + thin(560, 120, 420, 175, INK, 3) + T(630, 440, 'egg cell', 's') + thin(570, 430, 425, 418, INK, 3) + T(630, 330, 'pollen tube', 's') + thin(560, 325, 408, 290, INK, 3) + thin(240, 215, 292, 222, INK, 3))
def feather_hair():
    b = f'<path d="M-330,160 Q0,0 330,-160" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M-330,160 Q0,0 330,-160" fill="none" stroke="#c98a2b" stroke-width="9" stroke-linecap="round"/>'
    for k in range(-5, 6):
        x = k * 55; y = -(x * .48) + 0 + 6
        for sg in (-1, 1): b += thin(x, y, x + 35, y + sg * 70 - 20, '#c98a2b', 6)
    return b
put(U1, 'expl.5', sc(feather_hair(), 400, 310, 1) + ''.join(circ(x, y, 17, '#ffd21a') + ''.join(thin(x + math.cos(a) * 17, y + math.sin(a) * 17, x + math.cos(a) * 24, y + math.sin(a) * 24, INK, 3) for a in [k * math.pi / 4 for k in range(8)]) for x, y in ((250, 390), (400, 410), (530, 220), (320, 190), (480, 330), (180, 300)))
    + T(400, 565, 'a bee hair, much enlarged: branched like a feather', 's') + T(560, 120, 'pollen grains', 's') + thin(540, 130, 530, 195, INK, 3))
def mini(x, y, w=170, h=230, f='#efe3c6'): return rect(x, y, w, h, f, 14)
put(U1, 'expl.6', ''.join(mini(10 + k * 195, 90, 185, 400) for k in range(4))
    + stem([(100, 480), (100, 300)]) + flower(100, 290, 80, 5, '#a44fd0', '#ffd21a', 36, 22) + bee(95, 400, .7, 0, False, False, '#1c2a4a', '#0e1630').replace('#c98a2b', '#2a3a6a')
    + stem([(295, 480), (295, 330)]) + ''.join(circ(250 + (k % 4) * 30, 270 + (k // 4) * 26, 13, '#f6c744') for k in range(8)) + fly(300, 215, .85, 0, '#3aa64a')
    + stem([(490, 480), (490, 300)]) + flower(490, 280, 80, 6, WHITE, '#f6e08a', 36, 14) + moth(490, 205, .5, '#8a7a60')
    + stem([(685, 480), (685, 300)]) + flower(685, 290, 76, 4, RED, '#f6c744', 38, 12) + butterfly(690, 225, .5)
    + ''.join(T(x, 530, s, 's') for x, s in ((100, 'carpenter bee'), (295, 'green fly'), (490, 'hawkmoth'), (685, 'butterfly'))) + ''.join(T(x, 70, s, 's') for x, s in ((100, 'brinjal'), (295, 'mango'), (490, 'jasmine'), (685, 'ixora'))))

def food(kind, x, y, s=1):
    if kind == 'rice': return sc(''.join(el(k % 4 * 12 - 20, k // 4 * 10 - 12, 8, 4, WHITE, k * 30) for k in range(12)) + el(0, 8, 32, 8, '#f2eee0').replace('class="o"', 'class="o" opacity="0"'), x, y, s)
    if kind == 'roti': return sc(circ(0, 0, 34, '#e8c07a') + ''.join(dot(k * 13 - 20, (k % 3) * 14 - 14, 3, '#a8742a') for k in range(4)), x, y, s)
    if kind == 'banana': return sc(f'<path class="o" d="M-40,-10 Q0,50 40,-24 Q10,24 -34,-24Z" fill="#ffd84a"/>', x, y, s)
    if kind == 'mango': return sc(el(0, 0, 36, 26, '#f0a020', -30) + el(-10, -12, 12, 7, '#ffd47a', -30), x, y, s)
    if kind == 'pumpkin': return sc(el(0, 6, 34, 24, '#f28c28') + thin(0, -18, 0, 30, '#c96a14', 3) + thin(-14, -14, -16, 26, '#c96a14', 3) + thin(14, -14, 16, 26, '#c96a14', 3) + thin(0, -18, 4, -30, '#3b7a2c', 6), x, y, s)
    if kind == 'mustard': return sc(''.join(circ(k % 3 * 18 - 18, k // 3 * 18 - 9, 7, '#6b4a2a') for k in range(6)), x, y, s)
    if kind == 'cardamom': return sc(''.join(el(k * 18 - 18, 0, 8, 17, '#9bc46a', k * 20 - 20) for k in range(3)), x, y, s)
    if kind == 'coffee': return sc(f'<path class="o" d="M-26,-14 L26,-14 L20,26 L-20,26Z" fill="#fff"/><path class="o n" d="M26,-6 Q44,-4 38,10 Q34,16 22,14"/><rect x="-24" y="-12" width="48" height="10" fill="#6b3a1a"/>', x, y, s)
put(U1, 'expl.7', circ(400, 320, 260, WHITE) + circ(400, 320, 230, '#f4eee0') + thin(400, 90, 400, 550, INK, 5)
    + food('rice', 290, 220, 1.4) + food('roti', 280, 330, 1.3) + food('banana', 300, 440, 1.3)
    + food('mango', 480, 220, 1.3) + food('pumpkin', 560, 300, 1.3) + food('mustard', 480, 380, 1.3) + food('cardamom', 590, 400, 1.3) + food('coffee', 520, 480, 1.3)
    + bee(530, 105, .8, 0) + ''.join(T(x, y, s, 's') for x, y, s in ((290, 265, 'rice'), (280, 375, 'roti'), (300, 490, 'banana'), (470, 262, 'mango'), (590, 350, 'pumpkin'), (470, 425, 'mustard'), (605, 440, 'cardamom'), (520, 540, 'coffee'))))
put(U1, 'expl.8', ground(380, '#a9794a') + rect(0, 0, 800, 380, '#d8ecc0', 0) + thin(0, 380, 800, 380, INK, 5)
    + sc(ant('#222', '#222', '#222'), 75, 340, .28) + sc(ant('#222', '#222', '#222'), 190, 340, .28, 180) + beetle(132, 318, .8, 0, '#3a4a6a') + dashed([(110, 280), (110, 250)], GREY, 3)
    + beetle(290, 335, .8) + circ(375, 340, 40, '#6b4a2a') + thin(375, 310, 375, 370, '#4a3018', 3)
    + rect(470, 300, 170, 50, '#8a6a4a', 14) + ''.join(el(x, y, 20, 10, '#f6e8cc') + circ(x + 18, y, 7, '#e9d4a8') for x, y in ((500, 410), (550, 430), (610, 410))) + ''.join(f'<path d="{d}" fill="none" stroke="#f0d9a8" stroke-width="22" stroke-linecap="round"/>' for d in ('M520,350 L520,400', 'M590,350 L600,395'))
    + circ(730, 335, 45, '#f0a020') + ''.join(el(x, y, 15, 6, WHITE, r) for x, y, r in ((710, 320, 30), (745, 340, -20), (730, 300, 60), (720, 360, 10), (700, 345, 80)))
    + ''.join(T(x, 480, s, 's') for x, s in ((110, 'ants + dead beetle'), (330, 'dung beetle'), (560, 'termites'), (730, 'maggots'))) + T(400, 560, 'who cleans up the ground?', 't'))
def arrowc(x1, y1, x2, y2): return arrow(x1, y1, x2, y2)
put(U1, 'expl.9', rect(30, 110, 330, 180, '#efe3c6', 14) + rect(440, 110, 330, 180, '#efe3c6', 14) + rect(440, 340, 330, 180, '#a9794a', 14) + rect(30, 340, 330, 180, '#efe3c6', 14)
    + el(130, 220, 80, 36, '#b8c4d0') + circ(70, 220, 30, '#b8c4d0') + dot(60, 214, 6, INK) + ''.join(el(150 + k * 18, 195 + (k % 2) * 14, 7, 5, WHITE) for k in range(4)) + T(195, 330, '', 's')
    + ''.join(larva(500 + k * 60, 190 + (k % 2) * 30, 1.4).replace('#fffdf0', '#fffdf0') for k in range(4))
    + el(600, 430, 24, 50, '#8b5a2b') + ''.join(thin(580, 412 + k * 16, 620, 412 + k * 16, INK, 2) for k in range(4))
    + fly(195, 440, 1.6, 0, '#3aa64a') + ''.join(circ(600 + k * 30, 470, 0, WHITE) for k in range(0))
    + arrow(365, 200, 435, 200) + arrow(605, 295, 605, 335) + arrow(435, 430, 365, 430) + arrow(195, 335, 195, 295)
    + T(195, 100, 'eggs on a fish head', 's') + T(605, 100, 'maggots', 's') + T(605, 555, 'pupa in the soil', 's') + T(195, 555, 'adult fly', 's'))
put(U1, 'expl.10', rect(0, 0, 800, 600, '#cfe8f7', 0) + rect(0, 420, 800, 180, '#c9b8a0', 0) + thin(0, 420, 800, 420, INK, 5) + sun(700, 90, 40)
    + ''.join(thin(x, 330, x, 420, INK, 6) for x in range(40, 800, 70)) + thin(0, 330, 800, 330, INK, 8)
    + ''.join(path('M-50,0 L50,0 L38,90 L-38,90Z', '#c8643a') .replace('d="', f'transform="translate({x} 430)" d="') for x in (150, 400, 650))
    + sc(circ(0, -20, 36, '#4f9a3a') + circ(-30, 0, 28, '#4f9a3a') + circ(30, 0, 28, '#4f9a3a') + ''.join(dot(k * 16 - 24, -24 + (k % 2) * 14, 5, '#c78bd9') for k in range(4)), 150, 400, 1.4)
    + sc(''.join(leafy(k * 20 - 40, -30 - (k % 3) * 24, .8, -40 + k * 30, '#2f7a3a') for k in range(5)), 400, 400, 1.5)
    + sc(''.join(circ(k * 28 - 40, -30 - (k % 2) * 24, 15, '#f28c28') for k in range(4)), 650, 400, 1.3)
    + bee(250, 250, .6, 0) + bee(520, 230, .5, 0, True) + butterfly(690, 240, .6) + bee(420, 290, .45, -20, True)
    + T(150, 580, 'tulsi', 's') + T(400, 580, 'curry leaf', 's') + T(650, 580, 'marigold', 's') + T(400, 50, 'a balcony garden', 't'))
put(U1, 'expl.12', rect(0, 80, 530, 460, '#f6d020', 0) + ''.join(stem([(x, 540), (x, 420 + k % 3 * 10)], 4, DG) + ''.join(circ(x + dx, 410 + k % 3 * 10 + dy, 5, '#f6c000') for dx, dy in ((-8, -6), (8, -6), (0, -14), (0, 0))) for k, x in enumerate(range(20, 520, 36)))
    + ''.join(rect(40 + k * 90, 480, 70, 50, WHITE, 4) + rect(66 + k * 90, 500, 18, 10, INK, 2) for k in range(5)) + ''.join(bee(80 + k * 100, 380 - (k % 2) * 40, .35, 0) for k in range(5))
    + rect(530, 80, 270, 460, '#a8d08d', 0) + ''.join(sc(circ(0, -10, 40, '#4f9a3a') + circ(-30, 14, 30, '#4f9a3a') + circ(30, 14, 30, '#4f9a3a') + ''.join(dot(k * 18 - 26, -20 + (k % 2) * 20, 6, c) for k, c in enumerate((PINK, WHITE, '#c78bd9', YEL))), 600 + k * 100, 380 + (k % 2) * 40, 1.1) for k in range(3))
    + bee(580, 200, .4, 0) + fly(700, 240, .5, 0) + butterfly(650, 300, .35) + beetle(740, 450, .4)
    + T(265, 570, 'mustard field + bee boxes', 's') + T(665, 570, 'wild shrubs, many visitors', 's') + title('Two ways to feed the bees').replace('fff6e0', 'fff6e0'))
def swarm():
    b = ''.join(bee(150 * math.cos(a) * r, 190 * math.sin(a) * r * (1 if math.sin(a) > -.3 else .8) + 10, .38, 0, k % 2 == 0) for k, (a, r) in enumerate(((a * .9, r) for a in [i * .45 for i in range(14)] for r in (.35, .75)) )) if False else ''
    return b
put(U1, 'expl.13', thin(0, 60, 800, 60, INK, 1) + f'<path d="M-10,95 Q400,70 810,110" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M-10,95 Q400,70 810,110" fill="none" stroke="#8a6a4a" stroke-width="14" stroke-linecap="round"/>'
    + f'<path d="M330,95 C250,200 200,330 300,450 C360,520 440,520 500,450 C600,340 520,200 470,95Z" fill="#f6c744" stroke="{INK}" stroke-width="4" opacity=".55"/>'
    + ''.join(bee(310 + (k * 53) % 200, 140 + (k * 41) % 330, .34, (k * 37) % 360 - 180, k % 2 == 0) for k in range(24))
    + f'<path d="M330,95 C250,200 200,330 300,450 C360,520 440,520 500,450 C600,340 520,200 470,95Z" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' + T(400, 565, 'thousands of bees acting as one body', 's'))
put(U1, 'story.2', rect(0, 0, 800, 600, '#cfe8f7', 0) + sun(700, 90, 44) + rect(40, 120, 400, 330, '#d9b88a', 6) + ''.join(thin(40, 160 + k * 50, 440, 160 + k * 50, '#b89868', 3) for k in range(6)) + ground(450, '#8a7a4a')
    + path('M170,460 Q300,320 500,330 Q690,340 760,460Z', '#8f7a52') + ''.join(el(x, y, 34, 10, '#e0c060', r) for x, y, r in ((470, 360, 10), (560, 380, -20), (620, 410, 15), (420, 400, -10), (350, 430, 5)))
    + ''.join(sc(el(0, 0, 30, 14, '#b8c4d0') + circ(-30, 0, 12, '#b8c4d0') + dot(-34, -3, 3), x, y, 1, r) for x, y, r in ((300, 440, 10), (420, 450, -15))) + ''.join(el(x, y, 24, 18, '#e8593b').replace('#e8593b', '#e8a060') for x, y in ((520, 380), (600, 395), (660, 430)))
    + ''.join(fly(x, y, .55, r, '#2fa84a', k % 2 == 0) for k, (x, y, r) in enumerate(((330, 330, -10), (470, 300, 5), (560, 330, -5), (640, 360, 10), (400, 370, 0), (520, 410, 0))))
    + T(240, 80, 'behind the cowshed', 't') + T(520, 520, 'fish heads, fruit skins, straw', 's'))
put(U1, 'story.4', stem([(400, 600), (400, 440)], 10, '#7a5a3a') + ''.join(circ(400 + 60 * math.cos(a), 400 + 50 * math.sin(a), 16, '#ffd47a') for a in [k * .9 for k in range(7)]) + ''.join(circ(250 + (k % 3) * 40, 480 + (k // 3) * 26, 18, '#ffd47a') for k in range(6)) + fly(400, 300, 4.0, 0, '#2fa84a')
    + ''.join(dot(300 + (k * 71) % 220, 290 + (k * 37) % 120, 6, '#f6c000') for k in range(14)) + T(400, 560, 'pollen on her bristly back', 's') + title('A green fly visits mango flowers'))

# =================== levels of life L4 ===================
U2 = 'sci.ecology.levels-of-life.L4'
def bird(x, y, s=1, col='#1f2230', beak='#f2a516', flip=False, belly=None, head=None):
    b = el(-34, 8, 30, 8, col, -15) + el(0, 0, 40, 26, col) + (el(6, 8, 26, 14, belly) if belly else '') + el(-6, -4, 22, 12, '#00000022', -10) + circ(36, -18, 17, head or col) + path('M50,-20 L74,-14 L50,-10Z', beak) + dot(40, -22, 3, WHITE) + thin(-6, 24, -6, 44, '#b08a3a', 4) + thin(10, 24, 10, 44, '#b08a3a', 4)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def tree(x, y, s=1, col='#4f9a3a', trunk=BROWN, h=120):
    return sc(rect(-10, -h, 20, h, trunk, 4) + circ(0, -h - 40, 60, col) + circ(-48, -h - 14, 42, col) + circ(48, -h - 14, 42, col) + circ(0, -h - 80, 36, col), x, y, s)
def acacia(x, y, s=1):
    return sc(f'<path class="o" d="M-8,0 L-4,-80 Q-30,-110 -60,-100 L-4,-96 L0,-100 Q20,-120 70,-110 L6,-90 L10,0Z" fill="{BROWN}"/>' + el(0, -128, 110, 26, '#6aa84a') + el(-40, -146, 60, 16, '#6aa84a'), x, y, s)
def globe(x, y, r, blobs=True, col='#4aa3df'):
    b = circ(x, y, r, col)
    if blobs: b += path(f'M{x-r*.5},{y-r*.4} Q{x-r*.1},{y-r*.7} {x+r*.2},{y-r*.4} Q{x+r*.1},{y} {x-r*.3},{y-r*.1}Z', '#7ab648') + path(f'M{x+r*.2},{y+r*.1} Q{x+r*.6},{y} {x+r*.55},{y+r*.5} Q{x+r*.3},{y+r*.7} {x+r*.15},{y+r*.3}Z', '#7ab648') + path(f'M{x-r*.7},{y+r*.1} Q{x-r*.4},{y+r*.1} {x-r*.35},{y+r*.6} Q{x-r*.5},{y+r*.7} {x-r*.65},{y+r*.4}Z', '#7ab648')
    return b
def lion(x, y, s=1, flip=False):
    b = el(0, 0, 60, 28, '#d9a15b') + thin(-58, -4, -86, 16, '#d9a15b', 8) + circ(-86, 18, 7, '#6b4a2a') + circ(58, -8, 38, '#8a5a2b') + circ(62, -6, 25, '#e8b87a') + dot(70, -12, 3) + dot(56, -12, 3) + el(66, 2, 6, 4, '#6b3a1a') + ''.join(el(dx, 24, 14, 8, '#d9a15b') for dx in (-30, 30))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def mushroom(x, y, s=1, col=RED):
    return sc(rect(-14, 0, 28, 70, '#f4ead0', 8) + f'<path class="o" d="M-70,4 Q-70,-60 0,-60 Q70,-60 70,4Z" fill="{col}"/>' + ''.join(circ(px, py, 8, WHITE) for px, py in ((-30, -26), (10, -38), (36, -14), (-8, -10))), x, y, s)
def cellc(x, y, r=26, f='#cfeab0'): return circ(x, y, r, f) + circ(x + r * .12, y + r * .1, r * .36, '#8aa844')
def bar(x, y, w, h, f, rot=0): return rect(x - w / 2, y - h / 2, w, h, f, h / 2, f'transform="rotate({rot} {x} {y})"')
def glass(cx, cy, r, inner, handle=True): return f'<clipPath id="mg{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4fbff"/><g clip-path="url(#mg{cx}{cy})">{inner}</g><circle class="o n" cx="{cx}" cy="{cy}" r="{r}" style="stroke-width:8"/>' + (thin(cx + r * .7, cy + r * .7, cx + r * 1.4, cy + r * 1.4, INK, 14) if handle else '')

put(U2, 'intro', rect(60, 90, 680, 420, '#fffdf2', 10) + thin(400, 120, 400, 480, INK, 3) + rect(620, 110, 90, 100, '#f6c744', 4) + T(665, 168, 'stamp', 's')
    + ''.join(T(430, 270 + k * 40, s, 's', 'start') for k, s in enumerate(('Class 4, Room 3', 'Lotus Lane, Pune', 'Maharashtra'))) + T(430, 395, 'India, Asia, Earth', 't', 'start')
    + ''.join(thin(100, 150 + k * 45, 360, 150 + k * 45, '#b8b0a0', 3) for k in range(7)))
put(U2, 'term.1', rect(0, 440, 800, 160, '#c9b17a', 0) + thin(0, 440, 800, 440, INK, 4) + acacia(400, 440, 1.9) + lion(210, 510, 1.1) + lion(440, 500, 1.0, True) + lion(620, 520, 1.1) + lion(380, 575, .8, True) + T(400, 50, 'Gir forest', 't'))
put(U2, 'term.2', rect(0, 420, 800, 180, '#a9794a', 0) + rect(0, 380, 800, 60, '#c9b8a0', 0) + thin(0, 380, 800, 380, INK, 4) + ''.join(thin(x, 380, x, 440, '#a89878', 3) for x in range(60, 800, 120))
    + bird(250, 340, 2.0, '#1f2230', '#1f2230') + bird(560, 345, 1.6, '#7a4a2a', '#f2c516', True, '#e8d0a0', '#2a2a2a') + T(250, 520, 'crow', 't') + T(560, 520, 'myna', 't'))
put(U2, 'term.3', rect(0, 480, 800, 120, '#c9b17a', 0) + thin(0, 480, 800, 480, INK, 4) + tree(380, 500, 1.5, '#3f8a3a', '#7a5a3a', 140)
    + ''.join(circ(x, y, 14, '#c8643a') for x, y in ((300, 230), (380, 200), (450, 250), (340, 290), (420, 320), (500, 300), (260, 300)))
    + bird(210, 330, .7, '#5aa03a', '#f2a516', False, None, '#d03a3a') + f'<g transform="translate(540 190)">' + el(0, 12, 30, 18, '#5a3a2a') + el(-26, 4, 28, 10, '#5a3a2a', 30) + el(26, 4, 28, 10, '#5a3a2a', -30) + thin(0, -6, 0, -20, INK, 4) + '</g>' + thin(540, 160, 540, 178, INK, 3)
    + ''.join(sc(ant('#222', '#222', '#222'), 620 + k * 35, 475 - k * 4, .1, 180) for k in range(4)) + el(700, 340, 8, 4, '#f6c744', 20) + circ(700, 340, 4, '#f6c744') + T(540, 130, 'bat', 's') + T(210, 270, 'barbet', 's') + T(700, 310, 'tiny wasp', 's') + T(620, 520, 'ants', 's'))
put(U2, 'term.4', rect(0, 0, 800, 220, '#cfe8f7', 0) + sun(700, 90, 40) + rect(0, 220, 800, 260, '#7cc4ee', 0) + rect(0, 480, 800, 120, '#6b4a2a', 0) + thin(0, 220, 800, 220, INK, 4)
    + ''.join(stem([(x, 480), (x + 10, 300)], 5, '#3b7a2c') + circ(x + 10, 220, 46, '#4f9a3a').replace('<circle', '<ellipse rx="52" ry="18"').replace(' r="46"', '') + (flower(x + 10, 210, 40, 8, PINK, YEL) if x == 200 else '') for x in (200, 450))
    + el(330, 360, 42, 18, '#f0a020') + el(560, 400, 36, 15, '#f0a020') + sc(bird(0, 0, .8, '#2a8ac8', '#1f2230', True, '#f2a516'), 470, 130, 1) + thin(655, 150, 655, 215, '#8f8f98', 2).replace('#8f8f98', 'none')
    + T(200, 560, 'mud', 's') + T(620, 330, 'fish', 's') + T(350, 130, 'kingfisher', 's').replace('350', '470').replace('y="130"', 'y="75"') + T(400, 290, 'lotus', 's').replace('400', '110').replace('y="290"', 'y="200"'))

def TL(x, y, s, c='s', a='middle'): return T(x, y, s, c, a).replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:none"')
def dark(): return rect(0, 0, 800, 600, '#1f2440', 0) + ''.join(dot((k * 173) % 800, (k * 97) % 600, 2.5, '#fff6e0') for k in range(40))
put(U2, 'term.5', dark() + circ(400, 300, 200, '#9be28a').replace('class="o"', 'class="o" opacity=".6"') + globe(400, 300, 170) + TL(400, 560, 'a thin glowing layer of life', 't') + TL(640, 130, 'thin layer', 's') + thin(610, 140, 560, 180, '#fff6e0', 3))
def polyps(pts):
    return ''.join(circ(x, y, 13, '#ffd0d8') + dot(x, y, 4, '#c0507a') + ''.join(thin(x + dx, y + dy, x + dx * 1.7, y + dy * 1.7, '#f6a0b0', 3) for dx, dy in ((0, -13), (10, -9), (-10, -9))) for x, y in pts)
put(U2, 'term.7', rect(0, 470, 800, 130, '#c9b17a', 0) + path('M360,480 L360,340 Q350,280 300,230 L320,205 Q380,260 400,340 Q410,270 450,200 L475,215 Q440,280 430,350 Q470,300 520,280 L535,305 Q490,330 440,400 L440,480Z', '#f08a9a')
    + polyps(((310, 215), (330, 200), (462, 205), (480, 215), (528, 290), (505, 300), (400, 300), (385, 400), (420, 420))) + T(400, 545, 'coral branch', 't') + T(640, 150, 'each dot: a polyp', 's') + thin(600, 160, 490, 205, INK, 3))
put(U2, 'term.8', rect(0, 0, 800, 600, '#8a6a4a', 0) + ''.join(path(f'M{x},0 Q{x+25},300 {x-10},600', 'none', 6, '#6b4a2a') for x in (80, 220, 420, 600, 730))
    + circ(400, 300, 150, '#b8d89a') + circ(400, 300, 105, '#9cc47a') + ''.join(dot(400 + 80 * math.cos(a), 300 + 80 * math.sin(a), 8, '#d8eab8') for a in [k * .9 for k in range(7)]) + circ(400, 300, 40, '#7aa85a') + T(400, 540, 'a lichen patch on bark', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"'))
put(U2, 'term.9', rect(0, 330, 800, 270, '#8a6a4a', 0) + thin(0, 330, 800, 330, INK, 5) + mushroom(400, 290, 1.5, '#c43a3a').replace('translate(400 290)', 'translate(400 290)') + ''.join(f'<path d="{d}" fill="none" stroke="#fff6e0" stroke-width="4" stroke-linecap="round"/>' for d in ('M400,395 Q330,430 250,430 Q180,440 120,500', 'M400,395 Q470,440 560,430 Q640,450 700,520', 'M400,395 Q400,470 380,540', 'M250,430 Q220,380 160,370', 'M560,430 Q600,390 660,380', 'M380,540 Q330,570 290,580'))
    + T(400, 60, 'mushroom and its thread-like roots', 't').replace('y="60"', 'y="70"') + T(200, 560, 'white threads in soil', 's'))
put(U2, 'term.10', rect(0, 0, 800, 600, '#7cc4ee', 0) + ''.join(el(x, y, 90, 18, '#8fd07a') for x, y in ((130, 480), (600, 520), (200, 130), (640, 120)))
    + glass(400, 280, 190, rect(0, 0, 800, 600, '#cfeaf5', 0) + ''.join(wl2 for wl2 in (f'<path d="M{250+k*30},{200+(k%3)*40} q20,-30 40,0 t40,0 t40,0" fill="none" stroke="#4f9a3a" stroke-width="12" stroke-linecap="round"/>' for k in range(6)))) + T(400, 560, 'green algae in a pond drop', 't'))
put(U2, 'term.11', ''.join(cellc(x, y, 18) for x, y in ((90, 130), (200, 70), (70, 280), (150, 360), (110, 470), (230, 520), (260, 210), (300, 430))) + ''.join(arrow(x, y, 430 + (x - 430) * 0.0 + 0, 300) for x, y in () ) + ''.join(thin(x, y, 480, 300, GREY, 2) for x, y in ((250, 210),)) + arrow(280, 210, 400, 270) + arrow(300, 430, 410, 330) + arrow(240, 130, 390, 250) + arrow(200, 520, 400, 340)
    + el(560, 300, 130, 70, '#e8d8a0') + ''.join(cellc(480 + (k % 5) * 40 + (k // 5) * 12, 270 + (k // 5) * 34, 17) for k in range(10)) + dot(670, 285, 5) + dot(670, 305, 5) + T(560, 420, 'one slug-like body', 's') + T(160, 580, 'single cells', 's'))
put(U2, 'term.12', rect(0, 460, 800, 140, '#8a6a4a', 0) + thin(0, 460, 800, 460, INK, 5) + sc(rect(-14, 0, 28, 120, '#f4ead0', 8), 400, 345, 1) + f'<path class="o" d="M230,300 Q230,150 400,150 Q570,150 570,300Z" fill="#c8a070"/>' + ''.join(thin(250 + k * 26, 300, 400 + (k - 6) * 0, 300, '#8a6a4a', 3) for k in range(0)) + f'<path d="M240,300 L560,300" stroke="{INK}" stroke-width="4"/>'
    + ''.join(thin(260 + k * 25, 300, 262 + k * 25, 318, '#8a6a4a', 5) for k in range(13)) + ''.join(dot(300 + (k * 47) % 200, 335 + (k * 61) % 120, 4, '#6b4a2a') for k in range(30)) + T(400, 560, 'spores fall from under the cap', 's').replace('y="560"', 'y="565"') + TL(400, 565, '', 's'))
put(U2, 'term.13', circ(400, 300, 220, '#cfeab0') + circ(400, 300, 70, '#8aa844') + T(400, 310, 'nucleus', 's') + T(400, 90, 'cell', 't') + thin(400, 100, 400, 90, INK, 1) + T(650, 300, 'one living cell', 's').replace('650', '660'))
put(U2, 'term.14', path('M110,420 Q150,380 190,400 L330,300 Q350,290 345,310 L215,450 Q200,490 160,480 Q110,470 110,420Z', '#c9ced8') + el(165, 420, 50, 34, WHITE, -30) + T(210, 540, 'a spoon of curd', 's')
    + dashed([(230, 360), (420, 260)], GREY, 3) + dashed([(230, 470), (430, 400)], GREY, 3)
    + glass(580, 300, 160, rect(0, 0, 800, 600, '#fff9e0', 0) + ''.join(bar(480 + (k % 4) * 55 + (k // 4) * 25, 220 + (k // 4) * 50, 36, 16, '#c8b060', (k * 40) % 90 - 40) for k in range(12)), False) + T(580, 520, 'rod-shaped bacteria, magnified', 's'))
put(U2, 'term.17', rect(0, 400, 800, 200, '#c9b17a', 0) + thin(0, 400, 800, 400, INK, 4) + sun(700, 90, 50) + thin(660, 120, 480, 340, '#f2a516', 4) + thin(640, 130, 330, 360, '#f2a516', 4) + path('M150,400 Q150,290 260,290 Q330,290 340,400Z', '#8f8f98') + el(560, 440, 150, 34, '#7cc4ee') + T(245, 460, 'stone', 's') + T(560, 505, 'puddle', 's') + T(680, 200, 'sunlight', 's'))
put(U2, 'term.18', rect(0, 0, 800, 600, '#cfe8f7', 0) + rect(0, 240, 800, 280, '#7cc4ee', 0) + thin(0, 240, 800, 240, INK, 4) + ''.join(el(x, y, 70, 22, '#4f9a3a') for x, y in ((200, 300), (400, 360), (600, 300), (300, 440))) + flower(400, 345, 50, 8, PINK, YEL) + flower(600, 288, 40, 8, WHITE, YEL)
    + ''.join(rect(x, 480, 80, 70, '#a8a090', 6) for x in range(0, 800, 80)) + ''.join(rect(x + 40, 440, 70, 50, '#8f8878', 6) for x in range(-40, 800, 80)) + T(400, 580, 'village tank: lotus leaves, stone bund', 's').replace('y="580"', 'y="590"'))
put(U2, 'term.19', rect(0, 0, 800, 600, '#cfe8f7', 0) + rect(0, 380, 800, 220, '#6b4a2a', 0) + thin(0, 380, 800, 380, INK, 4) + ''.join(stem([(x + k * 12, 400), (x, 270), (x + k * 18 - 20, 200)], 7, '#7a5a3a') + circ(x + k * 18 - 20, 170, 56, '#3f8a3a') for k, x in enumerate((120, 330, 540, 700)))
    + ''.join(thin(x + dx, 270, x + dx * 2, 390, '#7a5a3a', 6) for x in (120, 330, 540, 700) for dx in (-30, -12, 12, 30)) + ''.join(el(x, 470, 30, 8, '#4a3018') for x in (200, 420, 620)) + T(400, 560, 'mangrove roots rise from mud at low tide', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
def shore(wl):
    return rect(0, 0, 400, 600, '#cfe8f7', 0) + rect(0, 380, 400, 220, '#e8d8a0', 0) + f'<path d="M0,{wl} Q100,{wl-20} 200,{wl} T400,{wl} L400,600 L0,600Z" fill="#4aa3df" opacity=".9"/>'
put(U2, 'term.20', shore(480) + '<g transform="translate(400 0)">' + shore(380) + '</g>' + thin(400, 0, 400, 600, INK, 6) + T(200, 70, 'low tide', 't') + T(600, 70, 'high tide', 't') + ''.join(thin(x, 330, x, 390, '#7a5a3a', 5) for x in (60, 130, 250, 320)) + ''.join(circ(x, 360, 8, '#7a5a3a') for x in (60, 130, 250, 320)).replace('<circle', '<circle').replace('y', 'y'))

put(U2, 'term.21', rect(0, 0, 800, 600, '#cfe8f7', 0) + rect(0, 330, 800, 120, '#4aa3df', 0) + rect(0, 450, 800, 150, '#4f9a3a', 0) + path('M0,330 L800,330', 'none') + ''.join(tree(x, 560, .5, '#2f7a3a', BROWN, 100) for x in (560, 640, 720, 600, 680))
    + ''.join(circ(100 + k * 40 + (k % 3) * 8, 200 + (k % 2) * 25 - k * 6, 38 + (k % 3) * 8, '#c9a070').replace('class="o"', 'class="o" opacity=".8"') for k in range(7)) + arrow(380, 250, 560, 380) + T(150, 120, 'dust cloud', 's') + T(400, 400, 'ocean', 's') + T(640, 500, 'forest', 's').replace('y="500"', 'y="590"'))
put(U2, 'term.22', rect(0, 300, 800, 300, '#a9794a', 0) + thin(0, 300, 800, 300, INK, 4) + stem([(520, 300), (520, 150)], 12, '#5fae4a') + leafy(560, 190, 1.4, -30) + leafy(480, 230, 1.2, 30) + ''.join(f'<path d="{d}" fill="none" stroke="#f0d9a8" stroke-width="7" stroke-linecap="round"/>' for d in ('M520,300 Q500,400 440,480', 'M520,300 Q540,420 600,500', 'M520,300 L520,460', 'M470,420 Q440,430 410,470'))
    + ''.join(sc(rect(-9, -9, 18, 18, WHITE, 2, 'transform="rotate(20)"'), 180 + k * 34, 340 + (k % 2) * 30 + (k // 4) * 18, 1.1) for k in range(7)) + T(230, 270, 'salt crystals', 's') + T(520, 560, 'root', 's'))
def scene_panel(x, y, w, h, sky, ground_col, body): return f'<clipPath id="p{x}{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#p{x}{y})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>{body}</g><rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>'
def mount(cx, by, w, h, f='#8a8aa0'): return poly([(cx - w, by), (cx, by - h), (cx + w, by)], f) + poly([(cx - w * .25, by - h * .75), (cx, by - h), (cx + w * .25, by - h * .75)], WHITE)
def hills(by, f='#8cc46a'): return path(f'M-20,{by} Q100,{by-90} 220,{by-20} T460,{by-30} L800,{by-10} L800,600 L-20,600Z', f)
def minitree(x, y, s=1, col='#3f8a3a'): return sc(rect(-5, -30, 10, 30, BROWN, 2) + circ(0, -46, 22, col), x, y, s)
def landscape(kind, x, y, w=150, h=200):
    ox = x; body = ''
    if kind == 'hills': body = f'<g transform="translate({x} {y})">' + mount(75, h * .75, 70, 90) + hills_small(h) + '</g>'
    return body
def hills_small(h): return path(f'M0,{h*.75} Q40,{h*.55} 90,{h*.7} T150,{h*.65} L150,{h} L0,{h}Z', '#8cc46a')
def five(): 
    b = ''; w = 140; gap = 14
    kinds = []
    for k in range(5):
        x = 20 + k * (w + gap); y = 110
        inner = ''
        if k == 0: inner = mount(x + 75, y + 150, 80, 110) + rect(x, y + 150, w, 100, '#8cc46a', 0)
        if k == 1: inner = rect(x, y + 140, w, 120, '#a8d08d', 0) + ''.join(minitree(x + 30 + j * 45, y + 175 + (j % 2) * 18, .9) for j in range(3)) + ''.join(thin(x + 15 + j * 40, y + 215, x + 15 + j * 40, y + 200, DG, 3) for j in range(3))
        if k == 2: inner = rect(x, y + 150, w, 110, '#8cc46a', 0) + path(f'M{x},{y+190} Q{x+60},{y+170} {x+90},{y+210} T{x+w},{y+200}', 'none', 22, '#7cc4ee') + ''.join(thin(x + 8 + j * 14, y + 160, x + 8 + j * 14, y + 245, '#c8b040', 2) for j in range(0))
        if k == 3: inner = rect(x, y + 120, w, 70, '#4aa3df', 0) + rect(x, y + 190, w, 70, '#e8d8a0', 0) + path(f'M{x},{y+170} Q{x+40},{y+155} {x+75},{y+170} T{x+w},{y+170}', 'none', 4)
        if k == 4: inner = rect(x, y + 160, w, 100, '#d9b878', 0) + ''.join(sc(thin(0, 0, 0, -40, DG, 5) + thin(0, -20, 12, -30, DG, 4) + thin(0, -26, -12, -36, DG, 4), x + 40 + j * 55, y + 220 - (j % 2) * 20) for j in range(2))
        b += scene_panel(x, y, w, 260, '#cfe8f7', '', inner)
        b += ''.join(circ(x + 120, y + 230, 12, c) for c in ((PINK, WHITE, '#c78bd9', '#e8593b', YEL)[k],)) + dot(x + 120, y + 230, 4, YEL)
    return b
put(U2, 'term.23', five() + ''.join(T(20 + k * 154 + 70, 405, s, 's') for k, s in enumerate(('hills', 'forest', 'fields', 'shore', 'dry land'))) + title('Five kinds of place'))
put(U2, 'term.24', rect(0, 0, 800, 600, '#cfe8f7', 0) + mount(200, 300, 220, 200) + mount(520, 300, 200, 150, '#7a7a95') + sun(700, 80, 36) + rect(0, 300, 800, 300, '#8cc46a', 0) + thin(0, 300, 800, 300, INK, 4)
    + ''.join(rect(x, 400 + (k % 2) * 60, 130, 40, c, 4) for k, (x, c) in enumerate(((20, '#e8d070'), (170, '#a8d060'), (560, '#e8d070'), (640, '#a8d060')))) + path('M300,300 Q250,380 380,430 Q500,480 430,600 L520,600 Q620,470 470,400 Q400,350 360,300Z', '#4aa3df') + minitree(120, 360, .9) + minitree(160, 350, .9) + T(400, 580, 'hills, fields and a river', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
put(U2, 'term.25', dark() + circ(400, 300, 195, '#7cc4ee').replace('class="o"', 'class="o" opacity=".55"') + globe(400, 300, 170) + TL(400, 560, 'a thin layer of air', 't') + TL(650, 130, 'air', 't') + thin(630, 140, 570, 180, '#fff6e0', 3))
put(U2, 'term.26', rect(0, 0, 800, 600, '#0e1630', 0) + rect(0, 520, 800, 80, '#3a2a2a', 0) + path('M280,520 L330,400 L440,400 L490,520Z', '#6b4a3a') + ''.join(sc(path('M0,0 C-8,-10 -6,-30 0,-60 L0,0Z', 'none'), 0, 0) for _ in range(0))
    + ''.join(rect(x - 12, y, 24, 520 - y, WHITE, 12) + rect(x - 12, y, 24, 36, RED, 12) for x, y in ((250, 380), (290, 340), (520, 360), (560, 400), (600, 440))) + ''.join(el(x, 440 + (k % 2) * 40, 10, 24, '#fff6e0', 0).replace('<ellipse', '<ellipse opacity=".35"') for k, x in enumerate((390, 410, 380, 430, 400)))
    + ''.join(circ(380 + k * 12 % 70, 300 - k * 25, 6, '#8f8f98').replace('class="o"', 'class="o" opacity=".5"') for k in range(8)) + TL(400, 60, 'dark sea, hot spring on the floor', 't') + TL(250, 330, 'tube worms', 's'))
put(U2, 'term.29', rect(0, 400, 800, 200, '#8cc46a', 0) + thin(0, 400, 800, 400, INK, 4) + rect(0, 0, 800, 400, '#cfe8f7', 0) + sun(100, 90, 36)
    + sc(el(0, 0, 100, 50, WHITE) + el(-30, -8, 30, 20, '#3a2a20') + circ(110, -30, 32, WHITE) + path('M130,-32 L170,-22 L130,-10Z', '#f4b6c6') + ''.join(rect(dx, 30, 14, 60, WHITE, 4) for dx in (-70, -40, 50, 75)) + thin(-100, -10, -130, 40, INK, 5) + thin(100, -52, 120, -80, INK, 5) + thin(124, -52, 150, -75, INK, 5), 250, 420, 1.1)
    + sc(el(0, 0, 40, 22, '#c8a070') + circ(50, -14, 15, '#c8a070') + ''.join(rect(dx, 18, 7, 26, '#c8a070', 3) for dx in (-26, -10, 14, 28)), 530, 470, 1.1) + sc(el(0, 0, 20, 10, '#5a3a2a') + el(-40, -10, 44, 16, '#5a3a2a', -25) + el(40, -10, 44, 16, '#5a3a2a', 25) + circ(0, -8, 9, '#5a3a2a'), 620, 150, 1.4) + T(250, 580, 'cow', 's') + T(530, 580, 'calf', 's') + T(620, 215, 'bat', 's'))
put(U2, 'term.30', rect(0, 0, 800, 600, '#e8f0f5', 0) + path('M300,120 L300,170 Q180,220 180,330 L180,500 Q180,560 250,560 L550,560 Q620,560 620,500 L620,330 Q620,220 500,170 L500,120Z', '#f4fbff') + rect(285, 90, 230, 36, '#a8a090', 8) + rect(190, 470, 420, 85, '#7a5a3a', 18)
    + stem([(400, 480), (400, 330)], 9, '#4f9a3a') + leafy(440, 350, 1.2, -30) + leafy(360, 400, 1.2, 30) + leafy(445, 440, 1.0, -20) + T(400, 600, 'a sealed bottle garden', 's').replace('y="600"', 'y="595"')
    + sc(circ(0, -12, 0, WHITE), 0, 0) + T(660, 200, 'sealed cork', 's').replace('660', '650') + thin(600, 195, 520, 108, INK, 3))
put(U2, 'term.31', rect(0, 0, 800, 600, '#7cc4ee', 0) + stem([(400, 600), (400, 380)], 10, '#4f9a3a') + leafy(400, 320, 3.0, -10) + ''.join(circ(250 + k * 50 + (k % 2) * 20, 300 - k * 14 - (k % 3) * 40, 8 + (k % 3) * 4, '#f4fbff') for k in range(8)) + ''.join(circ(480 + k * 38, 380 - k * 40, 7 + k % 3 * 4, '#f4fbff') for k in range(5)) + T(400, 560, 'bubbles rise from a leaf in sunlight', 's').replace('y="560"', 'y="570"') + sun(90, 90, 36))
put(U2, 'term.32', rect(40, 70, 720, 460, '#e8e0c8', 10) + path('M60,90 Q200,70 260,150 Q300,260 200,330 Q110,360 60,300Z', '#5fae4a') + path('M300,100 Q500,80 720,110 L730,230 Q580,260 420,210 Q330,180 300,100Z', '#e0c070') + path('M280,380 Q480,300 740,330 L740,510 L260,510Z', '#a8d08d') + path('M60,360 Q150,400 240,460 L240,510 L60,510Z', '#e0c070')
    + T(180, 210, 'forest', 's') + T(520, 170, 'desert', 's') + T(500, 440, 'grassland', 's') + title('A map of living places').replace('y="50"', 'y="55"'))
put(U2, 'term.33', dark() + thin(40, 280, 700, 280, '#ffe680', 10) + poly([(700, 262), (748, 280), (700, 298)], '#ffe680') + circ(120, 280, 24, '#ffd84a') + rect(60, 410, 680, 50, '#e8d8a0', 4) + ''.join(thin(80 + k * 33, 410, 80 + k * 33, 410 + (24 if k % 5 == 0 else 14), INK, 3) for k in range(20)) + TL(400, 520, 'a beam of light crosses the sky', 's') + TL(400, 360, 'light travelling', 's'))
put(U2, 'term.34', rect(0, 0, 800, 600, '#cfe8f7', 0) + sun(660, 90, 44) + rect(0, 460, 800, 140, '#a9794a', 0) + el(400, 480, 220, 34, '#7cc4ee') + ''.join(f'<path d="M{x},440 q-18,-40 0,-80 t0,-80 t0,-80" fill="none" stroke="#7cc4ee" stroke-width="7" stroke-linecap="round"/>' for x in (300, 360, 420, 480)) + T(400, 575, 'water rises from a puddle in the sun', 's') + T(400, 100, 'water vapour', 's').replace('400', '260'))
put(U2, 'term.35', rect(0, 0, 800, 600, '#6b4a2a', 0) + ''.join(el(100 + (k * 137) % 600, 60 + (k * 89) % 480, 40, 12, '#7a5a3a') for k in range(8)) + rect(170, 120, 460, 360, 'none', 6, 'stroke-width="12"') + ''.join(circ(220 + (k * 83) % 360, 170 + (k * 61) % 260, 9, '#2a1a0a') for k in range(9)) + T(400, 560, 'a square frame on mud: count the holes', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
put(U2, 'term.37', ''.join(thin(400, 300, 400 + dx, 300 + 150, GREY, 0) for dx in ()) + circ(400, 280, 100, '#e8593b') + circ(260, 400, 55, '#4aa3df') + circ(540, 400, 55, '#4aa3df') + T(400, 292, 'O', 't') + T(260, 412, 'H', 't') + T(540, 412, 'H', 't') + T(400, 540, 'a water molecule: 3 joined balls', 's') + T(400, 120, 'bent, not straight', 's'))

def nest_boxes(labels, cols):
    b = ''
    n = len(labels)
    for k in range(n):
        m = 30 + k * 50; b += rect(m, 90 + k * 40, 800 - 2 * m, 480 - k * 80, cols[k], 14)
    for k, l in enumerate(labels): b += T(400, 90 + k * 40 + 30, l, 's')
    return b
put(U2, 'expl.0', nest_boxes(('biosphere: all life on Earth', 'ecosystem: living + air, rain, soil', 'community: crows, mynas, neem trees', "population: the town's crows", 'organism: one crow'), ('#d8ecc0', '#cfe8f7', '#fff1c9', '#f4d6d0', '#e8e0f0'))
    + bird(400, 355, 1.0, '#1f2230', '#1f2230') + title('Five boxes, one crow'))
put(U2, 'expl.2', ''.join(rect(10 + (k % 2) * 395, 70 + (k // 2) * 260, 385, 240, '#efe3c6', 14) for k in range(4))
    + ''.join(cellc(30 + (x * 79) % 340, 100 + (y * 53) % 160, 12) for x, y in ((1, 1), (2, 3), (3, 2), (4, 5), (5, 1), (6, 4))).replace('class="o"', 'class="o"')
    + ''.join(cellc(420 + 90 + k * 45, 140 + (k % 3) * 40, 12) for k in range(0)) + ''.join(cellc(x, y, 12) for x, y in ((480, 120), (500, 240), (640, 110), (730, 230), (520, 180), (700, 160))) + ''.join(arrow(x, y, 600, 190) for x, y in ())
    + el(600, 330 - 130 + 60 * 0, 0, 0, 'none') + el(180, 460, 70, 32, '#e8d8a0') + ''.join(cellc(130 + k * 22, 455 + (k % 2) * 6, 11) for k in range(5)) + dot(255, 452, 4) + dot(255, 468, 4)
    + rect(570, 490, 16, 60, '#e8d8a0', 4) + circ(578, 470, 32, '#e8d8a0') + ''.join(circ(578 + (k % 2) * 14 - 7, 460 + (k // 2) * 14, 7, '#cfeab0') for k in range(4))
    + arrow(395, 190, 420, 190).replace('395', '392') + arrow(395, 450, 420, 450) + ''.join(T(x, y, s, 's') for x, y, s in ((200, 98, '1 scattered cells'), (595, 98, '2 streaming together'), (200, 358, '3 a tiny slug'), (595, 358, '4 stalk with a ball on top'))) + title('One life that is many cells'))
def gir_map():
    return path('M110,260 Q160,110 330,100 Q540,90 650,200 Q720,330 600,440 Q420,520 240,460 Q90,400 110,260Z', '#cfe8a8')
put(U2, 'expl.4', gir_map() + ''.join(sc(el(0, 0, 18, 9, '#d9a15b') + circ(15, -3, 8, '#8a5a2b'), x, y, 1) for x, y in ((250, 220), (300, 300), (380, 180), (420, 280), (480, 360), (520, 230), (350, 380), (560, 320), (230, 340), (450, 170), (300, 160), (400, 400)))
    + rect(580, 40, 190, 80, '#1f2440', 10) + '<text x="675" y="100" text-anchor="middle" style="font:700 52px sans-serif;fill:#ffd84a">891</text>' + T(230, 520, 'Gir region, Gujarat', 's') + T(400, 570, 'each mark is a lion; the number is a count', 's').replace('y="570"', 'y="565"'))
put(U2, 'expl.5', rect(0, 500, 800, 100, '#c9b17a', 0) + thin(0, 500, 800, 500, INK, 4) + tree(300, 510, 1.8, '#3f8a3a', '#7a5a3a', 140) + ''.join(circ(x, y, 13, '#c8643a') for x, y in ((230, 230), (300, 190), (360, 230), (270, 280), (340, 300), (200, 310)))
    + bird(130, 250, .6, '#5aa03a', '#f2a516', False, None, '#d03a3a') + sc(el(0, 8, 24, 14, '#5a3a2a') + el(-20, 2, 22, 8, '#5a3a2a', 30) + el(20, 2, 22, 8, '#5a3a2a', -30), 400, 200, 1) + sc(el(0, 0, 22, 14, '#b8864a') + el(-22, -8, 26, 8, '#b8864a', -40) + circ(22, -6, 9, '#b8864a'), 230, 400, 1) + sc(el(0, 0, 26, 20, '#8a6a4a') + circ(24, -16, 14, '#c8a070') + thin(-26, 0, -50, 24, '#8a6a4a', 6), 360, 390, 1)
    + ''.join(sc(ant('#222', '#222', '#222'), 150 + k * 25, 480, .08, 180) for k in range(5))
    + glass(620, 250, 130, rect(0, 0, 800, 600, '#c8643a', 0) + el(620, 250, 62, 34, '#e8d0a0', -20) + el(595, 250, 20, 12, '#cfe8ff', -20) + el(645, 250, 20, 12, '#cfe8ff', 20) + circ(620, 245, 5, INK), False)
    + T(130, 190, 'barbet', 's') + T(400, 150, 'bat', 's') + T(230, 450, 'squirrel', 's') + T(380, 440, 'monkey', 's') + T(150, 530, 'ants', 's') + T(620, 420, 'a fig wasp inside a fig', 's') + dashed([(440, 250), (500, 250)], GREY, 3))
put(U2, 'expl.6', rect(0, 0, 400, 600, '#cfe8f7', 0) + rect(400, 0, 400, 600, '#cfe8f7', 0) + '<clipPath id="lb"><rect x="0" y="0" width="400" height="600"/></clipPath><g clip-path="url(#lb)">' + ''.join(path(f'M-20,{y} Q100,{y-50} 220,{y-10} T420,{y-20} L420,600 L-20,600Z', c) for y, c in ((220, '#8a8aa0'), (330, '#3f8a3a'), (440, '#a8d08d'))) + ''.join(thin(0, y, 400, y - 20, INK, 5) for y in (265, 375)) + '</g>'
    + ''.join(circ(430 + (k * 61) % 340, 190 + (k * 47) % 320, 24, c).replace('class="o"', 'class="o" opacity=".75"') for k, c in enumerate(('#8a8aa0', '#3f8a3a', '#a8d08d') * 6)) + thin(400, 0, 400, 600, INK, 6)
    + T(200, 520, 'tidy bands with lines', 's').replace('y="520"', 'y="560"') + T(600, 560, 'real: kinds overlap and fade', 's') + T(200, 60, 'on paper', 't') + T(600, 60, 'on the hill', 't'))
put(U2, 'expl.7', rect(0, 0, 800, 600, '#cfe8f7', 0) + sun(120, 90, 36) + rect(0, 240, 800, 220, '#7cc4ee', 0) + rect(0, 460, 800, 140, '#6b4a2a', 0) + thin(0, 240, 800, 240, INK, 4)
    + ''.join(stem([(x, 520), (x, 260)], 6, '#3b7a2c') + el(x, 240, 50, 14, '#4f9a3a') for x in (300, 500)) + ''.join(thin(x, 540, x + 20, 500, '#e8d8a0', 5) for x in (280, 320, 480, 520)) + flower(400, 230, 50, 8, PINK, YEL)
    + el(420, 340, 40, 18, '#f0a020') + el(640, 380, 36, 15, '#f0a020') + sc(bird(0, 0, .7, '#2a8ac8', '#1f2230', True, '#f2a516'), 700, 150, 1)
    + ''.join(arrow(210 + k * 30, 130 + k * 14, 270 + k * 30, 190 + k * 14) for k in range(1)) + ''.join(f'<path d="M{x},225 q-10,-24 0,-48 t0,-40" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/>' for x in (560, 600, 700))
    + T(300, 575, 'lotus roots in mud', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(640, 330, 'fish', 's').replace('640', '640').replace('y="330"', 'y="330"') + T(700, 100, 'kingfisher', 's') + T(630, 120, 'vapour', 's').replace('630', '580') + T(240, 130, 'sunlight', 's'))
def conts():
    return (path('M120,190 Q170,170 230,200 Q240,260 190,320 Q160,380 160,420 Q120,420 120,340Z', '#7ab648') + path('M360,200 Q440,180 500,220 Q530,300 490,380 Q430,420 400,370 Q350,300 360,200Z', '#7ab648')
            + path('M520,150 Q620,120 700,180 Q700,260 630,280 Q580,230 520,150Z', '#7ab648'))
put(U2, 'expl.8', circ(400, 310, 260, '#4aa3df') + '<clipPath id="gl"><circle cx="400" cy="310" r="260"/></clipPath><g clip-path="url(#gl)">' + conts() + '</g>' + circ(400, 310, 260, 'none')
    + f'<path d="M400,300 Q320,230 230,260" fill="none" stroke="#b8864a" stroke-width="38" stroke-linecap="round" opacity=".7"/>' + poly([(225, 235), (225, 285), (190, 262)], '#b8864a')
    + f'<path d="M640,200 Q620,230 600,330 Q540,370 460,360" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round" marker-end="url(#a)"/>' + sc(el(0, 0, 20, 7, INK) + el(0, -6, 5, 8, INK, 30), 640, 200, 1) + dot(610, 300, 6, RED)
    + T(250, 200, 'Amazon', 's') + T(450, 160, 'Sahara dust', 's').replace('450', '430') + T(690, 140, 'Siberia', 's') + T(670, 340, 'India', 's') + T(400, 590, 'dust and falcons cross the planet', 's'))
def panel5():
    b = ''
    for k in range(5):
        x = 20 + k * 154
        inner = ''
        if k == 0: inner = mount(x + 70, 270, 90, 130) + rect(x, 270, 140, 80, '#8cc46a', 0)
        if k == 1: inner = rect(x, 250, 140, 100, '#a8d08d', 0) + ''.join(minitree(x + 30 + j * 40, 300 + (j % 2) * 20, .9) for j in range(3))
        if k == 2: inner = rect(x, 250, 140, 100, '#8cc46a', 0) + path(f'M{x},295 Q{x+60},270 {x+90},320 T{x+140},310', 'none', 22, '#7cc4ee') + rect(x + 10, 255, 40, 14, '#e8d070', 3)
        if k == 3: inner = rect(x, 220, 140, 60, '#4aa3df', 0) + rect(x, 280, 140, 70, '#e8d8a0', 0)
        if k == 4: inner = rect(x, 270, 140, 80, '#d9b878', 0) + sc(thin(0, 0, 0, -40, DG, 5) + thin(0, -20, 12, -30, DG, 4), x + 70, 330)
        b += scene_panel(x, 170, 140, 180, '#cfe8f7', '', inner)
    return b
put(U2, 'expl.9', panel5() + ''.join(circ(20 + k * 154 + 112, 330, 14, c) + dot(20 + k * 154 + 112, 330, 4, YEL) for k, c in enumerate((PINK, WHITE, '#c78bd9', '#e8593b', YEL))) + ''.join(T(20 + k * 154 + 70, 390, s, 's') for k, s in enumerate(('mountain', 'forest pasture', 'river farmland', 'seashore', 'dry land'))) + title('Five places, five flowers'))
put(U2, 'expl.11', dark() + circ(400, 300, 220, '#9be28a').replace('class="o"', 'class="o" opacity=".75"') + globe(400, 300, 170) + TL(400, 570, 'thin green layer of life, drawn thicker than true', 's') + TL(660, 120, 'life layer', 's') + thin(640, 130, 570, 190, '#fff6e0', 3))
put(U2, 'expl.12', rect(0, 0, 800, 200, '#cfe8f7', 0) + rect(0, 200, 400, 140, '#cfe8f7', 0) + mount(160, 300, 150, 140) + mount(300, 300, 120, 100, '#7a7a95') + rect(0, 300, 400, 300, '#8a7a6a', 0) + rect(400, 200, 400, 140, '#4aa3df', 0) + rect(400, 340, 400, 140, '#2a5a8a', 0) + rect(400, 480, 400, 120, '#8a7a6a', 0)
    + rect(0, 440, 400, 160, '#6a5a4a', 0) + thin(0, 300, 400, 300, INK, 4) + thin(400, 200, 800, 200, INK, 4) + thin(0, 440, 800, 440, '#fff6e0', 0) + thin(400, 0, 400, 600, INK, 4)
    + sc(el(0, 0, 40, 12, '#3a2a20') + el(-20, -8, 30, 10, '#3a2a20', -20) + el(20, -8, 30, 10, '#3a2a20', 20), 600, 80, 1.1) + ''.join(sc(el(0, 0, 14, 6, INK) + el(-7, -4, 8, 4, INK, 20), 80 + k * 32, 110 - (k % 2) * 16, 1) for k in range(5))
    + ''.join(rect(x - 8, y, 16, 560 - y, WHITE, 8) + rect(x - 8, y, 16, 24, RED, 8) for x, y in ((520, 400), (560, 380), (600, 430))) + rect(480, 540, 160, 24, '#4a3a3a', 6) + ''.join(dot(60 + (k * 53) % 300, 460 + (k * 37) % 120, 3, '#f6c744') for k in range(14)) + ''.join(thin(x, 460, x + 14, 500, '#4a3a2a', 3) for x in (100, 200, 300))
    + T(600, 130, 'vulture', 's').replace('600', '640').replace('y="130"', 'y="125"') + T(160, 180, 'geese over mountains', 's') + T(700, 470, 'tube worms at a vent', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(200, 590, 'microbes deep in rock', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))

def book(x, y, w, h, rungs, lab):
    b = rect(x, y, w, h, '#fffdf2', 6) + thin(x + w / 2, y, x + w / 2, y + h, INK, 3)
    for k in range(rungs):
        yy = y + 40 + k * (h - 80) / max(rungs - 1, 1)
        b += rect(x + 24, yy - 12, w / 2 - 48, 24, '#cfe8a8' if k % 2 else '#f4d6d0', 6)
    return b + T(x + w * .75, y + h / 2, lab, 's')
put(U2, 'expl.16', book(20, 120, 250, 360, 3, '3 rungs') + book(285, 120, 250, 360, 5, '5 rungs') + book(550, 120, 230, 360, 7, '7 rungs') + title('Three books, three ladders') + T(400, 540, 'same crow, different number of levels', 's'))
put(U2, 'expl.17', dark() + circ(220, 400, 80, '#4aa3df') + path('M170,380 Q210,350 240,380 Q230,420 190,430Z', '#7ab648') + TL(220, 520, 'Earth: the only life we know', 's')
    + sc(rect(-70, -18, 140, 36, '#c9ced8', 8) + rect(-85, -26, 30, 52, '#8f8f98', 6) + rect(60, -12, 30, 24, '#8f8f98', 4) + rect(-30, 18, 12, 60, '#8f8f98', 3) + rect(20, 18, 12, 60, '#8f8f98', 3), 440, 320, 1, -25)
    + circ(660, 150, 34, '#6b5a7a') + '<text x="660" y="165" text-anchor="middle" style="font:700 44px sans-serif;fill:#fff6e0">?</text>' + dashed([(520, 270), (630, 175)], '#fff6e0', 3) + TL(660, 215, 'faint planet', 's'))
put(U2, 'expl.18', ''.join(thin(100 + k * 86, 80, 100 + k * 86, 540, '#8f8f98', 3) for k in range(8)) + ''.join(thin(60, 110 + k * 80, 740, 110 + k * 80, '#8f8f98', 3) for k in range(6))
    + ''.join(circ(100 + c * 86, 110 + r * 80, 22, '#e8f6ff') + ''.join(dot(100 + c * 86 + dx * 9, 110 + r * 80 + dy * 9, 2.5, '#4aa3df') for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0))) + circ(100 + c * 86 - 7, 110 + r * 80 - 8, 5, WHITE) for r in range(6) for c in range(8))
    + title("A net of jewels: each shows all the others"))
put(U2, 'story.2', rect(0, 380, 800, 220, '#8a7a6a', 0) + thin(0, 380, 800, 380, INK, 4) + rect(0, 0, 800, 380, '#cfe8f7', 0) + ''.join(el(100 + k * 150, 400 + (k % 2) * 60, 60, 12, '#6b5a4a') for k in range(5))
    + sc(el(0, 0, 100, 60, '#8a6a4a') + ''.join(thin(sg * 70, 20, sg * 130, 70 + k * 10, '#8a6a4a', 8) for sg in (-1, 1) for k in (0, 1, 2)) + ''.join(circ(sg * 40, -50, 14, '#8a6a4a') + dot(sg * 40, -52, 6, INK) for sg in (-1, 1)) + thin(-100, 10, -160, -20, '#8a6a4a', 14) + thin(70, -20, 130, -70, '#8a6a4a', 16) + el(170, -90, 52, 36, '#f28c28', -35) + el(215, -150, 14, 46, '#f28c28', 25) + el(240, -100, 14, 42, '#f28c28', 65), 340, 400, 1.2) + T(400, 570, 'a small crab, one very large claw', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
put(U2, 'story.5', rect(0, 0, 800, 600, '#cfe8f7', 0) + rect(0, 280, 800, 320, '#8a7a6a', 0) + thin(0, 280, 800, 280, INK, 4) + path('M0,470 Q200,440 400,460 T800,440 L800,600 L0,600Z', '#4aa3df').replace('class="o"', 'class="o" opacity=".75"')
    + el(540, 340, 90, 20, '#3a2810') + path('M450,345 Q500,290 560,300 Q610,320 630,345Z', '#6b5a4a')
    + sc(el(0, 0, 55, 34, '#8a6a4a') + ''.join(thin(sg * 40, 15, sg * 85, 50, '#8a6a4a', 6) for sg in (-1, 1)) + ''.join(circ(sg * 20, -34, 8, '#8a6a4a') for sg in (-1, 1)) + el(60, -20, 36, 18, '#f28c28', 30), 330, 340, 1.8)
    + thin(400, 360, 460, 345, '#6b5a4a', 10) + T(540, 270, 'plug of mud over the burrow', 's') + T(400, 560, 'water creeps across the flat', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
put(U2, 'story.4', rect(0, 0, 250, 600, '#cfe8f7', 0) + mount(80, 260, 110, 160) + mount(200, 260, 90, 100, '#7a7a95') + rect(0, 260, 250, 340, '#8cc46a', 0) + f'<path d="M110,260 Q200,340 280,400 Q360,460 420,520" fill="none" stroke="#a9794a" stroke-width="44" stroke-linecap="round"/><path d="M110,260 Q200,340 280,400 Q360,460 420,520" fill="none" stroke="#7a5a3a" stroke-width="30" stroke-linecap="round"/>'
    + rect(400, 300, 400, 300, '#4aa3df', 0) + ''.join(tree(x, 440, .4, '#3f8a3a', '#7a5a3a', 80) for x in (440, 500, 560)) + ''.join(el(x, y, 14, 6, '#f6a0a0', 20) for x, y in ((650, 480), (700, 520), (730, 470))) + arrow(620, 500, 720, 540)
    + bird(560, 180, .6, WHITE, '#f2a516') + arrow(500, 200, 330, 120) + tree(300, 150, .5, '#3f8a3a', '#7a5a3a', 80)
    + thin(430, 380, 520, 380, '#fff6e0', 4) + T(60, 570, 'mud from far hills', 's') + T(560, 560, 'prawns swim out', 's') + T(540, 270, 'tide in and out', 's') + T(510, 110, 'egret to village tree', 's'))

# =================== family tree of life L4 ===================
U3 = 'sci.evolution.family-tree-of-life.L4'
def cat(x, y, s=1, col='#d9a15b', stripes=False, flip=False, mane=False, dog=False, bellycol=None):
    b = f'<path d="M-44,-6 Q-80,-20 -70,-52" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-44,-6 Q-80,-20 -70,-52" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
    b += ''.join(rect(dx, 8, 11, 34, col, 4) for dx in (-34, -14, 18, 34))
    b += el(0, 0, 48, 24, col)
    if stripes: b += ''.join(f'<path d="M{dx},-22 Q{dx+4},-10 {dx},0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for dx in (-28, -10, 8, 26)) + ''.join(thin(dx, -20, dx + 2, -8, INK, 4) for dx in ())
    if mane: b += circ(50, -16, 30, '#8a5a2b')
    b += circ(52, -16, 20, col)
    if dog: b += el(40, -22, 8, 20, '#8a5a2b', 15) + el(70, -10, 14, 9, col) + dot(80, -12, 4)
    else: b += poly([(38, -30), (44, -52), (54, -34)], col) + poly([(56, -34), (66, -50), (68, -28)], col) + dot(58, -20, 3.5) + dot(46, -20, 3.5) + dot(52, -12, 3, '#d4607a')
    if stripes: b += thin(46, -30, 48, -24, INK, 4) + thin(56, -32, 56, -26, INK, 4)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def tiger(x, y, s=1, flip=False): return cat(x, y, s, '#f28c28', True, flip)
def lion2(x, y, s=1, flip=False): return cat(x, y, s, '#d9a15b', False, flip, True)
def dog(x, y, s=1, flip=False): return cat(x, y, s, '#c8a070', False, flip, False, True)
def rohu(x, y, s=1, flip=False):
    b = path('M-60,0 L-90,-30 L-90,30Z', '#8f8f98') + el(0, 0, 62, 28, '#b8c4d0') + path('M-10,-26 Q10,-50 30,-26Z', '#8f8f98') + circ(40, -4, 5, WHITE) + dot(41, -4, 2.5) + thin(30, -10, 30, 12, INK, 3)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def sparrow(x, y, s=1, flip=False): return bird(x, y, s, '#8a6a4a', '#d8a030', flip, '#e8d8b0')
def frog(x, y, s=1, col='#6bb04a'):
    return sc(el(0, 0, 44, 28, col) + circ(30, -22, 16, col) + circ(36, -32, 8, WHITE) + dot(38, -32, 3) + path('M-30,10 Q-60,30 -52,44 L-20,40Z', col) + path('M20,14 Q30,40 50,40 L46,24Z', col), x, y, s)
def lizard(x, y, s=1):
    return sc(f'<path d="M-90,10 Q-60,30 -30,5 L40,5 L40,-5 L-30,-5 Q-60,-25 -90,-10Z" fill="#9cc060" class="o"/>' + el(0, 0, 40, 14, '#9cc060') + circ(52, -2, 14, '#9cc060') + dot(58, -6, 3) + ''.join(thin(dx, 10, dx + 10, 30, INK, 5) for dx in (-20, 20)), x, y, s)
def batf(x, y, s=1):
    return sc(path('M0,0 Q-50,-60 -140,-30 Q-110,-10 -100,10 Q-70,0 -50,20 Q-30,10 0,20Z', '#5a3a2a') + path('M0,0 Q50,-60 140,-30 Q110,-10 100,10 Q70,0 50,20 Q30,10 0,20Z', '#5a3a2a') + el(0, 8, 14, 26, '#6a4a3a') + circ(0, -22, 12, '#6a4a3a') + poly([(-10, -30), (-8, -46), (-2, -32)], '#6a4a3a') + poly([(10, -30), (8, -46), (2, -32)], '#6a4a3a'), x, y, s)
def rtree(spec, x0, x1, y0, y1, col=INK, w=6, hl=None):
    def height(n): return 0 if isinstance(n, str) else 1 + max(height(c) for c in n)
    def leafs(n): return [n] if isinstance(n, str) else [l for c in n for l in leafs(c)]
    H = height(spec); leaves = leafs(spec); step = (y1 - y0) / max(len(leaves) - 1, 1); ypos = {l: y0 + i * step for i, l in enumerate(leaves)}
    segs = []; forks = []; hls = []
    def nx(n): return x1 if isinstance(n, str) else x0 + (x1 - x0) * (1 - height(n) / H)
    def go(n):
        if isinstance(n, str): return ypos[n]
        ys = [go(c) for c in n]; x = nx(n); ym = (min(ys) + max(ys)) / 2
        segs.append((x, min(ys), x, max(ys)))
        for c, cy in zip(n, ys):
            segs.append((x, cy, nx(c), cy))
            if hl in leafs(c): hls.append((x, cy, nx(c), cy)); hls.append((x, cy, x, ym))
        forks.append((x, ym)); return ym
    ry = go(spec); segs.append((x0 - 50, ry, nx(spec), ry)); hls.append((x0 - 50, ry, nx(spec), ry))
    svg = ''.join(thin(a, b_, c, d, col, w) for a, b_, c, d in segs)
    if hl: svg += ''.join(thin(a, b_, c, d, '#f28c28', w + 8) for a, b_, c, d in hls)
    return svg, ypos, forks, (x0 - 50, ry)
def forkdot(x, y, r=10, f=RED): return circ(x, y, r, f)
def lab(x, y, s, a='start'): return T(x, y, s, 's', a)

put(U3, 'term.0', ''.join(bird(180 + k * 62, 480 - k * 78, 1.1 - k * .12, '#1f2230', '#1f2230').replace('<g', f'<g opacity="{1-k*.17:.2f}"', 1) for k in range(5)) + ''.join(thin(260 + k * 62, 470 - k * 78, 300 + k * 62, 410 - k * 78, GREY, 3) for k in range(4)) + T(250, 560, 'her', 's').replace('her', 'a crow, and her parents behind her') )
put(U3, 'term.1', ''.join(tree(150 + k * 220, 470 - k * 10, 1.05 - k * .2, '#3f8a3a', '#7a5a3a', 110).replace('<g', f'<g opacity="{1-k*.25:.2f}"', 1) for k in range(3)) + ''.join(arrow(300 + k * 220, 300, 250 + k * 220 + 20, 300).replace('300', '300') for k in range(0)) + arrow(400, 250, 330, 250) + arrow(620, 250, 550, 250) + T(150, 560, 'a mango tree', 's') + T(370, 560, 'its parent tree', 's') + T(600, 560, 'and an older one', 's'))
put(U3, 'term.3', dog(180, 470, .9) + dog(580, 470, .9, True) + thin(250, 410, 400, 220, INK, 5) + thin(520, 410, 400, 220, INK, 5) + circ(400, 160, 100, 'none').replace('class="o"', 'class="o" stroke="#e8593b"') + dog(400, 190, 1.1) + T(190, 540, 'puppy', 's') + T(610, 540, 'puppy', 's') + T(400, 90, 'one shared dog', 's').replace('y="90"', 'y="45"').replace('s', 's') + T(400, 575, 'both come from one dog: a shared parent', 's'))
tr = rtree((('lion', 'tiger'), 'cat'), 160, 600, 150, 450)
put(U3, 'term.4', tr[0] + tiger(660, 200, .8, False).replace('translate(660 200)', 'translate(660 160)') + cat(660, 420, .8) + T(670, 255, 'tiger', 's') + T(670, 475, 'pet cat', 's') + T(300, 560, 'two branches that join low down', 's')) if False else None
def twotree(a, b, cola, colb, fy=300):
    return ''
put(U3, 'term.4', thin(120, 300, 260, 300, INK, 6) + thin(260, 300, 260, 160, INK, 6) + thin(260, 300, 260, 440, INK, 6) + thin(260, 160, 540, 160, INK, 6) + thin(260, 440, 540, 440, INK, 6) + forkdot(260, 300) + tiger(630, 170, .8) + cat(630, 430, .8) + T(630, 240, 'tiger', 's') + T(630, 500, 'pet cat', 's') + T(200, 340, 'fork', 's'))
put(U3, 'term.5', rect(60, 120, 320, 360, '#efe3c6', 14) + rect(420, 120, 320, 360, '#efe3c6', 14) + cat(220, 330, 1.7) + tiger(580, 320, 1.4) + T(220, 520, 'pet cat', 't') + T(580, 520, 'tiger', 't') + title('Two cats, two names'))
put(U3, 'term.6', path('M40,330 L400,170 L760,330Z', '#c8643a') + rect(60, 330, 680, 220, '#efe3c6', 6) + ''.join(rect(90 + k * 150, 380, 90, 140, '#8a6a4a', 4) for k in range(5)) + ''.join(sparrow(110 + k * 90, 300 - abs(k - 3) * 22 + k * 0, .55, k % 2 == 0) for k in range(7)).replace('300', '300') + T(400, 590, 'sparrows on a market street roof', 's').replace('y="590"', 'y="585"'))
ring = lambda x, y, r=22: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{RED}" stroke-width="7"/>'
put(U3, 'term.7', cat(210, 330, 1.7) + bird(580, 330, 2.0, '#1f2230', '#1f2230') + ''.join(ring(x, 378, 17) for x in (152, 186, 241, 268)) + ring(566, 322, 36) + ring(568, 400, 16) + ring(600, 400, 16) + T(210, 520, 'cat: 4 legs', 's') + T(580, 520, 'crow: 2 legs, 2 wings', 's'))
put(U3, 'term.8', glass(400, 290, 230, rect(0, 0, 800, 600, '#fff9e0', 0) + ''.join(el(210 + (k * 67) % 380, 130 + (k * 43) % 320, 20, 14, '#e8d8a0', (k * 50) % 180) + dot(210 + (k * 67) % 380 + 3, 130 + (k * 43) % 320 + 1, 4, '#c8a030') for k in range(22)), False) + T(400, 565, 'a drop of curd, magnified', 's'))
put(U3, 'term.9', circ(400, 260, 110, '#e8593b') + circ(250, 400, 70, '#4aa3df') + circ(550, 400, 70, '#4aa3df') + T(400, 275, 'O', 't') + T(250, 412, 'H', 't') + T(550, 412, 'H', 't') + T(400, 520, 'water: 1 oxygen + 2 hydrogen', 's') + T(400, 570, 'drawn far bigger than real', 's'))
def helix(x0, y0, x1, n=14, amp=60):
    b = ''
    for k in range(n):
        x = x0 + (x1 - x0) * k / (n - 1); a = amp * math.sin(k * .8)
        b += thin(x, y0 - a, x, y0 + a, [BLUE, RED, GREEN, YEL][k % 4], 7)
    b += f'<path d="M{x0},{y0} ' + ' '.join(f'L{x0+(x1-x0)*k/60:.0f},{y0-amp*math.sin(k*.8*(n-1)/60):.0f}' for k in range(61)) + f'" fill="none" stroke="{INK}" stroke-width="6"/>'
    b += f'<path d="M{x0},{y0} ' + ' '.join(f'L{x0+(x1-x0)*k/60:.0f},{y0+amp*math.sin(k*.8*(n-1)/60):.0f}' for k in range(61)) + f'" fill="none" stroke="{INK}" stroke-width="6"/>'
    return b
put(U3, 'term.10', circ(400, 300, 250, '#cfeab0') + circ(400, 300, 170, '#8aa844') + helix(260, 300, 540, 14, 70) + T(400, 580, 'a twisted ladder (DNA) inside a cell', 's').replace('y="580"', 'y="575"') + T(400, 70, 'cell, drawn very large', 's'))
put(U3, 'term.11', ''.join(thin(80 + k * 22, 300 - 70, 80 + k * 22, 300 + 70, [BLUE, RED, GREEN, YEL][k % 4], 8) for k in range(32)) + ''.join(thin(80 + k * 22, 300 - 70, 80 + k * 22, 300 + 70, [ORG, PINK][k % 2], 14) for k in range(12, 19)) + thin(70, 220, 790, 220, INK, 7) + thin(70, 380, 790, 380, INK, 7) + rect(228, 195, 190, 210, 'none', 5).replace('class="o"', 'class="o" stroke="#e8593b"') + T(323, 170, 'one gene', 't') + T(400, 520, 'a long ladder; one short stretch is a gene', 's'))

def ghosttree(x, y, s, fog=False):
    return ''
put(U3, 'term.13', thin(60, 300, 330, 300, INK, 12) + ''.join(thin(330, 300, 700, y, INK, 8) for y in (130, 230, 370, 470)) + circ(330, 300, 14, RED) + '<text x="150" y="250" text-anchor="middle" style="font:700 90px sans-serif;fill:#e8593b">?</text>' + T(330, 345, 'where all branches meet', 's') + T(400, 560, 'the base of the tree', 's'))
animals7 = ('crow', 'sparrow', 'lion', 'tiger', 'cat', 'dog', 'rohu')
spec7 = (('rohu', (('crow', 'sparrow'), (('dog', ('cat', ('lion', 'tiger'))),))))
def icon(name, x, y, s=.55):
    return {'crow': lambda: bird(x, y, s * 1.0, '#1f2230', '#1f2230'), 'sparrow': lambda: sparrow(x, y, s * 1.0), 'lion': lambda: lion2(x, y, s), 'tiger': lambda: tiger(x, y, s), 'cat': lambda: cat(x, y, s), 'dog': lambda: dog(x, y, s), 'rohu': lambda: rohu(x, y, s)}[name]()
sp7 = ('rohu', (('crow', 'sparrow'), ('dog', ('cat', ('lion', 'tiger')))))
t7 = rtree(sp7, 140, 560, 90, 540)
def tree_icons(t, labels=True, ringed=False):
    b = t[0]
    for n, y in t[1].items():
        b += icon(n, 650, y + 8, .5)
        if ringed: b += ring(650, y - 4, 44)
        if labels: b += lab(715, y + 8, n)
    return b
put(U3, 'term.14', tree_icons(t7, False).replace('<g transform="translate(650', '<g transform="translate(660'))
put(U3, 'term.15', tree_icons(t7, True, True))
t3 = rtree(sp7, 140, 560, 90, 540)
t16 = rtree(sp7, 140, 560, 90, 540, hl='crow')
put(U3, 'term.16', t16[0] + tree_icons(t16, True))
put(U3, 'term.17', thin(120, 150, 400, 300, INK, 9) + thin(120, 450, 400, 300, INK, 9) + thin(400, 300, 680, 300, INK, 9) + circ(400, 300, 22, RED) + T(400, 360, 'fork: two lines join here', 's') + T(400, 100, 'a shared parent lived at the dot', 's'))
put(U3, 'term.18', path('M80,420 Q60,200 260,130 Q500,70 680,160 Q760,300 700,440 Q400,520 80,420Z', '#a8a8b0') + ''.join(thin(300 + k * 45, 250 + (k % 2) * 6, 340 + k * 45 + 22, 330 + (k % 2) * 6, '#7a7a85', 4) for k in range(0)) + path('M250,350 Q370,200 560,260 Q470,360 250,350Z', '#8a8a95') + thin(250, 350, 520, 285, '#6a6a75', 5) + ''.join(thin(300 + k * 45, 340 - k * 12, 320 + k * 45, 280 - k * 6, '#6a6a75', 3) for k in range(5)) + T(400, 540, 'a leaf pressed into rock long ago', 's'))
put(U3, 'term.19', cat(300, 360, 2.0) + arrow(560, 230, 380, 335) + T(620, 205, 'feature: hair', 't').replace('620', '600') + '<g opacity=".0"/>')
nest = lambda labels, cols, y0=70: ''.join(rect(30 + k * 40, y0 + k * 38, 740 - k * 80, 470 - k * 76, cols[k], 14) + T(70 + k * 40, y0 + k * 38 + 30, labels[k], 's', 'start') for k in range(len(labels)))
put(U3, 'term.20', nest(('backbone: rohu', 'four limbs: frog', 'water-bag egg: crow', 'hair and milk: cat'), ('#cfe8f7', '#d8ecc0', '#fff1c9', '#f4d6d0')) + cat(400, 410, .8) + '')
put(U3, 'term.21', rohu(250, 200, 1.7) + bird(520, 430, 1.7, '#1f2230', '#1f2230') + thin(150, 200, 330, 200, WHITE, 0) + ''.join(el(150 + k * 22, 200, 8, 14, '#fffdf0') for k in range(12)) + ''.join(el(330 + k * 22 + 10, 440, 8, 14, '#fffdf0', 70) for k in range(0)) + ''.join(el(490 + k * 20 - 120 + 80, 432 + (k % 2) * 0, 8, 13, '#fffdf0', 80) for k in range(7)) + T(250, 300, 'rohu: bones in a row (backbone)', 's') + T(520, 560, 'crow: a backbone too', 's'))
def limb(x, y, s, up, lo, hand, rot=0):
    b = rect(-12, -80 * up, 24, 80 * up, '#4aa3df', 8) + rect(-26, 0, 20, 70 * lo, '#7ab648', 8).replace('x="-26"', 'x="-28"') + rect(6, 0, 20, 70 * lo, '#f28c28', 8) 
    b = f'<g transform="translate(0 {80*up})">' + rect(-12, -80 * up, 24, 80 * up, '#4aa3df', 8) + rect(-24, 0, 20, 70 * lo, '#7ab648', 8) + rect(4, 0, 20, 70 * lo, '#f28c28', 8) + ''.join(rect(-30 + k * 12, 70 * lo + 4, 9, 40 * hand, '#f6c744', 4) for k in range(5)) + '</g>'
    return sc(b, x, y, s, rot)
put(U3, 'term.23', ''.join(limb(110 + k * 190, 110, 1.4, up, lo, hd) + T(110 + k * 190, 510, n, 's') for k, (up, lo, hd, n) in enumerate(((1, 1, .5, 'cat leg'), (.7, 1, 1.4, 'bat wing'), (.8, .5, .9, 'whale flipper'), (1, .8, .3, 'crow wing')))) + title('Same bones, same colours') + T(400, 560, 'upper arm blue, two lower bones, finger bones yellow', 's'))
def bone(p, q, w=9): return thin(*p, *q, INK, w + 5) + thin(*p, *q, '#fff3d0', w)
def batwing_s():
    tips = [(240, -90), (275, -20), (255, 60), (205, 125)]
    wr = (135, -15); b = poly([(0, 10), (70, -35), wr] + tips + [(40, 110)], '#a0705a')
    for t in tips: b += bone(wr, t, 6)
    b += bone((0, 10), (70, -35), 12) + bone((70, -35), wr, 10) + bone(wr, (150, -50), 6)
    return b
def crowwing_s():
    b = ''.join(el(120 + k * 12, -5 + k * 24, 100, 15, '#2a2f45', 12 + k * 14) for k in range(5))
    b += ''.join(el(60 + k * 12, -25 + k * 20, 70, 11, '#3a4060', -4 + k * 10) for k in range(3))
    wr = (135, -15)
    return b + bone((0, 10), (70, -35), 12) + bone((70, -35), wr, 10) + bone(wr, (165, -12), 6)
put(U3, 'term.24', sc(batwing_s(), 40, 300, 1.35) + sc(crowwing_s(), 450, 290, 1.1) + T(200, 500, 'bat wing', 't') + T(590, 500, 'crow wing', 't') + T(200, 545, 'long finger bones hold skin', 's') + T(590, 545, 'arm bones hold feathers', 's'))
put(U3, 'term.25', mushroom(150, 330, 1.4) + ''.join(circ(400 + dx, 340 + dy, 26, '#e8d8a0') for dx, dy in ((0, 0),)) + circ(400, 340, 22, '#c8a030') + ''.join(path(f'M{600+k*20},{400-k*50} q40,-20 20,-60', 'none', 12, '#9cc060') for k in range(0)) + sc(''.join(f'<path d="{d}" fill="none" stroke="#6b8a4a" stroke-width="10" stroke-linecap="round"/>' for d in ('M0,0 Q40,-40 80,-30', 'M40,-30 Q70,-90 120,-100', 'M0,0 Q-20,-60 20,-100', 'M10,-70 Q-40,-110 -60,-90')) + circ(0, 0, 14, '#6b8a4a'), 640, 440, 1.3)
    + T(150, 520, 'mushroom', 's') + T(400, 520, 'yeast cell', 's') + T(640, 520, 'mould', 's'))
def lattice(x, y, r):
    b = glass(x, y, r, rect(0, 0, 800, 600, '#fff9e0', 0) + ''.join(thin(x - r + k * 22, y - r, x - r + k * 22 + 8, y + r, '#c8a030', 4) for k in range(-2, 16)) + ''.join(thin(x - r, y - r + k * 22, x + r, y - r + k * 22 + 8, '#c8a030', 4) for k in range(-2, 16)), False)
    return b
put(U3, 'term.26', sc(ant('#222', '#222', '#222'), 220, 300, .9) + mushroom(600, 300, 1.2) + lattice(230, 480, 70) + lattice(600, 480, 70).replace('480', '480') + T(230, 590, 'ant: tough lattice', 's').replace('y="590"', 'y="580"') + T(600, 580, 'mushroom: same lattice', 's') + thin(230, 410, 230, 360, GREY, 3) + thin(600, 410, 600, 380, GREY, 3))

put(U3, 'term.27', rect(80, 330, 640, 40, '#c9ced8', 6) + path('M180,300 Q180,460 400,470 Q620,460 620,300Z', '#c9ced8') + el(400, 305, 220, 26, WHITE) + glass(560, 170, 140, rect(0, 0, 800, 600, '#fff9e0', 0) + ''.join(bar(450 + (k % 4) * 52 + (k // 4) * 24, 100 + (k // 4) * 48, 34, 15, '#c8b060', (k * 40) % 90 - 40) for k in range(12)), False) + T(400, 540, 'a bowl of curd; rod-shaped cells, magnified', 's').replace('y="540"', 'y="530"'))
put(U3, 'term.28', rect(0, 380, 800, 220, '#cfe8f7', 0) + ''.join(rect(40 + k * 190, 400, 170, 120, '#e8d8d0', 8) for k in range(4)) + ''.join(el(120 + k * 190, 470, 60, 24, '#f4f4f8') for k in range(4)) + thin(0, 380, 800, 380, INK, 4) + sun(100, 90, 36)
    + glass(580, 170, 140, rect(0, 0, 800, 600, '#e8f6ff', 0) + ''.join(circ(480 + (k % 4) * 52 + (k // 4) * 24, 100 + (k // 4) * 52, 20, '#e8593b').replace('class="o"', 'class="o" opacity=".9"') for k in range(12)), False) + T(400, 575, 'a salt pan: tiny round single cells in the brine', 's').replace('y="575"', 'y="570"'))
def boxset():
    b = rect(40, 120, 500, 200, '#cfe8f7', 12) + T(60, 150, 'dogs', 's', 'start') + rect(60, 330, 300, 200, '#f4d6d0', 12) + rect(380, 330, 360, 200, '#d8ecc0', 12) + rect(560, 120, 180, 200, '#fff1c9', 12) + T(580, 150, 'birds', 's', 'start') + T(80, 360, 'cats', 's', 'start') + T(400, 360, 'fish', 's', 'start')
    return b + cat(210, 460, .6) + tiger(130, 410, .0001) + tiger(280, 400, .5) + rohu(520, 450, .6) + rohu(640, 480, .5) + bird(650, 240, .7, '#1f2230', '#1f2230') + bird(600, 290, .4, '#8a6a4a', '#d8a030')
put(U3, 'term.29', boxset() + dog(210, 220, .6).replace('translate(210 220)', 'translate(230 230)') + title('Sorted into boxes'))
put(U3, 'term.30', rect(180, 130, 440, 340, '#fff1c9', 14) + T(400, 175, 'Panthera', 't') + tiger(300, 340, 1.3) + lion2(500, 340, 1.3) + T(300, 440, 'tiger', 's') + T(500, 440, 'lion', 's') + T(400, 540, 'two close cousins, one small box', 's'))
put(U3, 'term.32', ''.join(thin(x0, y0, x1, y1, INK, 7) for x0, y0, x1, y1 in ((60, 300, 280, 300), (280, 300, 480, 160), (280, 300, 700, 440), (480, 160, 700, 100), (480, 160, 700, 220), (580, 160, 700, 160)))
    + forkdot(280, 300, 12) + forkdot(480, 160, 12) + f'<path d="M262,300 L470,130 L720,70 L720,260 L470,190Z" fill="#f6c744" opacity=".35" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>' + T(150, 260, 'the loop: one fork', 's') + T(150, 285, 'and all its twigs', 's') + T(500, 510, 'one branch, circled whole', 's'))
put(U3, 'term.33', ''.join(thin(x0, y0, x1, y1, INK, 7) for x0, y0, x1, y1 in ((60, 300, 260, 300), (260, 300, 420, 160), (260, 300, 700, 460), (420, 160, 700, 100), (420, 160, 700, 220), (500, 380, 700, 340), (500, 380, 700, 410)))
    + f'<path d="M395,160 L690,70 L720,250 L440,200Z" fill="none" stroke="{RED}" stroke-width="6"/>' + f'<path d="M495,320 L720,310 L720,370 L495,415 L480,380Z" fill="none" stroke="{GREEN}" stroke-width="6"/>' + f'<path d="M250,300 L560,300 L720,500 L330,500Z" fill="none" stroke="{GREY}" stroke-width="6" stroke-dasharray="10 10"/>'
    + T(580, 60, 'solid loop: a clade', 's') + T(580, 560, 'dotted loop: an old-style group', 's') + T(160, 240, 'clades are closed', 's'))
put(U3, 'term.34', el(200, 300, 130, 56, '#9bd36b') + el(600, 300, 130, 56, '#9bd36b') + f'<path d="M325,300 L475,300" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M325,300 L475,300" stroke="#fff6e0" stroke-width="9" stroke-linecap="round"/>' + f'<path class="o" d="M130,300 q0,-40 40,-30 q40,10 20,40 q-20,25 -50,10z" fill="none" style="stroke:{RED}"/>' + f'<path class="o" d="M385,262 q30,-30 50,0 q15,28 -20,34 q-30,0 -30,-34z" fill="none" style="stroke:{RED}"/>' + T(200, 400, 'bacterium', 's') + T(600, 400, 'bacterium', 's') + T(400, 230, 'thread passes a small loop of DNA', 's'))
def virus(x, y, s=1):
    return sc(''.join(thin(40 * math.cos(a), 40 * math.sin(a), 70 * math.cos(a), 70 * math.sin(a), INK, 5) + circ(72 * math.cos(a), 72 * math.sin(a), 8, RED) for a in [k * math.pi / 6 for k in range(12)]) + circ(0, 0, 42, '#c78bd9') + circ(0, 0, 16, '#8a4fb0'), x, y, s)
put(U3, 'term.35', virus(220, 300, 1.7) + circ(600, 300, 170, '#cfeab0') + circ(600, 300, 60, '#8aa844') + thin(350, 300, 440, 300, INK, 5) + arrow(350, 300, 430, 300) + T(220, 500, 'a virus', 's') + T(600, 500, 'the cell it enters', 's') + T(400, 80, 'a virus: spikes on a small body', 's'))
put(U3, 'term.36', ''.join(thin(400, 380, x, y, INK, 8) for x, y in ((230, 150), (330, 110), (470, 110), (570, 150), (180, 250), (620, 250))) + thin(400, 380, 400, 600, INK, 16)
    + ''.join(el(x, y, 190, 60, '#fff6e0').replace('class="o"', 'class="o" style="stroke:none" opacity=".8"') for x, y in ((250, 450), (550, 470), (400, 520), (200, 560), (600, 570), (400, 440))) + '<text x="400" y="500" text-anchor="middle" style="font:700 110px sans-serif;fill:#8f8f98">?</text>' + T(400, 590, 'the bottom of the tree fades into fog', 's'))

put(U3, 'term.38', ''.join(cat(100 + k * 150, 330 - k * 8, .55 + k * .09, ['#d9c8a0', '#e0b070', '#e8a050', '#f09a38', '#f28c28'][k], k >= 2 and k, False) .replace('translate', 'translate') for k in range(5)) + ''.join(T(205 + k * 150, 330, '>', 't') for k in range(4)) + T(110, 450, 'cat-like ancestor', 's') + T(700, 470, 'tiger', 's') + T(400, 540, 'a little change at each step', 's'))
put(U3, 'term.39', path('M80,420 L120,260 L260,220 L360,300 L340,430 L200,470Z', '#e8d8d0') + path('M120,260 L260,220 L280,280 L150,320Z', '#f4eee8') + path('M260,220 L360,300 L300,330 L280,280Z', '#d8c8c0') + ''.join(sc(rect(-5, -5, 10, 10, WHITE, 1, 'transform="rotate(20)"'), 500 + (k * 37) % 190, 390 + (k * 23) % 60, 1.7) for k in range(24)) + T(220, 540, 'rock salt lump', 's') + T(600, 540, 'a pinch of table salt', 's'))
put(U3, 'term.40', ''.join(circ(0, 0, 0, 'none') for _ in range(0)) + sc(el(0, 0, 30, 18, '#b8864a', 20) + thin(0, 0, 0, 0, INK, 0), 110, 360, 1.3) + sparrow(300, 350, 1.1) + mushroom(500, 330, .9) + virus(690, 350, .9) + '<text x="400" y="160" text-anchor="middle" style="font:700 100px sans-serif;fill:#8f8f98">?</text>' + T(110, 460, 'seed', 's') + T(300, 460, 'sparrow', 's') + T(500, 460, 'mushroom', 's') + T(690, 460, 'virus', 's') + T(400, 540, 'which of these are living beings?', 's'))
put(U3, 'expl.0', ''.join(bird(400 + (k % 2 - .5) * 30, 520 - k * 100, 1.1 - k * .12, '#1f2230', '#1f2230').replace('<g', f'<g opacity="{1-k*.18:.2f}"', 1) for k in range(5)) + ''.join(thin(400, 480 - k * 100, 400, 430 - k * 100, GREY, 3) for k in range(4)) + T(560, 520, 'a crow today', 's') + T(560, 120, 'her great-great-grandparents, fainter', 's').replace('560', '470') + title('Crows come only from crows'))
put(U3, 'expl.2', ''.join(thin(x0, y0, x1, y1, INK, 8) for x0, y0, x1, y1 in ((60, 300, 260, 300), (260, 300, 260, 150), (260, 300, 260, 450), (260, 150, 520, 150), (260, 450, 520, 450))) + forkdot(260, 300, 13) + tiger(620, 160, .8) + cat(620, 460, .8) + T(630, 230, 'tiger', 's') + T(630, 530, 'pet cat', 's') + T(160, 360, 'a cat-like ancestor,', 's') + T(160, 385, 'about one crore years ago', 's') + thin(160, 330, 250, 305, INK, 3))
t3 = rtree((('lion', 'tiger'), 'cat'), 150, 540, 140, 460)
def ico3(n, y): return {'lion': lion2(610, y + 10, .7), 'tiger': tiger(610, y + 10, .7), 'cat': cat(610, y + 10, .7)}[n]
put(U3, 'expl.4', t3[0] + ''.join(ico3(n, y) + lab(690, y + 8, n) for n, y in t3[1].items()) + ''.join(forkdot(x, y, 11) for x, y in t3[2]) + ''.join(arrow(x, y, x + dx, y2) for x, y, dx, y2 in ((420, 150, -60, 195), (420, 270, -60, 233))) if False else t3[0] + ''.join(ico3(n, y) + lab(690, y + 8, n) for n, y in t3[1].items()) + ''.join(forkdot(x, y, 11) for x, y in t3[2]) + T(250, 540, 'follow the two branches down:', 's') + T(250, 570, 'where they meet is their common ancestor', 's'))
def tree_pair(flip):
    return ''
tA = rtree((('lion', 'tiger'), 'cat'), 40, 190, 120, 260); 
def mini_tree(ox, oy, swung):
    t = rtree((('lion', 'tiger'), 'cat'), ox + 40, ox + 220, oy, oy + 200)
    b = t[0] + ''.join(forkdot(x, y, 9) for x, y in t[2])
    ico = {'lion': lion2, 'tiger': tiger, 'cat': cat}
    order = list(t[1].items())
    if swung: order = [('tiger', order[0][1]), ('lion', order[1][1]), ('cat', order[2][1])]
    for n, y in order: b += ico[n](ox + 290, y + 8, .45) + lab(ox + 330, y + 8, n)
    return b
put(U3, 'expl.5', mini_tree(0, 130, False) + mini_tree(400, 130, True) + thin(400, 90, 400, 540, GREY, 3) + T(200, 70, 'drawn one way', 's') + T(600, 70, 'one fork swung round', 's') + tick(700, 480, 1.3) + T(400, 570, 'same forks: nothing changed', 's'))
ring_labels = ('backbone', 'four limbs', 'water-bag egg', 'hair and milk')
def rings():
    cols = ('#cfe8f7', '#d8ecc0', '#fff1c9', '#f4d6d0')
    b = ''; cx, cy = 400, 310
    for k, (rx, ry) in enumerate(((360, 250), (290, 200), (220, 150), (140, 100))):
        b += f'<ellipse cx="{cx}" cy="{cy + 20 - k * 22}" rx="{rx}" ry="{ry}" fill="{cols[k]}" stroke="{INK}" stroke-width="4"/>'
    return b
put(U3, 'expl.6', rings() + T(400, 76, 'backbone', 's') + T(400, 128, 'four limbs', 's') + T(400, 168, 'water-bag egg', 's') + T(400, 214, 'hair and milk', 's')
    + rohu(130, 330, .5) + frog(210, 430, .55) + lizard(280, 395, .5) + bird(540, 400, .5, '#1f2230', '#1f2230') + cat(390, 300, .5) + tiger(500, 300, .45) + batf(400, 250, .35) + T(130, 380, 'rohu', 's') + T(220, 480, 'frog', 's') + T(290, 440, 'lizard', 's') + T(560, 450, 'crow', 's'))
put(U3, 'expl.8', sc(batwing_s(), 30, 320, 1.4) + sc(crowwing_s(), 440, 310, 1.2) + T(210, 530, 'bat: a spread hand', 't') + T(590, 530, 'crow: a feathered arm', 't'))
def whale(x, y, s=1): return sc(el(0, 0, 100, 40, '#4a6a9a') + path('M-90,0 L-140,-40 L-120,0 L-140,40Z', '#4a6a9a') + circ(70, -10, 5, WHITE) + path('M20,20 L60,60 L40,20Z', '#4a6a9a'), x, y, s)
def hippo(x, y, s=1): return sc(el(0, 0, 70, 40, '#9a8a9a') + circ(70, -8, 28, '#9a8a9a') + circ(60, -34, 6, '#9a8a9a') + dot(72, -22, 3) + ''.join(rect(dx, 25, 16, 30, '#9a8a9a', 4) for dx in (-45, -20, 20, 45)), x, y, s)
def deer(x, y, s=1): return sc(el(0, 0, 40, 18, '#b8864a') + circ(42, -18, 12, '#b8864a') + ''.join(rect(dx, 12, 6, 34, '#b8864a', 3) for dx in (-26, -12, 12, 26)) + thin(-40, -4, -52, -14, INK, 4), x, y, s)
put(U3, 'expl.9', thin(60, 250, 260, 250, INK, 8) + thin(260, 250, 260, 140, INK, 8) + thin(260, 250, 260, 360, INK, 8) + thin(260, 140, 470, 140, INK, 8) + thin(260, 360, 470, 360, INK, 8) + forkdot(260, 250, 12) + whale(590, 150, .55) + hippo(590, 360, .6) + thin(160, 250, 160, 470, INK, 6) + thin(160, 470, 330, 470, INK, 6) + deer(400, 470, .9)
    + T(590, 215, 'whale', 's') + T(590, 430, 'hippopotamus', 's') + T(430, 525, 'Indohyus: a small deer-like cousin', 's').replace('430', '480') + T(150, 210, 'shared ancestor', 's'))
def nest_tiger():
    labs = ('Animalia', 'Chordata', 'Mammalia', 'Carnivora', 'Felidae', 'Panthera', 'Panthera tigris')
    cols = ('#cfe8f7', '#d8ecc0', '#fff1c9', '#f4d6d0', '#e8e0f0', '#d8f0e8', '#ffe0b0')
    return ''.join(rect(16 + k * 28, 16 + k * 28, 768 - k * 56, 568 - k * 56, cols[k], 12) for k in range(7)) + ''.join(T(40 + k * 28, 40 + k * 28, labs[k], 's', 'start') for k in range(7))
put(U3, 'expl.13', nest_tiger() + tiger(400, 375, .85))

put(U3, 'expl.16', ''.join(thin(400, 400, x, y, INK, 8) for x, y in ((230, 180), (330, 130), (470, 130), (570, 180), (180, 280), (620, 280))) + thin(400, 400, 400, 600, INK, 18)
    + ''.join(el(x, y, 190, 60, '#fff6e0').replace('class="o"', 'class="o" style="stroke:none" opacity=".85"') for x, y in ((250, 480), (550, 500), (400, 540), (150, 560), (650, 560), (400, 470))) + '<text x="400" y="520" text-anchor="middle" style="font:700 110px sans-serif;fill:#8f8f98">?</text>'
    + virus(110, 330, .6) + dashed([(160, 350), (330, 420)], GREY, 4) + T(110, 410, 'virus', 's') + T(400, 590, 'the root is lost in fog', 's'))
put(U3, 'story.2', rect(0, 380, 800, 220, '#8cc46a', 0) + rect(60, 330, 680, 60, '#d9c8a0', 6) + thin(60, 330, 740, 330, INK, 4) + ''.join(thin(x, 330, x, 390, '#b8a880', 3) for x in range(130, 740, 130)) + bird(260, 320, 1.3, '#1f2230', '#1f2230') + el(520, 400, 60, 20, '#f4f4f8') + ''.join(el(480 + k * 14, 385 - (k % 3) * 4, 7, 3, '#fffdf0', k * 20) for k in range(8))
    + ''.join(stem([(700 + k * 6, 400), (690 + k * 6, 200 + k * 20)], 5, '#4f9a3a') for k in range(2)) + ''.join(flower(700 + dx, 210 + dy, 36, 5, WHITE, YEL) for dx, dy in ((0, 0), (-30, 60), (30, 90), (-10, 150))) + T(260, 280, 'crow', 's').replace('y="280"', 'y="240"') + T(520, 450, 'rice', 's') + T(700, 120, 'jasmine', 's').replace('y="120"', 'y="150"') + rect(0, 0, 800, 330, 'none', 0))

# =================== forces: direction and size L4 ===================
U4 = 'sci.forces.direction-and-size.L4'
def farrow(x1, y1, x2, y2, col=RED, w=12):
    a = math.atan2(y2 - y1, x2 - x1); hl = 30; hw = 20
    bx, by = x2 - hl * math.cos(a) * .9, y2 - hl * math.sin(a) * .9
    p1 = (x2 - hl * math.cos(a) + hw * math.sin(a), y2 - hl * math.sin(a) - hw * math.cos(a)); p2 = (x2 - hl * math.cos(a) - hw * math.sin(a), y2 - hl * math.sin(a) + hw * math.cos(a))
    return thin(x1, y1, bx, by, INK, w + 5) + thin(x1, y1, bx, by, col, w) + poly([(x2, y2), p1, p2], col)
def tomato(x, y, s=1): return sc(circ(0, 0, 34, '#e8403a') + poly([(-14, -30), (0, -20), (14, -30), (4, -44), (-4, -44)], '#3b7a2c'), x, y, s)
def bagp(x, y, s=1, col='#3a6ab0'): return sc(rect(-40, -50, 80, 100, col, 14) + rect(-30, -22, 60, 30, '#5a8ad0', 6) + path('M-20,-50 Q0,-85 20,-50', 'none', 8), x, y, s)
def door_top(x, y, ang=0): return sc(rect(0, -9, 220, 18, '#a9794a', 3) + circ(0, 0, 10, '#6b4a2a') + circ(200, 0, 7, '#f6c744'), x, y, 1, ang)
def phone(x, y, s=1, rot=0): return sc(rect(-34, -60, 68, 120, '#2a2f45', 12) + rect(-26, -46, 52, 84, '#7cc4ee', 4) + circ(0, 48, 5, GREY), x, y, s, rot)
put(U4, 'summary', ''.join(rect(10 + k * 262, 60, 252, 490, '#efe3c6', 14) for k in range(3)) + ''.join(rect(98 + k * 262, 270, 76, 76, '#a9794a', 6) for k in range(3))
    + farrow(122, 270, 112, 140, RED, 9) + farrow(150, 270, 160, 140, RED, 9) + farrow(374, 275, 304, 150, RED, 9) + farrow(398, 275, 468, 150, RED, 9)
    + farrow(646, 308, 586, 308, RED, 9) + farrow(700, 308, 760, 308, RED, 9)
    + farrow(136, 440, 136, 360, BLUE, 16) + farrow(398, 440, 398, 400, BLUE, 16) + T(660, 410, 'no movement', 's')
    + ''.join(T(136 + k * 262, 510, s_, 's') for k, s_ in enumerate(('side by side', 'spread wide', 'opposite ways'))) + ''.join(T(136 + k * 262, 90, s_, 's') for k, s_ in enumerate(('long move', 'short move', 'none'))))
put(U4, 'intro', rect(0, 380, 800, 220, '#c9b17a', 0) + thin(0, 380, 800, 380, INK, 4) + circ(400, 450, 50, '#d8d8e0') + circ(400, 450, 34, 'none').replace('class="o"', 'class="o" style="stroke-width:2"') + farrow(380, 380, 400, 400, BLUE, 8).replace('400', '400') + ''.join(farrow(400, 450, x, y, '#c8c8d0', 14).replace(INK, '#9a9aa0') for x, y in ((230, 360), (610, 330), (570, 560), (300, 540))) + T(400, 580, 'a flick: which way, and how far?', 's').replace('class="s"', 'class="s" style="fill:#1f2440"') + T(400, 80, 'a coin, four ways it could go', 't'))
put(U4, 'term.1', tomato(400, 270, 2.4) + farrow(400, 360, 400, 500, RED, 16) + T(400, 565, '1 newton', 't') + T(400, 90, 'a small tomato pulls down with', 's'))
put(U4, 'term.3', door_top(150, 280, 0) + thin(150, 280, 150, 330, GREY, 0) + farrow(300, 380, 300, 310, GREEN, 14) + T(300, 440, 'one push opens', 's') + door_top(150, 480, 0).replace('translate(150 480)', 'translate(450 480)') + farrow(600, 400, 600, 480, RED, 14).replace('600', '600') + T(560, 560, 'the other push shuts', 's') + title('A door seen from above'))
def kgdial(x, y, kg):
    return circ(x, y, 90, WHITE) + ''.join(thin(*pol(x, y, 88, a), *pol(x, y, 70, a), INK, 3) for a in range(-120, 121, 30)) + ''.join(T(*[v + o for v, o in zip(pol(x, y, 55, a), (0, 8))], str(n), 's') for a, n in zip(range(-120, 121, 60), (0, 2.5, 5, 7.5, 10))) + thin(x, y, *pol(x, y, 70, 0), INK, 6) + circ(x, y, 8, RED)
put(U4, 'term.4', rect(200, 460, 400, 60, '#8f8f98', 10) + rect(260, 420, 280, 40, '#c9ced8', 8) + kgdial(400, 300, 5) + bagp(400, 400, .9, '#e8d8a8') + T(400, 570, 'bag of rice: 5 kilograms', 't') + T(400, 120, 'shop scale', 's'))
def thermo(x, y, s=1): return sc(rect(-14, -150, 28, 260, WHITE, 14) + rect(-6, -40, 12, 150, RED, 6) + circ(0, 118, 26, RED) + ''.join(thin(18, -140 + k * 30, 32, -140 + k * 30, INK, 3) for k in range(9)), x, y, s)
put(U4, 'term.5', thermo(230, 290, 1.4) + bagp(560, 330, 1.7, '#e8d8a8') + T(230, 540, 'temperature: 32 degrees', 's').replace('y="540"', 'y="560"') + T(560, 540, 'mass: 5 kilograms', 's').replace('y="540"', 'y="560"') + T(400, 70, 'a number only, no arrow', 't'))
put(U4, 'term.6', stem([(400, 550), (400, 280)], 14, '#8f8f98') + sc(path('M-110,0 L100,0 L140,-12 L100,-24 L-110,-24Z', RED) + poly([(-110, 0), (-150, -40), (-110, -40)], BLUE) + circ(0, -12, 9, INK), 400, 260, 1.3) + circ(400, 280, 10, INK) + thin(280, 380, 120, 380, GREY, 0) + farrow(640, 140, 520, 140, GREEN, 12) + T(580, 100, 'wind: 20 km/h', 't') + T(400, 590, 'from the east', 's').replace('from the east', 'a weather vane'))
put(U4, 'term.7', rect(300, 60, 200, 30, '#8f8f98', 6) + path('M400,90 L400,150', 'none', 8) + bagp(400, 260, 1.4) + farrow(400, 400, 400, 520, RED, 14) + farrow(520, 290, 520, 170, GREEN, 14) + T(620, 200, 'hook pulls up', 's') + T(320, 540, 'Earth pulls down', 's') + T(640, 330, 'same length', 's'))
put(U4, 'term.8', rect(200, 100, 60, 400, '#f2d890', 6) + ''.join(thin(200, 100 + k * 40, 200 + (36 if k % 5 == 0 else 22), 100 + k * 40, INK, 3) for k in range(11)) + farrow(330, 100, 330, 500, RED, 16) + T(230, 80, '0', 's') + T(230, 540, '10 cm', 's').replace('230', '250') + T(560, 300, '1 cm = 10 N', 't') + T(560, 345, 'long arrow: big force', 's'))
put(U4, 'term.9', rect(0, 0, 800, 600, '#efe3c6', 0) + door_top(110, 300, 0) + farrow(310, 380, 310, 300, RED, 12) + farrow(150, 380, 150, 300, RED, 12) + T(310, 430, 'at the handle', 's') + T(150, 430, 'near the hinge', 's') + title('Same push, different place'))
put(U4, 'term.10', farrow(80, 240, 300, 240, RED, 14) + farrow(300, 240, 480, 240, BLUE, 14) + farrow(80, 400, 480, 400, GREEN, 18) + T(280, 200, 'two pulls, end to end', 's') + T(280, 460, 'one longer arrow: the same total', 's') + T(620, 320, '=', 't'))
put(U4, 'term.11', rect(0, 480, 800, 120, '#8a8a95', 0) + thin(0, 480, 800, 480, INK, 4) + rect(190, 410, 320, 22, '#4aa3df', 8) + thin(480, 410, 520, 280, INK, 12) + thin(500, 280, 560, 270, INK, 10) + circ(230, 460, 26, '#1f2440') + circ(470, 460, 26, '#1f2440') + circ(230, 460, 9, GREY) + circ(470, 460, 9, GREY)
    + farrow(520, 120, 720, 120, GREEN, 14) + T(620, 90, 'push forward 200', 's') + farrow(520, 200, 470, 200, RED, 10).replace('470', '470') + T(620, 205, 'drag back 50', 's').replace('620', '640') + farrow(520, 290, 670, 290, ORG, 14).replace('290', '280') + T(620, 330, 'net 150 forward', 's'))
put(U4, 'term.12', thin(80, 300, 720, 300, INK, 6) + ''.join(thin(x, 285, x, 315, INK, 4) for x in range(80, 721, 80)) + T(560, 270, '+', 't') + T(240, 270, '-', 't') + farrow(400, 220, 600, 220, GREEN, 14) + farrow(400, 400, 260, 400, RED, 14) + T(500, 190, 'forward (+)', 's') + T(330, 450, 'backward (-)', 's') + T(400, 340, '0', 's'))
put(U4, 'term.13', thin(400, 40, 400, 190, INK, 6) + path('M320,190 L480,190 L520,300 L280,300Z', '#f6c744') + circ(400, 330, 26, '#fff3b8') + farrow(440, 400, 440, 250, GREEN, 14) + farrow(360, 250, 360, 400, RED, 14) + T(560, 270, 'cord pulls up', 's') + T(240, 430, 'Earth pulls down', 's') + T(400, 560, 'two equal arrows', 's'))
put(U4, 'term.14', path('M120,80 L680,80 L680,520 L120,520Z', '#fffdf2') + path('M120,80 L680,80 L680,520 L120,520Z', 'none', 5) + rect(140, 440, 60, 60, 'none', 5) + thin(120, 520, 680, 520, INK, 6) + thin(120, 80, 120, 520, INK, 6) + T(400, 300, 'a small square in the corner', 's') + T(400, 330, 'means a right angle', 's') + thin(160, 460, 160, 460, INK, 0))
def scissors(x, y, ang):
    b = ''.join(thin(0, 0, 220 * math.cos(math.radians(a)), -220 * math.sin(math.radians(a)), '#8f8f98', 16) for a in (ang, -ang))
    return sc(b + circ(0, 0, 12, INK) + circ(-60, -38, 22, RED) + circ(-60, 38, 22, RED), x, y)
put(U4, 'term.15', scissors(200, 300, 12) + scissors(600, 300, 35) + T(200, 480, 'narrow angle', 's') + T(600, 480, 'wide angle', 's')  + title('Scissors open to different angles'))
put(U4, 'term.16', farrow(100, 420, 400, 280, RED, 14) + farrow(400, 280, 640, 440, BLUE, 14) + farrow(100, 440, 620, 460, GREEN, 16).replace('620, 460', '620, 450') + T(200, 340, 'first', 's') + T(560, 340, 'second', 's') + T(400, 530, 'third closes the triangle', 's'))
put(U4, 'term.17', path('M180,440 L460,440 L620,200 L340,200Z', '#d8ecc0') + farrow(180, 440, 440, 440, RED, 12) + farrow(180, 440, 330, 220, BLUE, 12) + farrow(180, 440, 600, 215, GREEN, 14) + T(330, 495, 'push 1', 's') + T(180, 330, 'push 2', 's') + T(500, 330, 'diagonal: together', 's'))
put(U4, 'term.18', thin(160, 440, 640, 440, '#c8c8d0', 4) + thin(160, 440, 160, 120, '#c8c8d0', 4) + rect(160, 400, 40, 40, 'none', 4) + farrow(160, 440, 560, 160, GREEN, 14) + farrow(160, 440, 560, 440, RED, 12) + farrow(160, 440, 160, 200, BLUE, 12) + T(400, 500, 'flat part', 's') + T(110, 300, 'upright part', 's').replace('110', '90') + T(470, 280, 'slanting arrow', 's'))
put(U4, 'term.19', rect(0, 480, 800, 120, '#4aa3df', 0) + rect(60, 400, 680, 30, '#8f8f98', 6) + rect(370, 120, 60, 310, '#c9b17a', 4) + ''.join(thin(400, 150 + k * 28, 400 - 60 * (k + 1), 410, INK, 4) for k in range(5)) + ''.join(thin(400, 150 + k * 28, 400 + 60 * (k + 1), 410, INK, 4) for k in range(5)) + T(400, 80, 'a bridge tower holds the road with cables', 's'))
put(U4, 'term.20', rect(150, 330, 500, 24, '#f2d890', 4) + ''.join(thin(150 + k * 50, 330, 150 + k * 50, 345, INK, 3) for k in range(11)) + poly([(400, 354), (360, 460), (440, 460)], '#8f8f98') + farrow(400, 190, 400, 320, RED, 14) + T(400, 520, 'balanced on its middle', 's') + T(400, 150, 'pull of the Earth', 's'))
put(U4, 'term.21', rect(40, 100, 330, 400, '#fff9e0', 10) + ''.join(thin(40, 160 + k * 70, 370, 160 + k * 70, '#c8a030', 6) for k in range(5)) + ''.join(thin(90 + k * 70, 100, 90 + k * 70, 500, '#c8a030', 6) for k in range(5)) + T(205, 540, 'a map: few streets', 's') + thin(390, 300, 410, 300, INK, 3)
    + ''.join(rect(430 + (k % 4) * 90, 360 - (k * 37) % 120, 70, 100 + (k * 37) % 120, ['#c8643a', '#4aa3df', '#f6c744', '#8cc46a'][k % 4], 4) for k in range(4)) + rect(430, 460, 340, 40, '#8f8f98', 4) + T(600, 540, 'the real town', 's'))
put(U4, 'term.22', rect(0, 420, 800, 180, '#a9794a', 0) + thin(0, 420, 800, 420, INK, 4) + poly([(180, 330), (200, 330), (190, 432)], '#8f8f98') + rect(150, 300, 80, 30, '#8f8f98', 4) + farrow(190, 200, 190, 290, RED, 12) + poly([(520, 420), (610, 420), (610, 400), (520, 400)], '#8f8f98') + rect(520, 380, 100, 20, '#8f8f98', 4) + rect(550, 240, 40, 140, '#8f8f98', 4) + farrow(570, 130, 570, 230, RED, 12) + T(190, 520, 'nail tip: tiny area', 's') + T(570, 520, 'flat head: bigger area', 's') + T(400, 70, 'same push, different area', 't'))
put(U4, 'term.23', rect(0, 400, 800, 200, '#8a8a95', 0) + thin(0, 400, 800, 400, INK, 4) + circ(400, 270, 130, '#1f2440') + circ(400, 270, 80, '#8f8f98') + circ(400, 270, 20, '#c9ced8') + farrow(430, 405, 360, 405, RED, 10) + T(400, 470, 'a short arrow at the touching patch', 's') + T(400, 540, 'friction on the road', 's') + T(650, 380, 'road', 's'))
put(U4, 'term.25', phone(400, 300, 1.8, -22) + f'<path d="M560,180 A180,180 0 0 1 610,330" fill="none" stroke="{RED}" stroke-width="12"/>' + poly([(620, 340), (590, 310), (630, 305)], RED) + T(400, 560, 'the phone tilts: it turns', 's'))
put(U4, 'term.26', rect(110, 220, 150, 110, RED, 10) + rect(110, 220, 75, 110, BLUE, 10) + T(148, 285, 'N', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + T(222, 285, 'S', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + poly([(480, 260), (570, 270), (480, 280)], '#c9ced8') + circ(470, 270, 10, '#c9ced8') + farrow(440, 270, 300, 270, GREEN, 12).replace('440', '460') + T(400, 380, 'a small gap: still pulls', 's') + T(520, 330, 'steel pin', 's'))
put(U4, 'term.27', rect(100, 100, 600, 400, '#fff9e0', 14) + ''.join(dot(130 + (k * 83) % 540, 130 + (k * 47) % 340, 4, '#4aa3df') for k in range(120)) + T(400, 560, 'a room full of tiny moving bits of air', 's') + title('Air in a room'))

def bottle(x, y, s=1): return sc(rect(-26, -80, 52, 150, '#a8d8e8', 12) + rect(-12, -100, 24, 24, '#e8593b', 4) + rect(-26, 0, 52, 70, '#7cc4ee', 10), x, y, s)
put(U4, 'expl.0', rect(10, 120, 250, 400, '#efe3c6', 14) + rect(275, 120, 250, 400, '#efe3c6', 14) + rect(540, 120, 250, 400, '#efe3c6', 14) + tomato(135, 230, 1.0) + farrow(135, 290, 135, 340, RED, 12) + bottle(400, 230, 1.0) + farrow(400, 330, 400, 430, RED, 14) + bagp(665, 215, 1.0) + farrow(665, 280, 665, 480, RED, 16)
    + T(135, 470, 'tomato', 's') + T(135, 500, '1 newton', 's') + T(400, 470, 'litre bottle', 's') + T(400, 500, '10 newtons', 's') + T(665, 470, 'school bag', 's') + T(665, 500, '30 newtons', 's') + title('Bigger pull, longer arrow'))
def eq_arrows():
    hx, hy = 100, 430; d = (math.cos(math.radians(35)), -math.sin(math.radians(35))); n1 = (-d[1] * -1, d[0] * 1)
    n1 = (math.sin(math.radians(35)), math.cos(math.radians(35))); mx, my = hx + 110 * d[0], hy + 110 * d[1]
    def A(px, py, qx, qy, c): return farrow(px, py, qx, qy, c, 12)
    L = 90
    b = A(mx - n1[0] * (L + 14), my - n1[1] * (L + 14), mx - n1[0] * 14, my - n1[1] * 14, GREEN)
    b += A(mx + n1[0] * (L + 14), my + n1[1] * (L + 14), mx + n1[0] * 14, my + n1[1] * 14, RED)
    b += A(hx + 150 * d[0] + n1[0] * 60, hy + 150 * d[1] + n1[1] * 60, hx + 150 * d[0] + n1[0] * 60 + d[0] * L, hy + 150 * d[1] + n1[1] * 60 + d[1] * L, GREY)
    return b
put(U4, 'expl.1', rect(90, 380, 20, 100, '#8f8f98', 4) + door_top(100, 430, -35) + eq_arrows() + T(250, 160, 'push open', 's') + T(330, 410, 'push shut', 's') + T(560, 300, 'along the door:', 's') + T(560, 328, 'moves nothing', 's') + title('Three equal pushes'))
put(U4, 'expl.2', thin(400, 90, 400, 570, GREY, 4) + T(200, 90, 'number only', 't') + T(600, 90, 'number and direction', 't') + thermo(100, 290, .8) + bagp(220, 300, 1.0, '#e8d8a8') + circ(320, 290, 56, WHITE) + thin(320, 290, 320, 250, INK, 4) + thin(320, 290, 345, 300, INK, 4)
    + T(100, 440, 'temperature', 's') + T(220, 440, 'mass', 's') + T(320, 440, 'time', 's')
    + farrow(660, 190, 500, 190, GREEN, 12) + T(580, 150, 'wind: 20 km/h, from the east', 's') + rect(450, 270, 180, 140, '#f6ecc8', 8) + dashed([(480, 380), (530, 320), (580, 350), (610, 295)], RED, 4) + dot(480, 380, 7, RED) + T(615, 290, 'X', 's') + T(540, 445, 'treasure map: a path', 's')
    + rect(520, 500, 60, 50, '#a9794a', 6) + farrow(420, 525, 510, 525, ORG, 12) + T(620, 535, 'a push', 's', 'start'))
put(U4, 'expl.3', circ(400, 300, 24, '#1f2440') + T(470, 305, 'bag', 't', 'start') + farrow(400, 330, 400, 470, RED, 14) + farrow(400, 270, 400, 130, GREEN, 14) + T(420, 410, 'pull of the Earth, 30 newtons', 's', 'start') + T(420, 190, 'pull of the hook, 30 newtons', 's', 'start') + title('Two equal pulls: the bag stays'))
def elephant(x, y, s=1): return sc(el(0, 0, 110, 70, '#9a9aa8') + circ(110, -20, 50, '#9a9aa8') + path('M150,0 Q190,30 170,90 L150,90 Q160,40 130,10Z', '#9a9aa8') + el(90, -20, 32, 40, '#8a8a98') + dot(124, -32, 5) + ''.join(rect(dx, 40, 34, 70, '#9a9aa8', 8) for dx in (-80, -30, 30, 70)) + thin(-110, -10, -140, 40, INK, 6), x, y, s)
put(U4, 'expl.4', rect(10, 80, 380, 450, '#efe3c6', 14) + rect(410, 80, 380, 450, '#efe3c6', 14) + bagp(200, 190, 1.0) + farrow(200, 260, 200, 380, RED, 14) + T(200, 440, '3 cm arrow', 's') + T(200, 480, '1 cm = 10 newtons', 's') + elephant(520, 220, .85) + farrow(600, 330, 600, 450, RED, 14) + T(600, 490, '1 cm = 10,000 N', 's') + T(600, 520, '4 cm arrow', 's').replace('y="520"', 'y="520"') + title('Choose a scale for the arrow'))
put(U4, 'expl.5', rect(0, 0, 400, 600, '#efe3c6', 0) + rect(60, 270, 20, 100, '#8f8f98', 4) + door_top(70, 320, 0) + farrow(280, 400, 280, 320, RED, 12) + farrow(110, 400, 110, 320, RED, 12) + T(280, 450, 'handle', 's') + T(110, 450, 'near hinge', 's') + thin(400, 0, 400, 600, INK, 5)
    + rect(520, 200, 140, 260, '#a9794a', 8) + rect(470, 460, 240, 16, '#8a8a95', 4) + farrow(420, 440, 510, 440, RED, 12) + farrow(420, 260, 510, 260, ORG, 12) + T(620, 520, 'low push: slides', 's') + T(620, 170, 'high push: tips', 's').replace('620', '600') + T(200, 70, 'a door', 't') + T(600, 70, 'a tall box', 't'))
put(U4, 'expl.8', thin(60, 300, 740, 300, INK, 6) + ''.join(thin(60 + k * 85, 285, 60 + k * 85, 315, INK, 4) for k in range(9)) + T(400, 345, '0', 's') + T(610, 345, 'forward +', 's') + T(190, 345, 'backward -', 's') + farrow(400, 210, 600, 210, GREEN, 14) + T(500, 170, '+200', 't') + farrow(400, 410, 355, 410, RED, 14) + T(380, 465, '-50', 't') + dot(485, 300, 12, ORG).replace('485', '485') + T(485, 260, '+150', 't').replace('y="260"', 'y="260"') + T(400, 550, '+200 and -50 add to +150', 's'))
put(U4, 'expl.9', rect(60, 100, 40, 400, '#8f8f98', 8) + rect(700, 100, 40, 400, '#8f8f98', 8) + rect(280, 240, 240, 120, '#e8593b', 30) + farrow(110, 300, 250, 300, BLUE, 14) + farrow(690, 300, 550, 300, BLUE, 14) + T(400, 440, 'net force 0, rubber still squashed', 's') + T(400, 80, 'two equal pushes from both sides', 's'))
def tt_arrows(order, x0, y0):
    b = ''; x, y = x0, y0
    for (dx, dy, c) in order:
        b += farrow(x, y, x + dx, y + dy, c, 10); x += dx; y += dy
    return b, (x, y)
A, B, C = (120, -48, RED), (80, 64, BLUE), (88, -56, GREEN)
pa, ea = tt_arrows([A, B, C], 60, 320); pb, eb = tt_arrows([C, A, B], 440, 320)
put(U4, 'expl.11', pa + dashed([(60, 320), ea], INK, 4).replace('stroke-dasharray="8 7"', 'stroke-dasharray="8 7"') + pb + dashed([(440, 320), eb], INK, 4) + T(200, 460, 'order 1', 's') + T(600, 460, 'order 2', 's') + T(400, 540, 'same dotted resultant, same end point', 's') + title('Add arrows tip to tail'))
put(U4, 'expl.14', rect(0, 480, 800, 120, '#4aa3df', 0) + rect(40, 440, 720, 28, '#8f8f98', 6) + rect(370, 100, 60, 350, '#c9b17a', 4) + ''.join(thin(400, 130, 240, 440, INK, 4) for _ in range(1)) + thin(400, 130, 560, 440, INK, 4)
    + farrow(240, 440, 240, 340, GREEN, 8) + farrow(240, 440, 320, 440, ORG, 8).replace('320, 440', '320, 440') + farrow(560, 440, 560, 340, GREEN, 8) + farrow(560, 440, 480, 440, ORG, 8)
    + T(120, 330, 'up part', 's') + T(240, 500, 'sideways part', 's').replace('240', '240') + T(660, 330, 'up part', 's') + T(560, 500, 'sideways part', 's') + T(400, 560, 'sideways parts cancel at the tower', 's').replace('y="560"', 'y="575"') + T(400, 80, 'each cable pulls up and sideways', 's'))
put(U4, 'expl.16', rect(0, 420, 800, 180, '#a9794a', 0) + thin(0, 420, 800, 420, INK, 4) + rect(120, 330, 220, 90, '#f2c9a3', 20) + ''.join(farrow(135 + k * 22, 400 - 0, 135 + k * 22, 430, RED, 4) for k in range(9)) + rect(470, 330, 220, 90, '#f2c9a3', 20) + farrow(580, 220, 580, 410, RED, 22) + T(400, 380, '=', 't') + T(230, 520, 'many tiny pushes', 's') + T(580, 520, 'one big push', 's') + T(400, 90, 'a flat block pressing on a table', 's') + title('Spread out or all in one: same'))
put(U4, 'expl.18', rect(10, 80, 250, 450, '#efe3c6', 14) + rect(275, 80, 250, 450, '#efe3c6', 14) + rect(540, 80, 250, 450, '#efe3c6', 14) + circ(135, 160, 24, '#8f8f98') + farrow(135, 200, 135, 400, RED, 12) + T(135, 480, 'a force arrow', 's')
    + circ(400, 160, 24, '#8f8f98') + rect(330, 260, 40, 150, BLUE, 4) + rect(430, 330, 40, 80, ORG, 4) + T(350, 440, 'height', 's').replace('350', '350') + T(450, 440, 'motion', 's') + T(400, 480, 'energy bars', 's').replace('y="480"', 'y="490"')
    + circ(665, 150, 24, '#8f8f98') + f'<path d="M565,200 Q665,300 765,200" fill="none" stroke="#8f8f98" stroke-width="4"/>' + ''.join(f'<path d="M{565},{240+k*40} Q665,{340+k*40} 765,{240+k*40}" fill="none" stroke="#c8c8d0" stroke-width="3"/>' for k in range(1, 5)) + ''.join(f'<path d="M{565+k*50},200 Q{600+k*50},330 {665},{420}" fill="none" stroke="#c8c8d0" stroke-width="3"/>' for k in range(0)) + T(665, 480, 'a curved grid, no arrow', 's') + title('A falling stone, three ways'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
