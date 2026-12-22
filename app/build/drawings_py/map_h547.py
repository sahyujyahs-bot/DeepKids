"""Code-drawn set-up and 'spot it' pictures (batch h547): everyday objects, tools and plans in the flat house look.
python3 app/build/drawings_py/map_h547.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

W, CREAM, TAN, BROWN, GREY, STEEL = '#ffffff', '#fff6e0', '#e3d3a0', '#a0693a', '#b9b4a6', '#c9d6df'
RED, ORG, YEL, BLUE, GREEN, PAPER, WOOD, TABLE = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#fffdf4', '#c9a36a', '#d9b98a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}"/>'
def E(x, y, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def Pa(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(ps, col=INK, w=4, dash=None): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def T(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
def title(s): return T(400, 44, s, 't')
def arr(x0, y0, x1, y1, col=INK, w=5):
    a = math.atan2(y1 - y0, x1 - x0); l = 12 + w * 2
    hd = [(x1, y1), (x1 - l * math.cos(a - .45), y1 - l * math.sin(a - .45)), (x1 - l * math.cos(a + .45), y1 - l * math.sin(a + .45))]
    return L([(x0, y0), (x1 - l * .6 * math.cos(a), y1 - l * .6 * math.sin(a))], col, w) + f'<polygon points="{pts(hd)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def paper(x, y, w, h, rot=0): return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">' + R(x, y, w, h, PAPER, 4) + '</g>'
def table_top(y=470): return R(0, y, 800, 130, TABLE, 0, 4) + R(0, y, 800, 14, '#c49a62', 0, 4)
def pencil(x, y, ang=0, ln=170):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + R(-9, -ln, 18, ln - 30, YEL, 2) + R(-9, -ln - 14, 18, 16, '#e8a0a0', 4)
            + R(-9, -ln + 10, 18, 7, STEEL, 0, 2) + P([(-9, -30), (9, -30), (0, 0)], '#e6c79a', 3) + P([(-3.5, -11), (3.5, -11), (0, 0)], INK, 2) + '</g>')
def pen(x, y, ang=0, ln=170, col=BLUE):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + R(-8, -ln, 16, ln - 26, col, 5) + P([(-8, -26), (8, -26), (0, 0)], '#dfe6ee', 3) + R(-3, -ln + 12, 6, 50, '#d7ecf8', 2, 2) + '</g>')

# ---------------- energy transfers: pencil point through a cup ----------------
U = 'sci.energy.transfers.L4'
body = table_top(480) + P([(335, 340), (465, 340), (485, 478), (315, 478)], W, 5) + E(400, 340, 65, 12, '#eee') + E(400, 478, 85, 9, '#f4f4f4')
body += pencil(400, 340, 0, 190) + C(400, 340, 4, INK, 2)
body += arr(560, 170, 450, 270, RED, 6) + T(590, 170, 'push down', 't', 'start')
body += T(640, 410, 'paper cup', 's', 'start') + T(640, 438, 'upside down', 's', 'start') + T(115, 270, 'pencil point', 's', 'start') + L([(250, 262), (385, 330)], INK, 3)
put(U, 'setup.a4.0', body + title('Pushing a pencil point through the cup'))

# ---------------- swachh bharat: dustpan lifts the second heap ----------------
U = 'sci.environment.swachh-bharat.L3'
def heap(x, y, s=1, col='#a8957a'):
    return f'<g transform="translate({x} {y}) scale({s})">' + Pa('M-60,0 C-45,-12 -30,-34 0,-36 C30,-34 45,-12 60,0Z', col, 4) + ''.join(C(dx, dy, 3, '#6f6250', 1) for dx, dy in ((-20, -8), (8, -16), (25, -6), (-4, -4), (-34, -3))) + '</g>'
def dustpan(x, y, ang=0):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + L([(110, -8), (190, -30)], INK, 11) + L([(110, -8), (190, -30)], RED, 6)
            + P([(0, 0), (120, 0), (112, -22), (22, -22)], BLUE, 4) + '</g>')
body = R(0, 360, 400, 240, '#e9dcc0', 0, 0) + R(400, 360, 400, 240, '#e9dcc0', 0, 0) + L([(0, 360), (800, 360)], INK, 4) + L([(400, 80), (400, 580)], INK, 3, '10 8')
body += heap(290, 475, 1.0) + dustpan(70, 478, 0) + arr(250, 520, 170, 520, RED, 5)
body += R(600, 400, 120, 150, '#7fa6c9', 10) + R(588, 384, 144, 24, '#6f94b6', 8) + ''.join(L([(630 + 30 * k, 430), (630 + 30 * k, 525)], W, 4) for k in range(3))
body += dustpan(610, 340, -22)
body += ''.join(C(626 + 5 * k, 352 + 9 * k, 4, '#a8957a', 2) for k in range(3))
body += T(200, 130, 'Lift the second heap', 't') + T(200, 168, 'into the dustpan', 's') + T(600, 130, 'Tip it into the bin', 't') + T(600, 168, 'the dry bin', 's')
put(U, 'setup.a1.2', body + title('Dustpan and bin'))

# ---------------- population change: ten rows of numbers ----------------
U = 'sci.evolution.population-change.L5'
body = R(190, 70, 420, 500, PAPER, 8) + ''.join(C(190, 100 + 44 * k, 9, '#8c93a6', 3) for k in range(11))
body += T(400, 118, 'My numbers', 't') + L([(240, 140), (580, 140)], '#d98c7a', 3)
nums = [2, 3, 1, 2, 2, 4, 2, 3, 1, 2]
for i, n in enumerate(nums):
    y = 190 + i * 38
    body += L([(240, y + 10), (580, y + 10)], '#a9c6e0', 2.5) + T(275, y, str(i + 1), 's', 'middle') + L([(305, y - 22), (305, y + 10)], '#d98c7a', 2.5) + T(420, y, str(n), 't')
put(U, 'setup.a1.2', body)

# ---------------- my family: school form ----------------
U = 'sci.family.my-family.L1'
body = table_top(460) + paper(150, 90, 380, 440, -2)
body += T(340, 140, 'School form', 't')
for i, lab in enumerate(['Name of child', 'Mother', 'Father', 'Other family at home']):
    y = 190 + i * 78
    body += T(185, y, lab, 's', 'start')
    body += R(185, y + 12, 310, 36, W, 4, 3)
body += pen(610, 520, 62, 170, RED)
put(U, 'spot.3', body + title('A form with boxes for names'))

# ---------------- food safety: clay pot with a steel tumbler lid ----------------
U = 'sci.food.food-safety.L3'
body = table_top(500)
body += L([(270, 500), (300, 440)], INK, 8) + L([(530, 500), (500, 440)], INK, 8) + L([(400, 500), (400, 440)], INK, 8)
body += R(250, 425, 300, 22, '#a77d44', 8, 4)  # stand ring
body += Pa('M310,300 C250,330 245,420 330,430 L470,430 C555,420 550,330 490,300 L480,250 L320,250Z', '#c9784a', 5)
body += Pa('M285,350 C300,372 500,372 515,350', 'none', 3, 'opacity=".5"')
body += E(400, 250, 80, 10, '#a85f38', 4)
# tumbler upside down as lid
body += P([(330, 245), (470, 245), (462, 130), (338, 130)], STEEL, 5) + E(400, 245, 70, 9, '#aebcc6', 4) + E(400, 130, 62, 8, '#e5edf2', 4)
body += L([(352, 150), (357, 225)], W, 5)
body += T(640, 160, 'steel tumbler', 's') + T(640, 188, 'as a lid', 's') + L([(560, 185), (472, 190)], INK, 3)
body += T(130, 340, 'clay pot', 't') + L([(205, 335), (265, 335)], INK, 3)
body += T(400, 545, 'stand', 's')
put(U, 'spot.3', body + title('A clay pot with a lid'))

# ---------------- junk food: back of the biscuit packet ----------------
U = 'sci.food.junk-food.L5'
body = P([(150, 80), (470, 80), (470, 560), (150, 560)], '#f2c27a', 5)
body += ''.join(L([(150 + 14 * k, 80), (150 + 14 * k + 8, 96)], INK, 2) for k in range(0, 23))
body += ''.join(L([(150 + 14 * k, 560), (150 + 14 * k + 8, 544)], INK, 2) for k in range(0, 23))
body += R(150, 96, 320, 448, '#f6d08f', 0, 0) + L([(150, 96), (150, 544)], INK, 4) + L([(470, 96), (470, 544)], INK, 4)
body += T(310, 135, 'Ingredients', 's') + ''.join(L([(185, 158 + 18 * k), (435 - (k % 3) * 40, 158 + 18 * k)], '#b98a4a', 4) for k in range(4))
body += R(185, 250, 250, 270, W, 4, 4) + T(310, 282, 'Nutrition information', 's') + L([(185, 295), (435, 295)], INK, 3)
for k, lab in enumerate(['Energy', 'Protein', 'Fat', 'Sugar', 'Salt']):
    y = 330 + k * 40
    body += T(200, y, lab, 's', 'start') + L([(290, y - 6), (420, y - 6)], '#d9d3c0', 6) + L([(185, y + 12), (435, y + 12)], '#cfc9b6', 2)
body += arr(690, 380, 445, 380, RED, 7) + T(715, 335, 'Look here', 't', 'middle') + T(715, 372, '', 's')
put(U, 'spot.2', body + T(400, 586, 'back of a biscuit packet', 's'))

# ---------------- junk food: lunchbox from above ----------------
body = R(70, 120, 660, 380, '#9fd4f0', 36, 6) + R(100, 150, 600, 320, '#e8f4fb', 22, 4) + L([(330, 150), (330, 470)], INK, 4) + L([(330, 310), (700, 310)], INK, 4)
for x, y in ((165, 235), (245, 290), (170, 355), (250, 390)):
    pass
for x, y in ((150, 240), (235, 240), (190, 330)):
    body += E(x, y, 38, 28, '#fffaf0', 4) + Pa(f'M{x - 20},{y - 6} Q{x},{y - 18} {x + 20},{y - 6}', 'none', 3, 'opacity=".5"')
body += C(480, 230, 60, RED, 5) + Pa('M480,172 C478,160 486,152 494,150', 'none', 5) + Pa('M488,158 C506,142 526,150 530,160 C514,168 498,166 488,158Z', GREEN, 3) + Pa('M440,215 Q448,195 462,190', 'none', 3, 'opacity=".6"')
body += P([(455, 342), (610, 342), (610, 450), (455, 450)], '#7a4fb3', 4) + ''.join(L([(455 + 14 * k, 342), (455 + 14 * k + 7, 352)], INK, 2) for k in range(0, 11)) + ''.join(L([(455 + 14 * k, 450), (455 + 14 * k + 7, 440)], INK, 2) for k in range(0, 11))
body += R(480, 368, 105, 46, '#f6c744', 8, 3) + T(532, 400, 'SNACK', 'q' , 'middle').replace('class="q"', 'class="s" style="font-size:17px"')
body += T(235, 190, '', 's') + T(235, 430, 'idli', 't') + T(480, 135 + 25, '', 's') + T(520, 292, 'fruit', 't') + T(530, 482 - 3, '', 's')
body = body.replace(T(520, 292, 'fruit', 't'), T(560, 295, 'fruit', 't'))
put(U, 'spot.5', body + T(400, 556, 'idli, fruit and a small packet snack side by side', 's') + title('A lunchbox from above'))

# ---------------- junk food: hunger paper ----------------
body = table_top(500) + paper(180, 70, 440, 470, 1)
body += T(400, 125, 'Taste notes', 't')
body += T(215, 190, 'Hunger before:', 's', 'start') + R(425, 160, 70, 42, W, 6, 3) + T(525, 190, 'out of 5', 's', 'start')
body += T(215, 270, 'Hunger after:', 's', 'start') + R(425, 240, 70, 42, W, 6, 3) + T(525, 270, 'out of 5', 's', 'start')
body += L([(215, 308), (585, 308)], INK, 3) + T(215, 350, 'Three taste words:', 's', 'start')
for k in range(3): body += R(215 + k * 125, 375, 110, 44, W, 8, 3)
body += ''.join(L([(215, 470 + 24 * k), (585, 470 + 24 * k)], '#a9c6e0', 2.5) for k in range(2))
put('sci.food.junk-food.L5', 'setup.a4.2', body)

# ---------------- nutrients: atta bag with +F ----------------
U = 'sci.food.nutrients.L4'
body = table_top(520)
body += P([(250, 110), (550, 110), (570, 520), (230, 520)], '#f3e6c4', 5) + R(240, 100, 320, 26, '#e8d6a8', 4, 4)
body += ''.join(L([(250 + 15 * k, 100), (250 + 15 * k, 126)], INK, 2) for k in range(1, 21))
body += R(290, 190, 220, 120, '#f6c744', 14, 4) + T(400, 268, 'ATTA', 't').replace('class="t"', 'class="t" style="font-size:54px"')
body += C(525, 480, 26, W, 4) + T(525, 490, '+F', 's').replace('class="s"', 'class="s" style="font-size:24px"')
body += arr(690, 380, 560, 462, RED, 6) + T(690, 340, 'small sign', 't') + T(690, 372, 'near the corner', 's') .replace('y="372"', 'y="372"')
put(U, 'spot.2', body + title('A bag of atta'))

# ---------------- where food comes from: rice tin with red chillies ----------------
U = 'sci.food.where-food-comes-from.L3'
body = table_top(520)
body += R(250, 250, 300, 270, STEEL, 12, 5) + E(400, 250, 150, 38, '#aebcc6', 5) + L([(275, 290), (275, 500)], W, 6)
body += Pa('M262,250 C300,205 360,190 400,188 C440,190 500,205 538,250 C500,282 300,282 262,250Z', '#fffaf0', 4)
for x, y, a in ((340, 225, -20), (400, 215, 10), (455, 228, 30), (370, 245, 55), (430, 250, -45)):
    body += f'<g transform="translate({x} {y}) rotate({a})">' + Pa('M-34,0 C-20,-9 14,-9 32,-2 C14,8 -20,8 -34,0Z', RED, 3) + L([(32, -2), (40, -6)], '#3f8a3a', 4) + '</g>'
body += T(640, 200, 'dried red chillies', 's') + T(640, 228, 'on the rice', 's') + L([(540, 215), (480, 230)], INK, 3) + T(400, 400, 'rice tin', 't')
put(U, 'spot.6', body + title('A steel rice tin'))

# ---------------- balanced forces: hanger with potato and coins ----------------
U = 'sci.forces.balanced-forces.L4'
def cup(x, y, f=W):
    return P([(x - 55, y - 40), (x + 55, y - 40), (x + 40, y + 40), (x - 40, y + 40)], f, 5) + E(x, y - 40, 55, 9, '#eee', 4)
body = R(0, 70, 800, 20, WOOD, 0, 4) + L([(400, 90), (400, 150)], INK, 5)
body += L([(150, 200), (400, 150), (650, 200)], INK, 7) + L([(150, 200), (650, 200)], INK, 7)
body += L([(150, 200), (150, 330)], INK, 3) + L([(650, 200), (650, 330)], INK, 3)
body += cup(150, 370) + cup(650, 370)
body += E(150, 342, 38, 26, '#c9a06a', 4, -15) + C(138, 338, 3, '#8a6a3a', 1) + C(160, 346, 3, '#8a6a3a', 1)
for k, (dx, dy) in enumerate(((-22, 0), (0, -4), (22, 0), (-10, -22), (12, -24))): body += E(650 + dx, 345 + dy, 18, 10, '#d8d8e0', 3)
body += L([(30, 200), (770, 200)], RED, 3, '12 8') + T(445, 130, 'hanger', 's', 'start')
body += T(150, 450, 'potato', 't') + T(650, 450, 'coins', 't') + T(400, 520, 'hanger level: both sides pull down the same', 's')
put(U, 'setup.a5.1', body + title('Level hanger'))

# ---------------- balanced forces L5: sagging clothesline ----------------
U = 'sci.forces.balanced-forces.L5'
body = R(0, 500, 800, 100, '#d7ebb8', 0, 4)
body += R(100, 140, 26, 380, '#a77d44', 4) + R(674, 140, 26, 380, '#a77d44', 4)
body += Pa('M126,170 Q400,330 674,170', 'none', 5) 
body += Pa('M215,203 L585,203 L585,203', 'none', 0)
# wet cloth draped
body += Pa('M250,222 Q400,280 540,226 L548,400 Q400,450 252,404Z', '#8fc3e8', 5) + ''.join(Pa(f'M{290 + 45 * k},{262 + 6 * (k % 2)} L{292 + 45 * k},{390}', 'none', 3, 'opacity=".35"') for k in range(6))
body += ''.join(f'<path d="M{x},{y} q-6,12 0,16 q6,-4 0,-16z" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>' for x, y in ((290, 440), (400, 470), (500, 438)))
body += Pa('M126,170 Q400,330 674,170', 'none', 5) + C(126, 170, 6, INK, 2) + C(674, 170, 6, INK, 2)
body += arr(400, 330, 400, 380, RED, 5).replace('', '') + T(400, 540, 'the line sags: the wet cloth pulls it down', 's')
body = body.replace(arr(400, 330, 400, 380, RED, 5), '')
put(U, 'spot.0', body + title('Wet cloth on a clothesline'))

# ---------------- direction and size: tub with two threads, same direction ----------------
U = 'sci.forces.direction-and-size.L4'
body = R(0, 0, 800, 600, '#efe6cf', 0, 0) + T(400, 560, 'seen from above', 's')
body += R(220, 230, 170, 140, '#8fc3e8', 14, 5) + R(236, 246, 138, 108, '#d7ecf8', 10, 3) + T(305, 308, 'tub', 't')
body += L([(390, 255), (560, 255)], INK, 3) + L([(390, 345), (560, 345)], INK, 3)
body += arr(560, 255, 710, 255, RED, 7) + arr(560, 345, 710, 345, RED, 7)
body += T(640, 218, 'pull', 't') + T(640, 395, 'pull', 't') + T(400, 470, 'same size, same way', 's') + arr(310, 190, 400, 190, GREEN, 5) + T(240, 196, 'moves', 's')
put(U, 'setup.a3.2', body + title('The tub moves straight'))

# ---------------- four forces: magnet on the fridge ----------------
U = 'sci.forces.four-forces.L4'
body = R(220, 40, 360, 540, '#e8eef2', 14, 5) + L([(220, 250), (580, 250)], INK, 5) + R(540, 90, 14, 120, STEEL, 6, 4) + R(540, 300, 14, 150, STEEL, 6, 4)
body += paper(330, 280, 140, 170, -3) + paper(335, 290, 140, 170, 2) + paper(332, 285, 140, 170, -1)
body += ''.join(L([(352, 330 + 20 * k), (452, 330 + 20 * k)], '#a9c6e0', 3) for k in range(5))
body += Pa('M370,285 L370,262 A26,26 0 0 1 422,262 L422,285', 'none', 22, 'stroke="#e8593b"').replace('stroke-width="22"', 'stroke-width="18"') if False else ''
body += R(378, 258, 44, 44, RED, 22, 5) + R(386, 266, 28, 28, '#ffffff', 14, 3) + T(400, 288, 'N', 's').replace('class="s"', 'class="s" style="font-size:15px"') if False else C(400, 285, 24, RED, 5) + C(400, 285, 10, W, 3)
body += T(690, 280, 'magnet', 't') + L([(640, 285), (428, 285)], INK, 3) + T(690, 330, 'holds the sheets', 's')
body += T(110, 150, 'fridge', 't') + T(110, 182, 'door', 's')
put(U, 'spot.2', body)

# ---------------- simple machines: tongs lever ----------------
U = 'sci.forces.simple-machines.L5'
arms = ('M150,400 Q380,250 620,372', 'M150,400 Q380,550 620,428')
body = ''.join(Pa(d, 'none', 20) for d in arms) + ''.join(Pa(d, 'none', 12, f'stroke="{STEEL}"').replace(f'stroke="{INK}" stroke-width="12"', 'stroke-width="12"') for d in arms)
body = ''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>' for d in arms) + ''.join(f'<path d="{d}" fill="none" stroke="{STEEL}" stroke-width="13" stroke-linecap="round"/>' for d in arms)
body += C(150, 400, 15, YEL, 4) + C(630, 400, 30, '#e6a45a', 5)
body += arr(380, 235, 380, 290, RED, 6) + arr(380, 545, 380, 495, RED, 6) + T(380, 215, 'E', 't').replace('class="t"', 'class="t" style="font-size:40px"') + T(380, 582, 'effort: squeeze here', 's')
body += T(150, 465, 'F', 't').replace('class="t"', 'class="t" style="font-size:40px"') + T(150, 500, 'fulcrum', 's') + L([(150, 418), (150, 440)], INK, 3)
body += T(700, 300, 'L', 't').replace('class="t"', 'class="t" style="font-size:40px"') + T(700, 335, 'load', 's') + L([(660, 345), (650, 372)], INK, 3)
put(U, 'setup.a1.1', body + title('Tongs'))

# ---------------- gravity: two-pan balance with iron weights ----------------
U = 'sci.gravity.weight-and-mass.L4'
def pan(x, y):
    return L([(x - 62, y + 2), (x, 195), (x + 62, y + 2)], INK, 3) + Pa(f'M{x - 70},{y} Q{x},{y + 40} {x + 70},{y}Z', '#d9a63a', 5)
def weight(x, y, w, h): return P([(x - w / 2, y), (x - w / 2 + 4, y - h), (x + w / 2 - 4, y - h), (x + w / 2, y)], '#59607a', 4) + R(x - 3, y - h - 8, 6, 8, '#59607a', 2, 3)
body = table_top(500) + R(250, 480, 300, 22, '#a77d44', 6, 4) + R(385, 190, 30, 292, '#d9a63a', 6, 4) + C(400, 175, 18, '#d9a63a', 4)
body += L([(130, 195), (670, 195)], INK, 14) + L([(130, 195), (670, 195)], '#d9a63a', 8)
body += pan(150, 380) + pan(650, 380)
body += weight(150, 380, 38, 44) + weight(185, 384, 30, 34) + weight(640, 386, 44, 52)
body += E(135, 378, 0.1, 0.1, 'none', 0) 
body += T(140, 470, 'iron weights', 's') + T(400, 560, 'two-pan balance', 't') + T(400, 120, 'a spice shop counter', 's')
put(U, 'spot.0', body)

# ---------------- torch helpers ----------------
def torch(x, y, ang=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + R(0, -16, 80, 32, '#59607a', 6, 4) + R(80, -24, 36, 48, '#8c93a6', 6, 4)
            + R(100, -20, 8, 40, YEL, 2, 2) + R(24, -22, 20, 6, RED, 2, 3) + '</g>')
def beam(x, y, x2, y2a, y2b, col='#fff3a8', op=.55): return f'<polygon points="{x},{y} {x2},{y2a} {x2},{y2b}" fill="{col}" fill-opacity="{op}" stroke="none"/>'
DARK = '#2b3354'

# ---------------- lasers: beam widening across a dim room with dust ----------------
U = 'sci.light.lasers.L4'
import random
body = R(0, 0, 800, 600, DARK, 0, 0) + R(0, 470, 800, 130, '#3b4468', 0, 0) + L([(0, 470), (800, 470)], '#6a749c', 4)
body += beam(210, 330, 790, 150, 520, '#fff3a8', .35)
rn = random.Random(7)
for _ in range(60):
    x = 230 + rn.random() * 540; half = (x - 210) / 580 * 185; y = 330 + (rn.random() * 2 - 1) * half
    body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{1.5 + rn.random() * 2:.1f}" fill="#fffbe0"/>'
body += torch(100, 330, 0, 1.0) + T(150, 410, 'torch', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"')
body += T(560, 90, 'the beam spreads wider and wider', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"') + T(560, 560, 'dust specks catch the light', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"')
put(U, 'spot.0', body + title('A torch beam in a dim room').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b3354"'))

# ---------------- light in space: torch above a table, light in all directions ----------------
U = 'sci.light.light-in-space.L4'
body = R(0, 0, 800, 600, DARK, 0, 0) + R(120, 440, 560, 34, '#c9a36a', 6, 4) + R(170, 474, 24, 100, '#a77d44', 4) + R(606, 474, 24, 100, '#a77d44', 4)
body += f'<polygon points="400,170 140,440 660,440" fill="#fff3a8" fill-opacity=".3"/>'
for a in range(-80, 81, 20):
    r = math.radians(a); body += L([(400 + 55 * math.sin(r), 170 + 55 * math.cos(r)), (400 + 235 * math.sin(r), 170 + 235 * math.cos(r))], '#fff3a8', 4, '2 10')
body += R(385, 100, 30, 50, '#8c93a6', 5, 4) + R(380, 90, 40, 20, '#59607a', 5, 4)
body += P([(385, 150), (415, 150), (440, 175), (360, 175)], '#59607a', 4) + E(400, 177, 40, 8, YEL, 3)
body += T(400, 70, 'torch held above the table', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"') + T(400, 520, 'table', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"')
body += T(660, 260, 'light goes', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"') + T(660, 288, 'every way', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3354"')
put(U, 'setup.ch1.0', body)

# ---------------- shadows: torch, orange, marble in a row ----------------
U = 'sci.light.shadows.L4'
body = R(0, 0, 800, 600, DARK, 0, 0) + R(0, 400, 800, 200, '#7a6850', 0, 0) + L([(0, 400), (800, 400)], INK, 4)
body += beam(180, 440, 790, 370, 520, '#fff3a8', .22)
body += torch(70, 440, 0, 1.0) + E(520, 486, 90, 12, '#1f2440', 0).replace('fill="#1f2440"', 'fill="#1f2440" fill-opacity=".5"') + E(690, 486, 28, 6, '#1f2440', 0).replace('fill="#1f2440"', 'fill="#1f2440" fill-opacity=".5"')
body += C(420, 440, 44, ORG, 5) + Pa('M410,400 q10,-12 22,-6', 'none', 4) + C(650, 470, 16, '#7ab8e8', 4) + C(645, 465, 4, W, 1)
body += T(140, 520, 'torch', 's') + T(420, 525, 'orange', 's') + T(650, 525, 'marble', 's') + T(400, 560, 'a dim room: torch, orange and marble in a row', 's')
put(U, 'setup.a3.0', body + title('Torch, orange, marble').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b3354"'))


LT = 'class="s" style="fill:#fff6e0;stroke:#2b3354"'
def lt(x, y, s): return T(x, y, s, 's').replace('class="s"', LT)

# ---------------- light carries messages: bright dot through three cards with holes ----------------
U = 'sci.light.light-carries-messages.L4'
body = R(0, 0, 800, 600, DARK, 0, 0) + R(560, 120, 240, 380, '#e8dcc0', 0, 4) + R(0, 500, 800, 100, '#3b4468', 0, 0)
body += torch(20, 320, 0, .8) + L([(115, 320), (600, 320)], '#fff3a8', 6)
for x in (250, 380, 470):
    body += R(x, 230, 16, 180, '#d9a63a', 2, 4) + C(x + 8, 320, 9, DARK, 3) + R(x - 20, 410, 56, 16, '#a77d44', 4, 3)
body += C(610, 320, 22, '#fff3a8', 3) + C(610, 320, 10, W, 0)
body += lt(150, 395, 'torch') + lt(380, 190, 'three cards with holes in line') + lt(680, 200, 'wall') + lt(660, 380, 'bright dot')
put(U, 'setup.a2.1', body + title('Light through three holes').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b3354"'))

# ---------------- lighthouse beam turning at dusk ----------------
U = 'sci.light.light-carries-messages.L4'
body = R(0, 0, 800, 600, '#3b3f7a', 0, 0) + R(0, 0, 800, 300, '#5a4d8a', 0, 0) + R(0, 440, 800, 160, '#26437a', 0, 0) + R(0, 300, 800, 140, '#7a5a8a', 0, 0)
body += R(0, 440, 800, 12, '#3b6aa8', 0, 3) 
body += beam(395, 205, 790, 120, 280, '#fff3a8', .5) + beam(395, 205, 0, 120, 280, '#fff3a8', .15)
body += P([(340, 520), (460, 520), (435, 230), (365, 230)], W, 5) + ''.join(P([(352 + (i % 2) * 0, 470 - 70 * i), (448 - 0, 470 - 70 * i), (444, 440 - 70 * i + 0), (356, 440 - 70 * i)], RED, 3) for i in range(0, 3, 2))
body += R(350, 190, 100, 40, '#59607a', 4, 4) + P([(345, 190), (455, 190), (400, 150)], RED, 4) + R(372, 200, 56, 24, '#fff3a8', 3, 3)
body += E(400, 525, 120, 22, '#8a7a62', 4)
# counted seconds
body += T(120, 210, '1', 't') + T(190, 210, '2', 't') + T(260, 210, '3', 't') + arr(100, 240, 290, 240, '#fff6e0', 4)
body = body.replace(T(120, 210, '1', 't'), lt(120, 210, '1')).replace(T(190, 210, '2', 't'), lt(190, 210, '2')).replace(T(260, 210, '3', 't'), lt(260, 210, '3'))
body += lt(620, 560, 'the beam sweeps round; count the seconds') .replace('620', '400')
put(U, 'spot.5', body + title('A lighthouse beam at dusk').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b3354"'))

# ---------------- magnets: whiteboard with round magnets holding papers ----------------
U = 'sci.magnets.magnets-and-materials.L4'
body = R(90, 80, 620, 400, W, 14, 6) + R(90, 470, 620, 26, '#8c93a6', 6, 4) + R(330, 478, 140, 12, '#a77d44', 3, 3)
body += paper(150, 130, 160, 200, -3) + paper(350, 120, 140, 160, 3) + paper(520, 170, 140, 210, -2)
for x, y, c in ((230, 142, RED), (420, 134, BLUE), (590, 184, YEL), (270, 300, GREEN)):
    body += C(x, y, 17, c, 4) + C(x, y, 6, W, 2)
for x0, y0 in ((170, 180), (370, 175), (540, 225)): body += ''.join(L([(x0, y0 + 24 * k), (x0 + 110, y0 + 24 * k)], '#a9c6e0', 3) for k in range(4))
put(U, 'spot.6', body + T(400, 545, 'coloured round magnets hold up the papers', 's') + title('A school whiteboard'))

# ---------------- magnets L5: ten rupee coin ----------------
U = 'sci.magnets.magnets-and-materials.L5'
body = C(400, 310, 205, '#d9a63a', 8) + C(400, 310, 128, '#d5dae0', 6) + C(400, 310, 205, 'none', 8)
body += f'<circle cx="400" cy="310" r="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9"/><circle cx="400" cy="310" r="116" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 7"/>'
body += T(400, 322, '10', 't').replace('class="t"', 'class="t" style="font-size:76px"')
body += T(660, 150, 'golden ring', 't') + L([(640, 165), (560, 220)], INK, 3) + T(150, 520, 'silver centre', 't') + L([(190, 495), (330, 380)], INK, 3)
put(U, 'spot.5', body + title('A ten-rupee coin, close up'))

# ---------------- reading genomes: four paper strips with GATA boxes ----------------
U = 'sci.genetics.reading-genomes.L4'
body = table_top(500)
for k, n in enumerate((6, 9, 12, 15)):
    y = 110 + k * 92; bw = 40
    body += R(80, y, n * bw + 12, 64, '#fffdf4', 4, 4)
    for i in range(n):
        body += R(86 + i * bw, y + 8, bw - 4, 48, W, 3, 2.5)
        if i < 4: body += T(86 + i * bw + (bw - 4) / 2, y + 43, 'GATA'[i], 't')
body += T(400, 570, 'four paper strips, each a different length', 's')
put(U, 'setup.a1.0', body.replace(table_top(500), table_top(500)))

# ---------------- models: builder's brochure with a simple floor plan ----------------
U = 'sci.how-we-know.models-and-diagrams.L3'
body = P([(60, 120), (400, 100), (400, 540), (60, 520)], '#f5e9cc', 5) + P([(400, 100), (740, 120), (740, 520), (400, 540)], PAPER, 5)
body += T(230, 200, 'New homes', 't') + ''.join(L([(110, 250 + 30 * k), (350 - (k % 2) * 50, 252 + 30 * k)], '#cfc9b6', 5) for k in range(5))
body += R(450, 170, 240, 300, W, 0, 5) + L([(450, 300), (570, 300)], INK, 5) + L([(570, 170), (570, 470)], INK, 5) + L([(570, 360), (690, 360)], INK, 5)
for x, y in ((570, 235), (505, 300)): body += R(x - 14, y - 10, 28, 20, W, 0, 0)
body += T(510, 245, 'Bedroom', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(510, 390, 'Kitchen', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(630, 275, 'Living room', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(630, 420, 'Bath', 's').replace('class="s"', 'class="s" style="font-size:17px"')
body += T(570, 500, 'floor plan', 's')
put(U, 'spot.2', body + title('A brochure with a simple plan'))

# ---------------- parasites: bed with a net ----------------
U = 'sci.microorganisms.parasites.L4'
body = R(0, 0, 800, 600, '#e8f0f4', 0, 0) + R(0, 480, 800, 120, '#d9c8a8', 0, 4)
body += R(150, 400, 500, 28, '#a77d44', 5, 4) + R(150, 400, 20, 140, '#a77d44', 4) + R(630, 400, 20, 140, '#a77d44', 4)
body += R(130, 390, 540, 26, '#e8a0a0', 8, 4)
body += C(400, 90, 14, '#8c93a6', 4) + L([(400, 60), (400, 24)], INK, 4) + E(400, 104, 90, 12, 'none', 4)
body += f'<path d="M400,100 L150,400 L650,400Z" fill="#dff1f8" fill-opacity=".55" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
for k in range(1, 12):
    x1 = 400 + (150 - 400) * 1 + k * (500 / 12); body += L([(400, 100), (150 + k * 500 / 12, 400)], INK, 1.2).replace('<polyline', '<polyline opacity=".5"')
for k in range(1, 6):
    t = k / 6; y = 100 + 300 * t; hw = 250 * t; body += L([(400 - hw, y), (400 + hw, y)], INK, 1.2).replace('<polyline', '<polyline opacity=".5"')
body += Pa('M150,400 L128,430', 'none', 5, f'stroke="#8bb"').replace(f'stroke="{INK}"', '') if False else ''
body += L([(150, 400), (135, 425), (180, 420)], INK, 4) + L([(650, 400), (665, 425), (620, 420)], INK, 4)
body += T(400, 570, 'net tucked in under the mattress', 's') + T(400, 330, 'mosquito net', 't').replace('class="t"', 'class="t" style="font-size:22px"') 
put(U, 'spot.0', body)

# ---------------- brain and nerves: egg in a bag of water inside a closed tub ----------------
U = 'sci.mind.brain-and-nerves.L5'
body = table_top(500)
body += P([(190, 250), (610, 250), (570, 495), (230, 495)], '#d7ecf8', 5) + R(180, 220, 440, 34, '#4aa3df', 8, 5)
body += Pa('M280,300 C270,290 520,290 520,300 L510,470 C400,485 300,485 290,470Z', '#b8def5', 4) + R(270, 285, 260, 14, W, 4, 3)
body += Pa('M290,350 C380,338 440,362 512,348 L510,470 C400,485 300,485 290,470Z', '#7ab8e8', 0).replace('fill="#7ab8e8"', 'fill="#7ab8e8" fill-opacity=".5"')
body += E(400, 410, 38, 50, '#f3e6c4', 4, -10)
body += T(400, 150, 'closed lid', 's') + L([(400, 160), (400, 215)], INK, 3) + T(680, 330, 'bag of', 's') + T(680, 358, 'water', 's') + L([(640, 345), (530, 345)], INK, 3) + T(120, 420, 'egg', 's') + L([(160, 415), (355, 415)], INK, 3)
put(U, 'setup.ch1.1', body + title('An egg in a bag of water in a tub'))

# ---------------- brain habits: notebook page with a small habit and three empty columns ----------------
U = 'sci.mind.brain-habits.L5'
body = R(130, 60, 540, 500, PAPER, 8) + ''.join(C(130, 90 + 44 * k, 9, '#8c93a6', 3) for k in range(11))
body += T(400, 112, 'A small habit', 't') + L([(180, 135), (630, 135)], '#d98c7a', 3)
for k in range(3): body += R(180 + k * 150, 170, 150, 350, W, 0, 3)
body += ''.join(L([(180, 170 + 50 * k), (630, 170 + 50 * k)], '#a9c6e0', 2.5) for k in range(1, 8))
put(U, 'setup.p1.0', body)

# ---------------- sense of self: second page, other colour ----------------
U = 'sci.mind.sense-of-self.L5'
body = R(150, 50, 500, 500, PAPER, 8) + ''.join(L([(190, 150 + 36 * k), (610, 150 + 36 * k)], '#cfd9e8', 2.5) for k in range(10))
body += T(400, 112, 'Their version', 't').replace('class="t"', 'class="t" style="fill:#2f6fb3"')
for k in range(7):
    w = 380 - (k * 37 % 90); body += Pa(f'M195,{140 + 36 * k} q15,-14 30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0', 'none', 3, 'stroke="#2f6fb3" opacity=".9"').replace(f'stroke="{INK}" stroke-width="3"', 'stroke-width="3"') if False else ''
for k in range(7):
    n = 9 + (k * 5) % 4; body += f'<path d="M195,{176 + 36 * k} ' + ' '.join('q8,-12 16,0 t16,0' for _ in range(n // 2 + 3)) + f'" fill="none" stroke="#2f6fb3" stroke-width="3" stroke-linecap="round"/>'
put(U, 'setup.p1.1', body)

# ---------------- momentum: table to tick each design and run ----------------
U = 'sci.motion.momentum.L5'
body = R(100, 110, 600, 380, PAPER, 6) + L([(100, 190), (700, 190)], INK, 4) + L([(250, 110), (250, 490)], INK, 4) + L([(400, 110), (400, 490)], INK, 3) + L([(550, 110), (550, 490)], INK, 3)
for i in range(1, 5): body += L([(100, 190 + i * 60), (700, 190 + i * 60)], '#a9c6e0', 3)
for k, n in enumerate(('Design A', 'Design B', 'Design C')): body += T(325 + k * 150 + (0 if k else 0), 162, n, 's').replace('class="s"', 'class="s" style="font-size:19px"')
body += T(175, 162, 'Run', 's')
for i in range(5): body += T(175, 232 + i * 60, str(i + 1), 's')
for (i, j) in ():
    cx = 325 + j * 150; cy = 220 + i * 60
    body += L([(cx - 12, cy), (cx - 3, cy + 12), (cx + 16, cy - 14)], GREEN, 6)
body += T(400, 545, 'a column for each design, a row for each run', 's')
put(U, 'setup.ch1.2', body)

# ---------------- biomimicry: three-legged things ----------------
U = 'sci.making-things.biomimicry.L5'
body = table_top(520)
# camera tripod
body += L([(180, 330), (110, 520)], INK, 11) + L([(180, 330), (250, 520)], INK, 11) + L([(180, 330), (180, 520)], INK, 11) + R(150, 305, 60, 28, '#59607a', 6, 4) + R(138, 235, 84, 62, '#8c93a6', 8, 4) + C(180, 266, 18, '#59607a', 4) + R(210, 250, 22, 16, '#8c93a6', 3, 3)
# stool
body += E(400, 330, 100, 24, '#c9a36a', 4) + R(300, 330, 200, 26, '#c9a36a', 6, 4) + L([(330, 356), (275, 520)], INK, 12) + L([(470, 356), (525, 520)], INK, 12) + L([(400, 356), (400, 520)], INK, 12)
# tripod stand (ring on three legs)
body += E(640, 300, 80, 20, 'none', 6) + L([(570, 300), (550, 520)], INK, 11) + L([(710, 300), (730, 520)], INK, 11) + L([(640, 320), (640, 520)], INK, 11) + f'<ellipse cx="640" cy="300" rx="80" ry="20" fill="none" stroke="{INK}" stroke-width="9"/>'
body += T(180, 170, 'camera tripod', 't') + T(400, 170, 'stool', 't') + T(640, 170, 'tripod stand', 't') + T(400, 565, 'three legs, spread wide', 's')
put(U, 'spot.2', body)

# ---------------- invisible light: table plus ruler ----------------
U = 'sci.light.invisible-light.L5'
body = table_top(500)
body += R(80, 80, 640, 330, PAPER, 6) + L([(80, 150), (720, 150)], INK, 4) + L([(293, 80), (293, 410)], INK, 3) + L([(506, 80), (506, 410)], INK, 3)
for k, n in enumerate(('Width', 'Distance', 'Angle')): body += T(186 + 213 * k, 126, n, 't')
for i in range(1, 5): body += L([(80, 150 + i * 52), (720, 150 + i * 52)], '#a9c6e0', 3)
body += R(80, 440, 640, 44, '#f6d27a', 4, 4) + ''.join(L([(100 + 12 * k, 440), (100 + 12 * k, 440 + (24 if k % 5 == 0 else 14))], INK, 2.5) for k in range(0, 51))
body += ''.join(T(100 + 60 * k, 475, str(k), 's').replace('class="s"', 'class="s" style="font-size:14px;stroke-width:3px"') for k in range(0, 11, 1) if k % 2 == 0)
put(U, 'setup.p1.1', body)
