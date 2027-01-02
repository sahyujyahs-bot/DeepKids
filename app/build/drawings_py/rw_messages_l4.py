"""Pictures for sci.body.messages-in-the-body.L4: python3 rw_messages_l4.py <out folder>"""
import os, sys
OUT = sys.argv[1]; sys.argv = [sys.argv[0], '/tmp/x_unused']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, clock, tumbler, spoon
from l5_two_strands import big, TEAL
BG, SKIN, SKIN2, PALE = '#fff6e0', '#b9794c', '#8d5a3b', '#f0d9bd'
RED, BLUE, PURP, YEL, PINK, LILAC, GREEN = '#d8402f', '#2f74c0', '#7a3fc4', '#f5b700', '#f4a9b8', '#e3cdf2', '#4f9a48'
O = {}
def put(k, b, bg=BG): O[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def st(d, col, w, extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def dash(d, col, w): return st(d, col, w, 'stroke-dasharray="4 14"')
def head(x, y, ang, col, s=16): return g(f'<polygon points="0,0 {-s*1.5},{-s*.8} {-s*1.5},{s*.8}" fill="{col}"/>', x, y, 1, ang)
def arr(x1, y1, x2, y2, col=INK, w=5):
    import math
    a = math.degrees(math.atan2(y2 - y1, x2 - x1)); c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return st(f'M{x1},{y1} L{x2-14*c:.0f},{y2-14*s:.0f}', col, w) + head(x2, y2, a, col, 8 + w * 1.4)
def sil(parts): return ''.join(st(d, INK, w + 6) for d, w, c in parts) + ''.join(st(d, c, w) for d, w, c in parts)
def L(*rows):  # labels: (x, y, text, size, colour, anchor)
    return ''.join(big(*r) for r in rows)
def lead(x1, y1, x2, y2): return st(f'M{x1},{y1} L{x2},{y2}', INK, 2.5) + dot(x2, y2, 5)
def body(x, y, s=1, c=PALE):
    return g(sil([('M0,-208 L0,-192', 84, c), ('M0,-150 L0,-110', 34, c), ('M-50,-92 L-88,0 L-100,88', 27, c), ('M50,-92 L88,0 L100,88', 27, c),
        ('M-30,70 L-34,246', 40, c), ('M30,70 L34,246', 40, c), ('M-34,-90 L-28,62 L28,62 L34,-90 Z', 50, c), ('M0,-90 L0,60', 60, c)]), x, y, s)
def brain(x, y, s=1): return g(f'<path class="o" style="stroke-width:{4 / max(1, s):.1f}" d="M-32,8 C-44,-20 -18,-36 0,-34 C26,-36 42,-14 32,8 C26,20 6,16 0,18 C-10,20 -26,22 -32,8Z" fill="{PINK}"/>' + st('M-24,-8 q6,-10 12,-2 q6,8 12,0 q6,-10 14,-2 M-18,6 q8,8 16,0 q8,-8 18,2 M-8,-24 q8,8 18,2', INK, 1.6), x, y, s)
def kidney(x, y, s=1, flip=1): return f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path class="o" d="M-10,-30 C16,-36 26,-10 22,8 C18,34 -8,34 -12,20 C-14,10 2,4 0,-4 C-2,-12 -20,-20 -10,-30Z" fill="#a8483c"/></g>'
def nerves(x, y, s=1, col=YEL): return g(''.join(st(d, col, w) for d, w in (('M0,-180 L0,40', 9), ('M0,-100 L50,-92 L88,0 L100,90', 4), ('M0,-100 L-50,-92 L-88,0 L-100,90', 4), ('M0,40 L30,80 L34,246', 4), ('M0,40 L-30,80 L-34,246', 4),
    ('M0,-60 L40,-46 M0,-60 L-40,-46 M0,-20 L40,-6 M0,-20 L-40,-6 M0,15 L36,30 M0,15 L-36,30', 3))), x, y, s)
def vessels(x, y, s=1, dots=True):
    b = ''.join(st(d, RED, w) for d, w in (('M0,-200 L0,40', 9), ('M0,-96 L50,-92 L88,0 L100,90', 7), ('M0,-96 L-50,-92 L-88,0 L-100,90', 7), ('M0,40 L30,80 L34,246', 7), ('M0,40 L-30,80 L-34,246', 7), ('M0,-10 L36,0 M0,-10 L-36,0', 6)))
    b += f'<path class="o" d="M4,-44 C-22,-62 -20,-86 2,-78 C22,-90 30,-62 4,-44Z" fill="{RED}"/>'
    if dots: b += ''.join(dot(a, c, 5, PURP) for a, c in ((0, -150), (0, -120), (0, -20), (0, 20), (70, -45), (94, 40), (-70, -45), (-94, 40), (33, 130), (34, 200), (-33, 130), (-34, 200), (0, -190), (22, 70), (-22, 70)))
    return g(b, x, y, s)
def face(closed=False): return (st('M-22,-2 q7,7 14,0 M8,-2 q7,7 14,0', INK, 3) if closed else dot(-15, -2, 4.5) + dot(15, -2, 4.5)) + st('M-10,20 q10,8 20,0', INK, 3)
def kid(x, y, s=1, shirt='#ef9a35', skin=SKIN, hair='plait', closed=False, arms=(), legs=True, flip=1, pants='#3c4a7d'):
    p = [('M-24,90 L-26,210', 34, pants), ('M24,90 L26,210', 34, pants)] if legs else []
    p += [('M0,-50 L0,-20', 26, skin), ('M-24,0 L-22,86 L22,86 L24,0 Z', 44, shirt)] + [(d, 24, skin) for d in arms]
    h = circ(0, -92, 46, '#2b2030') + (''.join(st(f'M{k*40},-80 L{k*46},-10', '#2b2030', 15) for k in (-1, 1)) if hair == 'plait' else circ(34, -138, 16, '#2b2030') if hair == 'bun' else '')
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + h + sil(p) + el(0, -84, 38, 42, skin) + st('M-36,-96 Q0,-136 36,-96', '#2b2030', 14) + g(face(closed), 0, -84) + '</g>'
# ---- arm and backbone from behind: origin = the bump at the bottom of the neck
def back(x, y, s=1, c=PALE, br=True, muscle=True):
    b = sil([('M0,-84 L0,-70', 96, c), ('M0,-40 L0,10', 42, c), ('M-62,46 L-112,130 L-120,250', 40, c), ('M-44,46 L-38,230 L38,230 L44,46 Z', 58, c), ('M0,50 L0,230', 70, c), ('M52,36 L240,34', 46, c), ('M240,34 L388,30', 36, c), ('M388,30 L424,26', 20, c)])
    b += ''.join(rect(-11, k * 21 - 34, 22, 15, '#fffdf4', 5) for k in range(14))
    if muscle: b += el(140, 38, 58, 15, '#e0705f')
    if br: b += brain(0, -84, 1.1)
    return g(b, x, y, s)
IN, OUTP = 'M424,22 L240,22 L60,20 Q20,14 2,2', 'M2,10 Q20,30 60,36 L128,38'
def arcpath(x, y, s=1, up=False):
    b = st(IN, BLUE, 7) + head(150, 21, 180, BLUE, 15) + st(OUTP, RED, 7) + head(142, 38, 0, RED, 15) + dot(424, 22, 9, BLUE)
    if up: b += dash('M0,-2 L0,-74', BLUE, 7) + head(0, -62, -90, BLUE, 15)
    return g(b, x, y, s)
def fire(x, y, s=1): return g(f'<path class="o" d="M-30,0 C-40,-30 -14,-36 -16,-62 C6,-48 2,-30 12,-26 C16,-36 12,-44 16,-52 C36,-30 38,-12 28,0Z" fill="#f08a24"/>', x, y, s)
def pot(x, y, s=1): return g(f'<path class="o" d="M-60,-40 L60,-40 C70,40 40,50 0,50 C-40,50 -70,40 -60,-40Z" fill="#b9c0cc"/>' + rect(-70, -52, 140, 14, '#d9dee6', 7), x, y, s)
def steam(x, y): return ''.join(st(f'M{x+k},{y} q-10,-14 0,-28 q10,-14 0,-28', '#a9a9b5', 4) for k in (-26, 0, 26))
# ==== intro
put('hook', big(200, 50, 'hot pot', 34) + big(600, 50, '2 tumblers of water', 34) + st('M400,20 L400,580', INK, 3) + pot(130, 360, 1.2) + steam(130, 270) + fire(130, 470, .9) +
    g(sil([('M390,250 L300,290', 46, SKIN), ('M300,290 L262,282', 16, SKIN), ('M300,296 L258,302', 16, SKIN), ('M300,300 L262,322', 16, SKIN)]), -36, 0) + arr(290, 210, 366, 180, RED, 7) + L((200, 540, 'hand away: less than 1 second', 25),) +
    ''.join(tumbler(a, 250, 100, 140) + path(f'M{a+5},290 L{a+95},290 L{a+90},386 L{a+10},386 Z', '#8fd0f0') for a in (460, 590)) + clock(740, 300, 40, .6) + L((600, 540, 'water out: a long while later', 25)))
put('summary', back(190, 210) + arcpath(190, 210) + pot(700, 292, .9) + steam(700, 214) + L((560, 110, 'the message comes in', 28, BLUE), (420, 370, 'the order goes out', 28, RED), (420, 404, 'to the arm muscle', 28, RED)) + lead(560, 122, 520, 226) + lead(380, 344, 330, 252) + big(430, 540, 'the message turns round in the spinal cord', 28))
# ==== cards
put('expl.0', body(200, 272, .95) + nerves(200, 272, .95) + brain(200, 84, .9) + body(580, 272, .95) + vessels(580, 272, .95) + st('M400,20 L400,580', INK, 2) + L((200, 570, 'nerves: fast', 30), (600, 570, 'hormones in the blood: slower', 26)) +
    L((320, 60, 'brain', 25, INK, 'start'), (700, 250, 'heart', 25, INK, 'start')) + lead(312, 54, 232, 74) + lead(696, 244, 600, 214) + L((680, 420, 'hormone', 25, PURP, 'start'),) + lead(674, 414, 616, 396))
def neuron(y=300):
    b = ''.join(st(d, '#c9607a', 9) for d in (f'M130,{y} L60,{y-70} M95,{y-35} L50,{y-28}', f'M130,{y} L50,{y+10}', f'M130,{y} L64,{y+80} M96,{y+40} L48,{y+46}'))
    return b + st(f'M150,{y} L690,{y}', INK, 20) + st(f'M150,{y} L690,{y}', PINK, 14) + ''.join(st(f'M690,{y} L740,{y+k}', INK, 12) + st(f'M690,{y} L740,{y+k}', PINK, 7) + circ(744, y + k, 9, PINK) for k in (-36, 0, 36)) + circ(150, y, 46, PINK) + circ(150, y, 16, '#c9607a')
NL = L((120, 150, 'short branches:', 26), (120, 180, 'messages come in', 26), (210, 420, 'cell body', 26), (450, 250, 'one long, thin part: the fibre', 28), (640, 420, 'end of the fibre:', 26), (640, 450, 'the message goes on', 26)) + lead(110, 192, 74, 232) + lead(200, 396, 166, 342) + lead(660, 394, 738, 346)
put('expl.1', big(400, 60, 'A neuron (a nerve cell)', 36) + neuron() + NL + arr(300, 350, 480, 350, TEAL, 6) + big(390, 540, 'not to scale: a real fibre is far longer and thinner', 25))
put('term.0', neuron() + L((450, 250, 'one long, thin fibre', 30), (170, 410, 'cell body', 28)) + lead(165, 384, 155, 342))
b = sil([('M330,300 L640,300', 190, '#f3e3c3')]) + el(330, 300, 44, 96, '#fbf0d8')
import random; random.seed(3)
pts = [(330 + dx, 300 + dy) for dy in range(-72, 73, 24) for dx in ((-14, 12) if abs(dy) < 60 else (0,))]
b += ''.join(st(f'M{a},{c} L{190+(k*37)%70},{c+(c-300)*.35:.0f}', INK, 15) + st(f'M{a},{c} L{190+(k*37)%70},{c+(c-300)*.35:.0f}', YEL if k % 3 else '#f08a24', 10) for k, (a, c) in enumerate(pts))
put('expl.1.0', big(400, 60, 'A nerve, cut open', 36) + b + L((190, 500, 'many fibres', 30), (540, 480, 'the wrapping', 30)) + lead(190, 468, 210, 400) + lead(540, 448, 560, 396) + big(400, 560, 'drawn much bigger than it is', 25))
def side(x, y, c=PALE):  # a body from the side, facing right
    return g(sil([('M6,-208 L10,-196', 84, c), ('M0,-150 L0,-110', 34, c), ('M0,-84 L4,62', 78, c), ('M4,70 L8,240', 46, c), ('M8,246 L48,250', 24, c), ('M2,-84 L-2,10 L40,70', 26, '#e6c9a6')]) + brain(4, -206, 1), x, y)
put('expl.1.1', side(330, 300) + st('M316,120 C312,180 300,230 302,320 L306,360', '#e0a800', 12) + st('M306,360 C316,420 330,500 334,545 L372,552', YEL, 6) + dot(376, 552, 8, INK) +
    L((470, 90, 'brain', 30, INK, 'start'), (470, 210, 'spinal cord,', 30, INK, 'start'), (470, 244, 'inside the backbone', 30, INK, 'start'), (470, 440, 'one single fibre', 30, INK, 'start'), (470, 474, 'to the big toe', 30, INK, 'start')) + lead(462, 82, 366, 96) + lead(462, 212, 306, 226) + lead(462, 436, 326, 452))
# dominoes
b = ''.join(g(rect(-11, -130, 22, 130, '#fffdf4', 4) + dot(0, -100, 5) + dot(0, -30, 5), 90 + k * 62, 440, 1, max(0, [62, 62, 62, 58, 40, 20][k]) if k < 6 else 0) for k in reversed(range(11)))
put('expl.2', big(400, 70, 'The falling moves along.', 34) + big(400, 112, 'Each domino stays where it is.', 34) + rect(20, 440, 760, 30, '#c9a06a', 4) + b + arr(300, 200, 620, 200, RED, 8) + L((170, 530, 'already fallen', 28), (600, 530, 'still standing', 28)))
def fibre(y, op=None, h=70, x0=40, x1=760):
    b = rect(x0, y, x1 - x0, h, '#fbd5dc', 12); gates = [a for a in (x0 + 60 + k * 100 for k in range(7)) if a < x1 - 30]
    for k, a in enumerate(gates):
        for yy in (y, y + h):
            b += rect(a - 22, yy - 8, 44, 16, '#f0c23a', 4) if k != op else rect(a - 34, yy - 8, 16, 16, '#f0c23a', 3) + rect(a + 18, yy - 8, 16, 16, '#f0c23a', 3)
    return b, gates
def ion(x, y, r=13): return circ(x, y, r, '#8f6ad8') + big(x, y + 8, '+', 24, '#fff')
b, _ = fibre(240, None, 130)
put('expl.2.0', big(400, 60, 'The fibre is resting', 36) + b + ''.join(ion(70 + k * 62, 180 + (k % 2) * 26) for k in range(12)) + ''.join(ion(90 + k * 62, 416 + (k % 2) * 26) for k in range(11)) + ion(260, 300) + ion(560, 310) +
    L((400, 136, 'outside: salty liquid, many sodium ions', 27), (410, 310, 'inside', 28), (200, 520, 'sodium ion', 27), (620, 520, 'gate, shut', 27)) + lead(160, 496, 152, 458) + lead(622, 496, 606, 380))
b = big(400, 50, 'The open gate moves along', 34)
for n, op in enumerate((1, 3, 5)):
    f, gs = fibre(130 + n * 155, op, 64, 130, 790); a = 130 + 60 + op * 100
    b += f + big(66, 172 + n * 155, ['first', 'then', 'then'][n], 28) + arr(a, 102 + n * 155, a, 150 + n * 155, PURP, 5) + ion(a, 92 + n * 155, 12) + ion(a - 22, 176 + n * 155, 12) + ion(a + 20, 172 + n * 155, 12)
put('expl.2.1', b + ion(150, 566, 12) + big(172, 575, 'sodium ions go in at the open gate', 27, INK, 'start'))
def syn(x, y, s, stage):
    b = f'<path class="o" d="M-190,-60 L-70,-60 Q-10,-100 -8,0 Q-10,100 -70,60 L-190,60Z" fill="{PINK}"/>' + rect(40, -110, 150, 220, LILAC, 30)
    b += ''.join(path(f'M40,{k-14} L26,{k-14} L26,{k+14} L40,{k+14}', '#fff', 5, GREEN) for k in (-60, 0, 60))
    if stage == 1: b += ''.join(dot(-40 + (k % 2) * 16, -44 + k * 18, 7, PURP) for k in range(6)) + arr(-180, 0, -80, 0, YEL, 12)
    if stage == 2: b += ''.join(dot(a, c, 7, PURP) for a, c in ((2, -62), (12, -30), (4, 4), (14, 34), (4, 66), (16, -2)))
    if stage == 3: b += ''.join(dot(33, k, 8, PURP) for k in (-60, 0, 60)) + arr(70, 0, 170, 0, YEL, 12)
    return g(b, x, y, s)
put('expl.3', big(400, 56, 'A synapse, very close up', 36) + syn(390, 290, 1.75, 2) + L((170, 130, 'end of one fibre', 28), (630, 540, 'next cell', 28), (400, 540, 'receptors', 28, GREEN), (170, 470, 'chemical', 28, PURP), (380, 122, 'the gap', 28)) +
    lead(440, 514, 446, 410) + lead(206, 444, 396, 408) + lead(396, 134, 422, 190))
put('expl.3.0', ''.join(syn(a, 300, .62, n + 1) + st(f'M{a+132},90 L{a+132},510', INK, 2) * (n < 2) + big(a, 130, str(n + 1), 44) for n, a in enumerate((134, 400, 666))) + L((134, 430, 'the signal', 27), (134, 462, 'arrives', 27), (400, 430, 'the chemical', 27), (400, 462, 'crosses the gap', 27), (666, 430, 'a new signal', 27), (666, 462, 'starts', 27)))
ARC = back(190, 220) + arcpath(190, 220) + pot(706, 306, .9) + steam(706, 228)
ARL = L((540, 130, 'in: fingertip to spinal cord', 27, BLUE), (430, 370, 'out: to the muscle', 27, RED), (430, 402, 'that bends the elbow', 27, RED), (400, 480, 'backbone, with the', 27, INK, 'start'), (400, 512, 'spinal cord inside', 27, INK, 'start')) + lead(540, 142, 500, 236) + lead(380, 344, 330, 264) + lead(392, 476, 204, 440)
put('expl.4', big(460, 56, 'A reflex arc', 36) + ARC + ARL)
put('term.7', ARC + ARL)
def cordzoom(lab=True):
    b = el(300, 310, 270, 200, '#fdf0d5') + path('M150,230 C200,200 260,290 300,290 C340,290 400,200 450,230 C470,290 380,320 380,350 C380,420 430,420 400,440 C340,450 320,380 300,380 C280,380 260,450 200,440 C170,420 220,420 220,350 C220,320 130,290 150,230Z', '#e9cfd8')
    b += st('M780,170 L560,200 L438,246', BLUE, 9) + head(434, 248, 160, BLUE, 16)
    b += st('M396,268 L330,330', '#3a9b57', 9) + circ(398, 264, 14, '#3a9b57') + head(324, 336, 135, '#3a9b57', 14)
    return b + st('M340,384 C420,430 560,420 780,440', RED, 9) + circ(318, 372, 18, RED) + head(776, 440, 4, RED, 16)
put('expl.4.0', big(400, 46, 'Inside the spinal cord, cut across', 32) + cordzoom() + L((676, 130, 'coming in from', 25, BLUE), (676, 158, 'the fingertip', 25, BLUE), (676, 484, 'going out to', 25, RED), (676, 512, 'the muscle', 25, RED), (120, 120, 'short neuron', 26, '#2c7a44'), (650, 310, 'gap 1', 28), (120, 560, 'gap 2', 28)) +
    lead(150, 132, 354, 302) + lead(608, 300, 420, 258) + lead(166, 548, 318, 346))
put('expl.5', big(530, 60, 'Two ways at the same time', 32) + back(190, 220) + arcpath(190, 220, 1, True) + pot(706, 306, .9) + steam(706, 228) + L((270, 130, 'up to the brain: you feel it', 26, BLUE, 'start'), (270, 380, 'short way: back to the muscle,', 26, RED, 'start'), (270, 412, 'so your hand moves first', 26, RED, 'start')) + lead(262, 134, 198, 172) + lead(330, 354, 326, 262))
b = st('M60,330 L740,330', INK, 6) + head(764, 330, 0, INK, 18)
for a, n, t1, t2, c in ((110, 1, 'finger on', 'the hot pot', INK), (290, 2, 'hand moves', 'away', RED), (480, 3, 'you feel', 'the pain', BLUE), (670, 4, 'you think', 'about it', TEAL)): b += circ(a, 330, 30, '#fff') + big(a, 342, str(n), 34, c) + big(a, 410, t1, 28, c) + big(a, 444, t2, 28, c)
put('expl.5.0', big(400, 180, 'What happens first, and what comes after', 34) + b)
def glands(x, y, s=1):
    b = brain(0, -206, 1) + circ(0, -180, 8, PURP) + path('M-16,-122 Q0,-104 16,-122 Q14,-132 0,-126 Q-14,-132 -16,-122Z', '#f08a24')
    b += kidney(-26, 16, .8) .replace('scale(0.8 0.8)', 'scale(-0.8 0.8)') + kidney(26, 16, .8) + el(-28, -14, 13, 7, YEL) + el(28, -14, 13, 7, YEL) + path('M-30,-36 Q0,-52 34,-44 Q36,-32 6,-34 Q-14,-28 -30,-36Z', '#7ab648')
    return g(b, x, y, s)
GL = L((500, 60, 'gland under the brain', 27, PURP, 'start'), (500, 200, 'thyroid gland', 27, '#b85f10', 'start'), (500, 300, 'pancreas', 27, GREEN, 'start'), (500, 430, '2 adrenal glands,', 27, '#9a7400', 'start'), (500, 462, 'on top of the kidneys', 27, '#9a7400', 'start')) + lead(492, 62, 290, 117) + lead(492, 194, 290, 186) + lead(492, 294, 300, 264) + lead(492, 426, 312, 288)
put('expl.6', body(280, 312, 1.05) + glands(280, 312, 1.05) + GL); put('term.9', O['expl.6'] and body(280, 312, 1.05) + glands(280, 312, 1.05) + GL)
b = ''.join(circ(a, c, 42, '#f7d774') + circ(a, c, 13, '#c9952c') for a, c in ((210, 210), (300, 200), (390, 206), (480, 200), (210, 410), (300, 418), (390, 414), (480, 418)))
b = el(345, 310, 250, 190, '#fbeab5') + b + st('M30,310 L720,310', INK, 86) + st('M30,310 L720,310', '#e8604f', 78) + ''.join(dot(a, c, 8, PURP) for a, c in ((212, 256), (300, 250), (392, 256), (480, 250), (212, 364), (300, 370), (392, 364), (260, 290), (350, 300), (430, 320), (520, 300), (580, 325), (640, 300), (690, 320))) + arr(560, 220, 700, 220, INK, 6)
put('expl.6.0', big(345, 70, 'Inside a gland that makes a hormone', 34) + b + L((640, 190, 'blood flows on', 27), (120, 560, 'cell of the gland', 27), (640, 440, 'hormone', 27, PURP), (440, 560, 'blood vessel', 27, RED)) + lead(160, 534, 206, 440) + lead(640, 414, 640, 312) + lead(440, 534, 540, 340))
# water
steps = [('1', 'water goes', 'into the gut', '#8fd0f0'), ('2', 'from the gut', 'into the blood', '#e8604f'), ('3', 'brain sensors', 'notice it', PINK), ('4', 'the gland sends', 'less ADH', '#c9a4f0'), ('5', 'the kidneys let', 'water out', '#f5d36b')]
pos = [(140, 180), (400, 180), (660, 180), (530, 440), (270, 440)]
b = arr(226, 180, 314, 180) + arr(486, 180, 574, 180) + arr(640, 330, 592, 380) + arr(444, 440, 356, 440)
ic = [tumbler(-32, -40, 64, 84) + path('M-29,-16 L29,-16 L24,42 L-24,42Z', '#5bb7e6'), st('M-60,0 L60,0', RED, 44) + ''.join(dot(k, (k % 3) * 8 - 6, 6, '#8fd0f0') for k in (-44, -20, 2, 24, 46)), brain(0, 8, 1.4), brain(0, -14, 1) + circ(0, 14, 11, PURP) + dot(-14, 42, 5, PURP) + dot(12, 48, 5, PURP), kidney(-26, -10, 1.1, -1) + kidney(26, -10, 1.1) + st('M-8,10 L0,50 L8,10', YEL, 7)]
put('expl.7', big(400, 52, 'After two tumblers of water', 34) + b + ''.join(circ(a, c, 76, '#fffdf4') + g(ic[k], a, c) + circ(a - 70, c - 56, 22, TEAL) + big(a - 70, c - 47, steps[k][0], 28, '#fff') + big(a, c + 108, steps[k][1], 26) + big(a, c + 138, steps[k][2], 26) for k, (a, c) in enumerate(pos)))
def kid2(x, n, w, col, drops):
    return kidney(x - 70, 250, 2, -1) + kidney(x + 70, 250, 2) + st(f'M{x-36},270 L{x-14},400 M{x+36},270 L{x+14},400', YEL, 9) + path(f'M{x-50},400 Q{x},380 {x+50},400 Q{x+64},{400+w*2} {x},{410+w*2} Q{x-64},{400+w*2} {x-50},400Z', col) + ''.join(dot(x - 110 + (k * 47) % 220, 130 + (k * 29) % 50, 8, PURP) for k in range(n))
put('expl.7.0', kid2(200, 14, 22, '#d99a1e', 1) + kid2(600, 3, 62, '#fbeb9c', 5) + st('M400,30 L400,580', INK, 2) + L((200, 64, 'lots of ADH', 32, PURP), (200, 100, 'save water', 28), (600, 64, 'little ADH', 32, PURP), (600, 100, 'let water out', 28), (200, 520, 'a little pee, dark', 27), (600, 568, 'a lot of pee, pale', 27), (290, 400, 'bladder', 25, INK, 'start')) + lead(286, 392, 240, 410))
def rcell(x, y, col, lock, full=False, r=62):  # a cell with a receptor on top; lock 'V' fits the round hormone
    shape = path(f'M{x-16},{y-r+4} L{x-16},{y-r-22} M{x+16},{y-r+4} L{x+16},{y-r-22} M{x-16},{y-r+2} L{x+16},{y-r+2}', 'none', 7, GREEN) if lock == 'U' else path(f'M{x-20},{y-r-22} L{x},{y-r+2} L{x+20},{y-r-22}', 'none', 7, '#d9622b') if lock == 'V' else ''
    return circ(x, y, r, col) + shape + (dot(x, y - r - 12, 11, PURP) if full else '')
put('expl.8', big(400, 50, 'The hormone goes past every cell', 34) + rect(-10, 110, 820, 120, '#f0897c', 0) + ''.join(dot(40 + k * 66, 145 + (k * 37) % 56, 11, PURP) for k in range(12)) + arr(300, 88, 500, 88) +
    rcell(110, 370, '#d6dde6', 'V') + rcell(300, 370, '#ffe28a', 'U', True) + rcell(500, 370, '#d6dde6', 'V') + rcell(690, 370, '#d6dde6', '') + L((300, 480, 'target cell:', 28), (300, 512, 'right receptor,', 26), (300, 542, 'it answers', 26), (110, 480, 'another', 26), (110, 510, 'receptor', 26), (500, 480, 'another', 26), (500, 510, 'receptor', 26), (690, 480, 'no receptor', 26), (690, 510, 'on this side', 26), (110, 88, 'hormone', 26, PURP)) + lead(110, 94, 106, 148))
O['expl.8'] = O['expl.8'].replace('it answers', 'so it answers').replace('no receptor', 'no receptor').replace('on this side', 'at all')
b = ''
for a, n, t, t2, ic in ((140, 'heart cell', 'beats', 'harder', f'<path class="o" d="M4,34 C-50,0 -40,-44 2,-22 C44,-48 56,0 4,34Z" fill="{RED}"/>'), (400, 'liver cell', 'lets sugar', 'out', path('M-54,-16 Q0,-44 56,-22 Q50,16 -10,30 Q-50,30 -54,-16Z', '#9a4a34')), (660, 'muscle cell', 'goes loose, so the', 'air tube opens', circ(0, 0, 40, '#e9a79a') + circ(0, 0, 26, '#fffdf4'))):
    b += rcell(a, 240, '#ffe9b0', 'U', True, 84) + g(ic, a, 246, 1) + L((a, 370, n, 30), (a, 500, t, 27, TEAL), (a, 532, t2, 27, TEAL)) + arr(a, 390, a, 464)
put('expl.8.0', big(400, 50, 'The same hormone: adrenaline', 34) + b + big(270, 130, 'adrenaline', 26, PURP) + lead(210, 124, 156, 142))
rows = [('How fast?', 'a fraction', 'of a second', 'seconds', 'to hours'), ('Where to?', 'one exact', 'place', 'everywhere', 'the blood goes'), ('How long?', 'stops when the', 'signals stop', 'until the blood', 'is cleared')]
b = rect(20, 30, 760, 540, '#fffdf4', 10) + rect(200, 30, 290, 540, '#fff0b8', 0) + rect(490, 30, 290, 540, '#e8dcf7', 0) + st('M20,120 L780,120 M20,270 L780,270 M20,420 L780,420', INK, 3) + L((345, 88, 'nerve message', 31), (635, 88, 'hormone message', 31))
for n, r in enumerate(rows): b += big(110, 204 + n * 150, r[0], 29) + big(345, 188 + n * 150, r[1], 29) + big(345, 224 + n * 150, r[2], 29) + big(635, 188 + n * 150, r[3], 29) + big(635, 224 + n * 150, r[4], 29)
put('expl.9', b)
def dog(x, y, s=1, flip=1): return f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + sil([('M-60,0 L50,0', 54, '#b5793f'), ('M-62,10 L-62,70 M-40,10 L-38,70 M30,10 L32,70 M52,10 L54,70', 15, '#b5793f'), ('M-84,-6 L-112,-46', 12, '#b5793f'), ('M62,-26 L84,-52', 40, '#b5793f'), ('M92,-50 L122,-44 M92,-40 L116,-26', 12, '#b5793f')]) + path('M66,-76 L54,-44 L78,-56Z', '#7c4d22') + dot(94, -60, 4) + '</g>'
def scare(x, y, s):
    return body(x, y, s) + g(st('M30,-186 L4,-176 L0,40 L30,80 L34,246 M0,40 L-30,80 L-34,246 M0,-100 L50,-92 L88,0 M0,-100 L-50,-92 L-88,0', YEL, 7) + brain(0, -206, 1) + kidney(26, 16, .8) + kidney(-26, 16, .8, -1) + el(-28, -14, 13, 7, '#f08a24') + el(28, -14, 13, 7, '#f08a24') + ''.join(dot(a, c, 5.5, PURP) for a, c in ((-44, -40), (-50, -64), (46, -40), (54, -60), (-76, -20), (78, -24), (-20, 60), (22, 66), (-44, 120), (46, 130), (14, -60), (-16, -74), (12, -140), (-44, 180), (46, 190), (-10, -40), (104, 50), (-104, 50))), x, y, s)
put('expl.10', dog(112, 440, .86) + st('M192,340 q18,10 18,34 M208,324 q26,16 26,52', INK, 4) + scare(360, 300, 1.02) + circ(520, 92, 24, YEL) + big(520, 103, '1', 30) + L((554, 90, 'nerves: you jump', 27, INK, 'start'), (554, 122, 'at once', 27, INK, 'start')) + circ(520, 292, 24, PURP) + big(520, 303, '2', 30, '#fff') + L((554, 290, 'adrenaline from', 27, INK, 'start'), (554, 322, 'the glands on', 27, INK, 'start'), (554, 354, 'the kidneys goes', 27, INK, 'start'), (554, 386, 'into the blood', 27, INK, 'start')) + lead(494, 292, 396, 288) + lead(494, 94, 396, 112))
b = st('M150,430 L740,430', INK, 5) + head(764, 430, 0, INK, 16) + st('M160,120 L160,430', INK, 3)
b += rect(160, 180, 90, 60, YEL, 8) + path('M176,370 L210,300 L500,300 L700,370Z', '#c9a4f0')
put('expl.10.0', big(400, 60, 'After the dog barks', 34) + b + L((268, 220, 'nerves: start at once, stop soon', 27, INK, 'start'), (350, 348, 'adrenaline in the blood', 27), (160, 476, 'bark!', 28), (420, 476, 'a minute later', 28), (670, 476, 'some minutes', 28), (670, 508, 'later', 28), (400, 560, 'time', 28)))
def gut(x, y): return st(f'M{x-90},{y+60} C{x-90},{y-90} {x+90},{y-90} {x+90},{y+60}', INK, 62) + st(f'M{x-90},{y+60} C{x-90},{y-90} {x+90},{y-90} {x+90},{y+60}', '#f0b9a5', 54)
put('expl.11', big(400, 50, 'The test of 1902', 34) + gut(210, 340) + path('M500,200 Q600,150 720,190 Q730,240 620,236 Q540,262 500,200Z', '#e9c75f') + st('M230,262 C300,190 400,300 520,226', RED, 14) + ''.join(dot(a, c, 6, PURP) for a, c in ((262, 243), (300, 234), (340, 242), (380, 254), (420, 260), (460, 252), (496, 240))) + head(440, 196, -10, RED, 1) +
    st('M190,262 L196,200', YEL, 7) + st('M206,150 L220,110 L560,110 L580,150', YEL, 7) + st('M184,166 L216,184 M186,186 L214,164', INK, 5) + st('M610,240 C610,300 600,330 600,370', '#9a7a20', 9) + ''.join(el(600, 400 + k * 30, 8, 12, '#f6e29a') for k in range(2)) +
    L((400, 92, 'nerve, cut', 26), (210, 462, 'piece of gut,', 26), (210, 492, 'with acid put in', 26), (400, 330, 'blood vessel', 26, RED), (400, 362, 'still joined', 26, RED), (640, 300, 'pancreas', 26, INK, 'start'), (600, 486, 'the juice still comes', 26)) + lead(676, 274, 680, 222))
b = f'<path class="o" d="M250,560 L250,440 C140,400 110,190 260,110 C400,40 560,110 566,230 L600,300 L562,318 L560,380 C556,420 500,424 440,416 L440,560Z" fill="{PALE}"/>'
b += g(brain(0, 0, 4.2), 330, 226) + el(372, 300, 26, 17, '#4aa3a0') + st('M378,316 L384,336', '#4aa3a0', 8) + circ(386, 350, 13, PURP) + st('M300,290 C300,340 296,440 300,560', PINK, 26)
put('expl.12', b + L((560, 440, 'hypothalamus', 28, '#2b7a77', 'start'), (480, 520, 'pituitary gland,', 28, PURP, 'start'), (480, 554, 'as big as a pea', 28, PURP, 'start'), (600, 110, 'brain', 28, INK, 'start')) + lead(592, 104, 440, 170) + lead(610, 412, 394, 302) + lead(500, 490, 390, 358))
b = rect(300, 470, 180, 90, '#b5651d', 8)
b += st('M390,470 L390,330 C390,240 430,180 520,140', INK, 44) + st('M390,470 L390,330 C390,240 430,180 520,140', '#8cc56a', 38) + g(el(0, -24, 40, 18, '#5fae4a', -30) + el(20, 14, 40, 18, '#5fae4a', 40), 540, 134) + ''.join(dot(a, c, 7, PURP) for a, c in ((380, 340), (378, 314), (380, 290), (384, 264), (392, 240), (402, 216), (416, 196), (434, 176)))
put('expl.13.0', b + circ(700, 90, 50, YEL) + arr(636, 130, 580, 160, '#e0a000', 7) + arr(650, 190, 530, 260, '#e0a000', 7) + L((690, 180, 'light', 28), (200, 220, 'shady side:', 28), (200, 254, 'auxin gathers', 28, PURP), (200, 288, 'cells grow longer', 28), (640, 420, 'the shoot bends', 28), (640, 454, 'towards the light', 28)) + lead(316, 262, 376, 282))
def panel(x, n): return rect(x, 120, 180, 330, '#e5f3fa', 10) + big(x + 90, 490, n, 29)
b = ''.join(panel(14 + k * 198, n) for k, n in enumerate(('bacteria', 'sponge', 'jellyfish', 'fish')))
b += ''.join(g(rect(-28, -13, 56, 26, '#8fc97a', 13), a, c, 1, r) for a, c, r in ((60, 190, 20), (136, 240, -30), (70, 330, 60), (140, 390, 10))) + ''.join(dot(a, c, 5, PURP) for a, c in ((96, 200), (104, 226), (90, 262), (80, 290), (104, 340), (110, 370), (120, 290), (50, 250)))
b += path('M250,420 C232,330 240,240 262,200 L344,200 C366,240 372,330 354,420Z', '#e6b65a') + el(303, 200, 41, 14, '#8a5f1c') + ''.join(dot(262 + (k * 31) % 84, 240 + (k * 23) % 160, 5, '#8a5f1c') for k in range(16))
b += path('M430,280 C430,170 570,170 570,280 Q500,306 430,280Z', '#f2c4dc') + st('M446,270 Q500,190 554,270 M470,282 Q500,220 530,282 M440,246 Q500,270 560,246 M456,216 Q500,236 544,216', '#c98a00', 3.5) + ''.join(st(f'M{450+k*25},292 q-12,40 0,70 q12,30 0,60', '#d48ab4', 5) for k in range(5))
b += path('M622,290 C650,230 720,236 752,284 L782,256 L782,324 L752,298 C720,340 650,344 622,290Z', '#9db6cc') + circ(650, 284, 6, '#fff') + dot(650, 284, 3) + el(672, 268, 15, 10, PINK) + st('M686,270 Q720,266 750,288', YEL, 5)
put('expl.14', big(400, 70, 'Beings alive today, from very old families', 32) + b + L((110, 530, 'chemicals only', 24), (303, 530, 'chemicals only', 24), (500, 530, 'a net of neurons', 24), (702, 530, 'brain and cord', 24)))
# ==== flashcards
v = ''.join(rect(330, 110 + k * 100, 120, 76, '#fffdf4', 12) + rect(330, 186 + k * 100, 120, 24, '#9cc7d8', 6) + path(f'M500,{120+k*100} L590,{150+k*100} L586,{176+k*100} L500,{170+k*100}Z', '#fffdf4') for k in range(4))
put('term.5', big(400, 56, 'A piece of backbone, from the side', 32) + v + rect(458, 96, 36, 430, YEL, 8) + L((170, 250, 'bone', 30), (600, 560, 'bumps you can feel', 28), (200, 560, 'spinal cord', 30)) + lead(208, 242, 350, 246) + lead(290, 548, 474, 510) + lead(640, 532, 582, 470))
put('term.8', st('M30,320 C200,220 560,420 770,290', INK, 126) + st('M30,320 C200,220 560,420 770,290', '#e8604f', 116) + ''.join(el(a, c, 24, 15, '#b8322a') for a, c in ((110, 262), (230, 330), (330, 300), (450, 362), (560, 318), (690, 330))) + ''.join(dot(a, c, 10, PURP) for a, c in ((70, 320), (170, 288), (270, 292), (300, 350), (390, 334), (500, 334), (520, 372), (620, 350), (650, 300), (730, 300))) + arr(300, 200, 480, 220, INK, 6) + L((180, 130, 'blood vessel', 30), (190, 490, 'hormone', 30, PURP), (560, 490, 'red blood cell', 30)) + lead(190, 142, 160, 236) + lead(200, 462, 298, 360) + lead(540, 462, 460, 372))
put('term.12', body(250, 310) + kidney(276, 326, .8) + kidney(224, 326, .8, -1) + el(222, 296, 13, 7, YEL) + el(278, 296, 13, 7, YEL) + lead(440, 290, 286, 304) + circ(600, 290, 168, '#fffdf4') + kidney(540, 320, 2, -1) + kidney(660, 320, 2) + el(540, 244, 36, 18, YEL) + el(660, 244, 36, 18, YEL) + L((600, 190, 'adrenal glands', 28, '#8a6500'), (600, 420, 'kidneys', 28)))
# ==== a1
def page(x, y, w, h): return rect(x, y, w, h, '#fffdf4', 6)
b = page(60, 80, 680, 440) + st('M60,190 L740,190 M60,300 L740,300 M60,410 L740,410 M280,80 L280,520 M510,80 L510,520', INK, 3)
put('setup.a1.0', b + L((395, 130, 'How many times', 25), (395, 162, 'out of 5?', 25), (625, 130, 'Did I', 25), (625, 162, 'choose?', 25), (170, 256, 'clap', 32), (170, 366, 'foot', 32), (170, 476, 'nose', 32)))
foot = sil([('M560,150 L430,176', 62, SKIN), ('M420,170 L330,330', 84, SKIN)]) + ''.join(circ(a, c, r, SKIN) for a, c, r in ((270, 372, 20), (298, 388, 17), (322, 396, 15), (344, 400, 14), (366, 398, 13)))
sole = g(path('M-62,-150 C-70,-70 -96,30 -84,110 C-60,150 60,150 78,110 C84,40 56,-60 58,-150 C40,-196 -44,-196 -62,-150Z', SKIN) + ''.join(circ(a, c, r, SKIN) for a, c, r in ((-62, 142, 27), (-20, 160, 21), (16, 162, 19), (46, 152, 17), (70, 134, 15))), 300, 270)
put('setup.a1.2', big(400, 46, 'the sole of your foot', 32) + sole + arr(262, 130, 250, 350, RED, 8) + g(rect(0, -14, 250, 28, YEL, 4) + rect(-26, -14, 30, 28, '#f08a8a', 8) + path('M250,-14 L286,0 L250,14Z', '#f6dcb4'), 320, 232, 1, -18) + L((510, 130, 'heel', 30, INK, 'start'), (510, 420, 'toes', 30, INK, 'start'), (430, 310, 'the blunt end', 28, INK, 'start'), (430, 342, 'of a pencil', 28, INK, 'start'), (400, 550, 'one firm stroke, 5 times', 28)) + lead(502, 120, 350, 112) + lead(502, 410, 390, 410))
# ==== a2
two = kid(200, 300, 1, arms=('M24,6 L80,60 L190,70',), legs=False) + kid(600, 300, 1, '#4a8fd0', SKIN2, 'bun', arms=('M-24,6 L-80,60 L-210,70',), legs=False)
put('setup.a2.0', two + rect(60, 410, 680, 26, '#c9a06a', 4) + big(400, 90, '20 squeezes:', 36) + big(400, 136, 'how many seconds?', 36) + rect(330, 470, 140, 70, '#fffdf4', 8) + big(500, 518, 'my guess', 28, INK, 'start'))
H1 = sil([('M20,330 L250,310', 80, SKIN), ('M250,310 L400,300', 92, SKIN)])
H2 = sil([('M780,330 L560,310', 80, SKIN2)] + [(f'M540,{272+k*26} L{380+k*6},{268+k*27}', 24, SKIN2) for k in range(4)] + [('M560,290 L460,240 L400,236', 26, SKIN2)])
put('setup.a2.1', H1 + H2 + arr(640, 170, 500, 220, BLUE, 7) + arr(160, 440, 330, 390, RED, 7) + L((660, 140, 'squeeze', 34, BLUE), (150, 490, 'squeeze back', 34, RED), (400, 560, 'eyes closed', 30)))
put('setup.a2.3', page(80, 60, 640, 480) + ''.join(rect(150 + k * 180, 150, 140, 90, '#fff', 8) + big(220 + k * 180, 112, f'try {k+1}', 28) for k in range(3)) + f'<ellipse cx="400" cy="195" rx="96" ry="66" fill="none" stroke="{RED}" stroke-width="6"/>' + L((400, 320, 'circle the middle time', 30, RED), (400, 410, 'middle time ÷ 20', 38), (400, 480, '= time for one pass', 34)))
# ==== a3
put('setup.a3.0', back(190, 230, 1, SKIN, False, False) + g(st(IN, '#fff', 7) + st(OUTP, '#fff', 7) + dash('M0,-2 L0,-124', '#fff', 7), 190, 230) + dot(190, 232, 10, RED) + L((560, 160, 'fingertip', 29), (250, 110, 'top of the head', 29, INK, 'start'), (560, 380, 'muscle at the front', 29), (560, 414, 'of the upper arm', 29), (540, 510, 'the big bump where the', 29), (540, 544, 'neck meets the back', 29)) + lead(570, 170, 612, 244) + lead(244, 104, 200, 106) + lead(450, 352, 322, 276) + lead(400, 484, 194, 242))
def scis(x, y): return g(st('M-30,20 L40,-20 M-30,-20 L40,20', '#8f98a8', 9) + circ(-42, 24, 13, '#e25b4b') + circ(-42, -24, 13, '#e25b4b'), x, y)
RW, BW = 'M424,22 L240,22 L60,18 Q20,12 2,2 Q20,24 60,36 L140,38', 'M424,22 L240,22 L60,18 Q20,12 -6,0 L-6,-130 M6,-130 L6,4 Q20,28 60,36 L140,38'
put('setup.a3.1', big(520, 60, 'red wool: the reflex path', 32, RED) + back(190, 230, 1, SKIN, False, False) + g(st(RW, '#fff', 11) + st(RW, '#d8202f', 7), 190, 230) + scis(360, 330) + L((620, 180, 'start here', 28), (420, 340, 'end here: cut', 28, INK, 'start'), (400, 470, 'big bump', 28)) + lead(620, 190, 612, 244) + lead(340, 300, 332, 276) + lead(350, 448, 200, 242))
put('setup.a3.2', big(540, 60, 'blue wool: the brain path', 32, BLUE) + back(190, 230, 1, SKIN, False, False) + g(st(BW + ' M-6,-130 L6,-130', '#fff', 11) + st(BW + ' M-6,-130 L6,-130', '#1f6fd0', 7), 190, 230) + scis(360, 330) + L((620, 180, 'start here', 28), (420, 340, 'end here: cut', 28, INK, 'start'), (300, 130, 'top of the head', 28, INK, 'start')) + lead(620, 190, 612, 244) + lead(340, 300, 332, 276) + lead(292, 122, 206, 106))
put('setup.a3.3', rect(60, 330, 680, 60, YEL, 4) + ''.join(st(f'M{70+k*22},330 L{70+k*22},{350 if k%5 else 366}', INK, 3) for k in range(31)) + st('M70,200 L560,200', '#d8202f', 9) + st('M70,270 L560,270', '#1f6fd0', 9) + rect(500, 150, 240, 160, '#fffdf4', 8) + big(620, 260, '?', 90) + L((230, 180, 'reflex path', 29, RED), (230, 250, 'brain path', 29, BLUE), (400, 440, 'measuring tape', 29), (400, 520, 'How many centimetres is each one?', 30)))
def glass(x, y, w=130, h=170): return path(f'M{x},{y} L{x+10},{y+h} L{x+w-10},{y+h} L{x+w},{y}', '#eaf6fc') + path(f'M{x+3},{y+34} L{x+10},{y+h-3} L{x+w-10},{y+h-3} L{x+w-3},{y+34}Z', '#a9dbf2', 2)
def coil(x, y): return ''.join(f'<ellipse cx="{x}" cy="{y-k*9}" rx="{60-k*4}" ry="20" fill="none" stroke="#a5713a" stroke-width="7"/>' for k in range(3)) + st(f'M{x+56},{y} q30,20 50,-6', '#a5713a', 7)
put('setup.a4.0', rect(0, 420, 800, 180, '#d9b27a', 0) + glass(90, 260) + glass(300, 260) + coil(600, 410) + L((155, 480, 'glass 1', 29), (365, 480, 'glass 2', 29), (610, 480, 'string, 2 metres', 29), (260, 220, 'still water', 29)))
# ==== c1
b = back(190, 230, 1, PALE, True, True)
put('setup.c1.0', b + ''.join(circ(a, c, 17, '#fff') + big(a, c + 9, n, 24) for a, c, n in ((612, 254, 'A'), (190, 290, 'B'), (330, 268, 'C'), (190, 116, 'D'))) + L((420, 400, 'Which letter is the fingertip?', 28, INK, 'start'), (420, 440, 'The spinal cord?', 28, INK, 'start'), (420, 480, 'The muscle? The brain?', 28, INK, 'start')).replace('x="420"', 'x="345"'))
b = rect(0, 430, 800, 170, '#d9c39a', 0) + ''.join(g(rect(-9, -100, 18, 100, '#fffdf4', 3), a, 430) for a in (60, 110, 160, 210, 590, 640, 690, 740))
put('setup.c1.3', b + rect(360, 398, 80, 32, '#f29ab0', 5) + g(rect(-140, -8, 280, 16, YEL, 3), 400, 392, 1, -8) + L((400, 350, 'ruler', 29), (400, 480, 'eraser', 29), (400, 250, 'the gap', 29), (150, 290, 'this side falls', 27), (660, 290, 'this side gets hit', 27)) + st('M250,270 L550,270', INK, 3) + head(250, 270, 180, INK, 12) + head(550, 270, 0, INK, 12))
# ==== e1
put('setup.e1.0', page(120, 60, 560, 470) + L((400, 130, 'My guess', 38), (170, 240, 'after 4 sips:', 32, INK, 'start'), (170, 360, 'after 2 tumblers:', 32, INK, 'start'), (600, 290, 'minutes', 28), (600, 410, 'minutes', 28), (170, 470, 'because…', 32, INK, 'start')) + st('M440,290 L540,290 M440,410 L540,410 M320,474 L640,474', INK, 3))
def door(x, y): return rect(x, y, 130, 220, '#8a5a3c', 4) + rect(x + 20, y + 20, 90, 60, '#fffdf4', 4) + big(x + 65, y + 60, 'toilet', 26) + circ(x + 112, y + 130, 7, YEL)
def three(t, mid, lab): return big(400, 60, t, 36) + ''.join(circ(140 + k * 260, 130, 26, TEAL) + big(140 + k * 260, 141, str(k + 1), 32, '#fff') for k in range(3)) + door(75, 190) + mid + clock(660, 300, 84, .4) + L((140, 470, 'empty your', 28), (140, 502, 'bladder', 28), (400, 470, lab[0], 28), (400, 502, lab[1], 28), (660, 470, 'write down', 28), (660, 502, 'the time', 28))
def steel(x, y): return tumbler(x, y, 100, 150)
put('setup.e1.1', three('Day 1', steel(350, 230), ('take 4 sips', 'of water')))
put('setup.e1.3', three('Day 2', steel(290, 230) + steel(410, 230), ('drink 2 tumblers', 'in 5 minutes')))
b = st('M90,250 L710,250', INK, 5)
for k, (t, c) in enumerate((('not at all', '#dff0d8'), ('a little', '#fff0b8'), ('clearly', '#f8cf8c'), ('right now', '#f2a08c'))): b += circ(120 + k * 187, 250, 42, c) + big(120 + k * 187, 264, str(k), 40) + big(120 + k * 187, 330, t, 29)
put('setup.e1.4', big(400, 70, 'How much do you need the toilet?', 36) + b + st('M500,380 L690,380', RED, 5) + big(595, 424, '2 or 3: go!', 32, RED) + rect(110, 400, 100, 150, '#3c4157', 12) + rect(120, 416, 80, 116, '#fffdf4', 4) + big(160, 484, '15:00', 26) + L((240, 470, 'again every', 28, INK, 'start'), (240, 504, '15 minutes', 28, INK, 'start')))
b = page(40, 90, 620, 400) + st('M40,190 L660,190 M40,340 L660,340 M250,90 L250,490 M390,90 L390,490 M525,90 L525,490', INK, 3)
put('setup.e1.5', b + L((145, 150, 'drink', 28), (320, 150, 'minutes', 28), (457, 150, 'colour', 28), (592, 150, 'count', 28), (145, 262, 'Day 1:', 28), (145, 296, '4 sips', 28), (145, 412, 'Day 2:', 28), (145, 446, '2 tumblers', 28), (400, 550, 'What is different between the two rows?', 30)) + st('M690,265 C760,280 760,400 690,415', RED, 7) + head(684, 264, 185, RED, 15) + head(684, 416, 175, RED, 15))
# ==== e2
def lemon(x, y, s=1): return g(el(0, 0, 54, 38, '#f7d437') + el(-54, 0, 10, 9, '#f7d437') + el(54, 0, 10, 9, '#f7d437'), x, y, s)
def halfl(x, y, s=1): return g(circ(0, 0, 44, '#f7d437') + circ(0, 0, 35, '#fdf3b0') + ''.join(st(f'M0,0 L{a},{c}', '#e8c21e', 4) for a, c in ((30, 0), (-30, 0), (15, 26), (-15, 26), (15, -26), (-15, -26))), x, y, s)
b = ''.join(rect(30 + k * 255, 130, 230, 300, '#fffdf4', 16) for k in range(3))
b += path('M70,250 C60,190 120,170 145,190 C190,160 240,200 222,250 C230,290 180,300 150,290 C110,310 70,290 70,250Z', '#eef3fb') + lemon(146, 240, .9) + dot(110, 322, 9, '#eef3fb') + circ(110, 322, 9, '#eef3fb') + halfl(400, 300, 1.1) + ''.join(st(f'M{k},236 q-10,-16 0,-30 q10,-14 0,-30', '#c9a800', 4) for k in (370, 400, 430)) + g(spoon(0, 0, 1), 655, 260, 1, 90) + ''.join(g('<path class="o" d="M0,-16 C10,0 12,6 12,10 A12,12 0 0 1 -12,10 C-12,6 -10,0 0,-16Z" fill="#f7e37a"/>', 570 + k * 30, 326) for k in range(3))
put('setup.e2.0', big(400, 70, 'Which will make your mouth water most?', 34) + b + L((145, 400, 'think', 32), (400, 400, 'smell', 32), (655, 400, 'taste', 32), (400, 520, 'And will thinking alone do anything?', 30)))
b = st('M110,90 L110,450 L760,450', INK, 5) + ''.join(st(f'M110,{450-k*40} L760,{450-k*40}', '#d6c9a6', 2) + big(84, 459 - k * 40, str(k), 24) for k in range(0, 9))
put('setup.e2.6', big(420, 50, 'swallows in 2 minutes', 30) + b + ''.join(''.join(rect(140 + k * 158, 410 - n * 40, 90, 40, 'none', 0, 'style="stroke-dasharray:6 7;stroke-width:2"') for n in range(8)) + big(185 + k * 158, 492, t, 28) for k, t in enumerate(('water', 'thinking', 'smelling', 'tasting'))) + big(420, 560, 'colour one box for each swallow', 28))
# ==== games
def pile(x, t): return ''.join(g(rect(-80, -110, 160, 220, '#fffdf4', 10), x + k * 6, 330 - k * 6, 1, (k - 2) * 2) for k in range(4)) + rect(x - 88, 130, 190, 60, YEL, 10) + big(x + 7, 171, t, 30) + ''.join(st(f'M{x-40},{280+k*36} L{x+60},{280+k*36}', '#b9ae92', 5) for k in range(3))
put('setup.g1.3', pile(140, 'Nerve') + pile(393, 'Hormone') + pile(646, 'Both') + big(400, 540, 'What do the cards in one pile have in common?', 28), '#e9d3a6')
def cards(x, y, c='#e7f2ff'): return ''.join(g(rect(-34, -46, 68, 92, c, 6) + big(0, 8, 'cell', 23), x + k * 16, y - k * 4, 1, k * 5 - 8) for k in range(4))
put('setup.g2.2', kid(150, 260, .95, arms=('M24,6 L90,60 L150,80',), legs=False) + kid(650, 260, .95, '#4f9a48', SKIN2, 'short', arms=('M-24,6 L-90,60 L-150,80',), legs=False) + rect(0, 400, 800, 200, '#d9b27a', 0) + cards(290, 470) + cards(470, 470, '#ffeedd') + st('M320,390 C380,330 440,330 490,386', RED, 7) + head(494, 392, 55, RED, 16) + st('M480,540 C430,584 360,584 312,546', BLUE, 7) + head(306, 540, 225, BLUE, 16) + big(400, 80, 'give your cards to the left', 34))
b = ''.join(rect(40 + (k % 6) * 82, 80 + (k // 6) * 140, 70, 110, '#dfe9f5', 6) + big(75 + (k % 6) * 82, 128 + (k // 6) * 140, 'back', 23) + st(f'M{54+(k%6)*82},{150+(k//6)*140} l42,0 M{54+(k%6)*82},{168+(k//6)*140} l30,0', '#9aa8bd', 4) for k in range(12))
put('setup.g2.3', b + page(560, 90, 220, 240) + L((670, 130, 'locks for', 26), (590, 190, 'adrenaline', 24, INK, 'start'), (590, 270, 'ADH', 24, INK, 'start')) + rect(722, 164, 44, 40, '#fff', 4) + rect(722, 244, 44, 40, '#fff', 4) + big(400, 460, '12 cell cards, backs up', 32) + big(400, 510, 'Read each one and count.', 30), '#e9d3a6')
# ==== things you need
def nb(x, y): return page(x, y, 120, 150) + rect(x, y, 16, 150, RED, 3) + ''.join(st(f'M{x+30},{y+34+k*26} l74,0', '#9cc0dd', 4) for k in range(4))
def pen(x, y, c=YEL, tip='#3c4157'): return g(rect(-80, -10, 130, 20, c, 3) + path('M50,-10 L82,0 L50,10Z', '#f6dcb4') + dot(78, 0, 4, tip), x, y, 1, -25)
def bottle(x, y): return rect(x, y + 34, 80, 110, '#d8405a', 12) + rect(x + 22, y, 36, 36, '#3c4157', 6) + big(x + 40, y + 98, 'colour', 20, '#fff')
WOOD = '#ecd6a8'
put('flow.a4', glass(70, 70) + glass(240, 70) + coil(560, 200) + bottle(110, 350) + g(spoon(0, 0, 1.1), 390, 430, 1, 50) + clock(630, 430, 70, .3) + L((220, 290, '2 clear glasses of water', 27), (580, 290, 'string', 27), (150, 540, 'food colour', 27), (390, 540, 'spoon', 27), (630, 540, 'clock', 27)), WOOD)
put('flow.e2', lemon(110, 140, 1.2) + g(rect(-70, -14, 110, 28, '#d5dae2', 4) + rect(40, -12, 70, 24, '#7c4d22', 5), 300, 140, 1, -10) + g(spoon(0, 0, .9), 470, 140, 1, 30) + g(spoon(0, 0, .9), 560, 140, 1, 30) + tumbler(660, 80, 90, 130) + clock(150, 400, 66, .3) + pen(380, 410) + nb(590, 330) + L((110, 250, 'lemon', 27), (300, 250, 'knife', 27), (510, 250, '2 teaspoons', 27), (705, 250, 'water', 27), (150, 530, 'clock', 27), (380, 530, 'pencil', 27), (650, 530, 'notebook page', 27)), WOOD)
put('flow.p1', nb(110, 110) + pen(400, 180) + pen(620, 150, '#e25b4b', RED) + pen(620, 220, '#4a8fd0', BLUE) + clock(400, 410, 80, .3) + L((170, 310, 'notebook page', 27), (400, 310, 'pencil', 27), (620, 310, '2 colour pencils', 27), (400, 540, 'clock', 27)), WOOD)
# ==== spotted
gk = '#c9a27a'
put('spot.2', rect(0, 0, 800, 470, '#efe4cf', 0) + rect(0, 470, 800, 130, '#c98f62', 0) + g(sil([('M0,-70 L0,70', 42, gk), ('M0,-112 L0,-104', 46, gk), ('M-14,-46 L-54,-66 L-70,-96 M14,-46 L54,-26 L72,-50 M-14,54 L-52,40 L-70,66 M14,54 L54,76 L70,50', 11, gk), ('M0,80 L0,98', 24, gk)]) + dot(-14, -118, 6) + dot(14, -118, 6), 330, 230, 1.15, 20) + arr(470, 120, 500, 50, INK, 5) +
    st('M470,520 C510,480 540,560 580,520 C610,490 630,530 650,520', INK, 25) + st('M470,520 C510,480 540,560 580,520 C610,490 630,530 650,520', gk, 18) + st('M500,470 q16,-16 32,0 M570,472 q16,-16 32,0', INK, 4) + L((600, 200, 'the gecko runs', 29), (560, 430, 'the tail still wriggles', 29)))
put('spot.5', rect(0, 0, 800, 520, '#e3eef2', 0) + rect(0, 520, 800, 80, '#c98f62', 0) + rect(560, 40, 150, 480, '#a9713f', 0) + rect(580, 60, 110, 460, '#d8b083', 0) + ''.join(st(f'M560,{c} l26,0', INK, 4) for c in (96, 130, 210, 300)) + kid(200, 330, .98, '#8a3f8f', SKIN2, 'bun', arms=('M-24,6 L-50,90', 'M24,6 L50,90'), pants='#6a2f70') + kid(390, 312, 1.06, arms=('M-24,6 L-50,90', 'M24,6 L50,90')) + dashed([(330, 158), (560, 158)]) + L((190, 110, 'mother', 29), (400, 90, 'cousin', 29)))
# ==== worksheet
put('ws.ws-stretch.14', back(150, 130, .78) + arcpath(150, 130, .78) + st('M168,300 L330,360', INK, 2.5) + circ(150, 300, 20, 'none') + g(cordzoom(), 300, 290, .55) + ''.join(circ(a, c, 24, '#fff') + big(a, c + 12, n, 34) for a, c, n in ((540, 70, 'A'), (60, 400, 'B'), (700, 470, 'C'), (330, 240, 'D'))) + lead(528, 92, 484, 142) + lead(78, 384, 142, 240) + lead(676, 466, 530, 432) + lead(312, 222, 270, 166) + big(560, 260, 'closer look inside the backbone', 25))
os.makedirs(OUT, exist_ok=True)
for k, s in O.items(): open(f'{OUT}/{k}.svg', 'w').write(s)
print(len(O))
