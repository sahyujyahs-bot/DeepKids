"""Drawings for Caring for food L1: python3 rw_caring_for_food_l1.py <out dir> writes <key>.svg."""
import math, os, random, sys
OUT, sys.argv = sys.argv[1], sys.argv[:1]
from insects_l3 import INK, wrap, circ, dot, el, poly
from l45_h4 import rect, path, thin, tube, sun
from l5_two_strands import big
os.makedirs(OUT, exist_ok=True)
CREAM, WOOD, STEEL, SKIN, HAIR, WATER = '#fff6e0', '#e3b873', '#c9ced8', '#a86b42', '#2a2035', '#9fd6f2'
GREEN, RED, BLUE, GOLD, SOIL, PAPER = '#5fae4a', '#d6453d', '#4aa3df', '#f0b02e', '#7a5234', '#fffdf8'
def save(key, body, bg=CREAM): open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def at(x, y, b, s=1, r=0, flip=False): return f'<g transform="translate({x} {y}) rotate({r}) scale({-s if flip else s} {s})">{b}</g>'
def arr(x1, y1, x2, y2, col=RED, w=8):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = w * 2.6
    bx, by = x2 - h * c, y2 - h * s
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx - h * .6 * s:.1f},{by + h * .6 * c:.1f} {bx + h * .6 * s:.1f},{by - h * .6 * c:.1f}" fill="{col}"/>'
def table(y=430, f=WOOD): return f'<rect class="o" x="-10" y="{y}" width="820" height="300" fill="{f}"/>'
def cross(x, y, r=46): return thin(x - r, y - r, x + r, y + r, RED, 13) + thin(x + r, y - r, x - r, y + r, RED, 13)
def q(x, y, s=70): return big(x, y, '?', s, RED)
# things, centred on 0,0
def mound(w=40, h=26, f='#fffef8'): return path(f'M{-w},0 Q{-w * .7},{-h * 1.5} 0,{-h * 1.5} Q{w * .7},{-h * 1.5} {w},0 Q0,{h * .35} {-w},0Z', f)
def plate(w=130, b=''): return el(0, 0, w, w * .32, STEEL) + el(0, -3, w * .78, w * .23, '#eceff4') + b
def spoonful(): return at(0, 0, tube('M26,0 L96,0', 7, STEEL) + el(0, 0, 32, 18, STEEL) + mound(25, 15))
def katori(f='#fffef8', heap=True): return el(0, -14, 52, 15, '#eceff4') + (mound(44, 26, f) .replace('<path', '<path transform="translate(0 -10)"') if heap else el(0, -12, 43, 10, f)) + path('M-52,-14 Q-46,40 -20,42 L20,42 Q46,40 52,-14 Q0,12 -52,-14Z', STEEL)
def pot(lid=False, f='#f2c95a', inside=True): return (el(0, -50, 78, 20, f if inside else '#eceff4')) + path('M-78,-50 L-70,46 Q-66,60 -50,60 L50,60 Q66,60 70,46 L78,-50 Q0,-18 -78,-50Z', STEEL) + rect(-100, -34, 24, 14, STEEL, 6) + rect(76, -34, 24, 14, STEEL, 6) + (el(0, -52, 84, 20, '#dfe3ea') + circ(0, -76, 10, INK) if lid else '')
def steam(x, y): return ''.join(path(f'M{x + d},{y} q14,-18 0,-36 q-14,-18 0,-36', 'none', 5, '#8fa6bb') for d in (-34, 0, 34))
def peel(s=1): return at(0, 0, path('M-6,-34 C-50,-30 -84,0 -90,30 C-60,26 -30,8 -8,-8Z', '#f7d23e') + path('M6,-34 C50,-30 84,0 90,30 C60,26 30,8 8,-8Z', '#f7d23e') + path('M-12,-34 C-26,0 -18,40 0,58 C18,40 26,0 12,-34Z', '#fbe68a') + rect(-9, -52, 18, 22, '#6b5a2a', 4), s)
def strip(f='#f7d23e'): return path('M-70,-14 Q0,-40 70,-14 Q76,4 66,14 Q0,-8 -66,14 Q-78,4 -70,-14Z', f)
def banana(f='#f7d23e'): return path('M-56,-22 C-40,34 30,44 62,-10 L54,-20 C26,10 -20,6 -42,-32Z', f) + thin(-50, -28, -56, -42, '#6b4a3a', 7)
def worm(): return tube('M-46,10 Q-26,-18 -6,4 Q14,26 44,-4', 12, '#e58f92')
def bin_(f=GREEN): return path('M-62,-70 L62,-70 L50,80 L-50,80Z', f) + ''.join(thin(x, -50, x * .84, 62, INK, 3) for x in (-28, 0, 28)) + el(0, -70, 66, 14, '#2f5d34')
def paddy(): return tube('M0,120 Q4,20 10,-40 Q24,-96 70,-84', 7, '#9a9a3a') + tube('M0,120 Q-16,40 -60,-10', 7, '#6fae4a') + tube('M0,120 Q24,50 60,20', 7, '#6fae4a') + ''.join(el(x, y, 7, 12, '#dfb04a', r) for x, y, r in ((22, -76, -60), (36, -92, -80), (54, -90, -100), (72, -78, -140), (82, -62, -170), (30, -58, -30), (50, -72, -20), (66, -58, -10)))
def grain(f='#fffef8', husk=False): return el(0, 0, 62, 22, f, -12) + (''.join(path(f'M{-52 + abs(d) * .5},{10 + d} Q0,{d * 1.2 - 4} {52 - abs(d) * .5},{-10 + d}', 'none', 3, '#8a5f24') for d in (-9, 0, 9)) + thin(58, -14, 84, -24, '#8a5f24', 5) if husk else '')
def mill(): return rect(-80, -50, 160, 120, '#f0dfb4', 3) + poly([(-98, -50), (0, -110), (98, -50)], '#c4533f') + rect(-22, 6, 44, 64, '#7a5234', 3) + rect(40, -112, 22, 46, '#a9573f', 2) + circ(0, -74, 12, '#7a5234')
def shop(): return rect(-84, -40, 168, 110, '#f0dfb4', 3) + ''.join(path(f'M{x},-70 L{x + 28},-70 L{x + 28},-34 Q{x + 14},-22 {x},-34Z', RED if k % 2 else '#fff') for k, x in enumerate(range(-84, 84, 28))) + rect(-64, 0, 128, 18, WOOD, 2) + ''.join(circ(x, -8, 9, c) for x, c in ((-48, RED), (-24, GREEN), (0, GOLD), (24, '#8a5aa6'), (48, GREEN)))
def sack(t=''): return path('M-44,-40 Q-60,50 -36,56 L36,56 Q60,50 44,-40 Q0,-26 -44,-40Z', '#e2c793') + path('M-30,-40 Q0,-70 30,-40', '#e2c793') + (big(0, 20, t, 27) if t else '')
def lorry(): return rect(-100, -60, 130, 84, GOLD, 4) + path('M30,-36 L74,-36 L96,-4 L96,24 L30,24Z', '#e8743b') + poly([(44, -26), (70, -26), (84, -4), (44, -4)], WATER) + ''.join(circ(x, 28, 18, INK) + circ(x, 28, 7, STEEL) for x in (-66, -20, 66))
def note(x, y, w, h, b=''): return rect(x, y, w, h, PAPER, 6) + b
def tick(): return ''
def flower(s=1): return at(0, 0, ''.join(el(44 * math.cos(a), 44 * math.sin(a), 36, 25, '#f7b52c', math.degrees(a)) for a in [k * 2 * math.pi / 5 - math.pi / 2 for k in range(5)]) + circ(0, 0, 20, '#e8903a') + ''.join(dot(x, y, 4, '#ffe45c') for x, y in ((-8, -6), (6, -9), (9, 5), (-5, 8), (0, 0))), s)
def bee(pollen=True):   # from the side, facing right; legs and wings start at the thorax
    b = ''.join(path(f'M{x},16 l{a},20 l{c},14', 'none', 4) for x, a, c in ((8, -12, -4), (18, -2, 2), (28, 10, 6)))
    b += path('M52,-12 Q66,-34 78,-34', 'none', 4) + path('M56,-10 Q74,-22 84,-16', 'none', 4)
    b += el(-26, 4, 42, 24, GOLD, -6) + ''.join(thin(x, -14 + abs(x + 26) * .18, x, 24 - abs(x + 26) * .1, INK, 9) for x in (-46, -28, -10)) + circ(18, 0, 20, '#b98232') + circ(48, 0, 16, INK) + dot(54, -4, 4, '#fff')
    b += el(0, -34, 32, 15, '#e3f2fb', -118 + 90) + el(18, -36, 28, 13, '#e3f2fb', -60)
    return b + (''.join(dot(x, y, 4.5, '#ffe45c') + f'<circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.5"/>' for x, y in ((10, 10), (20, 14), (28, 8), (16, 2), (6, 34), (26, 30), (-20, 24))) if pollen else '')
