"""Code-drawn diagrams for Science L5 units (biomimicry, cloth, germs, microbes, brain, memory, cells, momentum, Newton).
python3 app/build/drawings_py/l45_h315.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title,
                    sc, pol, arc, sine, wl, tube, sun, drop, stars, brain, ground)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def lab(x, y, s): return T(x, y, s, 's')
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3)
def head(cx, cy, s=1, f='#f2c6a0'):
    return sc(path('M-70,60 L-70,-10 Q-70,-90 10,-90 Q70,-90 75,-30 L95,5 L72,12 L72,38 Q60,60 40,60 L40,100 L-50,100 L-50,60Z', f), cx, cy, s)

B = 'sci.making-things.biomimicry.L5'
# term.4 cart wheel on axle
sp = ''.join(thin(0, 0, 130 * math.cos(math.radians(a)), 130 * math.sin(math.radians(a)), BROWN, 9) for a in range(0, 360, 45))
put(B, 'term.4', title('Wheel turns, axle stays') + sc(circ(0, 0, 150, '#d9b27c') + circ(0, 0, 112, CREAM) + sp + circ(0, 0, 34, BROWN), 300, 320)
    + rect(300, 300, 420, 40, STEEL, 6) + arc(300, 320, 185, -60, 40) + lab(560, 280, 'axle: still') + lab(300, 540, 'wheel: spins freely'))
# term.9 tyre soaks a stone
put(B, 'term.9', title('A springy tyre soaks up a stone') + ground(450) + el(400, 440, 38, 24, GREY) + lab(400, 444, 'stone')
    + f'<path d="M40,170 C200,440 330,430 355,410 Q400,330 445,410 C470,430 600,440 760,170" fill="none" stroke="{INK}" stroke-width="46" stroke-linecap="round"/>'
    + f'<path d="M40,170 C200,440 330,430 355,410 Q400,330 445,410 C470,430 600,440 760,170" fill="none" stroke="#5b5f73" stroke-width="34" stroke-linecap="round"/>'
    + arrow(400, 150, 400, 300) + lab(400, 130, 'rubber gives way, then springs back') + lab(400, 540, 'tyre'))
# term.12 ants short path
def ant_s(x, y, r=0): return g(el(0, 0, 9, 5, '#6b4a3a') + circ(11, 0, 5, '#6b4a3a') + circ(-12, 0, 6, '#6b4a3a'), x, y, 1, r)
long_ = 'M140,300 C180,120 420,80 660,300' ; short = 'M140,300 L660,300'
put(B, 'term.12', title('Ants find the short path') + f'<path d="{long_}" fill="none" stroke="#d9c39a" stroke-width="22" stroke-linecap="round"/>'
    + f'<path d="{short}" fill="none" stroke="#d9c39a" stroke-width="22" stroke-linecap="round"/>'
    + ''.join(ant_s(180 + i * 50, 300) for i in range(10)) + ''.join(ant_s(x, y, r) for x, y, r in ((200, 170, -50), (330, 118, -10), (500, 130, 25))) 
    + f'<path class="o" d="M60,330 Q110,230 160,330Z" fill="{BROWN}"/>' + circ(700, 300, 26, PINK) + lab(110, 370, 'nest') + lab(700, 360, 'sweet') + lab(400, 350, 'short path: many ants') + lab(400, 190, 'long way: few'))
# term.17 vortices behind a post
def swirl(cx, cy, s, col):
    pts = [(cx + (6 + 4 * t) * s * math.cos(t * 1.2), cy + (6 + 4 * t) * s * math.sin(t * 1.2)) for t in range(0, 22)]
    return wl(pts, col, 5)
put(B, 'term.17', title('Whirls peel off, left then right') + ''.join(arrow(40, y, 170, y) for y in (230, 300, 370)) + circ(250, 300, 34, BROWN)
    + swirl(430, 235, 2.2, BLUE) + swirl(600, 365, 2.2, '#2a7fb8') + lab(250, 370, 'post') + lab(430, 150, 'left') + lab(600, 480, 'right')
    )
# term.24 beetle on a stretchy thread
beetle = el(0, 0, 38, 26, '#2f6b3a') + thin(0, -26, 0, 26, INK, 3) + circ(44, 0, 12, '#2f6b3a') + ''.join(thin(x, 20, x - 10, 42) for x in (-20, 0, 20)) + el(-6, -34, 46, 16, '#cfe8a8', -15)
put(B, 'term.24', title('Strong and stretchy: tough') + rect(40, 110, 30, 400, BROWN, 4) + rect(730, 110, 30, 400, BROWN, 4)
    + line([(70, 210), (400, 320), (730, 210)], 6, 'stroke="#c58a2b"') + sc(beetle, 400, 290, 1.3) + arrow(400, 400, 400, 470)
    + lab(400, 520, 'thread stretches and does not tear'))
# term.28 eri cocoon open end
put(B, 'term.28', title('Eri cocoon: open at one end') + el(330, 320, 120, 170, '#fffdf5', 30) + '<ellipse cx="260" cy="190" rx="34" ry="22" fill="#6b4a3a" class="o" transform="rotate(30 260 190)"/>'
    + sc(el(0, 0, 14, 26, '#8b6b4a', 20) + el(-40, -12, 40, 20, '#e6d9c3', -30) + el(40, -12, 40, 20, '#e6d9c3', 30), 210, 120, 1.2)
    + arrow(210, 160, 230, 180) + lab(130, 120, 'moth leaves') + lab(500, 190, 'open end') + ptr(430, 185, 290, 190) + lab(400, 560, 'silk is spun after the moth is gone'))
# term.29 DNA to protein
beads = ''.join(circ(470 + i * 26, 330 + 24 * math.sin(i * 1.1), 14, c) for i, c in enumerate([BLUE, YEL, GREEN, ORG, BLUE, YEL, GREEN]))
put(B, 'term.29', title('A cell reads DNA to make proteins') + circ(250, 330, 200, '#e8f0c8') + circ(250, 330, 90, '#c9a8e8')
    + ''.join(thin(215 + 30 * math.sin(i / 1.5), 270 + i * 12, 285 - 30 * math.sin(i / 1.5), 270 + i * 12, RED, 6) for i in range(11))
    + lab(250, 460, 'DNA in the cell') + arrow(450, 330, 480, 330) + beads + lab(600, 410, 'protein'))
# term.31 bacteria make silk protein
bact = lambda x, y, r: el(x, y, 36, 16, '#9bd36b', r) + dot(x - 8, y, 3, '#3b7a2c')
put(B, 'term.31', title('Bacteria given a silk gene') + rect(80, 120, 360, 340, '#e8f6fb', 14) + rect(84, 200, 352, 256, '#bfe3f5', 10)
    + bact(160, 260, 20) + bact(280, 300, -30) + bact(360, 250, 10) + bact(200, 390, 60) + bact(340, 400, -10)
    + circ(280, 300, 6, RED) + lab(260, 160, 'tank of bacteria')
    + sc(path('M0,0 q20,-20 40,0 q20,20 40,0', 'none', 6, RED), 560, 200) + lab(600, 180, 'silk gene') + arrow(520, 220, 420, 290)
    + wl(sine(500, 400, 220, 14, 50), '#c58a2b', 9) + lab(610, 460, 'silk protein') + arrow(450, 330, 520, 390))
# term.32 yeast makes bubbles in dough
put(B, 'term.32', title('Yeast fills dough with bubbles') + el(240, 380, 190, 120, '#f2dcae')
    + ''.join(circ(x, y, r, '#fff6e0') for x, y, r in ((170, 360, 24), (250, 330, 18), (300, 410, 28), (200, 430, 14), (330, 350, 14)))
    + circ(560, 320, 120, '#fff') + sc(el(0, 0, 52, 44, '#e9d28c') + el(46, -34, 26, 22, '#e9d28c') + circ(-8, 4, 14, '#c9a84a'), 560, 330)
    + ''.join(circ(x, y, 9, '#bfe3f5') for x, y in ((520, 250), (560, 230), (610, 255), (650, 300))) + lab(560, 480, 'yeast cell') + lab(640, 215, 'gas') + lab(240, 530, 'dough'))
# term.34 nacre
put(B, 'term.34', title('Inside the shell: nacre') + path('M80,420 Q80,120 400,100 Q720,120 720,420 Q400,520 80,420Z', '#8b6b4a')
    + path('M120,410 Q120,160 400,140 Q680,160 680,410 Q400,490 120,410Z', '#e9ecf4')
    + ''.join(f'<path d="M{150+k*8},{405-k*10} Q{150+k*8},{190+k*12} 400,{170+k*12} Q{650-k*8},{190+k*12} {650-k*8},{405-k*10}" fill="none" stroke="{c}" stroke-width="7" opacity=".8"/>' for k, c in enumerate(['#f4a6b8', '#bfe3f5', '#cfe8a8', '#f6dc9a', '#d7c1f0']))
    + circ(400, 330, 38, '#fff') + circ(390, 320, 10, '#fffdf5') + lab(400, 560, 'nacre: thin layers, like bricks') + lab(400, 400, 'pearl'))
# term.36 spider silks over time
def spider(x, y, s=1): return sc(circ(0, 0, 26, '#6b4a3a') + circ(0, -36, 16, '#6b4a3a') + ''.join(thin(0, 0, sg * 70, d, '#6b4a3a', 5) for sg in (-1, 1) for d in (-30, -8, 14, 36)), x, y, s)
put(B, 'term.36', title('Many kinds of silk, over time') + lab(200, 130, 'long ago') + lab(590, 130, 'now') + arrow(330, 330, 440, 330)
    + line([(200, 160), (200, 270)], 5, 'stroke="#c58a2b"') + spider(200, 330) + lab(200, 470, 'one silk')
    + line([(520, 160), (520, 270)], 5, 'stroke="#c58a2b"') + line([(590, 160), (590, 270)], 5, 'stroke="#4aa3df"') + line([(660, 160), (660, 270)], 5, 'stroke="#e8593b"')
    + spider(590, 330) + lab(590, 470, 'many silks'))
# term.37 oldest silk organ fossil
put(B, 'term.37', title('The oldest silk organ fossil') + ''.join(rect(60, 150 + k * 90, 680, 90, c, 0) for k, c in enumerate(['#d9c39a', '#c9ad7c', '#b8996a', '#a58655']))
    + sc(path('M-30,20 L-18,-40 L18,-40 L30,20Z', '#6b4a3a') + ''.join(circ(dx, -44, 4, '#fff6e0') for dx in (-10, 0, 10)), 400, 400, 1.6) + lab(400, 520, 'tiny silk spout in rock') + lab(400, 110, 'about 38 crore years old') + arrow(640, 190, 640, 380))
# term.39 prototype stand
put(B, 'term.39', title('A paper prototype: three feet') + path('M180,300 L620,300 L580,350 L220,350Z', '#f2ecd8') + thin(260, 350, 200, 470, INK, 8) + thin(540, 350, 600, 470, INK, 8) + thin(400, 350, 400, 480, INK, 8)
    + ground(480, '#d9c39a') + circ(400, 270, 26, ORG) + lab(400, 200, 'does it wobble?') + lab(400, 560, 'test, then improve')) 
# term.40 thumb on balloon
put(B, 'term.40', title('Press the balloon: pressure rises') + el(400, 330, 190, 170, '#e8593b') + path('M395,500 L380,540 L420,540Z', '#e8593b')
    + sc(el(0, 0, 30, 70, '#f2c6a0', 0), 400, 170, 1) + arrow(400, 230, 400, 285) + ''.join(arrow(400 + dx * .6, 330 + 0, 400 + dx, 330 + dy) for dx, dy in ((-90, 40), (90, 40), (-110, -20), (110, -20)) )
    + lab(400, 100, 'thumb') + lab(600, 460, 'more push on the rubber'))

N = 'sci.mind.brain-and-nerves.L5'
def neuron(x, y, s=1, f='#f4b6c6'):
    b = ''.join(thin(0, 0, 60 * math.cos(a), 60 * math.sin(a), INK, 5) for a in (2.4, 3.1, 3.9, -1.2)) + thin(0, 0, 230, 0, INK, 5) + circ(0, 0, 34, f)
    return sc(b + circ(0, 0, 14, '#c46f8a'), x, y, s)
# term.5 many cells one enlarged
put(N, "term.5", 
    title('Many cells, one is enlarged') + ''.join(circ(150 + 100 * i, 190 + 95 * j, 34, '#e9d28c') for i in range(6) for j in range(4) if (i, j) != (2, 1) and (i, j) != (3, 1) and (i, j) != (2, 2) and (i, j) != (3, 2)) + circ(400, 330, 90, '#f4b6c6') + circ(400, 330, 30, '#c46f8a') + lab(400, 500, 'one enlarged cell'))
# term.10 cable of fibres
put(N, 'term.10', title('A nerve: fibres bundled like a cable') + el(400, 310, 150, 150, '#f2ecd8') + ''.join(circ(400 + 70 * math.cos(a), 310 + 70 * math.sin(a), 30, '#f4b6c6') + circ(400 + 70 * math.cos(a), 310 + 70 * math.sin(a), 9, '#c46f8a') for a in [k * math.pi / 3 for k in range(6)]) + circ(400, 310, 30, '#f4b6c6') + circ(400, 310, 9, '#c46f8a') + lab(400, 520, 'each fibre carries its own message') + lab(400, 110, 'outer wrap holds them together'))
# term.11 plus/minus either side of gate
put(N, 'term.11', title('Charges either side of a gate') + rect(60, 100, 680, 160, '#e8f6fb', 0) + rect(60, 340, 680, 160, '#fde7c9', 0) + rect(60, 260, 300, 80, '#c46f8a', 6) + rect(440, 260, 300, 80, '#c46f8a', 6)
    + ''.join(T(100 + 90 * i, 200, '+', 't') for i in range(7)) + ''.join(T(100 + 90 * i, 450, '-', 't') for i in range(7)) + rect(360, 262, 80, 76, '#9bd36b', 10) + lab(400, 310, 'gate') + lab(150, 130, 'outside') + lab(150, 480, 'inside'))
# term.12 ripple along fibre
put(N, 'term.12', title('A ripple runs along the fibre') + tube('M40,320 L760,320', 70, '#f4b6c6') + wl(sine(120, 320, 420, 0, 1), INK, 1) + ''.join(circ(430 + 30 * math.cos(a), 320, 0, '#fff') for a in [0]) + wl([(300 + i, 320 - 70 * math.exp(-((i - 100) / 45) ** 2)) for i in range(0, 241, 6)], RED, 7) + arrow(180, 450, 600, 450) + lab(390, 500, 'moves this way'))
# term.15 star cells beside neuron
def star(x, y, s=1):
    return sc(''.join(thin(0, 0, 50 * math.cos(math.radians(a)), 50 * math.sin(math.radians(a)), '#3b7a2c', 6) for a in range(0, 360, 45)) + circ(0, 0, 20, '#9bd36b') + circ(0, 0, 7, '#3b7a2c'), x, y, s)
put(N, 'term.15', title('Star-shaped cells beside a neuron') + neuron(130, 300, 1.2) + star(580, 170, 1.3) + star(620, 440, 1.2) + star(470, 330, 1) + lab(150, 460, 'neuron') + lab(580, 80 + 40, 'star cell') + lab(580, 540, 'star cells'))
# term.16 myelin segments
put(N, 'term.16', title('A fibre with a coat in segments') + thin(40, 320, 760, 320, INK, 10) + ''.join(rect(70 + 130 * i, 270, 100, 100, '#f2d98a', 40) for i in range(5)) + lab(400, 450, 'coat: myelin') + lab(400, 200, 'gaps between segments') + ptr(250, 215, 250, 310))
# term.23 CO2 leaving: bubbles
put(N, 'term.23', title('Breath carries away waste gas') + path('M80,250 Q160,200 240,250 Q160,320 80,250Z', '#e8593b') + thin(90, 255, 235, 252, INK, 4) + ''.join(circ(300 + 90 * i, 250 + 40 * math.sin(i * 1.5), 22 - 2 * i, '#bfe3f5') for i in range(5)) + lab(520, 360, 'bubbles: carbon dioxide') + arrow(260, 250, 330, 250))
# term.24 gland sends dots along vessel
put(N, 'term.24', title('A gland sends signals in the blood') + tube('M60,400 C300,400 400,200 740,200', 50, '#e8593b') + el(150, 220, 80, 55, '#f2c06a') + arrow(150, 280, 150, 350) + ''.join(circ(260 + 70 * i, 400 - 40 * i * (1 if i < 3 else .5) + (0 if i < 3 else 0), 9, '#fff') for i in range(4)) + ''.join(circ(430 + 55 * i, 305 - 35 * i, 9, '#fff') for i in range(5)) + lab(150, 160, 'gland') + lab(400, 520, 'dots: chemical messengers'))
# term.26 speech bubble crossed
put(N, 'term.26', title('Words cannot come out') + path('M150,150 H650 Q690,150 690,190 V350 Q690,390 650,390 H400 L300,470 L320,390 H150 Q110,390 110,350 V190 Q110,150 150,150Z', '#fff') + thin(200, 200, 600, 340, RED, 22) + thin(600, 200, 200, 340, RED, 22) + lab(400, 540, 'speech area damaged'))
# term.28 bush pruned
put(N, 'term.28', title('Unused branches are trimmed') + ground(450) + rect(385, 280, 30, 170, BROWN, 4) + ''.join(thin(400, 300, 400 + dx, 300 - dy, '#3b7a2c', 10) + circ(400 + dx, 300 - dy, 24, '#9bd36b') for dx, dy in ((-120, 60), (-60, 130), (60, 130), (130, 70))) + thin(400, 330, 280, 360, '#b09070', 8) + thin(400, 330, 520, 370, '#b09070', 8) + lab(260, 400, 'weak branch cut') + lab(540, 410, 'weak branch cut'))
# term.29 calendar window
put(N, 'term.29', title('A window of time') + rect(160, 110, 480, 380, '#fff', 12) + rect(160, 110, 480, 60, RED, 12) + ''.join(rect(190 + 70 * i, 200 + 65 * j, 54, 48, '#f2ecd8', 6) for i in range(6) for j in range(4)) + rect(260, 265, 200, 56, YEL, 6) + T(400, 150, 'Month', 't') + lab(360, 530, 'the highlighted weeks matter most'))
# term.30 blocked vessel
put(N, 'term.30', title('A blocked vessel') + sc(brain(), 400, 270, 1.15) + tube('M260,240 C320,180 420,180 500,250', 16, RED) + circ(380, 195, 16, '#7a2a22') + lab(380, 140, 'blockage') + lab(400, 540, 'part of the brain loses blood'))
# term.32 hippocampus seahorse
put(N, 'term.32', title('Deep in the brain: a seahorse shape') + sc(brain(cut=True), 400, 300, 1.4) + path('M360,300 Q300,300 310,360 Q320,400 360,380 Q340,350 370,340Z', '#7a6ee0') + lab(400, 520, 'hippocampus') + lab(560, 160, 'cutaway view'))
# term.37 three balls joined
put(N, 'term.37', title('Three atoms joined') + thin(230, 300, 400, 300, INK, 12) + thin(400, 300, 570, 300, INK, 12) + circ(230, 300, 60, RED) + circ(400, 300, 80, BLUE) + circ(570, 300, 60, RED) + lab(400, 450, 'a small molecule'))
# term.38 electron orbit
put(N, 'term.38', title('A tiny negative dot circles a larger one') + circ(400, 310, 70, ORG) + T(400, 330, '+', 't') + f'<ellipse cx="400" cy="310" rx="220" ry="150" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>' + circ(590, 240, 22, SKY) + T(590, 252, '-', 't') + lab(590, 190, 'tiny dot'))
