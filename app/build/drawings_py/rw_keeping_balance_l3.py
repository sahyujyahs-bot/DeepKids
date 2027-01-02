import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
RED, BLUE, GREEN, SKIN, HAIR, STEEL, CLAY, WATER, ORANGE, CREAM = '#d8402f', '#2f6fbf', '#3f9a4a', '#b0764d', '#2b2340', '#cfd6e0', '#c0683a', '#9fd0f0', '#f0922b', '#fffdf5'
def put(k, *b): open(f'{out}/{k}.svg', 'w').write(wrap(''.join(b)))
def g(b, x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
def arr(x1, y1, x2, y2, c=RED, w=6):  # arrow with a head of its own colour
    a = math.atan2(y2 - y1, x2 - x1); h = 9 + w * 1.6; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a); n = h * .6
    return f'<line x1="{x1}" y1="{y1}" x2="{bx}" y2="{by}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2},{y2} {bx - n * math.sin(a)},{by + n * math.cos(a)} {bx + n * math.sin(a)},{by - n * math.cos(a)}" fill="{c}"/>'
def bg(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def lines(x, y, rows, size=27, col=INK, a='middle', gap=1.2): return ''.join(big(x, y + i * size * gap, r, size, col, a) for i, r in enumerate(rows))
def limb(pts, c, w=20): return ''.join(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{k}" stroke-width="{v}" stroke-linecap="round" stroke-linejoin="round"/>' for k, v in ((INK, w + 7), (c, w)))
def drop(x, y, s=1, c='#6fb7e8'): return g(path('M0,-16 C4,-6 11,0 11,8 A11,11 0 0 1 -11,8 C-11,0 -4,-6 0,-16 Z', c, 3), x, y, s)
def sun(x, y, r=34): return ''.join(line([(x + (r + 9) * math.cos(i * math.pi / 4), y + (r + 9) * math.sin(i * math.pi / 4)), (x + (r + 24) * math.cos(i * math.pi / 4), y + (r + 24) * math.sin(i * math.pi / 4))], 5) for i in range(8)) + circ(x, y, r, '#ffd24a')
def moon(x, y): return path(f'M{x},{y-34} A34,34 0 1 0 {x+34},{y+12} A28,28 0 0 1 {x},{y-34} Z', '#f5efc8')
def kid(x, y, s=1, shirt=RED, arms='down', red=False, sweat=False, shake=False, sad=False, legs='stand'):
    b = ''
    if legs == 'stand': b += limb([(-20, -110), (-20, -12)], '#4a4f86', 24) + limb([(20, -110), (20, -12)], '#4a4f86', 24) + el(-26, -4, 20, 9, INK) + el(26, -4, 20, 9, INK)
    A = {'down': [[(-38, -200), (-56, -115)], [(38, -200), (56, -115)]], 'hug': [], 'out': [[(-38, -200), (-110, -215)], [(38, -200), (110, -215)]],
         'cheek': [[(-38, -200), (-56, -115)], [(38, -200), (70, -215), (38, -258)]], 'glass': [[(-38, -200), (-56, -115)], [(38, -200), (78, -180), (92, -215)]], 'cheeks': [[(-38, -200), (-72, -215), (-40, -256)], [(38, -200), (72, -215), (40, -256)]]}[arms]
    for p in A: b += limb(p, SKIN, 18)
    b += path('M-42,-212 Q0,-230 42,-212 L40,-100 L-40,-100 Z', shirt)
    if arms == 'hug': b += limb([(-42, -196), (-46, -158), (30, -164)], SKIN, 18) + limb([(42, -196), (46, -146), (-30, -150)], SKIN, 18)
    if arms in ('cheek', 'cheeks'): pass
    b += circ(0, -262, 42, SKIN) + path('M-42,-266 A42,42 0 0 1 42,-266 Q0,-292 -42,-266 Z', HAIR)
    b += dot(-14, -258, 4) + dot(14, -258, 4) + path('M-12,-238 Q0,-248 12,-238' if sad else 'M-12,-242 Q0,-230 12,-242', 'none', 3)
    if red: b += f'<ellipse cx="-27" cy="-246" rx="9" ry="6" fill="{RED}" opacity=".65"/><ellipse cx="27" cy="-246" rx="9" ry="6" fill="{RED}" opacity=".65"/>'
    for p in A if arms in ('cheek', 'cheeks') else []:
        if len(p) > 2: b += circ(*p[2], 11, SKIN)
    if sweat: b += drop(-54, -292, .8) + drop(56, -288, .8) + drop(-62, -250, .7)
    if shake: b += ''.join(path(f'M{k*66},-230 l{k*9},10 l{-k*9},10 l{k*9},10 l{-k*9},10', 'none', 4, BLUE) for k in (-1, 1))
    if arms == 'glass': b += g(path('M-14,-22 L14,-22 L10,20 L-10,20 Z', WATER, 3), 96, -234)
    return g(b, x, y, s)
def thermo(x, y, label, s=1, w=150): return g(rect(-w / 2, -32, w, 64, '#e9eef5', 14) + rect(-w / 2 + 14, -22, w - 28, 44, '#dff0d8', 6) + big(0, 10, label, 28), x, y, s)
def probe(x, y, label='?', L=90): return line([(x, y), (x, y + L)], 7) + thermo(x, y - 30, label, .8, 130)
def tumbler(x, y, s=1, f=STEEL): return g(path('M-50,-150 L50,-150 L40,0 L-40,0 Z', f) + el(0, -150, 50, 12, WATER), x, y, s)
def wrapped(x, y, c, wet=False, s=1):
    b = path('M-50,-150 L50,-150 L46,-90 L-46,-90 Z', STEEL) + el(0, -150, 50, 12, WATER) + path('M-52,-116 L52,-116 L60,0 L-60,0 Z', c) + rect(-54, -112, 108, 12, RED, 5)
    if wet: b += drop(-26, -60, .7) + drop(18, -40, .7) + drop(28, -76, .6)
    return g(b, x, y, s)
def plate(x, y, w=80): return el(x, y, w, 12, '#e6ebf1')
def fan(x, y, s=1): return g(limb([(0, -60), (0, 0)], '#9aa6b8', 12) + rect(-46, -6, 92, 16, TEAL) + circ(0, -130, 72, CREAM) + ''.join(el(0, -164, 17, 32, '#4fb0a5', 0, '') if k == 0 else f'<g transform="rotate({k*120} 0 -130)">{el(0, -164, 17, 32, "#4fb0a5")}</g>' for k in range(3)) + dot(0, -130, 9), x, y, s)
def matka(x, y, s=1, lid=False): return g(path('M-34,-150 L34,-150 Q34,-132 44,-124 C110,-100 96,0 40,0 L-40,0 C-96,0 -110,-100 -44,-124 Q-34,-132 -34,-150 Z', CLAY) + (el(0, -154, 50, 10, STEEL) if lid else el(0, -150, 34, 9, WATER)), x, y, s)
def pot(x, y, s=1, lid=False): return g(rect(-70, -130, 140, 130, STEEL, 14) + el(-76, -95, 8, 14, '#9aa6b8') + el(76, -95, 8, 14, '#9aa6b8') + (el(0, -132, 76, 11, '#e6ebf1') if lid else el(0, -130, 70, 13, WATER)), x, y, s)
def clock(x, y, t, r=36): return circ(x, y, r, CREAM) + line([(x, y), (x, y - r * .7)], 5) + line([(x, y), (x + r * .45, y)], 5) + big(x, y + r + 32, t, 26)
def table(y=470): return bg(0, y, 800, 600 - y, '#eac98a') + line([(0, y), (800, y)], 4)
def ring(items, col, title, back=RED, tag=None):  # four boxes going round clockwise
    P = [(215, 190), (585, 190), (585, 440), (215, 440)]; b = big(400, 62, title, 32)
    b += arr(372, 190, 428, 190, INK) + arr(585, 268, 585, 362, INK) + arr(428, 440, 372, 440, INK) + arr(215, 362, 215, 268, back, 9)
    for i, ((x, y), rows) in enumerate(zip(P, items)):
        b += rect(x - 150, y - 72, 300, 144, col[i], 18) + circ(x - 150, y - 72, 24, '#ffd24a') + big(x - 150, y - 62, str(i + 1), 28) + lines(x, y + 9 - (len(rows) - 1) * 17, rows, 27)
    return b + (lines(400, 560, tag, 27, back) if tag else '')
# ---------- hook and cards
def hook():
    b = bg(0, 0, 400, 600, '#ffe3a3') + bg(400, 0, 400, 600, '#c9dcf2') + bg(0, 480, 800, 120, '#e3cf9f') + line([(400, 0), (400, 600)], 4)
    b += sun(62, 90, 28) + moon(730, 90) + big(245, 60, 'May afternoon', 30) + big(590, 60, 'winter night', 30)
    for x, c, t, col in ((115, '#f08a5d', 'too hot to touch', RED), (505, '#d9ecfb', 'very cold', BLUE)):
        b += el(x, 440, 92, 30, c) + el(x, 436, 62, 17, c) + big(x, 515, 'steel plate', 26) + big(x, 548, t, 25, col)
    b += kid(300, 490, 1, ORANGE, sweat=True) + kid(695, 490, 1, ORANGE, 'hug', shake=True) + big(300, 530, '37° inside', 28) + big(695, 530, '37° inside', 28)
    return b
put('hook', hook())
put('intro', bg(0, 0, 400, 600, '#ffe3a3'), bg(400, 0, 400, 600, '#c9dcf2'), bg(0, 480, 800, 120, '#e3cf9f'), sun(90, 110, 44), moon(700, 110), kid(400, 540, 1.45, ORANGE), big(400, 330, '37°', 44), wrapped(150, 540, '#8fb8e8', True), wrapped(650, 540, CREAM))
put('intro.0', bg(0, 0, 400, 600, '#ffe3a3'), bg(400, 0, 400, 600, '#c9dcf2'), line([(400, 0), (400, 600)], 4), big(200, 56, 'too warm', 34), big(600, 56, 'too cold', 34), kid(200, 420, 1.05, ORANGE, red=True, sweat=True), kid(600, 420, 1.05, ORANGE, 'hug', shake=True),
    lines(200, 480, ['You sweat, and more blood', 'flows near your skin.'], 27), lines(600, 480, ['You shiver, and less blood', 'flows near your skin.'], 27))
put('expl.0.0', bg(0, 0, 400, 600, '#ffe3a3'), bg(400, 0, 400, 600, '#d5e6f6'), line([(400, 0), (400, 600)], 4), sun(75, 85), moon(735, 90),
    kid(200, 450, 1.05, TEAL, sweat=True), kid(600, 450, 1.05, TEAL, 'hug'), big(230, 75, 'air: 42°', 36, RED), big(570, 75, 'air: 8°', 36, BLUE),
    rect(85, 480, 230, 62, CREAM), rect(485, 480, 230, 62, CREAM), big(200, 522, 'inside: 37°', 32), big(600, 522, 'inside: 37°', 32))
def dial(x, y, name):
    def arc(a, b, c): 
        p = lambda r, t: (x + r * math.cos(math.radians(t)), y - r * math.sin(math.radians(t)))
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p(95, a), p(95, b), p(58, b), p(58, a)
        return path(f'M{x1:.1f},{y1:.1f} A95,95 0 0 0 {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} A58,58 0 0 1 {x4:.1f},{y4:.1f} Z', c)
    return arc(0, 60, '#f2a08a') + arc(60, 120, '#8fd08a') + arc(120, 180, '#a9cdf0') + line([(x, y), (x, y - 84)], 6) + dot(x, y, 10) + big(x, y + 44, name, 32) + big(x - 78, y + 32, 'too little', 23, BLUE, 'end') + big(x + 78, y + 32, 'too much', 23, RED, 'start')
put('expl.0.1', big(400, 58, 'green = just right', 32, GREEN), dial(205, 230, 'warmth'), dial(595, 230, 'water'), dial(205, 455, 'salt'), dial(595, 455, 'sugar'))
# who notices
put('expl.1.0', path('M250,600 L250,470 Q180,440 190,350 C120,250 190,90 340,90 C490,90 530,200 515,270 L545,330 L512,345 L512,400 Q505,430 440,425 L440,470 Q560,490 620,600 Z', '#c98f63'),
    path('M245,300 C205,220 250,130 345,128 C450,128 490,200 465,262 C440,300 380,280 350,300 C320,320 270,330 245,300 Z', '#f3b6bd'), line([(345, 128), (352, 180), (335, 215)], 3), line([(270, 190), (300, 205)], 3), line([(440, 190), (410, 210)], 3),
    el(372, 262, 26, 16, '#ffb02e'), limb([(590, 565), (480, 520), (380, 470), (345, 380), (365, 284)], '#ffe27a', 9), circ(590, 565, 14, RED), sun(735, 470, 30), arr(690, 500, 618, 548, ORANGE),
    lines(655, 232, ['hypothalamus', '(decides)'], 28), dashed([(545, 236), (402, 260)]), big(120, 500, 'nerve', 28), dashed([(165, 492), (360, 440)]), lines(655, 372, ['sensor in the skin', '(notices the heat)'], 27), dashed([(640, 412), (595, 545)]), big(130, 80, 'brain', 28), dashed([(168, 84), (270, 150)]))
put('expl.2.0', ring([['sensors notice:', 'too warm'], ['hypothalamus', 'decides:', 'cool down'], ['sweat glands act:', 'you sweat'], ['sensors check again:', 'just right yet?']], ['#ffe0cf', '#f9d3da', '#d5ebfb', '#fff1b8'], 'when you are too warm', RED, ['not yet: go round again · yes: stop sweating']))
put('expl.2.1', ring([['thermostat notices:', 'water not hot enough'], ['thermostat', 'decides: heat it'], ['heater acts:', 'switched on'], ['thermostat checks', 'again: hot enough?']], ['#d5ebfb', '#dfe5ee', '#ffe0cf', '#fff1b8'], 'in a geyser', RED, ['not yet: go round again · yes: heater off']))
def sw(x, n):
    b = bg(x, 430, 240, 170, '#c98f63') + line([(x, 430), (x + 240, 430)], 4)
    h = 150 if n < 3 else 120
    b += path(f'M{x+20},430 A100,{h} 0 0 1 {x+220},430 Z', '#d3ecfb')
    fast = [(70, 395), (120, 345), (165, 380), (105, 310)]; slow = [(50, 412), (95, 375), (140, 410), (190, 408), (130, 375)]
    if n == 3: slow = [(50, 412), (95, 385), (140, 410), (190, 410), (130, 365)]
    b += ''.join(dot(x + a, c, 12, BLUE) for a, c in slow)
    if n == 1: b += ''.join(dot(x + a, c, 12, ORANGE) for a, c in fast)
    if n == 2: b += ''.join(dot(x + a, c, 12, ORANGE) + arr(x + a, c - 16, x + a + e, c - 62, ORANGE, 4) for a, c, e in ((45, 250, -14), (95, 225, -6), (145, 225, 8), (195, 250, 16)))
    if n == 3: b += ''.join(arr(x + a, 520, x + a, 440, RED, 7) for a in (70, 120, 170))
    return b
put('expl.3.0', sw(15, 1), sw(280, 2), sw(545, 3), ''.join(circ(x, 50, 24, '#ffd24a') + big(x, 60, str(i), 28) for i, x in ((1, 135), (2, 400), (3, 665))),
    lines(135, 108, ['warm sweat', 'on your skin'], 26), lines(400, 108, ['the fast ones', 'fly off'], 26), lines(665, 108, ['the slow ones', 'are left: cooler'], 26), big(135, 530, 'skin', 28), big(400, 530, 'skin', 28), lines(665, 552, ['heat moves into', 'the drop'], 25),
    dot(70, 196, 11, ORANGE), big(90, 205, 'fast', 26, INK, 'start'), dot(170, 196, 11, BLUE), big(190, 205, 'slow', 26, INK, 'start'))
def skinv(x, w, n):
    b = bg(x, 250, 370, 270, '#f4c7b0') + bg(x, 250, 370, 40, '#c98f63') + line([(x, 250), (x + 370, 250)], 4) + line([(x, 290), (x + 370, 290)], 3)
    b += limb([(x + 20, 500), (x + 60, 380), (x + 120, 325), (x + 250, 325), (x + 310, 380), (x + 350, 500)], '#e0574a', w)
    for a in ((110, 185, 260) if n == 3 else (185,)): b += arr(x + a, 285 if n == 3 else 240, x + a, 130 if n == 3 else 190, RED, 10 if n == 3 else 5)
    return b
put('expl.4.0', skinv(15, 46, 3), skinv(415, 9, 1), big(200, 55, 'when you are hot', 32), big(600, 55, 'when you are cold', 32), big(200, 105, 'a lot of heat gets out', 27, RED), big(600, 105, 'only a little heat gets out', 27, RED), lines(200, 425, ['wide', 'blood vessel'], 27), lines(600, 425, ['narrow', 'blood vessel'], 27), big(65, 232, 'air', 26), big(465, 232, 'air', 26), big(400, 568, 'the brown strip is the top of your skin', 26))
def muscle(x, tight):
    w, h = (125, 62) if tight else (165, 34)
    b = el(x, 250, w, h, '#d9655a') + ''.join(path(f'M{x-w+18},{250} Q{x},{250+k*h*.9} {x+w-18},{250}', 'none', 3) for k in (-.9, 0, .9)) + el(x - w - 12, 250, 16, 9, CREAM) + el(x + w + 12, 250, 16, 9, CREAM)
    return b
put('expl.5.0', big(400, 62, 'a muscle when you shiver', 34), muscle(195, False), muscle(615, True), big(195, 340, 'loose and long', 30), big(615, 360, 'tight and short', 30), arr(385, 225, 462, 225, INK, 7), arr(462, 272, 385, 272, INK, 7), ''.join(path(f'M{x},175 q-14,-16 0,-32 q14,-16 0,-32', 'none', 6, RED) for x in (565, 615, 665)), big(690, 120, 'heat', 30, RED, 'start'), lines(400, 440, ['It goes back and forth many times', 'in every second, and makes heat each time.'], 29))
def curled(x, y): return g(path('M-85,0 Q-95,-120 -10,-135 Q70,-130 78,-50 Q80,0 60,0 Z', TEAL) + limb([(50, -18), (78, -78), (18, -60)], '#4a4f86', 26) + limb([(-20, -95), (62, -72), (66, -40)], SKIN, 18) + circ(8, -140, 42, SKIN) + path('M-34,-144 A42,42 0 0 1 50,-144 Q8,-170 -34,-144 Z', HAIR) + el(64, -4, 24, 10, INK) + dot(0, -134, 4) + dot(26, -134, 4) + path('M4,-116 Q13,-108 22,-116', 'none', 3), x, y)
put('expl.5.1', bg(0, 0, 800, 600, '#dcebf7'), kid(210, 490, 1.15, TEAL, 'out'), g(curled(0, 0), 600, 485, 1.15),
    ''.join(arr(*p, BLUE, 6) for p in ((20, 200, 75, 225), (20, 330, 130, 340), (20, 430, 160, 430), (400, 200, 345, 225), (400, 330, 290, 340), (400, 430, 262, 430), (90, 130, 135, 165), (330, 130, 285, 165))), ''.join(arr(*p, BLUE, 6) for p in ((455, 250, 505, 300), (440, 400, 492, 410), (770, 250, 715, 310), (775, 420, 715, 430))),
    big(210, 60, 'standing with arms out', 28), big(600, 60, 'curled up', 28), lines(210, 535, ['a lot of skin', 'touches the cold air'], 26), lines(600, 535, ['less skin', 'touches the cold air'], 26))
put('expl.6.0', kid(400, 500, 1.35, TEAL), lines(115, 90, ['water', 'coming in'], 30, BLUE), lines(685, 90, ['water', 'going out'], 30, RED), ''.join(arr(215, y, 312, y2, BLUE, 8) + big(130, y + 9, t, 29) for y, y2, t in ((200, 190, 'drinks'), (300, 265, 'food'))), ''.join(arr(488, y, 585, y + 5, RED, 8) + big(600, y + 14, t, 29, INK, 'start') for y, t in ((170, 'breath'), (290, 'sweat'), (400, 'pee'))), lines(400, 555, ['If more goes out than comes in, you get thirsty.'], 28))
put('expl.6.1', ring([['you sweat and', 'lose water'], ['your blood gets a', 'little too salty'], ['your brain notices:', 'you feel thirsty'], ['you drink: the salt', 'is just right again']], ['#d5ebfb', '#ffe0cf', '#f9d3da', '#d9f0d6'], 'when you have lost water', RED, ['drinking is the part that you have to do']))
def kidney(x, y, k): return g(path('M0,-52 C44,-52 46,52 0,52 C-20,52 -24,26 -6,8 Q0,0 -6,-8 C-24,-26 -20,-52 0,-52 Z', '#a8433b'), x, y, 1) if k > 0 else f'<g transform="translate({x} {y}) scale(-1 1)">' + path('M0,-52 C44,-52 46,52 0,52 C-20,52 -24,26 -6,8 Q0,0 -6,-8 C-24,-26 -20,-52 0,-52 Z', '#a8433b') + '</g>'
put('expl.7.0', path('M235,20 Q400,70 565,20 Q585,160 535,270 Q520,350 575,470 L590,600 L210,600 L225,470 Q280,350 265,270 Q215,160 235,20 Z', '#d9a27a'), ''.join(path(f'M400,{y} Q{400+k*70},{y-8} {400+k*110},{y+42}', 'none', 7, '#f1dfc6') for k in (-1, 1) for y in (90, 130, 170)), line([(400, 60), (400, 380)], 8, 'stroke="#f1dfc6"'),
    limb([(330, 262), (352, 350), (384, 470)], '#f0c95a', 8), limb([(470, 262), (448, 350), (416, 470)], '#f0c95a', 8), kidney(325, 250, -1), kidney(475, 250, 1), el(400, 498, 54, 42, '#f0c95a'),
    big(95, 245, 'kidney', 30), dashed([(145, 238), (282, 246)]), big(705, 245, 'kidney', 30), dashed([(655, 238), (518, 246)]), big(700, 385, 'tube', 30), dashed([(662, 378), (446, 380)]), big(95, 500, 'bladder', 30), dashed([(150, 492), (344, 498)]), big(95, 130, 'ribs', 30), dashed([(128, 122), (292, 138)]), big(400, 580, 'seen from the back', 26))
def jar(x, top, f): return path(f'M{x-85},{top} L{x+85},{top} L{x+85},440 L{x-85},440 Z', f) + path(f'M{x-88},150 L{x-88},443 L{x+88},443 L{x+88},150', 'none', 6) + el(x, 150, 88, 14, CREAM)
W8 = [(-55, 420), (-20, 395), (18, 418), (55, 396), (-52, 375), (50, 425), (-8, 424), (20, 378)]; W9 = [(-55, 405), (-20, 330), (18, 418), (55, 270), (-52, 240), (50, 360), (-5, 222), (15, 290)]
put('expl.7.1', jar(210, 355, '#d99a1e'), jar(590, 200, '#fbf0a8'), ''.join(dot(210 + a, b, 8, '#6b3f1d') for a, b in W8), ''.join(dot(590 + a, b, 8, '#6b3f1d') for a, b in W9), big(210, 90, 'you have had little water', 28), big(590, 90, 'you have had plenty', 28), lines(210, 495, ['little water: dark pee'], 28), lines(590, 495, ['a lot of water: pale pee'], 28), dot(292, 552, 8, '#6b3f1d'), big(312, 561, 'waste (8 in each)', 26, INK, 'start'))
def air(x, hum):
    b = bg(x, 110, 375, 330, CREAM) + bg(x, 440, 375, 90, '#c98f63') + line([(x, 440), (x + 375, 440)], 4)
    pts = [(60, 150), (190, 185), (310, 145)] if not hum else [(30 + 46 * i + (18 if j % 2 else 0), 140 + 46 * j) for i in range(7) for j in range(4)]
    b += ''.join(dot(x + a, c, 9, BLUE) for a, c in pts) + ''.join(path(f'M{x+a-34},440 A34,26 0 0 1 {x+a+34},440 Z', '#d3ecfb') for a in (75, 187, 300))
    for a in (75, 187, 300):
        b += arr(x + a - 14, 408, x + a - 14, 335, ORANGE, 6) if hum else arr(x + a - 14, 408, x + a - 14, 265, ORANGE, 6) + arr(x + a + 14, 408, x + a + 14, 265, ORANGE, 6)
        if hum: b += arr(x + a + 14, 335, x + a + 14, 406, BLUE, 6)
    return b
put('expl.8.0', air(15, 0), air(410, 1), big(200, 50, 'dry air', 32), big(600, 50, 'humid air', 32), big(200, 90, 'sweat dries fast', 27), big(600, 90, 'sweat dries slowly', 27), big(200, 495, 'skin', 28), big(600, 495, 'skin', 28), arr(40, 565, 90, 565, ORANGE), big(105, 574, 'water leaving the skin', 25, INK, 'start'), arr(430, 565, 480, 565, BLUE), big(495, 574, 'water landing back', 25, INK, 'start'))
def lying(x, y): return g(limb([(40, -20), (170, -14)], '#4a4f86', 26) + rect(-50, -44, 110, 44, '#f5f0e0', 14) + circ(-86, -26, 32, SKIN) + path('M-116,-36 A32,32 0 0 1 -74,-56 Q-98,-40 -116,-36 Z', HAIR) + dot(-84, -34, 3.5) , x, y)
put('expl.8.1', big(400, 54, 'if someone may have heatstroke', 32), ''.join(rect(x, 90, 245, 400, CREAM, 18) + circ(x + 34, 124, 22, '#ffd24a') + big(x + 34, 134, str(i + 1), 27) for i, x in enumerate((15, 278, 541))),
    rect(92, 170, 92, 170, INK, 16) + rect(102, 186, 72, 126, '#dff0ff', 6) + lines(138, 240, ['108', '112'], 30), lines(137, 395, ['Call 108 or 112', 'and get a', 'grown-up.'], 27),
    limb([(400, 330), (400, 210)], '#8a5a34', 16), el(400, 190, 92, 50, '#5fae4a'), g(lying(0, 0), 395, 345, .62), lines(400, 395, ['Move them', 'into the shade.'], 27),
    g(lying(0, 0), 650, 345, .66), rect(622, 312, 66, 26, WATER, 6), drop(640, 290, .9), drop(672, 290, .9), g(path('M0,0 Q-44,-40 0,-76 Q44,-40 0,0 Z', '#e0c36a') + line([(0, 0), (0, 34)], 6), 720, 262, 1, 25), lines(664, 395, ['Wet the skin', 'and clothes', 'and fan them.'], 27), lines(400, 538, ['Give nothing to drink if they', 'are confused or have fainted.'], 27, RED))
# ---------- animals
put('expl.9.0', bg(0, 470, 800, 130, '#dcc795'), path('M170,480 Q150,330 260,300 L470,300 Q520,300 525,370 L525,480 Z', '#c8965a'), limb([(210, 470), (210, 545)], '#c8965a', 26), limb([(480, 470), (480, 545)], '#c8965a', 26), limb([(180, 340), (110, 260)], '#c8965a', 16),
    path('M430,330 Q420,170 530,165 Q600,165 610,215 L700,238 Q722,262 690,282 L610,284 Q600,345 510,350 Z', '#c8965a'), path('M455,185 Q415,200 425,290 Q460,290 480,215 Z', '#8a5a34'), dot(570, 218, 8), el(704, 246, 14, 11, INK), path('M610,284 L690,282 L672,330 L618,318 Z', '#7a2f2a'), path('M635,300 Q680,300 676,350 Q668,400 642,384 Q622,352 635,300 Z', '#f28ba0'), ''.join(arr(x, 345, x + 16, 270, ORANGE, 5) for x in (712, 742)),
    big(400, 60, 'a panting dog', 34), lines(610, 105, ['water leaves the tongue', 'and takes heat away'], 26), big(690, 450, 'wet tongue', 28), dashed([(690, 422), (664, 385)]))
put('expl.9.1', path('M300,600 Q250,420 330,330 Q330,160 500,140 Q660,140 690,300 Q705,420 690,520 Q680,570 640,565 Q650,470 620,400 Q560,440 540,600 Z', '#aab0ba'), path('M395,170 Q210,120 170,260 Q160,400 270,450 Q370,430 420,330 Z', '#c3c8d0'), circ(585, 265, 9, INK), path('M610,395 Q600,470 560,490', 'none', 14, CREAM),
    limb([(420, 300), (330, 290), (235, 220)], RED, 8), limb([(330, 290), (225, 290)], RED, 7), limb([(235, 220), (205, 300), (255, 385), (330, 360), (425, 350)], '#5a8fd0', 8), limb([(225, 290), (215, 330)], '#5a8fd0', 7), arr(470, 292, 420, 300, RED, 8), arr(425, 350, 478, 362, '#2f6fbf', 8), big(545, 210, '', 20),
    ''.join(arr(x, y, x - 62, y - 24, ORANGE, 6) for x, y in ((180, 215), (160, 300), (185, 390))), big(85, 150, 'heat out', 28), big(400, 56, "an elephant's ear", 34), line([(30, 520), (75, 520)], 9, f'stroke="{RED}"'), big(82, 530, 'warm blood in', 23, INK, 'start'), line([(30, 562), (75, 562)], 9, 'stroke="#2f6fbf"'), big(82, 571, 'cooler blood out', 23, INK, 'start'))
def bee(x, y, s=1, blur=False): return g(el(-10, -24, 13, 24, '#e9f5ff', -25) + el(12, -24, 13, 24, '#e9f5ff', 25) + (''.join(path(f'M{k*34},-44 q{k*12},12 {k*6},30', 'none', 4, BLUE) for k in (-1, 1)) if blur else '') + el(0, 0, 32, 17, '#f0b429') + line([(-8, -16), (-8, 16)], 6) + line([(10, -16), (10, 16)], 6) + circ(-36, 0, 12, '#5b3a1e'), x, y, s)
hexs = ''.join(poly([(round(x + 36 * math.cos(math.radians(60 * k + 30)), 1), round(y + 36 * math.sin(math.radians(60 * k + 30)), 1)) for k in range(6)], '#f4cf6b') for j in range(8) for i in range(13) for x, y in [(20 + 62.4 * i + (31.2 if j % 2 else 0), 110 + 54 * j)])
put('expl.9.2', hexs, bg(0, 0, 800, 84, '#fff6e0'), big(400, 54, 'inside a hive on a very hot day', 32), bee(140, 250, 1.3), bee(200, 390, 1.3), bee(330, 290, 1.3), drop(82, 262, 1.1), drop(142, 404, 1.1), drop(272, 304, 1.1), drop(330, 410, 1.1), drop(240, 200, 1.1), bee(540, 240, 1.3, 1), bee(680, 330, 1.3, 1), bee(560, 420, 1.3, 1), rect(60, 505, 300, 62, CREAM), big(210, 546, 'drops of water', 28), rect(430, 505, 320, 62, CREAM), big(590, 546, 'fanning with wings', 28))
# ---------- goosebumps
def hair(x, up):
    b = bg(x, 330, 360, 220, '#f4c7b0') + (path(f'M{x},330 L{x+110},330 Q{x+180},255 {x+250},330 L{x+360},330 L{x+360},362 L{x},362 Z', '#c98f63') if up else bg(x, 330, 360, 32, '#c98f63') + line([(x, 330), (x + 360, 330)], 4))
    b += limb([(x + 180, 480), (x + 180, 150)], HAIR, 3) if up else limb([(x + 180, 480), (x + 230, 330), (x + 345, 215)], HAIR, 3)
    b += limb([(x + 180, 465), (x + 105, 395)], RED, 20) if up else limb([(x + 183, 468), (x + 130, 430), (x + 70, 368)], RED, 9)
    return b
put('expl.10.0', hair(20, 0), hair(420, 1), big(200, 60, 'warm', 34), big(600, 60, 'cold', 34), big(190, 110, 'the hair leans', 28), big(600, 110, 'the hair stands up', 28), big(100, 515, 'loose muscle', 26), dashed([(110, 488), (126, 440)]), big(505, 515, 'tight muscle', 26), dashed([(520, 488), (540, 436)]), big(725, 250, 'bump', 28), dashed([(685, 250), (635, 290)]), big(600, 582, 'skin', 26), big(200, 582, 'skin', 26))
def fur(x, kind):
    b = bg(x, 400, 240, 70, '#d9a05a' if kind < 2 else '#c98f63') + line([(x, 400), (x + 240, 400)], 4)
    if kind == 1: b = bg(x, 210, 240, 190, '#ffe0b0') + b
    if kind == 0: b = bg(x, 340, 240, 60, '#ffe0b0') + b + ''.join(path(f'M{x+a},400 q26,-50 76,-56', 'none', 6, '#a8692a') for a in range(2, 170, 13))
    if kind == 1: b += ''.join(path(f'M{x+a},400 q-4,-90 2,-190', 'none', 6, '#a8692a') for a in range(8, 240, 13))
    if kind == 2: b += ''.join(line([(x + a, 400), (x + a + 2, 335)], 3) for a in (40, 120, 200))
    return b
put('expl.10.1', fur(15, 0), fur(280, 1), fur(545, 2), big(400, 56, 'the orange part is still, warm air', 30, '#b5651d'), lines(135, 115, ['cat fur', 'lying flat'], 27), lines(400, 115, ['cat fur', 'standing up'], 27), lines(665, 115, ['our hair', 'standing up'], 27), lines(135, 510, ['a thin layer', 'of warm air'], 26), lines(400, 510, ['a thick layer', 'of warm air'], 26), lines(665, 510, ['almost no', 'warm air'], 26))
# ---------- cell
def pump(x, y, r): return g(rect(-26, -34, 52, 68, '#8f7cc8', 10), x, y, 1, r)
ins = [(300, 250), (345, 290), (330, 400), (440, 380), (470, 300), (430, 440), (400, 250), (290, 345)]; outp = [(90, 190), (110, 330), (80, 440), (700, 180), (720, 330), (690, 460), (540, 520), (270, 530), (560, 130)]
put('expl.11.0', bg(0, 0, 800, 600, '#eaf4fb'), circ(400, 340, 195, '#fde9c9').replace('class="o"', f'class="o" style="stroke-width:12;stroke:#c98f63"'), ''.join(dot(a, b, 11, GREEN) for a, b in ins), ''.join(dot(a, b, 11, ORANGE) for a, b in outp), pump(207, 340, 0), pump(593, 340, 0), arr(262, 340, 146, 340, ORANGE, 8), arr(655, 340, 535, 340, GREEN, 8),
    big(400, 54, 'one cell, drawn very large', 32), dot(40, 575, 11, ORANGE), big(60, 584, 'sodium', 27, INK, 'start'), dot(200, 575, 11, GREEN), big(220, 584, 'potassium', 27, INK, 'start'), big(655, 100, 'membrane', 28), dashed([(618, 112), (520, 185)]), big(95, 265, 'pump', 28), dashed([(125, 275), (184, 312)]), big(400, 345, 'inside', 30))
# ---------- opt cards
def tall(x, t, wet):
    h = 300 * (t - 10) / 40
    b = rect(x - 16, 130, 32, 330, CREAM, 16) + bg(x - 8, 450 - h, 16, h + 10, RED) + circ(x, 475, 30, RED) + ''.join(line([(x + 16, 450 - 75 * k), (x + 30, 450 - 75 * k)], 3) + (big(x + 38, 458 - 75 * k, str(10 + 10 * k), 23, INK, 'start') if k or not wet else '') for k in range(5))
    if wet: b += path(f'M{x-42},440 Q{x},430 {x+42},440 L{x+38},515 L{x-38},515 Z', WATER) + drop(x - 16, 480, .7) + drop(x + 16, 492, .7)
    return b
put('expl.15.0', big(400, 50, 'the air is 40° in all three', 32), tall(125, 40, 0), tall(390, 25, 1), tall(655, 38, 1), lines(135, 88, ['dry: 40°'], 25), lines(400, 88, ['wet, dry air: 25°'], 25), lines(665, 88, ['wet, damp air: 38°'], 25), lines(400, 560, ['The water in the cloth dries and cools the thermometer.'], 27))
put('expl.16.0', line([(90, 330), (740, 330)], 6), ''.join(circ(x, 330, 16, c) for x, c in ((110, BLUE), (200, GREEN), (690, ORANGE))), big(110, 385, '0 minutes', 26), lines(230, 420, ['about 1 minute'], 26), dashed([(200, 350), (215, 394)]), lines(680, 385, ['about 10 minutes'], 26), lines(110, 215, ['you', 'drink'], 29, BLUE), lines(265, 250, ['thirst is gone'], 29, GREEN), dashed([(235, 262), (205, 312)]), lines(660, 205, ['the water has', 'changed your', 'blood'], 29, '#b5651d'), big(400, 70, 'after you drink a glass of water', 32), lines(440, 510, ['Your brain stopped the thirst long before', 'your blood had changed.'], 28))
put('expl.17.0', ring([['the Earth gets', 'warmer'], ['more rain wears', 'away more rock'], ['less carbon dioxide', 'in the air'], ['the Earth', 'cools']], ['#ffe0cf', '#d5ebfb', '#e6ead8', '#d5e6f6'], 'the slow rock loop', RED, ['once round: hundreds of thousands of years']))
# ---------- game steps
def strip(y):
    C = ['#3c6fb5', '#5b93d8', '#93bdea', '#c3e0f7', '#6fb04a', '#f9cfae', '#f5a783', '#e5583f', '#c23327']
    return ''.join(rect(40 + 80 * i, y, 80, 80, C[i], 0) + big(80 + 80 * i, y + 52, str(i + 1), 32, 'white' if i in (0, 1, 7, 8, 4) else INK) for i in range(9))
put('setup.g1.3', big(400, 70, 'too cold or too hot to fix alone', 32), strip(280), circ(720, 235, 26, '#ffd24a'), circ(80, 235, 26, '#ffd24a'), path('M712,200 Q640,105 580,212', 'none', 7, RED), arr(582, 208, 560, 250, RED, 7), path('M88,200 Q160,105 220,212', 'none', 7, RED), arr(218, 208, 240, 250, RED, 7), big(160, 430, 'from 1 go to 3', 30), big(640, 430, 'from 9 go to 7', 30), lines(400, 510, ['First say what a grown-up', 'should do to help.'], 29))
def star(x, y, r=34): return poly([(round(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5), 1), round(y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5), 1)) for k in range(10)], '#ffd24a')
put('setup.g1.4', rect(50, 110, 700, 160, CREAM), rect(50, 320, 700, 160, CREAM), big(165, 200, 'player 1', 32), big(165, 410, 'player 2', 32), ''.join(star(320 + 95 * i, 190, 40) for i in range(4)), ''.join(star(320 + 95 * i, 400, 40) for i in range(3)), big(705, 202, '4', 40), big(705, 412, '3', 40), big(400, 550, 'the most stars wins', 30), big(400, 70, 'count your stars', 32))
put('setup.g2.2', bg(0, 480, 800, 120, '#e3cf9f'), kid(185, 540, 1.4, BLUE, 'out'), g(rect(-95, -38, 190, 76, '#bfe3a8') + big(0, 11, 'Just right!', 31), 355, 195), kid(520, 545, 1.05, ORANGE, 'cheeks'), kid(680, 545, 1.05, GREEN, 'cheeks'))
# ---------- tumbler test
def cloth(x, y, c, wet): return path(f'M{x-45},{y} Q{x-50},{y-50} {x},{y-46} Q{x+50},{y-50} {x+45},{y} Z', c) + (drop(x - 14, y - 18, .6) + drop(x + 16, y - 16, .6) if wet else '')
put('setup.e1.0', table(430), tumbler(200, 450), tumbler(560, 450), cloth(320, 455, '#8fb8e8', 1), cloth(680, 455, CREAM, 0), big(400, 200, '?', 90, RED), big(260, 520, 'wet cloth', 30), big(620, 520, 'dry cloth', 30), big(400, 80, 'Which one will cool faster?', 34))
put('setup.e1.2', table(440), fan(400, 440, 1.1), plate(160, 458), wrapped(160, 456, '#8fb8e8', True), plate(640, 458), wrapped(640, 456, CREAM), big(160, 515, 'wet cloth', 30), big(640, 515, 'dry cloth', 30), arr(385, 548, 170, 548, INK, 5), arr(415, 548, 630, 548, INK, 5), big(400, 585, 'the same distance', 26), lines(160, 250, ['same warm water'], 26), lines(640, 250, ['same warm water'], 26))
def summ(y, t, c): return big(400, y - 62, t, 30) + ''.join(rect(x, y - 40, 130, 80, c) for x in (70, 320, 590)) + big(260, y + 12, '-', 44) + big(520, y + 12, '=', 44)
put('setup.e1.4', summ(170, 'tumbler with the wet cloth', '#d5ebfb'), summ(390, 'tumbler with the dry cloth', CREAM), ''.join(lines(x, y, r, 25) for y in (240, 460) for x, r in ((135, ['number at', '0 minutes']), (385, ['number at', '20 minutes']), (655, ['degrees', 'it cooled']))))
put('setup.e1.5', ''.join(rect(x, 130, 240, 330, c, 16) + lines(x + 120, 185, t, 30) + ''.join(line([(x + 30, y), (x + 210, y)], 3) for y in (290, 340, 390)) for x, c, t in ((20, '#fff1b8', ['What I', 'think now']), (280, '#d5ebfb', ['What my', 'numbers show']), (540, '#d9f0d6', ['Why it', 'happened']))), big(400, 540, 'say it or write it', 30))
# ---------- my steady inside
def rows(y0, f): return ''.join(rect(300, y0 + 110 * i, 200, 74, CREAM) + big(280, y0 + 47 + 110 * i, t, 27, INK, 'end') + big(400, y0 + 49 + 110 * i, f, 36) for i, t in enumerate(('resting', 'just after running', 'after resting again')))
def fever(x, y, r=0): return g(path('M-120,-9 L-40,-22 L110,-26 Q130,0 110,26 L-40,22 L-120,9 Z', CREAM) + rect(-10, -16, 76, 32, '#dff0d8', 5) + circ(92, 0, 10, TEAL) + el(-122, 0, 12, 8, '#9aa6b8'), x, y, 1, r)
put('setup.e2.0', big(400, 70, 'you will measure three times', 32), rows(140, '?'), fever(662, 290, 0), lines(662, 380, ['fever', 'thermometer'], 27))
put('setup.e2.3', bg(0, 490, 800, 110, '#e3cf9f'), rect(235, 330, 150, 24, '#b98a4a', 4), limb([(248, 356), (248, 500)], '#b98a4a', 12), limb([(372, 356), (372, 500)], '#b98a4a', 12), rect(225, 170, 20, 180, '#b98a4a', 4), limb([(300, 320), (395, 322), (400, 480)], '#4a4f86', 26), el(412, 492, 24, 10, INK), kid(300, 440, 1, ORANGE, 'glass', legs='none'), clock(620, 190, '10 minutes', 60), big(600, 400, 'rest and sip water', 30))
put('setup.e2.4', big(400, 70, 'your three numbers', 32), ''.join(rect(x, 110, 190, 90, CREAM) + big(x + 95, 168, '?', 36) for x in (70, 305, 540)), ''.join(rect(x, 330, 160, 90, c) for x, c in ((60, '#ffe0cf'), (320, '#d5ebfb'), (580, '#fff1b8'))), big(270, 388, '-', 48), big(530, 388, '=', 48), big(140, 465, 'the highest', 27), big(400, 465, 'the lowest', 27), lines(660, 465, ['how much your', 'inside changed'], 27))
# ---------- matka test
put('setup.e3.1', bg(0, 0, 800, 470, '#e7eee4'), table(470), rect(50, 50, 270, 200, '#bfe0f5', 4), line([(185, 50), (185, 250)], 5), ''.join(path(f'M350,{y} q30,-20 60,0 q30,20 60,0', 'none', 5, BLUE) for y in (110, 150, 190)), big(415, 75, 'a little wind', 26), matka(260, 500, 1.15, 1), pot(540, 500, 1.15, 1), clock(660, 130, '3 hours', 60), big(400, 560, 'in the shade, covered', 30))
def hand(x, y, k=1): return f'<g transform="translate({x} {y}) scale({k} 1)">' + limb([(-120, 30), (-60, 14)], ORANGE, 34) + limb([(-46, 10), (-20, 4)], SKIN, 30) + ''.join(limb([(-18, -12 + 11 * i), (22, -16 + 11 * i)], SKIN, 8) for i in range(4)) + '</g>'
put('setup.e3.2', table(470), matka(260, 500, 1.3), pot(560, 500, 1.3), probe(260, 215, '?', 100), probe(560, 232, '?', 100), hand(150, 410), hand(675, 420, -1), big(400, 60, 'Measure both, and feel both.', 32), big(260, 550, 'matka', 30), big(560, 550, 'steel pot', 30))
put('setup.e3.3', matka(200, 430, 1.5), big(200, 490, 'the matka', 30), big(400, 330, '?', 90, RED), kid(610, 450, 1.15, ORANGE), big(620, 490, 'your skin on a hot day', 28), big(400, 70, 'Are they doing the same thing?', 32))
# ---------- other activities
put('setup.a1.1', bg(0, 500, 800, 100, '#e3cf9f'), rect(470, 90, 250, 420, '#d8ecf2', 16), kid(250, 540, 1.25, '#d6455a', 'cheek'), f'<g opacity=".55">{kid(595, 500, 1.05, "#d6455a", "cheek")}</g>', big(595, 65, 'mirror', 30), big(250, 70, 'What is different?', 32))
def press(x, y):  # a hand with one finger, and a thumb pressing the tip
    return limb([(x - 150, y + 20), (x - 60, y + 14)], SKIN, 66) + limb([(x - 40, y), (x + 110, y)], SKIN, 34) + limb([(x + 190, y - 130), (x + 122, y - 34)], '#8e5a38', 36) + arr(x + 50, y - 120, x + 92, y - 40, RED, 7)
