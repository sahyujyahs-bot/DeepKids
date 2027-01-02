"""Pictures for sci.animal-behaviour.born-knowing.L4. python3 app/build/drawings_py/rw_born_knowing_l4.py <out dir>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve
from l45_h4 import rect, path, thin, dashed, tube, ground, wl
from l5_two_strands import big, TEAL
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
SKIN, SKIN2, RED, BLUE, ORG, GREY, WHITE = '#b9784e', '#9a5f3a', '#d23c2a', '#2f6fb5', '#f08a24', '#a9a296', '#fffdf5'
GRASS, SKY, CREAM, WOOD, WATER, YEL = '#a9cf82', '#d9eef9', '#fff6e0', '#dba860', '#9fd0f0', '#f2c516'
def put(k, body, bg=CREAM): open(f'{O}/{k}.svg', 'w').write(wrap(f'<defs><marker id="b" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="28" refX="16" refY="14" orient="auto"><path d="M0,0 L26,14 L0,28z" fill="{INK}"/></marker></defs><rect width="800" height="600" fill="{bg}"/>' + body))
def flip(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def col(d, c, w=7, mk=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {mk}/>'
def tag(x, y, s, w, size=27): return rect(x - w / 2, y - 30, w, 42, WHITE, 10) + big(x, y, s, size)
def num(x, y, n, c=WHITE): return circ(x, y, 21, c) + big(x, y + 10, str(n), 28)

# ---- living beings (each faces right, about its own 0,0)
def duckling(beak=True, legs=True):
    b = thin(-8, 30, -12, 56, ORG, 6) + thin(-12, 56, 2, 56, ORG, 6) + thin(12, 30, 12, 56, ORG, 6) + thin(12, 56, 26, 56, ORG, 6) if legs else ''
    return b + path('M-58,-8 C-40,-18 -20,-22 0,-20 C24,-18 42,-6 40,12 C36,40 -30,44 -46,16 Z', '#f0cf4a') + path('M-26,2 C-10,-6 12,2 10,12 C2,24 -20,20 -26,2Z', '#c9a63a') + circ(38, -34, 24, '#f0cf4a') + path('M58,-38 Q84,-36 82,-28 Q70,-22 57,-26Z', ORG) + dot(44, -40, 4)
def gosling(): return duckling().replace('#f0cf4a', '#c9c069').replace('#c9a63a', '#8f8a4a').replace(ORG, '#6b6b5e')
def goose(hx, hy, mid=None, nest=True):
    mx, my = mid or ((90 + hx) / 2, hy - 50)
    b = tube(f'M88,-26 Q{mx},{my} {hx},{hy}', 24, GREY)
    b += path('M-120,-20 C-90,-70 40,-80 96,-44 C120,-20 110,30 60,44 C0,56 -80,40 -120,-20Z', GREY) + path('M-70,-30 C-20,-56 50,-40 56,-10 C20,20 -50,14 -70,-30Z', '#8a8378')
    b += f'<g transform="translate({hx} {hy})">' + el(8, 0, 26, 19, GREY) + path('M26,-10 Q66,0 62,16 Q40,18 22,12Z', ORG) + dot(12, -6, 4) + '</g>'
    if nest: b += path('M-150,22 Q-10,70 130,22 L116,72 Q-10,96 -136,72Z', '#b98a4a') + ''.join(thin(-130 + k * 26, 44, -112 + k * 26, 66, '#7d5a2b', 3) for k in range(9))
    return b
def egg(x, y, s=1, f='#fbf6e6'): return el(x, y, 26 * s, 19 * s, f)
def gull_head(stick=False):  # parent, seen from the side, beak to the right
    return path('M-60,140 C-70,40 -70,-60 10,-66 C70,-68 84,-20 72,20 C64,60 40,90 44,140Z', WHITE) + path('M68,-28 C120,-34 170,-18 186,14 C184,26 176,26 168,18 C140,22 100,24 70,20Z', YEL) + thin(74, 0, 166, 6, INK, 3) + el(150, 15, 9, 6, RED) + circ(30, -20, 9, YEL) + dot(31, -20, 4)
def gull_chick(): return thin(-8, 40, -10, 72, '#c98f83', 6) + thin(14, 40, 14, 72, '#c98f83', 6) + el(0, 14, 52, 34, '#cfc3ab') + circ(40, -30, 27, '#cfc3ab') + path('M62,-42 L92,-46 L63,-28Z', '#4a4a52') + dot(48, -36, 4) + ''.join(dot(a, b, 5, '#6f6552') for a, b in [(-30, 4), (-12, 18), (6, 0), (22, 22), (-26, 24), (28, -38), (34, -18)])
def oyster(): return thin(-10, 46, -10, 88, '#e58a86', 7) + thin(20, 46, 20, 88, '#e58a86', 7) + path('M-110,-6 C-60,-46 30,-52 76,-20 C84,20 40,54 -10,50 C-50,48 -80,20 -110,-6Z', WHITE) + path('M-110,-6 C-60,-50 30,-56 78,-22 C50,0 -30,6 -110,-6Z', '#23232c') + tube('M60,-20 Q84,-40 82,-58', 30, '#23232c') + circ(86, -66, 27, '#23232c') + path('M108,-74 L206,-58 L108,-56Z', '#f0562a') + circ(92, -72, 7, RED) + dot(92, -72, 3)
def crow(food=False): return thin(-6, 40, -8, 76, INK, 6) + thin(18, 40, 18, 76, INK, 6) + path('M-120,20 C-70,-30 20,-44 62,-14 C60,30 10,52 -40,40Z', '#2b2e3c') + circ(64, -34, 32, '#2b2e3c') + tube('M34,-16 Q48,-18 56,-10', 18, '#8a8a92') + path('M92,-46 L140,-32 L92,-22Z', '#3c3f4c') + dot(74, -42, 4, WHITE) + (circ(144, -30, 9, RED) if food else '')
def koel(young=False):
    f = '#5d5348' if young else '#1d2440'
    return thin(0, 36, -4, 62, INK, 5) + thin(18, 36, 16, 62, INK, 5) + path('M-170,46 C-100,0 -20,-44 50,-20 C60,20 20,46 -30,40Z', f) + circ(56, -38, 28, f) + (path('M80,-56 L112,-50 L82,-40Z', '#cdd3b0') + path('M80,-36 L108,-30 L80,-24Z', '#cdd3b0')) + circ(64, -44, 7, RED if not young else '#8a6a5a') + dot(64, -44, 3) + (''.join(dot(a, b, 4, '#e6dcc6') for a, b in [(-60, 16), (-30, 4), (0, -8), (26, 8), (-14, 22), (-96, 28), (40, -30)]) if young else '')
def cuckoo_chick(): return path('M-70,60 C-90,0 -50,-56 10,-50 C70,-44 84,20 60,62Z', '#d99a86') + circ(66, -44, 34, '#d99a86') + path('M94,-58 L122,-46 L96,-36Z', '#c98a3a') + path('M66,-50 Q74,-44 82,-50', 'none', 4) + tube('M-50,20 Q-76,0 -70,-26', 12, '#d99a86')
def nest(w=200, h=80): return path(f'M{-w},0 Q0,{h*.6} {w},0 Q{w*.86},{h} {w*.5},{h*1.2} L{-w*.5},{h*1.2} Q{-w*.86},{h} {-w},0Z', '#b98a4a') + ''.join(thin(-w * .8 + k * w * .2, h * .42 + (k % 3) * 9, -w * .66 + k * w * .2, h * .72 + (k % 2) * 8, '#7d5a2b', 4) for k in range(8))
def hen(run=False):
    l = thin(-10, 50, -40 if run else -12, 92, YEL, 7) + thin(20, 50, 52 if run else 22, 92, YEL, 7)
    return l + path('M-110,-60 C-70,-50 -50,-30 0,-30 C40,-30 50,-50 56,-70 C90,-60 90,0 60,36 C20,70 -60,60 -84,10Z', '#b5652f') + circ(72, -78, 28, '#b5652f') + path('M56,-104 Q64,-122 72,-106 Q82,-122 90,-102Z', RED) + path('M98,-84 L122,-74 L98,-68Z', YEL) + path('M92,-66 Q100,-50 90,-46 Q84,-54 88,-66Z', RED) + dot(80, -84, 4)
def chick(): return duckling().replace('M58,-38 Q84,-36 82,-28 Q70,-22 57,-26Z', 'M60,-40 L78,-34 L60,-28Z')
def seal(): return path('M-170,0 C-120,-46 40,-64 120,-40 C160,-44 176,-10 156,10 C110,40 -60,40 -170,0Z', '#7f8c98') + path('M-166,0 L-220,-34 L-206,0 L-220,30Z', '#6c7985') + path('M30,24 L0,76 L72,34Z', '#6c7985') + dot(138, -22, 6) + dot(162, -8, 5) + thin(150, 2, 176, 8, INK, 2) + thin(148, 6, 172, 16, INK, 2)
def mouse(f): return path('M-40,8 C-70,20 -80,-10 -104,4', 'none', 5) + path('M-44,10 C-40,-26 10,-34 40,-14 L64,2 L40,12Z', f) + circ(14, -24, 13, f) + dot(42, -6, 4) + dot(64, 2, 4)

# ---- people
def bust(x, y, shirt, hair='short', s=1, skin=SKIN, puff=False, face=True, grey=False):
    H = '#9a9aa0' if grey else '#2a2230'
    b = (path('M-62,-150 C-74,-60 -70,-10 -52,20 L52,20 C70,-10 74,-60 62,-150Z', H) if hair == 'long' else '')
    b += path('M-92,190 C-98,60 -84,22 -28,14 L28,14 C84,22 98,60 92,190Z', shirt) + rect(-16, -26, 32, 48, skin, 6) + (circ(-40, -66, 27, skin) + circ(40, -66, 27, skin) if puff else '') + el(0, -92, 58, 70, skin) + (dot(-36, -66, 24, skin) + dot(36, -66, 24, skin) if puff else '') + path('M-60,-96 C-66,-180 66,-180 60,-96 C44,-128 -30,-136 -60,-96Z', H)
    b += dot(-20, -92, 5) + dot(20, -92, 5) + (path('M-8,-54 L8,-54', 'none', 5) if puff else path('M-16,-56 Q0,-44 16,-56', 'none', 4))
    return g(b, x, y, s)
def arm(d, shirt, hx, hy, skin=SKIN, w=32): return tube(d, w, shirt) + el(hx, hy, 22, 16, skin)
def table(y=450): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{WOOD}"/>'
def timer(x, y, s): return rect(x - 62, y - 44, 124, 84, '#2b2e3c', 12) + rect(x - 52, y - 34, 104, 64, WHITE, 6) + big(x, y + 9, s, 30)
def bowl(x, y, face=False): return path(f'M{x-130},{y-30} L{x+130},{y-30} Q{x+110},{y+84} {x+60},{y+90} L{x-60},{y+90} Q{x-110},{y+84} {x-130},{y-30}Z', '#7fc0ea', extra='fill-opacity=".55"') + path(f'M{x-142},{y-62} L{x+142},{y-62} Q{x+116},{y+90} {x+62},{y+92} L{x-62},{y+92} Q{x-116},{y+90} {x-142},{y-62}Z', 'none', 5)
def ice(x, y): return rect(x, y, 34, 30, '#eef8ff', 5)
C1, C2 = '#e8a13a', '#3f6fa8'

# ---- reflexes
def leg(tap, kick, hammer=False):
    b = rect(70, 330, 300, 34, '#a9794a') + rect(84, 364, 24, 190, '#a9794a') + rect(330, 364, 24, 190, '#a9794a') + ground(552, '#d9c9a3')
    up = tube('M150,296 L420,296', 66, C2)
    low = lambda a, b_, c, d: tube(f'M420,300 L{a},{b_}', 46, SKIN) + tube(f'M{a},{b_} L{c},{d}', 30, SKIN)
    hang = low(420, 490, 466, 496); swung = low(560, 430, 604, 400)
    if kick == 'both': b += f'<g opacity=".35">{hang}</g>' + swung
    else: b += swung if kick else hang
    b += up
    if tap: b += (thin(700, 210, 490, 330, '#8a5a2b', 14) + g(rect(-20, -34, 40, 68, '#3c3f4c', 10), 482, 336, 1, 62)) if hammer else tube('M730,190 L560,300', 40, C1) + el(516, 328, 44, 20, SKIN2, -32)
    return b
put('expl.0', leg(1, 'both') + tag(590, 120, 'stimulus: the tap', 290) + thin(600, 134, 540, 290) + tag(560, 588, 'response: the kick', 310) + curve('M470,530 Q530,520 560,480') + tag(170, 240, 'knee', 100) + thin(222, 226, 404, 276))
put('term.2', leg(1, False, True) + tag(400, 90, 'stimulus: the tap', 300, 30))
put('term.3', leg(0, True) + curve('M450,520 Q530,520 560,486') + tag(400, 90, 'response: the kick', 310, 30))
def lemon(x, y): return path(f'M{x-50},{y} A50,50 0 0 1 {x+50},{y}Z', '#f7e27a') + path(f'M{x-50},{y} A50,50 0 0 1 {x+50},{y}', 'none', 9, YEL) + thin(x, y, x, y - 40, '#d9b52a', 3)
def cup(x, y, s=1): return g(path('M-44,-60 L44,-60 L34,60 L-34,60Z', '#c9ced8') + el(0, -60, 44, 11, '#8b5a2b') + ''.join(path(f'M{k},-78 q-10,-14 0,-26 q10,-12 0,-26', 'none', 4, '#8a8a92') for k in (-18, 14)), x, y, s)
def eye(x, y, shut=False): return (path(f'M{x-46},{y} Q{x},{y+26} {x+46},{y}', 'none', 6) + ''.join(thin(x + a, y + b, x + a * 1.25, y + b + 16, INK, 4) for a, b in [(-26, 10), (0, 14), (26, 10)])) if shut else path(f'M{x-50},{y} Q{x},{y-40} {x+50},{y} Q{x},{y+36} {x-50},{y}Z', WHITE) + circ(x, y, 17, '#6b4a3a') + dot(x, y, 8)
b = big(205, 50, 'stimulus', 32, RED) + big(590, 50, 'response', 32, BLUE)
for k, (a, c) in enumerate([('sour juice on the tongue', 'saliva in the mouth'), ('a hot cup on the skin', 'the hand pulls back'), ('a touch on the eye', 'the eyelid shuts')]):
    y = 72 + k * 174
    b += rect(30, y, 350, 156, WHITE) + rect(420, y, 350, 156, WHITE) + arrow(382, y + 78, 414, y + 78) + big(205, y + 142, a, 26) + big(595, y + 142, c, 26)
def mouth(x, y, wet): return path(f'M{x-64},{y-20} Q{x},{y-50} {x+64},{y-20} Q{x},{y+56} {x-64},{y-20}Z', '#8a3030') + el(x, y + 8, 34, 15, '#e58a86') + (''.join(path(f'M{x+a},{y-16} q-10,16 0,20 q10,-4 0,-20Z', WATER, 2) for a in (-36, 0, 36)) if wet else '')
b += lemon(120, 132) + path('M120,136 q-9,14 0,20 q9,-6 0,-20Z', YEL, 2) + mouth(260, 140, False) + mouth(595, 140, True)
b += cup(150, 324, .62) + tube('M350,300 L220,310', 26, SKIN) + tube('M220,310 L184,314', 14, SKIN) + cup(510, 324, .62) + tube('M745,284 L640,304', 26, SKIN) + tube('M640,304 L612,300', 14, SKIN) + arrow(590, 348, 660, 348)
b += eye(160, 490) + tube('M330,462 L236,480', 20, SKIN) + tube('M236,480 L196,488', 14, SKIN) + eye(595, 482, True)
put('expl.0.0', b)
def arc_arm(ws):
    b = cup(92, 372, 1.05) + tube('M360,470 L590,262', 84, SKIN) + tube('M196,368 L360,470', 62, SKIN) + tube('M196,368 L146,352', 24, SKIN)
    b += rect(560, 120, 250, 500, C1, 70) + el(470, 352, 62, 30, '#c9544a', -42)
    for k in range(9): b += rect(666, 110 + k * 54, 76, 42, '#efe4c8', 10)
    b += rect(692, 90, 24, 520, '#f5d46a', 8)
    b += col('M146,358 L196,380 L362,492 L600,278 L694,300', RED, 7) + dot(146, 354, 11, RED) + col('M694,262 L590,236 L486,334', BLUE, 7, 'marker-end="url(#b)"') + dot(704, 281, 15, INK)
    if ws: return b + num(150, 312, 1) + num(420, 500, 2) + num(770, 281, 3) + num(560, 190, 4)
    b += num(150, 312, 1) + num(440, 490, 2) + num(770, 281, 3) + num(560, 190, 4)
    return b + big(20, 45, '1  sensor in the skin feels the heat', 25, INK, 'start') + big(20, 82, '2  the message goes in along a nerve', 25, RED, 'start') + big(20, 119, '3  it is passed on in the spinal cord', 25, INK, 'start') + big(20, 156, '4  a message goes out to the arm muscle', 25, BLUE, 'start')
put('expl.1', arc_arm(0)); put('ws.ws-stretch.14', arc_arm(1))
b = path('M270,600 C262,330 280,262 360,250 L440,250 C520,262 538,330 530,600Z', C1) + rect(376, 196, 48, 62, SKIN) + el(400, 128, 84, 98, SKIN) + path('M336,116 C330,40 470,40 464,116 C460,150 430,142 400,146 C370,142 340,150 336,116Z', '#f0b7b0') + path('M370,80 q20,20 0,40 M400,70 q-16,24 6,50 M434,80 q-20,20 2,44', 'none', 3) + rect(390, 140, 20, 430, '#f5d46a', 8)
b += tube('M300,300 L210,440', 50, SKIN) + tube('M210,440 L140,400', 40, SKIN) + cup(70, 410, .9) + el(262, 364, 32, 18, '#c9544a', -56)
b += col('M120,394 L206,456 L318,320 L396,390', RED, 7) + dot(118, 392, 9, RED) + col('M396,360 L320,292 L272,354', BLUE, 7, 'marker-end="url(#b)"') + col('M404,376 L404,150', '#7a3fa0', 7, 'marker-end="url(#b)"') + dot(400, 378, 13)
b += big(566, 110, 'the part that', 25, '#7a3fa0', 'start') + big(566, 142, 'feels the pain', 25, '#7a3fa0', 'start') + thin(556, 116, 462, 112) + tag(660, 290, 'the long way', 210) + thin(556, 280, 412, 262) + big(566, 330, 'up to the brain', 25, INK, 'start') + tag(140, 190, 'the short way', 220) + thin(226, 204, 312, 306) + big(40, 234, 'in, and back', 25, INK, 'start') + big(40, 264, 'to the arm', 25, INK, 'start') + big(566, 440, 'spinal cord', 25, INK, 'start') + thin(558, 432, 414, 432)
put('expl.1.0', b)

# ---- diving
sea = f'<rect width="800" height="600" fill="#3f86bd"/><rect width="800" height="130" fill="{SKY}"/>' + wl([(x, 130 + (6 if (x // 40) % 2 else -6)) for x in range(0, 801, 20)], WHITE, 5)
put('expl.2', sea + g(seal(), 260, 130, .9, -14) + f'<rect y="150" width="800" height="450" fill="#3f86bd" opacity=".35"/>' + g(seal(), 400, 440, 1.1, 18) + rect(470, 40, 310, 76, WHITE, 12) + big(625, 72, 'at the surface: about', 26) + big(625, 104, '100 beats a minute', 26, RED) + rect(40, 210, 300, 76, WHITE, 12) + big(190, 242, 'on a dive: about', 26) + big(190, 274, '10 beats a minute', 26, RED))
put('term.5', sea + g(seal(), 390, 360, 1.5, 20))
def leaning():
    b = tube('M90,560 Q120,330 330,262', 130, C1) + tube('M330,262 L420,292', 44, SKIN)
    b += circ(480, 340, 84, SKIN) + path('M400,366 C380,262 500,220 566,312 C520,300 490,320 470,340 C450,330 430,350 400,366Z', '#2a2230') + path('M548,388 q24,14 6,26 q-14,2 -22,-4', SKIN) + path('M506,384 q14,8 22,-4', 'none', 5)
    return b
b = table(500) + leaning() + bowl(510, 408)
b += path('M424,300 C430,262 500,258 516,296 C500,322 450,326 424,300Z', '#f0b7b0') + el(446, 322, 17, 12, '#e39a90', 30)
b += col('M540,384 Q500,360 458,330', RED, 6, 'marker-end="url(#b)"') + dot(540, 384, 9, RED) + col('M440,326 Q330,300 262,372', BLUE, 6, 'marker-end="url(#b)"') + path('M240,392 C210,360 176,396 240,446 C304,396 270,360 240,392Z', RED)
b += tag(620, 180, 'lowest part of the brain', 320, 25) + thin(560, 192, 452, 316) + tag(600, 572, 'the skin picks up the cold', 350, 25) + thin(590, 540, 546, 392) + tag(110, 300, 'the heart', 150, 25) + thin(140, 312, 218, 392) + big(400, 60, 'the cold on the face slows the heart', 30)
put('expl.2.0', b)
b = big(400, 46, 'heartbeats in one minute', 32) + thin(70, 490, 750, 490, INK, 5)
for x, v, c, l in [(110, 80, ORG, 'resting'), (250, 66, BLUE, 'face in water'), (470, 100, ORG, 'at the surface'), (620, 10, BLUE, 'on a dive')]: b += rect(x, 490 - v * 3.7, 90, v * 3.7, c, 4) + big(x + 45, 478 - v * 3.7, str(v), 32)
put('expl.2.1', b + big(155, 522, 'resting', 25) + big(305, 522, 'face in water', 25) + big(505, 522, 'at the surface', 25) + big(672, 522, 'on a dive', 25) + big(225, 572, 'a person (example)', 28) + big(590, 572, 'a seal (measured)', 28))

# ---- the goose
b = ''
for k, (hx, hy, ex, ey, s) in enumerate([(250, 40, 312, 56, '1  she reaches out'), (246, 24, 292, 58, '2  beak over the egg'), (150, 26, 186, 58, '3  she pulls it in')]):
    y = 20 + k * 194
    b += rect(20, y, 760, 180, '#dfeecb') + rect(20, y + 138, 760, 42, GRASS, 6) + g(egg(ex, ey, .9) + goose(hx, hy), 150, y + 84, .9) + big(760, y + 50, s, 30, INK, 'end')
put('expl.3', b); put('term.6', b)
def hand_egg(x, y): return egg(x, y) + tube(f'M{x+150},{y-170} L{x+30},{y-40}', 40, C2) + el(x + 12, y - 20, 34, 20, SKIN, -40)
b = ''
for k, s in enumerate(['halfway, a hand takes the egg', 'she goes on pulling, with no egg']):
    y = 15 + k * 292
    b += rect(20, y, 760, 275, '#dfeecb') + rect(20, y + 215, 760, 60, GRASS, 6) + g(goose(*((220, 36) if k == 0 else (146, 26))), 200, y + 150, 1.1) + big(40, y + 40, s, 28, INK, 'start')
b += hand_egg(600, 190) + arrow(520, 482, 440, 482)
put('expl.3.0', b)
put('hook', f'<rect width="800" height="600" fill="{SKY}"/>' + ground(440, GRASS) + g(goose(226, 46), 210, 380, 1.5) + hand_egg(660, 330), SKY)
b = ''
for y, s in [(80, 'with an egg'), (360, 'with no egg')]:
    b += rect(30, y - 50, 740, 250, '#dfeecb') + big(60, y - 10, s + ', seen from above', 30, INK, 'start') + el(130, y + 90, 72, 56, '#b98a4a') + el(130, y + 90, 44, 32, '#8a6a3a') + big(130, y + 184, 'nest', 27) + big(680, y + 184, 'start', 27) + dot(680, y + 90, 9)
b += col('M680,170 C640,120 610,120 575,170 C540,220 510,220 475,170 C440,120 410,120 375,170 C340,210 300,210 215,172', RED, 7, 'marker-end="url(#b)"') + egg(560, 190, .9) + big(420, 262, 'her beak swings from side to side', 27, RED)
b += col('M680,450 L215,450', RED, 7, 'marker-end="url(#b)"') + big(420, 542, 'her beak comes straight back', 27, RED)
put('expl.3.1', b)
# squirrel
sq = path('M-96,40 C-190,10 -180,-130 -110,-150 C-60,-150 -70,-90 -96,-80 C-110,-50 -90,-10 -60,10Z', '#c9562f') + path('M-90,50 C-90,-30 0,-60 60,-20 C90,10 60,60 20,64 L-70,66Z', '#c9562f') + el(96, 0, 44, 32, '#c9562f', 24) + path('M66,-26 L70,-60 L90,-30Z', '#a8431f') + dot(104, -6, 5) + dot(136, 18, 6) + tube('M40,40 L84,70', 14, '#c9562f') + tube('M56,30 L104,64', 14, '#c9562f') + el(-40, 64, 40, 13, '#a8431f')
b = ground(400, '#d9b07a') + ''.join(thin(0, y, 800, y, '#a9794a', 3) for y in (450, 510, 566)) + g(sq, 330, 340, 1.5) + el(560, 400, 32, 25, '#8b5a2b') + ''.join(thin(430 + k * 20, 440, 446 + k * 20, 480, '#6b4420', 5) for k in range(5)) + tag(660, 300, 'the nut', 120) + thin(640, 312, 576, 380) + tag(470, 556, 'scratch marks on hard boards', 430)
put('expl.4', b)
# cuckoo chick, koel
b = egg(450, 392, 1.7, '#dfe6cf') + egg(540, 396, 1.7, '#dfe6cf') + el(290, 350, 104, 60, '#d99a86', 32) + circ(398, 402, 36, '#d99a86') + path('M428,396 L456,410 L426,420Z', '#c98a3a') + path('M400,394 Q410,402 420,394', 'none', 4) + egg(196, 246, 1.9, '#dfe6cf') + tube('M262,312 Q262,270 236,262', 15, '#d99a86') + g(nest(270, 110), 370, 380) + curve('M150,206 Q84,222 72,320') + tag(560, 130, 'cuckoo chick, 1 or 2 days old', 420) + thin(470, 144, 330, 340) + tag(590, 240, "the other bird's egg", 290) + thin(446, 232, 248, 240)
put('expl.5', b, '#dfeecb'); put('term.7', b, '#dfeecb')
b = f'<rect width="800" height="600" fill="{SKY}"/>' + tube('M-10,470 L810,440', 22, '#8a5a2b') + g(koel(True), 200, 352, .95) + g(nest(150, 76), 190, 380) + flip(crow(True), 420, 360, .95) + tag(170, 220, 'young koel', 170) + tag(380, 540, 'crow with food', 220) + g(koel(), 660, 384, .95) + tag(650, 540, 'grown male koel', 240) + rect(560, 180, 220, 70, WHITE, 24) + big(670, 226, 'ku-oo, ku-oo', 30) + thin(700, 252, 712, 318)
put('expl.5.0', b, SKY)
def weave(x, neat):
    b = tube(f'M{x},60 L{x},150', 8, '#7d9a3a')
    if neat: b += path(f'M{x-20},140 C{x-110},200 {x-110},360 {x-30},380 L{x-40},480 L{x+20},480 L{x+30},370 C{x+110},340 {x+100},200 {x+20},140Z', '#c9a84a') + ''.join(path(f'M{x-76+k*4},{200+k*26} Q{x},{230+k*26} {x+78-k*4},{196+k*26}', 'none', 3, '#8a6a22') for k in range(6)) + ''.join(thin(x - 30 + k * 14, 390, x - 32 + k * 14, 476, '#8a6a22', 3) for k in range(4)) + el(x - 10, 482, 30, 9, '#5b4416')
    else: b += path(f'M{x-10},140 C{x-100},190 {x-90},320 {x-10},330 C{x+80},320 {x+86},200 {x+10},150', 'none', 20, '#c9a84a') + ''.join(thin(x + a, c, x + a + d, c + e, '#a8882e', 5) for a, c, d, e in [(-80, 220, -50, 40), (-70, 280, -30, 60), (70, 210, 54, 26), (64, 290, 40, 54), (-10, 330, -20, 80), (20, 326, 30, 70), (-50, 180, 40, 70), (40, 180, -30, 90), (-60, 250, 60, 50)])
    return b
put('expl.6', f'<rect width="800" height="600" fill="{SKY}"/>' + path('M0,40 Q400,-10 800,60 L800,90 Q400,30 0,70Z', '#7fae4a') + weave(210, 0) + weave(590, 1) + tag(210, 560, 'one of his first tries', 300) + tag(590, 560, 'after a lot of practice', 320), SKY)
# gulls
b = f'<rect width="800" height="600" fill="{SKY}"/>' + ground(470, '#d8c79a') + g(gull_head(), 190, 230, 1.55, 24) + g(flip(gull_chick(), 0, 0, 1.3), 520, 428, 1, 28) + tag(600, 110, 'the red spot', 200) + thin(560, 124, 412, 330) + tag(640, 560, 'hungry chick', 210) + tag(150, 560, 'parent', 130)
put('expl.7', b, SKY); put('term.8', b, SKY)
def onstick(spot, x, y, s=.75): return tube(f'M{x-10},{y+80} L{x-10},{y+250}', 12, WOOD) + g(gull_head() if spot else gull_head().replace(el(150, 15, 9, 6, RED), ''), x, y, s)
b = onstick(0, 150, 180) + onstick(1, 530, 180) + big(190, 60, 'no spot', 30) + big(580, 60, 'a red spot', 30) + big(190, 490, 'few pecks', 30) + big(580, 490, 'many pecks', 30) + ''.join(thin(160 + k * 24, 512, 160 + k * 24, 552, RED, 6) for k in range(2)) + ''.join(thin(460 + k * 22, 512, 460 + k * 22, 552, RED, 6) for k in range(11)) + big(400, 588, 'each red line stands for some pecks (not the real numbers)', 23)
put('expl.7.1', b)
put('term.9', onstick(1, 250, 190, 1.1).replace(tube('M240,270 L240,440', 12, WOOD), tube('M240,300 L240,520', 14, WOOD)) + el(240, 500, 40, 26, SKIN) + tube('M0,590 L214,508', 44, C2) + ground(560, GRASS) + flip(gull_chick(), 610, 460, 1.35) + tag(240, 40 + 20, 'cardboard head', 240) + tag(620, 320, 'gull chick', 180))
# beetle on bottle, hen
def beetle(): return ''.join(thin(a, b_, c, d, '#4a2c14', 7) for a, b_, c, d in [(40, 30, 66, 66), (10, 36, 14, 72), (-24, 34, -44, 68)]) + path('M-130,16 C-110,-50 30,-60 64,-26 L64,26 C20,44 -90,40 -130,16Z', '#a5622a') + path('M60,-28 Q112,-22 112,4 Q100,30 62,26Z', '#7d4518') + thin(-124, 14, 62, 4, '#4a2c14', 3) + ''.join(dot(-90 + k * 26, -14 - (k % 2) * 10, 4, '#7d4518') for k in range(6)) + thin(108, -8, 136, -24, INK, 4)
b = ground(330, '#dcb98a') + path('M70,330 L330,330 Q400,334 440,370 L600,374 L600,426 L440,430 Q400,466 330,470 L70,470 Q50,400 70,330Z', '#8a4f1c', extra='fill-opacity=".92"') + rect(600, 366, 34, 68, '#8a4f1c') + ''.join(dot(84 + (k % 3) * 20, 350 + (k // 3) * 20, 6, '#c98a4a') for k in range(18)) + thin(170, 352, 340, 352, '#e0b074', 8) + g(beetle(), 220, 266, 1.0) + tag(560, 200, 'male jewel beetle', 270) + thin(430, 200, 320, 244) + tag(210, 550, 'small glass bumps', 270) + thin(140, 518, 108, 456) + tag(590, 510, 'beer bottle', 180) + thin(560, 480, 500, 410) + big(770, 80, 'not to scale', 24, INK, 'end')
put('expl.8', b, SKY)
b = ground(400, GRASS) + g(hen(), 130, 300, .95) + g(chick(), 320, 360, .8) + path('M256,400 L256,330 Q320,260 384,330 L384,400Z', '#cfeaf7', extra='fill-opacity=".45"') + thin(400, 20, 400, 580, INK, 4) + big(200, 50, 'she can see the chick', 27) + big(200, 84, 'but not hear them', 27) + big(200, 490, 'she stays where she is', 27, RED)
b += g(hen(True), 520, 300, .95) + g(chick(), 738, 360, .7) + rect(654, 250, 22, 150, WOOD) + big(600, 50, 'she can hear the chick', 27) + big(600, 84, 'but not see them', 27) + big(600, 490, 'she runs to them', 27, RED) + big(722, 290, 'cheep!', 27) + big(540, 440, 'wooden screen', 25) + thin(632, 430, 664, 404)
put('expl.8.0', b, SKY)
b = f'<rect width="800" height="600" fill="{SKY}"/>' + ground(460, '#d8c79a') + el(340, 390, 170, 122, '#e3d8b4') + ''.join(dot(230 + (k * 67) % 220, 320 + (k * 41) % 150, 8, '#6f6552') for k in range(14)) + g(oyster(), 330, 196, 1.15) + egg(640, 486, 1.5, '#e3d8b4') + ''.join(dot(a, c, 4, '#6f6552') for a, c in [(622, 480), (640, 492), (656, 478)]) + tag(590, 290, 'giant fake egg', 230) + thin(530, 304, 480, 350) + tag(640, 570, 'her own egg', 200) + big(150, 60, 'oystercatcher', 30)
put('expl.9', b, SKY); put('term.10', b, SKY)
b = ground(470, '#d8c79a') + onstick(1, 110, 200, .85) + tube('M420,200 L560,330', 20, RED) + ''.join(thin(x - 9, y + 11, x + 9, y - 11, WHITE, 9) for x, y in [(504, 278), (522, 295), (540, 312)]) + g(flip(gull_chick(), 0, 0, 1.15), 660, 404, 1, 16) + tag(190, 50, 'model of a head', 250) + tag(480, 120, 'thin red stick, 3 white bands', 410) + big(190, 540, 'fewer pecks', 30) + big(590, 540, 'more pecks', 30)
put('expl.9.1', b, SKY)
warb = thin(0, 30, -4, 56, INK, 4) + thin(14, 30, 14, 56, INK, 4) + path('M-100,30 C-50,-20 20,-36 46,-10 C50,24 10,40 -30,34Z', '#a98a5a') + circ(50, -24, 21, '#a98a5a') + path('M68,-30 L98,-24 L68,-18Z', '#5b4a2b') + dot(56, -30, 3)
b = ground(520, GRASS) + path('M150,470 C150,300 260,230 360,240 C470,240 520,340 500,470Z', '#7d6f62') + ''.join(path(f'M{200+k*56},{330+(k%2)*40} q24,18 48,0', 'none', 4, '#e6dcc6') for k in range(5)) + circ(430, 236, 78, '#7d6f62') + path('M474,176 L596,150 L508,236Z', '#f0702a') + path('M508,236 L590,290 L478,284Z', '#f0702a') + path('M496,230 L560,208 L560,250Z', '#c9441a') + dot(440, 208, 7) + g(nest(210, 80), 330, 440) + flip(warb, 690, 170, 1.05) + dot(584, 148, 8, INK) + tube('M640,232 L810,222', 12, '#7d9a3a') + tag(640, 70, 'reed warbler', 210) + tag(180, 180, 'cuckoo chick', 220) + thin(232, 194, 356, 226) + tag(660, 360, 'food for the chick', 260) + thin(620, 326, 588, 160)
put('expl.10', b, SKY)

# ---- imprinting
boots = lambda x: tube(f'M{x},-20 L{x},400', 70, '#4b5a3a') + path(f'M{x-38},390 L{x+38},390 L{x+40},440 Q{x+104},446 {x+100},484 L{x-40},484Z', '#5b3a22')
b = ground(470, GRASS) + boots(690) + boots(570).replace('#4b5a3a', '#56684a') + ''.join(g(gosling(), 430 - k * 92, 426 + (k % 2) * 30, .8) for k in range(5)) + big(220, 290, 'five goslings following', 30) + big(220, 328, 'the person they saw first', 30)
put('expl.11', b, SKY); put('term.11', b, SKY)
man = lambda x, y, s=.5: bust(x, y, '#56684a', 'short', s, '#e0b08c')
b = ''.join(rect(20, y, 760, h, WHITE, 10) for y, h in [(12, 150), (174, 200), (386, 204)]) + big(40, 48, "1  one goose's eggs are divided into two groups", 27, INK, 'start') + ''.join(egg(150 + k * 62, 110) for k in range(3)) + ''.join(egg(530 + k * 62, 110) for k in range(3)) + dashed([(400, 70), (400, 156)])
b += big(40, 208, '2  they see the goose first', 27, INK, 'start') + big(420, 208, '2  they see the man first', 27, INK, 'start') + dashed([(400, 180), (400, 370)]) + g(goose(130, -70, (110, -30), False), 130, 296, .7) + ''.join(g(gosling(), 264 + k * 50, 330, .42) for k in range(3)) + man(500, 302, .37) + ''.join(g(gosling(), 590 + k * 50, 330, .42) for k in range(3))
b += big(40, 420, '3  all are mixed, and each runs to the one they saw first', 27, INK, 'start') + g(goose(130, -70, (110, -30), False), 130, 522, .7) + man(700, 518, .37) + ''.join(flip(gosling(), 264 + k * 54, 546, .42) for k in range(3)) + ''.join(g(gosling(), 500 + k * 50, 546, .42) for k in range(3)) + arrow(370, 482, 300, 482) + arrow(520, 482, 590, 482)
put('expl.11.0', b)
X = lambda h: 60 + h * 14
b = big(400, 60, 'hours after hatching', 32)
for h in range(0, 48): b += f'<rect x="{X(h)}" y="230" width="15" height="130" fill="#f08a24" opacity="{max(.0, [.25, .5, .75, 1, .75, .5, .25, .1, 0, 0, 0, 0][h // 4] if h < 48 else 0):.2f}"/>'
b += f'<rect class="o n" x="{X(0)}" y="230" width="{48*14}" height="130" fill="none"/>' + ''.join(thin(X(h), 360, X(h), 378) + big(X(h), 410, str(h), 28) for h in (0, 12, 24, 36, 48)) + g(duckling(), X(14.5), 160, .95) + tag(X(14.5) + 210, 150, 'imprints best', 220) + big(X(14.5), 306, '13 to 16', 26, WHITE) + big(X(39), 306, 'hardly ever', 28) + big(400, 470, 'darker orange: more ducklings imprint', 28) + big(400, 510, 'paler: fewer and fewer do', 28) + big(400, 560, '24 hours is one day', 28)
put('expl.12', b); put('term.12', b)
b = el(400, 320, 310, 232, '#cfe3b4') + el(400, 320, 190, 128, CREAM) + thin(400, 320, 610, 222, '#8a8a92', 10) + circ(400, 320, 20, '#8a8a92') + g(duckling().replace('#f0cf4a', '#8b5f38').replace('#c9a63a', '#6b4526'), 620, 210, 1.05, 50) + g(duckling(), 440, 126, .7, 6) + curve('M690,300 Q690,370 640,430') + tag(660, 90, 'model duck', 190) + tag(330, 60, 'duckling', 160) + big(400, 375, 'the arm turns', 26) + big(400, 405, 'the model round', 26)
put('expl.12.0', b)
sheep = path('M-150,-40 C-150,-120 110,-130 130,-50 C140,30 90,60 -10,58 C-120,60 -150,20 -150,-40Z', '#f3ead6') + ''.join(path(f'M{-110+k*48},{-60+(k%2)*50} q14,-20 28,0 q-8,18 -26,8', 'none', 3, '#b9ab8a') for k in range(5)) + ''.join(tube(f'M{x},50 L{x},130', 15, '#6b5a4a') for x in (-100, -66, 60, 92))
b = ground(470, GRASS) + g(sheep, 250, 360, 1.05) + tube('M360,310 L440,330', 44, '#f3ead6') + path('M420,296 C470,290 510,340 520,376 C500,396 470,380 440,360Z', '#6b5a4a') + path('M424,300 L384,290 L412,324Z', '#6b5a4a') + dot(470, 330, 5, WHITE) + g(sheep, 620, 418, .55) + circ(560, 378, 30, '#6b5a4a') + path('M572,352 L606,346 L584,372Z', '#6b5a4a') + dot(550, 374, 4, WHITE) + tag(240, 190, 'ewe (mother sheep)', 290) + tag(640, 300, 'newborn lamb', 220) + big(400, 560, "she learns her own lamb's smell", 30)
put('expl.13', b, SKY)
def face(x, baby):
    ey = 330 if baby else 282
    b = el(x, 300, 128, 150, SKIN) + path(f'M{x-128},290 C{x-136},110 {x+136},110 {x+128},290 C{x+90},{200 if baby else 190} {x-90},{200 if baby else 190} {x-128},290Z', '#2a2230') if not baby else el(x, 300, 142, 150, SKIN) + path(f'M{x-50},156 Q{x},116 {x+50},156 Q{x},170 {x-50},156Z', '#2a2230')
    r_ = 27 if baby else 15
    for s in (-1, 1): b += el(x + s * 52, ey, r_ + 6, r_, WHITE) + dot(x + s * 52, ey, r_ * .7)
    b += path(f'M{x-8},{ey+(36 if baby else 54)} q8,8 16,0', 'none', 4) + path(f'M{x-(18 if baby else 34)},{ey+(66 if baby else 96)} q{18 if baby else 34},18 {36 if baby else 68},0', 'none', 5)
    return b + dashed([(x - 170, ey), (x + 170, ey)], RED)
put('expl.14', face(200, 0) + face(600, 1) + big(200, 60, 'a grown-up', 32) + big(600, 60, 'a baby', 32) + big(200, 510, 'eyes halfway up', 28, RED) + big(600, 510, 'eyes lower and bigger,', 28, RED) + big(600, 544, 'high forehead', 28, RED) + big(400, 586, 'drawn the same size, to compare the faces', 24))
helix = lambda x, y, n=5: ''.join(thin(x - 26, y + k * 26 + 13, x + 26, y + k * 26 + 13, '#8a8a92', 4) for k in range(n)) + wl([(x + 30 * __import__('math').sin(t / 26 * 1.57 + 1.57), y + t) for t in range(0, n * 26, 4)], RED, 7) + wl([(x - 30 * __import__('math').sin(t / 26 * 1.57 + 1.57), y + t) for t in range(0, n * 26, 4)], BLUE, 7)
def nerve(x1, y1, x2, y2, c): return thin(x1, y1, x2, y2, c, 7) + circ(x1, y1, 15, c) + ''.join(thin(x1, y1, x1 + a, y1 + d, c, 5) for a, d in [(-22, -20), (-28, 4), (-16, 24)]) + circ(x1, y1, 12, c)
b = ''.join(rect(14 + k * 262, 70, 248, 380, WHITE, 12) for k in range(3)) + arrow(256, 260, 284, 260) + arrow(518, 260, 546, 260) + big(138, 50, '1', 34) + big(400, 50, '2', 34) + big(662, 50, '3', 34)
b += el(138, 260, 96, 126, '#fbf3dc') + helix(138, 196) + big(138, 488, 'DNA from the parents', 24) + big(138, 518, 'is in the egg', 24)
b += el(400, 260, 96, 126, '#fbf3dc') + path('M340,300 C330,230 380,200 420,214 C470,220 470,300 430,330 C390,350 350,340 340,300Z', '#e9b8a6') + circ(424, 206, 32, '#e9b8a6') + nerve(424, 206, 404, 262, TEAL) + nerve(404, 262, 380, 310, BLUE) + big(400, 488, 'as the chick grows,', 24) + big(400, 518, 'nerve cells join up', 24)
b += dot(580, 150, 15, RED) + big(606, 158, 'sensor', 25, INK, 'start') + thin(580, 150, 610, 240, RED, 7) + nerve(614, 246, 690, 300, TEAL) + nerve(694, 306, 664, 380, BLUE) + el(660, 386, 62, 24, '#c9544a') + big(740, 260, 'nerve', 25) + big(742, 346, 'nerve', 25) + big(662, 438, 'muscle', 25) + big(662, 488, 'joined up and ready', 24) + big(662, 518, 'before hatching', 24)
put('expl.15', b + big(400, 575, 'not to scale', 24))
b = f'<rect width="800" height="600" fill="{SKY}"/>'
for k, (n, f) in enumerate([('oldfield mouse', '#c9a27a'), ('deer mouse', '#8a5f40')]):
    y = 90 + k * 290
    b += f'<rect x="-5" y="{y}" width="810" height="{226 if k == 0 else 230}" fill="#e3c48e" stroke="{INK}" stroke-width="4"/>'
    if k == 0: b += f'<rect x="-5" y="316" width="810" height="64" fill="{SKY}"/>' + col(f'M190,{y} L330,{y+130} L450,{y+150}', '#4a3a2c', 34) + el(490, y + 150, 64, 36, '#4a3a2c') + col(f'M530,{y+140} L640,{y+30}', '#4a3a2c', 34) + tag(660, y + 190, 'escape tunnel', 220) + thin(650, y + 158, 600, y + 84) + big(640, y - 20, 'almost at the surface', 24) + thin(660, y - 12, 648, y + 14)
    else: b += col(f'M190,{y} L270,{y+84}', '#4a3a2c', 34) + el(300, y + 104, 62, 36, '#4a3a2c') + tag(560, y + 110, 'short, with no escape tunnel', 390)
    b += g(mouse(f), 120, y - 16, .9) + big(190, y - 26, n, 28, INK, 'start') + tag(200 if k == 0 else 300, y + 200, 'nest room' , 150) + (thin(276, y + 186, 450, y + 160) if k == 0 else thin(300, y + 168, 300, y + 110))
put('expl.16', b, SKY)
b = el(400, 310, 300, 225, '#dfe6cf') + el(400, 310, 276, 203, '#fbf3dc') + path('M210,330 C210,220 330,170 420,200 C520,230 560,320 500,400 C430,470 220,450 210,330Z', '#f0cf4a') + circ(470, 270, 76, '#f0cf4a') + path('M524,290 Q590,296 592,318 Q560,334 518,322Z', ORG) + path('M476,262 Q490,274 504,262', 'none', 6) + path('M280,330 C330,290 400,310 400,350 C370,390 290,380 280,330Z', '#c9a63a') + ''.join(path(f'M{606+k*22},{294-k*6} q{14+k*3},{20+k*6} 0,{40+k*12}', 'none', 5, BLUE) for k in range(3)) + tag(600, 60, 'sounds she makes herself', 380) + thin(650, 72, 632, 280) + tag(160, 60, 'shell, cut open', 230) + thin(160, 74, 200, 166)
put('expl.17', b)
b = ground(440, GRASS) + boots(600) + boots(700) + g(gosling().replace('#c9c069', '#f0cf4a').replace('#8f8a4a', '#c9a63a').replace('#6b6b5e', ORG), 330, 400, 1.3) + path('M90,440 L110,400 L130,430 L156,396 L176,432 L200,404 L214,440 Q206,500 152,500 Q98,500 90,440Z', '#dfe6cf') + path('M60,500 q30,-50 60,-10 l-20,20Z', '#dfe6cf')
put('summary', b, SKY)

# ---- things needed
def things(k, items, title=None):
    b = rect(20, 20, 760, 560, '#f3e3bf', 24); n = len(items); c = 3 if n < 7 else 4; rows = -(-n // c)
    for i, (f, l) in enumerate(items):
        x = 20 + 760 / c * (i % c + .5); y = 20 + 560 / rows * (i // c + .42)
        b += g(f, x, y) + ''.join(big(x, y + 102 + j * 27, t, 24) for j, t in enumerate(l.split('|')))
    put(k, b)
pencil = g(rect(-70, -11, 112, 22, YEL, 3) + poly([(42, -11), (74, 0), (42, 11)], '#f0d2a0') + rect(-84, -11, 16, 22, '#e58a9a', 3) + poly([(64, -4), (74, 0), (64, 4)], INK), 0, 10, 1, -24)
page = rect(-52, -66, 104, 132, WHITE, 4) + ''.join(thin(-38, -40 + q * 22, 38, -40 + q * 22, '#9fb8d6', 2) for q in range(5))
sock = circ(0, 0, 50, '#5a8fc9') + path('M-40,-26 Q0,-4 44,-20 M-48,8 Q0,30 48,10', 'none', 4)
sheet = rect(-62, -72, 124, 144, '#dff1fa', 6, 'fill-opacity=".7"') + thin(-40, 40, 30, -50, WHITE, 8)
things('flow.a1', [(sheet, 'a clear sheet'), (sock, 'rolled-up socks'), (pencil, 'a blunt pencil'), (lemon(0, 30), 'a piece of lemon'), (page, 'a notebook page')])
card = ''.join(rect(-62 + k * 14, -62 + k * 12, 82, 100, WHITE, 4) for k in range(4))
tumbler = path('M-44,-62 L44,-62 L34,62 L-34,62Z', '#c9ced8') + el(0, -62, 44, 11, '#e6e9ee')
things('flow.e2', [(card, '4 cards, same size'), (tumbler, 'a steel tumbler'), (circ(0, 0, 36, '#c9ced8') + big(0, 11, '₹1', 30), 'a 1-rupee coin'), (pencil, 'a pencil'), (rect(-96, -18, 192, 36, YEL, 3) + ''.join(thin(-88 + q * 11, -18, -88 + q * 11, -4 if q % 5 else 4, INK, 2) for q in range(17)), 'a ruler')])
def nut(x, y, r=0): return g(path('M-34,0 C-34,-22 -10,-20 0,-12 C12,-22 36,-20 36,2 C36,22 12,20 0,12 C-10,20 -34,20 -34,0Z', '#d9a860') + path('M-22,-4 q8,6 16,0 M8,4 q10,-6 18,0', 'none', 2, '#8a5f2a'), x, y, .8, r)
peg = lambda x: g(rect(-9, -50, 16, 100, WOOD, 3) + rect(7, -50, 16, 100, WOOD, 3) + rect(-12, -12, 38, 10, GREY, 2), x, 0, .9, 8)
things('flow.c1', [(path('M-26,-70 L24,-70 L24,10 L62,36 Q74,64 44,66 L0,60 Q-26,50 -26,10Z', '#b5b5bd'), 'a long sock'), (rect(-60, -40, 120, 80, WOOD, 3), 'stiff paper or|cardboard'), (peg(-26) + peg(26), 'two pegs|(or tongs)'), (circ(-30, 0, 30, '#c9544a') + circ(-30, 0, 24, '#f3e3bf') + circ(36, 0, 32, '#e6dca0') + circ(36, 0, 16, '#f3e3bf'), 'rubber band,|tape'), (g(rect(-60, -10, 92, 20, RED, 4) + poly([(32, -10), (54, 0), (32, 10)], INK), 0, 0, 1, -24), 'a red pen or|red cloth'), (path('M-66,-50 Q0,-70 66,-50 L60,50 Q0,34 -60,50Z', '#d9cdee'), 'a bedsheet|or dupatta'), (''.join(nut(-56 + (k % 4) * 38 + (20 if k // 4 == 1 else 0), -36 + (k // 4) * 34, k * 20) for k in range(10)), '10 groundnuts'), (path('M-40,-40 L40,-40 L30,46 L-30,46Z', WHITE), 'a cup')])

# ---- steps
def pair(puff=False): return bust(300, 268, C1, 'long', .95, puff=puff) + bust(590, 226, C2, 'short', 1.1, SKIN2) + table(440)
def wrist(x=420, y=480): return arm(f'M378,330 L410,432 L{x-34},{y}', C1, x, y, SKIN, 34) + arm(f'M500,310 L480,420 L{x+52},{y-26}', C2, x + 36, y - 20, SKIN2, 36) + tube(f'M{x+30},{y-14} L{x-4},{y-10}', 11, SKIN2) + tube(f'M{x+30},{y-26} L{x-4},{y-22}', 11, SKIN2)
def restarm(): return arm('M222,330 L196,432 L236,480', C1, 264, 482, SKIN, 34)
put('setup.e1.0', pair() + restarm() + wrist() + tag(400, 568, 'two fingers on the wrist, below the thumb', 580))
put('setup.e1.1', pair() + restarm() + wrist() + timer(660, 510, '15 s') + tag(300, 568, 'breathe as usual', 260))
put('setup.e1.2', pair(True) + restarm() + wrist() + timer(660, 510, '20 s') + tag(300, 568, 'hold your breath, nothing wet', 420))
b = bust(400, 190, C2, 'short', 1.2, SKIN2) + table(430) + bowl(400, 440) + ice(320, 404) + ice(380, 398) + ice(446, 408) + ice(560, 320) + arm('M506,270 L600,300 L596,300', C2, 580, 300, SKIN2, 40) + arm('M294,270 L220,380 L250,470', C2, 276, 470, SKIN2, 40) + tag(400, 578, 'ice cubes, or water from the fridge', 480)
put('setup.e1.3', b)
b = pair(True) + g(bowl(0, 0), 160, 440, .95) + ice(84, 406) + ice(210, 410) + tube('M222,330 L196,400', 34, C1) + tube('M194,400 L176,470', 26, SKIN) + el(174, 476, 17, 24, SKIN) + wrist() + timer(660, 510, '20 s') + tag(400, 578, 'one hand in the cold water', 400)
put('setup.e1.4', b)
b = bust(150, 190, C2, 'short', 1.05, SKIN2) + table(500) + leaning() + bowl(510, 408) + ice(570, 380) + arm('M330,290 L340,440', C1, 344, 496, SKIN, 32) + arm('M230,260 L220,420 L300,490', C2, 318, 484, SKIN2, 34) + timer(700, 540, '20 s') + tag(560, 120, 'forehead, eyes and nose under', 430) + tag(300, 578, 'come up whenever you want', 400)
put('setup.e1.5', b)
b = rect(40, 60, 720, 420, WHITE, 6) + ''.join(thin(40, 60 + k * 84, 760, 60 + k * 84) for k in range(1, 5)) + ''.join(thin(x, 60, x, 480) for x in (320, 420, 520, 620)) + big(180, 112, 'what you did', 26) + ''.join(big(x, 112, s, 24) for x, s in [(370, 'try 1'), (470, 'try 2'), (570, 'try 3'), (690, 'middle one')]) + ''.join(big(56, 196 + k * 84, s, 26, INK, 'start') for k, s in enumerate(['resting', 'breath held', 'hand in cold water', 'face in cold water'])) + g(pencil, 640, 530)
put('setup.e1.6', b)
def cface(x, l, top):
    R = 130; u = R / 3.5; ty = 90; e_ = ty + top * u
    return rect(x - 165, 50, 330, 440, WHITE) + circ(x, ty + R, R, WHITE) + ''.join(circ(x + s * 1.0 * u, e_, .5 * u, INK) for s in (-1, 1)) + dot(x, e_ + u, 5) + path(f'M{x-.6*u},{e_+1.35*u} q{.6*u},{.5*u} {1.2*u},0', 'none', 5) + big(x, 460, l, 42) + thin(x + 148, ty, x + 148, e_, RED, 4) + thin(x + 138, ty, x + 158, ty, RED, 4) + thin(x + 138, e_, x + 158, e_, RED, 4)
b = cface(200, 'C', 2) + cface(600, 'D', 4.5) + big(200, 530, 'eyes 2 cm below the top', 28, RED) + big(600, 530, 'eyes 4½ cm below the top', 28, RED) + big(400, 578, 'nose and mouth move with the eyes', 28)
put('setup.e2.2', b)
def axes():
    x0, y0 = 120, 480; b = rect(40, 20, 720, 560, WHITE, 4) + ''.join(thin(x0 + k * 38, 60, x0 + k * 38, y0, '#bcd6ea', 2) for k in range(17)) + ''.join(thin(x0, y0 - k * 40, x0 + 608, y0 - k * 40, '#bcd6ea', 2) for k in range(11)) + thin(x0, 60, x0, y0, INK, 5) + thin(x0, y0, x0 + 620, y0, INK, 5)
    return b + ''.join(big(x0 - 26, y0 + 9 - k * 40, str(k), 25) for k in range(0, 11, 2)) + ''.join(big(x0 + 38 + k * 76, y0 + 32, s, 23) for k, s in enumerate(['1-4', '5-8', '9-12', '13-16', '17-20', '21-24', '25-28', '29-32'])) + big(420, 556, 'age in hours', 27) + big(130, 50, 'ducklings who imprinted, out of 10', 26, INK, 'start')
put('setup.a3.1', axes())
put('setup.a3.2', axes() + g(pencil.replace(YEL, ORG), 640, 130, 1.3) + tag(420, 280, 'your dots and your line go here', 430))
b = rect(20, 20, 760, 560, '#e9cf98', 20)
for k in range(16): b += rect(46 + (k % 8) * 90, 50 + (k // 8) * 130, 76, 108, WHITE, 5) + ''.join(thin(58 + (k % 8) * 90, 76 + (k // 8) * 130 + q * 18, 108 + (k % 8) * 90, 76 + (k // 8) * 130 + q * 18, '#b9b2c9', 5) for q in range(4))
b += f'<ellipse cx="400" cy="440" rx="290" ry="86" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>' + ''.join(f'<rect x="{230+k*130}" y="386" width="80" height="108" rx="5" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + big(270 + k * 130, 454, '?', 44) for k in range(3)) + big(400, 562, 'three cards where something fake won', 28)
put('setup.g1.3', b)
b = ''
for k in range(16):
    a = ['Red' if k < 8 else 'Grey', 'round' if k % 8 < 4 else 'long', 'moving' if k % 4 < 2 else 'still', 'cheeping' if k % 2 == 0 else 'silent']
    x, y = 24 + (k % 4) * 190, 14 + (k // 4) * 146
    b += rect(x, y, 180, 136, '#f6cfc8' if k < 8 else '#dcdce2', 8) + ''.join(big(x + 90, y + 34 + q * 29, s, 25) for q, s in enumerate(a))
put('setup.g2.0', b)
b = table(330) + path('M90,210 L250,210 L232,400 L108,400Z', WHITE) + ''.join(nut(130 + (k % 3) * 40, 226 - (k // 3) * 22, k * 30) for k in range(6)) + ''.join(nut(60 + k * 66, 470, k * 40) for k in range(4)) + rect(350, 90, 410, 420, WHITE, 6) + thin(350, 170, 760, 170) + thin(555, 90, 555, 510) + big(452, 126, 'nuts in', 26) + big(452, 156, 'the cup', 26) + big(658, 126, 'times', 26) + big(658, 156, 'spotted', 26) + thin(350, 280, 760, 280) + thin(350, 390, 760, 390) + g(pencil, 660, 550)
put('setup.c1.3', b)
# ---- worksheets, story
put('ws.ws-core.14', rect(40, 60, 340, 460, WHITE) + rect(420, 60, 340, 460, WHITE) + circ(210, 260, 140, WHITE) + circ(590, 260, 140, WHITE) + big(400, 570, 'draw your two faces here', 30))
put('ws.ws-challenge.14', rect(30, 30, 740, 540, WHITE) + flip(gull_chick(), 650, 400, 1.5) + f'<rect x="70" y="80" width="420" height="380" rx="10" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="12 9"/>' + big(280, 280, 'draw your dummy here', 30) + big(650, 560, 'gull chick', 28))
b = f'<rect width="800" height="600" fill="#e9d3ac"/>' + bust(560, 200, '#efe0c0', 'long', 1.15, SKIN2) + path('M-10,420 L810,420 L810,620 L-10,620Z', '#b7aa98') + thin(0, 520, 800, 520, '#8f8474', 4) + path('M90,380 Q250,350 410,380 Q400,520 250,520 Q100,520 90,380Z', '#7a5230') + path('M110,386 Q250,350 392,386 Q360,440 250,440 Q140,440 110,386Z', '#e6d8b8') + egg(250, 380, 2.6, '#eef0df') + arm('M650,300 L640,440 L560,470', '#efe0c0', 540, 470, SKIN2, 40) + arm('M460,300 L450,420', '#efe0c0', 462, 452, SKIN2, 40)
put('story.0', b)
chap = lambda x, y: g(el(0, 0, 54, 21, '#2f6fb5') + path('M-4,-14 L24,0 L-4,14', 'none', 6, '#1b3f6b'), x, y, 1, -8)
b = f'<rect width="800" height="600" fill="{GRASS}"/>' + path('M-10,170 C200,140 420,210 810,120 L810,410 C560,450 260,390 -10,450Z', WATER) + ''.join(g(duckling(legs=False), 110 + (k % 6) * 112 + (k // 6) * 30, 236 + (k // 6) * 100 + (k % 2) * 16 - k % 6 * 6, .62) for k in range(12)) + g(hen(True), 190, 490, .78) + chap(560, 520) + chap(600, 562)
put('story.4', b)
