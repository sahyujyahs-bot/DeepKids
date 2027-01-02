"""Pictures for sci.senses.five-senses.L4 (signals, thresholds, the body map).
python3 app/build/drawings_py/rw_senses_l4.py <out dir>   writes <key>.svg for each picture."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, poly, el, g, INK
from l45_h4 import rect, path, thin, dashed, tube, drop
from l5_two_strands import big, TEAL

OR, SKIN, CREAM, PINK, PUR, RED, BLUE, GREEN = '#f08a24', '#c98a5b', '#fff6e0', '#f4b6c6', '#a78bdb', '#d63a2f', '#3f7fd0', '#3f9a54'
HAIR, WOOD = '#2b2230', '#e3bd85'
OUT = {}
def put(k, b, bg=CREAM): OUT[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def L(x, y, s, z=26, c=INK, a='middle'): return big(x, y, s, z, c, a)
def num(x, y, n, c=TEAL): return circ(x, y, 24, c) + L(x, y + 10, str(n), 28, '#fff')
def arr(x1, y1, x2, y2, c=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 3.2 * w
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2)] + [(bx + s * h * .6 * math.sin(a), by - s * h * .6 * math.cos(a)) for s in (1, -1)]
    return thin(x1, y1, bx, by, c, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{c}"/>'
def sig(d, c=TEAL, w=8): return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w+5}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def pulses(x0, x1, y, n, h=56, xs=None):
    b = thin(x0, y, x1, y, PUR, 10)
    for k in range(n):
        x = xs[k] if xs else x0 + (k + .5) * (x1 - x0) / n
        b += thin(x, y - 8, x, y - 8 - h, OR, 7)
    return b
def head(cx, cy, r, brain=True, hair=True, shut=False):  # a head from the side, looking right
    b = rect(cx - r * .42, cy + r * .6, r * .72, r * .8, SKIN, 6)
    if hair: b += el(cx - r * .25, cy + r * .05, r * 1.0, r * 1.08, HAIR)
    b += poly([(cx + r * .86, cy - r * .1), (cx + r * 1.22, cy + r * .28), (cx + r * .84, cy + r * .34)], SKIN) + circ(cx, cy, r, SKIN)
    b += f'<polygon points="{cx+r*.8},{cy-r*.06} {cx+r*1.14},{cy+r*.265} {cx+r*.8},{cy+r*.3}" fill="{SKIN}"/>'
    if hair: b += path(f'M{cx-r*.98},{cy+r*.3} A{r},{r} 0 0 1 {cx+r*.62},{cy-r*.8} Q{cx-r*.1},{cy-r*.72} {cx-r*.5},{cy-r*.1} Q{cx-r*.62},{cy+r*.3} {cx-r*.98},{cy+r*.3}Z', HAIR)
    if brain: b += el(cx - r * .14, cy - r * .32, r * .72, r * .5, PINK) + ''.join(path(f'M{cx-r*(.14+k)},{cy-r*.72} q{r*.16},{r*.22} {-r*.04},{r*.42} q{-r*.14},{r*.16} {r*.02},{r*.3}', 'none', 2.5, '#c9788f') for k in (-.34, 0, .34))
    e = (cx + r * .66, cy + r * .02)
    b += (path(f'M{e[0]-r*.14},{e[1]} q{r*.14},{r*.1} {r*.28},0', 'none', 4) if shut else el(*e, r * .13, r * .1, '#fff') + dot(e[0] + r * .04, e[1], r * .06))
    return b + path(f'M{cx+r*.5},{cy+r*.6} q{r*.16},{r*.07} {r*.34},{-r*.03}', 'none', 4)
def ruler(x, y, h, w=44):
    b = rect(x, y, w, h, '#ffe38a', 4)
    return b + ''.join(thin(x, y + h - 6 - k * (h - 12) / 30, x + (22 if k % 5 == 0 else 12), y + h - 6 - k * (h - 12) / 30, INK, 2) for k in range(31))
def hand(cx, cy, s=1, f=SKIN, thumb=1):  # from above, fingers pointing up; (cx, cy) is the middle of the palm
    b = ''
    for k, (dx, ln) in enumerate(((-33, 62), (-11, 78), (11, 72), (33, 52))):
        dx *= thumb
        b += rect(-dx - 10, -28 - ln, 20, ln + 30, f, 10)
    b += g(rect(-11, -60, 22, 64, f, 11), 34 * thumb, 22, 1, 42 * thumb)
    b += rect(-46, -34, 92, 84, f, 22) + rect(-28, 40, 56, 40, f, 4)
    return g(b, cx, cy, s)
def brush(x, y, rot=0): return g(rect(-5, -120, 10, 84, '#b5542e', 4) + rect(-8, -40, 16, 18, '#b8bec8', 2) + poly([(-8, -22), (8, -22), (4, 2), (-4, 2)], '#6b4a3a'), x, y, 1, rot)
def qm(x, y, z=60): return L(x, y, '?', z, RED)
def brainside(cx, cy, s=1, strip=True):
    b = path('M-60,120 Q-50,190 -74,230 L-22,230 Q-14,180 4,120Z', '#f0a9bb') + el(-120, 110, 78, 52, '#eda0b5')
    b += path('M-200,20 C-220,-90 -110,-170 0,-165 C120,-165 215,-90 205,0 C200,50 150,70 105,66 C80,120 -20,130 -70,100 C-130,110 -190,90 -200,20Z', PINK)
    for d in ('M-150,-60 q40,30 10,70 q-30,30 10,60', 'M70,-130 q50,40 20,80 q-20,40 40,60', 'M140,-90 q30,40 0,70', 'M-100,-120 q30,30 0,60', 'M-60,60 q80,-30 170,-6'): b += path(d, 'none', 3, '#c9788f')
    if strip: b += path('M-22,-164 Q-4,-60 30,30 L62,24 Q34,-66 20,-164Z', OR)
    return g(b, cx, cy, s)
PATCH = (('leg', 52, '#bfe0c2'), ('back', 40, '#f9e2a0'), ('arm', 48, '#c6d8f5'), ('hand', 138, '#f8b98a'), ('face and lips', 128, '#f4a9b9'), ('tongue', 64, '#d8c4f0'))
def strip(x, y, w, names=True, h=1):
    b = ''
    for n, t, c in PATCH:
        b += rect(x, y, w, t * h, c, 3) + (L(x + w / 2, y + t * h / 2 + 10, n, 28) if names else ''); y += t * h
    return b

# --- cards 1 and 2: the pulse
def neuron(title=False):
    b = ''.join(tube(d, 8, PUR) for d in ('M250,280 L170,200', 'M250,280 L140,280', 'M250,280 L170,360', 'M205,236 L150,246', 'M205,325 L150,326'))
    b += tube('M250,280 C400,230 480,340 640,280', 10, PUR) + ''.join(tube(d, 7, PUR) for d in ('M640,280 L700,240', 'M640,280 L712,284', 'M640,280 L700,326'))
    return b + circ(250, 280, 56, '#cdbcf0') + circ(250, 280, 20, '#7d5fc0') + L(130, 150, 'branches') + L(250, 380, 'cell body') + L(470, 210, 'long thread') + arr(200, 480, 620, 480, OR) + L(410, 530, 'the signal goes this way', 28, OR)
put('term.1', neuron())
fing = path('M0,210 L150,210 Q215,212 215,280 Q215,348 150,350 L0,350Z', SKIN) + path('M150,226 Q205,230 206,272 Q190,262 150,262Z', '#f3cdb0')
put('expl.0.0', fing + ''.join(tube(d, 6, PUR) for d in ('M150,300 L190,284', 'M150,300 L192,304', 'M150,300 L180,328')) + tube('M150,300 L690,300', 9, PUR) + tube('M610,300 L610,240', 8, PUR)
    + circ(610, 205, 44, '#cdbcf0') + circ(610, 205, 16, '#7d5fc0') + rect(690, 180, 70, 240, '#f5e4c8', 20) + L(725, 460, 'in the') + L(725, 492, 'neck') + L(100, 400, 'fingertip') + L(400, 275, 'long thread') + L(610, 140, 'cell body')
    + thin(205, 440, 185, 334, INK, 3) + L(290, 470, 'branches: a press starts here') + arr(260, 345, 560, 345, OR) + L(410, 390, 'the signal goes this way', 26, OR))
b = ''
for r, (pos, t) in enumerate(((1, 'first'), (4, 'a moment later'), (7, 'later still'))):
    y = 150 + r * 160
    b += f'<rect x="60" y="{y-26}" width="680" height="52" fill="#e6dcf7"/>' + L(60, y - 52, t, 26, INK, 'start')
    for k in range(9):
        x = 62 + k * 76; op = k == pos
        for s in (-1, 1):
            b += thin(x, y + s * 28, x + 24, y + s * 28, PUR, 12) + thin(x + 48, y + s * 28, x + 70, y + s * 28, PUR, 12)
            if not op: b += thin(x + 24, y + s * 28, x + 48, y + s * 28, '#5d4a8a', 9)
            else: b += ''.join(dot(x + 36 + dx, y + s * (28 + dy), 6, OR) for dx, dy in ((-10, -14), (8, -10), (0, 4), (-6, 22), (10, 26)))
put('expl.0.1', b + L(660, 78, 'gates open here', 24, OR) .replace('660', '300') + arr(205, 84, 184, 104, OR, 4) + L(400, 560, 'dark bits: gates that are shut', 24))
b = ''
for y, w, n, t in ((60, 1, 4, 'light weight'), (330, 2, 16, 'heavy weight')):
    b += thin(60, y, 200, y, INK, 8) + path(f'M130,{y} C{130-34},{y+36} {130-34},{y+84} 130,{y+(110 if w==1 else 130)} C{164},{y+84} {164},{y+36} 130,{y}Z', '#e58b86')
    yy = y + (110 if w == 1 else 130); b += thin(130, yy, 130, yy + 16, INK, 5) + (rect(108, yy + 16, 44, 36, '#8f97a5', 5) if w == 1 else rect(90, yy + 16, 80, 62, '#8f97a5', 5))
    b += path(f'M156,{y+60} C220,{y+60} 240,{y+110} 290,{y+110}', 'none', 8, PUR) + pulses(290, 750, y + 110, n, 62) + L(520, y + 150, f'{t}: {n} pulses in one second', 26)
put('expl.1.0', b + L(64, 130, 'muscle', 24).replace('x="64"', 'x="52"') + L(190, 268, 'nerve thread', 24, '#6b4fb0') + arr(226, 242, 248, 156, '#6b4fb0', 3))
def press(hard): return path('M0,60 Q0,0 26,0 Q52,0 52,60 L52,120 L0,120Z', SKIN) + path('M10,40 Q10,10 26,10 Q42,10 42,40Z', '#f3cdb0')
b = ''
for y, n, t, h in ((170, 4, 'light touch: 4 pulses', 0), (420, 16, 'hard press: 16 pulses', 1)):
    b += g(press(h), 158, y + 20, 1, 180) + rect(60, y + 22, 150, 16, WOOD, 3) + (arr(185, y - 190, 185, y - 104, RED, 9) if h else '') + pulses(250, 760, y, n, 62) + L(505, y + 50, t, 28)
put('term.2', b + L(400, 560, 'Every pulse is just as tall. Each row is one second.', 25))

# --- card 3: the flytrap
def trap(x, y, shut):
    b = path('M-14,70 L-6,0 L6,0 L14,70Z', '#7db85a')
    if shut: b += path('M-26,0 C-60,-60 -34,-120 0,-130 C34,-120 60,-60 26,0Z', '#8cc564') + ''.join(thin(-14 + (k % 2) * 28, -120 + k * 16, 10 - (k % 2) * 20, -128 + k * 16, '#5b8f3d', 4) for k in range(6))
    else:
        for s in (-1, 1):
            b += path(f'M0,0 C{s*40},0 {s*96},-50 {s*88},-112 C{s*50},-100 {s*14},-50 0,0Z', '#d9534a') + ''.join(thin(s * (88 - k * 3), -112 + k * 18, s * (106 - k * 2), -122 + k * 18, '#7db85a', 5) for k in range(5))
            b += thin(s * 34, -34, s * 24, -58, INK, 3)
    return g(b, x, y, 1.15)
b = trap(170, 330, 0) + trap(620, 330, 1) + thin(80, 450, 720, 450, INK, 5)
for x, t in ((170, 'first touch'), (620, 'second touch')): b += circ(x, 450, 11, OR) + L(x, 495, t) 
b += L(170, 110, 'one pulse: she waits', 25) + L(600, 110, 'second pulse: she shuts', 25) + arr(430, 428, 608, 428, TEAL, 4) + arr(360, 428, 182, 428, TEAL, 4) + L(395, 405, 'less than about', 24, TEAL) + L(395, 540, '20 seconds between them', 26, TEAL)
put('expl.2.1', b + thin(395, 512, 395, 462, TEAL, 3))

# --- card 4: from eye to hand
def chain(nums=True):
    body = path('M70,600 L80,400 Q90,330 180,320 L270,322 Q330,340 320,430 L320,600Z', '#3fae9f')
    arm = tube('M280,370 L380,500 L560,452', 40, SKIN) + tube('M280,372 L330,436', 46, '#3fae9f')
    b = body + head(220, 190, 110) + arm
    b += ruler(620, 120, 300) + rect(600, 84, 66, 44, SKIN, 16) + L(634, 66, "friend's hand", 24)
    b += rect(560, 432, 52, 24, SKIN, 12) + rect(560, 470, 52, 24, SKIN, 12) + rect(540, 430, 40, 66, SKIN, 16)
    b += arr(600, 210, 320, 194, '#e0a800', 4) + L(470, 180, 'light', 24, '#9a7200') + arr(692, 200, 692, 300, RED, 7)
    b += sig('M292,192 C250,210 190,205 135,165') + sig('M175,130 C205,160 205,250 200,330 L290,395 L382,500 L548,456', OR)
    if nums: b += num(262, 246, 1) + num(196, 120, 2, '#7d5fc0') + num(430, 540, 3, OR)
    return b
put('expl.3.0', chain()); put('ws.ws-stretch.14', chain())
put('summary', chain(False) + L(600, 560, 'eye, brain, arm, fingers', 27))
b = ''; x = 60
for w, c, t1, t2, v in ((170, '#9fd6cf', 'into the', 'brain', '0.05 s'), (340, '#d8c4f0', 'the brain works it', 'out and decides', '0.1 s'), (170, '#f8c48a', 'out to', 'the hand', '0.05 s')):
    b += rect(x, 200, w, 130, c, 4) + L(x + w / 2, 255, t1, 26) + L(x + w / 2, 290, t2, 26) + L(x + w / 2, 180, v, 30); x += w
b += thin(60, 380, 740, 380, INK, 4) + thin(60, 364, 60, 396, INK, 4) + thin(740, 364, 740, 396, INK, 4) + L(400, 430, 'all together 0.2 seconds, a fifth of a second', 28)
put('expl.3.1', b + L(64, 130, 'ruler starts to fall', 25, RED, 'start') + L(740, 130, 'fingers close', 25, RED, 'end') + L(400, 520, 's = seconds. Rounded numbers.', 24))

# --- card 5: fast and slow threads
def sheath(y):
    b = thin(60, y, 740, y, PUR, 12)
    for k in range(5): b += rect(74 + k * 134, y - 26, 116, 52, '#fffdf5', 24)
    return b
b = sheath(200) + ''.join(path(f'M{66+k*134},{166} q67,-60 {126},-4', 'none', 5, OR) + poly([(66 + k * 134 + 130, 170), (66 + k * 134 + 112, 156), (66 + k * 134 + 132, 146)], OR) for k in range(5))
b += L(400, 82, 'wrapped in myelin: the pulse jumps', 28) + L(150, 285, 'myelin') + thin(150, 262, 150, 232, INK, 3) + L(465, 285, 'gap') + thin(465, 262, 467, 212, INK, 3)
b += thin(60, 450, 740, 450, PUR, 7) + ''.join(arr(66 + k * 48, 428, 66 + k * 48 + 38, 428, OR, 4) for k in range(14)) + L(400, 385, 'bare thread: many small steps', 28) + L(400, 520, 'The bare thread is much slower.', 26)
put('expl.4.0', b); put('term.3', sheath(300) + ''.join(path(f'M{66+k*134},{266} q67,-60 {126},-4', 'none', 5, OR) + poly([(66 + k * 134 + 130, 270), (66 + k * 134 + 112, 256), (66 + k * 134 + 132, 246)], OR) for k in range(5)) + L(400, 170, 'the pulse jumps from gap to gap', 28, '#b85f0c') + L(150, 395, 'myelin') + thin(150, 370, 150, 332, INK, 3) + L(465, 395, 'gap') + thin(465, 370, 467, 312, INK, 3))
b = thin(90, 330, 740, 330, INK, 5)
for v in (0, .5, 1, 1.5): x = 100 + v * 400; b += thin(x, 318, x, 342, INK, 5) + L(x, 378, {0: '0', .5: '0.5', 1: '1', 1.5: '1.5'}[v], 26)
b += L(400, 420, 'seconds after the bang', 26) + arr(140, 190, 140, 318, RED, 7) + L(150, 130, 'sharp pain', 28, RED, 'start') + L(150, 164, 'at 0.1 seconds', 26, RED, 'start') + arr(700, 190, 700, 318, BLUE, 7) + L(740, 130, 'slow ache', 28, BLUE, 'end') + L(740, 164, 'at 1.5 seconds', 26, BLUE, 'end')
put('expl.4.1', b + arr(100, 500, 100, 395, INK, 4) + L(80, 535, 'the toe hits the bed', 26, INK, 'start'))
b = rect(100, 270, 240, 60, '#f3a19a', 2) + rect(340, 270, 380, 60, '#a8d8ab', 2) + thin(100, 330, 740, 330, INK, 5)
for v in (0, .1, .2): x = 100 + v * 2400; b += thin(x, 318, x, 346, INK, 5) + L(x, 384, {0: '0', .1: '0.1', .2: '0.2'}[v], 28)
put('expl.5.0', b + L(220, 308, 'false start', 27) + L(530, 308, 'fair start', 27) + L(400, 430, 'seconds after the bang', 27) + arr(100, 190, 100, 262, RED, 7) + L(70, 165, 'the bang', 28, RED, 'start') + L(560, 225, 'most runners push off here', 24) .replace('560', '540') + arr(470, 236, 470, 262, INK, 4))

# --- card 7: thresholds
b = ''
for k in range(5):
    x, h = 110 + k * 145, (170, 120, 75, 34, 12)[k]
    b += rect(x - 32, 380 - h, 64, h, BLUE if k < 3 else OR if k == 3 else '#c9c9d2', 6) + L(x, 420, ('heard', 'heard', 'heard', 'just heard', 'not heard')[k], 24)
put('expl.6.0', b + thin(60, 380, 740, 380, INK, 4) + L(400, 100, 'Five beeps, each softer than the one before', 28) + arr(545, 480, 545, 436, OR, 6) + L(545, 515, 'this is the threshold', 28, '#b85f0c') + L(130, 185, 'loud', 24).replace('x="130"', 'x="110"') + L(690, 345, 'very soft', 24))
def clockface(x, y, r): return circ(x, y, r, '#fff') + ''.join(dot(x + .8 * r * math.sin(a * math.pi / 6), y - .8 * r * math.cos(a * math.pi / 6), 3) for a in range(12)) + thin(x, y, x, y - r * .6, INK, 5) + thin(x, y, x + r * .42, y + r * .2, INK, 5)
def stand(x, y, c): return circ(x, y - 130, 26, SKIN) + path(f'M{x-26},{y-134} a26,26 0 0 1 52,0 q-26,-14 -52,0Z', HAIR) + rect(x - 24, y - 102, 48, 62, c, 12) + rect(x - 20, y - 44, 16, 46, '#3b4b73', 4) + rect(x + 4, y - 44, 16, 46, '#3b4b73', 4)
b = rect(40, 340, 90, 90, WOOD, 4) + clockface(85, 290, 48) + ''.join(path(f'M{140+k*26},{262-k*8} q{16+k*4},{28+k*8} 0,{56+k*16}', 'none', 5, '#8f97a5') for k in range(3))
for x, c, t in ((270, GREEN, 'heard'), (480, OR, 'only just heard'), (690, '#9a9aa8', 'not heard')): b += stand(x, 430, c) + L(x, 475, t, 25)
put('term.5', b + thin(20, 432, 780, 432, INK, 4) + arr(480, 545, 480, 492, OR, 6) + L(480, 578, 'threshold', 28, '#b85f0c') + L(480, 180, 'further and further from the clock', 26) + arr(250, 210, 700, 210, INK, 5))

# --- card 8: shares
def bag(x, y, w, h, t, c='#e9c98f'): return path(f'M{x-w/2},{y} Q{x-w*.62},{y-h*.6} {x-w*.2},{y-h*.84} L{x-w*.3},{y-h} L{x+w*.3},{y-h} L{x+w*.2},{y-h*.84} Q{x+w*.62},{y-h*.6} {x+w/2},{y}Z', c) + thin(x - w * .2, y - h * .84, x + w * .2, y - h * .84, '#8a5a2b', 6) + L(x, y - h * .3, t, 26)
b = ''
for x, w, h, a, c, t, ok in ((135, 92, 110, '100 g', '110 g', 'felt', 1), (400, 100, 170, '500 g', '510 g', 'not felt', 0), (665, 100, 170, '500 g', '550 g', 'felt', 1)):
    b += bag(x - 64, 380, w, h, a) + bag(x + 64, 380, w, h, c, '#f2b96a') + rect(x - 70, 430, 140, 52, '#a8d8ab' if ok else '#f3a19a', 12) + L(x, 466, t, 28)
b += L(135, 150, '10 g more', 27) + L(400, 150, '10 g more', 27) + L(665, 150, '50 g more', 27) + thin(268, 110, 268, 500, '#c9b79a', 3) + thin(532, 110, 532, 500, '#c9b79a', 3)
put('expl.7.0', b + L(400, 70, 'Which pairs feel different?', 30) + L(400, 550, 'g = grams', 25))
def candle(x, y): return rect(x - 20, y, 40, 110, '#fffdf5', 5) + thin(x, y, x, y - 12, INK, 4) + path(f'M{x},{y-66} Q{x+26},{y-26} {x},{y-8} Q{x-26},{y-26} {x},{y-66}Z', '#ffb52e')
b = '<rect x="20" y="90" width="370" height="400" fill="#1e2140"/><rect x="410" y="90" width="370" height="400" fill="#fff3b8"/>' + ''.join(f'<circle cx="205" cy="290" r="{r}" fill="#ffcf5a" opacity="{o}"/>' for r, o in ((180, .16), (130, .22), (80, .35))) + candle(205, 330) + candle(595, 330) + circ(700, 165, 42, '#ffd84a') + ''.join(thin(700 + 52 * math.cos(a), 165 + 52 * math.sin(a), 700 + 68 * math.cos(a), 165 + 68 * math.sin(a), '#e0a800', 5) for a in [k * math.pi / 5 for k in range(10)])
put('expl.7.1', b + L(205, 535, 'at night', 30) + L(595, 535, 'at noon', 30) + L(400, 60, 'the same candle', 30))
b = ''
for k in range(4): x = 130 + k * 180; b += rect(x - 55, 420 - 60 * (k + 1), 110, 60 * (k + 1), ('#9fd6cf', '#a8d8ab', '#f8c48a', '#f3a19a')[k], 6) + L(x, 458, f'{30+10*k} dB', 28) + L(x, 404 - 60 * (k + 1), ('1', '10', '100', '1,000')[k], 32, RED) + (arr(x - 122, 340 - 60 * k, x - 62, 318 - 60 * k, INK, 3) if 0 else '')
put('expl.8.0', b + thin(50, 420, 750, 420, INK, 4) + L(300, 90, 'in red: how many times the energy of a whisper', 26, RED, 'middle').replace('x="300"', 'x="390"') + L(130, 500, 'a whisper', 26) + L(400, 560, 'dB = decibels. Each step: ten times the energy.', 26))

# --- cards 10 and 11: adapting
def axes(t): return arr(100, 460, 100, 110, INK, 5) + arr(100, 460, 750, 460, INK, 5) + L(425, 510, t, 27)
pts = [(110 + k * 12, 440 - 290 * math.exp(-k / 11)) for k in range(50)]
put('expl.9.0', axes('time in the kitchen: about 10 minutes') + thin(110, 190, 720, 190, GREEN, 9) + f'<polyline points="{" ".join(f"{x:.0f},{y-20:.0f}" for x, y in pts)}" fill="none" stroke="{OR}" stroke-width="9"/>' + L(715, 165, 'the smell in the air', 27, GREEN, 'end') + L(715, 380, 'pulses from the nose', 27, '#b85f0c', 'end') + L(110, 80, 'more', 25, INK, 'start'))
def wrist(x, y): return tube(f'M{x-150},{y} L{x+150},{y}', 84, SKIN) + rect(x - 30, y - 52, 60, 104, '#6b4a3a', 6) + clockface(x, y, 42)
put('term.7', wrist(400, 170) + pulses(60, 740, 400, 20, 66, [75, 92, 109, 126, 143, 162, 183, 206, 232, 262, 297, 338, 386, 442, 508, 585, 675]+[9999]*3) + L(150, 440, 'at first', 27) + L(640, 440, 'much later', 27) + arr(230, 490, 560, 490, INK, 5) + L(400, 535, 'pulses from the skin under the watch', 27))
b = ''
for k, (c, f, s, t) in enumerate((('#111118', '#111118', '#111118', '0 minutes'), ('#24252f', '#353744', '#4a4150', '10 minutes'), ('#3a3c4c', '#a7adbd', '#a45a52', '30 minutes'))):
    x = 20 + k * 260; b += f'<rect x="{x}" y="130" width="240" height="320" fill="{c}"/>' + f'<rect x="{x+35}" y="160" width="170" height="90" fill="{f}"/>'
    for r in range(3):
        for q in range(4 - r % 2): b += f'<rect x="{x+22+q*52+(r%2)*26}" y="{290+r*50}" width="42" height="42" rx="10" fill="{s}"/>'
    b += L(x + 120, 495, t, 28)
put('expl.10.0', b + L(400, 80, 'the same dark hall, after', 30))

# --- cards 12 to 14: body map, pain, phantom hand
put('expl.11.0', brainside(400, 300, 1.25) + L(400, 62, 'the body map', 30, '#b85f0c') + arr(400, 72, 400, 88, OR, 4) + L(720, 440, 'front', 26) + L(80, 440, 'back', 26) + L(610, 560, 'one half of the brain', 26))
def strippic(): return strip(250, 60, 300) + L(120, 90, 'top of', 24) + L(120, 118, 'the head', 24) + L(120, 505, 'near', 24) + L(120, 533, 'the ear', 24)
put('expl.11.1', strippic()); put('term.9', strippic())
b = ''; y = 60
for n, (t, h, c) in enumerate(PATCH):
    b += rect(250, y, 300, h, c, 3); m = {1: 1, 3: 2, 4: 3}.get(n)
    if m: b += num(400, y + h / 2, m) if m > 1 else circ(400, y + h / 2, 18, TEAL) + L(400, y + h / 2 + 9, '1', 25, '#fff')
    y += h
put('ws.ws-challenge.14', b + L(120, 90, 'top of', 24) + L(120, 118, 'the head', 24) + L(120, 505, 'near', 24) + L(120, 533, 'the ear', 24))
def thorn(nums):
    b = head(330, 130, 82) + rect(262, 228, 120, 170, '#e9a23b', 26) + tube('M320,250 L250,360', 26, SKIN)
    b += tube('M300,400 L300,540', 38, SKIN) + tube('M300,543 L345,543', 26, SKIN) + tube('M345,400 L440,440 L480,500', 38, SKIN) + tube('M480,503 L528,486', 26, SKIN) + rect(266, 380, 114, 46, '#3b4b73', 14)
    b += rect(180, 562, 260, 10, '#c9b17a', 2) + poly([(512, 506), (532, 500), (536, 556)], '#6b4a3a')
    b += sig('M516,494 L482,500 L440,440 L330,398 L318,230 L316,120', RED)
    if nums: return b + num(580, 470, 1, RED) + num(425, 330, 2, RED) + num(470, 90, 3, '#7d5fc0') + L(615, 480, 'signal starts', 24, INK, 'start') + L(460, 340, 'signal travels', 24, INK, 'start') + L(506, 100, 'brain makes the pain', 24, INK, 'start') + L(640, 560, 'thorn', 25) + thin(600, 550, 545, 540, INK, 3)
    return b + L(660, 480, 'thorn in the foot', 26) .replace('660', '665') + L(560, 110, 'brain', 28) + thin(520, 102, 396, 106, INK, 3) + L(560, 300, 'danger signal', 26, RED) + thin(470, 300, 334, 300, RED, 3)
put('expl.12.0', thorn(1)); put('term.8', thorn(0))
b = rect(440, 120, 260, 170, '#f8b98a', 6) + L(570, 212, 'hand', 32) + rect(440, 290, 260, 150, '#f4a9b9', 6) + L(570, 372, 'face', 32) + L(570, 90, "part of the brain's map", 26)
b += dashed([(120, 205), (210, 205)], '#9a9aa8', 5) + g(hand(0, 0, .8).replace(SKIN, '#fff6e0').replace('class="o"', 'class="o" stroke-dasharray="8 7"'), 90, 200) + dashed([(150, 205), (425, 205)], '#9a9aa8', 5) + L(290, 185, 'no signals', 25) + head(90, 375, 52, False) + arr(165, 375, 430, 375, TEAL, 8) + L(290, 355, 'signals', 25, TEAL)
put('expl.13.0', b + L(95, 300, 'missing hand', 24).replace('x="95"', 'x="100"') + L(400, 520, 'The hand patch is still there and still working.', 27))
b = rect(40, 440, 720, 60, WOOD, 6) + path('M400,120 L470,80 L470,440 L400,470Z', '#cfe6f2') + path('M400,120 L470,80 L470,440 L400,470Z', 'none', 7)
b += g(hand(0, 0, 1.05, SKIN, 1), 240, 360) + f'<g opacity=".55">{g(hand(0, 0, 1.05, SKIN, -1), 590, 360)}</g>'
put('expl.13.1', b + L(240, 180, 'the real hand', 28) + L(625, 180, 'in the mirror', 28) + L(435, 50, 'mirror', 28) + L(635, 214, 'like the other hand', 24) + L(400, 550, 'Seen from the front, a little to one side', 24))

# --- cards 15 to 18
b = ''
for y, who, exp, n, t in ((60, 'your own finger', 'expected', 3, 'feeling turned down'), (330, "a friend's finger", 'not expected', 12, 'feeling stays strong')):
    b += L(150, y + 40, who, 27) + g(hand(0, 0, .85), 150, y + 150) + arr(225, y + 130, 300, y + 130, INK, 5) + el(390, y + 130, 84, 60, PINK) + L(390, y + 125, 'brain:', 24) + L(390, y + 152, exp, 23) + arr(482, y + 130, 540, y + 130, INK, 5)
    b += pulses(555, 765, y + 160, n, 56) + L(660, y + 205, t, 24)
put('expl.14.0', b + thin(40, 300, 760, 300, '#c9b79a', 3))
house = f'<rect x="0" y="470" width="800" height="130" fill="#b9d99a"/>' + rect(300, 280, 260, 210, '#f2d8a7', 4) + poly([(270, 290), (430, 150), (590, 290)], '#c9563f') + rect(400, 380, 70, 110, '#8a5a2b', 4) + rect(325, 320, 56, 56, '#bfe0f2', 4) + rect(490, 320, 56, 56, '#bfe0f2', 4) + rect(110, 330, 30, 160, '#8a5a2b', 4) + circ(125, 280, 84, '#6fb35a') + circ(690, 110, 46, '#ffd84a')
P = [(125, 270), (352, 348), (430, 215), (690, 110), (518, 348), (435, 430)]
put('expl.15.0', house + ''.join(thin(*P[k], *P[k + 1], RED, 5) for k in range(5)) + ''.join(num(x, y, k + 1, RED) for k, (x, y) in enumerate(P)) + L(400, 50, 'dot: the eye stops.  line: the eye jumps', 27) + L(400, 560, 'This takes about two seconds.', 26))
b = ''
for x, t, new in ((200, 'usual', 0), (600, 'changed', 1)):
    b += L(x, 70, t, 32) + el(x, 210, 160, 110, PINK) + el(x - 78, 200, 62, 50, '#9fd6cf') + el(x + 78, 200, 62, 50, '#f8c48a') + L(x - 78, 196, 'seeing', 24) + L(x - 78, 222, 'part', 24) + L(x + 78, 196, 'hearing', 24) + L(x + 78, 222, 'part', 24)
    b += el(x - 90, 430, 40, 26, '#fff') + dot(x - 90, 430, 12) + L(x - 90, 490, 'eye', 27) + path(f'M{x+72},{460} q-16,-70 20,-70 q36,4 20,40 q-8,26 -40,30Z', SKIN) + L(x + 90, 500, 'ear', 27)
    b += (arr(x - 80, 398, x + 62, 258, RED, 8) + thin(x + 92, 384, x + 92, 340, '#9a9aa8', 7) + thin(x + 76, 326, x + 108, 346, INK, 6)) if new else (arr(x - 88, 398, x - 80, 258, TEAL, 8) + arr(x + 92, 384, x + 82, 258, OR, 8))
put('expl.16.0', b + thin(400, 90, 400, 510, '#c9b79a', 3) + L(400, 560, "a ferret's brain (a simple drawing)", 26))
cloud = path('M150,330 C80,330 80,230 150,235 C140,160 240,150 255,205 C310,160 370,220 335,265 C380,310 330,370 275,345 C240,400 170,390 150,330Z', '#7ab8e8')
star = poly([(570 + (130 if k % 2 == 0 else 48) * math.sin(k * math.pi / 8), 275 - (130 if k % 2 == 0 else 48) * math.cos(k * math.pi / 8)) for k in range(16)], '#f0a03c')
put('expl.17.0', cloud + star + L(225, 480, '1', 40) + L(570, 480, '2', 40))

# --- card 19: shark and robin
sand = '<rect width="800" height="600" fill="#bfe3ee"/>' + path('M-10,400 Q200,370 400,400 T810,395 L810,610 L-10,610Z', '#ead2a0')
shark = path('M90,180 L40,110 L120,160 C220,90 420,100 560,190 C600,215 612,240 590,246 C480,262 300,262 200,222 C160,206 130,200 110,196 L60,250Z', '#7f93a8') + path('M310,122 L350,50 L400,128Z', '#7f93a8') + path('M360,246 L330,320 L430,254Z', '#7f93a8') + dot(530, 190, 7) + path('M592,240 Q560,232 530,238', 'none', 4) + ''.join(thin(440 + k * 14, 180, 436 + k * 14, 214, INK, 3) for k in range(4)) + ''.join(dot(x, y, 4, '#2b3a4a') for x, y in ((562, 206), (574, 214), (584, 224), (560, 222), (572, 230), (548, 206)))
rings = ''.join(f'<ellipse cx="560" cy="470" rx="{r}" ry="{r*.9}" fill="none" stroke="#c07a00" stroke-width="4" stroke-dasharray="9 9"/>' for r in (110, 160, 210))
fish = el(560, 474, 74, 24, '#c9a86a') + poly([(488, 474), (456, 454), (456, 494)], '#c9a86a') + dot(606, 466, 5)
put('expl.18.0', sand + shark + rings + fish + L(180, 540, 'a fish under', 27) + L(180, 572, 'the sand', 27) + thin(275, 530, 470, 484, INK, 3) + L(690, 90, 'jelly-filled', 24) + L(690, 118, 'holes', 24) + thin(660, 130, 590, 214, INK, 3))
def robin(x, y, rot): return g(poly([(-10, 52), (10, 52), (14, 92), (-14, 92)], '#7a5c43') + el(0, 10, 32, 50, '#8d6b4f') + el(-30, 16, 12, 38, '#6e5039', 8) + el(30, 16, 12, 38, '#6e5039', -8) + circ(0, -44, 24, '#e8793b') + poly([(-7, -66), (7, -66), (0, -84)], '#4a3a2a'), x, y, 1, rot)
b = ''
for x, t, rn, rb in ((205, 'the usual magnetism', 0, 180), (595, 'turned by the coils', 90, 270)):
    b += L(x, 60, t, 27) + circ(x, 290, 150, '#fff') + robin(x, 290, rb)
    b += (arr(x, 128, x, 92, RED, 8) + L(x + 62, 122, 'north', 25, RED)) if rn == 0 else (arr(x + 156, 290, x + 196, 290, RED, 8) + L(x + 160, 185, 'north', 25, RED) + ''.join(rect(x - 160, yy, 320, 16, '#c9803c', 4) for yy in (86, 478)) + L(x, 530, 'coils of wire', 25))
put('expl.18.1', b + L(205, 480, 'round cage from above', 25) + L(400, 580, 'The bird tries to go south, away from north.', 26) )

# --- more word cards
put('term.6', bag(230, 420, 190, 240, '500 g') + bag(570, 420, 196, 254, '540 g', '#f2b96a') + L(400, 110, '40 grams more', 32, '#b85f0c') + L(400, 500, 'Only now can you feel a difference.', 28) + L(400, 540, 'So the just noticeable difference is 40 grams.', 26))
def ll(y, s): return thin(220, y, 580, y, INK, 7) + ''.join(thin(x, y, x + q * s * 44, y + d * 40, INK, 7) for x, q in ((220, 1), (580, -1)) for d in (-1, 1))
put('term.12', ll(200, 1) + ll(390, -1) + dashed([(220, 130), (220, 470)], TEAL, 3) + dashed([(580, 130), (580, 470)], TEAL, 3) + L(400, 540, 'Measure both lines between the dashes.', 28))
bell = path('M150,300 Q160,200 220,190 Q280,200 290,300 L306,324 L134,324Z', '#f2c14e') + circ(220, 340, 15, '#b8862b') + circ(220, 178, 12, '#b8862b')
put('term.13', bell + el(590, 340, 100, 32, '#a8603a') + rect(490, 230, 200, 112, '#a8603a', 2) + el(590, 230, 100, 32, '#f5e4c8') + circ(220, 450, 46, '#fff2a0') + circ(590, 450, 46, '#1f2f5c') + L(220, 120, 'high note', 30) + L(590, 120, 'low note', 30) + L(220, 550, 'bright', 30) + L(590, 550, 'dark', 30))

# --- steps of the activities
def eye(x, y): return el(x, y, 62, 40, '#fff') + circ(x, y, 24, '#8a5a2b') + dot(x, y, 11)
def ear(x, y, s=1): return g(path('M-30,70 C-60,-10 -50,-76 10,-78 C64,-76 60,-10 30,16 C8,36 14,80 -30,70Z', SKIN) + path('M-16,10 C-30,-40 10,-62 28,-34 C36,-10 4,-4 2,22', 'none', 5), x, y, s)
def tap(x, y): return path(f'M{x-80},{y+80} Q{x-76},{y} {x-10},{y} L{x+60},{y+4} L{x+80},{y+80}Z', '#3fae9f') + tube(f'M{x+70},{y-90} L{x+14},{y-22}', 24, SKIN) + thin(x - 30, y - 30, x - 46, y - 48, RED, 5) + thin(x - 4, y - 48, x - 8, y - 70, RED, 5)
b = ''.join(rect(x, 110, 230, 250, '#fff', 16) for x in (30, 285, 540)) + eye(145, 230) + ear(400, 235) + tap(655, 260) + ''.join(L(x, 405, t, 28) for x, t in ((145, 'you see it'), (400, "you hear 'now'"), (655, 'you feel a tap')))
put('setup.e1.0', b + L(400, 500, 'Which one is the quickest for you?', 30))
b = ''
for y, t, o in ((90, 'first catcher', 'sht'), (330, 'second catcher', 'ths')):
    b += L(40, y + 15, t, 28, INK, 'start')
    for k, c in enumerate(o):
        x = 40 + k * 260; n, f = {'s': ('seeing', '#9fd6cf'), 'h': ('hearing', '#d8c4f0'), 't': ('touch', '#f8c48a')}[c]
        b += rect(x, y + 40, 190, 100, f, 14) + L(x + 95, y + 100, n, 30) + (arr(x + 198, y + 90, x + 250, y + 90, INK, 6) if k < 2 else '')
put('setup.e1.6', b)
b = ''.join((circ(100 + k * 100, 290, 44, '#ffe38a') if k == 3 else '') + L(100 + k * 100, 302, str(v), 36) for k, v in enumerate((16, 18, 20, 21, 22, 24, 28)))
put('setup.e1.7', b + L(200, 210, 'three shorter', 27) + L(600, 210, 'three longer', 27) + thin(70, 230, 330, 230, INK, 4) + thin(470, 230, 730, 230, INK, 4) + arr(400, 430, 400, 346, OR, 7) + L(400, 470, 'the middle one', 30, '#b85f0c') + L(400, 90, 'centimetres, from the smallest to the biggest', 27))
def bottle(x, y, f): return rect(x - 18, y - 190, 36, 24, '#3fae9f', 5) + path(f'M{x-15},{y-166} L{x-15},{y-146} Q{x-36},{y-130} {x-36},{y-104} L{x-36},{y} L{x+36},{y} L{x+36},{y-104} Q{x+36},{y-130} {x+15},{y-146} L{x+15},{y-166}Z', '#f4fafc') + f'<rect x="{x-33}" y="{y-f}" width="66" height="{f-3}" fill="#7cc4ee"/>'
b = bottle(120, 400, 16) + bottle(260, 400, 20) + bottle(540, 400, 60) + bottle(680, 400, 68) + thin(40, 402, 760, 402, INK, 5) + L(190, 450, 'light pair', 30) + L(610, 450, 'heavy pair', 30) + qm(190, 170) + qm(610, 170)
put('setup.e2.0', b + L(400, 80, 'How much more water until you can feel it?', 28) + L(400, 540, 'The same for both, or more for one of them?', 27))
b = rect(110, 110, 580, 380, '#fff', 10) + L(400, 180, 'standard: 50 ml', 28) + L(400, 225, 'smallest extra: 5 ml', 28) + thin(170, 260, 630, 260, '#c9b79a', 3) + L(400, 330, '5 ÷ 50 × 100 = 10', 40, TEAL) + L(400, 400, 'share: 10 out of 100', 30) + L(400, 455, 'only an example: use your own numbers', 24)
put('setup.e2.5', b)
katori = lambda x, y, s=1: g(path('M-90,0 Q-80,80 -30,84 L30,84 Q80,80 90,0Z', '#c3cad4') + el(0, 0, 90, 20, '#e4e8ee') + ''.join(g(rect(-3, -14, 6, 24, '#5b3a26', 2) + circ(0, -16, 6, '#7a4e32'), dx, dy, 1, r) for dx, dy, r in ((-44, 0, 40), (-18, 4, -30), (10, -2, 60), (36, 4, 10), (58, -2, -50))), x, y, s)
peel = lambda x, y, s=1: g(path('M-90,10 Q0,-60 90,0 Q100,22 84,32 Q0,-16 -80,42 Q-100,30 -90,10Z', OR), x, y, s)
put('setup.a1.0', katori(210, 290, 1.3) + peel(590, 320, 1.3) + qm(210, 210) + qm(590, 210) + L(210, 460, 'crushed spice', 30) + L(590, 460, 'orange peel', 30) + L(400, 90, 'How long will you go on noticing each smell?', 28))
b = path('M70,600 L84,440 Q100,380 190,372 L260,374 Q330,392 322,480 L322,600Z', '#3f7fd0') + head(220, 220, 120, False)
b += katori(450, 420, .9) + tube('M640,560 L560,474 L520,462', 34, '#b98054') + dashed([(374, 256), (374, 400)], TEAL, 4) + thin(360, 256, 388, 256, TEAL, 4) + thin(360, 400, 388, 400, TEAL, 4) + L(470, 335, '10 centimetres', 26, TEAL) + clockface(660, 170, 70) + L(660, 280, 'start the clock', 26) + L(400, 50, 'breathe normally', 28)
put('setup.a1.1', b)
b = ''
for k, (t, u) in enumerate((('spice smell faded after', 'seconds'), ('score after 30 seconds', '0 to 5'), ('score after 1 minute', '0 to 5'), ('score after 3 minutes', '0 to 5'), ('orange, right after the spice', '0 to 5'))):
    y = 90 + k * 88; b += rect(60, y, 420, 72, '#fff', 6) + L(270, y + 46, t, 26) + rect(490, y, 120, 72, '#fff', 6) + L(680, y + 46, u, 26)
put('setup.a1.4', b + L(400, 62, 'my results', 30))
glove = '#f2a65a'
put('setup.a2.0', hand(170, 320, 1.5, glove) + brush(360, 330, 12) + brush(420, 330, 12) + rect(520, 170, 220, 170, '#c99a63', 4) + L(170, 490, 'stuffed glove', 27) + L(390, 490, 'two soft brushes', 27).replace('x="390"', 'x="390"') + L(640, 490, 'stiff card', 27))
def table(b1=None, b2=None):
    b = rect(40, 70, 720, 390, WOOD, 14)
    b += tube('M330,600 L240,420 L240,330', 46, BLUE) + hand(240, 260, .95) + tube('M470,600 L590,470 L640,380', 46, BLUE) + hand(646, 320, .95, SKIN, -1)
    b += hand(440, 260, .95, glove) + rect(396, 326, 90, 140, '#d06aa0', 8)
    b += rect(330, 110, 14, 320, '#8a5a2b', 2) + el(400, 585, 130, 50, BLUE) + circ(400, 545, 52, HAIR)
    for n, x in ((b1, 274), (b2, 474)):
        if n is not None: b += brush(x, 176 - n, 20)
    return b
put('setup.a2.1', table() + dashed([(250, 160), (440, 160)], TEAL, 4).replace('160', '150') + L(430, 130, '15 cm', 25, TEAL) + L(160, 130, 'real hand', 25) + L(560, 210, 'rubber', 25) + L(560, 238, 'hand', 25) + L(330, 52, 'the card stands up here', 25) + L(560, 440, 'cloth', 25).replace('x="560"', 'x="530"') )
put('setup.a2.2', table(0, 0) + L(400, 50, 'both brushes at the same moment', 28))
put('setup.a2.3', table(0, 34) + L(150, 45, 'first one brush,', 27) + L(620, 45, 'then the other', 27))
put('setup.a2.4', ''.join(rect(x, 180, 290, 220, '#fff', 14) + L(x + 145, 240, t, 29) + rect(x + 95, 270, 100, 90, CREAM, 8) for x, t in ((80, 'together'), (430, 'taking turns'))) + L(400, 110, 'How much did it feel like my hand?', 29) + L(400, 470, '0 is not at all, 5 is very much', 28))
bub = lambda x, t, c: path(f'M{x-140},170 h280 q20,0 20,20 v120 q0,20 -20,20 h-120 l-40,50 v-50 h-120 q-20,0 -20,-20 v-120 q0,-20 20,-20Z', c) + L(x, 268, t, 52)
put('setup.a3.0', bub(210, 'bouba', '#fff') + bub(590, 'kiki', '#fff') + L(210, 440, 'say BOO-bah', 28) + L(590, 440, 'say KEE-kee', 28) + L(400, 530, 'Two made-up words for two shapes', 28))
moon = f'<path class="o" d="M30,-60 A62,62 0 1 0 30,60 A48,48 0 1 1 30,-60Z" fill="#ffe38a"/>'
b = ''.join(rect(x, 120, 230, 250, f, 16) for x, f in ((30, '#ffe9c4'), (285, '#27305a'), (540, '#fff'))) + path('M75,300 A70,70 0 0 1 215,300Z', '#ffb52e') + thin(45, 300, 245, 300, INK, 5) + ''.join(thin(145 + 84 * math.cos(a), 300 - 84 * math.sin(a), 145 + 104 * math.cos(a), 300 - 104 * math.sin(a), OR, 6) for a in (.5, 1.05, 1.57, 2.1, 2.64)) + g(moon, 400, 245) + L(655, 215, '100', 40) + L(655, 270, '93', 40) + L(655, 325, '86 …', 40)
put('setup.p1.0', b + L(145, 415, 'morning', 28) + L(400, 415, 'evening', 28) + L(655, 415, 'counting back', 28) + L(400, 510, 'When will people catch the strip soonest?', 28))
def clock630(x, y, r): return circ(x, y, r, '#fff') + ''.join(L(x + .8 * r * math.sin(h * math.pi / 6), y - .8 * r * math.cos(h * math.pi / 6) + 9, str(h), 24) for h in range(1, 13)) + thin(x, y, x, y + r * .58, INK, 6) + thin(x, y, x + r * .42 * math.sin(6.5 * math.pi / 6), y - r * .42 * math.cos(6.5 * math.pi / 6), RED, 9) + dot(x, y, 8)
b = clock630(250, 280, 150) + rect(530, 110, 70, 350, '#d9b27a', 4) + ''.join(thin(530, 448 - k * 54, 558, 448 - k * 54, INK, 4) + L(615, 456 - k * 54, t, 24, INK, 'start') for k, t in enumerate(('0', '0.10', '0.14', '0.17', '0.20', '0.23', '0.25')))
put('setup.p1.3', b + L(250, 490, 'half past six', 28) + L(250, 524, 'in the evening', 28) + L(590, 510, 'time in seconds', 26) + L(400, 60, 'Day 2: the same people, the same test', 30))
b = L(410, 110, 'minutes', 28) + L(630, 110, 'mistakes', 28)
for y, t in ((140, 'first code'), (290, 'changed code')): b += rect(50, y, 240, 120, '#ffe9c4', 8) + L(170, y + 70, t, 29) + rect(310, y, 200, 120, '#fff', 8) + rect(530, y, 200, 120, '#fff', 8)
put('setup.c1.3', b + L(400, 490, 'Change only one thing, then try again.', 28))
b = g(hand(0, 0, 1.2), 200, 230, 1, 90) + ''.join(circ(x, y, 12, RED) for x, y in ((170, 214), (200, 236), (226, 210))) + L(560, 220, 'taps on a hand', 30) + pulses(80, 480, 440, 7, 56) + L(640, 430, 'pulses on a', 28) + L(640, 464, 'nerve thread', 28)
put('setup.c1.4', b + L(400, 560, 'What is the same? What is different?', 29))
b = ''
for r in range(5):
    for c in range(4): b += rect(40 + c * 180, 120 + r * 72, 176, 68, '#ffe9c4' if r == 0 else '#fff', 4)
put('setup.g1.3', b + ''.join(L(128 + c * 180, 163, t, 24) for c, t in enumerate(('player', 'right idea', 'good reason', 'total'))) + L(400, 80, 'Score sheet', 32) + L(400, 535, '1 point for the right idea, 1 for a good reason', 27))
put('setup.g1.4', rect(190, 100, 380, 400, '#fff', 20) + L(380, 170, 'My story', 36) + ''.join(thin(230, 230 + k * 52, 530, 230 + k * 52, '#c9b79a', 3) for k in range(5)) + g(rect(-12, -150, 24, 130, '#f2c14e', 3) + poly([(-12, -20), (12, -20), (0, 14)], '#f5e4c8') + poly([(-4, 2), (4, 2), (0, 14)], INK), 600, 400, 1.2, 25))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, s in OUT.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(s)
    print(len(OUT), 'pictures')
