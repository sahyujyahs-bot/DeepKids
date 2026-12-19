"""Code-drawn diagrams for Science L5 units: states of matter (evaporation, expanding, floating, gas laws, liquids, particles,
phase maps, properties of water, solids-liquids-gases) and the story of the universe (dark matter, fate).
python3 app/build/drawings_py/l45_h335.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WATER = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#7cc4ee'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def hot(x, y, rows=3):  # steam/heat squiggles rising
    return ''.join(wl([(x + 34 * k + 6 * math.sin(i / 9 + k), y - i) for i in range(0, 60, 4)], '#b9c4d0', 4) for k in range(rows))
def tumbler(x, y, w=120, h=170, fill=WATER, level=.75):
    top = y; bw = w * .78; lv = y + h * (1 - level)
    return (f'<path d="M{x},{lv} L{x+(w-bw)/2},{y+h} L{x+(w+bw)/2},{y+h} L{x+w},{lv}Z" fill="{fill}"/>'
            f'<path class="o n" d="M{x},{top} L{x+(w-bw)/2},{y+h} L{x+(w+bw)/2},{y+h} L{x+w},{top}"/>')
def thermo(x, y, h, lv, col=RED, s=1):  # vertical thermometer, bulb at bottom (x,y = top-centre)
    b = rect(-9, 0, 18, h, '#fff', 9) + circ(0, h + 6, 18, col) + rect(-4, h * (1 - lv), 8, h * lv + 6, col, 3)
    return sc(b, x, y, s)
def beaker_dots(x, y, w, h, n, seed=1, r=6, cols=(BLUE,)):
    import random
    rnd = random.Random(seed); pts = []; tries = 0
    while len(pts) < n and tries < 4000:
        tries += 1; px = x + r + 4 + rnd.random() * (w - 2 * r - 8); py = y + r + 4 + rnd.random() * (h - 2 * r - 8)
        if all((px - a) ** 2 + (py - b) ** 2 > (2 * r + 3) ** 2 for a, b in pts): pts.append((px, py))
    return ''.join(circ(round(px), round(py), r, cols[k % len(cols)]) for k, (px, py) in enumerate(pts))
def scatter(x, y, w, h, n, seed=1, r=6, cols=(BLUE,)): return beaker_dots(x, y, w, h, n, seed, r, cols)
def cell(x, y, f='#e9f2e0'): return ''
def cloud(x, y, s=1, f='#dfe6ee'):
    return sc(circ(-30, 6, 24, f) + circ(0, -8, 32, f) + circ(34, 6, 26, f) + rect(-48, 6, 96, 24, f, 10), x, y, s)
def mark(x, y, r=7, col=BLUE): return circ(x, y, r, col)
def panel(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 12)

U = 'sci.states.'
# ================= evaporation-and-condensation =================
u = U + 'evaporation-and-condensation.L5'
body = title('Three kinds of water from the sky')
for i, (lab) in enumerate(('rain', 'snow', 'hail')):
    x = 30 + i * 255
    body += panel(x, 100, 240, 400, SKY if i < 2 else '#d9e4ee')
    body += cloud(x + 120, 160, 1.1, '#aebbc9')
    body += T(x + 120, 540, lab, 't')
    if i == 0:
        body += rect(x + 10, 400, 220, 90, '#6b6f7a', 4) + ''.join(thin(x + 40 + k * 70, 445, x + 70 + k * 70, 445, '#fff6e0', 5) for k in range(3))
        body += ''.join(thin(x + 40 + 36 * k, 215 + (k % 2) * 25, x + 30 + 36 * k, 245 + (k % 2) * 25, BLUE, 5) for k in range(6)) + ''.join(thin(x + 50 + 36 * k, 300 + (k % 2) * 30, x + 40 + 36 * k, 330 + (k % 2) * 30, BLUE, 5) for k in range(5))
    if i == 1:
        body += path(f'M{x+10},470 L{x+120},330 L{x+230},470Z', '#fff') + path(f'M{x+120},330 L{x+75},385 L{x+165},385Z', '#fff') + rect(x + 70, 410, 100, 60, '#c0724a', 4)
        body += ''.join(circ(x + 35 + 38 * k, 235 + (k * 37) % 120, 7, '#fff') for k in range(6))
    if i == 2:
        body += rect(x + 10, 440, 220, 50, '#6b6f7a', 4) + ''.join(circ(x + 40 + 36 * k, 205 + (k * 53) % 200, 9, '#fff') for k in range(6)) + ''.join(circ(x + 60 + 50 * k, 425, 10, '#fff') for k in range(4))
put(u, 'term.18', body)

# ================= expanding-when-hot =================
u = U + 'expanding-when-hot.L5'
def drop_particles(label_a, label_b):
    b = title(label_a)
    b += path('M200,130 C270,260 330,320 330,390 A130,130 0 0 1 70,390 C70,320 130,260 200,130Z', WATER)
    b += scatter(100, 280, 200, 180, 40, 3, 6, (BLUE, '#2f7fb8'))
    b += rect(430, 360, 340, 130, '#f0d9a0', 10) + scatter(440, 370, 320, 110, 90, 5, 4, ('#d9b46a', '#b98f45', '#e8c98a'))
    b += T(600, 340, 'a beach', 's') + T(200, 565, 'one drop', 's') + T(600, 565, 'fewer grains than particles', 's')
    return b
put(u, 'term.3', drop_particles('One drop: more particles', ''))
b = title('A hot cup warms the air')
b += rect(250, 300, 200, 190, '#fff', 20) + rect(262, 312, 176, 40, '#a9622e', 10) + path('M450,340 q70,0 70,50 q0,50 -70,50', 'none', 12) + T(350, 540, 'hot tea', 's')
b += hot(290, 290, 3)
for k, (x, y) in enumerate(((560, 180), (610, 280), (160, 200), (120, 330))): b += arrow(x - 40 if x > 400 else x + 40, y, x, y) if False else ''
b += arrow(470, 280, 610, 200) + arrow(230, 280, 110, 200) + T(640, 190, 'energy', 's') + T(110, 190, 'goes to air', 's')
put(u, 'term.6', b)
b = title('A litre is a volume')
b += path('M300,150 L280,500 L520,500 L500,150Z', '#e7f4fb') + path('M296,260 L280,500 L520,500 L504,260Z', WATER) + ''.join(thin(500 - 6, 150 + 55 * k + (0 if k else 0), 516, 150 + 55 * k, INK, 4) for k in range(1, 7))
b += T(590, 270, '1 L', 't') + thin(300, 262, 500, 262, INK, 4) + T(400, 560, 'this much space', 's')
put(u, 'term.8', b)
b = title('The tube is narrower than a hair')
b += T(400, 130, 'a hair', 't') + wl([(80 + i, 200 + 5 * math.sin(i / 40)) for i in range(0, 641, 6)], '#6b4a3a', 30)
b += T(400, 320, 'inside a thermometer tube', 't') + rect(80, 360, 640, 70, '#e7f4fb', 35) + rect(100, 391, 440, 8, RED, 3)
b += T(400, 490, 'the red line is thinner than the hair', 's')
put(u, 'term.10', b)
b = title('30 to 29: one degree colder')
b += thermo(220, 130, 300, .6, RED, 1) + T(220, 520, '30', 't') + thermo(560, 130, 300, .57, RED, 1) + T(560, 520, '29', 't') + arrow(300, 300, 480, 300) + T(390, 280, 'cools', 's') + T(390, 330, '1 degree', 's')
put(u, 'term.14', b)
b = title('A fever: 101 degrees F')
b += thermo(250, 110, 360, .8, RED, 1) + ''.join(thin(280, 170 + 40 * k, 310, 170 + 40 * k, INK, 3) for k in range(7))
b += T(340, 190, '102', 's', 'start') + T(340, 270, '101', 't', 'start') + T(340, 350, '100', 's', 'start') + T(340, 430, '99', 's', 'start')
b += arrow(560, 270, 470, 270) + T(630, 240, 'fever', 't') + T(630, 300, 'above 99', 's')
put(u, 'term.16', b.replace('<text class="t" x="340" y="270"', '<text class="t" x="340" y="270"'))
b = title('Melting ice is 273.15 kelvin')
b += rect(250, 220, 180, 180, '#d6f0fb', 24) + rect(270, 240, 70, 40, '#fff', 8) + path('M200,440 Q340,470 480,440 L470,470 L210,470Z', WATER) + drop(320, 430, 1) if False else ''
b += rect(230, 200, 190, 190, '#d6f0fb', 26) + rect(255, 225, 70, 40, '#fff', 8) + path('M170,400 Q325,440 480,400 L470,450 L180,450Z', WATER) + drop(250, 440, .9) 
b += rect(530, 150, 190, 250, '#fff', 16) + T(625, 230, '273.15', 't') + T(625, 280, 'kelvin', 's') + T(625, 340, '= 0 deg C', 's') + arrow(480, 280, 530, 280)
put(u, 'term.17', b)
b = title('Shake the thermometer down')
b += thermo(250, 90, 360, .35, RED, 1) + sc(thermo(0, 0, 360, .75, '#c9c9d0'), 400, 90, 1) + ''.join(thin(250 + k * 12, 520 + k * 0, 250 + k * 12, 520, INK, 1) for k in range(0))
b += curve('M300,260 Q330,220 300,180') if False else ''
b += wl([(540, 150), (560, 190), (540, 230), (560, 270), (540, 310)], ORG, 6) + T(620, 220, 'shake', 't') + T(620, 260, 'reading falls', 's') + T(250, 560, 'before', 's') + T(560, 480, 'then use', 's')
b = title('Shake the thermometer down') + thermo(150, 100, 340, .85, RED, 1) + T(150, 520, 'high', 's') + arrow(240, 280, 400, 280) + T(320, 250, 'shake', 't') + thermo(480, 100, 340, .3, RED, 1) + T(480, 520, 'low: ready', 's')
b += wl([(300, 300), (310, 330), (290, 360), (310, 390)], ORG, 5)
put(u, 'term.21', b)
b = title('A digital thermometer tip: thermistor')
b += rect(60, 240, 400, 90, '#e8ecf2', 20) + rect(460, 252, 190, 66, STEEL, 28) + rect(110, 262, 130, 46, '#c9e8c9', 6) + T(175, 295, '36.6', 's')
b += circ(610, 285, 14, '#a9622e') + thin(610, 285, 610, 400, INK, 3) + T(610, 440, 'thermistor', 't') + T(400, 520, 'its resistance changes with heat', 's') + T(550, 215, 'silver tip', 's')
put(u, 'term.22', b)
b = title('A thermocouple in a furnace')
b += rect(280, 300, 300, 200, '#8a4b2d', 10) + rect(310, 340, 240, 140, '#f28c28', 60) + ''.join(path(f'M{350+k*60},470 Q{335+k*60},420 {355+k*60},390 Q{380+k*60},430 {370+k*60},470Z', YEL) for k in range(3))
b += thin(200, 300, 430, 400, RED, 6) + thin(200, 320, 430, 410, BLUE, 6) + circ(430, 405, 10, '#fff') + rect(80, 260, 130, 90, '#fff', 10) + T(145, 315, '1200', 's') + T(145, 245, 'meter', 's') + T(430, 275, 'two metals joined', 's') + T(430, 555, 'furnace', 's')
put(u, 'term.23', b)
b = title('Forehead thermometer: reads infrared')
b += path('M120,300 L380,260 L400,330 L330,350 L320,440 L220,440 L230,330 L130,350Z', '#e8ecf2') + rect(240, 285, 90, 36, '#c9e8c9', 6) + T(285, 311, '36.6', 's')
b += ''.join(wl([(400 + i, 320 + k * 26 + 6 * math.sin(i / 8)) for i in range(0, 130, 5)], RED, 4) for k in range(-1, 2)) + path('M540,230 Q620,230 620,310 Q620,390 540,390Z', '#e7b98f')
b += T(480, 460, 'infrared', 's') + T(580, 430, 'skin', 's')
put(u, 'term.24', b)
b = title('Current flows from the cell to the bulb')
b += path('M200,200 L600,200 L600,420 L200,420Z', 'none', 6) + rect(300, 175, 60, 50, '#7ab648', 6) + T(330, 150, 'cell', 's') + circ(600, 310, 40, '#fff6a8') + T(690, 316, 'bulb', 's') + ''.join(thin(600 + math.cos(a) * 52, 310 + math.sin(a) * 52, 600 + math.cos(a) * 68, 310 + math.sin(a) * 68, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)])
b += arrow(440, 200, 530, 200) + arrow(600, 215, 600, 270) if False else ''
b += arrow(380, 200, 520, 200) + arrow(600, 360, 600, 410) if False else ''
b += arrow(400, 200, 500, 200) + arrow(420, 420, 320, 420)
b = b.replace(circ(600, 310, 40, '#fff6a8'), '<rect class="o" x="560" y="270" width="80" height="80" rx="40" fill="#fff6a8"/>' + '<path class="o n" d="M580,330 q10,-40 20,-10 q10,-30 20,10" />')
put(u, 'term.25', b)
b = title('Average of five readings')
vals = (36.5, 36.6, 36.7, 36.6, 36.6)
b += thin(100, 480, 700, 480, INK, 4)
for k, v in enumerate(vals):
    h = (v - 36.3) * 700; b += rect(130 + k * 110, 480 - h, 70, h, YEL, 4) + T(165 + k * 110, 510, str(v), 's')
b += dashed([(100, 480 - 0.3 * 700), (700, 480 - 0.3 * 700)], RED, 4) + T(400, 150, 'average = 36.6', 't')
put(u, 'term.32', b)
b = title('A microwave oven heats with microwaves')
b += rect(120, 180, 560, 300, '#e8ecf2', 16) + rect(150, 210, 330, 240, '#2a2f45', 8) + rect(500, 210, 150, 240, '#c9ced8', 8) + circ(575, 260, 22, '#fff') + circ(575, 330, 12, '#fff')
b += rect(250, 380, 130, 40, '#fff', 20) + rect(280, 345, 70, 40, '#e0b46a', 14) + ''.join(wl(sine(180 + 10 * k, 270 + k * 20, 90, 7, 24, k), '#ffd84a', 4) for k in range(3)) + T(400, 530, 'microwaves warm the food', 's')
put(u, 'term.36', b)

# ================= floating-and-sinking =================
u = U + 'floating-and-sinking.L5'
def sea(y=360, h=240, x=0, w=800): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{WATER}"/><path class="o n" d="M{x},{y} q{w/16},-14 {w/8},0 t{w/8},0 t{w/8},0 t{w/8},0 t{w/8},0 t{w/8},0 t{w/8},0 t{w/8},0"/>'
def hull(x, y, w=200, h=60, f='#a9622e'): return path(f'M{x},{y} L{x+w},{y} L{x+w-30},{y+h} L{x+30},{y+h}Z', f)
b = title('A spoon holds about 5 mL')
b += path('M200,380 Q200,300 300,300 Q400,300 400,380 Q400,440 300,440 Q200,440 200,380Z', STEEL) + path('M390,355 L640,330 L640,362 L395,395Z', STEEL) + path('M230,372 Q300,350 370,372 Q330,420 300,420 Q260,415 230,372Z', WATER)
b += T(300, 520, '1 teaspoon', 's') + T(620, 280, '5', 't') + T(620, 305, 'mL', 's') + T(300, 260, 'water', 's')
put(u, 'term.4', b)
b = title('A floating boat pushes water aside')
b += sea(330, 270) + hull(260, 270, 280, 110) + rect(380, 190, 8, 80, INK, 2) + path('M388,195 L460,230 L388,250Z', '#fff')
b += path('M300,380 L500,380 L470,420 L330,420Z', '#aee0f8', None, None, 'stroke-dasharray="6 6"') + arrow(400, 560, 400, 440) + T(400, 590, 'water pushed up', 's') if False else ''
b += path('M290,380 L510,380 L470,440 L330,440Z', 'none', None, None, 'stroke-dasharray="8 7"') + T(560, 440, 'water moved aside', 's', 'start') + arrow(400, 545, 400, 440) + T(400, 575, 'water pushes up', 's')
b += arrow(320, 160, 320, 255) + T(320, 135, 'weight down', 's')
put(u, 'term.11', b)
b = title('Rice: same mass, different pull')
def bag(x, y): return path(f'M{x},{y} L{x+120},{y} L{x+135},{y+170} L{x-15},{y+170}Z', '#f0e3c0') + T(x + 60, y + 75, 'rice', 's')
b += panel(40, 90, 340, 430, '#cfe6f5') + circ(210, 440, 200, '#5aa05a').replace('class="o"', 'class="o" clip-path="none"') if False else ''
b += rect(40, 90, 340, 430, '#cfe6f5', 12) + rect(40, 440, 340, 80, '#5aa05a', 4) + bag(150, 270) + arrow(210, 380, 210, 435) + T(210, 140, 'Earth', 't') + T(210, 565, 'pull: strong', 's')
b += rect(420, 90, 340, 430, '#2a2f45', 12) + rect(420, 440, 340, 80, '#b9b9c2', 4) + bag(530, 270) + arrow(590, 380, 590, 435) + T(590, 140, 'Moon', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2a2f45"') + T(590, 565, 'pull: weaker', 's')
put(u, 'term.12', b)
b = title('One tonne is a small car')
b += path('M200,380 Q210,300 300,290 L460,290 Q540,300 580,370 L600,380 L600,430 L200,430Z', '#4aa3df') + path('M300,300 L460,300 L520,370 L290,370Z', '#d6f0fb') + circ(300, 435, 38, '#333') + circ(300, 435, 16, STEEL) + circ(510, 435, 38, '#333') + circ(510, 435, 16, STEEL)
b += rect(330, 130, 140, 70, '#fff', 8) + T(400, 178, '1 tonne', 't') + thin(400, 200, 400, 285, INK, 3) + T(400, 550, '1000 kg', 's')
put(u, 'term.15', b)
def shipside(x, y, w=500, h=300): return path(f'M{x},{y} L{x+w},{y} L{x+w-40},{y+h} L{x+40},{y+h}Z', '#4a5568') + f'<rect x="{x+10}" y="{y}" width="{w-20}" height="14" fill="#c9ced8"/>'
b = title('The load line on a ship')
b += shipside(100, 100, 600, 360) + sea(320, 280, 0, 800)
b += circ(380, 330, 40, '#fff') + thin(330, 330, 430, 330, INK, 5) + thin(380, 330, 380, 330, INK, 3)
for k, (lab, yy) in enumerate((('T', 300), ('F', 330), ('S', 360))): b += thin(470, yy, 540, yy, '#fff', 5) + T(560, yy + 7, lab, 's', 'start')
b += T(400, 560, 'circle and lines: how deep it may sit', 's')
put(u, 'term.16', b)
b = title('The line is the limit of load')
b += shipside(100, 100, 600, 360) + sea(340, 260, 0, 800)
b += circ(400, 340, 46, '#fff') + thin(340, 340, 460, 340, INK, 6) + thin(500, 340, 600, 340, '#fff', 6) + thin(500, 300, 600, 300, '#fff', 6)
b += T(400, 520, 'water level reaches the line', 's') + T(400, 560, 'no more cargo', 's')
put(u, 'term.17', b)
def tipboat(rot): return g(hull(-100, 0, 200, 70) + rect(-4, -110, 8, 110, INK, 2) + path('M4,-105 L70,-30 L4,-30Z', '#fff'), 0, 0, 1, rot)
b = title('A stable boat rights itself')
b += sea(330, 270) + sc(tipboat(0), 190, 300, .6) + sc(tipboat(-20), 190, 300, .0) if False else ''
b += sea(330, 270) + g(hull(-100, 0, 200, 70) + rect(-4, -110, 8, 110, INK, 2) + path('M4,-105 L70,-30 L4,-30Z', '#fff'), 200, 310, .9, -22) + g(hull(-100, 0, 200, 70) + rect(-4, -110, 8, 110, INK, 2) + path('M4,-105 L70,-30 L4,-30Z', '#fff'), 590, 300, .9, 0)
b += arrow(280, 260, 480, 260) + T(380, 235, 'rights itself', 's') + T(200, 540, 'tipped', 's') + T(590, 540, 'upright again', 's')
put(u, 'term.26', b)
b = title('An outrigger boat')
b += sea(340, 260) + hull(270, 290, 260, 70) + rect(396, 180, 8, 110, INK, 2) + path('M404,185 L480,260 L404,260Z', '#fff')
b += thin(300, 320, 120, 330, INK, 8) + thin(480, 320, 650, 330, INK, 8) + rect(60, 335, 130, 20, '#a9622e', 10) + thin(150, 325, 150, 340, INK, 6) + thin(600, 325, 600, 340, INK, 6)
b += T(125, 410, 'float', 's') + T(400, 460, 'main hull', 's') + T(400, 540, 'thin float on poles keeps it steady', 's')
put(u, 'term.28', b)
b = title('A burner gives energy')
b += rect(280, 440, 240, 40, '#4a4f66', 8) + ''.join(path(f'M{320+k*60},435 Q{300+k*60},390 {325+k*60},350 Q{350+k*60},395 {340+k*60},435Z', ORG) for k in range(3)) + rect(250, 270, 300, 60, STEEL, 10)
b += arrow(400, 230, 400, 110) if False else arrow(400, 262, 400, 160) + T(400, 130, 'energy', 't') + T(400, 540, 'burner', 's')
put(u, 'term.34', b)
b = title('A falling stone: pulled down')
b += circ(400, 250, 50, '#8a8a92') + dot(385, 235, 6, '#6e6e76') + dot(420, 270, 5, '#6e6e76') + thin(400, 150, 400, 190, GREY, 3) + arrow(400, 320, 400, 500) + T(400, 560, 'gravity pulls down', 's') + ground(510).replace('x="-10"', 'x="-10"') if False else ''
b += path('M350,200 Q340,150 400,140 Q470,150 460,210 Q450,270 390,270 Q340,265 350,200Z', '#8a8a92') + dot(385, 190, 6, '#6e6e76') + dot(425, 230, 5, '#6e6e76') + arrow(400, 300, 400, 470) + T(400, 520, 'falls', 't') + T(530, 390, 'pulled down', 's', 'start')
put(u, 'term.35', b)
b = title('Air inside a balloon: dots spread out')
b += path('M400,130 C530,130 560,300 480,380 C440,420 440,430 450,445 L350,445 C360,430 360,420 320,380 C240,300 270,130 400,130Z', '#e8593b') + scatter(300, 170, 200, 190, 14, 7, 7, ('#fff6e0',)) + T(400, 520, 'air particles fill the whole balloon', 's')
put(u, 'term.36', b)
def stone(x, y): return path(f'M{x-45},{y} Q{x-50},{y-45} {x},{y-50} Q{x+50},{y-45} {x+45},{y} Q{x},{y+22} {x-45},{y}Z', '#8a8a92')
def glass(x, y, f=WATER): return tumbler(x - 55, y - 140, 110, 140, f, .7 if f else 0)
b = title('Solid, liquid, gas')
b += panel(40, 130, 220, 340, '#fff') + stone(150, 330) + T(150, 520, 'stone: solid', 's') + panel(290, 130, 220, 340, '#fff') + tumbler(335, 190, 130, 190, WATER, .7) + T(400, 520, 'water: liquid', 's')
b += panel(540, 130, 220, 340, '#fff') + path('M650,190 C720,190 730,290 690,330 C670,350 670,360 675,370 L625,370 C630,360 630,350 610,330 C570,290 580,190 650,190Z', '#f4a6b8') + T(650, 520, 'air: gas', 's')
put(u, 'term.37', b)
b = title('Water keeps its volume; air fills the balloon')
b += panel(40, 110, 340, 400, '#fff') + tumbler(130, 220, 160, 220, WATER, .6) + T(210, 160, 'water', 't') + T(210, 480, 'stays in its glass', 's')
b += panel(420, 110, 340, 400, '#fff') + path('M590,190 C680,190 700,330 650,380 C625,405 625,415 630,430 L550,430 C555,415 555,405 530,380 C480,330 500,190 590,190Z', '#f4a6b8') + scatter(540, 230, 100, 130, 8, 9, 6, (GREY,)) + T(590, 160, 'air', 't') + T(590, 480, 'fills all of it', 's')
put(u, 'term.38', b)

# ================= gas-laws =================
u = U + 'gas-laws.L5'
b = title('Air in a room')
b += rect(80, 100, 640, 400, '#fffaf0', 6) + scatter(100, 120, 600, 360, 70, 4, 5, (BLUE,)) + ''.join(thin(200 + k, 100, 200 + k, 100, INK, 1) for k in range(0)) + T(400, 550, 'spread out: acts like an ideal gas', 's')
put(u, 'term.19', b)
b = title('A phone has a tiny barometer')
b += rect(280, 90, 240, 420, '#2a2f45', 36) + rect(298, 130, 204, 340, '#bfe3f5', 10) + T(400, 190, '1010', 't') + T(400, 225, 'hPa', 's') + cloud(400, 300, .9, '#fff') + sun(340, 395, 20) + T(400, 450, 'weather', 's')
b += rect(560, 220, 110, 70, '#c9ced8', 8) + circ(615, 255, 22, '#fff') + thin(615, 255, 628, 242, RED, 4) + thin(520, 255, 560, 255, INK, 4) + T(615, 330, 'tiny barometer', 's') + T(615, 360, 'inside', 's')
put(u, 'term.23', b)
b = title('Rest at camps on the way up')
b += path('M-10,520 L220,330 L360,400 L560,150 L810,520Z', '#8a9aa8') + path('M560,150 L510,215 L545,205 L575,225 L610,200Z', '#fff')
b += ''.join(path(f'M{x},{y} l22,-30 l22,30Z', c) + T(x + 22, y + 32, lab, 's') for x, y, c, lab in ((80, 485, ORG, 'base camp'), (310, 395, RED, 'camp 1'), (470, 270, YEL, 'camp 2')))
b += dashed([(110, 480), (330, 380), (490, 260), (560, 160)], INK, 3)
put(u, 'term.24', b)
b = title('A stiff plunger: friction')
b += rect(120, 250, 400, 110, '#e7f4fb', 12) + rect(520, 285, 60, 40, '#e7f4fb', 4) + thin(580, 305, 640, 305, INK, 6) + rect(300, 262, 20, 86, '#4a4f66', 3) + thin(120, 305, 300, 305, INK, 1) + thin(80, 305, 300, 305, INK, 10) + rect(40, 275, 14, 60, '#4a4f66', 3)
b += arrow(100, 215, 200, 215) + T(150, 190, 'push', 's') + arrow(430, 420, 330, 420) + T(400, 470, 'friction rubs back', 's')
b += ''.join(wl([(300 + dx, 262 + y) for dx in (0, 4)] if False else [(300, 262 + k), (320, 262 + k)], '#e8593b', 3) for k in (0, 86))
put(u, 'term.27', b)
b = title('One atom held in a trap')
b += circ(400, 320, 26, '#e8593b') + circ(400, 320, 80, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 6"') + ''.join(arrow(*a) for a in ((400, 110, 400, 270), (400, 530, 400, 370), (120, 320, 350, 320), (680, 320, 450, 320)))
b += T(400, 580, 'quantum rules, not ordinary ones', 's') + T(610, 250, 'laser beams', 's') + dot(400, 320, 8, '#fff6e0')
put(u, 'term.28', b)

# ================= liquids-up-close =================
u = U + 'liquids-up-close.L5'
def molrow(x, y, n, r=14, f='#e8593b', gap=2): return ''.join(circ(x + k * (2 * r + gap), y, r, f) for k in range(n))
b = title('A thin sheet of oil on a pond')
b += rect(60, 300, 680, 40, '#e8c34a', 6) + rect(60, 340, 680, 200, WATER, 4) + T(400, 280, 'oil film on water', 's')
b += circ(400, 150, 100, '#fff') + T(400, 55, 'zoom in', 's') if False else ''
b += path('M300,150 L180,60 M500,150 L620,60', 'none') if False else ''
b += rect(170, 80, 460, 100, '#fffaf0', 14) + molrow(194, 130, 12, 17, '#e8c34a', 3) + T(400, 210, 'one row of oil molecules', 's')
b += thin(300, 330, 250, 190, INK, 2) + thin(500, 330, 550, 190, INK, 2)
put(u, 'term.12', b)
b = title('Three films meet at equal angles')
cx, cy = 400, 320
for a in (90, 210, 330): b += thin(cx, cy, cx + 200 * math.sin(math.radians(a)), cy - 200 * math.cos(math.radians(a)), '#4aa3df', 8)
for a0 in (90, 210, 330):
    p1 = (cx + 60 * math.sin(math.radians(a0)), cy - 60 * math.cos(math.radians(a0))); a1 = a0 + 120; p2 = (cx + 60 * math.sin(math.radians(a1)), cy - 60 * math.cos(math.radians(a1)))
    b += f'<path d="M{p1[0]:.0f},{p1[1]:.0f} A60,60 0 0 1 {p2[0]:.0f},{p2[1]:.0f}" fill="none" stroke="{RED}" stroke-width="5"/>'
b += circ(cx, cy, 8, INK) + T(400, 560, 'each angle is 120 degrees', 's')
put(u, 'term.15', b)
b = title('Camphor darts across water')
b += rect(60, 200, 680, 300, WATER, 20) + path('M520,350 L560,330 L580,360 L545,385Z', '#fff') + T(550, 420, 'tablet', 's') + path('M200,330 l22,-12 l18,22 l-24,16Z', '#fff') + T(220, 400, 'camphor crumb', 's') + wl(sine(250, 320, 120, 10, 40), '#fff', 3) + T(400, 150, 'the crumb zips about', 's')
b += arrow(150, 300, 100, 260) if False else ''
put(u, 'term.19', b)
b = title('Surface pulls toward the stronger side')
b += rect(60, 200, 680, 300, WATER, 20) + path('M390,330 l22,-12 l18,22 l-24,16Z', '#fff') + arrow(360, 260, 300, 230) if False else ''
b += rect(60, 200, 680, 300, WATER, 20) + path('M390,330 l22,-12 l18,22 l-24,16Z', '#fff') + ''.join(arrow(*a) for a in ((380, 345, 250, 345), (385, 320, 280, 270), (385, 370, 280, 420)))
b += T(400, 150, 'crumb is pulled away from its weaker side', 's') + T(540, 345, 'weaker pull', 's') + T(200, 345, 'stronger pull', 's') if False else ''
b += T(220, 320, 'stronger pull', 's') + T(560, 330, 'weaker pull', 's') + T(400, 150, 'the crumb is dragged one way', 's')
put(u, 'term.20', b)
b = title('Honey is thick, water is thin')
b += g(rect(0, 0, 180, 200, '#e8a317', 12), 130, 170, 1, 25) + path('M200,310 Q210,340 205,420 Q200,470 200,520', 'none', 14, '#e8a317') + T(190, 560, 'honey creeps', 's')
b += g(rect(0, 0, 180, 200, WATER, 12), 530, 170, 1, 25) + ''.join(thin(620 + 10 * k, 300, 620 + 10 * k - 5, 540, BLUE, 6) for k in range(3)) + T(640, 560, 'water runs', 's')
put(u, 'term.21', b)
b = title('Tubes that keep narrowing')
def tree(x, y, a, ln, wd, d, sgn=0):
    if d == 0: return ''
    x2 = x + ln * math.sin(math.radians(a)); y2 = y - ln * math.cos(math.radians(a))
    r = f'<line x1="{x}" y1="{y}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{INK}" stroke-width="{wd+6}" stroke-linecap="round"/><line x1="{x}" y1="{y}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{WATER}" stroke-width="{wd}" stroke-linecap="round"/>'
    return r + tree(x2, y2, a - 28, ln * .72, wd * .62, d - 1) + tree(x2, y2, a + 28, ln * .72, wd * .62, d - 1)
b += tree(400, 540, 0, 130, 34, 6) + T(400, 580, 'wide', 's') + T(250, 190, 'narrow', 's')
put(u, 'term.25', b)
b = title('Lava: a thick, slow liquid')
b += path('M60,540 L330,160 L470,160 L740,540Z', '#6b4a3a') + path('M330,160 L470,160 L440,120 L360,120Z', '#f28c28') + path('M400,160 Q380,260 420,330 Q460,400 430,540 L520,540 Q550,400 500,330 Q460,250 460,160Z', RED) + ''.join(circ(380 + 40 * k, 100 - 20 * (k % 2), 12, ORG) for k in range(2))
b += T(660, 250, 'thick, red', 's') + T(400, 590, 'it creeps down the slope', 's')
put(u, 'term.26', b)
b = title('A thin film creeps up the wall')
b += rect(250, 200, 300, 300, '#fff', 12) + rect(262, 340, 276, 150, '#cfe3f0', 6) + path('M250,210 L250,190 Q250,160 280,160 L520,160 Q550,160 550,190 L550,210', 'none', 4) if False else ''
b += path('M250,170 L250,500 L550,500 L550,170', 'none') + rect(254, 330, 292, 166, '#aee0f8', 2) + path('M255,330 L255,175 Q255,160 270,160 Q285,160 285,175 L285,500', 'none', 5, '#aee0f8') + path('M250,175 Q250,150 280,150 Q320,150 330,200', 'none', 6, '#aee0f8') if False else ''
b = title('A thin film creeps up the wall') + path('M250,150 L250,500 L550,500 L550,150', 'none') + rect(254, 340, 292, 156, '#aee0f8', 2) + path('M262,380 L262,150 Q250,118 238,150 L238,420', 'none', 8, WATER)
b += T(400, 250, 'liquid creeps up,', 's') + T(400, 280, 'over the rim', 's') + T(400, 560, 'superfluid helium, very cold', 's')
put(u, 'term.29', b)
b = title('Pitch drops very slowly')
b += rect(250, 150, 300, 70, '#6b6b78', 6) + path('M300,220 L500,220 L450,300 L350,300Z', '#14151c') + path('M400,300 Q400,340 400,380', 'none', 14, '#14151c') + path('M400,380 q-30,40 0,65 q30,-25 0,-65', '#14151c') + rect(300, 470, 200, 50, '#e7f4fb', 8) + T(400, 560, 'one drop forms over years', 's') + T(400, 120, 'black pitch', 's') if False else ''
b += rect(250, 130, 300, 70, '#6b6b78', 6) + path('M290,200 L510,200 L460,290 L340,290Z', '#14151c') + path('M400,290 L400,340', 'none', 22, '#14151c') + path('M400,335 q-34,60 0,90 q34,-30 0,-90', '#14151c') + rect(300, 470, 200, 40, '#e7f4fb', 8) + T(400, 560, 'a drop forms over years', 's') + T(400, 100, 'black pitch', 's') + T(400, 450, 'slow', 's') if False else ''
b += rect(250, 120, 300, 70, '#6b6b78', 6) + path('M290,190 L510,190 L460,280 L340,280Z', '#14151c') + path('M400,280 L400,330', 'none', 24, '#14151c') + path('M400,330 q-34,60 0,90 q34,-30 0,-90', '#14151c') + rect(300, 470, 200, 40, '#e7f4fb', 8) + T(400, 560, 'one drop forms over years', 's')
put(u, 'term.31', b)
b = title('An atom: a dot moving about its centre')
b += circ(400, 310, 16, RED) + '<ellipse cx="400" cy="310" rx="170" ry="110" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="7 7"/>' + circ(560, 270, 12, BLUE) + ''.join(wl([(400 + 170 * math.cos(math.radians(t)), 310 + 110 * math.sin(math.radians(t))) for t in range(310, 330, 4)], BLUE, 3) for _ in range(0)) + T(400, 460, 'tiny dot', 's') if False else ''
b += circ(400, 310, 16, RED) + '<ellipse cx="400" cy="310" rx="190" ry="110" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="7 7"/>' + circ(580, 270, 12, BLUE) + arrow(560, 330, 530, 360) + T(400, 520, 'a small dot moves about the centre', 's') + T(400, 360, 'centre', 's')
put(u, 'term.36', b)
b = title('Same size, different weight')
b += rect(120, 300, 160, 160, '#8a8a92', 6) + T(200, 395, 'lead', 't') + rect(420, 300, 160, 160, '#d9a867', 6) + T(500, 395, 'wood', 't')
b += thin(40, 500, 300, 500, INK, 6) + path('M120,500 L200,540 L280,500Z', '#c9ced8') if False else ''
b += rect(100, 175, 200, 100, '#fff', 10) + T(200, 235, 'heavy', 's') + rect(400, 175, 200, 100, '#fff', 10) + T(500, 235, 'light', 's') + rect(80, 480, 240, 24, '#c9ced8', 6) + rect(380, 480, 240, 24, '#c9ced8', 6) + T(200, 540, 'scale: far down', 's') + T(500, 540, 'scale: less', 's')
b += T(660, 420, 'same', 's') + T(660, 445, 'size', 's')
put(u, 'term.37', b)

# ================= particles =================
u = U + 'particles.L5'
put(u, 'term.0', drop_particles('One drop: more particles', ''))
b = title('Electrons hold steel atoms together')
b += rect(60, 150, 200, 300, STEEL, 16) + T(160, 500, 'steel tumbler', 's') + arrow(270, 300, 330, 300)
b += rect(340, 130, 420, 340, '#fffaf0', 14)
for r_ in range(3):
    for c_ in range(4):
        x, y = 420 + c_ * 100, 210 + r_ * 100; b += circ(x, y, 26, '#8f8f98')
b += '<rect x="360" y="150" width="380" height="300" rx="20" fill="#7cc4ee" opacity=".35"/>' + ''.join(dot(470 + c * 100, 210 + r * 100 + (c % 2) * 40 - 20, 6, '#4aa3df') for r in range(3) for c in range(3)) + T(550, 500, 'atoms (grey) and electrons (blue)', 's')
put(u, 'term.3', b)
b = title('A rolling marble has energy')
b += rect(40, 410, 720, 20, '#a9622e', 4) + circ(200, 385, 25, '#e8593b') + arrow(240, 385, 380, 385) + circ(470, 385, 25, '#4aa3df') + arrow(510, 385, 640, 385) + T(200, 330, 'moving', 's') + T(470, 330, 'pushed', 's') + T(400, 520, 'it can push another marble', 's')
put(u, 'term.4', b)
b = title('Heat flows from the tawa to the batter')
b += ground(450, '#8a8a92') if False else ''
b += path('M120,360 L680,360 L650,400 L150,400Z', '#3a3a44') + path('M300,360 Q400,300 500,360Z', '#f6e7b4') + thin(670, 375, 760, 350, '#3a3a44', 14) + ''.join(path(f'M{250+k*100},450 Q{230+k*100},420 {255+k*100},395 Q{280+k*100},425 {270+k*100},450Z', ORG) for k in range(3))
b += arrow(400, 355, 400, 265) + T(400, 220, 'heat goes up into the batter', 's') + T(400, 520, 'hot tawa', 's')
put(u, 'term.7', b)
b = title('Milk under a microscope')
b += circ(400, 300, 210, '#fff') + ''.join(circ(400 + 120 * math.cos(k * 1.3), 300 + 110 * math.sin(k * 1.7), 18, '#fff3c4') + wl([(400 + 120 * math.cos(k * 1.3) + dx, 300 + 110 * math.sin(k * 1.7) + dy) for dx, dy in ((-25, -10), (-30, 10), (-10, 25), (0, -20))], BLUE, 2) for k in range(1, 9)) + T(400, 560, 'tiny fat drops tremble all the time', 's')
put(u, 'term.10', b)
b = title('Specks in a drop of pond water')
b += circ(400, 300, 210, '#e5f2e0') + ''.join(circ(400 + 150 * math.cos(k * 2.1), 300 + 130 * math.sin(k * 1.4), r, c) for k, r, c in ((1, 14, GREEN), (2, 10, '#8b6b3a'), (3, 18, GREEN), (4, 8, '#8b6b3a'), (5, 12, GREEN), (6, 16, '#c9a45a'), (7, 9, GREEN))) + el(400, 290, 40, 18, '#9bd36b') + wl(sine(300, 250, 60, 6, 30), '#3b7a2c', 3) + T(400, 560, 'through a school microscope', 's')
put(u, 'term.11', b)
b = title('A warm wall starts a slow current')
b += tumbler(250, 140, 300, 340, WATER, .85) + rect(520, 140, 24, 340, '#f28c28', 6) if False else ''
b += path('M250,150 L270,480 L530,480 L550,150', 'none') + rect(272, 210, 256, 266, WATER, 2) + rect(518, 160, 36, 320, '#f4a15a', 4) + path('M500,440 L500,260', 'none', 6, RED, 'marker-end="url(#a)"') + path('M300,260 L300,440', 'none', 6, BLUE, 'marker-end="url(#a)"')
b += T(400, 560, 'warm wall: water rises there', 's') + T(400, 330, 'current', 's')
put(u, 'term.13', b)
b = title('Sweet tea is a mixture')
b += path('M300,150 L320,480 L480,480 L500,150', 'none') + rect(318, 230, 164, 246, '#b9691f', 2) + ''.join(dot(340 + 30 * k, 300 + 60 * (k % 3), 5, '#fff6e0') for k in range(5)) + ''.join(thin(500, y, 580, y, INK, 3) for y in (270, 330, 400)) + T(600, 285, 'water', 's', 'start') + T(600, 345, 'tea', 's', 'start') + T(600, 415, 'sugar', 's', 'start')
put(u, 'term.14', b)
b = title('A wet floor dries')
b += rect(40, 420, 720, 90, '#c9b17a', 6) + path('M150,420 Q300,395 450,420 Q380,440 280,440Z', WATER) + ''.join(wl([(200 + 90 * k + 8 * math.sin(i / 9), 400 - i) for i in range(0, 150, 5)], '#aeb8c4', 5) for k in range(4)) + T(300, 470, 'puddle', 's') + T(400, 150, 'water leaves into the air', 's')
put(u, 'term.17', b)
b = title('Water vapour leaves a wet cloth')
b += thin(100, 180, 700, 180, INK, 5) + path('M300,180 L300,340 Q400,370 500,340 L500,180Z', '#8fc7ea') + ''.join(circ(330 + 35 * k, 300 + 10 * (k % 2), 5, '#fff') for k in range(5)) + ''.join(wl([(320 + 60 * k + 7 * math.sin(i / 8), 170 - i) for i in range(0, 90, 5)], '#b9c4d0', 5) for k in range(3)) + T(400, 440, 'wet cloth', 's') + T(400, 520, 'vapour: water gone into the air', 's')
put(u, 'term.18', b)
b = title('Camphor shrinks, never melts')
for k, rr in enumerate((70, 50, 30)):
    b += circ(160 + k * 240, 300, rr, '#fffaf0') + T(160 + k * 240, 440, ('week 1', 'week 2', 'week 3')[k], 's')
b += arrow(240, 300, 300, 300) + arrow(480, 300, 540, 300) if False else ''
b += T(400, 540, 'smaller each week: no puddle', 's')
put(u, 'term.19', b)
b = title('Salt water is a solution')
b += path('M300,150 L320,480 L480,480 L500,150', 'none') + rect(318, 230, 164, 246, '#d6edf8', 2) + scatter(330, 250, 140, 210, 18, 3, 5, ('#fff',)) + T(560, 300, 'salt spread', 's', 'start') + T(560, 330, 'through water', 's', 'start') + T(400, 540, 'still looks clear', 's')
put(u, 'term.21', b)
b = title('Glass softens in the fire')
b += path('M150,480 Q150,380 230,350 Q320,330 400,350Z', 'none') if False else ''
b += ''.join(path(f'M{240+k*80},440 Q{220+k*80},390 {245+k*80},350 Q{270+k*80},395 {260+k*80},440Z', ORG) for k in range(4)) + rect(220, 440, 360, 40, '#6b4a3a', 8)
b += ''.join(f'<ellipse cx="{560+k*0}" cy="{200+k*0}" rx="0" ry="0"/>' for k in range(0)) + ''.join(f'<circle class="o" cx="{150+k*70}" cy="230" r="{60-k*6}" fill="none" stroke="{c}" stroke-width="12"/>' for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744'))) if False else ''
b += ''.join(f'<ellipse class="o" cx="{150+k*65}" cy="210" rx="30" ry="62" fill="none" style="stroke:{c};stroke-width:10"/>' for k, c in enumerate((RED, BLUE, GREEN, YEL, '#9b59b6')))
b += T(400, 560, 'bangles: glass pulled into coils', 's') + T(400, 120, 'heat softens glass', 's')
put(u, 'term.22', b)
b = title('Sugar heated in a dry pan')
b += path('M170,360 L630,360 L600,430 L200,430Z', '#3a3a44') + thin(620, 380, 740, 350, '#3a3a44', 14) + path('M230,360 Q400,300 570,360Z', '#8b4a14') + ''.join(path(f'M{260+k*70},500 Q{240+k*70},470 {265+k*70},450 Q{290+k*70},475 {280+k*70},500Z', ORG) for k in range(5)) + T(400, 250, 'turns brown', 's') + T(400, 560, 'bitter-sweet', 's')
put(u, 'term.23', b)
b = title('Charcoal is mostly carbon')
b += ''.join(path(f'M{x},{y} l50,-12 l40,25 l-12,45 l-55,5Z', '#2c2c34') for x, y in ((150, 280), (300, 340), (220, 420))) + rect(520, 210, 200, 200, '#fff', 14) + T(620, 340, 'C', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(620, 440, 'carbon', 's') + arrow(430, 330, 510, 330)
put(u, 'term.24', b)
b = title('Wootz steel blades')
b += path('M80,330 L600,310 L720,300 L600,350 L80,360Z', STEEL) + ''.join(wl(sine(110, 335 + k * 3, 450, 5, 60, k), '#6b6f7a', 2) for k in range(-3, 4, 2)) + rect(30, 320, 70, 28, '#6b4a3a', 6) + T(400, 440, 'watery pattern on the blade', 's') + T(400, 520, 'made in South India, traded far away', 's') + arrow(330, 220, 620, 220) + T(480, 190, 'trade', 's')
put(u, 'term.25', b)
b = title('Spit breaks starch into smaller bits')
b += ''.join(circ(100 + k * 42, 220, 16, YEL) for k in range(8)) + T(260, 170, 'starch: a long chain', 's') + arrow(400, 260, 400, 340) + T(500, 310, 'enzyme in spit', 's')
b += ''.join(circ(100 + k * 42 + (24 if k > 3 else 0) + (k % 4) * 0, 410, 16, YEL) for k in range(8)) + T(400, 500, 'small sugars', 's')
b += path('M380,300 L440,300', 'none') if False else ''
put(u, 'term.26', b)
b = title('Idli batter: tiny living bacteria')
b += rect(220, 250, 360, 220, '#fffaf0', 30) + ''.join(el(280 + 50 * (k % 6), 330 + 60 * (k // 6) + (k % 2) * 20, 18, 9, GREEN, k * 30) for k in range(12)) + T(400, 200, 'batter bowl', 's') + T(400, 540, 'bacteria make gas bubbles that lift it', 's') + ''.join(circ(300 + 60 * k, 290, 7, '#fff') for k in range(5))
put(u, 'term.27', b)
b = title('Yeast makes bubbles on top')
b += rect(180, 300, 440, 180, '#fffaf0', 30) + ''.join(circ(250 + 70 * k, 330 + 12 * (k % 3), 14 + 3 * (k % 3), '#fff') for k in range(6)) + ''.join(circ(290 + 50 * k, 420, 9, '#e8d9a8') for k in range(6)) + el(400, 380, 22, 14, '#d9a867') + T(450, 395, 'yeast', 's', 'start') + T(400, 540, 'dosa batter', 's') + T(400, 220, 'bubbles you can see', 's') + arrow(400, 270, 400, 300) if False else ''
b += rect(180, 300, 440, 180, '#fffaf0', 30) + ''.join(circ(250 + 70 * k, 335 + 10 * (k % 3), 14 + 3 * (k % 3), '#fff') for k in range(6)) + ''.join(el(280 + 60 * k, 430, 16, 10, '#d9a867', k * 20) for k in range(5)) + T(400, 540, 'dosa batter: yeast makes the bubbles', 's') + T(400, 250, 'bubbles on top', 's')
put(u, 'term.28', b)
b = title('Idli batter rises overnight')
for k, (lab, h) in enumerate((('evening', 90), ('morning', 170))):
    x = 90 + k * 380
    b += path(f'M{x},{470-h} L{x},470 L{x+260},470 L{x+260},{470-h}', 'none') + rect(x + 4, 470 - h * .6, 252, h * .6 - 4, '#fffaf0', 2) if k == 0 else path(f'M{x},{470-90} L{x},470 L{x+260},470 L{x+260},{470-90}', 'none') + path(f'M{x+4},{470-120} Q{x+130},{470-185} {x+256},{470-120} L{x+256},466 L{x+4},466Z', '#fffaf0')
    b += T(x + 130, 520, lab, 's')
b += arrow(360, 360, 450, 360)
put(u, 'term.29', b)
b = title('Atoms cannot be cut smaller')
b += rect(60, 240, 140, 140, '#d9a867', 14) + T(130, 420, 'a lump', 's') + arrow(220, 310, 270, 310) + ''.join(rect(290 + 40 * (k % 3), 255 + 40 * (k // 3), 34, 34, '#d9a867', 8) for k in range(6)) + T(370, 420, 'cut again', 's') + arrow(450, 310, 500, 310) + scatter(520, 270, 120, 80, 20, 6, 4, ('#d9a867',)) if False else ''
b += rect(60, 240, 140, 140, '#d9a867', 14) + T(130, 420, 'a lump', 's') + arrow(220, 310, 280, 310) + ''.join(rect(300 + 40 * (k % 3), 260 + 40 * (k // 3), 34, 34, '#d9a867', 8) for k in range(6)) + T(360, 420, 'cut again', 's') + arrow(450, 310, 510, 310) + ''.join(circ(540 + 30 * (k % 4), 270 + 30 * (k // 4), 8, RED) for k in range(8)) + circ(690, 310, 14, RED) + T(690, 360, 'paramanu', 's') + T(400, 520, 'Kanada: it cannot be cut smaller', 's')
put(u, 'term.31', b)
b = title('A magnet lines up iron filings')
b += rect(330, 270, 140, 60, RED, 6) + rect(400, 270, 70, 60, BLUE, 6) + T(365, 308, 'N', 's') + T(435, 308, 'S', 's') if False else ''
b += rect(330, 270, 70, 60, RED, 6) + rect(400, 270, 70, 60, BLUE, 6) + T(365, 308, 'N', 's') + T(435, 308, 'S', 's')
for k in range(24):
    ang = k * 15; r_ = 110 + (k % 3) * 40; x = 400 + r_ * math.cos(math.radians(ang)); y = 300 + r_ * .7 * math.sin(math.radians(ang)); tx = -math.sin(math.radians(ang)) * 1; 
    b += thin(x - 12 * math.cos(math.radians(ang + 90 * 0)), y - 12 * .7 * math.sin(math.radians(ang)), x + 12 * math.cos(math.radians(ang)), y + 12 * .7 * math.sin(math.radians(ang)), '#555', 3) if False else ''
for k in range(28):
    a = k * 360 / 28; rr = 120 + 40 * (k % 2); x = 400 + rr * 1.5 * math.cos(math.radians(a)); y = 300 + rr * math.sin(math.radians(a)); d = math.radians(a + 90); 
    b += thin(x - 10 * math.cos(d), y - 10 * math.sin(d) * .8 + 0, x + 10 * math.cos(d), y + 10 * math.sin(d) * .8, '#555', 3)
b += T(400, 560, 'filings line up even away from the magnet', 's')
put(u, 'term.33', b)

# ================= phase-maps =================
u = U + 'phase-maps.L5'
def vbars(items, base=480, scale=3.2, x0=160, w=150, gap=110, unit='kPa'):
    b = thin(x0 - 40, base, x0 + len(items) * (w + gap), base, INK, 4)
    for k, (v, c, lab) in enumerate(items):
        x = x0 + k * (w + gap); h = v * scale
        b += rect(x, base - h, w, h, c, 4) + T(x + w / 2, base - h - 14, f'{v} {unit}', 't') + T(x + w / 2, base + 34, lab, 's')
    return b
put(u, 'term.3', title('Air pushes less at Leh') + vbars(((101, BLUE, 'Chennai'), (66, ORG, 'Leh (high up)')), 500, 3.4, 130, 220, 140))
put(u, 'term.5', title('Water at 20 C pushes vapour: 2.3 kPa') + vbars(((101, BLUE, 'air in the room'), (2.3, GREEN, 'water vapour at 20 C')), 500, 3.4, 130, 220, 140).replace('2.3 kPa', '2.3 kPa'))
def phase(mark, lab, note, extra=''):
    b = thin(110, 500, 710, 500, INK, 4) + thin(110, 500, 110, 110, INK, 4) + T(410, 555, 'temperature', 's') + T(70, 300, 'pressure', 's').replace('<text', '<text transform="rotate(-90 70 300)"')
    b += path('M110,500 L300,360 L710,150 L710,110 L110,110Z', '#d9ecf7', 0) if False else ''
    b += T(190, 250, 'solid', 't') + T(400, 230, 'liquid', 't') + T(580, 470, 'gas', 't')
    b += wl([(300, 360), (180, 500)], INK, 5) if False else ''
    b += wl([(300, 360), (200, 110)], INK, 5) + wl([(300, 360), (360, 450), (480, 380), (580, 290), (620, 220)], INK, 5) + wl([(300, 360), (140, 500)], INK, 5) if False else ''
    b += wl([(300, 420), (150, 500)], INK, 5) + wl([(300, 420), (270, 110)], INK, 5) + wl([(300, 420), (380, 415), (460, 390), (540, 340), (620, 270), (690, 180)], INK, 5)
    return b + extra
b = title('The triple point of water') + phase(0, '', '') + circ(300, 420, 14, RED) + T(330, 455, 'triple point', 's', 'start') + T(330, 485, '0.01 C, 0.6 kPa', 's', 'start')
put(u, 'term.8', b)
b = title("Water's critical point") + phase(0, '', '') + circ(690, 180, 14, RED) + T(660, 150, 'critical point', 's', 'end') + T(560, 190, '374 C', 's', 'end') + T(560, 220, '22,000 kPa', 's', 'end')
put(u, 'term.9', b)
b = title('Boiling line: Chennai to Leh') + phase(0, '', '') + circ(560, 325, 12, BLUE) + T(590, 365, 'Chennai ~100 C', 's', 'start') + circ(450, 393, 12, ORG) + T(430, 440, 'Leh ~88 C', 's', 'end') + T(540, 260, 'boiling line', 's', 'end')
put(u, 'term.31', b)
b = title('Bubbles on a cold glass')
b += tumbler(280, 150, 240, 300, WATER, .85) + ''.join(circ(300 + 14, 250 + 38 * k, 6 + (k % 3), '#fff') for k in range(5)) + ''.join(circ(506, 270 + 40 * k, 6 + (k % 2), '#fff') for k in range(4)) + T(400, 520, 'dissolved air comes out as bubbles', 's') + T(400, 120, 'cold water left in a warm room', 's')
put(u, 'term.14', b)
def syr(x, y, plunger_x, seal=True, fill=None):
    b = rect(x, y, 380, 100, '#e7f4fb', 10) + rect(x + 380, y + 35, 40, 30, '#e7f4fb', 4) + thin(plunger_x - 120, y + 50, plunger_x, y + 50, INK, 10) + rect(plunger_x, y + 6, 18, 88, '#4a4f66', 3) + rect(plunger_x - 140, y + 22, 14, 56, '#4a4f66', 3)
    return b + (rect(x + 420, y + 25, 14, 50, RED, 3) if seal else '')
b = title('A sealed syringe is a small box') + syr(100, 240, 140) + scatter(160, 250, 220, 80, 12, 2, 6, (BLUE,)) + T(400, 400, 'the sealed tip makes it a small box', 's') + T(400, 440, 'nothing gets in or out', 's')
put(u, 'term.15', b)
b = title('Pull the plunger: more room inside')
b += syr(100, 130, 140) + scatter(160, 140, 80 + 0, 80, 6, 2, 6, (BLUE,)) + T(300, 275, 'plunger in', 's') + syr(100, 340, 340) + scatter(360, 350, 400 - 0, 80, 6, 2, 6, (BLUE,)) if False else ''
b += syr(100, 130, 140) + scatter(160, 140, 80, 80, 6, 2, 6, (BLUE,)) + T(300, 275, 'plunger in: little room', 's') + syr(100, 340, 330) + scatter(350, 350, 130, 80, 6, 9, 6, (BLUE,)) + T(300, 485, 'plunger out: more room, lower pressure', 's')
put(u, 'term.16', b.replace("scatter(160, 140, 80, 80, 6, 2, 6, (BLUE,))", "scatter(160, 140, 80, 80, 6, 2, 6, (BLUE,))"))
b = title('A steriliser: steam at 121 C')
b += rect(220, 150, 360, 320, '#c9ced8', 40) + rect(250, 180, 300, 260, '#2a2f45', 30) + ''.join(wl([(290 + 60 * k + 8 * math.sin(i / 9), 400 - i) for i in range(0, 180, 5)], '#e8ecf2', 6) for k in range(4)) + circ(400, 120, 36, '#fff') + T(400, 128, '121', 's') + T(400, 520, '121 C for 15 to 20 minutes', 's') + T(400, 560, 'steam kills germs', 's')
put(u, 'term.18', b)
b = title('Freeze-dried: ice goes straight to vapour')
b += rect(260, 190, 180, 250, '#6b4a3a', 20) + rect(240, 160, 220, 50, '#c9ced8', 10) + ''.join(circ(300 + 40 * k, 330 + 20 * (k % 2), 14, '#a9622e') for k in range(3)) + T(350, 500, 'instant coffee', 's') + ''.join(wl([(540 + 40 * k + 8 * math.sin(i / 8), 360 - i) for i in range(0, 100, 5)], '#b9c4d0', 5) for k in range(3)) + T(620, 190, 'ice becomes vapour', 's') + T(620, 410, 'dry, light, keeps', 's')
put(u, 'term.19', b)
b = title('Dry ice keeps ice cream cold')
b += rect(160, 230, 480, 250, '#e8ecf2', 16) + rect(200, 190, 400, 50, '#c9ced8', 10) + rect(280, 320, 100, 100, PINK, 10) + ''.join(rect(430 + 50 * k, 380, 40, 40, '#fff', 6) for k in range(2)) + ''.join(wl([(430 + 45 * k + 8 * math.sin(i / 8), 360 - i) for i in range(0, 90, 5)], '#e8ecf2', 6) for k in range(3)) + T(330, 450, 'ice cream', 's') + T(470, 450, 'dry ice', 's', 'start') + T(400, 540, 'no wet mess: it goes to gas', 's')
put(u, 'term.20', b)
def lattice(cx, cy, kind):
    b = ''
    if kind == 'd':
        pts = [(cx + dx, cy + dy) for dx in (-90, 0, 90) for dy in (-90, 0, 90)]
        for i, (x1, y1) in enumerate(pts):
            for (x2, y2) in pts[i + 1:]:
                if abs(x1 - x2) + abs(y1 - y2) == 90 or (abs(x1 - x2) == 90 and abs(y1 - y2) == 90): b += thin(x1, y1, x2, y2, INK, 4)
        return b + ''.join(circ(x, y, 14, '#9bd9ee') for x, y in pts)
    for r in (-70, 0, 70):
        for k in range(4):
            x = cx - 130 + k * 80 + (40 if r else 0)
    layers = ''
    for r, yy in enumerate((cy - 80, cy, cy + 80)):
        pts = [(cx - 120 + k * 80 + (40 if r % 2 else 0), yy) for k in range(4)]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]): layers += thin(x1, y1, x2, y2, INK, 4)
        layers += ''.join(circ(x, y, 14, '#5a5a66') for x, y in pts)
    return layers
b = title('Diamond and graphite: both carbon') + lattice(210, 290, 'd') + T(210, 450, 'diamond', 't') + lattice(600, 290, 'g') + T(600, 450, 'graphite', 't') + T(400, 540, 'different packing, same atoms', 's')
put(u, 'term.21', b)
b = title('Graphite is the steady form at the surface') + lattice(600, 290, 'g') + T(600, 450, 'graphite: steady', 't') + lattice(210, 290, 'd') + T(210, 450, 'diamond: lasts, not steady', 't') + T(400, 540, 'both made of carbon only', 's')
put(u, 'term.37', b)
put(u, 'term.22', out[U + 'liquids-up-close.L5__term.29'].replace('A thin film creeps up the wall', 'Superfluid helium creeps over the rim'))
put(u, 'term.24', drop_particles('Too many particles to count', '').replace('fewer grains than particles', 'more than counted'))
b = title('Plasma: the Sun and lightning')
b += sun(230, 250, 90) + T(230, 400, 'the Sun', 't') + rect(430, 80, 330, 160, '#2a2f45', 10) + path('M600,80 L560,170 L610,170 L560,260 L660,150 L610,150 L640,80Z', '#ffd84a') + T(600, 400, 'lightning', 't') + T(400, 520, 'both are mostly plasma', 's')
put(u, 'term.27', b)
b = title('Heating gives the water energy')
b += path('M250,250 L550,250 L530,420 L270,420Z', '#8a8a92') + rect(268, 300, 264, 116, WATER, 4) + ''.join(circ(300 + 50 * k, 330 + 20 * (k % 2), 8, '#fff') for k in range(5)) + ''.join(path(f'M{300+k*100},500 Q{280+k*100},465 {305+k*100},440 Q{330+k*100},470 {320+k*100},500Z', ORG) for k in range(3)) + arrow(400, 435, 400, 400) + T(400, 150, 'energy in: the water boils', 's') + T(400, 560, 'the cook adds heat', 's') + hot(330, 240, 3)
put(u, 'term.28', b)
b = title('A spacecraft orbits Mars again and again')
b += circ(400, 300, 70, '#c0572f') + '<ellipse cx="400" cy="300" rx="230" ry="150" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>' + rect(612, 280, 36, 20, '#c9ced8', 3) + rect(596, 286, 16, 8, '#4aa3df', 1) + arrow(620, 330, 590, 380) + T(400, 300, 'Mars', 's') + T(400, 540, 'round and round, same path', 's')
put(u, 'term.29', b)
b = title('Life near deep-sea vents')
b += rect(0, 150, 800, 450, '#1f3b5a', 0) + path('M-10,540 L-10,500 Q200,460 330,500 L420,500 Q600,470 810,520 L810,610 L-10,610Z', '#6b4a3a') + path('M330,500 L350,360 L400,360 L420,500Z', '#3a3a44') + ''.join(wl([(375 + 10 * math.sin(i / 8), 350 - i) for i in range(0, 150, 4)], '#b9c4d0', 14) for _ in range(1)) + ''.join(el(250 + 45 * k, 480 - 6 * (k % 2), 12, 7, GREEN, k * 25) for k in range(2)) + ''.join(el(450 + 40 * k, 485, 12, 7, GREEN, k * 25) for k in range(3))
b += T(400, 135, 'water hotter than 100 C', 's') + T(200, 590, 'microbes live here', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3b5a"')
put(u, 'term.36', b)

# ================= properties-of-water =================
u = U + 'properties-of-water.L5'
def comb(x, y, rot=0): return g(rect(0, 0, 260, 50, '#4aa3df', 8) + ''.join(thin(20 + 20 * k, 50, 20 + 20 * k, 90, '#4aa3df', 8) for k in range(12)), x, y, 1, rot)
b = title('A spark jumps from the comb')
b += comb(120, 260) + path('M470,310 L690,310 L690,370 L470,370Z', 'none') if False else ''
b += comb(100, 280) + ''.join(circ(430 + 36 * k, 330 - 20 * (k % 2), 8, '#fff') for k in range(1)) + path('M370,320 L410,300 L400,330 L450,310 L430,350', 'none', 6, '#ffd84a') + rect(480, 270, 180, 140, '#e8ecf2', 10) + T(570, 350, 'doorknob', 's') if False else ''
b += comb(80, 260) + wl([(350, 300), (390, 270), (400, 310), (450, 280), (490, 320)], '#f2a516', 6) + rect(500, 260, 220, 100, '#c9ced8', 10) + T(610, 320, 'metal', 's') + T(400, 460, 'electrons jump across the gap', 's') + circ(380, 340, 7, BLUE) + T(380, 380, 'e', 's')
put(u, 'term.2', b)
b = title('A speck of dust in a sunbeam')
b += rect(60, 90, 140, 400, '#6b4a3a', 4) + path('M200,160 L720,300 L720,460 L200,330Z', '#fff3b8') + ''.join(circ(300 + 70 * k, 245 + 22 * k + 12 * (k % 2), 4, '#6b4a3a') for k in range(6)) + T(450, 410, 'each speck is a particle', 's') + T(130, 130, 'window', 's')
put(u, 'term.4', b)
b = title('Hydrogen fills some weather balloons')
b += path('M400,100 C520,100 540,260 460,330 C420,365 420,380 430,400 L370,400 C380,380 380,365 340,330 C260,260 280,100 400,100Z', '#e8593b') + T(400, 230, 'H', 't').replace('class="t"', 'class="t" style="font-size:70px;fill:#fff6e0;stroke:#1f2440"') + thin(400, 400, 400, 460, INK, 3) + rect(370, 460, 60, 40, '#fff', 6) + T(400, 540, 'the lightest gas', 's')
put(u, 'term.7', b)
b = title('A rubbed comb picks up paper')
b += comb(170, 190, 0) + ''.join(rect(220 + 50 * k, 330 + 10 * (k % 2), 28, 22, '#fff', 3) for k in range(5)) + ''.join(T(190 + 50 * k, 225, '-', 's') for k in range(0)) + ''.join(T(200 + 40 * k, 170, '-', 't') for k in range(6)) + T(400, 480, 'comb gained charge, so it attracts the paper', 's') + ''.join(thin(234 + 50 * k, 322, 234 + 50 * k, 285, RED, 3) for k in range(5))
put(u, 'term.10', b)
b = title('A bead of water on steel')
b += rect(60, 400, 680, 40, STEEL, 6) + path('M270,400 Q270,260 400,260 Q530,260 530,400Z', WATER) + ''.join(circ(320 + 40 * (k % 5), 320 + 30 * (k // 5), 11, '#2f7fb8') for k in range(10)) + ''.join(thin(320 + 40 * k + 11, 320, 320 + 40 * (k + 1) - 11, 320, RED, 4) for k in range(4)) + T(400, 500, 'hydrogen bonds hold the molecules together', 's') + T(400, 210, 'bead stays round', 's')
put(u, 'term.14', b)
b = title('Steam is full of water vapour')
b += path('M250,330 L550,330 L530,480 L270,480Z', '#8a8a92') + rect(270, 300, 260, 40, '#6b6b78', 6) + rect(260, 400, 20, 40, '#3a3a44', 4) + ''.join(wl([(310 + 60 * k + 10 * math.sin(i / 9), 290 - i) for i in range(0, 170, 5)], '#e8ecf2', 10) for k in range(3)) + ''.join(path(f'M{300+k*100},540 Q{280+k*100},510 {305+k*100},490 Q{330+k*100},515 {320+k*100},540Z', ORG) for k in range(3)) + T(400, 120, 'water vapour rises', 's')
put(u, 'term.16', b)
b = title('Methane: the gas in kitchen pipes')
b += circ(240, 300, 40, '#c9ced8') + '<text x="240" y="312" text-anchor="middle" style="font:700 32px sans-serif;fill:#1f2440">C</text>' + ''.join(thin(240, 300, 240 + dx, 300 + dy, INK, 5) + circ(240 + dx, 300 + dy, 22, '#fff') for dx, dy in ((0, -100), (0, 100), (-100, 0), (100, 0)))
b += T(240, 450, 'CH4: 1 carbon, 4 hydrogen', 's') + rect(520, 270, 240, 60, '#c9ced8', 14) + path('M640,270 L640,200', 'none', 6) + T(640, 190, 'kitchen pipeline', 's') + T(640, 380, 'mostly methane', 's')
put(u, 'term.17', b)
b = title('Same push, small point: more pressure')
b += rect(120, 380, 560, 120, '#d9a867', 6) + path('M390,200 L410,200 L410,300 L400,380 L390,300Z', STEEL) + rect(350, 160, 100, 40, '#e8593b', 6) + arrow(400, 70, 400, 150) + T(400, 56, 'thumb pushes', 's').replace('y="56"', 'y="62"') if False else ''
b += rect(120, 400, 560, 100, '#d9a867', 6) + path('M390,250 L410,250 L410,330 L400,400 L390,330Z', STEEL) + rect(340, 210, 120, 40, '#e8593b', 6) + arrow(400, 120, 400, 205) + T(400, 100, 'push on the head', 's') + T(560, 290, 'small point: all the push', 's', 'middle') + T(560, 320, 'in a tiny area', 's')
put(u, 'term.21', b)
b = title('Steam blows the cooker whistle')
b += path('M230,300 L570,300 L560,480 L240,480Z', STEEL) + rect(220, 260, 360, 50, '#8f8f98', 10) + rect(380, 220, 40, 40, '#4a4f66', 4) + ''.join(wl([(430 + 8 * k + 6 * math.sin(i / 8), 215 - i) for i in range(0, 90, 5)], '#e8ecf2', 8) for k in range(2)) + thin(600, 280, 650, 280, INK, 10) + T(400, 540, 'trapped steam escapes through a small valve', 's') + T(440, 100, 'whistle', 's')
put(u, 'term.22', b)
b = title('Very clean water can stay liquid below zero')
b += path('M330,160 L330,100 L470,100 L470,160 Q540,200 540,280 L540,480 L260,480 L260,280 Q260,200 330,160Z', '#e7f4fb') + rect(262, 280, 276, 196, WATER, 4) + T(400, 400, '-5 C', 't') + T(400, 540, 'still liquid, not ice', 's')
put(u, 'term.24', b)
b = title('Frost wedging breaks rock')
b += path('M60,120 L330,120 L330,470 L60,470Z', '#8a8f9a') + path('M330,120 L420,120 L360,300 L420,470 L330,470Z', '#8a8f9a') if False else ''
b += path('M60,90 L400,90 L400,480 L60,480Z', '#8a8f9a') + path('M240,90 L270,200 L240,300 L280,480', 'none', 10, '#d6f0fb') + ''.join(path(f'M{440+k*60},{540-k*14} l30,-22 l30,20 l-12,30Z', '#8a8f9a') for k in range(5)) + T(480, 300, 'water freezes in the crack,', 's', 'start') + T(480, 330, 'ice pushes it wider', 's', 'start') + T(600, 580, 'broken stones below', 's')
put(u, 'term.28', b)
b = title('An ice stupa in Ladakh')
b += ground(480, '#c9b17a') + path('M250,480 L400,110 L550,480Z', '#e7f4fb') + path('M400,110 L360,200 L440,200Z', '#fff') + T(400, 560, 'winter water kept as ice until the fields are sown', 's').replace('winter water kept as ice until the fields are sown', 'winter water stored as ice')
put(u, 'term.29', b)
b = title('A paper clip rests on the water surface')
b += rect(60, 330, 680, 250, WATER, 4) + path('M60,330 q30,-6 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0', 'none') + path('M330,320 L470,320 Q490,320 490,300 Q490,280 470,280 L350,280 Q335,280 335,295', 'none', 5, GREY) + path('M335,320 Q310,320 310,300 Q310,270 345,270 L450,270 Q475,270 475,295 L475,300', 'none', 5, GREY) if False else ''
b += path('M60,330 q30,-8 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0', 'none') + rect(320, 305, 160, 18, STEEL, 9) + T(400, 250, 'paper clip', 's') + arrow(400, 262, 400, 298) + T(400, 450, 'water surface acts like a thin skin', 's')
put(u, 'term.30', b)
b = title('Soap lifts grease off a dish')
b += path('M100,420 Q400,480 700,420 L700,450 Q400,510 100,450Z', '#e8ecf2') + el(330, 400, 70, 25, '#f2c249') + T(330, 380, 'grease', 's') + ''.join(circ(480 + 60 * k, 360 + 20 * (k % 2), 12, '#e8593b') + thin(480 + 60 * k, 372 + 20 * (k % 2), 480 + 60 * k, 402 + 20 * (k % 2), INK, 4) for k in range(3)) + T(400, 520, 'soap molecules: one end holds grease, one end holds water', 's') + ''.join(circ(260 + 30 * k, 340, 11, '#e8593b') + thin(260 + 30 * k, 351, 260 + 30 * k, 380, INK, 4) for k in range(5))
put(u, 'term.31', b)
b = title('A mosquito larva hangs under the surface')
b += rect(60, 300, 680, 280, WATER, 4) + path('M60,300 q30,-8 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0', 'none') + path('M300,360 Q330,330 380,350 Q440,365 480,350', 'none', 18, '#9b8b6b') + circ(290, 362, 16, '#9b8b6b') + thin(480, 350, 495, 304, INK, 6) + T(400, 450, 'larva', 's') + T(400, 520, 'breathes air through a tube', 's') + T(400, 250, 'puddle surface', 's')
put(u, 'term.34', b)
b = title('Sap rises from roots to leaves')
b += rect(380, 220, 40, 280, '#8b5a2b', 4) + circ(400, 160, 100, '#5fae4a') + ''.join(thin(400, 450 - 40 * k, 400, 410 - 40 * k, WATER, 8) for k in range(0)) + arrow(400, 470, 400, 260) + ''.join(thin(380 - 60 * k, 500, 330 - 60 * k, 540, '#8b5a2b', 6) for k in range(3)) + ''.join(thin(420 + 60 * k, 500, 470 + 60 * k, 540, '#8b5a2b', 6) for k in range(3)) + T(560, 380, 'sap goes up', 's') + T(560, 160, 'leaves', 's') + T(250, 560, 'roots', 's')
put(u, 'term.36', b)
b = title('Hydrogen and oxygen are elements; water is not')
b += circ(200, 300, 70, '#fff') + T(200, 325, 'H', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(200, 420, 'hydrogen', 's') + T(200, 450, 'an element', 's') + circ(400, 300, 70, '#fff') + T(400, 325, 'O', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(400, 420, 'oxygen', 's') + T(400, 450, 'an element', 's')
b += circ(630, 300, 50, RED) + circ(570, 360, 30, '#fff') + circ(690, 360, 30, '#fff') + T(630, 310, 'O', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#e8593b"') + T(630, 450, 'water', 's') + T(630, 480, 'made of both', 's') + T(300, 305, '+', 't') + T(520, 305, '=', 't')
put(u, 'term.38', b)
b = title('A comet with glassy ice')
b += path('M320,280 Q700,200 760,100 Q640,310 360,340Z', '#e7f4fb') + circ(290, 300, 60, '#8a8a92') + dot(270, 285, 8, '#6e6e76') + dot(310, 320, 6, '#6e6e76') + T(290, 400, 'comet', 's') + T(560, 340, 'tail of gas and dust', 's') + T(400, 520, 'much of its ice is thought to be glassy', 's')
put(u, 'term.40', b)
b = title('A hypothesis: two liquids mixed?')
b += tumbler(300, 150, 200, 280, WATER, .8) + scatter(320, 220, 160, 190, 14, 2, 8, ('#4aa3df', '#b8e0f5')) + T(400, 120, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(400, 520, 'a guess still being tested', 's')
put(u, 'term.41', b)
b = title('A bacterium: a single cell')
b += el(400, 300, 170, 80, '#9bd36b') + ''.join(wl(sine(0, 0, 0, 0, 1), INK, 1) for _ in range(0)) + dot(360, 290, 8, '#3b7a2c') + dot(450, 315, 8, '#3b7a2c') + wl(sine(230, 300, 100, 10, 40), '#3b7a2c', 5) + T(400, 440, 'one cell, living on her own', 's')
put(u, 'term.42', b)
b = title('Atta and water make dough')
b += path('M180,330 L620,330 L590,480 L210,480Z', '#c9ced8') + path('M220,330 Q400,230 580,330Z', '#f3e0b0') + path('M290,150 q20,40 0,60 q-20,-20 0,-60', WATER) if False else ''
b += path('M180,330 L620,330 L590,480 L210,480Z', '#c9ced8') + path('M220,330 Q400,230 580,330Z', '#f3e0b0') + drop(380, 150, 1.6) + arrow(380, 200, 380, 260) + T(480, 160, 'water', 's', 'start') + T(400, 540, 'flour + water = dough', 's')
put(u, 'term.45', b)

# ================= solids-liquids-gases =================
u = U + 'solids-liquids-gases.L5'
b = title('Buttermilk takes the shape of its container')
b += path('M120,150 L180,150 L175,420 L125,420Z', STEEL) + path('M125,300 L175,300 L173,415 L127,415Z', '#fffaf0') + g(path('M0,0 L60,0 L55,270 L5,270Z', STEEL), 220, 190, 1, 100) if False else ''
b += path('M110,130 L230,130 L220,400 L120,400Z', STEEL) + path('M118,260 L222,260 L220,396 L120,396Z', '#fffaf0') + T(170, 450, 'tall tumbler', 's') + arrow(250, 260, 380, 330) + path('M430,330 L750,330 Q740,450 590,450 Q440,450 430,330Z', '#c9ced8') + path('M455,380 L725,380 Q715,435 590,435 Q465,435 455,380Z', '#fffaf0') + T(590, 500, 'wide bowl', 's') + T(400, 560, 'a liquid fills the shape it is in', 's')
put(u, 'term.2', b)
b = title('An oxygen cylinder by a hospital bed')
b += rect(60, 380, 400, 60, '#e8ecf2', 8) + rect(60, 340, 400, 40, '#9bd9ee', 8) + rect(60, 440, 12, 80, GREY, 2) + rect(448, 440, 12, 80, GREY, 2) + rect(540, 170, 90, 350, '#4aa3df', 40) + rect(565, 140, 40, 40, STEEL, 6) + T(585, 360, 'O2', 't') + path('M585,150 Q560,80 470,100 Q400,110 380,200', 'none', 5) + path('M380,200 Q340,200 340,240 Q340,290 395,280 Q410,230 380,200Z', '#d6f0fb') + T(585, 570, 'oxygen: a gas under pressure', 's') + T(250, 520, 'bed', 's')
put(u, 'term.11', b)
b = title('A hair is thick next to dust specks')
b += path('M60,230 L740,230 L740,330 L60,330Z', '#6b4a3a') + T(400, 290, 'one hair (magnified)', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#6b4a3a"') + ''.join(circ(150 + 90 * k, 420 + 15 * (k % 2), 4, INK) for k in range(7)) + T(400, 490, 'tiny specks, each far thinner than the hair', 's') + T(400, 150, 'width of a hair', 's') + thin(400, 175, 400, 228, INK, 3)
put(u, 'term.19', b)
b = title('Cylinder top ring: 15.8')
b += circ(400, 300, 200, '#4a4f66') + circ(400, 300, 150, '#c9ced8') + circ(400, 300, 100, '#4a4f66') + T(400, 316, '15.8', 't').replace('class="t"', 'class="t" style="font-size:60px;fill:#fff;stroke:#4a4f66"') + T(400, 560, 'painted number inside the ring', 's')
put(u, 'story.3', b)
b = title('Haze round lamps on a city road at dusk')
b += rect(0, 380, 800, 220, '#4a4f66', 0) + ''.join(rect(40 + 160 * k, 480, 80, 10, '#fff6e0', 3) for k in range(5)) + rect(0, 0, 800, 380, '#3b3f66', 0) + ''.join(circ(150 + 250 * k, 160, 90, '#f6c744') if False else f'<circle cx="{150+250*k}" cy="160" r="95" fill="#ffd84a" opacity=".25"/><circle cx="{150+250*k}" cy="160" r="60" fill="#ffd84a" opacity=".35"/>' + thin(150 + 250 * k, 190, 150 + 250 * k, 390, '#1f2440', 10) + circ(150 + 250 * k, 160, 22, '#fff3b8') for k in range(3))
b += rect(300, 400, 220, 70, RED, 12) + rect(320, 410, 40, 25, '#d6f0fb', 4) + rect(375, 410, 40, 25, '#d6f0fb', 4) + rect(430, 410, 40, 25, '#d6f0fb', 4) + circ(340, 475, 20, '#222') + circ(480, 475, 20, '#222') + T(400, 565, 'tiny drops and dust scatter the light into haze', 's')
put(u, 'term.18', b)

# ================= dark matter =================
u = 'sci.story-of-universe.dark-matter-and-energy.L5'
def scale(x, y): return rect(x - 110, y + 80, 220, 20, '#c9ced8', 6) + thin(x, y + 80, x, y + 30, INK, 6) + path(f'M{x-120},{y+30} L{x+120},{y+30}', 'none', 6) if False else rect(x - 100, y + 70, 200, 26, '#c9ced8', 6) + rect(x - 8, y + 40, 16, 32, '#8f8f98', 3)
b = title('Empty and full: the scale tells')
b += scale(230, 280) + tumbler(180, 150, 100, 150, 'none', 0) + scale(570, 280) + tumbler(520, 150, 100, 150, WATER, .9).replace('#7cc4ee', '#7cc4ee') + T(230, 440, 'empty: less', 's') + T(570, 440, 'full: more', 's') + T(400, 540, 'matter has mass', 's')
put(u, 'term.2', b)
b = title('A stone, a leaf, a puff of air')
b += path('M100,320 Q95,270 150,260 Q205,265 200,320 Q150,345 100,320Z', '#8a8a92') + T(150, 400, 'stone', 's') + path('M340,300 Q400,240 470,290 Q410,350 340,300Z', GREEN) + thin(345, 300, 460, 290, INK, 3) + T(400, 400, 'leaf', 's') + ''.join(wl(sine(560, 270 + 24 * k, 150, 8, 50, k), '#aeb8c4', 5) for k in range(3)) + T(640, 400, 'air', 's') + T(400, 520, 'all are matter', 's')
put(u, 'term.3', b)
b = title('Reading print through a clear bottle')
b += rect(120, 150, 560, 300, '#fffaf0', 6) + ''.join(thin(150, 190 + 36 * k, 650, 190 + 36 * k, '#6b6f7a', 6) for k in range(7)) + path('M330,100 L330,170 Q280,200 280,260 L280,500 L520,500 L520,260 Q470,200 470,170 L470,100Z', '#aee0f8', None, None, 'opacity=".45"') + T(400, 560, 'light passes through: you can read', 's')
put(u, 'term.21', b)
b = title('A tiny dot flying straight')
b += circ(150, 300, 14, RED) + ''.join(thin(150 + 40 * k, 300, 120 + 40 * k, 300, '#aeb8c4', 5) for k in range(0)) + thin(180, 300, 640, 300, INK, 4) + arrow(640, 300, 720, 300) + T(150, 350, 'tiny particle', 's') + T(400, 260, 'goes straight on', 's') + T(400, 450, 'passes through almost everything', 's')
put(u, 'term.23', b)
b = title('Cycle, tea, Sun: each has energy')
b += circ(150, 380, 40, 'none') + circ(250, 380, 40, 'none') + path('M150,380 L200,300 L250,380 M200,300 L190,270 L220,270', 'none', 5) + arrow(260, 280, 310, 250) + T(200, 470, 'a cycle', 's') if False else ''
b += circ(120, 380, 36, 'none') + circ(250, 380, 36, 'none') + path('M120,380 L180,320 L250,380 M180,320 L160,295 L190,290', 'none', 5) + arrow(270, 300, 320, 270) + T(190, 470, 'a moving cycle', 's')
b += rect(380, 330, 90, 80, '#fff', 10) + path('M470,350 q35,0 35,25 q0,25 -35,25', 'none', 7) + hot(400, 320, 2) + arrow(480, 300, 530, 270) + T(440, 470, 'hot tea', 's') + sun(650, 350, 50) + arrow(650, 270, 650, 210) + T(650, 470, 'the Sun', 's')
put(u, 'term.33', b)
b = title('A gap between two stars')
b += stars if False else ''
b += rect(0, 90, 800, 430, '#1f2440', 0) + ''.join(circ(x, y, r, '#ffd84a') for x, y, r in ((160, 300, 30), (640, 300, 30))) + ''.join(thin(180 + 40 * k, 240 + 30 * (k % 2) * 0 + 20 * k % 80, 220 + 40 * k, 240 + 20 * k % 80, 'none', 1) for k in range(0)) + ''.join(f'<line x1="220" y1="{y}" x2="570" y2="{y}" stroke="#fff6e0" stroke-width="4" stroke-dasharray="10 8"/><polygon points="585,{y} 565,{y-9} 565,{y+9}" fill="#fff6e0"/>' for y in (260, 300, 340)) + T(400, 450, 'empty space; light and pulls cross it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(u, 'term.35', b)
b = title('Two tapes, two slightly different readings')
b += circ(130, 300, 40, '#c9ced8') + circ(670, 300, 40, '#c9ced8') + rect(180, 240, 440, 40, '#f6c744', 4) + ''.join(thin(200 + 40 * k, 240, 200 + 40 * k, 258, INK, 3) for k in range(11)) + T(400, 225, 'tape 1: 70', 's') + rect(180, 330, 440, 40, '#7ab648', 4) + ''.join(thin(200 + 40 * k, 330, 200 + 40 * k, 348, INK, 3) for k in range(11)) + T(400, 405, 'tape 2: 73', 's') + T(400, 500, 'the two numbers do not agree yet', 's')
put(u, 'term.36', b)
b = title('A ruler beside a measured bar')
b += T(400, 170, '12.6', 't') + rect(150, 200, 500, 50, '#4aa3df', 4) + rect(150, 300, 500, 60, '#f6c744', 4) + ''.join(thin(150 + 50 * k, 300, 150 + 50 * k, 330 if k % 2 == 0 else 320, INK, 3) for k in range(11)) + T(400, 410, 'ruler', 's') + T(400, 510, 'a measurement has a number and a size', 's')
put(u, 'term.38', b)
b = title('Two views, one graph')
b += rect(260, 280, 280, 220, '#fff', 8) + wl([(290, 460), (340, 420), (390, 440), (450, 350), (510, 320)], RED, 5) + thin(285, 480, 520, 480, INK, 3) + thin(285, 480, 285, 300, INK, 3)
b += path('M70,100 L250,100 Q270,100 270,120 L270,190 Q270,210 250,210 L150,210 L110,250 L120,210 L90,210 Q70,210 70,190Z', '#fff') + T(170, 165, 'it means this', 's') + path('M730,100 L550,100 Q530,100 530,120 L530,190 Q530,210 550,210 L650,210 L690,250 L680,210 L710,210 Q730,210 730,190Z', '#fff') + T(630, 165, 'or maybe this', 's')
put(u, 'term.39', b)
b = title('Look closer at notes and graph')
b += rect(220, 280, 260, 220, '#fff', 10) + ''.join(thin(250, 330 + 30 * k, 450, 330 + 30 * k, '#aeb8c4', 3) for k in range(5)) + wl([(250, 460), (300, 420), (350, 440), (400, 380), (450, 350)], RED, 4) + circ(540, 250, 70, 'none').replace('fill="none"', 'fill="#d6f0fb" fill-opacity=".5"') + thin(590, 300, 660, 380, INK, 14) + T(400, 560, 'check the notes against the graph', 's')
put(u, 'term.40', b)

# ================= fate-of-universe =================
u = 'sci.story-of-universe.fate-of-universe.L5'
b = title('An apple falls; two stars curve together')
b += rect(0, 440, 400, 160, '#7ab648', 0) + path('M200,430 L200,350', 'none', 8, '#8b5a2b') + circ(200, 150, 28, RED) + arrow(200, 190, 200, 400) + T(200, 520, 'apple falls', 's') + ''.join(circ(x, y, 28, '#f6c744') for x, y in ((520, 400), (680, 400))) + path('M550,370 Q600,300 650,370', 'none', 5, INK, 'stroke-dasharray="8 7"') if False else ''
b += circ(200, 190, 30, RED) + thin(200, 160, 215, 135, '#5a8a3a', 6) + arrow(200, 235, 200, 400) + rect(60, 440, 280, 50, '#7ab648', 6) + T(200, 540, 'apple falls', 's') + circ(520, 300, 34, '#f6c744') + circ(680, 300, 34, '#f6c744') + path('M560,320 Q600,370 640,320', 'none', 4, INK, 'marker-end="url(#a)"').replace('marker-end', 'x') + arrow(560, 290, 620, 250) if False else ''
b += circ(200, 190, 30, RED) + thin(200, 160, 215, 135, '#5a8a3a', 6) + arrow(200, 235, 200, 400) + rect(60, 440, 280, 50, '#7ab648', 6) + T(200, 540, 'apple falls', 's') + circ(530, 320, 34, '#f6c744') + circ(690, 320, 34, '#f6c744') + arrow(580, 300, 620, 300) + arrow(640, 300, 600, 300) if False else ''
b += circ(200, 190, 30, RED) + thin(200, 160, 215, 135, '#5a8a3a', 6) + arrow(200, 235, 200, 400) + rect(60, 440, 280, 50, '#7ab648', 6) + T(200, 540, 'apple falls', 's') + circ(530, 320, 34, '#f6c744') + circ(690, 320, 34, '#f6c744') + arrow(580, 320, 610, 320) + arrow(640, 320, 610, 320) + T(610, 410, 'stars pull each other', 's')
put(u, 'term.4', b)
b = title('Dots joined by tape on a stretching strip')
b += rect(60, 250, 680, 80, '#fffaf0', 6) + circ(180, 290, 16, RED) + circ(360, 290, 16, RED) + thin(196, 290, 344, 290, '#f6c744', 8) + T(270, 330, 'tape', 's') if False else ''
b += rect(60, 200, 340, 70, '#fffaf0', 6) + circ(140, 235, 14, RED) + circ(260, 235, 14, RED) + thin(154, 235, 246, 235, '#f6c744', 8) + T(230, 300, 'before', 's') + rect(60, 360, 680, 70, '#fffaf0', 6) + circ(140, 395, 14, RED) + circ(560, 395, 14, RED) + thin(154, 395, 546, 395, '#f6c744', 8) + T(400, 470, 'strip stretched: dots further apart', 's') + arrow(300, 310, 300, 350)
put(u, 'term.8', b)
b = title('Balls joined in a ring')
b += ''.join(circ(400 + 150 * math.cos(math.radians(k * 45)), 300 + 150 * math.sin(math.radians(k * 45)), 28, '#f6c744') for k in range(8)) + T(400, 310, 'a cluster', 's') + T(400, 540, 'small balls held in a ring', 's')
put(u, 'term.9', b)
b = title('Small balls join into one big one')
b += ''.join(circ(x, y, 22, '#f6c744') for x, y in ((100, 250), (160, 350), (240, 260), (200, 340))) + arrow(300, 300, 420, 300) + circ(560, 300, 70, ORG) + ''.join(thin(560 + math.cos(a) * 90, 300 + math.sin(a) * 90, 560 + math.cos(a) * 125, 300 + math.sin(a) * 125, '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + T(400, 460, 'four join: one bigger, with a flash', 's')
put(u, 'term.10', b)
b = title('A small ball and a much bigger ball')
b += thin(400, 200, 400, 420, INK, 6) + rect(380, 420, 40, 40, STEEL, 4) + thin(180, 230, 620, 200, INK, 6) + circ(200, 200, 30, '#f6c744') + circ(580, 160, 80, '#4aa3df') + T(200, 150, 'small', 's') + T(580, 70, 'much bigger', 's') if False else ''
b += thin(400, 200, 400, 440, INK, 6) + rect(350, 440, 100, 24, STEEL, 4) + thin(190, 200, 610, 200, INK, 6) + thin(220, 200, 220, 250, INK, 3) + thin(580, 200, 580, 250, INK, 3) + path('M170,250 L270,250 L250,260 L190,260Z', STEEL) + circ(220, 225, 24, '#f6c744') + path('M500,250 L660,250 L640,260 L520,260Z', STEEL) + circ(580, 190, 60, '#4aa3df') + T(220, 320, 'small', 's') + T(580, 320, 'much bigger', 's')
put(u, 'term.14', b)
b = title('Tiny dots drifting in a beam of light')
b += path('M60,160 L740,260 L740,400 L60,320Z', '#fff3b8') + ''.join(circ(150 + 100 * k, 250 + 12 * k + 20 * (k % 2), 5, INK) for k in range(6)) + T(400, 500, 'light shows the specks that were hidden', 's')
put(u, 'term.15', b)
b = title('A galaxy with a halo no telescope sees')
b += '<rect width="800" height="600" fill="#1f2440"/>' + title('A galaxy inside a hidden halo').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"') + el(400, 300, 120, 40, '#ffd84a') + el(400, 300, 70, 22, '#fff3b8') + circ(400, 300, 230, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="3 10"').replace('class="o"', 'class="o" style="stroke:#9aa0ab"') + ''.join(circ(400 + 230 * math.cos(k * .5), 300 + 230 * math.sin(k * .5), 5, '#9aa0ab') for k in range(13)) + T(400, 580, 'dots: unseen matter around it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put(u, 'term.16', b)
b = title('The same small push everywhere')
b += rect(120, 110, 560, 380, '#fffaf0', 8) + ''.join(arrow(150 + 105 * c, 170 + 110 * r, 190 + 105 * c, 170 + 110 * r) for c in range(5) for r in range(3)) + T(400, 550, 'every part of the box gets the same push', 's')
put(u, 'term.18', b)
b = title('Tea and room: the same shade')
b += rect(60, 110, 680, 400, '#e0a96d', 8) + rect(320, 290, 120, 110, '#e0a96d', 12) + path('M440,315 q50,0 50,35 q0,35 -50,35', 'none', 10, '#e0a96d') if False else ''
b += rect(60, 110, 680, 400, '#e8c9a0', 8) + rect(300, 280, 140, 130, '#e8c9a0', 14) + path('M440,305 q55,0 55,40 q0,40 -55,40', 'none', 10, INK) + T(400, 550, 'tea and room at the same temperature', 's')
put(u, 'term.20', b)
b = title('Into a point and out the other side')
b += path('M80,170 Q380,170 400,300 Q420,430 720,430', 'none', 6, INK, 'marker-end="url(#a)"') + circ(400, 300, 10, RED) + T(400, 350, 'point', 's') if False else ''
b += path('M80,170 Q370,180 392,290', 'none', 6, INK, 'marker-end="url(#a)"') + circ(400, 300, 12, RED) + path('M408,310 Q430,420 720,430', 'none', 6, INK, 'marker-end="url(#a)"') + T(400, 350, 'point', 's') + T(400, 540, 'in one side, out the other', 's')
put(u, 'term.23', b)
b = title('Same dots at three moments')
for k, lab in enumerate(('now', 'later', 'later still')):
    x = 40 + k * 250
    b += rect(x, 130, 220, 280, '#fffaf0', 8) + scatter(x + 10, 140, 200, 260, 9, 11 + k * 5, 7, (BLUE,)) + T(x + 110, 450, lab, 's')
b += T(400, 540, 'the number of dots stays the same', 's')
put(u, 'term.26', b)
b = title('A ruler held up to a question')
b += rect(120, 220, 460, 60, '#f6c744', 4) + ''.join(thin(140 + 40 * k, 220, 140 + 40 * k, 250 if k % 2 == 0 else 240, INK, 3) for k in range(11)) + T(660, 300, '?', 't').replace('class="t"', 'class="t" style="font-size:150px"') + rect(120, 380, 90, 90, '#fff', 12) + T(165, 440, 'yes', 's') + rect(250, 380, 90, 90, '#fff', 12) + T(295, 440, 'no', 's') + T(400, 540, 'does the measurement answer it?', 's')
put(u, 'term.29', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
