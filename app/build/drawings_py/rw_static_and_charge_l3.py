"""The pictures of sci.electricity.static-and-charge.L3: the cards, the steps, the things needed, some flashcards.
python3 app/build/drawings_py/rw_static_and_charge_l3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red ball with plus = proton or plus charge, blue ball with minus = electron or minus charge."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, PINK, SKIN, HAIR, WOOD, STEEL, WHITE = '#d8402f', '#2f6fb5', '#f4758c', '#b9794f', '#2a2230', '#dcb67e', '#c9ced8', '#ffffff'
NIGHT, WATER, GREEN, WOOL, CARD = '#2b3160', '#8fcdf0', '#6db35a', '#9a6a46', '#fffdf5'
def save(key, title, body, foot=None, bg=None):
    t = big(400, 50, title, 34 if len(title) < 38 else 28, WHITE if bg == NIGHT else INK) if title else ''
    f = big(400, 580, foot, 28 if len(foot) < 48 else 24, '#ffe9a8' if bg == NIGHT else INK if bg else TEAL) if foot else ''
    b = f'<rect width="800" height="600" fill="{bg}"/>' if bg else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(b + t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); k = 12 + w; p = lambda d: (x2 - k * math.cos(a + d), y2 - k * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def ball(x, y, sign, r=17):
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED if sign == "+" else BLUE}" stroke="{WHITE}" stroke-width="2"/>'
    b += f'<line x1="{x - r * .55}" y1="{y}" x2="{x + r * .55}" y2="{y}" stroke="#fff" stroke-width="{r * .28}" stroke-linecap="round"/>'
    return b + (f'<line x1="{x}" y1="{y - r * .55}" x2="{x}" y2="{y + r * .55}" stroke="#fff" stroke-width="{r * .28}" stroke-linecap="round"/>' if sign == '+' else '')
def balls(pts, sign, r=17): return ''.join(ball(x, y, sign, r) for x, y in pts)
def faint(x, y, r=17): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="5 5"/>'
def balloon(x, y, s=1, col=PINK, rot=0):
    return g(poly([(-10, 116), (10, 116), (0, 98)], col) + el(0, 0, 82, 102, col) + path('M-44,-48 Q-30,-74 -8,-80', 'none', 6, '#ffd3db'), x, y, s, rot)
def bits(pts, s=1): return ''.join(g(rect(-9, -7, 18, 14, WHITE, 2), x, y, s, (i * 37) % 60 - 30) for i, (x, y) in enumerate(pts))
def hand(x, y, s=1, rot=0, sleeve='#4c9a8f'): # a fist; the arm goes off to the right
    return g(rect(40, -30, 300, 60, SKIN, 20) + rect(110, -40, 260, 80, sleeve, 10) + rect(-36, -40, 88, 80, SKIN, 26) + ''.join(line([(-34, k), (4, k)], 4) for k in (-18, 2, 22)), x, y, s, rot)
def comb(x, y, s=1, rot=0, col='#39a99a'): # teeth to the left, the back to the right
    return g(rect(0, -110, 34, 220, col, 8) + ''.join(rect(-46, -100 + k * 20, 48, 9, col, 3) for k in range(11)), x, y, s, rot)
def spoon(x, y, s=1, rot=0): return g(rect(-8, 30, 16, 170, STEEL, 7) + el(0, 0, 32, 46, STEEL) + path('M-14,-20 Q-4,-34 10,-28', 'none', 4, WHITE), x, y, s, rot)
def ruler(x, y, s=1, rot=0): return g(rect(-20, -120, 40, 240, '#f6d566', 4) + ''.join(line([(-20, -108 + k * 18), (-20 + (16 if k % 2 == 0 else 9), -108 + k * 18)], 3) for k in range(13)), x, y, s, rot)
def sweater(x, y, s=1, col=WOOL):
    return g(path('M-50,-70 L-110,-40 L-130,60 L-92,68 L-74,10 L-74,90 L74,90 L74,10 L92,68 L130,60 L110,-40 L50,-70 Q0,-44 -50,-70Z', col) + ''.join(line([(-62, 70 - k * 22), (62, 70 - k * 22)], 2, 'stroke="#6f4a2f"') for k in range(5)), x, y, s)
def shirt(x, y, s=1, col='#dfe9f7'): return sweater(x, y, s, col).replace('#6f4a2f', col)
def plate(x, y, s=1): return g(el(0, 0, 130, 40, '#3a3f55') + el(0, -4, 96, 26, '#4a5070'), x, y, s)
def heap(x, y, n=20, s=1, seed=4):
    R = random.Random(seed); return bits([(x + R.gauss(0, 30) * s, y + R.uniform(-12, 10) * s) for _ in range(n)], s)
def can(x, y, s=1, f=STEEL): # on its side
    return g(rect(-80, -44, 160, 88, '#e8743b', 10) + rect(-80, -44, 28, 88, f, 6) + rect(52, -44, 28, 88, f, 6) + el(-80, 0, 14, 44, f), x, y, s)
def cloud(x, y, s=1, f='#6f7794'): # a tall storm cloud, 400 wide and 330 high
    return g(f'<path class="o" d="M-150,150 Q-215,120 -180,60 Q-215,0 -150,-30 Q-165,-110 -80,-110 Q-40,-170 30,-140 Q110,-160 120,-80 Q190,-60 160,10 Q215,60 175,110 Q180,150 130,150Z" fill="{f}"/>', x, y, s)
def bolt(x, y, s=1): return g(f'<path class="o" d="M12,0 L-34,80 L-4,80 L-30,170 L44,62 L12,62 L40,0Z" fill="#ffd84a"/>', x, y, s)
def tree(x, y, s=1): return g(rect(-14, 0, 28, 110, '#8a5a34', 3) + circ(0, -50, 70, GREEN) + circ(-50, -10, 44, GREEN) + circ(50, -10, 44, GREEN), x, y, s)
def house(x, y, s=1, f='#f7e3bd'): return g(rect(-110, -70, 220, 150, f, 2) + poly([(-135, -70), (0, -160), (135, -70)], '#c9523d') + rect(-22, 0, 44, 80, '#8a5a34', 2) + rect(-90, -40, 48, 44, '#bfe3f5', 2) + rect(44, -40, 48, 44, '#bfe3f5', 2), x, y, s)
def tick(x, y, r=30): return circ(x, y, r, '#3a9a52') + line([(x - r * .45, y + r * .05), (x - r * .1, y + r * .4), (x + r * .5, y - r * .35)], r * .22, 'stroke="#ffffff"')
def cross(x, y, r=30): d = r * .4; return circ(x, y, r, RED) + line([(x - d, y - d), (x + d, y + d)], r * .22, 'stroke="#ffffff"') + line([(x - d, y + d), (x + d, y - d)], r * .22, 'stroke="#ffffff"')
def kid(x, y, s=1, c='#4caf7a', hair=True, arms=((-80, 60), (80, 60)), mouth=True):
    b = rect(-28, 116, 24, 92, '#39456b', 6) + rect(4, 116, 24, 92, '#39456b', 6)
    b += ''.join(line([(-30 if a < 0 else 30, 8), (a, d)], 26) + line([(-30 if a < 0 else 30, 8), (a, d)], 18, f'stroke="{SKIN}"') for a, d in arms)
    b += rect(-42, -14, 84, 140, c, 18) + circ(0, -62, 44, SKIN)
    if hair: b += path('M-45,-62 Q-50,-112 0,-112 Q50,-112 45,-62 Q20,-92 -45,-62Z', HAIR)
    return g(b + dot(-15, -56, 5) + dot(15, -56, 5) + (path('M-12,-38 Q0,-28 12,-38', 'none', 4) if mouth else ''), x, y, s)
def tap(x, y): return g(rect(-150, -30, 130, 34, STEEL, 6) + rect(-40, -30, 44, 70, STEEL, 8) + rect(-110, -70, 16, 44, STEEL, 4) + rect(-138, -84, 72, 18, STEEL, 8), x, y)
def stream(x, y0, y1, bend=0, w=14): # from the tap down; bend: how far it goes to the right at the lower end
    d = f'M{x},{y0} Q{x},{y0 + 110} {x + bend},{y1}'; return path(d, 'none', w + 7, INK) + path(d, 'none', w, WATER)
def sink(y=520): return rect(-10, y, 820, 100, '#dfe4ec', 0)
def jar(x, y, spread=0):
    b = rect(-95, -60, 190, 250, '#e4f3fa', 16) + rect(-120, -80, 240, 24, '#c79a62', 4) + line([(0, -150), (0, 20)], 7, 'stroke="#8c93a3"') + circ(0, -165, 22, STEEL)
    for d in (-1, 1): b += g(rect(-9, 0, 18, 105, '#dfe3ea', 2), d * 9, 18, 1, -d * spread)
    return g(b, x, y)
def snap(x, y, s=1): return g(path('M-50,-8 L-16,10 L-22,-16 L16,8 L10,-14 L50,6', 'none', 9, '#ffd84a') + path('M-50,-8 L-16,10 L-22,-16 L16,8 L10,-14 L50,6', 'none', 4, WHITE), x, y, s)
def q(x, y, s=80): return big(x, y, '?', s, RED)
def news(x, y, s=1): return g(rect(-70, -90, 140, 180, '#f1efe6', 3) + rect(-56, -76, 112, 24, '#8b8f99', 2) + ''.join(line([(-56, -36 + k * 20), (56, -36 + k * 20)], 4, 'stroke="#a9adb7"') for k in range(6)), x, y, s)
def towel(x, y, s=1): return g(rect(-80, -60, 160, 120, '#f7f7fb', 12) + rect(-80, -30, 160, 16, '#5aa9d6', 0) + rect(-80, 14, 160, 16, '#5aa9d6', 0), x, y, s)
def head(x, y, s=1): return g(circ(0, 0, 60, SKIN) + path('M-62,4 Q-70,-70 0,-70 Q70,-70 62,4 Q30,-40 -62,4Z', HAIR) + dot(-20, 8, 6) + dot(20, 8, 6) + path('M-14,30 Q0,40 14,30', 'none', 4), x, y, s)
def spider(x, y, s=1): return g(''.join(line([(0, 0), (d * 24, -18 + k * 12), (d * 34, 4 + k * 14)], 4) for d in (-1, 1) for k in range(4)) + el(0, 12, 17, 21, '#5b4636') + circ(0, -14, 12, '#5b4636'), x, y, s)
def bee(x, y, s=1):
    b = el(-10, -46, 26, 40, '#dcefff', -25) + el(28, -46, 26, 40, '#dcefff', 25) + el(0, 0, 66, 44, '#f3b52c') + path('M-22,-40 Q-30,0 -22,40 M14,-43 Q22,0 14,43', 'none', 15) + circ(-66, -2, 26, '#3a3030') + dot(-76, -6, 5, WHITE)
    return g(''.join(line([(-60 + k * 12, -42 - (k % 2) * 6), (-62 + k * 12, -56 - (k % 2) * 6)], 2) for k in range(3)) + b, x, y, s)
def flower(x, y, s=1): return g(line([(0, 40), (0, 250)], 9, f'stroke="{GREEN}"') + ''.join(el(70 * math.cos(a), 70 * math.sin(a), 42, 24, '#f19ac0', math.degrees(a)) for a in [k * math.pi / 4 for k in range(8)]) + circ(0, 0, 42, '#f6c744'), x, y, s)
def car(x, y, s=1): return g(path('M-210,40 Q-212,-16 -140,-24 L-92,-92 Q-84,-102 -66,-102 L70,-102 Q86,-102 98,-90 L142,-24 Q206,-18 208,40Z', '#4f8fce') + poly([(-108, -26), (-70, -82), (-6, -82), (-6, -26)], '#dff0fa') + poly([(12, -26), (12, -82), (68, -82), (108, -26)], '#dff0fa') + ''.join(circ(a, -50, 15, SKIN) for a in (-46, 44)) + ''.join(circ(a, 44, 34, '#333847') + circ(a, 44, 14, STEEL) for a in (-122, 122)), x, y, s)
def phone(x, y, s=1): return g(rect(-38, -70, 76, 140, '#39405c', 12) + rect(-30, -54, 60, 106, '#cfe8f7', 4) + bolt(-2, -40, .42), x, y, s)

# ================= opening =================
save('hook', 'One stays on the wall, and one falls', rect(-10, 80, 340, 530, '#a9d3c2', 0) + balloon(412, 200, .95) + big(620, 190, 'rubbed', 32) + big(620, 228, 'on hair', 32) + balloon(470, 440, .8, '#f6c744') + arrow(590, 400, 590, 500, 8) + big(700, 450, 'not rubbed', 29) + big(150, 320, 'wall', 32))
# ================= 0: plus and minus =================
def lattice(cx, cy, r):
    b = circ(cx, cy, r, CARD)
    for j in range(-4, 5):
        for i in range(-4, 5):
            x, y = cx + i * 52 + (26 if j % 2 else 0), cy + j * 46
            if math.hypot(x - cx, y - cy) < r - 28: b += circ(x, y, 25, '#f0b98a')
    return b
save('expl.0.0', 'What a hair is made of', path('M60,560 Q130,360 90,110', 'none', 26, HAIR) + circ(104, 300, 20, 'none') + line([(122, 288), (330, 160)], 3) + line([(122, 312), (330, 480)], 3) + lattice(500, 320, 210) + big(170, 540, 'one hair', 30), 'each ball is one atom')
def atom(cx, cy, n=6, r=185, br=19):
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#dfeaf7" opacity=".9"/>'
    for k in range(n): a = math.radians(360 / n * k + 20); rr = r * (.9 if k % 2 else .68); b += ball(cx + rr * math.cos(a), cy + rr * math.sin(a), '-', br)
    for k in range(n): a = math.radians(360 / n * k); b += ball(cx + 27 * math.cos(a), cy + 27 * math.sin(a), '+', br - 3)
    return b
save('expl.0.1', 'Inside one atom', atom(330, 320, 6, 215) + line([(375, 310), (590, 250)], 4) + big(680, 240, '6 protons', 30, RED) + big(680, 274, 'in the centre', 27) + line([(536, 395), (590, 420)], 4) + big(680, 420, '6 electrons', 30, BLUE) + big(680, 454, 'around it', 27), 'not to scale')
def pair(y, a, b, towards, t):
    x1, x2 = 130, 400
    ar = (arrow(x1 + 52, y, x1 + 112, y, 9) + arrow(x2 - 52, y, x2 - 112, y, 9)) if towards else (arrow(x1 - 48, y, x1 - 108, y, 9) + arrow(x2 + 48, y, x2 + 108, y, 9))
    return ball(x1, y, a, 40) + ball(x2, y, b, 40) + ar + big(655, y + 11, t, 30)
save('expl.0.2', 'What they do to each other', pair(160, '+', '-', True, 'pull together') + pair(310, '+', '+', False, 'push apart') + pair(460, '-', '-', False, 'push apart'), 'They do it without touching')
# ================= 1: neutral =================
P5 = [(-40, -50), (34, -30), (-34, 20), (24, 46), (0, -76)]; M5 = [(0, -12), (-56, -14), (50, 10), (-8, 64), (36, -66)]
def chb(x, y, s, pl, mi, r=17, col=PINK): return balloon(x, y, s, col) + balls([(x + a * s, y + b * s) for a, b in pl], '+', r) + balls([(x + a * s, y + b * s) for a, b in mi], '-', r)
save('expl.1.0', 'A plain balloon over paper bits', chb(300, 220, 1.4, P5, M5, 20) + plate(300, 480, 1.3) + heap(300, 470) + big(620, 210, '5 plus', 34, RED) + big(620, 260, '5 minus', 34, BLUE) + big(620, 320, 'they cancel', 32), 'The paper bits stay where they are')
save('expl.1.1', 'Both teams pull equally hard', line([(60, 318), (740, 318)], 10, 'stroke="#a9794a"') + ''.join(kid(x, 300, .9, c, True, ((d * 76, 18), (d * 60, 26))) for x, c, d in ((70, '#e8743b', 1), (175, '#e8743b', 1), (280, '#e8743b', 1), (520, '#4f8fce', -1), (625, '#4f8fce', -1), (730, '#4f8fce', -1))) + dashed([(400, 200), (400, 500)], INK, 4) + rect(390, 300, 20, 60, RED, 2), 'The rope stays where it is')
# ================= 2: rubbing =================
HP = [(-90, 0), (-45, 0), (0, 0), (45, 0), (90, 0)]
def hairbox(x, y, pl, mi, gone=()): return rect(x - 125, y - 52, 250, 130, '#6b4a3a', 20) + balls([(x + a, y - 20) for a, _ in pl], '+', 18) + balls([(x + a, y + 38) for a, _ in mi], '-', 18) + ''.join(faint(x + a, y + 38, 18) for a, _ in gone)
b = big(200, 108, 'before', 32) + chb(200, 230, 1.05, P5, M5, 16) + hairbox(200, 440, HP, HP) + line([(400, 90), (400, 540)], 3)
b += big(600, 108, 'after', 32) + chb(600, 230, 1.05, P5, M5, 16) + balls([(553, 291), (636, 312), (667, 198)], '-', 16) + hairbox(600, 440, HP, HP[:2], HP[2:])
b += big(66, 235, 'balloon', 25) + big(37, 450, 'hair', 25) + big(742, 240, '8 minus', 25, BLUE) + big(762, 450, '2', 27, BLUE) + big(762, 480, 'minus', 22, BLUE)
save('expl.2.0', 'Three electrons go over to the balloon', b, 'empty rings: the electrons that have left')
# ================= 3: hair =================
def hairs(x, y, n=7, up=True, spread=26, L=130, ch=True):
    b = ''
    for k in range(n):
        i = k - (n - 1) / 2; x2, y2 = x + i * (14 + spread), y - L + abs(i) * 9
        b += path(f'M{x + i * 15},{y} Q{x + i * 18},{y - L * .5} {x2},{y2}', 'none', 7, HAIR)
        if ch: b += ball(x2, y2, '+', 15)
    return b
def face(x, y, s=1): return g(circ(0, 0, 105, SKIN) + path('M-106,-8 Q-110,-112 0,-112 Q110,-112 106,-8 Q60,-64 -106,-8Z', HAIR) + dot(-34, 14, 8) + dot(34, 14, 8) + path('M-26,48 Q0,68 26,48', 'none', 5), x, y, s)
save('expl.3.0', 'The hair goes up to the balloon', hairs(400, 380, 7) + face(400, 470, 1) + g(balloon(0, 0, 1, PINK, 90), 400, 150) + balls([(340, 205), (380, 216), (420, 216), (460, 205)], '-', 16) + big(150, 160, 'minus', 30, BLUE) + big(150, 300, 'plus', 30, RED) + arrow(620, 330, 620, 200, 10) + big(715, 275, 'pulled up', 28))
b = ''
for x, t in ((180, -14), (400, 0), (620, 14)): b += g(path('M0,330 Q0,120 0,0', 'none', 12, HAIR) + ball(0, -8, '+', 36), x, 190, 1, t)
save('expl.3.1', 'Three of the hairs, very close', b + arrow(342, 130, 262, 130, 9) + arrow(458, 130, 538, 130, 9) + arrow(140, 130, 70, 130, 9) + arrow(660, 130, 730, 130, 9), 'plus and plus push each other apart')
save('expl.3.2', 'Two balloons rubbed on wool', line([(200, 90), (600, 90)], 10, 'stroke="#a9794a"') + line([(380, 92), (262, 250)], 4) + line([(420, 92), (538, 250)], 4) + g(balloon(0, 0, 1), 225, 345, 1, 20) + g(balloon(0, 0, 1, '#f6c744'), 575, 345, 1, -20) + balls([(190, 320), (240, 300), (255, 360), (205, 390)], '-', 18) + balls([(610, 320), (560, 300), (545, 360), (595, 390)], '-', 18) + arrow(135, 470, 60, 470, 9) + arrow(665, 470, 740, 470, 9), 'minus and minus push each other apart')
# ================= 4: the wall =================
def wall(x, w=230): return rect(x, 90, w, 440, '#a9d3c2', 0)
def rows(x, back, w=84): return ''.join(el(x + 42 + back / 2 + c * w, 150 + r * 80, 34 + back / 2, 30, '#d9eee5') + ball(x + 28 + c * w, 150 + r * 80, '+', 14) + ball(x + 57 + back + c * w, 150 + r * 80, '-', 14) for r in range(5) for c in range(2))
b = wall(150, 200) + rows(165, 0) + wall(560, 250) + rows(568, 22, 106) + balloon(465, 300, .95) + balls([(528, 240), (538, 280), (538, 325), (524, 365)], '-', 16) + line([(385, 90), (385, 540)], 3)
save('expl.4.0', 'The balloon changes the wall a tiny bit', b + big(75, 300, 'before', 29) + big(464, 150, 'balloon', 27) + big(464, 180, 'here', 27), 'each oval is one atom of the wall')
b = wall(420, 390) + balloon(290, 300, 1.35) + balls([(372, 220), (388, 270), (388, 330), (372, 380)], '-', 19) + ball(470, 300, '+', 30) + ball(690, 300, '-', 30)
b += arrow(540, 240, 425, 240, 16, RED) + arrow(650, 240, 735, 240, 6, BLUE) + big(520, 195, 'strong pull', 30, RED) + big(700, 195, 'weaker push', 27, BLUE) + big(472, 380, 'near', 30) + big(690, 380, 'further away', 28)
save('expl.4.1', 'Why the pull wins', b, 'The closer, the stronger')
save('expl.4.2', 'A paper bit under the balloon', balloon(400, 190, 1.1) + balls([(350, 262), (383, 280), (417, 280), (450, 262)], '-', 17) + rect(290, 420, 220, 90, WHITE, 6) + balls([(330, 440), (378, 440), (424, 440), (470, 440)], '+', 15) + balls([(330, 490), (378, 490), (424, 490), (470, 490)], '-', 15) + arrow(600, 500, 600, 380, 12) + big(690, 445, 'pulled up', 27) + big(170, 448, 'near side', 27, RED) + big(170, 500, 'far side', 27, BLUE), 'The paper is drawn much bigger than it is')
def water(key, title, body, foot, bend=0, sign=True):
    save(key, title, sink() + tap(330, 150) + stream(312, 190, 524, bend) + body, foot)
water('expl.4.3', 'A stream of water near a rubbed comb', comb(515, 330, 1.1) + balls([(530, 250), (530, 295), (530, 340), (530, 385), (530, 430)], '-', 15) + balls([(338, 300), (360, 360), (380, 420)], '+', 13) + balls([(296, 300), (308, 370), (326, 440)], '-', 13) + arrow(222, 480, 300, 480, 9) + big(140, 420, 'The stream', 27) + big(140, 452, 'bends to', 27) + big(140, 484, 'the comb', 27) + big(660, 320, 'rubbed', 28) + big(660, 352, 'comb', 28), None, 78)
# ================= 5: insulator and conductor =================
save('expl.5.0', 'Only the left side was rubbed', balloon(400, 290, 1.9) + balls([(270, 230), (262, 290), (276, 350), (312, 260), (310, 320)], '-', 20) + bits([(236, 220), (228, 262), (230, 306), (240, 350), (256, 396), (252, 180)], 1.5) + big(110, 200, 'rubbed', 30) + big(110, 236, 'side', 30) + big(685, 200, 'other', 30) + big(685, 236, 'side', 30) + bits([(640, 480), (680, 500), (715, 478), (665, 520), (740, 510)], 1.5), 'Paper sticks only where the charge is')
b = g(comb(0, 0, 1, 90), 190, 240) + balls([(110, 232), (150, 232), (190, 232), (230, 232)], '-', 16) + hand(330, 255, .8) + big(180, 150, 'plastic comb', 30) + big(600, 180, 'the charge stays', 30, TEAL)
b += g(spoon(0, 0, 1, -90), 120, 450) + hand(330, 450, .8) + arrow(160, 400, 290, 400, 9, BLUE) + arrow(400, 395, 560, 395, 9, BLUE) + big(150, 530, 'steel spoon', 30) + big(590, 530, 'the charge runs away', 30, TEAL) + line([(40, 325), (760, 325)], 3)
save('expl.5.1', 'Comb and spoon in your hand', b)
# ================= 6: damp =================
R = random.Random(2); cl = [(x, y) for x, y in ((R.uniform(-70, 70), R.uniform(0, 85)) for _ in range(16)) if (x / 82) ** 2 + (y / 102) ** 2 < 1]
b = rect(-10, 75, 410, 460, '#fbe9b0', 0) + rect(400, 75, 410, 460, '#c4d8ea', 0) + circ(80, 140, 34, '#ffd84a') + balloon(215, 280, 1.15) + bits([(215 + x * 1.15, 280 + y * 1.15) for x, y in cl], 1.2)
b += ''.join(line([(440 + k * 62, 110 + (k % 3) * 34), (432 + k * 62, 140 + (k % 3) * 34)], 5, 'stroke="#4a86c0"') for k in range(6)) + balloon(600, 290, 1.15) + bits([(590, 360)], 1.2) + bits([(500, 500), (545, 515), (600, 505), (650, 518), (700, 500), (575, 520), (625, 495)], 1.2)
save('expl.6.0', 'The same balloon, rubbed the same way', b + big(200, 575, 'on a dry day', 30) + big(600, 575, 'on a damp day', 30))
b = rect(-10, 400, 820, 210, PINK, 0) + f'<rect x="-10" y="340" width="820" height="62" fill="{WATER}" stroke="{INK}" stroke-width="4"/>' + balls([(60 + k * 92, 371) for k in range(6)], '-', 19) + ''.join(arrow(84 + k * 92, 371, 128 + k * 92, 371, 5) for k in range(6)) + path('M600,346 Q600,300 660,290 L820,150 L820,330 L700,346Z', SKIN)
b += big(300, 500, 'the rubber of the balloon', 32) + big(250, 300, 'a very thin layer of water', 30) + big(640, 240, 'a finger', 30) + big(250, 215, 'damp air', 30)
save('expl.6.1', 'How the charge leaks away', b, None)
# ================= 7: sparks =================
b = rect(40, 110, 260, 400, '#dfe9f7', 14) + rect(500, 110, 260, 400, WOOL, 14) + balls([(250, 160 + k * 75) for k in range(5)], '+', 26) + balls([(550, 160 + k * 75) for k in range(5)], '-', 26) + big(140, 320, 'shirt', 34) + big(660, 320, 'sweater', 34, WHITE) + big(400, 300, 'air', 34)
save('expl.7.0', 'After they have rubbed on each other', b, 'They pull on each other, but there is air between them')
b = rect(20, 130, 130, 340, '#dfe9f7', 14) + rect(650, 130, 130, 340, WOOL, 14) + balls([(112, 190 + k * 72) for k in range(4)], '+', 24) + balls([(688, 190 + k * 72) for k in range(4)], '-', 24) + g(snap(0, 0, 4.6), 400, 300)
b += ''.join(arrow(x, 300 + d * 70, x, 300 + d * 150, 8, '#ffe9a8') for x in (260, 400, 540) for d in (-1, 1))
save('expl.7.1', 'The spark', b, 'The hot air glows and pushes outwards', NIGHT)
# ================= 8, 9: cloud and lightning =================
def crystal(x, y, s=1): return g(''.join(f'<line x1="0" y1="-30" x2="0" y2="30" stroke="{INK}" stroke-width="11" transform="rotate({a})"/><line x1="0" y1="-30" x2="0" y2="30" stroke="#e9f7ff" stroke-width="6" transform="rotate({a})"/>' for a in (0, 60, 120)), x, y, s)
def graupel(x, y, s=1): return g(circ(0, 0, 30, '#f2f5fa') + circ(-9, -6, 6, '#d5dce8') + circ(10, 8, 7, '#d5dce8'), x, y, s)
b = big(200, 120, 'before the bump', 30) + crystal(110, 270, 1.6) + arrow(165, 270, 205, 270, 7) + graupel(280, 270, 1.8) + line([(400, 90), (400, 530)], 3) + big(600, 120, 'after the bump', 30) + crystal(500, 210, 1.6) + ball(560, 165, '+', 24) + graupel(680, 330, 1.8) + ball(750, 285, '-', 24)
save('expl.8.1', 'Ice crystal and soft hail', b + big(110, 390, 'ice crystal', 28) + big(110, 422, '(light)', 26) + big(282, 390, 'graupel', 28) + big(282, 422, '(heavier)', 26) + big(535, 300, 'goes up', 28) + big(680, 430, 'stays lower', 28))
b = cloud(400, 300, 1.35, '#8f97b5')
for x, y in ((330, 170), (430, 150), (520, 200), (380, 230), (270, 240)): b += crystal(x, y, .7) + ball(x + 32, y - 14, '+', 15)
for x, y in ((240, 420), (330, 450), (420, 420), (510, 450), (580, 400)): b += graupel(x, y, .7) + ball(x + 32, y - 14, '-', 15)
save('expl.8.2', 'Inside a storm cloud', b + big(90, 190, 'light ice', 27) + big(90, 222, 'crystals', 27) + big(715, 490, 'heavier', 27) + big(715, 522, 'graupel', 27), 'not to scale')
def storm(y=190, s=1.0): return cloud(400, y, s, '#8f97b5') + balls([(310, y - 62), (360, y - 88), (415, y - 98), (468, y - 82), (510, y - 50)], '+', 17) + balls([(270, y + 108), (330, y + 118), (390, y + 112), (450, y + 118), (520, y + 106)], '-', 17)
b = storm(290, 1.25) + big(90, 180, 'plus', 32, '#ffb3a8') + big(70, 420, 'minus', 32, '#a9cdf5')
save('expl.9.0', 'The storm cloud after many bumps', b, None, NIGHT)
b = storm(235, .95) + f'<rect class="o" x="-10" y="500" width="820" height="110" fill="#5f8f4e"/>' + balls([(250 + k * 75, 524) for k in range(5)], '+', 17) + bolt(392, 370, .76) + big(640, 430, 'lightning', 32, '#ffe9a8') + big(120, 560, 'ground', 32, WHITE)
save('expl.9.1', 'The spark jumps', b, None, NIGHT)
b = f'<rect class="o" x="-10" y="480" width="820" height="130" fill="#5f8f4e"/>' + g(cloud(0, 0, .55, '#8f97b5'), 660, 160) + bolt(650, 250, 1.35) + kid(110, 330, .75, '#e8743b')
b += arrow(600, 270, 190, 270, 7, '#ffd84a') + big(385, 250, 'light: almost at once', 29, '#ffe9a8') + arrow(600, 400, 190, 400, 7, '#a9cdf5') + big(385, 380, 'sound: 3 seconds', 29, '#a9cdf5') + line([(110, 530), (650, 530)], 4, 'stroke="#ffffff"') + big(385, 568, '1 kilometre', 30, WHITE)
save('expl.9.3', 'Why the thunder comes later', b, None, NIGHT)
# ================= 10: safety =================
def rain(x0, x1, n=12, y0=100, y1=400, seed=3): R = random.Random(seed); return ''.join((lambda x, y: line([(x, y), (x - 6, y + 24)], 4, 'stroke="#7fa9d6"'))(round(R.uniform(x0, x1)), round(R.uniform(y0, y1))) for _ in range(n))
b = rect(-10, 75, 820, 535, '#8c9abf', 0) + rect(-10, 480, 820, 130, GREEN, 0) + rain(20, 780, 22, 90, 440) + house(200, 400, 1.15) + circ(124, 384, 17, SKIN) + path('M107,382 Q108,366 124,366 Q140,366 141,382 Q126,372 107,382Z', HAIR, 3) + dot(119, 387, 2.5) + dot(130, 387, 2.5) + tick(315, 300, 34) + tree(600, 340, 1.25) + g(kid(0, 0, .55, '#e8743b'), 670, 400) + cross(480, 300, 34) + line([(400, 80), (400, 600)], 4)
save('expl.10.0', 'When you hear thunder', b + big(200, 560, 'inside a building', 30) + big(600, 560, 'not under a tree', 30))
b = rect(60, 90, 680, 440, '#f3e4c6', 4) + g(tap(0, 0), 250, 210) + stream(232, 250, 330) + rect(150, 330, 160, 50, STEEL, 20) + cross(300, 290, 34) + big(210, 430, 'taps and baths', 28)
b += rect(600, 170, 70, 80, WHITE, 6) + ''.join(dot(a, c, 7) for a, c in ((620, 200), (650, 200), (635, 228))) + path('M635,250 Q640,330 560,340', 'none', 6) + path('M450,380 L560,380 Q560,330 490,330 Q456,336 450,380Z', '#5b8fd0') + rect(444, 378, 122, 14, STEEL, 3) + cross(600, 300, 34) + big(560, 430, 'things that are', 28) + big(560, 462, 'plugged in', 28)
save('expl.10.1', 'In the house, keep away from these', b, 'until the storm is over')
def carshot(key, title, foot): save(key, title, rect(-10, 470, 820, 140, '#8b8f99', 0) + bolt(390, 75, 1.12) + car(400, 420, 1.35) + path('M395,270 Q240,262 180,385 Q140,420 130,500', 'none', 11, '#ffd84a') + arrow(132, 480, 128, 535, 11, '#ffd84a') + path('M405,270 Q560,262 620,385 Q665,420 672,500', 'none', 11, '#ffd84a') + arrow(670, 480, 674, 535, 11, '#ffd84a'), foot, '#8c9abf')
carshot('expl.10.2', 'Lightning strikes a closed car', 'yellow arrows: the charge runs round the outside')
# ================= 11: animals =================
fb = flower(200, 330, 1.25) + bee(560, 270, 1.35) + balls([(520, 200), (600, 200), (650, 262), (560, 340)], '+', 16) + balls([(150, 250), (235, 240), (280, 330), (140, 390)], '-', 16) + ''.join(circ(x, y, 7, '#ffd84a') for x, y in ((290, 290), (335, 272), (372, 290), (410, 268), (445, 285))) + arrow(310, 330, 440, 320, 6)
save('expl.11.0', 'Pollen jumps to the bee', fb, 'yellow dots: pollen')
b = rect(-10, 75, 820, 535, '#cfe6f5', 0) + path('M330,600 Q330,500 400,430', 'none', 10, GREEN) + spider(405, 405, 1.3) + ''.join(path(f'M405,390 Q{420 + d},300 {430 + d * 2.2},130', 'none', 3, '#7a7f92') for d in (-40, 0, 40)) + balls([(352, 190), (384, 260), (432, 170), (424, 260), (508, 180), (470, 260)], '-', 14) + arrow(620, 330, 620, 180, 11) + big(690, 400, 'pulled up', 30) + big(190, 190, 'threads', 30) + big(190, 224, 'of silk', 30) + big(200, 420, 'a tiny spider', 30)
save('expl.11.1', 'How a young spider takes off', b)

# ================= the things needed =================
def sc(f, *a): return lambda x, y: f(x, y, *a)
I = dict(balloon=('a balloon', sc(balloon, .68)), balloons=('two balloons', lambda x, y: balloon(x - 42, y - 8, .6) + balloon(x + 46, y + 4, .6, '#f6c744')), wool=('something woollen', sc(sweater, .72)), sweater=('a sweater', sc(sweater, .72)), shirt=('a shirt', sc(shirt, .72)),
    mirror=('a mirror', lambda x, y: rect(x - 50, y - 70, 100, 140, '#c79a62', 12) + rect(x - 38, y - 58, 76, 116, '#dff0fa', 6)), bag=('a thin plastic bag', lambda x, y: g(path('M-52,-30 L-40,-80 L-22,-80 L-20,-36 L20,-36 L22,-80 L40,-80 L52,-30 L60,80 L-60,80Z', '#eef5fb'), x, y, .9)),
    scissors=('scissors', lambda x, y: g(line([(-20, 30), (30, -70)], 12, 'stroke="#8c93a3"') + line([(20, 30), (-30, -70)], 12, 'stroke="#8c93a3"') + circ(-26, 50, 22, '#e8743b') + circ(26, 50, 22, '#e8743b') + circ(-26, 50, 11, CARD) + circ(26, 50, 11, CARD), x, y)),
    tape=('tape', lambda x, y: circ(x, y, 52, '#e9d9a8') + circ(x, y, 28, CARD)), salt=('salt', lambda x, y: g(path('M-60,30 Q0,-70 60,30Z', WHITE), x, y)), pepper=('pepper', lambda x, y: g(path('M-46,26 Q0,-50 46,26Z', '#4a4038'), x, y)), plate=('a dark plate', sc(plate, .68)),
    bits=('20 paper bits, plate', lambda x, y: plate(x, y, .7) + heap(x, y - 4, 20, .7)), can=('a drink can', sc(can, .9)), floor=('a smooth floor', lambda x, y: rect(x - 75, y - 45, 150, 90, '#e6d3ae', 2) + line([(x - 75, y), (x + 75, y)], 3) + line([(x, y - 45), (x, y + 45)], 3)),
    paper=('paper', lambda x, y: rect(x - 48, y - 62, 96, 124, WHITE, 3)), pens=('coloured pencils', lambda x, y: ''.join(g(rect(-9, -60, 18, 110, c, 3) + poly([(-9, -60), (9, -60), (0, -82)], '#f0d9b0'), x - 36 + k * 36, y + 6) for k, c in enumerate((RED, BLUE, '#4caf7a')))), two=('a red and a blue pen', lambda x, y: ''.join(g(rect(-10, -66, 20, 132, c, 8), x - 24 + k * 48, y) for k, c in enumerate((RED, BLUE)))),
    phone=('a phone', sc(phone, .9)), clock=('a phone for the time', lambda x, y: g(rect(-38, -70, 76, 140, '#39405c', 12) + rect(-30, -54, 60, 106, '#cfe8f7', 4) + big(0, 8, '0:12', 24), x, y, .95)), towel=('a cotton towel', sc(towel, .85)), news=('newspaper', sc(news, .72)), ruler=('a ruler', sc(ruler, .62, 60)), ruler2=('a plastic ruler', sc(ruler, .62, 60)), comb=('a plastic comb', sc(comb, .62, 90)), spoon=('a steel spoon', lambda x, y: spoon(x + 46, y - 30, .62, 55)), tap=('a tap', lambda x, y: g(tap(0, 0), x + 50, y + 18, .85)), handt=('a towel', sc(towel, .85)),
    note=('a notebook', lambda x, y: rect(x - 50, y - 64, 100, 128, '#5aa9d6', 6) + rect(x - 34, y - 40, 68, 30, WHITE, 3)), pencil=('a pencil', lambda x, y: g(rect(-9, -60, 18, 110, '#f6c744', 3) + poly([(-9, -60), (9, -60), (0, -82)], '#f0d9b0'), x, y + 8, 1, 30)), jar=('a dry glass jar', lambda x, y: rect(x - 48, y - 56, 96, 118, '#dff0fa', 14) + rect(x - 42, y - 72, 84, 18, STEEL, 4)), card=('thick cardboard', lambda x, y: rect(x - 62, y - 46, 124, 92, '#c79a62', 3)), clip=('a steel paper clip', lambda x, y: path(f'M{x - 14},{y + 44} L{x - 14},{y - 40} Q{x},{y - 66} {x + 16},{y - 40} L{x + 16},{y + 34} Q{x},{y + 58} {x - 28},{y + 40} L{x - 28},{y - 24}', 'none', 8, '#8c93a3')), foil=('thin foil', lambda x, y: poly([(x - 60, y - 40), (x + 50, y - 50), (x + 62, y + 40), (x - 50, y + 48)], STEEL) + line([(x - 30, y - 20), (x + 20, y + 20)], 3, 'stroke="#ffffff"')), fball=('a small foil ball', lambda x, y: circ(x, y, 26, STEEL)),
    space=('some space', lambda x, y: g(kid(0, 0, .5, '#e8743b', True, ((-90, -10), (90, -10))), x, y - 30)), cards=('30 charge cards', lambda x, y: ''.join(g(rect(-38, -54, 76, 108, WHITE, 6), x - 20 + k * 14, y, 1, -14 + k * 12) for k in range(3)) + ball(x + 8, y, '+', 20)), ans=('5 answer cards', lambda x, y: ''.join(g(rect(-28, -40, 56, 80, '#fbe9b0', 5), x - 56 + k * 28, y, 1, (k - 2) * 7) for k in range(5))), score=('a score sheet', lambda x, y: rect(x - 50, y - 62, 100, 124, WHITE, 3) + ''.join(line([(x - 50, y - 30 + k * 30), (x + 50, y - 30 + k * 30)], 3) for k in range(3)) + line([(x, y - 62), (x, y + 62)], 3)),
    sq=('24 squares', lambda x, y: ''.join(rect(x - 78 + c * 26, y - 52 + r * 26, 26, 26, '#c9b0e8' if (r * 6 + c) % 3 == 2 and r * 6 + c < 21 else WHITE, 1) for r in range(4) for c in range(6))), storm=('16 storm cards', lambda x, y: ''.join(g(rect(-38, -54, 76, 108, '#8f97b5', 6), x - 14 + k * 10, y, 1, -8 + k * 8) for k in range(3)) + bolt(x - 2, y - 32, .4)), count=('a counter each', lambda x, y: circ(x - 36, y, 24, RED) + circ(x + 22, y - 16, 24, BLUE) + circ(x + 20, y + 34, 24, '#f6c744')), dice=('one dice', lambda x, y: rect(x - 38, y - 38, 76, 76, WHITE, 12) + ''.join(dot(x + a * 20, y + c * 20, 7) for a, c in ((-1, -1), (1, 1), (0, 0), (-1, 1), (1, -1)))))
def kit(key, title, *names):
    n = len(names); cols = 2 if n <= 2 else (3 if n in (3, 5, 6) else 4); rows = math.ceil(n / cols); b = ''
    for k, nm in enumerate(names):
        r, c = divmod(k, cols); inrow = min(cols, n - r * cols); x = 400 + (c - (inrow - 1) / 2) * (800 / cols - 4); y = (320 if rows == 1 else 195 + r * 250); lab, f = I[nm]; lab = 'a sweater' if nm == 'wool' and cols == 4 else lab
        b += f(x, y) + big(x, y + 112, lab, 27 if cols < 4 else 22)
    save(key, title, b)
kit('flow.a1', 'The Sticky Balloon: what you need', 'balloon', 'wool', 'mirror')
kit('flow.a2', 'The Plastic Tassel: what you need', 'bag', 'scissors', 'tape', 'wool')
kit('flow.a3', 'Pepper and salt: what you need', 'balloon', 'wool', 'salt', 'pepper', 'plate')
kit('flow.a4', 'Sparks in the Dark: what you need', 'sweater', 'shirt', 'balloon')
kit('flow.a5', 'The Rolling Can: what you need', 'balloon', 'wool', 'can', 'floor')
kit('flow.a6', 'Our Storm Safety Plan: what you need', 'paper', 'pens', 'phone')
kit('flow.a7', 'Be a Storm Cloud: what you need', 'paper', 'two', 'space')
kit('flow.e1', 'The Rubbing Test: what you need', 'balloons', 'bits', 'wool', 'towel', 'news', 'ruler')
kit('flow.e2', 'Bend the Water: what you need', 'comb', 'ruler2', 'spoon', 'wool', 'handt', 'tap')
kit('flow.p1', 'The Static Weather Diary: what you need', 'balloon', 'bits', 'wool', 'note', 'pencil', 'phone')
kit('flow.c1', 'The Can Race: what you need', 'can', 'balloons', 'wool', 'towel', 'tape', 'clock')
kit('flow.c2', 'Charge Detector: what you need', 'jar', 'card', 'clip', 'foil', 'fball', 'tape', 'balloon', 'wool')
kit('flow.g1', 'Plus or Minus: what you need', 'cards', 'ans', 'score')
kit('flow.g2', 'Storm Run: what you need', 'sq', 'storm', 'count', 'dice')

# ================= steps =================
save('setup.a1.2', 'Your hairs, very close', g(''.join(g(path('M0,330 Q0,120 0,0', 'none', 12, HAIR) + ball(0, -8, '+', 36), x, 170, 1, t) for x, t in ((180, -14), (400, 0), (620, 14))), 0, 20) + big(400, 130, 'too much plus on each hair', 30), 'What do two plus do to each other?')
fan = lambda x, y, sign, col: ''.join(path(f'M{x + i * 8},{y} Q{x + i * 14},{y + 130} {x + i * 46},{y + 250 - abs(i) * 16}', 'none', 11, INK) + path(f'M{x + i * 8},{y} Q{x + i * 14},{y + 130} {x + i * 46},{y + 250 - abs(i) * 16}', 'none', 6, col) + ball(x + i * 46, y + 252 - abs(i) * 16, sign, 15) for i in range(-3, 4))
save('setup.a2.2', 'The strips and the hairs', rect(60, 120, 280, 36, WOOD, 2) + fan(200, 156, '-', '#eef5fb') + big(200, 490, 'strips: all minus', 30, BLUE) + hairs(600, 320, 7, True, 24, 170) + face(600, 415, .85) + big(600, 555, 'hairs: all plus', 30, RED) + line([(400, 100), (400, 560)], 3))
R = random.Random(8)
save('setup.a3.0', 'Salt and pepper on a dark plate', circ(330, 320, 215, '#3a3f55') + ''.join(dot(round(330 + r * math.cos(a), 1), round(320 + r * math.sin(a), 1), 6, c) for r, a, c in [(170 * math.sqrt(R.random()), R.uniform(0, 6.28), '#ffffff' if k % 3 else '#c58a4a') for k in range(150)]) + dot(600, 270, 12, WHITE) + circ(600, 270, 12, WHITE) + big(690, 280, 'salt', 30) + circ(600, 340, 12, '#c58a4a') + big(700, 350, 'pepper', 30), 'spread out thinly')
save('setup.a3.2', 'The bee comes close', flower(200, 330, 1.25) + bee(590, 270, 1.35) + balls([(550, 200), (630, 200), (680, 262), (590, 340)], '+', 16) + ''.join(circ(200 + x, 330 + y, 7, '#ffd84a') for x, y in ((-30, -26), (4, -40), (34, -22), (-38, 8), (38, 12), (-8, 2), (16, 36), (-20, 34))) + q(400, 300, 100), 'yellow dots: pollen')
save('setup.a4.2', 'A small spark and a giant one', sweater(200, 330, 1.25) + snap(160, 250, .8) + snap(250, 340, .7) + big(200, 510, 'a sweater', 32, WHITE) + g(cloud(0, 0, .8, '#8f97b5'), 600, 210) + bolt(590, 325, 1) + big(600, 545, 'a storm cloud', 32, WHITE) + line([(400, 100), (400, 550)], 3, 'stroke="#ffffff"'), None, NIGHT)
save('setup.a5.1', 'What the balloon does to the can', rect(-10, 430, 820, 180, WOOD, 0) + g(can(0, 0, 2.1), 250, 335) + balls([(390, 270), (400, 310), (400, 355), (390, 400)], '+', 17) + balls([(104, 270), (98, 310), (98, 355), (104, 400)], '-', 17) + balloon(600, 310, 1.15) + balls([(522, 250), (516, 295), (518, 340), (530, 380)], '-', 17) + arrow(250, 200, 390, 200, 11) + big(250, 170, 'the can rolls', 30) + big(460, 480, '3 cm', 30) + line([(426, 440), (500, 440)], 5) + big(640, 130, 'rubbed side', 28) + arrow(600, 145, 540, 220, 5), 'The near side of the can is plus, so it is pulled')
b = cloud(400, 320, 1.22, '#9fb0cc') + ''.join(g(f'<path class="o" d="M0,-20 C12,-3 15,5 15,10 A15,15 0 0 1 -15,10 C-15,5 -12,-3 0,-20Z" fill="#4a90d9"/>', x, y) for x, y in ((300, 460), (370, 440), (440, 465), (510, 445), (400, 390))) + ''.join(crystal(x, y, .7) for x, y in ((350, 190), (430, 170), (500, 205), (400, 240))) + ''.join(graupel(x, y, .7) for x, y in ((280, 290), (330, 320), (540, 290))) + arrow(225, 440, 225, 230, 11) + arrow(585, 440, 585, 230, 11)
save('setup.a7.0', 'The wind carries the drops up', b + big(90, 470, 'water', 28) + big(90, 502, 'drops', 28) + big(95, 170, 'light ice', 27) + big(95, 202, 'crystals', 27) + big(715, 170, 'soft hail,', 27) + big(715, 202, 'heavier', 27), 'up there it is freezing cold')
save('setup.c1.2', 'One idea: two balloons', rect(-10, 430, 820, 180, WOOD, 0) + can(150, 388, .95) + arrow(250, 388, 300, 388, 8) + balloon(385, 360, .68) + big(260, 250, 'this one pulls', 29) + sweater(650, 340, .95) + g(balloon(0, 0, .6, '#f6c744'), 640, 320) + big(650, 210, 'rub this one', 29), 'Then they swap places')
save('setup.c2.1', 'Bring the rubbed balloon close', jar(300, 330) + balloon(470, 165, .95, PINK, -90) + big(640, 290, 'about 2 centimetres', 28) + arrow(560, 265, 350, 190, 4) + big(610, 420, 'What will the', 30) + big(610, 456, 'strips do?', 30), 'Do not touch the foil ball')
save('setup.c2.2', 'Why the strips move', jar(300, 330, 20) + balls([(290, 156), (310, 172)], '+', 12) + balls([(300 - 24, 400), (300 - 38, 438), (300 + 24, 400), (300 + 38, 438)], '-', 13) + arrow(330, 215, 330, 300, 7, BLUE) + balloon(470, 165, .95, PINK, -90) + balls([(398, 130), (390, 165), (398, 200)], '-', 14) + big(620, 300, 'electrons are', 28, BLUE) + big(620, 332, 'pushed down', 28, BLUE) + big(620, 430, 'minus and minus', 28) + big(620, 462, 'push apart', 28))
five = (('dry hair', sc(head, 1)), ('wool', sc(sweater, .7)), ('cotton', sc(towel, .85)), ('newspaper', sc(news, .7)), ('balloon', sc(balloon, .6)))
save('setup.e1.1', 'Which will work best?', ''.join(f(x, y) + big(x, y + 105, n, 29) for (n, f), (x, y) in zip(five, ((140, 190), (400, 190), (660, 190), (270, 430), (530, 420)))))
b = ''.join(line([(x, 90), (x, 540)], 3) for x in (267, 533)) + sweater(133, 340, .8) + g(balloon(0, 0, .62), 133, 300) + arrow(60, 200, 205, 200, 7) + big(133, 130, '1. Rub', 32) + big(133, 500, '10 times', 30) + plate(400, 455, .85) + heap(400, 445, 14) + balloon(400, 275, .85) + big(400, 130, '2. Hold', 32) + big(400, 530, '2 cm over the bits', 27) + big(667, 130, '3. Pat', 32) + balloon(650, 320, .85) + g(hand(0, 0, .6), 700, 320) + ''.join(g(f'<path class="o" d="M0,-20 C12,-3 15,5 15,10 A15,15 0 0 1 -15,10 C-15,5 -12,-3 0,-20Z" fill="#4a90d9"/>', x, y, .8) for x, y in ((700, 250), (740, 235), (755, 400))) + big(667, 500, 'with a damp hand', 28)
save('setup.e1.2', 'Twice for each thing', b, 'Count after “Hold”, before you “Pat”')
save('setup.e1.3', 'Now turn the balloon', balloon(400, 230, 1.3) + plate(400, 500, 1.15) + heap(400, 490) + path('M320,150 Q400,90 480,150', 'none', 12, BLUE) + big(640, 130, 'this side', 30, BLUE) + big(640, 166, 'was rubbed', 30, BLUE) + big(650, 340, 'this side', 30) + big(650, 376, "wasn't", 30) + q(190, 400, 90))
def chart(key, title, labels, foot, ylab):
    b = line([(130, 100), (130, 470), (760, 470)], 6) + ''.join(dashed([(130, 470 - k * 85), (760, 470 - k * 85)], '#a9adb7', 2) + big(100, 480 - k * 85, str(k * 5), 26) for k in range(5)) + ''.join(big(195 + k * 126, 512, n, 25) for k, n in enumerate(labels)) + ''.join(rect(160 + k * 126, 400, 70, 70, 'none', 2, 'stroke-dasharray="8 8"') for k in range(5))
    save(key, title, b + g(big(0, 0, ylab, 26), 45, 290, 1, -90), foot)
chart('setup.e1.4', 'One bar for each thing', ['hair', 'wool', 'cotton', 'paper', 'balloon'], 'Draw each bar as high as your own count', 'paper bits lifted')
water('setup.e2.0', 'A thin, smooth stream', comb(480, 340, 1.05) + hand(545, 340, .7) + big(620, 200, 'not rubbed', 30) + big(140, 400, 'as thin as a', 26) + big(140, 432, 'pencil lead', 26), None)
def near(key, title, thing, lab, extra=''): water(key, title, thing + line([(326, 470), (400, 470)], 5) + big(400, 510, '1 cm', 28) + big(640, 200, lab, 30) + q(200, 400, 90) + extra, None)
near('setup.e2.1', 'Rub the comb, hold it close', comb(446, 340, 1.05) + hand(512, 340, .7), 'rubbed 10 times')
b = ''
for x0, th, lab in ((0, lambda: ruler(250, 340, 1), 'ruler'), (400, lambda: spoon(252, 290, 1), 'steel spoon')):
    b += f'<g transform="translate({x0} 0)"><rect x="0" y="80" width="400" height="438" fill="#fff6e0"/>' + line([(2, 90), (2, 560)], 3) + g(tap(0, 0), 170, 150, .8) + stream(156, 185, 520, 0, 11) + th() + hand(290 if x0 == 0 else 275, 440, .5) + big(215, 560, lab, 30) + q(80, 400, 70) + '</g>'
save('setup.e2.2', 'Both rubbed 10 times on the same wool', rect(-10, 520, 820, 4, '#a9adb7', 0) + b)
water('setup.e2.3', 'Let the comb touch the water', g(comb(0, 0, 1.05), 356, 340) + stream(312, 190, 300) + hand(420, 340, .7) + big(620, 200, 'for a moment', 30) + big(620, 470, 'then hold it near', 27) + big(620, 502, 'the stream again', 27), None)
rw = ['Thing', 'comb, not rubbed', 'rubbed comb', 'rubbed ruler', 'rubbed spoon']
save('setup.e2.4', 'Write down what you saw', ''.join(rect(60, 100 + k * 84, 340, 84, '#fbe9b0' if not k else CARD, 0) + rect(400, 100 + k * 84, 340, 84, '#fbe9b0' if not k else CARD, 0) + big(230, 152 + k * 84, t, 30) for k, t in enumerate(rw)) + big(570, 152, 'Did it bend?', 30), 'a lot, a little, or not at all')
ANS = ('+ and \u2212: attract', '+ and +: repel', '\u2212 and \u2212: repel', '+ or \u2212 with neutral:', 'neutral and neutral:')
b = ''.join(rect(x - 125, y - 52, 250, 104, '#fbe9b0', 10) + (big(x, y + 9, t, 26) if k < 3 else big(x, y - 6, t, 22) + big(x, y + 28, 'attract, a little' if k == 3 else 'nothing', 24)) for k, (t, (x, y)) in enumerate(zip(ANS, ((140, 170), (400, 170), (660, 170), (180, 470), (620, 470)))))
save('setup.g1.0', 'Ready to play', b + ''.join(rect(350 + k * 5, 265 - k * 4, 90, 130, '#5b7fc0', 8) for k in range(4)) + big(560, 340, '30 cards,', 27) + big(560, 372, 'face down', 27), None)
b = ''
for n in range(24):
    r, c = divmod(n, 6); x, y = 62 + (c if r % 2 == 0 else 5 - c) * 114, 425 - r * 110; cx, cy = x + 57, y + 62
    b += rect(x, y, 112, 108, '#dcd6ee' if n + 1 in (3, 6, 9, 12, 15, 18, 21) else '#fffdf5', 4) + big(x + 20, y + 28, str(n + 1), 22)
    if n + 1 in (3, 6, 9, 12, 15, 18, 21): b += cloud(cx, cy - 8, .16) + bolt(cx - 2, cy + 8, .2)
    elif n + 1 in (7, 13): b += el(cx, cy, 42, 22, '#7fc1ea') + big(cx, cy + 42, 'pond' if n == 6 else 'tank', 21)
    elif n + 1 in (4, 8): b += tree(cx, cy - 2, .36) if n == 3 else tree(cx - 24, cy, .28) + tree(cx + 24, cy, .28)
    elif n == 23: b += house(cx, cy + 12, .34)
    elif n == 0: b += ''.join(path(f'M{cx - 30 + k * 20},{cy + 4} q-3,-20 6,-36', 'none', 5, GREEN) for k in range(4)) + ''.join(circ(cx - 28 + k * 28, cy + 24, 12, f) for k, f in enumerate(('#d23c2a', '#2f6fb5', '#f2b632')))
save('setup.g2.0', 'Follow the numbers, to and fro', b, 'Start on 1, the paddy field. Home is 24.')
save('setup.g1.3', 'The storm cloud cards', storm(300, 1.2) + big(110, 200, 'top: plus', 30, '#ffb3a8') + big(660, 530, 'bottom: minus', 30, '#a9cdf5'), None, NIGHT)
carshot('setup.g2.2', 'Lightning strikes a closed car', 'yellow arrows: the way of the charge')
b = ''.join(rect(x - 185, y - 110, 370, 220, CARD, 10) + big(x - 150, y - 72, str(k + 1), 32, RED) for k, (x, y) in enumerate(((205, 205), (595, 205), (205, 445), (595, 445))))
b += sweater(190, 215, .6) + balloon(190, 190, .45) + big(315, 210, '10 rubs', 25) + plate(560, 275, .7) + heap(560, 268, 12, .8) + balloon(560, 180, .52) + big(695, 210, '2 cm', 27) + balloon(190, 430, .7) + bits([(155, 470), (185, 488), (215, 484), (232, 460), (170, 440)], 1.1) + big(315, 450, 'count', 28) + I['note'][1](570, 445) + I['pencil'][1](660, 445) + big(700, 530, 'write', 27)
save('setup.p1.1', 'The same test every day', b)
# ================= flashcards, story, the rest =================
save('term.1', None, path('M60,560 Q130,330 80,60', 'none', 26, HAIR) + circ(100, 290, 20, 'none') + line([(118, 278), (330, 150)], 3) + line([(118, 302), (330, 470)], 3) + lattice(500, 300, 225), 'atoms in a hair')
save('term.2', None, atom(400, 280, 6, 225, br=24), 'blue: electrons, in the outer part')
save('term.3', None, atom(400, 280, 6, 225, br=24) + f'<circle cx="400" cy="280" r="66" fill="none" stroke="{RED}" stroke-width="7"/>', 'red: protons, in the centre')
save('term.4', None, chb(400, 260, 2.1, P5, M5, 27), '5 plus and 5 minus: neutral')
save('term.7', None, ball(290, 270, '+', 75) + ball(510, 270, '+', 75) + arrow(195, 270, 80, 270, 14) + arrow(605, 270, 720, 270, 14), 'repel: they push apart')
save('term.13', None, g(cloud(0, 0, .8, '#8f97b5'), 400, 150) + bolt(385, 270, 1.3) + ''.join(path(f'M{400 + d * (110 + k * 60)},{300 - k * 14} Q{400 + d * (150 + k * 66)},{380} {400 + d * (110 + k * 60)},{460 + k * 14}', 'none', 8, '#a9cdf5') for d in (-1, 1) for k in range(3)), 'curved lines: the sound', NIGHT)
save('story.3', None, kid(150, 250, 1.05, '#e8743b', True, ((60, 40), (116, 40))) + line([(118, 200), (90, 290)], 16, f'stroke="{HAIR}"') + g(kid(0, 0, 1, WOOL, False, ((-70, 120), (70, 120))) + path('M-46,-64 Q-54,-100 -30,-104 M46,-64 Q54,-100 30,-104', 'none', 12, '#e6e6ea') + circ(-17, -56, 15, 'none') + circ(17, -56, 15, 'none'), 620, 250, 1.1) + rect(-10, 430, 820, 180, '#c79a62', 0) + plate(330, 490, 1.1) + heap(330, 480, 9) + balloon(330, 285, .95) + bits([(300, 365), (325, 376), (352, 372), (375, 352), (285, 345), (340, 352), (362, 335), (310, 340), (330, 325), (378, 322), (292, 320)], 1.2))
save('roots.0', None, rect(-10, 470, 820, 76, SKIN, 30) + ''.join(path(f'M{180 + k * 36},472 Q{184 + k * 36},440 {400 + (k - 6) * 27},{404 + abs(k - 6) * 6}', 'none', 4, HAIR) for k in range(13)) + balloon(400, 220, 1.35) + balls([(340, 320), (380, 336), (420, 336), (460, 320)], '-', 17) + big(660, 300, 'The hairs', 32) + big(660, 338, 'of the arm lift', 30), None)
save('spot.0', None, kid(360, 370, 1.5, '#e8743b', False, ((-60, 90), (110, -60))) + g(path('M-47,-50 Q-60,-116 0,-116 Q60,-116 47,-50 Q20,-92 -47,-50Z', HAIR) + path('M-40,-90 Q-70,-20 -62,50 L-44,50 Q-50,-20 -30,-70Z', HAIR), 360, 370, 1.5) + ''.join(path(f'M{410 + k * 6},{215 + k * 12} Q{450 + k * 4},{185 + k * 20} {506},{172 + k * 26}', 'none', 4, HAIR) for k in range(5)) + comb(556, 225, .8))
b = rect(-10, 500, 820, 110, GREEN, 0) + rect(270, 180, 260, 340, '#f1d9b0', 2) + ''.join(rect(300 + c * 72, 210 + r * 72, 44, 44, '#bfe3f5', 2) for r in range(4) for c in range(3)) + line([(330, 180), (330, 70)], 9, 'stroke="#8c93a3"') + line([(330, 176), (540, 176), (540, 560)], 9, 'stroke="#8c93a3"') + big(200, 100, 'metal rod', 30) + big(660, 330, 'metal strip', 30) + big(660, 364, 'to the ground', 30)
save('spot.5', None, b)
