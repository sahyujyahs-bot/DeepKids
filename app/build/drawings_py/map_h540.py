"""Code-drawn set-up cards and 'spot it' pictures (batch h540) for Science units. Flat diagrams and made-up schematics, no real places.
python3 app/build/drawings_py/map_h540.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY, PAPER, SKIN, W = '#fff6e0', '#7fb7e6', '#9aa0b4', '#d9dce6', '#fffdf5', '#e9b48a', '#ffffff'
RED, ORG, YEL, GRN, BLU, PUR = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
TICK, CROSS, WARN, STEEL, WOOD, NIGHT = '#2a9d5c', '#d7263d', '#e08a1e', '#c9ced9', '#c9a778', '#1f2a5c'
def sun_at(x, y): return ''
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s, col=None): return T(400, 40, s, 't').replace('<text', f'<text style="fill:{col}"' if col else '<text')
def txt(x, y, s, size=21, col=INK, a='middle', w=600, bg=CREAM):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:{bg};stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def arrow(ps, col=INK, w=5):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 12 + w * 2
    head = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    body = ps[:-1] + [(x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a))]
    return (f'<polyline points="{pts(body)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
def tick(x, y, s=1): return f'<path d="M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}" fill="none" stroke="{TICK}" stroke-width="{7*s}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, s=1): return ln(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, CROSS, 7 * s) + ln(x + 12 * s, y - 12 * s, x - 12 * s, y + 12 * s, CROSS, 7 * s)
def scribble(x, y, w, col='#7a8296', sw=3):
    d = f'M{x},{y}'; n = max(2, int(w // 14))
    for i in range(n): d += f' q7,-9 14,0'
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
def sheet(x, y, w, h, fill=PAPER, rules=0):
    b = rect(x, y, w, h, fill, 4, 6)
    return b
def cloud(x, y, s=1, fill=W):
    return (f'<g transform="translate({x} {y}) scale({s})">' + circ(-34, 8, 26, fill, 4) + circ(0, -10, 36, fill, 4) + circ(36, 6, 28, fill, 4)
            + f'<rect x="-56" y="8" width="118" height="28" fill="{fill}"/>' + ln(-60, 36, 64, 36, INK, 4) + '</g>')
def tubeshade(x, y, w, h, fill): return rect(x, y, w, h, fill, 4, 8)

# ============ closest cousins ============
U = 'sci.evolution.closest-cousins.L5'
b = sheet(150, 70, 500, 500) + plain(400, 120, 'Only humans can...', 32, w=800)
for i in range(6):
    y = 190 + i * 62
    b += plain(190, y + 8, f'{i+1}.', 28, w=700) + scribble(225, y + 12, 250, '#7a8296') + ln(215, y + 22, 520, y + 22, '#c9d8ee', 2)
    b += tick(580, y) if i in (0, 2, 3, 5) else plain(580, y + 14, '?', 44, WARN, w=800)
b += tick(215, 548, .8) + plain(240, 556, 'sure', 24, a='start') + plain(405, 560, '?', 40, WARN, w=800) + plain(430, 556, 'not sure', 24, a='start')
put(U, 'setup.a1.1', b + title('Mark each one'))
b = f'<g transform="rotate(-3 400 320)">' + rect(130, 110, 540, 410, W, 5, 28) + rect(150, 130, 500, 370, '#eaf4ff', 3, 20)
b += plain(400, 275, 'PLACE', 100, '#2a6eaf', w=800) + ln(250, 305, 550, 305, INK, 3)
b += plain(400, 365, 'Ladakh is cold.', 38, w=700) + plain(400, 420, 'Chennai is warm.', 38, w=700) + '</g>'
b += arrow([(660, 480), (700, 420)], INK, 5) if False else ''
put(U, 'setup.g2.2', b + title('Turn the card over'))

# ============ population change: which bowl ============
U = 'sci.evolution.population-change.L5'
b = sheet(80, 70, 640, 500) + plain(400, 118, 'Which bowl? 12 guesses', 30, w=800)
guess = (2, 1, 3, 3, 2, 1, 2, 3, 1, 2, 3, 1); right = (1, 4, 6, 10)
for i in range(12):
    col, row = divmod(i, 6); x = 120 + col * 310; y = 170 + row * 62
    b += plain(x, y + 10, f'{i+1}', 26, w=700) + plain(x + 40, y + 10, f'Bowl {guess[i]}', 26, a='start') + ln(x - 14, y + 24, x + 255, y + 24, '#c9d8ee', 2)
    if i in right: b += tick(x + 215, y)
b += tick(300, 538, .8) + plain(325, 546, '= right guess. Count them.', 24, a='start')
put(U, 'setup.a6.2', b + title('Guess, then count the ticks'))

# ============ food: packets ============
def packet(x, y, w, h, fill, crimp=16):
    top = ''.join(f'{x + k * (w / 10):.0f},{y + (crimp if k % 2 else 0)} ' for k in range(11))
    bot = ''.join(f'{x + w - k * (w / 10):.0f},{y + h - (crimp if k % 2 else 0)} ' for k in range(11))
    return f'<polygon points="{top}{bot}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
U = 'sci.food.food-safety.L5'
b = packet(190, 70, 420, 500, '#fbe9b7')
for i, wd in enumerate((300, 340, 260)): b += rect(235, 125 + i * 34, wd, 14, '#e2cf9a', 0, 7)
b += rect(235, 245, 150, 80, W, 3, 6)
for k in range(6): b += ln(245, 262 + k * 10, 375, 262 + k * 10, '#c9ced9', 3) if k < 5 else ''
b += plain(400, 405, 'Store in a cool,', 34, w=700) + plain(400, 448, 'dry place.', 34, w=700)
b += f'<ellipse cx="400" cy="418" rx="178" ry="62" fill="none" stroke="{RED}" stroke-width="7" transform="rotate(-2 400 418)"/>'
b += rect(235, 505, 330, 14, '#e2cf9a', 0, 7)
put(U, 'spot.0', b + title('The back of a food packet'))
U = 'sci.food.nutrients.L3'
b = rect(30, 440, 740, 30, WOOD, 4, 4) + rect(60, 470, 680, 16, '#a98853', 3, 3)
b += packet(180, 110, 230, 330, '#eef6ff', 14) + rect(205, 200, 180, 70, '#ffd84a', 4, 14) + plain(295, 250, 'iodised', 40, w=800) + plain(295, 170, 'SALT', 52, '#2a6eaf', w=800)
b += plain(295, 330, '1 kg', 34, w=700) + ln(215, 300, 375, 300, '#b9c9e0', 3)
# a steel dabba beside the packet
b += rect(500, 330, 190, 110, STEEL, 4, 8) + rect(490, 312, 210, 28, '#dfe3ec', 4, 8) + ln(520, 350, 520, 425, W, 5)
b += txt(595, 395, 'steel dabba', 21)
put(U, 'spot.2', b + title('Salt on a kitchen shelf'))

# ============ forces ============
U = 'sci.forces.direction-and-size.L4'
b = rect(60, 80, 250, 230, '#1f2a5c', 4, 8) + circ(120, 140, 30, '#f5f0c8', 3) + circ(136, 131, 25, '#1f2a5c', 0)
for sx, sy in ((210, 120), (260, 180), (190, 230), (270, 110), (130, 260)): b += circ(sx, sy, 4, '#f5f0c8', 0)
b += ln(185, 80, 185, 310, INK, 4) + ln(60, 195, 310, 195, INK, 4)
b += rect(30, 470, 740, 30, WOOD, 4, 4)
b += f'<path d="M230,380 h340 q-10,90 -170,90 q-160,0 -170,-90z" fill="{STEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' if False else ''
b += f'<path d="M290,350 h330 q-12,115 -165,115 q-153,0 -165,-115z" fill="{STEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + elp(455, 350, 165, 26, '#a9d3f2', 4)
for sx, sy in ((350, 350), (395, 358), (440, 350), (490, 360), (535, 352), (575, 350), (375, 340), (470, 340), (520, 342), (420, 366), (555, 365)): b += elp(sx, sy, 15, 8, '#8fbf5a', 2.5, (sx * 7) % 60 - 30)
b += txt(455, 545, 'moong seeds under water', 24) + txt(185, 345, 'evening', 22)
put(U, 'setup.p1.0', b + title('Day 1: soak the seeds overnight'))
U = 'sci.forces.direction-and-size.L5'
b = rect(30, 220, 56, 280, '#8a5a3a', 4, 6) + rect(10, 480, 100, 26, '#6e4528', 4, 6) + plain(58, 205, 'chair', 22, a='middle') .replace('<text', '<text')
b += ln(86, 300, 220, 300, INK, 4) + rect(220, 282, 320, 36, '#f2c56b', 4, 18) + ln(540, 300, 714, 300, INK, 4)
b += circ(222, 300, 8, INK, 0) + circ(538, 300, 8, INK, 0)
b += circ(310, 300, 7, INK, 0) + circ(450, 300, 7, INK, 0)
b += ln(310, 322, 310, 400, INK, 2.5) + ln(450, 322, 450, 400, INK, 2.5) + plain(310, 428, 'dot 1', 26) + plain(450, 428, 'dot 2', 26)
b += txt(380, 260, 'rubber band', 24) + txt(150, 340, 'thread', 24) + txt(620, 340, 'thread', 24)
b += rect(714, 220, 56, 280, '#8a5a3a', 4, 6) + rect(690, 480, 100, 26, '#6e4528', 4, 6) + ln(700, 300, 714, 300, INK, 4)
b += arrow([(310, 470), (450, 470)], INK, 4) + arrow([(450, 470), (310, 470)], INK, 4)
put(U, 'setup.ch1.1', b + title('A band in the thread, two pen dots'))
U = 'sci.forces.everyday-forces.L4'
b = ''
for i in range(3): b += rect(70 + i * 14, 180 - i * 14, 220, 290, W, 4, 4)
b += txt(180, 510, '3 sheets', 24) + arrow([(300, 320), (390, 320)], INK, 6) + pth('M300,300 q45,-60 90,0', 'none', 0) if False else ''
b += arrow([(310, 330), (410, 330)], INK, 6)
b += rect(450, 150, 260, 320, '#bfe3f5', 4, 4) + rect(450, 150, 22, 320, '#8fb9d4', 4, 0) + plain(595, 280, 'My forces', 34, w=800) + plain(595, 322, 'notebook', 34, w=800)
for sy in (210, 400): b += rect(448, sy - 6, 30, 12, STEEL, 3, 3)
b += txt(461, 130, 'folded in half, stapled', 22, a='start')
put(U, 'setup.p1.0', b + title('Fold three sheets in half'))
U = 'sci.forces.fields.L4'
b = rect(30, 500, 740, 36, WOOD, 4, 4)
b += rect(300, 360, 260, 140, '#e7d1a7', 4, 4) + plain(430, 450, 'box', 26)
b += circ(300, 360, 7, INK, 3)
b += poly([(560, 360), (335, 230), (323, 252), (548, 382)], '#d9b87f', 4)
b += f'<g transform="translate(352 262) rotate(30)">' + rect(0, 0, 44, 22, RED, 4, 3) + rect(44, 0, 30, 22, BLU, 4, 3) + '</g>'
b += pth('M300,360 L337,282', 'none', 3, 'stroke-dasharray="7 6"') + circ(345, 282, 9, 'none', 3, 'stroke-dasharray="5 4"')
b += ln(300, 360, 276, 476, INK, 3) + pth('M276,474 q-12,6 -2,18 q12,6 14,-6 q0,-14 -12,-12', 'none', 4, 'style="stroke:#6a7090"')
b += rect(190, 490, 140, 14, STEEL, 4, 6)
b += ''.join(ln(x1, y1, x2, y2, WARN, 4) for x1, y1, x2, y2 in ((240, 470, 222, 452), (276, 462, 276, 440), (314, 470, 332, 452)))
b += txt(180, 190, 'magnet under the lid', 24, a='middle') + arrow([(230, 200), (330, 268)], INK, 3)
b += txt(560, 300, 'lid lifted', 24, a='start') + arrow([(556, 292), (500, 262)], INK, 3)
b += arrow([(205, 400), (205, 460)], INK, 4) + txt(190, 380, 'clip falls', 24, a='end')
b += txt(260, 572, 'tin lid: clatter!', 24)
put(U, 'setup.c1.1', b + title('Lift the lid: the clip drops'))

U = 'sci.forces.four-forces.L5'
b = rect(60, 150, 380, 240, '#7fb7e6', 5, 24) + rect(60, 200, 380, 56, '#2b2f45', 0) + ln(60, 200, 440, 200, INK, 4) + ln(60, 256, 440, 256, INK, 4)
b += rect(90, 300, 80, 56, '#f2d27a', 3, 8) + ln(90, 328, 170, 328, INK, 2) + ln(130, 300, 130, 356, INK, 2)
b += scribble(210, 335, 190, '#2a4a7a', 3.5) + txt(250, 140, 'bank card', 26) + txt(250, 430, 'magnetic strip', 24) + arrow([(250, 410), (250, 262)], INK, 3)
mx, my = 600, 270
b += f'<path d="M{mx-70},{my+90} L{mx-70},{my-20} A70,70 0 0 1 {mx+70},{my-20} L{mx+70},{my+90} L{mx+34},{my+90} L{mx+34},{my-20} A34,34 0 0 0 {mx-34},{my-20} L{mx-34},{my+90}Z" fill="{STEEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += poly([(mx-70, my+30), (mx-34, my+30), (mx-34, my+90), (mx-70, my+90)], RED, 5) + poly([(mx+34, my+30), (mx+70, my+30), (mx+70, my+90), (mx+34, my+90)], BLU, 5)
b += ln(mx - 120, my - 100, mx + 120, my + 140, CROSS, 14) + ln(mx + 120, my - 100, mx - 120, my + 140, CROSS, 14) + txt(mx, 440, 'keep magnets away', 26)
put(U, 'spot.4', b + title('A bank card and a magnet'))

U = 'sci.genetics.dna-and-rna.L4'
rnd = random.Random(40); cols = [RED, YEL, BLU, GRN]
b = plain(400, 100, 'Original strip: 40 boxes', 28, w=700)
for r in range(2):
    for k in range(20):
        b += rect(60 + k * 34.5, 140 + r * 120, 34.5, 70, rnd.choice(cols), 3.5, 0)
b += ''.join(circ(150 + i * 140, 480, 14, c, 3) for i, c in enumerate(cols)) + txt(400, 540, 'four colours, in a random order', 26)
b += ''.join(rect(52 + 0, 0, 0, 0, 'none', 0) for _ in range(0))
put(U, 'setup.ch1.0', b + title('Make an original strip'))

U = 'sci.gravity.weight-and-mass.L5'
b = rect(30, 500, 740, 30, '#8a5a3a', 4, 4) + rect(50, 400, 700, 100, '#6f86b8', 4, 16)
b += pth('M70,400 L70,320 Q70,290 100,290 L300,290 Q380,380 460,290 L480,290 L480,400Z', '#9fb4de', 4)
b += pth('M70,400 L70,320 Q70,290 100,290 L300,290 Q380,380 460,290 L480,290 L480,400', 'none', 4)
b += pth('M500,400 L500,250 Q500,200 560,200 L680,200 Q740,200 740,250 L740,400Z', '#f7d9c4', 4)
b += pth('M510,215 q8,6 14,20 M730,215 q-8,6 -14,20', 'none', 3) + pth('M520,300 q100,30 210,0', 'none', 2.5, 'style="stroke:#d6b8a2"')
b += arrow([(270, 180), (290, 260)], INK, 4) + txt(270, 160, 'a dip where someone sat', 24) + txt(620, 160, 'a plump pillow', 24)
b += txt(275, 450, 'cushion', 24, W, bg='#6f86b8') if False else ''
put(U, 'spot.5', b + title('A cushion that holds a dip'))

U = 'sci.health.diseases-and-medicines.L5'
b = poly([(120, 200), (680, 200), (680, 440), (120, 440)], '#fffdf5', 5) + rect(120, 150, 560, 50, '#4a8fd6', 5, 0) + poly([(120, 150), (160, 120), (640, 120), (680, 150)], '#6aa6e2', 5)
b += plain(400, 300, 'Mfg. 03/2025', 44, w=700) + plain(400, 380, 'Exp. 02/2027', 44, w=700)
b += pth('M200,400 q200,24 400,0', 'none', 2) if False else ''
b += f'<ellipse cx="400" cy="293" rx="190" ry="40" fill="none" stroke="{RED}" stroke-width="6"/><ellipse cx="400" cy="373" rx="190" ry="40" fill="none" stroke="{RED}" stroke-width="6"/>'
b += txt(400, 500, 'made on, and use before', 26)
put(U, 'spot.2', b + title('Two dates on the carton'))

U = 'sci.health.diseases-of-modern-living.L5'
b = sheet(40, 80, 720, 460)
for i, (h, c, items) in enumerate((('Iron foods', '#f7c7a9', ('ragi', 'bajra', 'rajma', 'chana')), ('Helpers', '#cfe9b6', ('lemon', 'amla', 'guava')), ('Blockers', '#f3b7b7', ('tea', 'coffee')))):
    x = 60 + i * 235
    b += rect(x, 100, 220, 60, c, 4, 8) + plain(x + 110, 142, h, 30, w=800) + ln(x, 160, x, 520, INK, 3) if False else rect(x, 100, 220, 60, c, 4, 8) + plain(x + 110, 142, h, 30, w=800)
    b += rect(x, 160, 220, 360, 'none', 3)
    for k, it in enumerate(items): b += plain(x + 110, 220 + k * 70, it, 32, w=600)
put(U, 'setup.a4.0', b + title('Sort foods into three columns'))
b = ''
plates = (('Plate 1', ('ragi roti', 'chana', 'lemon')), ('Plate 2', ('bajra roti', 'rajma', 'amla')), ('Plate 3', ('ragi', 'sesame', 'guava')))
for i, (h, items) in enumerate(plates):
    x = 135 + i * 265
    b += circ(x, 290, 118, W, 5) + circ(x, 290, 90, '#f3f6fb', 3)
    for k, it in enumerate(items): b += plain(x, 262 + k * 40, it, 28, w=600)
    b += plain(x, 450, h, 30, w=800)
put(U, 'setup.a4.1', b + title('Plan three plates for a day'))

U = 'sci.health.exercise-and-rest.L4'
def window(x, y, w, h, opened):
    b = rect(x, y, w, h, '#bfe3f5', 5, 4) + ln(x + w / 2, y, x + w / 2, y + h, INK, 4)
    if opened: b = rect(x, y, w, h, '#bfe3f5', 5, 4) + poly([(x + w / 2, y), (x + w / 2 + 46, y + 14), (x + w / 2 + 46, y + h - 14), (x + w / 2, y + h)], '#9fd2ee', 4)
    return b
def cloth(x, y, wet=True):
    b = ln(x - 80, y, x + 80, y, INK, 4) + poly([(x - 70, y), (x + 70, y), (x + 70, y + 120), (x + 40, y + 126), (x + 10, y + 120), (x - 20, y + 126), (x - 70, y + 120)], '#7fa8d6', 4)
    return b + ''.join(circ(px, py, 4, '#4aa3df', 1.5) for px, py in ((x - 40, y + 140), (x + 20, y + 150))) + ''.join(rect(x - 60 + k * 100, y - 8, 12, 22, '#e8593b', 3, 2) for k in range(2))
b = rect(30, 80, 360, 440, '#fffdf5', 4, 8) + window(70, 120, 160, 150, True) + cloth(180, 340) + rect(30, 500, 360, 20, WOOD, 4)
b += ''.join(arrow([(250 + k * 6, 160 + k * 40), (330 + k * 6, 160 + k * 40)], BLU, 4) for k in range(0, 0)) + arrow([(260, 150), (350, 150)], '#4a8fd6', 4)
b += arrow([(272, 200), (360, 200)], '#4a8fd6', 4) + txt(210, 70, '', 1)
b += plain(210, 560, 'near an open window', 26, w=700)
b += rect(410, 80, 360, 440, '#fffdf5', 4, 8) + window(450, 120, 160, 150, False) + cloth(660, 340) + rect(410, 500, 360, 20, WOOD, 4)
b += plain(590, 560, 'in a shut room', 26, w=700)
put(U, 'spot.3', b + title('Two wet cloths'))

U = 'sci.health.how-diseases-spread.L5'
b = rect(30, 500, 740, 30, WOOD, 4, 4) + rect(380, 80, 320, 420, '#efe3c8', 4, 4)
b += f'<path d="M180,470 Q100,470 100,360 Q100,300 150,270 L150,240 L250,240 L250,270 Q300,300 300,360 Q300,470 220,470Z" fill="#c0584a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += elp(200, 240, 62, 14, '#a4443a', 5) + elp(200, 226, 70, 14, STEEL, 5) + rect(130, 205, 140, 22, STEEL, 4, 10)
b += pth('M110,340 q90,26 180,0', 'none', 3, 'style="stroke:#e89a8e"') + rect(130, 470, 140, 20, '#8a5a3a', 4, 6)
b += circ(520, 120, 8, INK, 3) + ln(520, 120, 520, 330, INK, 8) + f'<path d="M480,330 h80 q0,60 -40,60 q-40,0 -40,-60Z" fill="{STEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += txt(200, 565, 'covered clay pot', 26) + txt(565, 350, 'ladle', 26, a='start') + txt(565, 380, 'on a hook', 24, a='start')
put(U, 'spot.3', b + title('Where drinking water is kept'))

U = 'sci.health.how-diseases-spread.L5'
b = plain(400, 316, 'village ring', 30, '#7a8296', w=700)
for i in range(12):
    a = -math.pi / 2 + i * math.pi / 6; cx, cy = 400 + 245 * math.cos(a), 320 + 195 * math.sin(a)
    sick = i in (2, 8)
    b += rect(cx - 42, cy - 32, 84, 64, '#ffe0e0' if sick else W, 4, 8) + plain(cx, cy + 4, f'{i+1}', 28, w=800)
    b += poly([(cx - 14, cy + 6), (cx, cy - 8), (cx + 14, cy + 6)], '#d9dce6', 0) if False else ''
    if sick: b += circ(cx + 30, cy - 24, 14, RED, 3.5)
b += circ(120, 568, 12, RED, 3) + plain(145, 576, '= sick', 26, a='start')
put(U, 'setup.g1.0', b + title('12 village cards, 2 are sick'))

U = 'sci.health.medicines-and-poisons.L4'
b = rect(30, 500, 740, 30, WOOD, 4, 4)
b += f'<path d="M110,330 L330,330 L300,500 L140,500Z" fill="#fde8ef" fill-opacity=".8" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += poly([(124, 400), (316, 400), (300, 500), (140, 500)], '#d6336c', 0) if False else ''
b += f'<path d="M118,380 L322,380 L300,500 L140,500Z" fill="#d6336c" stroke="none"/>' + f'<path d="M110,330 L330,330 L300,500 L140,500Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M400,200 L720,200 L690,500 L430,500Z" fill="#fde8ef" stroke="none"/><path d="M406,250 L714,250 L690,500 L430,500Z" fill="#f8c7da" stroke="none"/>'
b += f'<path d="M400,200 L720,200 L690,500 L430,500Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + pth('M400,200 Q560,100 720,200', 'none', 5)
b += elp(560, 200, 160, 14, 'none', 3) if False else ''
b += txt(220, 290, 'cup: deep colour', 26) + txt(560, 320, 'bucket: faint colour', 26) + txt(400, 560, 'same drops of colour in each', 26)
put(U, 'setup.a1.2', b + title('Compare the strength of the colour'))

U = 'sci.health.medicines-and-poisons.L5'
b = rect(30, 500, 740, 30, WOOD, 4, 4)
b += f'<path d="M80,330 L440,330 Q430,480 260,480 Q90,480 80,330Z" fill="{STEEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(260, 330, 180, 24, '#e8ecf4', 5)
rb = random.Random(8)
for k, (bx, by) in enumerate(((190, 332), (230, 322), (270, 334), (310, 322), (350, 332), (210, 346), (260, 346), (310, 346))): b += elp(bx, by, 17, 10, '#7a2f2f', 3, rb.randint(-30, 30))
b += sheet(500, 120, 260, 340)
b += plain(630, 165, 'dark beans', 26, w=800)
for k, (a, n) in enumerate((('start', 1), ('copy 1', 2), ('copy 2', 4), ('copy 3', 8))): b += plain(530, 225 + k * 70, a, 26, a='start') + plain(730, 225 + k * 70, n, 36, '#7a2f2f', a='end', w=800)
b += txt(260, 572, 'a growing group of dark beans', 26)
put(U, 'setup.a1.2', b + title('Count the dark beans each round'))

U = 'sci.health.safe-at-home.L2'
b = rect(30, 470, 740, 28, '#c9a778', 4, 4)
b += rect(60, 440, 320, 30, '#f2a53c', 4, 4) + rect(110, 330, 160, 110, '#4a6fa5', 4, 14) + pth('M150,330 q40,-60 80,0', 'none', 5) + arrow([(100, 400), (30, 400)], INK, 5) if False else ''
b += rect(60, 452, 320, 18, '#f2a53c', 4, 4) + rect(120, 342, 160, 110, '#4a6fa5', 4, 14) + pth('M160,342 q40,-60 80,0', 'none', 5)
b += arrow([(150, 530), (40, 530)], INK, 6) if False else ''
b += arrow([(300, 400), (370, 400)], INK, 6) if False else ''
b += txt(210, 530, 'slide on a cloth', 26) + arrow([(300, 410), (385, 410)], INK, 6)
for k in range(3): b += circ(480 + k * 70, 458, 12, '#f6c744', 4)
b += rect(450, 342, 190, 104, '#4a6fa5', 4, 14) + pth('M490,342 q55,-60 110,0', 'none', 5) + arrow([(660, 410), (740, 410)], INK, 6) if False else ''
b += rect(430, 342, 230, 104, '#4a6fa5', 4, 14) + pth('M490,342 q55,-60 110,0', 'none', 5)
b += arrow([(675, 400), (750, 400)], INK, 6) + txt(560, 530, 'roll on round pencils', 26)
b = b.replace(rect(430, 342, 230, 104, '#4a6fa5', 4, 14), rect(430, 342, 230, 92, '#4a6fa5', 4, 14))
put(U, 'setup.c3.2', b + title('Slide it or roll it: no lifting'))

U = 'sci.health.sleep.L5'
b = ''
b += txt(80, 520, 'sunrise', 24, a='start') + txt(740, 520, 'sunset (later)', 24, a='end') if False else ''
b += rect(80, 150, 640, 80, '#f6c744', 4, 8) + rect(80, 300, 440, 80, '#f6c744', 4, 8)
b += plain(400, 200, 'longer day', 34, w=800) + plain(300, 350, 'shorter day', 34, w=800)
b += ''.join(ln(x, 140 if x == 80 else 140, x, 400, INK, 3, '8 6') for x in (80,))
b += txt(80, 125, 'sunrise', 24, a='start') + txt(720, 125, 'sunset', 24, a='end') + txt(520, 275, 'sunset', 24, a='middle') + txt(80, 275, 'sunrise', 24, a='start')
b += txt(400, 470, 'a longer bar means more hours of daylight', 24)
put(U, 'setup.p1.2', b + title('Draw one bar for each day'))

U = 'sci.how-we-know.models-and-diagrams.L3'
b = '<g transform="translate(40 60) scale(.9)">' + rect(250, 50, 300, 520, '#2b2f45', 5, 36) + rect(268, 96, 264, 428, '#bfe3f5', 3, 8) + circ(400, 548, 9, '#6a7090', 2.5)
b += plain(400, 140, 'Tomorrow', 28, w=700) + cloud(400, 245, 1.5)
b += ''.join(ln(340 + k * 30, 310, 330 + k * 30, 345, '#2a6eaf', 6) for k in range(5))
b += plain(400, 440, '70%', 80, w=800) + plain(400, 485, 'chance of rain', 26, w=600)
put(U, 'spot.4', b + '</g>' + title('A weather app forecast'))

U = 'sci.life-chemistry.molecules-of-life.L5'
b = rect(30, 500, 740, 30, WOOD, 4, 4)
b += f'<path d="M300,110 h200 v60 q50,30 50,90 v220 q0,20 -20,20 h-260 q-20,0 -20,-20 v-220 q0,-60 50,-90z" fill="#eaf6fb" fill-opacity=".7" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M250,350 h300 v110 q0,20 -20,20 h-260 q-20,0 -20,-20z" fill="#7fb7e6" stroke="none"/><path d="M250,330 h300 v20 h-300z" fill="#f2b630" stroke="none"/>'
b += ln(250, 350, 550, 350, '#c98a10', 3)
b += f'<path d="M300,110 h200 v60 q50,30 50,90 v220 q0,20 -20,20 h-260 q-20,0 -20,-20 v-220 q0,-60 50,-90z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += rect(290, 64, 220, 50, '#e8593b', 5, 10) + ''.join(ln(x, 70, x, 108, '#b8412a', 3) for x in range(310, 500, 24))
b += txt(640, 335, 'golden oil', 26, a='start') + arrow([(640, 340), (560, 338)], INK, 3) + txt(640, 420, 'water', 26, a='start') + arrow([(630, 415), (560, 415)], INK, 3)
b += txt(150, 300, 'lid on', 26) + arrow([(190, 280), (280, 160)], INK, 3)
put(U, 'setup.a3.0', b + title('Water and oil in a bottle'))

U = 'sci.light.colour.L4'
b = rect(0, 0, 800, 600, NIGHT, 0) + ''.join(circ(sx, sy, 3, '#f5f0c8', 0) for sx, sy in ((80, 80), (200, 130), (330, 60), (480, 110), (620, 70), (730, 140), (150, 200), (700, 220), (60, 300), (750, 330)))
def strip(ps, cols, w=9):
    segs = ''
    n = len(ps) - 1
    for i in range(n):
        for k in range(4):
            t0, t1 = k / 4, (k + 1) / 4; c = cols[(i * 4 + k) % len(cols)]
            x0, y0 = ps[i][0] + (ps[i + 1][0] - ps[i][0]) * t0, ps[i][1] + (ps[i + 1][1] - ps[i][1]) * t0
            x1, y1 = ps[i][0] + (ps[i + 1][0] - ps[i][0]) * t1, ps[i][1] + (ps[i + 1][1] - ps[i][1]) * t1
            segs += f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{c}" stroke-width="{w + 10}" stroke-opacity=".28" stroke-linecap="butt"/><line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="butt"/>'
    return segs
cs = ['#ff3b3b', '#ffd84a', '#4cd964', '#4aa3df']
b += poly([(160, 520), (160, 290), (640, 290), (640, 520)], '#3a4a7a', 0) + poly([(130, 290), (400, 120), (670, 290)], '#2a3566', 0)
b += strip([(130, 290), (400, 120), (670, 290), (130, 290)], cs) + strip([(160, 290), (160, 520), (640, 520), (640, 290)], cs)
b += rect(360, 400, 80, 120, '#1f2a5c', 3, 4) + rect(210, 340, 90, 80, '#ffd84a', 3, 4) + rect(500, 340, 90, 80, '#ffd84a', 3, 4)
b += txt(400, 575, 'strip lights that change colour', 26, W, bg=NIGHT)
put(U, 'spot.6', b + plain(400, 44, 'A house in strip lights', 26, W, w=700))

U = 'sci.light.how-we-see.L3'
b = rect(0, 0, 800, 300, '#e8a96b', 0) + rect(0, 190, 800, 110, '#4a5a8a', 0) + rect(0, 0, 800, 110, '#7a6fa8', 0) + ''.join(circ(sx, sy, 3, '#fff6e0', 0) for sx, sy in ((120, 60), (300, 40), (560, 70), (690, 35)))
b += poly([(340, 230), (460, 230), (790, 600), (10, 600)], '#4a4e5e', 0)
b += ln(400, 235, 400, 270, '#e8e4d0', 5) + ln(400, 300, 400, 360, '#e8e4d0', 7) + ln(400, 400, 400, 470, '#e8e4d0', 9)
def road_x(y, side): return (340 if side == 0 else 460) + ((10 if side == 0 else 790) - (340 if side == 0 else 460)) * (y - 230) / 370
for k in range(7):
    y0 = 330 + k * 28; y1 = y0 + 28; c = W if k % 2 == 0 else '#1b1b24'
    b += poly([(road_x(y0, 0), y0), (road_x(y0, 1), y0), (road_x(y1, 1), y1), (road_x(y1, 0), y1)], c, 0)
b += poly([(road_x(330, 0), 330), (road_x(330, 1), 330), (road_x(526, 1), 526), (road_x(526, 0), 526)], 'none', 4)
b += txt(400, 580, 'a speed breaker painted in white and black', 26)
put(U, 'spot.3', b + title('Stripes show up at dusk', W).replace('<text', '<text') if False else b + plain(400, 40, 'Stripes show up at dusk', 26, W, w=700))

U = 'sci.light.invisible-light.L4'
b = sheet(80, 90, 640, 440, '#fffdf5')
b += f'<g fill="{INK}">' + circ(200, 230, 38, INK, 0) + circ(200, 230, 16, '#fffdf5', 0) + rect(235, 222, 140, 16, INK, 0) + rect(325, 238, 14, 34, INK, 0) + rect(352, 238, 14, 24, INK, 0) + '</g>'
b += circ(480, 240, 46, INK, 0)
b += pth('M600,170 L600,300 Q600,330 625,330 Q650,330 650,300 L650,190 Q650,165 630,165 Q610,165 610,190 L610,290', 'none', 7, f'style="stroke:{INK}"')
b += plain(200, 330, 'key?', 28) + plain(480, 330, 'coin?', 28) + plain(625, 370, 'clip?', 28)
b += ln(130, 420, 670, 420, '#c9d8ee', 2) + plain(400, 470, 'My guess: key, coin, paper clip', 32, w=700)
put(U, 'setup.a3.2', b + title('Draw the shadows, then guess'))

U = 'sci.light.lasers.L4'
b = rect(60, 270, 130, 90, '#6f86b8', 4, 14) + rect(190, 285, 30, 60, '#c9ced9', 4, 4) + poly([(220, 285), (250, 275), (250, 355), (220, 345)], '#e7e07a', 4)
b += rect(250, 290, 280, 50, '#efe6cf', 4, 3) + rect(526, 262, 14, 106, '#7a6a52', 4, 2)
b += circ(533, 315, 6, '#fff6e0', 2.5) + ln(540, 315, 760, 315, '#f6c744', 5)
b += txt(125, 400, 'torch', 26) + txt(390, 400, 'paper tube', 26) + txt(533, 235, 'card disc', 26) + arrow([(533, 245), (533, 268)], INK, 3) + txt(690, 285, 'small spot', 24)
b += circ(660, 490, 70, '#7a6a52', 5) + circ(660, 490, 8, '#fff6e0', 3) + txt(660, 585, 'the disc, seen end on', 22, a='middle')
put(U, 'setup.ch1.1', b + title('A card with a small hole at the end'))

U = 'sci.light.light-carries-messages.L4'
b = sheet(130, 90, 540, 440)
b += rect(160, 120, 480, 60, '#dfe9f7', 4, 6) + plain(250, 160, 'Squares', 28, w=800) + plain(500, 160, 'Patterns', 28, w=800) + ln(400, 120, 400, 500, INK, 3)
for i, (n, c) in enumerate(((1, 2), (2, 4), (3, 8), (4, 16))):
    y = 180 + i * 80; b += rect(160, y, 480, 80, 'none', 3)
    for k in range(n): b += rect(190 + k * 30, y + 26, 24, 28, '#fff6e0', 3, 3) + (circ(202 + k * 30, y + 40, 6, INK, 0) if k % 2 == 0 else '')
    b += plain(500, y + 54, c, 40, w=800)
b += arrow([(620, 255), (620, 330)], WARN, 4) if False else ''
put(U, 'setup.a1.2', b + title('Fill in the table'))

U = 'sci.light.light-carries-messages.L4'
b = sheet(130, 80, 540, 480) + rect(150, 100, 500, 54, '#dfe9f7', 4, 6) + plain(210, 138, 'Letter', 26, w=800) + plain(430, 138, 'Tally', 26, w=800)
data = (('E', 12), ('A', 9), ('T', 8), ('O', 7), ('N', 6), ('S', 5))
for i, (lt, n) in enumerate(data):
    y = 170 + i * 62; b += plain(210, y + 36, lt, 34, w=800) + ln(150, y + 52, 650, y + 52, '#c9d8ee', 2)
    x = 290
    for g in range(n // 5):
        b += ''.join(ln(x + k * 12, y + 8, x + k * 12, y + 44, INK, 4) for k in range(4)) + ln(x - 6, y + 40, x + 46, y + 12, INK, 4); x += 66
    b += ''.join(ln(x + k * 12, y + 8, x + k * 12, y + 44, INK, 4) for k in range(n % 5))
b += txt(400, 588, 'an example: one mark for each time you see the letter', 22)
put(U, 'setup.a3.1', b + title('Tally every letter'))

U = 'sci.light.light-fingerprints.L5'
def band_box(x, y, kind):
    b = rect(x, y, 200, 120, '#14172b', 4, 6)
    if kind == 0:
        stops = ['#7a2fd0', '#3a5fe0', '#2fb0e0', '#3fc060', '#e8e040', '#f29a2a', '#e8402a']
        for i, c in enumerate(stops): b += f'<rect x="{x + 4 + i * 27.4:.0f}" y="{y + 4}" width="27.4" height="112" fill="{c}"/>'
    elif kind == 1:
        for lx, c in ((40, '#7a2fd0'), (70, '#4a8fe0'), (130, '#3fc060'), (165, '#e8e040')): b += rect(x + lx, y + 4, 6, 112, c, 0)
    else:
        b += rect(x + 100, y + 4, 22, 112, '#f2c02a', 0)
    return b
b = ''.join(band_box(50 + i * 245, 190, i) + plain(150 + i * 245, 170, f'Light {i + 1}', 28, w=800) for i in range(3))
b += txt(150, 345, 'all colours', 24) + txt(395, 345, 'a few bright lines', 24) + txt(640, 345, 'one yellow band', 24)
b += txt(400, 440, 'an example: draw the bands you see for each light', 24)
put(U, 'setup.a3.1', b + title('Draw each light\'s band'))

U = 'sci.light.light-in-space.L4'
b = rect(30, 500, 740, 30, WOOD, 4, 4)
b += poly([(330, 270), (470, 270), (640, 500), (160, 500)], '#fff2b0', 0, 'fill-opacity=".7"') + elp(400, 500, 240, 20, '#fff7c9', 0)
b += poly([(360, 260), (440, 260), (500, 340), (300, 340)], '#e8ecf4', 4) + poly([(372, 262), (428, 262), (474, 336), (326, 336)], '#c9ced9', 3)
b += rect(365, 130, 70, 130, '#6f86b8', 4, 10) + rect(375, 100, 50, 34, '#4a6fa5', 4, 8)
b += txt(560, 200, 'torch', 26, a='start') + txt(700, 395, 'card and foil shade', 26, a='end') if False else txt(560, 200, 'torch', 26, a='start') + txt(560, 330, 'foil shade', 26, a='start') + arrow([(556, 320), (494, 316)], INK, 3)
b += txt(400, 560, 'light goes down, not out to the sides', 26)
put(U, 'setup.ch1.1', b + title('A shade that points the light down'))

U = 'sci.light.light-sources.L2'
b = rect(0, 0, 800, 600, NIGHT, 0) + ''.join(circ(sx, sy, 3, '#f5f0c8', 0) for sx, sy in ((80, 110), (210, 60), (330, 150), (500, 70), (700, 120), (740, 220), (60, 250)))
b += circ(620, 150, 60, '#f7f3d6', 4, 'fill-opacity="1"') + circ(620, 150, 84, '#f7f3d6', 0, 'fill-opacity=".18"') + circ(600, 135, 10, '#e6e0b8', 0) + circ(640, 170, 14, '#e6e0b8', 0)
b += rect(0, 420, 800, 180, '#8b7a63', 4) + rect(0, 400, 800, 30, '#a69078', 4)
for k in range(9): b += ln(k * 100 + 30, 430, k * 100 + 30, 600, '#6e604d', 3)
b += f'<path d="M280,400 q-10,-70 100,-70 q110,0 100,70z" fill="{STEEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(380, 334, 100, 14, W, 5)
b += txt(380, 300, 'bowl of kheer', 26, W, bg=NIGHT) + txt(620, 255, 'full Moon', 26, W, bg=NIGHT)
put(U, 'spot.0', b + plain(400, 44, 'Kheer in the light of the full Moon', 26, W, w=700))

U = 'sci.light.refraction.L3'
b = rect(30, 520, 740, 30, WOOD, 4, 4)
b += f'<path d="M250,200 L550,200 L520,500 Q520,520 500,520 L300,520 Q280,520 280,500Z" fill="#f7ecaa" fill-opacity=".55" stroke="none"/>'
b += f'<path d="M258,262 L542,262 L520,500 Q520,520 500,520 L300,520 Q280,520 280,500Z" fill="#f3e17a" fill-opacity=".75" stroke="none"/>'
b += f'<path d="M250,200 L550,200 L520,500 Q520,520 500,520 L300,520 Q280,520 280,500Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += ln(404, 80, 432, 262, '#e8593b', 16) + ln(462, 262, 508, 470, '#e8593b', 16)
b += circ(250, 200, 40, '#ffe34a', 4) + circ(250, 200, 24, '#fff3a0', 2)
b += txt(400, 585, 'the straw looks snapped at the surface', 26)
put(U, 'spot.0', b + title('A straw in lemonade'))

U = 'sci.light.refraction.L3'
b = rect(0, 0, 800, 600, '#cfe9f7', 0)
for k in range(6):
    x = 40 + k * 70; y = 250 + k * 44
    b += rect(x, y, 70, 600 - y, '#d8c9a8', 4)
b += rect(0, 330, 800, 270, '#2f9a7a', 0, 0, 'fill-opacity=".55"') + rect(0, 326, 800, 8, '#2a7f66', 0)
b += txt(640, 300, 'water surface', 26) + ln(440, 330, 780, 330, W, 3, '10 8')
b += txt(490, 450, 'Under the water,', 24, a='start') + txt(490, 482, 'the steps look', 24, a='start') + txt(490, 514, 'shallower than they are', 24, a='start')
put(U, 'spot.2', b + title('Steps going down into a tank'))

U = 'sci.light.what-is-light.L3'
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + sun_at(690, 100) if False else rect(0, 0, 800, 600, '#cfe9f7', 0)
b += ''.join(ln(690 + math.cos(a) * 52, 100 + math.sin(a) * 52, 690 + math.cos(a) * 72, 100 + math.sin(a) * 72, '#f2a516', 6) for a in [k * math.pi / 4 for k in range(8)]) + circ(690, 100, 40, '#ffd84a', 4)
b += rect(0, 450, 800, 150, '#b8b2a6', 4) + rect(0, 430, 800, 26, '#9a9488', 4)
for k in range(2):
    x = 80 + k * 250
    b += poly([(x, 430), (x + 190, 430), (x + 150, 330), (x - 40, 330)], '#2a5fa8', 4) + ''.join(ln(x - 40 + t * (190 / 4) * (1) - (t * 10) * 0, 330, x + t * 47.5, 430, '#8fb4e6', 2) for t in range(1, 4)) + ln(x - 20, 380, x + 170, 380, '#8fb4e6', 2)
    b += ln(x + 40, 430, x + 20, 455, INK, 5) + ln(x + 150, 430, x + 170, 455, INK, 5) if False else ''
b += rect(590, 300, 120, 130, '#2b2f45', 4, 14) + elp(650, 300, 60, 12, '#3d4260', 4) + txt(650, 480, 'water tank', 24)
b += txt(190, 520, 'solar panels', 26)
put(U, 'spot.2', b + title('Solar panels on a rooftop'))

U = 'sci.magnets.compass-and-earth.L4'
b = rect(30, 520, 740, 30, WOOD, 4, 4)
b += f'<path d="M300,150 h200 v40 q40,20 40,60 v250 q0,20 -20,20 h-240 q-20,0 -20,-20 v-250 q0,-40 40,-60z" fill="#eaf6fb" fill-opacity=".6" stroke="none"/>'
b += f'<path d="M260,300 h280 v200 q0,20 -20,20 h-240 q-20,0 -20,-20z" fill="#7fb7e6" fill-opacity=".8" stroke="none"/>'
b += f'<path d="M300,150 h200 v40 q40,20 40,60 v250 q0,20 -20,20 h-240 q-20,0 -20,-20 v-250 q0,-40 40,-60z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += rect(290, 110, 220, 44, '#e8593b', 5, 10)
b += elp(420, 300, 60, 16, '#d9b87f', 4, -14) + ln(372, 316, 468, 284, INK, 5) + ln(430, 281, 468, 270, RED, 5) if False else ''
b += f'<g transform="rotate(-14 400 305)">' + elp(400, 305, 62, 15, '#d9b87f', 4) + ln(360, 305, 440, 305, '#6a7090', 5) + ln(425, 305, 440, 305, RED, 5) + '</g>'
b += pth('M200,250 q-40,90 0,180', 'none', 5) + pth('M600,250 q40,90 0,180', 'none', 5)
b += arrow([(205, 425), (196, 438)], INK, 5) if False else ''
b += f'<polygon points="200,432 186,404 216,404" fill="{INK}"/><polygon points="600,432 586,404 616,404" fill="{INK}"/><polygon points="200,248 186,276 216,276" fill="{INK}"/><polygon points="600,248 586,276 616,276" fill="{INK}"/>'
b += txt(770, 165, 'cork with a needle', 24, a='end') + arrow([(660, 178), (470, 292)], INK, 3) + txt(400, 580, 'tilt and shake gently, then watch the needle settle', 24)
put(U, 'setup.ch1.1', b + title('Shake the bottle gently'))

U = 'sci.magnets.electricity-from-magnets.L5'
b = rect(60, 180, 480, 280, '#8c93a8', 5, 40) + ''.join(ln(60 + k * 40, 190, 60 + k * 40, 450, '#6f7690', 3) for k in range(1, 12))
b += rect(540, 270, 90, 100, '#6f7690', 5, 8) + rect(630, 304, 120, 32, STEEL, 5, 6)
b += rect(150, 235, 300, 170, '#e9e5d0', 4, 6) + plain(300, 280, '230 V ~', 38, w=800) + plain(300, 328, '50 Hz', 38, w=800) + plain(300, 376, '75 W', 38, w=800)
b += txt(300, 150, 'label on a fan motor', 28) + txt(300, 510, 'volts, hertz and watts', 26, a='middle')
put(U, 'spot.2', b + title('Numbers on a motor label'))

U = 'sci.making-things.cloth.L5'
sock = f'<path d="M280,80 L450,80 L450,340 Q450,400 560,420 Q680,450 660,520 Q640,570 540,560 L360,540 Q280,520 280,420Z" fill="#a9afc2" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b = sock + rect(280, 80, 170, 50, '#8b92a8', 5, 0)
for k in range(5): b += ln(285, 140 + k * 14, 445, 140 + k * 14, '#8b92a8', 2) if False else ''
b += ''.join(ln(310 + k * 16, 150, 310 + k * 16, 330, '#8b92a8', 2) for k in range(8))
b += rect(354, 180, 18, 220, '#fff6e0', 0) + ln(354, 180, 354, 400, INK, 2)
b += ''.join(ln(340, 200 + k * 22, 388, 200 + k * 22, INK, 3) for k in range(9))
b += pth('M360,420 Q330,470 370,520', 'none', 4, 'stroke-dasharray="3 7"') if False else ''
b += txt(490, 200, 'a ladder: thin rungs', 26, a='start') + txt(490, 232, 'running up from a', 26, a='start') + txt(490, 264, 'broken loop', 26, a='start')
b += arrow([(480, 276), (396, 310)], INK, 3)
put(U, 'spot.2', b + title('A ladder in a sock'))

U = 'sci.materials.testing-materials.L4'
b = rect(0, 0, 800, 600, '#cfe9f7', 0) + rect(0, 430, 800, 170, '#6fbf9a', 0)
b += rect(0, 330, 800, 50, '#8a8e9e', 4) + ''.join(rect(40 + k * 60, 280, 8, 50, '#6f7690', 2, 2) for k in range(13)) + ln(30, 282, 780, 282, '#6f7690', 5) + ln(30, 300, 780, 300, '#6f7690', 4)
b += rect(100, 380, 40, 190, '#9a9488', 4) + rect(660, 380, 40, 190, '#9a9488', 4)
b += rect(396, 380, 14, 175, '#6f7690', 4) + circ(403, 300, 0, 'none', 0)
b += circ(403, 400, 0, 'none', 0)
b += circ(403, 400, 0, 'none', 0)
b = b.replace(circ(403, 400, 0, 'none', 0), '')
b += circ(403, 190, 92, W, 12, f'style="stroke:{RED}"') + circ(403, 190, 92, 'none', 3) + plain(403, 215, '10 t', 64, w=800)
b += ln(403, 282, 403, 282, INK, 0) + rect(396, 282, 14, 98, '#6f7690', 4)
b += txt(403, 594, 'a load limit sign beside a bridge', 26)
put(U, 'spot.6', b + title('How much weight can this carry?'))

U = 'sci.materials.using-materials.L4'
b = rect(0, 500, 800, 100, '#b8b2a6', 0) + rect(40, 100, 40, 420, '#8a8e9e', 4, 4) + rect(720, 100, 40, 420, '#8a8e9e', 4, 4)
for k in range(11): b += rect(100 + k * 55, 140, 16, 330, '#3f6fb5', 4, 4) + poly([(100 + k * 55 - 2, 140), (108 + k * 55, 120), (118 + k * 55, 140)], '#3f6fb5', 4)
b += rect(80, 200, 640, 22, '#3f6fb5', 4, 3) + rect(80, 400, 640, 22, '#3f6fb5', 4, 3)
rr = random.Random(5)
for (cx, cy, rx, ry) in ((220, 411, 62, 20), (500, 411, 90, 22), (320, 420, 30, 12), (160, 300, 20, 36), (650, 410, 50, 18), (380, 211, 28, 14), (560, 380, 22, 40), (110, 410, 28, 16)):
    b += elp(cx, cy, rx, ry, '#c8661e', 2.5, rr.randint(-10, 10)) + elp(cx + 6, cy + 3, rx * .5, ry * .5, '#8a4313', 0)
b += ''.join(circ(rr.randint(90, 700), rr.randint(380, 480), 3, '#c8661e', 0) for _ in range(14))
b += txt(400, 560, 'orange rust flaking through the paint', 26) + txt(400, 70, '', 1)
put(U, 'spot.4', b + title('A school gate in a damp place'))

U = 'sci.mind.thinking-without-brains.L5'
b = rect(0, 470, 800, 130, '#c9a778', 4) + rect(0, 455, 800, 20, '#a98853', 4)
b += rect(100, 400, 300, 56, '#efe6cf', 4, 8) + rect(100, 380, 300, 40, '#c9d8e8', 4, 8) if False else rect(120, 410, 260, 50, '#efe6cf', 4, 8)
b += pth('M250,410 C250,330 262,250 330,205', 'none', 8, 'style="stroke:#7fbf5a"') + elp(344, 197, 24, 12, '#7fbf5a', 4, -30) + elp(310, 222, 20, 9, '#7fbf5a', 3.5, 25)
b += f'<g transform="translate(220 90) rotate(0)">' + rect(0, 0, 18, 330, '#f6c744', 3.5) + poly([(0, 330), (18, 330), (9, 360)], '#f3d9b0', 3.5) + rect(0, -22, 18, 22, '#e8798a', 3.5) + '</g>'
b += rect(60, 490, 680, 34, '#fff6e0', 4, 3) + ''.join(ln(60 + k * 10, 490, 60 + k * 10, 504 if k % 5 else 514, INK, 2) for k in range(1, 68))
b += ln(344, 230, 344, 490, INK, 2.5, '8 6') + arrow([(236, 548), (344, 548)], INK, 4) + txt(290, 580, 'sideways lean', 24, a='middle')
b += txt(560, 300, 'shoot', 26) + arrow([(520, 290), (372, 215)], INK, 3) + txt(110, 120, 'pencil held', 24, a='start') + txt(110, 148, 'upright beside it', 24, a='start') + txt(640, 520, 'ruler flat', 22, a='middle') if False else ''
b += txt(580, 300, 'shoot', 26, a='start') + arrow([(575, 292), (372, 215)], INK, 3) + txt(250, 110, 'pencil held upright', 24, a='start') + txt(560, 570, 'ruler laid flat', 24, a='start')
put(U, 'setup.p1.1', b + title('Measure how far the tip has leaned'))

U = 'sci.motion.physics-of-sport.L3'
b = rect(0, 0, 400, 600, '#f2dfae', 0) + rect(400, 0, 400, 600, '#c9ad78', 0) + ln(400, 0, 400, 600, '#b89a62', 4, '14 10')
def foot(x, y, deep, rot=0):
    f = elp(0, 18, 20, 36, '#cdb072' if deep else '#bd9f68', 0) + ''.join(elp(-24 + k * 12, -30 + abs(k - 2) * 3 - (0 if k < 4 else 0), 6, 8, '#cdb072' if deep else '#bd9f68', 0) for k in range(5))
    sh = f'<g fill="{"#6a5326" if deep else "#a88a55"}" fill-opacity="{.85 if deep else .22}"><ellipse cx="{6 if deep else 1}" cy="{24 if deep else 19}" rx="{24 if deep else 20}" ry="{40 if deep else 36}"/>' + (''.join(f'<ellipse cx="{-24 + k * 12 + 4}" cy="{-24 + abs(k - 2) * 3}" rx="8" ry="10"/>' for k in range(5)) if deep else '') + '</g>'
    return f'<g transform="translate({x} {y}) rotate({rot})">' + sh + f + '</g>'
for k in range(4): b += foot(60 + k * 80 + (0 if k % 2 else 30), 120 + (k * 110), True, -8 if k % 2 else 8)
for k in range(4): b += foot(460 + k * 80 + (0 if k % 2 else 30), 120 + (k * 110), False, -8 if k % 2 else 8)
b += rect(20, 530, 360, 50, W, 3, 10) + plain(200, 565, 'dry sand: deep prints', 26, w=700) + rect(420, 530, 360, 50, W, 3, 10) + plain(600, 565, 'wet sand: shallow prints', 26, w=700)
put(U, 'spot.1', b + title('Footprints on a beach'))

U = 'sci.nothing-and-forever.infinity.L3'
def sack(x, y, w, h):
    b = f'<path d="M{x},{y} Q{x - 14},{y + h * .5} {x + 6},{y + h} L{x + w - 6},{y + h} Q{x + w + 14},{y + h * .5} {x + w},{y}Z" fill="#d9c08a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    b += elp(x + w / 2, y, w / 2, 20, '#f2f2e6', 5)
    for k in range(40): b += circ(x + 10 + (k * 37) % (w - 20), y - 6 + (k * 13) % 14, 2.2, '#cfcfbe', 0)
    return b
b = rect(0, 520, 800, 80, '#c9a778', 0) + rect(30, 510, 740, 16, '#a98853', 4)
b += sack(60, 330, 200, 180) + sack(300, 330, 200, 180) + sack(540, 330, 200, 180)
for k in range(30): b += elp(160 + (k * 17) % 120 - 60, 322 + (k * 7) % 14, 5, 2.5, '#fffdf0', 0, (k * 31) % 90) if k < 0 else ''
b += f'<path d="M520,270 h110 q0,70 -55,70 q-55,0 -55,-70z" fill="{STEEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + rect(625, 258, 100, 14, STEEL, 4, 7) if False else ''
b += f'<path d="M345,300 h70 q0,40 -35,40 q-35,0 -35,-40z" fill="{STEEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + f'<g transform="rotate(-40 410 302)">' + rect(408, 295, 110, 14, STEEL, 4, 7) + '</g>' + elp(380, 300, 35, 7, '#f2f2e6', 4)
b += txt(160, 560, 'open sacks of rice', 26) + txt(560, 560, 'and a steel scoop', 26) if False else txt(400, 575, 'open sacks of rice and a steel scoop', 26)
put(U, 'spot.3', b + title('Rice at the kirana shop'))

U = 'sci.order-chaos.cause-and-effect.L4'
b = rect(0, 500, 800, 100, '#b8b2a6', 0) + rect(60, 90, 380, 400, '#efe3c8', 4, 4)
b += rect(110, 150, 260, 270, '#eaf6fb', 5, 8) + rect(110, 260, 260, 160, '#7fb7e6', 0) + rect(110, 150, 260, 270, 'none', 5, 8) + pth('M110,260 q32,-10 65,0 t65,0 t65,0 t55,0', 'none', 3)
b += ln(370, 190, 470, 190, INK, 14) + ln(470, 190, 470, 130, INK, 14) if False else ''
b += rect(370, 170, 80, 18, STEEL, 4, 4) + rect(446, 120, 18, 68, STEEL, 4, 4) + rect(432, 100, 46, 26, '#e8593b', 4, 6)
b += ln(340, 188, 340, 232, INK, 4) + elp(340, 260, 26, 26, YEL, 4) if False else ''
b += ln(338, 190, 338, 300, INK, 5) + circ(338, 300, 0, 'none', 0) + circ(338, 262, 28, YEL, 4) + ln(338, 190, 372, 178, INK, 5)
b += txt(240, 120, 'water tank', 26) + txt(600, 160, 'tap, closed by the float valve', 22, a='middle') if False else txt(240, 120, 'water tank', 26)
b += txt(590, 100, 'pipe and tap', 24, a='middle') + arrow([(540, 110), (480, 130)], INK, 3)
b += txt(560, 300, 'float', 24, a='start') + arrow([(556, 296), (366, 266)], INK, 3)
b += arrow([(300, 400), (300, 330)], BLU, 6) + txt(560, 390, 'water rises', 24, a='start') + arrow([(550, 384), (320, 360)], BLU, 3)
b += txt(250, 545, 'water rises, the float lifts, the tap shuts', 24)
put(U, 'spot.4', b + title('A tank that shuts its own tap'))

U = 'sci.order-chaos.cause-and-effect.L4'
b = ''
boxes = (('The water level', 'rises', 400, 130), ('The float', 'lifts up', 650, 310), ('The tap', 'shuts', 400, 490), ('Less water', 'comes in', 150, 310))
for k, (a1, a2, x, y) in enumerate(boxes):
    b += rect(x - 105, y - 42, 210, 84, '#eaf4ff', 4, 14) + plain(x, y - 6, a1, 24, w=700) + plain(x, y + 26, a2, 24, w=700)
b += arrow([(520, 140), (610, 245)], INK, 6) + arrow([(630, 365), (515, 470)], INK, 6) + arrow([(285, 480), (175, 372)], INK, 6) + arrow([(165, 245), (285, 140)], INK, 6)
b += plain(400, 315, 'a steady loop', 30, '#2a6eaf', w=800)
put(U, 'setup.a2.2', b + title('One loop as a circle of arrows'))

U = 'sci.energy.using-the-sun.L3'
b = rect(250, 70, 300, 460, '#4a6fa5', 5, 26) + rect(280, 100, 240, 60, '#3a3f55', 4, 6) + rect(280, 100, 240, 60, '#4a4f68', 0)
b += rect(280, 180, 240, 70, '#d5e5c8', 4, 6)
for r_ in range(4):
    for c_ in range(4): b += rect(280 + c_ * 64, 280 + r_ * 56, 52, 42, '#dfe5f0', 3, 8)
b += rect(250, 90, 300, 80, '#fffdf5', 4, 3) + ''.join(ln(250 + k * 30, 90, 250 + k * 30 + 14, 170, '#c9d8ee', 2) for k in range(10)) if False else ''
b += rect(236, 88, 328, 84, '#f6e9c8', 4, 4) + plain(400, 138, 'card over the solar strip', 24) 
b += rect(330, 62, 36, 22, '#c9ced9', 3, 3) + rect(434, 62, 36, 22, '#c9ced9', 3, 3)
b += txt(670, 215, 'screen: blank', 26, a='middle') + arrow([(580, 212), (526, 214)], INK, 3)
b += txt(20, 130, 'strip covered', 24, a='start') + arrow([(150, 138), (230, 134)], INK, 3)
put(U, 'setup.a4.2', b + title('Cover the whole strip'))
