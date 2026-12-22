"""Code-drawn set-up cards and 'spot it' pictures (batch h511) for Science units: flat shapes, bold outline.
python3 app/build/drawings_py/map_h511.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, PAPER, SKIN, GREY, LGREY = '#ffffff', '#fffdf5', '#e9b48a', '#9aa0b4', '#d9dce6'
RED, ORG, YEL, BLUE, GREEN, BROWN, CLAY = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#a0693a', '#c8754a'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def rect(x, y, w, h, fill, sw=4, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, col=INK): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def title(s): return f'<text x="400" y="40" text-anchor="middle" class="t">{s}</text>'
def arrow(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w * 2
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}"/>'
def table_grid(x, y, colw, rowh, nrows, head='#dfe9f7'):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, W, 4) + rect(x, y, w, rowh, head, 4); cx = x; cols = []
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        cols.append(cx + cw / 2); cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    return b, cols
def tick(x, y, s=1): return pth(f'M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}', 'none', 7 * s, '#2a9d5c')
def table_surface(): return rect(0, 480, 800, 120, '#d9b98c', 0) + ln(0, 480, 800, 480, INK, 4)
def card(x, y, w, h, fill=W, rot=0): return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">' + rect(x, y, w, h, fill, 3.5, 6) + '</g>'

# ---- sci.mind.brain-and-nerves.L5 setup.ch1.2: score table
b, cols = table_grid(110, 110, [190, 190, 190], 80, 5)
b += ''.join(plain(c, 162, 'Score ' + s, 30, w=800) for c, s in zip(cols, '012'))
b += ''.join(plain(c, 130 + 80 * r + 62, '', 30) for r in range(1, 5) for c in cols)
put('sci.mind.brain-and-nerves.L5', 'setup.ch1.2', b + title('Draw a table with three columns'))

# ---- sci.mind.sense-of-self.L5 setup.a2.2: number line with three dots
b = ln(100, 330, 700, 330, INK, 6) + arrow(690, 330, 730, 330, INK, 6)
for i in range(1, 7):
    x = 100 + (i - 1) * 110; b += ln(x, 310, x, 350, INK, 5) + plain(x, 400, i, 34, w=800)
for i in (2, 3, 5): b += circ(100 + (i - 1) * 110, 330, 17, RED, 4)
b += txt(400, 500, 'each dot is one answer', 26)
put('sci.mind.sense-of-self.L5', 'setup.a2.2', b + title('A number line from 1 to 6'))

# ---- sci.patterns-symmetry.fractals-and-spirals.L3 spot.3: pulli kolam (dots + one looping white line) on a step
b = rect(0, 0, 800, 600, '#4a4f63', 0) + ''.join(ln(0, y, 800, y, '#5b6076', 2) for y in range(80, 600, 70))
cx, cy, g = 400, 310, 62
rows = [(-2, [0]), (-1, [-1, 0, 1]), (0, [-2, -1, 0, 1, 2]), (1, [-1, 0, 1]), (2, [0])]
dots = [(cx + c * g, cy + r * g) for r, cs in rows for c in cs]
# loop: a rounded diamond outline outside the dots, then a smaller one inside weaving round the middle dot
loop = f'M{cx},{cy-2*g-34} Q{cx+g*1.4},{cy-g*1.4} {cx+2*g+34},{cy} Q{cx+g*1.4},{cy+g*1.4} {cx},{cy+2*g+34} Q{cx-g*1.4},{cy+g*1.4} {cx-2*g-34},{cy} Q{cx-g*1.4},{cy-g*1.4} {cx},{cy-2*g-34}Z'
b += f'<path d="{loop}" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
inner = f'M{cx},{cy-g-22} Q{cx+g*.7},{cy-g*.7} {cx+g+22},{cy} Q{cx+g*.7},{cy+g*.7} {cx},{cy+g+22} Q{cx-g*.7},{cy+g*.7} {cx-g-22},{cy} Q{cx-g*.7},{cy-g*.7} {cx},{cy-g-22}Z'
b += f'<path d="{inner}" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
b += ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffd84a"/>' for x, y in dots)
b += txt(400, 560, 'white kolam powder: dots with a line looping round them', 22)
put('sci.patterns-symmetry.fractals-and-spirals.L3', 'spot.3', b + title('A kolam at the doorstep'))

# ---- sci.planet-earth.soil-and-crops.L5 setup.g1.0: pile of cards with crop names face up
names = ['rice', 'wheat', 'maize', 'ragi', 'jowar', 'bajra', 'cotton', 'sugarcane', 'tea', 'jute', 'gram']
import random
rnd = random.Random(5)
b = ''
spots = [(130, 150), (300, 130), (470, 150), (600, 140), (200, 250), (380, 240), (540, 260), (110, 340), (290, 360), (470, 350), (640, 340)]
for i, (x, y) in enumerate(spots):
    b += card(x - 50, y - 36, 100, 72, '#f7f2e0', rnd.uniform(-14, 14)) + plain(x, y + 8, names[i], 22 if len(names[i]) < 8 else 18, w=700)
b += txt(400, 500, 'a pile of cards, one crop on each, all face up', 24)
put('sci.planet-earth.soil-and-crops.L5', 'setup.g1.0', b + title('The pile of crop cards'))

# ---- sci.plants.photosynthesis.L3 spot.6: clay stove (chulha) with grey ash
b = table_surface()
b += pth('M200,480 L230,300 Q400,250 570,300 L600,480Z', CLAY, 4)
b += pth('M240,300 Q400,250 560,300', '#b8643c', 4) + elp(400, 300, 150, 34, '#6a4a3a', 4)
b += elp(400, 306, 118, 22, '#8d8d98', 3)
b += ''.join(circ(x, y, r, '#b9bac4', 2) for x, y, r in ((340, 300, 9), (380, 310, 12), (430, 300, 10), (460, 312, 9), (400, 296, 7)))
b += pth('M300,480 Q300,400 400,400 Q500,400 500,480Z', '#4a3a3a', 4) + elp(400, 470, 80, 12, '#c9c9d4', 3) + circ(360, 468, 6, '#b9bac4', 2) + circ(420, 470, 8, '#b9bac4', 2)
b += txt(400, 560, 'ash: what is left after the wood has burned', 22) + txt(650, 250, 'grey ash', 22, a='start') + arrow(645, 255, 520, 300, INK, 4)
put('sci.plants.photosynthesis.L3', 'spot.6', b + title('A clay stove and its ash'))

# ---- sci.states.expanding-when-hot.L5 spot.2: frozen bottle with bulge
b = table_surface()
bottle = 'M340,470 L340,250 Q340,210 370,190 L370,130 L430,130 L430,190 Q460,210 460,250 L460,470Z'
b += pth(bottle, '#d4ecf8', 4)
b += pth('M460,330 Q500,350 462,410', '#cde9f7', 4) + pth('M455,335 Q488,350 458,405', '#bfe3f5', 0)
b += rect(365, 100, 70, 34, BLUE, 4, 6)
for x in (370, 400, 430): b += ln(x, 300, x + 10, 440, W, 3)
b += txt(580, 380, 'bulge', 24, a='start') + arrow(575, 372, 495, 358, INK, 4)
b += txt(400, 560, 'a bottle of water that was left in the freezer', 22)
put('sci.states.expanding-when-hot.L5', 'spot.2', b + title('A frozen bottle with a bulge'))

# ---- sci.the-very-small.light-wave-or-packet.L4 setup.p1.3: glow sticker and solar calculator
b = table_surface()
b += rect(110, 380, 220, 100, '#2f3e5c', 4, 10) + pth('M110,480 L110,380', 'none', 0)
b += elp(220, 430, 80, 28, '#b5f26b', 3) + plain(220, 436, 'glow', 22, '#3f6b1a', w=700) + txt(220, 520, 'glow sticker', 22)
# solar calculator
b += rect(440, 280, 240, 190, '#c9ced9', 4, 14) + rect(465, 300, 190, 46, '#e8f1ff', 3.5, 5) + plain(640, 336, '0.', 30, a='end', w=700)
b += rect(465, 360, 190, 20, '#7a4a3a', 3, 3) + ''.join(ln(465 + k * 24, 360, 465 + k * 24, 380, '#c9a889', 2) for k in range(1, 8))
for r in range(3):
    for c in range(5): b += rect(468 + c * 38, 394 + r * 24, 30, 18, '#f7f7fb', 2.5, 4)
b += txt(560, 520, 'solar calculator', 22) + txt(730, 330, 'solar', 20, a='middle') + txt(730, 352, 'panel', 20, a='middle') + arrow(705, 358, 670, 370, INK, 3)
put('sci.the-very-small.light-wave-or-packet.L4', 'setup.p1.3', b + title('Two things that use light'))

# ---- sci.the-very-small.particle-zoo.L5 spot.3: comb lifting paper bits
b = table_surface()
b += rect(250, 120, 300, 40, '#e8793b', 4, 8) + ''.join(rect(262 + k * 18, 160, 8, 56, '#e8793b', 3, 3) for k in range(15))
for i, (x, y, r) in enumerate(((330, 270, -20), (400, 240, 15), (470, 285, 35), (370, 330, 10), (445, 335, -30))):
    b += f'<g transform="rotate({r} {x} {y})">' + rect(x - 12, y - 7, 24, 14, W, 3, 2) + '</g>'
b += ''.join(rect(300 + k * 40, 462, 22, 12, W, 3, 2) for k in range(4))
b += txt(400, 560, 'a plastic comb after combing dry hair lifts tiny bits of paper', 22)
b += arrow(400, 200, 400, 230, GREY, 4)
put('sci.the-very-small.particle-zoo.L5', 'spot.3', b + title('A comb and bits of paper'))

def ground(y=480, col='#d9b98c'): return rect(0, y, 800, 600 - y, col, 0) + ln(0, y, 800, y, INK, 4)

# ---- sci.what-is-life.cells-divide.L4 spot.5: potato with pale shoots from its eyes
b = ground(470, '#b99572')
b += elp(400, 360, 210, 110, '#c9a06a', 4, -6)
eyes = [(300, 330), (370, 300), (460, 320), (520, 370), (330, 410), (430, 410)]
shoots = [(-25, -90), (10, -110), (30, -80), (60, -60), (-60, -40), (20, -50)]
for (x, y), (dx, dy) in zip(eyes, shoots):
    d = f'M{x},{y} Q{x + dx * .3},{y + dy * .7} {x + dx},{y + dy}'
    b += elp(x, y, 15, 9, '#8d6a3e', 3) + pth(d, 'none', 12, INK) + pth(d, 'none', 6, '#f3efc9')
b += txt(400, 540, 'a potato kept a long time in a dark cupboard', 22) + txt(640, 210, 'pale shoots', 22) + arrow(640, 220, 560, 300, INK, 4)
put('sci.what-is-life.cells-divide.L4', 'spot.5', b + title('A potato with pale shoots'))

# ---- sci.changes.chemical-reactions.L5 spot.1: cut brinjal beside cut lemon
b = ground(470, '#d9b98c')
b += pth('M120,380 Q120,250 260,240 Q380,250 380,380 Q380,440 250,450 Q120,440 120,380Z', '#4b2a6b', 4)
fl = 'M140,385 Q140,268 258,258 Q362,268 362,385 Q362,425 250,432 Q140,425 140,385Z'
b += pth(fl, '#f0e8c0', 3) + pth(fl, 'none', 14, '#a8743a').replace('<path ', '<path stroke-opacity=".75" ')
b += ''.join(elp(x, y, 5, 3, '#d9c488', 1.5, r) for x, y, r in ((230, 320, 20), (260, 340, 80), (290, 320, 40), (250, 300, 10), (275, 365, 60), (225, 355, 0)))
b += pth('M240,240 L228,205 L270,205 L262,240', GREEN, 4)
b += circ(560, 350, 100, '#f6d84a', 4) + circ(560, 350, 82, '#fbeb8a', 3)
for k in range(8):
    a = k * math.pi / 4 + .2; b += ln(560, 350, 560 + 80 * math.cos(a), 350 + 80 * math.sin(a), '#f6d84a', 4)
b += circ(560, 350, 9, '#f6d84a', 3)
b += txt(250, 505, 'cut brinjal: edges gone brown', 21) + txt(560, 505, 'cut lemon', 21)
put('sci.changes.chemical-reactions.L5', 'spot.1', b + title('Two cut things on a board'))

# ---- sci.changes.fire.L3 spot.4: black smudge on a white wall above a brass lamp
b = rect(0, 0, 800, 600, '#f4f0e6', 0) + ground(470, '#cdbf9f')
b += '<ellipse cx="400" cy="190" rx="75" ry="100" fill="#3a3a44" fill-opacity=".85"/><ellipse cx="400" cy="210" rx="45" ry="70" fill="#1f2440" fill-opacity=".8"/><ellipse cx="400" cy="150" rx="55" ry="60" fill="#6b6b78" fill-opacity=".45"/>'
b += pth('M330,470 L345,430 L455,430 L470,470Z', '#d9a63a', 4) + pth('M360,430 Q400,370 440,430Z', '#d9a63a', 4)
b += pth('M420,415 Q470,400 490,375 Q485,415 440,430Z', '#d9a63a', 4) + pth('M488,378 Q472,348 488,318 Q504,348 488,378Z', '#ffb400', 3)
b += txt(400, 545, 'black soot on the wall above a brass lamp', 22) + txt(610, 180, 'soot smudge', 22, a='start') + arrow(605, 185, 490, 190, INK, 4)
put('sci.changes.fire.L3', 'spot.4', b + title('Soot above the lamp'))

# ---- sci.chemistry.acids-and-bases.L3 spot.2: clay pot of thick white curd with a spoon
b = ground(470, '#d9b98c')
b += pth('M230,300 Q215,470 400,470 Q585,470 570,300Z', CLAY, 4) + elp(400, 300, 170, 36, '#b8643c', 4) + elp(400, 303, 150, 28, '#fbf8ee', 3)
b += pth('M240,360 Q400,390 560,360', 'none', 3, '#a95c36')
b += '<g transform="rotate(25 430 250)">' + rect(424, 150, 14, 130, '#c9ced9', 3.5, 6) + elp(431, 128, 26, 32, '#c9ced9', 3.5) + '</g>'
b += txt(400, 530, 'thick white curd in a clay pot, with a spoon', 22)
put('sci.chemistry.acids-and-bases.L3', 'spot.2', b + title('Curd in a clay pot'))

# ---- sci.community.festivals.L3 spot.4: wall calendar with several dates circled in red
b = rect(0, 0, 800, 600, '#e9efe4', 0)
b += rect(160, 70, 480, 470, W, 4, 6) + rect(160, 70, 480, 70, '#c0584a', 4, 6) + plain(400, 118, 'Month', 34, W, w=800)
b += circ(280, 64, 9, GREY, 3) + circ(520, 64, 9, GREY, 3)
for i, d in enumerate('MTWTFSS'): b += plain(196 + i * 68, 172, d, 20, w=800)
n = 1; circled = {5, 12, 13, 20, 26}
for r in range(5):
    for c in range(7):
        if n > 31: break
        x, y = 196 + c * 68, 218 + r * 62
        b += plain(x, y + 8, n, 24)
        if n in circled: b += f'<ellipse cx="{x}" cy="{y}" rx="26" ry="23" fill="none" stroke="{RED}" stroke-width="5" transform="rotate(-8 {x} {y})"/>'
        n += 1
b += txt(400, 575, 'a wall calendar with some dates circled in red', 22)
put('sci.community.festivals.L3', 'spot.4', b + title('Circled dates').replace('y="40"', 'y="38"'))

# ---- sci.community.festivals.L4 setup.a3.0: eight strips of paper in a column
b = ground(520, '#d9b98c') + rect(0, 0, 800, 520, '#efe3c8', 0)
cols = ['#f8d36b', '#9ad0f0', '#f2a1a1', '#b8e0a0', '#f8d36b', '#9ad0f0', '#f2a1a1', '#b8e0a0']
for k in range(8): b += rect(180, 50 + k * 56, 440, 44, cols[k], 3.5, 3)
b += plain(400, 566, 'eight strips of paper, one above the next', 22)
put('sci.community.festivals.L4', 'setup.a3.0', b)

# ---- sci.environment.conservation.L3 spot.6: steel bowl of water in the shade outside a shop
b = rect(0, 0, 800, 600, '#f1ead8', 0) + rect(60, 80, 680, 340, '#e7c9a0', 0)
b += ''.join(rect(60 + k * 85, 80, 85, 60, '#4aa3df' if k % 2 else W, 3) for k in range(8))
b += rect(110, 140, 580, 280, '#c9a778', 4) + rect(150, 170, 500, 210, '#7a5a3a', 4)
b += rect(0, 420, 800, 180, '#b3b0a6', 0) + ln(0, 420, 800, 420, INK, 4)
b += '<polygon points="60,420 740,420 800,520 0,520" fill="#6b6f80" fill-opacity=".35"/>'
b += elp(400, 470, 100, 24, '#eef0f4', 4) + pth('M300,470 Q310,520 400,522 Q490,520 500,470', '#c9ced9', 4) + elp(400, 472, 86, 17, '#8fc7ee', 3)
b += txt(400, 585, 'a steel bowl of water, in the shade outside a shop', 22)
put('sci.environment.conservation.L3', 'spot.6', b)

# ---- sci.forces.direction-and-size.L5 spot.4: boat crossing a river, path slants downstream (view from above)
b = rect(0, 0, 800, 600, '#cfe8b8', 0) + rect(0, 130, 800, 340, '#9fd0ee', 0) + ln(0, 130, 800, 130, INK, 4) + ln(0, 470, 800, 470, INK, 4)
for y in (200, 300, 400): b += arrow(560, y, 700, y, '#4a86b8', 4)
b += txt(720, 250, 'river flows', 20, '#2a5f8a', 'end') + txt(720, 274, 'this way', 20, '#2a5f8a', 'end')
b += ln(180, 440, 180, 180, GREY, 3, '10 8') + f'<path d="M180,440 Q260,330 420,170" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 10"/>'
b += '<g transform="translate(180 440)">' + pth('M-24,0 Q-24,-50 0,-70 Q24,-50 24,0Z', '#f6c744', 4) + '</g>'
b += txt(120, 250, 'where the boat points', 19, '#5a6078', 'middle') + txt(360, 300, 'where it goes', 20, RED, 'start', 700)
b += txt(400, 560, 'a boat crossing a river: its path slants downstream', 22)
put('sci.forces.direction-and-size.L5', 'spot.4', b + title('A boat on a river'))

# ---- sci.forces.normal-force.L4 setup.a4.2: ruler beside two dents of different depths (side view)
b = ground(500, '#d9b98c')
top = 'M100,330 L240,330 Q260,330 270,370 Q300,420 330,370 Q340,330 360,330 L450,330 Q470,330 478,350 Q510,376 542,350 Q550,330 570,330 L700,330'
b += pth(top + ' L700,500 L100,500Z', '#e8a0b0', 4)
b += rect(60, 250, 680, 34, '#f6e08a', 4) + ''.join(ln(80 + k * 20, 250, 80 + k * 20, 262 if k % 5 else 272, INK, 2.5) for k in range(33))
b += txt(300, 220, 'dent A', 22) + txt(510, 220, 'dent B', 22) + ln(300, 228, 300, 246, INK, 2) + ln(510, 228, 510, 246, INK, 2)
b += txt(400, 560, 'a ruler laid across the clay, beside two dents', 22)
put('sci.forces.normal-force.L4', 'setup.a4.2', b + title('Measure how deep each dent is'))

# ---- sci.materials.using-materials.L3 spot.0: clay surahi with beads of water outside
b = ground(500, '#d9b98c')
body = 'M360,500 Q300,500 292,400 Q290,330 345,290 Q362,270 372,230 L372,150 L428,150 L428,230 Q438,270 455,290 Q510,330 508,400 Q500,500 440,500Z'
b += pth(body, CLAY, 4) + elp(400, 146, 36, 10, '#b8643c', 4) + pth('M330,330 Q400,350 470,330', 'none', 3, '#a95c36')
b += pth('M372,170 Q300,170 296,260 Q300,330 345,295', 'none', 12, INK) + pth('M372,170 Q300,170 296,260 Q300,330 345,295', 'none', 5, CLAY)
for x, y in ((350, 380), (420, 400), (465, 360), (380, 450), (330, 430), (440, 455), (400, 340), (480, 410)):
    b += f'<path d="M{x},{y - 11} Q{x + 8},{y} {x},{y + 7} Q{x - 8},{y} {x},{y - 11}Z" fill="#bfe3f5" stroke="{INK}" stroke-width="2"/>'
b += txt(400, 550, 'a clay surahi with drops of water on the outside', 22)
put('sci.materials.using-materials.L3', 'spot.0', b + title('Water drops on a surahi'))

# ---- sci.weather.weather.L3 spot.6: phone with weather app for Chennai
b = rect(270, 50, 260, 520, '#2b2f45', 4, 28) + rect(285, 90, 230, 440, '#cfe6fb', 3, 8)
b += plain(400, 135, 'Chennai', 30, w=800) + plain(400, 165, 'Today', 19, '#4a5a78')
b += circ(375, 235, 30, '#ffd84a', 3) + elp(410, 255, 42, 24, W, 3) + circ(385, 245, 22, W, 3) + circ(425, 240, 22, W, 3) + elp(408, 258, 44, 18, W, 0)
for k, y in enumerate((340, 400, 460)):
    b += plain(310, y + 7, ('Tue', 'Wed', 'Thu')[k], 20, a='start', w=700)
    if k == 0: b += circ(440, y, 15, '#ffd84a', 3)
    if k == 1: b += elp(440, y, 20, 12, W, 3)
    if k == 2: b += elp(440, y - 4, 20, 12, '#b9c4d6', 3) + ''.join(ln(430 + j * 10, y + 10, 427 + j * 10, y + 22, BLUE, 3) for j in range(3))
    b += ln(300, y + 28, 500, y + 28, '#a9c4e0', 2)
b += circ(400, 556, 6, '#6a6f8a', 2)
put('sci.weather.weather.L3', 'spot.6', b)

# ---- sci.weather.natural-events.L4 setup.a1.1: packed bag with a card list tied to the handle
b = ground(500, '#d9b98c')
b += pth('M240,500 L260,260 L540,260 L560,500Z', '#4a8a5a', 4) + pth('M330,262 Q330,150 400,150 Q470,150 470,262', 'none', 14, INK) + pth('M330,262 Q330,150 400,150 Q470,150 470,262', 'none', 7, '#4a8a5a')
b += rect(280, 330, 240, 50, '#3a7248', 3, 6) + ln(400, 330, 400, 380, INK, 3)
b += f'<g transform="rotate(8 600 290)">' + ln(464, 205, 590, 228, INK, 3) + rect(550, 220, 130, 170, W, 4, 6)
for k in range(5): b += rect(566, 245 + k * 28, 14, 14, W, 2.5, 2) + ln(590, 252 + k * 28, 662, 252 + k * 28, '#9aa0b4', 3)
b += tick(573, 252) + tick(573, 280) + '</g>'
b += txt(400, 550, 'a packed bag with a list on a card tied to the handle', 22)
put('sci.weather.natural-events.L4', 'setup.a1.1', b + title('The packed bag'))

# ---- sci.animal-behaviour.born-knowing.L5 setup.a2.0: a rectangle on squared paper with squares shaded
b = rect(120, 70, 560, 440, W, 4)
for k in range(1, 14): b += ln(120 + k * 40, 70, 120 + k * 40, 510, '#a9c4e0', 2)
for k in range(1, 11): b += ln(120, 70 + k * 40, 680, 70 + k * 40, '#a9c4e0', 2)
b += ''.join(f'<rect x="{240 + c * 40}" y="{190 + r * 40}" width="40" height="40" fill="#f6c744" fill-opacity=".85" stroke="#a9c4e0" stroke-width="2"/>' for r in range(4) for c in range(6))
b += f'<rect x="240" y="190" width="240" height="160" fill="none" stroke="{INK}" stroke-width="5"/>'
b += txt(400, 548, 'a rectangle drawn on squared paper, its squares shaded', 22)
put('sci.animal-behaviour.born-knowing.L5', 'setup.a2.0', b)

# ---- sci.sky.stars-and-galaxies.L5 setup.a3.1: a white light spot on the card
b = ground(500, '#d9b98c') + rect(0, 0, 800, 500, '#2f3e5c', 0)
b += poly([(180, 470), (240, 150), (640, 150), (580, 470)], '#e8e0c8', 4)
b += '<circle cx="410" cy="310" r="110" fill="#fffbe0" fill-opacity=".35"/><circle cx="410" cy="310" r="70" fill="#fffbe0" fill-opacity=".6"/>' + circ(410, 310, 36, W, 3)
b += txt(400, 550, 'a bright white spot of light on the card', 22) + plain(700, 100, 'light', 22, W) + ''.join(arrow(700, 110, 640 - k * 30, 250 - k * 0, '#ffd84a', 3) for k in range(0)) + arrow(690, 120, 500, 270, '#ffd84a', 4)
put('sci.sky.stars-and-galaxies.L5', 'setup.a3.1', b)

# ---- sci.water.saving-water.L5 setup.a3.0: tub with a staircase of books against one wall
b = ground(520, '#d9b98c')
b += rect(140, 150, 520, 370, '#cfd6e2', 4, 10) + rect(160, 330, 480, 170, '#8fc7ee', 0)
b += pth('M160,330 Q200,318 240,330 T320,330 T400,330 T480,330 T560,330 T640,330', 'none', 4, '#5aa3d8')
for k, (x, w, c) in enumerate(((160, 220, '#c0584a'), (160, 160, '#4a8a5a'), (160, 100, '#e8a53a'))):
    b += rect(x, 470 - k * 50, w, 50, c, 4, 2)
b += txt(400, 590, 'a tub with a staircase of books against one wall', 22)
put('sci.water.saving-water.L5', 'setup.a3.0', b + title('A tub and a stair of books'))

# ---- sci.waste.reduce-reuse-recycle.L4 setup.ch1.0: newspaper bag with a flat bottom
b = ground(500, '#d9b98c')
b += poly([(230, 500), (230, 220), (500, 220), (500, 500)], '#e6e2d6', 4) + poly([(500, 220), (580, 190), (580, 470), (500, 500)], '#d3cfc2', 4)
rows = ''.join(ln(246, 244 + k * 22, 484, 244 + k * 22, '#8d8d98', 5 if k % 4 else 9) for k in range(11))
b += rows + rect(300, 250, 90, 70, '#c9ced9', 2, 2)
b += pth('M290,220 Q290,130 365,130 Q440,130 440,220', 'none', 12, INK) + pth('M290,220 Q290,130 365,130 Q440,130 440,220', 'none', 6, '#e6e2d6')
b += poly([(230, 500), (500, 500), (580, 470), (310, 470)], '#bdb8aa', 4)
b += txt(400, 550, 'a bag folded from newspaper, with a flat bottom', 22)
put('sci.waste.reduce-reuse-recycle.L4', 'setup.ch1.0', b)

# ---- sci.how-we-know.fair-tests.L3 spot.3: printed cricket scorecard (rows and columns)
b = rect(110, 50, 580, 500, W, 4, 6)
b += plain(400, 98, 'Scorecard', 34, w=800) + ln(130, 118, 670, 118, INK, 4)
tb, cols = table_grid(130, 140, [230, 100, 100, 100], 46, 8)
b += tb + ''.join(plain(c, 172, h, 20, w=800) for c, h in zip(cols, ('Batter', 'Runs', 'Balls', 'Fours')))
for r in range(7): b += plain(140, 140 + 46 * (r + 1) + 31, f'Player {r + 1}', 20, a='start', w=500)
b += txt(400, 585, 'a printed scorecard: names down the side, numbers in columns', 21)
put('sci.how-we-know.fair-tests.L3', 'spot.3', b)

# ---- sci.microorganisms.microbes-everywhere.L4 setup.a1.1: hair beside a ruler with millimetre marks
b = ground(500, '#d9b98c')
b += rect(80, 330, 640, 70, '#f6e08a', 4) + ''.join(ln(100 + k * 20, 330, 100 + k * 20, 350 if k % 5 else 362, INK, 2.5) for k in range(31))
b += ''.join(plain(100 + k * 100, 392, k * 5, 17, w=700) for k in range(7)) + txt(700, 320, 'mm', 20, INK, 'end', 700)
b += pth('M110,285 Q200,262 300,288 T480,282 T680,290', 'none', 5, '#3a2a22') + txt(400, 235, 'a hair, lying along the ruler', 22)
b += txt(400, 560, 'a hair lying beside a ruler with millimetre marks', 22)
put('sci.microorganisms.microbes-everywhere.L4', 'setup.a1.1', b + title('Hair and ruler'))

# ---- sci.mind.brain-habits.L4 setup.a2.2: marble rolling along a deep groove in flour (view from above)
b = rect(60, 80, 680, 440, '#cfd6e2', 4, 14) + rect(90, 105, 620, 390, '#fbf8ee', 3, 8)
b += pth('M130,420 Q260,150 400,300 T670,180', 'none', 30, '#d9d2bd') + pth('M130,420 Q260,150 400,300 T670,180', 'none', 22, '#e8e2cc')
b += circ(300, 205, 22, '#4aa3df', 4) + pth('M296,196 q5,-6 10,-2', 'none', 3, W)
b += arrow(330, 250, 380, 290, INK, 4)
b += txt(400, 560, 'a marble rolling along a deep groove in flour', 22)
put('sci.mind.brain-habits.L4', 'setup.a2.2', b + title('Marble in the groove'))

# ---- sci.order-chaos.zero-sum.L4 setup.a1.2: big sheet with three columns and strips in each
b = rect(80, 70, 640, 460, W, 4, 4) + ln(293, 70, 293, 530, INK, 4) + ln(507, 70, 507, 530, INK, 4)
cc = ['#f8d36b', '#9ad0f0', '#f2a1a1']
for c, n in enumerate((5, 3, 4)):
    for k in range(n): b += rect(110 + c * 214, 100 + k * 76, 150, 52, cc[c], 3.5, 3)
b += txt(400, 575, 'one big sheet, three columns, strips of paper in each', 22)
put('sci.order-chaos.zero-sum.L4', 'setup.a1.2', b)

# ---- sci.patterns-symmetry.fractals-and-spirals.L4 spot.7: coil of coir rope with equal gaps between turns
b = ground(520, '#c9b48a') + rect(0, 0, 800, 520, '#c9b48a', 0)
d = ''.join(f'{"M" if k == 0 else "L"}{400 + (30 + 11 * t / 6.283) * 1.0 * math.cos(t) * 1.75 + 0:.1f},{290 + (30 + 11 * t / 6.283) * math.sin(t) * 1.15:.1f} ' for k, t in enumerate([i * 0.08 for i in range(0, 330)]))
d = ''.join(f'{"M" if k == 0 else "L"}{400 + (22 + 8.4 * t) * math.cos(t) * 1.45:.1f},{290 + (22 + 8.4 * t) * math.sin(t) * 1.0:.1f} ' for k, t in enumerate([i * 0.08 for i in range(0, 330)]))
b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#b07a46" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#7a4e2a" stroke-width="22" stroke-dasharray="3 10" stroke-linecap="butt"/>'
b += txt(400, 560, 'a coil of coir rope: the gaps between the turns stay equal', 22)
put('sci.patterns-symmetry.fractals-and-spirals.L4', 'spot.7', b)

# ---- sci.planet-earth.volcanoes-and-earthquakes.L5 spot.2: tall glass tower beside a small two-storey shop
b = ground(500, '#b3b0a6') + rect(0, 0, 800, 500, '#dff0fa', 0)
b += rect(130, 60, 250, 440, '#8fc7ee', 4)
for r in range(14):
    for c in range(5): b += rect(146 + c * 46, 76 + r * 30, 38, 22, '#cfe9f8', 2)
b += rect(480, 330, 220, 170, '#e8c9a0', 4) + rect(480, 330, 220, 14, '#c0584a', 4)
for c in range(2): b += rect(505 + c * 95, 358, 70, 44, '#cfe9f8', 3)
b += rect(500, 425, 180, 75, '#7a5a3a', 3) + rect(520, 440, 70, 60, '#cfe9f8', 3) + rect(610, 440, 50, 60, '#4aa3df', 3)
b += txt(255, 545, 'tall glass tower', 21) + txt(590, 545, 'small two-storey shop', 21)
put('sci.planet-earth.volcanoes-and-earthquakes.L5', 'spot.2', b)

# ---- sci.patterns-symmetry.symmetry-in-nature.L3 setup.a3.2: opened paper snowflake with six matching arms
b = rect(0, 0, 800, 600, '#2f5f8a', 0)
cx, cy = 400, 300
arm = ''
for k in range(6):
    a = k * 60
    arm += f'<g transform="rotate({a} {cx} {cy})"><path d="M{cx},{cy} L{cx - 22},{cy - 80} L{cx - 14},{cy - 150} L{cx},{cy - 210} L{cx + 14},{cy - 150} L{cx + 22},{cy - 80}Z" fill="{W}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    arm += f'<path d="M{cx},{cy - 60} L{cx - 30},{cy - 120} L{cx},{cy - 100} L{cx + 30},{cy - 120}Z" fill="#2f5f8a" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    arm += f'<circle cx="{cx}" cy="{cy - 160}" r="9" fill="#2f5f8a" stroke="{INK}" stroke-width="2.5"/></g>'
b += arm + circ(cx, cy, 22, W, 3.5)
b += plain(400, 570, 'the opened paper snowflake: six matching arms', 22, W)
put('sci.patterns-symmetry.symmetry-in-nature.L3', 'setup.a3.2', b)

# ---- sci.planet-earth.soil-and-crops.L5 setup.p1.2: a small cup watering both bottles on a windowsill
b = rect(0, 0, 800, 600, '#dff0fa', 0) + rect(60, 40, 680, 420, '#cfe9f8', 5) + ln(400, 40, 400, 460, INK, 5)
b += rect(30, 460, 740, 40, '#f4efe4', 4) + rect(30, 500, 740, 100, '#e0d6c0', 0) + ln(30, 500, 770, 500, INK, 4)
def bottle(x, soil):
    return (rect(x - 55, 330, 110, 130, '#d4ecf8', 4, 8) + rect(x - 55, 390, 110, 70, soil, 0) + rect(x - 55, 330, 110, 130, 'none', 4, 8)
            + ln(x - 55, 390, x + 55, 390, INK, 2.5, '6 5'))
b += bottle(250, '#7a5a3a') + bottle(550, '#a9825a')
b += '<g transform="rotate(-22 400 200)">' + pth('M350,160 L360,240 L440,240 L450,160Z', '#e8793b', 4) + elp(400, 160, 50, 10, '#f2a56a', 3) + '</g>'
for k, x in enumerate((330, 345, 360)): b += f'<path d="M{x - 20},{250 + k * 12} q4,-9 8,0 q-4,6 -8,0Z" fill="#8fc7ee" stroke="{INK}" stroke-width="2"/>'
b += txt(400, 555, 'one small cup, watering both bottles in turn', 22) + txt(250, 322, 'bottle 1', 20) + txt(550, 322, 'bottle 2', 20)
put('sci.planet-earth.soil-and-crops.L5', 'setup.p1.2', b)

# ---- sci.plants.new-plants-without-seeds.L5 setup.ch2.1: grid with red, blue and green squares in blocks
b = ''
colr = {'r': '#e8593b', 'b': '#4aa3df', 'g': '#5fae4a'}
layout = ['rrrrbbbb', 'rrrrbbbb', 'rrrrbbbb', 'ggggbbbb', 'ggggrrrr', 'ggggrrrr']
for r, row in enumerate(layout):
    for c, ch in enumerate(row): b += rect(150 + c * 62, 70 + r * 62, 62, 62, colr[ch], 3)
b += txt(400, 530, 'a grid of squares: red, blue and green, in blocks', 22)
put('sci.plants.new-plants-without-seeds.L5', 'setup.ch2.1', b)

# ---- sci.plants.water-transport.L3 spot.4: banana stem cut across, many small dots
b = rect(0, 0, 800, 600, '#e8dfc8', 0)
b += elp(400, 300, 220, 210, '#6f9a4a', 4) + elp(400, 300, 195, 185, '#e8eed0', 3)
import random as _r
rn = _r.Random(3)
for ring, (rad, n) in enumerate(((60, 8), (110, 16), (155, 24))):
    for k in range(n):
        a = k * 2 * math.pi / n + ring * .3; b += circ(400 + rad * math.cos(a) * 1.0, 300 + rad * math.sin(a) * .95, 7 if ring else 6, '#b9c98a', 2)
b += circ(400, 300, 8, '#b9c98a', 2)
b += txt(400, 565, 'a banana stem cut across: many small dots in the cut face', 22)
put('sci.plants.water-transport.L3', 'spot.4', b)

# ---- sci.the-very-small.atoms.L3 spot.5: a sunbeam through a window full of floating dust
b = rect(0, 0, 800, 600, '#4a4f63', 0)
b += rect(40, 60, 190, 250, '#3a3f52', 4) + rect(60, 80, 150, 210, '#fff6c8', 3) + ln(135, 80, 135, 290, INK, 4) + ln(60, 185, 210, 185, INK, 4)
b += '<polygon points="210,100 240,100 700,470 520,540" fill="#fff3a0" fill-opacity=".38"/><polygon points="210,230 240,230 700,520 600,570" fill="#fff3a0" fill-opacity=".25"/>'
r = _r.Random(11)
for _ in range(70):
    t = r.random(); x = 260 + t * 400 + r.uniform(-50, 50); y = 150 + t * 340 + r.uniform(-60, 70)
    if y > 100: b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice((2, 2, 3, 4))}" fill="#fffbe0"/>'
b += plain(400, 575, 'a sunbeam through a window, with dust floating in it', 22, W)
put('sci.the-very-small.atoms.L3', 'spot.5', b)

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