def bowl(x, y, ice): return path(f'M{x-120},{y} Q{x-100},{y+110} {x},{y+110} Q{x+100},{y+110} {x+120},{y} Z', STEEL) + el(x, y, 120, 22, WATER) + (''.join(rect(x + a, y - 18, 30, 26, CREAM, 5) for a in (-88, -48, 62)) if ice else '') + limb([(x + 20, y - 130), (x + 10, y - 50)], SKIN, 36) + ''.join(limb([(x - 8 + 12 * i, y - 46), (x - 12 + 13 * i, y - 4)], SKIN, 8) for i in range(4))
put('setup.a2.0', line([(400, 40), (400, 560)], 3), big(200, 60, '1  warm hand', 32), g(press(0, 0), 183, 280, .88), lines(200, 430, ['Press for 3 seconds.', 'Let go and count.'], 28), big(600, 60, '2  other hand', 32), bowl(600, 290, 1), lines(600, 460, ['In cold water', 'for 1 minute, then dry it.'], 28))
put('setup.a2.1', big(400, 70, 'now the cold hand', 34), press(190, 290), lines(200, 430, ['Press for 3 seconds', 'and let go.'], 28), arr(390, 290, 450, 290, INK, 8), limb([(480, 310), (560, 304)], SKIN, 66), limb([(590, 290), (730, 290)], SKIN, 34), big(600, 200, 'how many seconds?', 30, RED), lines(600, 430, ['Count until the', 'colour is back.'], 28))
put('setup.a2.2', line([(400, 40), (400, 560)], 3), big(200, 60, '1  warm it', 32), bowl(200, 290, 0), lines(200, 460, ['In warm water (not hot)', 'for 1 minute, then dry it.'], 28), big(600, 60, '2  test again', 32), g(press(0, 0), 590, 280, .88), lines(600, 430, ['Press for 3 seconds.', 'Let go and count.'], 28))
def arm(x, y, w=200): return rect(x, y, w, 64, SKIN, 30)
put('setup.a5.0', ''.join(line([(x, 60), (x, 540)], 3) for x in (267, 533)), ''.join(big(x, 70, t, 30) for x, t in ((133, '1  look'), (400, '2  wipe'), (667, '3  cool'))), arm(25, 300, 220), ''.join(line([(x, 304), (x + 12, 290)], 3) for x in range(45, 235, 14)), circ(135, 300, 56, '#ffffff').replace('fill="#ffffff"', 'fill="#eaf6ff" fill-opacity=".55"'), limb([(176, 342), (222, 394)], '#4d4660', 12),
    arm(292, 300, 220), rect(350, 262, 100, 62, WATER), arr(360, 235, 440, 235, RED, 5), big(400, 400, 'damp cloth', 28), arm(545, 300, 85), fan(735, 430, .8), arr(672, 330, 638, 330, BLUE, 5), lines(667, 490, ['slow fan,', '30 seconds'], 28), big(133, 440, 'then look again', 26), big(133, 405, '', 20))
