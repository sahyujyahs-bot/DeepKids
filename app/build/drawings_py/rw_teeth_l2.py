"""Pictures for sci.body.teeth.L2 (Teeth). python3 app/build/drawings_py/rw_teeth_l2.py <out dir>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ENA, DEN, PUL, GUM, BONE, RED, SKIN, WATER, PENC = '#fffdf6', '#f1d287', '#e8707f', '#f2a3b3', '#ecdcb8', '#d6402b', '#b97a4e', '#a9d6ef', '#f6c744'
BLUE, YEL, ORG, GRN, DOUGH = '#6ba6e8', '#f6c744', '#f39a3a', '#6fbf5a', '#e9d3a0'
def save(k, b, bg=None): open(f'{OUT}/{k}.svg', 'w').write(wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + b))
def lab(x, y, s, size=27, col=INK, a='middle'): return ''.join(big(x, y + i * size * 1.2, t, size, col, a) for i, t in enumerate(s.split('|')))
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6)
def arr(x1, y1, x2, y2, c=RED, w=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 20 * math.cos(a), y2 - 20 * math.sin(a); px, py = -math.sin(a) * 12, math.cos(a) * 12
    return f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2},{y2} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{c}"/>'
def tooth(kind, x, y, w, h, root, f=ENA, rf='#f6ecd2', up=True, rough=False):
    """a tooth with its gum line at (x, y); the crown points up (a lower tooth) or down (a top tooth)"""
    a, b = w / 2, ''
    if root:
        cs = [0] if kind != 'mol' else [-a * .45, a * .45]; rw = a * .78 if len(cs) == 1 else a * .42
        for c in cs:
            b += path(f'M{c-rw},-4 L{c-rw},{root} l{rw*.5},-8 l{rw*.5},9 l{rw*.5},-8 l{rw*.5},8 L{c+rw},-4Z', rf) if rough else path(f'M{c-rw},-4 C{c-rw},{root*.6} {c-rw*.4},{root} {c},{root} C{c+rw*.4},{root} {c+rw},{root*.6} {c+rw},-4Z', rf)
    top = {'inc': f'L{-a},{-h*.92} Q{-a},{-h} {-a*.8},{-h} L{a*.8},{-h} Q{a},{-h} {a},{-h*.92}', 'can': f'C{-a*1.1},{-h*.6} {-a*.8},{-h*.8} 0,{-h*1.12} C{a*.8},{-h*.8} {a*1.1},{-h*.6} {a},{-h*.5}',
           'pre': f'L{-a},{-h*.8} Q{-a*.5},{-h*1.2} 0,{-h*.82} Q{a*.5},{-h*1.2} {a},{-h*.8}', 'mol': f'L{-a},{-h*.8} Q{-a*.66},{-h*1.15} {-a*.33},{-h*.82} Q0,{-h*1.15} {a*.33},{-h*.82} Q{a*.66},{-h*1.15} {a},{-h*.8}',
           'new': f'L{-a},{-h*.94} Q{-a*.66},{-h*1.08} {-a*.33},{-h*.95} Q0,{-h*1.08} {a*.33},{-h*.95} Q{a*.66},{-h*1.08} {a},{-h*.94}'}[kind]
    b += path(f'M{-a*.84},0 C{-a*.95},{-h*.3} {-a},{-h*.4} {-a},{-h*.5} {top} C{a},{-h*.4} {a*.95},{-h*.3} {a*.84},0 Q0,{h*.12} {-a*.84},0Z', f)
    return f'<g transform="translate({x} {y}) scale(1 {1 if up else -1})">{b}</g>'
def section(x, y, s=1, hole=0):
    b = path('M-100,0 C-125,-80 -120,-170 -95,-200 Q-50,-225 0,-185 Q50,-225 95,-200 C120,-170 125,-80 100,0 C95,80 85,190 60,215 C40,225 35,120 0,70 C-35,120 -40,225 -60,215 C-85,190 -95,80 -100,0Z', DEN)
    b += path('M-100,0 C-125,-80 -120,-170 -95,-200 Q-50,-225 0,-185 Q50,-225 95,-200 C120,-170 125,-80 100,0 L82,-5 C98,-80 90,-140 75,-160 Q45,-175 0,-140 Q-45,-175 -75,-160 C-90,-140 -98,-80 -82,-5Z', ENA)
    b += path('M-38,-70 Q0,-100 38,-70 C45,-20 55,40 58,150 C50,60 30,30 0,20 C-30,30 -50,60 -58,150 C-55,40 -45,-20 -38,-70Z', PUL)
    if hole == 1: b += path('M-26,-198 Q0,-176 26,-198 L18,-172 Q0,-160 -18,-172Z', '#c9a46a')
    if hole == 2: b += path('M-20,-196 L-14,-142 Q0,-128 14,-142 L20,-196 Q0,-182 -20,-196Z', '#5b4030')
    if hole == 3: b += path('M-22,-196 C-16,-160 -40,-130 -34,-108 Q0,-82 34,-108 C40,-130 16,-160 22,-196 Q0,-182 -22,-196Z', '#5b4030')
    return g(b, x, y, s)
def ground(y, h=60): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{GUM}"/><rect x="0" y="{y+h}" width="800" height="{600-y-h}" fill="{BONE}"/>' + line([(0, y), (800, y)], 4) + line([(0, y + h), (800, y + h)], 3)
LIQ = [('water', '#cfe8f6'), ('sugar|water', '#cfe8f6'), ('milk', '#ffffff'), ('lemon|juice', '#eff0a8'), ('vinegar', '#e6ecea')]
def glass(x, y, f, name='', shell=False, w=110, h=170):
    t = .3; lv = y - h * .42
    b = path(f'M{x-w/2},{y-h} L{x-w*.4},{y} L{x+w*.4},{y} L{x+w/2},{y-h}Z', '#f4fafc') + path(f'M{x-w*.442},{lv} L{x-w*.4},{y} L{x+w*.4},{y} L{x+w*.442},{lv}Z', f)
    if shell: b += path(f'M{x-20},{y-16} Q{x},{y-32} {x+20},{y-18} L{x+10},{y-8} L{x-8},{y-10}Z', '#fffaf0')
    if name:
        n = name.split('|'); b += rect(x - 58, y + 14, 116, 34 + 28 * (len(n) - 1), '#fff', 5) + lab(x, y + 40, name, 24)
    return b
def glasses(y, shell=False): return ''.join(glass(104 + i * 148, y, f, n, shell) for i, (n, f) in enumerate(LIQ))
def shell(x, y, s=1): return g(path('M-34,8 Q-20,-26 12,-24 L34,-8 L22,20 L-8,24Z', '#fffaf0') + line([(-16, 6), (-4, -8)], 2.5), x, y, s)
def finger(x, y, rot=0, s=1):  # the tip is at (x, y), the finger comes from above
    return g(path('M-22,-160 L-22,-20 Q-22,0 0,0 Q22,0 22,-20 L22,-160Z', SKIN) + path('M-11,-14 Q0,-4 11,-14 L11,-34 L-11,-34Z', '#f2c9a8'), x, y, s, rot)
def hand(x, y, flip=1, rot=0):  # a fist with one finger pointing along +x
    b = rect(-170, -40, 90, 80, TEAL, 10) + rect(-100, -44, 84, 88, SKIN, 26) + rect(-40, -36, 130, 34, SKIN, 17) + ''.join(rect(-44, -4 + i * 16, 40, 18, SKIN, 9) for i in range(3))
    return f'<g transform="translate({x} {y}) scale({flip} 1) rotate({rot}) translate(-90 19)">{b}</g>'
def pencil(x, tip, L=270, w=26, f=PENC):  # point down, the tip at (x, tip)
    return rect(x - w / 2, tip - L, w, L - 34, f, 2) + poly([(x - w / 2, tip - 34), (x + w / 2, tip - 34), (x, tip)], '#f3ddb5') + poly([(x - 5, tip - 13), (x + 5, tip - 13), (x, tip)], INK) + rect(x - w / 2, tip - L - 18, w, 20, '#f0909c', 5)
def brush(x, y, s=1, f=TEAL): return g(rect(-250, -12, 260, 24, f, 12) + rect(0, -14, 120, 26, f, 10) + ''.join(rect(8 + i * 15, -46, 11, 34, '#eef6fb', 3, 'style="stroke-width:2.5"') for i in range(7)), x, y, s)
def paste(x, y, s=1): return g(path('M-26,12 Q-34,-12 -8,-14 Q2,-34 16,-16 Q34,-10 26,12Z', '#8fd6d0'), x, y, s)
def face(x, y, s=1, hair='#2b2238', eyes=True, mouth='smile', bun=True):
    b = (circ(64, -50, 26, hair) if bun else '') + circ(0, 0, 78, SKIN) + path('M-78,-8 Q-70,-84 0,-82 Q70,-84 78,-8 Q40,-50 0,-48 Q-40,-50 -78,-8Z', hair)
    b += dot(-27, -2, 7) + dot(27, -2, 7) if eyes else path('M-38,0 Q-27,10 -16,0') + path('M16,0 Q27,10 38,0')
    return g(b + (path('M-24,32 Q0,54 24,32') if mouth == 'smile' else mouth), x, y, s)

# the opening
save('hook', tooth('mol', 200, 330, 200, 210, 170) + lab(200, 80, 'a hard tooth', 32) + big(405, 330, '?', 120, RED)
     + circ(600, 230, 82, '#eab04a') + ''.join(dot(600 + a, 230 + b, 7, '#b97a2a') for a, b in ((-40, -30), (0, -50), (38, -20), (-20, 10), (20, 22), (-46, 24), (48, 28), (0, 52))) + lab(600, 112, 'a soft laddu', 30)
     + poly([(500, 420), (540, 445), (540, 495), (500, 520)], '#f6a8b8') + poly([(700, 420), (660, 445), (660, 495), (700, 520)], '#f6a8b8') + rect(535, 430, 130, 80, '#e8707f', 20) + lab(600, 560, 'a soft toffee', 30))
save('summary', glasses(330) + ''.join(shell(104 + i * 148, 480, .9) for i in range(5)) + lab(400, 84, 'Five liquids, five pieces of eggshell', 32) + lab(400, 560, 'What will each liquid do to the shell?', 28))
def jaw_row(x, y, kinds, up, s=1):
    b = ''; col = {'inc': BLUE, 'can': YEL, 'pre': ORG, 'mol': GRN}
    for k, w, h in kinds:
        b += tooth(k, x + w * s / 2, y, w * s - 4, h * s, 0, col[k], up=up); x += w * s
    return b
import math
def smile(key, gap=None):
    b = path('M70,290 Q400,120 730,290 Q400,520 70,290Z', '#e58a8a') + path('M110,290 Q400,165 690,290 Q400,465 110,290Z', '#7a2434')
    ks = ['mol', 'mol', 'can', 'inc', 'inc', 'inc', 'inc', 'can', 'mol', 'mol']; ws = [50, 50, 42, 48, 54, 54, 48, 42, 50, 50]; x = 156
    for k, w in zip(ks, ws):
        m = x + w / 2; d = abs(m - 400) / 290; h = 78 - 34 * d; b += tooth(k, m, 238 + 38 * d * d, w - 3, h, 0, up=False) + tooth(k, m, 376 - 62 * d * d, w - 3, h * .9, 0); x += w
    return b
save('term.0', lab(400, 84, '20 milk teeth', 36) + smile('x') + lab(400, 520, '10 on top and 10 below', 30))
# two sets
b = f'<rect width="800" height="600" fill="#f5ead2"/><rect x="0" y="230" width="800" height="45" fill="{GUM}"/><rect x="0" y="275" width="800" height="240" fill="{BONE}"/>' + line([(0, 230), (800, 230)], 4) + line([(0, 275), (800, 275)], 3)
for x, w in ((140, 78), (270, 70), (400, 70), (530, 70), (660, 78)):
    k = 'can' if w == 78 else 'inc'; b += tooth(k, x, 236, w, 82, 70) + tooth('can' if k == 'can' else 'new', x, 450, w + 24, 108, 34, '#fbf3dc')
save('expl.0.0', b + lab(400, 60, 'milk teeth: small, already out', 29) + lab(400, 100, '(front teeth of the lower jaw)', 24) + lab(58, 262, 'gum', 25) + lab(50, 312, 'jaw', 25) + lab(50, 342, 'bone', 25) + lab(400, 556, 'adult teeth: bigger, still waiting inside the jaw', 29))
# how a milk tooth falls out
b = f'<rect x="0" y="200" width="800" height="46" fill="{GUM}"/><rect x="0" y="246" width="800" height="270" fill="{BONE}"/>' + line([(0, 200), (800, 200)], 4) + line([(0, 246), (800, 246)], 3) + line([(267, 110), (267, 516)], 3) + line([(533, 110), (533, 516)], 3)
for i, (r, top, ar) in enumerate(((102, 332, 44), (66, 282, 70), (18, 232, 96))):
    x = 133 + i * 267; b += tooth('new', x, top + 108, 90, 108, ar, '#fbf3dc') + g(tooth('inc', 0, 0, 64, 76, r, rough=i > 0), x, 206, 1, 9 if i == 2 else 0) + lab(x, 70, str(i + 1), 36, RED)
b += arr(50, 400, 50, 330) + arr(317, 380, 317, 300) + arr(583, 340, 583, 260)
save('expl.1', b + lab(133, 548, 'long root:|the tooth is firm', 25) + lab(400, 548, 'shorter root:|it moves', 25) + lab(667, 548, 'almost no root:|it falls out', 25) + lab(200, 110, 'milk|tooth', 24) + lab(224, 400, 'adult|tooth', 24))
# four kinds
G = [('inc', 70, 110), ('inc', 62, 100), ('can', 66, 112), ('pre', 66, 92), ('pre', 66, 90), ('mol', 102, 92), ('mol', 98, 88), ('mol', 90, 82)]
K = [('inc', 70, 110), ('inc', 62, 100), ('can', 66, 112), ('mol', 90, 92), ('mol', 100, 92)]
gum = lambda x, w, y: rect(x, y - 44, w, 50, GUM, 14)
def row(x, y, ks, s=1): return gum(x - 14, sum(k[1] for k in ks) * s + 28, y) + jaw_row(x, y, ks, False, s)
b = row(90, 200, G); xs = [90 + 66, 90 + 165, 90 + 264, 90 + 475]
for x, n, j, c, k, dx in ((120, 'Incisors', 'bite a|piece off', '#2f6fc0', 156, 0), (290, 'Canine', 'holds and|tears', '#9a7200', 255, 0), (450, 'Premolars', 'crush', '#b65f10', 354, 0), (640, 'Molars', 'grind into|a paste', '#3c8a2a', 565, 0)):
    b += lead(x, 385, k, 255) + lab(x, 420, n, 31, c) + lab(x, 458, j, 27)
save('expl.2', lab(400, 76, "One side of a grown-up's top teeth", 31) + b + arr(150, 545, 650, 545, INK, 5) + lab(80, 555, 'front', 27) + lab(715, 555, 'back', 27))
save('expl.2.0', lab(70, 58, 'A child of 5', 30, INK, 'start') + row(70, 130, K, .85) + lab(70, 330, 'A grown-up', 30, INK, 'start') + row(70, 400, G, .85)
     + ''.join(rect(x, 542, 26, 26, c, 5) + lab(x + 34, 564, n, 24, INK, 'start') for x, c, n in ((40, BLUE, 'incisors'), (210, YEL, 'canine'), (370, ORG, 'premolars'), (565, GRN, 'molars'))))
save('expl.3', ground(300, 56) + section(400, 300, 1.08) + lead(190, 110, 292, 130) + lab(180, 104, 'enamel', 31, RED, 'end') + lab(180, 136, 'hard, white', 24, INK, 'end') + lead(190, 215, 322, 215) + lab(180, 210, 'dentine', 31, RED, 'end') + lab(180, 242, 'pale yellow', 24, INK, 'end')
     + lead(600, 150, 410, 250) + lab(610, 140, 'pulp', 31, RED, 'start') + lab(610, 172, 'soft and alive', 24, INK, 'start') + lab(690, 338, 'gum', 28) + lead(590, 450, 474, 450) + lab(600, 448, 'root', 31, RED, 'start') + lab(600, 480, 'holds the tooth', 24, INK, 'start') + lab(120, 560, 'jaw bone', 28))
# bacteria
b = f'<rect x="0" y="470" width="270" height="130" fill="{GUM}"/>' + line([(0, 470), (270, 470)], 4) + tooth('mol', 130, 475, 180, 200, 0) + path('M54,475 Q50,430 46,400 Q130,420 214,400 Q210,430 206,475 Q130,492 54,475Z', '#efe08f') + lead(70, 530, 90, 450) + lab(100, 556, 'plaque on|a tooth', 25)
b += dashed([(206, 410), (330, 130)]) + dashed([(206, 470), (380, 530)])
b += f'<clipPath id="c"><circle cx="535" cy="320" r="245"/></clipPath><g clip-path="url(#c)"><rect x="280" y="60" width="520" height="520" fill="#eef7fb"/><rect x="280" y="270" width="520" height="130" fill="#efe08f"/><rect x="280" y="400" width="520" height="190" fill="{ENA}"/>' + line([(280, 270), (800, 270)], 3) + line([(280, 400), (800, 400)], 4) + '</g>' + f'<circle cx="535" cy="320" r="245" fill="none" stroke="{INK}" stroke-width="5"/>'
for x, y in ((430, 150), (500, 185), (575, 145), (640, 190), (460, 225), (600, 235)): b += rect(x, y, 22, 22, '#fff', 3, f'transform="rotate(20 {x} {y})"')
for x, y, r in ((370, 318, 20), (440, 345, -30), (520, 312, 10), (600, 345, 40), (670, 315, -15), (715, 350, 20)): b += el(x, y, 24, 12, '#8a6bc0', r)
for x in (405, 480, 560, 640): b += arr(x, 372, x, 436, RED, 5)
save('expl.5', lab(400, 40, 'Bacteria in plaque eat sugar and let out acid', 30) + b + lab(535, 122, 'sugar', 26) + lab(535, 470, 'acid goes into', 26, RED) + lab(535, 502, 'the enamel', 26, RED) + lead(330, 540, 372, 326) + lab(325, 568, 'bacteria', 25, '#6a4aa8'))
# how often
def bar(y, blocks): return rect(50, y, 700, 62, '#cfe8d8', 6) + ''.join(rect(x, y, 90, 62, '#ef8a78', 4) for x in blocks) + ''.join(lab(50 + i * 140, y + 92, t, 24) for i, t in enumerate(('1 pm', '2', '3', '4', '5', '6')))
sweet = lambda x, y: circ(x, y, 15, '#eab04a')
save('expl.6', lab(400, 48, 'Five small sweets, two different afternoons', 31) + lab(50, 105, 'All five with lunch', 28, INK, 'start') + ''.join(sweet(66 + i * 34, 138) for i in range(5)) + bar(166, [50])
     + lab(50, 325, 'One every hour', 28, INK, 'start') + ''.join(sweet(66 + i * 140, 358) for i in range(5)) + bar(386, [50 + i * 140 for i in range(5)])
     + rect(60, 532, 34, 30, '#ef8a78', 4) + lab(104, 556, 'acid on the teeth', 25, INK, 'start') + rect(400, 532, 34, 30, '#cfe8d8', 4) + lab(444, 556, 'saliva can mend the enamel', 25, INK, 'start'))
b = ''.join(section(140 + i * 260, 290, .86, i + 1) + lab(140 + i * 260, 66, str(i + 1), 34, RED) for i in range(3))
save('expl.6.0', b + lab(140, 520, 'a weak patch|in the enamel', 25) + lab(400, 520, 'a hole through|the enamel', 25) + lab(660, 520, 'a hole in the dentine,|close to the pulp', 25))
# looking after
b = line([(267, 90), (267, 520)], 3) + line([(533, 90), (533, 520)], 3)
b += tooth('mol', 140, 400, 130, 150, 0) + f'<rect x="20" y="398" width="230" height="40" fill="{GUM}"/>' + path('M85,398 Q82,372 78,352 Q110,362 130,350 L134,398Z', '#efe08f') + g(rect(-20, -14, 130, 24, TEAL, 10) + ''.join(rect(-16 + i * 14, 8, 10, 30, '#eef6fb', 3, 'style="stroke-width:2.5"') for i in range(6)), 150, 300, 1, 78) + lead(50, 250, 98, 374) + lab(62, 236, 'plaque', 25)
b += g(rect(-90, -35, 170, 70, '#fff', 8) + rect(80, -20, 34, 40, TEAL, 5) + lab(-5, 10, 'fluoride', 27, RED), 392, 260) + brush(418, 420, .48) + paste(434, 393, .62)
b += path('M590,250 L602,420 L678,420 L690,250Z', '#f4fafc') + path('M593,290 L602,420 L678,420 L687,290Z', WATER) + circ(735, 270, 44, '#fff') + line([(735, 270), (735, 240)], 5) + line([(735, 270), (757, 282)], 5)
save('expl.7', lab(133, 130, '1. Brush', 31) + lab(400, 130, '2. Fluoride', 31) + lab(667, 130, '3. Rest', 31) + b + lab(133, 490, 'takes the plaque off', 24) + lab(400, 490, 'makes enamel|harder to dissolve', 24) + lab(667, 490, 'water and time|between sweet things', 24))
save('expl.7.0', brush(440, 380, 1.25) + paste(480, 314, .9) + circ(200, 260, 27, '#7cc05a') + lab(200, 210, 'one pea', 32) + lab(480, 226, 'toothpaste, as big as the pea', 30) + lab(400, 510, 'Brush for about two minutes, then spit the foam out.', 27))
save('expl.8', f'<rect x="0" y="400" width="800" height="200" fill="{GUM}"/>' + line([(0, 400), (800, 400)], 4) + tooth('inc', 210, 406, 120, 150, 0, '#ffffff') + tooth('new', 550, 406, 180, 232, 0, '#f8ecc8') + lab(210, 470, 'milk tooth', 30) + lab(210, 506, 'small, very white', 26) + lab(550, 470, 'new adult tooth', 30) + lab(550, 506, 'bigger, a bit yellower', 26) + lead(660, 120, 612, 164) + lead(660, 120, 554, 158) + lab(716, 84, 'three tiny|bumps', 27))
b = f'<rect x="0" y="300" width="520" height="300" fill="#c9a06a"/><rect x="0" y="400" width="520" height="80" fill="{WATER}"/><rect x="0" y="480" width="520" height="120" fill="#a8a39c"/>' + line([(0, 300), (520, 300)], 4) + line([(0, 400), (520, 400)], 3) + line([(0, 480), (520, 480)], 3)
b += rect(186, 170, 28, 270, '#8fa3b0', 4) + rect(172, 120, 56, 56, '#6f8896', 6) + path('M176,148 L120,160 L120,186 L138,186 L138,174 L176,168Z', '#6f8896') + line([(226, 126), (330, 84)], 10) + ''.join(arr(x, 540, x, 462, RED, 5) for x in (70, 320, 440)) + g(path('M0,-16 C10,0 12,4 12,10 A12,12 0 0 1 -12,10 C-12,4 -10,0 0,-16Z', WATER), 129, 218)
b += tooth('inc', 660, 400, 150, 190, 0) + ''.join(el(x, y, a, c, '#b98a4a', r) for x, y, a, c, r in ((630, 270, 14, 8, 10), (690, 300, 16, 8, -12), (650, 335, 12, 7, 0)))
save('expl.9', b + lab(260, 58, 'hand pump', 27) + lab(330, 360, 'soil', 27) + lab(110, 450, 'water', 27) + lab(260, 576, 'rock with fluoride in it', 27) + lab(660, 450, 'brown marks, if a|child drinks far too|much fluoride for years', 24))
b = gum(46, 318, 190) + ''.join(tooth('mol', 100 + i * 105, 190, 100, 92, 0, up=False) for i in range(3)) + rect(66, 372, 334, 50, GUM, 14) + ''.join(tooth('mol', 84 + 52 + i * 105 - 20, 376, 100, 92, 0) for i in range(3))
b += line([(418, 90), (418, 530)], 3) + rect(440, 400, 320, 56, GUM, 16)
for j, (y, h, f) in enumerate(((330, 70, '#dfe6ea'), (362, 82, '#eef2f4'), (404, 104, '#ffffff'))): b += ''.join(poly([(452 + i * 74 + j * 8 - 8, y), (452 + i * 74 + j * 8 + 58, y), (452 + i * 74 + j * 8 + 25, y - h)], f) for i in range(4))
save('expl.11', lab(205, 90, 'Your molars', 31) + b + lab(205, 480, 'top and bottom bumps|fit into each other', 26) + lab(600, 90, "A shark's teeth", 31) + lab(600, 190, 'spare rows behind', 26) + arr(600, 205, 600, 250) + lab(600, 495, 'the front row bites', 26))
# the eggshell test
save('flow.e1', glasses(330) + lab(400, 90, 'Five liquids and one eggshell', 32) + shell(250, 490, 1) + shell(340, 500, .9) + shell(420, 486, 1) + shell(500, 502, .9) + shell(590, 490, 1))
save('setup.e1.0', finger(330, 190, -62, 1) + finger(470, 190, 62, 1) + shell(400, 186, 1.5) + lab(400, 300, 'How hard is the shell?', 32) + ''.join(rect(36 + i * 148, 350, 136, 150, f, 12) + lab(104 + i * 148, 420 if '|' in n else 435, n, 28) for i, (n, f) in enumerate(LIQ)) + lab(400, 556, 'Which of these could change it?', 30))
save('setup.e1.1', glasses(360) + lab(400, 90, '3 tablespoons in each glass', 33) + g(el(0, 0, 44, 28, '#d5dde2') + rect(40, -8, 150, 16, '#d5dde2', 8), 300, 500) + lab(560, 510, '× 3', 36, RED))
save('setup.e1.2', glass(430, 480, '#e6ecea', '', False, 220, 300) + shell(430, 120, 1.1) + finger(408, 98, -24, .62) + finger(452, 98, 24, .62) + arr(430, 156, 430, 300) + g(rect(-150, -28, 130, 56, '#5b6f8a', 8) + poly([(-20, -28), (20, -44), (20, 44), (-20, 28)], '#5b6f8a'), 190, 410) + poly([(212, 368), (322, 350), (322, 470), (212, 452)], '#fff0a0') + lab(110, 490, 'torch', 28) + lab(640, 220, 'one piece|in each glass', 28) + lab(400, 560, 'Look closely at the shell. Is anything happening?', 28))
b = rect(70, 90, 660, 420, '#fff', 6) + line([(370, 90), (370, 510)], 3)
for i, (n, f) in enumerate(LIQ): b += line([(70, 160 + i * 70), (730, 160 + i * 70)], 3) + lab(220, 206 + i * 70, n.replace('|', ' '), 28)
save('setup.e1.3', b + lab(220, 136, 'Liquid', 30) + lab(550, 136, 'Bubbles?', 30) + g(pencil(0, 0, 150, 20), 560, 260, 1, 35) + lab(400, 560, 'Write: lots, a few, or none', 30))
save('setup.e1.4', glasses(400, True) + rect(30, 196, 740, 26, '#c79a5e', 5) + lab(250, 170, 'a piece of cardboard', 28) + circ(620, 110, 58, '#fff') + line([(620, 110), (620, 72)], 5) + line([(620, 110), (648, 124)], 5) + lab(400, 552, 'Leave them until the same time tomorrow.', 30))
save('setup.e1.5', rect(70, 90, 130, 34, '#9fb0bb', 8) + path('M170,90 L170,124 L204,124 L204,176 L238,176 L238,90Z', '#9fb0bb') + f'<rect x="210" y="180" width="22" height="200" fill="{WATER}"/>' + el(221, 396, 62, 36, '#d5dde2') + rect(-20, 388, 184, 16, '#d5dde2', 8) + shell(221, 388, .8) + lab(190, 500, 'Rinse the piece.', 30) + line([(400, 80), (400, 530)], 3) + finger(534, 300, -60, .75) + finger(656, 300, 60, .75) + shell(595, 296, 1.4) + lab(600, 440, 'Press it gently.|Is it hard, or does|it bend?', 30) + lab(200, 60, '1', 34, RED) + lab(600, 60, '2', 34, RED))
save('setup.e1.6', big(400, 130, '?', 100, RED) + ''.join(rect(36 + i * 148, 340, 136, 76, '#fff', 8) + lab(104 + i * 148, 372 if '|' in n else 388, n, 27) + el(104 + i * 148, 256, 60, 46, '#e8eef2') + shell(104 + i * 148, 256, 1) for i, (n, f) in enumerate(LIQ)) + lab(400, 500, 'Which pieces are still hard?|Which ones changed?', 30))
# the root test: 26 px for a centimetre
def block(cut=False): return el(400, 520, 300, 44, '#d5dde2') + rect(200, 330, 400, 176, DOUGH, 22)
def deep(x, c): return pencil(x, 334 + c * 27, 250)
def scale(x): return rect(x, 200, 54, 134, '#f7e7a8', 3) + ''.join(line([(x, 334 - i * 27), (x + 18, 334 - i * 27)], 3) + lab(x + 36, 342 - i * 27, str(i), 23) for i in range(5))
two = deep(310, 4) + deep(490, 1)
save('flow.e2', el(400, 520, 300, 44, '#d5dde2') + two + rect(200, 330, 400, 176, DOUGH, 22) + lab(400, 430, 'pretend gum (dough)', 30) + lead(165, 150, 296, 190) + lab(120, 130, 'pretend|teeth', 28))
save('setup.e2.0', el(210, 400, 170, 40, '#d5dde2') + rect(90, 220, 240, 176, DOUGH, 40) + lab(210, 318, 'dough', 32) + lab(210, 500, 'the gum', 32) + g(pencil(0, 0, 280), 720, 190, 1, -90).replace('rotate(-90)', 'rotate(-90)') + g(pencil(0, 0, 280), 720, 290, 1, -90) + lab(580, 390, 'two pencils,|the same length', 30) + lab(580, 500, 'two teeth', 32) + lab(400, 90, 'One goes in deep, one only a little.', 32))
save('setup.e2.1', block() + two + line([(262, 334), (262, 442)], 3) + line([(252, 334), (272, 334)], 3) + line([(252, 442), (272, 442)], 3) + lab(232, 398, '4', 28, RED) + lab(232, 426, 'cm', 24, RED) + line([(530, 334), (530, 361)], 3) + line([(520, 334), (540, 334)], 3) + line([(520, 361), (540, 361)], 3) + lab(566, 372, '1 cm', 25, RED)
     + line([(324, 300), (476, 300)], 3) + lab(400, 288, '5 cm apart', 25) + lab(400, 588, 'The dough is cut open here to show the points.', 25) + lab(130, 120, 'long|root', 30) + lab(660, 120, 'short|root', 30))
save('setup.e2.2', el(400, 520, 300, 44, '#d5dde2') + two + rect(200, 330, 400, 176, DOUGH, 22) + scale(516) + dashed([(478, 253), (560, 253)], RED) + lab(690, 236, '3 cm above|the dough', 27, RED) + hand(296, 253) + lab(400, 430, 'Tap gently and count', 30) + lab(130, 150, 'one finger', 28))
b = rect(60, 130, 680, 300, '#fff', 6) + ''.join(line([(60, y), (740, y)], 3) for y in (210, 320)) + ''.join(line([(x, 130), (x, 430)], 3) for x in (290, 440, 590))
save('setup.e2.3', b + ''.join(lab(x, 182, t, 28) for x, t in ((365, 'Try 1'), (515, 'Try 2'), (665, 'Try 3'))) + lab(175, 262, 'long root|(4 cm)', 28) + lab(175, 372, 'short root|(1 cm)', 28) + lab(400, 84, 'How many taps before it fell?', 32) + lab(400, 510, 'Compare the three numbers in each row.', 29))
# torch tour
m = path('M-34,24 Q0,16 34,24 Q34,58 0,60 Q-34,58 -34,24Z', '#7a2434') + rect(-20, 20, 18, 16, '#fff', 3) + rect(2, 20, 18, 16, '#fff', 3) + el(0, 42, 14, 9, '#f07f92')
save('setup.a1.0', face(250, 300, 2, eyes=False, mouth=m) + lab(250, 84, 'eyes shut', 30) + lab(600, 180, 'front teeth', 30) + path('M600,200 C690,230 720,330 610,400', 'none', 7, RED) + poly([(594, 412), (624, 412), (612, 384)], RED) + lab(600, 450, 'back teeth', 30) + lab(400, 560, 'Move your tongue slowly, one tooth at a time.', 29))
save('setup.a1.2', rect(60, 150, 680, 260, '#7a2434', 50) + row(110, 210, [(k, w, h) for k, w, h in G], .94) .replace(BLUE, ENA).replace(YEL, ENA).replace(ORG, ENA).replace(GRN, ENA) + f'<ellipse cx="356" cy="256" rx="82" ry="76" fill="none" stroke="{RED}" stroke-width="6"/>' + lab(400, 84, "A grown-up's top teeth, one side", 31) + line([(265, 330), (200, 450)], 3) + lab(190, 486, 'the pointed canine', 27) + line([(372, 334), (480, 450)], 3) + lab(560, 486, 'What do these two look like?', 27, RED) + lab(130, 386, 'front', 26, '#fff') + lab(670, 386, 'back', 26, '#fff'))
b = rect(40, 110, 470, 390, '#fff', 6) + lab(70, 156, 'me', 29, INK, 'start') + dashed([(80, 260), (470, 260)]) + line([(40, 305), (510, 305)], 3) + lab(70, 350, 'grown-up', 29, INK, 'start') + dashed([(80, 450), (470, 450)])
for i, (c, n) in enumerate(((BLUE, 'incisors'), (YEL, 'canines'), (ORG, 'premolars'), (GRN, 'molars'))): b += g(pencil(0, 0, 110, 22, c), 545, 160 + i * 95, 1, 90) + lab(600, 205 + i * 95, n, 27, INK, 'start')
save('setup.a1.3', b + lab(400, 70, 'Draw the teeth on these two lines', 31) + lab(275, 548, 'front on the left, back on the right', 26))
save('setup.a4.2', lab(400, 84, 'Put the first and the last day together', 31) + ''.join(rect(x, 180, 240, 200, '#fff', 8) + lab(x + 120, 160, t, 30) + big(x + 120, 310, '?', 80, '#9a93b0') for x, t in ((90, 'day 1'), (470, 'day 7'))) + arr(345, 280, 455, 280) + lab(400, 470, 'What is different now?', 32, RED))
b = rect(70, 150, 300, 26, '#8a6a3c', 12) + ''.join(line([(370, 156 + i * 4), (408, 144 + i * 10)], 3) for i in range(5)) + brush(590, 176, .6)
save('setup.a5.2', lab(220, 100, 'the twig', 31) + lab(600, 100, 'the toothbrush', 31) + b + line([(430, 80), (430, 500)], 3) + ''.join(lab(214, y, t, 27) + lab(618, y, t, 27) for y, t in ((270, 'Did it reach the back teeth?'), (350, 'How did it feel?'), (430, 'What happens to it later?'))).replace('font-size:27px', 'font-size:24px') + lab(400, 560, 'Say one good thing about each.', 30))
b = rect(40, 120, 330, 340, '#d5dde2', 24) + rect(64, 146, 282, 130, '#fff', 12) + rect(64, 296, 134, 140, '#fff', 12) + rect(212, 296, 134, 140, '#fff', 12)
b += ''.join(rect(430, 150 + i * 78, 36, 36, '#fff', 5) + lab(484, 177 + i * 78, t, 25, INK, 'start') for i, t in enumerate(('food we have at home', 'one sweet or sour|thing, or none', 'one crunchy vegetable|or fruit', 'a drink that is not sweet')))
save('setup.c1.1', lab(205, 90, 'my tiffin plan', 30) + lab(600, 90, 'the four rules', 30) + b + lab(205, 220, 'What goes here?', 28, '#7a7396') + lab(400, 540, 'Draw your plan, then tick the rules one by one.', 29))
save('setup.g1.2', ''.join(rect(60, 110 + i * 90, 680, 70, '#fff', 8) + lab(90, 155 + i * 90, f'Player {i+1}', 28, INK, 'start') + ''.join(circ(290 + k * 50, 145 + i * 90, 16, '#dbe7ef') for k in range(5)) for i in range(4)) + lab(400, 76, 'One dot for each point', 32) + lab(400, 530, 'The player with the most points wins.', 30))
TH = lambda d: g(rect(-46, -34, 92, 84, SKIN, 24) + rect(-40, -112, 30, 92, SKIN, 15) + ''.join(line([(-4, -12 + i * 20), (44, -12 + i * 20)], 3) for i in range(3)) + rect(-90, -28, 50, 72, TEAL, 8), 0, 0).replace('scale(1)', f'scale(1 {d})')
FL = rect(-90, -20, 50, 44, TEAL, 8) + rect(-50, -18, 130, 38, SKIN, 18) + rect(-30, -44, 50, 26, SKIN, 13)
save('setup.g2.1', ''.join(line([(x, 110), (x, 480)], 3) for x in (267, 533)) + g(TH(1), 145, 290, 1.15) + g(TH(-1), 412, 260, 1.15) + g(FL, 672, 290, 1.15) + lab(133, 450, 'helper', 32) + lab(400, 450, 'acid time', 32) + lab(667, 450, 'neither', 32) + lab(400, 72, 'Show one of these three signs', 32) + lab(400, 550, 'Then read the back of the card.', 29))
save('setup.g2.2', ''.join(g(h, 110, y, .62) + ''.join(rect(220 + i * 104, y - 62, 88, 116, '#fff', 8) + line([(236 + i * 104, y - 20), (292 + i * 104, y - 20)], 3) + line([(236 + i * 104, y), (292 + i * 104, y)], 3) for i in range(n)) for h, y, n in ((TH(1), 180, 5), (TH(-1), 330, 5), (FL, 480, 1))) + lab(400, 72, 'Sort the cards into three rows', 32) + lab(540, 490, 'Which acid time is the longest?', 27, RED))
b = ''.join(lab(150, 190 + i * 90, str(5 + i), 40) + line([(90, 215 + i * 90), (710, 215 + i * 90)], 3) + ''.join(line([(300 + k * 40, 155 + i * 90), (300 + k * 40, 200 + i * 90)], 7) for k in range(n)) for i, n in enumerate((0, 2, 1, 1)))
save('setup.p1.2', rect(70, 60, 660, 450, '#fff', 8) + lab(150, 112, 'Age', 30) + lab(470, 112, 'first tooth fell out', 30) + b + lab(400, 560, 'An example with 4 people: one mark for each person', 28))
# worksheets
num = lambda x, y, n: circ(x, y, 24, '#fff') + lab(x, y + 10, str(n), 28)
save('ws.ws-core.4', ground(300, 56) + section(400, 300, 1.08) + ''.join(line([(a, b), (c, d)], 3) + dot(c, d, 6) + num(a, b, n) for a, b, c, d, n in ((130, 130, 292, 130, 1), (130, 220, 322, 215, 2), (670, 160, 410, 250, 3), (670, 450, 474, 450, 4))))
save('ws.ws-stretch.10', lab(400, 84, "One side of a grown-up's top teeth", 31) + row(90, 200, G).replace(BLUE, ENA).replace(YEL, ENA).replace(ORG, ENA).replace(GRN, ENA) + ''.join(line([(x, {1: 312, 2: 326}.get(n, 290)), (x, 400)], 3) + num(x, 424, n) for x, n in ((125, 1), (255, 2), (354, 3), (507, 4))) + lab(110, 540, 'front', 28) + lab(680, 540, 'back', 28) + arr(190, 531, 600, 531, INK, 5))
# an Asian elephant's molar from above
b = path('M130,300 C130,210 220,190 400,190 C590,190 670,220 670,300 C670,380 580,400 400,400 C220,400 130,380 130,300Z', '#e9dcb8')
b += ''.join(rect(168 + i * 44, 222, 24, 152, ENA, 12) + rect(175 + i * 44, 234, 10, 128, DEN, 5, 'style="stroke-width:2"') for i in range(11))
save('expl.10.0', lab(400, 80, "An Indian elephant's molar, seen from above", 31) + b + lab(400, 150, 'hard ridges', 27) + line([(400, 160), (400, 236)], 3) + lab(400, 480, 'The ridges rub against the ridges of the other jaw.', 28) + lab(400, 540, '(not drawn at the real size)', 24))
# ------------------------------------------------ redrawn: an empty tiffin, and two game cards (molar, raw mango)
b = rect(60, 130, 450, 350, '#c3cad4', 30) + ''.join(rect(x, y, w, h, '#eef1f5', 14) + lab(x + w / 2, y + h / 2 + 26, '?', 74, '#8c86a6') for x, y, w, h in ((84, 154, 402, 142), (84, 312, 194, 144), (292, 312, 194, 144)))
b += path('M600,200 L690,200 L704,250 L704,470 L586,470 L586,250Z', '#dff0fa') + rect(604, 150, 82, 52, BLUE, 8) + lab(645, 380, '?', 74, '#8c86a6')
save('flow.c1', lab(400, 74, 'What will you pack?', 36) + b + lab(285, 540, 'an empty tiffin box', 29) + lab(645, 540, 'your drink', 29))
a = 150; b = ''.join(path(f'M{400 + d * 84 - 46},330 C{400 + d * 84 - 44},420 {400 + d * 96 - 22},500 {400 + d * 96},500 C{400 + d * 96 + 22},500 {400 + d * 84 + 44},420 {400 + d * 84 + 46},330Z', DEN) for d in (-1, 1))
b += path('M264,350 C254,300 248,260 248,216 C248,150 300,128 322,168 C340,126 384,126 400,170 C416,126 460,126 478,168 C500,128 552,150 552,216 C552,260 546,300 536,350 Q400,372 264,350Z', ENA) + ''.join(line([(x, y), (x, y + 34)], 3, 'stroke="#c9b98f"') for x, y in ((322, 180), (400, 182), (478, 180)))
save('card.molar', b)
b = path('M392,120 Q396,92 420,62', w=12, col='#7a5426') + path('M396,112 C310,96 228,190 222,300 C218,420 300,516 400,520 C470,522 560,470 574,392 C580,350 548,330 536,284 C516,190 480,118 396,112Z', '#7dbb4a') + path('M276,260 C284,210 310,176 342,160', w=12, col='#b9e08a') + path('M420,96 C470,50 540,60 578,104 C530,130 460,134 420,96Z', '#3f8a3a') + line([(430, 96), (556, 100)], 3)
save('card.mango', b)
