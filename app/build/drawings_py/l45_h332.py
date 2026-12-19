"""Code-drawn diagrams for Science L5 units (batch h332).
python3 app/build/drawings_py/l45_h332.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, title, ground, sc, wl, sine, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}.svg'.replace('.svg', '')] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def molecules(pts, r=9, f=BLUE): return ''.join(circ(x, y, r, f) for x, y in pts)
def bond(a, b): return thin(a[0], a[1], b[0], b[1], INK, 6)

# energy currency
U = 'sci.life-chemistry.energy-currency.L5'
pts = [(220, 380), (400, 270), (580, 380)]
put(U, 'term.2', title('Three balls joined in one bent shape') + bond(pts[0], pts[1]) + bond(pts[1], pts[2])
    + ''.join(circ(x, y, 62, c) for (x, y), c in zip(pts, (ORG, RED, ORG))) + T(400, 520, 'three joined balls, bent in the middle', 's'))
lung = lambda x, s=1: sc(path('M-10,-60 C-70,-40 -90,40 -80,100 C-70,130 -20,120 -10,80Z', '#f4a6b8') + path('M10,-60 C70,-40 90,40 80,100 C70,130 20,120 10,80Z', '#f4a6b8') + rect(-9, -130, 18, 90, '#c9ced8', 6), x, 340, s)
put(U, 'term.18', title('Small dots leave the lungs in a breath') + lung(300, 1.3)
    + ''.join(circ(480 + 55 * i + (i % 2) * 15, 150 - 24 * (i % 3) + 18 * i, 12, '#8f8f98') for i in range(5))
    + arrow(312, 200, 440, 150) + T(600, 330, 'carbon dioxide', 's') + T(600, 358, 'made when cells use food', 's') + T(300, 540, 'lungs', 's'))

# molecules of life: drumstick pod
U = 'sci.life-chemistry.molecules-of-life.L5'
pod = path('M60,420 C200,380 420,300 700,160 L710,200 C430,350 220,450 70,460Z', '#6f9a3a')
cut = path('M300,370 C400,320 480,285 560,245 L572,290 C490,330 410,365 320,405Z', '#e8f2b8')
seeds = ''.join(circ(340 + i * 55, 365 - i * 27, 17, '#f6e9a8') for i in range(4))
strings = ''.join(wl([(440 + i * 6, 210 + i * 16 + k * 18 - 3 * math.sin(i)) for i in range(0, 16)], '#d9e6a0', 3) for k in range(2))
put(U, 'term.16', title('A drumstick pod cut open') + pod + cut + seeds + T(430, 170, 'tough long strings', 's') + arrow(470, 180, 520, 210) + T(250, 300, 'seeds inside', 's') + arrow(280, 315, 330, 355) + T(400, 530, 'the long strings are fibre', 's'))

# dna: ring of blocks
U = 'sci.genetics.dna-and-rna.L5'
ring = ''
N = 60
for k in range(N):
    a = 2 * math.pi * k / N
    blank = k >= N * 2 / 3
    ring += g(rect(-12, -14, 24, 28, '#fff6e0' if blank else '#4aa3df', 4, 'stroke-dasharray="5 4"' if blank else ''), 400 + 190 * math.cos(a), 300 + 190 * math.sin(a), 1, math.degrees(a) + 90)
put(U, 'term.52', title('A ring of 473 blocks') + ring + T(400, 295, '473', 't') + T(400, 325, 'blocks', 's')
    + circ(150, 560, 11, '#4aa3df') + T(172, 568, 'job known', 's', 'start') + circ(420, 560, 11, '#fff6e0') + T(442, 568, 'job unknown (a third)', 's', 'start'))

# lasers
U = 'sci.light.lasers.L5'
put(U, 'term.1', title('A thin stream goes into the box') + rect(400, 200, 280, 220, '#c9ced8', 14) + T(540, 315, 'instrument', 't')
    + ''.join(molecules([(60 + i * 45, 310 + (i % 2) * 10 - 4)], 10, c) for i, c in enumerate((BLUE, RED, GREEN, BLUE, ORG, RED, BLUE, GREEN))) + arrow(340, 310, 392, 310) + T(200, 380, 'a thin stream of molecules', 's'))
put(U, 'term.16', title('Balls joined into a small cluster')
    + ''.join(bond(a, b) for a, b in [((330, 300), (400, 250)), ((400, 250), (470, 300)), ((330, 300), (400, 370)), ((470, 300), (400, 370)), ((400, 250), (400, 370)), ((470, 300), (560, 250))])
    + ''.join(circ(x, y, 34, c) for (x, y), c in [((330, 300), BLUE), ((400, 250), RED), ((470, 300), BLUE), ((400, 370), ORG), ((560, 250), GREEN)]) + T(400, 500, 'a cluster of atoms', 's'))
jar = rect(260, 150, 280, 330, '#e8f6fb', 24) + rect(240, 130, 320, 36, '#c9ced8', 8)
mc = [(400, 330), (330, 260), (470, 260), (330, 400), (470, 400)]
put(U, 'term.17', title('A gas jar holds joined balls') + jar + bond(mc[0], mc[1]) + bond(mc[0], mc[2]) + bond(mc[0], mc[3]) + bond(mc[0], mc[4])
    + circ(*mc[0], 30, RED) + ''.join(circ(x, y, 20, BLUE) for x, y in mc[1:]) + T(400, 540, 'gas jar: a molecule: four balls joined', 's'))
tri = lambda x, y: poly([(x - 40, y), (x, y - 70), (x + 40, y)], '#6f9a3a')
plane = el(0, 0, 70, 18, '#c9ced8') + poly([(-10, 0), (-50, -50), (-30, -50), (20, 0)], '#9aa0ab') + poly([(-10, 0), (-50, 50), (-30, 50), (20, 0)], '#9aa0ab') + poly([(-62, -4), (-84, -34), (-70, -34), (-50, -4)], '#9aa0ab')
put(U, 'term.36', title('A plane sends many pulses to the ground') + ground(440, '#a8c97a') + tri(120, 440) + tri(620, 440) + tri(720, 440) + g(plane, 400, 130, 1.3)
    + ''.join(dashed([(400, 170), (x, 440 - (70 if x in (120, 620, 720) else 0) * 0)], RED, 3) for x in (140, 230, 320, 400, 480, 570, 680)) + T(400, 520, 'each pulse bounces back: a map of the land', 's'))
put(U, 'term.37', title('A pulse sent to a far hill') + ground(450, '#a8c97a') + poly([(420, 450), (620, 190), (800, 450)], '#7a9a5a') + rect(60, 360, 130, 70, '#4a4f66', 10) + circ(190, 395, 14, '#2a2f45')
    + thin(204, 395, 600, 215, RED, 5) + dot(600, 215, 9, RED) + T(125, 470, 'small device', 's') + T(580, 520, 'faraway hill', 's') + T(400, 100, 'time for the pulse to go and return gives the distance', 's'))
mag = lambda x, y, up: rect(x, y, 70, 60, RED if up else BLUE, 4) + T(x + 35, y + 40, 'N' if up else 'S', 't')
put(U, 'term.41', title('Electrons fly between rows of magnets') + ''.join(mag(100 + i * 70, 130, i % 2 == 0) + mag(100 + i * 70, 410, i % 2 == 1) for i in range(8))
    + wl(sine(80, 300, 640, 50, 140, 0, 6), '#2a2f45', 5) + circ(80, 300, 10, YEL) + arrow(690, 300, 735, 300) + T(400, 550, 'the wiggling electrons give out light', 's'))
bone = lambda: path('M-90,-8 C-110,-26 -130,-8 -112,4 C-130,16 -110,36 -90,18 L90,18 C110,36 130,16 112,4 C130,-8 110,-26 90,-8Z', '#f4f4f4')
put(U, 'term.42', title('A bone picture on dark film') + rect(160, 120, 480, 360, '#1a1c28', 12) + g(bone(), 400, 270, 1.7, 0).replace('stroke-width:4', '') + T(400, 540, 'X-ray film', 's'))
put(U, 'term.43', title('Waves much shorter than X-rays')
    + wl(sine(60, 160, 680, 40, 200, 0, 4), BLUE, 5) + T(60, 100, 'radio-wave: long', 's', 'start')
    + wl(sine(60, 300, 680, 30, 56, 0, 3), GREEN, 5) + T(60, 240, 'X-rays: very short', 's', 'start')
    + wl(sine(60, 460, 680, 20, 14, 0, 1), RED, 4) + T(60, 400, 'gamma rays: much shorter still', 's', 'start'))
put(U, 'term.46', title('Same colour, different size') + circ(250, 320, 110, '#e8593b') + circ(560, 340, 50, '#e8593b') + T(250, 490, 'big', 't') + T(560, 490, 'small', 't') + T(400, 560, 'colour does not tell the size', 's'))
moon = circ(400, 300, 100, '#d9d9e0') + circ(360, 270, 18, '#b8b8c4') + circ(440, 330, 24, '#b8b8c4') + circ(420, 250, 10, '#b8b8c4')
craft = rect(-18, -14, 36, 28, '#c9ced8', 4) + rect(-60, -8, 36, 16, BLUE, 2) + rect(24, -8, 36, 16, BLUE, 2)
put(U, 'term.49', title('A spacecraft on a ring round the Moon') + '<ellipse cx="400" cy="300" rx="230" ry="150" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="10 8"/>' + moon + g(craft, 630, 300, 1) + T(400, 540, 'orbit', 's') + T(400, 310, 'Moon', 's'), '#fff6e0')

# light fingerprints
U = 'sci.light.light-fingerprints.L5'
cd = circ(380, 340, 150, '#c9ced8') + circ(380, 340, 28, '#fff6e0')
bands = ''.join(f'<path d="M{380+r*math.cos(math.radians(-70))},{340+r*math.sin(math.radians(-70))} A{r},{r} 0 0 1 {380+r*math.cos(math.radians(-10))},{340+r*math.sin(math.radians(-10))}" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="butt"/>' for r, c in ((68, '#e8593b'), (84, '#f6c744'), (100, '#7ab648'), (116, '#4aa3df'), (132, '#8a5ad6')))
put(U, 'term.4', title('A tilted CD splits the lamp light') + cd + bands + poly([(110, 120), (190, 120), (170, 170), (130, 170)], YEL) + rect(143, 170, 14, 40, STEEL, 3) + T(150, 100, 'lamp', 's') + T(380, 540, 'colour bands slide as you tilt it', 's'))
put(U, 'term.6', title('A box with a slit and a disc') + rect(180, 200, 420, 200, '#9a7a52', 10) + rect(165, 240, 18, 120, '#1f2440', 3) + circ(600, 300, 100, '#c9ced8').replace('cx="600"', 'cx="620"')
    + T(110, 440, 'slit', 's') + arrow(125, 420, 168, 370) + T(660, 440, 'disc', 's') + thin(40, 300, 160, 300, YEL, 6) + T(60, 270, 'light in', 's'))
put(U, 'term.29', title('Two small balls joined to one larger ball') + bond((400, 300), (300, 400)) + bond((400, 300), (500, 400)) + circ(400, 300, 70, RED) + circ(300, 400, 40, BLUE) + circ(500, 400, 40, BLUE) + T(400, 530, 'a water molecule', 's'))
put(U, 'term.30', title('One colour in, a faint different colour out') + rect(400, 190, 200, 250, '#e8f6fb', 30) + rect(450, 140, 100, 60, '#e8f6fb', 8)
    + thin(60, 330, 400, 330, '#e8593b', 9) + arrow(600, 330, 740, 330).replace('class="o"', 'class="o" stroke="#4aa3df"', 1) + thin(600, 330, 735, 330, '#4aa3df', 3)
    + T(230, 290, 'one colour', 's') + T(690, 290, 'faint, different', 's') + T(500, 480, 'flask', 's'))
dome = '<path class="o" d="M330,300 A70,70 0 0 1 470,300Z" fill="#fff"/>' + rect(310, 300, 180, 110, '#fff', 4) + rect(380, 340, 40, 70, '#a9794a', 3)
put(U, 'term.43', title('A white domed building on a hill') + ground(440, '#a8c97a') + poly([(40, 440), (400, 270), (760, 440)], '#7a9a5a') + dome.replace('300', '270').replace('410', '380') + T(400, 520, 'a hill-top observatory', 's'))

# electromagnets
U = 'sci.magnets.electromagnets.L5'
put(U, 'term.7', title('A foil strip leans away from a magnet') + rect(60, 460, 680, 40, '#a9794a', 4) + rect(150, 200, 24, 262, '#c9ced8', 3) + rect(150, 190, 120, 20, '#c9ced8', 3)
    + '<path class="o" d="M260,200 C255,250 245,300 235,380" fill="none" style="stroke-width:10;stroke:#e9edf3"/>' + '<path class="o" d="M260,200 C255,250 245,300 235,380" fill="none" style="stroke-width:3"/>'.replace('class="o"', 'class="o"')
    + rect(460, 260, 80, 90, RED, 6) + rect(540, 260, 80, 90, BLUE, 6) + T(500, 315, 'N', 't') + T(580, 315, 'S', 't') + arrow(430, 300, 340, 300) + T(560, 410, 'magnet', 's') + T(280, 430, 'foil strip', 's'))

# mind
U = 'sci.mind.brain-and-nerves.L5'
brain = lambda: path('M-150,0 C-170,-80 -90,-130 -30,-110 C20,-150 120,-120 140,-60 C175,-20 160,70 100,90 C60,130 -60,125 -90,85 C-140,80 -160,50 -150,0Z', '#f4a6b8') + ''.join(path(d, 'none', 3) for d in ('M-90,-60 C-60,-20 -80,20 -50,50', 'M20,-100 C0,-60 40,-30 20,10', 'M90,-40 C60,0 100,30 70,70'))
skull = path('M-190,0 C-200,-140 -90,-190 0,-190 C120,-190 210,-110 200,0 C195,100 150,150 90,160 L-60,160 C-150,150 -185,90 -190,0Z', '#e8f6fb') + path('M-170,0 C-176,-120 -85,-168 0,-168 C110,-168 190,-100 180,0 C175,85 135,135 85,142 L-55,142 C-135,135 -165,80 -170,0Z', SKY)
put(U, 'term.2', title('A brain floats in clear fluid inside the skull') + g(skull + sc(brain(), 5, -5, .95), 400, 290, 1.2) + T(120, 560, 'fluid', 's') + arrow(150, 540, 220, 480) + T(660, 560, 'brain', 's') + arrow(630, 540, 560, 430))
def vessel(x, y, a, L, d):
    if d == 0: return ''
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    return thin(x, y, x2, y2, RED, 4 + d * 2) + vessel(x2, y2, a - .5, L * .7, d - 1) + vessel(x2, y2, a + .5, L * .7, d - 1)
put(U, 'term.3', title('A branching red tube on the brain') + g(brain(), 400, 310, 1.6) + vessel(400, 480, -math.pi / 2, 110, 4) + T(400, 575, 'blood vessel', 's'))
cellrow = ''.join(circ(200 + 90 * i, 200 + 90 * j, 28, '#bfe3f5') for i in range(5) for j in range(3) if (i, j) != (2, 1))
put(U, 'term.5', title('Many round cells, one enlarged') + cellrow + circ(380, 290, 56, '#f4a6b8') + dot(380, 290, 14, '#8a5ad6') + T(380, 450, 'enlarged cell', 's') + T(400, 540, 'the others stay small', 's'))
put(U, 'term.12', title('A ripple runs along a nerve fibre') + circ(120, 300, 55, '#f4a6b8') + dot(120, 300, 16, '#8a5ad6')
    + '<path d="M170,300 L700,300" stroke="#1f2440" stroke-width="14" stroke-linecap="round" fill="none"/>' + '<path d="M170,300 L700,300" stroke="#f4d58a" stroke-width="8" stroke-linecap="round" fill="none"/>'
    + wl([(380 + i, 300 - 70 * math.exp(-((i - 60) / 28) ** 2)) for i in range(0, 121, 4)], RED, 6) + arrow(560, 380, 680, 380) + T(380, 215, 'the signal', 's') + T(120, 400, 'neuron', 's') + T(620, 430, 'direction', 's'))
star = lambda x, y: ''.join(thin(x, y, x + 70 * math.cos(a), y + 70 * math.sin(a), '#6aa84f', 8) for a in [k * math.pi / 4 + .2 for k in range(8)]) + circ(x, y, 26, '#7ab648')
put(U, 'term.15', title('A star-shaped cell beside a neuron') + star(220, 300) + T(220, 430, 'star-shaped cell', 's')
    + ''.join(thin(560, 300, 560 + 90 * math.cos(a), 300 + 90 * math.sin(a), '#8a5ad6', 6) for a in (-2.4, -1.6, -.8, 2.6, 2.0)) + thin(580, 300, 740, 300, '#8a5ad6', 6) + circ(560, 300, 40, '#f4a6b8') + dot(560, 300, 12, '#8a5ad6') + T(600, 430, 'neuron', 's'))
put(U, 'term.27', title('A path worn deeper by many feet') + '<rect x="-10" y="300" width="820" height="320" fill="#a8c97a" class="o"/>' + '<path class="o" d="M-10,300 L330,300 Q400,380 470,300 L820,300" fill="#a9794a" style="stroke-width:5"/>'.replace('#a9794a', '#c9a874')
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="16" fill="#8a6a40"/>' for x, y in ((60, 250), (170, 270), (250, 240), (540, 260), (640, 245), (740, 270))) + T(400, 450, 'worn groove', 's') + T(400, 540, 'each walk presses the path a little deeper', 's'))
put(U, 'term.28', title('Weak branches trimmed from a bush') + rect(380, 380, 40, 150, BROWN, 4) + ''.join(thin(400, 400, 400 + dx, 400 - dy, '#6a4a2a', 8) for dx, dy in ((-130, 120), (-60, 170), (0, 190), (80, 170), (140, 100))) + ''.join(circ(400 + dx, 400 - dy, 28, GREEN) for dx, dy in ((-130, 120), (-60, 170), (0, 190), (80, 170))) + ''.join(thin(400, 400, 400 + dx, 400 - dy, '#6a4a2a', 8) for dx, dy in ((-40, 90),))
    + thin(525, 330, 560, 280, RED, 5) + T(640, 270, 'trimmed away', 's') + T(400, 580, 'the strong branches stay', 's'))
put(U, 'term.32', title('A curved seahorse shape inside the brain') + g(brain(), 400, 300, 1.7, 0) + path('M360,320 C330,260 400,220 450,250 C490,275 470,330 430,330', 'none', 14, '#8a5ad6') + path('M360,320 C330,260 400,220 450,250 C490,275 470,330 430,330', 'none', 7, '#d4b4f2') + T(560, 480, 'hippocampus', 's') + arrow(520, 450, 460, 330))
put(U, 'story.2', title('A bare path across the green paddy') + '<rect x="0" y="260" width="800" height="340" fill="#7ab648"/>' + '<path class="o" d="M110,420 C220,380 300,420 420,370 S600,330 680,300 L700,340 C620,370 540,400 430,430 S230,480 130,470Z" fill="#c9a874"/>'.replace('class="o"', 'class="o" style="stroke-width:3"')
    + rect(40, 330, 110, 100, '#fff', 4) + poly([(25, 335), (95, 270), (165, 335)], '#a9794a') + rect(680, 280, 100, 40, '#4aa3df', 4) + T(730, 270, 'canal', 's') + T(95, 470, 'house', 's') + T(400, 560, 'many feet, one narrow path', 's'))

# biomimicry
U = 'sci.making-things.biomimicry.L5'
sw = lambda x, y, s: f'<path class="o n" d="M{x},{y} m{-30*s},0 a{30*s},{30*s} 0 1 1 {30*s},{30*s} a{18*s},{18*s} 0 1 1 {-18*s},{-18*s}" style="stroke-width:3"/>'
put(U, 'term.17', title('Water flows past a post and breaks into vortices') + ''.join(arrow(60, y, 200, y) for y in (220, 300, 380)) + circ(280, 300, 40, BROWN)
    + sw(400, 235, 1.6) + sw(520, 365, 1.6) + sw(640, 235, 1.6) + T(400, 500, 'first on the left, then on the right', 's') + T(130, 190, 'flow', 's'))
put(U, 'term.28', title('An eri cocoon is open at one end') + el(380, 320, 150, 90, '#fffdf5', -15) + '<ellipse cx="500" cy="276" rx="30" ry="18" fill="#3a3a48" transform="rotate(-15 500 276)"/>'
    + ''.join(f'<path d="M{250+k*40},{360-k*16} q60,-40 90,-10" fill="none" stroke="#1f2440" stroke-width="2" opacity=".4"/>' for k in range(3)) + T(640, 220, 'open end', 's') + arrow(620, 235, 528, 270) + T(400, 520, 'the moth can leave: the silk is not cut', 's'))

# cloth
U = 'sci.making-things.cloth.L5'
put(U, 'term.13', title('The lower edge of a kurta, folded up') + poly([(100, 80), (700, 80), (720, 360), (80, 360)], '#8fb8e0') + poly([(80, 360), (720, 360), (730, 460), (70, 460)], '#6a98c8')
    + thin(90, 395, 710, 395, '#fff6e0', 4).replace('stroke-width="4"', 'stroke-width="4" stroke-dasharray="14 9"') + T(400, 520, 'fold and a line of stitches', 's') + arrow(580, 540, 560, 410).replace('580,540', '580,540') )

# india
U = 'sci.india.national-identity.L5'
flag = rect(60, 140, 240, 50, '#f28c28', 2) + rect(60, 190, 240, 50, '#fff', 2) + rect(60, 240, 240, 50, '#3a9a4a', 2) + circ(180, 215, 20, 'none') + ''.join(thin(180, 215, 180 + 20 * math.cos(a * math.pi / 12), 215 + 20 * math.sin(a * math.pi / 12), '#1f3a8a', 1.6) for a in range(24))
put(U, 'term.3', title('A flag, an emblem and the Constitution') + rect(40, 400, 720, 40, '#a9794a', 4) + flag.replace('stroke-width:4', '') + rect(55, 140, 8, 270, STEEL, 2) + T(180, 340, 'flag', 's')
    + circ(400, 300, 70, '#f6c744') + circ(400, 300, 46, '#fff') + T(400, 345, 'emblem', 's').replace('345', '410') + rect(540, 250, 180, 150, '#1f3a8a', 8) + rect(555, 265, 150, 120, '#fff6e0', 4) + T(630, 335, 'Constitution', 's') + T(630, 365, 'of India', 's'))
note = rect(160, 150, 480, 270, '#d9eacb', 10) + rect(480, 200, 120, 150, 'none', 3) + rect(200, 330, 60, 60, 'none', 3)
put(U, 'term.42', title('A banknote, one small rectangle outlined') + note + rect(500, 220, 80, 100, '#a8c97a', 4) + '<rect x="205" y="185" width="90" height="48" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="9 6"/>' + T(250, 270, 'small', 's') + T(400, 520, 'look closely at the outlined part', 's'))
put(U, 'term.24', title('Letter shapes from several scripts') + ''.join(rect(60 + 170 * i, 200, 130, 130, '#fff', 12) for i in range(4)) + ''.join(T(125 + 170 * i, 285, ch, 't').replace('class="t"', 'class="t" style="font-size:64px"') for i, ch in enumerate(('A', 'अ', 'அ', 'ا'))) + T(400, 420, 'one country, many scripts', 's'))

# frontiers: none. save
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    DROP = ('national-identity', 'lasers.L5__term.16', 'biomimicry', 'brain-and-nerves.L5__term.27', 'brain-and-nerves.L5__term.28')
    for k, v in out.items():
        if not any(d in k for d in DROP): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