def ant():   # from the side, facing right; six legs start at the thorax
    return ''.join(path(f'M{x},6 L{x + a},30 L{x + c},50', 'none', 5) for x, a, c in ((-8, -22, -36), (-2, -10, -18), (0, -2, -6), (4, 6, 4), (8, 14, 18), (12, 26, 36))) + el(-46, 0, 34, 20, '#3a3138') + el(-12, 2, 8, 6, '#3a3138') + el(4, 0, 18, 12, '#3a3138') + circ(34, -6, 16, '#3a3138') + dot(40, -10, 3.5, '#fff') + path('M42,-20 L56,-40 L72,-36', 'none', 4) + path('M34,-22 L44,-46 L60,-48', 'none', 4)
def kid(shirt='#f08a35', long=False, la=(-64, 120), ra=(64, 120), mood='smile', legs=True, hair=HAIR, shut=False):   # head at 0,0
    b = ''.join(tube(f'M{s * 36},6 Q{s * 56},40 {s * 50},80', 13, hair) for s in (-1, 1)) if long else ''
    if legs: b += ''.join(tube(f'M{s * 20},160 L{s * 22},262', 26, '#4a5a8a') + el(s * 28, 274, 24, 11, '#3a3340') for s in (-1, 1))
    b += rect(-11, 30, 22, 26, SKIN, 4) + path('M-46,66 Q-40,46 -14,46 L14,46 Q40,46 46,66 L42,172 L-42,172Z', shirt)
    for sx, (hx, hy) in ((-36, la), (36, ra)):
        mx, my = (sx + hx) / 2 + (-12 if sx < 0 else 12), (66 + hy) / 2 + 12
        b += tube(f'M{sx},66 Q{mx:.0f},{my:.0f} {hx},{hy}', 18, shirt) + circ(hx, hy, 13, SKIN)
    b += circ(0, 0, 40, SKIN) + path('M-41,0 Q-46,-48 0,-48 Q46,-48 41,0 Q26,-26 0,-24 Q-26,-26 -41,0Z', hair)
    b += (''.join(path(f'M{s * 14 - 7},4 q7,6 14,0', 'none', 3) for s in (-1, 1)) if shut else dot(-14, 3, 4.5) + dot(14, 3, 4.5))
    return b + (path('M-11,18 Q0,27 11,18', 'none', 3) if mood == 'smile' else path('M-8,21 L8,21', 'none', 3))
def finger(f='#4f84c4'): return tube('M170,-110 L80,-50', 40, f) + tube('M84,-52 L40,-24', 28, SKIN) + tube('M44,-26 L4,0', 14, SKIN)
R = random.Random(4)
def bits(n, rx, ry, seed=1, s=9):
    r = random.Random(seed); b = ''
    for _ in range(n):
        a, d = r.random() * 6.28, math.sqrt(r.random()); x, y = rx * d * math.cos(a), ry * d * math.sin(a)
        b += f'<rect x="{x - s / 2:.0f}" y="{y - s / 2:.0f}" width="{s}" height="{s}" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate({r.randint(0, 80)} {x:.0f} {y:.0f})"/>'
    return b
# ---- the opening
save('hook', rect(70, 330, 660, 250, '#dfe5ec', 30) + rect(110, 365, 580, 180, '#b9c2ce', 24) + el(400, 500, 46, 17, '#5d6672') + ''.join(thin(x, 492, x, 508, INK, 4) for x in (380, 400, 420))
     + tube('M560,330 L560,120 Q560,70 500,70 Q440,70 440,120', 26, STEEL) + rect(430, 130, 22, 130, WATER, 6) + at(330, 300, plate(150), 1, 16) + ''.join(el(x, y, 9, 5, '#fffef8', r) for x, y, r in ((300, 282, 20), (330, 288, 60), (352, 302, 0), (316, 300, 10), (372, 296, 40), (290, 300, 70), (344, 282, 15), (440, 372, 50), (430, 410, 20), (412, 446, 70), (396, 478, 30), (420, 486, 0)))
     + tube('M60,420 L150,330 L200,300', 30, BLUE) + circ(206, 288, 24, SKIN) + big(560, 585, 'drain', 28) .replace('585', '508') + thin(516, 498, 452, 500, INK, 3))
