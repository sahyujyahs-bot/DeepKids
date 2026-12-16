"""Code-drawn diagrams for Science units: sound, sky, plants, seeds and Earth (Level 5).
python3 app/build/drawings_py/l45_h239.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, arrow, INK
from l45_h4 import CREAM, RED, BLUE, GREEN, YEL, GREY, STEEL, rect, path, thin, T, title, sc, wl, wv, sun

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def arc_arrow(x, y): return f'<path class="o n" d="M{x-45},{y-30} A52,52 0 0 1 {x+40},{y-40}" marker-end="url(#a)"/>'

# ---------------- sound.waves ----------------
U = 'sci.sound.waves.L5'
put(U, 'expl.6', title('Speed, frequency, wavelength') + '<polygon class="o" points="400,110 220,420 580,420" fill="#fff"/>' + T(400, 290, 'speed', 't')
    + T(310, 380, 'frequency', 's') + T(490, 380, 'wavelength', 's') + thin(400, 335, 400, 420, INK, 3)
    + T(400, 480, 'speed = frequency x wavelength', 's') + wv(60, 180, 530, 14, 40, 0, BLUE, 5) + T(120, 570, 'sound', 's') + wv(620, 740, 530, 20, 120, 0, GREEN, 5) + T(680, 570, 'sea swell', 's'))
put(U, 'expl.11', title('Same pitch, longer waves in water') + rect(0, 330, 800, 270, '#7cc4ee', 0) + thin(0, 330, 800, 330, INK, 4)
    + wv(20, 400, 230, 22, 50, 0, RED, 5) + wv(400, 780, 440, 22, 110, 0, RED, 5) + T(200, 180, 'air: short waves', 's') + T(580, 520, 'water: long waves', 's')
    + rect(20, 270, 60, 120, '#4a4f66', 10) + circ(50, 330, 18, '#9aa0ab') + T(400, 580, '440 each second in both', 's'))
put(U, 'expl.13', title('Sound bends round corners, light does not') + rect(380, 110, 40, 150, '#8f8f98', 2) + rect(380, 340, 40, 150, '#8f8f98', 2)
    + ''.join(f'<path d="M{420+k*60},{300-k*45} A{60*k+10},{60*k+10} 0 0 1 {420+k*60},{300+k*45}" fill="none" stroke="{BLUE}" stroke-width="5"/>' for k in range(1, 4))
    + ''.join(wl([(40 + i, 300 + d + 8 * math.sin(i / 8)) for i in range(0, 340, 6)], BLUE, 4) for d in (-30, 0, 30))
    + T(200, 240, 'long sound waves', 's') + ''.join(thin(430, 300 + d, 760, 300 + d, '#f6c744', 5) for d in (-30, 0, 30)) + rect(600, 530, 150, 30, '#f6c744', 4)
    + T(660, 590, 'sharp patch of light', 's') + T(200, 340, '', 's'))
put(U, 'expl.16', title('A tsunami is slow near the shore') + '<path d="M0,230 L800,230 L800,330 L500,450 L0,450Z" fill="#7cc4ee"/>'
    + '<path class="o" d="M0,450 L500,450 L800,330 L800,600 L0,600Z" fill="#a9794a"/>'
    + wl([(i, 230 - 9 * math.sin(i / 55)) for i in range(0, 420, 6)], '#fff', 6) + wl([(i, 230 - 28 * abs(math.sin((i - 520) / 30))) for i in range(520, 790, 6)], '#fff', 6)
    + T(200, 150, 'long, low wave', 's') + T(200, 185, '700 km an hour', 't') + T(650, 140, 'short and tall', 's') + T(650, 175, 'slow', 't') + T(220, 400, 'deep ocean', 's') + T(400, 540, 'sea floor', 's'))
# ---------------- sound: music, pitch, vibration, doppler ----------------
U = 'sci.sound.music.L5'
put(U, 'expl.3', title('Tighter string, higher note') + rect(80, 120, 520, 60, '#c9a06a', 8) + circ(110, 150, 24, GREY) + thin(110, 150, 130, 130, INK, 6)
    + thin(134, 150, 600, 150, INK, 4) + arc_arrow(110, 150) + T(400, 230, 'tighter: higher', 't')
    + thin(130, 340, 700, 340, INK, 12) + T(400, 385, 'thick string: low', 's') + thin(130, 470, 700, 470, INK, 3) + T(400, 515, 'thin string: high', 's'))
put(U, 'expl.4', title('A shorter ruler shakes faster') + ''.join(
    rect(60, y, 150, 40, '#c9a06a', 4) + rect(200, y + 14, L, 10, STEEL, 2) + T(220, y - 14, f'{c} cm free', 's', 'start') + T(560, y + 28, lab, 's', 'start')
    for y, L, c, lab in ((110, 300, 20, '10 shakes a second'), (270, 150, 10, '40 shakes a second'), (430, 75, 5, '160 shakes a second'))))
U = 'sci.sound.volume-and-pitch.L5'
put(U, 'expl.0', title('Loud or quiet, high or low') + thin(400, 90, 400, 500, GREY, 3) + thin(60, 295, 740, 295, GREY, 3)
    + T(200, 150, 'mosquito', 't') + T(600, 150, 'pressure cooker', 't') + T(200, 340, 'purring cat', 't') + T(600, 340, 'chenda drum', 't')
    + T(200, 190, 'high, quiet', 's') + T(600, 190, 'high, loud', 's') + T(200, 380, 'low, quiet', 's') + T(600, 380, 'low, loud', 's')
    + T(400, 560, 'quiet to loud', 's') + arrow(220, 530, 580, 530))

# ---------------- sky ----------------
def lit_ball(cx, cy, r, f, lit='#fff3b8', dark='#4a4f66'):
    rr = abs(1 - 2 * f) * r
    b = circ(cx, cy, r, dark)
    if f > 0: b += f'<path d="M{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r} A{rr:.1f},{r} 0 0 {1 if f >= .5 else 0} {cx},{cy-r}Z" fill="{lit}"/>'
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
def eye(x, y): return el(x, y, 34, 20, '#fff') + circ(x, y, 12, '#4aa3df') + dot(x, y, 5)

U = 'sci.sky.moon-phases.L5'
put(U, 'expl.2', title('Seven balls, seven shares of light') + ''.join(
    lit_ball(*[round(v) for v in (400 + 290 * math.sin(math.radians(a)), 440 - 250 * math.cos(math.radians(a)) + 40)], 36, f / 100) + T(round(400 + 290 * math.sin(math.radians(a))), round(440 - 250 * math.cos(math.radians(a)) + 40) + 66, f'{f}%', 's')
    for a, f in ((-80, 0), (-53, 7), (-27, 25), (0, 50), (27, 75), (53, 93), (80, 100)))
    + eye(400, 500) + T(400, 560, 'the viewer', 's'))
U = 'sci.sky.moons-asteroids-comets.L5'
put(U, 'expl.13', title('Big crashes are rare') + ''.join(
    rect(14 + k * 196, 400 - k * 90, 184, 90 + k * 90 + 100, c, 6) + T(106 + k * 196, 365 - k * 90 + 30, a, 's') + T(106 + k * 196, 400 - k * 90 + 40, b, 's')
    for k, (a, b, c) in enumerate((('sand grain', 'every second', '#f6e3b0'), ('football rock', 'every few days', '#f4c9a0'), ('house rock', 'every few decades', '#e8a98a'), ('mountain rock', 'crores of years', '#d98a7a')))))
U = 'sci.sky.solar-system.L5'
put(U, 'expl.5', title('Small bodies are lumpy, big ones round') + ''.join(shp for shp in (
    el(90, 340, 50, 20, '#b8a48a', -20) + T(90, 440, 'Eros', 's'),
    el(260, 330, 54, 40, '#a89888', 15) + circ(240, 320, 7, '#8a7a6a') + T(260, 440, 'Phobos', 's'),
    '<path class="o" d="M390,300 Q430,280 465,310 Q480,345 455,375 Q420,390 395,370 Q375,335 390,300Z" fill="#cdbba0"/>' + T(430, 440, 'Vesta', 's'),
    circ(545, 340, 46, '#a89c8a') + circ(532, 328, 8, '#8a7a6a') + T(545, 440, 'Ceres', 's'),
    circ(690, 340, 62, '#d9b99b') + T(690, 440, 'Pluto', 's'))) + T(400, 520, 'small', 's', 'start').replace('x="400"', 'x="40"') + arrow(120, 500, 680, 500) + T(740, 530, 'large', 's'))
U = 'sci.sky.birth-of-solar-system.L5'
put(U, 'expl.12', title('From dust to a lumpy body') + ''.join(circ(60 + k * 4, 300 + k * 6, 2, '#a89888') for k in range(0)) + ''.join(
    dot(70 + (k % 4) * 14, 330 + (k // 4) * 12, 3, '#8a7a6a') for k in range(12)) + T(100, 440, 'fine dust', 's')
    + ''.join(circ(230 + dx, 330 + dy, 14, '#d4c4a8') for dx, dy in ((0, 0), (22, 10), (8, -20))) + T(235, 440, 'crumbs', 's')
    + ''.join(circ(370 + dx, 330 + dy, 10, '#9a8a78') for dx, dy in ((0, 0), (26, -8), (14, 20))) + T(385, 440, 'pebbles', 's')
    + ''.join(circ(500 + dx, 330 + dy, 9, '#9a8a78') for dx, dy in ((0, 0), (20, 10), (-18, 14), (10, -22), (-10, -16), (26, -18))) + ''.join(thin(500 + 60 * math.cos(a), 330 + 60 * math.sin(a), 500 + 40 * math.cos(a), 330 + 40 * math.sin(a), INK, 3) for a in (0, 1.5, 3, 4.5)) + T(520, 440, 'a swarm', 's')
    + '<path class="o" d="M665,290 Q700,270 735,295 Q755,335 725,365 Q690,380 665,355 Q645,320 665,290Z" fill="#8a7a6a"/>' + T(700, 440, '10 km body', 's') + arrow(120, 500, 680, 500) + T(400, 540, 'grows over time', 's'))
U = 'sci.sky.moon-phases.L5'
put(U, 'expl.9', title('Why eclipses are rare') + el(400, 320, 300, 70, 'none', 0, f'style="stroke:{BLUE};stroke-width:6"') + el(400, 320, 300, 70, 'none', -12, f'style="stroke:{GREY};stroke-width:6"')
    + circ(400, 320, 36, '#4aa3df') + T(400, 328, 'Earth', 's') + dot(104, 350, 10, RED) + T(104, 395, 'crossing point', 's') + dot(696, 290, 10, RED)
    + circ(560, 232, 22, '#fff3b8') + T(560, 192, 'above the line: no eclipse', 's') + circ(696, 290, 22, '#fff3b8') + T(640, 420, 'on the line: eclipse', 's')
    + T(150, 150, 'Earth path', 's', 'start') + T(150, 480, 'Moon path', 's', 'start'))
put(U, 'expl.11', title("Earth's shadow is round and big") + '<defs><clipPath id="mc"><circle cx="330" cy="320" r="130"/></clipPath></defs>' + circ(330, 320, 130, '#fff3b8')
    + '<circle cx="2" cy="320" r="338" fill="#4a4f66" clip-path="url(#mc)"/>' + circ(330, 320, 130, 'none') + circ(2, 320, 338, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="10 8" opacity=".6"')
    + T(330, 500, 'the Moon', 's') + T(400, 570, 'the shadow circle is about 2.6 times wider than the Moon', 's'))
U = 'sci.sky.stars-and-galaxies.L5'
put(U, 'expl.4', title('Stars come in very different sizes') + circ(70, 400, 12, RED) + T(70, 480, 'red dwarf', 's') + circ(185, 400, 26, '#ffd84a') + T(185, 480, 'the Sun', 's') + circ(300, 400, 44, '#cfe9f7') + T(300, 480, 'Sirius', 's')
    + circ(520, 330, 180, '#e8593b') + circ(520, 330, 72, 'none').replace('fill="none"', 'fill="none" stroke="#fff6e0" stroke-dasharray="9 7" stroke-width="5"') + T(520, 340, 'Mars orbit', 's') + T(520, 560, 'Betelgeuse', 's'))
U = 'sci.sky.the-sun.L5'
U = 'sci.sky.other-worlds.L5'
put(U, 'expl.19', title('Mars as it is, and as we imagine it') + circ(210, 310, 120, '#d9663c') + circ(170, 270, 22, '#b8502e') + circ(240, 350, 16, '#b8502e') + circ(250, 260, 10, '#b8502e') + T(210, 480, 'Mars today', 's')
    + circ(590, 310, 120, '#d9663c').replace('fill="#d9663c"', 'fill="#d9663c" opacity=".55"') + f'<ellipse cx="560" cy="330" rx="40" ry="22" fill="{BLUE}" opacity=".7"/><ellipse cx="630" cy="280" rx="30" ry="16" fill="{BLUE}" opacity=".7"/>'
    + circ(590, 310, 134, 'none').replace('fill="none"', 'fill="none" stroke="#4aa3df" stroke-width="8" opacity=".5"') + T(590, 480, 'a guess: thin air, small seas', 's') + T(400, 330, '?', 't').replace('font', 'font') + T(400, 320, '', 's'))
put(U, 'expl.16', title('Seven worlds round one small red star') + circ(80, 300, 50, '#e8593b') + ''.join(
    (circ(190 + k * 85, 300, 20, '#c9a28a') if k < 2 else circ(190 + k * 85, 300, 20, 'none').replace('fill="none"', f'fill="none" stroke="{GREY}" stroke-width="4"')) for k in range(7))
    + ''.join(T(190 + k * 85, 312, '?', 's') for k in range(2, 7)) + ''.join(path(f'M{180 + k * 85},{292} L{190 + k * 85},{302} L{184 + k * 85},{314}', 'none', 3) for k in range(2))
    + ''.join(f'<path d="M{170 + k * 85},{280} A24,24 0 0 0 {170 + k * 85},{320}" fill="none" stroke="#ffd84a" stroke-width="6"/>' for k in range(2)) + T(235, 380, 'bare, cracked rock', 's') + T(500, 380, 'not yet known', 's'))
put(U, 'expl.17', title('A dip in starlight') + circ(250, 220, 90, '#8fa4c0') + circ(560, 240, 40, '#e8593b')
    + ''.join(rect(60 + k * 6, 430, 6, 70, f'hsl({280 - k * 280 / 110:.0f},70%,60%)', 0) for k in range(110)) + '<ellipse cx="430" cy="465" rx="14" ry="48" fill="none" stroke="#1f2440" stroke-width="5"/>' + T(430, 570, '?', 't') + T(430, 410, 'a small dip: what is it?', 's'))

# ---------------- plants, seeds, Earth ----------------
LEAF = '#5fae4a'
def leaf_shape(cx, cy, s=1, f=LEAF): return sc(el(0, 0, 90, 55, f, -20) + thin(-80, 20, 80, -20, INK, 3) + thin(0, 0, 25, 30, INK, 2), cx, cy, s)
U = 'sci.plants.photosynthesis.L5'
fills = ((18, 'dusk'), (9, 'midnight'), (2, 'dawn'))
put(U, 'expl.5', title('Starch builds by day, and is used at night') + ''.join(
    leaf_shape(140 + k * 260, 290, 1.1, '#9fd08a') + ''.join(dot(int(80 + k * 260 + (i * 37) % 120), int(250 + (i * 23) % 80), 7, '#2a2f45') for i in range(n)) + T(140 + k * 260, 400, lab, 't')
    for k, (n, lab) in enumerate(fills)) + circ(660, 110, 30, '#fff3b8') + circ(676, 100, 26, CREAM) + arrow(250, 110, 560, 110) + T(400, 520, 'dark dots = starch grains', 's'))
U = 'sci.plants.inside-plants.L5'
put(U, 'expl.8', title('Layers of a tree trunk') + circ(260, 320, 190, '#6b4a3a') + circ(260, 320, 170, '#e8d2a6') + circ(260, 320, 120, '#c9a06a') + f'<circle cx="260" cy="320" r="128" fill="none" stroke="#7ab648" stroke-width="9"/>'
    + circ(260, 320, 60, '#a9794a') + ''.join(thin(px, 320, 515, y, INK, 3) + dot(px, 320, 6) + T(525, y + 7, lab, 's', 'start') for px, y, lab in ((270, 120, 'heartwood'), (340, 200, 'sapwood'), (384, 280, 'cambium: thin, bright'), (410, 360, 'inner bark'), (440, 440, 'outer bark')))
    )
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L5'
put(U, 'expl.2', title('A germination test') + rect(60, 100, 380, 380, '#f0e6d0', 10) + ''.join(
    el(120 + c * 70, 160 + r * 80, 18, 12, '#d9a45a') + (thin(120 + c * 70, 172 + r * 80, 120 + c * 70, 205 + r * 80, '#fff', 5) if not (r * 5 + c in (3, 17)) else '') for r in range(4) for c in range(5))
    + rect(500, 160, 240, 260, '#fff', 8) + T(620, 230, '18 out of 20', 's') + T(620, 280, '18 / 20 = 90%', 't') + T(620, 330, '90 in every 100', 's') + T(250, 540, '20 seeds, 4 rows of 5', 's'))
def seed_dot(x, y, r=7, f='#8b5a2b'): return el(x, y, r, r * .7, f)
def dandelion(x, y, s=1, open_=True):
    b = thin(0, 0, 0, 160, GREEN, 8)
    n = 16 if open_ else 0
    if open_:
        for k in range(n):
            a = -math.pi / 2 + (k - 7.5) / 8 * 1.5
            b += thin(0, 0, math.cos(a) * 70, math.sin(a) * 70, INK, 2) + circ(round(math.cos(a) * 72), round(math.sin(a) * 72), 7, '#fff')
    else:
        b += el(0, -30, 18, 40, '#fff')
        b += f'<path class="o" d="M-18,-5 L18,-5 L0,-70Z" fill="#fff"/>'
    return sc(b + circ(0, 0, 10, '#8b5a2b'), x, y, s)
U = 'sci.seeds-and-life-cycles.seed-dispersal.L5'
put(U, 'expl.6', title('Most seeds land close, few go far') + thin(60, 500, 740, 500, INK, 5) + ''.join(
    ''.join(seed_dot(200 + k * 70, 485 - j * 26, 11) for j in range(max(h, 1))) for k, h in enumerate((7, 5, 3, 2, 1, 1, 1, 0)))
    + sc(thin(0, 0, 0, -120, '#6b4a3a', 20) + el(0, -150, 60, 48, GREEN), 70, 500, 1)
    + T(130, 560, 'near the tree', 's') + T(700, 560, 'very far', 's') + arrow(200, 570, 600, 570))
put(U, 'expl.13', title('One seed head, two kinds of weather') + sun(150, 120, 26) + dandelion(220, 320, 1.0, True) + T(220, 560, 'dry: opens, seeds fly', 's')
    + f'<g>{el(580, 130, 70, 36, "#9aa0ab")}</g>' + ''.join(thin(540 + k * 20, 175, 534 + k * 20, 200, BLUE, 4) for k in range(5)) + dandelion(590, 330, 1.0, False) + T(590, 560, 'wet: closes tight', 's'))
U = 'sci.planet-earth.soil-and-crops.L5'
put(U, 'expl.10', title('Sow at the right depth') + rect(0, 240, 800, 360, '#a9794a', 0) + thin(0, 240, 800, 240, INK, 4) + ''.join(thin(x, 240, x, 260, '#6b4a3a', 3) for x in range(10, 800, 40))
    + seed_dot(130, 520, 14) + path('M130,506 Q120,420 135,350', 'none', 6, '#e8e0b0') + T(130, 565, 'too deep: weak, pale', 's')
    + seed_dot(400, 232, 14) + el(480, 150, 34, 18, '#6b6b78') + poly([(512, 146), (540, 154), (512, 160)], YEL) + el(470, 140, 18, 8, '#4a4f66', -20) + dot(496, 144, 3, '#fff') + T(400, 565, 'on top: birds eat it', 's')
    + seed_dot(670, 340, 14) + path('M670,326 Q664,270 672,200', 'none', 7, GREEN) + el(700, 200, 28, 14, GREEN) + path('M670,354 Q676,400 660,430', 'none', 5, '#e8e0b0') + T(670, 565, 'right depth: strong', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
