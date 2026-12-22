"""Code-drawn 'Spot it around you' pictures and set-up cards (batch h520) for Science units. Flat, made-up schematics of everyday things.
python3 app/build/drawings_py/map_h520.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pts, arrowl, thickline, INK, RED, ORG, YEL, PURPLE, BLUE, NIGHT
from insects_l3 import wrap
from map_h480 import (poly, rect, circ, elp, pth, ln, title, txt, plain, tick, cross, sun, notebook, pencil, table, W, PAPER, GREY, LGREY, CREAM, WATER, SKIN, TICK, CROSS, WARN, GREEN, TAN, BROWN)

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
SKY, DUSK, STEEL, STEEL2 = '#bfe3f5', '#f4a261', '#c9ced9', '#e4e8f0'
def sky(y0=0, y1=600, col=SKY): return f'<rect x="0" y="{y0}" width="800" height="{y1-y0}" fill="{col}"/>'
def ground(y, col='#9ad07a'): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{col}"/>'
def cloud(x, y, s=1, col='#ffffff'):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{col}" stroke="{INK}" stroke-width="3.5">' + '<ellipse cx="0" cy="0" rx="50" ry="24"/><circle cx="-22" cy="-16" r="24"/><circle cx="14" cy="-24" r="28"/></g>'
def star(x, y, r, fill=YEL, sw=3.5, n=5, inner=.45):
    ps = [(x + (r if i % 2 == 0 else r * inner) * math.sin(i * math.pi / n), y - (r if i % 2 == 0 else r * inner) * math.cos(i * math.pi / n)) for i in range(2 * n)]
    return poly(ps, fill, sw)

def wtxt(x, y, s, size=21, a='middle', w=700): return plain(x, y, s, size, '#ffffff', a, w)
def ttl(s, col=INK): return plain(400, 42, s, 30, col, w=800)

# ---- sci.genetics.dna-and-rna.L5 spot.1: shoe with lace and aglet close-up
b = pth('M70,430 L70,250 q0,-30 30,-30 h50 q20,0 30,18 q20,40 60,56 q60,24 140,34 q80,10 110,40 q20,20 20,32 L540,430z', '#4a6fa5', 5)
b += rect(62, 430, 490, 34, '#f4f4f4', 5, 12) + pth('M100,300 q40,20 90,10', 'none', 3)
for x, y in ((190, 262), (232, 284), (274, 300)): b += circ(x, y, 6, '#fff6e0', 3)
RC = '#e8593b'
b += ln(190, 262, 232, 284, RC, 5) + ln(232, 284, 274, 300, RC, 5) + ln(232, 284, 190, 300, RC, 5)
b += pth('M274,300 q-6,-34 -34,-44 q-30,-6 -20,24 q4,10 20,4 M274,300 q30,-30 6,-52 q-14,-12 -24,6', 'none', 6).replace(f'stroke="{INK}"', f'stroke="{RC}"')
b += pth('M274,300 q-4,36 -10,70 M274,300 q6,36 18,66', 'none', 6).replace(f'stroke="{INK}"', f'stroke="{RC}"')
b += ln(264, 370, 266, 378, '#1f2440', 0)
b += circ(250, 400, 0, RC, 0)
b += circ(620, 200, 132, '#ffffff', 5)
b += rect(594, 70, 52, 90, '#e8593b', 3) + ''.join(ln(596, 80 + k * 12, 644, 76 + k * 12, '#a93a22', 2) for k in range(7))
b += rect(588, 160, 64, 100, '#dfe9f7', 4, 14) + rect(597, 170, 12, 80, '#ffffff', 0, 6, 'fill-opacity=".85"')
b += txt(620, 296, 'plastic tip', 21)
b += ln(288, 372, 540, 285, INK, 3, '7 7')
b += txt(650, 410, 'close-up of the lace end', 20)
put('sci.genetics.dna-and-rna.L5', 'spot.1', b + title('A shoe lace and its plastic tip'))

# ---- sci.gravity.orbits.L4 spot.2: a jet of water leaving a tap in a curve to the drain
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(60, 60, 680, 34, '#cdd4e0', 4) + rect(95, 94, 52, 110, STEEL, 4) + rect(95, 154, 150, 46, STEEL, 4, 12) + rect(109, 200, 26, 12, '#9aa0b4', 3)
b += rect(60, 440, 680, 130, '#e4e8f0', 4, 14) + elp(570, 500, 120, 32, '#6b7388', 4) + elp(570, 500, 32, 9, '#1f2440', 3)
x0, y0, x1, y1 = 232, 200, 570, 498
d = 'M' + ' L'.join(f'{x0 + (x1 - x0) * t / 40:.1f},{y0 + (y1 - y0) * (t / 40) ** 2:.1f}' for t in range(41))
b += pth(d, 'none', 16).replace(f'stroke="{INK}"', 'stroke="#7fb7e6"') + pth(d, 'none', 5).replace(f'stroke="{INK}"', 'stroke="#d5eefb"')
b += txt(175, 132, 'tap', 22, a='start') + txt(430, 506, 'drain', 22, a='end') + txt(420, 270, 'the water leaves sideways,', 21, a='start') + txt(420, 300, 'then bends down', 21, a='start')
put('sci.gravity.orbits.L4', 'spot.2', b + title('A jet of water from a tap'))

# ---- sci.how-we-know.asking-questions.L3 spot.5: wall calendar with ticks
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(190, 70, 420, 490, '#ffffff', 5, 6) + rect(190, 70, 420, 80, '#e8593b', 5, 6) + circ(260, 70, 9, '#c9ced9', 3) + circ(540, 70, 9, '#c9ced9', 3)
b += plain(400, 124, 'a month', 34, W, w=800)
for i, dn in enumerate('MTWTFSS'): b += plain(222 + i * 56, 182, dn, 19, '#6a6f8a')
ticked = {1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 20, 21, 22, 24}
for n in range(1, 31):
    r, c = divmod(n - 1, 7); x, y = 222 + c * 56, 228 + r * 62
    b += plain(x - 16, y - 12, n, 14, '#6a6f8a') + (tick(x + 4, y + 8, .75) if n in ticked else '')
put('sci.how-we-know.asking-questions.L3', 'spot.5', b + title('A kitchen calendar full of ticks'))

# ---- sci.how-we-know.fair-tests.L5 spot.3: recipe page, cooking time range underlined
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(150, 60, 500, 500, PAPER, 5, 10) + plain(400, 120, 'Vegetable pulao', 34, w=800)
for k, s in enumerate(('1 cup rice', '2 cups water', '1 cup chopped vegetables', '1 spoon ghee')): b += plain(190, 175 + k * 34, '- ' + s, 23, a='start', w=500)
b += ln(190, 330, 610, 330, '#c9d8ee', 2) + plain(190, 380, 'Cover and cook on low flame for', 23, a='start', w=500) + plain(190, 425, '15 to 20 minutes', 30, a='start', w=800)
b += pth('M190,438 q100,10 250,2', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#e8593b"') + plain(190, 485, 'Let it rest, then serve warm.', 23, a='start', w=500)
put('sci.how-we-know.fair-tests.L5', 'spot.3', b + title('A recipe gives a range of time'))

# ---- sci.light.lasers.L5 spot.3: medicine strip with a stamped date
b = rect(80, 170, 640, 250, '#dfe3ea', 5, 14) + rect(80, 170, 640, 50, '#c9ced9', 4, 14)
b += plain(400, 205, 'MFG 03/2026   EXP 02/2028', 24, '#2b2f45', w=700)
for r in range(2):
    for c in range(5): b += circ(160 + c * 120, 280 + r * 80, 32, '#f4f6fa', 4) + circ(160 + c * 120, 280 + r * 80, 24, '#ffffff', 2)
b += txt(400, 480, 'a date stamped in fine letters', 23) + txt(400, 515, 'on the strip', 21)
put('sci.light.lasers.L5', 'spot.3', b + title('A medicine strip with a date'))

# ---- sci.light.light-fingerprints.L5 spot.3: fireworks in red, green and blue from a rooftop
def burst(x, y, r, col, n=16):
    s = ''
    for i in range(n):
        a = i * 2 * math.pi / n
        s += ln(x + math.cos(a) * r * .35, y + math.sin(a) * r * .35, x + math.cos(a) * r, y + math.sin(a) * r, col, 6) + f'<circle cx="{x + math.cos(a) * r * 1.1:.0f}" cy="{y + math.sin(a) * r * 1.1:.0f}" r="5" fill="{col}"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="9" fill="#fff"/>'
b = rect(0, 0, 800, 600, '#141a3e', 0) + burst(190, 230, 100, '#ff5a4a') + burst(430, 190, 90, '#4be07a') + burst(620, 300, 100, '#5aa8ff')
b += ''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff"/>' for x, y in ((60, 110), (330, 110), (700, 110), (90, 400), (330, 400), (740, 90), (520, 100)))
b += f'<polygon points="0,600 0,490 150,490 150,450 330,450 330,505 480,505 480,470 800,470 800,600" fill="#0b0e22" stroke="{INK}" stroke-width="4"/><rect x="60" y="415" width="36" height="75" fill="#0b0e22"/><rect x="560" y="425" width="90" height="45" fill="#0b0e22"/>'
b += wtxt(400, 560, 'red, green and blue, seen from a rooftop', 22)
put('sci.light.light-fingerprints.L5', 'spot.3', b + ttl('#ffffff') .replace('Fireworks', '') if False else b + plain(400, 42, 'Fireworks in three colours', 30, '#ffffff', w=800))

def recol(svg, col): return svg.replace(f'stroke="{INK}"', f'stroke="{col}"')
def ring(x, y, rx, ry, col, w): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{w}"/>'

# ---- sci.life-chemistry.enzymes.L4 setup.p1.2: sprouted grain spread on a plate in the shade to dry
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(40, 440, 720, 110, '#c9a778', 4)
b += '<rect x="60" y="70" width="680" height="250" fill="#6b7388" opacity=".2"/>' + pth('M60,70 L60,320 M740,70 L740,320', 'none', 4, 'stroke-dasharray="10 8"') + txt(400, 110, 'shade: no sun on the plate', 23)
b += elp(400, 420, 270, 60, '#f4f6fa', 5) + elp(400, 416, 225, 42, '#e4e8f0', 3)
_r = __import__('random'); _r.seed(5)
for i in range(70):
    a = _r.uniform(0, 6.28); rr = _r.uniform(0, 1) ** .5; x = 400 + math.cos(a) * 195 * rr; y = 416 + math.sin(a) * 34 * rr
    b += elp(x, y, 12, 6, '#e8c872', 2, _r.randint(0, 180)) + f'<path d="M{x:.0f},{y:.0f} q{_r.randint(6,12)},{_r.randint(-8,4)} {_r.randint(14,20)},{_r.randint(-4,4)}" fill="none" stroke="#f4f4e0" stroke-width="3" stroke-linecap="round"/>'
b += txt(400, 520, 'sprouted grain in one thin layer', 22)
put('sci.life-chemistry.enzymes.L4', 'setup.p1.2', b + title('Spread the sprouts out to dry'))

# ---- sci.light.transparent-opaque.L3 spot.1: star-shaped paper lantern glowing over a shop door
b = rect(0, 0, 800, 600, '#1f2a5c', 0) + rect(120, 260, 560, 296, '#d9b88a', 5) + rect(300, 340, 200, 216, '#6b4a2a', 5) + rect(120, 225, 560, 38, '#c0584a', 5)
b += ''.join(ln(140 + k * 40, 230, 160 + k * 40, 260, '#f4d9c8', 3) for k in range(14)) + rect(100, 556, 600, 44, '#b9996c', 4)
b += ln(400, 60, 400, 100, INK, 0) + ln(400, 66, 400, 100, '#9aa0b4', 3)
b += '<circle cx="400" cy="150" r="125" fill="#ffd84a" opacity=".3"/><circle cx="400" cy="150" r="90" fill="#ffd84a" opacity=".4"/>'
b += star(400, 150, 80, '#ffe27a', 5, 5, .48) + star(400, 150, 36, '#fff6c0', 3, 5, .48)
b += txt(400, 585, 'a star lantern glowing over a shop door', 21)
put('sci.light.transparent-opaque.L3', 'spot.1', b + plain(400, 42, 'Light glows through the paper', 30, '#ffffff', w=800))

# ---- sci.light.transparent-opaque.L3 spot.5: stall of glittering glass bangles stacked on poles
b = rect(0, 0, 800, 600, '#fff6e0', 0) + rect(60, 470, 680, 100, '#a0693a', 5) + rect(60, 100, 680, 22, '#c0584a', 5)
cols = ['#e8593b', '#4aa3df', '#5fae4a', '#8a4fb3', '#f6c744', '#e8798a']
for p in range(6):
    x = 130 + p * 108; b += ln(x, 130, x, 470, '#6b4a2a', 8)
    for k in range(9):
        y = 450 - k * 30; c = cols[(p + k) % 6]; b += ring(x, y, 38, 12, INK, 12) + ring(x, y, 38, 12, c, 7) + ring(x - 6, y - 1, 30, 8, '#ffffff', 1.6)
    b += f'<circle cx="{x-18}" cy="{190+p*14}" r="3.5" fill="#fff" stroke="{INK}" stroke-width="1"/><circle cx="{x+22}" cy="{300-p*8}" r="3.5" fill="#fff" stroke="{INK}" stroke-width="1"/>'
b += plain(400, 530, 'glass bangles stacked on poles', 26, W, w=700)
put('sci.light.transparent-opaque.L3', 'spot.5', b + title('A stall of glass bangles'))

# ---- sci.light.what-is-light.L3 spot.0: lightning over paddy fields with dark monsoon clouds
b = rect(0, 0, 800, 600, '#3a3f66', 0)
for x, y, s in ((120, 150, 1.8), (330, 120, 2.2), (560, 150, 2), (720, 110, 1.6), (230, 190, 1.4), (460, 200, 1.5)): b += cloud(x, y, s, '#5a6080')
b += f'<polygon points="410,210 370,330 405,325 350,450 450,310 412,314 446,210" fill="#fff3a0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
b += rect(0, 440, 800, 160, '#5fae4a', 0) + ''.join(f'<polygon points="{x},440 {x+160},440 {x+250},600 {x-90},600" fill="{c}" stroke="{INK}" stroke-width="3"/>' for x, c in ((0, '#7bc24f'), (160, '#5fae4a'), (320, '#7bc24f'), (480, '#5fae4a'), (640, '#7bc24f')))
b += rect(190, 540, 420, 40, '#fff6e0', 0, 8, 'opacity=".85"') + plain(400, 568, 'lightning over the paddy fields', 22)
put('sci.light.what-is-light.L3', 'spot.0', b + plain(400, 42, 'Lightning in a monsoon sky', 30, '#ffffff', w=800))

# ---- sci.magnets.poles.L3 spot.4: bendy fridge magnet showing an advert
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(110, 70, 580, 500, '#f4f6fa', 5, 16) + rect(640, 130, 18, 100, STEEL, 3, 6)
b += pth('M200,150 q200,-34 400,0 L610,400 q-210,38 -420,0z', '#f6c744', 5)
b += plain(400, 240, 'SHARMA SWEETS', 40, '#c0392b', w=800) + plain(400, 295, 'fresh every day', 26, '#2b2f45', w=600) + plain(400, 345, 'Near the bus stand', 20, '#6a6f8a', w=500)
b += txt(400, 470, 'thin and bendy, with an advert printed on the front', 21) + txt(400, 510, 'it sticks to the fridge door', 21)
put('sci.magnets.poles.L3', 'spot.4', b + title('A fridge magnet'))

BG = '#fff6e0'
def bucket(x, y, w=200, h=190, col='#4aa3df'):
    return f'<path d="M{x-w/2},{y-h} L{x-w/2+24},{y} h{w-48} L{x+w/2},{y-h}z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(x, y - h, w / 2, 16, '#dfe9f7', 4) + pth(f'M{x-w/2},{y-h} q{w/2},-{h*.9} {w},0', 'none', 4)
def tumbler(x, y, w=110, h=150, fill='#dfe9f7', water=None, wl=.7):
    b = f'<path d="M{x-w/2},{y-h} L{x-w/2+10},{y} h{w-20} L{x+w/2},{y-h}z" fill="{STEEL2 if fill else "none"}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    return b
def dial(x, y, r, val, vmax=120, ticks=True):
    b = circ(x, y, r, '#2b2f45', 5) + circ(x, y, r - 10, '#f4f6fa', 3)
    for k in range(0, 13):
        a = math.radians(-135 + 270 * k / 12); l0, l1 = r - 24, r - 12
        b += ln(x + math.sin(a) * l0, y - math.cos(a) * l0, x + math.sin(a) * l1, y - math.cos(a) * l1, INK, 3)
        if k % 2 == 0: b += plain(x + math.sin(a) * (r - 42), y - math.cos(a) * (r - 42) + 6, k * 10, 17)
    a = math.radians(-135 + 270 * val / vmax)
    return b + ln(x, y, x + math.sin(a) * (r - 30), y - math.cos(a) * (r - 30), RED, 6) + circ(x, y, 8, INK, 2)

# ---- sci.making-things.paper.L4 setup.a6.1: a full bucket and a stack of ten sheets side by side
b = rect(0, 0, 800, 600, BG, 0) + rect(30, 470, 740, 24, '#c9a778', 4)
b += bucket(250, 470, 230, 250) + '<path d="M135,260 L145,300 h210 L365,260z" fill="#7fb7e6" opacity=".7"/>'
b += pth('M150,230 q100,-90 200,0', 'none', 4)
b += elp(250, 262, 115, 16, '#7fb7e6', 4)
for k in range(10): b += rect(480, 456 - k * 14, 220, 14, '#ffffff', 3.5, 2)
b += txt(250, 530, 'a full bucket', 24) + txt(590, 530, 'ten sheets of paper', 24) + txt(250, 565, 'water to the top', 19) + txt(590, 565, 'stacked in a pile', 19)
put('sci.making-things.paper.L4', 'setup.a6.1', b + title('A full bucket and ten sheets'))

# ---- sci.materials.testing-materials.L2 setup.a2.2: a torn napkin strip and a bottle resting in a bucket
b = rect(0, 0, 800, 600, BG, 0) + rect(30, 500, 740, 24, '#c9a778', 4) + bucket(300, 500, 260, 260, '#e8793b')
b += f'<g transform="translate(300 330) rotate(-6)"><rect x="-26" y="-190" width="52" height="40" rx="8" fill="#5fae4a" stroke="{INK}" stroke-width="4"/><path d="M-26,-150 q0,-30 20,-50 h12 q20,20 20,50z" fill="#d5eefb" stroke="{INK}" stroke-width="4"/></g>'
b = b.replace('<g transform="translate(300 330) rotate(-6)">', '<g transform="translate(300 350) rotate(-6)">')
b = b.replace(f'<rect x="-26" y="-190" width="52" height="40" rx="8" fill="#5fae4a" stroke="{INK}" stroke-width="4"/><path d="M-26,-150 q0,-30 20,-50 h12 q20,20 20,50z" fill="#d5eefb" stroke="{INK}" stroke-width="4"/>', rect(-34, -100, 68, 170, '#d5eefb', 4, 14) + rect(-12, -150, 24, 52, '#d5eefb', 4, 4) + rect(-15, -162, 30, 14, '#5fae4a', 3.5, 4) + rect(-34, 10, 68, 60, '#7fb7e6', 0, 10, 'opacity=".7"'))
b += pth('M520,200 L545,330 L520,470 L560,520 L600,470 L575,330 L610,200', 'none', 0)
b += '<polygon points="540,180 600,176 606,215 596,260 608,300 600,340 612,385 604,440 560,446 548,400 556,350 544,310 552,260 542,220" fill="#ffffff" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>'
b += ''.join(ln(556, 200 + k * 36, 590, 198 + k * 36, '#dfe9f7', 3) for k in range(7))
b += txt(260, 560, 'bottle resting in the bucket', 22) + txt(575, 560, 'torn napkin strip', 22)
put('sci.materials.testing-materials.L2', 'setup.a2.2', b + title('Bucket, bottle and a napkin strip'))

# ---- sci.motion.speed.L5 spot.2: a bus speedometer with the needle in three positions
b = rect(0, 0, 800, 600, BG, 0)
for k, (cx, v, lab) in enumerate(((150, 20, 'slow'), (400, 50, 'medium'), (650, 90, 'fast'))):
    b += dial(cx, 290, 112, v) + plain(cx, 440, f'{v} km/h', 26, w=800) + txt(cx, 480, lab, 22)
b += txt(400, 560, 'the needle shows the speed at that moment', 22)
put('sci.motion.speed.L5', 'spot.2', b + title('A bus speedometer, three moments'))

# ---- sci.motion.spinning.L5 spot.4: a tumbler of water being stirred, seen from the side
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 500, 720, 24, '#c9a778', 4)
b += '<path d="M240,110 L270,500 h260 L560,110z" fill="#bfe3f5" fill-opacity=".5"/>'
b += '<path d="M252,230 Q320,230 360,330 Q400,400 440,330 Q480,230 548,230 L530,500 h-260z" fill="#7fb7e6" stroke="none"/>'
b += pth('M252,230 Q320,230 360,330 Q400,400 440,330 Q480,230 548,230', 'none', 5)
b += '<path d="M240,110 L270,500 h260 L560,110" fill="none" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' + ln(238, 110, 562, 110, INK, 5)
b += rect(396, 40, 16, 300, '#c9ced9', 4, 6) + pth('M360,330 Q400,400 440,330', 'none', 0)
b += pth('M310,420 q40,30 90,18', 'none', 4, 'stroke-dasharray="8 8"') + arrowl([(330, 450), (420, 456)], INK, 4) + txt(690, 290, 'the surface dips', 20) + txt(690, 318, 'in the middle', 20) + arrowl([(650, 335), (445, 335)], INK, 3)
b += txt(180, 330, 'spoon', 22) + arrowl([(215, 320), (390, 250)], INK, 3)
put('sci.motion.spinning.L5', 'spot.4', b + title('Stirring a tumbler of water'))

# ---- sci.motion.swings-and-pendulums.L3 spot.4: brass temple bell with its clapper swinging inside
b = rect(0, 0, 800, 600, BG, 0) + rect(120, 60, 560, 30, '#a0693a', 4) + ln(400, 90, 400, 140, INK, 5)
b += pth('M400,140 q-30,0 -30,24 q-8,60 -50,110 q-40,50 -50,110 h260 q-10,-60 -50,-110 q-42,-50 -50,-110 q0,-24 -30,-24z', '#e0b53a', 5)
b += pth('M290,300 q110,24 220,0', 'none', 3) + elp(400, 384, 130, 20, '#7a5a1a', 4)
for dx, op in ((-60, .35), (0, 1), (60, .35)):
    b += f'<g opacity="{op}">' + ln(400 + dx * .4, 384, 400 + dx, 430, INK, 4) + circ(400 + dx, 442, 20, '#c9a22a', 4) + '</g>'
b += pth('M330,500 q70,40 140,0', 'none', 4) + arrowl([(455, 494), (472, 484)], INK, 4) + arrowl([(345, 494), (328, 484)], INK, 4)
b += txt(680, 270, 'brass bell', 22) + arrowl([(615, 262), (520, 280)], INK, 3) + txt(680, 440, 'clapper', 22) + arrowl([(620, 436), (500, 440)], INK, 3) + txt(400, 560, 'the clapper swings to and fro', 22)
put('sci.motion.swings-and-pendulums.L3', 'spot.4', b + title('A temple bell and its clapper'))

# ---- sci.order-chaos.cause-and-effect.L4 setup.a2.1: a sheet with two columns and strips sorted into them
b = rect(0, 0, 800, 600, BG, 0) + notebook(90, 80, 620, 440)
b += ln(400, 100, 400, 500, INK, 4) + plain(245, 125, 'cause', 28, w=800) + plain(555, 125, 'effect', 28, w=800) + ln(110, 150, 690, 150, INK, 3)
def strip(x, y, col, w=240): return rect(x, y, w, 46, col, 3.5, 6)
for k, (c1, c2) in enumerate((('#f6c744', '#f6c744'), ('#9ad07a', '#9ad07a'), ('#8fc7f0', '#8fc7f0'), ('#f0a8b8', '#f0a8b8'))):
    y = 175 + k * 80; b += strip(128, y, c1) + strip(428, y, c2) + arrowl([(375, y + 23), (420, y + 23)], INK, 3) if False else strip(128, y, c1, 230) + strip(430, y, c2, 230) + ''.join(ln(145, y + 14 + j * 14, 130 + 190, y + 14 + j * 14, '#7a6a3a', 2) for j in range(2)) + ''.join(ln(447, y + 14 + j * 14, 430 + 190, y + 14 + j * 14, '#7a6a3a', 2) for j in range(2))
put('sci.order-chaos.cause-and-effect.L4', 'setup.a2.1', b + title('Sort the strips: cause, then effect'))

# ---- sci.order-chaos.entropy.L4 setup.a3.2: a list of twenty five-digit numbers with one starred
nums = ['48213', '90764', '15387', '62049', '37856', '71302', '28945', '53610', '84127', '09578', '46931', '12685', '67034', '95218', '30762', '58491', '21876', '73540', '84309', '16927']
b = rect(0, 0, 800, 600, BG, 0) + notebook(120, 70, 560, 480)
for k, n in enumerate(nums):
    c, r = divmod(k, 10); x, y = 250 + c * 240, 112 + r * 42
    b += plain(x - 70, y, f'{k + 1}.', 20, '#6a6f8a', a='end') + plain(x - 54, y, n, 28, w=700, a='start')
    if k == 6: b += star(x + 112, y - 9, 14, '#f6c744', 3)
put('sci.order-chaos.entropy.L4', 'setup.a3.2', b + title('Twenty numbers, one starred'))

# ---- sci.sky.birth-of-solar-system.L4 spot.5: a dark sky over rooftops with one thin bright streak
b = rect(0, 0, 800, 600, '#10163a', 0) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in ((70, 110, 2), (210, 70, 2.5), (330, 160, 2), (480, 90, 2), (620, 70, 2.5), (730, 170, 2), (120, 250, 2), (260, 300, 2.5), (420, 260, 2), (560, 300, 2), (690, 340, 2.5), (60, 380, 2)))
b += f'<polygon points="260,110 560,330 556,336 255,114" fill="#ffffff" opacity=".9"/><polygon points="560,330 520,300 556,326" fill="#fff3a0"/>' + f'<circle cx="560" cy="333" r="6" fill="#fffbe0"/>'
b += f'<polygon points="0,600 0,470 90,470 90,430 230,430 230,480 350,480 350,445 520,445 520,490 650,490 650,455 800,455 800,600" fill="#070a1e" stroke="{INK}" stroke-width="4"/><rect x="620" y="420" width="20" height="35" fill="#070a1e"/>'
b += wtxt(400, 560, 'one thin bright streak, gone in a moment', 22)
put('sci.sky.birth-of-solar-system.L4', 'spot.5', b + plain(400, 42, 'A streak across the night sky', 30, '#ffffff', w=800))

# ---- sci.sky.moon-phases.L3 spot.1: a crescent Moon like a boat above palm trees at dusk
b = '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f7a"/><stop offset=".6" stop-color="#e8798a"/><stop offset="1" stop-color="#f6a54a"/></linearGradient></defs>' + '<rect width="800" height="600" fill="url(#g)"/>'
b += f'<path d="M300,130 A100,100 0 0 0 500,130 A125,125 0 0 1 300,130z" fill="#fff3c0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<rect y="500" width="800" height="100" fill="#1b2140"/>'
for x, h, lean in ((120, 280, -20), (260, 220, 14), (560, 250, -12), (690, 300, 18)):
    tx = x + lean; ty = 500 - h
    b += f'<path d="M{x-7},500 Q{x+lean*.2},{500-h*.5} {tx-4},{ty} L{tx+4},{ty} Q{x+lean*.2+14},{500-h*.5} {x+7},500z" fill="#1b2140" stroke="{INK}" stroke-width="3"/>'
    for a in (-160, -125, -90, -55, -20, 15):
        r = 68; ex = tx + math.cos(math.radians(a)) * r; ey = ty + math.sin(math.radians(a)) * r * .8 + 20
        b += f'<path d="M{tx},{ty} Q{(tx+ex)/2},{ty-36} {ex:.0f},{ey:.0f}" fill="none" stroke="#1b2140" stroke-width="9" stroke-linecap="round"/>'
b += wtxt(400, 570, 'a thin Moon like a boat above palm trees', 22)
put('sci.sky.moon-phases.L3', 'spot.1', b + plain(400, 42, 'A crescent Moon at dusk', 30, '#ffffff', w=800))

# ---- sci.sky.sun-moon-stars.L2 spot.5: a bright dot over a rooftop in an orange evening sky
b = '<defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5f9a"/><stop offset=".55" stop-color="#f08a5d"/><stop offset="1" stop-color="#f6c744"/></linearGradient></defs><rect width="800" height="600" fill="url(#g2)"/>'
b += '<circle cx="470" cy="230" r="30" fill="#fff" opacity=".25"/><circle cx="470" cy="230" r="14" fill="#fff" opacity=".4"/><circle cx="470" cy="230" r="8" fill="#ffffff"/>'
b += f'<polygon points="0,600 0,470 160,470 160,420 330,420 330,470 560,470 560,440 800,440 800,600" fill="#2b2f45" stroke="{INK}" stroke-width="4"/><rect x="220" y="380" width="26" height="40" fill="#2b2f45" stroke="{INK}" stroke-width="3"/>'
b += wtxt(400, 560, 'a bright dot in the evening sky', 22)
put('sci.sky.sun-moon-stars.L2', 'spot.5', b + plain(400, 42, 'The first bright dot of the evening', 30, '#ffffff', w=800))

# ---- sci.sound.waves.L5 spot.2: a microwave door window with a fine metal mesh in it
b = rect(0, 0, 800, 600, BG, 0) + rect(80, 100, 640, 400, '#e4e8f0', 5, 16) + rect(120, 140, 400, 320, '#2b2f45', 5, 10)
b += f'<defs><pattern id="m" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M0,4.5 H9 M4.5,0 V9" stroke="#9aa0b4" stroke-width="1.6"/></pattern></defs><rect x="130" y="150" width="380" height="300" fill="url(#m)" opacity=".8"/>'
b += rect(550, 140, 130, 320, '#d9dce6', 4, 8) + ''.join(rect(570, 170 + k * 56, 90, 36, '#f4f6fa', 3, 6) for k in range(2)) + circ(615, 380, 34, '#c9ced9', 4) + ln(615, 380, 615, 354, INK, 4) + rect(540, 150, 8, 60, '#6a6f8a', 3, 4)
b += txt(320, 530, 'the door window: tiny holes in a metal sheet', 22) + arrowl([(560, 525), (500, 440)], INK, 0) 
b += txt(560, 92, 'a fine mesh in the glass', 22) + arrowl([(500, 100), (400, 150)], INK, 3)
put('sci.sound.waves.L5', 'spot.2', b + title('A microwave door'))

# ---- sci.states.liquids-up-close.L3 spot.3: round raindrops on the shiny bonnet of a car
b = rect(0, 0, 800, 600, '#9fb8d4', 0) + '<defs><linearGradient id="bn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c0392b"/><stop offset="1" stop-color="#7a1f16"/></linearGradient></defs>'
b += f'<path d="M0,600 L0,150 Q400,70 800,150 L800,600z" fill="url(#bn)" stroke="{INK}" stroke-width="5"/><path d="M60,200 Q400,140 740,200" fill="none" stroke="#ffffff" stroke-width="8" opacity=".35" stroke-linecap="round"/>'
_r.seed(11)
for i in range(30):
    x, y, r = _r.randint(60, 740), _r.randint(240, 560), _r.randint(9, 22)
    b += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.9:.0f}" fill="#bfe3f5" fill-opacity=".55" stroke="#e8f4fb" stroke-width="2.5"/><ellipse cx="{x-r*.3:.0f}" cy="{y-r*.35:.0f}" rx="{r*.3:.0f}" ry="{r*.2:.0f}" fill="#fff" opacity=".9"/>'
b += rect(180, 20, 440, 44, '#fff6e0', 0, 10, 'opacity=".85"') + plain(400, 50, 'round drops on a shiny car bonnet', 22)
put('sci.states.liquids-up-close.L3', 'spot.3', b)

# ---- sci.the-very-small.nucleus.L4 spot.1: a peeled banana beside a small spark drawn inside it
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 480, 720, 24, '#c9a778', 4)
b += f'<path d="M150,300 Q260,480 500,440 Q650,410 705,240 L672,222 Q610,350 480,345 Q290,380 190,250z" fill="#fff0b3" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M705,240 L672,222 L690,200 L722,222z" fill="#8a6a2a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M150,300 Q110,330 60,330 Q70,380 130,400 Q150,380 170,380z M150,300 Q120,260 90,250 Q70,280 110,305z" fill="#f6c744" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += star(430, 390, 24, '#ffe27a', 4, 8, .45) + ln(430, 350, 430, 338, YEL, 5) + ln(478, 390, 494, 390, YEL, 5) + ln(382, 390, 366, 390, YEL, 5)
b += txt(300, 150, 'a tiny spark of', 21, a='middle') + txt(300, 178, 'natural radioactivity', 21) + arrowl([(300, 195), (415, 365)], INK, 3)
b += txt(400, 570, 'peeled banana: it holds a little potassium-40', 22)
put('sci.the-very-small.nucleus.L4', 'spot.1', b + title('A banana and a hidden spark'))

# ---- sci.the-very-small.particle-zoo.L5 setup.a1.1: two level teaspoons of rice poured into a small bowl
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 500, 720, 24, '#c9a778', 4)
b += f'<path d="M420,330 Q420,500 570,500 Q720,500 720,330z" fill="#f4f6fa" stroke="{INK}" stroke-width="5"/>' + elp(570, 330, 150, 22, '#e4e8f0', 5) + rect(530, 495, 80, 10, '#d9dce6', 3)
_r.seed(2)
b += ''.join(elp(480 + _r.randint(0, 180), 322 + _r.randint(0, 14), 9, 3.5, '#fffdf0', 1.5, _r.randint(0, 170)) for i in range(18)) + ''.join(elp(520 + _r.randint(0, 100), 336 + _r.randint(0, 40), 9, 3.5, '#fffdf0', 1.5, _r.randint(0, 170)) for i in range(0))
b += f'<g transform="translate(250 270) rotate(40)">' + rect(-14, -170, 18, 170, '#c9ced9', 4, 6) + elp(-5, 22, 58, 34, '#c9ced9', 4) + elp(-5, 20, 44, 24, '#e4e8f0', 3) + ''.join(elp(-5 + dx, 18 + dy, 8, 3.5, '#fffdf0', 1.5, rr) for dx, dy, rr in ((-20, 0, 10), (-6, -6, 80), (8, 2, 30), (-12, 8, 100), (10, 10, 60), (22, 0, 20)) ) + '</g>'
b += ''.join(elp(300 + k * 18, 345 + k * 22, 8, 3.5, '#fffdf0', 1.5, 60 + k * 10) for k in range(5)) + txt(190, 130, 'teaspoon of rice,', 22) + txt(190, 160, 'level, not heaped', 22) + txt(570, 560, 'small bowl', 22) + txt(250, 560, 'two level teaspoons in all', 22) 
put('sci.the-very-small.particle-zoo.L5', 'setup.a1.1', b + title('Pour two teaspoons of rice into the bowl'))

# ---- sci.water.saving-water.L3 spot.6: round concrete tanks of still water beside a highway
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 330, 800, 270, '#c9b98c', 0) + rect(0, 440, 800, 120, '#5a5f70', 0) + ''.join(rect(40 + k * 150, 495, 80, 10, '#f4f4f4', 0, 2) for k in range(5))
b += ln(0, 440, 800, 440, '#f4f4f4', 4) + ln(0, 560, 800, 560, '#f4f4f4', 4)
for x in (150, 400, 650):
    b += rect(x - 90, 190, 180, 150, '#c9ccd4', 5, 4) + elp(x, 190, 90, 26, '#c9ccd4', 5) + elp(x, 192, 78, 20, '#7fb7e6', 3) + ln(x - 60, 192, x - 30, 187, '#d5eefb', 3) + rect(x - 90, 300, 180, 10, '#b3b7c2', 0)
b += txt(400, 395, 'round concrete water tanks beside a highway', 22)
put('sci.water.saving-water.L3', 'spot.6', b + title('Water tanks by the road'))

# ---- sci.weather.clouds-and-rain.L3 setup.a4.1: a bar chart with five bars of very different heights
b = rect(0, 0, 800, 600, BG, 0) + notebook(100, 70, 600, 470)
b += ln(170, 480, 650, 480, INK, 4) + ln(170, 130, 170, 480, INK, 4)
for k, (h, c) in enumerate(((310, '#4aa3df'), (40, '#4aa3df'), (180, '#4aa3df'), (90, '#4aa3df'), (250, '#4aa3df'))):
    x = 200 + k * 90; b += rect(x, 480 - h, 60, h, c, 4) + plain(x + 30, 510, f'Day {k + 1}', 17)
b += plain(400, 110, 'rain in a day', 22, '#6a6f8a')
put('sci.weather.clouds-and-rain.L3', 'setup.a4.1', b + title('Five bars of very different heights'))

# ---- sci.what-is-real.consciousness.L4 setup.p1.2: a line graph with five dots in each of three colours
b = rect(0, 0, 800, 600, BG, 0) + notebook(80, 70, 640, 470) + ln(150, 480, 680, 480, INK, 4) + ln(150, 120, 150, 480, INK, 4)
data = (('#e8593b', (290, 260, 320, 245, 280)), ('#4aa3df', (210, 225, 185, 220, 195)), ('#5fae4a', (150, 165, 140, 158, 132)))
for col, ys in data:
    ps = [(200 + k * 110, 480 - y) for k, y in enumerate(ys)]
    b += thickline(ps, col, 4) + ''.join(circ(x, y, 9, col, 3) for x, y in ps)
b += ''.join(plain(200 + k * 110, 510, str(k + 1), 19) for k in range(5)) + plain(415, 536, 'trial', 18, '#6a6f8a')
for k, (col, nm) in enumerate(zip(('#e8593b', '#4aa3df', '#5fae4a'), ('red', 'blue', 'green'))): b += rect(560, 96 + k * 0, 0, 0, col, 0) if False else ''
for k, (col, nm) in enumerate(zip(('#e8593b', '#4aa3df', '#5fae4a'), ('first group', 'second group', 'third group'))):
    b += circ(190 + k * 170, 108, 8, col, 3) + plain(204 + k * 170, 115, nm, 17, a='start')
put('sci.what-is-real.consciousness.L4', 'setup.p1.2', b + title('Five dots in each of three colours'))

# ---- sci.air.fresh-air-in-the-house.L5 spot.0: a kitchen wall with a high grill and a stove below it
b = rect(0, 0, 800, 600, '#f1e3c0', 0) + rect(0, 470, 800, 130, '#b9a27a', 0) + ln(0, 470, 800, 470, INK, 4)
b += rect(300, 90, 200, 100, '#c9ced9', 5, 4) + ''.join(ln(312, 108 + k * 18, 488, 108 + k * 18, INK, 4) for k in range(5)) + txt(630, 150, 'grill high on the wall', 22)
b += rect(240, 340, 320, 130, '#e4e8f0', 5, 6) + rect(250, 330, 300, 16, '#9aa0b4', 4, 3) + ''.join(circ(x, 300, 0, 'none', 0) for x in (0,))
for x in (320, 480): b += circ(x, 326, 22, '#6b7388', 4) + circ(x, 326, 9, '#2b2f45', 2)
b += ''.join(circ(x, 405, 14, '#c9ced9', 3) for x in (290, 345, 400, 455, 510)) + rect(300, 425, 200, 38, '#f4f6fa', 3, 4)
b += txt(400, 530, 'stove below', 22) + txt(400, 570, 'warm air from cooking rises to the grill', 20) + arrowl([(400, 312), (400, 200)], '#e8593b', 5, '10 8')
put('sci.air.fresh-air-in-the-house.L5', 'spot.0', b + title('A kitchen wall with a grill'))

# ---- sci.animal-behaviour.foraging-and-survival.L5 setup.a1.0: nine marked beans and one plain bean going into a bag
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 500, 720, 24, '#c9a778', 4)
b += f'<path d="M470,200 Q440,330 470,500 L720,500 Q750,330 720,200z" fill="#e0c28a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M470,200 Q500,165 540,200 Q580,165 620,200 Q660,165 720,200" fill="#cfae72" stroke="{INK}" stroke-width="5"/>' + txt(595, 380, 'bag', 26)
def bean(x, y, col, mark, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="26" ry="16" fill="{col}" stroke="{INK}" stroke-width="3.5"/>' + (f'<circle cx="-6" cy="-2" r="5" fill="#e8593b" stroke="{INK}" stroke-width="1.5"/>' if mark else '') + '</g>'
for k in range(9): b += bean(110 + (k % 3) * 80, 240 + (k // 3) * 60, '#a0693a', True, [10, -20, 30, -10, 15, -25, 5, 20, -15][k])
b += bean(190, 440, '#e3d3a0', False, 10) + txt(190, 485, 'one plain bean', 22) + txt(190, 160, 'nine marked beans', 22)
b += arrowl([(330, 270), (440, 270)], INK, 5) + arrowl([(250, 440), (440, 400)], INK, 4)
put('sci.animal-behaviour.foraging-and-survival.L5', 'setup.a1.0', b + title('Ten beans go into the bag'))

# ---- sci.animal-behaviour.migration.L5 setup.a1.2: a protractor held over two lines with an angle marked
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 520, 720, 24, '#c9a778', 4) + '<rect x="60" y="90" width="680" height="430" fill="#ffffff" stroke="#1f2440" stroke-width="4" rx="6"/>'
ox, oy = 300, 450
b += ln(ox, oy, 700, oy, INK, 5) + ln(ox, oy, ox + 330 * math.cos(math.radians(50)), oy - 330 * math.sin(math.radians(50)), INK, 5)
b += f'<path d="M{ox-200},{oy} A200,200 0 0 1 {ox+200},{oy} z" fill="#bfe3f5" fill-opacity=".6" stroke="{INK}" stroke-width="4"/>' + f'<path d="M{ox-120},{oy} A120,120 0 0 1 {ox+120},{oy}" fill="none" stroke="{INK}" stroke-width="2"/>'
for d in range(0, 181, 10):
    a = math.radians(d); l = 24 if d % 30 == 0 else 14
    b += ln(ox + math.cos(a) * 200, oy - math.sin(a) * 200, ox + math.cos(a) * (200 - l), oy - math.sin(a) * (200 - l), INK, 2)
    if d % 30 == 0: b += plain(ox + math.cos(a) * 172, oy - math.sin(a) * 172 + 6, str(d), 16)
b += circ(ox, oy, 6, RED, 2) + f'<path d="M{ox+70},{oy} A70,70 0 0 0 {ox+70*math.cos(math.radians(50)):.0f},{oy-70*math.sin(math.radians(50)):.0f}" fill="none" stroke="#e8593b" stroke-width="6"/>'
b += txt(ox + 120, oy - 40, 'angle', 24, '#c0392b', a='start')
b += txt(ox, 500, 'centre of the protractor on the corner', 21) 
put('sci.animal-behaviour.migration.L5', 'setup.a1.2', b + title('Measure the angle between two lines'))

# ---- sci.body.gut-and-bladder-health.L4 setup.a4.1: a spoon stirring powder into a tumbler of clear water
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 500, 720, 24, '#c9a778', 4)
b += '<path d="M290,160 L320,500 h160 L510,160z" fill="#bfe3f5" fill-opacity=".5"/><path d="M296,230 L322,500 h156 L504,230z" fill="#d5eefb" stroke="none"/>'
_r.seed(8); b += ''.join(f'<circle cx="{_r.randint(320,480)}" cy="{_r.randint(300,490)}" r="2" fill="#f4f4f4"/>' for i in range(22))
b += f'<path d="M290,160 L320,500 h160 L510,160" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ln(290, 160, 510, 160, INK, 5) + ln(296, 230, 504, 230, '#7fb7e6', 3, '8 6')
b += f'<g transform="translate(440 250) rotate(25)">' + rect(-9, -150, 18, 210, '#c9ced9', 4, 8) + elp(0, 72, 24, 32, '#c9ced9', 4) + '</g>'
b += txt(640, 300, 'spoon', 22) + arrowl([(595, 292), (480, 300)], INK, 3) + txt(150, 230, 'clear water', 22) + arrowl([(200, 240), (310, 300)], INK, 3) + txt(150, 400, 'powder', 22) + arrowl([(200, 398), (350, 420)], INK, 3)
put('sci.body.gut-and-bladder-health.L4', 'setup.a4.1', b + title('Stir the powder into clear water'))

# ---- sci.changes.fire.L3 spot.1: a row of lit clay lamps along a balcony wall at night
b = rect(0, 0, 800, 600, '#141a3e', 0) + ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#fff"/>' for x, y in ((80, 80), (240, 120), (400, 70), (560, 130), (700, 90), (320, 200), (650, 220), (130, 220)))
b += rect(0, 380, 800, 70, '#8a6a4a', 5) + rect(0, 450, 800, 150, '#5a4a3a', 0) + ''.join(ln(k * 100, 450, k * 100, 600, '#4a3a2a', 3) for k in range(9))
for k in range(6):
    x = 90 + k * 125
    b += f'<circle cx="{x}" cy="330" r="55" fill="#ffb02e" opacity=".4"/><path d="M{x},270 q-14,24 0,44 q14,-20 0,-44z" fill="#ffb02e" stroke="{INK}" stroke-width="3"/><path d="M{x},290 q-5,12 0,22 q5,-10 0,-22z" fill="#fff3a0"/>'
    b += f'<path d="M{x-34},340 q34,34 68,0 l-8,38 h-52z" fill="#c0584a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + ln(x - 30, 346, x + 30, 346, INK, 4)
b += wtxt(400, 520, 'a row of lit clay lamps on a balcony wall', 22)
put('sci.changes.fire.L3', 'spot.1', b + plain(400, 42, 'Lamps lit along the wall', 30, '#ffffff', w=800))

# ---- sci.changes.reversible-and-irreversible.L2 spot.5: a shed with a wavy grey metal roof against a blue sky
b = rect(0, 0, 800, 600, '#8fcdf0', 0) + cloud(150, 120, 1.2) + cloud(640, 90, 1) + rect(0, 480, 800, 120, '#c9b98c', 0)
b += rect(170, 320, 460, 160, '#d9b88a', 5) + rect(340, 360, 120, 120, '#6b4a2a', 5) + ln(400, 360, 400, 480, INK, 3)
pts_top = ' '.join(f'{150 + i * 25},{240 + (14 if i % 2 else 0) - ( i * 0)}' for i in range(0, 25))
b += f'<polygon points="140,320 660,320 620,230 180,230" fill="#9aa0b4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
for k in range(1, 17): b += f'<path d="M{180 + k*24},230 L{140 + k*26},320" fill="none" stroke="#6b7388" stroke-width="3"/><path d="M{190 + k*24},230 L{150 + k*26},320" fill="none" stroke="#d9dce6" stroke-width="2"/>'
b = b.replace('<path d="M180', '<path d="M180', 1)
b += txt(400, 540, 'a shed with a wavy grey metal roof', 24)
put('sci.changes.reversible-and-irreversible.L2', 'spot.5', b + title('A shed with a corrugated roof'))

# ---- sci.chemistry.acids-and-bases.L4 spot.1: a round tub of cooking soda on a shelf beside a spoon
b = rect(0, 0, 800, 600, '#f1e3c0', 0) + rect(0, 420, 800, 40, '#a0693a', 5) + rect(0, 460, 800, 140, '#7a4f2a', 0)
b += rect(230, 230, 240, 190, '#ffffff', 5, 16) + rect(230, 200, 240, 36, '#e8593b', 5, 10) + rect(250, 270, 200, 110, '#fff6e0', 3, 6)
b += plain(350, 316, 'COOKING', 26, '#2b2f45', w=800) + plain(350, 350, 'SODA', 30, '#2b2f45', w=800) + ln(262, 205, 438, 205, '#f6a0a0', 3)
b += f'<g transform="translate(580 400) rotate(-12)">' + rect(-6, -10, 110, 12, '#c9ced9', 3.5, 6) + elp(-6, -4, 30, 18, '#c9ced9', 3.5) + '</g>'
b += txt(350, 520, 'round tub of cooking soda', 22) + txt(590, 440, '', 10) + txt(610, 340, 'spoon', 22)
put('sci.chemistry.acids-and-bases.L4', 'spot.1', b + title('Cooking soda on a shelf'))

# ---- sci.chemistry.electrochemistry.L5 spot.4: a phone and a power bank with printed labels in a row
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 460, 720, 24, '#c9a778', 4)
b += rect(90, 140, 190, 320, '#2b2f45', 5, 26) + rect(104, 176, 162, 248, '#e8f1ff', 3, 6) + circ(185, 440, 7, '#6a6f8a', 2) + plain(185, 270, '12:30', 36, w=800) + rect(140, 330, 90, 16, '#7fb7e6', 2, 8) + rect(140, 330, 54, 16, '#5fae4a', 2, 8)
b += rect(400, 220, 300, 240, '#4a6fa5', 5, 22) + rect(420, 240, 260, 36, '#2b2f45', 3, 6) + plain(550, 270, 'POWER BANK', 22, W, w=800)
b += plain(550, 330, '10000 mAh', 30, W, w=800) + plain(550, 368, 'Input 5V   Output 5V', 19, W, w=600) + plain(550, 400, 'Li-ion', 19, W, w=600)
b += ''.join(circ(430 + k * 26, 435, 6, '#5fae4a', 2) for k in range(3)) + pth('M280,330 Q340,300 400,330', 'none', 6).replace(f'stroke="{INK}"', 'stroke="#2b2f45"')
b += txt(185, 520, 'phone', 22) + txt(550, 520, 'power bank, with printed labels', 22)
put('sci.chemistry.electrochemistry.L5', 'spot.4', b + title('A phone and a power bank'))

# ---- sci.chemistry.polymers.L3 spot.3: a steel pot of rice with thick, cloudy water bubbling
b = rect(0, 0, 800, 600, '#f1e3c0', 0) + rect(0, 450, 800, 150, '#7a7f90', 0) + rect(120, 440, 560, 14, '#2b2f45', 4, 6) + ''.join(ln(130 + k * 56, 400, 150 + k * 56, 380, '#f28c28', 0) for k in range(0))
b += rect(180, 250, 440, 200, STEEL, 5, 14)
b += elp(400, 250, 220, 26, '#4a4f66', 5) + elp(400, 252, 200, 20, '#f4f1e4', 3)
_r.seed(4)
b += ''.join(circ(250 + _r.randint(0, 300), 244 + _r.randint(0, 16), _r.randint(5, 12), '#ffffff', 2.5) for k in range(0))
for x, y, r in ((270, 248, 11), (320, 244, 14), (380, 250, 10), (430, 243, 15), (490, 249, 12), (535, 245, 9), (350, 262, 7), (460, 260, 8)): b += f'<circle cx="{x}" cy="{y-10}" r="{r}" fill="#ffffff" fill-opacity=".9" stroke="{INK}" stroke-width="2.5"/>'
b += rect(130, 300, 50, 20, '#2b2f45', 4, 8) + rect(620, 300, 50, 20, '#2b2f45', 4, 8)
b += ''.join(f'<path d="M{x},200 q-12,-24 0,-48 q12,-24 0,-48" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".85"/>' for x in (320, 400, 480))
b += txt(400, 500, 'steel pot of rice: thick, cloudy, bubbling water', 22) + txt(400, 540, 'the cloudy water is starchy rice water', 20)
put('sci.chemistry.polymers.L3', 'spot.3', b + title('Rice boiling in a pot'))

# ---- sci.chemistry.reaction-energy.L5 setup.ch1.0: three steel tumblers on a table, one labelled control
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 420, 720, 26, '#c9a778', 4)
for k, (x, lab) in enumerate(((170, 'A'), (400, 'B'), (630, 'control'))):
    b += f'<path d="M{x-72},230 L{x-58},420 h116 L{x+72},230z" fill="#c9ced9" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(x, 230, 72, 14, '#e4e8f0', 5) + ln(x - 52, 280, x - 46, 400, '#ffffff', 5)
    b += rect(x - 56, 300, 112, 54, '#fff6e0', 3, 4) + plain(x, 337, lab, 26 if lab == 'control' else 34, w=800)
b += txt(400, 500, 'three tumblers; the control is left as it is', 22)
put('sci.chemistry.reaction-energy.L5', 'setup.ch1.0', b + title('Three tumblers, one is the control'))

# ---- sci.classification.sorting-living-things.L3 spot.8: bright green paddy fields seen through a train window
b = rect(0, 0, 800, 600, '#2b2f45', 0) + rect(80, 80, 640, 420, '#8fcdf0', 0)
b += '<clipPath id="win"><rect x="80" y="80" width="640" height="420"/></clipPath><g clip-path="url(#win)">' + cloud(220, 170, 1.3) + cloud(560, 150, 1.1) + f'<polygon points="80,300 720,300 720,500 80,500" fill="#7bc24f"/>'
for k in range(8): b += f'<polygon points="{80+k*80},300 {120+k*80},300 {140+k*80-40},500 {80+k*80-100},500" fill="{"#5fae4a" if k % 2 else "#8fd35a"}"/>'
b += ''.join(ln(80, 300 + k * 24, 720, 300 + k * 24, '#4a9a3a', 2) for k in range(1, 8)) + '</g>'
b += f'<rect x="80" y="80" width="640" height="420" fill="none" stroke="{INK}" stroke-width="5"/><rect x="60" y="60" width="680" height="460" fill="none" stroke="#a0693a" stroke-width="24" rx="14"/><rect x="48" y="48" width="704" height="484" fill="none" stroke="{INK}" stroke-width="4" rx="20"/>' + ln(400, 80, 400, 500, INK, 0)
b += rect(60, 530, 680, 20, '#a0693a', 4) + wtxt(400, 580, 'bright green paddy fields through a train window', 22)
put('sci.classification.sorting-living-things.L3', 'spot.8', b + title('Paddy fields from a train').replace('#1f2440', '#ffffff') if False else b + plain(400, 36, 'Paddy fields from a train', 28, '#ffffff', w=800))

# ---- sci.community.festivals.L4 setup.p1.1: a page with a sun, a moon and a crop drawn at the top
b = rect(0, 0, 800, 600, BG, 0) + notebook(100, 70, 600, 470)
b += sun(220, 170, 34) + f'<path d="M400,140 A40,40 0 1 0 400,215 A30,30 0 1 1 400,140z" fill="#fff3c0" stroke="{INK}" stroke-width="4"/>'
b += ln(590, 230, 590, 130, '#5fae4a', 6) + ''.join(elp(590 + (14 if k % 2 else -14), 215 - k * 20, 14, 7, '#e8c872', 3, -40 if k % 2 else 40) for k in range(5)) + elp(590, 120, 8, 16, '#e8c872', 3)
b += ln(130, 270, 670, 270, INK, 3) + plain(220, 255, 'sun', 20, '#6a6f8a') + plain(400, 255, 'moon', 20, '#6a6f8a') + plain(590, 255, 'crop', 20, '#6a6f8a')
b += ''.join(ln(130, 320 + k * 46, 670, 320 + k * 46, '#c9d8ee', 1.5) for k in range(4)) + plain(400, 330, 'the festival: date, people, food...', 20, '#6a6f8a', w=500)
put('sci.community.festivals.L4', 'setup.p1.1', b + title('A sun, a moon and a crop at the top'))

# ---- sci.community.transport-and-communication.L4 spot.1: a barge loaded with sacks moving slowly along a canal
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 380, 800, 220, '#5fa8d0', 0) + rect(0, 330, 800, 60, '#c9b98c', 0) + rect(0, 330, 800, 12, '#9ad07a', 0)
b += f'<polygon points="140,380 660,380 610,450 190,450" fill="#6b4a2a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
for r, y in enumerate((350, 312, 274)):
    for k in range(5 - r):
        x = 210 + r * 40 + k * 80; b += rect(x, y, 72, 38, '#d9b88a', 4, 12) + ln(x + 14, y + 10, x + 58, y + 10, '#a0693a', 2)
b = b.replace(rect(210 + 0, 350, 72, 38, '#d9b88a', 4, 12), rect(210, 345, 72, 38, '#d9b88a', 4, 12))
b += ''.join(f'<path d="M{x},470 q20,-12 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>' for x in (80, 300, 520, 700)) + arrowl([(690, 420), (760, 420)], INK, 5)
b += txt(400, 540, 'a barge of sacks moving slowly along a canal', 22)
put('sci.community.transport-and-communication.L4', 'spot.1', b + title('A barge on the canal'))

# ---- sci.mind.thinking-and-memory.L5 setup.ch1.2: a door with a picture checklist and a hook beside it
b = rect(0, 0, 800, 600, '#e9dcc3', 0) + rect(250, 60, 300, 500, '#a0693a', 6, 6) + rect(272, 82, 256, 220, '#8a5a2e', 3, 4) + rect(272, 322, 256, 218, '#8a5a2e', 3, 4) + circ(510, 320, 12, '#f6c744', 3)
b += rect(60, 150, 150, 250, '#ffffff', 4, 6) + plain(135, 185, 'to take', 22, w=800) + ln(75, 198, 195, 198, INK, 2)
b += circ(90, 235, 7, '#e8593b', 2) + rect(110, 224, 70, 22, '#f6c744', 2, 4) + circ(90, 285, 7, '#4aa3df', 2) + rect(110, 273, 70, 22, '#5fae4a', 2, 4) + circ(90, 335, 7, '#8a4fb3', 2) + rect(110, 324, 70, 22, '#e8798a', 2, 4) + circ(90, 380, 0, 'none', 0)
b += circ(135, 142, 6, '#c9ced9', 3)
b += ln(600, 190, 600, 215, INK, 0) + rect(590, 200, 22, 10, '#c9ced9', 3, 3) + pth('M611,205 q22,0 22,22', 'none', 5) 
b += txt(135, 440, 'picture checklist', 21) + txt(620, 270, 'hook', 22) + arrowl([(620, 250), (625, 228)], INK, 3) + txt(400, 585, 'a checklist of pictures on the door, a hook beside it', 21)
put('sci.mind.thinking-and-memory.L5', 'setup.ch1.2', b + title('A picture checklist by the door'))

# ---- sci.space-time.dimensions.L4 setup.ch1.0: a cube of sticks and dough balls leaning to one side
def cubeframe(ox, oy, s, d, lean):
    # front square + back square offset by (d, -d); lean shifts the top points sideways
    F = [(ox, oy), (ox + s, oy), (ox + s + lean, oy - s), (ox + lean, oy - s)]
    B = [(x + d, y - d * .8) for x, y in F]
    return F, B
F, B = cubeframe(250, 470, 230, 120, 70)
b = rect(0, 0, 800, 600, BG, 0) + rect(40, 480, 720, 24, '#c9a778', 4)
edges = [(F[i], F[(i + 1) % 4]) for i in range(4)] + [(B[i], B[(i + 1) % 4]) for i in range(4)] + [(F[i], B[i]) for i in range(4)]
for (x1, y1), (x2, y2) in edges: b += ln(x1, y1, x2, y2, '#c98a4a', 9) + ln(x1, y1, x2, y2, INK, 2)
for x, y in F + B: b += circ(x, y, 17, '#e8a85a', 4)
b += txt(150, 200, '12 sticks,', 22) + txt(150, 230, '8 dough balls', 22) + txt(150, 270, 'the cube leans', 22) + txt(150, 298, 'to one side', 22) + txt(400, 570, 'a leaning cube of sticks and dough', 22)
put('sci.space-time.dimensions.L4', 'setup.ch1.0', b + title('A cube of sticks and dough balls'))

# ---- sci.motion.describing-motion.L4 setup.p1.3: a longer route of six legs with a bigger error arrow
b = rect(0, 0, 800, 600, BG, 0) + notebook(70, 70, 660, 470)
route = [(150, 440), (240, 330), (350, 360), (440, 250), (560, 280), (620, 170), (680, 220)]
for k in range(6):
    (x1, y1), (x2, y2) = route[k], route[k + 1]; b += ln(x1, y1, x2, y2, '#4a6fa5', 6) + plain((x1 + x2) / 2 + (24 if k % 2 == 0 else -24), (y1 + y2) / 2 + (20 if k % 2 == 0 else -8), str(k + 1), 20, '#4a6fa5', w=800)
b += ''.join(circ(x, y, 7, '#fff6e0', 3) for x, y in route[:-1]) + circ(*route[0], 9, '#5fae4a', 3) + circ(*route[-1], 9, '#e8593b', 3)
b += ln(150, 440, 680, 220, '#e8593b', 0) + arrowl([(150, 470), (400, 470)], '#c0392b', 0)
b += pth('M680,220 L760,300', 'none', 0)
b += txt(150, 495, 'start', 20) + txt(690, 195, 'finish', 20)
b += arrowl([(150, 440), (672, 223)], '#c0392b', 4, '10 8') + txt(440, 440, 'where you finish is off the straight line', 20, '#c0392b') + txt(440, 470, 'the error arrow: start to finish', 20, '#c0392b')
put('sci.motion.describing-motion.L4', 'setup.p1.3', b + title('Six legs, one big error arrow'))

# ---- sci.planet-earth.soil-and-crops.L3 spot.1: a dry field of black soil split by wide, deep cracks
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 0, 800, 120, '#e9dcc3', 0) + sun(690, 60, 28) + rect(0, 150, 800, 450, '#4a403a', 0) + f'<rect y="150" width="800" height="6" fill="{INK}"/>'
crack = lambda d, w: pth(d, 'none', w).replace(f'stroke="{INK}"', 'stroke="#0d0b0b"')
b += crack('M80,190 L130,260 L100,330 L170,420 L140,520 L190,600', 16) + crack('M130,260 L240,280 L330,350', 10) + crack('M320,160 L360,250 L330,330 L400,420 L380,520 L430,600', 20) + crack('M360,250 L500,270 L560,330', 11)
b += crack('M600,170 L640,260 L610,340 L680,430 L660,600', 16) + crack('M640,260 L740,300', 9) + crack('M170,420 L270,470 L330,530', 9) + crack('M680,430 L780,470', 8) + crack('M400,420 L500,450 L560,520', 10)
b += rect(200, 540, 400, 38, '#fff6e0', 0, 8, 'opacity=".9"') + plain(400, 566, 'the dry soil shrinks and splits', 22)
put('sci.planet-earth.soil-and-crops.L3', 'spot.1', b + plain(400, 36, 'Cracked black soil', 30, INK, w=800))