def corner(x, y, b, t): return note(x, y, 210, 190, at(x + 105, y + 78, b, .72) + big(x + 105, y + 172, t, 27))
save('summary', corner(20, 20, ''.join(at(x, 0, paddy(), .62) for x in (-60, 0, 60)), 'field') + corner(570, 20, lorry(), 'lorry') + corner(20, 390, shop(), 'shop') + corner(570, 390, pot() + steam(0, -74), 'cooking pot') + ''.join(thin(x1, y1, x2, y2, '#8a7a5a', 5) for x1, y1, x2, y2 in ((230, 200, 310, 262), (570, 200, 490, 262), (230, 410, 310, 340), (570, 410, 490, 340)))
     + at(400, 300, plate(150, ''.join(at(x, -2, mound(25, 15)) for x in (-62, 0, 62)))))
# ---- card 1
save('expl.0', rect(20, 20, 370, 560, '#fdeede', 14) + rect(410, 20, 370, 560, '#eaf5e2', 14) + big(205, 72, 'wasted food', 34, RED) + big(595, 72, 'not wasted food', 34, '#3f7f34')
     + at(240, 410, bin_('#8a94a3'), 1.35) + at(170, 215, plate(105), 1, 34) + ''.join(at(x, y, mound(20, 12)) for x, y in ((232, 268), (256, 296))) + ''.join(el(x, y, 8, 4, '#fffef8', r) for x, y, r in ((214, 284, 40), (270, 268, 10), (238, 312, 70))) + big(205, 560, 'good rice', 30)
     + at(595, 190, peel(), 1.1) + big(595, 300, 'banana peel', 30) + at(595, 420, el(0, 0, 78, 46, '#d9b36a', -14) + ''.join(thin(-50 + k * 20, 22 - k * 5, -40 + k * 20, -18 - k * 5, '#a67f3a', 3) for k in range(5))) + big(595, 520, 'mango stone', 30))
