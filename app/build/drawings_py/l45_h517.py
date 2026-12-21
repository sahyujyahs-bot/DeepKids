"""Code-drawn diagrams and set-up flat-lays for Science L4 units (gravity, habitats, health, how-we-know, enzymes).
python3 app/build/drawings_py/l45_h517.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, sc

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#ffffff'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

# ---- small objects, each drawn around (0,0), about 110 px across ----
def o_notebook():
    b = rect(-40, -50, 80, 100, '#5aa0d8') + rect(-30, -40, 66, 80, WHITE, 4)
    for y in (-22, -6, 10, 26): b += thin(-20, y, 26, y, '#9aa', 2)
    return b + ''.join(circ(-40, y, 4, STEEL) for y in (-35, -10, 15, 40))
def o_pencil():
    return g(rect(-50, -9, 80, 18, YEL, 2) + poly([(30, -9), (52, 0), (30, 9)], '#f3d9a8') + poly([(46, -3), (52, 0), (46, 3)], INK) + rect(-58, -9, 10, 18, PINK, 2), 0, 0, 1, -30)
def o_pencils():
    cols = [RED, BLUE, GREEN, ORG]
    return ''.join(g(rect(-45, -7, 70, 14, c, 2) + poly([(25, -7), (42, 0), (25, 7)], '#f3d9a8'), 0, -32 + i * 22, 1, -12 + i * 4) for i, c in enumerate(cols))
def o_ruler(L=100):
    b = rect(-L / 2, -16, L, 32, '#f3d98a', 3)
    for i in range(0, int(L) - 10, 10): b += thin(-L / 2 + 8 + i, -16, -L / 2 + 8 + i, -6 if i % 20 else 0, INK, 2)
    return b
def o_clock():
    b = rect(-8, -56, 16, 10, STEEL, 2) + circ(0, 0, 44, WHITE)
    for k in range(12):
        a = math.radians(30 * k); b += thin(34 * math.sin(a), -34 * math.cos(a), 39 * math.sin(a), -39 * math.cos(a), INK, 3)
    return b + thin(0, 0, 0, -26, INK, 4) + thin(0, 0, 18, 8, INK, 4) + dot(0, 0, 4)
def o_coin(r=28):
    return circ(0, 0, r, '#e7b23a') + circ(0, 0, r * .7, '#f3cd6a') + thin(-r * .25, 0, r * .25, 0, INK, 3)
def o_bowl(f=STEEL, water=None):
    b = path('M-52,-10 L52,-10 Q48,38 0,40 Q-48,38 -52,-10 Z', f) + el(0, -10, 52, 10, '#e4e8ee')
    if water: b += el(0, -9, 44, 7, water)
    return b
def o_thermo():
    return rect(-8, -52, 16, 82, WHITE, 8) + rect(-3, -20, 6, 50, RED, 3) + circ(0, 36, 14, RED) + ''.join(thin(8, y, 16, y, INK, 2) for y in (-40, -28, -16, -4))
def o_paper(c=WHITE, grid=False, n=1):
    b = ''.join(rect(-38 + i * 7, -48 - i * 5, 76, 96, c, 3) for i in range(n - 1, -1, -1)) if n > 1 else rect(-38, -48, 76, 96, c, 3)
    if grid:
        for k in range(-30, 31, 12): b += thin(k, -42, k, 42, '#7fb3d9', 1.5) + thin(-32, k * 1.3, 32, k * 1.3, '#7fb3d9', 1.5)
    return b
def o_cup(f=WHITE, w=None):
    b = path('M-26,-30 L26,-30 L18,32 L-18,32 Z', f)
    if w: b += path('M-23,-12 L23,-12 L18,32 L-18,32 Z', w, 2, '#4a7fb0')
    return b
def o_jug():
    return path('M-30,-40 L30,-40 L38,38 L-38,38 Z', '#f4d36b') + path('M30,-26 Q62,-24 56,6 Q52,22 34,20', 'none', 7) + el(0, -40, 30, 6, '#fbe9a8')
def o_banana():
    return path('M-52,-10 Q-30,40 40,28 Q56,24 52,10 Q40,22 -12,14 Q-38,6 -46,-22 Z', '#f6d447') + circ(-48, -18, 5, BROWN)
def o_foil():
    return poly([(-34, -28), (30, -34), (38, 26), (-28, 32)], '#d9dde3') + thin(-14, -10, 18, -14, '#aab', 2) + thin(-12, 8, 20, 12, '#aab', 2)
def o_tray():
    return path('M-60,-14 L60,-14 L50,30 L-50,30 Z', '#9aa7b5') + rect(-48, -8, 96, 8, '#cfd6de', 3)
def o_tag():
    return poly([(-26, -16), (22, -16), (34, 0), (22, 16), (-26, 16)], '#f6e6b0') + circ(-16, 0, 4, WHITE)
def o_scissors():
    b = thin(-30, 24, 40, -34, INK, 13) + thin(-30, -24, 40, 34, INK, 13) + thin(-30, 24, 40, -34, STEEL, 7) + thin(-30, -24, 40, 34, STEEL, 7)
    return b + ''.join(f'<circle cx="-40" cy="{y}" r="14" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="-40" cy="{y}" r="14" fill="none" stroke="{RED}" stroke-width="6"/>' for y in (-28, 28))
def o_tape():
    return circ(0, 0, 34, YEL) + circ(0, 0, 14, '#fff6e0')
def o_tapemeasure():
    return circ(0, 0, 36, '#f3d98a') + circ(0, 0, 14, '#fff6e0') + path('M30,20 Q60,30 82,22', 'none', 8, YEL) + rect(80, 14, 14, 16, ORG, 2)
def o_spoon():
    return thin(-8, 8, -44, -36, STEEL, 9) + el(10, 20, 24, 15, STEEL, -35)
def o_katori():
    return path('M-40,-14 L40,-14 Q38,28 0,30 Q-38,28 -40,-14 Z', STEEL) + el(0, -14, 40, 8, '#e4e8ee')
def o_lemon():
    return el(0, 0, 38, 28, '#f7e04a', -10) + poly([(36, -8), (46, -2), (36, 4)], '#f7e04a')
def o_soap():
    return rect(-38, -22, 76, 44, PINK, 14) + el(-14, -8, 10, 5, WHITE, -20)
def o_mug():
    return rect(-30, -30, 56, 62, SKY, 8) + path('M26,-14 Q50,-12 46,8 Q42,20 24,18', 'none', 7)
def o_plate():
    return circ(0, 0, 50, STEEL) + circ(0, 0, 34, '#e4e8ee')
def o_tumbler():
    return path('M-24,-34 L24,-34 L18,34 L-18,34 Z', STEEL) + el(0, -34, 24, 6, '#e4e8ee')
def o_turmeric():
    return path('M-34,16 Q-20,-30 0,-34 Q20,-30 34,16 Z', '#e8a512') + el(0, 16, 34, 6, '#f2c24a')
def o_tin():
    return rect(-44, -20, 88, 52, STEEL, 6) + el(0, -20, 44, 9, '#e4e8ee')
def o_book(c='#4aa36a'):
    return rect(-44, -30, 88, 60, c, 5) + rect(-38, -24, 76, 48, '#f6edd0', 3) + thin(0, -24, 0, 24, INK, 2)
def o_cards(n=8):
    return ''.join(rect(-40 + (i % 4) * 22, -30 + (i // 4) * 40, 36, 32, WHITE, 3) for i in range(n))
def o_slip(t, c=WHITE):
    return rect(-70, -17, 140, 34, c, 3) + T(0, 7, t, 's')
def o_clip():
    return path('M-14,26 L-14,-22 Q-14,-34 0,-34 Q14,-34 14,-22 L14,14 Q14,22 4,22 Q-6,22 -6,14 L-6,-14', 'none', 8, INK) + path('M-14,26 L-14,-22 Q-14,-34 0,-34 Q14,-34 14,-22 L14,14 Q14,22 4,22 Q-6,22 -6,14 L-6,-14', 'none', 3.5, '#e4e8ee')
def o_bottle(c='#8fc7e8'):
    return rect(-22, -22, 44, 66, c, 10) + rect(-9, -42, 18, 22, c, 3) + rect(-11, -50, 22, 10, RED, 3)
def o_drop():
    return path('M0,-34 Q30,6 22,22 Q10,38 0,38 Q-10,38 -22,22 Q-30,6 0,-34 Z', '#bfe3f5')
def o_grain():
    return poly([(-9, -3), (-2, -9), (8, -5), (9, 4), (0, 9), (-8, 6)], WHITE)
def o_cloth():
    return poly([(-44, -26), (40, -34), (48, 22), (-36, 34)], '#d98a9b') + thin(-20, -8, 20, -12, '#fff', 2)
def o_towel():
    return rect(-48, -28, 96, 56, '#f4a6b8', 6) + ''.join(thin(-48, y, 48, y, WHITE, 3) for y in (-14, 14))
def o_map():
    return rect(-48, -46, 96, 92, WHITE, 3) + path('M-10,-30 L12,-26 L26,-8 L12,6 L4,34 L-6,10 L-26,-4 L-20,-20 Z', '#fbe9a8', 3)
def o_packet(c=ORG):
    return rect(-28, -36, 56, 72, c, 5) + el(0, -8, 14, 14, WHITE)
def o_window():
    return rect(-44, -50, 88, 100, SKY, 4) + thin(0, -50, 0, 50, INK, 4) + thin(-44, 0, 44, 0, INK, 4)
def o_chair():
    return rect(-22, -50, 44, 44, '#c88a50', 4) + rect(-30, -6, 60, 14, '#c88a50', 3) + thin(-24, 8, -24, 44, INK, 5) + thin(24, 8, 24, 44, INK, 5)
def o_weight_label(t): return rect(-44, -14, 88, 28, '#f6e6b0', 3) + T(0, 6, t, 's')
def o_binder(): return rect(-40, -34, 80, 68, '#8f8f98', 5) + rect(-24, -20, 48, 22, WHITE, 3)

def flatlay(uid, key, items):
    """items: list of (svg, label); neat centred grid, labels beneath, no title."""
    n = len(items); cols = n if n <= 3 else 2 if n == 4 else 3 if n <= 6 else 4; rows = math.ceil(n / cols)
    cw, ch = 752 / cols, 540 / rows
    body = rect(24, 24, 752, 552, '#efd9a8', 24)
    k = min(1.5, (ch - 60) / 120, cw / 150)
    for i, (svg, lab) in enumerate(items):
        r, c = divmod(i, cols); inrow = min(cols, n - r * cols)
        cx = 400 + (c - (inrow - 1) / 2) * cw; cy = 36 + r * ch + ch / 2 - 14
        body += sc(svg, cx, cy, k) + T(cx, cy + 62 * k + 28, lab, 's')
    put(uid, key, body)

# ================= flat-lays =================
flatlay('sci.habitats.city-nature.L4', 'flow.p1', [(o_notebook(), 'notebook'), (o_pencil(), 'pencil'), (o_clock(), 'clock'), (o_book(), 'bird book'), (o_window(), 'window')])
flatlay('sci.health.how-diseases-spread.L4', 'flow.p1', [(o_paper(), 'paper'), (o_pencil(), 'pencil'), (o_clock(), 'clock'), (o_ruler(), 'ruler')])
flatlay('sci.health.how-diseases-spread.L4', 'flow.e2', [(o_turmeric(), 'turmeric'), (o_tumbler(), 'steel tumbler'), (o_soap(), 'soap'), (o_mug(), 'clean water'), (o_paper(n=4), '4 sheets'), (o_clock(), 'timer')])
flatlay('sci.health.sleep.L4', 'flow.a1', [(o_cards(8), '8 cards'), (o_pencil(), 'pencil'), (o_paper(n=3), '3 sheets')])
flatlay('sci.health.sleep.L4', 'flow.a2', [(o_tin(), 'tin'), (o_clock(), 'seconds clock')])
flatlay('sci.health.medicines-and-poisons.L4', 'flow.ch1', [(o_bottle(), 'clean bottle'), (o_paper(), 'paper and card'), (o_pencils(), 'pens'), (o_tape(), 'tape'), (o_cloth(), 'rough cloth'), (o_scissors(), 'scissors')])
flatlay('sci.how-we-know.asking-questions.L4', 'flow.e2', [(o_tapemeasure(), 'tape, 2 m'), (o_book(), 'flat book'), (o_pencil(), 'pencil'), (o_notebook(), 'notebook')])
flatlay('sci.how-we-know.fair-tests.L4', 'flow.e1', [(''.join(rect(-50, -8 + i * 18 - 18, 100, 12, WHITE, 2) for i in range(3)), '3 paper strips'), (o_ruler(), 'ruler'), (o_clock(), 'stopwatch'), (o_tag(), 'sticky note'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.fair-tests.L4', 'flow.a1', [(o_ruler(), 'ruler'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.fair-tests.L4', 'flow.a3', [(o_coin(40), 'coin'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.fair-tests.L4', 'flow.c1', [(o_paper(), 'paper'), (o_clip(), 'paper clips'), (o_clock(), 'stopwatch'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.measuring-things.L4', 'flow.a2', [(o_ruler(), 'ruler'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.measuring-things.L4', 'flow.a7', [(o_bowl(STEEL, '#9fd2f0'), 'cold water'), (o_bowl(STEEL, '#cfe9f6'), 'room water'), (o_bowl(STEEL, '#e9d4a0'), 'warm water'), (o_thermo(), 'thermometer'), (o_towel(), 'towel')])
flatlay('sci.how-we-know.questioning-evidence.L4', 'flow.e1', [(o_coin(40), 'coin'), (o_plate(), 'steel plate'), (o_notebook(), 'notebook'), (o_pencil(), 'pencil'), (o_ruler(), 'ruler')])
flatlay('sci.how-we-know.questioning-evidence.L4', 'flow.a2', [(o_jug(), 'jug'), (o_cup() + g(o_cup(), 22, 10, .9), '16 cups'), (o_coin(), 'coin'), (o_slip('POSH SHOP') , 'slip'), (o_slip('HOME-MADE'), 'slip'), (o_notebook(), 'notebook')])
flatlay('sci.how-we-know.questioning-evidence.L4', 'flow.a3', [(o_paper(grid=True), 'squared paper'), (o_ruler(), 'ruler'), (o_pencil(), 'pencil'), (o_pencils(), 'coloured pencils')])
flatlay('sci.how-we-know.questioning-evidence.L4', 'flow.p1', [(o_banana() + g(o_banana(), 6, 18, .9), 'bananas'), (o_foil(), 'foil squares'), (o_coin(), 'coin'), (o_tag(), 'paper tags'), (o_tray(), 'tray'), (o_notebook(), 'notebook')])
flatlay('sci.how-we-know.questioning-evidence.L4', 'flow.c1', [(o_paper(), 'results table'), (o_paper(n=2), 'paper'), (o_ruler(), 'ruler'), (o_pencil(), 'pencil'), (o_pencils(), 'coloured pencils')])
flatlay('sci.how-we-know.safe-practical-work.L4', 'flow.e2', [(o_ruler(110), '30 cm ruler'), (o_paper(), 'paper')])
flatlay('sci.how-we-know.safe-practical-work.L4', 'flow.a1', [(o_bowl(STEEL, '#9fd2f0'), 'cold'), (o_bowl(STEEL, '#cfe9f6'), 'middle'), (o_bowl(STEEL, '#e9d4a0'), 'warm'), (o_thermo(), 'thermometer'), (o_tray(), 'tray'), (o_towel(), 'towel')])
flatlay('sci.how-we-know.science-and-right-wrong.L4', 'flow.e1', [(o_paper(n=2), 'two sheets'), (o_pencil(), 'pencil'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.science-and-right-wrong.L4', 'flow.a2', [(o_chair(), 'chair'), (o_chair(), 'chair'), (o_chair(), 'empty chair'), (o_slip('NAME'), 'label'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.science-and-right-wrong.L4', 'flow.a3', [(o_clock(), 'timer'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
flatlay('sci.how-we-know.stories-of-discovery.L4', 'flow.a4', [(o_paper(n=2), '2 sheets'), (o_pencil(), 'pencil'), (o_pencil(), 'pencil'), (o_ruler(), 'ruler')])
flatlay('sci.how-we-know.stories-of-discovery.L4', 'flow.c1', [(o_drop(), 'water-drop lens'), (o_grain(), 'grain of salt'), (o_paper(), 'plain paper'), (o_pencil(), 'pencil')])
flatlay('sci.life-chemistry.enzymes.L4', 'flow.e1', [(o_katori(), 'katori'), (o_katori(), 'katori'), (o_spoon(), 'spoon'), (o_lemon(), 'lemon'), (o_clock(), 'timer'), (o_paper() , 'paper'), (o_pencil(), 'pencil')])


# ================= diagrams =================
def bg(c, y0=0, h=600): return f'<rect x="0" y="{y0}" width="800" height="{h}" fill="{c}"/>'
# plumb line against a brick wall
bricks = ''
for r in range(8):
    for c in range(6):
        x = 200 + c * 100 - (50 if r % 2 else 0)
        if x < 190 or x > 500: continue
        bricks += f'<rect x="{x}" y="{70 + r * 50}" width="100" height="50" fill="#d9775a" stroke="{INK}" stroke-width="3"/>'
put('sci.gravity.orbits.L4', 'term.5', bricks + thin(250, 70, 250, 400, INK, 0) .replace('stroke-width="0"', 'stroke-width="0"')
    + rect(100, 52, 110, 18, BROWN, 3) + thin(150, 70, 150, 360, INK, 4) + poly([(150, 360), (128, 396), (172, 396)], STEEL).replace('<polygon', '<polygon') + el(150, 405, 22, 10, STEEL).replace('', '')
    + arrow(630, 180, 630, 330) + T(630, 365, 'down', 't') + T(150, 470, 'plumb line', 't') + T(150, 500, 'hangs straight down', 's'))
# blind test bags
bag = lambda n: rect(-45, -50, 90, 110, '#c9a06a', 5) + rect(-30, -30, 60, 34, '#fff6e0', 3) + T(0, -6, n, 't') + path('M-45,-50 L-30,-62 L-15,-50 L0,-62 L15,-50 L30,-62 L45,-50', 'none', 4)
put('sci.how-we-know.fair-tests.L4', 'term.20', ''.join(g(bag(n), 160 + i * 190, 250, 1.4) for i, n in enumerate('123'))
    + rect(100, 400, 600, 24, BROWN, 3) + g(o_clock(), 220, 500, .7) + g(o_notebook(), 400, 500, .6) + T(580, 515, 'blind test', 't'))
# grain of sand vs tiny dots
import random; random.seed(5)
dots = ''.join(dot(480 + random.uniform(-130, 130) * (1 - (i % 7) / 12), 280 + random.uniform(-130, 130), random.choice((2, 3, 4)), '#7a6a52') for i in range(70))
put('sci.gravity.orbits.L4', 'term.30', poly([(110, 250), (170, 195), (250, 205), (290, 275), (250, 340), (160, 350)], '#e8c98a') + T(200, 420, 'sand grain', 's') + arrow(310, 275, 360, 275)
    + dots + T(480, 470, 'much smaller', 't'))
# tick and Umwelt
put('sci.habitats.habitats.L4', 'term.43', thin(100, 360, 700, 330, GREEN, 26) + path('M600,330 Q660,250 760,240 Q700,300 640,340 Z', '#5fae4a')
    + g(el(0, 0, 26, 20, '#6b4a3a') + el(-30, 0, 12, 10, '#3b2a22') + ''.join(thin(-6 + k * 10, 8, -22 + k * 16, 40, INK, 4) + thin(-6 + k * 10, -8, -22 + k * 16, -40, INK, 4) for k in range(3)), 380, 330, 1.6)
    + curve('M300,480 Q300,430 340,400') + T(300, 530, 'warmth', 's') + curve('M120,230 Q200,200 300,260') + T(120, 210, 'smell', 's') + curve('M480,200 Q440,240 420,290') + T(520, 190, 'touch', 's')
    + T(400, 80, 'Umwelt', 't') + T(400, 115, "what the tick can sense", 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
