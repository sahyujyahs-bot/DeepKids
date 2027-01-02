import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, poly, arrow, curve, el, g, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
GR, DG, YE, PALE, SOIL, WET, WATER, STEEL, SEED, SKIN = '#5fae4a', '#3f8a35', '#f3dd6a', '#f6f0b8', '#a9794f', '#6e4a30', '#4aa3df', '#c9ced8', '#c99a3c', '#a9714b'
def put(k, *b): open(f'{O}/{k}.svg', 'w').write(wrap(''.join(b)))
def ln(d, w, c): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def arr(x1, y1, x2, y2, c, w=8):
    L = math.hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/L, (y2-y1)/L; bx, by = x2-ux*24, y2-uy*24
    return thin(x1, y1, bx, by, c, w) + f'<polygon points="{x2},{y2} {bx-uy*15},{by+ux*15} {bx+uy*15},{by-ux*15}" fill="{c}"/>'
def even(b): return b.replace('class="o"', 'class="o" vector-effect="non-scaling-stroke"')
def sun(x, y, r=42): return ''.join(thin(x+math.cos(a)*(r+10), y+math.sin(a)*(r+10), x+math.cos(a)*(r+26), y+math.sin(a)*(r+26), '#e8943a', 5) for a in [i*math.pi/5 for i in range(10)]) + circ(x, y, r, '#f6c744')
def lf(x, y, s=1, rot=0, f=GR): return g(path('M0,0 C14,-26 52,-30 76,0 C52,26 14,22 0,0Z', f) + thin(8, 0, 58, 0, INK, 2), x, y, s, rot)
def drop(x, y, s=1): return g(path('M0,-20 C14,0 16,8 12,16 A15,15 0 0 1 -12,16 C-16,8 -14,0 0,-20Z', WATER), x, y, s)
def sprout(x, y, h, col, lean=0, w=6, leaf=None):
    return ln(f'M{x},{y} Q{x},{y-h*.6} {x+lean},{y-h}', w, '#d9efb4' if col == GR else '#fbf3c4') + lf(x+lean, y-h, .36, -25, leaf or col) + lf(x+lean, y-h, .36, 205, leaf or col)
def plate(x, y, kind, w=105, n=None, seed=3):
    R = random.Random(seed); wet = kind != 'dry'
    b = el(x, y, w, w*.32, STEEL) + el(x, y-3, w*.82, w*.23, '#cfe6f7' if wet else '#fffdf5')
    for i in range(16):
        a, r = R.random()*6.28, R.random()**.5
        b += f'<ellipse cx="{x+math.cos(a)*r*w*.68:.0f}" cy="{y-3+math.sin(a)*r*w*.17:.0f}" rx="6" ry="4.5" fill="{SEED}" stroke="{INK}" stroke-width="1.5"/>'
    if kind == 'green': b += ''.join(sprout(x-w*.6+i*w*.24, y+(i % 2)*8-4, 52+(i*13) % 15, GR, (i % 3-1)*4) for i in range(6))
    if kind == 'yellow': b += ''.join(sprout(x-w*.55+i*w*.22, y+(i % 2)*8-4, 98+(i*17) % 24, YE, (-26, -10, 6, 24, 12, 40)[i], 5) for i in range(6))
    return b
