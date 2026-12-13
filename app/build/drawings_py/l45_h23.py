"""Code-drawn diagrams for Science units: gut and bladder health L4, populations L4, fossils and extinction L4, everyday forces L4.
python3 app/build/drawings_py/l45_h23.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def germ(x, y, s=1, f='#7a4fb0'):
    b = ''.join(thin(x + math.cos(a) * 14 * s, y + math.sin(a) * 14 * s, x + math.cos(a) * 22 * s, y + math.sin(a) * 22 * s, INK, 3) for a in [k * math.pi / 4 for k in range(8)])
    return b + circ(x, y, 14 * s, f) + dot(x - 4 * s, y - 3 * s, 2.5 * s, '#fff') + dot(x + 5 * s, y + 3 * s, 2.5 * s, '#fff')
def bean(x, y, s=1, rot=0, f='#b5483a'):
    return g(f'<path class="o" d="M-18,-40 C20,-52 38,-20 28,10 C20,40 -10,52 -24,34 C-8,22 -8,6 -22,-8 C-30,-20 -26,-34 -18,-40Z" fill="{f}"/>', x, y, s, rot)
def torso(): return path('M250,80 Q400,40 550,80 L540,300 Q530,500 490,570 L310,570 Q270,500 260,300 Z', '#ffe3c4')
def bowl(cx, cy, w, f='#e9b872'): return path(f'M{cx-w},{cy} L{cx+w},{cy} Q{cx+w-14},{cy+w*.8} {cx},{cy+w*.8} Q{cx-w+14},{cy+w*.8} {cx-w},{cy}Z', f)

U1 = 'sci.body.gut-and-bladder-health.L4'
def gut_end(mass=False, stretch=False, shade=False, labels=()):
    b = tube('M400,100 L400,250', 64, '#f0b79a')
    b += path('M345,250 Q330,330 360,420 Q400,470 440,420 Q470,330 455,250Z', '#e89a86' if shade else '#f0b79a')
    b += path('M386,440 L386,520 L414,520 L414,440Z', '#f0b79a')
    b += el(400, 528, 16, 6, '#7a2f2f')
    if mass: b += el(400, 350, 36, 48, '#7a4a24') + el(400, 300, 20, 14, '#7a4a24')
    if stretch:
        for dx, dy, x2, y2 in ((-60, 0, -105, 0), (60, 0, 105, 0), (-50, -40, -90, -70), (50, -40, 90, -70)): b += arrow(400 + dx, 350 + dy, 400 + x2, 350 + y2)
    return b
put(U1, 'term.1', title('The end of the gut') + gut_end(True) + T(190, 150, 'large intestine', 's') + thin(270, 145, 360, 150) + T(590, 350, 'stool', 's') + thin(540, 345, 445, 350) + T(590, 545, 'anus: the opening', 's', 'start') + thin(560, 538, 425, 528))
put(U1, 'term.3', title('The end of the gut: side view') + gut_end() + T(190, 150, 'large intestine', 's') + thin(270, 145, 360, 150) + T(210, 350, 'rectum', 's') + thin(265, 345, 350, 350) + T(590, 545, 'anus: the opening', 's', 'start') + thin(560, 538, 425, 528))
put(U1, 'term.9', title('The rectum stretches') + gut_end(True, True, True) + T(190, 150, 'large intestine', 's') + thin(270, 145, 360, 150) + T(650, 330, 'rectum', 's') + T(650, 360, 'stretches', 's'))
put(U1, 'term.10', title('Kidneys, tubes and bladder') + torso() + bean(335, 215, 1, -10) + bean(465, 215, 1, 10).replace('scale(1)', 'scale(-1 1)') + tube('M345,255 Q360,350 385,420', 7, '#f6d44a') + tube('M455,255 Q440,350 415,420', 7, '#f6d44a')
    + path('M360,430 Q400,400 440,430 Q445,500 400,505 Q355,500 360,430Z', '#f6a66a') + T(150, 215, 'Kidney', 's') + thin(205, 212, 295, 215) + T(655, 215, 'Kidney', 's') + thin(595, 212, 505, 215) + T(655, 470, 'Bladder', 's') + thin(595, 468, 440, 465) + T(150, 330, 'thin tube', 's') + thin(205, 330, 355, 330))
put(U1, 'term.15', title('The liver, beside the stomach') + torso() + path('M270,190 Q330,150 420,200 Q400,280 330,290 Q280,280 270,190Z', '#a0522d') + path('M440,180 Q520,190 515,260 Q500,320 440,300 Q470,260 440,230Z', '#f08a9a')
    + T(150, 190, 'Liver', 's') + thin(205, 195, 290, 215) + T(650, 190, 'Stomach', 's') + thin(595, 195, 510, 230))
# carrot cells
def cells(cx, cy, r, n=3):
    b = ''; h = 30
    for row in range(-3, 4):
        for col in range(-3, 4):
            x = cx + col * h * 1.75 + (h * .87 if row % 2 else 0); y = cy + row * h * 1.5
            if math.hypot(x - cx, y - cy) < r - 28: b += poly([(x + h * math.sin(math.radians(60 * k)), y - h * math.cos(math.radians(60 * k))) for k in range(6)], '#f8b25a').replace('class="o"', 'class="o" style="stroke-width:7"')
    return b
put(U1, 'term.18', title('Cell walls keep a carrot firm') + g(path('M-120,0 L90,-40 Q128,-32 128,0 Q128,32 90,40Z', '#f28c28') + path('M128,-6 L170,-34 M128,0 L178,0 M128,6 L168,36', col=GREEN, w=8), 190, 390, 1, -28) + '<circle cx="570" cy="310" r="185" fill="#fff6e0" class="o"/>' + cells(570, 310, 185) + dashed([(300, 330), (385, 320)]) + T(570, 555, 'every cell has a firm wall', 's') + T(180, 540, 'carrot', 's'))
cal = ''.join(rect(110 + c * 85, 200 + r * 70, 80, 64, '#fff', 4) + (T(150 + c * 85, 245 + r * 70, '✓', 't') if (c + r * 7) % 3 != 1 else circ(150 + c * 85, 232 + r * 70, 20, '#ffd84a') + dot(143 + c * 85, 228 + r * 70, 2.5) + dot(157 + c * 85, 228 + r * 70, 2.5) + path(f'M{140+c*85},{238+r*70} Q{150+c*85},{248+r*70} {160+c*85},{238+r*70}', col=INK, w=3)) for r in range(3) for c in range(7))
put(U1, 'term.27', title('A gut diary') + rect(90, 100, 620, 400, '#fff', 14, 'stroke-width="5"') + rect(90, 100, 620, 70, '#e8593b', 14) + T(400, 150, 'This week', 't') + cal + T(400, 560, 'tick the days · a face for how you felt', 's'))

def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
# ---- gut part 2
put(U1, 'term.30', title('Germs along the bladder wall') + path('M400,110 Q640,130 640,330 Q640,500 400,520 Q160,500 160,330 Q160,130 400,110Z', '#f6a66a') + path('M400,150 Q600,165 600,330 Q600,470 400,485 Q200,470 200,330 Q200,165 400,150Z', '#ffe0c0')
    + ''.join(germ(400 + 200 * math.cos(math.radians(a)), 320 + 160 * math.sin(math.radians(a)) * 1.0, .8) for a in range(10, 360, 38)) + T(400, 330, 'urine', 's') + T(400, 580, 'tiny germs on the inside wall', 's'))
put(U1, 'term.31', title('A germ on a fingertip') + path('M110,330 L110,570 L250,570 L250,330 Q250,250 180,250 Q110,250 110,330Z', '#ffd0a8') + path('M140,320 Q180,290 220,320', col='#e0a880', w=3) + '<circle cx="540" cy="320" r="190" fill="#fff6e0" class="o"/>' + germ(540, 320, 4.2) + dashed([(250, 280), (360, 230)]) + dashed([(250, 340), (380, 400)]) + T(540, 560, 'magnified germ', 's') + T(180, 215, 'fingertip', 's'))
# toilet room
put(U1, 'term.36', title('A clean toilet room') + rect(40, 90, 720, 400, '#d8eef7', 4) + ground(490, '#b9c4cc')
    + path('M130,330 L130,300 L260,300 L260,360 Q260,430 190,450 L190,490 L140,490 L140,440 Q110,420 130,330Z', '#fff') + rect(120, 280, 150, 26, '#fff', 8) + rect(140, 180, 90, 100, '#fff', 8)
    + rect(470, 300, 210, 24, '#fff', 8) + path('M500,324 L500,470 L650,470 L650,324Z', '#e6edf2') + path('M540,300 L540,240 Q540,215 570,215 L610,215', col=STEEL, w=12) + rect(470, 330, 8, 1, '#fff')
    + rect(590, 245, 56, 44, '#f6a6c6', 6) + T(618, 275, 'soap', 's') + T(560, 540, 'basin with soap', 's') + T(190, 540, 'toilet', 's'))
put(U1, 'term.37', title('A big pipe under the street') + rect(-10, 160, 820, 40, '#555a66', 0) + ground(200, '#c9a06a') + '<ellipse class="o" cx="400" cy="400" rx="260" ry="110" fill="#c9ced8"/><ellipse cx="400" cy="425" rx="235" ry="80" fill="#8c6b4a"/>'
    + ''.join(thin(x, 160, x + 30, 160, '#fff6e0', 6) for x in range(40, 780, 110)) + rect(140, 90, 80, 70, '#f4b942', 4) + path('M130,90 L180,50 L230,90Z', '#e8593b') + rect(560, 100, 70, 60, '#7ab648', 4)
    + T(400, 345, 'sewer pipe', 's') + T(400, 440, 'wastewater flows through', 's') + T(400, 560, 'street above · pipe below the ground', 's'))
def seedling(cx, cy, s=1):
    return g(path('M0,0 L0,-120', col='#4a8a35', w=10) + el(-30, -125, 40, 18, GREEN, -25) + el(30, -138, 40, 18, GREEN, 25), cx, cy, s)
put(U1, 'term.39', title('Roots take in nutrients') + ground(300, '#9c6a3c') + seedling(400, 300, 1.4) + path('M400,300 Q380,380 340,430 M400,300 Q420,390 460,440 M400,300 L400,430 M380,360 Q330,370 290,360 M420,370 Q470,380 520,370', col='#f4efe0', w=6)
    + ''.join(arrow(x, y, x2, y2) for x, y, x2, y2 in ((200, 450, 300, 400), (210, 330, 310, 355), (600, 450, 500, 410), (600, 340, 510, 365))) + ''.join(dot(x, y, 7, '#f4b942') for x, y in ((190, 455), (200, 335), (610, 455), (610, 345))) + T(400, 560, 'nutrients go in through the roots', 's'))
put(U1, 'term.41', title('Germs beside a drink') + path('M370,170 L430,170 L430,230 Q470,260 470,330 L470,520 Q470,550 440,550 L360,550 Q330,550 330,520 L330,330 Q330,260 370,230Z', '#bfe3f5') + path('M335,380 L465,380 L465,520 Q465,545 440,545 L360,545 Q335,545 335,520Z', '#4aa3df') + rect(365, 140, 70, 36, '#e8593b', 6)
    + ''.join(germ(x, y, .9, '#7a4fb0') for x, y in ((590, 300), (640, 400), (580, 470), (680, 280))) + ''.join(germ(x, y, .9, '#7a4fb0') for x, y in ((170, 340), (210, 440), (150, 480))) + T(400, 590, 'tiny bacteria are everywhere', 's'))
def bowl_food(cx, cy, f, w=100):
    return bowl(cx, cy, w, '#e9b872') + path(f'M{cx-w+12},{cy} Q{cx},{cy-w*.55} {cx+w-12},{cy}Z', f)
put(U1, 'term.43', title('Dal, egg and milk') + bowl_food(190, 340, '#e8a317') + T(190, 470, 'dal', 's') + el(400, 400, 36, 48, '#fffdf5') + circ(400, 410, 17, '#f6c744') + T(400, 490, 'egg', 's')
    + path('M580,230 L720,230 L705,450 Q702,470 680,470 L620,470 Q598,470 595,450Z', '#fff') + rect(584, 235, 132, 8, '#e0e8ee', 2) + path('M598,290 L702,290 L695,448 Q692,462 676,462 L624,462 Q608,462 605,448Z', '#f4f4ee') + T(650, 515, 'milk', 's'))
put(U1, 'term.44', title('Rice breaks into sugar') + bowl_food(180, 330, '#fffdf5') + ''.join(dot(x, 275 + (x % 3) * 6, 5, '#e0d9c0') for x in range(130, 240, 14)) + T(180, 460, 'rice', 's') + arrow(300, 340, 420, 340) + T(360, 310, 'digesting', 's')
    + ''.join(rect(480 + (i % 3) * 60, 280 + (i // 3) * 60, 44, 44, '#fff', 6) + thin(488 + (i % 3) * 60, 292 + (i // 3) * 60, 512 + (i % 3) * 60, 292 + (i // 3) * 60, '#cfe6f2', 3) for i in range(6)) + T(570, 460, 'sugar', 's'))
put(U1, 'term.45', title('Food becomes tiny pieces') + circ(110, 300, 62, '#e9b872') + T(110, 306, 'mouthful', 's') + tube('M200,300 Q300,300 360,230 Q440,150 500,260 Q560,370 620,300 Q680,240 740,330', 46, '#f0b79a')
    + ''.join(dot(260 + i * 14, 300 - i * 4, 11 - i * .8, '#a9794a') for i in range(3)) + ''.join(dot(420 + i * 22, 190 + (i % 2) * 14, 5, '#a9794a') for i in range(4)) + ''.join(dot(540 + i * 16, 300 + (i % 3) * 6, 3, '#a9794a') for i in range(8)) + T(400, 500, 'bigger pieces, then smaller, then tiny dots', 's'))
put(U1, 'term.48', title('Wash before you go home') + rect(60, 100, 240, 420, '#a9794a', 6) + rect(85, 125, 190, 395, '#e8d9b0', 4) + ground(520, '#c9b17a') + path('M520,330 L690,330 L670,510 L540,510Z', '#4aa3df') + el(605, 330, 85, 16, '#bfe3f5') + path('M520,330 Q605,230 690,330', col=INK, w=5)
    + path('M410,470 L460,470 L455,510 L415,510Z', '#e8593b') + path('M460,480 Q490,480 480,500', col=INK, w=5) + rect(380, 495, 56, 26, '#f6a6c6', 8) + T(605, 560, 'bucket', 's') + T(430, 560, 'mug · soap', 's') + T(180, 80, 'door', 's'))
# large intestine
def li(cols):
    segs = ['M300,470 L300,170', 'M300,170 L500,170', 'M500,170 L500,470']
    return ''.join(tube(d, 64, c) for d, c in zip(segs, cols))
put(U1, 'expl.1', title('The large intestine frames the belly') + li(['#c9a46a', '#a9794a', '#7a4a24']) + ''.join(drop(x, y, .7) for x, y in ((255, 250), (255, 330), (255, 410))) + ''.join(arrow(x - 35, y, x - 80, y) for x, y in ((255, 250), (255, 330), (255, 410)))
    + T(130, 300, 'water drains', 's', 'start').replace('x="130"', 'x="40"') + T(300, 530, 'watery at the start', 's') + T(500, 530, 'firmer at the end', 's') + T(400, 120, 'goes round the small intestine', 's'))
put(U1, 'expl.5', title('Strain, or slide?') + path('M120,200 Q260,150 340,260 Q380,320 340,420 Q260,520 120,430 Q80,320 120,200Z', '#e89a86') + path('M150,240 Q250,210 295,280 Q320,330 295,390 Q250,450 150,405 Q120,320 150,240Z', '#f6c9b8') + el(215, 325, 38, 28, '#4a2a10')
    + path('M470,180 Q640,130 720,250 Q760,330 720,440 Q640,540 470,450 Q430,320 470,180Z', '#f0b79a') + path('M490,215 Q630,175 690,270 Q725,330 690,415 Q630,495 490,430 Q465,320 490,215Z', '#fdf0e6') + el(595, 322, 100, 82, '#f7e8c8')
    + ''.join(thin(x1, y1, x2, y2, '#c24a3a', 5) for x1, y1, x2, y2 in ((110, 250, 140, 262), (100, 330, 135, 330), (115, 410, 145, 395)))
    + T(215, 510, 'small, hard lump', 's') + T(215, 545, 'wall squeezes tight', 's') + T(595, 540, 'big, soft mass', 's') + T(595, 575, 'wall pushes it easily', 's'))
def bladder(cx, cy, w, h, urine, f='#f6a66a'):
    return (path(f'M{cx},{cy-h} Q{cx+w},{cy-h*.6} {cx+w*.9},{cy+h*.2} Q{cx+w*.6},{cy+h} {cx},{cy+h} Q{cx-w*.6},{cy+h} {cx-w*.9},{cy+h*.2} Q{cx-w},{cy-h*.6} {cx},{cy-h}Z', f)) + (path(f'M{cx-w*.7},{cy+h-urine} Q{cx},{cy+h-urine-12} {cx+w*.7},{cy+h-urine} Q{cx+w*.6},{cy+h-6} {cx},{cy+h-6} Q{cx-w*.6},{cy+h-6} {cx-w*.7},{cy+h-urine}Z', '#ffe680') if urine else '')
put(U1, 'expl.13', title('Bacteria: washed out, or growing') + bladder(200, 280, 100, 100, 70) + ''.join(germ(x, y, .55) for x, y in ((180, 355), (225, 345))) + path('M200,390 L200,470', col='#a0522d', w=14) + arrow(250, 420, 250, 510) + T(200, 570, 'strong stream washes them out', 's')
    + bladder(600, 280, 100, 100, 70) + ''.join(germ(x, y, .55) for x, y in ((565, 355), (610, 350), (580, 330), (635, 338), (595, 372), (550, 330), (625, 365))) + path('M600,390 L600,470', col='#a0522d', w=14) + T(600, 570, 'still urine: they multiply', 's') + dashed([(400, 160), (400, 520)], GREY))
def bz(y2, t):
    c = 2 * y2 - 330; x = (1 - t) ** 2 * 145 + 2 * t * (1 - t) * 400 + t * t * 655; y = (1 - t) ** 2 * 330 + 2 * t * (1 - t) * c + t * t * 330
    return x, y
put(U1, 'expl.15', title('Five routes from stool to mouth') + circ(90, 330, 55, '#8a5a2b') + T(90, 336, 'stool', 's') + circ(710, 330, 55, '#f08a9a') + T(710, 336, 'mouth', 's')
    + ''.join(path(f'M145,330 Q400,{2*y2-330} 655,330', col=INK, w=4) + rect(335, y2 - 16, 130, 32, '#fff', 8) + T(400, y2 + 7, lab, 's') for y2, lab in ((150, 'fingers'), (215, 'flies'), (330, 'fields'), (445, 'fluids'), (510, 'food')))
    + rect(160, 300, 14, 60, '#e8593b', 3) + T(90, 440, 'toilet blocks', 's') + T(90, 466, 'the start', 's')
    + g(rect(-9, -26, 18, 52, '#7ab648', 4), bz(150, .22)[0], bz(150, .22)[1], 1, 30) + T(250, 100, 'soap blocks fingers', 's'))
# ---- populations
U2 = 'sci.ecology.populations.L4'
def rabbit(x, y, s=1, col='#b9a58a', flip=False, kind='rabbit', sick=False):
    ear = 34 if kind == 'rabbit' else 46; lg = 0 if kind == 'rabbit' else 14
    b = el(-18, 8, 38, 33 - lg / 3, col) + el(10, 4, 50, 30 - lg / 4, col) + circ(-58, 6, 12, '#fff6e8') + el(40, 40 + lg, 12, 8, col) + el(-30, 38 + lg, 26, 9, col)
    b += circ(58, -16, 25, col)
    if sick: b += el(50, -50, 9, ear * .8, col, 55) + el(70, -48, 9, ear * .8, col, 75)
    else: b += el(52, -56, 9, ear, col, 8) + el(70, -52, 9, ear * .9, col, 24) + el(53, -56, 4, ear * .7, '#f4a6b8', 8)
    b += dot(66, -22, 4) + el(82, -14, 5, 4, '#e88') 
    if sick: b += ''.join(circ(cx, cy, 5, '#c0392b') for cx, cy in ((-10, 0), (15, 10), (-30, 15)))
    return g(b, x, y, s * (-1 if flip else 1)) if not flip else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def grass(y, x0=-10, x1=810, step=22, f=GREEN):
    return ''.join(f'<path d="M{x},{y} L{x+4},{y-16} L{x+9},{y}Z M{x+8},{y} L{x+14},{y-22} L{x+18},{y}Z" fill="{f}" stroke="{INK}" stroke-width="2"/>' for x in range(x0, x1, step))
def hill(y, f=GREEN): return f'<path class="o" d="M-10,{y} Q200,{y-50} 400,{y-10} Q600,{y+30} 810,{y-30} L810,620 L-10,620Z" fill="{f}"/>'
def crow(x, y, s=1, flip=False):
    b = el(0, 0, 40, 22, '#2a2d3a', -8) + circ(36, -22, 16, '#2a2d3a') + poly([(48, -26), (72, -18), (48, -14)], '#6a6f7d') + poly([(-34, -6), (-78, 6), (-70, -10), (-34, -14)], '#2a2d3a') + thin(-5, 20, -5, 42, INK, 4) + thin(10, 20, 14, 42, INK, 4) + dot(41, -26, 3, '#fff')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def house(x, y, w, h, wall, roof):
    return rect(x, y, w, h, wall, 3) + poly([(x - 10, y), (x + w / 2, y - 50), (x + w + 10, y)], roof) + rect(x + w / 2 - 14, y + h - 44, 28, 44, '#8b5a2b', 3)
put(U2, 'term.0', title('House crows on a roof') + ground(430, '#9aa0aa').replace('x="-10"', 'x="-10"') + poly([(100, 250), (400, 150), (700, 250)], '#c0583b') + rect(130, 250, 540, 180, '#f0d9a8', 3) + rect(330, 330, 60, 100, '#8b5a2b', 3) + rect(190, 290, 70, 60, '#bfe3f5', 3) + rect(520, 290, 70, 60, '#bfe3f5', 3)
    + crow(260, 205, .7, True) + crow(400, 150 - 12, .7) + crow(540, 200, .7, True) + crow(470, 170, .55) + T(400, 520, 'crows live close to people', 's'))
put(U2, 'term.1', title('Rabbit and hare') + hill(420) + rabbit(210, 390, 1.3, '#b9a58a') + rabbit(590, 380, 1.3, '#c49a6c', kind='hare') + T(210, 520, 'rabbit: shorter ears', 's') + T(590, 520, 'hare: longer ears and legs', 's'))
put(U2, 'term.5', title('A nest of five kits') + path('M130,330 Q400,200 670,330 Q680,470 400,500 Q120,470 130,330Z', '#e8dcc4', extra='') + ''.join(el(250 + i * 75, 380 + (i % 2) * 25 - (i == 2) * 15, 34, 24, '#f4a6b8', (i - 2) * 12) + dot(240 + i * 75, 372 + (i % 2) * 25, 2.5) for i in range(5)) + T(400, 560, 'tiny kits in a nest of soft fur', 's'))
put(U2, 'term.6', title('A rabbit in a field') + hill(440) + grass(440) + rabbit(400, 400, 1.7, '#b08c60') + T(400, 570, 'a doe: a mother rabbit', 's'))
def pair(x, y, s=1): return circ(x - 14 * s, y, 11 * s, '#b08c60') + circ(x + 14 * s, y, 11 * s, '#b08c60')
tre = ''; lv = [(1, 400)]; 
for lvl, n in enumerate((1, 2, 4, 8)):
    for i in range(n):
        x = 400 + (i - (n - 1) / 2) * (700 / n if n > 1 else 0) * (1 if n > 1 else 1); y = 130 + lvl * 120
        tre += pair(x, y, .9 if n < 8 else .62)
        if lvl < 3:
            n2 = n * 2
            for j in (0, 1):
                x2 = 400 + (2 * i + j - (n2 - 1) / 2) * (700 / n2); tre = thin(x, y + 14, x2, y + 106, INK, 3) + tre
put(U2, 'term.8', title('Pairs make more pairs') + tre + T(400, 590, '1 pair → 2 → 4 → 8 pairs', 's'))
put(U2, 'term.9', title('Rabbits arrive by ship') + rect(-10, 380, 820, 240, '#4aa3df', 0) + path('M90,330 L560,330 L520,420 Q500,450 460,450 L170,450 Q130,440 110,400Z', '#8b5a2b') + rect(300, 210, 20, 120, '#c9b17a', 2) + rect(180, 255, 90, 75, '#c9a06a', 3) + rect(300, 255, 90, 75, '#c9a06a', 3) + ground(470, '#e8d08a').replace('x="-10"', 'x="560"').replace('width="820"', 'width="260"') + rabbit(680, 460, .5, '#b08c60') + rabbit(740, 480, .4, '#b08c60', flip=True) + T(230, 300, 'crates', 's') + T(400, 560, 'unloading rabbits on a beach', 's'))
fox = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 50, 26, '#e8743b') + circ(52, -18, 22, '#e8743b') + poly([(44, -36), (50, -62), (60, -36)], '#e8743b') + poly([(60, -36), (72, -58), (74, -30)], '#e8743b') + poly([(62, -14), (92, -8), (62, -4)], '#f4e8d8') + el(-70, 6, 36, 14, '#e8743b', -15) + el(-100, 14, 12, 8, '#fff', -15) + thin(-20, 22, -20, 50, INK, 5) + thin(30, 22, 30, 50, INK, 5) + dot(58, -22, 3) + '</g>'
put(U2, 'term.11', title('A rabbit in snow, a fox far off') + ground(380, '#f4f8fb') + ''.join(circ(x, y, 3, '#fff') for x, y in ((100, 120), (300, 90), (500, 150), (700, 100), (200, 250))) + rabbit(250, 400, 1.3, '#f2f2f2') + fox(640, 300, .5) + T(250, 510, 'rabbit', 's') + T(640, 420, 'fox, far away', 's'))
put(U2, 'term.12', title('Free to run') + hill(430) + grass(440) + rabbit(400, 380, 1.4, '#b08c60') + ''.join(thin(80 - i * 20, 340 + i * 12, 130 - i * 20, 340 + i * 12, GREY, 5) for i in range(3)) + T(400, 570, 'a wide field, no hunter in sight', 's'))
def sheep(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + thin(-25, 20, -25, 48, INK, 6) + thin(25, 20, 25, 48, INK, 6) + ''.join(circ(cx, cy, 24, '#f4f0e6') for cx, cy in ((-30, 0), (0, -8), (30, 0), (-12, 14), (16, 14))) + el(52, -4, 16, 18, '#4a4038') + dot(56, -8, 2.5, '#fff') + '</g>'
put(U2, 'term.13', title('Sheep on a green slope') + hill(380) + sheep(200, 400, 1.5) + sheep(420, 440, 1.2) + sheep(620, 380, 1.3) + sheep(330, 330, .7) + T(400, 580, 'sheep graze on grass', 's'))
put(U2, 'term.14', title('Inside a warren') + rect(-10, 200, 820, 420, '#9c6a3c', 0) + rect(-10, 120, 820, 90, GREEN, 0) + grass(210) + ''.join(rect(x, y, w, h, '#4a3220', 24) for x, y, w, h in ((120, 330, 160, 90), (340, 410, 160, 100), (540, 300, 170, 90), (380, 250, 90, 70)))
    + tube('M200,375 L420,455 L620,345 L425,285 L425,200', 34, '#4a3220') + rabbit(200, 395, .45, '#b08c60') + rabbit(430, 480, .4, '#b08c60', flip=True) + rabbit(620, 365, .4, '#b08c60') + T(400, 575, 'tunnels and small rooms', 's') + T(425, 175, 'entrance', 's'))
put(U2, 'term.16', title('A dry, cracked field') + rect(-10, 90, 820, 530, '#c9a06a', 0) + ''.join(path(d, col='#6a4a2a', w=5) for d in ('M0,200 L180,260 L260,340 L420,330 L540,420 L800,400', 'M180,260 L120,400 L200,520 L170,600', 'M420,330 L430,200 L560,150 L760,170', 'M260,340 L270,470 L380,560', 'M540,420 L610,520 L800,560', 'M560,150 L600,90')) + ''.join(thin(x, y, x + 6, y - 20, '#a68a3a', 4) for x, y in ((90, 330), (330, 250), (620, 300), (700, 470), (300, 540), (480, 500))) + T(400, 580, 'no rain: brown grass', 's'))
put(U2, 'term.17', title('Soil washing off a bare slope') + poly([(-10, 150), (810, 420), (810, 620), (-10, 620)], '#b07a48') + path('M330,300 Q420,340 480,420 Q520,480 640,500', col='#8a4a28', w=26) + ''.join(arrow(300 + i * 60, 290 + i * 38, 340 + i * 60, 308 + i * 38) for i in range(0)) + arrow(400, 320, 470, 400) + arrow(520, 450, 620, 490) + ''.join(el(x, y, 10, 6, '#7a5a3a', -20) for x, y in ((160, 260), (260, 330), (200, 420), (90, 360))) + T(250, 540, 'bare slope: no roots', 's') + T(570, 410, 'soil washes away', 's'))
def virus(x, y, s=1): return ''.join(thin(x + math.cos(a) * 13 * s, y + math.sin(a) * 13 * s, x + math.cos(a) * 24 * s, y + math.sin(a) * 24 * s, '#c0392b', 3) + dot(x + math.cos(a) * 25 * s, y + math.sin(a) * 25 * s, 3 * s, '#c0392b') for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, 13 * s, '#e8593b')
put(U2, 'term.19', title('A rabbit with a virus') + hill(450) + rabbit(250, 400, 1.6, '#b08c60') + '<circle cx="610" cy="300" r="150" fill="#fff6e0" class="o"/>' + virus(610, 300, 4.2) + dashed([(330, 330), (480, 300)]) + T(610, 500, 'virus, magnified', 's'))
put(U2, 'term.21', title('Healthy and sick') + hill(450) + rabbit(210, 400, 1.3, '#b08c60') + rabbit(580, 410, 1.3, '#a8a8a0', flip=True, sick=True) + T(210, 530, 'healthy', 's') + T(580, 530, 'sick', 's'))
tubes = ''.join(path(f'M{x-22},150 L{x-22},400 Q{x-22},430 {x},430 Q{x+22},430 {x+22},400 L{x+22},150Z', '#eaf6fb') + path(f'M{x-22},{150+gap} L{x-22},400 Q{x-22},430 {x},430 Q{x+22},430 {x+22},400 L{x+22},{150+gap}Z', c) for x, c, gap in ((150, '#fff3b0', 120), (275, '#fbd36a', 100), (400, '#f6a64a', 90), (525, '#e8743b', 80), (650, '#a83a2a', 70)))
put(U2, 'term.22', title('Five test tubes') + tubes + rect(90, 330, 620, 24, '#a9794a', 6) + T(400, 520, 'each tube a different shade', 's'))
put(U2, 'term.23', title('One rabbit, little grass') + ground(420, '#c9b17a') + path('M280,420 Q300,380 400,375 Q500,380 520,420Z', GREEN) + grass(420, 290, 520, 16) + rabbit(400, 380, 1.1, '#b08c60') + circ(670, 150, 60, '#e8593b') + T(670, 175, '!', 't').replace('class="t"', 'class="t" style="font-size:80px;fill:#fff;stroke:none"') + T(400, 540, 'a tiny patch of grass', 's'))
def locust(x, y, s=1, flip=False):
    b = el(0, 0, 36, 10, '#c9b02a') + circ(40, -6, 10, '#c9b02a') + thin(-20, 6, -40, 28, INK, 3) + thin(10, 6, 20, 24, INK, 3) + el(0, -8, 34, 7, '#e8c64a', -8)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
put(U2, 'term.28', title('A cloud of locusts') + rect(-10, 90, 820, 280, '#6a7280', 0) + ''.join(locust(60 + (i * 97) % 700, 130 + (i * 53) % 220, .8 + (i % 3) * .2, i % 2 == 0) for i in range(30)) + ground(470, '#8bbf5a') + ''.join(thin(x, 470, x, 430, '#3f7d35', 5) for x in range(20, 800, 30)) + T(400, 570, 'the field is under the swarm', 's'))
put(U2, 'term.29', title('One locust on a leaf') + path('M60,430 Q300,260 740,330 Q500,470 60,430Z', GREEN) + path('M60,430 Q400,380 740,330', col='#2f6a2a', w=4) + locust(400, 340, 2.8) + T(400, 540, 'a single locust', 's'))
put(U2, 'term.32', title('Ups and downs that never repeat') + thin(120, 480, 720, 480, INK, 5) + thin(120, 480, 120, 110, INK, 5) + '<polyline points="120,430 170,300 215,400 270,200 330,380 380,250 440,430 490,170 550,350 600,300 660,420 710,240" fill="none" stroke="#e8593b" stroke-width="7" stroke-linejoin="round"/>' + T(420, 540, 'time', 's') + T(120, 100, 'number of animals', 's', 'start'))
put(U2, 'term.33', title('Counting a sample') + bowl(230, 280, 150, '#e9b872') + ''.join(circ(150 + (i * 37) % 160, 300 + (i * 23) % 60, 9, '#8a4a28') for i in range(14)) + ''.join(circ(150 + (i * 37) % 160, 230 + (i * 19) % 20, 9, '#8a4a28') for i in range(0)) + path('M560,330 L700,330 Q700,420 630,420 Q560,420 560,330Z', '#fff') + ''.join(circ(590 + i * 26, 395 + (i % 2) * 6, 8, '#8a4a28') for i in range(4)) + arrow(420, 300, 540, 350) + T(230, 480, 'whole bowl', 's') + T(630, 480, 'small sample dish', 's'))
put(U2, 'term.34', title('A steep fall') + thin(120, 480, 720, 480, INK, 5) + thin(120, 480, 120, 110, INK, 5) + path('M120,150 Q200,170 280,260 Q360,420 460,455 Q600,475 720,478', col='#e8593b', w=8) + T(420, 540, 'time', 's') + T(120, 100, 'number of animals', 's', 'start'))
put(U2, 'term.20', title('A beetle on a weed') + path('M80,470 Q300,170 720,260 Q520,520 80,470Z', GREEN) + path('M80,470 Q400,360 720,260', col='#2f6a2a', w=4) + path('M300,300 L360,370 M450,300 L500,360', col='#2f6a2a', w=3) + g(el(0, 0, 44, 30, '#4a2a2a') + thin(0, -30, 0, 30, '#f4efe0', 4) + circ(46, -4, 16, '#2a1a1a') + thin(58, -14, 78, -34, INK, 3), 400, 330, 1.4, -10) + T(400, 540, 'a small beetle eats the weed', 's'))
# ---- expl
put(U2, 'expl.1', title('What fills and empties a population') + rect(260, 250, 280, 260, '#bfe3f5', 14) + rect(262, 340, 276, 168, '#4aa3df', 12) + T(400, 430, 'population', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
    + path('M330,120 L330,170 Q330,200 340,200 L340,250', col=STEEL, w=14) + path('M470,120 L470,170 Q470,200 460,200 L460,250', col=STEEL, w=14) + drop(340, 290, .6) + drop(460, 290, .6)
    + T(330, 100, 'births', 's') + T(470, 100, 'arrivals', 's') + circ(260, 440, 13, '#fff6e0') + circ(540, 440, 13, '#fff6e0') + arrow(240, 440, 170, 440) + arrow(560, 440, 630, 440) + drop(215, 480, .5) + drop(585, 480, .5)
    + T(130, 420, 'deaths', 's') + T(670, 420, 'departures', 's'))
# ---- populations: explain pictures
def axes(x0, y0, x1, y1): return thin(x0, y0, x1, y0, INK, 5) + thin(x0, y0, x0, y1, INK, 5)
AUS = [(10, 30), (28, 22), (36, 10), (44, 2), (48, 12), (58, 28), (70, 22), (76, 6), (82, 0), (86, 30), (98, 50), (100, 62), (92, 85), (78, 95), (70, 100), (60, 92), (48, 88), (38, 92), (25, 85), (8, 80), (2, 62), (0, 45)]
def aus_map(x, y, i, rx, ry, w=2.0):
    pts = ' '.join(f'{px * w:.0f},{py * w:.0f}' for px, py in AUS)
    return (f'<g transform="translate({x} {y})"><defs><clipPath id="cp{i}"><polygon points="{pts}"/></clipPath></defs><polygon points="{pts}" fill="#f4e4b0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="{85 * w:.0f}" cy="{92 * w:.0f}" rx="{rx * w:.0f}" ry="{ry * w:.0f}" fill="#a0522d" clip-path="url(#cp{i})"/><polygon points="{pts}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>')
put(U2, 'expl.5', title('Rabbits spread across Australia') + ''.join(aus_map(100 + (i % 2) * 400, 70 + (i // 2) * 250, i, rx, ry) + T(200 + (i % 2) * 400, 70 + (i // 2) * 250 + 225, yr, 't') for i, (yr, rx, ry) in enumerate(((1860, 14, 12), (1880, 45, 35), (1900, 80, 55), (1920, 125, 72)))) + T(400, 590, 'brown: where rabbits live', 's'))
post = lambda x, y, h, w: rect(x - w / 2, y - h, w, h, '#a9794a', 1)
fence = ''
for i in range(9):
    t = i / 8.0; y = 560 - (560 - 250) * (1 - (1 - t) ** 2) ; sc_ = 1 - .82 * (1 - (1 - t) ** 2)
    x = 80 + (400 - 80) * (1 - (1 - t) ** 2) * 0 + 0
for k in range(10):
    t = k / 9.0; yy = 560 - 310 * (1 - (1 - t) ** 1.8); h = 190 * (yy - 250) / 310 + 8; x = 120 + (400 - 120) * (1 - (yy - 250) / 310)
    fence += post(x, yy, h, max(4, h * .08))
fence_wire = ''.join(thin(120 + (400 - 120) * f, 560 - 310 * f - 190 * (1 - f) * g_, 400, 250 - 8, INK, 2) for f, g_ in ((0, .8), (0, .5), (0, .2)))
put(U2, 'expl.10', title('Both fell over the years') + axes(60, 460, 370, 130) + axes(450, 460, 760, 130) + path('M60,170 Q150,200 220,330 Q300,430 370,450', col=RED, w=8) + path('M450,170 Q540,200 610,330 Q690,430 760,450', col=BLUE, w=8)
    + T(215, 100, 'how deadly the virus is', 's') + T(605, 100, 'how many tested rabbits die', 's') + T(215, 510, 'years', 's') + T(605, 510, 'years', 's'))
def mosq(x, y, s=1): return el(x, y, 11 * s, 4 * s, '#555a66') + thin(x - 3 * s, y - 2, x - 12 * s, y - 14 * s, INK, 2) + thin(x + 3 * s, y - 2, x + 12 * s, y - 14 * s, INK, 2) + thin(x + 10 * s, y, x + 20 * s, y + 4 * s, INK, 2)
put(U2, 'expl.11', title('Fierce, middle, mild') + ''.join(rabbit(x, 440, .75, c, sick=sk) + T(x, 520, lab, 's') + ''.join(mosq(x - 60 + (j % 3) * 50, 290 + (j // 3) * 36) for j in range(n)) + T(x, 250, cnt, 's') for x, c, sk, lab, n, cnt in ((150, '#a8a8a0', True, 'fierce', 2, 'few carry it on'), (400, '#a8a8a0', True, 'middle', 6, 'many carry it on'), (650, '#b08c60', False, 'mild', 2, 'few carry it on')))
    + T(400, 575, 'mosquitoes carry the virus onward', 's'))
put(U2, 'expl.12', title('Rabbits in Australia since 1859') + axes(80, 480, 740, 110) + path('M90,470 Q200,430 260,300 Q330,160 440,110', col=RED, w=7) + path('M440,110 L450,400 Q500,360 560,260 L610,230 L620,430 L650,370 L670,420 L690,360 L720,390', col=RED, w=7)
    + ''.join(T(x, 520, s_, 's') for x, s_ in ((100, '1859'), (445, '1950'), (615, '1995'), (715, 'today'))) + T(445, 90, 'cliff', 's') + T(560, 190, 'slow climb', 's') + T(640, 460, 'cliff', 's') + T(130, 140, 'number of rabbits', 's', 'start'))
def curvebox(x0, y0, pts, col): return axes(x0, y0 + 160, x0 + 220, y0) + f'<polyline points="{" ".join(f"{x0 + a:.0f},{y0 + 160 - b:.0f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
lev = [(i * 4, 130 / (1 + math.exp(-(i - 20) / 5))) for i in range(0, 51)]
zig = [(i * 4, 85 + 55 * math.sin(i / 2.6)) for i in range(0, 51)]
chaos = [(i * 9, v) for i, v in enumerate((60, 110, 40, 130, 70, 20, 120, 50, 135, 30, 100, 140, 25, 95, 60, 125, 15, 80, 135, 45, 110, 70, 30, 120, 55, 140, 35, 90, 125, 20, 100, 60, 130, 45, 115, 25, 85, 135, 50, 105, 30, 120, 75, 140, 40, 95, 20, 130, 65, 110, 55)[:25])]
put(U2, 'expl.21', title('One rule, three behaviours') + curvebox(40, 150, lev, GREEN) + curvebox(300, 150, zig, BLUE) + curvebox(550, 150, chaos, RED) + T(150, 380, 'levels off', 's') + T(410, 380, 'zigzags evenly', 's') + T(660, 380, 'jumps about', 's') + T(400, 480, 'the same rule, a different setting', 's'))
# ---- fossils
U3 = 'sci.evolution.fossils-and-extinction.L4'
ROCK, ROCK2 = '#c9c1b0', '#a89f8c'
def spiral(cx, cy, r, col, ribs=True, turns=3.2, w=None):
    pts = [(cx + (r * t / turns) * math.cos(t * 2 * math.pi), cy + (r * t / turns) * math.sin(t * 2 * math.pi)) for t in [i * .04 for i in range(int(turns / .04) + 1)]]
    wd = w or max(6, r / turns * .75 - 7)
    b = f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="{wd + 7:.0f}" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{wd:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    if ribs:
        for i in range(10, len(pts) - 1, 3):
            t = i * .04; x, y = pts[i]; a = t * 2 * math.pi + math.pi / 2
            b += thin(x - math.cos(a) * wd * .5, y - math.sin(a) * wd * .5, x + math.cos(a) * wd * .5, y + math.sin(a) * wd * .5, INK, 2)
    return b
def slab(x, y, w, h, f=ROCK): return rect(x, y, w, h, f, 22)
def foot3(x, y, s=1, col=ROCK2, rot=0): return g(''.join(tube(f'M0,0 L{dx},{dy}', 14, col) for dx, dy in ((0, -48), (-36, -30), (36, -30))) + circ(0, 4, 12, col), x, y, s, rot)
put(U3, 'term.0', title('A stone shell in pale rock') + slab(100, 110, 600, 390, '#e6dfcd') + spiral(400, 300, 130, '#b8ae98', True, 3) + T(400, 550, 'a fossil: the shell turned to stone', 's'))
put(U3, 'term.3', title('Footprints in rock') + slab(60, 130, 680, 360) + ''.join(foot3(150 + i * 105, 340 + (i % 2) * -70 + 30, .9, '#8e8572', 90) for i in range(6)) + T(400, 550, 'a trail of three-toed prints', 's'))
put(U3, 'term.4', title('A white crust inside a kettle') + path('M150,470 L170,230 Q170,200 200,200 L420,200 Q450,200 450,230 L470,470Z', STEEL) + path('M450,260 L560,170 L580,200 L470,300', STEEL) + path('M170,240 Q110,300 170,400', col=INK, w=14) + rect(190, 230, 250, 220, '#e9f1f5', 4) + path('M190,450 L190,415 Q215,395 240,418 Q270,400 300,420 Q330,398 365,418 Q400,400 440,415 L440,450Z', '#fff') + T(600, 330, 'steel kettle', 's') + T(320, 540, 'white crust on the inside', 's') + thin(320, 515, 320, 440, INK, 3))
def cube(x, y, s, f='#fff'): return poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], f) + poly([(x, y), (x + s * .35, y - s * .3), (x + s * 1.35, y - s * .3), (x + s, y)], '#e8eef2') + poly([(x + s, y), (x + s * 1.35, y - s * .3), (x + s * 1.35, y + s * .7), (x + s, y + s)], '#c9d6df')
put(U3, 'term.5', title('Salt grains are tiny cubes') + '<circle cx="400" cy="310" r="220" fill="#d8eef7" class="o"/>' + ''.join(cube(x, y, s) for x, y, s in ((260, 230, 70), (390, 200, 80), (480, 320, 60), (300, 340, 85), (420, 380, 60), (330, 180, 40))) + T(400, 580, 'seen through a magnifier', 's'))
put(U3, 'term.6', title('Sugar dissolving in tea') + path('M230,280 L570,280 L540,470 Q535,500 500,500 L300,500 Q265,500 260,470Z', '#fff') + path('M240,320 L560,320 L535,468 Q530,490 500,490 L300,490 Q270,490 265,468Z', '#c9753a') + path('M570,300 Q660,300 650,380 Q640,440 545,430', col=INK, w=14) + g(path('M0,0 L150,-120', col=STEEL, w=14) + el(160, -130, 30, 16, STEEL, -40), 330, 330, 1, 0) + ''.join(dot(x, y, 4, '#fff6e0') for x, y in ((300, 380), (360, 420), (430, 380), (470, 430), (400, 440))) + path('M330,360 Q400,330 480,370', col='#fff6e0', w=5, extra='marker-end="url(#a)"') + T(400, 560, 'the sugar disappears into the tea', 's'))
put(U3, 'term.7', title('A tree turned to stone') + path('M120,200 L120,420 L560,420 L560,200Z', '#9f9788') + el(560, 310, 90, 110, '#b3ab9a') + ''.join(el(560, 310, 90 - k * 13, 110 - k * 16, '#b3ab9a' if k % 2 else '#8e8572') for k in range(1, 6)) + el(120, 310, 90, 110, '#9f9788').replace('class="o"', 'class="o" style="stroke:none"') + path('M120,200 L560,200', col=INK, w=5) + path('M120,420 L560,420', col=INK, w=5) + T(600, 500, 'growth rings in stone', 's', 'middle') + thin(600, 470, 570, 400, INK, 3) + T(300, 310, 'stone log', 's'))
put(U3, 'term.8', title('Mud settles at the bottom') + rect(200, 110, 400, 400, '#d8eef7', 10) + rect(204, 400, 392, 106, '#8b6a45', 6) + ''.join(dot(240 + (i * 53) % 330, 160 + (i * 41) % 200, 4, '#a9794a') for i in range(14)) + T(400, 460, 'mud layer', 's') + T(400, 560, 'clear water above', 's'))
put(U3, 'term.9', title('A shell-shaped hollow') + slab(100, 110, 600, 390, '#bdb5a2') + spiral(400, 300, 130, '#8e8572', True, 3).replace(INK, '#6f6858') + T(400, 550, 'the shell left a hollow in the rock', 's'))
put(U3, 'term.10', title('The stone shell lifted out') + slab(80, 280, 640, 260, '#bdb5a2') + spiral(400, 410, 90, '#8e8572', False, 3).replace(INK, '#6f6858') + g(spiral(0, 0, 90, '#d6cfbb', True, 3), 520, 170, 1) + arrow(420, 250, 480, 190) + T(400, 575, 'stone shell and its hollow', 's'))
put(U3, 'term.11', title('Amber with an insect inside') + path('M200,330 Q190,190 380,170 Q580,170 610,320 Q630,450 450,470 Q230,480 200,330Z', '#f0a21e') + path('M240,290 Q250,210 390,200', col='#ffd37a', w=8, extra='') + g(el(0, 0, 38, 14, '#3a2a1a') + circ(44, -2, 11, '#3a2a1a') + el(-6, -20, 36, 8, '#f6e7c0', -15) + el(-6, 18, 36, 8, '#f6e7c0', 15) + thin(-10, 10, -22, 34, INK, 3) + thin(5, 10, 10, 36, INK, 3), 410, 320, 1.3, -10) + T(400, 560, 'tree resin set hard, holding a tiny insect', 's'))
put(U3, 'term.12', title('A drop of gum on bark') + rect(220, 90, 360, 510, '#7a5230', 0) + ''.join(path(f'M{x},90 L{x+8},600', col='#5a3a20', w=5) for x in (270, 340, 420, 490, 540)) + path('M390,260 Q430,260 430,330 Q440,400 400,420 Q360,400 370,330 Q370,270 390,260Z', '#f4b92a') + path('M385,300 Q395,290 400,320', col='#ffe9a0', w=5) + T(640, 330, 'sticky resin', 's') + thin(600, 330, 440, 340, INK, 3))
def strata(x, y, w, cols, hs):
    b = ''; yy = y
    for c, h in zip(cols, hs): b += rect(x, yy, w, h, c, 0); yy += h
    return b
put(U3, 'term.15', title('Rock in flat stripes') + rect(-10, 90, 820, 200, '#bfe3f5', 0) + sun(110, 170, 28) + strata(100, 220, 620, ['#d9c8a4', '#b8a07a', '#e8dcc0', '#9c7a58', '#cdb88e', '#a9a08a', '#d9c8a4'], [50, 40, 55, 45, 60, 40, 80]) + ground(590, '#7ab648').replace('x="-10"', 'x="100"').replace('width="820"', 'width="620"') + T(400, 580, 'layer on layer of rock', 's').replace('y="580"', 'y="582"'))
put(U3, 'term.16', title('A cut hillside in stripes') + poly([(-10, 220), (200, 150), (500, 230), (810, 250), (810, 620), (-10, 620)], '#7ab648') + poly([(-10, 300), (810, 330), (810, 380), (-10, 350)], '#c8553a') + poly([(-10, 350), (810, 380), (810, 450), (-10, 410)], '#a9794a') + poly([(-10, 410), (810, 450), (810, 520), (-10, 470)], '#f4f0e6') + poly([(-10, 470), (810, 520), (810, 620), (-10, 620)], '#c8553a') + T(400, 580, 'red, brown and white layers', 's'))
shellmark = lambda x, y, s=1: spiral(x, y, 22 * s, '#efe6cf', False, 2.2, 7 * s)
def cliff(x, w, shells):
    cols = ['#d9c8a4', '#b8a07a', '#e8dcc0', '#9c7a58']; b = ''
    for i, c in enumerate(cols): b += rect(x, 200 + i * 80, w, 80, c, 0)
    for i, sh in enumerate(shells):
        if sh == 'coil': b += shellmark(x + w / 2, 240 + i * 80, 1)
        elif sh == 'zig': b += path(f'M{x+w/2-26},{240+i*80+14} L{x+w/2-8},{240+i*80-14} L{x+w/2+10},{240+i*80+14} L{x+w/2+28},{240+i*80-14}', col='#efe6cf', w=7)
        elif sh == 'dot': b += circ(x + w / 2, 240 + i * 80, 14, '#efe6cf')
        else: b += el(x + w / 2, 240 + i * 80, 28, 12, '#efe6cf')
    return b + path(f'M{x},520 L{x},200 L{x+w},200 L{x+w},520', col=INK, w=5)
put(U3, 'term.17', title('Same shell, matching layers') + cliff(60, 220, ['dot', 'coil', 'oval', 'zig']) + cliff(520, 220, ['dot', 'coil', 'oval', 'zig']) + dashed([(280, 320), (520, 320)], RED, 5) + T(170, 570, 'one cliff', 's') + T(630, 570, 'another cliff, far away', 's') + T(400, 300, 'same coil', 's'))
put(U3, 'term.18', title('A ribbed coiled shell') + spiral(400, 310, 190, '#d4b87a', True, 3.4) + T(400, 575, 'about the size of a palm', 's'))
put(U3, 'term.19', title('A white quarry wall') + rect(-10, 90, 820, 200, '#bfe3f5', 0) + poly([(60, 520), (60, 200), (200, 200), (200, 260), (340, 260), (340, 320), (480, 320), (480, 380), (740, 380), (740, 520)], '#f4f0e6') + ground(480, '#c9b17a') + g(rect(-60, -50, 80, 56, '#e8593b', 4) + rect(26, -34, 40, 40, '#e8593b', 4) + circ(-36, 12, 16, INK) + circ(40, 12, 16, INK) + rect(34, -28, 26, 18, '#bfe3f5', 3), 550, 480, 1.1) + T(400, 575, 'a quarry of pale rock', 's'))
put(U3, 'term.20', title('Water is made of tiny things') + path('M300,100 Q380,230 400,300 Q420,380 330,420 Q240,430 230,330 Q240,250 300,100Z', '#4aa3df') + dashed([(360, 340), (480, 330)]) + '<circle cx="600" cy="330" r="150" fill="#d8eef7" class="o"/>' + ''.join(circ(600 + 70 * math.cos(a) * r, 330 + 70 * math.sin(a) * r, 11, '#fff') for a, r in ((0, 0), (1, 1.3), (2.2, 1.1), (3.3, 1.2), (4.4, 1.3), (5.4, 1.1), (.7, .5), (3.9, .5))) + T(600, 540, 'zoomed far in: tiny dots', 's'))
dots = lambda n, x0, y0, per, col='#4a8a35', sp=26: ''.join(circ(x0 + (i % per) * sp, y0 + (i // per) * sp, 8, col) for i in range(n))
put(U3, 'term.21', title('80, then 40, then 20') + dots(80, 120, 140, 20, '#4a8a35', 28) + T(60, 190, '80', 't') + dots(40, 120, 285, 20, '#7ab648', 28).replace('#', '#') + T(60, 308, '40', 't') + dots(20, 120, 400, 20, '#bfe39a', 28) + T(60, 412, '20', 't') + T(400, 540, 'half is left each time', 's'))
put(U3, 'term.41', title('Many branches cut at once') + path('M400,520 L400,350', col=BROWN, w=40) + path('M400,400 Q300,330 200,300 M400,380 Q480,300 600,270 M400,350 Q380,270 330,200 M400,350 Q430,250 480,180 M200,300 Q180,250 150,230 M600,270 Q640,210 690,200', col=BROWN, w=18) + ''.join(g(thin(-12, -12, 12, 12, RED, 7) + thin(-12, 12, 12, -12, RED, 7), x, y) for x, y in ((150, 230), (330, 200), (480, 180), (690, 200), (200, 300), (600, 270))) + ''.join(circ(x, y, 22, GREEN) for x, y in ((250, 280), (540, 290), (400, 300))) + T(400, 580, 'a tree of life, many branches ended', 's'))
earth = lambda x, y, r: circ(x, y, r, '#4aa3df') + path(f'M{x-r*.5},{y-r*.4} Q{x-r*.1},{y-r*.8} {x+r*.2},{y-r*.4} Q{x},{y} {x-r*.4},{y+r*.1}Z', GREEN) + path(f'M{x+r*.3},{y+r*.2} Q{x+r*.7},{y+r*.1} {x+r*.6},{y+r*.6} Q{x+r*.3},{y+r*.7} {x+r*.3},{y+r*.2}Z', GREEN)
put(U3, 'term.42', title('A rock heading for Earth') + rect(-10, 90, 820, 520, '#1f2440', 0) + ''.join(dot(x, y, 3, '#fff6e0') for x, y in ((100, 150), (300, 120), (500, 480), (150, 450), (400, 200), (700, 520), (620, 150))) + earth(610, 380, 130) + poly([(100, 200), (180, 160), (220, 210), (190, 270), (120, 270)], '#8f8f98') + ''.join(thin(80 - i * 5, 230 + i * 4, 40, 230 + i * 4 + 2, '#f6c744', 3) for i in range(3)) + arrow(250, 250, 440, 330) + T(150, 340, 'rock from space', 's') + T(610, 560, 'Earth', 's').replace('fill', 'fill'))
put(U3, 'term.43', title('A big bowl in the ground, from above') + '<circle cx="400" cy="320" r="230" fill="#a9794a" class="o"/><circle cx="400" cy="320" r="190" fill="#c9a06a" class="o"/><circle cx="400" cy="320" r="120" fill="#8e6a44" class="o"/><circle cx="400" cy="320" r="50" fill="#7a5a3a" class="o"/>' + T(400, 580, 'a crater: a round bowl with a raised rim', 's'))
put(U3, 'term.44', title('A thin band of clay') + strata(100, 140, 600, ['#d9c8a4', '#b8a07a', '#6a6a72', '#9c7a58', '#cdb88e'], [110, 100, 22, 100, 100]) + path('M100,140 L100,572 M700,140 L700,572', col=INK, w=5) + T(400, 330, '', 's') + thin(560, 380, 560, 410, INK, 3) + T(560, 450, 'thin clay band', 's') + T(400, 600, 'between two layers of rock', 's').replace('y="600"', 'y="595"'))
put(U3, 'term.45', title('Lava runs down a slope') + rect(-10, 90, 820, 520, '#3a3040', 0) + poly([(-10, 220), (200, 260), (480, 400), (810, 470), (810, 620), (-10, 620)], '#5a4a4a') + path('M180,250 Q300,330 380,350 Q460,400 520,460 Q600,520 800,500 L800,540 Q580,580 480,500 Q380,420 300,400 Q200,350 150,280Z', '#f28c28') + path('M220,270 Q330,350 440,420 Q540,500 790,512', col='#ffd84a', w=8) + circ(150, 250, 40, '#e8593b') + T(400, 590, 'glowing lava', 's'))
put(U3, 'term.46', title('A door carved in rock') + rect(60, 100, 680, 430, '#6f6f78', 6) + ''.join(thin(60, 150 + k * 60, 740, 150 + k * 60, '#5a5a62', 3) for k in range(7)) + path('M320,530 L320,300 Q320,230 400,230 Q480,230 480,300 L480,530Z', '#2a2a30') + path('M300,530 L300,300 Q300,210 400,210 Q500,210 500,300 L500,530', col=INK, w=8) + T(400, 575, 'a cave door cut into dark grey rock', 's'))
def steps(): return poly([(-10, 520), (-10, 400), (140, 400), (200, 340), (330, 340), (390, 280), (520, 280), (580, 340), (700, 340), (760, 400), (810, 400), (810, 520)], '#8a7a62')
put(U3, 'term.47', title('Hills with flat tops') + rect(-10, 90, 820, 440, '#bfe3f5', 0) + steps() + ground(520, '#7ab648') + ''.join(thin(x, y, x + 80, y, '#6a5a44', 4) for x, y in ((140, 440), (200, 380), (330, 380), (390, 320), (520, 320), (580, 380))) + T(400, 575, 'steps of lava rock', 's'))
put(U3, 'term.50', title('A bottle in river mud') + rect(-10, 280, 820, 340, '#8b6a45', 0) + rect(-10, 90, 820, 190, '#bfe3f5', 0) + path('M-10,280 Q200,260 400,285 Q600,300 810,270', col=INK, w=4) + g(path('M-90,-26 L-30,-26 Q-10,-30 0,-20 L20,-16 L20,16 L0,20 Q-10,30 -30,26 L-90,26Z', '#d8eef7') + rect(20, -12, 24, 24, '#e8593b', 3), 400, 400, 1.3, -12) + ground(540, '#6f5230').replace('x="-10"', 'x="-10"') + T(400, 580, 'half buried in the mud', 's'))
put(U3, 'term.51', title('Rubbish in a cut of river mud') + rect(100, 120, 600, 420, '#8b6a45', 0) + rect(100, 300, 600, 120, '#6f5a45', 0) + ''.join(rect(130 + i * 70, 330 + (i % 2) * 40, 50, 28, '#c8553a', 2) for i in range(8)) + ''.join(el(150 + i * 110, 380 + (i % 3) * 14, 22, 10, '#d8eef7', 20 * i) for i in range(5)) + path('M100,120 L100,540 M700,120 L700,540', col=INK, w=5) + T(400, 280, 'mud', 's') + T(400, 580, 'a layer of rubbish and bricks', 's'))
# ---- fossils: explain pictures
def tile(x, y, w, h, body, label):
    return rect(x, y, w, h, '#e6dfcd', 16) + body + T(x + w / 2, y + h + 34, label, 's')
bone = g(rect(-70, -12, 140, 24, '#efe6cf', 6) + ''.join(circ(sx * 70, sy * 14, 15, '#efe6cf') for sx in (-1, 1) for sy in (-1, 1)), 0, 0, 1, -25)
leafp = rect(-80, -90, 160, 180, '#3a3a42', 8) + path('M0,60 Q-60,0 0,-70 Q60,0 0,60Z', '#6f6f7a') + thin(0, 60, 0, -50, '#3a3a42', 3) + ''.join(thin(0, 20 - i * 25, s_ * 30, -i * 25, '#3a3a42', 2) for i in range(3) for s_ in (-1, 1))
put(U3, 'expl.0', title('Four kinds of fossil') + tile(30, 150, 170, 230, g(bone, 115, 265, 1), 'bone') + tile(220, 150, 170, 230, spiral(305, 265, 62, '#b8ae98', True, 2.6), 'shell') + tile(410, 150, 170, 230, foot3(495, 285, .95, ROCK2), 'footprint') + tile(600, 150, 170, 230, g(leafp, 685, 265, .9), 'leaf on coal'))
news = ''.join(rect(40, 170 + i * 80, 110, 70, '#fffdf5', 3) + T(95, 215 + i * 80, y_, 's') for i, y_ in enumerate((2020, 2000, 1980, 1960)))
put(U3, 'expl.4', title('Layers are like a stack of newspapers') + news + cliff(300, 300, ['dot', 'oval', 'coil', 'zig']) + T(95, 140, 'newest on top', 's') + T(450, 570, 'each layer has its own shells', 's'))
rowc = lambda y, n_changed: ''.join(circ(60 + i * 26, y, 9, '#f28c28' if i < n_changed else '#4a8a35') for i in range(16))
put(U3, 'expl.5', title('Half-lives and a layer of ash') + rowc(160, 0) + T(60, 120, 'start', 's', 'start') + rowc(260, 8) + T(60, 225, 'after 1 half-life: 8 changed', 's', 'start') + rowc(360, 12) + T(60, 325, 'after 2: 12 changed', 's', 'start') + rowc(460, 14) + T(60, 425, 'after 3: 14 changed', 's', 'start')
    + strata(520, 180, 230, ['#c9b17a', '#8f8f98', '#c9b17a'], [90, 40, 90]) + path('M520,180 L520,400 M750,180 L750,400', col=INK, w=5) + T(635, 160, 'grey ash', 's') + ''.join(el(570 + i * 60, 225, 18, 8, '#efe6cf') + el(570 + i * 60, 355, 18, 8, '#efe6cf') for i in range(3)) + T(635, 440, 'fossil layers either side', 's'))
def wedge(cx, cy, r, h0, h1, col):
    a0, a1 = math.radians(h0 * 15), math.radians(h1 * 15)
    x0, y0 = cx + r * math.sin(a0), cy - r * math.cos(a0); x1, y1 = cx + r * math.sin(a1), cy - r * math.cos(a1)
    return path(f'M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if h1 - h0 > 12 else 0} 1 {x1:.0f},{y1:.0f}Z', col)
cx_, cy_, r_ = 330, 320, 210
put(U3, 'expl.6', title('Life\'s history on a 24-hour clock') + '<circle cx="330" cy="320" r="210" fill="#fff" class="o"/>' + wedge(cx_, cy_, r_, 0, 21.1, '#d8eef7') + wedge(cx_, cy_, r_, 21.1, 22.6, '#7ab648') + wedge(cx_, cy_, r_, 22.6, 23.65, '#f28c28') + wedge(cx_, cy_, r_, 23.65, 24, '#e8593b') + '<circle cx="330" cy="320" r="210" fill="none" class="o"/>'
    + ''.join(thin(cx_ + 195 * math.sin(math.radians(h * 15)), cy_ - 195 * math.cos(math.radians(h * 15)), cx_ + 210 * math.sin(math.radians(h * 15)), cy_ - 210 * math.cos(math.radians(h * 15)), INK, 3) for h in range(24)) + T(330, 90, 'midnight', 's') + T(180, 300, 'single cells', 't').replace('class="t"', 'class="t" style="font-size:22px"').replace('x="180"', 'x="250"').replace('y="300"', 'y="340"')
    + rect(580, 190, 20, 20, '#7ab648', 3) + T(610, 208, 'Paleozoic', 's', 'start') + rect(580, 250, 20, 20, '#f28c28', 3) + T(610, 268, 'Mesozoic', 's', 'start') + rect(580, 310, 20, 20, '#e8593b', 3) + T(610, 328, 'Cenozoic', 's', 'start') + T(660, 400, 'all three squeeze', 's') + T(660, 428, 'into the last', 's') + T(660, 456, 'few hours', 's'))
put(U3, 'expl.15', title('A thin dark line in the rock') + strata(60, 150, 460, ['#d9c8a4', '#e8dcc0', '#c9b17a'], [90, 70, 90]) + rect(60, 240, 460, 8, '#2a2a30', 0) + strata(60, 252, 460, ['#9c7a58', '#b8a07a'], [70, 100]).replace('x="60" y="252"', 'x="60" y="252"')
    + ''.join(g(rect(-22, -4, 44, 8, '#efe6cf', 4) + circ(-24, -5, 7, '#efe6cf') + circ(-24, 5, 7, '#efe6cf') + circ(24, -5, 7, '#efe6cf') + circ(24, 5, 7, '#efe6cf'), x, y, .8, r) for x, y, r in ((130, 300, 10), (300, 340, -15), (440, 290, 5)))
    + path('M60,150 L60,422 L520,422 L520,150', col=INK, w=5) + T(290, 135, 'no bones above', 's') + T(290, 470, 'dinosaur bones below', 's') + thin(540, 244, 600, 244, INK, 3) + T(660, 232, 'thin dark', 's') + T(660, 258, 'line', 's')
    + '<circle cx="640" cy="440" r="95" fill="#4aa3df" class="o"/>' + '<circle cx="640" cy="440" r="60" fill="#8e6a44" class="o"/><circle cx="640" cy="440" r="30" fill="#7a5a3a" class="o"/>' + T(640, 565, 'crater on the coast', 's'))
put(U3, 'expl.16', title('Lava steps of the Western Ghats') + rect(-10, 90, 820, 440, '#bfe3f5', 0) + steps() + ''.join(poly([(-10 + 0, y), (810, y), (810, y + 22), (-10, y + 22)], '#3a3a42') for y in ()) + ''.join(thin(x1, y, x2, y, '#2a2a30', 12) for x1, x2, y in ((0, 140, 430), (210, 320, 370), (400, 510, 310), (590, 690, 370), (140, 200, 470), (330, 390, 440))) + path('M450,305 L450,285 Q450,268 465,268 Q480,268 480,285 L480,305Z', '#1f1f26') + ground(520, '#7ab648') + T(465, 245, 'cave temple', 's') + T(400, 575, 'dark bands of lava rock', 's'))
put(U3, 'expl.17', title('Asteroid or lava?') + path('M400,520 L330,520 L400,210 L470,520Z', '#8a7a62') + thin(200, 210, 600, 210, INK, 8) + ''.join(thin(ex, 210, px, 360, INK, 3) for ex, px in ((200, 100), (200, 300), (600, 500), (600, 700)))
    + path('M90,360 L310,360 Q300,410 200,410 Q100,410 90,360Z', STEEL) + path('M490,360 L710,360 Q700,410 600,410 Q500,410 490,360Z', STEEL) + poly([(150, 330), (190, 290), (240, 305), (260, 345), (215, 360), (160, 360)], '#8f8f98') + poly([(520, 360), (560, 320), (600, 345), (640, 310), (690, 360)], '#3a3040') + ''.join(thin(x, 360, x + 6, 340, '#f28c28', 4) for x in (550, 590, 630, 665)) + dashed([(230, 180), (300, 120), (500, 120), (570, 180)], GREY, 4) + T(200, 450, 'asteroid', 's') + T(600, 450, 'cracked, lava-pouring land', 's'))
put(U3, 'expl.19', title('Rock layers of the far future') + strata(100, 130, 600, ['#c9b17a', '#a9794a', '#8e8572', '#6f5a45'], [100, 110, 110, 100]) + path('M100,130 L100,550 L700,550 L700,130Z', col=INK, w=5)
    + g(path('M-30,-8 L-8,-8 Q-2,-10 0,-4 L30,-4 L30,6 L0,6 Q-2,12 -8,10 L-30,10Z', '#d8eef7') + rect(30, -3, 8, 8, '#e8593b', 2), 200, 190, 1.2, 8) + rect(360, 150, 80, 36, '#c8553a', 3) + circ(560, 285, 24, '#f6c744') + circ(560, 285, 12, '#f6c744') + g(rect(-24, -4, 48, 8, '#efe6cf', 4) + ''.join(circ(sx * 24, sy * 5, 7, '#efe6cf') for sx in (-1, 1) for sy in (-1, 1)), 300, 400, 1, -10)
    + T(200, 235, 'plastic bottle', 's') + T(400, 215, 'brick', 's') + T(560, 335, 'coin', 's') + T(300, 450, 'chicken bone', 's') + T(400, 585, 'things we leave behind may become fossils', 's'))
# ---- forces
U4 = 'sci.forces.everyday-forces.L4'
def alab(x1, y1, x2, y2, lab, lx, ly, col=INK): return arrow(x1, y1, x2, y2).replace('class="o"', f'class="o" style="stroke:{col}"') + T(lx, ly, lab, 's')
def bag(x, y, s=1, f='#e8593b'): return g(rect(-50, -40, 100, 90, f, 14) + rect(-34, -4, 68, 36, '#c0392b', 8) + path('M-24,-40 Q0,-80 24,-40', col=INK, w=7), x, y, s)
put(U4, 'term.11', title('Touching: hand on a table') + rect(100, 360, 600, 40, '#a9794a', 6) + rect(140, 400, 40, 160, '#8b5a2b', 4) + rect(620, 400, 40, 160, '#8b5a2b', 4) + path('M260,350 L260,310 Q260,290 290,290 L470,290 Q540,290 560,330 L560,360 L260,360Z', '#ffd0a8') + rect(560, 340, 0, 0, '#fff', 0) + rect(262, 356, 300, 8, '#e8593b', 2) + T(410, 270, 'hand', 's') + T(400, 440, 'the touching place', 's') + thin(410, 415, 410, 368, '#e8593b', 3))
put(U4, 'term.13', title('A bag at rest on a chair') + rect(-10, 90, 820, 400, '#f0e4c8', 0) + ground(490, '#c9b17a') + rect(260, 330, 280, 24, '#a9794a', 6) + rect(270, 354, 20, 136, '#8b5a2b', 3) + rect(510, 354, 20, 136, '#8b5a2b', 3) + rect(520, 180, 20, 150, '#8b5a2b', 4) + bag(380, 280, 1.1) + rect(60, 120, 180, 120, '#2f6a4a', 6) + T(150, 190, 'board', 's') + T(400, 560, 'nothing moves', 's'))
put(U4, 'term.15', title('A chappal on a rough road') + rect(-10, 380, 820, 240, '#9a9aa2', 0) + ''.join(circ(60 + i * 53, 430 + (i * 37) % 130, 5 + i % 3 * 2, '#6f6f78') for i in range(14)) + ''.join(el(100 + i * 110, 400 + (i % 2) * 70, 10, 5, '#6f6f78', 10) for i in range(6))
    + path('M220,360 Q200,320 260,310 L520,300 Q600,300 620,340 Q620,372 580,372 L240,378 Q220,378 220,360Z', '#e8593b') + path('M330,310 Q380,250 440,305', col=INK, w=9) + arrow(260, 440, 400, 440) + T(330, 480, 'push along the ground', 's'))
put(U4, 'term.17', title('Two forces on a box') + rect(150, 420, 500, 30, '#a9794a', 6) + rect(330, 300, 140, 120, '#c9a06a', 6) + alab(400, 300, 400, 150, 'floor pushes up', 520, 190, GREEN) + alab(400, 420, 400, 540, 'weight pulls down', 400, 585, RED).replace('y="585"', 'y="585"'))
put(U4, 'term.18', title('Unequal forces') + circ(400, 300, 12, INK) + alab(388, 300, 160, 300, 'bigger force', 280, 270) + alab(412, 300, 530, 300, 'smaller force', 600, 270).replace('x="600"', 'x="640"'))
put(U4, 'term.32', title('A lodestone and iron filings') + poly([(220, 250), (330, 200), (450, 220), (540, 290), (500, 400), (380, 430), (260, 380)], '#4a4038') + ''.join(thin(x, y, x + dx, y + dy, INK, 4) for x, y, dx, dy in ((500, 330, 60, 10), (510, 300, 50, -25), (520, 360, 50, 30), (500, 380, 40, 50), (530, 330, 70, -5), (520, 270, 40, -35), (490, 410, 20, 55), (545, 345, 55, 10), (515, 285, 55, -15))) + T(380, 480, 'filings cling to one end', 's') + T(400, 150, 'dark, knobbly rock', 's'))
put(U4, 'term.36', title('A balloon sticks to the wall') + rect(-10, 90, 820, 530, '#d8eef7', 0) + rect(430, 90, 400, 530, '#e8dcc0', 0) + thin(430, 90, 430, 620, INK, 5) + circ(340, 290, 110, '#f08aa0') + path('M340,400 Q330,440 350,480', col=INK, w=4) + ''.join(T(398, y, '−', 't') for y in (240, 290, 340)) + ''.join(T(462, y, '+', 't') for y in (240, 290, 340)) + T(600, 220, 'wall', 's') + T(340, 560, 'balloon', 's'))
put(U4, 'term.38', title('A muscle opened out') + path('M60,300 Q250,160 420,230 L740,260 L740,350 L420,370 Q250,440 60,300Z', '#e8593b') + ''.join(path(f'M{110 + k * 8},{300 + (k - 3) * 18} Q300,{250 + (k - 3) * 30} 700,{300 + (k - 3) * 10}', col='#f4a6b8', w=6) for k in range(7)) + T(400, 450, 'bundles of long thin fibres', 's'))
put(U4, 'term.39', title('Dal and a tangled molecule') + bowl_food(200, 340, '#e8a317') + T(200, 470, 'dal', 's') + '<circle cx="580" cy="320" r="150" fill="#fff" class="o"/>' + path('M480,360 Q500,250 540,330 Q580,400 620,280 Q660,200 690,300 Q700,360 640,370 Q590,380 560,280 Q530,220 520,320', col='#7a4fb0', w=9) + T(580, 520, 'a tangled molecule', 's'))
put(U4, 'term.41', title('A message from brain to muscle') + path('M120,150 Q200,80 280,150 Q300,220 200,240 Q110,230 120,150Z', '#f4a6b8') + T(200, 170, 'brain', 's') + path('M200,240 Q230,330 330,380 L520,400', col='#c9a06a', w=14) + path('M530,390 Q620,300 700,380 Q680,450 560,440 Q520,430 530,390Z', '#e8593b') + ''.join(circ(x, y, 7, '#ffd84a') for x, y in ((225, 295), (275, 350), (360, 385), (450, 395))) + T(330, 330, 'spinal cord', 's') + T(625, 480, 'arm muscle', 's'))
put(U4, 'term.46', title('Atoms push on atoms') + rect(60, 340, 300, 70, '#a9794a', 6) + rect(440, 340, 300, 40, '#c8553a', 6) + ''.join(circ(100 + i * 50, 330, 20, '#fff') for i in range(5)) + ''.join(circ(480 + i * 50, 330, 20, '#fde29a') for i in range(5)) + ''.join(arrow(100 + i * 50, 380, 100 + i * 50, 352).replace('x1', 'x1') for i in range(0)) + T(210, 460, 'table atoms', 's') + T(590, 460, 'book atoms', 's') + arrow(210, 370, 210, 345) + arrow(590, 305, 590, 330) + T(400, 560, 'tiny pushes between the two', 's'))
put(U4, 'term.48', title('How long does it take to fall?') + rect(80, 120, 230, 400, '#2a2f45', 30) + rect(100, 170, 190, 300, '#1f2440', 10) + T(195, 320, '1.5 s', 't').replace('class="t"', 'class="t" style="fill:#ffd84a;stroke:none;font-size:46px"') + g(poly([(0, 0), (90, 0), (45, 120)], '#f6c744') + thin(0, 0, 90, 0, INK, 4), 520, 200, 1.2) + ''.join(thin(500 + i * 25, 170 + (i % 2) * 6, 500 + i * 25, 195 + (i % 2) * 6, GREY, 3) for i in range(0, 5)) + arrow(570, 380, 570, 480) + T(570, 540, 'paper cone falling', 's'))
put(U4, 'term.49', title('Force travels through a bridge') + rect(-10, 380, 820, 240, '#7ab648', 0) + rect(-10, 440, 820, 180, '#8b6a45', 0) + rect(80, 300, 640, 40, '#9a9aa2', 4) + rect(120, 340, 40, 100, '#a9794a', 3) + rect(640, 340, 40, 100, '#a9794a', 3) + rect(120, 380, 560, 14, '#a9794a', 2).replace('y="380"', 'y="380"') + ''.join(arrow(x, 250, x, 296) for x in (300, 400, 500)) + arrow(140, 340, 140, 420) + arrow(660, 340, 660, 420) + T(400, 230, 'weight of vehicles pushes down', 's') + T(400, 560, 'the pillars pass it on to the ground', 's'))
put(U4, 'expl.0', title('Why does the bag stay up?') + rect(300, 90, 200, 420, '#f0e4c8', 0) + thin(300, 90, 300, 510, INK, 4) + thin(500, 90, 500, 510, INK, 4) + rect(380, 230, 40, 14, '#8b5a2b', 3) + path('M400,244 L400,250', col=INK, w=3) + bag(400, 340, .8) + circ(400, 330, 105, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:9 7;stroke:#e8593b"') + '<g>' + T(150, 150, 'What touches it?', 's') + arrow(190, 165, 370, 255) + T(650, 470, 'What pulls', 's') + T(650, 497, 'from far?', 's') + arrow(650, 505, 650, 570) + '</g>')
put(U4, 'expl.1', title('Down means toward the middle of Earth') + circ(400, 320, 190, '#4aa3df') + path('M300,200 Q380,160 420,230 Q380,300 310,280Z', GREEN) + path('M470,300 Q560,290 570,380 Q520,440 470,380Z', GREEN) + circ(400, 320, 8, INK) + ''.join(arrow(x0, y0, 400 + (x0 - 400) * .35, 320 + (y0 - 320) * .35) + T(lx, ly, lab, 's') for x0, y0, lx, ly, lab in ((340, 150, 330, 100, 'India'), (212, 270, 120, 270, 'Mexico'), (400, 510, 400, 575, 'South Pole'))))
kite = poly([(0, -90), (60, 0), (0, 130), (-60, 0)], '#e8593b') + thin(0, -90, 0, 130, INK, 3) + thin(-60, 0, 60, 0, INK, 3)
put(U4, 'expl.6', title('A kite and its four forces') + rect(-10, 90, 380, 530, '#bfe3f5', 0) + g(kite, 190, 250, 1, 20) + path('M190,330 Q170,450 120,560', col=INK, w=3) + thin(370, 90, 370, 620, INK, 4) + g(poly([(0, -50), (34, 0), (0, 74), (-34, 0)], '#e8593b'), 580, 330, 1)
    + alab(580, 330, 580, 460, 'weight', 640, 470, RED) + alab(580, 330, 500, 440, 'string', 470, 470, BLUE) + alab(580, 330, 600, 200, 'wind up', 650, 190, GREEN) + alab(580, 330, 700, 360, 'wind back', 740, 330, ORG).replace('x="740"', 'x="715"').replace('y="330"', 'y="320"'))
put(U4, 'expl.8', title('A pulley at a well') + rect(-10, 500, 820, 120, '#8b6a45', 0) + rect(250, 480, 300, 30, '#a9794a', 4) + ''.join(rect(x, 400, 30, 130, '#6f6f78', 4).replace('y="400"', 'y="400"') for x in (250, 520)) + rect(240, 410, 320, 14, '#a9794a', 3) + circ(400, 300, 50, STEEL) + circ(400, 300, 8, INK) + thin(400, 250, 400, 160, INK, 6) + thin(350, 300, 350, 440, '#8b5a2b', 6) + thin(450, 300, 450, 380, '#8b5a2b', 6)
    + path('M310,440 L390,440 L380,500 L320,500Z', '#4aa3df') + path('M320,440 Q350,410 380,440', col=INK, w=4) + arrow(450, 330, 450, 400) + T(520, 380, 'pull down', 's') + arrow(350, 330, 350, 270).replace('y2="270"', 'y2="330"') + T(250, 380, 'bucket goes up', 's'))
put(U4, 'expl.10', title('A katori floats, another sinks') + path('M200,130 L600,130 L570,540 L230,540Z', '#d8eef7') + path('M212,230 L588,230 L568,534 L232,534Z', '#4aa3df') + path('M300,200 Q390,290 480,200Z', STEEL) + ''.join(arrow(x, y, x, y - 40) for x, y in ((320, 300), (390, 300), (450, 300))) + ''.join(arrow(x0, y0, x0 + dx, y0 + dy) for x0, y0, dx, dy in ((280, 215, -30, 0), (500, 215, 30, 0))) + path('M330,520 Q390,440 450,520Z', STEEL) + path('M345,510 Q390,460 435,510Z', '#4aa3df') + T(650, 260, 'floating', 's') + T(650, 500, 'full: sinks', 's'))
put(U4, 'expl.11', title('A fridge magnet and a compass') + rect(60, 100, 300, 460, '#e8e8ee', 14) + rect(60, 100, 40, 460, '#c9ced8', 8) + rect(60, 150, 46, 14, '#2a2a30', 0) + ''.join(rect(60, 170 + i * 30, 46, 14, '#8f8f98' if i % 2 else '#e8593b', 0) for i in range(8)) + T(245, 330, 'magnet strip in the', 's') + T(245, 358, 'rubber edge', 's') + rect(440, 400, 300, 24, '#a9794a', 4) + circ(600, 350, 48, '#fff') + g(poly([(0, -38), (8, 0), (0, 0), (-8, 0)], RED) + poly([(0, 38), (8, 0), (-8, 0)], '#8f8f98'), 600, 350, 1, 0) + T(600, 280, 'N', 's') + T(600, 465, 'compass needle points north', 's').replace('y="465"', 'y="460"'))
put(U4, 'expl.12', title('A comb lifts paper scraps') + g(rect(0, -20, 280, 34, '#e8593b', 6) + ''.join(rect(8 + i * 26, 14, 8, 40, '#e8593b', 2) for i in range(10)), 260, 210, 1.2, 0) + ''.join(rect(x, y, 22, 14, '#fff', 2) for x, y in ((320, 360), (400, 450), (480, 520), (560, 500), (260, 520))) + ''.join(g(rect(0, 0, 22, 14, '#fff', 2), x, y, 1, r) + arrow(x + 11, y + 20, x + 11, y + 50).replace('marker-end', 'x') for x, y, r in ((340, 320, 15), (430, 340, -20), (520, 330, 10))) + ''.join(arrow(x, y + 40, x, y + 5) for x, y in ((351, 320), (441, 340), (531, 330))).replace('y2', 'y2') + T(400, 580, 'scraps jump up to the teeth', 's'))
put(U4, 'expl.13', title('Zooming into a muscle') + path('M40,270 Q120,190 230,230 Q260,300 150,350 Q60,340 40,270Z', '#e8593b') + ''.join(circ(x, 300, r, '#fff6e0') for x, r in ((420, 90),)) + ''.join(path(f'M{350},{260 + k * 18} L{490},{260 + k * 18}', col='#f4a6b8', w=9) for k in range(5)) + arrow(250, 290, 320, 290) + '<circle cx="660" cy="300" r="100" fill="#fff" class="o"/>' + thin(600, 270, 720, 270, BLUE, 8) + thin(600, 330, 720, 330, RED, 8) + ''.join(thin(x, 270, x + 8, 300, BLUE, 5) for x in (620, 650, 680, 705)) + T(140, 400, 'muscle', 's') + T(420, 420, 'one fibre', 's') + T(660, 440, 'two kinds of thread', 's') + arrow(500, 290, 555, 290))
put(U4, 'expl.14', title('The arm is a lever') + thin(120, 300, 700, 300, '#c9a06a', 30) + circ(180, 300, 20, '#8f8f98') + T(180, 360, 'elbow (pivot)', 's') + arrow(240, 300, 240, 130) + T(240, 105, 'biceps: pulls up', 's') + T(240, 395, '4 cm', 's') + arrow(630, 300, 630, 430) + rect(610, 300, 40, 50, '#4aa3df', 8).replace('y="300"', 'y="330"') + T(630, 470, 'bottle: pulls down', 's') + T(630, 395, '', 's') + thin(180, 410, 240, 410, INK, 3) + thin(180, 440, 630, 440, INK, 3) + T(410, 475, '32 cm from the elbow', 's'))
put(U4, 'expl.16', title('Pressing a table, atom scale') + '<circle cx="400" cy="320" r="220" fill="#fff" class="o"/>' + rect(190, 330, 420, 150, '#8b5a2b', 0).replace('class="o"', 'style="stroke:none"') + path('M190,250 Q400,210 610,250 L610,326 L190,326Z', '#ffd0a8').replace('class="o"', 'style="stroke:none"') + ''.join(el(300 + k * 100, 340 - (k % 2) * 6, 62, 24, '#f4a6b8') for k in range(0, 3)).replace('class="o"', 'style="fill-opacity:.7;stroke:none"') + ''.join(el(300 + k * 100, 360 + (k % 2) * 4, 62, 24, '#c9a06a') for k in range(0, 3)).replace('class="o"', 'style="fill-opacity:.7;stroke:none"') + T(400, 250, 'finger: electron cloud', 's') + T(400, 440, 'wood: electron cloud', 's') + T(400, 355, 'gap', 's').replace('class="s"', 'class="s" style="font-size:18px"') + T(400, 590, 'they never quite touch', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
