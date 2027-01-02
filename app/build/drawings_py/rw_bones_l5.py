"""Drawings for Bones and joints L5: python3 app/build/drawings_py/rw_bones_l5.py <out dir> writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big, TEAL

BONE, DARK, CART, MAR, SKIN, HAIR, RED, BLUE, YEL = '#f6eacb', '#e3cf9c', '#8cc8ee', '#e9796a', '#b07a52', '#2b2230', '#d9482f', '#3f8fd0', '#f6c744'
WOOD, STEEL, PAPER, PURP, GREEN, VIN = '#c99a63', '#c9ced8', '#fffdf6', '#a678d0', '#6fae4a', '#f2e6a6'
out = {}


def tx(x, y, s, size=25, a='middle', col=INK): return ''.join(big(x, y + i * (size + 5), t, size, col, a) for i, t in enumerate(s.split('|')))
def head(s): return big(400, 50, s, 30)
def lab(x, y, s, x2, y2, a='start', size=25):  # words with a thin line to the thing they name
    n = len(s.split('|'))
    wd = max(len(t) for t in s.split('|')) * size * .55
    sx = (x + wd + 6 if x2 > x + wd else x - 8) if a == 'start' else x + 8 if a == 'end' else x
    sy = y - 9 + (n - 1) * (size + 5) / 2 if a != 'middle' else (y + (n - 1) * (size + 5) + 10 if y2 > y else y - size - 2)
    return thin(sx, sy, x2, y2) + dot(x2, y2, 5) + tx(x, y, s, size, a)
def arr(x1, y1, x2, y2, col=RED, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2), (bx - w * 1.4 * math.sin(a), by + w * 1.4 * math.cos(a)), (bx + w * 1.4 * math.sin(a), by - w * 1.4 * math.cos(a))]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def arc(cx, cy, r, a1, a2, col=RED, w=7, both=False):  # curved arrow, angles in degrees, 0 to the right, 90 down
    P = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    n = max(16, int(abs(a2 - a1) / 8)); pts = [P(a1 + (a2 - a1) * i / n) for i in range(n + 1)]
    b = f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts[1 if both else 0:-1])}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    b += arr(*pts[-3], *pts[-1], col, w)
    return b + (arr(*pts[2], *pts[0], col, w) if both else '')
def limb(pts, w=26, f=SKIN):
    p = ' '.join(f'{x},{y}' for x, y in pts); s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<polyline points="{p}" {s} stroke="{INK}" stroke-width="{w + 7}"/><polyline points="{p}" {s} stroke="{f}" stroke-width="{w}"/>'
def q(x, y, s=70): return big(x, y, '?', s, RED)
def bone(x, y1, y2, w=44, k=34, f=BONE):  # an upright long bone with a knobbly end above and below
    h = w / 2
    return path(f'M{x-h},{y1+70} Q{x-h},{y1+50} {x-h-k*.7},{y1+38} A{k},{k} 0 1 1 {x},{y1+8} A{k},{k} 0 1 1 {x+h+k*.7},{y1+38} Q{x+h},{y1+50} {x+h},{y1+70} '
                f'L{x+h},{y2-70} Q{x+h},{y2-50} {x+h+k*.7},{y2-38} A{k},{k} 0 1 1 {x},{y2-8} A{k},{k} 0 1 1 {x-h-k*.7},{y2-38} Q{x-h},{y2-50} {x-h},{y2-70} Z', f)
def mesh(x, y, w, h, n=4, m=3, th=5, col='#b98d4e', gaps=()):  # fine bars of spongy bone
    import random
    r = random.Random(7); P = {(i, j): (x + w * i / n + (r.uniform(-.25, .25) * w / n if 0 < i < n else 0), y + h * j / m + (r.uniform(-.25, .25) * h / m if 0 < j < m else 0)) for i in range(n + 1) for j in range(m + 1)}
    b = ''; c = 0
    for (i, j), p in P.items():
        for o in ((i + 1, j), (i, j + 1)):
            if o in P:
                c += 1
                if c in gaps: continue
                b += thin(*p, *P[o], col, th)
    return b
def clip(i, shape, body): return f'<clipPath id="{i}">{shape}</clipPath><g clip-path="url(#{i})">{body}</g>'
def osteocyte(x, y, s=1, f=PURP):
    b = ''.join(thin(x, y, x + 46 * s * math.cos(a), y + 34 * s * math.sin(a), f, 4) for a in [k * math.pi / 4 + .3 for k in range(8)])
    return b + f'<ellipse cx="{x}" cy="{y}" rx="{20*s}" ry="{14*s}" fill="{f}" stroke="{INK}" stroke-width="3"/>' + dot(x, y, 5 * s)
def builder(x, y): return f'<rect x="{x-19}" y="{y-17}" width="38" height="34" rx="9" fill="{BLUE}" stroke="{INK}" stroke-width="3"/>' + dot(x, y, 5)
def dissolver(x, y, s=1):
    return g(f'<path class="o" d="M-75,10 Q-80,-45 -20,-48 Q50,-58 75,-10 Q78,20 55,30 L45,18 L32,34 L18,20 L4,36 L-10,20 L-24,34 L-38,18 L-52,30 Q-72,28 -75,10 Z" fill="#f28c5a"/>' + ''.join(dot(a, b, 7) for a, b in ((-35, -15), (-5, -28), (25, -18), (45, -5), (5, -2))), x, y, s)
def table(x, y, w, h, cols, rows, size=24, first=190):
    b = rect(x, y, w, h, PAPER, 4); rh = h / (len(rows) + 1); cw = (w - first) / (len(cols) - 1)
    b += rect(x, y, w, rh, '#fbe3b0', 4)
    for i in range(1, len(rows) + 1): b += thin(x, y + rh * i, x + w, y + rh * i)
    for i in range(len(cols) - 1): b += thin(x + first + cw * i, y, x + first + cw * i, y + h)
    b += tx(x + first / 2, y + rh / 2 + 8, cols[0], size) + ''.join(tx(x + first + cw * (i + .5), y + rh / 2 + 8, c, size) for i, c in enumerate(cols[1:]))
    return b + ''.join(tx(x + first / 2, y + rh * (i + 1.5) + 8 - 14 * r.count('|'), r, size) for i, r in enumerate(rows))
def katori(x, y, r=60, d=46): return path(f'M{x-r},{y} Q{x-r*.9},{y+d} {x-r*.4},{y+d} L{x+r*.4},{y+d} Q{x+r*.9},{y+d} {x+r},{y} Z', STEEL) + el(x, y, r, 7, '#e6e9ef')
def face(x, y, r=40, d=1, hair='plait'):  # a head from the side; d = 1 looks right
    b = (limb([(x - d * r * .8, y), (x - d * r * 1.25, y + r * .9), (x - d * r * 1.2, y + r * 1.7)], 11, HAIR) if hair == 'plait' else '')
    b += circ(x, y, r, SKIN) + poly([(x + d * r * .93, y - 5), (x + d * r * 1.22, y + 9), (x + d * r * .9, y + 13)], SKIN)
    b += f'<path d="M{x+d*r*.7},{y-r*.68} A{r},{r} 0 1 {0 if d > 0 else 1} {x-d*r*.55},{y+r*.82} Q{x-d*r*.35},{y+r*.1} {x-d*r*.1},{y-r*.1} Q{x+d*r*.3},{y-r*.3} {x+d*r*.7},{y-r*.68} Z" fill="{HAIR}"/>'
    return b + dot(x + d * r * .55, y - 2, 4) + f'<path d="M{x+d*r*.5},{y+r*.5} Q{x+d*r*.7},{y+r*.6} {x+d*r*.85},{y+r*.42}" fill="none" stroke="{INK}" stroke-width="3"/>'
SHIRT, PANT = '#f2b53c', '#3d6fa8'
def stand(x, y, d=1, arm=None, arm2=None, knee=0, up=0):  # a child of about 320 px from the side; x, y = feet on the floor
    hip, sh = (x, y - 150 - up), (x, y - 255 - up)
    b = limb([(x - 2, y - 265 - up), (x, y - 285 - up)], 20)
    if arm2: b += limb([sh] + arm2, 18)
    b += limb([hip, (x + knee, y - 78 - up / 2), (x, y - 12 - up)], 26, PANT) + limb([(x, y - 8 - up), (x + d * 26, y - 8 - up * .35)], 15)
    b += limb([(x, y - 240 - up), (x, y - 155 - up)], 54, SHIRT) + face(x + d * 2, y - 320 - up, 40, d)
    b += limb([sh] + (arm or [(x + 4, y - 200 - up), (x + d * 8, y - 145 - up)]), 18)
    return b
def book(x, y, w, h, f): return rect(x, y, w, h, f, 4) + thin(x + 10, y + h / 2, x + w - 10, y + h / 2, '#ffffff', 3)
def chair(x, y, d=1, h=150, s=130):  # seat top at y - h; the back is on the side away from d
    bx = x - d * s / 2
    return rect(x - s / 2, y - h, s, 16, WOOD, 4) + rect(x - s / 2 + 4, y - h + 16, 14, h - 16, WOOD, 3) + rect(x + s / 2 - 18, y - h + 16, 14, h - 16, WOOD, 3) + rect(bx - 7, y - h - 150, 14, 166, WOOD, 4)
def sitting(x, y, sl=0, arms=True):  # a child on a chair, looking right; floor at y
    b = chair(x, y, 1, 130, 140)
    hip = (x - 38, y - 160); sh = (x - 38 + sl, y - 265)
    b += limb([hip, (x + 72, y - 155), (x + 72, y - 14)], 26, PANT) + limb([(x + 72, y - 8), (x + 100, y - 8)], 15)
    b += limb([(sh[0], sh[1] - 8), (sh[0] + sl * .4, sh[1] - 28)], 20) + limb([(sh[0], sh[1] + 15), hip], 52, SHIRT) + face(sh[0] + sl * .6 + 4, sh[1] - 62, 40, 1)
    return b + (limb([sh, (x + 10, y - 205), (x + 78, y - 222)], 18) if arms else '')
def flat(x, y, w=220): return rect(x, y, w, 12, PAPER, 2) + ''.join(thin(x + 4, y + 3 * i, x + w - 4, y + 3 * i, '#9aa0ae', 1.3) for i in (1, 2, 3))
def tube(x, y, w, r, hole=True):  # a paper tube lying down
    return path(f'M{x},{y-r} L{x+w},{y-r} A{r*.45},{r} 0 0 1 {x+w},{y+r} L{x},{y+r} Z', PAPER) + el(x, y, r * .45, r, '#d9d2c0' if hole else PAPER) + thin(x + 14, y + r * .45, x + w - 6, y + r * .45, '#9cc4dd', 4)
def bag(x, y, w=90, h=90, n=3):
    b = ''.join(rect(x - w / 2 + 12 + i * (w - 30) / max(n, 1), y - 12, (w - 30) / max(n, 1), 40, c, 2) for i, c in zip(range(n), ('#e8593b', '#4aa3df', '#7ab648', '#f6c744')))
    return b + path(f'M{x-w/2},{y} L{x+w/2},{y} L{x+w/2-8},{y+h} L{x-w/2+8},{y+h} Z', '#d9a0c0')
def hand(x, y, rot=0, s=1): return g(f'<path class="o" d="M-60,-22 L-10,-26 L52,-12 Q62,-6 52,2 L8,4 L8,8 L36,12 Q42,20 32,24 L-8,26 L-60,24 Z" fill="{SKIN}"/>', x, y, s, rot)


# ---- opening
out['hook'] = head('A cracked stone, and a broken bone') + path('M60,330 Q50,210 130,190 L165,240 L145,290 L175,340 L150,385 Q70,400 60,330 Z', '#a7a59f') + path('M190,195 Q300,200 300,300 Q300,390 180,385 L205,340 L175,290 L195,240 Z', '#a7a59f') + tx(180, 450, 'a stone: it stays|in two pieces') + \
    ''.join(rect(x, 110, 170, 290, '#26364f', 6) + limb([(x + 60, 130), (x + 60, 380)], 22, '#dfe9f2') + (limb([(x + 110, 130), (x + 110, 242)], 24, '#dfe9f2') + limb([(x + 120, 262), (x + 114, 380)], 24, '#dfe9f2') if k == 0 else el(x + 110, 252, 27, 34, '#dfe9f2') + limb([(x + 110, 130), (x + 110, 380)], 24, '#dfe9f2')) for k, x in enumerate((365, 590))) + tx(450, 450, 'X-ray on the|day of the fall') + tx(675, 450, 'X-ray six|weeks later')

# ---- cards
b = head('A living bone, cut open') + bone(300, 140, 510, 92, 48) + path('M278,190 L322,190 L322,460 L278,460 Z', MAR)
b += line([(210, 330), (256, 330), (300, 300), (300, 210)], 6, f'stroke="{RED}"') + line([(300, 300), (300, 440)], 6, f'stroke="{RED}"') + line([(210, 356), (258, 356), (288, 380), (288, 440)], 5, f'stroke="{YEL}"')
out['expl.0'] = b + lab(180, 300, 'blood vessel', 224, 330, 'end') + lab(180, 400, 'nerve', 224, 356, 'end') + lab(450, 260, 'hard bone', 335, 260) + lab(450, 360, 'soft marrow|inside', 312, 400) + tx(600, 150, 'pinkish, because|blood runs through it', 25)
b = ''
for cx, cy in ((170, 200), (420, 180), (290, 400), (560, 390)):
    b += ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="#c7a867" stroke-width="3"/>' for r, f in ((112, BONE), (84, '#f9f0d8'), (56, BONE))) + circ(cx, cy, 26, '#fff') + dot(cx - 6, cy, 13, RED) + dot(cx + 14, cy + 4, 6, YEL)
    b += ''.join(f'<ellipse cx="{cx + r * math.cos(a):.0f}" cy="{cy + r * math.sin(a):.0f}" rx="9" ry="6" fill="{PURP}"/>' for r, n in ((70, 7), (98, 9)) for a in [2 * math.pi * k / n for k in range(n)])
out['expl.0.0'] = big(400, 40, 'Looking down into the canals of hard bone', 28) + rect(40, 62, 640, 470, DARK, 20) + b + tx(740, 190, 'canal', 24) + thin(700, 182, 438, 168) + dot(438, 168, 5) + tx(738, 360, 'living|cells', 24) + thin(700, 368, 640, 332) + dot(640, 332, 5) + dot(70, 568, 11, RED) + tx(90, 576, 'blood vessel', 24, 'start') + dot(300, 568, 8, YEL) + tx(320, 576, 'nerve', 24, 'start') + tx(600, 576, 'hundreds of times bigger', 23)

ropes = ''.join(limb([(330 + k * 7, 190 + i * 52 + (8 if k % 2 else -8)) for k in range(0, 63, 3)], 15, '#d99a86') for i in range(6))
cr = ''.join(f'<rect x="{350 + k * 42 + (i % 2) * 16}" y="{207 + i * 52 + (k % 3) * 3}" width="26" height="12" rx="2" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' for i in range(5) for k in range(9))
out['expl.1'] = head('Inside bone: ropes and crystals') + bone(140, 180, 470, 50, 32) + circ(140, 325, 30, 'none') + thin(165, 305, 400, 176) + thin(165, 345, 400, 464) + clip('c1', '<circle cx="540" cy="320" r="200"/>', f'<rect x="330" y="110" width="430" height="420" fill="{BONE}"/>' + ropes + cr) + '<circle class="o n" cx="540" cy="320" r="200"/>' + lab(40, 560, 'collagen ropes (stretchy)', 390, 462, 'start') + lab(470, 575, 'mineral crystals (hard)', 560, 425) + tx(140, 130, 'a bone', 25)
b = head('What happens when you bend them?')
for y, n, t in ((150, 'chalk', 'snaps'), (310, 'rubber band', 'bends and bends'), (470, 'living bone', 'stays stiff')):
    b += tx(110, y + 8, n, 25)
    if n == 'chalk': b += g(rect(-120, -14, 118, 28, '#fff', 5), 400, y, 1, 14) + g(rect(4, -14, 118, 28, '#fff', 5), 400, y, 1, -14)
    elif n == 'living bone': b += g(bone(0, -125, 125, 30, 20), 400, y, 1, 90)
    else: b += limb([(280, y - 30), (320, y + 22), (360, y + 42), (400, y + 48), (440, y + 42), (480, y + 22), (520, y - 30)], 14, '#e8593b')
    b += tx(675, y + 8, t, 23)
out['expl.1.0'] = b

def ends(i, l=True):  # the two knobbly ends of the thigh bone lying down, filled with a mesh
    return ''.join(clip(f'{i}{k}', f'<circle cx="{400+k*276}" cy="246" r="42"/><circle cx="{400+k*276}" cy="354" r="42"/><rect x="{400+k*224-50}" y="264" width="100" height="72"/>', mesh(400 + k * 250 - 76, 200, 152, 200, 6, 8, 4)) for k in (-1, 1))
b = head('A thigh bone, cut along its length') + g(bone(0, -270, 270, 96, 54), 400, 300, 1, 90)
b += rect(225, 278, 350, 44, MAR, 20) + ends('c2')
out['expl.2'] = b + lab(400, 150, 'thick, hard wall: compact bone', 400, 264, 'middle') + lab(400, 470, 'soft marrow in the space', 400, 306, 'middle') + tx(400, 540, 'The long middle part is a tube.', 25) + tx(120, 450, 'hip end', 24) + tx(680, 450, 'knee end', 24)
out['expl.2.0'] = head('A beam that bends') + path('M110,250 Q400,350 690,250 L690,350 Q400,450 110,350 Z', BONE) + f'<path d="M110,300 Q400,400 690,300" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + poly([(150, 360), (120, 420), (180, 420)], WOOD) + poly([(650, 360), (620, 420), (680, 420)], WOOD) + arr(400, 150, 400, 285) + tx(400, 130, 'load', 26) + arr(250, 265, 320, 290, BLUE) + arr(550, 265, 480, 290, BLUE) + arr(365, 420, 290, 403, TEAL) + arr(435, 420, 510, 403, TEAL) + tx(180, 215, 'top: squeezed', 25, col=BLUE) + tx(400, 490, 'bottom: stretched', 25, col=TEAL) + tx(400, 545, 'dashed middle line: hardly changes', 25)
def rings(x, y, R, r0, name): return f'<circle class="o" cx="{x}" cy="{y}" r="{R}" fill="{DARK}"/>' + (circ(x, y, r0, '#fff6e0') if r0 else '') + dot(x, y, 5, RED) + tx(x, 430, name)
out['expl.2.1'] = head('The same amount of bone, seen from the end') + rings(220, 270, 62, 0, 'thin solid rod:|all bone is near the middle') + rings(570, 270, 125, 108.5, 'wider tube:|all bone is far from the middle') + dot(290, 535, 6, RED) + tx(310, 543, 'the red dot is the middle', 24, 'start')

shape = '<path d="M180,560 L180,330 Q180,250 110,215 A85,85 0 1 1 250,110 Q300,90 330,130 Q370,190 330,260 L320,560 Z"/>'
inner = '<path d="M205,560 L205,330 Q200,240 128,200 A62,62 0 1 1 235,130 Q290,112 312,145 Q340,190 306,262 L296,560 Z"/>'
out['expl.3'] = head('The hip end of a thigh bone, cut open') + shape.replace('<path', f'<path class="o" fill="{DARK}"') + clip('c4', inner, f'<rect x="50" y="80" width="330" height="500" fill="{PAPER}"/>' + ''.join(f'<path d="M{100+k*26},{70+k*6} Q{150+k*22},{230+k*12} {202+k*4},{480-k*22}" fill="none" stroke="#b98d4e" stroke-width="5"/><path d="M{330-k*6},{150+k*36} Q{220-k*8},{70+k*34} {70+k*16},{170+k*30}" fill="none" stroke="#b98d4e" stroke-width="4"/>' for k in range(8)) + f'<rect x="226" y="400" width="50" height="170" rx="20" fill="{YEL}"/>') + inner.replace('<path', '<path class="o n"') + \
    circ(230, 200, 30, 'none') + thin(252, 180, 470, 145) + thin(252, 222, 470, 385) + clip('c5', '<circle cx="590" cy="265" r="140"/>', f'<rect x="440" y="110" width="300" height="320" fill="{MAR}"/>' + mesh(440, 115, 300, 300, 4, 4, 20, BONE)) + '<circle class="o n" cx="590" cy="265" r="140"/>' + tx(590, 452, 'bars of bone, with|red marrow in the spaces') + lab(390, 545, 'yellow marrow', 262, 500)

b = head('Three kinds of cells in your bones') + path('M30,290 L330,290 Q345,350 440,352 Q535,350 550,290 L770,290 L770,520 L30,520 Z', BONE)
b += ''.join(builder(x, 268) for x in (70, 112, 154, 196, 238)) + dissolver(440, 306, 1) + ''.join(osteocyte(x, y) for x, y in ((130, 400), (240, 440), (350, 420), (560, 425), (670, 390))) + ''
out['expl.4'] = b + tx(155, 160, 'builder cells|(osteoblasts)', 26, col=BLUE) + tx(440, 160, 'a dissolver cell|(osteoclast)', 26, col='#c2561f') + tx(400, 560, 'cells inside the bone who sense the load (osteocytes)', 26, col='#7a46ad') + tx(660, 260, 'surface of the bone', 24)
b = head('When a bone bends a tiny bit') + g(path('M-150,-25 Q0,15 150,-25 L150,25 Q0,65 -150,25 Z', BONE), 190, 260) + arr(190, 130, 190, 232) + tx(190, 115, 'load', 26) + circ(190, 278, 24, 'none') + thin(210, 260, 402, 160) + thin(210, 296, 402, 440)
net = [(470, 220), (610, 190), (540, 320), (680, 330), (590, 430)]
z = f'<rect x="380" y="100" width="380" height="420" fill="{BONE}"/>' + ''.join(thin(*net[i], *net[j], '#9fd2f2', 22) for i, j in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4))) + ''.join(thin(*net[i], *net[j], PURP, 4) for i, j in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4)))
z += ''.join(el(x, y, 32, 24, '#9fd2f2') + osteocyte(x, y, .8) for x, y in net)
out['expl.4.0'] = b + clip('c6', '<circle cx="575" cy="310" r="190"/>', z) + '<circle class="o n" cx="575" cy="310" r="190"/>' + tx(190, 400, 'The fluid (blue) gets|pushed through the|fine channels, and the|cells sense it.', 25) + tx(575, 545, 'cells (purple) touching each other', 25)

b = head('Old bone out, new bone in')
for k, t in enumerate(('1. A dissolver cell|takes out old bone|(some weeks)', '2. A pit is left', '3. Builder cells fill it|with new bone|(some months)')):
    x = 35 + k * 250
    b += path(f'M{x},240 L{x+45},240 Q{x+55},310 {x+115},312 Q{x+175},310 {x+185},240 L{x+230},240 L{x+230},400 L{x},400 Z', BONE)
    if k == 0: b += dissolver(x + 115, 262, .85)
    if k == 2: b += path(f'M{x+49},262 L{x+181},262 Q{x+172},310 {x+115},312 Q{x+58},310 {x+49},262 Z', '#ffd9a0') + ''.join(builder(x + 72 + 43 * i, 246) for i in range(3))
    b += tx(x + 115, 450, t, 23)
out['expl.5'] = b + arr(262, 190, 295, 190, INK, 6) + arr(512, 190, 545, 190, INK, 6)

b = head('Bone is a store of calcium') + bone(140, 145, 480, 64, 36) + f'<rect x="330" y="120" width="90" height="390" rx="40" fill="#f7b9ae" class="o"/>' + ''.join(dot(x, y, 7, '#fff') + f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{INK}" stroke-width="2"/>' for x, y in [(130, 250), (150, 280), (125, 310), (152, 340), (132, 370), (145, 220), (360, 200), (390, 300), (365, 420)])
b += arr(190, 260, 320, 260, RED) + arr(320, 370, 190, 370, TEAL) + tx(252, 232, 'out', 25, col=RED) + tx(252, 415, 'back in', 25, col=TEAL) + tx(375, 550, 'blood', 25) + tx(140, 550, 'bone', 25)
b += arr(430, 190, 530, 170, INK, 6) + arr(430, 310, 530, 310, INK, 6) + arr(430, 430, 530, 450, INK, 6)
b += line([(560, 170), (600, 155), (640, 180), (690, 160)], 7, f'stroke="#e0b02a"') + tx(720, 130, 'nerves', 25) + path('M560,310 Q620,270 690,310 Q620,350 560,310 Z', '#d9624f') + tx(720, 280, 'muscles', 25) + path('M615,505 Q545,455 575,425 Q600,405 615,435 Q630,405 655,425 Q685,455 615,505 Z', RED) + tx(725, 470, 'heart', 25) + f'<circle cx="480" cy="560" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/>' + tx(498, 568, 'calcium (drawn very big)', 23, 'start')
out['expl.6'] = b

def shin(x, y1, y2, w=50, k=32): return bone(x, y1, y2, w, k) + rect(x - w / 2 - k * .62, y1 + 40, w + k * 1.24, 13, CART, 5) + rect(x - w / 2 - k * .62, y2 - 53, w + k * 1.24, 13, CART, 5)
b = head('Where a bone grows longer') + shin(150, 125, 490, 60, 38) + tx(150, 565, 'growth plates|(blue)', 24) + circ(150, 171, 34, 'none') + thin(178, 151, 402, 110) + thin(178, 193, 402, 500)
z = f'<rect x="330" y="85" width="300" height="440" fill="{CART}"/>' + f'<rect x="330" y="85" width="300" height="62" fill="{BONE}"/>' + f'<rect x="330" y="425" width="300" height="100" fill="{BONE}"/>' + ''.join(el(x, y, 21, 7 if y < 300 else 12, '#dff1ff') for x in (425, 475, 525, 575) for y in ([172, 192, 212, 232, 252, 272] + [306, 340, 376])) + ''.join(builder(x, 432) for x in (430, 490, 550))
b += clip('c7', '<rect x="400" y="100" width="200" height="410" rx="20"/>', z) + '<rect class="o n" x="400" y="100" width="200" height="410" rx="20"/>'
out['expl.8'] = b + tx(615, 130, 'end of the|bone', 23, 'start') + tx(615, 215, 'new cells|pile up here', 23, 'start') + tx(615, 345, 'older cells|get bigger', 23, 'start') + tx(615, 440, 'builder cells|change it|into bone', 23, 'start') + tx(500, 560, 'one growth plate, magnified', 24)
b = head('One shin bone at three ages')
for x, h, t in ((150, 190, '3 years'), (400, 270, '7 years'), (650, 350, '11 years')): b += shin(x, 500 - h, 500, 40, 26) + tx(x, 550, t)
out['expl.8.0'] = b + dashed([(60, 500), (740, 500)]) + lab(250, 130, 'growth plate', 622, 196, 'middle')

def skull(x, y, baby):
    o = f'M{x},{y-180} Q{x+145},{y-170} {x+140},{y+20} Q{x+125},{y+180} {x},{y+185} Q{x-125},{y+180} {x-140},{y+20} Q{x-145},{y-170} {x},{y-180} Z'
    b = path(o, BONE)
    if baby:
        gap = lambda d, w: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}"/><path d="{d}" fill="none" stroke="#f5b9ab" stroke-width="{w}"/>'
        b = path(o, BONE) + clip('ck', f'<path d="{o}"/>', gap(f'M{x-170},{y-20} Q{x-60},{y-60} {x},{y-60} Q{x+60},{y-60} {x+170},{y-20}', 12) + gap(f'M{x},{y-200} L{x},{y+110}', 12) + gap(f'M{x-160},{y+150} Q{x},{y+70} {x+160},{y+150}', 12) + poly([(x, y - 118), (x + 46, y - 58), (x, y + 2), (x - 46, y - 58)], '#f5b9ab')) + path(o, 'none')
    else:
        zig = lambda x1, y1, x2, y2, n=18: line([(x1 + (x2 - x1) * i / n + (6 if i % 2 else -6) * (y2 != y1 and abs(x2 - x1) < 30), y1 + (y2 - y1) * i / n + (6 if i % 2 else -6) * (abs(x2 - x1) >= 30)) for i in range(n + 1)], 3.5)
        b += zig(x - 135, y - 30, x, y - 62) + zig(x, y - 62, x + 135, y - 30) + zig(x, y - 62, x, y + 100) + zig(x - 112, y + 130, x, y + 100) + zig(x, y + 100, x + 112, y + 130)
    return b
out['expl.9'] = head('Two skulls, seen from above') + g(skull(0, 0, True), 210, 290, .8) + g(skull(0, 0, False), 570, 280, 1) + lab(210, 530, 'pink: soft gaps|between the plates', 210, 252, 'middle') + tx(210, 135, 'a baby', 26) + tx(570, 520, 'a grown-up: the plates|have locked together', 25) + tx(400, 88, 'The face is at the top side of the picture.', 23)

b = head('How a broken bone mends')
for k, t in enumerate(('1. clot|hours', '2. soft callus|2 to 3 weeks', '3. hard callus|4 to 6 weeks', '4. trimmed|months, years')):
    x = 105 + 197 * k
    if k < 2: b += rect(x - 26, 100, 52, 155, BONE, 6) + rect(x - 26, 275, 52, 155, BONE, 6)
    else: b += rect(x - 26, 100, 52, 330, BONE, 6)
    if k == 0: b += path(f'M{x-44},250 Q{x-50},232 {x-20},238 Q{x+10},228 {x+46},244 Q{x+54},270 {x+36},292 Q{x},300 {x-38},290 Q{x-56},275 {x-44},250 Z', '#b3261e')
    if k == 1: b += el(x, 265, 56, 62, CART) + ''.join(thin(x - 34, 230 + 16 * i, x + 34, 238 + 16 * i, '#d99a86', 4) for i in range(5))
    if k == 2: b += path(f'M{x-26},200 Q{x-60},235 {x-58},265 Q{x-60},295 {x-26},330 L{x+26},330 Q{x+60},295 {x+58},265 Q{x+60},235 {x+26},200 Z', '#ead7a6') + thin(x - 14, 262, x + 14, 268, '#b98d4e', 3)
    b += tx(x, 475, t, 24)
out['expl.10'] = b + tx(400, 560, 'the times are for a child\'s forearm, counted from the break', 24)

def knee(x, y, worn=False, s=1):
    c = 7 if worn else 20
    b = path('M-105,-210 L105,-210 L105,-95 Q150,-70 135,-25 Q110,0 60,-8 Q0,-30 -60,-8 Q-110,0 -135,-25 Q-150,-70 -105,-95 Z', BONE)
    b += path(f'M-140,-40 Q-120,{-4} -60,-10 Q0,-32 60,-10 Q120,-4 140,-40 L140,{-40+c} Q118,{-4+c} 60,{-10+c} Q0,{-32+c} -60,{-10+c} Q-118,{-4+c} -140,{-40+c} Z', CART)
    up = -24 if worn else 0
    b += g(path('M-130,40 Q0,20 130,40 Q140,85 100,110 L95,230 L-95,230 L-100,110 Q-140,85 -130,40 Z', BONE) + path(f'M-132,{42-c} Q0,{22-c} 132,{42-c} L132,42 Q0,22 -132,42 Z', CART), 0, up)
    fl = f'M-150,-60 Q-178,0 -150,62 L-130,42 Q-120,{42-c} 0,{26-c} Q120,{42-c} 130,42 L150,62 Q178,0 150,-60 L138,-30 Q118,{-2+c} 60,{-8+c} Q0,{-30+c} -60,{-8+c} Q-118,{-2+c} -138,-30 Z'
    return g(path(fl, '#fbf0a8') + b + ''.join(path(f'M{k*152},-85 Q{k*200},0 {k*132},95 L{k*150},100 Q{k*225},0 {k*170},-90 Z', '#e9ded0') for k in (-1, 1)), x, y, s)
kl = lambda worn=False: lab(640, 150, 'thigh bone', 470, 150) + lab(600, 250, 'cartilage, thin|and rough' if worn else 'cartilage cap', 500, 292) + lab(640, 480, 'shin bone', 460, 470)
out['expl.11'] = head('Inside a knee, seen from the front') + knee(390, 320) + kl() + lab(640, 355, 'a thin layer|of fluid', 402, 332) + lab(170, 250, 'ligament', 205, 300, 'end') + lab(170, 400, 'closed bag', 232, 352, 'end')
out['term.28'] = head('Fluid inside a knee') + knee(390, 320) + lab(640, 300, 'synovial|fluid', 402, 332) + lab(640, 150, 'thigh bone', 470, 150) + lab(640, 480, 'shin bone', 460, 470)
out['term.46'] = head('Worn cartilage in a knee') + knee(390, 320, True) + kl(True) + tx(100, 300, 'the bones|are closer|together', 25)

def elbow(a2, ghost=False):
    fo = path('M-10,-52 Q-58,-46 -58,0 Q-58,52 -6,58 L40,34 L285,26 Q310,0 285,-24 L48,-30 Q40,-6 10,40 Q-34,34 -34,0 Q-34,-30 -2,-34 Z', BONE)
    fo = path('M52,-34 L300,-26 Q325,0 300,24 L40,40 Q0,72 -42,44 Q-66,20 -58,-18 L-40,-14 Q-38,24 0,38 Q36,26 40,-10 Z', BONE)
    return g(fo, 0, 0, 1, a2)
b = head('The elbow is a hinge') + g(path('M-36,-300 L36,-300 L36,-60 Q46,-30 38,0 A38,38 0 1 1 -38,0 Q-46,-30 -36,-60 Z', DARK), 300, 400) + g(f'<g opacity=".3">{elbow(-62)}</g>', 300, 400) + g(elbow(0), 300, 400) + circ(300, 400, 15, '#fff6e0')
out['expl.12'] = b + arc(300, 400, 365, -8, -50) + lab(60, 190, 'upper arm|bone', 264, 190, 'start') + lab(50, 480, 'spool-shaped|end', 290, 412, 'start') + lab(420, 500, 'notch that fits around it', 330, 452) + tx(480, 560, 'forearm bone swings in one line', 25)
b = head('The top two bones of the neck')
b += arc(250, 260, 150, 200, 340, RED, 7, True) + path('M110,250 Q250,190 390,250 Q420,290 390,320 Q250,380 110,320 Q80,290 110,250 Z', BONE) + el(250, 284, 62, 27, '#fff6e0')
b += path('M232,470 L232,370 Q250,345 268,370 L268,470 Z', DARK) + path('M100,470 Q250,420 400,470 Q420,510 380,530 Q250,560 120,530 Q80,510 100,470 Z', DARK) + dashed([(250, 345), (250, 290)], RED, 5)
out['expl.12.0'] = b + lab(480, 250, 'first bone: a ring.|Your skull rests on it.', 380, 280) + lab(480, 380, 'the peg goes up|into the ring', 262, 400) + lab(480, 510, 'second bone', 380, 500) + tx(640, 130, 'The ring turns|around the peg.', 25, col=RED)

b = head('Two ball and socket joints')
b += path('M70,150 L150,140 Q150,175 152,215 Q158,262 172,290 L120,330 L60,300 Z', DARK) + circ(212, 205, 62, BONE) + path('M180,258 L238,262 L262,470 L214,476 Z', BONE) + circ(212, 205, 62, BONE) + f'<path d="M182,250 L240,250 L243,275 L186,275 Z" fill="{BONE}"/>' + path('M150,142 Q146,205 166,262', 'none', 9, BLUE)
b += path('M440,110 L640,110 Q690,160 690,210 L650,235 A82,82 0 1 0 500,235 L450,215 Q430,160 440,110 Z', DARK) + circ(575, 205, 68, BONE) + path('M560,262 L612,255 L650,310 L640,480 L585,480 L590,330 Z', BONE) + circ(575, 205, 68, BONE) + f'<path d="M566,255 L610,250 L618,272 L574,284 Z" fill="{BONE}"/>' + path('M502,233 A80,80 0 1 1 648,233', 'none', 9, BLUE)
out['expl.13'] = b + tx(200, 520, 'shoulder: shallow cup,|big swing, slips out easily', 23) + tx(600, 520, 'hip: deep cup,|smaller swing, steady', 23) + arc(212, 225, 190, 62, -48, RED, 7, True) + arc(575, 205, 205, 52, 20, RED, 7, True) + lab(350, 400, 'the cups|are blue', 172, 262, 'start', 24)

def forearm(x, cross):
    b = limb([(x, 130), (x, 430)], 120, '#dfb48f')
    if not cross: b += limb([(x - 24, 130), (x - 24, 420)], 20, BONE) + limb([(x + 28, 130), (x + 28, 420)], 24, '#ffd27a')
    else: b += limb([(x - 24, 130), (x - 24, 420)], 20, BONE) + limb([(x + 28, 130), (x + 16, 220), (x - 44, 360), (x - 58, 420)], 24, '#ffd27a')
    t = 1 if not cross else -1
    return b + rect(x - 48, 440, 96, 70, SKIN, 20) + ''.join(limb([(x - 34 + 22 * i, 508), (x - 34 + 22 * i, 548)], 14) for i in range(4)) + limb([(x + t * 44, 460), (x + t * 78, 498)], 16)
out['expl.14'] = head('Turning your palm over') + forearm(220, False) + forearm(560, True) + tx(390, 160, 'elbow end', 24) + tx(90, 480, 'palm up', 25) + tx(700, 480, 'palm down', 25) + tx(390, 300, 'yellow bone:|on the side|of the thumb.|It rolls over|the other one.', 24)

def knuckle(x, y, gap, bub):
    b = g(path('M-60,-170 L60,-170 L60,-60 Q95,-40 80,0 Q0,40 -80,0 Q-95,-40 -60,-60 Z', BONE) + path('M-82,-6 Q0,34 82,-6 L80,-22 Q0,18 -80,-22 Z', CART), x, y)
    b2 = g(path('M-70,20 Q0,62 70,20 Q82,50 55,75 L50,180 L-50,180 L-55,75 Q-82,50 -70,20 Z', BONE) + path('M-72,16 Q0,58 72,16 L72,32 Q0,74 -72,32 Z', CART), x, y + gap)
    return path(f'M{x-88},{y-40} Q{x-118},{y+20+gap/2} {x-78},{y+62+gap} L{x+78},{y+62+gap} Q{x+118},{y+20+gap/2} {x+88},{y-40} Z', '#cfe9f7') + b + b2 + (el(x, y + 34 + gap / 2, 34, 11, '#2c3350') if bub else '')
out['expl.15'] = head('Inside a knuckle') + knuckle(210, 260, 4, False) + knuckle(560, 240, 42, True) + arr(560, 470, 560, 540) + tx(400, 515, 'pull', 26, col=RED) + tx(210, 515, 'before', 26) + lab(690, 200, 'joint|fluid', 645, 280) + lab(690, 360, 'bubble|of gas', 590, 296) + tx(700, 480, 'pop!', 32, col=RED)

b = head('Food for your bones') + circ(400, 320, 240, STEEL) + circ(400, 320, 212, '#e9edf3')
b += circ(290, 230, 52, '#7a4a35') + tx(290, 312, 'ragi mudde', 23) + tx(290, 338, 'calcium', 23, col=TEAL) + el(505, 225, 58, 40, STEEL) + el(505, 222, 46, 29, YEL) + tx(505, 300, 'dal', 23) + tx(505, 326, 'protein', 23, col=RED)
b += ''.join(el(255 + (i % 3) * 26, 382 + (i // 3) * 20, 16, 10, GREEN, 30 * i) for i in range(6)) + tx(322, 440, 'drumstick leaves', 23) + tx(322, 466, 'calcium', 23, col=TEAL)
b += el(520, 385, 56, 36, STEEL) + el(520, 382, 46, 27, '#fff') + tx(520, 444, 'curd', 23) + tx(520, 470, 'both', 23, col='#7a46ad') + circ(412, 322, 32, '#d9a25a') + ''.join(dot(412 + 18 * math.cos(i), 322 + 18 * math.sin(i), 3.5, '#fff') for i in range(7))
out['expl.16'] = b + tx(412, 382, 'til laddu', 23) + tx(412, 408, 'calcium', 23, col=TEAL)
b = head('Calcium in milligrams') + thin(250, 490, 250, 100)
for y, v, n, f in ((140, 240, 'one glass of milk|(200 millilitres)', '#fff'), (270, 340, 'ragi flour|(100 grams)', '#a5714f'), (400, 850, 'needed in a day|(10 to 12 years)', YEL)): b += rect(250, y - 32, v * .5, 64, f, 3) + tx(238, y - 3, n, 23, 'end') + tx(250 + v * .5 + 14, y + 9, str(v), 28, 'start')
out['expl.16.0'] = b + tx(400, 555, 'Each bar is as long as its number.', 24)

b = head('From sunshine to bone')
xs = (90, 245, 400, 555, 710)
b += circ(90, 190, 42, YEL) + ''.join(thin(90 + 52 * math.cos(a), 190 + 52 * math.sin(a), 90 + 70 * math.cos(a), 190 + 70 * math.sin(a), '#e0a020', 6) for a in [k * math.pi / 4 for k in range(8)])
b += rect(190, 160, 110, 24, SKIN, 6) + rect(190, 184, 110, 46, '#e9a08c', 6) + dot(245, 207, 12, '#e08a1e') + path('M350,150 L440,150 Q455,175 430,178 L375,178 Q355,190 375,202 L430,202 Q455,212 430,228 L350,228', 'none', 16, '#e58f86') + rect(510, 150, 90, 84, '#f7b9ae', 30) + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>' for x, y in ((535, 175), (560, 200), (575, 172))) + bone(710, 120, 260, 30, 20)
for x, t in zip(xs, ('The Sun|sends UVB|rays', 'Skin makes|vitamin D', 'Vitamin D|helps the gut|to take in|calcium', 'Calcium|goes into|the blood', 'Cells use it|to make|hard bone')): b += tx(x, 330, t, 23)
out['expl.17'] = b + ''.join(arr(x + 62 + (14 if i == 0 else 0), 270, x + 96, 270, INK, 6) for i, x in enumerate(xs[:4]))
b = head('Sitting behind a closed window') + circ(90, 130, 44, YEL) + rect(380, 90, 26, 400, '#bfe3f5', 3) + arr(150, 190, 620, 190, '#e0a020', 10) + arr(150, 350, 372, 350, '#7a46ad', 10) + tx(250, 165, 'light you can see', 24) + tx(250, 325, 'UVB', 26, col='#7a46ad') + line([(425, 330), (460, 370)], 8, f'stroke="{RED}"') + line([(460, 330), (425, 370)], 8, f'stroke="{RED}"') + tx(640, 360, 'almost all of it|is stopped', 25) + tx(690, 180, 'goes|through', 25) + tx(393, 530, 'window glass', 25) + tx(640, 470, 'So no vitamin D|is made here.', 25)
out['expl.17.0'] = b
out['term.36'] = b.replace('Sitting behind a closed window', 'UVB, one kind of ultraviolet ray').replace('So no vitamin D', '').replace('is made here.', '')

def skipper(x, y, s=1):
    rope = f'<path d="M-62,-170 Q-190,-470 0,-470 Q190,-470 62,-170" fill="none" stroke="{RED}" stroke-width="6"/>'
    k = limb([(-16, -120), (-24, -66), (-20, -14)], 24, PANT) + limb([(16, -120), (24, -66), (20, -14)], 24, PANT) + limb([(-20, -8), (-32, -6)], 13) + limb([(20, -8), (32, -6)], 13)
    a = limb([(-28, -218), (-50, -180), (-62, -168)], 16) + limb([(28, -218), (50, -180), (62, -168)], 16)
    f = circ(0, -290, 38, SKIN) + f'<path d="M-38,-292 A38,38 0 0 1 38,-292 Q18,-316 0,-314 Q-18,-316 -38,-292 Z" fill="{HAIR}"/>' + limb([(-40, -285), (-48, -250)], 10, HAIR) + limb([(40, -285), (48, -250)], 10, HAIR) + dot(-13, -286, 4) + dot(13, -286, 4) + f'<path d="M-12,-270 Q0,-260 12,-270" fill="none" stroke="{INK}" stroke-width="3"/>'
    return g(rope + k + a + limb([(0, -250), (0, -240)], 18) + limb([(0, -208), (0, -135)], 54, SHIRT) + f, x, y, s)
b = head('What loads your bones more?') + rect(25, 80, 440, 490, '#e4f2d6', 16) + rect(485, 80, 290, 490, '#e3f0fa', 16) + tx(245, 125, 'more: you land hard', 25) + tx(630, 125, 'less: you are held up', 25)
b += skipper(125, 440, .58) + tx(125, 500, 'skipping', 25) + g(stand(0, 0, 1, [(40, -240), (80, -270)], [(-40, -230), (-75, -195)], 18, 20), 265, 440, .62) + tx(265, 500, 'jumping', 25) + g(stand(0, 0, 1, [(45, -215), (85, -240)], [(-35, -205), (-10, -160)], 26, 0), 380, 440, .62) + circ(432, 426, 15, '#fff') + tx(385, 500, 'football', 25)
b += g(f'<path d="M500,270 Q530,255 560,270 T620,270 T680,270 T740,270 T765,270 L765,330 L500,330 Z" fill="#9fd2f2"/>' + limb([(560, 262), (660, 275)], 24, SHIRT) + limb([(660, 275), (730, 282)], 14) + limb([(570, 262), (530, 232), (512, 262)], 13) + circ(548, 242, 20, SKIN) + tx(630, 358, 'swimming', 25), 0, -62)
b += circ(560, 480, 36, 'none') + circ(700, 480, 36, 'none') + line([(560, 480), (610, 480), (680, 432), (600, 432), (560, 480)], 5) + line([(610, 480), (594, 424)], 5) + line([(700, 480), (676, 418), (692, 412)], 5) + limb([(594, 412), (634, 440), (612, 478)], 12, PANT) + limb([(596, 408), (620, 366)], 20, SHIRT) + limb([(620, 372), (656, 394), (684, 412)], 9) + circ(630, 342, 15, SKIN) + tx(630, 555, 'cycling', 25)
out['expl.18'] = b.replace('M500,270', 'M500,270')
b = head('How much bone you have through life') + thin(110, 480, 750, 480, INK, 5) + thin(110, 480, 110, 100, INK, 5) + f'<path d="M110,450 C170,390 220,190 300,160 Q340,148 420,160 Q560,200 740,320" fill="none" stroke="{BLUE}" stroke-width="9"/>' + ''.join(thin(110 + a * 7.8, 480, 110 + a * 7.8, 492) + tx(110 + a * 7.8, 520, str(a), 24) for a in range(0, 81, 20)) + tx(430, 565, 'age in years', 25) + g(tx(0, 0, 'amount of bone', 25), 75, 290, 1, -90)
out['expl.18.0'] = b + dot(188, 300, 11, RED) + lab(330, 360, 'you are about here', 196, 302, 'start', 25) + tx(330, 125, 'most bone: in the twenties', 25) + tx(670, 195, 'slowly less', 25)

wall = lambda x: rect(x, 60, 34, 500, '#d8cdb8', 0)
b = wall(210) + rect(0, 556, 800, 50, '#d9c3a0', 0) + stand(292, 556)
for px, py in ((252, 234), (262, 318), (262, 404), (262, 546)): b += dot(px - 4, py, 9, RED)
pose = b
b += f'<path d="M298,238 L298,405" stroke="{INK}" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/>'
out['expl.19'] = big(400, 42, 'Standing tall at a wall', 30) + b + tx(470, 245, 'ear', 26, 'start') + thin(460, 236, 306, 238) + tx(470, 312, 'shoulder', 26, 'start') + thin(460, 303, 306, 303) + tx(470, 414, 'hip', 26, 'start') + thin(460, 405, 306, 405) + tx(190, 242, 'back of head', 24, 'end') + tx(190, 326, 'shoulder blades', 24, 'end') + tx(190, 412, 'bottom', 24, 'end') + tx(190, 548, 'heels', 24, 'end')
desk = rect(440, 320, 290, 16, WOOD, 4) + rect(700, 336, 16, 220, WOOD, 3) + book(520, 290, 130, 30, BLUE) + book(530, 262, 110, 28, RED) + g(rect(0, -70, 12, 84, GREEN, 3), 560, 248, 1, 18)
sit = rect(0, 556, 800, 50, '#d9c3a0', 0) + desk + sitting(300, 556)
out['expl.19.0'] = head('Sitting so that the chair holds you') + sit + lab(40, 480, 'feet flat', 352, 540, 'start') + lab(125, 290, 'lower back|against the chair', 234, 392, 'middle', 24) + lab(610, 110, 'book raised, so the|head stays up', 582, 184, 'middle', 24)
out['setup.a2.0'] = pose + tx(560, 300, 'Touch the wall|with these|four places.', 27)
out['setup.a2.3'] = sit

b = head('Inside a bone: strong and weak')
for x, th, gp, t in ((50, 17, (), 'strong: thick bars,|all joined'), (430, 6, (3, 9, 14, 19, 22, 28, 33), 'osteoporosis: thin bars,|some broken')): b += rect(x, 90, 320, 360, '#f6d5cd', 8) + clip(f'cm{x}', f'<rect x="{x}" y="90" width="320" height="360" rx="8"/>', mesh(x, 90, 320, 360, 4, 4, th, '#c79a55', gp)) + f'<rect class="o n" x="{x}" y="90" width="320" height="360" rx="8"/>' + tx(x + 160, 500, t, 25)
out['expl.21'] = b
def legs(x, bow):
    b = path(f'M{x-90},110 Q{x},80 {x+90},110 Q{x+80},170 {x},165 Q{x-80},170 {x-90},110 Z', DARK)
    for k in (-1, 1):
        o = k * bow
        for (xa, ya), (xb, yb), w in (((x + k * 62, 150), (x + k * 48 + o * .9, 315), 26), ((x + k * 48 + o * .9, 340), (x + k * 40, 510), 22)):
            mx, my = (xa + xb) / 2 + o * .55, (ya + yb) / 2; d = f'M{xa},{ya} Q{mx},{my} {xb},{yb}'
            b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{BONE}" stroke-width="{w}" stroke-linecap="round"/>'
        b += el(x + k * 48 + o * .9, 328, 24, 15, BONE) + limb([(x + k * 42, 518), (x + k * 62, 524)], 14, BONE)
    return b
b = head('Leg bones of two children, from the front') + legs(220, 0) + legs(580, 62) + tx(220, 575, 'bones that got hard', 25) + tx(580, 575, 'rickets: soft bones that bent', 25)
out['expl.21.0'] = b; out['term.41'] = b

def brain(x, y, s=1): return g(path('M-70,20 Q-95,-20 -60,-45 Q-40,-80 5,-65 Q50,-80 70,-40 Q95,-10 65,20 Q40,40 0,28 Q-40,42 -70,20 Z', '#f3b3c0') + path('M-40,-20 Q-20,-40 0,-20 Q20,0 40,-20', 'none', 3) + path('M-45,5 Q-20,-8 0,8 Q25,18 45,2', 'none', 3), x, y, s)
b = head('Do bones send messages too?') + bone(150, 135, 500, 70, 38) + arr(240, 220, 480, 150, INK, 7) + arr(240, 320, 480, 320, INK, 7) + arr(240, 420, 480, 490, INK, 7) + q(360, 165, 54) + q(360, 300, 54) + q(360, 440, 54)
b += path('M520,160 Q540,115 600,130 Q680,140 730,120 Q745,150 690,165 Q600,185 560,185 Q525,190 520,160 Z', '#f0c36a') + tx(630, 225, 'pancreas', 25) + path('M520,320 Q620,265 720,320 Q620,375 520,320 Z', '#d9624f') + tx(630, 395, 'muscle', 25) + brain(620, 490) + tx(620, 560, 'brain', 25)
out['expl.22'] = b + tx(150, 575, 'bone', 25)
b = head('Curved lines in a bone and in a crane') + g(shape.replace('<path', f'<path class="o" fill="{DARK}"') + clip('c8', inner, f'<rect x="50" y="80" width="330" height="500" fill="{PAPER}"/>' + ''.join(f'<path d="M{100+k*26},{70+k*6} Q{150+k*22},{230+k*12} {202+k*4},{480-k*22}" fill="none" stroke="{BLUE}" stroke-width="5"/><path d="M{330-k*6},{150+k*36} Q{220-k*8},{70+k*34} {70+k*16},{170+k*30}" fill="none" stroke="{RED}" stroke-width="4"/>' for k in range(8))) + inner.replace('<path', '<path class="o n"'), 20, 0, .95)
cr = 'M600,540 L600,330 Q600,180 470,150 L462,118 Q720,110 720,330 L720,540 Z'
b += path(cr, '#dfe4ea') + clip('c9', f'<path d="{cr}"/>', ''.join(f'<path d="M{612+k*14},560 L{612+k*14},340 Q{610+k*14},{190-k*9} 455,{146-k*4}" fill="none" stroke="{BLUE if k < 4 else RED}" stroke-width="4"/>' for k in range(8)) + ''.join(f'<path d="M{500+k*32},{90+k*6} Q{600+k*10},{210+k*30} {590+k*4},{300+k*40}" fill="none" stroke="{RED}" stroke-width="3"/>' for k in range(6))) + path(cr, 'none') + line([(472, 145), (472, 240)], 5) + rect(445, 240, 54, 44, WOOD, 3)
out['expl.23'] = b + tx(200, 575, 'top of a thigh bone', 25) + tx(640, 575, 'a crane with a bent arm', 25)
b = head('A new hip') + path('M230,90 L600,90 Q640,160 600,230 L540,250 A112,112 0 1 0 330,250 L250,240 Q200,160 230,90 Z', DARK) + path('M330,246 A108,108 0 1 1 540,246 L515,236 A84,84 0 1 0 355,236 Z', '#fff') + path('M505,300 L560,285 L640,330 L630,570 L530,570 L530,360 Z', BONE)
b += path('M460,262 L492,246 L570,330 L590,350 L586,500 L574,540 L562,500 L556,366 Z', '#9aa3b2') + circ(435, 220, 78, '#b9c1cd')
out['expl.23.0'] = b + lab(20, 330, 'plastic cup', 338, 232, 'start') + lab(20, 420, 'metal ball', 400, 262, 'start') + lab(20, 510, 'metal stem, inside|the thigh bone', 570, 470, 'start') + tx(690, 150, 'hip bone', 25)

# ---- steps
b = head('One sheet for each shape') + rect(40, 180, 170, 240, PAPER, 2) + tx(125, 460, 'one A4 sheet', 25) + arr(230, 300, 300, 300, INK, 7) + flat(340, 150, 300) + tx(490, 205, 'flat strip', 26) + tube(340, 300, 300, 7) + tx(490, 352, 'thin roll', 26) + tube(345, 450, 295, 26) + tx(490, 520, 'thumb-thick tube', 26)
out['setup.e1.0'] = b
b = head('Start from a long side of the sheet')
for x, t in ((40, 'fold in half,|3 times'), (300, 'roll around|something thin'), (560, 'roll around|a thick marker')): b += rect(x, 130, 200, 290, PAPER, 2) + tx(x + 100, 492, t, 25)
b += ''.join(dashed([(40 + 25 * i, 130), (40 + 25 * i, 420)], '#9aa0ae') for i in (2, 4, 6)) + dashed([(140, 130), (140, 420)], RED, 5) + arc(140, 200, 60, 180, 350) + limb([(312, 105), (312, 445)], 6, '#b9c1cd') + arr(325, 270, 395, 270) + limb([(582, 120), (582, 430)], 34, '#3d6fa8') + rect(565, 96, 34, 40, INK, 5) + arr(612, 270, 685, 270)
out['setup.e1.1'] = b + tx(400, 560, 'Every beam is as long as the long side: 29.7 centimetres.', 24)
def chairs(beam, n=2): return rect(0, 540, 800, 60, '#e6d3b0', 0) + chair(130, 540, 1, 300, 200) + chair(670, 540, -1, 300, 200) + beam + rect(385, 262, 30, 24, '#e8a0b8', 3) + line([(388, 280), (365, 330)], 5) + line([(412, 280), (435, 330)], 5) + bag(400, 330, 104, 96, n) + rect(300, 510, 200, 36, '#b8d8a8', 16)
bm = chairs(tube(180, 228, 440, 13), 2)
bm = rect(0, 540, 800, 60, '#e6d3b0', 0) + chair(130, 540, 1, 290, 250) + chair(670, 540, -1, 290, 250) + tube(150, 234, 500, 14) + rect(380, 216, 40, 38, '#e8a0b8', 3) + line([(386, 252), (362, 322)], 6) + line([(414, 252), (438, 322)], 6) + bag(400, 325, 110, 100, 2) + rect(300, 506, 200, 38, '#b8d8a8', 16)
out['setup.e1.2'] = tx(400, 60, 'gap of 20 centimetres', 27) + dashed([(255, 85), (255, 225)]) + dashed([(545, 85), (545, 225)]) + arr(400, 90, 262, 90, INK, 5) + arr(400, 90, 538, 90, INK, 5) + bm + lab(650, 165, 'paper beam', 620, 228, 'middle') + lab(400, 165, 'strip of cloth', 400, 220, 'middle') + tx(400, 585, 'cushion', 25)
out['setup.e1.3'] = head('How many notebooks?') + table(40, 110, 720, 380, ('shape', 'try 1', 'try 2', 'try 3', 'middle'), ('flat strip', 'thin roll', 'thumb-thick|tube'), 24, 210).replace('NaN', '')
out['setup.e1.4'] = head('Look straight at the ends') + limb([(60, 480), (170, 330)], 46) + circ(230, 270, 78, PAPER) + circ(230, 270, 66, '#d9d2c0') + limb([(150, 340), (196, 332)], 24) + tx(230, 160, 'the tube', 26) + limb([(740, 480), (640, 330)], 46) + rect(470, 250, 190, 30, PAPER, 2) + ''.join(thin(474, 250 + 30 * i / 8, 656, 250 + 30 * i / 8, '#9aa0ae', 2) for i in range(1, 8)) + limb([(650, 340), (610, 292)], 24) + tx(565, 160, 'the flat strip', 26) + tx(400, 560, 'Draw both on paper.', 26)

def jar(x, y, f, lid=True, bubbles=False, w=150, h=220):
    b = f'<rect x="{x}" y="{y+40}" width="{w}" height="{h-40}" rx="16" fill="{f}"/>' + f'<rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/>' + g(bone(0, -52, 52, 15, 11), x + w / 2, y + 140, 1, 70)
    if bubbles: b += ''.join(f'<circle cx="{x + 30 + (i * 37) % (w - 50)}" cy="{y + 70 + (i * 53) % 110}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' for i in range(12))
    return b + (g(rect(-w / 2 - 6, -18, w + 12, 20, '#d9482f', 5), x + w / 2, y - 4, 1, -5) if lid else '')
shelf = rect(60, 420, 680, 22, WOOD, 3)
out['setup.e2.0'] = head('One bone in each jar') + jar(180, 198, VIN) + jar(470, 198, '#cfe9f7') + shelf + tx(255, 490, 'vinegar', 27) + tx(545, 490, 'water', 27) + tx(400, 560, 'The lids only rest on top, so that gas can get out.', 25)
out['setup.e2.1'] = head('Look on days 2, 3 and 4') + g(jar(40, 198, VIN) + jar(240, 198, '#cfe9f7'), 0, 0) + rect(30, 420, 400, 22, WOOD, 3) + tx(115, 490, 'vinegar', 25) + tx(315, 490, 'water', 25) + rect(470, 120, 290, 330, PAPER, 6) + ''.join(tx(490, 180 + 100 * i, f'Day {2+i}:', 26, 'start') + thin(590, 182 + 100 * i, 740, 182 + 100 * i, '#9cc4dd') + thin(490, 222 + 100 * i, 740, 222 + 100 * i, '#9cc4dd') for i in range(3)) + tx(615, 500, 'what I see', 25)
holdb = lambda w: limb([(-185, 50), (-105, 10)], 44) + limb([(185, 50), (105, 10)], 44) + g(bone(0, -115, 115, 24, 17), 0, 0, 1, 90) + limb([(-120, 8), (-82, -16)], 16) + limb([(120, 8), (82, -16)], 16)
out['setup.e2.2'] = head('Try to bend each bone gently') + ''.join(g(holdb(0), x, 300, .85) + tx(x, 400, w, 26) + q(x, 245, 60) for x, w in ((205, 'from the vinegar'), (595, 'from the water')))

b = head('Three movements to compare') + rect(50, 130, 150, 320, WOOD, 3) + path('M50,130 L165,165 L165,485 L50,450 Z', '#dbb17c') + circ(148, 320, 7, YEL) + ''.join(rect(42, y, 18, 36, STEEL, 2) for y in (170, 390)) + arr(185, 300, 240, 265) + tx(120, 560, 'a door', 26)
b += limb([(330, 180), (330, 330)], 40) + limb([(330, 330), (440, 330)], 34) + g(f'<g opacity=".35">{limb([(330, 330), (400, 245)], 34)}</g>', 0, 0) + arc(330, 330, 145, -5, -48) + tx(390, 560, 'your elbow', 26)
out['setup.a1.0'] = b + g(stand(0, 0, 1, [(45, -300), (80, -345)]), 640, 520, .95) + arc(640, 278, 145, 140, -200 + 20, RED, 7) + tx(640, 560, 'your whole arm', 26)
def leg(): return limb([(0, 0), (0, 90)], 34, PANT)
b = ''
cells = [(140, 150), (400, 150), (660, 150), (140, 420), (400, 420), (660, 420)]
ttl = ('1. finger', '2. knee', '3. leg, from the hip', '4. head, left and right', '5. palm, up and down', '6. whole arm')
b += limb([(80, 190), (130, 180)], 46) + limb([(130, 165), (185, 150), (188, 205)], 20) + arc(172, 160, 75, -70, 20)
b += limb([(330, 110), (430, 125)], 36, PANT) + limb([(430, 125), (425, 220)], 28) + limb([(425, 222), (455, 222)], 14) + g(f'<g opacity=".35">{limb([(430, 125), (510, 180)], 28)}</g>', 0, 0) + arc(430, 125, 92, 75, 38, both=True)
b += limb([(650, 60), (650, 100)], 50, SHIRT) + limb([(650, 120), (640, 225)], 26, PANT) + limb([(650, 120), (715, 205)], 26, PANT) + arc(650, 120, 120, 75, 20, both=True)
b += circ(140, 410, 52, SKIN) + f'<path d="M88,408 A52,52 0 0 1 192,408 Q166,374 140,378 Q114,374 88,408 Z" fill="{HAIR}"/>' + dot(122, 416, 5) + dot(158, 416, 5) + thin(126, 438, 154, 438) + arc(140, 400, 82, 205, 335, both=True)
b += limb([(310, 420), (400, 420)], 34) + rect(400, 392, 66, 56, SKIN, 14) + ''.join(limb([(462, 402 + 13 * i), (492, 402 + 13 * i)], 9) for i in range(4)) + limb([(420, 394), (446, 370)], 12) + arc(360, 420, 52, -140, -40 + 360 - 360, both=True)
b += limb([(640, 400), (640, 460)], 50, SHIRT) + circ(640, 350, 24, SKIN) + limb([(640, 392), (700, 352)], 18) + arc(640, 392, 98, 60, -75, both=True)
for (x, y), t in zip(cells, ttl): b += tx(x, y + 120 if y < 200 else y + 110, t, 23)
out['setup.a1.1'] = b + thin(270, 30, 270, 560, '#d9c3a0') + thin(535, 30, 535, 560, '#d9c3a0') + thin(20, 292, 780, 292, '#d9c3a0')
b = head('Pick one more joint') + limb([(70, 420), (140, 320)], 56) + rect(100, 210, 100, 120, SKIN, 26) + ''.join(limb([(118 + 22 * i, 215), (118 + 22 * i, 150)], 14) for i in range(4)) + limb([(192, 290), (238, 235)], 18) + circ(196, 288, 26, 'none') + tx(150, 490, 'thumb', 26)
b += limb([(400, 150), (400, 340)], 40) + limb([(405, 362), (480, 372)], 32) + circ(402, 346, 34, 'none') + tx(420, 490, 'ankle', 26) + face(660, 270, 90, 1, '') + circ(655, 318, 24, 'none') + tx(660, 490, 'jaw', 26) + q(250, 190) + q(500, 260) + q(560, 180)
out['setup.a1.2'] = b


BK = (RED, BLUE, GREEN, YEL)
out['setup.a2.1'] = head('Two stacks of four books') + rect(0, 440, 800, 170, '#e6d3b0', 0) + ''.join(book(70, 400 - 40 * i, 180, 40, c) for i, c in enumerate(BK)) + book(330, 400, 180, 40, RED) + ''.join(g(book(0, 0, 180, 40, c), 620 + 46 * i, 440, 1, -90) for i, c in enumerate(BK[1:])) + tx(160, 490, 'each one exactly|above the last', 25) + tx(420, 490, 'the first book of|the second stack', 25) + tx(685, 490, 'three more|to add', 25)
bt = lambda x, y: rect(x - 20, y - 50, 40, 100, '#9fd2f2', 10) + rect(x - 10, y - 66, 20, 18, RED, 3)
out['setup.a2.2'] = head('The same bottle, close and far') + rect(0, 540, 800, 60, '#e6d3b0', 0) + bt(262, 330) + stand(200, 540, 1, [(215, 350), (258, 335)]) + bt(645, 285) + stand(500, 540, 1, [(560, 285), (638, 290)]) + tx(200, 585, '30 seconds', 26) + tx(540, 585, 'up to 30 seconds', 26)
b = ''.join(rect(x, y, 376, 276, f, 12) for x, y, f in ((16, 16, '#fbe9c6'), (408, 16, '#e3f0fa'), (16, 308, '#e4f2d6'), (408, 308, '#f9e0e6')))
b += rect(75, 50, 18, 195, '#b9a98a', 0) + g(stand(0, 0), 122, 245, .56) + tx(262, 130, '1. wall stand|10 breaths', 24) + g(stand(0, 0, 1, [(6, -330), (10, -385)], None, 0, 16), 480, 250, .53) + tx(640, 130, '2. mountain|pose|5 breaths', 24)
def cat(x, y, up): return limb([(x - 55, y - 62), (x - 55, y - 10), (x - 92, y - 8)], 15, PANT) + limb([(x + 55, y - 65), (x + 55, y - 8)], 13) + f'<path d="M{x-55},{y-68} Q{x},{y-68+(-62 if up else 44)} {x+55},{y-70}" fill="none" stroke="{INK}" stroke-width="33"/><path d="M{x-55},{y-68} Q{x},{y-68+(-62 if up else 44)} {x+55},{y-70}" fill="none" stroke="{SHIRT}" stroke-width="26"/>' + circ(x + 84, y - (52 if up else 96), 20, SKIN) + f'<path d="M{x+66},{y-(58 if up else 102)} A20,20 0 0 1 {x+100},{y-(62 if up else 106)} Z" fill="{HAIR}"/>'
b += g(cat(0, 0, True), 122, 455, .8) + g(cat(0, 0, False), 292, 455, .8) + tx(204, 510, '3. cat and cow, 10 times', 24) + tx(118, 550, 'back up', 23) + tx(290, 550, 'back dips', 23) + g(stand(0, 0, 1, [(45, -240), (85, -290)], [(-45, -240), (-85, -290)], 24, 30), 500, 545, .58) + arr(590, 520, 590, 420) + tx(680, 450, '4. twenty|jumps', 24)
out['setup.a2.4'] = b

pen = lambda x, y, f=YEL, r=-40, s=1: g(rect(-70, -9, 120, 18, f, 2) + poly([(50, -9), (78, 0), (50, 9)], '#f3dcb8') + poly([(69, -3), (78, 0), (69, 3)], INK), x, y, s, r)
out['setup.a3.0'] = head('Sort your own foods') + rect(90, 90, 520, 470, PAPER, 6) + thin(350, 90, 350, 560) + thin(90, 165, 610, 165) + tx(220, 140, 'calcium', 28, col=TEAL) + tx(480, 140, 'protein', 28, col=RED) + ''.join(thin(115, 225 + 65 * i, 325, 225 + 65 * i, '#9cc4dd') + thin(375, 225 + 65 * i, 585, 225 + 65 * i, '#9cc4dd') for i in range(5)) + pen(695, 330)
out['setup.a3.1'] = head('Plan a day of food') + ''.join(circ(x, 280, 112, PAPER) + circ(x, 280, 84, '#fbfbf6') + tx(x, 440, t, 26) for x, t in ((140, 'breakfast'), (400, 'lunch'), (660, 'dinner'))) + pen(300, 530, TEAL, 0) + pen(520, 530, RED, 0)
gl = lambda x, y: path(f'M{x-42},{y-120} L{x+42},{y-120} L{x+32},{y} L{x-32},{y} Z', '#e3f0fa') + path(f'M{x-39},{y-92} L{x+39},{y-92} L{x+32},{y} L{x-32},{y} Z', '#fff')
out['setup.a3.2'] = head('How much calcium?') + gl(110, 340) + gl(220, 340) + tx(165, 400, 'two glasses|of milk', 25) + tx(325, 300, '+', 60) + path('M390,290 Q470,200 550,290 Z', '#a5714f') + rect(370, 290, 200, 14, STEEL, 3) + rect(390, 304, 160, 50, '#8f98a8', 6) + tx(470, 339, '50 g', 27) + tx(470, 400, 'ragi flour', 25) + tx(620, 300, '=', 60) + q(705, 310, 90) + tx(400, 530, 'Work out the milk, then the ragi, then add.', 25)
b = head('Join two strips') + rect(0, 480, 800, 120, '#e6d3b0', 0) + g(rect(-24, -24, 330, 48, '#d2a873', 4), 260, 400, 1, 0) + f'<g opacity=".35">{g(rect(-24, -24, 330, 48, "#d2a873", 4), 260, 400, 1, -65)}</g>' + g(rect(-24, -24, 330, 48, '#e2bd8c', 4), 260, 400, 1, -30) + circ(260, 400, 15, YEL) + arc(260, 400, 335, -34, -60, both=True) + lab(40, 250, 'paper|fastener', 250, 388, 'start')
out['setup.a4.0'] = b
out['setup.a4.1'] = head('Roll the ball with one finger') + rect(0, 480, 800, 120, '#e6d3b0', 0) + circ(400, 335, 72, '#f28c28') + path('M285,345 Q300,478 360,480 L440,480 Q500,478 515,345 Z', STEEL) + limb([(700, 130), (560, 170)], 54) + limb([(560, 170), (480, 180), (425, 252)], 24) + lab(70, 300, 'ball', 340, 318, 'start') + lab(70, 420, 'katori', 305, 420, 'start')

grid = lambda x, y, w, h, marks: table(x, y, w, h, ('',) + tuple(f'{i}' for i in range(1, 8)), ('food', 'jumps', 'daylight', 'breaks'), 25, 170) + ''.join(line([(x + 170 + (w - 170) / 7 * (i + .5) - 14, y + h / 5 * (j + 1.5)), (x + 170 + (w - 170) / 7 * (i + .5) - 3, y + h / 5 * (j + 1.5) + 14), (x + 170 + (w - 170) / 7 * (i + .5) + 18, y + h / 5 * (j + 1.5) - 16)], 6, f'stroke="{TEAL}"') for i, j in marks)
out['setup.p1.0'] = head('Seven days, four things') + grid(40, 110, 720, 400, ()) + tx(400, 565, 'The numbers are the days of your week.', 25)
out['setup.p1.1'] = rect(0, 520, 800, 80, '#cfe3b0', 0) + skipper(300, 505, .95) + circ(610, 240, 92, '#fff') + ''.join(thin(610 + 78 * math.cos(a), 240 + 78 * math.sin(a), 610 + 88 * math.cos(a), 240 + 88 * math.sin(a)) for a in [k * math.pi / 6 for k in range(12)]) + path('M610,240 L610,162 A78,78 0 0 1 677.5,201 Z', '#f6c74488') + thin(610, 240, 610, 168, INK, 6) + tx(610, 385, '10 minutes', 28)
out['setup.p1.2'] = head('Count the ticks in each row') + grid(40, 110, 720, 400, [(i, j) for i in range(7) for j in range(4) if (i * 3 + j * 5) % 4 != 1]) + tx(400, 565, 'An example. Yours will look different.', 25)

def ruler(x, y, w, r=0): return g(rect(0, -20, w, 40, '#f4dc8a', 3) + ''.join(thin(12 * i + 8, -20, 12 * i + 8, -8 if i % 5 else -2, INK, 2) for i in range(int(w / 12) - 1)), x, y, 1, r)
def news(x, y, w): return tube(x, y, w, 20) + ''.join(thin(x + 30 + 46 * i, y - 8, x + 58 + 46 * i, y - 8, '#9aa0ae', 3) for i in range(int(w / 46) - 1))
out['setup.ch1.1'] = head('What you need for the splint') + ruler(90, 420, 300) + ruler(400, 420, 300) + rect(372, 396, 46, 48, '#fff8', 2) + lab(395, 530, 'the broken place', 395, 448, 'middle') + news(160, 270, 460) + tx(390, 225, 'something stiff, like a rolled newspaper', 24) + ''.join(f'<path d="M{x},130 q40,-22 80,0 t80,0" fill="none" stroke="{f}" stroke-width="16"/>' for x, f in ((200, RED), (440, RED))) + tx(400, 180, 'strips of cloth', 24)
b = rect(0, 330, 330, 30, WOOD, 3) + rect(40, 360, 26, 240, WOOD, 2) + ruler(60, 308, 300) + ruler(364, 308, 300) + news(150, 268, 420) + ''.join(rect(x, 242, 26, 90, RED, 4) for x in (290, 440)) + rect(348, 288, 30, 40, '#fff', 2) + hand(130, 262, 20, 1.2) + line([(640, 328), (640, 400)], 5) + bag(640, 400, 90, 80, 0) + tx(640, 515, '200 grams', 25) + q(365, 430, 70) + lab(365, 500, 'Does it bend here?', 363, 336, 'middle')
out['setup.ch1.2'] = head('Test it at the edge of a table') + b.replace(q(365, 430, 70), '')
b = head('Is every strap loose enough?') + limb([(70, 330), (560, 330)], 86) + rect(540, 285, 110, 90, SKIN, 24) + ''.join(limb([(645, 300 + 20 * i), (725, 300 + 20 * i)], 14) for i in range(4)) + limb([(570, 285), (620, 245)], 16) + rect(130, 365, 480, 30, '#e6e1d2', 12) + ''.join(rect(x, 272, 42, 128, RED, 6) for x in (170, 330, 480)) + limb([(300, 110), (340, 200)], 46) + limb([(340, 200), (350, 290)], 20)
out['setup.ch1.3'] = b + tx(540, 180, 'one finger fits|under the strap', 25) + tx(690, 440, 'fingertips warm,|usual colour', 24) + tx(300, 450, 'splint from elbow to palm', 25)
b = head('Ideas, seen from the end') + circ(130, 250, 62, PAPER) + circ(130, 250, 50, '#fff6e0') + tx(130, 380, 'round') + rect(255, 190, 120, 120, PAPER, 3) + rect(267, 202, 96, 96, '#fff6e0', 2) + tx(315, 380, 'square') + poly([(500, 180), (572, 310), (428, 310)], PAPER) + poly([(500, 205), (551, 298), (449, 298)], '#fff6e0') + tx(500, 380, 'triangle') + line([(610 + 20 * i, 300 if i % 2 else 210) for i in range(9)], 9, 'stroke="#8f98a8"') + tx(690, 380, 'zigzag') + tx(400, 480, 'What else can you make from one sheet?', 27)
out['setup.ch2.0'] = b
out['setup.ch2.1'] = head('Test your own beam in the same way') + bm.replace(tube(150, 234, 500, 14), path('M172,212 L640,212 L654,246 L152,246 Z', PAPER) + poly([(172, 212), (192, 246), (152, 246)], '#d9d2c0')) + lab(600, 165, 'triangular tube', 590, 224, 'middle') + tx(400, 585, 'cushion', 25)

def card(x, y, t='', w=150, h=200, f=PAPER): return rect(x, y, w, h, f, 10) + tx(x + w / 2, y + h / 2 - 20, t, 23)
brd = lambda x, y, w, h: rect(x, y, w, h, PAPER, 8) + thin(x + w / 2, y, x + w / 2, y + h) + thin(x, y + h / 2, x + w, y + h / 2) + ''.join(tx(x + w * a, y + h * c - 5, t, 25) for a, c, t in ((.25, .27, 'hinge'), (.75, .22, 'ball and|socket'), (.25, .77, 'pivot'), (.75, .72, 'another|kind')))
out['setup.g1.0'] = head('The board and the pile of cards') + brd(40, 110, 480, 420) + ''.join(card(590 + 6 * i, 190 + 6 * i) for i in range(4)) + card(614, 214, 'Bending|your|elbow…') + tx(685, 470, '24 cards', 25)
out['setup.g1.1'] = head('Which space, and why?') + brd(40, 230, 440, 330) + card(560, 110, 'Opening|a laptop|lid.', 170, 220) + limb([(790, 400), (690, 330)], 40) + limb([(690, 330), (640, 300)], 20) + q(660, 480, 110)
out['setup.g1.2'] = head('Talk about the tricky cards') + ''.join(g(card(-75, -100), 170 + 10 * i, 300 + 6 * i, 1, r) for i, r in enumerate((-12, 7, -3))) + tx(185, 470, 'tricky pile', 26) + table(360, 150, 410, 300, ('player', 'cards', 'bonus', 'total'), ('1', '2', '3'), 25, 110)

# ---- things needed
def things(items, cols=4):
    rows = [items[i:i + cols] for i in range(0, len(items), cols)]; b = rect(16, 16, 768, 568, '#eed9ab', 16)
    rh = 550 / len(rows)
    for j, r in enumerate(rows):
        for i, (draw, t) in enumerate(r):
            x = 30 + 740 / len(r) * (i + .5); n = len(t.split('|')); yb = 24 + rh * (j + 1) - 28 * n + 14
            b += draw(x, 24 + rh * j + (rh - 28 * n) / 2) + tx(x, yb, t, 23)
    return b
sheet = lambda x, y: ''.join(rect(x - 42 + 7 * i, y - 58 + 5 * i, 72, 100, PAPER, 2) for i in range(3))
tape = lambda x, y: circ(x, y, 42, YEL) + circ(x, y, 20, '#eed9ab') + rect(x + 20, y + 24, 44, 14, '#fbe79a', 2)
needle = lambda x, y: g(limb([(-65, 0), (65, 0)], 5, STEEL) + circ(-68, 0, 8, RED), x, y, 1, -25)
marker = lambda x, y: g(rect(-60, -15, 80, 30, BLUE, 5) + rect(20, -17, 46, 34, INK, 5), x, y, 1, -25)
cloth = lambda x, y: path(f'M{x-70},{y-14} q35,-26 70,0 t70,0 l0,26 q-35,26 -70,0 t-70,0 Z', '#e8a0b8')
bagi = lambda x, y: path(f'M{x-22},{y-22} Q{x},{y-78} {x+22},{y-22}', 'none', 7) + bag(x, y - 25, 92, 84, 0)
notes = lambda x, y: ''.join(book(x - 55 + (i % 2) * 8, y + 32 - 20 * i, 100, 20, c) for i, c in enumerate((RED, BLUE, GREEN, YEL, RED)))
chr2 = lambda x, y: g(chair(-70, 90, 1, 80, 90) + chair(70, 90, -1, 80, 90), x, y + 14, .5)
cush = lambda x, y: rect(x - 60, y - 24, 120, 50, '#b8d8a8', 24)
rul = lambda x, y: g(ruler(-65, 0, 130), x, y, 1, -18)
pencil = lambda x, y: pen(x, y, YEL, -25, .9)
paper = lambda x, y: rect(x - 38, y - 52, 76, 104, PAPER, 2) + ''.join(thin(x - 26, y - 28 + 18 * i, x + 26, y - 28 + 18 * i, '#9cc4dd') for i in range(4))
out['flow.e1'] = things([(sheet, '9 sheets of|A4 paper'), (tape, 'sticky tape'), (needle, 'thin knitting|needle'), (marker, 'thick marker'), (cloth, 'strip of cloth'), (bagi, 'cloth bag'), (notes, '12 notebooks'), (rul, 'ruler'), (chr2, 'two chairs'), (cush, 'cushion')], 4)
jr = lambda x, y: ''.join(f'<rect class="o" x="{x+d-28}" y="{y-34}" width="56" height="78" rx="8" fill="#e3f0fa"/>' + rect(x + d - 31, y - 50, 62, 16, RED, 4) for d in (-38, 38))
bot = lambda f: lambda x, y: path(f'M{x-13},{y-60} L{x+13},{y-60} L{x+13},{y-36} Q{x+32},{y-24} {x+32},{y} L{x+32},{y+56} L{x-32},{y+56} L{x-32},{y} Q{x-32},{y-24} {x-13},{y-36} Z', f) + rect(x - 15, y - 72, 30, 14, RED, 3)
bns = lambda x, y: g(bone(0, -52, 52, 15, 11), x, y - 22, 1, 75) + g(bone(0, -52, 52, 15, 11), x, y + 24, 1, 75)
labs = lambda x, y: g(marker(0, 0), x, y - 26, .8) + rect(x - 62, y + 18, 54, 32, PAPER, 3) + rect(x + 8, y + 18, 54, 32, PAPER, 3)
spoon = lambda x, y: g(el(-48, 0, 24, 15, STEEL) + limb([(-22, 0), (62, 0)], 7, STEEL), x, y, 1, -25)
out['flow.e2'] = things([(bns, '2 clean|chicken bones'), (jr, '2 jars|with lids'), (bot(VIN), 'white vinegar'), (bot('#cfe9f7'), 'water'), (labs, 'marker and|2 labels'), (spoon, 'spoon')], 3)
chair1 = lambda x, y: g(chair(-60, 90, 1, 80, 90) + rect(20, -20, 120, 14, WOOD, 2) + rect(118, -6, 14, 96, WOOD, 2), x - 30, y, .8)
wl = lambda x, y: rect(x - 62, y - 48, 124, 96, '#e8ddc8', 2) + thin(x - 62, y - 16, x + 62, y - 16) + thin(x - 62, y + 16, x + 62, y + 16) + thin(x - 20, y - 48, x - 20, y - 16) + thin(x + 24, y - 16, x + 24, y + 16) + thin(x - 20, y + 16, x - 20, y + 48)
bk4 = lambda x, y: ''.join(book(x - 60, y + 26 - 24 * i, 120, 24, c) for i, c in enumerate(BK))
mat = lambda x, y: path(f'M{x-50},{y-30} L{x+70},{y-30} L{x+48},{y+32} L{x-72},{y+32} Z', GREEN)
out['flow.a2'] = things([(wl, 'free wall'), (chair1, 'chair and|table'), (bot('#9fd2f2'), 'full 1 litre|bottle'), (bk4, '4 books of the|same size'), (mat, 'mat')], 3)
pp = lambda x, y: paper(x - 34, y) + pen(x + 46, y, YEL, -60, .8)
cp = lambda x, y: pen(x, y - 22, TEAL, -15, .9) + pen(x, y + 24, RED, -15, .9)
out['flow.a3'] = things([(pp, 'paper and|pencil'), (cp, 'two colours'), (lambda x, y: gl(x, y + 60), 'glass of|200 millilitres')], 3)
strp = lambda x, y: g(rect(-70, -32, 140, 26, '#d2a873', 3) + rect(-70, 8, 140, 26, '#e2bd8c', 3), x, y, 1, -8)
fast = lambda x, y: circ(x, y - 22, 20, YEL) + line([(x - 5, y - 2), (x - 22, y + 46)], 6) + line([(x + 5, y - 2), (x + 22, y + 46)], 6)
out['flow.a4'] = things([(strp, '2 strips of|stiff cardboard'), (fast, 'paper fastener'), (lambda x, y: circ(x, y, 34, '#fff'), 'small ball'), (lambda x, y: katori(x, y - 20, 62, 50), 'steel katori'), (pencil, 'pencil'), (lambda x, y: circ(x, y, 50, '#d2a873'), 'round piece|of cardboard')], 3)
rice = lambda x, y: path(f'M{x-40},{y-30} L{x+40},{y-30} Q{x+56},{y+44} {x},{y+48} Q{x-56},{y+44} {x-40},{y-30} Z', '#f3ead2') + line([(x - 30, y - 30), (x, y - 44), (x + 30, y - 30)], 6, f'stroke="{RED}"')
cl4 = lambda x, y: ''.join(f'<path d="M{x-58},{y-34+24*i} q29,-14 58,0 t58,0" fill="none" stroke="{c}" stroke-width="12"/>' for i, c in enumerate((RED, '#e8a0b8', RED, '#e8a0b8')))
out['flow.ch1'] = things([(lambda x, y: g(ruler(-65, -24, 130) + ruler(-65, 28, 130), x, y, 1, -10), 'two rulers'), (tape, 'sticky tape'), (lambda x, y: news(x - 70, y, 140), 'newspaper'), (cl4, '4 strips of|cloth'), (rice, 'bag with 200|grams of rice')], 3)
out['flow.ch2'] = things([(sheet, '9 sheets of|A4 paper'), (tape, 'sticky tape'), (rul, 'ruler'), (cloth, 'strip of cloth'), (bagi, 'cloth bag'), (notes, '12 notebooks'), (chr2, 'two chairs'), (cush, 'cushion')], 4)
rope = lambda x, y: path(f'M{x-50},{y-30} Q{x-60},{y+60} {x},{y+40} Q{x+60},{y+20} {x+10},{y} Q{x-40},{y-10} {x+50},{y-36}', 'none', 7, RED) + limb([(x - 50, y - 52), (x - 50, y - 28)], 11, YEL) + limb([(x + 52, y - 56), (x + 50, y - 34)], 11, YEL)
clk = lambda x, y: circ(x, y, 48, '#fff') + thin(x, y, x, y - 32, INK, 5) + thin(x, y, x + 22, y + 8, INK, 5)
out['flow.p1'] = things([(pp, 'notebook and|pencil'), (rope, 'skipping rope'), (clk, 'clock')], 3)

# ---- flashcards
b = head('Two minerals') + el(210, 330, 130, 40, STEEL) + ''.join(rect(140 + (i * 47) % 140, 270 + (i * 31) % 52, 22, 22, '#fff', 2) for i in range(12)) + tx(210, 430, 'salt', 27) + path('M440,470 L440,190 Q520,160 560,200 Q640,170 690,230 L740,470 Z', '#fff') + f'<rect x="420" y="462" width="340" height="40" fill="{BLUE}"/>' + ''.join(thin(x, 260, x + 6, 430, '#cfd3da', 4) for x in (490, 560, 630, 680)) + tx(590, 545, 'a cliff of chalk', 27)
out['term.5'] = b
thigh = lambda: g(bone(0, -270, 270, 96, 54), 400, 300, 1, 90) + rect(225, 278, 350, 44, MAR, 20) + ends('t2')
out['term.11'] = head('The hard wall of a thigh bone') + thigh() + lab(400, 150, 'compact bone', 400, 264, 'middle', 28)
out['term.12'] = head('The ends of a thigh bone') + thigh() + lab(400, 150, 'spongy bone', 190, 260, 'middle', 28) + thin(400, 165, 610, 260) + dot(610, 260, 5)
out['term.13'] = head('The space inside a thigh bone') + thigh() + lab(400, 150, 'marrow', 400, 300, 'middle', 28)
b = head('A message carried by the blood') + face(190, 200, 120, 1, '') + brain(175, 165, .85) + dot(195, 208, 13, '#e08a1e') + lab(390, 130, 'small gland under the brain', 200, 208, 'start', 24) + f'<path d="M200,230 Q215,420 430,420" fill="none" stroke="{RED}" stroke-width="16"/>' + ''.join(dot(x, y, 8, '#ffd27a') for x, y in ((208, 290), (232, 360), (300, 403), (380, 418))) + arr(425, 420, 560, 420, RED, 12) + shin(650, 250, 570, 44, 30) + lab(330, 500, 'hormone in the blood', 300, 408, 'middle', 24) + lab(430, 320, 'growth plate', 618, 296, 'start', 24)
out['term.20'] = b
out['term.24'] = head('A splint keeps the arm still') + limb([(80, 300), (560, 300)], 86) + rect(540, 255, 110, 90, SKIN, 24) + ''.join(limb([(645, 270 + 20 * i), (725, 270 + 20 * i)], 14) for i in range(4)) + news(140, 362, 450) + ''.join(rect(x, 240, 36, 150, RED, 6) for x in (180, 330, 480)) + lab(300, 490, 'rolled newspaper', 260, 372, 'middle') + lab(400, 160, 'strips of cloth', 350, 246, 'middle')

def plates(x, f, xf): return bone(x, 135, 490, 74, 40, xf) + ''.join(rect(x - 41, y, 82, 15, f, 6) for y in (208, 402))
out['term.19'] = head('Growth plates in a child\'s long bone') + plates(130, CART, BONE) + rect(540, 75, 230, 470, '#1d2836', 10) + plates(655, '#1d2836', '#dfe8ee') + lab(250, 190, 'growth plate:|a thin layer|of cartilage', 172, 215) + lab(250, 415, 'growth plate', 172, 410) + tx(345, 325, 'bone', 26) + thin(300, 316, 168, 316) + tx(655, 582, 'on an X-ray: dark gaps', 25)
def armx(x, w, k): return limb([(x, 470), (x, 240)], 112) + bone(x, 262, 510, w, k)
out['expl.7'] = head('The two arms of a tennis player') + g(el(0, -165, 62, 80, '#eef4f7') + ''.join(thin(d, -232, d, -98, '#8d97a8', 3) for d in (-32, 0, 32)) + ''.join(thin(-54, d, 54, d, '#8d97a8', 3) for d in (-200, -165, -130)) + limb([(0, -80), (0, 34)], 16, WOOD), 250, 232, 1, 72) + armx(240, 54, 30) + circ(240, 196, 42, SKIN) + ''.join(limb([(218, 178 + 17 * i), (254, 172 + 17 * i)], 11) for i in range(3)) + armx(580, 28, 20) + circ(580, 196, 42, SKIN) + ''.join(limb([(556 + 16 * i, 168), (556 + 16 * i, 128)], 11) for i in range(4)) + lab(345, 360, 'thicker|bone', 262, 372) + tx(240, 570, 'holds the racket', 26) + lab(685, 360, 'thinner|bone', 592, 372) + tx(580, 570, 'the other arm', 26)
out['intro'] = head('Hold the tip of your nose and wiggle it') + path('M120,620 Q150,500 330,490 L470,490 Q650,500 680,620Z', '#e8a13a') + rect(355, 420, 90, 90, SKIN, 20) + el(232, 280, 24, 38, SKIN) + el(568, 280, 24, 38, SKIN) + el(400, 275, 168, 190, SKIN) + path('M230,260 C210,60 590,60 570,260 C540,170 470,150 400,160 C330,150 260,170 230,260Z', HAIR) + ''.join(el(x, 245, 24, 15, '#fff') + dot(x + 4, 246, 9) + path(f'M{x-30},{212} Q{x},{196} {x+30},{212}', 'none', 6) for x in (330, 470)) + path('M384,250 Q378,290 366,312 Q362,340 400,340 Q438,340 434,312 Q422,290 416,250', SKIN, 4) + limb([(640, 640), (480, 470)], 70) + el(445, 440, 66, 54, SKIN) + limb([(410, 440), (362, 400), (366, 332)], 27) + limb([(480, 420), (470, 370), (436, 328)], 25) + path('M420,452 q26,-16 50,0 M430,476 q22,-12 42,0', 'none', 4) + arr(335, 318, 282, 318) + arr(465, 300, 520, 300)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items():
        if k != 'expl.18.0' or True: open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(v))
    print(len(out))