def bowl(x, y, w=118, h=100, f=STEEL, extra=''): return f'<g {extra}>' + path(f'M{x-w},{y} C{x-w},{y-h*1.25} {x+w},{y-h*1.25} {x+w},{y}Z', f) + el(x, y, w, 12, f) + '</g>' + path(f'M{x-w*.6},{y-h*.45} Q{x-w*.5},{y-h*.72} {x-w*.25},{y-h*.82}', 'none', 7, '#fff')
def win(x, y, w, h, s=True): return rect(x, y, w, h, '#bfe3f7', 4) + (sun(x+w*.25, y+h*.3, 30) if s else '') + thin(x+w/2, y, x+w/2, y+h, '#9a6a3a', 10) + thin(x, y+h/2, x+w, y+h/2, '#9a6a3a', 10) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#9a6a3a" stroke-width="14" rx="4"/>'
def sill(y, h=40): return rect(20, y, 760, h, '#e0b067', 6)
def pot(x, y, s=1): return g(path('M-70,0 L70,0 L52,110 L-52,110Z', '#d9693f') + rect(-80, -18, 160, 30, '#d9693f', 6), x, y, s)
def q(x, y, s=70): return big(x, y, '?', s, '#d9622b')
def arm(x1, y1, x2, y2, sl='#5b8fd6'): return ln(f'M{x1},{y1} L{x2},{y2}', 34, SKIN) + ln(f'M{x1},{y1} L{x1+(x2-x1)*.5},{y1+(y2-y1)*.5}', 44, sl)
def hand(x, y, x0, y0, sl='#5b8fd6', w=1):  # arm from x0,y0 ; pointing finger ends at x,y
    dx, dy = x-x0, y-y0; L = math.hypot(dx, dy); ux, uy = dx/L, dy/L
    fx, fy = x-ux*48, y-uy*48
    return ln(f'M{x0},{y0} L{fx-ux*20},{fy-uy*20}', 32, SKIN) + ln(f'M{x0},{y0} L{x0+dx*.5},{y0+dy*.5}', 44, sl) + ln(f'M{fx},{fy} L{x},{y}', 14, SKIN) + circ(fx-ux*14, fy-uy*14, 25, SKIN)
def halfcab(x, y, s=1):
    b = ''
    for r, f in ((200, DG), (176, GR), (150, '#8fc866'), (122, '#b9db85'), (94, '#dbe9a6'), (64, PALE), (34, '#fbf8dc')):
        b += path(f'M0,{150} C{-r*1.25},{130} {-r*1.15},{-r*.95+20} 0,{-r+20} C{r*1.15},{-r*.95+20} {r*1.25},{130} 0,150Z', f)
    return g(b + path('M-26,172 L-18,70 Q0,44 18,70 L26,172Z', '#fbf8dc'), x, y, s)
