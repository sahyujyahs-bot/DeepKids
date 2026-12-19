"""Code-drawn diagrams for Science L5 units (storing charge, engines, heat, energy, forces, food, evolution...).
python3 app/build/drawings_py/l45_h331.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="3" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def flame(x, y, s=1, f1=ORG, f2=YEL): return sc(f'<path class="o" d="M0,-60 C25,-30 35,-10 30,15 A30,30 0 0 1 -30,15 C-35,-10 -15,-30 0,-60Z" fill="{f1}"/><path class="o" d="M0,-20 C14,-5 18,5 15,17 A15,15 0 0 1 -15,17 C-18,5 -8,-5 0,-20Z" fill="{f2}"/>', x, y, s)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def tri(x, y, s=1): return sc(f'<path class="o" d="M0,-40 L40,30 L-40,30Z" fill="{RED}"/><rect x="-4" y="-18" width="8" height="28" fill="#fff"/><circle cx="0" cy="20" r="5" fill="#fff"/>', x, y, s)
def drop(x, y, s=1, f=BLUE): return sc(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)

# ---------- storing charge ----------
U = 'sci.electricity.storing-charge.L5'
put(U, 'term.21', title('A cell membrane') + '<ellipse class="o" cx="400" cy="320" rx="290" ry="215" fill="#bfe3f5"/><ellipse class="o n" cx="400" cy="320" rx="268" ry="195" fill="none"/>'
    + el(400, 320, 80, 55, PINK) + dot(400, 320, 12, '#c46f8a') + T(400, 420, 'inside the cell', 's') + T(400, 285, 'nucleus', 's')
    + arrow(640, 110, 612, 150) + T(640, 98, 'two thin layers', 's'))

# ---------- engines and fridges ----------
U = 'sci.energy.engines-and-fridges.L5'
coin = lambda x, y: f'<ellipse class="o" cx="{x}" cy="{y}" rx="55" ry="14" fill="#d9b04a"/><rect x="{x-55}" y="{y}" width="110" height="10" fill="#d9b04a" stroke="{INK}" stroke-width="3"/><ellipse class="o" cx="{x}" cy="{y+10}" rx="55" ry="14" fill="#c99a30"/><ellipse cx="{x}" cy="{y}" rx="55" ry="14" fill="#e6c366" stroke="{INK}" stroke-width="3"/>'
put(U, 'term.9', title('A coin lifted 1.5 cm') + rect(100, 470, 210, 50, '#c9a06a', 6) + coin(205, 450) + rect(500, 470, 210, 50, '#c9a06a', 6) + coin(605, 320)
    + dashed(605, 450, 605, 345) + thin(480, 450, 480, 330, INK, 3) + arrow(480, 440, 480, 330) + T(440, 395, '1.5 cm', 's', 'end')
    + T(205, 555, '5 g coin', 's') + T(400, 585, 'less than 0.001 joule of work', 's'))
cup = '<path class="o" d="M-110,0 L110,0 L90,150 L-90,150Z" fill="#e8f0f5"/>'
ice = ''.join(f'<rect class="o" x="{x}" y="{y}" width="48" height="44" rx="8" fill="#d8f1fb" transform="rotate({r} {x+24} {y+22})"/>' for x, y, r in ((-85, 10, -8), (-30, 4, 6), (30, 12, -4), (-60, 62, 5), (5, 66, -6)))
put('sci.energy.engines-and-fridges.L5', 'term.23', title('A Stirling engine on a cup of ice')
    + sc(cup + ice, 330, 360) + rect(210, 340, 240, 22, STEEL, 6)
    + rect(280, 245, 70, 95, '#9aa3b2', 6) + rect(300, 195, 30, 55, '#b8bfcb', 4) + thin(315, 200, 400, 150, INK, 6) + circ(430, 150, 52, '#f28c28') + circ(430, 150, 10, INK) + thin(430, 150, 470, 128, INK, 5)
    + T(330, 555, 'ice: cold side', 's') + T(520, 330, 'warm room air', 's', 'start') + T(180, 300, 'warm air', 's')
    + wl(sine(540, 275, 150, 8, 50), RED, 4) + wl(sine(540, 245, 150, 8, 50), RED, 4) + T(615, 225, 'heat flows in', 's') + T(560, 410, 'plate stays cold', 's', 'start'))
put(U, 'term.25', title('One atom held in a trap')
    + ''.join(thin(400 + 160 * dx, 300 + 160 * dy, 400 + 55 * dx, 300 + 55 * dy, GREY, 18) + circ(400 + 55 * dx, 300 + 55 * dy, 16, STEEL) for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)))
    + circ(400, 300, 70, '#bfe3f5') + circ(400, 300, 70, 'none') + circ(400, 300, 26, '#7ab648') + dot(400, 300, 8, '#fff') + T(400, 510, 'a single atom', 't') + T(400, 550, 'quantum rules, not everyday ones', 's')
    + T(120, 120, 'electric', 's') + T(120, 146, 'electrodes', 's'))
put(U, 'term.28', title('Same engine, two rounds') + T(60, 135, '1 minute round', 's', 'start') + rect(60, 150, 100, 60, YEL, 10) + T(110, 190, '1 min', 's')
    + T(60, 335, '5 minute round', 's', 'start') + rect(60, 350, 500, 60, ORG, 10) + ''.join(thin(60 + 100 * k, 350, 60 + 100 * k, 410, INK, 2) for k in range(1, 5)) + T(310, 390, '5 min', 's')
    + T(400, 520, 'two rounds are two lengths of time', 's'))
put(U, 'term.35', title('Tuning an engine') + T(230, 110, 'tuned for power', 't') + T(570, 110, 'tuned for efficiency', 't')
    + rect(150, 270, 150, 170, GREEN, 4) + rect(150, 150, 150, 120, RED, 4) + T(225, 360, 'work', 's') + T(225, 215, 'wasted', 's') + T(225, 240, 'heat', 's')
    + rect(490, 250, 150, 190, GREEN, 4) + rect(490, 190, 150, 60, RED, 4) + T(565, 355, 'work', 's') + T(565, 225, 'wasted heat', 's')
    + T(225, 490, 'work comes fast', 's') + T(225, 520, 'more heat wasted', 's') + T(565, 490, 'work comes slowly', 's') + T(565, 520, 'less heat wasted', 's'))
put(U, 'term.43', title('Agni, long before thermometers') + path('M240,470 Q400,540 560,470 Q540,420 400,420 Q260,420 240,470Z', '#c9784a') + rect(380, 400, 40, 30, '#8b5a2b', 4) + flame(400, 350, 1.5)
    + path('M630,110 L740,110 L740,400 L630,400Z', '#e8d9a8', 6) + ''.join(thin(645, 140 + 40 * k, 725, 140 + 40 * k, INK, 3) for k in range(6)) + T(685, 440, 'old writing', 's')
    + T(400, 580, 'asked what fire is, then how hot', 's') + T(130, 330, 'agni', 't') + arrow(180, 330, 330, 340))

# ---------- heat moves ----------
U = 'sci.energy.heat-moves.L5'
pts = [(400 + (i * 37 % 180 - 90) * (1 - ((i * 53 % 100) / 100) ** 2) * 0.92, 330 + ((i * 71) % 200 - 100) * .75) for i in range(70)]
put(U, 'term.2', title('One drop, countless particles') + sc('<path class="o" d="M0,-150 C70,-50 110,10 110,60 A110,110 0 0 1 -110,60 C-110,10 -70,-50 0,-150Z" fill="#bfe3f5"/>', 400, 330, 1.2)
    + ''.join(dot(400 + 80 * math.cos(i * 2.4) * math.sqrt(i / 90), 360 + 80 * math.sin(i * 2.4) * math.sqrt(i / 90) + 20, 5, BLUE) for i in range(90))
    + T(400, 570, 'more particles than grains of sand on every beach', 's'))
put(U, 'term.35', title('Rays from a hot oven') + rect(180, 200, 300, 260, '#c9ced8', 14) + rect(215, 240, 230, 150, '#3a2c28', 8) + wl([(230 + i, 360) for i in range(0, 201, 10)], ORG, 9) + wl([(230 + i, 320) for i in range(0, 201, 10)], ORG, 9)
    + wl(sine(230, 275, 200, 6, 40), '#ffd84a', 5) + circ(200, 225, 9, RED) + circ(230, 225, 9, RED)
    + ''.join(wl(sine(500, y, 190, 8, 60), RED, 4) + ''.join(dot(515 + 60 * k, y - 22 + 4 * k, 6, YEL) for k in range(3)) for y in (260, 330, 400))
    + T(595, 470, 'rays carry heat', 's') + T(595, 500, 'in packets', 's') + T(330, 500, 'oven', 's'))

# ---------- stored energy ----------
U = 'sci.energy.stored-energy.L5'
put(U, 'term.6', title('A teaspoon of ghee') + path('M230,330 L560,330 Q560,400 480,410 L310,410 Q230,400 230,330Z', STEEL) + el(400, 328, 168, 28, '#f6c744') + thin(540, 380, 690, 520, '#9aa3b2', 18)
    + el(400, 318, 120, 12, '#ffe58a') + T(400, 210, 'about 185 kJ', 't') + arrow(400, 225, 400, 285) + T(400, 520, 'stored in the ghee', 's'))
cs = lambda x, y: circ(x, y, 15, '#f6c744')
put(U, 'term.21', title('Spit starts on starch')
    + ''.join(cs(80 + 38 * k, 180) for k in range(10)) + T(400, 140, 'starch in rice: a long chain', 's')
    + path('M360,255 A44,44 0 1 1 420,300 L395,290 Z', '#9b59b6') + T(400, 345, 'enzyme in spit', 's')
    + ''.join(cs(100 + 40 * k, 430) for k in range(3)) + ''.join(cs(300 + 40 * k, 430) for k in range(3)) + ''.join(cs(520 + 40 * k, 430) for k in range(3))
    + T(400, 510, 'shorter pieces', 's') + arrow(400, 355, 400, 395))
put(U, 'term.26', title('ATP: recharge, again and again')
    + rect(90, 190, 190, 100, '#f6c744', 14) + T(185, 250, 'ATP', 't') + rect(520, 190, 190, 100, '#c9a06a', 14) + T(615, 250, 'ADP + P', 't')
    + curve('M290,215 Q400,160 510,215') + T(400, 150, 'energy released', 's')
    + curve('M510,270 Q400,350 290,270') + T(400, 380, 'food energy recharges it', 's') + T(400, 520, 'muscles use this cycle all through a run', 's'))

# ---------- transfers ----------
U = 'sci.energy.transfers.L5'
put(U, 'term.29', title('Energy is conserved') + T(180, 110, 'before', 't') + rect(110, 160, 140, 300, GREEN, 4) + T(180, 320, 'stored', 's') + T(180, 345, 'energy', 's')
    + T(400, 320, '=', 't') + T(620, 110, 'after', 't') + rect(500, 300, 120, 160, ORG, 4) + rect(630, 360, 120, 100, RED, 4)
    + T(560, 385, 'moving', 's') + T(690, 415, 'heat', 's') + T(400, 540, 'the total stays the same', 's'))
put(U, 'term.30', title('Everything is in the universe') + circ(400, 320, 240, '#232a4d')
    + ''.join(circ(400 + r * math.cos(a), 320 + r * math.sin(a), 3, '#fff6e0') for r, a in ((200, .3), (150, 2), (210, 4), (120, 5.5), (180, 3.3), (90, 1.2), (215, 5), (60, 3.9), (130, 0.9), (170, 4.8)))
    + circ(300, 280, 50, '#ffd84a') + circ(480, 380, 20, BLUE) + dot(472, 375, 6, GREEN) + T(300, 355, 'Sun', 's') + T(500, 420, 'Earth', 's') + T(430, 270, 'stars', 's')
    + T(400, 585, 'the universe', 's'))
def firefly(x, y, s=1, glow=True):
    b = (circ(-60, 0, 70, '#fff3a8') if glow else '') + el(-40, 0, 40, 26, '#ffe65a' if glow else '#c9a06a') + el(20, 0, 40, 26, '#4a3a2e') + circ(65, -4, 18, '#2a2a2a')
    b += el(10, -34, 50, 16, '#b8d6ee', -25) + line([(65, -18), (85, -48)]) + line([(70, -14), (100, -34)]) + ''.join(line([(x0, 18), (x0 - 8, 48)]) for x0 in (10, 30, 50))
    return sc(b, x, y, s)
put(U, 'term.33', title("A firefly's light") + firefly(220, 180, .9) + rect(90, 320, 170, 70, '#f4a6b8', 14) + T(175, 365, 'luciferin', 's') + T(300, 365, '+', 't') + path('M410,350 A38,38 0 1 1 460,385 L440,370Z', '#9b59b6') + T(430, 425, 'enzyme', 's')
    + arrow(520, 360, 590, 360) + circ(670, 360, 52, '#fff3a8') + T(670, 420, 'light', 's') + T(400, 540, 'no enzyme, no glow', 's'))
put(U, 'term.34', title('Light without much heat') + firefly(230, 250, .95) + T(230, 380, 'firefly: cool light', 's')
    + circ(580, 220, 56, '#fff3a8') + rect(556, 274, 48, 36, STEEL, 4) + ''.join(wl(sine(505 + 125 * k, 150, 40, 8, 30), RED, 4) for k in (0, 1)) + wl(sine(555, 120, 50, 8, 30), RED, 4) + T(580, 380, 'filament bulb: hot', 's'))

# ---------- work and power ----------
U = 'sci.energy.work-and-power.L5'
put(U, 'term.2', title('About 1 newton') + path('M290,230 C250,230 230,280 270,320 C300,360 400,370 470,350 C540,330 560,270 500,230 C440,200 330,200 290,230Z', '#f6e03a') + path('M500,235 L525,220 L515,245Z', '#8aa63a') + path('M290,232 L268,225 L280,248Z', '#8aa63a')
    + arrow(400, 370, 400, 500) + T(400, 540, 'a small lemon pulls down with', 's') + T(400, 575, 'about 1 newton', 't'))
put(U, 'term.34', title('A silvery liquid metal') + rect(120, 270, 560, 56, '#e8f4fb', 28) + rect(300, 284, 150, 28, '#c9ced8', 14) + thin(315, 292, 430, 292, '#fff', 4)
    + T(375, 380, 'a small silvery drop', 's') + T(400, 520, 'in a thin glass tube', 's'))

# ---------- evolution ----------
U = 'sci.evolution.fossils-and-extinction.L5'
put(U, 'term.1', title('The dodo, now gone') + '<g opacity=".7">' + line([(360, 440), (350, 540), (320, 548)]) + line([(440, 440), (450, 540), (480, 548)]) + el(400, 350, 150, 115, '#a9a9b0') + el(300, 320, 40, 28, '#8f8f98', -20) + el(550, 235, 55, 48, '#a9a9b0') + path('M590,225 Q690,230 680,290 Q650,300 585,265Z', '#c9b17a') + dot(560, 222, 8) + path('M250,350 Q200,320 240,290 Q280,300 275,345Z', '#c9ced8') + '</g>' + T(400, 585, 'drawn from old records', 's'))
U = 'sci.evolution.closest-cousins.L5'
U = 'sci.evolution.human-origins.L5'
put(U, 'story.0', title('A cave in the Altai mountains')
    + poly([(0, 400), (200, 200), (330, 280), (500, 160), (800, 380), (800, 600), (0, 600)], '#5fae4a') + poly([(120, 330), (300, 190), (460, 330)], '#8f8f98')
    + '<path class="o" d="M280,540 L280,360 Q400,270 520,360 L520,540Z" fill="#2a2f45"/>' + circ(400, 420, 20, '#ffe58a') + circ(340, 470, 14, '#ffe58a') + circ(460, 470, 14, '#ffe58a')
    + T(400, 580, 'a high cave in Siberia', 's'))

# ---------- food ----------
U = 'sci.food.food-safety.L5'
put(U, 'term.8', title('Mould on a groundnut') + path('M160,300 Q160,200 280,200 L520,200 Q640,200 640,300 Q640,400 520,400 L280,400 Q160,400 160,300Z', '#d9b99a') + wl([(400, 210), (400, 390)], INK, 4)
    + el(310, 300, 80, 70, '#e8c89a') + el(490, 300, 80, 70, '#e8c89a') + el(490, 300, 40, 30, '#b8c93a') + el(470, 290, 18, 14, '#d9e04a') + ''.join(dot(485 + 12 * k, 310 - 8 * k, 4, '#8aa63a') for k in range(4))
    + arrow(620, 160, 530, 270) + T(620, 140, 'yellow-green mould', 's') + T(400, 480, 'throw it away', 't'))
U = 'sci.food.is-my-food-pure.L5'
sack = lambda x, y, s=1: sc(f'<path class="o" d="M-60,60 L-70,-40 Q-60,-70 -30,-60 L30,-60 Q60,-70 70,-40 L60,60Z" fill="#d9b99a"/><path d="M-30,-60 Q0,-40 30,-60" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="0" r="12" fill="none" stroke="{INK}" stroke-width="3"/>', x, y, s)
put(U, 'term.11', title('Taking two sacks to test') + '<rect class="o" x="40" y="130" width="720" height="300" fill="#d8cdb4"/><polygon class="o" points="20,130 400,75 780,130" fill="#a9794a"/>' + ground(430, '#9a8a6a')
    + ''.join(sack(120 + 110 * k, 330 - 85 * r, .85) for r in range(2) for k in range(5)) + sack(560, 495, .9) + sack(680, 495, .9) + T(620, 580, 'two sacks to test', 's') + T(130, 160, 'godown', 's'))
put(U, 'term.15', title('Yellow powder in food?') + path('M230,230 L450,230 L440,430 Q340,460 240,430Z', '#f6e03a') + el(340, 230, 110, 26, '#ffe86a') + rect(220, 205, 240, 28, STEEL, 6)
    + thin(560, 120, 600, 290, BROWN, 14) + path('M580,290 L620,290 L610,340 L590,340Z', '#c9a06a') + sc(''.join(dot(x, y, 6, '#f6e03a') for x, y in ((0, 0), (14, 6), (28, 0), (7, 14), (21, 14), (35, 12), (-8, 10), (14, -8), (28, -10))), 560, 470, 3)
    + T(590, 420, 'a heap of powder', 's') + T(400, 585, 'a bright yellow colour may be a dye', 's'))
put(U, 'term.43', title('Too little to show on a test') + rect(120, 100, 40, 440, '#e8f0f5', 4) + thin(100, 340, 700, 340, RED, 5) + T(720, 325, 'the test shows nothing below this line', 's', 'end')
    + rect(200, 300, 90, 240, '#9ccf6a', 2) + rect(320, 360, 90, 180, '#9ccf6a', 2) + rect(440, 420, 90, 120, '#9ccf6a', 2) + rect(560, 480, 90, 60, '#9ccf6a', 2)
    + T(245, 580, 'a lot', 's') + T(605, 580, 'a trace', 's') + T(400, 120, 'the amount present', 's') + T(670, 430, 'blank result', 's'))
put(U, 'term.46', title('Honey in a strong magnet') + rect(60, 170, 120, 290, '#d94a3a', 8) + rect(320, 170, 120, 290, '#3a6fd9', 8) + T(120, 160, 'N', 't') + T(380, 160, 'S', 't')
    + path('M215,290 L285,290 L285,390 Q285,430 250,430 Q215,430 215,390Z', '#e8a820') + rect(205, 260, 90, 36, '#8b5a2b', 6) + T(250, 500, 'small jar of honey', 's') + T(250, 130, 'strong magnet', 's')
    + rect(500, 230, 250, 190, '#232a4d', 12) + wl([(520 + i, 330 - 50 * math.exp(-((i - 70) / 12) ** 2) - 80 * math.exp(-((i - 150) / 10) ** 2)) for i in range(0, 211, 4)], '#ffd84a', 4) + T(625, 470, 'a wavy pattern', 's') + arrow(450, 320, 495, 320))
put(U, 'term.66', title('Something is wrong with this food') + circ(400, 340, 200, '#fff') + circ(400, 340, 150, '#fff6e0') + el(330, 330, 60, 40, '#f6c744') + el(450, 360, 50, 36, '#9ccf6a') + el(410, 290, 40, 30, '#e8593b') + tri(640, 160, 1.7) + T(400, 575, 'check before you eat', 's'))
U = 'sci.food.junk-food.L5'
put(U, 'term.8', title('School canteen rules') + rect(100, 200, 600, 14, BROWN, 4) + rect(100, 380, 600, 14, BROWN, 4)
    + rect(160, 130, 90, 70, '#e8593b', 6) + rect(300, 130, 90, 70, '#f6c744', 6) + rect(160, 310, 90, 70, '#e8593b', 6) + path('M470,310 L560,310 L550,380 L480,380Z', '#bfe3f5')
    + ''.join(thin(x - 20, y - 20, x + 110, y + 70, RED, 8) + thin(x + 110, y - 20, x - 20, y + 70, RED, 8) for x, y in ((150, 120), (290, 120), (150, 300), (460, 300)))
    + T(400, 460, 'HFSS foods: high in fat, salt, sugar', 's') + T(400, 520, 'not sold in the canteen', 't'))
put(U, 'term.16', title('Making a puffed corn snack') + path('M110,150 L230,150 L200,250 L140,250Z', '#f6c744') + rect(200, 250, 360, 70, STEEL, 12) + ''.join(thin(220 + 60 * k, 260, 250 + 60 * k, 310, GREY, 5) for k in range(6)) + rect(560, 255, 40, 60, '#8f8f98', 4)
    + ''.join(el(650 + 40 * k, 360 + 30 * k, 26, 14, '#f6c744', 20 * k) for k in range(3)) + T(170, 130, 'corn meal', 's') + T(380, 230, 'hot barrel, squeezed hard', 's') + T(640, 270, 'die', 's') + T(400, 520, 'it puffs as it leaves the die', 's')
    + arrow(600, 290, 640, 340))
put(U, 'term.23', title('Finding the bliss point') + rect(110, 110, 4, 380, INK, 0) + rect(110, 490, 600, 4, INK, 0) + wl([(130 + i, 480 - 300 * math.sin(math.pi * (i / 560) ** 1.2)) for i in range(0, 561, 8)], RED, 7)
    + dot(400, 188, 12, GREEN) + T(400, 150, 'bliss point', 't') + T(400, 540, 'more sugar', 's') + T(60, 300, 'liking', 's') + T(540, 445, 'too sweet again', 's'))
put(U, 'term.28', title('No added sugar') + path('M280,180 L520,180 L520,500 L280,500Z', '#f6a53a') + poly([(280, 180), (400, 110), (520, 180)], '#e8d9a8') + rect(310, 270, 180, 90, '#fff', 8)
    + T(400, 310, 'NO ADDED', 's') + T(400, 345, 'SUGAR', 's') + ''.join(rect(310 + 36 * k, 420, 26, 26, '#fff', 3) for k in range(4)) + T(400, 560, 'the fruit itself is full of sugar', 's'))
put(U, 'term.32', title('Chile: a black stop sign') + rect(220, 120, 360, 450, '#f4a6b8', 18) + poly([(290, 190), (510, 190), (580, 260), (580, 380), (510, 450), (290, 450), (220, 380), (220, 260)], '#1f2440')
    + T(400, 300, 'ALTO EN', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#1f2440"') + T(400, 345, 'AZÚCARES', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#1f2440"') + T(400, 510, 'front of the packet', 's'))
put(U, 'term.35', title('Sugar, bacteria, acid') + path('M300,200 Q300,130 370,150 Q400,160 430,150 Q500,130 500,200 Q500,330 470,380 Q450,420 440,330 Q420,300 400,330 Q380,420 360,380 Q300,330 300,200Z', '#fff')
    + ''.join(rect(520 + 28 * k, 140 + 34 * k, 26, 26, '#fff', 3) for k in range(3)) + T(640, 120, 'sugar', 's') + arrow(560, 250, 520, 250) + ''.join(el(250 + 20 * k, 230 + 15 * k, 18, 12, GREEN) for k in range(3)) + T(120, 330, 'bacteria', 's')
    + drop(400, 470, 1.3, ORG) + T(500, 480, 'acid, on the tooth', 's', 'start') + T(400, 575, 'lemon and vinegar are acids too', 's'))
put(U, 'term.42', title('A tax on sugary drinks') + path('M330,200 L470,200 L470,280 Q500,330 500,390 L500,520 L300,520 L300,390 Q300,330 330,280Z', '#8b3a2a') + rect(340, 150, 120, 50, '#c9ced8', 6)
    + rect(320, 360, 160, 90, '#fff', 6) + T(400, 415, 'SODA', 's') + path('M520,220 L640,220 L660,260 L640,300 L520,300Z', YEL) + T(580, 270, '+ tax', 's') + circ(220, 430, 40, '#d9b04a') + T(220, 440, '₹', 't') + T(400, 575, 'the price goes up a little', 's'))
put(U, 'term.14', title('Vanaspati kept for months') + path('M280,200 L520,200 L520,490 L280,490Z', STEEL) + rect(270, 170, 260, 40, '#9aa3b2', 6) + rect(290, 280, 220, 120, '#f6c744', 6) + T(400, 350, 'VANASPATI', 's')
    + el(150, 420, 50, 28, '#f28c28') + el(650, 420, 50, 28, '#e8a820') + el(150, 480, 40, 24, '#f6c744') + T(150, 540, 'sweets', 's') + T(650, 480, 'snacks', 's') + T(400, 570, 'cheap, and it keeps', 's'))

# ---------- forces ----------
U = 'sci.forces.balanced-forces.L5'
put(U, 'term.26', title('Bending a ruler') + '<path d="M120,300 Q400,160 680,300" fill="none" stroke="#1f2440" stroke-width="58" stroke-linecap="round"/><path d="M120,300 Q400,160 680,300" fill="none" stroke="#f6e08a" stroke-width="48" stroke-linecap="round"/>'
    + arrow(390, 190, 310, 200) + arrow(410, 190, 490, 200) + T(400, 125, 'top edge: stretched, pulled apart', 's') + arrow(310, 300, 380, 272) + arrow(490, 300, 420, 272) + T(400, 400, 'bottom edge: squashed, pushed together', 's'))
put(U, 'term.27', title('A plant cell full of water') + rect(180, 120, 440, 320, '#7ab648', 40) + rect(212, 152, 376, 256, '#bfe3f5', 24)
    + arrow(400, 225, 400, 170) + arrow(400, 335, 400, 390) + arrow(285, 280, 232, 280) + arrow(515, 280, 568, 280)
    + T(400, 285, 'water pushes out', 's') + T(400, 520, 'the stiff wall pushes back in', 's'))
U = 'sci.forces.flight.L5'
put(U, 'term.16', title('Kilograms and tonnes') + path('M180,300 Q150,200 220,170 Q290,200 260,300Z', '#d9b99a') + T(220, 340, '1 kg', 't') + T(220, 370, 'a bag of rice', 's') + T(400, 290, '× 1000', 't')
    + rect(500, 210, 220, 110, '#e8593b', 12) + circ(550, 335, 30, INK) + circ(670, 335, 30, INK) + rect(690, 230, 40, 40, '#bfe3f5', 4) + T(610, 400, '1 tonne', 't') + T(610, 430, 'a small truck', 's')
    + T(400, 540, '1 tonne = 1000 kg', 't'))
put(U, 'term.33', title('A boat with wings underwater') + rect(-10, 330, 820, 290, '#7cc4ee', 0) + wl(sine(-10, 330, 820, 8, 80), '#fff', 5)
    + path('M200,280 L560,280 L610,230 L240,230Z', '#c9a06a') + rect(330, 170, 90, 60, '#fff', 6) + thin(300, 280, 300, 440, INK, 8) + thin(500, 280, 500, 440, INK, 8) + path('M240,440 L360,440 L350,462 L240,462Z', STEEL) + path('M440,440 L560,440 L550,462 L440,462Z', STEEL)
    + T(400, 520, 'wings under water lift the boat', 's') + T(130, 160, 'hull rises', 's') + arrow(130, 175, 190, 235))
put(U, 'term.38', title('Pressure around a wing') + '<path class="o" d="M120,330 Q250,230 480,260 Q680,290 690,320 Q500,370 120,330Z" fill="#c9ced8"/>'
    + ''.join(wl(sine(110 + 20 * k, 140 + 28 * k, 600, 6, 100), BLUE, 3) for k in range(0))
    + circ(330, 150, 55, '#fff') + thin(330, 150, 350, 115, RED, 5) + T(330, 240, 'low pressure above', 's') + circ(330, 480, 55, '#fff') + thin(330, 480, 380, 460, RED, 5) + T(330, 570, 'higher pressure below', 's') + arrow(520, 450, 520, 360) + T(600, 440, 'lift', 't'))
U = 'sci.forces.four-forces.L5'
put(U, 'term.27', title('A galaxy with a faint ring') + '<ellipse cx="400" cy="320" rx="300" ry="190" fill="none" stroke="#7cc4ee" stroke-width="8" stroke-dasharray="14 10"/>'
    + '<ellipse class="o" cx="400" cy="320" rx="170" ry="60" fill="#232a4d"/>' + ''.join(dot(400 + r * math.cos(a), 320 + .35 * r * math.sin(a), 3, '#fff6e0') for r, a in ((60, 0), (100, 1), (130, 2), (90, 3), (140, 4), (110, 5), (70, 6))) + el(400, 320, 30, 12, '#ffd84a')
    + T(400, 545, 'what is the faint ring made of?', 's'))
put(U, 'term.30', title('A glowing dot and its cloud') + '<ellipse cx="400" cy="320" rx="230" ry="180" fill="#bfe3f5" opacity=".6"/><ellipse cx="400" cy="320" rx="150" ry="115" fill="#bfe3f5" opacity=".8"/>'
    + circ(400, 320, 16, '#ffd84a') + T(400, 400, 'nucleus', 's') + T(620, 190, 'cloud of electrons', 's'))
put(U, 'term.31', title('A shell, printed in rock') + path('M150,160 Q400,60 650,160 Q720,330 650,480 Q400,560 150,480 Q80,320 150,160Z', '#a9a39a') + '<path class="o" d="M300,330 Q300,230 400,230 Q500,230 500,330 Q500,400 400,420 Q300,400 300,330Z" fill="#c9bfa8"/>'
    + ''.join(wl([(400 + k * 28 - 14, 240), (400 + k * 14, 410)], INK, 3) for k in range(-3, 4)) + T(400, 560, 'a fossil shell', 's'))
U = 'sci.forces.normal-force.L5'
put(U, 'term.11', title('A magnet on a fridge door') + rect(480, 100, 110, 420, '#e8f0f5', 8) + rect(400, 280, 80, 110, '#e8593b', 8) + arrow(300, 335, 470, 335) + T(280, 300, 'pulls towards', 's', 'end') + T(280, 328, 'the door', 's', 'end') + T(535, 560, 'steel door', 's') + T(420, 262, 'magnet', 's'))
put(U, 'term.27', title('A gate in the cell wall') + rect(120, 220, 560, 70, YEL, 8) + rect(120, 290, 560, 70, '#f6c744', 8)
    + path('M340,210 L460,210 L440,290 L460,370 L340,370 L360,290Z', '#9b59b6') + circ(400, 290, 12, GREEN) + circ(400, 165, 12, GREEN)
    + arrow(400, 420, 400, 480) + T(400, 530, 'one molecule at a time', 's') + T(110, 440, 'inside', 's', 'start') + T(110, 170, 'outside', 's', 'start'))
put(U, 'term.38', title('Inside a kitchen scale') + rect(180, 200, 440, 60, '#e8f0f5', 8) + rect(180, 240, 440, 220, '#c9ced8', 8) + rect(270, 330, 260, 40, STEEL, 6).replace('class="o"', 'class="o" stroke-dasharray="1 0"')
    + path('M330,330 L330,300 L470,300 L470,330', '#9aa3b2') + T(400, 355, 'metal block', 's') + arrow(400, 140, 400, 195) + T(400, 125, 'load', 's') + T(400, 520, 'it bends a tiny bit under the load', 's') + rect(400, 560, 0, 0, '#fff', 0))
put(U, 'term.40', title('Heavy lorry, light bicycle') + ground(450) + rect(120, 300, 300, 120, '#e8593b', 8) + rect(420, 340, 70, 80, '#bfe3f5', 6) + circ(180, 435, 34, INK) + circ(370, 435, 34, INK) + circ(460, 435, 34, INK)
    + circ(580, 425, 30, '#fff6e0') + circ(700, 425, 30, '#fff6e0') + wl([(580, 425), (630, 360), (700, 425), (640, 425), (580, 425)], INK, 5) + wl([(630, 360), (660, 360), (700, 425)], INK, 5) + wl([(630, 360), (620, 335), (600, 335)], INK, 5)
    + arrow(260, 555, 260, 478) + arrow(640, 535, 640, 478) + T(260, 588, 'big push up', 's') + T(640, 570, 'small push up', 's'))
U = 'sci.forces.stretching-springs.L5'
put(U, 'term.16', title('A scale that reads low') + circ(250, 300, 110, '#fff') + thin(250, 300, 215, 215, RED, 6) + circ(250, 300, 9, INK) + T(250, 440, 'reads 1.3', 't') + T(250, 475, 'but the weight is 1.5', 's')
    + rect(520, 250, 160, 160, '#9aa3b2', 14) + T(600, 345, '1.5', 't') + thin(600, 150, 600, 250, INK, 6) + T(600, 130, 'known weight', 's') + T(400, 560, 'the scale is off by 0.2', 's'))
put(U, 'term.17', title('Reading it from the side') + rect(120, 260, 460, 80, '#f6e08a', 6) + ''.join(thin(150 + 40 * k, 260, 150 + 40 * k, 295 if k % 5 else 315, INK, 3) for k in range(11)) + poly([(358, 340), (342, 410), (374, 410)], RED)
    + circ(360, 100, 28, '#fff') + dot(360, 112, 12) + dashed(360, 130, 360, 330) + circ(600, 100, 28, '#fff') + dot(588, 112, 12) + dashed(588, 130, 364, 335) + T(360, 480, 'straight on: right reading', 's') + T(600, 190, 'from the side:', 's') + T(600, 215, 'wrong reading', 's'))
put(U, 'term.19', title('Bent a little, bent far') + T(220, 125, 'a little', 't') + ''.join(wl(p, INK, 16) for p in ([(110, 220), (110, 340), (260, 340), (260, 250), (190, 250)], [(480, 180), (480, 330), (660, 330), (660, 260), (560, 260)], [(480, 180), (440, 160)]))
    + ''.join(wl(p, STEEL, 8) for p in ([(110, 220), (110, 340), (260, 340), (260, 250), (190, 250)], [(480, 180), (480, 330), (660, 330), (660, 260), (560, 260)], [(480, 180), (440, 160)]))
    + T(220, 400, 'springs back', 's') + T(580, 125, 'far', 't') + T(580, 400, 'stays bent', 's') + T(400, 520, 'the paper clip has gone past its limit', 's'))
U = 'sci.forces.simple-machines.L5'
put(U, 'term.40', title('A drop of liquid metal') + path('M200,430 Q200,500 280,500 L520,500 Q600,500 600,430Z', '#e8f4fb') + el(400, 432, 190, 28, '#cfe3ee') + el(400, 428, 62, 22, '#c9ced8') + circ(412, 420, 8, '#fff') + T(400, 560, 'mercury, a metal that is a liquid', 's') + T(400, 330, 'a small silvery drop', 's'))
U = 'sci.frontiers.human-enhancement.L5'
put(U, 'term.6', title('A pacemaker') + path('M180,380 C60,300 70,200 130,200 C160,200 180,220 180,240 C180,220 200,200 230,200 C290,200 300,300 180,380Z', '#e8593b') + rect(540, 250, 120, 90, STEEL, 14) + dot(600, 295, 10, GREEN)
    + path('M540,280 C440,230 330,300 215,290', 'none', 5) + path('M540,310 C430,380 330,360 200,330', 'none', 5) + T(600, 380, 'about the size', 's') + T(600, 408, 'of a large coin', 's') + T(180, 440, 'heart', 's') + T(400, 540, 'two thin wires carry the signal', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
