"""Code-drawn diagrams for Science L5 units (conservation, pollution, evolution, food, forces, frontiers).
python3 app/build/drawings_py/l45_h312.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import (ground, rect, path, thin, dashed, T, title, sc, wl, sine, pol, arc, drop, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def tri(x, y, s, f): return poly([(x, y - s), (x - s * .9, y + s * .6), (x + s * .9, y + s * .6)], f)
def table(y): return rect(-10, y, 820, 620 - y, '#d9b98a', 0)
def box(x, y, w, h, s, f='#fff'): return rect(x, y, w, h, f, 10) + T(x + w / 2, y + h / 2 + 7, s, 's')

# ---------------- pollution ----------------
U = 'sci.environment.pollution.L5'
put(U, 'term.7', title('Inside the nose: a sticky layer') + path('M80,330 Q100,160 330,150 Q520,140 660,230 L700,330 L700,420 Q500,380 330,420 Q180,440 80,330Z', '#f4b6c6')
    + path('M130,320 Q150,200 330,195 Q500,190 630,260 L650,320 Q500,300 330,330 Q220,360 130,320Z', '#fde9ee', 3)
    + path('M130,320 Q220,360 330,330 Q500,300 650,320', 'none', 14, '#9bd36b')
    + ''.join(dot(x, y, 5, '#6b4a3a') for x, y in ((250, 322), (330, 322), (420, 318), (520, 312), (590, 316)))
    + arrow(330, 520, 330, 345) + T(330, 555, 'sticky mucus catches dust', 's') + T(150, 120, 'air in', 's') + arrow(110, 130, 190, 200)
    + T(560, 120, 'tiny hairs sweep it out', 's') + arrow(560, 135, 520, 300))

# ---------------- closest cousins ----------------
U = 'sci.evolution.closest-cousins.L5'
put(U, 'term.3', title('A family tree with a fork') + path('M400,540 L400,330', 'none', 18, BROWN) + path('M400,330 Q380,250 250,160', 'none', 14, BROWN) + path('M400,330 Q420,250 550,160', 'none', 14, BROWN)
    + circ(250, 150, 34, '#cfe9a8') + circ(550, 150, 34, '#cfe9a8') + T(250, 100, 'human', 't') + T(550, 100, 'chimpanzee', 't') + circ(400, 330, 30, '#fff') + T(400, 345, '?', 't')
    + T(560, 335, 'a shared ancestor', 's', 'start') + arrow(555, 325, 435, 328) + T(400, 580, 'two branches from one fork', 's'))

# ---------------- family tree of life ----------------
U = 'sci.evolution.family-tree-of-life.L5'
rows = ''.join(rect(110, 100 + i * 78, 580, 62, '#fff', 6) + wl([(135 + k * 8, 131 + i * 78 + (6 if k % 2 else -6)) for k in range(26)], '#6b6b80', 3) + T(655, 142 + i * 78, str(n), 't', 'end')
    for i, n in enumerate((15, 16, 17, 17, 19)))
put(U, 'story.3', title('Notebook margin: numbers beside recipes') + rect(60, 70, 680, 450, '#fffdf3', 10) + thin(100, 70, 100, 520, '#e8593b', 3) + rows + T(400, 570, 'a list of numbers in the margin', 's'))

# ---------------- inheritance ----------------
U = 'sci.evolution.inheritance.L5'
def hexcell(cx, cy, r, f='#f6d47a'): return poly([(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], f)
def comb_bg(): return ''.join(hexcell(70 + 52 * c + (26 if r % 2 else 0), 120 + 45 * r, 29) for r in range(9) for c in range(14))
put(U, 'story.4', rect(0, 0, 800, 600, '#e9b64a', 0) + comb_bg()
    + ''.join(path(f'M{x},90 Q{x-42},230 {x-22},370 Q{x},430 {x+22},370 Q{x+42},230 {x},90Z', '#d7a35a') + path(f'M{x-8},360 Q{x},380 {x+8},360', 'none', 3) for x in (210, 400, 590))
    + T(400, 52, 'Three long queen cells', 't') + T(400, 560, 'shaped like groundnut shells, among flat cells', 's'))
put(U, 'story.7', rect(40, 60, 720, 480, '#e9b64a', 14) + ''.join(hexcell(105 + 52 * c + (26 if r % 2 else 0), 140 + 45 * r, 29, '#f6d47a') + el(105 + 52 * c + (26 if r % 2 else 0), 140 + 45 * r + 14, 4, 11, '#fff') for r in range(8) for c in range(12))
    + T(400, 40, 'Each cell holds one tiny white egg', 't') + T(400, 580, 'seen with the frame tilted to the light', 's'))

# ---------------- food: balanced diet ----------------
U = 'sci.food.balanced-diet.L5'
put(U, 'term.6', title('One grain of salt, drawn very large') + el(400, 520, 220, 60, '#f4b6c6') + poly([(300, 380), (420, 360), (500, 400), (480, 480), (360, 500), (290, 450)], '#fff')
    + poly([(300, 380), (360, 400), (420, 360)], '#e8f0f5') + poly([(360, 400), (360, 500), (290, 450), (300, 380)], '#e3eaf0') + T(400, 575, 'a fingertip', 's') + arrow(560, 200, 450, 380) + T(580, 180, 'salt crystal', 's'))
put(U, 'term.12', title('Orange and green foods help the eye') + ''.join(g(path('M0,-30 L-22,-30 Q-28,60 0,150 Q28,60 22,-30Z', ORG) + path('M-6,-30 Q-30,-70 -22,-60 M0,-30 L0,-72 M6,-30 Q30,-70 22,-60', 'none', 5, GREEN), 130, 230)
    for _ in [0]) + g(path('M-70,0 A70,70 0 0 0 70,0Z', ORG) + path('M-58,0 A58,58 0 0 0 58,0Z', '#ffb35c', 3) + ''.join(dot(x, 22, 4) for x in (-20, 0, 20)), 330, 250)
    + ''.join(el(520 + dx, 250 + dy, 20, 38, GREEN, a) for dx, dy, a in ((-30, -10, -30), (0, -30, 0), (30, -10, 30), (-12, 20, -15), (14, 22, 15))) + thin(520, 270, 520, 330, '#5a9a3a', 6)
    + T(130, 440, 'carrot', 's') + T(330, 440, 'papaya', 's') + T(520, 440, 'drumstick leaves', 's')
    + arrow(160, 455, 600, 520) + arrow(330, 455, 610, 530) + arrow(540, 455, 640, 505) + el(660, 540, 70, 36, '#fff') + circ(660, 540, 22, '#7a5230') + dot(660, 540, 10) + T(660, 592, 'eye', 's'))
# ---- food safety
U = 'sci.food.food-safety.L5'
put(U, 'term.5', title('Mould threads in bread') + path('M120,260 Q120,140 400,130 Q680,140 680,260 L680,470 L120,470Z', '#f3d9a4') + path('M150,260 Q150,170 400,160 Q650,170 650,260Z', '#c58a4e', 3)
    + ''.join(dot(x, 222, 14, '#7aa05a') + dot(x + 18, 214, 9, '#9bc07a') for x in (330, 400, 470)) + ''.join(wl([(x, 240), (x + dx, 300), (x - dx / 2, 360 + y), (x + dx, 420 + y)], '#8ba87a', 3) for x, dx, y in ((340, 14, 0), (400, -16, 10), (460, 12, 0), (370, -10, 20), (430, 14, 20)))
    + T(400, 90, 'fuzzy spot on top', 's') + T(400, 520, 'thin threads reach deep inside', 's') + T(400, 570, 'a slice cut open', 's'))
put(U, 'term.8', title('Mould on a groundnut') + path('M130,230 Q130,140 260,140 L540,140 Q670,140 670,230 Q670,300 600,330 Q540,360 400,360 Q260,360 200,330 Q130,300 130,230Z', '#d8b88a')
    + path('M130,420 Q130,360 260,360 L540,360 Q670,360 670,420 Q670,490 540,500 L260,500 Q130,490 130,420Z', '#d8b88a')
    + el(260, 430, 62, 52, '#e0a867') + el(400, 430, 62, 52, '#e0a867') + el(540, 430, 62, 52, '#e0a867')
    + ''.join(dot(400 + dx, 425 + dy, r, c) for dx, dy, r, c in ((-12, -10, 16, '#c8d44a'), (14, 8, 14, '#a9c23a'), (-6, 18, 10, '#d8e060'), (22, -18, 9, '#b5c83e')))
    + T(400, 90, 'yellow-green powder', 's') + arrow(400, 105, 400, 390) + T(400, 560, 'one nut in the shell has mould', 's'))
# ---- is my food pure
U = 'sci.food.is-my-food-pure.L5'
put(U, 'term.6', title('Some taken out, more left') + table(430) + path('M80,250 L80,420 Q200,450 320,420 L320,250Z', '#e8f0f5') + ''.join(el(200 + dx, 400, 24, 9, '#e6b422') for dx in (-60, 0, 60)) + ''.join(el(200 + dx, 380, 24, 9, '#e6b422') for dx in (-30, 30))
    + ''.join(el(520 + dx, 480 - 12 * k, 28, 10, '#e6b422') for k in range(5) for dx in ((-40, 20) if k % 2 else (-20, 40))) + T(200, 220, 'jar', 's') + T(520, 300, 'a larger pile left', 's') + T(200, 520, 'a few coins out', 's'))
put(U, 'term.15', title('Yellow paint and yellow powder') + table(400) + path('M120,300 Q120,420 260,430 Q380,420 380,300Z', '#f6c744') + el(250, 300, 130, 30, '#ffd84a') + rect(500, 160, 18, 150, '#a9794a', 4) + path('M480,160 L540,160 L535,110 L485,110Z', '#555')
    + path('M130,520 Q300,440 470,520Z', '#f6c744') + path('M200,520 Q300,470 400,520Z', '#ffd84a', 3) + T(250, 260, 'paint', 's') + T(300, 570, 'a heap of yellow powder', 's') + T(540, 340, 'brush', 's'))
put(U, 'term.23', title('A sweet and its colours') + el(250, 300, 130, 90, '#f4a6b8') + path('M120,300 L60,260 L60,340Z', '#f4a6b8') + path('M380,300 L440,260 L440,340Z', '#f4a6b8') + T(250, 310, 'sweet', 't')
    + ''.join(circ(580, 130 + 52 * k, 16, c) + T(615, 138 + 52 * k, f'colour {k + 1}', 's', 'start') for k, c in enumerate(('#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#9b59b6', '#f4a6b8', '#8a5a3a')) if k < 8 and False)
    + ''.join(circ(520 + (k % 4) * 70, 190 + (k // 4) * 90, 22, c) for k, c in enumerate(('#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#9b59b6', '#f4a6b8', '#8a5a3a')))
    + T(590, 130, 'eight colour dots', 's') + T(400, 540, 'one sweet can list many colours', 's'))
put(U, 'term.37', title('A little liquid, a lot of bubbles') + table(480)
    + rect(160, 280, 60, 200, '#7cc4ee', 14) + rect(172, 240, 36, 40, '#2a7fba', 4) + T(190, 530, 'a little', 's')
    + rect(440, 150, 160, 330, '#e8f0f5', 20) + rect(480, 100, 80, 50, '#2a7fba', 4) + rect(446, 330, 148, 144, '#7cc4ee', 14)
    + ''.join(circ(470 + (k * 37) % 110, 200 + (k * 53) % 260, 14 + k % 3 * 6, '#fff') for k in range(9)) + T(520, 530, 'shaken: full of bubbles', 's'))
put(U, 'term.43', title('Too little to show up') + thin(100, 480, 700, 480, INK, 5) + path('M230,440 L570,440 L400,480Z', '#c9ced8')
    + rect(150, 380, 500, 40, '#e8f0f5', 4) + ''.join(thin(170 + 20 * k, 380, 170 + 20 * k, 400, INK, 2) for k in range(24))
    + path('M200,330 L600,330', 'none', 5, RED, 'stroke-dasharray="10 8"') + T(400, 310, 'detection limit', 's') + T(400, 530, 'below this line the test shows nothing', 's')
    + circ(300, 355, 6, '#6b4a3a') + T(300, 575, 'tiny amount', 's') + T(180, 130, 'a test reads', 's') + T(180, 160, 'only above the line', 's'))
put(U, 'term.51', title('Same size boxes, different weight') + path('M400,520 L400,260', 'none', 12, GREY) + path('M170,280 L630,230', 'none', 9, INK) + path('M340,520 L460,520', 'none', 14, GREY) + circ(400, 255, 14, RED)
    + thin(170, 280, 170, 360, INK, 4) + thin(630, 230, 630, 310, INK, 4) + rect(120, 360, 100, 100, STEEL, 6) + rect(580, 310, 100, 100, '#f5e27a', 6) + T(170, 420, 'steel', 's') + T(630, 370, 'foam', 's')
    + T(400, 580, 'equal boxes, the steel side sinks', 's'))
put(U, 'term.66', title('Look before you eat') + el(400, 340, 230, 190, '#fff') + el(400, 340, 170, 130, '#fff8e8') + el(330, 330, 50, 38, '#e0a867') + el(420, 320, 46, 36, '#7ab648') + el(450, 380, 42, 28, '#e8593b') + el(360, 385, 34, 24, '#f6c744')
    + tri(600, 170, 62, RED) + T(600, 190, '!', 't') + T(400, 575, 'a warning for the plate', 's'))

# ---------------- junk food ----------------
U = 'sci.food.junk-food.L5'
def potato(x, y, s=1): return g(el(0, 0, 70, 48, '#c9965a', -15) + dot(-20, -8, 4, '#8a6a3a') + dot(25, 10, 4, '#8a6a3a') + dot(5, -22, 4, '#8a6a3a'), x, y, s)
put(U, 'term.3', title('A boiled potato, 100 g') + table(430) + potato(230, 380, 1.5) + rect(430, 350, 240, 80, '#c9ced8', 8) + T(550, 402, '100 g', 't')
    + T(550, 250, 'about 80 to 90', 't') + T(550, 285, 'kilocalories', 's') + arrow(550, 300, 550, 345) + T(230, 500, 'boiled potato', 's') + T(400, 570, 'plain boiled food is not very energy-dense', 's'))
put(U, 'term.15', title('All of these are processing') + ''.join(rect(x, 110, 220, 300, '#fff', 12) for x in (40, 290, 540))
    + g(el(0, 0, 60, 24, '#fff') + ''.join(dot(dx, dy, 6, '#f1d9a0') for dx, dy in ((-30, -4), (-10, 6), (14, -2), (34, 6), (0, -8))), 150, 220) + T(150, 330, 'grinding rice', 's') + T(150, 360, 'into batter', 's')
    + g(path('M-40,-40 L-40,40 Q0,56 40,40 L40,-40Z', '#fff') + path('M-36,0 L36,0 L34,40 Q0,52 -34,40Z', '#e8f0f5', 2) + path('M-20,-60 Q-30,-80 -18,-95 M10,-60 Q0,-80 12,-95', 'none', 4, GREY), 400, 240) + T(400, 360, 'boiling milk', 's')
    + g(''.join(el(dx, dy, 26, 20, '#f6c744', a) for dx, dy, a in ((-22, -10, 10), (20, 0, -20), (-6, 24, 30))), 650, 220) + T(650, 330, 'frying potato', 's') + T(650, 360, 'slices', 's')
    + T(400, 480, 'cooking, grinding, boiling, frying', 's') + T(400, 525, 'each one changes the food', 's'))
put(U, 'term.16', title('Extrusion: pushed through a shape') + rect(70, 230, 260, 130, STEEL, 10) + path('M330,250 L430,290 L430,300 L330,340Z', GREY) + rect(430, 270, 40, 50, '#555', 4)
    + T(200, 300, 'corn dough', 's') + ''.join(el(560 + 55 * k, 295 + 60 * (k % 2), 28, 14, '#f6c744', 12 * k) for k in range(3)) + arrow(480, 295, 520, 295)
    + T(600, 220, 'puffs into a shape', 's') + T(400, 520, 'dough squeezed through a small hole', 's'))
put(U, 'term.21', title('Pasteurising milk') + rect(110, 150, 200, 260, '#e8f0f5', 20) + rect(122, 230, 176, 168, '#fffdf5', 12) + T(210, 130, 'milk', 't') + rect(430, 150, 40, 260, '#fff', 20) + rect(436, 300, 28, 104, RED, 10) + circ(450, 408, 24, RED)
    + T(520, 250, 'heated enough,', 's', 'start') + T(520, 285, 'for a short time', 's', 'start') + T(400, 500, 'the heat kills germs that make people ill', 's') + T(400, 545, 'it has saved many lives', 's'))
put(U, 'term.38', title('A sweet drink and blood sugar') + thin(100, 480, 700, 480, INK, 4) + thin(100, 480, 100, 120, INK, 4) + T(110, 105, 'blood sugar', 's', 'start') + T(700, 520, 'time', 's', 'end')
    + wl([(100, 400), (200, 395), (250, 380), (310, 200), (370, 160), (460, 250), (560, 360), (680, 395)], RED, 7) + T(300, 140, 'fast rise', 's') + rect(560, 160, 70, 100, '#f28c28', 10) + T(595, 290, 'sweet drink', 's')
    + T(400, 570, 'the rise comes quickly, then falls', 's'))
put(U, 'term.32', title('Black warning signs on packets') + rect(240, 110, 320, 400, '#fff', 12) + poly([(370 + 60 * math.cos(math.radians(22.5 + 45 * k)) * 1.0, 250 + 60 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], '#222') + T(400, 262, 'HIGH', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + T(400, 460, 'sugar', 't') + T(400, 570, 'shown on the front, where you cannot miss it', 's'))
put(U, 'term.42', title('A tax on sugary drinks') + ''.join(rect(120 + 90 * k, 280, 60, 150, c, 14) + rect(135 + 90 * k, 240, 30, 40, '#2a7fba', 4) for k, c in enumerate(('#f28c28', '#e8593b', '#7ab648'))) + circ(520, 350, 70, '#f6c744') + T(520, 370, 'tax', 't')
    + arrow(430, 330, 450, 340) + T(400, 520, 'a little extra added to the price', 's') + T(400, 565, 'to make the sugary choice cost more', 's'))
put(U, 'term.40', title('MSG gives the umami taste') + T(150, 170, 'the five tastes', 's') + ''.join(circ(150 + 100 * k, 250, 40, c) + T(150 + 100 * k, 320, n, 's') for k, (c, n) in enumerate((('#f4a6b8', 'sweet'), ('#f6e27a', 'sour'), ('#fff', 'salty'), ('#c9965a', 'bitter'), ('#e8593b', 'umami'))))
    + rect(300, 400, 200, 70, '#fff', 10) + T(400, 445, 'MSG (ajinomoto)', 's') + arrow(400, 395, 640, 295) + T(400, 560, 'one flavour among the tastes our tongue knows', 's'))

# ---------------- forces ----------------
def fa(x1, y1, x2, y2, col=RED, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = 22
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 14 * math.cos(a):.0f}" y2="{y2 - 14 * math.sin(a):.0f}" stroke="{INK}" stroke-width="{w + 4}" stroke-linecap="round"/>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2 - 14 * math.cos(a):.0f}" y2="{y2 - 14 * math.sin(a):.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            + poly([(x2, y2), (x2 - h * math.cos(a) + h * .6 * math.sin(a), y2 - h * math.sin(a) - h * .6 * math.cos(a)), (x2 - h * math.cos(a) - h * .6 * math.sin(a), y2 - h * math.sin(a) + h * .6 * math.cos(a))], col))
def wheel(x, y, r=30): return circ(x, y, r, '#555') + circ(x, y, r * .4, STEEL)
U = 'sci.forces.balanced-forces.L5'
put(U, 'term.5', title('Many forces, one net force') + ground(470) + rect(260, 380, 240, 24, BLUE, 8) + rect(470, 250, 14, 140, BLUE, 4) + rect(450, 235, 70, 16, GREY, 6) + wheel(290, 440, 30) + wheel(470, 440, 30)
    + fa(300, 340, 400, 340, GREEN, 6) + fa(300, 300, 360, 300, ORG, 6) + fa(300, 260, 350, 260, PINK, 6) + T(230, 235, 'three pushes', 's', 'start') + T(400, 565, 'one long arrow shows the sum of them all', 's')
    + fa(150, 530, 650, 530, RED, 12))
put(U, 'term.10', title('A pole on two shoulders') + ''.join(circ(x, 360, 36, '#d8b88a') for x in (190, 610)) + thin(130, 310, 670, 310, BROWN, 12) + thin(400, 310, 400, 400, INK, 4)
    + path('M340,400 L460,400 L470,500 Q400,530 330,500Z', '#c58a4e') + fa(190, 310, 190, 220, GREEN, 6) + fa(610, 310, 610, 220, GREEN, 6) + fa(400, 500, 400, 580, RED, 6)
    + T(190, 190, 'up', 's') + T(610, 190, 'up', 's') + T(520, 570, 'weight, down', 's', 'start') + T(400, 90, 'two upward pushes balance one weight', 's'))
put(U, 'term.26', title('A bent ruler: forces inside') + path('M120,420 Q400,150 680,420 L680,450 Q400,200 120,450Z', '#7cc4ee')
    + fa(190, 330, 250, 355, RED, 6) + fa(610, 330, 550, 355, RED, 6) + T(400, 150, 'squeezed on the inside', 's') + T(400, 520, 'stretched on the outside', 's') + fa(400, 250, 400, 330, BLUE, 6) + fa(400, 500, 400, 440, GREEN, 6)
    + T(400, 570, 'a bent ruler pushes back', 's'))
put(U, 'term.27', title('A plant cell full of water') + rect(180, 130, 440, 340, '#9bd36b', 30) + rect(210, 160, 380, 280, '#cfe9f7', 20) + ''.join(fa(400 + dx, 300 + dy, 400 + dx * 1.9, 300 + dy * 1.9, BLUE, 6) for dx, dy in ((0, -100), (0, 100), (130, 0), (-130, 0)))
    + T(400, 310, 'water', 't') + T(400, 520, 'water pushes out on the wall; the wall pushes back', 's') + T(400, 95, 'cell wall', 's') + arrow(400, 105, 400, 140))
put(U, 'term.34', title('Steel and plastic spoon, same size') + rect(100, 450, 600, 24, '#c9ced8', 6) + path('M250,450 L550,450 L400,390Z', GREY)
    + g(el(0, 0, 40, 26, STEEL) + rect(-8, 20, 16, 120, STEEL, 6), 200, 270) + g(el(0, 0, 40, 26, '#e8593b') + rect(-8, 20, 16, 120, '#e8593b', 6), 600, 300) + T(200, 530, 'steel', 's') + T(600, 530, 'plastic', 's') + T(400, 580, 'one spoon is heavier than the other', 's'))
put(U, 'term.40', title('Galaxies moving apart') + ''.join(g(el(0, 0, 50, 22, '#e6d8ff') + el(0, 0, 22, 10, '#ffd84a') + path('M-60,0 Q-30,-30 0,-10 M60,0 Q30,30 0,10', 'none', 3, '#b09ae0'), x, y, 1, a) for x, y, a in ((400, 300, 20), (210, 180, -10), (590, 180, 15), (210, 420, 10), (590, 430, -20)))
    + fa(360, 275, 260, 215, YEL, 6) + fa(440, 275, 530, 215, YEL, 6) + fa(360, 330, 260, 390, YEL, 6) + fa(440, 330, 530, 390, YEL, 6) + T(400, 570, 'all moving apart; farther ones faster', 's'), '#1f2440')

# ---------------- normal force, machines, springs, flight, four forces ----------------
U = 'sci.forces.normal-force.L5'
put(U, 'term.12', title('Two forces on a box') + ground(430) + rect(300, 300, 200, 130, '#c58a4e', 6) + fa(400, 365, 400, 530, RED, 10) + fa(400, 365, 400, 215, GREEN, 6) + T(430, 560, 'weight: long arrow', 's', 'start') + T(430, 200, 'push from table: short', 's', 'start'))
put(U, 'term.17', title('A ramp up to a doorway') + ground(480) + poly([(60, 480), (440, 340), (440, 480)], '#c9b17a') + rect(440, 200, 300, 280, '#d9c9a3', 4) + rect(580, 270, 90, 210, '#7a4a2a', 6) + T(250, 440, 'ramp', 's')
    + T(400, 560, 'a gentle slope instead of steps', 's'))
put(U, 'term.35', title('A phone on a table') + ground(440) + rect(240, 400, 320, 40, '#c58a4e', 6) + rect(300, 380, 200, 22, '#2a2f45', 8) + fa(400, 392, 400, 270, GREEN, 8) + fa(400, 392, 400, 500, RED, 8) + T(430, 300, 'table pushes up', 's', 'start') + T(430, 530, 'weight pulls down', 's', 'start') + T(400, 100, 'up and down forces balance', 's'))
put(U, 'term.40', title('A lorry and a bicycle') + ground(430) + rect(80, 270, 150, 100, '#e8593b', 6) + rect(230, 300, 130, 70, '#4aa3df', 6) + wheel(130, 385, 30) + wheel(300, 385, 30) + fa(180, 330, 180, 480, RED, 10)
    + circ(540, 380, 36, '#fff') + circ(660, 380, 36, '#fff') + path('M540,380 L600,320 L660,380 M600,320 L580,290', 'none', 6, '#4a4a55') + fa(600, 330, 600, 440, RED, 5) + T(180, 540, 'heavy: long arrow', 's') + T(600, 540, 'light: short arrow', 's'))
U = 'sci.forces.simple-machines.L5'
put(U, 'term.15', title('Short push, long way: or long push, short way') + fa(60, 190, 360, 190, RED, 24) + fa(440, 190, 480, 190, BLUE, 6) + fa(60, 400, 140, 400, RED, 24) + fa(220, 400, 740, 400, BLUE, 6)
    + T(210, 250, 'thick arrow, short way', 's') if False else
    title('Thick arrow short, thin arrow long') + fa(60, 190, 200, 190, RED, 26) + T(130, 250, 'big force, short distance', 's') + fa(60, 400, 700, 400, BLUE, 6) + T(380, 460, 'small force, long distance', 's') + T(400, 560, 'a machine can trade one for the other', 's'))
put(U, 'term.40', title('A drop of liquid metal') + table(380) + path('M180,380 Q400,430 620,380Z', '#e8f0f5') + ''.join(el(400 + dx, 360, 26, 22, '#c9ced8') for dx in (0,)) + el(400, 362, 70, 28, '#d8dde5') + T(400, 470, 'a drop of mercury', 's') + T(400, 520, 'the only common metal that is liquid in a room', 's'))
put(U, 'term.47', title('A needle point and a push') + rect(260, 330, 280, 160, '#c9965a', 6) + poly([(385, 330), (415, 330), (400, 400)], STEEL) + rect(385, 220, 30, 110, STEEL, 4) + fa(400, 100, 400, 215, RED, 10) + T(400, 80, 'push', 's') + T(400, 540, 'one small point carries the whole push', 's'))
U = 'sci.forces.stretching-springs.L5'
put(U, 'term.16', title('The scale and the true weight') + rect(120, 180, 240, 260, '#fff', 20) + circ(240, 300, 80, '#fff') + T(240, 290, '1.3', 't') + T(240, 325, 'scale', 's') + rect(500, 260, 140, 120, STEEL, 8) + T(570, 330, '1.5', 't') + T(570, 420, 'known weight', 's') + T(400, 540, 'a scale can read a little off', 's'))
put(U, 'term.19', title('A paper clip bent a little, and far') + path('M130,240 Q130,170 200,170 L320,170 Q370,170 370,220 Q370,270 320,270 L180,270', 'none', 6, STEEL) + T(250, 330, 'bent a little: springs back', 's')
    + path('M450,240 Q450,170 520,170 L640,170 Q690,170 690,220 Q690,270 640,270 L500,270', 'none', 6, STEEL).replace('M450,240', 'M450,300') + T(570, 400, 'bent far: stays bent', 's') + T(400, 540, 'too far, and it will not spring back', 's'))
U = 'sci.forces.flight.L5'
def plane_wing(x, y, s=1): return g(path('M-120,0 Q-40,-34 120,-4 Q0,18 -120,0Z', '#fff'), x, y, s)
put(U, 'term.29', title('A winglet at the wingtip') + path('M60,420 Q300,330 640,380 L660,410 Q300,430 60,440Z', '#fff') + path('M640,380 L700,250 L720,260 L670,410Z', BLUE) + T(700, 225, 'winglet', 's') + T(300, 500, 'wing', 's') + T(400, 570, 'a small fin that tidies the air at the tip', 's'))
put(U, 'term.33', title('A boat with wings under the water') + f'<rect x="-10" y="300" width="820" height="320" fill="#7cc4ee"/>' + path('M180,260 L560,260 L620,200 L220,200Z', '#fff') + thin(300, 262, 300, 400, INK, 8) + thin(480, 262, 480, 400, INK, 8) + path('M240,400 L360,400 L340,380 L260,380Z', GREY) + path('M420,400 L540,400 L520,380 L440,380Z', GREY)
    + wl(sine(40, 300, 720, 7, 80), '#fff', 4) + T(400, 540, 'the boat rises on its underwater wings', 's') + T(400, 580, 'hydrofoil', 's'))
put(U, 'term.36', title('Air meeting a wing at speed') + path('M80,320 Q300,260 700,310 Q300,350 80,320Z', '#fff') + ''.join(wl(sine(40, 300 + dy, 720, 6, 90), BLUE, 3) if False else '' for dy in (0,))
    + ''.join(wl([(40 + i, 300 + dy + 6 * math.sin(i / 28) * (1 if dy < 0 else .7)) for i in range(0, 721, 6)], BLUE, 3) for dy in (-110, -70, 90, 130)) + wl([(40 + i, 220 + 4 * math.sin(i / 14)) for i in range(0, 721, 6)], RED, 5) + T(400, 190, 'thin line of waves', 's') + T(400, 560, 'at high speed the air can pile up in waves', 's'))
U = 'sci.forces.four-forces.L5'
put(U, 'term.12', title('A bag of rice on a scale') + rect(180, 440, 440, 50, '#c9ced8', 10) + path('M280,440 Q400,360 520,440Z', '#fff') + path('M300,430 Q300,300 330,260 L470,260 Q500,300 500,430Z', '#f3d9a4') + T(400, 360, 'rice', 't') + fa(400, 520, 400, 560, RED, 4) if False else
    title('A bag of rice on a scale') + rect(180, 440, 440, 50, '#c9ced8', 10) + path('M290,440 Q290,300 330,250 L470,250 Q510,300 510,440Z', '#f3d9a4') + T(400, 360, 'rice', 't') + circ(400, 520, 28, '#fff') + T(400, 530, '2 kg', 's') + fa(400, 200, 400, 245, RED, 6) + T(520, 210, 'weight pushes down', 's', 'start') + T(400, 580, 'the scale measures that push', 's'))
put(U, 'term.31', title('A rock with the print of a shell') + path('M120,300 Q140,170 330,160 Q620,160 680,320 Q690,460 440,480 Q170,490 120,300Z', '#b8b0a0') + ''.join(path(f'M{400 + 4 * r},{300 + 2 * r} m-{r},0 a{r},{r * .9} 0 0 1 {2 * r},0', 'none', 4, '#6b6458') for r in (20, 40, 60, 80)) + thin(400, 305, 400, 220, '#6b6458', 4) + thin(400, 305, 330, 240, '#6b6458', 4) + thin(400, 305, 470, 240, '#6b6458', 4)
    + T(400, 560, 'a shell left its print in stone', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