def lab(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def plant(x, y, h, droop=False, f=GR, n=4):
    if droop:
        b = ln(f'M{x},{y} C{x-4},{y-h*.8} {x+20},{y-h} {x+70},{y-h*.55}', 9, '#9db46a')
        return b + ''.join(lf(a, c, .85, r, '#a5ad5c') for a, c, r in ((x+70, y-h*.55, 85), (x+45, y-h*.74, 80), (x+14, y-h*.8, 100), (x+2, y-h*.55, 105), (x-2, y-h*.5, 75)))
    return ln(f'M{x},{y} L{x},{y-h}', 9, GR) + ''.join(lf(x, y-h*(.3+.22*i), .85, -28, f) + lf(x, y-h*(.3+.22*i), .85, 208, f) for i in range(n-1)) + lf(x, y-h, .7, -90, f)
def label3(y, size=25): return lab(140, y, '1: dry', size) + lab(400, y, '2: wet, light', size) + lab(660, y, '3: wet, dark', size)
# ---- header pictures
put('hook', halfcab(400, 290, 1.25), lab(80, 90, 'green', 32, INK), arrow(125, 100, 205, 165), lab(710, 90, 'pale', 32), arrow(675, 105, 445, 300))
put('intro', rect(190, 40, 420, 500, '#8a5f38', 6), rect(215, 65, 370, 450, '#2c2f45', 2), rect(20, 30, 165, 520, '#b98050', 4), rect(615, 30, 165, 520, '#b98050', 4), circ(165, 290, 9, '#f6c744'), circ(635, 290, 9, '#f6c744'), rect(215, 400, 370, 16, '#8a5f38', 2), pot(400, 300, .9), drop(300, 200, 1.1), drop(500, 200, 1.1), big(400, 250, '?', 110, '#f6c744'), lab(400, 470, 'water every day, no light', 27, '#fff'))
put('intro.0', win(250, 40, 300, 230), sill(430), plate(140, 400, 'dry'), plate(400, 400, 'wet'), plate(660, 400, 'wet'), bowl(660, 410), label3(520, 28))
put('summary', halfcab(170, 250, .72), win(430, 50, 280, 190), sill(470), plate(140, 440, 'dry'), plate(400, 440, 'wet'), plate(660, 440, 'wet'), bowl(660, 450), label3(555))
put('flow.e1', win(250, 40, 300, 230), sill(430), plate(140, 400, 'dry'), plate(400, 400, 'wet'), plate(660, 400, 'wet'), bowl(660, 410), label3(520, 28))
# ---- cards
def seedb(x, y, s, swell=1, f=SEED): return g(path('M-60,-34 C-20,-62 50,-50 64,-6 C72,40 20,58 -30,48 C-76,38 -84,-10 -60,-34Z', f) + path('M-52,-30 C-20,-10 -14,18 -28,46', 'none', 4), x, y, s*swell)
put('expl.0', seedb(140, 270, .9), seedb(400, 270, 1.25, f='#dcb55e'), path('M590,300 C560,330 585,380 560,430 C552,452 572,452 580,432 C604,386 590,350 625,320Z', '#fffdf5'), seedb(650, 270, 1.25, f='#dcb55e'), arrow(225, 270, 300, 270), arrow(490, 270, 556, 270), lab(140, 400, 'dry seed'), lab(400, 400, 'full of water'), lab(400, 434, 'bigger, softer'), lab(715, 430, 'tiny root'), arrow(642, 420, 594, 408), lab(400, 540, 'much bigger than real', 24, '#4d4660'))
put('expl.0.0', path('M170,300 C170,130 420,90 560,170 C680,240 660,440 500,480 C330,520 170,460 170,300Z', SEED), path('M205,300 C210,165 420,125 540,195 C635,255 620,415 485,446 C335,478 205,430 205,300Z', '#fff3c4'), ln('M300,380 C250,330 270,250 340,240', 22, '#e9f2c0'), lf(335, 245, 1.1, -25, '#dbe9a6'), lf(335, 245, 1.1, 20, '#dbe9a6'), lab(150, 90, 'baby plant', 30), arrow(190, 105, 285, 270), lab(660, 90, 'packed food', 30), arrow(640, 105, 520, 310), lab(400, 560, 'inside a seed (much bigger than real)', 27))
def roots(x, y, f='#fffdf5', s=1): return ''.join(ln(f'M{x},{y} q{a*s},{b*s} {c*s},{e*s}', 7, f) for a, b, c, e in ((0, 60, 8, 130), (-20, 30, -75, 90), (20, 30, 80, 85), (-10, 50, -35, 140), (15, 40, 50, 140)))
def b_arr(x1, y1, x2, y2): return arr(x1, y1, x2, y2, WATER, 7)
put('expl.1', rect(-10, 350, 820, 270, WET, 0), plant(400, 350, 250), roots(400, 352), b_arr(250, 520, 318, 470), b_arr(560, 520, 492, 462), b_arr(430, 330, 430, 245), b_arr(370, 330, 370, 245), drop(215, 530), drop(595, 530), lab(165, 445, 'roots', 30, '#fff'), arrow(205, 438, 318, 430).replace(INK, '#fff'), lab(600, 320, 'stem', 30), arrow(560, 312, 412, 312), lab(640, 120, 'leaves', 30), arrow(590, 118, 478, 150), lab(130, 310, 'blue arrows:', 26), lab(130, 340, 'water', 26))
put('expl.2', plant(190, 320, 230, True), pot(190, 320, 1.3), lab(190, 520, 'dry soil', 30), lab(190, 560, 'leaves droop', 30), plant(590, 320, 230), pot(590, 320, 1.3), lab(590, 520, 'damp soil', 30), lab(590, 560, 'leaves stand up', 30), dashed([(400, 60), (400, 560)]), drop(510, 250), drop(672, 260))
put('expl.2.0', path('M200,90 C290,90 310,230 200,262 C90,230 110,90 200,90Z', '#7cc0ea'), poly([(190, 260), (210, 260), (218, 280), (182, 280)], '#7cc0ea'), lab(200, 330, 'full balloon: firm', 28), even(lf(520, 190, 2.4, -14)), ln('M440,205 L520,190', 9, GR), lab(590, 330, 'full leaf: firm', 28), dashed([(30, 352), (770, 352)]), path('M120,450 C130,420 180,455 215,435 C260,415 300,440 290,470 C270,500 130,505 120,450Z', '#a8d4ee'), lab(200, 560, 'half full: floppy', 28), ln('M440,400 L520,405', 9, '#9db46a'), g(path('M0,0 C40,-20 70,10 62,60 C60,100 40,122 30,128 C10,90 -14,40 0,0Z', '#a5ad5c'), 520, 405), lab(600, 560, 'less water: floppy', 28))
def cutpot(x, wet):
    R = random.Random(5); b = path(f'M{x-140},230 L{x+140},230 L{x+108},500 L{x-108},500Z', WATER if wet else '#fff6e0')
    for i in range(9):
        for j in range(9):
            X = x-116+j*29+(i % 2)*14; Y = 250+i*29; lim = 138-(Y-230)*.118-16
            if abs(X-x) < lim: b += f'<circle cx="{X}" cy="{Y}" r="{11+R.random()*3:.0f}" fill="{WET if wet else SOIL}"/>'
    return b + roots(x, 235, '#7a4a2a' if wet else '#fffdf5', 1.2)
put('expl.3', cutpot(200, False), plant(200, 232, 150, n=3), cutpot(600, True), plant(600, 232, 130, True), lab(200, 545, 'damp: air in the gaps', 28), lab(600, 545, 'soggy: gaps full of water', 28), lab(200, 580, 'white roots', 26), lab(600, 580, 'brown, rotting roots', 26))
put('expl.4', sun(120, 110, 50), even(lf(200, 380, 5.6, -12)), arr(190, 150, 330, 245, '#f6a02c', 10), lab(300, 120, 'light', 32), b_arr(70, 430, 190, 392), lab(110, 480, 'water', 32), lab(110, 514, 'from the roots', 26), arr(690, 140, 575, 225, '#8a93a6'), lab(690, 115, 'air', 32), rect(330, 285, 190, 62, '#fffdf5', 14), lab(425, 327, 'sugar', 32), lab(470, 515, 'the leaf makes sugar,', 28), lab(470, 551, "the plant's own food", 28))
put('expl.5', win(70, 40, 240, 190), plate(200, 400, 'green', 150), path('M440,400 C440,130 760,130 760,400Z', '#5a6172'), plate(600, 400, 'yellow', 140), thin(440, 400, 455, 400), lab(200, 500, 'by the window', 30), lab(200, 538, 'short and green', 28), lab(600, 500, 'under a steel bowl', 30), lab(600, 538, 'tall, thin, yellow', 28), lab(600, 120, 'bowl (cut open)', 26))
def fd(x, fr, h):
    b = el(x, 400, 62, 46, SEED) + el(x, 400, 50, 35, '#fffdf5')
    b += f'<clipPath id="c{x}"><rect x="{x-60}" y="{435-70*fr}" width="120" height="90"/></clipPath><ellipse cx="{x}" cy="400" rx="50" ry="35" fill="#f6a93b" clip-path="url(#c{x})"/>'
    return ((sprout(x+50, 372, h, YE, 10, 9) if h else '') + b)
put('expl.5.0', fd(140, 1, 0), fd(400, .55, 90), fd(650, .12, 230), lab(140, 500, 'day 1', 30), lab(400, 500, 'day 3', 30), lab(650, 500, 'day 5', 30), rect(215, 530, 30, 30, '#f6a93b', 4), lab(260, 555, 'food packed in the seed', 27, a='start'))
put('expl.6', rect(-10, 250, 820, 370, SOIL, 0), seedb(200, 480, .5), ln('M200,452 C190,420 205,380 200,310', 10, '#fbf3c4'), lf(200, 312, .4, -70, YE), lf(200, 312, .4, -115, YE), seedb(590, 480, .5), ln('M590,452 C580,380 600,300 590,140', 10, '#d9efb4'), lf(590, 145, .9, -28), lf(590, 145, .9, 208), sun(90, 90, 36), rect(265, 355, 180, 46, '#fff6e0'), lab(355, 387, 'long stem', 27), arrow(262, 378, 216, 372), rect(270, 455, 170, 46, '#fff6e0'), lab(355, 487, 'dark soil', 27), lab(200, 575, 'first', 30, '#fff'), lab(590, 575, 'some days later', 30, '#fff'), lab(420, 90, 'light, so the', 26), lab(420, 122, 'leaves open', 26))
def turned(x, y, w, col): return plate(x, y, 'wet', w) + ''.join(sprout(x-w*.55+i*w*.22, y+(i % 2)*8-4, (98+(i*17) % 24)*w/105, col, (-26, -10, 6, 24, 12, 40)[i], 6) for i in range(6))
put('expl.7', turned(180, 360, 145, YE), turned(610, 360, 145, GR), sun(620, 90, 38), arrow(345, 300, 430, 300), lab(390, 262, '1 day', 30), lab(390, 345, 'in the light', 26), lab(180, 470, 'just out of the dark', 29), lab(610, 470, 'the same sprouts', 29), lab(610, 508, 'the next day', 29))
put('expl.7.0', sun(110, 100, 46), arr(185, 130, 300, 185, '#f6a02c'), rect(-10, 410, 820, 220, WET, 0), ln('M400,410 C396,330 404,260 400,190', 30, '#d9efb4'), even(lf(402, 190, 2, -24)), even(lf(398, 190, 2, 204)), ln('M400,412 C410,450 390,500 402,560', 18, '#fffdf5'), ''.join(dot(x, y, 7, '#d9622b') for x, y in ((300, 180), (340, 190), (322, 158), (460, 190), (500, 180), (478, 158), (400, 240), (396, 290), (402, 340), (398, 385), (402, 440), (397, 485), (400, 530))), lab(620, 300, 'orange dots: parts', 27), lab(620, 334, 'that sense light', 27), lab(620, 372, '(really far too', 24), lab(620, 402, 'small to see)', 24), lab(600, 120, 'leaves', 29), lab(300, 320, 'stem', 29), lab(300, 500, 'root', 29, '#fff'))
put('expl.8', sun(100, 90, 48), halfcab(450, 320, 1.15), ''.join(arr(a, b, c, e, '#f6a02c') for a, b, c, e in ((180, 90, 345, 150), (165, 140, 278, 215), (130, 175, 250, 320))), lab(620, 60, 'outside: light', 28), lab(620, 94, 'falls here', 28), arrow(600, 105, 545, 155), rect(340, 340, 220, 50, '#fffdf5', 12), lab(450, 375, 'dark in here', 27), lab(400, 575, 'hardly any light gets to the middle', 29))
R = random.Random(2)
put('expl.9', rect(-10, -10, 820, 620, '#7fbf5a', 0), rect(170, 300, 460, 130, '#f1e6a0', 4), ''.join(thin(x, y, x+R.randint(-5, 5), y-20, '#3f8a35' if not (165 < x < 635 and 295 < y < 440) else '#cdbb55', 4) for x, y in [(R.randint(10, 790), R.randint(30, 590)) for _ in range(900)]), g(rect(0, 0, 460, 110, '#b98050', 4) + thin(10, 38, 450, 38) + thin(10, 74, 450, 74), 190, 130, 1, -8), rect(215, 340, 370, 50, '#fffdf5'), lab(400, 375, 'the plank was here', 29), rect(230, 500, 340, 50, '#fffdf5'), lab(400, 535, 'green grass all around', 29))
put('expl.10', win(40, 40, 260, 330), ln('M560,400 C560,300 530,220 430,170', 13, GR), lf(432, 170, 1.1, 190), lf(445, 178, 1, 250), lf(500, 212, 1, 170), lf(535, 262, 1, 185), lf(520, 236, 1, 285), pot(560, 410, 1.2), f'<path d="M588,392 C588,290 560,205 470,142" fill="none" stroke="#d9622b" stroke-width="5" stroke-dasharray="12 9"/>', lab(670, 190, 'this side', 28), lab(670, 224, 'grew longer', 28), lab(170, 430, 'light comes', 28), lab(170, 464, 'from here', 28))
def tick(x, y): return path(f'M{x-14},{y} L{x-3},{y+12} L{x+16},{y-16}', 'none', 7, '#3f8a35')
put('expl.11', plate(220, 180, 'wet', 130), plate(580, 180, 'wet', 130), bowl(580, 192, 145, 120), sun(110, 70, 30), ''.join(lab(400, 300+i*52, t, 29)+tick(220, 290+i*52)+tick(580, 290+i*52) for i, t in enumerate(('same seeds', 'same cloth', 'same water'))), dashed([(60, 430), (740, 430)]), lab(400, 490, 'only this is different', 29), lab(220, 545, 'light', 34, '#d9622b'), lab(580, 545, 'dark', 34, '#d9622b'))
# ---- steps
def spoon(x, y, f=WATER): return ln(f'M{x+40},{y} L{x+130},{y-40}', 9, STEEL) + el(x, y+10, 42, 18, STEEL) + el(x, y+7, 32, 11, f)
put('setup.e1.0', plate(140, 380, 'dry', 115), plate(400, 380, 'wet', 115), plate(660, 380, 'wet', 115), ''.join(drop(x+k*38, 265, .9) for x in (400, 660) for k in (-1, 0, 1)), lab(140, 275, 'no water', 28), lab(400, 215, '3 spoons', 28), lab(660, 215, '3 spoons', 28), lab(400, 90, '1 spoon of methi seeds on each plate', 31), label3(490, 28))
put('setup.e1.2', *(plate(x, 250, 'dry' if i == 0 else 'wet', 110) + q(x, 170, 80) + rect(x-45, 400, 90, 70, '#fffdf5') for i, x in enumerate((140, 400, 660))), label3(345, 27), lab(400, 530, 'What colour will you need in each box?', 30))
put('setup.e1.3', plate(140, 400, 'dry', 110), plate(400, 400, 'wet', 110), plate(660, 400, 'wet', 110), spoon(400, 280), spoon(640, 280), drop(400, 330, .7), drop(640, 330, .7), lab(140, 290, 'no water', 28), lab(400, 190, '2 spoons', 28), lab(640, 190, '2 spoons', 28), label3(500, 28), lab(400, 80, 'days 2, 3 and 4', 32))
put('setup.e1.4', plate(140, 430, 'dry', 105), el(400, 430, 105, 34, STEEL), el(660, 430, 105, 34, STEEL), q(140, 350), q(400, 385), q(660, 385), bowl(660, 280), hand(660, 180, 760, 20), arrow(540, 330, 540, 220), lab(140, 510, 'plate 1', 28), lab(400, 510, 'plate 2', 28), lab(660, 510, 'plate 3', 28), lab(280, 80, 'day 5: lift the bowl', 32))
put('setup.e1.5', win(40, 40, 260, 190), el(200, 400, 125, 40, STEEL), q(200, 345, 90), lab(200, 490, 'plate 3 today', 29), rect(470, 190, 260, 240, '#fffdf5'), rect(490, 210, 220, 160, '#dfe6ee', 2), el(600, 320, 80, 24, STEEL), q(600, 285, 60), lab(600, 490, "yesterday's photo", 29), lab(530, 90, 'day 6: what has changed?', 31))
put('setup.a1.1', win(40, 40, 260, 260), plant(480, 330, 230), pot(480, 340, 1.6), rect(355, 308, 250, 20, WET, 8), hand(565, 326, 750, 130), lab(480, 575, 'Is the soil dry or damp?', 31))
def cab(x, y, s=1): return g(circ(0, 0, 130, GR) + path('M0,-130 C-60,-60 -60,60 0,130', 'none') + path('M0,-130 C70,-50 60,70 0,130', 'none') + path('M-128,-20 C-60,-50 60,-50 128,-20', 'none') + path('M-60,-115 C-130,-40 -110,70 -40,122', DG), x, y, s)
put('setup.a2.0', el(330, 470, 260, 46, STEEL), cab(330, 320, 1.1), g(path('M0,0 C60,-110 170,-90 190,0 C170,90 60,110 0,0Z', DG) + thin(10, 0, 170, 0) + thin(70, 0, 110, -50) + thin(70, 0, 110, 50), 500, 270, 1, -20), hand(600, 240, 770, 90), curve('M455,200 Q510,130 570,150'), lab(330, 570, 'take off one leaf at a time', 30))
put('setup.a2.1', *(g(path('M0,-100 C70,-90 80,40 0,90 C-80,40 -70,-90 0,-100Z', '#fffdf5') + thin(0, -80, 0, 80), 85+i*126, 290, .82-.05*i) + lab(85+i*126, 430, str(i+1), 32) for i in range(6)), lab(130, 130, 'came off first', 28), lab(660, 130, 'came off last', 28), arrow(260, 120, 530, 120), lab(400, 530, 'What do you see in your row?', 31))
put('setup.a2.2', rect(90, 440, 560, 46, '#c98f55'), cab(330, 320, .95), g(poly([(0, 0), (250, 0), (250, 50), (20, 50)], '#dfe4ec') + rect(250, 2, 120, 40, '#4d4660'), 250, 110), dashed([(330, 170), (330, 440)]), lab(400, 560, 'Only the grown-up uses the knife', 31))
put('setup.a3.1', rect(30, 190, 740, 26, '#c98f55'), el(105, 172, 62, 15, STEEL), path('M225,90 L285,90 L275,188 L235,188Z', '#dff1fa'), path('M355,100 Q400,85 445,100 L450,188 L350,188Z', '#eef6fa') + path('M380,98 Q400,60 420,98', 'none'), rect(510, 120, 90, 68, '#c49a6c', 2), path('M650,120 Q690,105 740,122 L745,188 Q700,176 648,188Z', '#f2a7b5'), lab(105, 250, 'steel plate', 25), lab(255, 250, 'glass', 25), lab(400, 250, 'plastic bag', 25), lab(555, 250, 'cardboard', 25), lab(700, 250, 'thin cloth', 25), *(f'<ellipse cx="{x}" cy="400" rx="115" ry="62" fill="#fffdf5" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + lab(x, 505, a, 27) + lab(x, 538, b, 27) for x, a, b in ((140, 'light goes', 'through'), (400, 'a little', 'goes through'), (660, 'no light', 'goes through'))))
put('setup.p1.1', rect(120, 330, 480, 150, '#3aa79a'), rect(135, 310, 450, 40, WET, 4), ''.join(sprout(170+i*42, 318, 46+(i*11) % 14, GR) for i in range(8)), el(360, 492, 300, 24, STEEL), hand(540, 325, 740, 130), lab(400, 575, 'Is it dry? Then sprinkle water.', 31), lab(230, 190, 'touch the soil', 30))
put('setup.c1.0', el(330, 440, 260, 62, STEEL), el(330, 432, 220, 44, '#cfe6f7'), ''.join(sprout(150+i*40, 438+(i % 2)*12, 56, GR) for i in range(8)), path('M470,305 C445,330 430,345 430,425 L455,425 C455,350 470,335 490,322Z', WATER), g(path('M-45,-55 L45,-55 L34,55 L-34,55Z', '#f2a7b5'), 530, 250, 1.1, -112), arm(770, 130, 590, 235), lab(260, 200, 'pour on one corner', 30), lab(330, 560, 'What happens to the sprouts?', 31))
put('setup.c1.2', *(sprout(75+i*72, 330, 120, GR, 0, 8) + lab(75+i*72, 385, str(i+1), 32) for i in range(10)), rect(30, 328, 740, 10, WET, 2), lab(400, 480, 'How many of your 10 are still standing?', 31))
def card(x, y, a, b=''): return rect(x-110, y-65, 220, 130, '#fffdf5') + lab(x, y-4 if b else y+10, a, 28) + (lab(x, y+32, b, 28) if b else '')
def tag(x, y, f, a, b): return rect(x-150, y-60, 300, 120, f, 12) + lab(x, y-6, a, 28) + lab(x, y+32, b, 26)
put('setup.g1.0', tag(200, 190, '#9bd07c', 'GREEN', 'methi needs this'), tag(600, 190, '#c6c8cd', 'GREY', 'not needed, or bad'), ''.join(rect(325+i*5, 340-i*5, 140, 180, '#3aa79a') for i in range(4)), lf(360, 415, .9, 0, '#fffdf5'), lab(400, 565, '14 cards, mixed, face down', 29))
put('setup.g1.1', card(400, 140, 'A toy car'), q(400, 290, 80), curve('M330,225 Q240,270 210,370'), curve('M470,225 Q560,270 590,370'), tag(200, 450, '#9bd07c', 'GREEN', 'methi needs this'), tag(600, 450, '#c6c8cd', 'GREY', 'not needed, or bad'))
put('setup.g1.2', tag(400, 110, '#9bd07c', 'GREEN', 'methi needs this'), *(rect(x-90, 250, 180, 150, '#fffdf5') + q(x, 355, 84) + lab(x, 445, str(i+1), 30) for i, x in enumerate((160, 400, 640))), lab(400, 530, 'Which three things does methi need?', 31))
def cray(x, y, f): return rect(x-22, y-60, 44, 130, f, 4) + poly([(x-22, y-60), (x+22, y-60), (x, y-105)], '#f4d9b0') + poly([(x-8, y-89), (x+8, y-89), (x, y-105)], f)
put('setup.g2.1', card(400, 170, 'Under a', 'steel bowl'), q(400, 400, 110), cray(170, 380, '#4f9d3c'), cray(630, 380, '#f3cf3a'), lab(170, 500, 'green?', 32), lab(630, 500, 'yellow?', 32))
put('setup.g2.2', rect(230, 130, 340, 210, '#fffdf5'), lab(400, 190, 'Some methi sprouts', 29), lab(400, 226, 'grew…', 29), q(400, 315, 76), cray(130, 270, '#4f9d3c'), cray(670, 270, '#f3cf3a'), lab(400, 440, 'Think of a new place.', 32), lab(400, 484, 'Your grown-up has to guess!', 30))
c = [(400, 235, 70), (320, 265, 62), (480, 265, 62), (350, 325, 66), (450, 325, 66), (400, 295, 64), (270, 325, 48), (530, 325, 48)]
put('expl.9.0', ''.join(g(path('M0,40 C-70,-20 -90,-190 -20,-260 C40,-200 70,-60 0,40Z', f) + thin(-3, 20, -18, -220), x, y, 1, r) for x, y, r, f in ((330, 430, -62, DG), (470, 430, 68, DG), (300, 420, -28, GR), (500, 420, 36, GR))), ''.join(circ(x, y, r, '#fffbea') for x, y, r in c), ''.join(f'<path d="M{x-r*.5},{y-5} q{r*.25},-16 {r*.5},0 q{r*.25},-16 {r*.5},0" fill="none" stroke="#c9bd8c" stroke-width="4"/>' for x, y, r in c), g(path('M0,40 C-70,0 -80,-90 -20,-150 C40,-90 70,-20 0,40Z', GR) + thin(-3, 20, -16, -115), 300, 480, 1, -20), g(path('M0,40 C-70,0 -80,-90 -20,-150 C40,-90 70,-20 0,40Z', GR) + thin(-3, 20, -16, -115), 510, 485, 1, 30), g(path('M0,40 C-70,0 -80,-70 -10,-110 C50,-70 70,-20 0,40Z', DG) + thin(0, 20, -8, -80), 405, 490), lab(400, 90, 'white part', 30), arrow(400, 104, 400, 158), lab(400, 575, 'green leaves keep some of the sun off', 29))
