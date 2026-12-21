"""Code-drawn diagrams for Science units: how babies grow L4, immune system L4, inside a tooth L4, keeping balance L4,
kidneys and waste L4, organs inside L4, skeleton L4, chemical reactions L4, fire L4, reversible and irreversible L4,
acids and bases L4, chemistry of earth and space L4, electrochemistry L4, kinds of reactions L4, polymers L4,
reaction energy L4, keys and kingdoms L4.
python3 app/build/drawings_py/l45_h141.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, arrow, INK
from l45_h4 import CREAM, RED, BLUE, YEL, GREY, ORG, PINK, SKY, STEEL, rect, path, thin, T, title, wl, sine, drop, ground, sun

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
WHITE, PALE, WOOD = '#fffdf5', '#f6e7c1', '#c68a4e'
def rbc(x, y, r=40): return el(x, y, r, r * .8, '#d63a3a') + el(x, y, r * .4, r * .3, '#b02828')
def cup(x, y, w, h, liq=None, lf=.6):
    b = path(f'M{x - w / 2},{y} L{x + w / 2},{y} L{x + w / 2 - 8},{y + h} L{x - w / 2 + 8},{y + h}Z', '#eef6fa')
    if liq: b += path(f'M{x - w / 2 + 3},{y + h * (1 - lf)} L{x + w / 2 - 3},{y + h * (1 - lf)} L{x + w / 2 - 9},{y + h - 3} L{x - w / 2 + 9},{y + h - 3}Z', liq, 2)
    return b
def flame(x, y, s=1, col='#f6c744', core='#fff2a8'):
    d = 'M0,-70 C25,-40 30,-10 22,12 A24,24 0 0 1 -22,12 C-30,-10 -15,-40 0,-70Z'
    return f'<g transform="translate({x} {y}) scale({s})"><path class="o" d="{d}" fill="{col}"/><path d="M0,-30 C12,-12 14,2 8,12 A10,10 0 0 1 -8,12 C-14,2 -8,-12 0,-30Z" fill="{core}"/></g>'
def lab(x, y, s, w=None): return T(x, y, s, 's')
def qmark(x, y, size=70): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {size}px sans-serif;fill:{RED}">?</text>'
def table(x, y, cw, rh, rows, head=True):
    b = ''
    for r, row in enumerate(rows):
        for c, s in enumerate(row):
            b += rect(x + c * cw, y + r * rh, cw, rh, '#ffe9a8' if (r == 0 and head) else '#fff', 3) + T(x + c * cw + cw / 2, y + r * rh + rh / 2 + 7, s, 's')
    return b

# ---------------- how babies grow ----------------
U = 'sci.body.how-babies-grow.L4'
put(U, 'term.11', title('Haemoglobin carries oxygen') + rbc(400, 300, 190).replace('rx="190"', 'rx="190"') + ''.join(circ(x, y, 30, '#b02828') + dot(x - 10, y, 7, '#bfe3f5') + dot(x + 10, y, 7, '#bfe3f5') for x, y in ((320, 260), (470, 270), (360, 360), (450, 350)))
    + lab(400, 545, 'each red dot holds 2 oxygen dots'))
put(U, 'term.0', title('A very long, very thin thread') + circ(160, 300, 70, '#bfe3f5') + circ(160, 300, 24, PALE) + lab(160, 410, 'one tiny cell')
    + ''.join(thin(260 + 30 * k, 190 + 12 * math.sin(k) , 260 + 30 * k, 410 - 12 * math.sin(k), '#7a4fa8', 5) for k in range(0, 16)) + wl(sine(260, 300, 450, 90, 140, 0), '#e8593b', 7) + wl(sine(260, 300, 450, 90, 140, math.pi), '#4aa3df', 7)
    + lab(490, 480, 'DNA: if stretched, about 2 metres'))
U = 'sci.body.immune-system.L4'
put(U, 'term.1', title('White cells rush to the cut') + rect(30, 150, 740, 360, '#f4c9a8', 10) + path('M120,330 Q280,290 460,330 Q280,380 120,330Z', '#d63a3a') + ''.join(circ(x, y, 30, WHITE) + circ(x, y, 10, '#9a8ad0') for x, y in ((560, 220), (600, 330), (540, 430)))
    + arrow(500, 230, 420, 310) + arrow(540, 330, 460, 335) + arrow(500, 420, 420, 355) + el(300, 335, 34, 18, '#5fae4a') + lab(300, 285, 'germ') + lab(580, 490, 'white cells'))
put(U, 'term.8', title('A cell that remembers') + rect(120, 400, 560, 26, WOOD, 6) + circ(260, 345, 52, '#bfe3f5') + circ(260, 345, 18, '#9a8ad0') + lab(260, 462, 'memory cell, resting')
    + path('M360,200 Q360,150 450,150 L650,150 Q740,150 740,200 Q740,250 650,250 L520,250 L470,300 L470,250 L450,250 Q360,250 360,200Z', WHITE) + el(420, 200, 26, 16, '#5fae4a') + lab(600, 205, 'germ picture') + thin(300, 300, 400, 250, INK, 4))
put(U, 'expl.2', title('Two kinds of fighter') + circ(170, 250, 60, '#bfe3f5') + circ(170, 250, 20, '#9a8ad0') + lab(170, 360, 'B cell')
    + ''.join(line([(240 + 70 * k, 170 + 90 * k), (260 + 70 * k, 200 + 90 * k)]) + path(f'M{300 + 40 * k},{200 + 90 * k - 20} l15,28 M{300 + 40 * k + 30},{200 + 90 * k - 20} l-15,28 M{315 + 40 * k},{200 + 90 * k + 8} v22', 'none', 5) for k in range(0))
    + path('M290,200 l20,34 M330,200 l-20,34 M310,234 v26', 'none', 6, '#9a8ad0') + path('M370,250 l20,34 M410,250 l-20,34 M390,284 v26', 'none', 6, '#9a8ad0') + el(480, 230, 28, 16, '#5fae4a') + el(520, 300, 28, 16, '#5fae4a') + lab(420, 340, 'antibodies catch germs')
    + circ(190, 470, 40, '#ffd9a0') + circ(480, 470, 70, '#f4c9a8') + circ(480, 470, 22, '#5fae4a') + thin(230, 470, 410, 470, INK, 4) + lab(190, 550, 'T cell') + lab(500, 570, 'body cell with virus inside'))
put(U, 'expl.5', title('Lymph nodes') + wl([(100, 300), (260, 300), (400, 230), (560, 300), (700, 300)], '#7a4fa8', 6) + wl([(260, 300), (260, 440), (400, 440), (400, 230)], '#7a4fa8', 6) + wl([(560, 300), (560, 440), (400, 440)], '#7a4fa8', 6)
    + ''.join(el(x, y, 36, 24, '#e8c8f0') for x, y in ((260, 300), (560, 300), (260, 440), (560, 440))) + el(400, 230, 62, 42, '#c7a0e0') + ''.join(dot(380 + 18 * k, 220 + 14 * (k % 2) * 2, 6, WHITE) for k in range(4))
    + lab(400, 150, 'swollen node, crowded with cells') + lab(400, 540, 'thin tubes join the nodes'))
put(U, 'expl.8', title('Flu changes a little each year') + ''.join(circ(110 + 130 * k, 220, 40, '#bfe3f5') + ''.join(thin(110 + 130 * k + 40 * math.cos(a), 220 + 40 * math.sin(a), 110 + 130 * k + (56 + (k * 5) % 9) * math.cos(a + .1 * k), 220 + (56 + (k * 5) % 9) * math.sin(a + .1 * k), RED, 6) for a in [m * math.pi / 4 for m in range(8)]) + lab(110 + 130 * k, 320, f'year {k + 1}') for k in range(5))
    + path('M80,440 h60 v20 h20 v-20 h20 v50 h-100Z', '#f6c744') + lab(130, 540, 'memory key') + lab(480, 450, 'fits year 1 well') + lab(480, 490, 'later years: less well'))
# ---------------- inside a tooth ----------------
U = 'sci.body.inside-a-tooth.L4'
put(U, 'term.27', title('Minerals settle back in') + path('M200,430 Q200,230 300,200 Q400,260 500,200 Q600,230 600,430Z', WHITE) + rect(180, 420, 440, 30, '#a9794a', 4) + ''.join(arrow(250 + 75 * k, 110, 250 + 75 * k, 195 - (k % 2) * 6) for k in range(5)) + lab(400, 100, 'minerals from saliva') + lab(400, 520, 'the surface repairs itself'))
put(U, 'term.44', title('A crow has no teeth') + el(380, 300, 140, 95, '#2f3548') + circ(530, 245, 60, '#2f3548') + poly([(580, 235), (680, 255), (580, 275)], YEL) + dot(540, 230, 8, '#fff') + poly([(240, 300), (80, 360), (110, 280)], '#2f3548')
    + el(370, 320, 52, 36, '#e8593b') + lab(370, 330, 'gizzard').replace('class="s"', 'class="s" style="font-size:18px"') + lab(400, 480, 'the muscular stomach grinds food') + thin(340, 395, 340, 440, INK, 4) + thin(420, 395, 420, 440, INK, 4))
put(U, 'expl.16', title('One weed or a whole new garden') + rect(40, 150, 340, 320, '#c9e8a0', 10) + ''.join(circ(80 + 55 * k, 400 - 20 * (k % 3), 20, c) for k, c in enumerate((PINK, YEL, '#c6a8e8', ORG, '#fff', BLUE))) + circ(210, 250, 56, '#7a2f2f') + lab(210, 258, 'weed').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + rect(420, 150, 340, 320, '#c9e8a0', 10) + ''.join(circ(470 + 30 * k, 420 - 10 * (k % 2), 14, '#7a2f2f') for k in range(10)) + lab(210, 520, 'one culprit') + lab(590, 520, 'the whole mix changed'))
put(U, 'setup.e1.0', title('Twelve pieces, four heaps') + circ(400, 300, 200, WHITE) + ''.join(poly([(x, y), (x + 38, y + 4), (x + 28, y + 36), (x + 4, y + 30)], PALE) for x0, y0 in ((190, 260), (350, 220), (480, 260), (350, 380)) for x, y in [(x0 + dx, y0 + dy) for dx, dy in ((0, 0), (44, 14), (14, 44))]) + lab(400, 560, '4 groups of 3'))
put(U, 'setup.e1.1', title('Same shell, four liquids') + ''.join(cup(110 + 193 * k, 220, 150, 190, c, .55) + ''.join(el(110 + 193 * k + dx, 395, 22, 10, PALE, r) for dx, r in ((-30, 10), (0, -10), (30, 15))) + lab(110 + 193 * k, 470, n) for k, (c, n) in enumerate(((SKY, 'water'), ('#e8f4ff', 'sugar water'), ('#fff3a8', 'lemon water'), ('#f2e8d0', 'vinegar'))))
    + rect(40, 430, 720, 12, WOOD, 4).replace('y="430"', 'y="410"'))
put(U, 'setup.e1.2', title('Bubbles on the shell') + cup(400, 120, 420, 400, '#f2e8d0', .8) + el(400, 440, 90, 26, PALE) + ''.join(circ(340 + 40 * k, 400 - 55 * (k % 3) - 20 * k % 50, 10 + 2 * (k % 3), '#fff') for k in range(5)) + lab(400, 570, 'vinegar: tiny bubbles rise'))
put(U, 'setup.e2.3', title('Three tries, middle number') + table(130, 130, 180, 70, [('', 'front teeth', 'back teeth'), ('try 1', '', ''), ('try 2', '', ''), ('try 3', '', ''), ('middle', '', '')]).replace('width="180" height="70" rx="3" fill="#fff"', 'width="180" height="70" rx="3" fill="#fff"'))
# ---------------- keeping balance ----------------
U = 'sci.body.keeping-balance.L4'
cube = lambda x, y, s=14: rect(x, y, s, s, '#ffffff', 2)
put(U, 'term.6', title('Insulin opens the door') + rect(300, 160, 200, 380, '#bfe3f5', 20) + rect(300, 300, 200, 90, '#e8593b', 6) + lab(400, 355, 'glucose door').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + lab(400, 130, 'a cell')
    + path('M100,330 h80 v-20 h40 v60 h-40 v-20 h-80Z', YEL) + lab(150, 420, 'insulin key') + arrow(230, 340, 290, 340) + ''.join(cube(620 + 30 * (k % 2), 230 + 40 * k) for k in range(3)))
put(U, 'term.7', title('The liver stores sugar') + path('M120,200 Q200,120 440,170 Q560,200 580,300 Q450,420 250,400 Q110,330 120,200Z', '#a24a3a') + rect(360, 340, 36, 90, STEEL, 4) + ''.join(cube(366, 440 + 25 * k, 14) for k in range(3)) + lab(300, 280, 'liver').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + path('M620,310 Q700,320 780,310 L780,370 Q700,380 620,370Z', '#e85a5a') + ''.join(cube(640 + 45 * k, 330 + 4 * (k % 2)) for k in range(3)) + arrow(600, 340, 630, 340) + lab(400, 580, 'the tap opens when blood sugar is low'))
put(U, 'term.9', title('A message in the blood') + path('M0,300 Q400,200 800,300 L800,420 Q400,320 0,420Z', '#e85a5a') + circ(110, 150, 50, '#f6c744') + lab(110, 90, 'gland') + arrow(150, 190, 250, 300) + rect(360, 270, 80, 54, WHITE, 4) + path('M360,270 L400,300 L440,270', 'none', 4) + circ(690, 120, 50, '#bfe3f5') + lab(690, 70, 'cell') + arrow(480, 300, 650, 170))
put(U, 'expl.9', title('Body warmth through the day') + thin(100, 480, 700, 480, INK, 4) + thin(100, 480, 100, 120, INK, 4) + ''.join(lab(100 + 120 * k, 520, t) for k, t in enumerate(('6am', '10am', '2pm', '6pm', '10pm'))) + lab(48, 130, 'warm').replace('48,130', '55,115')
    + wl([(100, 400), (220, 340), (340, 260), (460, 230), (580, 270), (700, 340)], BLUE, 8) + wl([(100, 330), (220, 270), (340, 190), (460, 160), (580, 200), (700, 270)], RED, 8) + lab(620, 380, 'normal') + lab(560, 118, 'fever: set point higher'))
U = 'sci.body.kidneys-and-waste.L4'
put(U, 'intro', title('What colour do you make?') + ''.join(cup(150 + 250 * k, 180, 140, 230, c, .8) + rect(150 + 250 * k - 70, 180, 140, 14, STEEL, 4) for k, c in enumerate(('#d9f0fa', '#fff6e0', '#c78a4a'))) + ''.join(lab(150 + 250 * k, 450, n) for k, n in enumerate(('water', 'buttermilk', 'tea')))
    + arrow(400, 485, 400, 520) + circ(400, 560, 0, 'none') + qmark(400, 585, 60).replace('fill:' + RED, 'fill:#e8c84a'))
put(U, 'term.3', title('The liver cleans, the kidney filters') + path('M60,230 Q150,150 300,190 Q360,240 330,300 Q200,360 90,300Z', '#a24a3a') + lab(190, 270, 'liver').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + wl([(330, 260), (480, 260), (560, 300)], '#e85a5a', 12)
    + ''.join(dot(380 + 45 * k, 260, 9, GREY) for k in range(3)) + path('M560,200 Q680,160 700,300 Q690,400 580,380 Q620,300 560,200Z', '#c4543a') + lab(640, 450, 'kidney') + lab(190, 360, 'makes small dots of waste'))
put(U, 'expl.0', title('A cell: what goes in, what comes out') + circ(400, 300, 120, '#bfe3f5') + circ(400, 300, 30, '#9a8ad0') + ''.join(arrow(x1, y1, x2, y2) for x1, y1, x2, y2 in ((60, 230, 270, 260), (60, 340, 270, 330), (530, 240, 740, 200), (530, 300, 740, 300), (530, 360, 740, 400)))
    + lab(100, 205, 'sugar') + lab(100, 375, 'oxygen') .replace('class="s"', 'class="s"') + lab(650, 180, 'carbon dioxide') + lab(650, 285, 'water') + lab(650, 440, 'ammonia (a small dot)') + dot(560, 400, 8, '#7a4fa8'))
put(U, 'expl.9', title('A filter: small passes, large stays') + path('M60,260 L740,260 L740,340 L60,340Z', '#e85a5a') + ''.join(rbc(130 + 130 * k, 300, 28) for k in range(3)) + ''.join(dot(160 + 130 * k, 250 + 0, 7, GREY) for k in range(4)) + ''.join(arrow(185 + 130 * k, 255, 185 + 130 * k, 195) for k in range(4))
    + lab(400, 420, 'red discs are too big, they stay') + lab(400, 150, 'tiny dots pass out through the wall'))
# ---------------- organs inside ----------------
U = 'sci.body.organs-inside.L4'
put(U, 'term.15', title('Pulse after a run') + thin(100, 480, 700, 480, INK, 4) + thin(100, 480, 100, 120, INK, 4) + wl([(100, 400), (160, 400), (260, 160), (330, 220), (450, 330), (600, 390), (700, 400)], RED, 8) + lab(250, 125, 'fast rise') + lab(540, 330, 'slow slide down') + lab(400, 530, 'time'))
put(U, 'term.10', title('Ribs swing up and out') + thin(400, 130, 400, 480, INK, 8) + ''.join(path(f'M400,{150 + 45 * k} Q{250 - 10 * k},{140 + 45 * k} {230 + 18 * k},{250 + 45 * k}', 'none', 8, '#e6d8b0') + path(f'M400,{150 + 45 * k} Q{550 + 10 * k},{140 + 45 * k} {570 - 18 * k},{250 + 45 * k}', 'none', 8, '#e6d8b0') for k in range(5))
    + arrow(215, 300, 150, 230) + arrow(585, 300, 650, 230) + lab(130, 210, 'up and out') + lab(670, 210, 'up and out'))
# ---------------- skeleton ----------------
U = 'sci.body.skeleton.L4'
# ---------------- chemical reactions ----------------
U = 'sci.changes.chemical-reactions.L4'
put(U, 'intro', title('Rust where water was left') + ground(430, '#e6d8b0') + el(400, 400, 280, 50, '#8f8f98') + el(400, 385, 280, 50, '#a9aeb8') + ''.join(el(330 + 40 * k, 385 + 6 * (k % 2), 28, 14, '#c4601f') for k in range(3)) + drop(520, 300, 1.2) + arrow(520, 335, 480, 372) + lab(400, 520, 'a few drops, then orange-brown rust') + lab(250, 330, 'iron tawa'))
put(U, 'term.8', title('Paint chipped, rust begins') + ground(480, '#e6d8b0') + ''.join(rect(150 + 70 * k, 120, 50, 360, '#3b7a2c', 4) for k in range(8)).replace('x="150"', 'x="150"') + rect(120, 200, 560, 30, '#3b7a2c', 4) + rect(120, 380, 560, 30, '#3b7a2c', 4) + el(360, 310, 38, 28, '#c4601f') + ''.join(el(350 + 20 * k, 330, 10, 8, '#a4400f') for k in range(2)) + lab(560, 560, 'orange-brown patch where paint chipped').replace('560,560', '400,560'))
put(U, 'term.10', title('Two small kinds, joined in threes') + circ(400, 300, 230, '#bfe3f5') + circ(400, 300, 170, WHITE) + ''.join(circ(x, y, 26, RED) + circ(x - 36, y + 30, 14, '#fff') + circ(x + 36, y + 30, 14, '#fff') for x, y in ((330, 250), (480, 260), (400, 370))) + lab(400, 120, 'zoom in: one water drop') + lab(400, 570, 'big ball: oxygen, small balls: hydrogen'))
put(U, 'term.13', title('Zinc coat on a steel bucket') + path('M230,150 L570,150 L520,500 L280,500Z', '#c9ced8') + ''.join(path(f'M{250 + 40 * k},{200 + 40 * (k % 3)} l30,30 l20,-26 M{260 + 30 * k},{380 - 20 * k} l22,-18', 'none', 3, '#fff') for k in range(7)) + path('M240,150 Q400,60 560,150', 'none', 6) + lab(400, 550, 'pale frost-like pattern of zinc'))
put(U, 'expl.4', title('Rust grows under the paint') + rect(100, 300, 600, 180, '#9aa0aa', 6) + rect(100, 280, 600, 24, '#3b7a2c', 4) + rect(360, 270, 80, 40, '#9aa0aa', 0).replace('class="o"', 'class="o" style="stroke:none"') + path('M330,310 Q400,230 470,310 Q430,340 330,310Z', '#c4601f') + drop(400, 210, 1.2) + lab(160, 260, 'paint') + lab(620, 365, 'iron bar').replace('620', '620') + lab(400, 540, 'rust swells under the paint') + lab(560, 215, 'scratch'))
put(U, 'expl.9', title('Rusty planet, rusty nail') + ''.join(circ(((k * 173) % 800), (k * 97) % 600, 2, '#fff6e0') for k in range(30)) + circ(400, 320, 170, '#c4601f') + path('M300,260 q50,-30 90,10 M420,380 q60,20 110,-20', 'none', 8, '#a4400f') + rect(560, 440, 180, 130, '#a4400f', 10) + rect(590, 490, 120, 16, '#b87040', 8) + lab(400, 100, 'Mars: red from iron rust').replace('class="s"', 'class="s"') + lab(650, 540, 'rusty nail').replace('650,540', '650,540'), '#14142e')
# ---------------- fire ----------------
U = 'sci.changes.fire.L4'
put(U, 'expl.1', title('What a candle makes') + rect(380, 440, 40, 100, '#fff2c8', 6) + flame(400, 420, .8) + rect(240, 150, 320, 24, STEEL, 8) + ''.join(drop(290 + 60 * k, 215, .5) for k in range(5)) + ''.join(el(300 + 50 * k, 190, 14, 6, '#2a2d38') for k in range(4)) + arrow(600, 400, 640, 200) + lab(620, 130, 'invisible gas drifts up').replace('640,160', '620,130') + lab(260, 280, 'water drops and soot gather'))
put(U, 'term.15', title('Hydrogen joins to make helium') + sun(120, 300, 70) + thin(180, 250, 330, 190, GREY, 3) + thin(180, 350, 330, 410, GREY, 3) + circ(530, 300, 190, WHITE) + circ(430, 300, 34, RED) + circ(500, 300, 34, RED) + lab(465, 360, 'two hydrogen') + arrow(545, 300, 600, 300) + circ(650, 300, 46, ORG) + dot(638, 300, 9, '#fff') + dot(662, 300, 9, '#fff') + lab(625, 390, 'one helium') + lab(530, 150, 'magnified') + lab(400, 555, 'inside the Sun, this releases light and heat'))
# ---------------- reversible and irreversible ----------------
U = 'sci.changes.reversible-and-irreversible.L4'
put(U, 'term.7', title('Rice and dal, mixed') + path('M200,200 L600,200 L570,480 L230,480Z', STEEL) + ''.join(el(250 + 30 * (k % 11), 240 + 28 * (k // 11), 12, 5, WHITE if (k * 7) % 3 else YEL, k * 25) for k in range(44)) + lab(400, 540, 'can be picked apart again'))
put(U, 'term.9', title('A match burns away') + rect(150, 380, 280, 18, '#d9b878', 4) + circ(160, 389, 24, '#c4401f') + flame(130, 370, .7) + wl([(140, 300), (160, 260), (130, 220), (150, 180)], GREY, 5) + path('M560,470 Q640,380 700,470Z', '#8f8f98') + lab(600, 520, 'ash') + lab(300, 450, 'cannot become a match again'))
put(U, 'expl.4', title('Starch cooks and swells') + circ(200, 300, 130, WHITE) + ''.join(el(150 + 35 * (k % 3), 260 + 35 * (k // 3), 14, 11, '#e8d4a6') for k in range(9)) + lab(200, 480, 'raw: small hard grains') + circ(600, 300, 130, WHITE) + ''.join(path(f'M{540 + 30 * (k % 3)},{240 + 35 * (k // 3)} q30,-30 40,10 q-20,40 -40,0', '#f6e7c1', 3) for k in range(6)) + ''.join(wl([(550 + 25 * k, 330), (580 + 25 * k, 380)], GREY, 3) for k in range(3)) + lab(600, 480, 'cooked: big, burst, tangled') + arrow(350, 300, 450, 300))
put(U, 'expl.5', title('The egg sets from the outside in') + circ(400, 320, 220, STEEL) + circ(400, 320, 200, '#3a3f4f') + circ(400, 320, 160, '#fffdf5') + circ(400, 320, 80, '#fffdf5').replace('fffdf5', 'e8f4ff') + circ(400, 320, 46, YEL) + lab(400, 215, 'solid white').replace('class="s"', 'class="s"') + lab(400, 420, 'still clear').replace('400,420', '400,415') + lab(400, 570, 'heat has reached the outer part first'))
# ---------------- reaction energy ----------------
U = 'sci.chemistry.reaction-energy.L4'
put(U, 'setup.e1.0', title('Five tumblers, five tags') + rect(320, 80, 160, 130, '#bfe3f5', 20) + lab(400, 150, 'jug of water') + ''.join(cup(110 + 145 * k, 300, 110, 130, SKY, .6) + rect(110 + 145 * k - 50, 440, 100, 44, WHITE, 3) + T(110 + 145 * k, 470, n, 's').replace('class="s"', 'class="s" style="font-size:17px"') for k, n in enumerate(('plain', 'powder', 'soda', 'salt', 'sugar'))))
put(U, 'setup.e2.0', title('Four dishes, four tags') + ''.join(path(f'M{60 + 180 * k},330 Q{60 + 180 * k},400 {130 + 180 * k},400 Q{200 + 180 * k},400 {200 + 180 * k},330Z', '#eef6fa') + rect(75 + 180 * k, 345, 110, 14, '#8f8f98', 7) + rect(70 + 180 * k, 430, 120, 50, WHITE, 3) + T(130 + 180 * k, 463, n, 's') for k, n in enumerate(('dry', 'damp', 'salty damp', 'oiled'))))
put(U, 'setup.e2.1', title('Plain water or salt water') + ''.join(path(f'M{80 + 360 * k},300 Q{80 + 360 * k},420 {200 + 360 * k},420 Q{320 + 360 * k},420 {320 + 360 * k},300Z', '#eef6fa') + rect(100 + 360 * k, 330, 200, 36, '#bfe3f5' if k == 0 else '#d9ecf5', 8) + rect(150 + 360 * k, 306, 100, 14, '#8f8f98', 7) + lab(200 + 360 * k, 480, n) for k, n in enumerate(('wet with plain water', 'wet with salt water'))))
put(U, 'setup.e2.2', title('Oiled nail on damp tissue') + path('M180,330 Q180,430 400,430 Q620,430 620,330Z', '#eef6fa') + rect(220, 350, 360, 36, '#bfe3f5', 8) + rect(280, 324, 240, 18, '#f6c744', 9) + lab(400, 500, 'a thin coat of oil on the nail'))
put(U, 'setup.e2.3', title('Day five') + ''.join(rect(70 + 175 * k, 250, 140, 30, '#c4601f' if k in (1, 2) else '#8f8f98', 14) + (lab(140 + 175 * k, 330, 'rust') if k in (1, 2) else lab(140 + 175 * k, 330, 'no rust')) + lab(140 + 175 * k, 210, n) for k, n in enumerate(('dry', 'damp', 'salty damp', 'oiled'))))
# ---------------- keys and kingdoms ----------------
U = 'sci.classification.keys-and-kingdoms.L4'
put(U, 'setup.e1.0', title('Eight seeds, biggest to smallest') + rect(60, 200, 680, 170, WHITE, 24) + ''.join(el(120 + 85 * k, 285, 36 - 3.5 * k, 26 - 2.5 * k, c) for k, c in enumerate(('#c4401f', '#d9b878', '#a9794a', '#e8c88a', '#7a4f2a', '#8fae5a', '#4a3a2a', '#d4a84a'))) + lab(400, 450, 'seeds in a row, side by side'))
put(U, 'setup.e1.1', title('A paper key') + rect(300, 90, 200, 50, '#ffe9a8', 8) + lab(400, 123, 'question') + ''.join(arrow(400 + 100 * s, 140, 400 + 170 * s, 230) for s in (-1, 1)) + ''.join(rect(x, 230, 130, 50, '#ffe9a8', 8) + lab(x + 65, 263, 'question') for x in (130, 540)) + ''.join(arrow(x, 280, x + dx, 360) for x, dx in ((195, -60), (195, 60), (605, -60), (605, 60))) + ''.join(rect(x, 360, 100, 50, '#c9e8a0', 8) + lab(x + 50, 393, 'name') for x in (80, 220, 490, 630)) + lab(400, 500, 'every question has two arrows').replace('every', 'every'))
put(U, 'setup.e2.2', title('Counting answers per seed') + table(150, 100, 166, 52, [('seed', 'key A', 'key B')] + [(f'seed {k}', '', '') for k in range(1, 8)] + [('total', '', '')]))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