save('expl.0.0', big(400, 52, '30 days, 3 spoons left every day', 34) + ''.join(rect(40 + 122 * (k % 6), 80 + 100 * (k // 6), 110, 88, '#8fb3d9', 8) + big(58 + 122 * (k % 6), 110 + 100 * (k // 6), str(k + 1), 23, INK, 'start').replace('x="%s"' % (58 + 122 * (k % 6)), 'x="%s"' % (48 + 122 * (k % 6))) + ''.join(circ(64 + 122 * (k % 6) + 31 * j, 142 + 100 * (k // 6), 12, '#fffef8') for j in range(3)) for k in range(30)))
save('expl.0.1', table(300) + big(400, 70, '90 spoons of rice', 40) + big(400, 120, 'fill about 7 katoris', 40) + ''.join(at(130 + 180 * k, 330, katori(), 1.5) for k in range(4)) + ''.join(at(220 + 180 * k, 500, katori(), 1.5) for k in range(3)))
# ---- card 2
save('expl.1.0', at(150, 300, grain('#d9a544', True), 1.5) + arr(262, 300, 318, 300) + at(410, 320, mill(), .9) + arr(514, 300, 570, 300) + at(672, 300, grain(), 1.5) + big(150, 410, 'grain in its', 30) + big(150, 446, 'brown coat', 30) + big(410, 446, 'rice mill', 30) + big(672, 410, 'the rice', 30) + big(672, 446, 'you cook', 30))
def wheat(): return ''.join(tube(f'M{x},110 L{x + 4},-40', 6, '#b99a3c') + ''.join(el(x + 4 + s * 9, -40 - 15 * j, 7, 12, '#e0b04a', s * 28) for j in range(5) for s in (-1, 1)) + el(x + 4, -122, 7, 13, '#e0b04a') for x in (-54, 0, 54))
def chapati(): return el(0, 20, 118, 34, '#3d4254') + el(0, 14, 104, 27, '#565c70') + rect(112, 8, 76, 16, '#3d4254', 7) + el(0, 8, 74, 19, '#e6c58e') + ''.join(dot(x, y, 5, '#a9773a') for x, y in ((-34, 6), (0, 2), (26, 12), (-8, 14), (44, 4)))
def pan(x, y, b, t): return note(x, y, 330, 240, b + big(x + 165, y + 222, t, 29))
save('expl.1.1', pan(30, 30, at(195, 130, wheat(), .66), '1. wheat in a field') + pan(440, 30, at(545, 150, mill(), .85) + at(695, 160, sack('atta'), .9), '2. mill makes atta') + pan(440, 330, at(605, 440, shop(), .95), '3. shop sells atta') + pan(30, 330, at(175, 440, chapati(), .95), '4. cook makes chapati') + arr(368, 150, 432, 150) + arr(605, 278, 605, 324) + arr(432, 450, 368, 450))
# ---- card 3
save('expl.2', f'<rect x="0" y="0" width="800" height="365" fill="#cfe9f7"/>' + sun(110, 110, 46) + big(110, 222, 'Sun', 32) + path('M570,150 Q540,148 544,118 Q548,90 582,92 Q596,56 636,66 Q672,50 690,86 Q728,88 722,122 Q718,150 690,150Z', '#eef2f6') + ''.join(thin(x, 166, x - 10, 196, BLUE, 5) for x in (580, 612, 644, 676, 708)) + big(650, 240, 'rain', 32)
     + ''.join(at(x, 290, paddy(), 1.25) for x in (230, 350, 470)) + f'<rect x="0" y="360" width="800" height="50" fill="#8fcbea" opacity=".8"/>' + rect(-10, 408, 820, 210, '#8a5c3a', 0) + ''.join(tube(f'M{x},410 Q{x + d},440 {x + 2 * d},470', 5, '#f0e3c0') for x in (230, 350, 470) for d in (-16, 0, 16)) + at(620, 515, worm(), 1.5) + big(620, 580, 'earthworm', 32, '#fff') + big(150, 520, 'soil', 36, '#fff') + big(95, 394, 'water', 30))
save('expl.2.0', f'<rect x="0" y="0" width="800" height="600" fill="#e6f2da"/>' + tube('M170,400 Q170,500 110,620', 14, '#4d8f3c') + tube('M630,400 Q630,500 690,620', 14, '#4d8f3c') + el(250, 556, 80, 34, GREEN, -12) + el(550, 556, 80, 34, GREEN, 12) + at(170, 360, flower(), 1.7) + at(630, 360, flower(), 1.7) + path('M210,250 Q300,120 360,170', 'none', 5, '#8a7a5a', 'stroke-dasharray="4 14"') + at(430, 180, bee(), 1.5) + arr(530, 210, 590, 262) + big(400, 330, 'pollen', 32) + thin(408, 300, 444, 214, INK, 3) + big(400, 440, 'two pumpkin', 29) + big(400, 476, 'flowers', 29))
# ---- card 4
save('expl.3.0', note(20, 40, 236, 300, at(138, 210, plate(96, at(0, -2, mound(34, 20)))) + big(138, 90, '1. take a little', 29)) + arr(262, 190, 290, 190) + note(296, 40, 220, 300, at(406, 160, kid(la=(-20, 130), ra=(20, 130), legs=False), .95) + big(406, 90, '2. eat, wait', 29)) + arr(522, 190, 550, 190) + note(556, 40, 224, 300, big(668, 90, '3. ask', 29) + big(668, 130, 'your tummy', 29) + q(668, 270, 110))
     + arr(620, 348, 300, 404) + arr(690, 348, 640, 404) + note(30, 410, 360, 160, at(106, 500, plate(64, at(0, -2, mound(26, 16)))) + at(100, 450, spoonful(), .6) + big(282, 480, 'still hungry?', 28) + big(282, 525, 'take more', 30, '#3f7f34')) + note(410, 410, 370, 160, at(486, 500, plate(64)) + big(662, 480, 'full?', 28) + big(662, 525, 'you can stop', 29, '#3f7f34')))
# ---- card 7
def panel3(x, n, t, b): return note(x, 60, 246, 470, b + big(x + 123, 120, str(n), 44, RED) + big(x + 123, 480, t, 30))
def stove(): return rect(-100, 60, 200, 30, '#3d4254', 6) + ''.join(path(f'M{x},60 q-10,-14 0,-26 q12,12 0,26Z', BLUE, 2) for x in (-40, -14, 14, 40))
def lidded(y): return at(0, y, el(0, 0, 84, 20, '#dfe3ea') + circ(0, -24, 10, INK))
save('expl.6', panel3(14, 1, 'cover it', at(137, 370, pot(), .95) + at(137, 235, lidded(0), .95) + arr(137, 256, 137, 300)) + panel3(277, 2, 'keep it cool', rect(300, 160, 200, 260, '#eaf2f8', 12) + rect(312, 172, 176, 236, '#cfe6f3', 6) + thin(312, 380, 488, 380, INK, 5) + at(400, 330, pot(True), .8) + big(345, 212, '✻', 30, BLUE)) + panel3(540, 3, 'heat until it steams', at(663, 330, pot(), .9) + at(663, 322, stove()) + steam(663, 262)).replace('>heat until it steams<', '>heat it well<'))
def dbowl(x, n, seed, t):
    r = random.Random(seed); d = ''
    for _ in range(n):
        a, m = r.random() * 6.28, math.sqrt(r.random()); d += dot(round(x + 84 * m * math.cos(a), 1), round(270 + 84 * m * math.sin(a), 1), 5, '#3f7f34')
    return circ(x, 270, 116, STEEL) + circ(x, 270, 100, '#f2c95a') + d + big(x, 440, t, 30)
save('expl.6.0', big(400, 70, 'dal left in a warm kitchen', 36) + dbowl(140, 2, 3, 'at the start') + arr(266, 270, 288, 270) + dbowl(410, 16, 8, 'a little later') + arr(536, 270, 558, 270) + dbowl(672, 150, 5, 'after some hours') + dot(300, 530, 7, '#3f7f34') + big(320, 540, 'one microbe', 30, INK, 'start'))
def clock(x, y): return circ(x, y, 46, '#fff') + thin(x, y, x, y - 32, INK, 5) + thin(x, y, x + 20, y + 12, INK, 6) + ''.join(dot(x + 38 * math.sin(k * math.pi / 2), y - 38 * math.cos(k * math.pi / 2), 3) for k in range(4))
def no(x, b, t1, t2): return note(x, 50, 246, 500, b + cross(x + 200, 110, 24) + big(x + 123, 460, t1, 29) + big(x + 123, 500, t2, 29))
save('expl.6.1', no(14, at(137, 340, pot(), .9) + clock(90, 180), 'over two hours', 'in the heat') + no(277, at(400, 320, plate(104, at(-22, -2, mound(38, 18)) + ''.join(el(x, y, 8, 4, '#fffef8') for x, y in ((40, -8), (54, 4), (30, 10))))) + at(440, 240, tube('M26,0 L96,0', 7, STEEL) + el(0, 0, 30, 17, STEEL), .9, 150), 'somebody ate', 'from this plate') + no(540, at(663, 350, katori('#b7a95a', False), 1.6) + ''.join(path(f'M{x},280 q-16,-20 0,-40 q16,-20 0,-40', 'none', 5, '#7f9a3a') for x in (625, 663, 701)), 'smells or', 'looks odd'))
# ---- card 9
def dog(): return path('M116,6 Q160,-20 164,-64', 'none', 15) + path('M116,6 Q160,-20 164,-64', 'none', 9, '#d9a25e') + ''.join(rect(x, 40, 22, 78, '#d9a25e', 8) for x in (-70, -40, 60, 88)) + el(20, 18, 110, 50, '#d9a25e') + el(-92, -46, 52, 46, '#d9a25e') + el(-132, -30, 30, 20, '#e9bd82') + circ(-158, -36, 8, INK) + dot(-104, -58, 5) + path('M-70,-84 Q-34,-86 -40,-30 Q-64,-36 -70,-84Z', '#a9763a') + path('M-146,-16 Q-132,-8 -118,-16', 'none', 3)
def grapes(): return ''.join(circ(x, y, 17, '#8a5aa6') for x, y in ((-34, -14), (0, -14), (34, -14), (-17, 14), (17, 14), (0, 42))) + thin(0, -30, 0, -56, '#4d8f3c', 7)
def choc(): return rect(-52, -40, 104, 80, '#6b3f26', 5) + ''.join(thin(x, -40, x, 40, INK, 3) for x in (-17, 17)) + thin(-52, 0, 52, 0, INK, 3)
def onion(): return path('M0,-52 C8,-28 46,-22 44,10 C42,40 -42,40 -44,10 C-46,-22 -8,-28 0,-52Z', '#b65a86') + path('M0,-44 C-16,-10 -16,20 -6,32') + path('M0,-44 C16,-10 16,20 6,32')
def raisins(): return ''.join(el(x, y, 15, 10, '#5a3540', r) for x, y, r in ((-34, 4, 20), (-6, -12, -30), (24, 0, 10), (-14, 20, 0), (18, 26, 40)))
save('expl.8.0', at(230, 330, dog(), 1.15) + ''.join(note(x, y, 170, 190, at(x + 85, y + 78, b) + big(x + 85, y + 172, t, 28) + cross(x + 140, y + 32, 18)) for x, y, b, t in ((430, 80, choc(), 'chocolate'), (614, 80, grapes(), 'grapes'), (430, 300, raisins(), 'raisins'), (614, 300, onion(), 'onion'))) + big(230, 560, 'not for a dog', 34, RED))
def cow(f='#c98b57'): return tube('M196,-60 Q236,10 224,96', 7, f) + el(224, 106, 12, 20, HAIR) + ''.join(rect(x, 70, 30, 120, f, 8) + rect(x, 176, 30, 18, INK, 4) for x in (-130, -84, 110, 156)) + path('M-160,-70 Q-60,-96 60,-84 Q190,-92 200,-40 Q210,60 180,90 Q40,130 -130,96 Q-176,60 -160,-70Z', f) + path('M-150,-40 Q-210,-60 -222,-120 L-160,-120 Q-130,-90 -120,-60Z', f) + el(-218, -128, 62, 40, f, -28) + el(-262, -104, 30, 22, '#e9c6a0', -20) + dot(-274, -108, 4) + dot(-222, -140, 6) + path('M-200,-162 Q-214,-196 -190,-208', 'none', 9) + path('M-176,-160 Q-166,-196 -142,-196', 'none', 9) + el(-148, -136, 30, 13, f, 14)
def pbag(f): return path('M-26,-10 Q-34,34 0,36 Q34,34 26,-10 Q0,2 -26,-10Z', f) + path('M-10,-8 L-16,-26 M10,-8 L16,-26 M-12,-10 L12,-10', 'none', 4)
save('expl.8.1', f'<rect x="0" y="470" width="800" height="130" fill="#d8c79a"/>' + at(420, 290, cow(), 1.15) + el(440, 300, 128, 76, '#f6d9c6') + ''.join(at(x, y, pbag(f), .95, r) for x, y, f, r in ((370, 290, BLUE, 10), (432, 318, '#fff', -20), (494, 290, '#f08a35', 15), (430, 262, '#8fd0a0', 40), (540, 312, '#fff', 0))) + big(440, 585, 'plastic bags in her stomach', 33) + thin(440, 552, 440, 372, INK, 3))
# ---- card 10
def cutpot(top='', inner=SOIL): return path('M-88,-50 L88,-50 L68,90 L-68,90Z', '#c8703f') + path('M-74,-38 L74,-38 L58,78 L-58,78Z', inner, 2) + top
def plant(): return tube('M0,-38 Q-4,-80 0,-130', 8, '#4d8f3c') + el(-30, -96, 32, 14, GREEN, 28) + el(30, -112, 32, 14, GREEN, -28) + el(0, -146, 14, 26, GREEN)
crumbs = ''.join(dot(x, y, 6, c) for x, y, c in ((-40, -10, '#5a3a22'), (-10, 10, '#5a3a22'), (30, -14, '#5a3a22'), (44, 24, '#5a3a22'), (-30, 44, '#5a3a22'), (8, 54, '#5a3a22'), (14, -20, '#5a3a22')))
save('expl.9.0', at(140, 340, cutpot(at(0, -22, peel(), .62) + at(0, 42, worm(), .9)), 1.2) + at(400, 340, cutpot(crumbs + at(20, 48, worm(), .8), '#3f2a1c'), 1.2) + at(662, 340, cutpot(crumbs + plant() + ''.join(tube(f'M0,-38 Q{d},-10 {2 * d},20', 4, '#f0e3c0') for d in (-14, 0, 14)), '#3f2a1c'), 1.2) + arr(252, 340, 288, 340) + arr(512, 340, 548, 340) + big(140, 510, 'peel, soil', 30) + big(140, 546, 'and a worm', 30) + big(400, 510, 'compost', 30) + big(662, 510, 'a plant grows', 30) + big(662, 546, 'in it', 30))
# ---- card 11
r = random.Random(7)
save('expl.10.0', f'<rect x="0" y="0" width="800" height="470" fill="#d5ebf7"/>' + rect(-10, 470, 820, 140, '#a98a5a', 0) + big(400, 560, 'warm ground', 36, '#fff') + sun(90, 90, 46) + big(90, 200, 'Sun', 32) + arr(150, 140, 290, 455, GOLD, 15) + big(128, 350, 'light from', 29) + big(128, 386, 'the Sun', 29)
     + f'<rect x="330" y="120" width="460" height="90" rx="40" fill="#b9d3a8" opacity=".55"/>' + ''.join(dot(r.randint(350, 770), r.randint(132, 198), 7, '#4f7f3a') for _ in range(36)) + big(560, 50, 'some heat goes out', 28) + arr(372, 455, 372, 72) + arr(500, 455, 500, 225) + arr(560, 225, 560, 440) + arr(680, 455, 680, 225) + arr(740, 225, 740, 440) + big(262, 176, 'methane', 30, '#3f7f34') + big(620, 340, 'heat', 29, RED) + big(620, 374, 'stays', 29, RED))
# ---- card 12
save('expl.11', ''.join(at(90 + 124 * k, 190, bin_(f), .62) for k, f in enumerate((GREEN, '#8a94a3', BLUE, GREEN, '#8a94a3', BLUE))) + rect(-10, 245, 820, 14, '#cdbb92', 2) + at(400, 365, bin_(GREEN), .95) + rect(280, 442, 240, 18, STEEL, 5) + path('M310,460 L490,460 L520,580 L280,580Z', '#e8593b') + circ(400, 522, 46, '#fff') + thin(400, 522, 424, 492, RED, 6) + ''.join(dot(400 + 38 * math.sin(a), 522 - 38 * math.cos(a), 3) for a in [k * math.pi / 4 for k in range(8)]) + q(640, 480, 150))
def row(y, n, t): return ''.join(at(230 + 110 * k, y, tube('M0,26 L0,110', 8, STEEL) + el(0, 0, 26, 36, STEEL) + el(0, 0, 18, 26, '#fffef8')) + (cross(230 + 110 * k, y + 30, 36) if k == n - 1 else '') for k in range(n)) + big(100, y + 30, t[0], 30) + big(100, y + 66, t[1], 30)
save('expl.11.0', row(110, 3, ('first', 'team')) + thin(30, 300, 770, 300, '#cdbb92', 4) + row(380, 5, ('second', 'team')) + big(640, 130, 'one of three', 28) + big(640, 166, 'is never eaten', 28) + big(450, 560, 'one of five is thrown away', 28))
# ---- card 13
def slice_(t, n, seed):
    rr = random.Random(seed); b = path(f'M-110,{-t} Q0,{-t * 1.9} 110,{-t} Q126,0 110,{t} Q0,{t * 1.9} -110,{t} Q-126,0 -110,{-t}Z', '#f7b23a' if n > 9 else '#c98a2e')
    return b + ''.join(at(rr.randint(-92, 92), round(rr.uniform(-.9, .9) * t), path('M0,-12 Q11,4 0,11 Q-11,4 0,-12Z', BLUE, 2)) for _ in range(n))
save('expl.12.0', at(190, 330, slice_(56, 26, 2), 1.15) + big(190, 470, 'fresh mango slice', 30) + sun(400, 170, 44) + arr(340, 330, 450, 330) + at(610, 330, slice_(20, 2, 5), 1.05) + big(610, 470, 'dry slice', 30) + at(290, 560, path('M0,-16 Q14,6 0,15 Q-14,6 0,-16Z', BLUE)) + big(316, 570, 'water in the mango', 29, INK, 'start'))
# ---- card 14
def clue(x, n, t1, t2=''): return rect(x, 90, 226, 220, PAPER, 14) + big(x + 113, 150, str(n), 44, RED) + big(x + 113, 222 if t2 else 236, t1, 31) + big(x + 113, 262, t2, 31)
def clues(): return clue(36, 1, 'colour') + clue(287, 2, 'shape') + clue(538, 3, 'how you', 'eat it')
box = rect(-110, -60, 220, 130, '#c99a5c', 8) + rect(-124, -92, 248, 40, '#dcb277', 6)
save('expl.13.0', big(400, 56, 'three clues', 36) + clues() + ''.join(arr(x, 322, 400 + (x - 400) * .42, 388, '#8a7a5a', 6) for x in (150, 400, 650)) + big(400, 470, 'Who am I?', 46) + big(400, 540, 'the name stays secret', 30))
def two(x, y, a, b): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 44px sans-serif;fill:{INK}">{a}<tspan fill="{RED}">{b}</tspan></text>'
moon = path('M20,-60 A62,62 0 1 0 20,60 A46,46 0 1 1 20,-60Z', '#f7d23e')
save('expl.13.1', rect(20, 30, 760, 255, PAPER, 14) + rect(20, 315, 760, 255, PAPER, 14) + at(220, 125, tube('M30,0 L120,0', 9, STEEL) + el(0, 0, 44, 26, STEEL), 1.1) + two(240, 245, 'sp', 'oon') + at(570, 125, moon) + two(570, 245, 'm', 'oon') + at(240, 420, plate(120)) + two(240, 535, 'pl', 'ate') + clock(570, 400) + two(570, 535, 'w', 'ait'))
# ---- worksheet
save('ws.ws-stretch.1', circ(400, 290, 270, STEEL) + circ(400, 290, 235, '#eceff4') + at(290, 200, peel(), .95) + big(290, 300, 'banana peel', 28) + at(520, 210, ''.join(el(R.randint(-50, 50), R.randint(-24, 24), 13, 6, '#5a3a22', R.randint(0, 180)) for _ in range(34))) + big(520, 282, 'tea leaves', 28) + at(300, 390, poly([(-70, -34), (-58, -26), (-46, -34), (46, -34), (58, -26), (70, -34), (70, 34), (58, 26), (46, 34), (-46, 34), (-58, 26), (-70, 34)], '#e8593b') + big(0, 10, 'chips', 28, '#fff')) + big(306, 462, 'wrapper', 28) + at(440, 385, tube('M30,0 L120,0', 9, STEEL) + el(0, 0, 38, 22, STEEL)) + big(485, 446, 'steel spoon', 27))
# ---- activity 1
def boxes(n=3, nums=False): return rect(30, 120, 740, 330, PAPER, 6) + at(106, 290, ''.join(at(x, 0, paddy(), .42) for x in (-36, -4, 28))) + big(110, 410, 'field', 30) + ''.join(rect(208 + 130 * k, 230, 96, 110, '#fff', 8) + arr(176 + 130 * k, 285, 202 + 130 * k, 285, RED, 6) + (big(256 + 130 * k, 210, str(k + 1), 40, RED) if nums else '') for k in range(n)) + arr(566, 285, 592, 285, RED, 6) + at(678, 295, plate(70)) + big(678, 410, 'your plate', 30)
save('setup.a1.1', boxes() + at(400, 520, tube('M-120,0 L90,0', 20, '#f0b02e') + poly([(90, -14), (126, 0), (90, 14)], '#f3dfb8')), WOOD)
save('setup.a1.2', boxes(nums=True) + at(0, 0, finger()).replace('translate(0 0)', 'translate(400 348) scale(1 -1)', 1), WOOD)
save('setup.a2.1', big(400, 56, 'your three clues', 36) + clues() + at(400, 470, box) + q(400, 510, 80) + big(660, 490, 'secret food', 30))
def folded(x, y, s=1): return at(x, y, poly([(-100, -140), (110, -152), (110, 128), (-100, 140)], '#eadfc8') + rect(-110, -140, 200, 280, PAPER, 3), s)
def crayon(f): return rect(-60, -12, 104, 24, f, 4) + poly([(44, -12), (72, 0), (44, 12)], f)
save('setup.a3.0', '<rect width="800" height="600" fill="#efe0bf"/>' + folded(300, 320, 1.3) + q(290, 355, 130) + ''.join(at(610, 220 + 70 * k, crayon(f), 1.2) for k, f in enumerate((RED, GREEN, BLUE, GOLD))))
save('setup.a3.1', '<rect width="800" height="600" fill="#efe0bf"/>' + rect(60, 130, 220, 310, PAPER, 3) + big(170, 290, 'draw here', 32, '#8a7a5a') + big(170, 500, 'front', 34) + arr(300, 285, 350, 285) + rect(370, 130, 200, 310, PAPER, 3) + rect(570, 130, 200, 310, PAPER, 3) + big(670, 270, 'write', 32, '#8a7a5a') + big(670, 308, 'here', 32, '#8a7a5a') + big(570, 500, 'inside', 34))
save('setup.a3.2', f'<rect x="0" y="470" width="800" height="130" fill="#d9c49a"/>' + thin(0, 470, 800, 470) + rect(390, 110, 140, 190, PAPER, 3) + rect(440, 98, 40, 24, '#bcd9ea', 2) + big(460, 218, 'my card', 29, '#8a7a5a') + at(250, 210, kid(long=True, shirt='#3aa59a', la=(-60, 130), ra=(136, 36)), 1.0) + rect(440, 500, 300, 60, '#c4533f', 6) + at(590, 528, plate(70)))
save('flow.a3', at(230, 300, folded(0, 0, 1.15)) + big(230, 510, 'folded paper', 32) + ''.join(at(540, 170 + 62 * k, crayon(f), 1.2) for k, f in enumerate((RED, GREEN, BLUE, GOLD))) + big(540, 440, 'crayons', 32) + at(540, 490, tube('M-100,0 L70,0', 15, '#f0b02e') + poly([(70, -11), (100, 0), (70, 11)], '#f3dfb8')) + big(540, 548, 'pencil', 32))
# ---- experiment
def grid(xs, ys): return rect(xs[0], ys[0], xs[-1] - xs[0], ys[-1] - ys[0], PAPER, 2) + ''.join(thin(x, ys[0], x, ys[-1], INK, 3) for x in xs[1:-1]) + ''.join(thin(xs[0], y, xs[-1], y, INK, 3) for y in ys[1:-1])
X, Y = (40, 150, 410, 590, 760), (70, 190, 280, 370, 460, 550)
save('setup.e1.0', grid(X, Y) + big(95, 140, 'Meal', 29) + big(280, 140, 'How I start', 29) + big(500, 122, 'Spoons', 29) + big(500, 158, 'left', 29) + big(675, 140, 'Full?', 29) + ''.join(big(95, Y[k + 1] + 56, str(k + 1), 34) + big(280, Y[k + 1] + 56, t, 30, RED if t[0] == 'b' else '#3f7f34') for k, t in enumerate(('big heap', 'small helping', 'small helping', 'big heap'))), WOOD)
def sumbox(x, t, m, f): return rect(x, 60, 350, 480, PAPER, 14) + big(x + 175, 120, t, 32, f) + ''.join(big(x + 40, 230 + 90 * k, f'meal {n}', 32, INK, 'start') + rect(x + 190, 186 + 90 * k, 110, 64, '#fff', 6) for k, n in enumerate(m)) + thin(x + 30, 380, x + 320, 380, INK, 5) + big(x + 40, 450, 'together', 32, INK, 'start') + rect(x + 190, 406, 110, 64, '#fff', 6) + big(x + 175, 516, 'spoons left', 28)
save('setup.e1.3', sumbox(35, 'big heap first', (1, 4), RED) + sumbox(415, 'small helping first', (2, 3), '#3f7f34'), WOOD)
save('flow.e1', at(200, 210, pot(f='#fffef8'), 1.2) + big(200, 340, 'rice and dal', 32) + at(560, 210, plate(140)) + big(560, 300, 'your plate', 32) + at(170, 440, tube('M30,0 L130,0', 9, STEEL) + el(0, 0, 40, 24, STEEL)) + big(210, 530, 'your spoon', 32) + rect(440, 340, 130, 160, PAPER, 3) + ''.join(thin(456, y, 554, y, '#9db8d6', 3) for y in (370, 400, 430, 460)) + at(670, 420, tube('M-60,0 L50,0', 15, '#f0b02e') + poly([(50, -11), (80, 0), (50, 11)], '#f3dfb8')) + big(590, 548, 'paper and pencil', 32))
# ---- game
MATS = (('next meal', at(0, 0, plate(80))), ('compost', at(0, 0, cutpot(at(0, 10, worm(), .9)), .62)), ('animals', at(36, 20, katori(WATER, False), .8) + at(-50, 4, el(0, 0, 36, 22, '#a9763a', 10) + circ(28, -18, 16, '#a9763a') + poly([(42, -22), (58, -16), (42, -12)], GOLD) + dot(32, -22, 3) + poly([(-30, -4), (-60, -14), (-54, 6)], '#7a5234') + thin(-4, 20, -4, 40, INK, 4) + thin(8, 20, 8, 40, INK, 4))), ('not kept', at(0, 0, bin_('#8a94a3'), .62)))
def mat(k, x, y, s=1): return at(x, y, rect(-150, -110, 300, 220, PAPER, 4) + at(0, -18, MATS[k][1]) + big(0, 92, MATS[k][0], 32), s)
save('setup.g1.0', ''.join(mat(k, 220 + 360 * (k % 2), 160 + 270 * (k // 2), 1.08) for k in range(4)), '#dcc9a0')
save('setup.g1.1', at(400, 110, kid(la=(-70, 120), ra=(118, 70), legs=False), 1.2) + at(560, 170, rect(-46, -66, 92, 132, PAPER, 8) + q(0, 28, 80)) + ''.join(mat(k, 106 + 196 * k, 450, .62) for k in range(4)), '#dcc9a0')
save('setup.g1.2', mat(3, 400, 160, 1.05) + ''.join(at(115 + 190 * k, 440, rect(-74, -104, 148, 208, PAPER, 10) + q(0, 34, 100)) for k in range(4)), '#dcc9a0')
# ---- project
def tubB(): return el(0, 0, 130, 42, STEEL) + el(0, -2, 112, 32, SOIL) + at(-4, -34, strip(), .9, -62) + path('M-60,0 Q-10,-14 40,2 Q0,30 -60,0Z', SOIL, 2).replace('class="o"', '') + path('M-130,0 Q-120,80 -60,84 L60,84 Q120,80 130,0 Q110,42 0,42 Q-110,42 -130,0Z', STEEL)
save('setup.p1.0', table(300) + at(210, 380, plate(150, at(0, -6, strip()))) + at(590, 350, tubB()) + big(210, 250, 'A', 60, RED) + big(590, 236, 'B', 60, RED) + big(210, 510, 'dry plate', 34) + big(590, 510, 'damp soil', 34))
def days(hi, end=False):
    xs, ys = (30, 130, 290, 450, 610, 770), (120, 190, 370, 550); i = (1, 3, 5, 7).index(hi) + 1
    return grid(xs, ys) + rect(xs[i], ys[0], 160, 430, '#ffe9a8', 2) + ''.join(thin(xs[i], y, xs[i + 1], y, INK, 3) for y in ys[1:3]) + ''.join(big(xs[k + 1] + 80, 168, f'day {n}', 32) for k, n in enumerate((1, 3, 5, 7))) + big(80, 300, 'A', 50, RED) + big(80, 480, 'B', 50, RED) + arr(xs[i] + 80, 40, xs[i] + 80, 110)
save('setup.p1.1', days(3), WOOD); save('setup.p1.2', days(5), WOOD)
save('setup.p1.3', days(7) + ''.join(arr(150, y, 590, y, '#8a7a5a', 6) for y in (280, 460)) + q(690, 306, 76) + q(690, 486, 76), WOOD)
save('flow.p1', at(140, 130, strip()) + at(140, 190, strip()) + big(140, 260, 'two peels', 30) + at(400, 160, plate(110)) + big(400, 260, 'small plate', 30) + at(660, 130, el(0, 0, 100, 32, STEEL) + el(0, -2, 86, 24, SOIL) + path('M-100,0 Q-92,64 -46,66 L46,66 Q92,64 100,0 Q84,32 0,32 Q-84,32 -100,0Z', STEEL)) + big(660, 260, 'soil', 30) + at(90, 410, tube('M30,0 L120,0', 9, STEEL) + el(0, 0, 38, 22, STEEL) + el(0, 0, 27, 13, WATER)) + big(140, 530, 'spoon of water', 30) + rect(330, 340, 110, 140, PAPER, 3) + at(490, 410, tube('M0,60 L0,-40', 14, '#f0b02e') + poly([(-10, -40), (0, -68), (10, -40)], '#f3dfb8')) + big(410, 530, 'paper, pencil', 30) + tube('M690,440 L730,486', 14, '#8a5a34') + circ(655, 400, 52, '#dff0f8') + big(672, 530, 'magnifying', 30) + big(672, 564, 'glass', 30))
# ---- challenge
def hcard(t='', f='#e8903a'): return rect(-24, -32, 48, 64, f if not t else PAPER, 6) + (big(0, 14, t, 38) if t else '')
def small(x, y, b=''): return circ(x, y, 54, '#fff') + circ(x, y, 42, '#f4f4f6') + b
save('setup.c1.0', ''.join(small(70 + 156 * k, y) + at(146 + 156 * k, y, hcard(), .8) for k in range(5) for y in (80, 520)) + circ(400, 300, 128, STEEL) + circ(400, 300, 112, '#eceff4') + at(400, 300, bits(60, 92, 92, 3, 13)) + big(140, 260, 'hunger cards', 28) + big(140, 296, 'lie face down', 28) + big(660, 296, '60 pieces', 32), '#dcc9a0')
save('setup.c1.1', circ(280, 300, 190, '#fff') + circ(280, 300, 150, '#f4f4f6') + ''.join(f'<rect class="o" x="{x - 24}" y="{y - 24}" width="48" height="48" fill="#fffef8" transform="rotate({a} {x} {y})"/>' for x, y, a in ((210, 250, 10), (285, 235, 40), (355, 255, 75), (205, 340, 30), (280, 335, 5), (355, 345, 55))) + at(610, 300, hcard('4'), 2.8) + big(280, 550, 'this child got 6', 34) + big(610, 450, 'hunger card', 34), '#dcc9a0')
def res(x, t1, t2): return rect(x, 60, 350, 480, PAPER, 14) + big(x + 175, 122, t1, 34, RED) + big(x + 175, 164, t2, 30) + big(x + 175, 250, 'pieces left on plates', 29) + rect(x + 115, 270, 120, 74, '#fff', 6) + big(x + 175, 410, 'children still hungry', 29) + rect(x + 115, 430, 120, 74, '#fff', 6)
save('setup.c1.2', res(35, 'first plan', '6 for everyone') + res(415, 'my plan', ''), WOOD)
save('flow.c1', circ(170, 170, 110, STEEL) + circ(170, 170, 96, '#eceff4') + at(170, 170, bits(60, 78, 78, 3, 12)) + big(170, 320, '60 paper pieces', 30) + ''.join(circ(400 + 78 * (k % 5), 120 + 84 * (k // 5), 34, '#fff') for k in range(10)) + big(556, 320, 'ten small plates', 30) + ''.join(at(90 + 62 * (k % 5), 400 + 76 * (k // 5), hcard(), .85) for k in range(10)) + big(214, 560, 'ten small cards', 30) + rect(470, 370, 120, 150, PAPER, 3) + at(660, 440, tube('M0,60 L0,-40', 14, '#f0b02e') + poly([(-10, -40), (0, -68), (10, -40)], '#f3dfb8')) + big(570, 560, 'paper and pencil', 30))
# ---- story and spotted
wall = ''.join(thin(0, y, 800, y, '#cdbb92', 3) for y in (100, 200, 300, 400)) + ''.join(thin(x + (70 if k % 2 else 0), 100 * k, x + (70 if k % 2 else 0), 100 * k + 100, '#cdbb92', 3) for k in range(5) for x in range(60, 800, 140))
crack = path('M700,500 L690,440 L712,400 L696,340 L706,500 L722,500Z', INK)
save('story.2', wall + rect(-10, 500, 820, 120, '#b98a55', 0) + crack + at(430, 400, ant(), 1.9) + at(546, 384, el(0, 0, 44, 17, '#fffef8', -24)) + ''.join(at(x, 455, ant(), .8) for x in (80, 230)), '#eadcb6')
save('spot.2', wall + rect(-10, 500, 820, 120, '#b98a55', 0) + crack + ''.join(at(x, 438, ant(), 1.15) + at(x + 68, 424, poly([(-12, -10), (10, -14), (18, 4), (2, 14), (-14, 8)], '#e6c58e')) for x in (110, 300, 490)), '#eadcb6')
