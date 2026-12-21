"""Code-drawn diagrams for Science units: structure of Earth L4, volcanoes and earthquakes L4, colours of fruit and flowers L4, inside plants L4.
python3 app/build/drawings_py/l45_h522.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK
from l45_h4 import rect, path, thin, dashed, T, title, ground, sc, pol, sine, wl, tube, sun, drop, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
U1, U2, U3, U4 = ('sci.planet-earth.structure-of-earth.L4', 'sci.planet-earth.volcanoes-and-earthquakes.L4',
                  'sci.plants.colours-of-fruit-and-flowers.L4', 'sci.plants.inside-plants.L4')
LGREY, DGREY, MAG, PUR, LGREEN, DGREEN, TAN = '#d9dbe0', '#6b6f7a', '#e0578f', '#8e5bb5', '#a8d86e', '#3f8a3a', '#e9d3a0'
def sect(cx, cy, R, d0, d1, f, stroke=False):
    x0, y0 = pol(cx, cy, R, d0); x1, y1 = pol(cx, cy, R, d1)
    return f'<path d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{R},{R} 0 0 1 {x1:.0f},{y1:.0f} Z" fill="{f}"' + (f' stroke="{INK}" stroke-width="4"' if stroke else '') + '/>'
def house(x, y, s=1, rot=0, f='#e8593b'):
    return g(rect(-14, -22, 28, 22, '#fff', 2) + poly([(-18, -22), (0, -38), (18, -22)], f) + rect(-4, -12, 8, 12, BROWN, 1), x, y, s, rot)
def earth(cx, cy, R, wedge=(10, 85), crust=BROWN, mant=ORG, oc=YEL, ic='#e8e8ee', wd=9):
    b = circ(cx, cy, R, crust) + circ(cx, cy, R - wd, mant) + circ(cx, cy, .546 * R, oc) + circ(cx, cy, .19 * R, ic)
    if wedge:
        b += sect(cx, cy, R + 8, wedge[0], wedge[1], CREAM)
        for d in wedge: x, y = pol(cx, cy, R, d); b += thin(cx, cy, x, y, INK, 4)
        x0, y0 = pol(cx, cy, R, wedge[0]); x1, y1 = pol(cx, cy, R, wedge[1])
    return b
def lab(x, y, s, x2, y2): return arrow(x, y, x2, y2) + T(x, y - 8, s, 's')
def flow_arc(cx, cy, r, d0, d1): 
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" marker-end="url(#a)"/>'
def rocks(x, y, w, h, cols):
    b = ''; hh = h / len(cols)
    for i, c in enumerate(cols): b += rect(x, y + i * hh, w, hh, c, 0)
    return b

# ---------------- Structure of Earth ----------------
put(U1, 'term.1', title('mantle') + earth(400, 330, 215) + lab(120, 400, 'thick orange layer', 280, 400) + T(120, 440, 'slow, hot rock', 's') + T(195, 205, 'crust: thin', 's').replace('195', '170'))
# borehole
put(U1, 'term.11', title('1 litre water = 1 kg') + thin(400, 160, 400, 470, INK, 8) + rect(290, 470, 220, 26, BROWN, 6) + circ(400, 150, 14, YEL) + thin(180, 160, 620, 160, INK, 8)
    + thin(180, 160, 180, 300, INK, 3) + thin(620, 160, 620, 300, INK, 3) + rect(100, 300, 160, 14, '#c9ced8', 5) + rect(540, 300, 160, 14, '#c9ced8', 5)
    + rect(150, 180, 100, 120, '#eaf6fb', 12) + rect(157, 220, 86, 74, BLUE, 8) + rect(185, 160, 30, 22, '#e8593b', 4) + T(200, 345, '1 litre', 's') + T(200, 370, 'of water', 's')
    + poly([(595, 300), (610, 240), (630, 240), (645, 300)], '#6b6f7a') + circ(620, 232, 12, '#6b6f7a') + T(620, 285, '1 kg', 's').replace('fill', 'fill') + T(620, 345, 'metal weight', 's') + T(400, 540, 'pans level: same weight', 's'))
put(U1, 'term.12', title('hollow') + rect(0, 430, 800, 170, '#c9a16a', 0) + '<path class="o" d="M200,430 A160,160 0 0 1 520,430 Z" fill="#8a5a2b"/>' + '<ellipse class="o" cx="360" cy="430" rx="160" ry="30" fill="#f5e6c8"/>'
    + '<ellipse cx="360" cy="428" rx="130" ry="20" fill="#c8a876"/>' + ''.join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y}" />' for x, y in ((0, 0),)) + circ(630, 330, 22, '#8a5a2b') + thin(610, 350, 570, 390, INK, 7)
    + ''.join(f'<path d="M{640+d},{300-d*1.2} q{18},0 {18},{22}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for d in (0, 20, 40)) + T(360, 520, 'shell: thin rim, empty inside', 's') + T(700, 270, 'knock! hollow sound', 's').replace('700', '650'))
put(U1, 'term.14', title('earthquake') + '<path class="o" d="M0,300 L360,300 L420,330 L420,600 L0,600Z" fill="#b9bcc4"/>'.replace('L420,330 L420,600', 'L360,600 L0,600').replace('M0,300 L360,300 L360,600', 'M0,300 L360,300 L360,600') + '<path class="o" d="M360,300 L420,330 L800,330 L800,600 L400,600 Z" fill="#a4a8b2"/>'
    + '<path class="o n" d="M360,300 L400,600" style="stroke:#33384c;stroke-width:9"/>' + ''.join(thin(0, 340 + 80 * k, 360 - 3 * k, 340 + 80 * k, '#8e929e', 3) for k in range(1, 3)) + ''.join(thin(400, 400 + 80 * k, 800, 400 + 80 * k, '#8e929e', 3) for k in range(0, 3))
    + house(150, 300, 1.4) + house(250, 300, 1.1) + house(560, 330, 1.4) + house(670, 330, 1.1)
    + ''.join(f'<path d="M{x-50},{y-45} l-12,10 M{x+50},{y-45} l12,10" stroke="{INK}" stroke-width="4" fill="none"/>' for x, y in ((150, 300), (560, 330)))
    + ''.join(f'<path class="o n" d="M{380-r},{480-int(r*.6)} A{r},{r} 0 0 0 {380-r},{480+int(r*.6)}" opacity=".9"/>'.replace(f'{380-r},{480-int(r*.6)} A', f'{380+r},{480-int(r*.6)} A') for r in (60, 120, 180)) + T(560, 120, 'rock slipped along the crack', 's').replace('560', '400') + T(400, 580, 'waves spread out', 's'))
def seismo(cx, cy, clock=False):
    b = rect(cx - 160, cy + 100, 320, 30, BROWN, 6) + rect(cx - 150, cy - 60, 20, 160, '#8e929e', 3) + rect(cx - 150, cy - 70, 140, 14, '#8e929e', 3)
    b += rect(cx - 70, cy - 40, 140, 140, '#fffdf5', 12) + ''.join(f'<ellipse cx="{cx}" cy="{y}" rx="70" ry="10" fill="none" stroke="#c9ced8" stroke-width="2"/>' for y in (cy - 40, cy + 100))
    b += wl([(cx - 62 + i, cy + 30 + (0 if i < 40 else (1 if i < 70 else 1.2) * (8 + 3 * (i - 40) / 4.0) * math.sin(i * 1.3) if i < 110 else 0)) for i in range(0, 125, 3)], RED, 4)
    b += thin(cx - 10, cy - 55, cx - 20, cy + 30, INK, 4) + circ(cx - 10, cy - 56, 7, '#8e929e')
    return b
def dots_row(y, xs, col=BLUE): return ''.join(circ(x, y, 13, col) for x in xs)
put(U1, 'term.19', title('solids') + rect(0, 380, 800, 220, '#d9b98a', 0) + '<path class="o" d="M110,390 L290,390 Q270,490 200,490 Q130,490 110,390Z" fill="#c9ced8"/>' + '<ellipse class="o" cx="200" cy="390" rx="90" ry="14" fill="#aab0bd"/>'
    + '<path class="o" d="M360,440 Q350,350 420,340 Q500,340 500,420 Q490,470 420,470 Q370,470 360,440Z" fill="#9aa0aa"/>' + rect(570, 340, 130, 130, '#c28a4a', 6) + ''.join(thin(580, 365 + 30 * k, 690, 365 + 30 * k, '#a06a2a', 3) for k in range(3))
    + T(200, 540, 'steel bowl', 's') + T(430, 540, 'stone', 's') + T(635, 540, 'wooden block', 's') + T(400, 250, 'each keeps its own shape', 's'))
put(U1, 'term.21', title('boundary') + ''.join(rect(160, 150 + 70 * i, 480, 70, c, 6) for i, c in enumerate(['#f7c9a9', '#e9a96a', '#c98a5a', '#f7c9a9'])) + rect(150, 214, 500, 12, '#ffe45a', 0).replace('y="214"', 'y="284"') + T(400, 420, 'layers of a cake', 's').replace('420', '460') + arrow(720, 220, 660, 284) + T(730, 205, 'bright line', 's', 'middle').replace('730', '700')
    + T(400, 560, 'where two layers meet', 's'))
put(U1, 'term.24', title('granite') + ground(430, '#7ab648') + '<path class="o" d="M120,440 Q100,330 200,290 Q320,250 400,310 Q440,380 420,440Z" fill="#d9a8a8"/>'
    + ''.join(dot(x, y, r, c) for x, y, r, c in ((180, 350, 8, '#33384c'), (250, 320, 9, '#fff'), (300, 380, 7, '#33384c'), (340, 340, 10, '#c97d7d'), (210, 405, 9, '#fff'), (380, 400, 8, '#33384c'), (280, 430, 6, '#fff'), (160, 420, 6, '#c97d7d')))
    + circ(600, 230, 120, '#d9a8a8') + ''.join(circ(x, y, r, c) for x, y, r, c in ((540, 200, 24, '#fff'), (600, 160, 22, '#33384c'), (650, 220, 26, '#c97d7d'), (580, 270, 25, '#fff'), (640, 290, 18, '#33384c'), (530, 270, 16, '#c97d7d'))) + arrow(420, 330, 485, 280) + T(600, 390, 'big grains', 's') + T(220, 520, 'boulder', 's'))
def crystal(x, y, h, f, w=34):
    return poly([(x - w / 2, y), (x - w / 2 + 5, y - h * .7), (x, y - h), (x + w / 2 - 5, y - h * .7), (x + w / 2, y)], f) + thin(x, y - h, x - 4, y, 'rgba(255,255,255,.7)', 3)
def tag(x, y, s): return rect(x - 42, y, 84, 28, '#fff', 4) + T(x, y + 21, s, 's').replace('class="s"', 'class="s" style="font-size:16px"')
put(U1, 'term.26', title('minerals') + rect(0, 400, 800, 200, '#d9b98a', 0) + crystal(110, 400, 130, '#4cae6a') + crystal(220, 400, 110, '#f4f4f4') + crystal(330, 400, 120, '#f08aa8')
    + tag(110, 430, 'green') + tag(220, 430, 'white') + tag(330, 430, 'pink')
    + '<path class="o" d="M470,400 Q460,300 560,280 Q680,270 700,340 Q710,400 690,400Z" fill="#9aa0aa"/>' + ''.join(crystal(x, y, h, c, 20) for x, y, h, c in ((520, 330, 40, '#4cae6a'), (580, 310, 45, '#f4f4f4'), (640, 320, 38, '#f08aa8'), (600, 380, 35, '#4cae6a'), (545, 385, 30, '#f4f4f4'))) + T(580, 450, 'rock = grains of minerals', 's'))
put(U1, 'term.27', title('olivine') + rect(0, 420, 800, 180, '#d9b98a', 0) + '<path class="o" d="M120,430 Q90,300 230,260 Q380,240 440,340 Q470,430 400,440Z" fill="#6b5b4a"/>'
    + ''.join(circ(x, y, r, '#8fc93a') for x, y, r in ((190, 330, 14), (260, 300, 12), (320, 360, 15), (230, 390, 11), (380, 330, 10), (300, 280, 9))) + crystal(600, 480, 110, '#8fc93a', 60) + T(600, 520, 'olivine crystal', 's').replace('520', '555') + T(280, 480, 'mantle rock with olivine grains', 's'))
put(U1, 'term.29', title('kimberlite') + '<path class="o" d="M-10,300 Q200,180 400,250 Q600,170 810,300 L810,610 L-10,610Z" fill="#a4a8b2"/>' + '<path class="o" d="M-10,300 Q200,180 400,250 Q600,170 810,300 L810,320 Q600,200 400,275 Q200,210 -10,325Z" fill="#7ab648"/>'.replace('810,320', '810,330')
    + '<path class="o" d="M370,260 L430,260 L412,580 L388,580Z" fill="#4b4e58"/>'.replace('412,580 L388,580', '425,590 L375,590') + ''.join(dot(x, y, 5, '#bff4ff') for x, y in ((395, 330), (410, 400), (398, 460), (405, 520), (392, 560))) + T(400, 600, '', 's').replace('600', '600') + arrow(560, 380, 430, 420) + T(610, 365, 'rock with diamonds', 's') + T(610, 395, 'from deep below', 's'))
put(U1, 'term.30', title('pressure') + rocks(0, 130, 800, 470, ['#b9bcc4', '#a89f8e', '#8e929e', '#767a86']) + circ(400, 470, 38, '#e8e8ee')
    + ''.join(arrow(*pol(400, 470, 120, a), *pol(400, 470, 52, a)) for a in range(0, 360, 45)) + T(400, 110, 'the weight of all the rock above', 's') + ''.join(arrow(300 + 100 * k, 125, 300 + 100 * k, 190) for k in range(2)))
def nail(x, y, rot=0, s=1): return g(thin(0, 0, 0, 50, '#6b6f7a', 6) + rect(-9, -4, 18, 7, '#6b6f7a', 2), x, y, s, rot)
put(U1, 'term.34', title('nickel') + rect(0, 400, 800, 200, '#d9b98a', 0) + '<ellipse class="o" cx="250" cy="400" rx="110" ry="34" fill="#dfe3ec"/>' + '<ellipse cx="250" cy="396" rx="85" ry="22" fill="none" stroke="#fff" stroke-width="5"/>' + thin(180, 392, 205, 384, '#fff', 6)
    + '<path class="o" d="M500,420 Q480,350 540,340 Q620,330 640,390 Q650,430 600,435 Q540,445 500,420Z" fill="#9ca1ae"/>' + T(250, 480, 'nickel', 's') + T(570, 480, 'iron lump', 's') + T(400, 230, 'a shiny metal that looks like iron', 's'))
put(U1, 'term.35', title('meteorite') + '<path d="M80,80 Q300,200 470,380" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round"/>' + ground(420, '#7ab648') + '<path class="o" d="M380,420 Q480,470 600,420Z" fill="#6b5b4a"/>'
    + '<path class="o" d="M450,440 Q430,400 480,395 Q530,390 540,425 Q540,450 480,452Z" fill="#4b4e58"/>' + ''.join(thin(x, 425, x + 6, 405, '#a98b3a', 4) for x in (350, 365, 620, 635, 650)) + T(250, 540, 'scorched grass', 's') + T(520, 540, 'a rock from space', 's').replace('520', '520') + T(200, 150, 'its path through the sky', 's', 'start'))
put(U1, 'term.36', title('atom') + circ(310, 320, 170, '#fff') + circ(310, 320, 5, RED) + ''.join(dot(310 + 120 * math.cos(a), 320 + 120 * math.sin(a), 4, '#8fb7d6') for a in [k * .55 for k in range(12)]) + ''.join(dot(310 + 70 * math.cos(a), 320 + 70 * math.sin(a), 3, '#8fb7d6') for a in [k * .9 for k in range(7)])
    + thin(430, 440, 520, 530, INK, 18) + nail(620, 380, 0, 1.2) + T(620, 470, 'iron nail', 's').replace('620', '660').replace('470', '500') + T(310, 540, 'a nucleus (tiny) in a cloud', 's') + T(310, 105, 'magnified a lot', 's'))
put(U1, 'term.37', title('uranium') + rect(0, 130, 800, 470, '#a4a8b2', 0) + '<path class="o" d="M330,450 Q300,390 360,370 Q430,350 470,400 Q490,450 430,470 Q370,480 330,450Z" fill="#4b4e58"/>'
    + ''.join(f'<path class="o n" d="M{x},350 q-20,-35 0,-70 q20,-35 0,-70" style="stroke:#e8593b;stroke-width:5" opacity="{o}"/>' for x, o in ((360, 1), (400, .8), (440, .6))) + T(400, 530, 'heavy grey-black metal', 's') + T(400, 560, 'heat made inside the rock', 's'))
put(U1, 'term.39', title('compass') + circ(400, 320, 200, '#f4f4f4') + circ(400, 320, 170, '#e9f3fa') + T(400, 185, 'N', 't') + T(400, 490, 'S', 't') + T(245, 330, 'W', 't') + T(555, 330, 'E', 't')
    + poly([(380, 320), (400, 190), (420, 320)], '#e8593b') + poly([(380, 320), (400, 450), (420, 320)], '#ffffff') + circ(400, 320, 9, INK))
# ---- structure of Earth, clean versions ----
def wedge_edges(cx, cy, R, d0, d1): return thin(cx, cy, *pol(cx, cy, R, d0), INK, 4) + thin(cx, cy, *pol(cx, cy, R, d1), INK, 4)
put(U1, 'term.0', title('crust') + circ(400, 330, 210, BROWN) + circ(400, 330, 201, LGREY) + sect(400, 330, 218, 15, 80, CREAM) + wedge_edges(400, 330, 210, 15, 80)
    + house(*pol(400, 330, 212, -35), 1.4, -35) + T(115, 285, 'very thin skin', 's') + arrow(115, 296, 190, 320) + T(120, 430, 'thinner than', 's') + T(120, 458, 'an egg shell,', 's') + T(120, 486, 'for its size', 's'))
put(U1, 'term.2', title('core') + earth(400, 330, 215) + '<path class="o n" d="M335,405 A90,90 0 0 1 335,255" style="stroke:#d4321f;stroke-width:5"/>'.replace('335,405 A90,90 0 0 1 335,255', '318,420 Q290,330 318,240') + T(150, 300, 'core: yellow ring', 's') + T(150, 328, '+ grey ball', 's') + arrow(200, 345, 300, 345))
def core_view(t, extra, note):
    return title(t) + circ(400, 330, 225, ORG) + circ(400, 330, 170, '#f1e19a') + circ(400, 330, 62, '#e8e8ee') + extra + T(400, 585, note, 's')
put(U1, 'term.3', core_view('outer core', ''.join(flow_arc(400, 330, 116, a, a + 55) for a in (0, 120, 240)), 'liquid metal, always moving') + T(400, 337, 'ball', 's') + T(110, 120, 'mantle', 's') + arrow(150, 130, 215, 190))
put(U1, 'term.4', core_view('inner core', ''.join(arrow(*pol(400, 330, 148, a), *pol(400, 330, 80, a)) for a in range(0, 360, 45)), 'a solid ball, squeezed by all that weight') + T(400, 337, 'solid', 's'))
put(U1, 'term.6', title('Kolar mine') + rocks(0, 120, 800, 480, ['#b9bcc4', '#a89f8e', '#8e929e', '#b66a5a', '#a8453a']) + rect(-10, 98, 820, 24, GREEN, 0) + rect(180, 120, 40, 380, '#33384c', 0) + rect(180, 440, 460, 60, '#33384c', 0)
    + thin(200, 70, 200, 400, INK, 3) + rect(184, 400, 32, 40, '#c9ced8', 3) + rect(168, 70, 64, 30, '#c9ced8', 3) + thin(520, 500, 520, 478, INK, 3) + circ(520, 470, 10, '#ffd84a')
    + ''.join(thin(520 + math.cos(a) * 15, 470 + math.sin(a) * 15, 520 + math.cos(a) * 25, 470 + math.sin(a) * 25, '#f2a516', 3) for a in [k * math.pi / 4 for k in range(8)])
    + T(520, 190, 'rock gets hotter', 's') + T(520, 218, 'the deeper you go', 's') + arrow(520, 235, 520, 400) + T(250, 395, 'lift cage', 's', 'start').replace('250', '240') + T(400, 575, 'deep tunnel, over 2 km down', 's').replace('575', '580'))
put(U1, 'term.7', title('temperature') + rect(-10, 200, 820, 410, '#a4a8b2', 0) + rect(-10, 322, 460, 24, '#33384c', 0) + rect(120, 318, 340, 32, '#f4f4f4', 14) + rect(135, 328, 290, 12, RED, 6) + circ(470, 334, 26, RED)
    + ''.join(f'<path class="o n" d="M{x},300 q-16,-24 0,-48 q16,-24 0,-48" style="stroke:#e8593b;stroke-width:4"/>' for x in (200, 290, 380)) + T(290, 396, 'liquid stands high: hot rock', 's') + T(400, 520, 'thermometer pushed into a drilled hole', 's'))
put(U1, 'term.8', title('heat leaking out') + '<path class="o" d="M-10,330 Q200,220 400,300 Q600,240 810,320 L810,610 L-10,610Z" fill="#a4a8b2"/><path class="o" d="M-10,500 Q300,450 810,500 L810,610 L-10,610Z" fill="#f28c28"/>'
    + '<path class="o" d="M-10,330 Q200,220 400,300 Q600,240 810,320 L810,350 Q600,280 400,335 Q200,260 -10,365Z" fill="#7ab648"/>'
    + ''.join(f'<path class="o n" d="M{x},490 q-16,-26 0,-52 q16,-26 0,-52 q-16,-26 0,-52" marker-end="url(#a)" style="stroke:#d4321f" opacity="{o}"/>' for x, o in ((150, 1), (330, .8), (520, .6), (680, .4)))
    + T(400, 570, 'hot rock deep down', 's') + T(400, 150, 'only a little heat reaches the grass', 's'))
def jar_on(x, y, f, name):
    return rect(x - 55, y - 130, 110, 130, '#eaf6fb', 8) + rect(x - 49, y - 100, 98, 94, f, 6) + rect(x - 40, y - 150, 80, 20, BROWN, 4) + T(x, y + 36, name, 's')
put(U1, 'term.10', title('same jar, different weight') + thin(400, 150, 400, 500, INK, 8) + rect(310, 500, 180, 24, BROWN, 6) + circ(400, 150, 12, YEL) + thin(200, 235, 600, 120, INK, 8)
    + thin(200, 235, 130, 410, INK, 3) + thin(200, 235, 270, 410, INK, 3) + thin(600, 120, 530, 290, INK, 3) + thin(600, 120, 670, 290, INK, 3)
    + rect(110, 410, 180, 12, '#c9ced8', 4) + jar_on(200, 410, '#e6c97a', 'sand') + rect(510, 290, 180, 12, '#c9ced8', 4) + jar_on(600, 290, '#ffffff', 'cotton wool'))
put(U1, 'term.15', f'<clipPath id="ce"><circle cx="400" cy="350" r="205"/></clipPath>' + title('seismic waves') + circ(400, 350, 205, BROWN) + circ(400, 350, 196, ORG) + circ(400, 350, 112, YEL) + circ(400, 350, 40, '#e8e8ee')
    + '<g clip-path="url(#ce)">' + ''.join(f'<circle cx="400" cy="178" r="{r}" fill="none" stroke="{RED}" stroke-width="4" opacity="{o}"/>' for r, o in ((30, 1), (65, .8), (100, .6), (135, .45), (170, .3))) + '</g>' + dot(400, 178, 11, RED)
    + T(400, 590, 'a quake starts near the surface, in the crust', 's'))
put(U1, 'term.16', title('seismograph') + seismo(400, 270) + T(400, 560, 'the paper turns, the pen draws', 's') + T(150, 250, 'quiet: flat line', 's') + T(650, 250, 'quake: tall zigzags', 's'))
put(U1, 'term.17', title('P wave') + T(70, 190, 'at rest', 's', 'start') + dots_row(225, [60 + 90 * i for i in range(9)], GREY) + T(70, 290, 'while the wave passes', 's', 'start')
    + dots_row(330, [60, 130, 215, 285, 345, 385, 425, 465, 525, 595, 680, 750], BLUE) + '<rect x="330" y="296" width="170" height="68" rx="30" fill="none" stroke="#e8593b" stroke-width="4" stroke-dasharray="8 6"/>'
    + T(415, 400, 'squeezed together', 's') + arrow(120, 470, 640, 470) + T(380, 515, 'the wave travels this way', 's') + T(380, 550, 'dots push and pull along the same line', 's'))
put(U1, 'term.18', title('S wave') + wl([(40 + i, 320 - (70 * math.sin(math.pi * (i - 260) / 200.0) if 260 <= i <= 460 else 0)) for i in range(0, 721, 4)], PUR, 9)
    + arrow(200, 150, 600, 150) + T(400, 125, 'the wiggle travels this way', 's') + circ(400, 250, 12, PUR) + arrow(400, 230, 400, 190) + arrow(400, 270, 400, 310) + T(620, 280, 'rope pieces', 's') + T(620, 308, 'move up and down', 's') + T(400, 500, 'sideways to the way the wave goes', 's'))
put(U1, 'term.20', title('liquid') + rect(540, 270, 130, 260, '#eaf6fb', 24) + rect(548, 340, 114, 182, BLUE, 18) + wl([(548 + i, 340 + 4 * math.sin(i / 7.0)) for i in range(0, 115, 4)], '#2e7fb8', 4)
    + g('<path class="o" d="M-70,-90 L70,-90 L90,60 Q90,90 60,90 L-60,90 Q-90,90 -90,60 Z" fill="#eaf6fb"/><path d="M-62,-30 L62,-30 L80,58 Q80,78 58,78 L-58,78 Q-80,78 -80,58 Z" fill="#4aa3df"/>', 210, 250, 1.2, -35)
    + '<path d="M290,200 Q420,170 520,270 Q545,300 585,335" fill="none" stroke="#4aa3df" stroke-width="16" stroke-linecap="round"/>' + T(605, 580, 'takes the shape of the glass', 's') + T(210, 440, 'jug', 's'))
put(U1, 'term.22', title('continental crust') + rect(-10, 350, 820, 260, ORG, 0) + '<path class="o" d="M-10,350 L-10,250 Q80,170 170,240 Q260,130 350,230 Q440,160 530,240 Q620,140 710,230 L810,210 L810,350Z" fill="#9ca1ae"/>'
    + thin(60, 250, 60, 350, INK, 4) + T(95, 305, '35 km', 's', 'start') + T(400, 310, 'thick grey crust', 's') + T(400, 470, 'mantle', 's'))
put(U1, 'term.23', title('oceanic crust') + rect(-10, 130, 820, 200, BLUE, 0) + rect(-10, 330, 820, 36, '#4a4f60', 0) + rect(-10, 366, 820, 244, ORG, 0) + wl(sine(0, 140, 800, 6, 60), '#fff', 4) + T(400, 230, 'ocean water', 's')
    + T(650, 480, 'mantle', 's') + thin(60, 330, 60, 366, INK, 4) + T(95, 392, '7 km: about a third as thick', 's', 'start').replace('95', '40').replace('start', 'start') + T(400, 100, 'thin dark crust under the sea', 's'))
put(U1, 'term.25', title('basalt') + ground(430, '#7ab648') + '<path class="o" d="M90,440 Q80,330 200,300 Q330,280 350,440Z" fill="#4b4e58"/>' + '<path class="o" d="M470,430 L520,300 L600,300 L660,430Z" fill="#8a6a4a"/>'
    + '<path class="o" d="M545,305 Q530,370 590,400 Q640,420 700,440 L430,440 Q490,420 560,380Z" fill="#22252d"/>'.replace('Q490,420 560,380', 'Q500,410 520,380') + thin(548, 308, 535, 365, '#f28c28', 6) + T(220, 500, 'dark, smooth, fine grains', 's') + T(560, 500, 'cooled lava', 's') + T(560, 270, 'lava flow', 's'))
put(U1, 'term.31', title('convection') + rect(90, 110, 620, 400, ORG, 30) + thin(260, 440, 260, 200, '#d4321f', 9) + thin(260, 200, 400, 200, '#d4321f', 9) + arrow(400, 200, 410, 200) + thin(400, 200, 540, 200, '#2e7fb8', 9) + thin(540, 200, 540, 440, '#2e7fb8', 9) + thin(540, 440, 400, 440, '#2e7fb8', 9) + thin(400, 440, 260, 440, '#2e7fb8', 9)
    + arrow(260, 330, 260, 280) + arrow(540, 300, 540, 350) + arrow(400, 200, 450, 200) + arrow(400, 440, 350, 440) + T(150, 330, 'hot: rises', 's') + T(650, 330, 'cool: sinks', 's') + T(400, 560, 'a slow loop in the mantle', 's'))
def bulb(x, y, on=True):
    return circ(x, y, 42, '#ffe45a' if on else '#eee') + rect(x - 20, y + 36, 40, 24, '#8f939e', 4) + thin(x - 14, y - 12, x + 14, y + 18, INK, 4) + thin(x + 14, y - 12, x - 14, y + 18, INK, 4) + ''.join(thin(x + math.cos(a) * 54, y + math.sin(a) * 54, x + math.cos(a) * 72, y + math.sin(a) * 72, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)] if on)
def mask(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{CREAM}"/>'
def cell_batt(x, y): return rect(x - 55, y - 30, 110, 60, '#c9ced8', 8) + rect(x + 55, y - 12, 14, 24, '#8f939e', 3) + T(x - 25, y + 10, '–', 't') + T(x + 25, y + 10, '+', 't')
put(U1, 'term.42', title('microbes') + rect(40, 400, 300, 24, '#cfe9f5', 4) + '<ellipse class="o" cx="190" cy="396" rx="60" ry="22" fill="#9ed3f0"/>' + circ(560, 270, 170, '#eaf6fb')
    + ''.join(circ(x, y, 18, c) for x, y, c in ((490, 210, '#a8d86e'), (600, 190, '#f4a6b8'), (640, 280, '#a8d86e'), (520, 330, '#f4a6b8'))) + ''.join(el(x, y, 34, 12, c, r) + thin(x - 34, y, x - 52, y + 6, INK, 3) for x, y, c, r in ((560, 260, '#f6c744', 20), (470, 290, '#8fc9e8', -30), (620, 340, '#8fc9e8', 40)))
    + arrow(240, 380, 410, 300) + T(190, 460, 'a drop of water', 's') + T(560, 480, 'magnified: many tiny living cells', 's').replace('560', '540') + T(400, 100, 'too small to see with eyes alone', 's'))
put(U1, 'term.5', title('borehole') + rocks(0, 170, 800, 410, ['#b9bcc4', '#a4a8b2', '#8e929e', '#767a86']) + rect(-10, 160, 820, 14, GREEN, 0) + rect(392, 170, 16, 400, '#2a2f45', 0)
    + thin(335, 160, 380, 95, INK, 5) + thin(465, 160, 420, 95, INK, 5) + rect(372, 88, 56, 10, ORG, 3) + thin(345, 130, 455, 130, INK, 3) + thin(335, 160, 455, 130, INK, 3) + thin(465, 160, 345, 130, INK, 3)
    + arrow(540, 190, 540, 550) + arrow(540, 550, 540, 190) + T(640, 360, 'far deeper', 's') + T(640, 388, 'than the rig is tall', 's') + T(240, 120, 'drilling rig', 's'))
put(U1, 'term.40', title('electric current') + rect(180, 200, 440, 280, 'none', 20) + mask(120, 300, 120, 60) + cell_batt(180, 330) + mask(430, 170, 140, 60) + bulb(500, 200)
    + arrow(280, 480, 340, 480) + arrow(620, 300, 620, 360) + arrow(330, 200, 390, 200) + T(400, 565, 'current goes round the loop', 's'))
def bacterium(x, y, rot=0, s=1, magnets=False):
    b = '<rect class="o" x="-90" y="-30" width="180" height="60" rx="30" fill="#a8d86e"/>' + thin(-70, -8, -70, 8, '#3f8a3a', 3)
    if magnets: b += ''.join(f'<rect class="o" x="{-62 + 20 * i}" y="-6" width="14" height="12" rx="2" fill="#4b4e58" style="stroke-width:2.5"/>' for i in range(7))
    return g(b + thin(90, 0, 125, -14, INK, 3), x, y, s, rot)
put(U1, 'term.43', title('bacterium') + bacterium(400, 300, 0, 2, True) + T(400, 440, 'a chain of tiny magnets inside', 's') + arrow(100, 520, 700, 520) + T(400, 560, 'it lines up with the magnetic field', 's').replace('560', '560') + T(400, 105, 'one living cell', 's'))
def land(x0, x1, y, f): return f'<path class="o" d="M{x0},{y} L{x1},{y} L{x1},600 L{x0},600Z" fill="{f}"/>'
put(U1, 'term.51', title('collision') + rect(-10, 380, 820, 230, ORG, 0) + '<path class="o" d="M-10,300 L330,300 L330,420 L-10,420Z" fill="#9ca1ae"/><path class="o" d="M810,300 L470,300 L470,420 L810,420Z" fill="#9ca1ae"/>'
    + '<path class="o" d="M330,300 Q350,200 380,170 L400,100 L420,170 Q450,200 470,300 L470,420 L330,420Z" fill="#9ca1ae"/>'.replace('L400,100 L420,170', 'L395,110 L420,170') + poly([(380, 170), (395, 110), (410, 160), (420, 170), (400, 190)], '#fff')
    + arrow(100, 250, 260, 250) + arrow(700, 250, 540, 250) + T(150, 340, 'land', 's') + T(650, 340, 'land', 's') + T(400, 520, 'mantle', 's') + T(400, 580, 'two lands push; rock folds up into mountains', 's'))
put(U1, 'term.53', title('magnetism') + rect(150, 100, 500, 440, '#c9ced8', 14) + rect(630, 280, 30, 70, '#8f939e', 6) + circ(400, 320, 80, '#e8593b') + rect(395, 225, 10, 22, GREEN, 3) + leaf(430, 235, 24, 12, -20)
    + ''.join(thin(300, y, 330, y, INK, 4) for y in (300, 330, 360)) + T(400, 500, 'a magnet sticks to steel', 's') + T(400, 590, 'pull acts without touching', 's').replace('590', '575'))
put(U1, 'term.54', title('gravity') + ground(500, '#7ab648') + circ(400, 270, 44, '#9aa0aa') + arrow(400, 330, 400, 410) + arrow(560, 495, 560, 415) + circ(680, 150, 50, '#e9e4c8') + '<path d="M560,60 Q640,40 720,70" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="6 6"/>'
    + T(250, 400, 'Earth pulls the stone', 's') + T(560, 450, 'the stone pulls Earth just as hard', 's') + T(680, 230, 'Moon', 's'))
def pencil(x, y, rot=0, s=1): return g(rect(-60, -7, 100, 14, '#f6c744', 2) + poly([(40, -7), (62, 0), (40, 7)], '#f1d4a8') + rect(-70, -7, 12, 14, '#f4a6b8', 2), x, y, rot=rot, s=s)
def ruler(x, y, rot=0): return g(rect(-120, -18, 240, 36, '#fbe08a', 3) + ''.join(thin(-110 + 20 * k, -18, -110 + 20 * k, -6 if k % 2 else -12, INK, 2) for k in range(12)), x, y, 1, rot)
put(U1, 'flow.a1', title('Things to gather') + ''.join(circ(110 + 62 * (i % 4), 140 + 62 * (i // 4), 26, '#e0b34a') + dot(110 + 62 * (i % 4), 140 + 62 * (i // 4), 9, '#c99a2e') for i in range(8)) + T(205, 290, '8 coins or carrom men', 's')
    + ruler(560, 150, -8) + ruler(560, 220, 5) + T(560, 275, '2 rulers (or 2 pencils)', 's') + wl([(60 + i, 380 + 22 * math.sin(i / 25.0)) for i in range(0, 321, 4)], '#c2543a', 12) + T(220, 435, 'skipping rope or long cloth strip', 's')
    + rect(430, 350, 110, 110, '#c28a4a', 6) + thin(445, 460, 445, 530, '#8a5a2b', 10) + thin(525, 460, 525, 530, '#8a5a2b', 10) + T(485, 560, 'chair or table leg', 's')
    + rect(590, 360, 150, 190, '#fff', 4) + ''.join(thin(605, 395 + 25 * k, 725, 395 + 25 * k, '#b9c9d9', 2) for k in range(6)) + pencil(660, 500, -20) + T(665, 580, 'paper and pencil', 's'))
put(U1, 'term.56', title('evidence') + rect(40, 150, 720, 260, '#fffdf5', 8) + wl([(60 + i, 280 + (0 if i < 60 else 55 * math.sin(i * .6) * (1 if i < 140 else math.exp(-(i - 140) / 60.0)) if i < 380 else 0)) for i in range(0, 700, 3)], RED, 4)
    + circ(610, 300, 70, 'none').replace('fill="none"', 'fill="#ffffffaa"') + T(610, 320, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"') + thin(660, 350, 710, 400, INK, 12)
    + T(150, 190, 'first waves arrive', 's') + T(400, 450, 'waves that should arrive later:', 's') + T(400, 480, 'S waves are missing here', 's') + T(400, 540, 'a clue about what lies inside Earth', 's'))

# ---------------- Volcanoes and earthquakes ----------------
out[f'{U2}__term.0'] = out[f'{U1}__term.0']
put(U2, 'term.1', title('mantle') + earth(400, 330, 215) + ''.join(flow_arc(400, 330, 160, a, a + 50) for a in (110, 230, 340)) + T(110, 470, 'mantle: thick,', 's') + T(110, 498, 'slowly turning', 's') + T(130, 200, 'thin crust', 's') + T(400, 585, 'small yellow core in the middle', 's'))
put(U2, 'term.2', title('inside the core') + circ(400, 330, 225, ORG) + circ(400, 330, 170, '#f1e19a') + circ(400, 330, 62, '#e8e8ee') + T(400, 337, 'inner', 's') + T(110, 120, 'outer core', 's') + arrow(190, 130, 300, 230) + T(690, 120, 'mantle', 's') + arrow(650, 130, 570, 190) + T(110, 560, 'inner core', 's') + arrow(190, 545, 365, 365))
def blocks(cx, y, gap, lf='#a89f8e', rf='#8e929e'): return rect(cx - gap - 90, y, 90, 56, lf, 4) + rect(cx + gap, y, 90, 56, rf, 4)
put(U2, 'term.4', title('plate edge') + rect(40, 90, 345, 150, '#a89f8e', 6) + rect(415, 90, 345, 150, '#8e929e', 6) + thin(400, 70, 400, 260, RED, 4) + T(400, 285, 'plate edge', 's') + T(210, 175, 'plate', 's') + T(590, 175, 'plate', 's')
    + blocks(140, 380, 14) + arrow(88, 360, 40, 360) + arrow(192, 360, 240, 360) + blocks(400, 380, 14) + arrow(330, 360, 378, 360) + arrow(470, 360, 422, 360)
    + blocks(660, 380, 14) + arrow(600, 372, 600, 330) + arrow(720, 330, 720, 372) + T(140, 480, 'pull apart', 's') + T(400, 480, 'push together', 's') + T(660, 480, 'slide past', 's') + T(400, 540, 'seen from above', 's'))
put(U2, 'term.5', title('fault') + ''.join(f'<polygon class="o" points="40,{y} 390,{y} 390,{y+60} 40,{y+60}" fill="{c}"/>' for y, c in ((180, '#e9a96a'), (240, '#8fc9e8'), (300, '#a8d86e'), (360, '#f4a6b8'))) + ''.join(f'<polygon class="o" points="390,{y} 760,{y} 760,{y+60} 390,{y+60}" fill="{c}"/>' for y, c in ((130, '#e9a96a'), (190, '#8fc9e8'), (250, '#a8d86e'), (310, '#f4a6b8')))
    + rect(40, 420, 720, 100, '#8e929e', 0) + thin(390, 110, 390, 520, RED, 7) + arrow(450, 330, 450, 290) + arrow(330, 300, 330, 340) + T(400, 580, 'rock slipped along the crack', 's') + T(560, 100, 'this side moved up', 's') + T(220, 160, 'this side moved down', 's'))
def ground_section(y=300): return '<path class="o" d="M-10,300 L810,300 L810,610 L-10,610Z" fill="#a4a8b2"/>' + rect(-10, 290, 820, 14, GREEN, 0)
def rings_from(x, y, rs, col=RED):
    return '<clipPath id="gc"><rect x="0" y="300" width="800" height="300"/></clipPath><g clip-path="url(#gc)">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="4" opacity="{1 - i * .18:.2f}"/>' for i, r in enumerate(rs)) + '</g>'
put(U2, 'term.6', title('earthquake') + ground_section() + ''.join(house(x, 290, s) for x, s in ((150, 1.8), (300, 1.4), (480, 1.8), (640, 1.4)))
    + ''.join(f'<path d="M{x-48},{290-40*s*.6} l-12,8 M{x+48},{290-40*s*.6} l12,8" stroke="{INK}" stroke-width="4" fill="none"/>' for x, s in ((150, 1.8), (480, 1.8)))
    + wl([(i, 400 + 18 * math.sin(i / 14.0)) for i in range(0, 801, 6)], RED, 5) + T(400, 500, 'a wave runs through the ground', 's') + T(400, 560, 'walls crack, buildings shake', 's'))
put(U2, 'term.7', title('focus') + ground_section() + '<polygon points="300,450 520,420 520,450 300,480" fill="#8e929e" stroke="#1f2440" stroke-width="3"/>' + thin(300, 465, 520, 435, '#33384c', 8) + rings_from(410, 450, (30, 65, 100, 135, 170)) + '<polygon points="410,425 418,445 440,445 423,458 429,478 410,466 391,478 397,458 380,445 402,445" fill="#e8593b" class="o"/>'
    + T(410, 530, 'focus: where the rock slips', 's') + T(120, 380, 'fault', 's') + arrow(150, 390, 290, 450))
put(U2, 'term.8', title('focus and epicentre') + ground_section() + thin(410, 300, 410, 430, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="8 7"') + rings_from(410, 450, (30, 65, 100, 135, 170)) + '<polygon points="410,425 418,445 440,445 423,458 429,478 410,466 391,478 397,458 380,445 402,445" fill="#e8593b" class="o"/>'
    + dot(410, 296, 11, '#ffd84a') + circ(410, 296, 11, '#ffd84a') + T(560, 270, 'epicentre: on the surface', 's') + arrow(560, 280, 428, 292) + T(560, 480, 'focus: deep on the fault', 's') + arrow(560, 490, 440, 462) + T(400, 575, 'epicentre is straight above the focus', 's'))
put(U2, 'term.10', title('seismograph') + seismo(380, 270) + circ(670, 220, 55, '#fff') + thin(670, 220, 670, 185, INK, 4) + thin(670, 220, 695, 232, INK, 4) + T(670, 310, 'clock', 's') + T(380, 560, 'pen draws; clock marks the time', 's'))
put(U2, 'term.11', title('magnitude') + rect(40, 120, 720, 360, '#fffdf5', 8) + ''.join(thin(40, y, 760, y, '#e3e6ee', 2) for y in range(160, 480, 40))
    + ''.join(T(x, 150 if False else 505, str(m), 't') for x, m in ((140, 5), (380, 6), (620, 7)))
    + '<clipPath id="mg"><rect x="40" y="120" width="720" height="360"/></clipPath><g clip-path="url(#mg)">' + ''.join(wl([(x0 + i, 420 - a * math.sin(i * .5) * math.sin(math.pi * i / 160.0)) for i in range(0, 161, 3)], c, 4) for x0, a, c in ((60, 14, BLUE), (300, 140, GREEN), (540, 1400, RED))) + '</g>'
    + arrow(210, 400, 290, 400) + T(250, 385, '10x', 's') + arrow(450, 330, 530, 330) + T(490, 315, '10x', 's') + T(620, 160, 'runs off the top', 's').replace('620', '610') + T(400, 560, 'each step up is a trace ten times taller', 's'))
def cone(cx, base, top, wbase, f='#6b5b4a'): return f'<path class="o" d="M{cx-wbase},{base} L{cx-40},{top} L{cx+40},{top} L{cx+wbase},{base}Z" fill="{f}"/>'
put(U2, 'term.12', title('magma') + rect(-10, 300, 820, 310, '#a4a8b2', 0) + cone(400, 300, 150, 260) + '<path class="o" d="M-10,300 L140,300" fill="none"/>'
    + '<path class="o" d="M390,150 L410,150 L420,470 L380,470Z" fill="#d4321f"/>'.replace('420,470 L380,470', '415,480 L385,480') + '<ellipse class="o" cx="400" cy="520" rx="200" ry="60" fill="#e8593b"/>' + '<ellipse cx="400" cy="515" rx="140" ry="35" fill="#f6a23a"/>'
    + circ(385, 118, 24, '#9aa0aa') + circ(425, 98, 28, '#bfc3cc') + circ(462, 120, 22, '#9aa0aa')
    + T(690, 460, 'magma: melted rock', 's') + arrow(650, 470, 590, 505) + T(250, 300, 'narrow pipe', 's') + T(580, 190, 'ash and gas', 's').replace('580', '600') + T(400, 590, 'hot rock melts deep down and rises', 's'))
put(U2, 'term.14', title('Barren Island') + rect(-10, 330, 820, 290, '#4aa3df', 0) + ''.join(wl(sine(0, 360 + 50 * k, 800, 5, 70, k), '#fff', 3) for k in range(4)) + '<path class="o" d="M130,340 Q230,330 290,250 L340,170 L440,170 L500,250 Q560,330 680,340Z" fill="#5a6150"/>'
    + '<path d="M345,172 L435,172 L420,160 L360,160Z" fill="#f28c28" class="o"/>' + circ(395, 142, 22, '#9aa0aa') + circ(425, 115, 25, '#bfc3cc') + circ(458, 92, 22, '#9aa0aa')
    + '<path class="o" d="M690,430 L750,430 L740,450 L700,450Z" fill="#e8593b"/>' + thin(720, 430, 720, 400, INK, 3) + T(715, 480, 'boat', 's') + T(220, 520, 'a volcano island, India', 's').replace('220', '300') + T(300, 560, 'Andaman Sea', 's'))
put(U2, 'term.16', title('hot spot') + rect(-10, 380, 820, 230, '#8e929e', 0) + circ(200, 555, 55, '#e8593b') + circ(200, 555, 32, '#f6a23a')
    + rect(-10, 300, 820, 90, '#a89f8e', 0) + ''.join(f'<path class="o" d="M{x-50},300 Q{x},{300-h} {x+50},300Z" fill="{c}"/>' for x, h, c in ((330, 60, '#7ab648'), (460, 45, '#7ab648'), (580, 30, '#7ab648')))
    + '<path class="o" d="M150,300 L200,200 L250,300Z" fill="#6b5b4a"/>' + circ(200, 175, 20, '#9aa0aa').replace('class="o"', 'class="o" opacity=".7"') + circ(230, 140, 26, '#bfc3cc').replace('class="o"', 'class="o" opacity=".6"')
    + arrow(560, 440, 700, 440) + T(630, 425, 'plate moves', 's') + T(200, 470, 'fixed hot patch', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#33384c"') + T(520, 230, 'older: green, quiet', 's') + T(200, 100, 'newest: smoking', 's'))
put(U2, 'story.3', title('sensor on the sea floor') + rect(-10, 190, 820, 420, BLUE, 0) + wl(sine(0, 220, 800, 7, 400), '#fff', 5)
    + '<path class="o" d="M-10,540 L810,540 L810,610 L-10,610Z" fill="#8e929e"/>' + rect(370, 505, 60, 38, '#f6c744', 6) + thin(400, 505, 400, 485, INK, 4) + circ(400, 480, 8, RED)
    + arrow(540, 230, 640, 230) + T(590, 205, 'low, long wave', 's') + arrow(600, 340, 600, 520) + arrow(600, 520, 600, 340) + T(690, 430, 'very deep', 's').replace('690', '690') + T(400, 585, 'sensor', 's').replace('585', '575').replace('class="s"', 'class="s" style="fill:#fff;stroke:#33384c"'))


# ---------------- Colours of fruit and flowers ----------------
def tumbler(x, y, col, w=90, h=120, op=1):
    return f'<path d="M{x-w/2},{y-h} L{x+w/2},{y-h} L{x+w/2-8},{y} L{x-w/2+8},{y}Z" fill="{col}" stroke="none" opacity="{op}"/>' + f'<path class="o n" d="M{x-w/2},{y-h} L{x-w/2+8},{y} L{x+w/2-8},{y} L{x+w/2},{y-h}"/>'
def lemon(x, y, s=1, half=False):
    return g(el(0, 0, 38, 26, '#ffe45a') + poly([(-38, 0), (-50, -3), (-40, 6)], '#ffe45a') + poly([(38, 0), (50, -3), (40, 6)], '#ffe45a'), x, y, s)
def carrot(x, y, rot=0, s=1): return g(poly([(-70, -16), (70, 0), (-70, 16)], '#f28c28') + thin(-70, 0, -92, -14, GREEN, 6) + thin(-70, 0, -95, 4, GREEN, 6) + thin(-30, -9, -30, -9, INK, 1), x, y, s, rot)
def mango(x, y, f='#f6c744', s=1, rot=0): return g(el(0, 0, 54, 42, f) + '<path class="o n" d="M-6,-40 q8,-18 24,-16"/>' + el(26, -56, 16, 8, GREEN, -30), x, y, s, rot)
def banana(x, y, f='#f6d34a', s=1, rot=0): return g('<path class="o" d="M-70,-30 Q-30,50 70,20 Q80,10 74,2 Q-20,30 -62,-42Z" fill="' + f + '"/>', x, y, s, rot)
def flower(x, y, r, pet, cen='#ffd84a', n=5):
    return ''.join(el(x + r * 1.0 * math.sin(2 * math.pi * k / n), y - r * 1.0 * math.cos(2 * math.pi * k / n), r * .8, r * .55, pet, 360 * k / n - 90 + 90) for k in range(n)) + circ(x, y, r * .45, cen)
def tomato(x, y, s=1, sliced=False): return g(circ(0, 0, 44, '#e8452e') + (circ(0, 0, 32, '#f4795f') + ''.join(el(20 * math.cos(a), 20 * math.sin(a), 6, 4, '#ffe9a0') for a in [k * 1.05 for k in range(6)]) if sliced else '') + poly([(-14, -42), (0, -34), (14, -42), (0, -50)], GREEN), x, y, s)
def bowl(x, y, w=230, f='#c9ced8'): return f'<path class="o" d="M{x-w/2},{y} L{x+w/2},{y} Q{x+w/2-20},{y+70} {x},{y+70} Q{x-w/2+20},{y+70} {x-w/2},{y}Z" fill="{f}"/>'
def carr(x1, y1, x2, y2, col, w=7):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 14 * math.cos(a), y2 - 14 * math.sin(a)
    p = [(x2, y2), (hx - 11 * math.sin(a), hy + 11 * math.cos(a)), (hx + 11 * math.sin(a), hy - 11 * math.cos(a))]
    return f'<line x1="{x1}" y1="{y1}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
put(U3, 'term.0', title('pigment') + sun(120, 130, 30) + thin(150, 160, 330, 270, '#f2c516', 10) + leaf(430, 320, 130, 85, -10, '#4aa046')
    + carr(180, 230, 330, 300, RED) + carr(180, 270, 320, 330, BLUE) + carr(540, 290, 700, 190, '#3fae3f') + T(215, 380, 'red and blue light', 's') + T(215, 408, 'go in: absorbed', 's') + T(640, 150, 'green light', 's') + T(640, 178, 'bounces back to us', 's') + T(430, 470, 'palak leaf', 's'))
def cellbox(x, y, w, h, f='#e8f5d8', r=26): return rect(x, y, w, h, f, r)
def chlor(x, y, s=1, rot=0): return g(el(0, 0, 22, 12, '#3fae3f') + thin(-14, 0, 14, 0, DGREEN, 2), x, y, s, rot)
put(U3, 'term.1', title('chlorophyll') + leaf(200, 380, 130, 80, -10, '#4aa046') + circ(560, 270, 170, '#eaf6e0') + ''.join(chlor(560 + 105 * math.cos(a), 270 + 105 * math.sin(a), 1.1, math.degrees(a) + 90) for a in [k * .8 for k in range(8)]) + circ(560, 270, 5, '#3fae3f')
    + arrow(300, 330, 410, 290) + banana(150, 520, '#a8d86e', .8) + T(150, 570, 'raw green banana', 's') + T(560, 480, 'one leaf cell: green parcels', 's') + T(560, 505, 'full of chlorophyll', 's') + T(200, 270, 'leaf, cut open', 's'))
put(U3, 'term.2', title('chloroplast') + cellbox(110, 110, 580, 380) + ''.join(chlor(x, y, 1.6, r) for x, y, r in ((170, 170, 10), (300, 150, -10), (430, 150, 5), (570, 165, -15), (640, 280, 80), (630, 410, 20), (500, 440, -5), (370, 440, 10), (230, 440, -10), (160, 330, 85), (165, 255, 80), (640, 200, 70)))
    + T(400, 540, 'each green parcel is a chloroplast', 's') + T(400, 300, 'plant cell', 's'))
put(U3, 'term.3', title('carotenoid') + sc(bowl(0, 0, 330) + carrot(-60, -15, -25, .9) + mango(30, -25, '#f6a23a', .8) + flower(110, -30, 28, '#f6a23a', '#8e5a1a'), 220, 330, 1.35) + T(220, 520, 'carrot, mango, marigold', 's')
    + drop(560, 400, 1.8, '#f6a23a') + T(560, 480, 'orange pigment', 's') + T(560, 508, 'dissolves in oil', 's') + drop(700, 400, 1.8, '#cfe9f5') + T(700, 480, 'stays clear', 's') + T(700, 508, 'in water', 's'))
put(U3, 'term.4', title('beta-carotene') + carrot(210, 190, -15, 1.3) + el(500, 190, 70, 40, '#f6a23a', -15) + T(210, 270, 'carrot', 's') + T(500, 270, 'ripe papaya', 's')
    + '<path class="o n" d="M120,380 l30,-30 l30,30 l30,-30 l30,30 l30,-30 l30,30 l30,-30 l30,30 l30,-30 l30,30" style="stroke:#f28c28;stroke-width:8"/>' + T(300, 430, 'one beta-carotene molecule', 's')
    + '<path class="o n" d="M120,510 l30,-30 l30,30 l30,-30 l30,30 l30,-30" style="stroke:#f28c28;stroke-width:8"/><path class="o n" d="M450,510 l30,-30 l30,30 l30,-30 l30,30 l30,-30" style="stroke:#f28c28;stroke-width:8"/>' + T(400, 565, 'cut in the middle: two equal halves', 's'))
put(U3, 'term.5', title('lycopene') + tomato(180, 250, 2.2, True) + circ(420, 250, 75, '#f4a6b8') + circ(420, 250, 45, '#f9cbd6') + ''.join(dot(420 + 28 * math.cos(a), 250 + 28 * math.sin(a), 4, '#f7e08a') for a in [k * 1.05 for k in range(6)])
    + '<path class="o" d="M540,310 A110,110 0 0 1 760,310Z" fill="#e8452e"/><path d="M552,308 A98,98 0 0 1 748,308Z" fill="#ef5a5a"/>'.replace('#ef5a5a', '#ef5a5a') + ''.join(dot(x, 290, 5, INK) for x in (600, 650, 700)) + T(180, 400, 'tomato', 's') + T(420, 360, 'pink guava', 's') + T(650, 360, 'watermelon', 's') + T(400, 500, 'all red: the same pigment, lycopene', 's'))
put(U3, 'term.8', title('vacuole') + cellbox(110, 110, 580, 380) + rect(190, 170, 420, 260, PUR, 60) + circ(150, 300, 22, '#ffd84a') + T(400, 290, 'vacuole', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#4a2a70"') + T(400, 330, 'a big bag of purple sap', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#4a2a70"') + T(400, 540, 'the rest of the cell is a thin layer around it', 's'))
put(U3, 'term.9', title('sap') + '<path class="o" d="M160,330 Q150,240 230,200 Q310,170 350,230 Q380,300 330,340 Q260,380 160,330Z" fill="#8e5bb5"/>' + thin(180, 310, 330, 230, '#c9a6e0', 4) + rect(110, 140, 300, 24, '#8f939e', 4) + rect(110, 350, 300, 24, '#8f939e', 4) + thin(260, 100, 260, 140, INK, 8)
    + drop(220, 430, 1, PUR) + drop(300, 450, 1, PUR) + bowl(260, 480, 200, '#eaf6fb') + circ(620, 280, 150, '#f3e6f8') + ''.join(dot(620 + 60 * math.cos(a), 280 + 70 * math.sin(a), 8, PUR) for a in [k * .9 for k in range(7)])
    + '<path class="o n" d="M520,230 Q620,170 720,230 Q760,300 700,350 Q620,390 540,340 Q500,290 520,230Z" style="stroke-dasharray:8 6"/>' + T(620, 480, 'sap inside the cell', 's') + T(260, 585, 'purple cabbage juice', 's'))
put(U3, 'term.11', title('acid') + sc(lemon(0, 0, 1.5), 400, 130, 1) + drop(400, 245, 1.1, '#ffe45a') + tumbler(400, 500, '#f48fb1', 150, 200) + T(400, 560, 'pink', 's').replace('560', '545') + T(620, 330, 'lemon juice is an acid', 's') + T(620, 358, 'cabbage water turns pink', 's'))
put(U3, 'term.12', title('base') + rect(340, 100, 120, 36, '#e9d3a0', 6) + '<path class="o" d="M345,136 L455,136 L430,190 L370,190Z" fill="#fff"/>' + ''.join(dot(400 + k, 220 + 22 * (j % 2) + j * 14, 5, '#fff') for j, k in enumerate((-10, 8, -4, 12, 0))) + tumbler(400, 500, '#4fc0a8', 150, 200)
    + rect(570, 440, 120, 60, '#f7f1de', 14) + T(630, 530, 'soap', 's') + T(250, 560, 'baking soda: a base', 's') + T(250, 588, 'turns it blue-green', 's').replace('250', '250'))
put(U3, 'term.13', title('acid to base') + thin(70, 330, 730, 330, INK, 6) + ''.join(thin(70 + 660 / 14 * k, 316, 70 + 660 / 14 * k, 344, INK, 4) + T(70 + 660 / 14 * k, 380, str(k), 's') for k in range(15))
    + sc(lemon(0, 0, 1), 70 + 660 / 14 * 2, 230, 1) + tumbler(70 + 660 / 14 * 7, 310, '#cfe9f5', 60, 80) + thin(70 + 660 / 14 * 8, 220, 70 + 660 / 14 * 8, 316, GREY, 3) + circ(70 + 660 / 14 * 8, 190, 34, '#f4f4f4') + T(70 + 660 / 14 * 8, 196, 'soda', 's').replace('class="s"', 'class="s" style="font-size:15px"') + T(120, 470, 'acid', 't') + T(680, 470, 'base', 't') + T(400, 470, 'neutral', 's') + T(400, 540, 'lemon 2, water 7, baking soda 8', 's'))
put(U3, 'term.14', title('cabbage water') + ''.join(tumbler(x, 420, c, 130, 190) for x, c in ((150, '#f48fb1'), (400, PUR), (650, '#4fc0a8'))) + sc(lemon(0, 0, .9), 150, 130, 1) + drop(400, 160, 1.5, '#cfe9f5') + circ(650, 140, 34, '#f4f4f4') + T(150, 480, 'acid', 's') + T(400, 480, 'pure water', 's') + T(650, 480, 'base', 's') + T(150, 520, 'pink', 's') + T(400, 520, 'purple', 's') + T(650, 520, 'blue-green', 's'))
put(U3, 'term.10', title('betalain') + sc(el(0, 0, 40, 46, '#8a1c4a') + poly([(-12, -44), (0, -64), (12, -44)], GREEN) + thin(0, 44, 0, 64, '#8a1c4a', 6), 150, 230, 1.4) + ''.join(leaf(330 + 30 * k, 210 + 30 * (k % 2), 40, 20, -40 + 40 * k, '#b0304f') for k in range(3)) + flower(600, 230, 40, '#e0378f', '#ffe45a', 5)
    + ''.join(circ(x, 400, 14, '#e0378f') + circ(x + 30, 400, 10, '#e0378f') + thin(x + 14, 400, x + 22, 400, INK, 4) for x in (110, 350, 560)) + T(150, 330, 'beetroot', 's') + T(380, 330, 'red amaranth', 's') + T(600, 330, 'bougainvillea', 's') + T(380, 470, 'same small pigment shape under each', 's') + T(400, 540, 'magenta colours', 's'))
put(U3, 'term.15', title('dissolve') + ''.join(tumbler(x, 360, c, 130, 170) for x, c in ((130, '#cfe9f5'), (400, '#cfe9f5'), (670, '#cfe9f5'))) + rect(80, 120, 100, 30, '#e9d3a0', 6) + ''.join(dot(110 + 12 * k, 200 + 12 * (k % 3), 5, '#fff') for k in range(4))
    + ''.join(dot(350 + 20 * (k % 5), 300 + 14 * (k // 5), 3, '#fff') for k in range(7)) + ''.join(dot(x, y, 2, '#cfe9f5') for x, y in ((650, 320), (690, 330), (670, 300)))
    + arrow(210, 300, 310, 300) + arrow(480, 300, 580, 300) + T(130, 420, 'spoon of salt', 's') + T(400, 420, 'grains get smaller', 's') + T(670, 420, 'clear: salt is still there', 's') + T(400, 560, 'dissolved bits are too small to see', 's'))
def brinjal(x, y, f, s=1): return g(el(0, 0, 38, 62, f, 15) + poly([(-20, -50), (0, -40), (20, -50), (0, -64)], GREEN) + thin(0, -62, 6, -84, GREEN, 6), x, y, s)
put(U3, 'term.18', title('three varieties') + ''.join(leaf(180 + 220 * k, 150, 70, 28, -10 + 10 * k, '#4aa046') for k in range(3)) + rect(60, 360, 680, 40, '#fff', 20) + brinjal(190, 300, '#5b2a86', 1.5) + brinjal(400, 300, '#7ab648', 1.5) + brinjal(610, 300, '#f4f1e0', 1.5)
    + T(190, 450, 'purple', 's') + T(400, 450, 'green', 's') + T(610, 450, 'white', 's') + T(400, 530, 'one kind of plant, different colours', 's'))
def sunflower(x, y, r, uv=False):
    b = ''.join(el(x + r * .85 * math.cos(2 * math.pi * k / 12), y + r * .85 * math.sin(2 * math.pi * k / 12), r * .45, r * .17, '#ffd84a', 360 * k / 12) for k in range(12))
    b += circ(x, y, r * .45, '#7a4a1e')
    if uv: b += circ(x, y, r * .62, 'none').replace('fill="none"', 'fill="none" style="stroke:#4a2a70;stroke-width:12"').replace('class="o"', 'class="n"') + circ(x, y, r * .62, '#4a2a70').replace('class="o"', 'class="n"') + circ(x, y, r * .38, '#7a4a1e').replace('class="o"', 'class="n"')
    return b
put(U3, 'term.22', title('ultraviolet') + sunflower(200, 270, 130) + sunflower(600, 270, 130, True) + T(200, 460, 'what we see', 's') + T(600, 460, 'what a bee sees (ultraviolet)', 's') + T(400, 540, 'the same flower, two views', 's'))
def bee(x, y, s=1, rot=0): return g(el(0, 0, 26, 17, '#ffd84a') + ''.join(thin(-6 + 12 * k, -16, -6 + 12 * k, 16, INK, 5) for k in range(2)) + el(-6, -22, 16, 9, '#dff1fb', -30) + circ(30, 0, 9, INK), x, y, s, rot)
put(U3, 'term.23', title('nectar guide') + sunflower(400, 320, 190, True) + dot(400, 320, 9, '#ffc94a') + bee(130, 150, 1.4, 0) + arrow(190, 180, 330, 290) + T(130, 230, 'bee flies straight', 's') + T(130, 258, 'to the dark centre', 's') + drop(400, 320, .6, '#fff7a8') + T(660, 540, 'nectar at the middle', 's').replace('660', '600'))
put(U3, 'term.25', title('ripening') + ''.join(mango(110 + 195 * k, 270, c, 1.2 + 0 * k, 0) for k, c in enumerate(('#4a9a3a', '#7ab648', '#bcd45a', '#f6c744'))) + arrow(100, 430, 700, 430) + T(400, 480, 'days', 's') + T(110, 400, 'raw', 's') + T(690, 400, 'ripe', 's') + T(400, 560, 'colour changes a little each day', 's'))
def chain(x, y, n, col=YEL): return ''.join(circ(x + 26 * k, y + 10 * math.sin(k), 9, col) + (thin(x + 26 * k + 9, y + 10 * math.sin(k), x + 26 * (k + 1) - 9, y + 10 * math.sin(k + 1), INK, 3) if k < n - 1 else '') for k in range(n))
put(U3, 'term.26', title('starch to sugar') + banana(200, 190, '#a8d86e', 1.2, -10) + banana(600, 190, '#f6d34a', 1.2, -10) + circ(200, 410, 105, '#fffdf5') + circ(600, 410, 105, '#fffdf5') + chain(120, 410, 7, '#c9ced8') + ''.join(circ(x, y, 8, '#f08a4a') for x, y in ((520, 380), (545, 440), (580, 390), (610, 450), (640, 395), (665, 440), (560, 420)))
    + arrow(330, 410, 470, 410) + T(200, 550, 'long starch chains', 's') + T(600, 550, 'broken into small sugars', 's') + T(200, 290, 'raw: starchy', 's') + T(600, 290, 'ripe: sweet', 's'))
put(U3, 'term.27', title('ethylene') + '<path class="o" d="M80,250 L260,250 L240,470 L100,470Z" fill="#e9d3a0"/>' + banana(170, 380, '#f6d34a', .9, -10) + ''.join(dot(300 + 40 * k, 330 - 20 * (k % 2) + 10 * k, 7, '#6a5acd') for k in range(5)) + arrow(280, 300, 500, 360)
    + mango(580, 400, '#8cc04a', .9) + mango(690, 460, '#8cc04a', .8) + ''.join(el(552 + 6 * k, 374 + 8 * k, 14, 8, '#f6c744', 20) for k in range(2)) + T(170, 520, 'banana in a bag', 's') + T(600, 530, 'green mangoes', 's') + T(410, 250, 'ethylene gas drifts across', 's') + T(400, 580, 'a ripening fruit gives off a gas that ripens others', 's'))
def paper_bag(x, y, label, content, open_=False):
    b = '<path class="o" d="M{0},{1} L{2},{1} L{3},{4} L{5},{4}Z" fill="#e9d3a0"/>'.format(x - 80, y - 150, x + 80, x + 70, y + 20, x - 70) if not open_ else '<path class="o" d="M{0},{1} L{2},{1} L{3},{4} L{5},{4}Z" fill="#e9d3a0"/>'.format(x - 90, y - 30, x + 90, x + 70, y + 20, x - 70)
    return b + content + T(x, y + 70, label, 's')
def tom(x, y): return circ(x, y, 22, '#6ab04a')
put(U3, 'term.28', title('bag test') + paper_bag(140, 300, 'banana', banana(140, 250, '#f6d34a', .6, -10) + tom(110, 310) + tom(170, 315)) + paper_bag(400, 300, 'control', tom(370, 290) + tom(430, 295) + tom(400, 330)) + paper_bag(660, 300, 'open', tom(630, 285) + tom(690, 285) + tom(660, 270), True)
    + T(400, 480, 'which tomatoes ripen first?', 's') + T(400, 520, 'only the bags differ', 's'))
def hibiscus(x, y, r=60): return flower(x, y, r, '#e8302e', '#ffd84a', 5) + thin(x, y, x + r * .8, y - r * .5, '#ffd84a', 5)
put(U3, 'term.16', title('gene') + circ(210, 300, 170, '#e8f5d8') + wl([(110 + i * 1.2, 300 + 40 * math.sin(i / 7.0)) for i in range(0, 160, 3)], '#8e929e', 6) + wl([(190 + i, 300 + 40 * math.sin(i / 7.0 + .2)) for i in range(0, 60, 2)], '#ffd84a', 12) + wl([(250 + i * 1.2, 300 + 40 * math.sin((60 + i) / 7.0)) for i in range(0, 40, 3)], '#8e929e', 6)
    + T(210, 160, 'a coiled thread in a cell', 's') + T(210, 480, 'one short stretch = one gene', 's') + arrow(400, 300, 520, 300) + hibiscus(640, 300, 85) + T(640, 440, 'red hibiscus', 's'))
put(U3, 'term.31', title('dye') + thin(40, 120, 760, 120, INK, 4) + '<path class="o" d="M120,120 L400,120 L400,380 Q330,400 260,380 Q190,360 120,380Z" fill="#2a4a9a"/>' + ''.join(wl([(130 + i, 150 + 20 * k + 3 * math.sin(i / 12.0)) for i in range(0, 260, 8)], '#3f63b8', 3) for k in range(1, 11, 2))
    + T(260, 440, 'deep blue cloth', 's') + ''.join(leaf(560 + 20 * math.cos(k * 1.3), 400 - 60 * k, 55, 20, -60 + 25 * k, '#4a9a3a') for k in range(4)) + thin(560, 450, 560, 220, DGREEN, 6) + T(560, 500, 'indigo plant', 's') + bowl(700, 270, 120, '#eaf6fb') + ''.join(el(680 + 20 * k, 262, 18, 7, '#4a9a3a', 10 * k) for k in range(3)) + T(700, 360, 'crushed leaves', 's'))
put(U3, 'term.34', title('nutrients') + rect(-10, 380, 820, 230, '#a9794a', 0) + ''.join(thin(300 + k * 40, 380, 300 + k * 40 + (k - 2) * 12, 500, '#e9d3a0', 5) for k in range(5)) + thin(400, 380, 400, 130, GREEN, 12) + leaf(480, 150, 70, 28, -20, '#4aa046') + leaf(300, 230, 60, 24, 200, '#d9c640') + leaf(500, 280, 60, 24, 25, '#4aa046')
    + ''.join(dot(300 + 35 * k, 540 - 20 * (k % 2), 6, '#fff') for k in range(5)) + ''.join(arrow(400 + 0, 360 - 60 * k, 400 + 0, 320 - 60 * k) if False else '' for k in range(2)) + arrow(430, 360, 430, 280) + T(180, 250, 'yellow leaf: short', 's') + T(180, 278, 'of nutrients', 's') + T(180, 440, 'dots from soil', 's') + T(180, 468, 'travel up', 's'))
put(U3, 'term.37', title('molecule') + leaf(400, 330, 330, 210, -5, '#cfe9a8') + ''.join(dot(120 + 13 * ((k * 37) % 50), 180 + 8 * ((k * 53) % 40), 3, '#3f8a3a') for k in range(60)) + circ(400, 330, 140, '#fffdf5')
    + ''.join(thin(x1, y1, x2, y2, INK, 6) for x1, y1, x2, y2 in ((340, 380, 400, 300), (400, 300, 470, 340), (470, 340, 480, 410), (400, 300, 380, 230))) + ''.join(circ(x, y, r, c) for x, y, r, c in ((340, 380, 24, '#e8593b'), (400, 300, 30, '#4aa3df'), (470, 340, 22, '#f6c744'), (480, 410, 18, '#e8593b'), (380, 230, 20, '#f6c744'))) + T(400, 520, 'two kinds of balls, joined by sticks', 's') + T(400, 560, 'one molecule; a leaf has billions', 's'))
put(U3, 'term.38', title('fossil') + '<path class="o" d="M30,160 L400,160 L400,500 L30,500Z" fill="#a4a8b2"/>' + leaf(215, 330, 120, 70, -10, '#8e929e') + ''.join(thin(150 + 20 * k, 330, 180 + 20 * k, 290 - 5 * k, '#767a86', 3) for k in range(4)) + ''.join(thin(150 + 20 * k, 330, 180 + 20 * k, 370 + 5 * k, '#767a86', 3) for k in range(4))
    + leaf(590, 330, 120, 70, -10, '#4aa046') + T(215, 540, 'leaf print in stone', 's') + T(590, 540, 'living leaf, same shape', 's') + ''.join(thin(530 + 20 * k, 330, 560 + 20 * k, 290 - 5 * k, DGREEN, 2.5) for k in range(4)))
put(U3, 'expl.15', title('ripe but green') + bowl(250, 330, 360) + mango(180, 280, '#4a9a3a', 1.1) + circ(280, 285, 38, '#6ab04a') + circ(350, 290, 32, '#8cc04a') + ''.join(f'<polyline class="o n" points="{x-12},{y} {x-3},{y+10} {x+14},{y-12}" style="stroke:#3f8a3a;stroke-width:6"/>' for x, y in ((180, 200), (280, 215), (350, 225)))
    + T(180, 450, 'Langra mango', 's') + T(300, 480, 'green orange, green guava: ripe', 's') + thin(620, 200, 700, 380, '#6b4a2a', 7) + ''.join(leaf(640 + 20 * k, 250 + 40 * k, 45, 16, -30 + 30 * k, '#c0583a') for k in range(3)) + ''.join(leaf(670 + 20 * k, 220 + 40 * k, 40, 14, 20 - 20 * k, '#b0402a') for k in range(2)) + T(650, 450, 'new leaves: coppery red', 's') + T(650, 480, 'and healthy', 's') + T(400, 560, 'colour alone does not tell ripe or healthy', 's'))
def katori(x, y, col, name): return '<path class="o" d="M{0},{1} L{2},{1} Q{2},{3} {4},{3} Q{0},{3} {0},{1}Z" fill="#c9ced8"/>'.format(x - 55, y, x + 55, y + 50, x) + f'<ellipse cx="{x}" cy="{y}" rx="55" ry="12" fill="{col}" stroke="{INK}" stroke-width="3"/>' + T(x, y + 85, name, 's')
put(U3, 'flow.a1', title('Things to gather') + ''.join(g(shp, 90 + 100 * (i % 4), 140 + 110 * (i // 4), 1) for i, shp in enumerate((poly([(-40, -10), (40, 0), (-40, 10)], '#f28c28') + thin(-40, 0, -52, -8, GREEN, 5), circ(0, 0, 34, '#e8452e'), leaf(0, 0, 40, 24, 0, '#4aa046'), el(0, 0, 32, 40, '#8a1c4a'), el(0, 0, 40, 28, '#ffe45a'), el(0, 0, 28, 44, '#5b2a86', 20), el(0, 0, 40, 18, '#e9a82a', -20), circ(0, 0, 36, '#8e5bb5'))))
    + T(210, 350, '8 coloured foods', 's') + rect(540, 90, 190, 160, '#fff', 4) + ''.join(thin(555, 120 + 28 * k, 715, 120 + 28 * k, '#d9dfe8', 2) for k in range(5)) + T(635, 285, 'white tissue paper', 's') + katori(120, 430, '#f6d34a', 'cooking oil') + katori(300, 430, '#cfe9f5', 'water') + pencil(560, 440, -15) + rect(620, 370, 120, 120, '#fff', 4) + T(600, 540, 'pencil and paper', 's'))
put(U3, 'flow.a3', title('The fruit bowl in grey') + bowl(230, 360, 300) + circ(150, 330, 40, '#e8452e') + mango(240, 310, '#f6c744', .9) + circ(320, 335, 34, '#8cc04a') + banana(250, 280, '#f6d34a', .8, 0) + T(230, 480, 'bowl with 4 fruits', 's')
    + rect(520, 100, 220, 400, '#2a2f45', 30) + rect(538, 140, 184, 310, '#e5e7ea', 6) + circ(590, 330, 30, '#7a7a7a') + el(660, 320, 36, 28, '#c8c8c8') + circ(620, 390, 28, '#a0a0a0') + T(630, 540, 'phone: black-and-white', 's'))
put(U3, 'expl.20', title('four colour surprises') + ''.join(rect(30 + 190 * k, 100, 170, 270, '#fffdf5', 10) for k in range(4)) + flower(115, 220, 36, '#4a6ad8', '#ffe45a', 8) + thin(115, 260, 115, 330, GREEN, 6) + circ(305, 230, 50, '#7a3fb0') + circ(305, 230, 30, '#a56ad8') + ''.join(el(495 + 16 * (k % 3) - 16, 200 + 14 * (k // 3) * 2 + 20 * (k // 3), 12, 6, '#f2c516', 20 * k) for k in range(9)) + rect(640, 170, 90, 130, '#fff', 8) + rect(655, 215, 60, 26, '#4aa3df', 4)
    + T(115, 410, 'blue', 's') + T(305, 410, 'purple', 's') + T(495, 410, 'golden', 's') + T(685, 410, 'label', 's') + T(115, 440, 'chrysanthemum', 's').replace('class="s"', 'class="s" style="font-size:16px"') + T(305, 440, 'tomato', 's') + T(495, 440, 'rice', 's') + T(685, 440, 'in the milk packet', 's').replace('class="s"', 'class="s" style="font-size:16px"') + T(400, 540, 'four surprising colours', 's'))

# ---------------- Inside plants ----------------
WALLC, MEMC, JELLY, SAPC = '#8a5a2b', '#e0578f', '#dff0c8', '#bfe3f5'
def pcell(x, y, w, h, sap=True, sapf=.55, jelly=JELLY, wall=WALLC):
    b = rect(x, y, w, h, wall, 14) + rect(x + 10, y + 10, w - 20, h - 20, jelly, 8).replace('class="o"', 'class="n" stroke="' + MEMC + '" stroke-width="4" style="fill:' + jelly + '"')
    if sap: b += rect(x + w * (1 - sapf) / 2, y + h * (1 - sapf * 1.1) / 2 + 4, w * sapf, h * sapf * 1.1, SAPC, 18)
    return b
def nucleus(x, y, r=26): return circ(x, y, r, '#7a4aa8') + circ(x, y, r * .35, '#c9a6e0')
def tree(x, y, s=1, f='#4aa046'): return g(rect(-14, -120, 28, 130, '#8a5a2b', 4) + circ(0, -150, 70, f) + circ(-50, -120, 45, f) + circ(50, -120, 45, f), x, y, s)
def soil(y=430): return rect(-10, y, 820, 620 - y, '#a9794a', 0)
def onion_cells(cx, cy, r):
    b = ''
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = cx + i * 46, cy + j * 26
            if (x - cx) ** 2 + (y - cy) ** 2 < (r - 22) ** 2: b += f'<rect x="{x-21}" y="{y-11}" width="42" height="22" fill="#f4e6f0" stroke="#b07090" stroke-width="2.5"/>' + dot(x, y, 3, '#7a4aa8')
    return b
put(U4, 'term.0', title('cell') + rect(40, 400, 300, 24, '#cfe9f5', 4) + rect(110, 395, 150, 12, '#f4e6f0', 3) + circ(560, 270, 190, '#fffdf5') + onion_cells(560, 270, 190) + arrow(260, 390, 400, 320) + T(190, 470, 'onion skin on a glass slide', 's') + T(560, 495, 'magnified: tiny rooms called cells', 's'))
put(U4, 'term.2', title('cell membrane') + rect(120, 120, 560, 340, WALLC, 18) + rect(150, 150, 500, 280, JELLY, 10).replace('class="o"', 'class="n" stroke="' + MEMC + '" stroke-width="8" style="fill:' + JELLY + '"') + nucleus(400, 300, 40)
    + arrow(230, 118, 230, 175) + arrow(330, 118, 330, 175) + T(280, 98, 'water, minerals in', 's') + thin(520, 118, 520, 150, INK, 5) + thin(500, 146, 540, 146, INK, 5) + T(560, 98, 'stopped', 's') + T(220, 500, 'cell wall: stiff, brown', 's') + T(520, 530, 'membrane: thin pink skin,', 's') + T(520, 558, 'picks what passes', 's'))
put(U4, 'term.3', title('cytoplasm') + pcell(110, 110, 580, 380, True, .45) + ''.join(flow_arc(400, 300, 150 + 0 * k, a, a + 60) for k, a in enumerate((0, 120, 240))) + nucleus(640, 300, 22) + T(400, 300, 'big sac', 's') + T(400, 545, 'jelly streams round the cell', 's'))
put(U4, 'term.4', title('nucleus') + pcell(110, 110, 580, 380, True, .35, JELLY) + circ(400, 300, 85, '#7a4aa8') + ''.join(thin(350, 260 + 20 * k, 450, 260 + 20 * k, '#fff', 4) for k in range(5)) + T(400, 545, 'the nucleus holds the cell\'s instructions', 's') + T(400, 100, 'cell', 's'))
def helix(x, y, h, w=40, col1='#e8593b', col2='#4aa3df'):
    n = 80; p1 = [(x + w * math.sin(i / 8.0), y + h * i / n) for i in range(n + 1)]; p2 = [(x - w * math.sin(i / 8.0), y + h * i / n) for i in range(n + 1)]
    return ''.join(thin(a[0], a[1], b[0], b[1], '#aaa', 3) for a, b in list(zip(p1, p2))[::4]) + wl(p1, col1, 6) + wl(p2, col2, 6)
put(U4, 'term.5', title('DNA') + pcell(40, 160, 330, 270, True, .3) + circ(205, 295, 55, '#7a4aa8') + circ(580, 300, 190, '#f3e6f8') + helix(580, 150, 300, 55) + arrow(260, 295, 390, 295) + T(205, 470, 'a cell', 's') + T(580, 545, 'DNA: a twisted ladder', 's').replace('580', '560'))
put(U4, 'term.6', title('water molecule') + circ(300, 300, 70, '#e8452e') + thin(300, 300, 215, 380, INK, 8) + thin(300, 300, 385, 380, INK, 8) + circ(215, 380, 38, '#fff') + circ(385, 380, 38, '#fff') + circ(300, 300, 70, '#e8452e') + T(300, 310, 'O', 't') + T(215, 392, 'H', 't') + T(385, 392, 'H', 't')
    + drop(640, 260, 3, BLUE) + circ(640, 290, 38, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 5"') + arrow(520, 330, 400, 330) + T(300, 480, 'one oxygen, two hydrogen', 's') + T(620, 440, 'a drop holds', 's') + T(620, 468, 'countless molecules', 's'))
put(U4, 'term.7', title('wall and membrane') + rect(60, 150, 260, 260, '#c28a4a', 6) + rect(80, 170, 220, 220, '#eaf6fb', 4).replace('class="o"', 'class="n"') + '<ellipse class="o" cx="190" cy="280" rx="85" ry="85" fill="#f08aa8"/>' + arrow(190, 280, 120, 280) + arrow(190, 280, 260, 280) + T(190, 450, 'balloon in a box', 's')
    + rect(450, 150, 280, 260, WALLC, 14) + rect(470, 170, 240, 220, '#f4b6c6', 10) + arrow(590, 280, 510, 280) + arrow(590, 280, 670, 280) + T(590, 450, 'plant cell', 's') + T(590, 130, 'stiff wall', 's') + T(590, 280, 'soft membrane', 's'))
put(U4, 'term.8', title('cellulose') + rect(-10, 450, 820, 160, '#a9794a', 0) + thin(250, 450, 250, 280, DGREEN, 10) + ''.join(circ(250 + 36 * math.cos(a), 250 + 36 * math.sin(a), 30, '#fff') for a in [k * 1.26 for k in range(5)]) + ''.join(leaf(250 + 70 * k, 330 - 10 * k, 30, 12, -30 * k, '#4aa046') for k in (-1, 1))
    + circ(590, 260, 170, '#fffdf5') + ''.join(thin(480, 190 + 24 * k, 700, 190 + 24 * k + (k % 2) * 8, '#e0e0e0', 8) + thin(480, 190 + 24 * k, 700, 190 + 24 * k + (k % 2) * 8, INK, 1.5) for k in range(6)) + arrow(330, 260, 420, 260) + T(250, 560, 'cotton boll', 's') + T(590, 480, 'long thin threads side by side', 's'))
put(U4, 'term.9', title('lignin') + circ(250, 300, 180, '#d9a66b') + ''.join(f'<circle cx="250" cy="300" r="{r}" fill="none" stroke="#a06a2a" stroke-width="4"/>' for r in (150, 115, 80, 45)) + circ(250, 300, 28, '#6b3f1a') + circ(250, 300, 80, 'none').replace('fill="none"', 'fill="none" style="stroke:#4a2a0a;stroke-width:34"').replace('class="o"', 'class="n"')
    + circ(600, 300, 150, '#fffdf5') + ''.join(rect(525 + 55 * (i % 3), 225 + 55 * (i // 3), 48, 48, '#fffdf5', 4).replace('class="o"', 'class="o" style="stroke:#4a2a0a;stroke-width:11"') for i in range(9)) + arrow(420, 300, 440, 300) + T(250, 520, 'tree trunk, cut across', 's') + T(600, 520, 'thick, hard, brown walls', 's'))
put(U4, 'term.11', title('vacuole') + pcell(110, 110, 580, 380, True, .78) + nucleus(160, 300, 24) + T(400, 300, 'vacuole', 't') + T(400, 335, 'a big sac of watery sap', 's') + T(400, 545, 'jelly squeezed into a thin layer at the edge', 's'))
put(U4, 'term.12', title('turgor') + rect(180, 130, 440, 340, WALLC, 40) + rect(200, 150, 400, 300, SAPC, 28) + ''.join(arrow(x, y, x + dx, y + dy) for x, y, dx, dy in ((400, 300, 0, -110), (400, 300, 0, 110), (400, 300, -150, 0), (400, 300, 150, 0))) + ''.join(arrow(x, y, x2, y2) for x, y, x2, y2 in ((130, 220, 180, 220), (670, 380, 620, 380)))
    + T(400, 220, 'sap pushes out', 's') + T(400, 535, 'the wall pushes back: the cell stays firm', 's') + T(130, 190, 'wall pushes in', 's').replace('class="s"', 'class="s" style="font-size:17px"'))
def bunch(x, y, droop): 
    b = tumbler(x, y, '#cfe9f5', 120, 150) 
    for k in range(7):
        a = (k - 3) * (.12 if not droop else .5)
        ex, ey = x + 150 * math.sin(a) * (1 if not droop else 1.1), y - 140 - 100 * math.cos(a) + (40 * abs(k - 3) if droop else 0)
        b += thin(x + 5 * (k - 3), y - 80, ex, ey, DGREEN, 5) + leaf(ex, ey, 24, 14, math.degrees(a) + (30 if droop else 0), '#4aa046' if not droop else '#8caa4a')
    return b
put(U4, 'term.13', title('wilting') + bunch(200, 480, False) + bunch(600, 480, True) + T(200, 560, 'fresh and straight', 's') + T(600, 560, 'wilted: drooping', 's'))
put(U4, 'term.14', title('chloroplast') + sun(660, 120, 30) + thin(620, 150, 520, 220, '#f2c516', 10) + pcell(150, 220, 500, 280, False, 0, '#e8f5d8') + ''.join(chlor(x, y, 1.5, r) for x, y, r in ((200, 270, 10), (300, 260, -10), (450, 262, 5), (580, 270, -12), (610, 380, 80), (580, 450, 5), (200, 440, 8), (190, 360, 85))) + nucleus(400, 380, 28) + T(400, 545, 'green parcels catch the sunlight', 's'))
put(U4, 'term.15', title('carbon dioxide') + sun(130, 100, 30) + '<path class="o" d="M60,300 Q400,240 740,300 L740,380 Q400,440 60,380Z" fill="#6ab04a"/>' + '<path class="o" d="M60,330 Q400,270 740,330 L740,350 Q400,410 60,350Z" fill="#a8d86e"/>' + ''.join(el(x, 385 - 0, 12, 8, '#fff') for x in (200, 400, 600))
    + ''.join(arrow(x, 520, x, 405) for x in (200, 400, 600)) + ''.join(dot(x + 16, y, 5, BLUE) for x in (200, 400, 600) for y in (470, 500)) + T(300, 585, 'CO2 enters through tiny pores underneath', 's') + T(400, 240, 'leaf in section', 's'))
put(U4, 'term.16', title('bacteria') + bowl(250, 280, 300, '#c9ced8') + '<ellipse cx="250" cy="280" rx="150" ry="22" fill="#fffdf5" stroke="#1f2440" stroke-width="3"/>' + thin(330, 140, 280, 270, '#8f939e', 10) + el(340, 130, 26, 14, '#c9ced8', -30) + circ(600, 300, 170, '#fffdf5')
    + ''.join(el(x, y, 28, 12, '#a8d86e', r) for x, y, r in ((540, 240, 10), (640, 250, -40), (590, 320, 70), (660, 340, 0), (530, 340, -20), (600, 390, 30), (570, 260, 90))) + arrow(380, 290, 440, 290) + T(250, 420, 'a bowl of curd', 's') + T(600, 510, 'magnified: tiny single cells', 's'))
def bean(x, y, rot, f='#7ab648'): return g('<path class="o" d="M-40,0 Q-40,-34 0,-30 Q40,-34 40,0 Q40,34 0,30 Q-40,34 -40,0Z" fill="' + f + '"/>', x, y, 1, rot)
put(U4, 'term.18', title('epidermis') + '<path class="o" d="M40,140 L760,140 L760,460 L40,460Z" fill="#cfe9a8"/>' + ''.join(rect(40 + 72 * k, 140, 72, 46, '#f4b942', 4) for k in range(10)) + ''.join(rect(40 + 72 * k, 414, 72, 46, '#f4b942', 4) for k in range(10))
    + ''.join(circ(80 + 100 * (k % 7), 300 + (k // 7) * 0, 26, '#cfe9a8').replace('class="o"', 'class="n" stroke="#7ab648" stroke-width="3"') for k in range(7)) + T(400, 95, 'leaf cut across', 's') + T(400, 520, 'orange: the thin skin cells on top and bottom', 's') + T(400, 555, 'green middle: pale here', 's'))
put(U4, 'term.19', title('cuticle') + '<path class="o" d="M60,330 Q400,230 740,330 Q400,360 60,330Z" fill="#5aa046"/>' + '<path d="M60,330 Q400,230 740,330" fill="none" stroke="#bfe3f5" stroke-width="8" stroke-linecap="round"/>' + ''.join(drop(x, y, .8, BLUE) for x, y in ((200, 300), (300, 270), (520, 275), (640, 305))) + arrow(300, 300, 240, 345)
    + circ(620, 500, 90, '#fffdf5') + T(400, 150, 'lotus leaf: water rolls off', 's') + rect(550, 440, 140, 24, '#f4e6a8', 4) + rect(550, 464, 140, 50, '#7ab648', 4) + T(620, 428, 'waxy layer', 's') + T(620, 545, 'cells below', 's') + T(200, 450, 'drops roll off the wax', 's'))
def stoma(x, y, open_=True, s=1):
    gap = 26 if open_ else 3
    return g(f'<path class="o" d="M-70,{-gap/2} Q0,-80 70,{-gap/2} Q0,-{gap/2} -70,{-gap/2}Z" fill="#6ab04a"/>'.replace('-80', str(-70 - gap)) + f'<path class="o" d="M-70,{gap/2} Q0,{70+gap} 70,{gap/2} Q0,{gap/2} -70,{gap/2}Z" fill="#6ab04a"/>', x, y, s)
put(U4, 'term.20', title('stoma') + ''.join(rect(40 + 150 * i, 130 + 150 * j, 150, 150, '#dff0c8', 18) for i in range(5) for j in range(3) if not (i == 2 and j == 1)) + stoma(400, 355, True, 1.5) + T(400, 560, 'a tiny pore with two bean-shaped guard cells', 's') + T(400, 100, 'leaf skin, magnified', 's'))
put(U4, 'term.21', title('guard cells') + stoma(200, 300, False, 1.7) + stoma(600, 300, True, 1.7) + T(200, 450, 'cells slack: pore closed', 's') + T(600, 450, 'cells swollen: pore open', 's') + T(400, 540, 'swollen = full of water', 's'))
put(U4, 'term.22', title('potassium') + stoma(400, 300, True, 2.2) + ''.join(dot(x, y, 8, '#e0378f') + arrow(x, y, x + 25, y + dy) for x, y, dy in ((250, 180, 40), (550, 180, 40), (260, 420, -40), (540, 420, -40))) + ''.join(drop(x, y, .7, BLUE) for x, y in ((300, 480), (500, 480))) + T(400, 560, 'potassium goes in, water follows, guard cells swell', 's'))
def rootsys(x, y, spread=120, depth=140, col='#e9d3a0'):
    return ''.join(thin(x, y, x + dx, y + depth - abs(dx) * .3, col, 6) for dx in (-spread, -spread / 2, 0, spread / 2, spread)) + thin(x, y - 20, x, y, '#9bc98a', 8)
put(U4, 'term.23', title('mineral') + rect(-10, 380, 820, 230, '#a9794a', 0) + rootsys(500, 380, 110, 160) + circ(130, 300, 26, '#fff') + '<path class="o" d="M230,360 Q220,290 290,280 Q350,285 350,340 Q340,370 290,370Z" fill="#9aa0aa"/>' + thin(500, 380, 500, 250, GREEN, 12)
    + ''.join(dot(x, y, 6, '#fff') for x, y in ((330, 450), (370, 470), (410, 440), (430, 490))) + arrow(400, 450, 470, 420) + T(130, 350, 'salt grain', 's') + T(290, 330, 'rock', 's') + T(300, 570, 'tiny mineral dots dissolve in soil water and enter roots', 's'))
put(U4, 'term.24', title('vapour') + rect(230, 400, 300, 40, '#33384c', 6) + '<path class="o" d="M260,300 L500,300 L490,400 L270,400Z" fill="#9aa0aa"/>' + rect(250, 280, 260, 24, '#c9ced8', 8) + ''.join(thin(290 + 45 * k, 440, 290 + 45 * k, 470, '#f28c28', 6) for k in range(5))
    + ''.join(circ(x, y, r, '#fff') for x, y, r in ((330, 200, 30), (390, 170, 38), (450, 200, 32), (380, 220, 28))) + ''.join(drop(x, y, .5, BLUE) for x, y in ((540, 140), (570, 170), (300, 140))) + T(600, 330, 'steam: water', 's') + T(600, 358, 'as a gas, vapour', 's') + T(400, 560, 'cools into tiny drops at the edge', 's'))
put(U4, 'term.25', title('evaporate') + sun(650, 120, 34) + thin(40, 200, 560, 200, INK, 5) + '<path class="o" d="M130,200 L420,200 L420,360 Q380,380 330,360 Q280,340 230,360 Q180,380 130,360Z" fill="#9ec9e8"/>' + '<path class="o" d="M130,200 L260,200 L130,300Z" fill="#d9eaf5"/>'
    + ''.join(f'<path class="o n" d="M{x},190 q-12,-20 0,-40 q12,-20 0,-40" marker-end="url(#a)" style="stroke:#4aa3df"/>' for x in (200, 300, 400)) + T(280, 420, 'wet cloth: water leaves as vapour', 's') + T(130, 150, 'drying patch', 's', 'start'))
put(U4, 'term.26', title('transpiration') + sun(110, 110, 30) + tree(400, 520, 1.25) + ''.join(f'<path class="o n" d="M{x},{y} q-10,-20 0,-40 q10,-20 0,-40" marker-end="url(#a)" style="stroke:#4aa3df;stroke-width:3" opacity=".9"/>' for x, y in ((240, 330), (300, 250), (400, 210), (500, 240), (560, 330), (200, 400), (600, 400))) + soil(520) + T(400, 580, 'water vapour leaves through the leaves', 's'))
put(U4, 'term.27', title('xylem') + soil(450) + thin(400, 450, 400, 220, '#8a5a2b', 70) + thin(400, 450, 400, 220, '#bfe3f5', 14) + ''.join(thin(x, 450, 400 + (x - 400) * .1, 440, '#e9d3a0', 5) for x in (300, 350, 400, 450, 500)) + circ(400, 160, 100, '#4aa046') + circ(320, 190, 60, '#4aa046') + circ(480, 190, 60, '#4aa046')
    + thin(400, 450, 400, 260, '#2e7fb8', 8) + thin(385, 450, 385, 250, '#2e7fb8', 5) + thin(415, 450, 415, 250, '#2e7fb8', 5) + arrow(400, 400, 400, 330) + T(180, 330, 'xylem pipes:', 's') + T(180, 358, 'water goes up', 's') + T(180, 150, 'leaves', 's') + T(180, 520, 'roots', 's'))
put(U4, 'term.28', title('phloem') + soil(450) + thin(400, 450, 400, 220, '#8a5a2b', 70) + thin(385, 450, 385, 250, '#f28c28', 5) + thin(415, 450, 415, 250, '#f28c28', 5) + circ(400, 160, 100, '#4aa046') + circ(320, 190, 60, '#4aa046') + circ(480, 190, 60, '#4aa046') + circ(620, 300, 40, '#e8452e')
    + thin(415, 280, 585, 300, '#f28c28', 5) + arrow(400, 280, 400, 380) + arrow(400, 380, 400, 400) + arrow(520, 290, 560, 297) + ''.join(thin(x, 450, 400 + (x - 400) * .1, 440, '#e9d3a0', 5) for x in (300, 350, 400, 450, 500)) + T(180, 330, 'phloem pipes:', 's') + T(180, 358, 'sugar goes down', 's') + T(620, 360, 'fruit', 's') + T(180, 150, 'leaves make sugar', 's'))
put(U4, 'term.29', title('sap') + soil(470) + rect(300, 250, 200, 230, '#e8e2a8', 20) + el(400, 250, 100, 22, '#f4f1c8') + ''.join(circ(400 + 40 * k, 250, 5, '#fff') for k in (-1, 0, 1)) + drop(400, 300, 1.4, '#cfe9f5') + circ(620, 270, 150, '#fffdf5')
    + ''.join(rect(560 + 30 * k, 170, 22, 200, '#bfe3f5', 10) for k in range(0, 4)) + arrow(500, 280, 470, 280) + T(400, 540, 'cut banana stem: clear sap drips', 's') + T(620, 470, 'inside: tubes full of sap', 's'))
put(U4, 'term.30', title('cohesion') + dot(100, 300, 15, BLUE) + dot(700, 300, 15, BLUE) + wl([(120 + i, 300 + 3 * math.sin(i / 20.0)) for i in range(0, 561, 8)], '#4aa3df', 6) + T(400, 190, 'a thin thread of water', 's')
    + circ(400, 460, 90, '#fffdf5') + ''.join(thin(330 + 28 * k, 460 + 10 * math.sin(k * 1.2), 358 + 28 * k, 460 + 10 * math.sin((k + 1) * 1.2), INK, 4) for k in range(5)) + ''.join(circ(330 + 28 * k, 460 + 10 * math.sin(k * 1.2), 11, '#4aa3df') for k in range(6)) + arrow(400, 340, 400, 372) + T(400, 580, 'water pieces hold on to each other: cohesion', 's'))
put(U4, 'term.32', title('root pressure') + rect(-10, 300, 820, 310, '#a9794a', 0) + thin(400, 300, 400, 140, GREEN, 14) + ''.join(thin(400, 300, 400 + dx, 460 - abs(dx) * .3, '#e9d3a0', 6) for dx in (-150, -75, 0, 75, 150)) + ''.join(arrow(400 + dx, 450 - abs(dx) * .3, 400 + dx, 400 - abs(dx) * .3) for dx in (-75, 75)) + arrow(400, 280, 400, 200)
    + circ(660, 150, 60, '#e9e4c8') + circ(685, 130, 50, '#e9e4c8').replace('fill="#e9e4c8"', 'fill="#e9e4c8"') + T(660, 250, 'night', 's') + T(250, 500, 'root tips push water up', 's') + T(250, 530, 'gently', 's'))
put(U4, 'term.33', title('guttation') + '<path class="o" d="M60,430 Q200,150 400,150 Q600,150 740,430 Q400,330 60,430Z" fill="#5aa046"/>' + ''.join(thin(400, 160 + 0, x, y, '#8cc04a', 3) for x, y in ((250, 300), (550, 300), (400, 330))) + ''.join(circ(x, y, 13, '#bfe3f5') for x, y in ((115, 335), (165, 275), (225, 230), (300, 195), (400, 170), (500, 195), (575, 230), (635, 275), (685, 335)))
    + sun(700, 100, 25) + T(400, 520, 'sunrise: drops stand along the leaf edge', 's') + T(400, 555, 'water pushed out by the roots', 's'))
put(U4, 'term.34', title('meristem') + '<path class="o" d="M310,100 L490,100 L490,400 Q400,520 310,400Z" fill="#f4e6c8"/>' + '<path class="o" d="M300,410 Q400,560 500,410 Q400,470 300,410Z" fill="#b9885a"/>' + rect(310, 340, 180, 70, '#e0578f', 8) + ''.join(rect(318 + 42 * k, 348, 38, 24, '#f4a6b8', 3) for k in range(4)) + ''.join(rect(318 + 42 * k, 378, 38, 24, '#f4a6b8', 3) for k in range(4))
    + T(650, 380, 'young cells', 's') + T(650, 408, 'keep dividing', 's') + arrow(600, 380, 495, 380) + T(180, 500, 'root cap', 's') + arrow(210, 480, 330, 470) + T(400, 575, 'root tip in section', 's'))
put(U4, 'term.35', title('root hair') + rect(-10, 200, 820, 410, '#a9794a', 0) + rect(60, 120, 330, 90, '#e9d3a0', 8) + ''.join(thin(80 + 20 * k, 210, 70 + 20 * k + (k % 3 - 1) * 20, 300 + 30 * (k % 2), '#f4ecd8', 3) for k in range(15)) + ''.join(circ(x, y, 11, '#8a5a2b') for x, y in ((120, 380), (220, 420), (290, 350), (350, 440), (60, 450)))
    + circ(600, 300, 150, '#fffdf5') + rect(480, 190, 240, 70, '#e9d3a0', 6) + '<path class="o" d="M590,260 Q600,340 640,420 Q650,440 625,438 Q570,350 570,260Z" fill="#f4ecd8"/>' + arrow(390, 200, 460, 230) + T(220, 560, 'fine hairs reach into soil crumbs', 's') + T(600, 500, 'one hair: a stretched-out root cell', 's'))
put(U4, 'term.36', title('cambium') + circ(400, 300, 220, '#8a5a2b') + circ(400, 300, 190, '#e0a868') + circ(400, 300, 175, 'none').replace('fill="none"', 'fill="none" style="stroke:#4fc04a;stroke-width:12"').replace('class="o"', 'class="n"') + circ(400, 300, 150, '#e9c48a') + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#a06a2a" stroke-width="3"/>' for r in (110, 70, 35))
    + T(570, 420, 'xylem: made inward', 's') + arrow(560, 400, 500, 380) + T(570, 150, 'phloem: made outward', 's') + arrow(560, 160, 500, 175) + T(160, 120, 'cambium (green)', 's') + arrow(210, 135, 265, 170) + T(160, 520, 'bark', 's'))
put(U4, 'term.37', title('plasmodesmata') + rect(40, 140, 300, 320, '#dff0c8', 14) + rect(460, 140, 300, 320, '#dff0c8', 14) + rect(340, 140, 120, 320, WALLC, 0) + ''.join(thin(340, y, 460, y, '#7ab648', 8) for y in (200, 260, 320, 380, 440)) + nucleus(150, 300, 30) + nucleus(650, 300, 30)
    + T(400, 110, 'thick wall', 's') + T(400, 520, 'thin threads of jelly pass through the wall', 's') + T(400, 555, 'and join the two cells', 's'))
put(U4, 'term.38', title('embolism') + rect(300, 85, 200, 440, '#8a5a2b', 10) + rect(330, 85, 140, 440, '#bfe3f5', 4) + ''.join(thin(335, y, 465, y, '#8fc9e8', 3) for y in (120, 170, 220, 400, 450, 500)) + circ(400, 300, 70, '#fffdf5') + circ(400, 300, 70, 'none') + arrow(400, 480, 400, 400) + T(180, 300, 'air bubble', 's') + arrow(230, 300, 325, 300)
    + T(620, 300, 'water stopped', 's') + T(620, 330, 'at the bubble', 's') + T(400, 570, 'one xylem pipe, blocked', 's'))
put(U4, 'term.39', title('starch') + '<path class="o" d="M80,360 Q60,200 190,150 Q320,120 360,260 Q390,380 280,430 Q140,460 80,360Z" fill="#f1dca0"/>' + ''.join(el(x, y, 14, 9, '#fff', r) for x, y, r in ((140, 270, 20), (200, 220, 50), (280, 260, 10), (230, 340, 80), (150, 370, 30))) + circ(590, 300, 170, '#fffdf5') + ''.join(rect(485 + 70 * (i % 3), 195 + 70 * (i // 3), 64, 64, '#f4e6c8', 6) for i in range(9))
    + ''.join(el(517 + 70 * (i % 3), 227 + 70 * (i // 3), 17, 12, '#fff', 20 * i) for i in range(9)) + arrow(380, 280, 410, 280) + T(220, 500, 'cut potato', 's') + T(590, 520, 'cells packed with starch grains', 's'))
put(U4, 'term.40', title('fossil') + '<path class="o" d="M40,150 L760,150 L760,500 L40,500Z" fill="#a4a8b2"/>' + leaf(190, 280, 100, 55, -15, '#8e929e') + ''.join(thin(140 + 20 * k, 280, 165 + 20 * k, 250, '#767a86', 3) for k in range(4)) + '<path class="o" d="M360,300 Q400,220 460,260 Q500,290 470,340 Q420,360 360,300Z" fill="#8e929e"/>' + ''.join(f'<path d="M{380+14*k},{300-8*k} q20,10 {10},{40}" fill="none" stroke="#767a86" stroke-width="3"/>' for k in range(4))
    + thin(560, 400, 700, 340, '#c9ced8', 14) + circ(550, 405, 18, '#c9ced8') + circ(710, 338, 16, '#c9ced8') + T(190, 400, 'leaf print', 's') + T(430, 400, 'shell print', 's') + T(630, 450, 'bone', 's') + T(400, 560, 'old living things, kept in stone', 's'))
put(U4, 'term.41', title('sunlight to sugar') + sun(120, 120, 34) + ''.join(thin(160 + k * 12, 150 + k * 12, 300 + k * 6, 290 + k * 10, '#f2c516', 8) for k in range(-2, 3, 2)) + leaf(400, 320, 140, 90, -10, '#4aa046') + arrow(540, 330, 620, 330) + rect(630, 300, 60, 60, '#fff', 6) + rect(645, 290, 60, 60, '#fff', 6) + thin(640, 310, 690, 310, '#cfe9f5', 4) + T(400, 450, 'leaf', 's') + T(650, 400, 'sugar', 's') + T(400, 530, 'sunlight energy ends up kept in sugar', 's'))
put(U4, 'term.42', title('pressure') + circ(200, 300, 110, '#f08aa8') + ''.join(arrow(*pol(200, 300, 60, a), *pol(200, 300, 100, a)) for a in range(0, 360, 60)) + T(200, 460, 'air pushes out', 's') + pcell(450, 190, 280, 220, True, .8) + ''.join(arrow(*pol(590, 300, 40, a), *pol(590, 300, 70, a)) if False else '' for a in range(0, 360, 60)) + ''.join(arrow(x, y, x + dx, y + dy) for x, y, dx, dy in ((590, 300, 0, -70), (590, 300, 0, 70), (590, 300, -100, 0), (590, 300, 100, 0))) + T(590, 460, 'water pushes out', 's') + T(400, 560, 'inside pushes against what holds it in', 's'))
put(U4, 'term.43', title('sugar') + leaf(180, 250, 120, 70, -15, '#4aa046') + rect(150, 270, 40, 40, '#fff', 4) + arrow(250, 330, 520, 340) + T(180, 400, 'leaf makes sugar', 's') + thin(600, 130, 600, 470, '#c0d048', 40) + thin(600, 130, 600, 470, '#7a9a28', 4) + leaf(600, 110, 70, 14, -60, GREEN) + leaf(600, 110, 70, 14, 60, GREEN) + drop(600, 485, 1, '#e9e4a0') + T(600, 550, 'sugarcane', 's').replace('600', '630'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
