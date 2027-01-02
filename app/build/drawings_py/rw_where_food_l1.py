"""Drawings for Where food comes from L1: python3 rw_where_food_l1.py <out dir> writes <key>.svg."""
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, el, poly
from l45_h4 import rect, path, dashed, thin, tube, sun
from l5_two_strands import big
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
CREAM, WOOD, STEEL, SKIN, HAIR = '#fff6e0', '#e3b873', '#c9ced8', '#a86b42', '#2a2035'
GREEN, RED, BLUE, GOLD, WATER = '#5fae4a', '#d6453d', '#4aa3df', '#f0b02e', '#9fd6f2'
def save(key, body, bg=CREAM): open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def at(x, y, b, s=1, r=0, flip=False): return f'<g transform="translate({x} {y}) rotate({r}) scale({-s if flip else s} {s})">{b}</g>'
def arr(x1, y1, x2, y2, col=RED, w=8):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = w * 2.6
    bx, by = x2 - h * c, y2 - h * s
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx - s * h * .6},{by + c * h * .6} {bx + s * h * .6},{by - c * h * .6}" fill="{col}"/>'
def table(y=420): return f'<rect class="o" x="-10" y="{y}" width="820" height="300" fill="{WOOD}"/>'
def q(x, y, s=64, col=RED): return big(x, y, '?', s, col)
# foods, each about 100 wide, centred on 0,0
def leaf(f=GREEN): return path('M0,55 C-50,30 -45,-35 0,-60 C45,-35 50,30 0,55Z', f) + thin(0, 80, 0, -40, INK, 3) + ''.join(thin(0, k, d, k - 16, INK, 2) for k in (30, 8, -14) for d in (-22, 22))
def bowl(fill, lumps=False, f=STEEL):
    b = el(0, -14, 56, 17, fill)
    if lumps: b = path('M-52,-14 Q-40,-52 0,-54 Q40,-52 52,-14Z', fill) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="3" fill="none" stroke="{INK}" stroke-width="1.6" transform="rotate({r} {x} {y})"/>' for x, y, r in ((-26, -26, 20), (-6, -42, -30), (12, -28, 10), (30, -24, -20), (-10, -24, 40), (20, -42, 30)))
    return b + path('M-58,-14 Q-52,42 0,42 Q52,42 58,-14 Q0,10 -58,-14Z', f)
def rice(): return bowl('#fffdf3', True)
def dal(): return bowl('#f4d35e', True)
def curd(): return bowl('#fffef8')
def mango(): return path('M-8,-40 C40,-50 58,0 34,32 C14,56 -36,48 -44,10 C-50,-16 -34,-36 -8,-40Z', '#f6a43a') + thin(-8, -40, -4, -58, '#6b4a3a', 6) + el(20, -56, 24, 9, GREEN, -12)
def banana(): return path('M-56,-22 C-40,34 30,44 62,-10 L54,-20 C26,10 -20,6 -42,-32Z', '#f7d23e') + thin(-50, -28, -56, -42, '#6b4a3a', 7)
def carrot(): return path('M0,64 L-24,-20 Q0,-36 24,-20Z', '#f08a35') + thin(-12, 6, 2, 4) + thin(10, 24, 0, 26) + ''.join(tube(f'M0,-28 Q{d},-50 {d*1.8},-66', 5, GREEN) for d in (-14, 0, 14))
def egg(): return el(0, 4, 32, 42, '#f5e3cd')
def cane(): return ''.join(at(x, 0, rect(-11, -62, 22, 124, '#b9c95a', 5) + thin(-11, -22, 11, -22) + thin(-11, 20, 11, 20)) for x in (-26, 2, 30))
def bflower(): return thin(0, -66, 0, -40, '#6f8f3a', 12) + path('M0,62 C-44,24 -38,-34 0,-48 C38,-34 44,24 0,62Z', '#8e3b62') + path('M-2,-44 C-44,-36 -58,0 -50,18 C-34,10 -18,-10 -2,-44Z', '#b0587f')
def coconut(): return circ(0, 0, 44, '#7a4c2c') + el(0, 4, 32, 26, '#fffdf6') + el(0, 6, 22, 15, '#e7efe6')
def salt(): return path('M-50,26 Q-20,-30 0,-32 Q22,-30 50,26Z', '#ffffff') + ''.join(dot(x, y, 2.4) for x, y in ((-20, 8), (0, -10), (16, 10), (-4, 14), (28, 18)))
def ghee(): return rect(-32, -34, 64, 76, '#f6cf52', 12) + rect(-36, -52, 72, 22, '#8a5a34', 5)
def paneer(): return poly([(-48, -12), (-16, -34), (50, -20), (18, 4)], '#fffef6') + poly([(-48, -12), (18, 4), (18, 44), (-48, 26)], '#f6efdc') + poly([(18, 4), (50, -20), (50, 20), (18, 44)], '#e9dfc6')
def mushroom(): return rect(-14, -6, 28, 54, '#f3ead8', 10) + path('M-52,0 C-46,-60 46,-60 52,0 Q0,16 -52,0Z', '#d9c4a2')
def glass(f='#ffffff'): return path('M-32,-56 L32,-56 L24,54 L-24,54Z', '#eaf5fb') + path('M-29,-30 L29,-30 L24,54 L-24,54Z', f)
def potato(): return path('M-46,0 C-44,-38 20,-46 44,-18 C60,10 30,40 -8,36 C-34,34 -48,20 -46,0Z', '#b98a55') + dot(-14, -8, 4) + dot(16, 10, 4) + dot(18, -18, 3)
def onion(): return path('M0,-52 C8,-28 46,-22 44,10 C42,40 -42,40 -44,10 C-46,-22 -8,-28 0,-52Z', '#b65a86') + path('M0,-44 C-16,-10 -16,20 -6,32') + path('M0,-44 C16,-10 16,20 6,32')
def lemon(): return path('M-52,0 C-40,-10 -30,-32 0,-32 C30,-32 40,-10 52,0 C40,10 30,32 0,32 C-30,32 -40,10 -52,0Z', '#f5dc3c')
def peanut(): return path('M-44,0 C-44,-28 -12,-26 0,-14 C12,-28 46,-26 46,0 C46,28 12,28 0,14 C-12,26 -44,28 -44,0Z', '#d6a868') + ''.join(dot(x, y, 2.5) for x, y in ((-26, -4), (-20, 10), (22, -6), (30, 8)))
def plate(w=130, f=STEEL): return el(0, 0, w, w * .34, f) + el(0, -3, w * .78, w * .24, '#e6e9ef')
def katori(s=1): return at(0, 0, path('M-44,0 Q-40,-46 0,-46 Q40,-46 44,0 Q0,14 -44,0Z', '#aeb6c4') + thin(-16, -46, 16, -46, INK, 6), s)   # upside down
def label(x, y, s, pic='', w=150): return rect(x - w / 2, y - 60, w, 110, '#fffdf8', 6) + (at(x, y - 16, pic, .38) + big(x, y + 40, s, 25) if pic else big(x, y + 10, s, 28))
# animals
def beast(f, belly=None, kind='cow'):
    b = ''.join(rect(x, 30, 20, 76, f, 6) for x in (-76, -46, 40, 68)) + tube('M92,-20 Q120,10 112,58', 5, f)
    if kind == 'cow': b += el(28, 42, 24, 16, '#f2b6b0')
    b += el(4, 0, 100, 50, f)
    if kind == 'cow': b += path('M-62,-34 Q-36,-72 -8,-48', f) + path('M-90,10 Q-70,50 -50,34', f)
    if kind == 'tiger': b += ''.join(path(f'M{x},-{h} Q{x+10},-16 {x-2},6', 'none', 7) for x, h in ((-44, 42), (-12, 48), (20, 48), (52, 42)))
    if kind == 'deer': b += ''.join(dot(x, y, 5, '#fff3d8') for x, y in ((-40, -18), (-10, -26), (20, -20), (50, -14), (0, -4), (34, 2), (-26, 2)))
    hx, hy = (-112, -34) if kind != 'deer' else (-108, -66)
    b += path(f'M-84,-34 L{hx+4},{hy-12} L{hx+14},{hy+26} L-70,26Z', f)
    if kind == 'cow': b += path(f'M{hx+2},{hy-22} q-6,-34 16,-40', 'none', 7) + el(hx + 32, hy - 14, 20, 9, f, -14)
    if kind == 'deer': b += el(hx + 22, hy - 24, 20, 9, f, -50)
    if kind == 'tiger': b += circ(hx + 14, hy - 26, 12, f)
    b += el(hx - 2, hy, 30, 23, f, -18) + el(hx - 24, hy + 8, 14, 12, '#3a2c2a' if kind != 'tiger' else '#fff3e0') + dot(hx - 2, hy - 7, 4)
    return b
