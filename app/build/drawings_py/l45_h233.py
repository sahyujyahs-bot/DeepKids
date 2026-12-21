"""Code-drawn diagrams for Science units on the sky, sound, space-time and states of matter (level 4).
python3 app/build/drawings_py/l45_h233.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, WATER = (
    '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#7cc4ee')
NIGHT = '#1f2440'
LB, MP, SS = 'sci.sky.life-beyond-earth.L4', 'sci.sky.moon-phases.L4', 'sci.sky.solar-system.L4'
SG, SM, SU = 'sci.sky.stars-and-galaxies.L4', 'sci.sky.sun-moon-stars.L4', 'sci.sky.the-sun.L4'
SW, SH, SMU, SMV = 'sci.sound.waves.L4', 'sci.sound.hearing.L4', 'sci.sound.music.L4', 'sci.sound.sound-moves.L4'
ST, SP = 'sci.space-time.space.L4', 'sci.space-time.time.L4'
PA, LQ, FL = 'sci.states.particles.L4', 'sci.states.liquids-up-close.L4', 'sci.states.floating-and-sinking.L4'
DI, EV, EX, ME, PL = ('sci.states.dissolving.L4', 'sci.states.evaporation-and-condensation.L4', 'sci.states.expanding-when-hot.L4',
                      'sci.states.melting-and-solidifying.L4', 'sci.states.plasma.L4')


def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TW(x, y, s, a='middle', c='s'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" style="fill:#fff6e0;stroke:#1f2440">{s}</text>'
def title(s): return T(400, 52, s, 't')
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def therm(x, y, h, frac, col=RED):
    b = rect(x - 12, y, 24, h, '#fff', 12) + circ(x, y + h + 14, 24, col) + rect(x - 6, y + h * (1 - frac), 12, h * frac + 10, col, 4, 'style="stroke-width:0"')
    return b + f'<rect class="o n" x="{x - 12}" y="{y}" width="24" height="{h}" rx="12"/>' + circ(x, y + h + 14, 24, col)
def glass(x, y, w, h, fill=None, lvl=None, f='#eaf6fb'):
    b = f'<path d="M{x},{y} L{x + w},{y} L{x + w - 10},{y + h} L{x + 10},{y + h}Z" fill="{f}"/>'
    if fill:
        ly = lvl if lvl is not None else y + h * .25; k = (ly - y) / h * 10
        b += f'<path d="M{x + k:.0f},{ly:.0f} L{x + w - k:.0f},{ly:.0f} L{x + w - 10},{y + h} L{x + 10},{y + h}Z" fill="{fill}"/>'
    return b + f'<path class="o n" d="M{x},{y} L{x + 10},{y + h} L{x + w - 10},{y + h} L{x + w},{y}"/>'
def zoom(cx, cy, r, f='#fffdf5'): return circ(cx, cy, r, f)
def pack(cx, cy, R, r, gap=0, jitter=0, seed=1, rows=True):
    rnd, pts = random.Random(seed), []
    step = 2 * r + gap
    for j in range(-int(R / step) - 1, int(R / step) + 2):
        for i in range(-int(R / step) - 1, int(R / step) + 2):
            x, y = cx + i * step + (step / 2 if rows and j % 2 else 0), cy + j * step * (.87 if rows else 1)
            x += rnd.uniform(-jitter, jitter); y += rnd.uniform(-jitter, jitter)
            if math.hypot(x - cx, y - cy) < R - r - 4: pts.append((x, y))
    return pts
def balls(pts, r, f=BLUE): return ''.join(circ(round(x), round(y), r, f) for x, y in pts)
def jig(x, y, r): return f'<path d="M{x - r - 3},{y - 8} q-7,8 0,16 M{x + r + 3},{y - 8} q7,8 0,16" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
def ar(x1, y1, x2, y2, col=INK, w=3):
    a = math.atan2(y2 - y1, x2 - x1); L = 11 + w
    h = ' '.join(f'{x2 - L * math.cos(a + d):.0f},{y2 - L * math.sin(a + d):.0f}' for d in (.45, -.45))
    return thin(x1, y1, x2 - 3 * math.cos(a), y2 - 3 * math.sin(a), col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {h}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def tadpole(x, y, rot=0, col=ORG, s=1):
    return g(circ(0, 0, 12, col) + f'<path d="M0,12 q-8,14 0,26 q8,12 0,24" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>', x, y, s, rot)
def bar(x, base, w, h, f, label=None, val=None):
    b = rect(x, base - h, w, h, f, 3)
    if label: b += T(x + w / 2, base + 26, label, 's')
    if val is not None: b += T(x + w / 2, base - h - 10, val, 's')
    return b

# ================= states of matter: particles =================
put(PA, 'expl.1', title('Solid: held in rows, jiggling') + zoom(400, 320, 230) + balls(pack(400, 320, 230, 20, 12), 20, BLUE)
    + ''.join(jig(x, y, 20) for x, y in pack(400, 320, 230, 20, 12)) + T(400, 575, 'each one stays in its place', 's'))
put(PA, 'expl.2', title('Liquid: close, but sliding past') + zoom(400, 320, 230) + balls(pack(400, 320, 230, 22, 4, 6, 5, False), 22, BLUE)
    + ''.join(ar(x, y, x + 46, y - 12, RED) for x, y in pack(400, 320, 230, 22, 4, 6, 5, False)[::5]) + T(400, 575, 'they touch, and slide over each other', 's'))
put(PA, 'expl.3', title('Gas: far apart, flying fast') + zoom(400, 320, 230) + ''.join(
    circ(x, y, 16, BLUE) + ar(x, y, x + dx * 1.5, y + dy * 1.5, RED) for x, y, dx, dy in ((300, 230, 60, -30), (470, 250, -70, 40), (520, 380, 50, 55), (360, 420, -60, -30), (420, 330, 40, -70), (310, 340, -50, 20), (470, 180, 20, -40)))
    + T(400, 575, 'mostly empty space between them', 's'))
def tiny(cx, cy, kind, seed):
    if kind == 'solid': pts = pack(cx, cy, 108, 11, 3, 0)
    elif kind == 'liquid': pts = pack(cx, cy, 108, 11, 3, 4, seed, False)
    else: pts = [(cx + dx, cy + dy) for dx, dy in ((-60, -50), (40, -70), (65, 20), (-30, 55), (10, -5), (-75, 10))]
    return zoom(cx, cy, 115) + balls(pts, 11, BLUE)
put(PA, 'expl.5', title('The same water, three ways') + tiny(140, 290, 'solid', 0) + tiny(400, 290, 'liquid', 4) + tiny(660, 290, 'gas', 0)
    + T(140, 450, 'ice', 't') + T(400, 450, 'water', 't') + T(660, 450, 'steam', 't') + T(140, 490, 'rows', 's') + T(400, 490, 'jumbled, close', 's') + T(660, 490, 'far apart', 's'))
rnd7 = random.Random(8)
air7 = [(rnd7.randint(70, 730), rnd7.randint(120, 520)) for _ in range(60)]
zig = [(90, 470), (170, 400), (230, 450), (300, 360), (370, 410), (440, 300), (520, 360), (590, 250), (660, 300), (720, 190)]
put(PA, 'expl.7', title('A smell travels by zigzag') + rect(40, 100, 720, 440, '#fffdf5', 12) + ''.join(circ(x, y, 9, '#d8dde6') for x, y in air7)
    + wl(zig, '#c0392b', 5) + circ(90, 470, 16, '#c0392b') + circ(720, 190, 16, '#c0392b') + T(160, 520, 'a smell particle', 's', 'start') + T(400, 580, 'it bumps into many air particles on its way', 's'))
put(PA, 'expl.9', title('An atom is mostly empty space') + f'<ellipse class="o" cx="400" cy="320" rx="330" ry="215" fill="#8fd16a"/><ellipse class="o n" cx="400" cy="320" rx="285" ry="180" style="stroke-dasharray:10 8;stroke-width:3"/>'
    + circ(400, 320, 6, '#d99a00') + ''.join(circ(round(400 + 285 * math.cos(a)), round(320 + 180 * math.sin(a)), 10, BLUE) for a in (0.4, 2.3, 4.2))
    + T(400, 380, 'nucleus: a mustard seed', 's') + thin(400, 360, 400, 330, INK, 2) + T(400, 235, 'electrons: far out at the edge', 's') + T(400, 580, 'not to scale: really even emptier', 's'))

# ================= liquids up close =================
LIQ = pack(400, 320, 230, 22, 4, 6, 5, False)
put(LQ, 'expl.0', title('Inside a liquid') + zoom(400, 320, 230) + balls(LIQ, 22, BLUE)
    + ''.join(ar(x - 10, y - 6, x + 38, y + 10, RED) for x, y in LIQ[1::6]) + T(400, 575, 'touching, jumbled, always sliding', 's'))
JETS = ((0, -1), (0, 1), (1, 0), (-1, 0))
put(LQ, 'expl.2', title('Water pushes out in every direction') + circ(400, 310, 95, '#eaf6fb') + circ(400, 310, 78, WATER)
    + ''.join(ar(400 + dx * 95, 310 + dy * 95, 400 + dx * 230, 310 + dy * 230, BLUE, 7) for dx, dy in JETS) + ''.join(circ(round(400 + dx * 95), round(310 + dy * 95), 7, '#fff') for dx, dy in JETS)
    + T(400, 565, 'seen from above: four holes, four equal jets', 's'))
def tank(x, y, w, h, top): return rect(x, y, w, h, '#eaf6fb', 6) + rect(x + 4, top, w - 8, y + h - top - 4, WATER, 3, 'style="stroke-width:0"')
put(LQ, 'expl.3', title('Deeper water pushes harder') + tank(200, 90, 300, 440, 114) + ''.join(ar(500, y, 525 + k * 22, y, RED, 6) for k, y in enumerate((150, 220, 290, 360, 430, 500)))
    + T(130, 130, 'top', 's') + T(130, 500, 'bottom', 's') + T(690, 300, 'push grows', 's') + T(690, 330, 'with depth', 's'))
put(LQ, 'expl.4', title('Same depth, same push') + rect(120, 130, 70, 400, '#eaf6fb', 4) + rect(124, 190, 62, 336, WATER, 2, 'style="stroke-width:0"') + rect(330, 130, 340, 400, '#eaf6fb', 4) + rect(334, 190, 332, 336, WATER, 2, 'style="stroke-width:0"')
    + thin(100, 190, 700, 190, INK, 3) + ar(155, 560, 155, 535, RED, 8) + ar(500, 560, 500, 535, RED, 8) + T(400, 592, 'the same push on the bottom of both', 's') + T(155, 108, 'thin tube', 's') + T(500, 108, 'wide tank', 's') + T(400, 330, 'same water height', 's'))
put(LQ, 'expl.5', title('Water finds its own level') + f'<polygon class="o" points="180,170 320,170 262,260 238,260" fill="#eaf6fb"/><polygon points="206,210 294,210 262,260 238,260" fill="{WATER}"/>'
    + '<path d="M250,255 L250,470 Q250,520 300,520 L500,520 Q550,520 550,470 L550,210" fill="none" stroke="#1f2440" stroke-width="30" stroke-linecap="round"/>'
    + f'<path d="M250,255 L250,470 Q250,520 300,520 L500,520 Q550,520 550,470 L550,210" fill="none" stroke="{WATER}" stroke-width="18" stroke-linecap="round"/>'
    + dashed([(140, 210), (660, 210)]) + T(250, 140, 'wide end', 's') + T(620, 150, 'thin end', 's') + T(400, 575, 'same height in both ends', 's'))
put(LQ, 'expl.7', title('A dam is thick at the bottom') + f'<polygon points="0,120 250,120 250,520 0,520" fill="{WATER}"/>' + f'<polygon class="o" points="250,120 310,120 400,520 250,520" fill="{STEEL}"/>' + ground(520)
    + ''.join(ar(250 - 40 - k * 26, y, 250, y, RED, 5) for k, y in enumerate((170, 250, 330, 410, 490))) + T(560, 180, 'thin at the top', 's') + T(560, 460, 'thick at the bottom', 's')
    + T(120, 100, 'water pushes the wall', 's'))
def syr(x, y, w, h): return rect(x, y, w, h, '#eaf6fb', 4) + rect(x + 3, y + 40, w - 6, h - 43, WATER, 2, 'style="stroke-width:0"')
HOSE = 'M135,460 Q135,520 250,520 L575,520 L575,460'
put(LQ, 'expl.8', title('Pressure passes through a liquid') + syr(100, 300, 70, 160) + rect(90, 250, 90, 22, GREY, 5) + thin(135, 272, 135, 330, INK, 8) + syr(480, 250, 190, 210) + rect(470, 200, 210, 24, GREY, 5) + thin(575, 224, 575, 300, INK, 10)
    + f'<path d="{HOSE}" fill="none" stroke="#1f2440" stroke-width="36" stroke-linecap="round"/><path d="{HOSE}" fill="none" stroke="{WATER}" stroke-width="26" stroke-linecap="round"/>'
    + ar(135, 170, 135, 245, RED, 4) + T(135, 140, 'small push', 's') + ar(575, 120, 575, 195, RED, 9) + T(575, 95, 'big push', 's') + T(400, 580, 'a small piston pushes, a wide piston pushes harder', 's'))

# ================= floating and sinking =================
def boat_shape(x, y, f='#c9ced8'): return f'<path class="o" d="M{x - 90},{y} L{x + 90},{y} L{x + 60},{y + 80} L{x - 60},{y + 80}Z" fill="{f}"/>'
put(FL, 'expl.0', title('A boat pushes water aside') + rect(130, 200, 400, 320, '#eaf6fb', 6) + rect(134, 300, 392, 216, WATER, 4, 'style="stroke-width:0"')
    + boat_shape(330, 250) + f'<path d="M259,300 L401,300 L390,330 L270,330Z" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>' + thin(134, 300, 526, 300, INK, 3)
    + ar(600, 420, 405, 320, RED, 4) + T(660, 400, 'water pushed', 's') + T(660, 428, 'aside', 's') + T(330, 570, 'it weighs as much as the boat', 's'))
dens = (('cork', .24, '#d8a86a'), ('wood', .6, '#b98a54'), ('oil', .9, '#f2d24a'), ('ice', .92, '#cfe9f7'), ('water', 1, WATER), ('aluminium', 2.7, STEEL), ('iron', 7.9, '#6b6f80'))
base, k = 520, 36
put(FL, 'expl.1', title('Density: heavier or lighter than water?') + thin(60, base - k, 740, base - k, RED, 4) + T(60, base - k - 12, 'water = 1', 's', 'start')
    + ''.join(bar(80 + i * 92, base, 68, max(v * k, 6), c) + T(114 + i * 92, base + 30, n, 's') + T(114 + i * 92, base - max(v * k, 6) - 10, str(v), 's') for i, (n, v, c) in enumerate(dens))
    + T(250, 430, 'floats: below the line', 's') + T(480, 330, 'sinks: above the line', 's') + thin(60, base, 740, base, INK, 3))
put(FL, 'expl.2', title('Floating: two pushes cancel') + rect(60, 310, 680, 220, WATER, 8) + boat_shape(400, 270) + ar(400, 130, 400, 250, RED, 8) + ar(400, 500, 400, 365, BLUE, 8) + T(500, 180, 'weight (down)', 's', 'start') + T(500, 470, 'upthrust (up)', 's', 'start') + T(400, 580, 'equal, so the boat stays afloat', 's'))
put(FL, 'expl.3', title('Steel sinks, a steel boat floats') + rect(40, 200, 340, 340, WATER, 8) + rect(60, 360, 90, 90, '#6b6f80', 4) + ar(105, 470, 105, 500, RED, 5).replace('y2="500"', 'y2="510"')
    + rect(420, 200, 340, 340, WATER, 8) + f'<path class="o" d="M490,300 L700,300 L670,380 L520,380Z" fill="#6b6f80"/><path d="M520,300 L670,300 L650,360 L540,360Z" fill="#eaf6fb"/>' + T(595, 340, 'air', 's') + T(210, 250, 'solid block', 's') + T(590, 250, 'hollow boat', 's')
    + T(210, 575, 'sinks', 't') + T(590, 575, 'floats', 't'))
put(FL, 'expl.4', title('Salt water holds things up') + glass(60, 170, 300, 360, WATER, 250) + el(210, 470, 55, 36, '#b98a54', 10) + T(210, 140, 'plain water', 't') + T(210, 570, 'potato sinks', 's')
    + glass(440, 170, 300, 360, '#9ad0ea', 250) + el(590, 262, 55, 36, '#b98a54', 10) + ''.join(dot(470 + (k * 53) % 250, 300 + (k * 37) % 190, 4, '#fff') for k in range(16)) + T(590, 140, 'very salty water', 't') + T(590, 570, 'potato floats', 's'))
put(FL, 'expl.6', title('Liquids stack by density') + glass(250, 110, 300, 420, None) + f'<path d="M270,380 L530,380 L541,520 L259,520Z" fill="#8a4a1a"/>' + f'<path d="M258,250 L542,250 L530,380 L270,380Z" fill="#f2d24a" opacity=".85"/>'
    + f'<path d="M250,110 L550,110 L542,250 L258,250Z" fill="#fffbe8"/>' + f'<path class="o n" d="M250,110 L260,520 L540,520 L550,110"/>' + T(680, 450, 'syrup', 's', 'start') + T(680, 320, 'water', 's', 'start') + T(680, 190, 'oil', 's', 'start')
    + T(190, 450, 'heaviest', 's') + T(190, 190, 'lightest', 's') + ar(190, 210, 190, 420, INK, 3))
put(FL, 'expl.9', title('A hydrometer floats higher in salty water') + rect(40, 200, 330, 330, '#d8ecf6', 8) + rect(44, 300, 322, 226, WATER, 4, 'style="stroke-width:0"')
    + rect(185, 120, 30, 280, '#fff', 12) + circ(200, 410, 26, '#6b6f80') + ''.join(thin(185, 150 + j * 25, 200, 150 + j * 25, INK, 2.5) for j in range(9)) + rect(430, 200, 330, 330, '#d8ecf6', 8) + rect(434, 300, 322, 226, '#9ad0ea', 4, 'style="stroke-width:0"')
    + rect(585, 90, 30, 280, '#fff', 12) + circ(600, 380, 26, '#6b6f80') + ''.join(thin(585, 120 + j * 25, 600, 120 + j * 25, INK, 2.5) for j in range(9)) + T(205, 570, 'plain water: sits lower', 's') + T(595, 570, 'salty water: sits higher', 's'))

# ================= dissolving, evaporation, heat, melting =================
def cup(x, y, w, h, fill=WATER): return f'<path d="M{x},{y} L{x + w},{y} L{x + w - 8},{y + h} L{x + 8},{y + h}Z" fill="{fill}"/><path class="o n" d="M{x},{y} L{x + 8},{y + h} L{x + w - 8},{y + h} L{x + w},{y}"/>'
put(DI, 'expl.1', title('The same salt, crowded or spread out') + cup(70, 330, 160, 120) + circ(120, 400, 9, '#fff') + circ(160, 395, 9, '#fff') + T(150, 500, 'small cup: crowded', 's')
    + cup(380, 150, 340, 300) + circ(480, 390, 9, '#fff') + circ(620, 300, 9, '#fff') + T(550, 500, 'big tumbler: spread out', 's') + T(400, 575, 'two pinches of salt in each', 's'))
def gl(x, fill, beam, mud, label):
    b = glass(x, 190, 170, 270, fill, 220) + rect(x - 48, 285, 36, 50, GREY, 6)
    if mud: b += f'<path d="M{x + 18},{440} L{x + 152},{440} L{x + 150},{458} L{x + 20},{458}Z" fill="#8a6a3a"/>'
    if beam: b += f'<polygon points="{x - 12},{300} {x + 170},{285} {x + 170},{335} {x - 12},{320}" fill="#fff6b0" opacity=".8"/>'
    return b + T(x + 85, 510, label, 's')
put(DI, 'expl.2', title('Torch test: is it dissolved?') + gl(85, '#cfe9f7', False, False, 'salt water: no beam') + gl(325, '#b89a6a', True, True, 'muddy: beam, mud') + gl(565, '#fffdf5', True, False, 'milk: beam, no mud'))
put(DI, 'expl.9', title('The skin of a cell') + rect(0, 70, 800, 125, SKY, 0, 'style="stroke-width:0"') + rect(0, 405, 800, 125, SKY, 0, 'style="stroke-width:0"')
    + ''.join(tadpole(40 + i * 56, 210, 0) for i in range(14)) + ''.join(tadpole(40 + i * 56, 390, 180) for i in range(14)) + T(400, 140, 'water outside', 's') + T(400, 480, 'water inside the cell', 's') + T(400, 310, 'tails keep away from water', 's') + T(400, 575, 'heads face the water on both sides', 's'))
# evaporation and condensation
def surf(cx, n, esc, f):
    b = rect(cx - 110, 360, 220, 160, f, 6)
    for i in range(10): b += circ(cx - 90 + i * 20, 380 + (i % 2) * 20, 9, '#fff') + circ(cx - 80 + i * 20, 440 + (i % 2) * 20, 9, '#fff')
    for i in range(esc): b += circ(cx - 70 + i * 28, 320 - (i % 3) * 50, 9, '#fff') + ar(cx - 70 + i * 28, 335 - (i % 3) * 50 + 0, cx - 70 + i * 28, 280 - (i % 3) * 50 - 20, RED, 3)
    return b
put(EV, 'expl.0', title('Which liquid escapes fastest?') + surf(140, 0, 6, '#f6c0d4') + surf(400, 0, 2, WATER) + surf(660, 0, 0, '#f2d24a') + T(140, 565, 'alcohol: many', 's') + T(400, 565, 'water: a few', 's') + T(660, 565, 'oil: almost none', 's'))
vap = ((10, 9.4), (20, 17.3), (30, 30.4), (40, 51.1))
put(EV, 'expl.4', title('Warm air carries more water vapour') + thin(100, 510, 720, 510, INK, 3) + ''.join(bar(140 + i * 150, 510, 100, v * 6.4, ORG if t > 20 else BLUE, f'{t} °C', f'{v} g') for i, (t, v) in enumerate(vap))
    + T(400, 92, 'grams of vapour in one cubic metre of air', 's') + T(400, 580, 'at most, at each temperature', 's'))
def pan(x, y, th, lab, temp, steam):
    b = rect(x - 70, y, 140, 70, '#8f8f98', 8) + rect(x - 62, y + 12, 124, 40, WATER, 4, 'style="stroke-width:0"') + thin(x + 70, y + 20, x + 105, y + 14, INK, 8)
    b += ''.join(wl(sine(x - 30 + j * 30, y - 20, 0, 0, 1, 0), INK, 1) + f'<path d="M{x - 30 + j * 30},{y - 8} q-10,-16 0,-28 q10,-12 0,-26" fill="none" stroke="#9aa0ab" stroke-width="4" stroke-linecap="round"/>' for j in range(steam))
    return b + T(x, y + 105, lab, 's') + T(x, y + 135, temp, 't')
put(EV, 'expl.6', title('Water boils at different heights') + f'<polygon class="o" points="-10,610 -10,480 300,480 640,260 810,400 810,610" fill="#8fbf7a"/>'
    + pan(110, 410, 0, 'sea level', '100 °C', 3) + pan(400, 345, 0, 'Ooty', '92 °C', 3) + pan(640, 190, 0, 'Everest', '70 °C', 3), SKY)
put(EV, 'expl.7', title('A lid keeps the water in') + rect(80, 330, 240, 120, '#8f8f98', 10) + rect(94, 400, 212, 38, WATER, 4, 'style="stroke-width:0"') + ''.join(f'<path d="M{130 + j * 60},{320} q-14,-24 0,-48 q14,-24 0,-48" fill="none" stroke="#9aa0ab" stroke-width="5" stroke-linecap="round"/>' for j in range(3))
    + T(200, 490, 'open: vapour escapes', 's') + T(200, 520, 'level falls', 's') + rect(480, 330, 240, 120, '#8f8f98', 10) + rect(494, 360, 212, 78, WATER, 4, 'style="stroke-width:0"') + rect(470, 300, 260, 28, STEEL, 8)
    + ''.join(drop_ for drop_ in (f'<path class="o" d="M{520 + j * 60},336 q-10,18 0,22 q10,-4 0,-22Z" fill="{WATER}"/>' for j in range(3))) + T(600, 490, 'lid: vapour turns back to drops', 's') + T(600, 520, 'level stays', 's'))
# expansion
put(EX, 'expl.3', title('A hot ring gets wider, hole and all') + f'<circle class="o" cx="210" cy="320" r="120" fill="#8f8f98"/><circle class="o" cx="210" cy="320" r="70" fill="{CREAM}"/>' + T(210, 480, 'cold', 't')
    + f'<circle class="o" cx="590" cy="320" r="140" fill="#d9674a"/><circle class="o" cx="590" cy="320" r="90" fill="{CREAM}"/>' + T(590, 500, 'hot', 't') + ''.join(ar(*pol(590, 320, 145, a), *pol(590, 320, 195, a), RED, 4) for a in (0, 60, 120, 240, 300))
    + T(400, 580, 'every part grows, so the hole grows too', 's'))
gx = lambda t: 150 + (t + 300) * 1.3
gy = lambda t: 460 - (t + 273) * 1.0
put(EX, 'expl.12', title('Gas shrinks as it cools') + thin(150, 470, 150, 110, INK, 4) + thin(130, 470, 700, 470, INK, 4) + T(120, 130, 'volume', 's', 'end') + T(700, 548, 'temperature', 's', 'end')
    + dashed([(gx(-273), gy(-273)), (gx(-100), gy(-100))], RED, 5) + wl([(gx(-100), gy(-100)), (gx(100), gy(100))], RED, 6) + circ(gx(-273), gy(-273), 8, YEL) + T(gx(-273), 500, '-273 °C', 's') + T(gx(-273) + 20, 435, 'volume zero', 's', 'start')
    + T(gx(100), 500, '100 °C', 's') + T(gx(-100), 500, '-100 °C', 's') + T(gx(0), 500, '0', 's'))
put(EX, 'expl.13', title('Why a pond freezes from the top') + rect(80, 120, 640, 80, '#e6f4fb', 6) + rect(80, 200, 640, 330, WATER, 6, 'style="stroke-width:0"') + '<rect class="o n" x="80" y="120" width="640" height="410" rx="6"/>'
    + T(400, 168, 'ice', 't') + T(150, 232, '0 °C', 's') + T(150, 500, '4 °C', 's') + el(500, 470, 62, 30, ORG) + poly([(555, 470), (595, 440), (595, 500)], ORG) + dot(468, 462, 5) + T(400, 580, 'water is heaviest at 4 °C, so it sinks to the bottom', 's'))
# melting
put(ME, 'expl.9', title('Melting or dissolving?') + glass(60, 200, 300, 280, WATER, 260) + f'<rect class="o" x="190" y="300" width="40" height="40" rx="6" fill="#e6f4fb" transform="rotate(12 210 320)"/>' + T(210, 170, 'ice cube in water', 's') + T(210, 530, 'melting', 't')
    + glass(440, 200, 300, 280, WATER, 260) + ''.join(dot(560 + (k * 29) % 60, 410 + (k * 13) % 40, 3, '#fff') for k in range(8)) + T(590, 170, 'sugar in water', 's') + T(590, 530, 'dissolving', 't') + T(400, 575, 'melting: one material, solid to liquid', 's'))
def tum(x): return f'<path class="o n" d="M{x},150 L{x + 12},470 L{x + 108},470 L{x + 120},150"/>'
put(ME, 'expl.10', title('Ice grows, coconut oil shrinks') + rect(130, 150, 120, 320, '#f4f4f4', 0, 'style="stroke-width:0"') + rect(540, 150, 120, 320, '#f4f4f4', 0, 'style="stroke-width:0"')
    + f'<path class="o" d="M135.6,300 Q190,250 244.4,300 L238,470 L142,470Z" fill="#e6f4fb"/>' + f'<path d="M545.6,322 Q600,342 654.4,322 L648,470 L552,470Z" fill="#fffbe8"/>' + tum(130) + tum(540)
    + dashed([(100, 300), (280, 300)], RED, 4) + dashed([(510, 300), (690, 300)], RED, 4) + T(190, 120, 'ice', 't') + T(190, 520, 'above the line', 's') + T(600, 120, 'set coconut oil', 't') + T(600, 520, 'below the line', 's'))

# ================= sound: waves, hearing, how sound moves =================
def ticks(x0, x1, y, n, col=INK): return ''.join(thin(x0 + i * (x1 - x0) / max(n - 1, 1), y - 18, x0 + i * (x1 - x0) / max(n - 1, 1), y + 18, col, 4) for i in range(n))
put(SW, 'expl.0', title('How many beats each second?') + T(60, 130, 'clock tick', 't', 'start') + ticks(80, 720, 180, 2) + T(400, 235, '1 per second', 's')
    + T(60, 300, 'heartbeat', 't', 'start') + ticks(80, 720, 350, 4, RED) + T(400, 405, 'a little more than 1 per second', 's')
    + T(60, 465, 'hummingbird wing', 't', 'start') + ticks(80, 720, 515, 48, BLUE) + T(400, 575, 'about 50 beats per second', 's'))
def crests(x0, gap, y): return ''.join(thin(x, y - 24, x, y + 24, BLUE, 6) for x in range(x0, 731, gap))
put(SW, 'expl.4', title('Faster taps, closer crests')
    + ''.join(T(70, y - 40, f'{n} per second', 's', 'start') + crests(150, gp, y) + T(740, y - 40, f'gap {lab} cm', 's', 'end') for n, gp, y, lab in ((1, 180, 170, '30'), (2, 90, 340, '15'), (4, 45, 510, '7.5')))
    + T(400, 585, 'a wave travels 30 cm each second, so more taps means smaller gaps', 's'))
def squeezed(x0, x1, y, xc):
    xs = [x0 + (x1 - x0) * i / 28 for i in range(29)]
    xs = [x - 24 * ((x - xc) / 55) * math.exp(-((x - xc) / 55) ** 2) for x in xs]
    return ''.join(thin(round(x), y - 34, round(x), y + 34, '#6b6f80', 5) for x in xs)
put(SW, 'expl.6', title('Two kinds of wave on a spring') + T(400, 120, 'a squeeze: the coils move to and fro along the spring', 's') + squeezed(80, 720, 190, 400)
    + ar(250, 270, 550, 270, RED, 5) + T(400, 310, 'wave goes this way', 's')
    + T(400, 380, 'a sideways bump: the coils move up and down', 's') + wl([(80 + i, 460 - 50 * math.exp(-((i - 320) / 60) ** 2)) for i in range(0, 641, 4)], '#6b6f80', 9)
    + ar(250, 530, 550, 530, RED, 5) + T(400, 575, 'wave goes this way', 's'))
# hearing
put(SH, 'expl.2', title('Each step up is ten times more sound') + ''.join(
    T(290, 508 - i * 80, n, 's', 'end') + rect(300, 470 - i * 80, 50 + i * 90, 60, c, 8) + T(300 + 50 + i * 90 + 14, 508 - i * 80, f'{db} dB', 's', 'start')
    for i, (n, db, c) in enumerate((('leaves rustling', 10, '#bfe3a0'), ('whisper', 30, '#d8e88a'), ('talking', 60, YEL), ('traffic', 85, ORG), ('firecracker', 140, RED))))
    + T(400, 580, 'every +10 dB is 10 times the sound energy', 's'))
def pie(x, y, r, frac, col=ORG):
    x1, y1 = pol(x, y, r, frac * 360)
    if frac >= 1: return circ(x, y, r, col)
    return circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y - r} A{r},{r} 0 {1 if frac > .5 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
put(SH, 'expl.3', title('Louder sound, shorter safe time') + ''.join(
    T(60, 190 + i * 110, f'{db} dB', 't', 'start') + pie(330, 180 + i * 110, 40, fr) + T(400, 190 + i * 110, lab, 't', 'start') for i, (db, fr, lab) in enumerate(((85, 1, 'safe for 8 hours'), (88, .5, 'safe for 4 hours'), (91, .25, 'safe for 2 hours'), (100, 1 / 32, 'safe for 15 minutes'))))
    + T(400, 585, 'each 3 dB more halves the safe time', 's'))
def sector(cx, cy, r, half=34): return f'<path d="M{cx + r * math.cos(math.radians(-half)):.0f},{cy + r * math.sin(math.radians(-half)):.0f} A{r},{r} 0 0 1 {cx + r * math.cos(math.radians(half)):.0f},{cy + r * math.sin(math.radians(half)):.0f}" fill="none"'
put(SH, 'expl.4', title('Sound spreads out and gets fainter') + circ(90, 300, 30, '#6b6f80') + ''.join(
    sector(90, 300, r) + f' stroke="{BLUE}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>' + T(90 + r, 300, str(db), 't') for r, w, op, db in ((110, 12, 1, 60), (230, 9, .75, 54), (350, 6, .55, 48), (470, 4, .4, 42)))
    + T(400, 575, 'each time the distance doubles, 6 dB less', 's'))

# ================= sound moves, music, doppler =================
def hbars(items, x0, base, k, w, gap, unit):
    b = ''
    for i, (n, v, c) in enumerate(items):
        h = v * k; x = x0 + i * (w + gap)
        b += rect(x, base - h, w, h, c, 3) + T(x + w / 2, base + 28, n, 's') + T(x + w / 2, base - h - 10, f'{v:,}', 's')
    return b
put(SMV, 'expl.5', title('Speed of sound in metres per second') + T(210, 100, 'gases', 't') + T(580, 100, 'solids', 't')
    + hbars((('CO2', 270, '#cfd4de'), ('air', 343, SKY), ('helium', 1000, '#f6c0d4')), 60, 520, .33, 80, 20, '') + thin(40, 520, 400, 520, INK, 3)
    + hbars((('lead', 1200, '#6b6f80'), ('steel', 5900, STEEL), ('diamond', 12000, '#bfe8f2')), 440, 520, .033, 80, 20, '') + thin(420, 520, 780, 520, INK, 3))
def balls_springs(x0, y, n, col, thick, r):
    b = ''
    for i in range(n):
        x = x0 + i * (700 - x0) / n * 1.0
        b += circ(round(x), y, r, col)
        if i < n - 1:
            x2 = x0 + (i + 1) * (700 - x0) / n
            b += wl([(x + r + j * ((x2 - r) - (x + r)) / 10, y + (10 if j % 2 else -10) * (1 if thick > 3 else 1.6)) for j in range(11)], INK, thick)
    return b
put(SMV, 'expl.6', title('Stiff and light: sound is quick') + T(400, 125, 'light balls, thick stiff springs', 's') + balls_springs(70, 200, 8, '#bfe3f5', 7, 16) + ar(200, 270, 620, 270, RED, 8) + T(400, 310, 'fast', 't')
    + T(400, 395, 'heavy balls, thin soft springs', 's') + balls_springs(70, 460, 5, '#6b6f80', 3, 30) + ar(250, 540, 400, 540, RED, 3) + T(550, 548, 'slow', 't'))
def parts(items, y): return ''.join(rect(30 + i * 150, y, 130, 100, c, 14) + T(95 + i * 150, y + 45, a, 's') + T(95 + i * 150, y + 72, b, 's') + (ar(163 + i * 150, y + 50, 177 + i * 150, y + 50, INK, 3) if i < 4 else '') for i, (a, b, c) in enumerate(items))
put(SMV, 'expl.8', title('How a string telephone works') + parts((('1 mouth', 'and air', '#f2d2c4'), ('2 cup', 'bottom', '#cfe9f7'), ('3 string', 'wiggles', '#fff3b0'), ('4 cup', 'bottom', '#cfe9f7'), ('5 air', 'and ear', '#f2d2c4')), 150)
    + T(400, 310, 'each part passes the wiggles on to the next', 's') + f'<path class="o" d="M60,475 L230,430 L230,520Z" fill="{SKY}"/><path class="o" d="M740,475 L570,430 L570,520Z" fill="{SKY}"/>'
    + wl([(230 + i, 475 + (7 if (i // 14) % 2 else -7)) for i in range(0, 341, 7)], INK, 3) + T(145, 565, 'cup', 's') + T(655, 565, 'cup', 's') + T(400, 565, 'tight string', 's'))
put(SMV, 'expl.12', title('A curtain soaks up sound') + ''.join(wl([(60 + k * 60, 210), (60 + k * 60, 390)], BLUE, 7) for k in range(4)) + rect(330, 130, 80, 340, '#c4799b', 6)
    + ''.join(wl([(345 + j * 24 + 4 * math.sin(i / 10 + j), 150 + i) for i in range(0, 301, 10)], INK, 3) for j in range(3))
    + ''.join(f'<polyline points="{470 + k * 70},250 {470 + k * 70},350" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" opacity="{op}"/>' for k, op in enumerate((.6, .4, .25)))
    + T(180, 120, 'strong sound in', 's') + T(600, 120, 'faint sound out', 's') + T(370, 520, 'thick curtain', 's') + T(400, 580, 'the fibres jiggle and turn sound into a little heat', 's'))
put(SMV, 'expl.13', title('Sound mostly bounces off water') + rect(0, 330, 800, 290, WATER, 0) + wl([(0, 330), (800, 330)], INK, 4) + ar(150, 110, 350, 320, BLUE, 6) + ar(350, 320, 560, 110, BLUE, 12) + ar(350, 345, 380, 450, BLUE, 2) + T(150, 90, 'sound in air', 's') + T(660, 230, 'strong echo', 's') + T(660, 258, 'goes back', 's') + T(520, 470, 'only a thin trickle', 's') + T(520, 498, 'goes into the water', 's') + T(400, 580, 'air and water are so different that most sound is turned back', 's'))
put(SMV, 'expl.14', title('Echo sounding measures depth') + rect(0, 200, 800, 400, WATER, 0) + wl([(0, 200), (800, 200)], INK, 4) + '<path class="o" d="M-10,520 Q200,480 400,540 T810,500 L810,610 L-10,610Z" fill="#b0885a"/>'
    + f'<path class="o" d="M290,170 L510,170 L470,215 L330,215Z" fill="#c0392b"/>' + rect(380, 120, 60, 50, '#fff', 4) + ar(380, 225, 380, 515, BLUE, 5) + ar(430, 515, 430, 225, BLUE, 5) + T(560, 330, '1,500 m each second', 's', 'start') + T(560, 360, '× 2 seconds ÷ 2', 's', 'start') + T(560, 390, '= 1,500 m deep', 't', 'start') + T(180, 330, 'down and back', 's'))
put(SMV, 'expl.17', title('A sound channel in the ocean') + rect(0, 100, 800, 500, '#5aa6d6', 0) + '<rect x="0" y="290" width="800" height="70" fill="#8ec9ea"/>'
    + dashed([(0, 325), (800, 325)], '#fff', 3) + T(400, 150, 'warm surface water: sound is faster', 's') + T(400, 570, 'deep water: pressure speeds sound up again', 's') + T(400, 262, 'about 1 km down: slowest sound', 's')
    + wl([(i, 325 + 45 * math.sin(i / 55)) for i in range(0, 801, 8)], '#fff6b0', 5) + wl([(i, 325 - 25 * math.sin(i / 55 + .8)) for i in range(0, 801, 8)], '#ffd0a8', 5) + wl([(i, 325 + 20 * math.sin(i / 55)) for i in range(0, 801, 8)], '#fff', 4))

# ================= the Sun, stars, solar system =================
SL = (('corona', 240, '#fff3c4'), ('chromosphere', 215, '#ff9a8a'), ('photosphere (surface)', 195, '#ffd84a'), ('convective zone', 160, '#ffb347'), ('radiative zone', 105, '#ff8a3c'), ('core', 50, '#fffbd0'))
ly = (110, 170, 230, 290, 350, 410)
mid = (228, 205, 188, 132, 78, 25)
put(SU, 'expl.0', title('Inside the Sun: six layers') + ''.join(circ(260, 330, r, c) for _, r, c in SL) + ''.join(
    thin(535, y - 8, round(260 + math.sqrt(max(m * m - (y - 8 - 330) ** 2, 0))), y - 8, INK, 2) + T(545, y, n, 's', 'start') for (n, r, c), y, m in zip(SL, ly, mid)))
def spec_strip(x0, y0, w, h):
    return ('<defs><linearGradient id="sp" x1="0" x2="1"><stop offset="0" stop-color="#7a2cc8"/><stop offset=".12" stop-color="#4a4ae0"/><stop offset=".3" stop-color="#3ab0e8"/><stop offset=".45" stop-color="#4cc860"/>'
            '<stop offset=".6" stop-color="#f2e03a"/><stop offset=".75" stop-color="#f28c28"/><stop offset="1" stop-color="#d9302a"/></linearGradient></defs>' + f'<rect class="o" x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#sp)"/>')
lam = lambda nm: 60 + (nm - 380) / 320 * 680
dark = (400, 410, 430, 440, 459, 486, 517, 527, 540, 560, 589, 600, 630, 656, 686)
put(SU, 'expl.10', title('Sunlight has dark lines') + spec_strip(60, 220, 680, 130) + ''.join(thin(round(lam(n)), 222, round(lam(n)), 348, '#1f2440', 3 + (n in (393, 589, 656, 486)) * 3) for n in dark + (393,))
    + ''.join(thin(round(lam(n)), 350, round(lam(n)), 410, INK, 2) for n in (393, 486, 589)) + T(round(lam(393)) + 30, 440, 'calcium', 's') + T(round(lam(486)), 480, 'hydrogen', 's') + T(round(lam(589)), 440, 'sodium', 's')
    + thin(round(lam(656)), 215, round(lam(656)), 160, INK, 2) + T(round(lam(656)), 140, 'hydrogen', 's') + T(400, 570, 'each dark line is a gas taking out its own colour', 's'))
def star_row(titl, note):
    b = title(titl)
    for x, col, name, temp, fr in ((140, '#e8593b', 'red', '3,000', .3), (400, '#fff1a0', 'yellow-white', '5,500', .55), (660, '#bfdfff', 'blue-white', 'over 10,000', .9)):
        b += circ(x - 20, 270, 85, col) + therm(x + 100, 170, 180, fr) + T(x - 20, 420, name, 't') + T(x - 20, 460, f'{temp} °C', 's')
    return b + T(400, 560, note, 's')
put(SU, 'expl.11', star_row('Star colour tells the temperature', 'the Sun is a yellow-white star'))
put(SG, 'expl.4', star_row('Colour tells how hot', 'in Orion: Betelgeuse is red, Rigel is blue-white'))
XS = lambda x: 190 + (x - 80) * .82
put(SU, 'expl.12', title('Temperature through the Sun') + thin(190, 480, 190, 110, INK, 4) + thin(190, 480, 760, 480, INK, 4)
    + wl([(XS(x), 480 - (math.log10(t) - 3) * 86) for x, t in ((100, 1.5e7), (200, 8e6), (300, 1e6), (400, 8e3), (470, 5500), (540, 4400), (580, 2e4), (620, 2e5), (680, 1.5e6), (730, 2e6))], RED, 6)
    + ''.join(T(176, 480 - (math.log10(v) - 3) * 86 + 7, lab, 's', 'end') for v, lab in ((1e4, '10 thousand'), (1e6, '1 million'), (1.5e7, '15 million')))
    + T(XS(130), 520, 'core', 's') + T(XS(300), 520, 'inside', 's') + T(XS(470), 520, 'surface', 's') + T(XS(690), 520, 'corona', 's') + T(400, 575, 'the surface is cooler than the air above it', 's') + T(110, 100, '°C, log scale', 's', 'start'))
# solar system
sy = {'Mercury': 5.43, 'Venus': 5.24, 'Earth': 5.51, 'Mars': 3.93, 'Jupiter': 1.33, 'Saturn': .69, 'Uranus': 1.27, 'Neptune': 1.64}
cols = ('#b0a090', '#e8c070', '#4aa3df', '#d9674a', '#e8b080', '#f0d890', '#9adbe0', '#4a6adf')
put(SS, 'expl.1', title('Density of the planets (water = 1)') + thin(40, 480, 760, 480, RED, 4) + ''.join(
    bar(52 + i * 88, 520, 70, v * 55, c) + T(87 + i * 88, 550, n, 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(87 + i * 88, 520 - v * 55 - 10, str(v), 's')
    for i, ((n, v), c) in enumerate(zip(sy.items(), cols))) + thin(40, 520, 760, 520, INK, 3) + T(600, 290, 'giants: low', 's') + T(600, 320, 'red line = water', 's') + T(200, 150, 'rocky planets: high', 's') + T(400, 590, 'Saturn would float in a big enough bath', 's'))
put(SS, 'expl.2', title('Rock close in, ice and gas far out') + circ(400, 320, 250, '#2a2f45') + f'<circle cx="400" cy="320" r="150" fill="none" stroke="{CREAM}" stroke-width="4" stroke-dasharray="10 8"/>' + circ(400, 320, 34, YEL)
    + ''.join(circ(round(400 + r * math.cos(a)), round(320 + r * math.sin(a)), 9, '#a89a8a') for r, a in ((70, .5), (90, 2.2), (110, 3.8), (125, 5.4), (100, 1.3), (60, 4.6)))
    + ''.join(circ(round(400 + r * math.cos(a)), round(320 + r * math.sin(a)), 20, '#d8f0ff') for r, a in ((190, .3), (205, 2.0), (180, 3.6), (215, 5.0), (225, 1.2))) + ''.join(f'<path d="M{round(400 + r * math.cos(a))},{round(320 + r * math.sin(a))} q20,-18 38,0" fill="none" stroke="#9ad0ea" stroke-width="5" stroke-linecap="round"/>' for r, a in ((195, 1.0), (215, 2.8), (185, 4.4), (230, 5.8)))
    + TW(400, 123, 'frost line', 'middle', 't') + thin(400, 130, 400, 166, '#fff6e0', 3) + TW(400, 250, 'rocky lumps') + TW(400, 470, 'icy lumps and gas') + T(400, 585, 'young Sun in a flat disc, seen from above', 's'))
GRIDS = ((250, 1, '1 square'), (400, 2, '4 squares'), (550, 3, '9 squares'))
put(SG, 'expl.3', title('Light spreads out and thins') + rect(20, 125, 80, 50, GREY, 8) + f'<polygon points="100,150 560,73 560,227" fill="#fff6b0" opacity=".8"/>'
    + ''.join(thin(x, 150 - 25 * n, x, 150 + 25 * n, INK, 6) + T(x, 262, f'{n} step' + ('s' if n > 1 else ''), 's') for x, n, _ in GRIDS)
    + ''.join(''.join(f'<rect class="o" x="{x - 20 * n + 40 * j}" y="{310 + 40 * i}" width="40" height="40" fill="{YEL}" opacity="{.35 + .65 / n ** 2:.2f}"/>' for i in range(n) for j in range(n)) + T(x, 470, lab, 's') for x, n, lab in GRIDS)
    + T(400, 540, 'the same light, spread over more squares: each square is fainter', 's'))
def arrs(cx, cy, r0, r1, col, n=12):
    pts = [pol(cx, cy, r, a * 360 / n) for a in range(n) for r in (r0, r1)]
    return ''.join(ar(*(pts[2 * a] + pts[2 * a + 1]), col, 5) for a in range(n))
put(SG, 'expl.7', title('A star: a balance of two pushes') + circ(400, 310, 130, '#ffd84a') + arrs(400, 310, 230, 150, BLUE, 10) + arrs(400, 310, 40, 120, ORG, 10) + T(400, 330, 'star', 't')
    + T(130, 170, 'gravity pulls in', 's') + T(670, 170, 'pressure pushes out', 's') + T(400, 570, 'the two are equal, so the star stays the same size', 's'))
def star_path(y, steps):
    b = ''
    for i, (x, r, col, lab) in enumerate(steps):
        b += circ(x, y, r, col) + T(x, y + 125, lab, 's')
        if i: b += ar(steps[i - 1][0] + steps[i - 1][1] + 12, y, x - r - 12, y, INK, 4)
    return b
def burst(x, y, r): return poly([pol(x, y, r if k % 2 == 0 else r * .5, k * 20) for k in range(18)], '#ff7a3a')
put(SG, 'expl.9', title('How a star ends depends on its size') + star_path(170, ((90, 45, '#ffd84a', 'Sun-like star'), (330, 85, '#e8593b', 'red giant'), (640, 14, '#fff', 'white dwarf')))
    + circ(90, 450, 75, '#bfdfff') + T(90, 570, 'big blue star', 's') + burst(330, 450, 80) + T(330, 570, 'explodes', 's') + circ(640, 450, 12, '#d8e8ff') + T(640, 570, 'tiny dense ball', 's') + ar(185, 450, 245, 450, INK, 4) + ar(420, 450, 610, 450, INK, 4))
# solar system
put(SS, 'expl.3', title('Inside the Earth') + ''.join(circ(260, 320, r, c) for r, c in ((235, '#a96a3a'), (225, '#d9674a'), (115, '#ff9a3c'), (48, '#fff1a8'))) + thin(260, 85, 260, 99, INK, 8) 
    + ''.join(thin(520, y, x2, y2, INK, 2) + T(530, y + 7, n, 's', 'start') for y, x2, y2, n in ((130, 330, 140, 'crust: thin skin'), (230, 360, 240, 'mantle: hot rock'), (330, 300, 310, 'outer core: liquid'), (430, 270, 330, 'inner core: solid')))
    + T(400, 580, 'the deepest hole ever drilled: 12 km, only the top skin', 's'))
planets6 = (('Mercury', 167, 0, '#b0a090'), ('Venus', 464, 24, '#e8c070'), ('Earth', 15, 8, '#4aa3df'), ('Mars', -65, 3, '#d9674a'))
put(SS, 'expl.6', title('Average temperature and the air around') + ''.join(
    circ(100 + i * 190, 270, 55 + at / 2, '#fff6b0' if n == 'Venus' else '#bfe3f5').replace('class="o"', 'class="o" opacity=".5"') * (1 if at else 0) + circ(100 + i * 190, 270, 52, c) + therm(150 + i * 190 + 22, 130, 230, (t + 100) / 600) + T(100 + i * 190, 425, n, 't') + T(100 + i * 190, 460, f'{t} °C', 's')
    for i, (n, t, at, c) in enumerate(planets6)).replace('class="o" opacity=".5"', 'class="o" opacity=".6"') + T(400, 530, 'Venus: thick air traps heat. Mars: thin air, cold.', 's') + T(400, 575, 'Mercury: an average, but very hot by day and very cold at night', 's'))
put(SS, 'expl.8', title('Planets: faster near the Sun') + '<ellipse class="o n" cx="340" cy="270" rx="290" ry="170" style="stroke-dasharray:10 8"/>' + circ(575, 270, 26, YEL) + circ(60, 226, 14, BLUE) + ar(60, 245, 72, 295, RED, 3)
    + circ(610, 208, 14, BLUE) + ar(600, 190, 540, 100, RED, 7) + T(160, 340, 'far: slow', 's') + T(620, 340, 'near: fast', 's') + rect(120, 400, 560, 150, '#fffdf5', 10) + T(400, 440, 'distance cubed = year squared', 's')
    + T(400, 490, 'Earth: 1³ = 1 and 1² = 1', 's') + T(400, 525, 'Mars: 1.5³ ≈ 3.5 and 1.9² ≈ 3.5', 's'))
PLN = (('Mercury', '3 min'), ('Venus', '6 min'), ('Earth', '8 min'), ('Mars', '13 min'), ('Jupiter', '43 min'), ('Saturn', '1 h 20 min'), ('Uranus', '2 h 40 min'), ('Neptune', '4 h'))
put(SS, 'expl.9', title('How long sunlight takes to arrive') + thin(60, 300, 770, 300, YEL, 5) + circ(40, 300, 34, YEL) + ''.join(
    circ(100 + i * 85, 300, 11, c) + thin(100 + i * 85, 300 + (-16 if i % 2 else 16), 100 + i * 85, 300 + (-60 if i % 2 else 60), INK, 2) + T(100 + i * 85, 300 + (-72 if i % 2 else 78), n, 's').replace('class="s"', 'class="s" style="font-size:18px"') + T(100 + i * 85, 300 + (-98 if i % 2 else 104), t, 's').replace('class="s"', 'class="s" style="font-size:18px"')
    for i, ((n, t), c) in enumerate(zip(PLN, cols))) + '<path d="M778,296 l12,4 l-12,4z" fill="#8f8f98" stroke="#1f2440" stroke-width="2"/>' + T(400, 570, 'the Sun on the left; a tiny spacecraft far to the right', 's').replace('far to the right', 'is more than a day of light away'))
def moon_disc(x, y, r, lit):
    b = circ(x, y, r, '#3a3f5c')
    if lit == 'full': return circ(x, y, r, '#fff6b0')
    if lit == 'right': return b + f'<path d="M{x},{y - r} A{r},{r} 0 0 1 {x},{y + r}Z" fill="#fff6b0" stroke="{INK}" stroke-width="3"/>' + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
    if lit == 'left': return b + f'<path d="M{x},{y - r} A{r},{r} 0 0 0 {x},{y + r}Z" fill="#fff6b0" stroke="{INK}" stroke-width="3"/>' + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
    return b
DAYS = ((0, 'none', 'new'), (7, 'right', 'first quarter'), (15, 'full', 'full'), (22, 'left', 'last quarter'))
MX = (120, 290, 460, 630)
put(MP, 'expl.3', title('One Moon cycle: about 29 days') + ''.join(rect(40 + d * 24, 150, 24, 50, '#fff', 0) + (T(52 + d * 24, 182, str(d), 's').replace('class="s"', 'class="s" style="font-size:12px;stroke-width:3px"')) for d in range(30))
    + ''.join(thin(52 + d * 24, 200, mx, 275, INK, 3) + moon_disc(mx, 335, 55, lit) + T(mx, 430, lab, 's') for (d, lit, lab), mx in zip(DAYS, MX))
    + T(400, 520, 'day 0: new Moon. day 7: half. day 15: full. day 22: half again', 's'))

# ================= space and time =================
def wedge(cx, cy, r, d0, d1, f):
    p0, p1 = (cx + r * math.cos(math.radians(d0)), cy - r * math.sin(math.radians(d0))), (cx + r * math.cos(math.radians(d1)), cy - r * math.sin(math.radians(d1)))
    return f'<path class="o" d="M{cx},{cy} L{p0[0]:.0f},{p0[1]:.0f} A{r},{r} 0 0 0 {p1[0]:.0f},{p1[1]:.0f}Z" fill="{f}"/>'
TB, TA, TC = (290, 340), (369, 124), (550, 340)
put(ST, 'expl.2', title('The corners of a triangle make a line') + poly([TB, TA, TC], '#fffdf5') + wedge(*TB, 45, 0, 70, '#f4a6b8') + wedge(*TC, 45, 130, 180, '#bfe3f5') + wedge(*TA, 45, 250, 310, '#c9e8a0')
    + thin(240, 545, 560, 545, INK, 5) + wedge(400, 545, 120, 110, 180, '#f4a6b8') + wedge(400, 545, 120, 60, 110, '#bfe3f5') + wedge(400, 545, 120, 0, 60, '#c9e8a0') + T(400, 585, 'tear off the three corners and fit them together: a straight edge, 180°', 's'))
def surf_tri(cx, cy, kind):
    if kind == 'flat':
        return poly([(cx - 150, cy + 80), (cx + 120, cy + 80), (cx + 170, cy - 60), (cx - 100, cy - 60)], '#e8f0f5') + f'<path class="o" d="M{cx - 80},{cy + 50} L{cx + 70},{cy + 40} L{cx - 10},{cy - 30}Z" fill="#ffe3a0"/>'
    if kind == 'ball':
        return circ(cx, cy, 100, '#e8f0f5') + f'<path class="o" d="M{cx - 60},{cy + 40} Q{cx},{cy + 80} {cx + 60},{cy + 40} Q{cx + 100},{cy - 10} {cx + 10},{cy - 70} Q{cx - 90},{cy - 10} {cx - 60},{cy + 40}Z" fill="#ffe3a0"/>'
    return f'<path class="o" d="M{cx - 160},{cy - 30} Q{cx - 80},{cy + 70} {cx},{cy - 10} Q{cx + 80},{cy - 90} {cx + 160},{cy + 20} L{cx + 130},{cy + 90} Q{cx + 60},{cy + 20} {cx},{cy + 60} Q{cx - 80},{cy + 110} {cx - 130},{cy + 60}Z" fill="#e8f0f5"/>' + f'<path class="o" d="M{cx - 60},{cy + 10} Q{cx - 20},{cy + 35} {cx + 30},{cy + 15} Q{cx + 5},{cy - 10} {cx - 5},{cy - 20} Q{cx - 30},{cy - 5} {cx - 60},{cy + 10}Z" fill="#ffe3a0"/>'
put(ST, 'expl.6', title('A triangle depends on the surface') + sc(surf_tri(0, 0, 'flat'), 140, 280, .7) + sc(surf_tri(0, 0, 'ball'), 400, 280, 1) + sc(surf_tri(0, 0, 'saddle'), 660, 280, .8)
    + T(140, 440, 'flat sheet', 't') + T(140, 480, 'exactly 180', 's') + T(400, 440, 'ball', 't') + T(400, 480, 'more than 180', 's') + T(660, 440, 'saddle', 't') + T(660, 480, 'less than 180', 's'))
def loaf(cx, cy, s, rz):
    return el(cx, cy, 130 * s, 90 * s, '#e0b060') + ''.join(circ(round(cx + dx * s), round(cy + dy * s), 11, '#6b3a5a') for dx, dy in rz)
RZ = ((-60, -30), (0, 20), (50, -25), (-20, 40), (65, 35), (0, -50))
put(ST, 'expl.12', title('Raisin bread rising') + loaf(200, 300, 1, RZ) + loaf(590, 300, 1.4, RZ) + T(200, 470, 'before', 't') + T(590, 470, 'after', 't') + ar(340, 300, 440, 300, INK, 5) + T(400, 575, 'raisins stay the same size; only the gaps grow', 's'))
put(ST, 'expl.13', title('Stretching makes room everywhere') + thin(40, 200, 760, 200, INK, 4) + thin(40, 420, 760, 420, INK, 4) + ''.join(
    circ(130 + k * 90, 200, 16, '#fff') + T(130 + k * 90, 175, str(k + 1), 's') + circ(130 + k * 180, 420, 16, '#fff') + T(130 + k * 180, 395, str(2 * (k + 1)), 's') + dashed([(130 + k * 90, 225), (130 + k * 180, 395)], RED, 3) for k in range(4))
    + ''.join(f'<polygon points="{x},{y} {x + 14 * d},{y - 8} {x + 14 * d},{y + 8}" fill="{INK}"/>' for x, y, d in ((760, 200, 1), (40, 200, -1), (760, 420, 1), (40, 420, -1))) + T(400, 575, 'every gap doubles, and the line never ends', 's'))
put(ST, 'expl.9', title('Light bends past the Sun') + circ(420, 330, 58, '#f6e7a0') + circ(420, 330, 48, NIGHT) + f'<circle cx="420" cy="330" r="64" fill="none" stroke="{YEL}" stroke-width="3" stroke-dasharray="4 7"/>'
    + wl([(700, 190), (420, 262), (80, 480)], BLUE, 5) + dashed([(80, 480), (420, 262), (700, 60)], INK, 3) + circ(700, 190, 14, YEL) + circ(700, 60, 14, '#fff') + T(700, 150, 'star', 's') + T(655, 102, 'seems to be here', 's', 'end')
    + rect(30, 460, 100, 60, '#4aa3df', 14) + T(80, 550, 'telescope', 's') + T(420, 420, 'eclipsed Sun', 's') + T(400, 590, 'the bend is drawn much bigger than it really is', 's'))
GRIDBG = ''.join(thin(x, 90, x, 560, '#d6c9a8', 1.5) for x in range(0, 801, 50)) + ''.join(thin(0, y, 800, y, '#d6c9a8', 1.5) for y in range(100, 561, 50))
def mirror(x, y): return rect(x, y - 6, 100, 12, STEEL, 3)
put(SP, 'expl.5', title('A light clock: still and moving') + GRIDBG + mirror(110, 150) + mirror(110, 350) + ar(160, 344, 160, 158, '#d99a00', 4) + T(160, 410, 'still clock:', 's') + T(160, 438, '4 squares', 's')
    + mirror(350, 350) + mirror(500, 150) + ar(400, 344, 550, 158, '#d99a00', 4) + thin(400, 372, 550, 372, INK, 3) + T(475, 405, '3 squares along', 's') + T(475, 475, 'moving clock: the path is 5 squares', 's')
    + T(400, 575, 'the slanted path is longer (3, 4, 5), so one tick takes longer', 's'))
Y = lambda f: 500 - 380 * f
put(SP, 'expl.9', title('Same meeting points, different paths') + thin(300, Y(0), 300, Y(1), INK, 4) + ''.join(thin(285, Y(k / 10), 315, Y(k / 10), RED, 4) for k in range(11)) + circ(300, Y(1), 14, '#fff') + circ(300, Y(0), 14, '#fff')
    + wl([(300, Y(0)), (580, Y(.5)), (300, Y(1))], BLUE, 5) + ''.join(circ(round(300 + 280 * k / 4), round(Y(k / 8)), 8, BLUE) for k in range(1, 4)) + ''.join(circ(round(580 - 280 * k / 4), round(Y(.5 + k / 8)), 8, BLUE) for k in range(1, 4)) + circ(580, Y(.5), 12, YEL)
    + T(150, 285, 'twin at home:', 's') + T(150, 315, '10 clock ticks', 's') + T(660, 205, 'traveller:', 's') + T(660, 235, 'out to a star', 's') + T(660, 265, 'and back,', 's') + T(660, 295, '8 clock ticks', 's') + T(300, 90, 'meet again', 's') + T(300, 550, 'leave', 's'))
put(SP, 'expl.13', title('GPS satellites: clocks at two speeds') + ''.join(rect(x, 130, 70, 40, '#d8dde6', 6) + rect(x - 30, 138, 28, 24, BLUE, 2) + rect(x + 72, 138, 28, 24, BLUE, 2) + thin(x + 35, 172, 400, 430, GREY, 2) + T(x + 35, 215, 'speed −7', 's').replace('class="s"', 'class="s" style="font-size:19px"') + T(x + 35, 240, 'height +45', 's').replace('class="s"', 'class="s" style="font-size:19px"') for x in (60, 240, 460, 640))
    + rect(360, 430, 80, 120, '#2a2f45', 14) + rect(370, 445, 60, 85, '#8fd1f0', 4) + T(400, 590, 'millionths of a second a day: the sum is +38, so the clocks run fast', 's'))

# ================= plasma, sun cycle, moons and more =================
put(PL, 'expl.1', title('An atom (not to scale)') + circ(400, 310, 26, RED) + T(400, 322, '+', 't') + ''.join(circ(round(400 + 190 * math.cos(a)), round(310 + 120 * math.sin(a)), 14, BLUE) + T(round(400 + 190 * math.cos(a)), round(310 + 120 * math.sin(a)) + 8, '−', 's') for r, a in ((1, .5), (1, 2.6), (1, 4.4)))
    + f'<ellipse cx="400" cy="310" rx="190" ry="120" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 8"/>' + T(400, 375, 'nucleus', 's') + T(400, 560, 'the real nucleus is far, far smaller than this', 's'))
put(PL, 'expl.5', title('Two kinds of light') + spec_strip(60, 130, 680, 110) + T(400, 280, 'hot solid: all the colours, smooth', 's') + rect(60, 340, 680, 110, '#2a2f45', 0) + ''.join(thin(round(lam(n)), 342, round(lam(n)), 448, c, 6) for n, c in ((410, '#a070e0'), (434, '#6a6ae8'), (486, '#3ab0e8'), (589, '#f2e03a'), (656, '#e8503b')))
    + T(400, 490, 'glowing gas: only a few bright lines', 's') + T(400, 570, 'the lines are the fingerprint of the gas', 's'))
put(PL, 'expl.9', title('The Sun is a ball of plasma') + circ(300, 320, 240, '#ffd84a') + circ(300, 320, 70, '#fffbd0') + ''.join(circ(x, y, r, '#5a3a20') for x, y, r in ((380, 170, 14), (420, 215, 9), (200, 160, 11)))
    + thin(370, 320, 590, 320, INK, 2) + T(600, 328, 'core: 15 million °C', 's', 'start') + thin(495, 180, 570, 180, INK, 2) + T(580, 188, 'surface: 5,500 °C', 's', 'start') + T(560, 110, 'dark spots: cooler', 's') + T(400, 585, 'plasma: gas so hot its atoms are split into charged bits', 's'))
rungs = ('molecule', 'atoms', 'ions and electrons', 'protons and neutrons', 'quarks')
put(PL, 'expl.15', title('Hotter and hotter, smaller and smaller') + ''.join(
    rect(180, 130 + i * 90, 400, 64, c, 12) + T(380, 172 + i * 90, n, 't') for i, (n, c) in enumerate(zip(reversed(rungs), ('#f4a6b8', '#e8d4f0', '#bfe3f5', '#d8f0c8', '#ffe3a0')))) + therm(660, 140, 330, .85) + T(660, 540, 'hotter', 's'))

# ================= more: strings, redshift, sunspots, moons =================
def string_pic(x0, x1, y, stops=(), col='#8a5a2b'):
    return thin(x0, y, x1, y, col, 6) + rect(x0 - 14, y - 40, 14, 80, '#6b4a3a', 3) + rect(x1, y - 40, 14, 80, '#6b4a3a', 3) + ''.join(thin(x, y - 30, x, y + 30, RED, 5) for x in stops)
put(SMU, 'expl.4', title('Stop the string halfway: pitch doubles') + string_pic(80, 720, 190) + T(400, 150, 'whole string', 's') + T(400, 250, 'plucked: 240 beats a second', 't')
    + string_pic(80, 720, 400, (400,)) + T(560, 360, 'pluck this half', 's') + T(400, 460, 'stopped at the middle: 480 beats a second', 't'))
put(SMU, 'expl.5', title('Shorter vibrating string, higher note') + ''.join(
    string_pic(80, 720, y, (80 + 640 * (1 - f),)) + T(400, y - 45, f'vibrating part {lab}: {n}', 's') for y, f, lab, n in ((150, .5, 'one half', 'upper sa'), (310, 2 / 3, 'two-thirds', 'pa'), (470, .75, 'three-quarters', 'ma'))))
def loops(x0, x1, y, n, col=RED, amp=45):
    pts = [(x0 + (x1 - x0) * i / 100, y + amp * math.sin(math.pi * n * i / 100)) for i in range(101)]
    return wl(pts, col, 5) + wl([(p[0], 2 * y - p[1]) for p in pts], col, 5) + circ(x0, y, 7, INK) + circ(x1, y, 7, INK)
put(SMU, 'expl.6', title('A string wobbles in several ways at once') + loops(60, 360, 150, 1) + T(210, 220, 'one loop', 's') + loops(440, 740, 150, 2, BLUE) + T(590, 220, 'two loops', 's')
    + loops(60, 360, 330, 3, GREEN) + T(210, 400, 'three loops', 's')
    + wl([(440 + 300 * i / 100, 330 + 22 * (math.sin(math.pi * i / 100) + math.sin(2 * math.pi * i / 100) * .8 + math.sin(3 * math.pi * i / 100) * .6)) for i in range(101)], INK, 6) + circ(440, 330, 7, INK) + circ(740, 330, 7, INK) + T(590, 400, 'all together', 's')
    + T(400, 520, 'the real sound is the sum of all of them', 's'))
put(SMU, 'expl.14', title('Two close pitches make beats') + wl(sine(40, 150, 720, 28, 60, 0, 4), BLUE, 4) + wl(sine(40, 270, 720, 28, 80, 0, 4), RED, 4) + T(400, 100, 'one pitch', 's') + T(400, 215, 'a slightly different pitch', 's')
    + wl([(40 + i, 450 + 20 * (math.sin(2 * math.pi * i / 60) + math.sin(2 * math.pi * i / 80))) for i in range(0, 721, 4)], INK, 4) + T(400, 385, 'added together: loud and soft, loud and soft', 's') + T(400, 575, 'the swells are the beats', 's'))
DOP = 'sci.sound.doppler-and-shock.L4'
def band(y, shift):
    return spec_strip(60, y, 680, 90) + ''.join(thin(round(lam(n + shift)), y + 2, round(lam(n + shift)), y + 88, NIGHT, 5) for n in (410, 434, 486, 530, 589, 656))
put(DOP, 'expl.14', title('Moving stars shift their dark lines') + band(110, 0) + T(400, 96, 'still star: lines in the usual places', 's') + band(270, 30) + T(400, 256, 'moving away: lines shift towards red', 's') + band(430, -30) + T(400, 416, 'coming closer: lines shift towards blue', 's'))
put(SU, 'expl.5', title('Sunspots rise and fall every 11 years') + thin(80, 480, 80, 120, INK, 4) + thin(80, 480, 560, 480, INK, 4) + T(70, 140, 'many', 's', 'end') + T(70, 480, 'few', 's', 'end')
    + wl([(80 + t * 7.2, 470 - 300 * max(0, math.sin(math.pi * (t + 1) / 11) ** 2 * (.6 + .4 * math.sin(t / 10))) ) for t in [i / 4 for i in range(0, 245)]], ORG, 5)
    + ''.join(thin(80 + y * 7.2, 480, 80 + y * 7.2, 492, INK, 3) + T(80 + y * 7.2, 520, str(y), 's') for y in (0, 11, 22, 33, 44, 55)) + T(320, 560, 'years', 's')
    + circ(660, 220, 70, YEL) + ''.join(circ(*c, 6, '#5a3a20') for c in ((630, 200), (660, 240), (690, 210), (645, 255), (680, 180), (700, 245))) + T(660, 320, 'busy Sun', 's')
    + circ(660, 440, 70, YEL) + circ(670, 430, 4, '#5a3a20') + T(660, 540, 'quiet Sun', 's'))

# ================= other worlds, tides, relativity, dimensions =================
DM, SRL = 'sci.space-time.dimensions.L4', 'sci.space-time.relativity.L4'
put(LB, 'expl.1', title('Three planets, three kinds of air') + circ(140, 280, 125, '#f2d060').replace('class="o"', 'opacity=".65"') + circ(400, 280, 92, '#7cc4ee').replace('class="o"', 'opacity=".7"')
    + ''.join(circ(x, 280, 80, c) for x, c in ((140, '#e8c070'), (400, '#4aa3df'), (660, '#d9674a')))
    + f'<ellipse cx="400" cy="280" rx="170" ry="130" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>'
    + T(140, 440, 'Venus', 't') + T(140, 475, 'very thick air', 's') + T(400, 440, 'Earth', 't') + T(400, 475, 'thin air, magnetic field', 's') + T(660, 440, 'Mars', 't') + T(660, 475, 'almost no air', 's'))
HZ = ((170, '#a0a0b0'), (255, '#c08060'), (340, '#e0c080'), (425, '#60b060'), (510, '#4aa3df'), (595, '#8fd0a0'), (680, '#d0d8e8'))
put(LB, 'expl.9', title('A small red star with seven planets') + rect(385, 225, 255, 150, '#bfe8a8', 10, 'style="stroke-width:0"') + circ(70, 300, 34, RED) + thin(104, 300, 770, 300, GREY, 2)
    + ''.join(circ(x, 300, 20, c) for x, c in HZ) + T(512, 215, 'green zone: liquid water possible', 's') + T(512, 405, 'three planets in the zone', 's') + T(70, 365, 'red dwarf', 's') + T(400, 560, 'all seven fit close to one small, dim star', 's'))
def boat_small(x, y): return f'<path class="o" d="M{x - 40},{y - 25} L{x + 40},{y - 25} L{x + 28},{y} L{x - 28},{y}Z" fill="#c9a06a"/>' + thin(x, y - 25, x, y - 70, INK, 4) + poly([(x, y - 70), (x + 28, y - 32), (x, y - 32)], '#fff')
def harbour(x0, high):
    b = rect(x0, 90, 370, 380, '#e8f4fb', 6, 'style="stroke-width:3"') + rect(x0 + 6, 340, 358, 124, '#b0885a', 2, 'style="stroke-width:0"')
    if high: b += rect(x0 + 6, 230, 358, 110, WATER, 2, 'style="stroke-width:0"') + boat_small(x0 + 110, 245) + boat_small(x0 + 250, 245) + wl([(x0 + 6, 230), (x0 + 364, 230)], INK, 3)
    else: b += rect(x0 + 270, 330, 94, 10, WATER, 2, 'style="stroke-width:0"') + boat_small(x0 + 110, 352) + boat_small(x0 + 215, 352)
    return b
put(SM, 'expl.14', title('Same harbour, twice a day') + harbour(20, True) + harbour(410, False) + T(205, 515, 'high tide: boats afloat', 's') + T(595, 515, 'low tide: boats on mud', 's') + T(400, 575, 'the Moon (and a little the Sun) pulls the sea', 's'))
put(SRL, 'expl.10', title('A GPS satellite clock') + rect(330, 210, 140, 90, '#d8dde6', 10) + rect(190, 230, 130, 50, BLUE, 4) + rect(480, 230, 130, 50, BLUE, 4) + circ(400, 255, 30, '#fff') + thin(400, 255, 400, 235, INK, 4) + thin(400, 255, 415, 262, INK, 4)
    + ar(180, 330, 180, 420, RED, 6) + T(180, 460, 'speed: −7', 's') + T(180, 490, 'runs slow', 's') + ar(620, 420, 620, 330, GREEN, 12) + T(620, 460, 'height: +45', 's') + T(620, 490, 'runs fast', 's')
    + T(400, 400, '+45 − 7 = +38', 't') + T(400, 440, 'millionths of a second', 's') + T(400, 468, 'fast each day', 's'))
def dm_row(x, kind):
    if kind == 1: return thin(x - 110, 300, x + 110, 300, INK, 4) + circ(x - 100, 300, 10, '#fff') + circ(x + 100, 300, 10, '#fff') + circ(x, 300, 8, RED)
    if kind == 2: return circ(x, 300, 100, '#e8f0f5') + circ(x, 300, 8, RED) + ar(x, 300, x + 100, 300, INK, 4)
    return circ(x, 300, 100, '#cfe9f7') + f'<ellipse cx="{x}" cy="300" rx="100" ry="30" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + circ(x, 300, 8, RED) + ar(x, 300, x + 100, 300, INK, 4)
put(DM, 'expl.7', title('All the points 5 cm from the centre') + dm_row(130, 1) + dm_row(400, 2) + dm_row(670, 3) + T(130, 440, 'on a line', 't') + T(130, 475, 'two points', 's') + T(400, 440, 'on a page', 't') + T(400, 475, 'a circle', 's') + T(670, 440, 'in space', 't') + T(670, 475, 'a sphere', 's')
    + T(180, 285, '5 cm', 's') + T(450, 285, '5 cm', 's') + T(720, 285, '5 cm', 's'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w', encoding='utf-8').write(v)
