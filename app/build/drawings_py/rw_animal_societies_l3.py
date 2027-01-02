"""Animal societies L3, redrawn: python3 app/build/drawings_py/rw_animal_societies_l3.py <out dir> writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, arrow
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big, TEAL
OUT = sys.argv[1]
PINK, SKIN, GREY, RED, ORANGE, BLUE = '#d6409f', '#b9784e', '#a3a3b3', '#d9362b', '#f29a3c', '#8fc7ea'
FLOOR, WALL, GRASS, SAND, PAPER, WATER = '#e2c793', '#f3e7cf', '#b9cf7f', '#dcc48a', '#fffdf3', '#bfe0f2'
def save(k, *b): open(os.path.join(OUT, k + '.svg'), 'w').write(wrap(''.join(b)))
def at(b, x, y, s=1, flip=False, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def bg(y, top=WALL, low=FLOOR): return f'<rect width="800" height="600" fill="{top}"/><rect y="{y}" width="800" height="{600 - y}" fill="{low}"/>' + thin(0, y, 800, y)
def full(f): return f'<rect width="800" height="600" fill="{f}"/>'
def lab(x, y, s, size=25, a='middle', col=INK): return big(x, y, s, size, col, a)
def q(x, y, size=80): return big(x, y, '?', size, RED)
def point(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 5)
# animals, all facing right; (0, 0) is the middle of the body
def elephant(x, y, s=1, flip=False, tusk=0, f=GREY, torn=False, up=False):
    b = path('M-108,-20 Q-128,10 -122,44', w=5) + el(-122, 48, 5, 9, INK)
    b += ''.join(rect(a, 18, 34, 76, f if i % 2 == 0 else '#8b8b9c', 9) for i, a in ((1, -58), (1, 26), (0, -98), (0, 62)))
    b += path('M-112,20 Q-122,-78 -10,-82 Q70,-84 100,-40 L100,36 Q0,62 -106,44Z', f)
    if up: b += path('M84,-64 Q140,-86 158,-40 Q176,-34 184,-70 Q186,-96 172,-112 L192,-122 Q214,-96 208,-60 Q198,4 150,6 Q96,12 84,-10Z', f)
    else: b += path('M84,-64 Q150,-86 164,-22 Q170,40 156,84 L138,84 Q146,30 126,10 Q92,12 84,-10Z', f)
    b += path('M58,-66 Q106,-86 112,-34 Q106,22 72,24 Q36,-4 58,-66Z' if not torn else 'M58,-66 Q106,-86 112,-34 L100,-20 L107,-8 Q100,22 72,24 Q36,-4 58,-66Z', '#bdbdca') + dot(134, -38, 5)
    if tusk: b += path(f'M140,6 Q{146 + tusk * .5},{14 + tusk * .3} {144 + tusk},{4 + tusk * .1}', w=12) + path(f'M140,6 Q{146 + tusk * .5},{14 + tusk * .3} {144 + tusk},{4 + tusk * .1}', w=6, col='#fff8e8')
    return at(b, x, y, s, flip)
def ant(x, y, s=1, rot=0, f='#3b2b2b', load=None):
    b = ''.join(f'<polyline points="{a},0 {c},{m * 20} {e},{m * 36}" fill="none" stroke="{f}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' for a, c, e in ((-6, -14, -28), (0, 2, -2), (6, 18, 28)) for m in (1, -1))
    b += f'<ellipse cx="-33" cy="0" rx="22" ry="14" fill="{f}"/><ellipse cx="0" cy="0" rx="13" ry="9" fill="{f}"/><circle cx="23" cy="0" r="12" fill="{f}"/>'
    b += ''.join(f'<polyline points="30,{m * 6} 42,{m * 17} 56,{m * 12}" fill="none" stroke="{f}" stroke-width="3" stroke-linecap="round"/>' for m in (1, -1))
    if load: b += f'<circle cx="44" cy="0" r="9" fill="{load}" stroke="{INK}" stroke-width="2"/>'
    return at(b, x, y, s, False, rot)
def trail(pts, w, n=0, s=.5, back=False, col=PINK):  # a scent trail with n ants walking on it
    b = f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="1 {w * 1.7}"/>'
    seg = [(p, r, math.dist(p, r)) for p, r in zip(pts, pts[1:])]; tot = sum(x[2] for x in seg)
    for i in range(n):
        d = tot * (i + .5) / n
        for p, r, l in seg:
            if d <= l: break
            d -= l
        k = d / l; a = math.degrees(math.atan2(r[1] - p[1], r[0] - p[0]))
        b += ant(p[0] + (r[0] - p[0]) * k, p[1] + (r[1] - p[1]) * k, s, a + (180 if i % 3 == 1 or back else 0))
    return b
def wolf(x, y, s=1, flip=False, f='#b08a5e', howl=False, teeth=False, pup=False):
    b = path('M-84,-14 Q-124,0 -128,48 Q-104,44 -80,10Z', f)
    b += ''.join(path(f'M{a},6 L{a + 20},6 L{a + 15},74 L{a + 20},82 L{a + 2},82 L{a + 3},60Z', c) for a, c in ((-52, '#8f6e48'), (34, '#8f6e48'), (-80, f), (54, f)))
    b += path('M-90,-10 Q-84,-40 -20,-36 Q40,-44 82,-34 L84,8 Q40,34 -10,20 Q-60,30 -86,16Z', f)
    if howl: b += path('M50,-32 Q60,-80 92,-112 L112,-150 L122,-142 L118,-106 Q120,-70 84,-10Z', f) + poly([(74, -92), (52, -104), (82, -112)], f) + path('M112,-150 L110,-120', w=3) + path('M92,-102 q6,4 12,0', w=3)
    else:
        b += path('M58,-34 L78,-74 Q96,-92 118,-80 L160,-58 Q166,-48 156,-44 L120,-38 Q104,-4 82,8Z', f) + poly([(80, -76), (82, -112), (102, -84)], f) + dot(120, -66, 4) + el(160, -54, 6, 5, INK)
        if teeth: b += path('M124,-46 L154,-44 L148,-32 L124,-38Z', '#fff') + ''.join(thin(a, -46, a + 3, -38, INK, 2) for a in (130, 138, 146))
    return at(b, x, y, s * (.55 if pup else 1), flip)
def head(x, y, s=1, old=False, kind='girl'):
    hair = '#d5d5dc' if old else '#2a2230'
    b = (circ(0, -46, 15, hair) if kind == 'woman' else '') + ((circ(-37, 2, 14, hair) + circ(37, 2, 14, hair)) if kind == 'girl' else '') + circ(0, 0, 38, SKIN)
    b += path('M-38,0 Q-38,-40 0,-40 Q38,-40 38,0 Q20,-22 0,-22 Q-20,-22 -38,0Z', hair) + dot(-13, 4, 4) + dot(13, 4, 4) + path('M-11,18 Q0,26 11,18', w=3)
    return at(b, x, y, s)
def child(x, y, s=1, f=ORANGE, arms='', kind='girl'): return at(path('M-44,140 Q-46,44 0,40 Q46,44 44,140Z', f) + arms, x, y, s) + head(x, y, s, kind=kind)
def arm(d): return path(d, w=24) + path(d, w=17, col=SKIN)
def hand(x, y, s=1, rot=0):  # a hand with one finger pointing down; (0, 0) is the finger tip
    return at(rect(-26, -152, 56, 44, ORANGE, 8) + rect(-22, -112, 48, 62, SKIN, 16) + rect(-12, -66, 18, 66, SKIN, 9) + ''.join(rect(a, -66, 13, 26, SKIN, 6) for a in (6, 16)), x, y, s, False, rot)
def pencil(x, y, s=1, rot=0): return at(poly([(0, 0), (-10, -26), (10, -26)], '#f0d6a8') + rect(-10, -116, 20, 90, '#f2c13d', 1) + rect(-10, -130, 20, 16, '#e88', 3) + dot(0, -3, 3), x, y, s, False, rot)
def sheet(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 6)
def slip(x, y, t='', w=92, h=52, f='#fff'): return rect(x - w / 2, y - h / 2, w, h, f, 4) + (lab(x, y + 9, t, 25) if t else '')
def drop(x, y, r=40, f='#a8dcf5'): return el(x, y, r, r * .62, f) + el(x - r * .35, y - r * .25, r * .22, r * .1, '#fff', -20, 'style="stroke-width:0"')
def clock(x, y, r, frac=None):
    b = circ(x, y, r, '#fff')
    if frac: a = frac * 2 * math.pi; b += path(f'M{x},{y} L{x},{y - r + 4} A{r - 4},{r - 4} 0 {int(frac > .5)} 1 {x + (r - 4) * math.sin(a)},{y - (r - 4) * math.cos(a)}Z', '#f6b0a6')
    return b + ''.join(thin(x + (r - 9) * math.sin(k * math.pi / 6), y - (r - 9) * math.cos(k * math.pi / 6), x + (r - 3) * math.sin(k * math.pi / 6), y - (r - 3) * math.cos(k * math.pi / 6), INK, 3) for k in range(12))
def laddu(x, y, r=36): return circ(x, y, r, '#f0a22e') + ''.join(dot(x + a * r, y + c * r, 3, '#b86f12') for a, c in ((-.4, -.3), (.2, -.5), (.5, .1), (-.1, .1), (-.5, .4), (.2, .55)))
def coin(x, y, r=24): return circ(x, y, r, '#c9ccd4') + lab(x, y + 9, '₹1', 23)
def pigeon(x, y, s=1, flip=False, fly=False):
    b = path('M-34,2 L-62,10 L-36,14Z', '#6f7a8c') + el(0, 4, 38, 20, '#8793a6') + circ(36, -12, 13, '#5d7f86') + poly([(48, -12), (60, -7), (47, -5)], INK) + dot(39, -15, 3)
    b += path('M-10,-4 L-30,-58 L26,-4Z', '#a9b3c4') + path('M4,-2 L20,-60 L30,0Z', '#a9b3c4') if fly else el(-6, 2, 26, 12, '#a9b3c4', 8) + thin(-4, 24, -4, 36, RED, 4) + thin(8, 24, 8, 36, RED, 4)
    return at(b, x, y, s, flip)
def books(x, y, n=4, w=150): return ''.join(rect(x, y - 38 * (i + 1), w, 38, c, 4) + thin(x + 12, y - 38 * i - 12, x + w - 12, y - 38 * i - 12, INK, 2) for i, c in zip(range(n), ('#d65f45', TEAL, '#8d6fd1', '#f2c13d')))
def clip(x, y, rot=0, s=1): return at(f'<path d="M-22,-8 L20,-8 Q28,0 20,8 L-16,8 Q-24,2 -16,-2 L14,-2" fill="none" stroke="#6b7690" stroke-width="5" stroke-linecap="round"/>', x, y, s, False, rot)
def dicedots(x, y, r=40): return rect(x - r, y - r, 2 * r, 2 * r, '#fff', 12) + dot(x - 20, y - 20, 7) + dot(x, y, 7) + dot(x + 20, y + 20, 7)

# opening and cards
save('hook', bg(230), rect(-10, 200, 820, 30, '#d9b98a', 0), *(ant(a, 290 + (i % 2) * 8, .72, 180 if i % 3 == 1 else 0) for i, a in enumerate((60, 175, 290, 405, 520, 635, 745))), drop(420, 475, 74), ant(298, 480, .8, 0), lab(620, 485, 'one drop of', 27), lab(620, 517, 'sugar water', 27), lab(150, 560, 'one ant has found it', 27), thin(190, 532, 262, 500))
save('expl.0', full(WALL), rect(-10, 330, 400, 300, SAND, 0), rect(410, 330, 400, 300, GRASS, 0), thin(400, 0, 400, 600, INK, 5), lab(200, 60, 'a crowd', 32), lab(600, 60, 'a society', 32),
     *(dot(120 + (i * 37) % 190, 470 + (i * 23) % 70, 4, '#a8742a') for i in range(24)), pigeon(110, 430, .9), pigeon(250, 440, .9, True), pigeon(90, 530, .9), pigeon(290, 540, .9, True), pigeon(190, 500, .8), pigeon(90, 200, .9, True, True), pigeon(300, 170, .9, False, True), pigeon(220, 270, .8, False, True),
     lab(200, 105, 'they came for the grain', 24), lab(600, 105, 'they stay together', 24), elephant(560, 330, 1.05), elephant(620, 480, .5), elephant(500, 500, .42))
save('expl.0.0', bg(330, '#dbe9ef', GRASS), elephant(190, 285, .95, True), elephant(610, 285, .95), elephant(392, 380, .42), elephant(412, 460, .36, True), elephant(205, 435, .85, True), elephant(595, 435, .85), lab(400, 60, 'grown-ups on the outside', 28), lab(400, 575, 'calves in the middle', 28), arrow(310, 76, 220, 170), arrow(490, 76, 580, 170), arrow(400, 546, 404, 506))
save('expl.1.0', bg(300, '#dbe9ef', GRASS), elephant(450, 345, .98), elephant(275, 368, .8), elephant(110, 375, .75), elephant(215, 480, .42), elephant(385, 485, .45), elephant(712, 262, .42, False, 42),
     lab(440, 180, 'grandmother', 26), point(440, 192, 440, 262), lab(285, 240, 'daughter', 25), point(285, 252, 285, 295), lab(100, 240, 'daughter', 25), point(100, 252, 105, 304), lab(300, 565, 'calves', 26), thin(270, 545, 225, 520), thin(330, 545, 378, 526),
     lab(690, 120, 'grown-up male:', 25), lab(690, 150, 'lives apart', 25), point(695, 162, 705, 224), dashed([(636, 170), (636, 440)], RED, 4))
def pool(x, y, w=80): return el(x, y, w, w * .32, WATER)
save('expl.2.0', full('#f5e3b8'), thin(400, 0, 400, 600, INK, 5), lab(200, 48, 'the first drought', 28), lab(600, 48, '1993', 28), elephant(165, 235, .95), elephant(70, 325, .42, False, 0, '#c58fa6'), pool(310, 400, 78), elephant(650, 220, .85, False, 0, '#c58fa6'), elephant(485, 275, .55), elephant(490, 395, .4), pool(690, 410, 80),
     lab(200, 480, 'she is young and walks', 25), lab(200, 512, 'behind her mother', 25), lab(600, 480, 'she is old, and the others', 25), lab(600, 512, 'walk behind her', 25), rect(255, 535, 290, 50, '#fff', 12), lab(400, 569, 'about 35 years later', 26))
save('expl.2.1', bg(380, '#f5e3b8', GRASS), el(120, 390, 110, 60, '#7f9f4f'), rect(84, 300, 72, 100, '#3c4152', 8), circ(120, 332, 18, '#8a90a6'), circ(120, 374, 13, '#8a90a6'), *(path(f'M{170 + 32 * i},{340 - 16 * i} q26,{22 + 16 * i} 0,{44 + 32 * i}', w=5, col=RED) for i in range(3)), elephant(560, 300, 1.1, True), elephant(650, 420, 1.0, True), elephant(480, 430, .9, True), elephant(740, 530, .42, True), lab(170, 240, 'a loudspeaker plays', 26), lab(170, 272, 'a lion’s roar', 26), lab(570, 90, 'the family stands', 27), lab(570, 122, 'close together', 27))
DOTS = (RED, '#2f7fd0', '#f2c13d', '#2f9e5b', '#8d4fc7')
def mark(x, y, i, s=.5): return elephant(x, y, s) + circ(x - 20 * s, y - 30 * s, 11, DOTS[i])
save('expl.3', full(GRASS), thin(0, 300, 800, 300, INK, 5), lab(20, 46, 'today', 30, 'start'), lab(20, 346, 'another day', 30, 'start'),
     mark(160, 125, 0, .6), mark(120, 230, 1), mark(260, 220, 2), mark(560, 130, 3, .6), mark(660, 220, 4), mark(200, 430, 0, .6), mark(140, 530, 3), mark(530, 420, 1), mark(660, 440, 2, .6), mark(590, 530, 4), lab(780, 46, 'the same dot is the same elephant', 24, 'end'))
def room(x, y, rx, ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e9cfa0"/>'
def tunnel(p): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in p)}" fill="none" stroke="#e9cfa0" stroke-width="44" stroke-linejoin="round" stroke-linecap="round"/>'
save('expl.4.0', bg(120, '#dbe9ef', '#8f5f38'), tunnel([(330, 112), (330, 250), (210, 290)]), tunnel([(330, 250), (400, 330), (400, 450)]), room(190, 290, 130, 54), room(400, 480, 200, 84), ant(430, 92, .8), ant(560, 90, .8), ant(180, 280, .7), ant(120, 305, .6, 180), ant(250, 305, .6, 20),
     ant(390, 470, 1.6), *(el(480 + (i % 4) * 22, 515 + (i // 4) * 16, 9, 6, '#fff') for i in range(8)), ant(505, 465, .55, 90), ant(560, 490, .55, 120), ant(270, 510, .55), lab(700, 62, 'oldest workers:', 24), lab(690, 93, 'get food', 24),
     lab(560, 250, 'older workers:', 25, col='#fff'), lab(560, 281, 'clean and dig', 25, col='#fff'), thin(465, 262, 325, 285, '#fff'), lab(115, 420, 'queen:', 25, col='#fff'), lab(115, 451, 'lays eggs', 25, col='#fff'), thin(180, 440, 325, 468, INK), lab(690, 420, 'young workers:', 25, col='#fff'), lab(700, 451, 'feed the', 25, col='#fff'), lab(700, 482, 'little ones', 25, col='#fff'), thin(640, 458, 580, 480, INK), lab(480, 588, 'eggs', 25, col='#fff'), thin(500, 565, 510, 540, INK))
save('expl.5', bg(200), path('M70,200 L60,160 L84,130 L70,90 L96,130 L88,162 L100,200Z', '#5a3a2a'), lab(84, 66, 'crack', 26), trail([(90, 220), (150, 330), (320, 380), (600, 400)], 11, 6, .8), laddu(680, 405, 62), lab(680, 510, 'laddu', 27), lab(330, 500, 'scent on the floor', 27), point(330, 474, 330, 400))
def sideant(x, y, s=1):  # from the side; the end of the body touches the floor at (-92, 60)
    f = '#3b2b2b'
    b = ''.join(f'<polyline points="{a},0 {c},-18 {e},60" fill="none" stroke="{f}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for a, c, e in ((-10, -34, -44), (0, 8, 2), (10, 42, 52), (-6, -22, -26), (4, 20, 22), (14, 56, 74)))
    b += f'<ellipse cx="-56" cy="22" rx="44" ry="27" transform="rotate(-42 -56 22)" fill="{f}"/><ellipse cx="0" cy="-6" rx="26" ry="15" fill="{f}"/><ellipse cx="46" cy="-18" rx="24" ry="19" fill="{f}"/>' + dot(54, -22, 4, '#fff')
    return at(b + ''.join(f'<polyline points="60,-30 {a},-62 {c},-48" fill="none" stroke="{f}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' for a, c in ((84, 116), (74, 104))), x, y, s)
save('expl.5.0', bg(400), sideant(430, 292, 1.8), *(dot(250 - 44 * i, 407, 9, PINK) for i in range(6)), lab(590, 90, 'antennae: she smells with them', 25), point(600, 104, 625, 196), lab(165, 250, 'the end of her body', 26), lab(165, 282, 'touches the floor', 26), point(190, 296, 262, 392), lab(150, 480, 'scent', 28), point(150, 452, 120, 414))
def row(y, n, t, b): return circ(46, y, 25, '#fff') + lab(46, y + 9, n, 26) + el(130, y, 34, 22, '#4a3123') + b + laddu(700, y, 38) + lab(410, y + 76, t, 25)
save('expl.5.1', full(FLOOR), row(100, '1', 'one ant finds the food', ant(620, 100, .9)), thin(0, 200, 800, 200), row(295, '2', 'she walks home and leaves scent', trail([(360, 295), (650, 295)], 7) + ant(320, 295, .9, 180)), thin(0, 398, 800, 398), row(490, '3', 'others follow and add their own scent', trail([(180, 490), (650, 490)], 15, 6, .75)), lab(130, 145, 'nest', 24))
def two(l, r): return drop(170, 300, 72) + drop(630, 300, 72) + lab(170, 190, l, 30) + lab(630, 190, r, 30) + el(400, 480, 62, 34, '#4a3123') + lab(400, 555, 'nest', 28)
save('expl.6', full(FLOOR), two('weak sugar', 'strong sugar'), ant(400, 400, 1.1, -90), q(400, 330, 90))
def step(y, t, a, b, wa, wb): return el(400, y, 36, 22, '#4a3123') + drop(120, y, 42) + drop(680, y, 42) + trail([(355, y), (170, y)], wa, a, .5) + trail([(445, y), (632, y)], wb, min(b, 4), .5) + ''.join(ant(660 + 20 * (i % 3), y - 14 + 24 * (i // 3), .42, 50 * i) for i in range(b - min(b, 4))) + lab(400, y - 52, t, 26)
save('expl.6.0', full(FLOOR), lab(120, 42, 'weak drop', 27), lab(680, 42, 'strong drop', 27), step(150, 'at first', 1, 2, 5, 7), thin(0, 222, 800, 222), step(335, 'later', 2, 5, 5, 12), thin(0, 408, 800, 408), step(520, 'after half an hour', 2, 10, 5, 19))
save('expl.6.1', full(FLOOR), el(400, 300, 50, 30, '#4a3123'), lab(400, 370, 'nest', 27), drop(130, 300, 70), drop(670, 300, 70), trail([(345, 300), (210, 300)], 19, 4, .5), *(ant(96 + 34 * (i % 3), 280 + 36 * (i // 3), .5, 70 * i) for i in range(6)), trail([(455, 300), (592, 300)], 5), ant(660, 300, .6, 0), lab(135, 170, 'weak drop,', 27), lab(135, 203, 'found first', 27), lab(665, 170, 'strong drop,', 27), lab(665, 203, 'came later', 27), lab(400, 480, 'most ants stay with the stronger trail', 27))
def door(x): return path(f'M{x - 170},430 Q{x},300 {x + 170},430Z', '#c9985a') + el(x, 400, 72, 34, '#4a3123')
save('expl.7', full('#f5dfae'), thin(400, 0, 400, 600, INK, 5), door(200), door(600), *(ant(a, b, .7, r, '#a3401f', '#f2e2a0') for a, b, r in ((70, 250, 50), (150, 215, 75), (240, 200, 95), (330, 250, 125), (290, 300, 130))), ant(205, 500, .9, 90, '#a3401f'), ant(560, 245, .7, 70, '#a3401f', '#f2e2a0'), *(ant(a, 402, .5, -90, '#d9693d') for a in (572, 600, 628)), lab(200, 60, 'many meetings', 28), lab(200, 95, 'with seeds', 28), lab(600, 60, 'few meetings', 28), lab(600, 95, 'with seeds', 28), lab(200, 575, 'she goes out', 27), lab(600, 575, 'they stay in', 27))
def bigant():
    o = f'fill="#f5e6c4" stroke="{INK}" stroke-width="6"'
    b = ''.join(f'<polyline points="{a},300 {c},{300 + m * 110} {e},{300 + m * 190}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>' for a, c, e in ((390, 330, 270), (420, 425, 415), (450, 520, 580)) for m in (1, -1))
    b += f'<ellipse cx="210" cy="300" rx="150" ry="100" {o}/><ellipse cx="425" cy="300" rx="74" ry="52" {o}/><circle cx="570" cy="300" r="76" {o}/>' + ''.join(f'<polyline points="625,{300 + m * 45} 700,{300 + m * 110} 760,{300 + m * 80}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' for m in (1, -1))
    pts = [(210 + 42 * i, 300 + 34 * j) for i in range(-3, 4) for j in range(-2, 3) if (42 * i / 122) ** 2 + (34 * j / 78) ** 2 < 1] + [(385 + 40 * i, 285 + 30 * j) for i in range(3) for j in range(2)] + [(570 + 40 * i, 300 + 32 * j) for i in range(-1, 2) for j in range(-1, 2) if abs(i) + abs(j) < 2 or j]
    return b + ''.join(ant(x, y, .33, 47 * k) for k, (x, y) in enumerate(pts))
save('expl.8', full(WALL), bigant(), lab(400, 50, 'is this one being, or many?', 32))
save('expl.9.0', bg(330, '#f5e3b8', '#d8c07c'), wolf(145, 265, .95), wolf(405, 265, .95, f='#a87f55'), wolf(655, 285, .78), wolf(150, 480, .85), *(wolf(a, 500, .8, pup=True, f='#8d6b4a') for a in (400, 530, 660)), lab(150, 80, 'mother', 27), lab(430, 80, 'father', 27), lab(650, 110, 'last year’s', 26), lab(650, 140, 'young', 26), lab(150, 585, 'last year’s young', 26), lab(530, 585, 'this year’s pups', 26))
save('expl.10', bg(330, '#2e3a66', '#55683f'), *(dot(a, b, 3, '#fff') for a, b in ((60, 60), (170, 120), (300, 50), (520, 70), (640, 40), (760, 110), (230, 200), (590, 170))), path('M250,420 Q400,250 560,420Z', '#6d7f4b'), wolf(385, 275, .9, howl=True), *(path(f'M{540 + 34 * i},{150 - 8 * i} q{20 + 4 * i},{28 + 8 * i} 0,{56 + 16 * i}', w=5, col='#f2c13d') + path(f'M{330 - 34 * i},{150 - 8 * i} q{-20 - 4 * i},{28 + 8 * i} 0,{56 + 16 * i}', w=5, col='#f2c13d') for i in range(3)), wolf(100, 440, .6), wolf(190, 490, .6), wolf(690, 440, .6, f='#8c8c95'), wolf(610, 490, .6, f='#8c8c95'), lab(140, 575, 'family: comes back', 26, col='#fff'), lab(640, 575, 'other pack: keeps away', 26, col='#fff'))
save('expl.11', full(WALL), rect(70, 90, 330, 420, '#8a3b32', 10), rect(92, 90, 308, 420, '#a8483d', 6), lab(245, 150, 'The Alpha Wolf', 30, col='#fff'), wolf(215, 340, .95, teeth=True, f='#8c8c95'), poly([(292, 232), (290, 196), (306, 212), (318, 190), (328, 212), (344, 198), (338, 236)], '#f2c13d'), wolf(620, 420, 1.15, True), thin(430, 502, 790, 502), q(560, 260, 90), lab(600, 570, 'a wild wolf', 28))
save('expl.11.0', full('#d8c07c'), rect(-10, -10, 410, 620, '#c9c3b4', 0), thin(400, 0, 400, 600, INK, 5), *(thin(20 + 40 * i, 110, 20 + 40 * i, 220, '#6b7690', 5) for i in range(10)), thin(0, 120, 400, 120, '#6b7690', 6), thin(0, 205, 400, 205, '#6b7690', 6), wolf(100, 350, .72, teeth=True, f='#8c8c95'), wolf(300, 350, .72, True, teeth=True), wolf(200, 480, .7, teeth=True, f='#6f6256'), wolf(508, 285, .66), wolf(690, 285, .66, f='#a87f55'), *(wolf(a, 440, .7, pup=True, f='#8d6b4a') for a in (500, 600, 700)), lab(200, 46, 'in the zoo: strangers', 27), lab(200, 80, 'who can’t leave', 27), lab(600, 46, 'in the wild:', 27), lab(600, 80, 'a family', 27))
def orca(x, y, s=1): return at(path('M-130,10 Q-60,-52 40,-46 Q118,-38 138,4 Q100,40 20,40 Q-70,40 -130,10Z', '#23273a') + path('M140,6 Q100,40 20,40 Q0,40 -20,36 Q60,26 140,6Z', '#fff') + path('M-6,-46 Q-14,-104 -34,-112 Q-42,-76 -50,-40Z', '#23273a') + path('M-122,10 L-172,-22 L-158,10 L-176,38Z', '#23273a') + el(84, -18, 19, 8, '#fff', -12) + dot(112, -8, 4, '#fff') + path('M36,30 Q40,74 10,84 Q4,58 10,36Z', '#23273a'), x, y, s)
def fish(x, y, s=1): return at(el(0, 0, 36, 14, '#e88a6a') + poly([(32, 0), (54, -14), (54, 14)], '#e88a6a') + dot(-22, -3, 3), x, y, s)
save('expl.13', full('#7fb9d6'), orca(430, 220, 1.15), orca(200, 340, .8), orca(330, 450, .8), orca(120, 190, .55), *(at(fish(0, 0), a, b, 1, True) for a, b in ((680, 190), (720, 240), (670, 290), (725, 325), (710, 145))), lab(430, 60, 'old female', 30), point(430, 74, 440, 166), lab(700, 400, 'salmon', 30), lab(210, 560, 'the others swim behind her', 28))
save('expl.14', full(WATER), path('M60,520 Q40,300 260,260 Q440,250 470,420 Q480,520 420,540Z', '#8f9193'), path('M82,400 Q110,290 260,272 Q420,262 458,400 Q400,340 260,344 Q140,350 82,400Z', '#7c8f4a'), circ(590, 210, 170, '#f4f6df'), *(el(590 + a, 210 + b, 26, 15, '#9db65c', r) for a, b, r in ((-90, -60, 20), (-30, -90, 70), (40, -80, 10), (95, -40, 50), (-110, 5, 80), (-45, -25, 0), (15, -25, 40), (70, 15, 0), (-70, 55, 30), (-10, 35, 70), (40, 65, 15), (-25, 100, 0), (100, 70, 60), (55, 115, 30))), thin(330, 300, 440, 290), dot(330, 300, 6), lab(250, 575, 'a wet stone', 28), lab(590, 425, 'many tiny cells,', 27), lab(590, 458, 'close together', 27))
save('expl.14.0', bg(140, '#dbe9ef', '#9fd0e6'), rect(-10, 500, 820, 110, SAND, 0), path('M200,520 L200,300 Q200,170 340,170 Q480,170 480,300 L480,520Z', '#b79a6e'), *(path(f'M206,{300 + 42 * i} Q340,{170 + 46 * i} 474,{300 + 42 * i}', w=5, col=('#8a6f48', '#d8c194')[i % 2]) for i in range(5)), path('M200,300 Q200,170 340,170 Q480,170 480,300 Q470,206 340,202 Q210,206 200,300Z', '#6f8a3c'), lab(640, 210, 'living cells', 27), lab(640, 242, 'on top', 27), point(570, 215, 452, 226), lab(640, 400, 'old layers', 27), lab(640, 432, 'below', 27), point(570, 405, 440, 420), lab(110, 110, 'shallow sea', 27))
save('expl.15', full(WALL), circ(400, 110, 58, SKIN), path('M342,110 Q342,50 400,50 Q458,50 458,110 Q430,76 400,76 Q370,76 342,110Z', '#2a2230'), path('M340,190 Q400,160 460,190 L500,400 L472,410 L448,290 L444,560 L408,560 L400,430 L392,560 L356,560 L352,290 L328,410 L300,400Z', SKIN), path('M372,300 q28,-14 54,0 q14,16 -4,26 q-34,2 -44,14 q-6,18 18,18 l30,0', w=10, col='#e79a8f'),
     *(circ(x, y, 74, '#fff') for x, y in ((120, 130), (680, 130), (120, 400), (680, 400))), *(el(120, 130 + d, 50, 10, '#d9655a') for d in (-26, 0, 26)), *(circ(680 + a, 130 + b, 21, '#d9362b') for a, b in ((-26, -18), (22, -22), (-4, 26))), *(rect(78 + 42 * (i % 2), 362 + 26 * i, 42, 26, '#d9a07a', 4) for i in range(3)), *(rect(660 + a, 390 + b, 42, 16, '#5fae7a', 8, f'transform="rotate({r} {680 + a} {400 + b})"') for a, b, r in ((-26, -26, 20), (20, -14, -40), (-18, 16, 70), (18, 30, 10))),
     thin(194, 140, 318, 250), thin(606, 140, 452, 220), thin(194, 390, 312, 360), thin(606, 400, 426, 330), lab(120, 235, 'muscle cells: pull', 24), lab(655, 235, 'blood cells:', 24), lab(655, 264, 'carry oxygen', 24), lab(120, 505, 'skin cells:', 24), lab(120, 534, 'keep germs out', 24), lab(655, 505, 'bacteria in the gut:', 24), lab(655, 534, 'help with food', 24))
save('expl.15.0', full(WALL), el(330, 310, 270, 220, '#f6d9c4'), circ(260, 270, 72, '#c79ad1'), *(at(el(0, 0, 62, 32, '#e8743b') + path('M-40,-6 L-28,14 L-14,-14 L0,16 L14,-14 L28,14 L40,-6', w=5), a, b, 1, False, r) for a, b, r in ((440, 220, 25), (430, 380, -20), (250, 430, 10))), lab(680, 190, 'mitochondria', 27), point(600, 200, 506, 226), thin(650, 204, 494, 362), dot(494, 362, 5), lab(330, 570, 'one of your cells', 28))
# words
save('term.2', bg(330, '#dbe9ef', GRASS), elephant(540, 340, 1.35, torn=True), elephant(280, 400, .85), elephant(120, 440, .5), lab(540, 90, 'matriarch', 36), point(540, 106, 540, 222))
save('term.14', bg(300, '#dbe9ef', GRASS), elephant(610, 320, 1.1), elephant(390, 355, .8), elephant(220, 380, .6), elephant(90, 400, .45), *(el(40 + 70 * i, 470 + 24 * (i % 2), 17, 10, '#8b9f55') for i in range(8)), lab(610, 90, 'leader', 36), point(610, 106, 610, 222))
# worksheets
def letter(x, y, t, x2, y2): return thin(x, y, x2, y2) + dot(x2, y2, 6, RED) + circ(x, y, 28, '#fff') + lab(x, y + 11, t, 32)
save('ws.ws-core.12', full(WALL), ant(360, 300, 5.2, 0), letter(740, 90, 'A', 636, 222), letter(740, 420, 'B', 490, 320), letter(560, 545, 'C', 462, 410), letter(90, 90, 'D', 160, 280))
save('ws.ws-stretch.12', bg(320, '#dbe9ef', GRASS), elephant(600, 320, .98, torn=True), elephant(345, 345, .82), elephant(400, 480, .42), elephant(110, 380, .7, tusk=22), letter(590, 100, 'A', 590, 242), letter(335, 120, 'B', 335, 280), letter(540, 545, 'C', 440, 490), letter(105, 180, 'D', 105, 322))

# activities and experiments: covers
save('flow.a2', full(FLOOR), sheet(330, 70, 420, 460), q(540, 340, 130), *(slip(a, b) for a, b in ((90, 110), (210, 130), (100, 200), (220, 220), (90, 290), (215, 310), (100, 380), (220, 400))), coin(110, 490, 34), pencil(230, 560, 1, 30), lab(540, 120, 'an elephant family', 27))
save('flow.a3', full(WALL), thin(400, 60, 400, 540, INK, 4), path('M60,430 Q200,120 340,430Z', '#b57c48'), el(200, 400, 40, 24, '#4a3123'), ant(140, 480, .9), ant(290, 480, .9), poly([(470, 300), (600, 180), (730, 300)], '#d65f45'), rect(490, 300, 220, 150, '#f7dba6', 2), rect(575, 360, 50, 90, '#8d5a33', 2), head(530, 500, .8), head(670, 500, .8, True, 'woman'), lab(200, 90, 'an ant nest', 29), lab(600, 90, 'our home', 29), lab(400, 585, 'who does which job?', 29))
def flat(title, *b): return full(WALL) + rect(60, 90, 680, 440, '#e8cfa6', 4) + rect(330, 90, 140, 440, '#f5e6c4', 2) + thin(60, 310, 330, 310, INK, 5) + thin(470, 310, 740, 310, INK, 5) + ''.join(f'<rect x="{x - 4}" y="{y}" width="8" height="74" fill="#f5e6c4"/>' for x, y in ((330, 170), (470, 170), (330, 380))) + lab(400, 54, title, 28) + ''.join(b)
def top(x, y, f): return el(x, y + 8, 38, 20, f) + circ(x, y, 22, '#2a2230')
PL = (top(160, 200, BLUE), top(650, 200, '#e88a9a'), top(160, 430, '#8d6fd1'))
HID = PL + tuple(lab(x, y, 'hides', 25) for x, y in ((160, 262), (650, 262), (160, 492)))
save('setup.a4.0', flat('a home seen from above', *HID, top(400, 430, ORANGE), lab(620, 420, 'lost wolf', 27), lab(620, 452, 'in the hall', 27), point(545, 425, 430, 432)))
save('setup.a4.1', flat('howl once, then listen', *PL, top(400, 430, ORANGE), *(path(f'M{372 - 8 * i},{392 - 24 * i} q{28 + 8 * i},{-20 - 4 * i} {56 + 16 * i},0', w=5, col=RED) for i in range(4))))
save('setup.a4.2', full(WALL), child(400, 260, 1.7, ORANGE, arm('M-38,70 Q-92,50 -48,8') + arm('M38,70 Q92,50 48,8')), q(130, 300, 130), q(670, 300, 130))
save('flow.a4', flat('can you find them by ear?', top(400, 430, ORANGE), q(190, 230), q(610, 230), q(190, 450), q(610, 450)))
def wallants(n=6): return bg(250) + rect(-10, 222, 820, 28, '#d9b98a', 0) + ''.join(ant(70 + 132 * i, 318 + 8 * (i % 2), .95, 180 if i % 3 == 1 else 0) for i in range(n))
save('setup.a1.0', wallants(), child(570, 445, 1.1, ORANGE, arm('M-30,70 Q-130,40 -185,-66')), lab(190, 470, 'follow one ant,', 27), lab(190, 502, 'don’t touch her', 27), thin(250, 440, 338, 350), )
save('setup.a1.1', bg(250), rect(-10, 222, 820, 28, '#d9b98a', 0), *(ant(50 + 78 * i, 340 + 10 * (i % 2), .62, 180 if i % 3 == 1 else 0) for i in range(10)), lab(400, 480, 'is anyone in charge?', 32), path('M320,130 Q400,60 480,130 Q400,200 320,130Z', '#fff'), circ(400, 130, 28, '#6b4a2b'), dot(400, 130, 12))
save('setup.a1.2', full(FLOOR), path('M400,600 L400,400 L150,170', w=70, col='#f0dfb8'), path('M400,420 L650,170', w=70, col='#f0dfb8'), ant(400, 470, 1.7, -90), q(150, 150, 90), q(650, 150, 90))
save('setup.a2.0', full(FLOOR), sheet(40, 40, 500, 520), *(rect(x - 48, y - 28, 96, 56, 'none', 4, 'stroke-dasharray="9 8"') for x, y in ((290, 140), (120, 300), (290, 300), (460, 300), (95, 460), (225, 460), (350, 460), (475, 460))), lab(290, 96, 'grandmother', 25), lab(290, 252, 'her daughters', 25), lab(290, 418, 'their calves', 25), *(slip(a, b) for a, b in ((620, 90), (730, 110), (630, 160), (735, 180), (620, 230), (730, 250), (635, 300), (735, 320))), pencil(660, 530, 1.1, 30))
save('setup.a2.1', full(FLOOR), sheet(100, 40, 560, 520), slip(380, 130), *(slip(x, 290) for x in (210, 380, 550)), *(slip(x, 450) for x in (170, 300, 420, 550)), coin(725, 110, 32), lab(728, 180, 'leader?', 26), arrow(605, 450, 740, 450), lab(725, 500, 'males', 26))
save('setup.a2.2', full(FLOOR), sheet(100, 40, 560, 520), rect(334, 102, 92, 56, 'none', 4, 'stroke-dasharray="9 8"'), *(slip(x, 290) for x in (210, 380, 550)), *(slip(x, 450) for x in (170, 300, 420, 550)), coin(700, 200, 32), q(700, 320, 80))
def lists(l, r, ll=('young', 'older', 'oldest'), rl=('youngest', '', 'oldest'), fill=(0, 0)):
    b = full(FLOOR) + sheet(60, 30, 680, 540) + thin(400, 50, 400, 550) + lab(230, 90, l, 32) + lab(570, 90, r, 32) + thin(80, 115, 720, 115)
    for i in range(3):
        y = 220 + 130 * i; b += lab(85, y - 30, ll[i], 24, 'start') + lab(420, y - 30, rl[i], 24, 'start') + thin(85, y + 20, 375, y + 20, '#9aa0b8') + thin(425, y + 20, 715, y + 20, '#9aa0b8')
        for k, x in ((0, 90), (1, 430)):
            if fill[k]: b += f'<path d="M{x},{y + 8} q12,-16 24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0" fill="none" stroke="{INK}" stroke-width="4"/>'
    return b
save('setup.a3.0', lists('Ants', '', rl=('', '', '')), pencil(330, 220, 1, 30)); save('setup.a3.1', lists('Ants', 'Our home', fill=(1, 0)), pencil(660, 220, 1, 30))
save('setup.a3.2', lists('Ants', 'Our home', fill=(1, 1)), el(188, 356, 115, 25, 'none'), el(528, 356, 115, 25, 'none'))
def dog(x, y, f, s=1, flip=False): return at(path('M-60,-16 Q-96,-40 -84,-66', w=12) + path('M-60,-16 Q-96,-40 -84,-66', w=6, col=f) + ''.join(rect(a, 10, 15, 46, f, 5) for a in (-54, -30, 24, 46)) + rect(-64, -24, 130, 48, f, 22) + path('M44,-20 L58,-62 L96,-60 L122,-42 L118,-30 L92,-26 L70,0Z', f) + path('M62,-60 L56,-32 L74,-40Z', '#5b3d2a') + dot(92, -46, 4) + dot(120, -38, 5), x, y, s, flip)
save('setup.a5.0', full('#cfd3d8'), rect(-10, -10, 820, 110, '#f0d9a8', 0), dog(180, 210, '#c98d52', .9), dog(360, 250, '#4a4450', .9), dog(600, 200, '#eadfc8', .9, True), child(390, 370, 1.1, ORANGE, arm('M-34,76 Q-50,120 -6,112') + arm('M34,76 Q50,120 30,112') + rect(-14, 86, 46, 50, PAPER, 3)), thin(0, 480, 800, 480, '#6b7690', 12), *(thin(30 + 62 * i, 480, 30 + 62 * i, 600, '#6b7690', 8) for i in range(13)))
save('setup.a5.1', full(FLOOR), sheet(70, 30, 660, 540), lab(220, 170, 'White Paw', 30), lab(560, 230, 'Short Tail', 30), lab(330, 440, 'Brownie', 30), *(dot(a, b, 9) for a, b in ((220, 200), (560, 260), (330, 470))), pencil(620, 520, 1.1, 30))
def sq(x, y, t, s=110): return rect(x - s / 2, y - s / 2, s, s, '#eef3fa', 4) + (lab(x - s / 2 + 22, y - s / 2 + 32, t, 27) if t else '')
save('flow.e1', bg(150), rect(-10, 122, 820, 28, '#d9b98a', 0), *(ant(60 + 115 * i, 210 + 8 * (i % 2), .8, 180 if i % 3 == 1 else 0) for i in range(7)), sq(240, 420, 'W', 180), sq(560, 420, 'S', 180), drop(245, 440, 46), drop(565, 440, 46), lab(240, 560, 'weak', 29), lab(560, 560, 'strong', 29), q(400, 450, 100))
save('setup.e1.0', bg(130), rect(-10, 102, 820, 28, '#d9b98a', 0), *(ant(60 + 115 * i, 190 + 8 * (i % 2), .8, 180 if i % 3 == 1 else 0) for i in range(7)), sq(210, 460, '', 130), sq(590, 460, '', 130), *(arrow(x, 300, x, 228) + arrow(x, 310, x, 386) for x in (210, 590)), lab(400, 290, 'a hand’s width', 26), lab(400, 322, 'on both sides', 26), arrow(400, 460, 286, 460), arrow(400, 460, 514, 460), lab(400, 500, '15 cm', 28))
def cup(x, y): return path(f'M{x - 95},{y} L{x - 72},{y + 110} Q{x},{y + 126} {x + 72},{y + 110} L{x + 95},{y}Z', '#cfd5df') + el(x, y, 95, 24, '#d8eef8')
save('setup.e1.1', full(WALL), thin(400, 40, 400, 560, INK, 3), cup(200, 190), cup(600, 190), lab(200, 70, 'weak cup', 31), lab(600, 70, 'strong cup', 31), *(rect(190 + 9 * i, 183 + 5 * (i % 2), 6, 6, '#fff', 1) for i in range(3)), *(rect(535 + (i * 29) % 125, 176 + (i * 7) % 26, 7, 7, '#fff', 1) for i in range(20)), lab(200, 360, '2 teaspoons of water', 25), lab(200, 393, '1 pinch of sugar', 25), lab(600, 360, '2 teaspoons of water', 25), lab(600, 393, '2 teaspoons of sugar', 25), sq(200, 525, 'W', 110), sq(600, 525, 'S', 110), arrow(200, 408, 200, 458), arrow(600, 408, 600, 458))
def table(x=60, w=440, mark=False):
    c = w / 3; b = sheet(x, 30, w, 540)
    for i, t in enumerate(('minutes', 'W', 'S')): b += lab(x + c * (i + .5), 84, t, 27)
    for r in range(6): b += thin(x, 108 + 77 * r, x + w, 108 + 77 * r, INK, 3) + lab(x + c / 2, 157 + 77 * r, str(5 * (r + 1)), 28)
    return b + thin(x + c, 30, x + c, 570, INK, 3) + thin(x + 2 * c, 30, x + 2 * c, 570, INK, 3)
save('setup.e1.2', full(FLOOR), table(), clock(650, 170, 90, 5 / 60), lab(650, 305, 'every 5', 28), lab(650, 338, 'minutes', 28), pencil(440, 190, 1, 30), ant(600, 450, .8), ant(700, 500, .8, 160))
save('setup.e1.3', full(FLOOR), table(), arrow(545, 110, 545, 540), q(665, 330, 150), hand(700, 240, 0, 0), lab(665, 90, 'read from top', 27), lab(665, 122, 'to bottom', 27))
save('setup.e1.4', bg(160), path('M210,300 Q300,250 420,290 Q500,330 450,400 Q330,440 220,390 Q170,350 210,300Z', '#7fb9d6'), at(rect(-30, -130, 64, 50, ORANGE, 8) + rect(-26, -86, 56, 70, SKIN, 16) + ''.join(rect(a, -34, 14, 46, SKIN, 7) for a in (-30, -14, 2, 18)), 330, 330, 1.4), path('M520,430 Q600,400 640,340', w=4, extra='marker-end="url(#a)"'), *(ant(a, b, .8, -60) for a, b in ((680, 300), (640, 230), (740, 220))), lab(300, 520, 'wipe with a damp cloth', 28))
def note(x=90, w=620): return sheet(x, 40, w, 520) + ''.join(circ(x, 90 + 84 * i, 9, '#9aa0b8') for i in range(6))
save('setup.e2.0', full(FLOOR), note(), thin(400, 60, 400, 540), lab(245, 105, 'long ago', 31), lab(555, 105, 'now', 31), *(lab(x, 210 + 120 * i, str(i + 1), 28) + thin(x + 24, 212 + 120 * i, x + 210, 212 + 120 * i, '#9aa0b8') + lab(x + 228, 212 + 120 * i, '?', 30) for x in (130, 440) for i in range(3)), pencil(570, 320, 1, 30))
def three(y): return head(160, y, 1.6) + head(400, y, 1.6, kind='woman') + head(640, y, 1.6, True, 'woman')
save('setup.e2.1', full(WALL), three(350), *(q(x, 190, 90) for x in (160, 400, 640)), lab(160, 480, 'you', 29), lab(400, 480, 'a grown-up', 29), lab(640, 480, 'the oldest', 29), lab(400, 60, 'who will get the most points?', 31))
save('setup.e2.2', bg(430), child(190, 250, 1.35, ORANGE, arm('M-32,72 Q-50,120 0,116') + arm('M32,72 Q60,110 30,118') + rect(-22, 84, 62, 60, PAPER, 3)), rect(430, 60, 290, 440, '#2f3340', 22), rect(448, 90, 254, 380, WATER, 6), f'<path d="M490,470 Q490,350 575,345 Q660,350 660,470Z" fill="#8d6fd1" stroke="{INK}" stroke-width="4"/>', head(575, 280, 1.5, True, 'woman'), path('M270,120 L400,120 L400,180 L320,180 L296,206 L300,180 L270,180Z', '#fff'), lab(335, 160, '1 ?', 28))
save('setup.e2.3', full(FLOOR), note(), thin(190, 90, 190, 440, INK, 4), thin(190, 440, 670, 440, INK, 4), *(lab(165, 450 - 56 * i, str(i), 25) + thin(182, 440 - 56 * i, 198, 440 - 56 * i) + (dashed([(200, 440 - 56 * i), (660, 440 - 56 * i)], '#c9c3b4', 2) if i else '') for i in range(7)), lab(270, 480, 'you', 26), lab(425, 480, 'a grown-up', 26), lab(590, 480, 'the oldest', 26), lab(425, 530, 'points, up to 6', 26), pencil(330, 440, 1, 30))
save('flow.e2', full(WALL), three(300), *(path(f'M{x - 50},130 h100 v60 h-36 l-14,22 l-8,-22 h-42Z', '#fff') + lab(x, 170, '. . .', 32) for x in (160, 400, 640)), lab(400, 500, 'the same 6 questions for everybody', 29))
# games, project, challenge: the steps that had no picture, or the wrong one
M4 = (('Elephant family', 120, 60), ('Ant colony', 410, 60), ('Wolf pack', 120, 310), ('All three', 410, 310))
save('setup.g1.2', full('#d9a24f'), sheet(100, 40, 600, 520), *(rect(x, y, 270, 230, '#fff8e6', 6) + lab(x + 135, y + 40, t, 27) for t, x, y in M4), rect(440, 130, 90, 120, '#fff', 6), *(thin(456, 156 + 20 * i, 514, 156 + 20 * i, '#9aa0b8') for i in range(3)), rect(700, 400, 90, 120, '#fff', 6), rect(706, 392, 90, 120, '#fff', 6), path('M700,390 Q690,280 560,210', w=4, extra='marker-end="url(#a)"'))
def board(marks=()):
    b = full('#f5e6c4') + rect(-10, 490, 820, 120, BLUE, 0) + lab(400, 560, 'Kabini river', 29) + lab(110, 50, 'dry forest', 26)
    for n in range(17):
        r = n // 6; c = n % 6; x = 70 + 118 * (c if r % 2 == 0 else 5 - c); y = 76 + 135 * r
        b += rect(x, y, 96, 96, '#f2c13d' if n in marks else ('#d9a96a' if n == 0 else '#7fb9d6' if n == 16 else '#c5d68a'), 8) + lab(x + 8, y + 28, str(n), 24, 'start')
    return b + arrow(708, 174, 708, 206) + arrow(118, 309, 118, 341)
save('setup.g2.0', board(), elephant(100, 138, .2), elephant(140, 140, .2, f='#e88a9a'), elephant(118, 158, .2, f='#7fb9d6'))
save('setup.g2.2', board((3, 9, 15)), q(472, 155, 52), q(354, 290, 52), q(472, 425, 52))
def kitchen(x=60, y=40, w=540, h=440): return sheet(x, y, w, h) + rect(x, y, w, 90, '#d6dbe4', 0) + rect(x, y + 90, 90, 220, '#d6dbe4', 0) + rect(x + 320, y + 16, 110, 56, BLUE, 6) + rect(x + 170, y - 9, 120, 18, '#9fd0e6', 2) + rect(x + w - 150, y + h - 8, 100, 16, '#8d5a33', 2) + lab(x + 375, y + 53, 'sink', 24) + lab(x + 70, y + 55, 'platform', 24) + lab(x + 230, y + 42, 'window', 23) + lab(x + w - 100, y + h - 22, 'door', 25)
save('setup.p1.0', full(FLOOR), kitchen(110, 50, 580, 490), pencil(560, 360, 1.1, 30), lab(330, 400, 'draw the ant roads here', 26))
save('setup.p1.1', bg(-10), path('M60,210 Q250,150 420,210 T780,190', w=46, col='#f0dfb8'), *(ant(90 + 130 * i, (196, 182, 200, 222, 206, 186)[i], .8, 180 if i % 2 else 0) for i in range(6)), lab(415, 90, 'always this spot', 27), thin(415, 106, 415, 205, RED, 7), dot(415, 210, 12, RED), clock(140, 420, 76, None), thin(140, 420, 140, 362, INK, 6), lab(140, 545, 'count for 1 minute', 26), *(rect(x, 370, 170, 100, '#fff', 6) for x in (330, 570)), lab(415, 510, 'morning', 27), lab(655, 510, 'evening', 27))
save('setup.p1.2', full('#d6cbb8'), *(thin(160 * i, 0, 160 * i, 600, '#a99d88', 4) + thin(0, 150 * i, 800, 150 * i, '#a99d88', 4) for i in range(1, 6)), laddu(110, 480, 44), *(ant(a, b, .85, r) for a, b, r in ((200, 440, -20), (310, 395, -25), (420, 340, -30), (530, 275, -32), (640, 205, -32))), arrow(690, 172, 745, 138), q(755, 100, 64), lab(200, 560, 'away from the food', 28))
save('flow.p1', full(FLOOR), kitchen(50, 50, 540, 480), q(350, 360, 150), ant(680, 180, 1), ant(700, 290, 1, 60), lab(695, 420, 'where are', 27), lab(695, 452, 'their roads?', 27))
def gap(*b): return full(WALL) + rect(-10, 480, 820, 130, '#d9a24f', 0) + books(90, 480) + books(560, 480) + ''.join(b)
save('setup.c1.0', gap(rect(240, 455, 320, 24, '#f2c13d', 2), *(thin(252 + 16 * i, 455, 252 + 16 * i, 466, INK, 2) for i in range(20)), arrow(400, 250, 250, 250), arrow(400, 250, 550, 250), lab(400, 230, '20 cm', 30), arrow(52, 400, 52, 336), arrow(52, 400, 52, 472), lab(70, 300, '15 cm', 28), lab(400, 440, 'ruler', 27)))
save('setup.c1.1', full(FLOOR), *(sheet(40 + 250 * i, 60, 220, 270) + lab(150 + 250 * i, 105, f'idea {i + 1}', 29) + q(150 + 250 * i, 240, 80) for i in range(3)), *(clip(100 + 52 * (i % 3), 400 + 34 * (i // 3), 20 * (i % 3) - 20) for i in range(6)), *(rect(330 + 30 * i, 380 + 12 * i, 90, 18, '#eef0f2', 2) for i in range(4)), *(el(630 + 30 * i, 410 + 20 * (i % 2), 34, 18, 'none', 20 * i, f'style="stroke:{RED};stroke-width:6"') for i in range(3)), lab(150, 530, 'paper clips', 27), lab(400, 530, 'paper strips', 27), lab(660, 530, 'rubber bands', 27))
save('setup.c1.2', gap(coin(400, 120, 36), arrow(400, 170, 400, 300), dashed([(240, 326), (560, 326)], RED, 4), lab(400, 360, 'your bridge', 28), lab(570, 128, 'the coin goes here', 27, 'middle')))
save('setup.c1.3', gap(hand(400, 300, 1.25), dashed([(240, 326), (560, 326)], RED, 4), q(400, 430, 90)))
save('flow.c1', gap(q(400, 340, 110), *(clip(300 + 52 * i, 520, 15 * i) for i in range(5)), *(rect(70 + 24 * i, 510 + 14 * i, 90, 18, '#eef0f2', 2) for i in range(3)), *(el(640 + 40 * i, 530 + 10 * i, 34, 18, 'none', 20, f'style="stroke:{RED};stroke-width:6"') for i in range(2)), coin(400, 120, 34)))