def cow(): return beast('#c98b57')
def hen():
    return thin(-8, 50, -8, 84, '#e0922e', 6) + thin(18, 50, 18, 84, '#e0922e', 6) + thin(-8, 84, -24, 84, '#e0922e', 6) + thin(18, 84, 2, 84, '#e0922e', 6) + path('M56,-6 L96,-50 L84,16Z', '#8a4b2a') + path('M-52,-40 C-40,10 -50,56 10,56 C60,54 74,10 58,-10 C30,0 0,-6 -18,-46Z', '#a65d35') + circ(-36, -48, 24, '#a65d35') + path('M-50,-68 q4,-18 12,-4 q8,-18 14,0 q12,-10 8,10', RED) + poly([(-58, -50), (-82, -42), (-58, -36)], '#f0b02e') + path('M-54,-34 q-8,16 4,18', RED) + dot(-42, -52, 4) + path('M0,8 Q30,40 50,10Z', '#8a4b2a')
def crow(): return thin(4, 30, 4, 62, INK, 5) + thin(22, 28, 22, 62, INK, 5) + path('M-30,-20 C-20,30 20,44 84,30 L60,6 C30,-10 10,-30 -4,-40Z', '#3c4058') + circ(-20, -36, 22, '#6f7388') + poly([(-38, -42), (-72, -30), (-38, -26)], '#22243a') + dot(-26, -40, 4, '#fff') + dot(-26, -40, 2)
def bee(tongue=False, bag=False, pollen=False, wings=True):   # from the side, facing left; six legs and both wings start at the thorax
    b = ''.join(path(f'M{x},20 l{a},18 l{c},20', 'none', 4) for x, a, c in ((-26, -12, -4), (-14, -4, 2), (-2, 10, 6)))
    if tongue: b += tube('M-62,12 Q-80,24 -84,50', 4, '#b5622d')
    b += el(50, 8, 50, 28, '#f2b134', 10)
    b += ''.join(path(f'M{x},{-y} Q{x+10},8 {x-2},{z}', 'none', 9) for x, y, z in ((34, 18, 32), (56, 16, 36), (78, 8, 32)))
    if bag: b = ''.join(path(f'M{x},20 l{a},18 l{c},20', 'none', 4) for x, a, c in ((-26, -12, -4), (-14, -4, 2), (-2, 10, 6))) + el(50, 8, 50, 28, '#fbe7b5', 10) + el(28, 6, 20, 15, GOLD)
    b += el(-14, 2, 26, 24, '#8a5a2b') + el(-46, 4, 20, 19, '#5b3b22') + dot(-52, 0, 6, '#fff') + dot(-53, 0, 3) + path('M-54,-12 q-10,-14 -26,-14', 'none', 4)
    if wings: b += f'<g opacity=".85">' + el(18, -38, 40, 15, '#e3f3fb', -35) + el(-2, -42, 36, 15, '#f2fafe', -62) + '</g>'
    if pollen: b += ''.join(dot(x, y, 4.5, '#f7c600') + f'<circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="#9a7400" stroke-width="1.2"/>' for x, y in ((-20, -10), (-8, 4), (-24, 8), (-10, 18), (4, -4), (-16, -18), (-28, -4), (22, 26), (40, 32)))
    return b