def dia(y, t): return big(150, y + 9, t, 27, INK, 'end') + ''.join(circ(205 + 62 * i, y, 24, CREAM) + big(205 + 62 * i, y + 9, str(i + 1), 26) for i in range(5)) + rect(560, y - 32, 90, 64, CREAM)
put('setup.p1.1', rect(15, 20, 770, 560, '#ffffff', 6), big(400, 75, 'Day ___', 34), big(150, 145, 'cups', 27, INK, 'end'), rect(180, 108, 470, 62, CREAM), ''.join(line([(205 + 22 * i, 122), (205 + 22 * i, 156)], 5) for i in range(3)), big(330, 232, 'how thirsty?', 27), big(605, 232, 'colour', 27), dia(300, 'morning'), dia(390, 'afternoon'), dia(480, 'evening'), lines(400, 550, ['1 = not at all thirsty, 5 = very thirsty'], 26))
# ---------- pictures at the head of things
put('flow.e1', table(450), fan(140, 450, 1.1), tumbler(330, 470), tumbler(480, 470), cloth(610, 478, '#8fb8e8', 0), cloth(720, 478, CREAM, 0), probe(480, 195, '', 110))
put('flow.e2', kid(260, 530, 1.4, ORANGE), fever(560, 250, -12), big(560, 380, '?', 90, RED))
put('flow.e3', table(460), matka(250, 490, 1.5), pot(560, 490, 1.5))
put('flow.p1', ''.join(rect(75 + 130 * i, 90, 130, 110, c, 4) for i, c in enumerate(('#fdf6c4', '#fbe98a', '#f6d33f', '#dfa31c', '#b0730f'))), tumbler(220, 500, 1.3, '#e6ebf1'), rect(400, 270, 300, 240, '#ffffff', 6), big(550, 320, 'my cups', 30), ''.join(line([(445 + 26 * i, 360), (445 + 26 * i, 410)], 6) for i in range(5)), ''.join(line([(445, y), (655, y)], 3) for y in (440, 475)))
put('term.16', bg(0, 0, 800, 600, '#dbe5ec'), ''.join(dot(30 + 58 * i + (29 if j % 2 else 0), 40 + 52 * j, 7, '#5f9fd6') for i in range(14) for j in range(10)), line([(0, 130), (800, 130)], 5), path('M280,130 L180,210 L225,270 L275,235 L275,440 L525,440 L525,235 L575,270 L620,210 L520,130 Q400,180 280,130 Z', CREAM), ''.join(drop(x, y, 1.1) for x, y in ((330, 260), (460, 300), (380, 380), (480, 400))), rect(60, 490, 680, 80, CREAM), big(400, 541, 'blue dots: water that is already in the air', 29))
put('story.0', bg(0, 0, 800, 600, '#ecd6a8'), poly([(560, 0), (800, 0), (800, 480), (660, 480)], '#f8ebb8'), bg(0, 480, 800, 120, '#cfa878'), ''.join(rect(260 + 72 * i + (-36 if j else 0), 470 + 34 * j, 72, 34, '#b8523c', 3) for j in range(2) for i in range(4 if j == 0 else 5)), matka(404, 472, 1.9), plate(404, 184, 100), g(path('M-46,0 L46,0 L36,-90 L-36,-90 Z', STEEL) + el(0, -90, 36, 8, '#e6ebf1'), 404, 182))
put('roots.0', bg(0, 0, 800, 600, '#eef3e4'), sun(75, 85), moon(725, 95), kid(400, 590, 1.25, '#8a3f4f', legs='none'), el(400, 236, 13, 8, '#ffb02e'), ''.join(path(d, 'none', 7, ORANGE) for d in ('M520,150 Q640,200 655,290', 'M610,475 Q430,600 240,533', 'M215,455 Q130,330 250,190')), arr(655, 285, 655, 318, ORANGE, 8), arr(250, 538, 205, 515, ORANGE, 8), lines(400, 75, ['your brain decides'], 30), lines(665, 365, ['your skin sweats', 'or your muscles', 'shiver'], 28), lines(130, 480, ['sensors', 'notice'], 28), arr(238, 205, 262, 178, ORANGE, 8))
def petal(r, h, w, c): return f'<g transform="rotate({r} 400 380)">' + path(f'M400,390 Q{400-w},{390-h*.55} 400,{390-h} Q{400+w},{390-h*.55} 400,390 Z', c) + '</g>'
put('expl.11.1', bg(0, 0, 800, 600, '#26365e'), moon(690, 90), bg(0, 400, 800, 200, '#3f7f9c'), el(190, 480, 130, 30, '#4f9a55'), el(620, 510, 140, 32, '#4f9a55'), ''.join(petal(r, 190, 62, '#f4a9c4') for r in (-72, 72, -48, 48)), ''.join(petal(r, 215, 66, '#f9c6d8') for r in (-24, 24, 0)), ''.join(petal(r, 120, 46, '#fbdbe6') for r in (-40, 40, -14, 14)), big(400, 68, 'a sacred lotus at night', 32, 'white'), big(140, 190, 'air: 10°', 32, '#bcd9f5'), big(660, 250, 'flower:', 30, '#ffd9a0'), big(660, 290, '30° to 36°', 30, '#ffd9a0'), line([(590, 280), (480, 310)], 4, 'stroke="#ffd9a0"'))
put('spot.1', bg(0, 480, 800, 120, '#e3cf9f'), rect(120, 130, 300, 360, '#dfe5ee', 12), rect(150, 160, 240, 230, '#8a97a8', 8), ''.join(line([(158, 180 + 27 * i), (382, 180 + 27 * i)], 5, 'stroke="#f4f6fa"') for i in range(8)), rect(70, 160, 50, 230, '#d6b25e', 4), ''.join(line([(78, 172 + 22 * i), (112, 184 + 22 * i)], 4, 'stroke="#8a6a2a"') for i in range(10)), ''.join(drop(95, y, .7) for y in (210, 280, 350)), ''.join(path(f'M435,{y} q30,-18 60,0 q30,18 60,0', 'none', 6, BLUE) for y in (220, 280, 340)), kid(670, 540, 1.1, ORANGE), big(90, 110, 'wet pad', 28), big(495, 180, 'cooler air', 28), dashed([(95, 122), (95, 156)]), big(270, 450, 'desert cooler', 28))
put('flow.a2', g(bowl(0, 0, 1), 215, 290, 1.5), limb([(245, 95), (240, 130)], ORANGE, 66), path('M415,290 Q445,455 595,455 Q745,455 775,290 Z', STEEL), el(595, 290, 180, 33, WATER), big(215, 520, 'cold water', 32), big(595, 520, 'warm, not hot', 32))
