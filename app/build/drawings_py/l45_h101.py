"""Code-drawn diagrams for Science L5 units: animal minds, body plans, invertebrates, vertebrate groups, bones and joints,
digestion, energy from food, heart blood breath, how babies grow.
python3 app/build/drawings_py/l45_h101.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, INK
from l45_h4 import rect, path, thin, dashed, T, title, sc, wl, sine, tube, drop, pol, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL

out = {}
AM, BP, INV, VG, BONE, DIG, EN, HB, BABY = ('sci.animals.animal-minds.L5', 'sci.animals.body-plans.L5', 'sci.animals.invertebrates.L5',
    'sci.animals.vertebrate-groups.L5', 'sci.body.bones-and-joints.L5', 'sci.body.digestion.L5', 'sci.body.energy-from-food.L5',
    'sci.body.heart-blood-breath.L5', 'sci.body.how-babies-grow.L5')
def put(uid, key, body, bgc='#fff6e0'): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 11 + w * 2
    p = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return thin(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 2.5)
def tag(x, y, s, a='middle'): return T(x, y, s, 's', a)
def tumbler(x, y, w, h, fill=None, lvl=.7):
    b = ''
    if fill: b += f'<rect x="{x+3}" y="{y+h*(1-lvl)}" width="{w-6}" height="{h*lvl-3}" fill="{fill}"/>'
    return b + f'<path class="o n" d="M{x},{y} L{x+8},{y+h} L{x+w-8},{y+h} L{x+w},{y}"/>'
def hexes(x0, y0, cols, rows, r=34, f='#f6c744'):
    b = ''
    for i in range(cols):
        for j in range(rows):
            cx, cy = x0 + i * r * 1.75, y0 + j * r * 2 + (r if i % 2 else 0)
            b += poly([pol(cx, cy, r, 60 * k + 30) for k in range(6)], f)
    return b
def sunb(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 12), y + math.sin(a) * (r + 12), x + math.cos(a) * (r + 30), y + math.sin(a) * (r + 30), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def bee(x, y, s=1, rot=0):
    b = el(-30, 0, 34, 22, '#f6c744') + ''.join(thin(-30 + k * 14, -20 + abs(k) * 3, -30 + k * 14, 20 - abs(k) * 3, INK, 6) for k in (-1, 0, 1))
    b += el(0, -24, 28, 12, '#d8f0ff', -20) + circ(14, 0, 17, '#8b5a2b') + circ(40, -2, 13, '#6b4a3a') + dot(45, -6, 3, '#fff')
    b += line([(46, -12), (62, -34)], 3) + line([(40, -14), (46, -40)], 3)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def hen(x, y, s=1):
    b = line([(-10, 40), (-10, 85)]) + line([(15, 40), (15, 85)]) + el(0, 0, 55, 42, '#c8793b') + el(-20, -8, 28, 18, '#a85f2a', -20)
    b += poly([(-50, -15), (-85, -45), (-62, 10)], '#a85f2a') + circ(52, -42, 20, '#c8793b') + poly([(70, -44), (92, -38), (70, -32)], '#f6c744')
    b += poly([(42, -60), (50, -78), (56, -62), (62, -76), (66, -58)], RED) + dot(56, -46, 4) + poly([(62, -22), (70, -10), (58, -14)], RED)
    return sc(b, x, y, s)
def octo(x, y, s=1, f='#c27ba0'):
    b = ''
    for k in range(8):
        a = -150 + k * 300 / 7
        x1, y1 = pol(0, 40, 160, a * .5 + 180)
        b += f'<path class="o n" d="M{(k-3.5)*22},40 Q{(k-3.5)*34},{110+k%2*14} {(k-3.5)*46},{150+(k%2)*-10}" style="stroke-width:14;stroke:{INK}"/><path d="M{(k-3.5)*22},40 Q{(k-3.5)*34},{110+k%2*14} {(k-3.5)*46},{150+(k%2)*-10}" fill="none" stroke="{f}" stroke-width="8" stroke-linecap="round"/>'
    b += el(0, -50, 85, 100, f) + el(0, 40, 80, 42, f) + circ(-34, 36, 16, '#fff') + circ(34, 36, 16, '#fff') + dot(-34, 38, 7) + dot(34, 38, 7)
    return sc(b, x, y, s)
def mark_tick(x, y, c=GREEN): return f'<polyline points="{x-14},{y} {x-4},{y+12} {x+16},{y-14}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def mark_cross(x, y, c=RED): return thin(x - 12, y - 12, x + 12, y + 12, c, 6) + thin(x + 12, y - 12, x - 12, y + 12, c, 6)
def phone(x, y, s, label):
    return rect(x, y, 90, 150, '#2a2f45', 14) + rect(x + 8, y + 16, 74, 110, '#e9f6ff', 4) + T(x + 45, y + 80, label, 's')
def beads(x, y, n, f, r=14, gap=2): return ''.join(circ(x + i * (2 * r + gap), y, r, f) for i in range(n))
def bottle(x, y, w=70, h=130, fill=None, cap='#e8593b', lvl=.5):
    b = rect(x + w * .3, y - 26, w * .4, 26, cap, 4) + f'<path class="o" d="M{x+w*.3},{y} Q{x},{y+20} {x},{y+45} L{x},{y+h} L{x+w},{y+h} L{x+w},{y+45} Q{x+w},{y+20} {x+w*.7},{y}Z" fill="#e8f6ff"/>'
    return b + (f'<rect x="{x+4}" y="{y+h*(1-lvl)}" width="{w-8}" height="{h*lvl-4}" fill="{fill}"/>' if fill else '')
def bone(x, y, L=300, w=34, rot=0, f='#fff'):
    b = f'<rect class="o" x="{-L/2}" y="{-w/2}" width="{L}" height="{w}" rx="8" fill="{f}"/>'
    for sx in (-1, 1):
        for sy in (-1, 1): b += circ(sx * L / 2, sy * w * .65, w * .6, f)
    b += f'<rect x="{-L/2+8}" y="{-w/2+3}" width="{L-16}" height="{w-6}" fill="{f}"/>'
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'

# ---------- animal minds ----------
put(AM, 'term.1', rect(40, 40, 720, 420, '#e8a93c', 18) + hexes(70, 80, 9, 5, 36, '#f6d27a')
    + wl(sine(250, 250, 300, 30, 150, 0), RED, 6) + dashed([(250, 250), (550, 250)], INK, 3)
    + bee(400, 250, 1.6, 0) + bee(230, 140, 1, 60) + bee(560, 140, 1, 120) + bee(230, 370, 1, -60) + bee(570, 380, 1, 235)
    + tag(400, 520, 'The waggle dance') + tag(400, 555, 'Wavy run, then back'))
put(AM, 'term.2', rect(40, 60, 440, 480, '#e8a93c', 18) + hexes(80, 110, 5, 4, 38, '#f6d27a') + thin(260, 440, 260, 230, RED, 12) + poly([(260, 160), (220, 240), (300, 240)], RED)
    + dashed([(480, 300), (610, 200)], INK, 4)
    + ''.join(f'<rect x="{560 + i * 8}" y="{430 + (i % 3) * 3}" width="6" height="40" fill="#7ab648"/>' for i in range(14)) + rect(520, 470, 270, 70, '#7ab648', 6)
    + sunb(690, 180)
    + tag(260, 580, 'Up on the comb') + tag(660, 580, 'Towards the Sun'))
put(AM, 'term.10', '<path class="o" d="M300,300 Q440,170 580,300 Q440,400 300,300Z" fill="#fff"/>' + circ(440, 290, 52, '#4aa3df') + circ(440, 290, 24, INK) + dot(425, 275, 7, '#fff')
    + '<path class="o n" d="M300,300 Q440,170 580,300" style="stroke-width:7"/>' + ''.join(thin(330 + i * 40, 262 - abs(i - 3) * 2 + (i - 3) ** 2 * 3, 322 + i * 40, 238 - abs(i - 3) * 2 + (i - 3) ** 2 * 3, INK, 4) for i in range(7))
    + rect(60, 295, 140, 24, '#7cc4ee', 8) + ''.join(thin(215, 307 + k * 20, 270, 307 + k * 12, '#7cc4ee', 5) for k in (-1, 0, 1)) + tag(130, 350, 'Straw') + tag(440, 500, 'Puff of air: blink!') + title('A reflex'))
put(AM, 'term.13', bee(190, 300, 2) + ''.join(
    f'<path class="o" d="M{x-70},{y} Q{x},{y+90} {x+70},{y}Z" fill="{c}"/>' + el(x, y, 70, 14, c2) + T(x + 100, y + 8, lab, 't', 'start') for x, y, c, c2, lab in ((470, 130, '#e8d9a8', '#f6c744', 'Sweet'), (470, 300, '#bdd8a0', '#7ab648', 'Bitter'), (470, 470, '#e8e8ee', '#ffffff', '?')))
)
def neuron(x, y, s=1, rot=0):
    b = ''.join(line([(0, 0), (-70 * math.cos(a), -70 * math.sin(a)), (-100 * math.cos(a + .3), -100 * math.sin(a + .3))], 5) for a in (.6, 1.1, 1.6, 2.1))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}{circ(0, 0, 38, "#f4a6b8")}{dot(0, 0, 12, "#c46f8a")}</g>'
put(AM, 'term.14', neuron(200, 300, 1.2, 0) + line([(240, 300), (330, 300), (420, 290)], 7) + circ(430, 290, 10, '#f4a6b8')
    + neuron(620, 290, 1.1, 0) + ''.join(dot(448 + i * 16, 268 + (i % 2) * 20 + i * 6, 6, ORG) for i in range(4))
    + thin(446, 330, 446, 250, GREY, 3) + tag(430, 215, 'Gap') + tag(200, 470, 'Nerve cell') + tag(620, 470, 'Nerve cell') + tag(440, 120, 'Dots carry the signal') + arr(440, 140, 440, 190))
put(AM, 'term.15', hen(400, 120, 1.1) + line([(400, 215), (400, 270), (210, 330)], 5) + line([(400, 270), (590, 330)], 5)
    + rect(80, 340, 260, 150, '#e8f0f5', 6) + ''.join(thin(80 + k * 26, 340, 80 + k * 26, 490, GREY, 3) for k in range(1, 10)) + ''.join(thin(80, 340 + k * 25, 340, 340 + k * 25, GREY, 3) for k in range(1, 6))
    + rect(460, 340, 260, 150, '#a9794a', 6) + ''.join(dot(480 + (k * 37) % 220, 360 + (k * 53) % 120, 5, '#7a5230') for k in range(18)) + ''.join(el(500 + k * 55, 400 + (k % 2) * 30, 12, 6, '#f6c744') for k in range(4))
    + tag(210, 535, 'Wire floor') + tag(590, 535, 'Loose earth'))
stripes = lambda y: ''.join(rect(i * 50, y, 50, 120, INK if i % 2 else '#fff', 0) for i in range(16))
put(AM, 'expl.2', stripes(60) + stripes(420) + bee(480, 300, 1.7) + ''.join(thin(60 + k * 20, 262 + k * 18, 330 + k * 20, 262 + k * 18, SKY, 5) for k in range(-2, 3))
    + tag(400, 590, 'Stripes rush past her eyes'))
put(AM, 'setup.e1.0', rect(40, 360, 720, 30, '#a9794a', 6) + thin(90, 390, 90, 570, '#7a5230', 14) + thin(710, 390, 710, 570, '#7a5230', 14)
    + rect(70, 290, 190, 70, '#bfe3f5', 8) + ''.join(rect(84 + (k % 4) * 42, 300 + (k // 4) * 30 - 0, 36, 28, '#e8f6ff', 5) for k in range(8)) + tag(165, 280, 'Ice')
    + '<path class="o" d="M300,300 L440,300 L420,360 L320,360Z" fill="#fff"/>' + rect(310, 345, 120, 14, '#e8593b', 2) + tag(370, 285, 'Bowl') + rect(445, 335, 70, 25, '#4aa3df', 3) + tag(480, 320, 'Towel')
    + phone(555, 210, 1, '0:00') + tag(600, 200, 'Timer') + ''.join(circ(660 + (k % 3) * 22, 345 - (k // 3) * 14 + (k % 2) * 4, 11, '#d9a85a') for k in range(6)))
put(AM, 'setup.e2.3', rect(110, 110, 580, 380, '#fff', 8) + thin(110, 190, 690, 190, INK, 4) + ''.join(thin(110, 190 + k * 100, 690, 190 + k * 100, INK, 3) for k in (1, 2)) + thin(530, 110, 530, 490, INK, 4)
    + T(300, 160, 'Right or wrong', 's') + T(610, 160, 'Out of 6', 's')
    + ''.join(T(150, 250 + r * 100, 'ABC'[r], 't') for r in range(3)) + ''.join((mark_tick if (r + c) % 3 else mark_cross)(210 + c * 52, 240 + r * 100) for r in range(3) for c in range(6))
    + ''.join(T(610, 255 + r * 100, f'{t} / 6', 't') for r, t in enumerate((5, 3, 4))) + title('Count the ticks'))

# ---------- body plans ----------
put(BP, 'term.2', el(400, 330, 330, 210, '#fff') + el(400, 330, 290, 180, '#f4f0e6') + circ(400, 330, 120, '#f6c744')
    + ''.join(thin(400 + math.cos(a) * 30, 300 + math.sin(a) * 30, 400 + math.cos(a) * 110, 300 + math.sin(a) * 100, RED, 4) for a in [k * .9 for k in range(7)])
    + el(400, 300, 38, 26, '#f4d6d6') + circ(380, 296, 5, INK) + tag(640, 170, 'Embryo') + lead(600, 180, 430, 290)
    + tag(640, 520, 'Blood vessels') + lead(600, 505, 470, 380) + tag(150, 120, 'Yolk') + lead(185, 130, 330, 360) + title('A hen\'s egg opened'))
put(BP, 'term.3', ''.join(circ(300, 320, r, c) for r, c in ((200, '#7ab648'), (150, '#e8593b'), (100, '#f6c744'), (55, '#fff6e0')))
    + f'<polygon points="300,320 530,205 530,435" fill="#fff6e0"/>' + circ(300, 320, 55, '#fff6e0') + thin(300, 320, 479, 231) + thin(300, 320, 479, 409)
    + tag(660, 110, 'Outer layer') + lead(615, 120, 400, 165) + tag(660, 520, 'Middle layer') + lead(615, 510, 395, 425)
    + tag(660, 570, 'Inner layer') + lead(615, 560, 330, 395) + title('An embryo ball, cut open'))
worm = '<path class="o" d="M110,300 Q110,240 160,240 L640,240 Q700,240 700,300 Q700,360 640,360 L160,360 Q110,360 110,300Z" fill="#f4a6b8"/>'
put(BP, 'term.5', worm + ''.join(thin(170 + k * 48, 244, 170 + k * 48, 356, '#c46f8a', 4) for k in range(11))
    + rect(115, 285, 580, 30, '#c8793b', 15) + tag(110, 200, 'Mouth', 'start') + lead(140, 210, 130, 290) + tag(700, 200, 'Anus', 'end') + lead(670, 210, 690, 292)
    + tag(400, 430, 'Gut: one straight tube') + title('An earthworm, see-through'))
put(BP, 'term.6', ''.join(circ(300, 310, r, c) for r, c in ((210, '#f4a6b8'), (160, '#bfe3f5'), (95, '#e0a07a'), (48, '#fff6e0')))
    + tag(640, 130, 'Body wall') + lead(600, 140, 420, 190) + tag(640, 270, 'Fluid space') + lead(600, 280, 410, 250)
    + tag(640, 400, 'Gut wall') + lead(600, 410, 380, 350) + tag(640, 520, 'Gut tube') + lead(600, 510, 310, 320) + title('Worm cut across'))
paper = lambda x, y, n, r=24: ''.join(circ(x + (k % 6) * 2 * r * 1.1, y + (k // 6) * 2 * r * 1.1, r, '#fffdf5') + T(x + (k % 6) * 2 * r * 1.1, y + (k // 6) * 2 * r * 1.1 + 7, str(k + 1), 's') for k in range(n))
put(BP, 'setup.e2.0', '<path class="o" d="M60,255 L320,230 L330,330 L70,345Z" fill="#fffdf5"/>' + el(325, 280, 14, 50, '#d9d3c0') + thin(130, 250, 135, 338, GREY, 3)
    + tag(190, 220, 'Newspaper tube') + '<path class="o" d="M420,200 L470,200 L470,340 Q470,370 500,370 L560,370 Q590,370 590,400 Q590,430 560,430 L450,430 Q420,430 420,400Z" fill="#8fd0e8"/>' + tag(515, 180, 'Long sock')
    + paper(250, 470, 12, 24))
put(BP, 'setup.e2.3', rect(60, 260, 400, 90, '#fffdf5', 20) + rect(60, 260, 130, 90, '#f4a6b8', 20) + rect(190, 260, 140, 90, '#f6c744', 0) + rect(330, 260, 130, 90, '#7ab648', 20)
    + tag(125, 240, 'Grind') + tag(260, 240, 'Break down') + tag(395, 240, 'Take in') + ''.join(circ(520 + k * 48, 305, 20, '#fffdf5') + T(520 + k * 48, 312, str(k + 1), 's') for k in range(5))
    + tag(400, 450, 'Every ball passes all three') + title('Three places on the tube'))

# ---------- invertebrates ----------
put(INV, 'term.19', '<g transform="translate(0 70)">' + octo(400, 230, 1.35, '#e6b8d0')
    + circ(300, 170, 26, RED) + circ(500, 170, 26, RED) + circ(400, 215, 38, '#c0392b')
    + ''.join(el(x, 120, 14, 40, '#cfd8e8', r) + thin(x, 85, x, 155, INK, 2) for x, r in ((250, 10), (550, -10)))
    + tag(160, 110, 'Gill') + lead(190, 112, 240, 112) + tag(640, 110, 'Gill') + lead(610, 112, 560, 112)
    + tag(130, 200, 'Small heart') + lead(210, 195, 272, 175) + tag(670, 200, 'Small heart') + lead(590, 195, 528, 175) + tag(520, 330, 'Main heart', 'start') + lead(520, 320, 430, 240) + '</g>'
    + title('Three hearts'))
put(INV, 'term.5', '<path class="o" d="M310,480 Q250,400 260,300 Q250,200 290,160 L510,160 Q550,200 540,300 Q550,400 490,480Z" fill="#e8a93c"/>' + el(400, 160, 110, 22, '#c97a1a')
    + ''.join(el(x, y, 8, 5, '#a9661a') for x, y in ((290, 250), (300, 340), (510, 260), (500, 350), (320, 420), (480, 430)))
    + arr(120, 260, 255, 260) + arr(120, 360, 265, 350) + arr(680, 260, 545, 270) + arr(400, 150, 400, 60)
    + tag(120, 230, 'Water in', 'start') + tag(400, 560, 'Water out through the top hole') + title('A vase sponge'))
put(INV, 'term.8', ''.join(sc(
    el(0, 0, 70, 100, '#f3e9c8') + (''.join(el(0, y, 36, 10, '#7ab648') for y in (-50, -25, 0, 25, 50)) if k == 0 else line([(0, 100), (0, 260)], 7).replace('class="o', 'class="o" stroke="#7ab648') + poly([(0, 270), (-14, 240), (14, 240)], '#e8593b')), x, 180) for k, x in enumerate((200, 560)))
    + tag(200, 420, 'Thread coiled inside') + tag(560, 480, 'Thread shot out') + title('A stinging capsule'))
star = lambda cx, cy, r, f: poly([pol(cx, cy, r if k % 2 == 0 else r * .45, k * 36) for k in range(10)], f)
put(INV, 'term.15', star(400, 310, 260, '#f4a45b') + circ(400, 310, 50, '#fff6e0') + ''.join(
    thin(*pol(400, 310, 50, a), *pol(400, 310, 220, a), '#4aa3df', 7) + ''.join(circ(*[v + off for v, off in zip(pol(400, 310, d, a), (0, 0))], 5, '#fff6e0') for d in range(90, 220, 22)) for a in range(0, 360, 72))
    + tag(640, 100, 'Ring canal') + lead(600, 105, 440, 290) + tag(140, 540, 'Tube feet in rows') + lead(200, 525, 330, 450) + title('A starfish from above'))
put(INV, 'term.18', drop(230, 210, 3.2, '#4aa3df') + drop(570, 210, 3.2, '#e8593b') + circ(230, 400, 40, '#d9873a') + rect(560, 370, 130, 18, '#8f8f98', 4) + poly([(690, 370), (710, 379), (690, 388)], '#8f8f98')
    + tag(230, 490, 'Blue blood') + tag(230, 525, 'holds copper') + tag(570, 490, 'Red blood') + tag(570, 525, 'holds iron') + title('Two kinds of blood'))
vase = lambda cx, cy, w, h, f='#e8a93c': f'<path class="o" d="M{cx-w*.7},{cy+h/2} Q{cx-w},{cy} {cx-w*.8},{cy-h/2} L{cx+w*.8},{cy-h/2} Q{cx+w},{cy} {cx+w*.7},{cy+h/2}Z" fill="{f}"/>' + el(cx, cy - h / 2, w * .8, 12, '#c97a1a')
put(INV, 'expl.2', vase(150, 300, 70, 220) + vase(400, 300, 38, 220) + vase(650, 300, 70, 220)
    + ''.join(wl(sine(400 + s * 40, 220 + k * 55, 80, 5, 40, k), '#fff', 5) for k in range(3) for s in (-1, 1) if s == 1) + ''.join(wl(sine(325 - 80, 220 + k * 55, 80, 5, 40, k), '#fff', 5) for k in range(3))
    + tag(150, 450, 'Relaxed') + tag(400, 450, 'Squeezed thin') + tag(650, 450, 'Relaxed') + tag(400, 500, 'Mucus strings carry the dirt off') + title('A sponge squeezes itself'))
bell = lambda cx, cy, f: f'<path class="o" d="M{cx-60},{cy} Q{cx-60},{cy-70} {cx},{cy-70} Q{cx+60},{cy-70} {cx+60},{cy}Z" fill="{f}"/>'
put(INV, 'term.7', bell(150, 290, '#c9b2e8') + el(150, 290, 62, 6, '#a58bd0') + ''.join(wl([(120 + k * 20, 300), (112 + k * 20 + (k % 2) * 10, 360), (120 + k * 20, 420)], '#a58bd0', 5) for k in range(4))
    + rect(360, 380, 80, 130, '#f28c9c', 10) + ''.join(wl([(370 + k * 12, 380), (360 + k * 14, 320), (350 + k * 18, 290)], '#f6a5b0', 7) for k in range(6))
    + ''.join(f'<path class="o n" d="{d}" style="stroke-width:12;stroke:#e8593b"/>' for d in ('M650,520 L650,380 L600,300', 'M650,420 L710,350', 'M650,470 L590,420', 'M650,380 L660,290'))
    + tag(150, 500, 'Jellyfish') + tag(400, 560, 'Sea anemone') + tag(650, 570, 'Coral') + title('Soft bodies, one big family'))
# setups
plate = lambda x, y: el(x, y, 260, 90, '#c9ced8') + el(x, y, 215, 62, '#e6e9ef')
put(INV, 'setup.e1.0', plate(300, 330) + ''.join(el(170 + (k * 47) % 260, 300 + (k * 29) % 60, 11, 8, '#d9a85a') for k in range(30)) + circ(320, 340, 13, '#ffd84a') + tag(320, 400, '1 coin', 'middle').replace('y="400"', 'y="405"')
    + phone(640, 230, 1, '0:00') + tag(300, 220, '30 chana on a steel plate') + title('Find the hidden coin'))
put(INV, 'setup.e2.0', tumbler(260, 220, 200, 260, '#cfeaf5', .7) + ''.join(el(300 + k * 30, 300 + (k % 2) * 40, 12, 5, '#6b8f3a', k * 30) for k in range(5))
    + ''.join(circ(340 + k * 22, 250 + (k % 2) * 40, 7, '#f6c744') for k in range(3)) + '<path class="o" d="M520,170 Q560,240 600,170Z" fill="#fff"/>' + el(560, 175, 42, 8, '#f6c744') + tag(560, 140, 'Turmeric') + '<path class="o" d="M520,350 Q560,410 600,350Z" fill="#fff"/>' + el(560, 355, 42, 8, '#fffdf5') + tag(560, 320, 'Milk')
    + tag(100, 300, 'Tea leaves') + lead(150, 310, 300, 320) + tag(360, 520, 'A tumbler of water') + title('Mix three things in'))
put(INV, 'setup.e2.2', tumbler(250, 280, 200, 250, '#f2d36a', .5) + rect(240, 266, 220, 22, '#fffdf5', 6) + rect(300, 266, 100, 22, '#f2d36a', 6)
    + tumbler(500, 90, 110, 130, '#d9b56a', .6)
    + tag(350, 230, 'Cotton cloth') + tag(350, 570, 'Pour through 1 layer, then 4') + title('Strain it'))
put(INV, 'setup.e3.0', rect(220, 340, 360, 40, '#c9ced8', 8) + '<path class="o" d="M250,380 L550,380 L520,500 L280,500Z" fill="#8fd0e8"/>'.replace('#8fd0e8', '#fffdf5') + '<path class="o" d="M300,190 L500,190 L420,330 L380,330Z" fill="#e8f6ff"/>'
    + tumbler(40, 320, 110, 190, '#bfe3f5', .8) + circ(680, 470, 40, '#fffdf5') + ''.join(wl([(650 + k * 10, 450 + k * 8), (660 + k * 10, 480)], '#d9d3c0', 4) for k in range(3))
    + tag(400, 160, 'Funnel') + tag(400, 560, 'Bowl') + tag(95, 550, 'Water') + tag(680, 540, 'Cotton') + title('Set it all out'))
put(INV, 'setup.e3.2', '<path class="o" d="M250,150 L550,150 L430,330 L370,330Z" fill="#e8f6ff"/>' + '<path d="M255,160 L545,160 L430,330 L370,330Z" fill="#8fd0e8"/>' + rect(380, 300, 40, 50, '#fffdf5', 10)
    + ''.join(drop(400, 380 + k * 45, .6) for k in range(2)) + '<path class="o" d="M250,470 L550,470 L520,560 L280,560Z" fill="#fffdf5"/>' + el(400, 500, 110, 10, '#8fd0e8')
    + tag(640, 320, 'Cotton plug', 'middle') + lead(600, 310, 425, 325) + tag(400, 110, 'Tight plug = slower drips') + title('Pack, pour, time'))

# ---------- vertebrate groups ----------
put(VG, 'term.4', tube('M400,540 L400,330', 40, '#8b5a2b') + tube('M400,340 L250,200', 26, '#8b5a2b') + tube('M400,340 L560,190', 26, '#e8793b')
    + ''.join(circ(x, y, 46, '#7ab648') for x, y in ((250, 160), (190, 240), (300, 240), (160, 170))) + ''.join(circ(x, y, 46, '#f28c28') for x, y in ((560, 150), (630, 230), (510, 230), (650, 150)))
    + tag(250, 330, 'The rest of the tree') + tag(590, 330, 'One branch: all that grew') + tag(590, 362, 'from one fork') + title('A branch is a whole group'))
card = lambda x, y: rect(x, y, 220, 190, '#fffdf5', 12)
feather = el(0, 0, 26, 75, '#4aa3df', 30) + thin(-38, 62, 38, -62, INK, 4)
put(VG, 'term.5', card(30, 100) + card(290, 100) + card(550, 100) + card(150, 330) + card(430, 330)
    + el(110, 200, 28, 52, PINK, 10) + el(170, 200, 28, 52, PINK, -10) + thin(140, 140, 140, 190, INK, 5)
    + sc(feather, 400, 190, .75) + ''.join(thin(610 + k * 12, 250, 600 + k * 14, 170 - (k % 2) * 18, '#8b5a2b', 7) for k in range(8))
    + drop(260, 405, 2.4, '#fff') + el(540, 410, 38, 50, '#fffdf5')
    + ''.join(tag(x, y, s_) for x, y, s_ in ((140, 275, 'Lungs'), (400, 275, 'Feathers'), (660, 275, 'Fur'), (260, 505, 'Milk'), (540, 505, 'Eggs')))
    + title('Features that mark groups'))
put(VG, 'term.6', rect(100, 120, 190, 360, '#e8f6ff', 14) + rect(108, 200, 174, 274, '#bfe3f5', 8) + circ(195, 330, 18, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:4 4"')
    + lead(215, 320, 450, 280) + circ(580, 290, 135, '#e8f6ff')
    + ''.join(circ(480 + (k * 53) % 200, 190 + (k * 71) % 200, 9, '#8fd0e8') for k in range(26)) + ''.join(circ(x, y, 9, RED) for x, y in ((540, 270), (640, 360), (600, 200)))
    + circ(530, 520, 11, '#8fd0e8') + tag(555, 528, 'Water', 'start') + circ(530, 560, 11, RED) + tag(555, 568, 'Oxygen: very few', 'start') + tag(195, 100, 'Tumbler of water') + title('Little oxygen in water'))
fishb = (poly([(70, 0), (150, -50), (150, 50)], '#7a8a3a') + el(0, 0, 110, 42, '#7a8a3a') + poly([(-40, -38), (10, -75), (50, -34)], '#7a8a3a') + dot(-75, -10, 6, '#fff6e0') + dot(-76, -10, 3)
    + f'<path d="M-108,4 L-80,14" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
put(VG, 'term.7', rect(0, 300, 800, 300, '#8fd0e8', 0) + thin(0, 300, 800, 300, INK, 5)
    + ''.join(el(250, 300, 60 + k * 45, 12 + k * 6, 'none').replace('class="o"', 'class="o n" style="stroke:#fff;stroke-width:4"') for k in range(3))
    + sc(f'<g transform="rotate(22)">{fishb}</g>', 360, 352) + tag(520, 180, 'Her mouth is just out of the water') + arr(430, 200, 270, 285) + title('A murrel breathes air'))
dna = ''.join(thin(120 + k * 40, 250 + 55 * math.sin(k * .7), 120 + k * 40, 250 - 55 * math.sin(k * .7), (RED, BLUE, GREEN, YEL)[k % 4], 8) for k in range(16))
put(VG, 'term.17', dna + wl([(120 + i, 250 + 55 * math.sin(i * .7 / 40)) for i in range(0, 601, 6)], '#8b5a2b', 8) + wl([(120 + i, 250 - 55 * math.sin(i * .7 / 40)) for i in range(0, 601, 6)], '#8b5a2b', 8)
    + ''.join(rect(220 + k * 62, 395 + dy, 52, 52, c, 8) + T(246 + k * 62, 431 + dy, l, 't') for k, (l, c) in enumerate(zip('ATGCCA', (RED, BLUE, GREEN, YEL, YEL, RED))) for dy in (0,))
    + ''.join(rect(220 + k * 62, 475, 52, 52, c, 8) + T(246 + k * 62, 511, l, 't') for k, (l, c) in enumerate(zip('ATGTCA', (RED, BLUE, GREEN, BLUE, YEL, RED))))
    + tag(130, 430, 'Hen') + tag(130, 510, 'Platypus').replace('x="130"', 'x="120"') + title('A twisted ladder with four letters'))
put(VG, 'setup.e1.0', rect(40, 120, 190, 340, '#e8f0f5', 14) + rect(55, 135, 160, 310, '#fff', 8) + thin(55, 290, 215, 290, INK, 4) + bottle(110, 190, 60, 90, '#bfe3f5', .6) + rect(210, 160, 18, 60, STEEL, 4)
    + rect(250, 450, 510, 40, '#a9794a', 6) + bottle(290, 330, 60, 110, '#bfe3f5', .6)
    + rect(520, 410, 200, 40, '#5a5f73', 6) + '<path class="o" d="M545,340 L695,340 L685,410 L555,410Z" fill="#c9ced8"/>' + rect(540, 322, 160, 20, '#e6e9ef', 8) + dot(620, 312, 8, INK)
    + tag(135, 510, 'Cold') + tag(320, 540, 'Room') + tag(620, 540, 'Boiled, cooling') + title('Three waters'))
put(VG, 'setup.e1.1', ''.join(rect(60 + k * 240, 440, 200, 60, '#fffdf5', 4) + T(160 + k * 240, 480, n, 't') + tumbler(100 + k * 240, 190, 120, 250, c, .75) for k, (n, c) in enumerate((('COLD', '#cfeaf5'), ('ROOM', '#cfeaf5'), ('BOILED', '#cfeaf5'))))
    + thin(90, 260, 710, 260, INK, 3).replace('<line', '<line stroke-dasharray="8 8"') + tag(400, 560, 'Same height in all three') + title('Pour equal amounts'))
put(VG, 'setup.e1.2', rect(70, 60, 400, 330, '#bfe3f5', 10) + thin(270, 60, 270, 390, INK, 5) + thin(70, 225, 470, 225, INK, 5) + sunb(150, 130, 32) + rect(40, 390, 460, 26, '#a9794a', 6)
    + ''.join(tumbler(110 + k * 130, 290, 90, 100, '#cfeaf5', .75) for k in range(3)) + circ(640, 250, 90, '#fff') + thin(640, 250, 640, 190, INK, 6) + thin(640, 250, 685, 270, INK, 6) + dot(640, 250, 7)
    + tag(270, 470, 'All three in the same warm place') + tag(640, 380, 'Clock') + title('Same place, same time'))
put(VG, 'setup.e2.0', plate(400, 340) + el(400, 340, 110, 38, '#8fd0e8') + thin(150, 450, 200, 420, '#a9794a', 12) + el(250, 410, 60, 22, '#e8e8ee').replace('rx="60"', 'rx="55"', 1)
    + phone(680, 250, 1, '1:00') + tag(400, 520, 'Four spoons of water') + tag(220, 470, 'Spoon') + title('Water on a plate'))
# ---------- bones and joints ----------
put(BONE, 'term.5', rect(80, 80, 640, 360, '#2f5d4a', 10) + rect(80, 440, 640, 20, '#a9794a', 4) + wl([(140, 200), (260, 180), (360, 230), (470, 190), (600, 220)], '#fff', 7) + wl([(140, 300), (300, 280), (420, 320)], '#fff', 6)
    + rect(520, 410, 110, 28, '#fffdf5', 6) + tag(400, 520, 'Chalk is a mineral') + title('The blackboard'))
glass = lambda x, y: tumbler(x, y, 100, 130, '#fffdf5', .8)
put(BONE, 'term.32', circ(400, 330, 200, '#2a2f45') + circ(400, 330, 150, '#f4efe0') + ''.join(arr(*pol(400, 330, 40, a), *pol(400, 330, 110, a), RED, 4) for a in range(0, 360, 45))
    + arr(400, 40, 400, 125, ORG, 8) + tag(470, 80, 'Press', 'start') + tag(400, 585, 'Air inside pushes back'))
put(BONE, 'term.36', sunb(110, 150, 36) + rect(380, 80, 40, 420, '#d8f0ff', 6) + arr(170, 170, 370, 170, '#f2a516', 7) + arr(430, 170, 700, 170, '#f2a516', 7) + tag(570, 130, 'Light goes through')
    + arr(170, 330, 365, 330, '#7a4fd0', 7) + thin(430, 310, 450, 350, INK, 5) + thin(450, 310, 430, 350, INK, 5) + tag(270, 380, 'UV rays') + tag(560, 400, 'UV is stopped')
    + tag(400, 540, 'Window glass') + title('Glass stops UV'))
shape_a = rect(80, 240, 190, 160, '#fffdf5', 40) + el(175, 320, 40, 60, '#e8e0cc') + tag(175, 440, 'Wide tube')
shape_b = rect(320, 270, 190, 90, '#fffdf5', 45) + el(320, 315, 14, 45, '#e8e0cc') + tag(415, 440, 'Thin tight roll')
shape_c = '<polygon class="o" points="560,340 730,340 745,356 575,356" fill="#fffdf5"/>' + '<polygon class="o" points="560,325 730,325 730,340 560,340" fill="#fffdf5"/>' + tag(650, 440, 'Flat strip')
put(BONE, 'setup.e1.0', shape_a + shape_b + shape_c + title('Same paper, three shapes'))
put(BONE, 'setup.e1.1', rect(120, 330, 110, 150, '#e8793b', 4) + ''.join(thin(120, 330 + k * 30, 230, 330 + k * 30, INK, 3) for k in (1, 2, 3, 4)) + rect(570, 330, 110, 150, '#4aa3df', 4) + ''.join(thin(570, 330 + k * 30, 680, 330 + k * 30, INK, 3) for k in (1, 2, 3, 4))
    + rect(110, 300, 580, 30, '#fffdf5', 15) + thin(230, 520, 570, 520, INK, 3) + arr(300, 520, 230, 520, INK, 3) + arr(500, 520, 570, 520, INK, 3) + tag(400, 560, '20 cm gap')
    + thin(400, 330, 400, 380, INK, 4) + rect(360, 380, 80, 70, '#f28c28', 14) + tag(400, 285, 'Paper beam') + tag(400, 475, 'Bag') + title('A beam on two stacks of books'))
put(BONE, 'setup.e1.3', rect(110, 130, 580, 380, '#fff', 8) + thin(110, 210, 690, 210, INK, 4) + ''.join(thin(110, 210 + k * 100, 690, 210 + k * 100, INK, 3) for k in (1, 2)) + thin(260, 130, 260, 510, INK, 4) + thin(400, 130, 400, 510, INK, 3) + thin(540, 130, 540, 510, INK, 3)
    + ''.join(T(x, 180, s_, 's') for x, s_ in ((185, 'Shape'), (330, 'Try 1'), (470, 'Try 2'), (615, 'Try 3'))) + ''.join(T(185, 275 + r * 100, n, 's') for r, n in enumerate(('Wide', 'Thin', 'Flat'))) + title('Notebooks held, each try'))
jar = lambda x, lab, fill, bub=False: (tumbler(x, 200, 190, 260, fill, .8) + bone(x + 95, 380, 110, 22, 0) + tag(x + 95, 510, lab) + (''.join(circ(x + 40 + (k * 37) % 120, 260 + (k * 53) % 180, 6, '#fff') for k in range(14)) if bub else ''))
put(BONE, 'setup.e2.0', jar(120, 'Vinegar', '#f2e3a8') + jar(490, 'Water', '#cfeaf5') + title('One bone in each jar'))
put(BONE, 'setup.e2.1', jar(300, 'Vinegar: bubbles', '#f2e3a8', True) + title('Look for bubbles'))

# ---------- digestion ----------
clamp = lambda x, y, f='#e8593b', rot=0: f'<g transform="translate({x} {y}) rotate({rot})"><path class="o" d="M-34,-44 L34,-44 L34,44 L-34,44 L-34,16 Q-8,0 -34,-16Z" fill="{f}"/></g>'
put(DIG, 'term.8', beads(60, 200, 8, '#f6c744', 17) + clamp(430, 200) + beads(500, 200, 5, '#f6c744', 17) + beads(60, 360, 6, '#f6c744', 17) + beads(430, 380, 7, '#f6c744', 17).replace('cy="380"', 'cy="380"')
    + arr(400, 250, 400, 320, INK, 5) + tag(400, 130, 'A chain, with a clamp at one join') + tag(400, 470, 'The chain comes apart at that join') + tag(400, 520, 'The clamp is not used up') + title('An enzyme'))
put(DIG, 'term.9', drop(400, 120, 2.2, '#bfe3f5') + tag(500, 120, 'Saliva', 'start') + ''.join(circ(136 + k * 42, 300, 21, '#f6c744') for k in range(14)) + arr(400, 190, 400, 260, INK, 5)
    + ''.join(circ(c, 450, 21, '#f6c744') for k in range(7) for c in (130 + k * 90 - 22, 130 + k * 90 + 22)) + tag(400, 360, 'Long chain of sugar units') + tag(400, 540, 'Broken into pairs') + arr(400, 375, 400, 415, INK, 5) + title('Saliva starts the job'))
put(DIG, 'term.18', el(400, 320, 330, 200, STEEL) + el(400, 320, 285, 165, '#e6e9ef')
    + ''.join(el(220 + (k % 3) * 24, 305 + (k // 3) * 15, 14, 10, '#a85a3a') for k in range(9)) + tag(245, 400, 'Rajma')
    + rect(345, 290, 120, 28, '#a9d070', 14).replace('class="o"', 'class="o" transform="rotate(-20 405 304)"') + tag(405, 400, 'Drumstick')
    + circ(520, 318, 42, '#a8d86e') + circ(520, 318, 18, '#f4a6b8') + tag(520, 400, 'Guava') + circ(630, 318, 48, '#e8c07a') + tag(630, 400, 'Roti') + title('A plate of food'))
put(DIG, 'term.20', el(190, 320, 90, 30, '#fffdf5') + '<path class="o" d="M100,320 Q110,440 190,445 Q270,440 280,320Z" fill="#fffdf5"/>' + ''.join(circ(150 + k * 34, 360 + (k % 2) * 28, 7, '#fff') for k in range(3)) + tag(190, 520, 'Setting curd') + tag(190, 200, 'Bubbles') + lead(190, 215, 180, 350)
    + tube('M470,200 Q640,200 640,270 Q640,330 480,330 Q330,330 330,390 Q330,470 520,470 Q700,470 700,430', 40, '#e8a0a0') + ''.join(circ(x, y, 9, '#fff') for x, y in ((520, 202), (570, 201), (420, 468), (470, 470), (520, 470))) + tag(560, 560, 'Large intestine, bubbles too') + title('Gas from tiny life'))

# ---------- energy from food ----------
spark = lambda x, y, s=1: sc(poly([pol(0, 0, 44 if k % 2 == 0 else 20, k * 36) for k in range(10)], '#ffd84a'), x, y, s)
CARB, OXY, HYD = '#8f8f98', '#e8593b', '#fff'
ring = [pol(400, 300, 90, k * 60 + 30) for k in range(6)]
put(EN, 'term.1', ''.join(thin(*ring[k], *ring[(k + 1) % 6], INK, 6) for k in range(6)) + ''.join(thin(*ring[k], *pol(400, 300, 160, k * 60 + 30), INK, 6) for k in range(1, 5))
    + ''.join(circ(*ring[k], 24, OXY if k == 0 else CARB) for k in range(6)) + ''.join(circ(*pol(400, 300, 160, k * 60 + 30), 20, OXY) + circ(*pol(400, 300, 200, k * 60 + 30), 12, HYD) for k in range(1, 5))
    + thin(*ring[5], *pol(400, 300, 160, 330), INK, 6) + circ(*pol(400, 300, 160, 330), 24, CARB) + circ(*pol(400, 300, 215, 330), 20, OXY)
    + ''.join(circ(260 + k * 140, 540, 14, c) + tag(282 + k * 140, 548, n, 'start') for k, (c, n) in enumerate(((CARB, 'Carbon'), (OXY, 'Oxygen'), (HYD, 'Hydrogen')))) + title('A glucose model'))
big = lambda x, y, n: ''.join(circ(x + k * 40, y, 19, '#4aa3df') for k in range(n))
put(EN, 'term.2', big(60, 300, 8) + arr(390, 300, 450, 300, INK, 6) + ''.join(circ(490 + k * 40 + (k // 2) * 20, 240 + (k // 2) * 60, 19, '#4aa3df') for k in range(6))
    + ''.join(spark(200 + k * 70, 170 + (k % 2) * 25, .5) for k in range(4)) + tag(280, 120, 'Energy comes out') + tag(230, 390, 'Large molecule') + tag(570, 440, 'Small pieces') + title('Breaking down'))
put(EN, 'term.3', ''.join(circ(100 + k * 40 + (k // 2) * 20, 240 + (k // 2) * 60, 19, '#4aa3df') for k in range(6)) + arr(330, 300, 390, 300, INK, 6) + big(440, 300, 8)
    + ''.join(spark(450 + k * 70, 170 + (k % 2) * 25, .5) for k in range(4)) + tag(500, 120, 'Energy goes in') + tag(190, 440, 'Small pieces') + tag(560, 390, 'Long chain') + title('Building up'))
put(EN, 'term.4', '<path class="o" d="M70,300 Q70,420 160,420 Q250,420 250,300Z" fill="#fffdf5"/>' + ''.join(el(100 + (k * 29) % 120, 300 - (k % 4) * 3, 14, 6, '#f3e3b8', k * 30) for k in range(10)) + tag(160, 480, 'Rice')
    + arr(270, 330, 340, 330, INK, 6) + ''.join(circ(380 + k * 36, 330, 17, '#4aa3df') for k in range(7)) + tag(510, 400, 'Starch: a chain') + arr(510, 430, 510, 470, INK, 6)
    + ''.join(circ(380 + k * 60, 530, 18, '#f6c744') for k in range(5)) + tag(530, 580, 'Glucose: single units') + title('From rice to glucose'))
put(EN, 'term.6', el(400, 300, 230, 170, '#fde2e8') + el(400, 300, 190, 130, '#fff6f0').replace('class="o"', 'class="o n"') + circ(390, 280, 44, '#c46f8a')
    + arr(40, 240, 190, 270, INK, 5) + tag(40, 215, 'Glucose', 'start') + arr(40, 360, 190, 340, INK, 5) + tag(40, 410, 'Oxygen', 'start')
    + arr(600, 250, 740, 200, INK, 5) + tag(790, 180, 'Carbon dioxide', 'end') + arr(600, 310, 740, 310, INK, 5) + tag(760, 345, 'Water', 'end') + arr(600, 370, 700, 430, INK, 5) + spark(740, 460, .8) + tag(700, 530, 'Energy', 'middle') + tag(400, 520, 'A cell') + title('Inside every cell'))
put(EN, 'term.7', rect(230, 330, 340, 200, '#c9ced8', 20) + '<path class="o" d="M230,340 Q230,230 400,230 Q570,230 570,340Z" fill="#f3e3b8"/>' + ''.join(circ(300 + (k * 47) % 200, 270 + (k * 29) % 60, 9 + k % 3 * 2, '#fffdf5') for k in range(12))
    + tag(400, 190, 'Batter risen to the rim') + tag(400, 575, 'Tiny yeast made bubbles') + title('Yeast at work'))
mito = lambda x, y, s=1: sc(el(0, 0, 60, 32, '#f28c28') + wl([(-45, 0), (-35, -18), (-25, 18), (-12, -18), (-2, 18), (10, -18), (20, 18), (32, -16), (44, 0)], '#a95a10', 4), x, y, s)
put(EN, 'term.8', el(400, 310, 320, 230, '#fde2e8') + circ(250, 240, 55, '#c46f8a') + mito(480, 200) + mito(560, 330, 1) + mito(360, 400, 1) + mito(270, 380, .8) + mito(520, 440, .8) + title('A cell cut open') + tag(700, 130, 'Mitochondrion', 'end') + lead(560, 140, 520, 185))
def brick(r, c, f): return rect(76 + c * 72 + (36 if r % 2 else 0), 150 + r * 44, 68, 40, f, 3)
def ghost(r, c): return f'<rect x="{76 + c * 72 + (36 if r % 2 else 0)}" y="{150 + r * 44}" width="68" height="40" rx="3" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
put(EN, 'term.15', ''.join(brick(r, c, '#e8793b') for r in range(5) for c in range(8) if not (c == 0 and r < 3)) + ''.join(ghost(r, 0) for r in range(3)) + ''.join(brick(r, 8, '#7ab648') for r in range(2, 5))
    + tag(100, 120, 'Old bricks out', 'start') + tag(700, 120, 'New bricks in', 'end') + tag(400, 420, 'The wall keeps its shape') + tag(400, 460, 'though every brick is replaced in time') + title('A wall always being rebuilt'))
put(EN, 'term.16', el(190, 300, 120, 70, '#e8593b') + tag(190, 410, 'Leg muscle') + '<path class="o" d="M520,240 Q640,200 720,260 Q760,340 680,380 Q570,420 520,340Z" fill="#a9594a"/>' + tag(630, 430, 'Liver')
    + arr(320, 270, 520, 270, INK, 5) + tag(420, 245, 'Lactate') + arr(520, 340, 320, 340, INK, 5) + tag(420, 385, 'Glucose') + title('Muscle and liver share the load'))
put(EN, 'expl.10', circ(400, 120, 50, '#f6c744') + tag(400, 128, 'Glucose') + arr(360, 165, 230, 250, INK, 5) + arr(440, 165, 570, 250, INK, 5)
    + tag(190, 215, 'With oxygen', 'end') + tag(610, 215, 'No oxygen (yeast)', 'start')
    + rect(70, 270, 320, 150, '#fffdf5', 12) + tag(230, 330, 'Carbon dioxide + water') + tag(230, 375, 'Many ATP', 't')
    + rect(430, 270, 320, 150, '#fffdf5', 12) + tag(590, 330, 'Alcohol + carbon dioxide') + tag(590, 375, 'Few ATP', 't'))
bottles = lambda xs, labs: ''.join(bottle(x, 280, 90, 200) + T(x + 45, 400, l, 't') for x, l in zip(xs, labs))
put(EN, 'setup.e1.0', bottles((70, 240, 410, 580), 'ABCD') + '<path class="o" d="M80,150 L160,150 L135,235 L105,235Z" fill="#e8f6ff"/>' + el(120, 155, 40, 8, '#e8d88a') + tag(380, 130, 'One level teaspoon of yeast in each') + title('Four bottles'))
put(EN, 'setup.e1.1', bottles((70, 240, 410, 580), 'ABCD') + tag(115, 540, 'Nothing') + tag(285, 540, 'Sugar') + tag(455, 540, 'Atta') + tag(625, 540, 'Your food') + title('A different food in each'))
for k in ('setup.e2.2', 'setup.e2.3'):
    py = 240 if k == 'setup.e2.2' else 480
    put(EN, k, rect(80, 80, 440, 360, '#fff', 8) + thin(80, 150, 520, 150, INK, 4) + ''.join(thin(80, 150 + r * 95, 520, 150 + r * 95, INK, 3) for r in (1, 2)) + thin(290, 80, 290, 440, INK, 4)
        + T(185, 122, 'Time', 's') + T(405, 122, 'Reading', 's') + ''.join(T(185, 205 + r * 95, n, 's') for r, n in enumerate(('Before lunch', '30 min after', '60 min after')))
        + el(660, py, 80, 40, STEEL) + el(660, py, 55, 26, '#f3e3b8') + T(660, py + 80, 'Lunch', 's') + title('Day 1' if k == 'setup.e2.2' else 'Day 2'))

# ---------- heart, blood and breath ----------
LUNG = '#f4a6b8'
put(HB, 'term.2', rect(385, 80, 30, 440, '#c9ced8', 6) + ''.join(circ(110 + (k * 53) % 240, 130 + (k * 79) % 380, 12, RED) for k in range(22)) + ''.join(circ(x, y, 12, RED) for x, y in ((520, 200), (600, 380), (660, 280)))
    + ''.join(arr(250, 170 + k * 130, 350, 170 + k * 130, INK, 5) for k in range(3)) + tag(200, 570, 'Many dots') + tag(600, 570, 'Few dots') + tag(400, 62, 'Thin wall'))
lungs = el(250, 330, 110, 160, LUNG, 8) + el(550, 330, 110, 160, LUNG, -8)
tree = ''.join(thin(400, 150 + k * 0, 400, 260, INK, 8) for k in range(1)) + ''.join(f'<polyline points="400,260 {x1},{y1} {x2},{y2}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for x1, y1, x2, y2 in ((330, 300, 260, 340), (330, 300, 300, 250), (260, 340, 200, 400), (260, 340, 270, 420), (470, 300, 540, 340), (470, 300, 500, 250), (540, 340, 600, 400), (540, 340, 530, 420)))
put(HB, 'term.5', lungs + tree + tag(400, 110, 'Windpipe') + lead(400, 120, 400, 190) + tag(400, 575, 'Tubes branch like a tree upside down'))
put(HB, 'term.6', ''.join(circ(300 + (k % 3) * 70 + (k // 3) % 2 * 35, 200 + (k // 3) * 62, 40, '#fde2e8') for k in range(9)) + ''.join(f'<path d="M{300 + (k % 3) * 70 + (k // 3) % 2 * 35 - 38},{200 + (k // 3) * 62 + (k % 2) * 10 - 6} q38,-26 76,0" fill="none" stroke="{(RED, BLUE)[k % 2]}" stroke-width="4"/>' for k in range(9))
    + tube('M400,70 L400,150', 14, '#fde2e8') + tag(600, 220, 'Tiny air sacs', 'start') + lead(595, 220, 470, 220) + tag(600, 330, 'Net of fine tubes', 'start') + lead(595, 330, 460, 300))
put(HB, 'term.7', lungs + tube('M400,60 L400,230', 26, '#cfd8e8') + thin(400, 230, 330, 290, INK, 5) + thin(400, 230, 470, 290, INK, 5) + arr(350, 90, 350, 190, BLUE, 6) + arr(450, 190, 450, 90, RED, 6)
    + tag(310, 130, 'In', 'end') + tag(490, 130, 'Out', 'start') + tag(400, 560, 'One tube, both ways'))
put(HB, 'term.15', arr(120, 200, 680, 200, BLUE, 12) + arr(680, 400, 120, 400, RED, 12) + ''.join(arr(190 + k * 90, 240, 190 + k * 90, 360, '#8a5ac8', 4) for k in range(6)) + tag(120, 160, 'Water', 'start') + tag(680, 450, 'Blood', 'end') + tag(400, 520, 'Small arrows: oxygen passing across') + title('Opposite directions'))
def heart(top='#f4a6b8', bot='#e8593b', thick=True):
    return (rect(230, 110, 150, 150, top, 30) + rect(420, 110, 150, 150, top, 30) + rect(230, 280, 150, 240, bot, 30) + rect(420, 280, 150, 240, bot, 30)
            + (rect(420, 280, 150, 240, 'none', 30).replace('class="o"', 'class="o" style="stroke-width:16"') if thick else ''))
put(HB, 'term.16', heart('#f2736a', '#f6d0cb', False) + arr(190, 40, 230, 130, BLUE, 6) + arr(610, 40, 570, 130, RED, 6) + tag(305, 195, 'Atrium') + tag(495, 195, 'Atrium') + tag(150, 100, 'Blood in', 'end') + tag(650, 100, 'Blood in', 'start') + tag(400, 575, 'Upper chambers receive blood'))
put(HB, 'term.17', heart('#f6d0cb', '#f2736a', True) + tag(305, 410, 'Ventricle') + tag(495, 410, 'Ventricle') + tag(660, 400, 'Thick wall', 'start') + tag(400, 575, 'Lower chambers push blood out'))
loopn = lambda cx, cy, lab, c: circ(cx, cy, 55, c) + T(cx, cy + 7, lab, 's')
put(HB, 'term.18', loopn(150, 300, 'Heart', '#f2736a') + loopn(400, 130, 'Gills', '#bfe3f5') + loopn(650, 300, 'Body', '#f4a6b8') + arr(190, 255, 350, 160, INK, 5) + arr(450, 160, 610, 255, INK, 5) + arr(620, 360, 200, 360, INK, 5) + title('One loop in a fish'))
put(HB, 'term.19', ''.join(f'<path class="o n" d="{d}" style="stroke-width:10"/>' for d in ('M400,300 C250,100 120,100 150,210 C180,310 330,260 400,300', 'M400,300 C550,500 680,500 650,390 C620,290 470,340 400,300')) + circ(400, 300, 52, '#f2736a') + T(400, 308, 'Heart', 's')
    + tag(250, 90, 'To lungs') + tag(560, 570, 'To the body'))
put(HB, 'term.20', tube('M400,120 C650,120 680,480 400,480 C120,480 150,120 400,120', 30, '#f2736a') + circ(400, 120, 52, '#fde2e8') + T(400, 128, 'Heart', 's') + tag(400, 300, 'Blood stays inside tubes'))
put(HB, 'expl.15', ''.join(drop(120 + k * 190, 270, 3.4, c) + tag(120 + k * 190, 430, n) for k, (c, n) in enumerate(((RED, 'Human'), ('#c0392b', 'Earthworm'), ('#a8d8f0', 'Octopus'), ('#f4f4f4', 'Icefish')))) + title('Different blood colours'))
put(HB, 'story.6', circ(400, 300, 260, '#6b5a3a') + circ(400, 300, 215, '#8a7650') + circ(400, 300, 150, '#4a3a20') + '<path class="o" d="M400,230 C440,290 440,340 400,360 C360,340 360,290 400,230Z" fill="#ffd84a"/>' + '<path d="M400,280 C420,310 420,335 400,345 C380,335 380,310 400,280Z" fill="#f28c28"/>'
    + tag(400, 592, 'Looking down the well'))
put(HB, 'setup.e1.0', rect(300, 60, 200, 440, '#e8f6ff', 14) + ''.join(thin(300, y, 500, y, INK, 4) + tag(540, y + 7, t, 'start') for y, t in ((180, '8 cm'), (260, '6 cm'), (340, '4 cm'))) + rect(60, 70, 40, 440, '#f6e6a8', 4) + ''.join(thin(60, 70 + k * 44, 80 if k % 2 else 90, 70 + k * 44, INK, 3) for k in range(11)) + tag(80, 550, 'Ruler') + tag(400, 550, 'Marks from the bottom'))
put(HB, 'setup.e1.1', rect(40, 480, 720, 20, '#fffdf5', 4) + rect(110, 140, 220, 340, '#e8f6ff', 14) + rect(118, 180, 204, 292, '#7a4a2a', 6) + rect(470, 140, 220, 340, '#e8f6ff', 14) + rect(478, 180, 204, 292, '#cfeaf5', 6)
    + tag(220, 120, 'Dark tea') + tag(580, 120, 'Clean water') + thin(110, 180, 330, 180, INK, 4) + tag(400, 560, 'Tea to the top line'))

# ---------- how babies grow ----------
EGG, CELLC = '#fde2e8', '#c46f8a'
put(BABY, 'term.0', circ(190, 300, 62, '#e8f6ff') + circ(190, 300, 45, EGG) + circ(190, 300, 14, CELLC) + rect(385, 165, 270, 270, '#fffdf5', 10) + thin(385, 165, 430, 130, INK, 4) + thin(655, 165, 700, 130, INK, 4) + thin(430, 130, 700, 130, INK, 4) + thin(655, 165, 655, 435, INK, 4).replace('stroke-width="4"', 'stroke-width="2"')
    + tag(190, 410, 'Egg cell') + tag(520, 490, 'Grain of salt') + tag(190, 200, 'Clear coat') + lead(190, 210, 190, 242) + title('Egg cell and a salt grain'))
put(BABY, 'term.1', '<path class="o n" d="M70,310 C140,250 190,370 260,310 C330,250 380,370 470,310" style="stroke-width:8"/>' + el(570, 310, 110, 70, '#bfe3f5') + el(600, 310, 55, 45, '#4a8fc0') + arr(660, 470, 740, 470, INK, 6)
    + tag(570, 200, 'Head') + lead(570, 210, 570, 245) + tag(260, 440, 'Long wavy tail') + lead(260, 420, 260, 335) + tag(480, 480, 'Swims this way') + title('A sperm cell'))
pear = lambda f, w=10: f'<path class="o" d="M400,120 C520,120 640,300 600,430 C570,520 460,540 400,540 C340,540 230,520 200,430 C160,300 280,120 400,120Z" fill="{f}" style="stroke-width:{w}"/>'
put(BABY, 'term.4', pear('#c46f8a') + '<path d="M400,190 C490,190 560,320 535,420 C515,480 450,495 400,495 C350,495 285,480 265,420 C240,320 310,190 400,190Z" fill="#f4b6c6" stroke="#fde2e8" stroke-width="3"/>' + '<path d="M400,260 C450,260 485,340 470,400 C455,440 430,445 400,445 C370,445 345,440 330,400 C315,340 350,260 400,260Z" fill="#fff1f4"/>'
    + tag(640, 190, 'Muscle wall', 'start') + lead(630, 200, 560, 260) + tag(640, 330, 'Soft lining', 'start') + lead(630, 340, 520, 360) + tag(400, 575, 'Hollow inside') + title('The womb'))
put(BABY, 'term.5', pear('#c46f8a').replace('M400,120 C520,120 640,300 600,430 C570,520 460,540 400,540 C340,540 230,520 200,430 C160,300 280,120 400,120Z', 'M400,260 C470,260 530,340 510,430 C495,490 450,510 400,510 C350,510 305,490 290,430 C270,340 330,260 400,260Z') + tube('M340,300 C250,260 200,230 170,260', 14, '#f4a6b8') + tube('M460,300 C550,260 600,230 630,260', 14, '#f4a6b8')
    + ''.join(thin(158 + k * 8, 270, 150 + k * 10, 300, '#f4a6b8', 5) for k in range(3)) + ''.join(thin(642 - k * 8, 270, 650 - k * 10, 300, '#f4a6b8', 5) for k in range(3))
    + el(110, 320, 50, 36, '#f6c744') + el(690, 320, 50, 36, '#f6c744') + tag(110, 390, 'Ovary') + tag(690, 390, 'Ovary') + tag(400, 575, 'Womb') + tag(400, 190, 'Egg tubes', 'middle') + lead(340, 200, 230, 250) + lead(460, 200, 570, 250))
x23 = lambda x, y: thin(x - 14, y - 22, x + 14, y + 22, INK, 6) + thin(x + 14, y - 22, x - 14, y + 22, INK, 6)
put(BABY, 'term.7', ''.join(x23(100 + (k % 6) * 120 - 28, 160 + (k // 6) * 100) + x23(100 + (k % 6) * 120 + 28, 160 + (k // 6) * 100) for k in range(23))
    + f'<ellipse cx="{100 + 4 * 120}" cy="460" rx="60" ry="38" fill="none" stroke="{RED}" stroke-width="5"/>' + tag(400, 560, '23 pairs: the last pair is circled'))
cellball = lambda cx, cy, r, n, f: ''.join(circ(cx + r * math.cos(k * 2 * math.pi / n), cy + r * math.sin(k * 2 * math.pi / n), 26, f) for k in range(n))
put(BABY, 'term.10', cellball(400, 300, 150, 14, '#fde2e8') + ''.join(circ(*c, 24, '#c46f8a') for c in ((345, 300), (385, 265), (375, 335), (335, 350))) + tag(640, 140, 'Outer cells', 'middle') + lead(620, 150, 540, 200) + tag(150, 540, 'Clump of cells inside', 'start') + lead(250, 520, 335, 345) + tag(400, 70, 'Hollow ball of cells').replace('y="70"', 'y="60"'))
put(BABY, 'term.11', '<path class="o" d="M0,360 Q100,330 200,360 Q300,390 400,360 Q500,330 600,360 Q700,390 800,360 L800,600 L0,600Z" fill="#f4a6b8"/>' + '<path d="M0,420 Q200,400 400,430 Q600,460 800,420 L800,600 L0,600Z" fill="#e88aa0"/>'
    + cellball(400, 352, 70, 10, '#fff1f4') + arr(400, 120, 400, 220, INK, 6) + tag(400, 80, 'Ball of cells sinks into the lining') + tag(400, 560, 'Soft thick lining of the womb'))
cal = ''.join(rect(90 + (k % 7) * 88, 150 + (k // 7) * 88, 82, 82, '#e8593b' if k < 5 else '#fff', 6) + T(131 + (k % 7) * 88, 200 + (k // 7) * 88, str(k + 1), 's') for k in range(28))
put(BABY, 'term.14', cal + circ(131 + 6 * 88 - 0, 150 + 1 * 88 + 41, 36, 'none').replace('class="o"', 'class="o" style="stroke:#7a4fd0;stroke-width:6"') + tag(260, 560, 'Red: first five days') + tag(600, 560, 'Ring: day 14') + title('A month, 28 days'))
put(BABY, 'term.17', el(400, 300, 300, 190, '#f3e3b8') + wl([(150, 300), (200, 210), (250, 390), (300, 210), (350, 390), (400, 210), (450, 390), (500, 210), (550, 390), (600, 210), (650, 300)], '#a95a10', 8)
    + f'<ellipse cx="400" cy="300" rx="300" ry="190" fill="none" stroke="{INK}" stroke-width="5"/>' + circ(480, 290, 45, 'none').replace('class="o"', 'class="o" style="stroke:#7a4fd0;stroke-width:7"') + tag(640, 520, 'Ring of DNA', 'end') + lead(600, 505, 515, 320) + tag(400, 80, 'A mitochondrion, cut open') + tag(180, 520, 'Folded inside', 'start') + lead(250, 505, 260, 380))
put(BABY, 'expl.5', circ(400, 300, 190, '#e8f6ff') + circ(400, 300, 150, EGG) + circ(400, 300, 40, CELLC) + ''.join(dot(*pol(400, 300, 175, a), 6, '#f2a516') for a in range(0, 360, 20) if 40 < a < 150 or a > 330 or a < 20)
    + el(400, 120, 18, 12, '#8fd0e8', 0).replace('rx="18"', 'rx="18"') + f'<polyline points="400,60 380,95 400,120" fill="none" stroke="{INK}" stroke-width="3"/>'
    + ''.join(el(*pos, 18, 11, '#bfe3f5', rot) + thin(*tail, INK, 3) for pos, rot, tail in (((200, 110, ), 40, (170, 80, 190, 100)), ((610, 120), -40, (640, 90, 620, 110)), ((680, 330), 0, (730, 340, 700, 332)), ((110, 330), 0, (60, 340, 90, 332)))) + tag(400, 555, 'One sperm gets in. Others stop at the coat.'))
def wedge(cx, cy, r0, r1, a0, a1, f):
    p0, p1, p2, p3 = pol(cx, cy, r1, a0), pol(cx, cy, r1, a1), pol(cx, cy, r0, a1), pol(cx, cy, r0, a0)
    return f'<path class="o" d="M{p0[0]:.0f},{p0[1]:.0f} A{r1},{r1} 0 0 1 {p1[0]:.0f},{p1[1]:.0f} L{p2[0]:.0f},{p2[1]:.0f} A{r0},{r0} 0 0 0 {p3[0]:.0f},{p3[1]:.0f}Z" fill="{f}" style="stroke-width:2.5"/>'
fills = ['#e8593b'] * 5 + ['#fbe0e6', '#f8d0da', '#f4c0ce', '#f0b0c2', '#eca0b6', '#e890aa', '#e4809e', '#e07092'] + ['#dc6086'] + ['#d8507a'] * 14
put(BABY, 'expl.8', ''.join(wedge(400, 310, 100, 230, k * 360 / 28, (k + 1) * 360 / 28 - .3, fills[k]) for k in range(28)) + circ(400, 310, 100, '#fff6e0') + T(400, 305, '28 days', 't') + T(400, 335, 'one cycle', 's')
    + circ(*pol(400, 310, 262, 13.5 * 360 / 28), 16, '#fff') + tag(470, 588, 'Egg released: day 14', 'start') + tag(620, 90, 'Days 1-5', 'start') + tag(80, 520, 'Lining thickens', 'start'))
put(BABY, 'story.5', circ(400, 300, 270, INK) + circ(400, 300, 250, '#f6f1e0') + circ(400, 300, 170, '#e8f6ff') + circ(340, 300, 72, EGG) + circ(460, 300, 72, EGG) + circ(340, 300, 20, CELLC) + circ(460, 300, 20, CELLC)
    + tag(400, 592, 'Two cells in one clear coat'))
put(BABY, 'setup.e1.0', '<polygon class="o" points="60,120 740,120 760,540 40,540" fill="#f1ede0"/>' + ''.join(thin(80, 160 + k * 40, 720, 160 + k * 40, '#d8d2c0', 3) for k in range(9)) + thin(300, 120, 270, 540, INK, 6) + thin(530, 120, 520, 540, INK, 6)
    + T(170, 330, 'Start', 't') + T(410, 330, 'Past gate 1', 't') + T(640, 300, 'At the egg', 't') + T(640, 335, 'cell', 't'))
bean = lambda x, y: el(x, y, 9, 6, '#a85a3a', (x * 7 + y * 3) % 180)
put(BABY, 'setup.e1.2', '<polygon class="o" points="60,100 740,100 760,540 40,540" fill="#f1ede0"/>' + thin(300, 100, 270, 540, INK, 6) + thin(530, 100, 520, 540, INK, 6)
    + ''.join(bean(90 + (k * 37) % 160, 150 + (k * 53) % 330) for k in range(40)) + ''.join(bean(340 + (k * 31) % 150, 200 + (k * 47) % 250) for k in range(11)) + bean(600, 380) + bean(640, 420) + circ(650, 280, 40, EGG)
    + T(170, 135, 'Start', 's') + T(410, 135, 'Past gate 1', 's') + T(640, 135, 'Egg cell', 's') + tag(170, 575, 'most stay behind') + tag(410, 575, 'a few') + tag(640, 575, '2'))
put(BABY, 'setup.e2.0', '<polygon class="o" points="120,50 680,50 680,550 120,550" fill="#fffdf5"/>' + T(400, 110, 'Question 1: ...........', 's') + T(400, 160, 'Question 2: ...........', 's') + rect(150, 220, 500, 280, '#fff', 4)
    + ''.join(thin(150 + k * 125, 220, 150 + k * 125, 500, INK, 3) for k in (1, 2, 3)) + ''.join(thin(150, 220 + k * 70, 650, 220 + k * 70, INK, 3) for k in (1, 2, 3)) + thin(630, 560, 760, 470, '#e8b53a', 14) + poly([(760, 470), (775, 455), (780, 478)], '#7a5230'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