def flower(col='#ef7fae'): return thin(0, 30, 0, 130, '#4d8f3c', 9) + ''.join(el(40 * math.cos(a), 40 * math.sin(a), 30, 20, col, math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)]) + circ(0, 0, 20, '#f7c83a')
def cutflower():   # cut in half: cup of petals, nectar at the bottom, pollen stalks
    b = thin(0, 120, 0, 230, '#4d8f3c', 16) + path('M-36,120 C-60,40 -110,-20 -170,-60 C-150,20 -90,120 -20,140 L20,140 C90,120 150,20 170,-60 C110,-20 60,40 36,120Z', '#f19ac0')
    b += path('M-36,120 C-50,76 -70,40 -94,10 L94,10 C70,40 50,76 36,120 Q0,136 -36,120Z', '#ffe3ee', 2)
    b += path('M-41,104 Q0,96 41,104 L36,120 Q0,136 -36,120Z', GOLD)
    return b + ''.join(path(f'M{x},100 Q{x*1.5},50 {x*2},0', 'none', 4) + el(x * 2, -4, 11, 7, '#f7c600') for x in (-18, 24))
def tree(mangoes=True):
    b = path('M-22,150 L-16,20 L16,20 L22,150Z', '#8a5a34') + path('M-130,20 C-170,-40 -120,-100 -70,-100 C-50,-150 50,-150 70,-100 C130,-100 170,-40 130,20 C80,50 -80,50 -130,20Z', '#5a9e48')
    return b + (''.join(thin(x, y - 30, x, y - 12, INK, 3) + el(x, y, 12, 16, '#f6a43a') for x, y in ((-90, 10), (-40, -30), (20, 0), (70, -40), (100, 14), (-10, 30))) if mangoes else '')
# people
def kid(shirt='#f08a35', girl=True, la=(-70, 110), ra=(70, 110), shut=False, look=0, h=170):   # head at 0,0; arms end at la, ra
    b = (''.join(tube(f'M{s*36},10 Q{s*58},40 {s*52},84', 14, HAIR) for s in (-1, 1)) if girl else '')
    b += rect(-10, 40, 20, 30, SKIN, 4) + path(f'M-46,70 Q0,50 46,70 L54,{h} L-54,{h}Z', shirt) + circ(0, 0, 46, SKIN) + path('M-46,2 C-50,-62 50,-62 46,2 C30,-22 -10,-30 -46,2Z', HAIR)
    for s in (-1, 1):
        x = s * 17 + look
        b += path(f'M{x-8},4 q8,7 16,0', 'none', 4) if shut else dot(x, 4, 5)
    b += path(f'M{look-10},22 q10,9 20,0', 'none', 4)
    for (x, y), s in ((la, -1), (ra, 1)): b += tube(f'M{s*40},84 Q{s*40+(x-s*40)*.35},{84+(y-84)*.75} {x},{y}', 18, SKIN) + circ(x, y, 13, SKIN)
    return b
def granny(**k): return kid('#7a9e6a', False, **k).replace(HAIR, '#c4c6cc')
def hand(f='#7b5aa6'): return tube('M130,10 L60,4', 30, f) + tube('M62,4 L20,0', 20, SKIN) + circ(6, 0, 17, SKIN)   # comes in from the right, holds at 0,0
def fan(x, y=0): return thin(x, y, x, y + 54, INK, 8) + el(x - 110, y + 70, 92, 11, '#f7f7fa') + el(x + 110, y + 70, 92, 11, '#f7f7fa') + el(x, y + 68, 32, 19, '#3aa59a')
def air(x, y): return path(f'M{x},{y} q14,18 0,36 q-14,18 0,36 q14,18 0,36', 'none', 4, '#8aa4bd')
def dropp(x, y, rx=26): return el(x, y, rx, rx * .36, WATER)
def tools():
    return [at(0, 0, rect(-7, -60, 14, 120, RED, 5)), at(0, 0, thin(0, -46, 0, 46, '#8aa4bd', 6) + el(0, -52, 9, 14, '#fff') + el(0, 52, 9, 14, '#fff')),
            at(0, 0, rect(-6, -62, 12, 74, '#3f6fb5', 5) + rect(-9, 10, 18, 16, STEEL, 2) + path('M-9,26 Q-14,48 0,62 Q14,48 9,26Z', '#8a5a34')), at(0, 0, rect(-5, -62, 10, 78, STEEL, 4) + el(0, 36, 18, 27, STEEL)), at(0, 0, path('M-20,-60 L20,-56 L16,60 L-22,56Z', '#f08a35'))]
def smallbowl(f=None): return el(0, 0, 50, 15, '#e6e9ef') + (el(0, 4, 38, 9, f) if f else '') + path('M-50,0 Q-44,44 0,44 Q44,44 50,0 Q0,24 -50,0Z', '#aeb6c4')
NAMES = ['straw', 'cotton bud', 'brush', 'teaspoon', 'cloth']
def hexes(cells, r=52):   # cells: (x, y, fill)
    return ''.join(poly([(round(x + r * math.sin(k * math.pi / 3), 1), round(y - r * math.cos(k * math.pi / 3), 1)) for k in range(6)], f) for x, y, f in cells)

