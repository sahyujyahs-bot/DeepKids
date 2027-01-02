"""Single pictures put right on 2 January 2027, in lessons whose own rw_ script never drew them.
python3 app/build/drawings_py/rw_mixed_2jan.py <out dir>   writes <out dir>/<lesson>/<key>.svg, and the game cards in <out dir>/cards."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, el, g, poly, wrap
from l45_h4 import dashed, path, rect, thin
from l5_two_strands import big

out = {}
CREAM, WOOD, PAPER, STEEL, RED, BLUE = '#fff6e0', '#dcc096', '#fffdf3', '#c9ced8', '#d9483b', '#4aa3df'
SK, HAIR = ('#b97a50', '#8d5a3a'), '#2a2024'
def put(k, b, bg=CREAM): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def plain(s): return s.replace('class="o" ', '')
def limb(pts, col, w=30):
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    return path(d, w=w + 7) + path(d, w=w, col=col)

# ===== germination L5
b = path('M500,330 C560,330 600,290 592,190', w=30) + path('M500,330 C560,330 600,290 592,190', w=22, col='#9ccc65')
b += path('M592,196 C540,170 540,110 566,84 C598,110 606,150 592,196Z', '#5fae4a') + path('M592,196 C640,176 650,120 628,88 C596,112 584,150 592,196Z', '#6fbf58')
b += path('M352,320 C356,400 384,450 372,548', w=34) + path('M352,320 C356,400 384,450 372,548', w=26, col='#fffdf5')
b += ''.join(path(d, w=13) + path(d, w=6, col='#fffdf5') for d in ('M372,430 q40,8 62,44', 'M370,470 q-38,8 -60,42'))
b += path('M190,240 C190,140 300,120 356,162 C420,120 540,140 540,246 C540,330 450,360 384,326 Q352,300 322,328 C250,362 190,330 190,240Z', '#a83232') + path('M226,226 C230,186 262,170 296,168', w=9, col='#dc8f86')
put('sci.seeds-and-life-cycles.seeds-and-germination.L5/term.4', b + big(400, 56, 'The root nearly always comes out first', 34) + thin(606, 262, 640, 300) + big(660, 334, 'plumule:', 28) + big(660, 368, 'the first shoot', 28) + thin(392, 500, 470, 500) + big(480, 496, 'radicle:', 28, a='start') + big(480, 530, 'the first root', 28, a='start'), '#f0e6cf')
def bar(x, part, h=300, y=210): return rect(x, y, 130, h, '#ead098', 0) + plain(rect(x + 2, y + h * (1 - part), 126, h * part - 2, '#7fb5dd', 0)) + thin(x, y + h * (1 - part), x + 130, y + h * (1 - part), INK, 4)
b = big(210, 60, 'dry seed', 32) + big(560, 60, 'sprout', 32) + el(210, 140, 46, 34, '#6fa53a') + el(210, 156, 16, 6, '#fff') + path('M590,150 C640,160 640,190 622,202', w=24) + path('M590,150 C640,160 640,190 622,202', w=16, col='#fffdf5') + el(556, 138, 52, 38, '#8fc35a') + el(566, 160, 18, 6, '#fff')
b += bar(145, .1) + bar(495, .9) + thin(262, 495, 306, 495) + big(314, 504, 'water', 27, '#2f6fa8', 'start') + thin(612, 380, 656, 380) + big(664, 389, 'water', 27, '#2f6fa8', 'start')
put('sci.seeds-and-life-cycles.seeds-and-germination.L5/term.11', b + big(210, 548, 'about 1 part in 10', 27) + big(210, 580, 'is water', 27) + big(560, 548, 'about 9 parts in 10', 27) + big(560, 580, 'are water', 27), '#f0e6cf')
# the corner of the kitchen: a mud wall, the fire in a clay chulha, and the rolled sack cloth standing in a steel tumbler
b = rect(-10, -10, 820, 450, '#8a6242', 0) + ''.join(plain(el(x, y, r, 9, '#7c5638')) for x, y, r in ((90, 90, 60), (330, 60, 80), (620, 110, 70), (180, 220, 50), (420, 250, 60), (730, 250, 50))) + plain(el(570, 250, 210, 190, '#b67a44')) + rect(-10, 436, 820, 180, '#6e4a30', 0)
b += path('M400,500 C392,400 400,330 430,318 L712,318 C744,330 750,400 742,500Z', '#b5653a') + path('M490,500 C488,420 510,390 566,390 C622,390 646,420 644,500Z', '#2c1a14') + el(566, 318, 92, 17, '#2c1a14') + el(566, 300, 120, 26, '#6b6f78') + path('M446,300 C446,230 470,196 566,196 C662,196 686,230 686,300 Q566,336 446,300Z', '#7d828c') + el(566, 196, 92, 18, '#9aa0aa')
b += path('M566,500 C520,500 514,456 540,436 C540,452 552,452 552,436 C552,418 566,410 570,398 C574,424 604,436 604,466 C606,488 592,500 566,500Z', '#f28c28') + plain(path('M566,500 C546,498 544,474 558,462 C562,470 570,462 570,450 C584,462 588,498 566,500Z', '#ffd75a', 1, '#ffd75a')) + limb([(470, 512), (590, 486)], '#5b3a24', 16) + limb([(660, 514), (560, 490)], '#6b4528', 16)
roll = path('M176,150 L264,150 L256,420 L184,420Z', '#c9a877') + ''.join(thin(x, 156, x + (220 - x) * .12, 330, '#a98756', 3) for x in range(190, 262, 12)) + ''.join(thin(181, y, 259, y, '#a98756', 2) for y in range(170, 330, 14)) + el(220, 150, 44, 15, '#dcc096') + path('M220,150 q10,-6 16,0 q-2,9 -20,8 q-20,-4 -14,-12 q16,-10 40,-2', w=3, col='#8a6a3e') + path('M178,222 Q220,238 262,222', w=12) + path('M178,222 Q220,238 262,222', w=7, col='#8fae4e') + path('M214,232 l-16,26 M222,232 l14,28', w=6, col='#8fae4e')
b += roll + path('M140,300 L300,300 L280,506 Q220,520 160,506Z', '#cfd5df') + path('M140,300 Q220,324 300,300', w=4) + path('M166,330 L178,486', w=10, col='#f3f6fa') + path('M144,330 Q220,352 296,330', w=3, col='#8f99a8')
put('sci.seeds-and-life-cycles.seeds-and-germination.L5/story.4', b + rect(60, 540, 320, 44, PAPER, 8) + big(220, 571, '100 grains, rolled up', 27) + rect(430, 540, 270, 44, PAPER, 8) + big(565, 571, 'the cooking fire', 27))

# ===== more-senses L5
def head(x, y, skin, hair, s=1, look=0): return g(hair + circ(0, 0, 54, skin) + path('M-54,-6 C-58,-76 58,-76 54,-6 C30,-34 -22,-34 -54,-6Z', HAIR) + dot(-18 + look, 6, 6) + dot(20 + look, 6, 6) + path(f'M{look - 14},28 Q{look},38 {look + 14},28', w=4), x, y, s)
star = ' '.join(f'{(84 if i % 2 == 0 else 32) * math.sin(i * math.pi / 8):.0f},{-(84 if i % 2 == 0 else 32) * math.cos(i * math.pi / 8):.0f}' for i in range(16))
cloud = 'M-60,34 C-96,30 -92,-22 -56,-20 C-56,-66 6,-72 18,-38 C56,-58 92,-14 66,8 C88,44 36,58 18,40 C0,64 -46,60 -60,34Z'
b = rect(-10, 330, 820, 290, '#c98f56', 0)
b += path('M84,340 L84,262 Q84,206 156,200 Q228,206 232,262 L236,340Z', '#e8743b') + head(158, 130, SK[0], circ(0, -70, 22, HAIR)) + path('M560,340 L560,236 Q570,180 650,174 Q734,180 742,236 L746,340Z', '#3f9c8f') + head(650, 104, SK[1], path('M-60,0 C-66,-80 66,-80 60,0 L62,76 L-62,76Z', HAIR), 1.05, -6)
b += g(rect(-105, -90, 210, 180, '#fff', 10) + f'<polygon class="o" points="{star}" fill="#e8593b"/>', 250, 440, 1, -3) + g(rect(-105, -90, 210, 180, '#fff', 10) + path(cloud, '#4aa3df'), 490, 440, 1, 3)
b += limb([(104, 250), (70, 360), (138, 398)], '#e8743b', 30) + limb([(138, 398), (160, 405)], SK[0], 22) + limb([(160, 405), (204, 424)], SK[0], 9)
b += g(rect(-62, -76, 124, 152, '#fffdf3', 4) + ''.join(thin(-44, y, w, y, '#8f8f98', 4) for y, w in ((-46, 30), (-20, 40), (6, 4))), 690, 458, 1, 6) + limb([(722, 236), (772, 340), (742, 404)], '#3f9c8f', 30) + limb([(742, 404), (730, 424)], SK[1], 22) + limb([(742, 400), (698, 466)], '#f6c744', 6) + circ(728, 430, 14, SK[1])
put('sci.senses.more-senses.L5/intro', b, '#f3e3c4')
# what a thermal camera shows: warm is bright, cold is dark, and no stripes
warm = ('#ff7a1a', '#ffb52e', '#ffe27a', '#fffbe0')
shape = 'M-176,-30 C-150,-66 40,-72 84,-58 C96,-96 150,-108 176,-78 C196,-74 212,-56 214,-36 C206,-14 178,-8 152,-10 C140,14 130,20 128,34 L130,122 L98,122 L92,46 C80,40 70,40 60,42 L54,122 L22,122 L26,40 C-20,44 -70,42 -96,34 L-92,80 L-104,122 L-136,122 L-130,70 L-150,40 L-160,122 L-190,122 L-188,40 C-194,10 -192,-12 -176,-30Z'
b = rect(60, 40, 680, 470, '#2d3038', 40) + rect(110, 84, 520, 382, '#1a1440', 10) + '<clipPath id="scr"><rect x="114" y="88" width="512" height="374"/></clipPath><defs><filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter></defs><g clip-path="url(#scr)">'
b += f'<rect x="110" y="370" width="520" height="100" fill="#3a1d66"/>' + ''.join(f'<rect x="{x}" y="80" width="{w}" height="310" fill="#2c1a5c"/>' for x, w in ((140, 34), (236, 20), (540, 40), (600, 18))) + ''.join(f'<ellipse cx="{x}" cy="390" rx="60" ry="26" fill="#45226e"/>' for x in (150, 330, 590))
b += '<g transform="translate(360 268) scale(1.02)">' + f'<path d="M-180,-20 C-236,-30 -236,-96 -206,-120" fill="none" stroke="#b02a5c" stroke-width="18" stroke-linecap="round"/><path d="{shape}" fill="#c9305a" stroke="#c9305a" stroke-width="18" stroke-linejoin="round" filter="url(#soft)"/><path d="{shape}" fill="{warm[0]}"/><path d="M110,-76 l6,-34 l22,18Z M150,-88 l22,-20 l6,32Z" fill="{warm[0]}"/><g filter="url(#soft)"><ellipse cx="-50" cy="-10" rx="120" ry="34" fill="{warm[1]}"/><ellipse cx="60" cy="-10" rx="66" ry="36" fill="{warm[2]}"/><ellipse cx="146" cy="-52" rx="40" ry="28" fill="{warm[2]}"/><ellipse cx="150" cy="-52" rx="18" ry="12" fill="{warm[3]}"/></g></g></g>'
b += ''.join(f'<rect x="660" y="{110 + i * 42}" width="34" height="42" fill="{c}"/>' for i, c in enumerate((*warm[::-1], '#c9305a', '#5b2a80', '#1a1440'))) + big(677, 100, 'warm', 23, '#fff') + big(677, 430, 'cold', 23, '#fff') + dot(677, 472, 12, RED)
put('sci.senses.more-senses.L5/term.27', b + big(400, 566, 'A tiger at night: the warm body glows', 31), '#e9dfc8')

# ===== courtship L5: one male with a trunk of a nose, about three times as long as the nose of any female, and his harem
def cow(x, y, s=1, d=1, f='#a98a66'): return f'<g transform="translate({x} {y}) scale({s * d} {s})">' + path('M-120,26 C-150,8 -164,2 -176,-14 L-158,-12 L-166,-32 C-140,-22 -124,-6 -104,-8 C-60,-40 20,-50 62,-40 C76,-70 120,-76 134,-46 C142,-36 140,-24 126,-20 C112,-8 104,8 92,24 C40,38 -70,38 -120,26Z', f) + path('M40,14 C36,34 50,48 70,46 C70,34 66,22 62,12', '#8f7252') + dot(106, -48, 5) + path('M134,-42 l-8,6 M126,-22 q-12,0 -18,-6', w=4) + '</g>'
bull = path('M-250,70 C-292,50 -312,30 -330,-6 L-300,4 L-306,-36 C-274,-20 -250,10 -214,6 C-140,-70 -20,-110 60,-120 C70,-200 110,-262 186,-262 C236,-262 262,-236 266,-206 C292,-190 300,-150 286,-122 C276,-104 250,-106 248,-126 C236,-132 226,-136 214,-138 C214,-60 190,20 160,66 C60,92 -160,92 -250,70Z', '#77604c') + path('M262,-206 C244,-200 236,-190 236,-176 M284,-176 C268,-178 256,-172 250,-160', w=4) + dot(206, -214, 8) + path('M214,-138 Q196,-142 184,-156', w=5) + path('M60,10 C40,50 60,96 110,98 C116,70 110,40 100,6', '#5f4b3a') + path('M84,-110 q20,20 52,16 M78,-84 q30,20 70,14', w=4, col='#5a4636')
b = rect(-10, 150, 820, 60, '#7fb8cf', 0) + rect(-10, 205, 820, 410, '#ecd9a0', 0)
b += cow(150, 262, .62) + cow(330, 246, .58, -1, '#b39670') + cow(690, 262, .62, -1) + g(bull, 410, 412, .92) + cow(118, 372, .76, 1, '#b39670') + cow(716, 404, .74, -1, '#b39670') + cow(150, 506, .86) + cow(420, 540, .8, 1, '#9c7d5a') + cow(664, 530, .86, -1)
put('sci.animals.courtship-and-mates.L5/term.13', b + big(400, 56, 'A harem: one male, many females', 34) + thin(600, 128, 656, 190, INK, 4) + big(590, 118, 'the male, with a big nose', 27), '#cfe8f2')

# ===== animal-minds L4
H = lambda x, y, s=1: g(plain(path('M0,18 C-30,-4 -20,-26 -8,-24 Q-2,-22 0,-14 Q2,-22 8,-24 C20,-26 30,-4 0,18Z', '#d3263c', 1, '#d3263c')), x, y, s)
five = ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1))
b = rect(50, 205, 190, 190, '#fff', 26) + ''.join(dot(145 + 54 * x, 300 + 54 * y, 16) for x, y in five)
b += rect(290, 215, 250, 130 + 40, '#f6f0df', 14) + thin(415, 217, 415, 383, INK, 4) + ''.join(dot(x, y, 13) for x, y in ((326, 254), (379, 346), (450, 254), (478, 300), (506, 346)))
b += rect(590, 160, 170, 280, '#fff', 14) + ''.join(H(675 + 40 * x, 300 + 84 * y, 1.15) for x, y in five)
put('sci.animals.animal-minds.L4/spot.4', b, '#2f6b4b')

# ===== animal-life-cycles L4 and L5
def hopper(x, y, s, wings):  # side view, facing left; feet on y; the legs start from the middle part
    b = ''.join(path(d, w=7) for d in ('M-62,-58 L-84,-34 L-78,0', 'M-40,-52 L-48,-28 L-36,0')) + path('M-34,-84 C20,-96 90,-82 150,-62 C90,-44 10,-44 -34,-50Z', '#8cc152')
    b += ''.join(thin(t, -86 + abs(t - 20) * .05, t - 6, -50, '#5f9636', 4) for t in (20, 50, 80, 108)) + (path('M-46,-96 C40,-124 150,-100 196,-74 C130,-62 20,-66 -46,-78Z', '#c9dc8a') + path('M-30,-88 Q80,-102 180,-76', w=3, col='#8aa04e') if wings else path('M-34,-92 C-10,-98 6,-92 10,-80 C-8,-74 -26,-76 -34,-80Z', '#6aa63c'))
    b += path('M-84,-100 C-60,-112 -26,-104 -22,-82 C-24,-54 -46,-44 -76,-50Z', '#7ab648') + path('M-116,-98 C-90,-110 -74,-98 -76,-74 C-76,-50 -96,-38 -112,-44 C-124,-60 -126,-84 -116,-98Z', '#8cc152') + dot(-104, -84, 9) + path('M-112,-100 L-150,-140 M-104,-103 L-128,-150', w=4)
    return g(b + path('M-30,-62 C0,-100 50,-140 84,-146 C86,-126 30,-74 -18,-50Z', '#6aa63c') + path('M80,-140 L122,-8 L146,0', w=8), x, y, s)
b = rect(-10, 440, 820, 170, '#a9cf7a', 0) + hopper(190, 440, .55, False) + hopper(540, 440, 1.15, True)
put('sci.animals.animal-life-cycles.L4/term.13', b + big(400, 64, 'A grasshopper grows up without a pupa', 33) + big(190, 500, 'nymph: small,', 27) + big(190, 534, 'no wings yet', 27) + big(540, 500, 'adult: full size,', 27) + big(540, 534, 'with wings', 27), '#eaf5dc')
names = ('cow', 'bat', 'platypus', 'human', 'crow', 'hen', 'peafowl', 'sparrow', 'lime|butterfly', 'dragonfly', 'cockroach', 'honeybee', 'bullfrog', 'toad', 'purple|frog', 'caecilian')
tilt = (-4, 3, -2, 2, 3, -3, 2, -2, -2, -4, 3, 1, 2, -3, 4, -2)
b = ''.join(g(rect(-84, -46, 168, 92, PAPER, 6) + ''.join(big(0, 9 + (j - t.count('|') / 2) * 30, w, 26) for j, w in enumerate(t.split('|'))), 106 + i % 4 * 196, 150 + i // 4 * 118, 1, r) for i, (t, r) in enumerate(zip(names, tilt)))
put('sci.animals.animal-life-cycles.L4/setup.a2.0', b + big(400, 58, 'One animal on each card', 34), WOOD)
def cicada(x, y, s, r): return g(path('M-6,-26 C-40,0 -44,66 -26,96 C-8,70 -4,20 -6,-26Z', '#dfe7e6') + path('M6,-26 C40,0 44,66 26,96 C8,70 4,20 6,-26Z', '#dfe7e6') + el(0, 14, 15, 44, '#4b3a2c') + el(0, -34, 20, 13, '#5f4a36') + circ(-18, -38, 6, '#c0392b') + circ(18, -38, 6, '#c0392b') + ''.join(path(f'M{k * 12},{a} l{k * 22},{c}', w=4) for k in (-1, 1) for a, c in ((-20, -16), (-8, -2), (4, 14))), x, y, s, r)
b = path('M90,-10 C110,200 90,420 60,610 L330,610 C306,420 300,200 330,-10Z', '#9a734e') + ''.join(path(d, w=4, col='#7c5a3a') for d in ('M130,20 Q150,300 110,590', 'M200,10 Q190,300 210,600', 'M280,10 Q250,300 290,590')) + path('M296,420 C440,440 600,470 810,452 L810,492 C600,512 440,490 300,474Z', '#9a734e')
b += ''.join(cicada(*c) for c in ((150, 90, .8, 6), (250, 70, .75, -8), (196, 190, .85, 3), (120, 230, .75, -5), (274, 226, .8, 8), (160, 340, .85, -6), (250, 356, .85, 5), (110, 470, .8, 4), (200, 500, .85, -4)))
bird = path('M140,60 L232,112 L206,128 L236,150 L120,118Z', '#7a4c2c') + path('M-112,-96 C-96,-150 -30,-156 -4,-112 C90,-92 176,-10 160,66 C140,150 -40,176 -112,110 C-164,60 -150,-30 -112,-96Z', '#a8683c') + path('M-132,-20 C-150,60 -110,140 0,146 C60,140 60,60 0,10 C-40,-20 -100,-40 -132,-20Z', '#eccfa2') + path('M20,-30 C100,-10 150,40 140,96 C80,90 30,50 20,-30Z', '#7a4c2c')
bird = f'<g transform="scale(-1 1)">{bird}</g>' + poly([(112, -116), (156, -100), (110, -92)], '#e0a02a') + path('M70,-114 q12,10 24,0', w=5) + ''.join(path(f'M{x},140 l0,34 m-16,4 l16,-6 l16,6', w=7, col='#8a5a2c') for x in (-20, 34))
put('sci.animals.animal-life-cycles.L5/term.5', b + g(bird, 590, 300, .98) + big(590, 62, 'full, and not looking', 30) + big(570, 560, 'most of the cicadas are safe', 29), '#e6f0df')

# ===== perception L5: four cubes of apple and four of potato, all alike
def cube(x, y, r): return g(poly([(-34, -16), (-18, -38), (46, -38), (32, -16)], '#fbf3d2') + poly([(32, -16), (46, -38), (46, 24), (32, 46)], '#e3d3a0') + poly([(-34, -16), (32, -16), (32, 46), (-34, 46)], '#f3e6ba'), x, y, 1, r)
b = el(400, 320, 330, 190, '#fff') + el(400, 314, 256, 138, '#f4f6f9') + ''.join(cube(*c) for c in ((240, 290, -5), (350, 235, 4), (470, 230, -4), (575, 292, 5), (300, 378, 3), (415, 322, -2), (500, 388, 5), (398, 412, -4)))
put('sci.senses.perception.L5/setup.a4.0', b + big(400, 62, '4 cubes of apple and 4 of potato', 34) + big(400, 565, 'Can you tell them apart by looking?', 31))

# ===== body-plans L4: the still sea
X, Y, C = 220, 110, 72
rajma = lambda x, y: g(path('M-17,2 C-18,-14 18,-14 17,2 C16,14 6,12 0,7 C-6,12 -16,14 -17,2Z', '#a33a34'), x, y)
b = rect(X, Y, 5 * C, 5 * C, '#fff', 0) + ''.join(thin(X + i * C, Y, X + i * C, Y + 5 * C, INK, 3) + thin(X, Y + i * C, X + 5 * C, Y + i * C, INK, 3) for i in range(1, 5))
b += ''.join(rajma(X + (i + .5) * C, Y + (j + .5) * C) for i in (0, 2, 4) for j in (0, 2, 4) if (i, j) != (2, 2)) + path(f'M{X + 2.5 * C},{Y + 2.5 * C - 32} q30,34 22,52 q-22,16 -44,0 q-8,-18 22,-52Z', '#ead098') + dot(X + 2.5 * C - 8, Y + 2.5 * C + 2, 4) + dot(X + 2.5 * C + 8, Y + 2.5 * C + 2, 4)
b += ''.join(big(x, y, t, 32) for x, y, t in ((400, 94, 'N'), (400, 508, 'S'), (194, 302, 'W'), (608, 302, 'E')))
put('sci.animals.body-plans.L4/setup.g2.2', b + big(400, 560, 'still sea: 8 beans, and they stay there', 30), WOOD)

# the empty score sheet: two animals, two seas
ring = lambda x, y: circ(x, y, 30, '#ead098') + dot(x - 9, y - 4, 4) + dot(x + 9, y - 4, 4)
front = lambda x, y: path(f'M{x},{y - 34} q30,34 22,52 q-22,16 -44,0 q-8,-18 22,-52Z', '#ead098') + dot(x - 8, y, 4) + dot(x + 8, y, 4)
b = rect(70, 90, 660, 420, PAPER, 8) + big(440, 155, 'drifting sea', 30) + big(630, 155, 'still sea', 30) + ring(130, 262) + big(176, 272, 'ring', 30, a='start') + front(130, 416) + big(176, 426, 'front', 30, a='start')
b += ''.join(rect(x, y, 150, 110, '#fff', 6) for x in (365, 555) for y in (205, 360))
put('sci.animals.body-plans.L4/setup.g2.3', b + big(400, 560, 'beans eaten', 30), WOOD)

# ===== the fronts of two sentence cards (perception L4, game g2): only what the sentence says
def walker(x, y, shirt, skin, hair, s=1):  # from the side, walking right
    return g(hair + limb([(-4, 60), (-40, 124), (-62, 180)], '#3f5f8a', 24) + limb([(4, 60), (36, 122), (40, 184)], '#35507a', 24) + limb([(-62, 184), (-40, 186)], '#5a4030', 12) + limb([(40, 188), (64, 188)], '#5a4030', 12) + limb([(8, -28), (-34, 24), (-22, 56)], skin, 16) + path('M-30,-44 Q0,-58 30,-44 L32,70 L-32,70Z', shirt) + limb([(4, -26), (40, 20), (66, 8)], skin, 16) + circ(4, -90, 38, skin) + path('M-34,-84 C-40,-136 40,-142 42,-102 C20,-110 4,-106 -6,-84Z', HAIR) + dot(28, -88, 5) + path('M22,-70 q8,4 14,-2', w=4), x, y, s)
plait = path('M-30,-92 C-60,-70 -52,-30 -66,10', w=17) + path('M-30,-92 C-60,-70 -52,-30 -66,10', w=10, col='#4a3a40')
put('cards/10', rect(-10, 440, 820, 170, '#d9b47a', 0) + plain(el(400, 500, 380, 26, '#c9a064')) + walker(250, 300, '#e8743b', SK[0], plait, 1.05) + walker(510, 286, '#3f9c8f', SK[1], '', 1.15), '#dff0f7')
b = rect(470, 190, 340, 26, '#a9794a', 2) + rect(470, 390, 340, 26, '#a9794a', 2)
b += path('M150,620 L158,410 Q166,330 270,322 Q376,330 384,410 L392,620Z', '#8a62b8') + head(270, 226, SK[0], path('M-60,0 C-66,-80 66,-80 60,0 L62,80 L-62,80Z', HAIR), 1.35, 10)
b = b.replace('M-4,28 Q10,38 24,28', 'M-4,34 Q10,24 24,34') + limb([(178, 420), (110, 360), (190, 292)], '#8a62b8', 34) + circ(198, 284, 19, SK[0]) + limb([(364, 420), (440, 470), (520, 372)], '#8a62b8', 34) + circ(528, 360, 20, SK[0])
put('cards/11', b + ''.join(big(x, y, '?', z, RED) for x, y, z in ((410, 130, 74), (610, 160, 90), (700, 340, 70))))

if __name__ == '__main__':
    for k, s in out.items():
        f = os.path.join(sys.argv[1], k + '.svg'); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(s)
    print(len(out))