GRASS = f'<rect class="o" x="-10" y="470" width="820" height="150" fill="#a9d27c"/>'
tuft = lambda: ''.join(path(f'M{x},20 Q{x+d},-16 {x+2*d},-44', 'none', 6, '#4d8f3c') for x, d in ((-24, -8), (-10, -2), (4, 3), (18, 8)))
save('hook', GRASS + at(658, 343, tree(), .85) + at(160, 400, cow()) + at(62, 490, tuft(), .8) + at(350, 424, crow()) + path('M258,398 q16,-12 24,2 q-6,14 -24,-2Z', '#e8c48a') + at(465, 330, kid(h=170, la=(-26, 130), ra=(26, 130))) + at(465, 460, rice(), .8) + q(658, 150, 80), '#d8eefb')

save('term.3', at(330, 300, cutflower(), 1.25) + at(470, 190, bee(False), 1.15, -8) + tube('M398,206 Q350,270 336,424', 5, '#b5622d') + big(150, 560, 'nectar', 30) + thin(195, 540, 312, 448, INK, 3) + big(640, 330, 'her tongue', 30) + thin(560, 322, 372, 290, INK, 3))

save('expl.0', sun(110, 90, 44) + big(110, 190, 'sunlight', 30) + ''.join(arr(200 + k * 30, 150 - k * 46, 320 + k * 70, 215 - k * 34, GOLD) for k in (0, 1, 2)) + path('M240,400 C250,210 470,130 660,190 C640,380 440,470 240,400Z', GREEN) + path('M130,470 Q200,440 252,398', 'none', 7) + path('M252,398 Q420,250 650,195', 'none', 3) + big(480, 318, 'sugar is', 30, '#fff') + big(480, 352, 'made here', 30, '#fff') + arr(760, 350, 650, 290, '#7f93a8') + big(710, 400, 'air', 30) + arr(70, 580, 180, 480, BLUE, 12) + big(210, 560, 'water, up from the roots', 30, INK, 'start'))
save('expl.0.0', f'<rect class="o" x="-10" y="430" width="820" height="200" fill="#b98a5a"/>' + ''.join(tube(d, 9, '#8a5a34') for d in ('M390,430 Q340,490 250,510', 'M400,430 Q400,500 390,560', 'M412,430 Q470,490 560,510')) + at(400, 250, tree(False), 1.55, 0).replace('L22,150Z', 'L22,118Z').replace('M-22,150', 'M-22,118') + thin(560, 190, 560, 226, INK, 4) + el(560, 250, 22, 30, '#f6a43a') + arr(470, 150, 540, 228) + arr(400, 190, 400, 400) + arr(385, 445, 300, 500) + arr(415, 445, 500, 500) + big(400, 130, 'leaves make sugar', 30, '#fff') + big(716, 300, 'into the', 28) + big(716, 332, 'mangoes', 28) + thin(640, 290, 588, 262, INK, 3) + big(240, 372, 'down the trunk', 28) + big(130, 560, 'to the roots', 28, '#fff'), '#d8eefb')
save('expl.1.0', thin(400, 20, 400, 580, INK, 4) + sun(200, 70, 36) + sun(600, 70, 36) + arr(200, 130, 200, 190, GOLD) + arr(600, 130, 600, 190, GOLD) + at(200, 330, leaf(), 2) + big(200, 350, 'sugar', 32, '#fff') + big(200, 560, 'a leaf makes food', 30) + at(600, 270, kid(h=230, la=(-76, 200), ra=(76, 200))) + big(600, 560, 'you only get warm', 30))
save('expl.1.1', GRASS + at(100, 430, tuft(), 1.5) + at(390, 360, beast('#c98f58', kind='deer'), .85) + at(680, 360, beast('#ef9437', kind='tiger'), .85) + arr(165, 400, 245, 400) + arr(490, 372, 575, 372) + big(100, 540, 'grass', 32) + big(390, 540, 'deer', 32) + big(675, 540, 'tiger', 32) + arr(290, 84, 350, 84) + big(370, 94, 'is eaten by', 30, INK, 'start'), '#e6f3fb')
P = [(rice, 'rice', 'a seed'), (mango, 'mango', 'a fruit'), (leaf, 'palak', 'a leaf'), (carrot, 'carrot', 'a root'), (cane, 'sugarcane', 'a stem'), (bflower, 'banana flower', 'a flower')]
save('expl.2', ''.join(at(140 + k % 3 * 260, (92 if k == 2 else 110) + k // 3 * 290, f(), 1.05 if k == 2 else 1.25) + big(140 + k % 3 * 260, 226 + k // 3 * 290, n, 30) + big(140 + k % 3 * 260, 260 + k // 3 * 290, s, 28, '#2f7a34') for k, (f, n, s) in enumerate(P)))
save('expl.2.0', at(110, 190, rice(), 1.3) + big(110, 280, 'rice', 30) + at(110, 410, bowl('#f3ecd8', True), 1.3) + big(110, 500, 'urad dal', 30) + arr(200, 200, 285, 270) + arr(200, 400, 285, 330) + at(380, 300, bowl('#fbf4e2'), 1.5) + big(380, 410, 'batter', 30) + arr(480, 300, 550, 300) + el(665, 300, 112, 36, '#4a4f66') + el(665, 292, 90, 25, '#e9b765') + path('M610,292 q50,-16 104,2', 'none', 3, '#a86b2b') + big(665, 410, 'dosa', 30) + big(400, 80, 'grind, then cook', 34))
save('expl.3.0', at(400, 300, glass(), 1.6) + big(400, 430, 'milk', 34) + arr(325, 250, 220, 180) + arr(475, 250, 580, 180) + arr(400, 450, 400, 486) + at(140, 150, curd(), 1.35) + big(140, 246, 'curd', 32) + at(660, 140, ghee(), 1.3) + big(660, 240, 'ghee', 32) + at(330, 535, paneer(), 1) + at(400, 535, paneer(), 1) + big(520, 550, 'paneer', 32))
save('expl.4', GRASS + sun(110, 110, 46) + big(110, 230, 'the Sun', 30) + arr(130, 260, 130, 380, GOLD) + at(130, 460, tuft(), 1.5) + big(130, 550, 'grass', 30) + arr(185, 430, 245, 430) + at(400, 380, cow()) + big(400, 550, 'cow', 30) + arr(525, 380, 620, 380) + at(690, 380, glass(), 1.2) + big(690, 550, 'milk', 30), '#e6f3fb')
save('expl.4.0', table(470) + ''.join(el(x, y, 10, 6, '#d9a441', r) for x, y, r in ((90, 400, 20), (120, 420, -30), (150, 398, 10), (110, 440, 50), (150, 436, 0), (180, 420, 30))) + big(130, 540, 'grain', 30) + at(130, 220, ''.join(path(f'M{x},0 l{d},22 l{d},10', 'none', 4) + path(f'M{x},-8 l{d},-20 l{d},8', 'none', 4) for x, d in ((-6, -6), (4, 2), (14, 9))) + el(40, 0, 36, 15, '#7bbf4e') + el(4, 0, 18, 14, '#7bbf4e') + el(-24, 0, 13, 12, '#7bbf4e') + dot(-28, -3, 3) + path('M-30,-10 q-10,-16 -24,-14', 'none', 3)) + big(130, 310, 'insect', 30) + arr(220, 240, 300, 300) + arr(220, 420, 300, 380) + at(420, 340, hen(), 1.45) + big(430, 540, 'hen', 30) + arr(560, 360, 630, 360) + at(700, 360, egg(), 1.5) + big(700, 540, 'egg', 30))
save('expl.5', ''.join(at(x, y, plate(150)) + big(x, y + 100, s, 30) for x, y, s in ((200, 180, 'from plants'), (600, 180, 'from animals'), (200, 450, 'both'), (600, 450, 'neither'))) + at(200, 140, rice()) + at(600, 140, egg()) + at(200, 410, bowl('#fffef8', True)) + path('M166,362 Q200,340 232,364 Q222,384 200,376 Q180,386 166,362Z', '#dff0fa') + at(206, 360, leaf(), .2, 60) + at(545, 420, salt(), .9) + at(655, 405, mushroom(), .95) + big(104, 112, 'rice', 26) + big(530, 112, 'egg', 26) + big(84, 376, 'curd rice', 26) + big(500, 350, 'salt', 26) + big(655, 336, 'mushroom', 26))
save('expl.6.0', at(300, 320, cutflower(), 1.25) + at(560, 210, bee(False), 1.4, -6) + tube('M474,226 Q330,270 304,440', 6, '#b5622d') + big(110, 570, 'nectar', 30) + thin(165, 552, 278, 468, INK, 3) + big(620, 390, 'her long tongue', 30) + thin(505, 378, 372, 322, INK, 3))
save('expl.6.1', at(370, 290, bee(bag=True), 3) + big(560, 520, 'bag of nectar', 32) + thin(540, 486, 458, 330, INK, 3) + big(110, 420, 'head', 30) + thin(130, 388, 200, 330, INK, 3), '#dff1fb')
cells = [(90 * c + (45 if r % 2 else 0) + 5, 250 + 78 * r, '#f7cf63' if (c + r) % 3 else '#fbe7a8') for r in range(5) for c in range(10)]
def topair(x, y): return ''.join(path(f'M{x-40+d},{y-d*.3} q40,-26 80,0', 'none', 5, '#5f88ab') for d in (0, 14))
save('expl.6.2', hexes(cells) + ''.join(at(x, y, bee(), 1.25) + topair(x - 40, y - 100) + topair(x + 90, y - 84) for x, y in ((170, 270), (440, 390), (650, 250))) + big(400, 70, 'beating their wings makes moving air', 32))
def room(x, n, f, name):
    pts = [(-95, -150), (95, -150), (95, 130), (-95, 130)]
    lev = -110 if n > 10 else -10
    b = at(x, 330, rect(-100, lev, 200, 140 - lev, f, 4) + path('M-100,-150 L-100,140 L100,140 L100,-150', 'none', 9, '#b9822a'))
    k = [(-70 + 35 * (i % 5), 120 - 32 * (i // 5)) for i in range(60)]
    sugar = [0, 2, 4, 6, 8, 11, 13, 15, 17, 19] if n <= 10 else [0, 3, 6, 9, 12, 15, 18, 21, 24, 27]
    left = [i for i in range(60) if i not in sugar][:n]
    return b + ''.join(dot(x + k[i][0], 330 + k[i][1] + (0), 10, '#e0711c') for i in sugar) + ''.join(dot(x + k[i][0], 330 + k[i][1], 10, '#2f86d6') for i in left) + big(x, 530, name, 32)
save('expl.6.3', room(200, 25, '#fff3bf', 'nectar, thin') + room(600, 6, '#f3b73a', 'honey, thick') + arr(330, 330, 470, 330) + big(400, 290, 'days of', 28) + big(400, 375, 'fanning', 28) + dot(200, 80, 12, '#2f86d6') + big(224, 90, 'water', 30, INK, 'start') + dot(480, 80, 12, '#e0711c') + big(504, 90, 'sugar', 30, INK, 'start'))
hanky = lambda: path('M-44,-50 L44,-50 L44,50 Q20,40 0,50 Q-20,58 -44,48Z', '#8ec5ea') + rect(-38, -60, 12, 20, '#c99a5a', 3) + rect(26, -60, 12, 20, '#c99a5a', 3)
save('expl.7', ''.join(rect(20 + 258 * k, 90, 242, 440, '#fffdf8', 14) + big(141 + 258 * k, 60, s, 30) for k, s in enumerate(('1. guess', '2. test', '3. look'))) + at(141, 340, kid(h=180, la=(-50, 160), ra=(22, 48)), .95) + q(215, 190, 70) + at(400, 92, fan(0), .55) + thin(290, 290, 510, 290, INK, 4) + at(345, 350, hanky()) + at(455, 350, hanky()) + rect(398, 210, 8, 260, '#a98a63', 3) + air(345, 165) + big(345, 450, 'fan', 26) + big(458, 450, 'no fan', 26) + at(657, 220, kid(h=150, la=(-50, 130), ra=(50, 130), look=0), .9) + thin(560, 400, 754, 400, INK, 4) + at(610, 456, hanky(), .85) + at(704, 456, hanky(), .85))
save('expl.8.0', f'<rect class="o" x="-10" y="500" width="820" height="110" fill="#a9d27c"/>' + at(120, 330, flower('#f7d34a'), 1.25) + at(440, 330, flower('#f7d34a'), 1.25) + path('M200,230 Q290,130 385,240', 'none', 5) .replace('class="o"', 'class="o" stroke-dasharray="12 12"') + at(295, 130, bee(pollen=True), 1.05, 0, True) + big(130, 560, 'first flower', 28) + big(450, 560, 'second flower', 28) + arr(545, 440, 605, 440) + path('M692,396 q-4,-30 18,-36', 'none', 10, '#4d8f3c') + el(660, 448, 34, 50, '#ef8b2c') + el(738, 448, 34, 50, '#ef8b2c') + el(699, 448, 36, 54, '#f59a3a') + big(700, 560, 'a pumpkin', 28) + ''.join(dot(x, y, 5, '#e0711c') for x, y in ((110, 322), (130, 318), (122, 340), (430, 320), (448, 336))) + big(470, 120, 'pollen on her body', 28, INK, 'start') + thin(462, 112, 352, 126, INK, 3), '#e6f3fb')
def palm(): return tube('M0,300 Q14,150 0,0', 26, '#9a7148') + ''.join(path(f'M0,0 Q{x*.5},{y-50} {x},{y} Q{x*.5},{y-12} 0,0Z', '#4f9a45') for x, y in ((-130, 10), (130, 10), (-110, -60), (110, -60), (-90, 70), (90, 70)))
save('expl.10', GRASS + thin(400, 40, 400, 470, '#8aa4bd', 3) + ''.join(at(200 + d, 330, rect(-15, -130, 30, 290, '#b9c95a', 5) + ''.join(thin(-15, y, 15, y) for y in (-70, -10, 50, 110)) + path('M0,-130 Q-50,-190 -90,-150 Q-40,-170 0,-130Z', GREEN) + path('M0,-130 Q50,-200 90,-150 Q40,-176 0,-130Z', GREEN) + path('M0,-130 Q-10,-190 10,-230 Q20,-180 0,-130Z', GREEN)) for d in (-70, 0, 70)) + big(200, 550, 'sugarcane: sweet stems', 30) + at(570, 180, palm()) + thin(590, 196, 612, 216, INK, 5) + at(618, 244, path('M-20,-30 L20,-30 L26,0 Q24,34 0,34 Q-24,34 -26,0Z', '#b5622d')) + big(706, 330, 'pot for', 28) + big(706, 362, 'neera', 28) + thin(690, 300, 648, 262, INK, 3) + big(600, 550, 'palm tree', 30), '#e6f3fb')

# the sugar water test
def spoon(): return el(0, 0, 32, 18, STEEL) + rect(28, -6, 110, 12, STEEL, 5)
def cup(): return path('M-70,-50 L70,-50 L58,70 L-58,70Z', STEEL) + el(0, -50, 70, 17, WATER)
save('setup.e1.0', table() + at(400, 400, cup(), 1.3) + at(95, 250, spoon(), .9) + el(95, 244, 22, 9, WATER) + big(160, 200, '4 teaspoons of water', 30) + arr(250, 260, 335, 310, BLUE) + at(600, 250, spoon(), .9) + path('M576,246 q24,-34 48,0Z', '#fff') + big(630, 200, '1 teaspoon of sugar', 30) + arr(560, 270, 470, 310))
def pair(y=440, qs=False, dw=True, kat=True, w=140): return at(200, y, plate(w)) + at(600, y, plate(w)) + (dropp(200, y - 6) if dw else '') + (at(600, y - 4, katori(1.25)) if kat else '') + (q(200, y - 134) + q(600, y - 134) if qs else '')
save('setup.e1.1', table() + pair(490, True) + big(200, 575, 'open', 30) + big(600, 575, 'covered', 30) + at(400, 180, kid(la=(-60, 190), ra=(26, 52), h=240)))
save('setup.e1.2', fan(400) + ''.join(air(x, 120) for x in (200, 320, 480, 600)) + table(390) + pair(450) + big(200, 540, 'open drop', 30) + big(600, 540, 'covered drop', 30))
save('setup.e1.3', rect(560, 60, 180, 170, '#3d4a7d', 6) + circ(680, 120, 26, '#fdf3c8') + thin(650, 60, 650, 230, INK, 4) + table() + at(400, 180, kid(la=(-34, 175), ra=(34, 175), h=240, look=-4)).replace('XX', '') + at(200, 490, plate(140)) + el(200, 484, 60, 20, '#cfd5df') + q(200, 505, 50) + at(600, 490, plate(140)) + at(600, 486, katori(1.25)) + big(400, 560, 'look, don\'t touch', 30), '#f7e6c8')
def tilt(x, lab): return at(x, 340, plate(130), 1, -24) + big(x, 350, '?', 50, RED) + big(x, 500, lab, 30) + arr(x + 150, 350, x + 150, 250)
save('setup.e1.4', tilt(190, 'open drop') + tilt(550, 'covered drop') + at(308, 288, hand(), .8, 10) + at(668, 288, hand(), .8, 10) + big(400, 90, 'lift one side slowly', 34))
save('setup.e1.5', table() + at(190, 220, kid(h=210, la=(-60, 190), ra=(64, 190))) + at(610, 220, granny(h=210, la=(-64, 190), ra=(60, 190))) + at(290, 490, plate(95)) + at(510, 490, plate(95)) + rect(240, 50, 190, 90, '#fff', 30) + big(335, 108, 'Why?', 40, RED) + poly([(262, 134), (236, 172), (296, 138)], '#fff'))
save('flow.e1', fan(400) + ''.join(air(x, 120) for x in (230, 400, 570)) + table(390) + pair(470, True))

# sorting lunch
LC = [rice, dal, banana, coconut, leaf, curd, egg, salt]
def labels(y=84): return label(200, y, 'Leaf plate', leaf(), 170) + label(600, y, 'Cow plate', at(0, -14, cow(), .74), 170)
save('setup.a1.0', labels() + at(200, 210, plate(130)) + at(600, 210, plate(130)) + ''.join(at(90 + 130 * (k % 6 if k < 6 else 0), 390, f(), .8) for k, f in enumerate(LC[:6])) + at(90, 510, egg(), .8) + at(220, 510, salt(), .8) + at(600, 510, bowl('#e6e9ef'), .9) + big(600, 580, 'empty katori', 26) + big(160, 580, 'small bits of food', 26), '#f3dfb8')
save('setup.a1.1', labels() + at(200, 250, plate(140)) + at(600, 250, plate(140)) + at(390, 440, banana(), 1.3) + at(450, 450, hand(), 1.1) + dashed([(340, 390), (230, 300)], RED, 6) + dashed([(440, 390), (560, 300)], RED, 6) + q(400, 340, 70), '#f3dfb8')
save('setup.a1.2', table() + at(400, 170, kid(la=(-60, 200), ra=(150, 220), h=250)) + at(590, 480, plate(150)) + big(545, 480, '1', 36) + big(590, 480, '2', 36) + big(635, 480, '3', 36) + at(190, 480, plate(150)) + q(190, 500, 50))
save('flow.a1', labels(90) + at(200, 250, plate(140)) + at(600, 250, plate(140)) + q(200, 268, 56) + q(600, 268, 56) + ''.join(at(100 + 120 * k, 460, f(), .9) for k, f in enumerate((rice, banana, curd, leaf, egg, salt))), '#f3dfb8')
# feely bag
def bag(): return path('M-90,-70 Q-130,90 -80,110 L80,110 Q130,90 90,-70 Q0,-40 -90,-70Z', '#7fb0dc') + el(0, -70, 90, 20, '#4f7fae') + path('M-60,-20 Q-70,40 -56,80') + path('M50,-20 Q64,40 50,84')
save('setup.a2.0', table(470) + at(290, 190, kid(shut=True, la=(-60, 190), ra=(190, 190), h=300)) + at(510, 440, bag(), 1.25) .replace('XX', '') + big(400, 60, 'eyes closed', 32))
save('setup.a2.1', table(470) + at(250, 420, bag(), 1.3) + at(470, 230, lemon(), 1.3) + at(545, 235, hand(), 1.2) + arr(300, 300, 400, 250) + big(560, 360, 'plant or animal?', 34, RED))
save('setup.a2.2', rect(40, 40, 720, 330, '#c9553f', 14) + thin(400, 40, 400, 370, '#fff', 6) + big(220, 90, 'from plants', 32, '#fff') + big(580, 90, 'from animals', 32, '#fff') + q(220, 240, 70, '#fff') + q(580, 240, 70, '#fff') + ''.join(at(75 + 108 * k, 480, f(), .8) for k, f in enumerate((potato, onion, lemon, banana, peanut, coconut, egg))), '#f3dfb8')
save('flow.a2', table(470) + at(400, 380, bag(), 1.8) + q(400, 430, 110, '#fff'))
# ants
def antpaper(qs=False):
    b = poly([(210, 400), (740, 400), (790, 570), (150, 570)], '#fffdf8')
    return b
save('setup.a3.1', poly([(330, 400), (740, 400), (780, 560), (290, 560)], '#fffdf8') + ''.join(big(x, 540, s, 24) for x, s in ((350, 'sugar'), (458, 'chapati'), (576, 'egg white'), (700, 'rice'))) + ''.join(dot(x + 380 - 30, 460 + y, 5, '#fff') + f'<circle cx="{x+350}" cy="{460+y}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' for x, y in ((-10, 0), (4, 8), (10, -6))) + path('M440,452 l22,-10 l16,16 l-18,16 l-20,-6Z', '#d9a55a') + el(576, 460, 17, 11, '#fff') + el(700, 460, 14, 5, '#fff', -15) + at(150, 250, kid(la=(-40, 190), ra=(60, 190), h=260, look=8)) + circ(600, 170, 90, '#fff') + thin(600, 170, 600, 104, INK, 6) + thin(600, 170, 632, 112, RED, 6) + f'<path d="M600,170 L600,90 A80,80 0 0 1 640,101Z" fill="{GOLD}" opacity=".6"/>' + big(600, 310, '5 minutes', 32), '#ecd9b4')
save('setup.a3.2', rect(60, 170, 680, 260, '#fffdf8', 6) + ''.join(circ(150 + 167 * k, 280, 58, '#f4ead2') + q(150 + 167 * k, 302, 60) + big(150 + 167 * k, 390, s, 28) for k, s in enumerate(('sugar', 'chapati', 'egg white', 'rice'))) + big(400, 110, 'after half an hour', 34), '#ecd9b4')
# food week
def sheet(x=90, y=60, w=620, h=400):
    b = rect(x, y, w, h, '#fffdf8', 4)
    b += ''.join(dashed([(x + w / 4 * k, y), (x + w / 4 * k, y + h)], '#8aa4bd', 3) for k in (1, 2, 3)) + dashed([(x, y + h / 2), (x + w, y + h / 2)], '#8aa4bd', 3)
    return b + ''.join(big(x + 24 + w / 4 * (k % 4), y + 38 + h / 2 * (k // 4), str(k + 1), 32) for k in range(7))
def crayon(f): return rect(-70, -13, 120, 26, f, 4) + poly([(50, -13), (82, 0), (50, 13)], f)
save('setup.p1.1', rect(120, 60, 380, 440, '#fffdf8', 6) + big(190, 110, 'day 2', 34) + at(310, 250, plate(130)) + at(270, 220, rice(), .7) + at(360, 222, curd(), .6) + big(190, 390, 'rice', 32, INK, 'start') + big(190, 450, 'curd', 32, INK, 'start') + circ(330, 380, 13, 'none') + circ(330, 440, 13, 'none') + big(395, 420, '?', 50, RED) + at(640, 250, crayon('#3f9a3c'), 1, 20) + at(640, 350, crayon(RED), 1, 20), '#f3dfb8')
last = circ(590, 320, 15, '#3f9a3c') + thin(620, 334, 685, 334, INK, 4) + circ(590, 400, 15, RED) + thin(620, 414, 685, 414, INK, 4)
save('setup.p1.2', sheet() + last + big(400, 530, 'How many green? How many red?', 34), '#f3dfb8')
save('flow.p1', sheet() + at(270, 530, crayon('#3f9a3c')) + at(520, 530, crayon(RED)), '#f3dfb8')
# be a bee
def five(y=150): return ''.join(at(100 + 150 * k, y, t) + big(100 + 150 * k, y + 104, n, 25) for k, (t, n) in enumerate(zip(tools(), NAMES)))
bowls = lambda y, n=5: ''.join(at(100 + 150 * k, y, smallbowl()) for k in range(n))
GL = glass(WATER)
save('setup.c1.0', table(300) + five(130) + at(400, 390, GL, 1.2) + big(560, 400, 'sugar water', 28) + bowls(510))
save('setup.c1.1', table(400) + at(190, 400, GL, 1.9) + at(600, 440, smallbowl(), 1.7) + at(590, 300, tools()[2], 1.5) + at(600, 240, hand(), 1.1) + el(590, 412, 6, 9, WATER) + path('M220,240 Q380,110 540,220', 'none', 7, RED) + poly([(556, 234), (524, 226), (546, 202)], RED) + big(330, 90, '10 dips', 44))
save('setup.c1.2', table(300) + ''.join(q(100 + 150 * k, 190, 60) for k in range(5)) + bowls(270) + ''.join(at(100 + 150 * k, 440, t) + big(100 + 150 * k, 550, n, 25) for k, (t, n) in enumerate(zip(tools(), NAMES))))
save('setup.c1.3', at(250, 360, flower('#f6a6c6'), 2) + at(470, 290, bee(), 2, -8) + q(330, 190, 90), '#e6f3fb')
save('flow.c1', table(330) + five(150) + at(300, 460, GL, 1.5) + at(520, 470, smallbowl(), 1.5) + arr(370, 450, 430, 460) + q(400, 420, 50))
# games
def card(x, y, r=0, f='#6f9bd1'): return at(x, y, rect(-45, -62, 90, 124, '#fffdf8', 8) + rect(-35, -52, 70, 104, f, 5), 1, r)
save('setup.g1.2', rect(60, 70, 330, 380, '#fffdf8', 6) + big(225, 120, 'marks', 32) + big(90, 210, 'Asha', 30, INK, 'start') + big(90, 340, 'Ravi', 30, INK, 'start') + ''.join(thin(200 + 24 * k, 180, 196 + 24 * k, 216, RED, 6) for k in range(6)) + ''.join(thin(200 + 24 * k, 310, 196 + 24 * k, 346, RED, 6) for k in range(5)) + ''.join(at(520 + 62 * k, 330, rect(-45, -62, 90, 124, '#fffdf8', 8) + big(0, 12, str(k + 1), 40), 1, 0) for k in range(4)) + big(600, 210, 'count the cards', 30) + at(620, 405, hand(), 1.1, 80).replace('XX', ''), '#e8c890')
save('setup.g2.2', ''.join(rect(x - 100, 170, 90, 130, '#fffdf8', 8) + rect(x + 6, 170, 90, 130, '#fffdf8', 8) + big(x, 370, n, 44, RED) for x, n in ((150, '1'), (400, '2'), (650, '3'))) + ''.join(at(x, 236, f(), s) for x, f, s in ((95, egg, .7), (200, hen, .4), (345, mango, .6), (452, tree, .25), (595, curd, 0), (600, glass, .6), (704, cow, .32))) + big(400, 90, 'How many pairs?', 36) , '#e8c890')
# worksheet: how honey is made
jar = rect(-44, -46, 88, 104, GOLD, 14) + rect(-46, -70, 92, 26, '#8a5a34', 5)
comb = hexes([(-44, -40, '#f7cf63'), (44, -40, '#fbe7a8'), (0, 36, '#f7cf63'), (-88, 36, '#fbe7a8'), (88, 36, '#f7cf63')], 50)
save('ws.ws-core.9', ''.join(rect(12 + 200 * k, 130, 168, 220, '#fffdf8', 10) + big(96 + 200 * k, 110, str(k + 1), 36) + thin(24 + 200 * k, 440, 168 + 200 * k, 440, INK, 4) for k in range(4)) + ''.join(arr(181 + 200 * k, 240, 211 + 200 * k, 240, RED, 6) for k in range(3)) + at(96, 210, flower()) + at(296, 240, bee(), .75) + at(496, 240, comb, .55) + at(696, 245, jar))
