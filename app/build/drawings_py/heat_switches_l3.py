"""Code-drawn term cards for sci.states.expanding-when-hot.L3 and sci.electricity.switches.L3:
python3 app/build/drawings_py/heat_switches_l3.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js, add with add_all.sh."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

H, E = 'sci.states.expanding-when-hot.L3', 'sci.electricity.switches.L3'
RED, WAT, SKY, STEEL, COPPER, GRID = '#e8593b', '#8fd3f4', '#bfe3f5', '#c9ced8', '#b87333', '#f3f6fa'
o = {}


def put(u, k, body): o[f'{u}__term.{k}'] = wrap(body)
def rect(x, y, w, h, f, r=0): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def lab(x, y, s, c='s'): return text(x, y, s, c)
def wire(pts, c=COPPER): return line(pts, 8, f'stroke="{c}"')
def thermo(x, y, h, level, r=34):
    return (rect(x - 18, y, 36, h, '#fff', 18) + circ(x, y + h + r - 4, r, RED)
            + f'<rect x="{x - 9}" y="{y + h * (1 - level)}" width="18" height="{h * level + 10}" fill="{RED}"/>')
def particles(x, y, cols, rows, gap, shake=0, f='#4aa3df'):
    return ''.join(circ(x + c * gap + (shake * ((c * 7 + r * 3) % 5 - 2)), y + r * gap + (shake * ((c * 5 + r * 11) % 5 - 2)), 11, f) for c in range(cols) for r in range(rows))
def fl(x, y): return f'<path class="o n" d="M{x},{y} q-14,-30 0,-60 t0,-60"/>'
def bulb(x, y, on=False):
    return circ(x, y, 52, '#fff3a8' if on else '#eef1f5') + f'<path class="o n" d="M{x - 26},{y + 22} Q{x - 14},{y - 30} {x},{y} Q{x + 14},{y - 30} {x + 26},{y + 22}"/>' + rect(x - 24, y + 48, 48, 30, '#8f8f98', 6)
def flame(x, y, s=1): return g('<path class="o" d="M0,-70 Q40,-20 30,20 Q0,50 -30,20 Q-40,-20 0,-70 Z" fill="#f6a623"/><path d="M0,-30 Q18,0 12,22 Q0,32 -12,22 Q-18,0 0,-30 Z" fill="#fff0a0"/>', x, y, s)

# ---- expanding when hot ----
put(H, 0, rect(0, 0, 800, 600, '#fff6e0', 0).replace('class="o"', '') + rect(100, 360, 120, 140, '#cfe9f7', 20) + rect(140, 320, 40, 50, '#cfe9f7', 6)
    + '<path class="o" d="M150,325 Q80,300 90,340 Q100,380 170,330 Z" fill="#e8593b"/>' + lab(150, 540, 'cold: flat')
    + rect(540, 360, 120, 140, '#cfe9f7', 20) + rect(580, 320, 40, 50, '#cfe9f7', 6) + circ(600, 240, 80, RED).replace('class="o"', 'class="o"')
    + ''.join(arrow(600 + 95 * math.cos(a), 240 + 95 * math.sin(a), 600 + 150 * math.cos(a), 240 + 150 * math.sin(a)) for a in (-2.4, -1.57, -0.74))
    + lab(600, 540, 'warm: the balloon stands up') + lab(400, 90, 'Expand: to take up more room', 't'))
put(H, 1, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(60, 200, 680, 40, STEEL) + lab(400, 170, 'Noon, hot: the rail is longest')
    + arrow(40, 220, 56, 220) + arrow(760, 220, 744, 220)
    + rect(100, 400, 600, 40, STEEL) + arrow(90, 420, 140, 420) + arrow(710, 420, 660, 420) + lab(400, 380, 'Dawn, cool: it is a little shorter')
    + lab(400, 520, 'Contract: to take up less room', 't') + '<path class="o n" d="M740,200 V450" style="stroke-dasharray:6 6"/>')
put(H, 2, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path class="o" d="M150,330 H450 Q440,460 300,470 Q160,460 150,330 Z" fill="#e8593b"/>' + ''.join(fl(210 + k * 70, 310) for k in range(3))
    + rect(570, 250, 160, 30, '#cfe9f7', 12) + rect(630, 215, 40, 36, '#cfe9f7', 8) + arrow(470, 300, 560, 270) + arrow(470, 330, 560, 290)
    + lab(300, 520, 'hot bowl') + lab(650, 320, 'cool lid') + lab(400, 100, 'Heat moves from hot to cool', 't'))
put(H, 3, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path class="o" d="M430,270 H650 L630,470 H450 Z" fill="#cfe9f7"/>' + f'<path d="M437,330 H643 L630,466 H452 Z" fill="{WAT}"/>'
    + thermo(520, 130, 230, .45) + thermo(520, 130, 230, .45)[:0] + lab(520, 540, '') + rect(560, 100, 130, 60, '#fff', 12) + lab(625, 143, '27 °C', 't')
    + ''.join(f'<line class="o" x1="538" y1="{150 + k * 30}" x2="{556 if k % 2 == 0 else 548}" y2="{150 + k * 30}" style="stroke-width:3"/>' for k in range(7))
    + lab(400, 560, 'Temperature: how hot or cold something is', 't'))
put(H, 4, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + thermo(200, 110, 250, .02, 30) + thermo(600, 110, 250, .6, 30) + lab(200, 480, '0 °C: ice') + lab(600, 480, '30 °C: a sunny street')
    + rect(250, 340, 70, 70, '#e0f4ff', 10) + rect(640, 340, 70, 70, '#fff6e0', 0).replace('<rect', '<rect opacity="0"')
    + circ(700, 160, 40, '#f6c744') + lab(400, 560, 'Degree Celsius: the steps on this scale', 't'))
put(H, 6, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path class="o" d="M60,430 Q60,340 140,340 H300 L420,250 L460,280 L340,380 V440 Q340,500 260,500 H140 Q60,500 60,430 Z" fill="#c9ced8"/>'.replace('M60,430 Q60,340 140,340 H300 L420,250 L460,280 L340,380 V440 Q340,500 260,500 H140 Q60,500 60,430 Z', 'M50,440 Q50,350 140,350 H260 Q300,350 300,400 Q300,490 200,500 H130 Q50,500 50,440 Z')
    + '<path class="o n" d="M300,380 L560,250" style="stroke-width:26;stroke:#c9ced8"/><path class="o n" d="M300,380 L560,250" style="stroke-width:12;stroke:#e8ecf2"/>'
    + circ(600, 290, 190, '#fffdf5').replace('class="o"', 'class="o" style="stroke-width:6"') + particles(500, 200, 5, 4, 46, 4) + lab(600, 530, 'zoomed in: tiny particles shake', 's') + lab(400, 70, 'Particle: a tiny piece of matter', 't'))
put(H, 10, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path class="o" d="M120,150 H280 L260,330 H140 Z" fill="#cfe9f7"/>' + f'<path d="M135,230 H265 L260,326 H140 Z" fill="{WAT}"/>'
    + '<path d="M270,200 Q340,190 360,300" fill="none" stroke="#4aa3df" stroke-width="12" stroke-linecap="round"/>'
    + '<path class="o" d="M360,380 H720 Q700,500 540,510 Q380,500 360,380 Z" fill="#fff"/>' + f'<path d="M375,420 H705 Q690,495 540,500 Q390,495 375,420 Z" fill="{WAT}"/>'
    + lab(240, 380, 'jug') + lab(540, 560, 'bowl: the water takes its shape') + lab(400, 80, 'Liquid: flows to fit its container', 't'))
put(H, 11, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(250, 150, 300, 350, '#eaf6fb', 30) + rect(350, 90, 100, 70, '#eaf6fb', 8)
    + ''.join(circ(290 + (k * 83) % 220, 200 + (k * 61) % 260, 9, '#9bb5c8') for k in range(14)) + lab(400, 550, 'Gas: spreads through the whole bottle') + lab(400, 60, 'Gas', 't'))
put(H, 13, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path class="o" d="M470,330 H700 L680,520 H490 Z" fill="#cfe9f7"/>' + f'<path d="M477,380 H693 L680,516 H492 Z" fill="{WAT}"/>'
    + thermo(530, 110, 360, .08, 38).replace('cy="', 'cy="') + lab(180, 500, 'bulb in warm water') + lab(180, 260, 'liquid climbs the tube') + arrow(250, 270, 505, 330) + lab(400, 60, 'The bulb takes in heat first', 't'))
put(H, 18, rect(0, 0, 800, 600, SKY).replace('class="o"', '') + rect(0, 380, 800, 220, '#c9b17a')
    + '<path class="o n" d="M20,420 C250,420 300,330 400,330 C500,330 550,420 780,420" style="stroke-width:14;stroke:#6b6b78"/><path class="o n" d="M20,470 C250,470 300,380 400,380 C500,380 550,470 780,470" style="stroke-width:14;stroke:#6b6b78"/>'
    + ''.join(f'<rect class="o" x="{40 + k * 90}" y="{405 + (45 if 0.3 < k / 8 < 0.7 else 0) * 0 - (60 if 3 <= k <= 5 else 0) * (1 if k == 4 else .6)}" width="26" height="52" fill="#a07048" opacity="0"/>' for k in range(9))
    + circ(690, 110, 52, '#f6c744') + lab(400, 560, 'Buckling: hot rails push and bend sideways', 't'))
put(H, 19, rect(0, 0, 800, 600, SKY).replace('class="o"', '') + circ(400, 300, 170, '#2a2f45') + circ(400, 300, 118, '#fff6e0')
    + ''.join(arrow(400 + 118 * math.cos(a), 300 + 118 * math.sin(a), 400 + 70 * math.cos(a), 300 + 70 * math.sin(a)).replace('x1', 'x1') for a in [k * math.pi / 4 for k in range(8)])
    + circ(690, 100, 48, '#f6c744') + lab(400, 540, 'Pressure: the air pushes out on the tyre wall', 't'))
put(H, 25, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + circ(400, 420, 150, '#c9a36a') + circ(400, 420, 118, '#fff6e0') + circ(400, 420, 18, '#6b4a2a')
    + '<path class="o" d="M230,260 Q400,150 570,260" fill="none" style="stroke-width:34;stroke:#2a2f45"/>' + arrow(400, 110, 400, 150).replace('<line', '<line') + ''.join(fl(300 + k * 100, 190) for k in range(2)) + circ(400, 110, 0, '#fff')
    + lab(400, 70, 'A hot iron hoop is lowered onto a wooden wheel', 's') + lab(400, 590, 'Shrink fit: it cools, shrinks and grips tight', 's'))
put(H, 26, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + circ(400, 300, 230, '#2a2f45') + circ(400, 300, 195, '#c9a36a')
    + ''.join(line([(400, 300), (400 + 195 * math.cos(a), 300 + 195 * math.sin(a))], 14, 'stroke="#a07048"') for a in [k * math.pi / 6 for k in range(12)]) + circ(400, 300, 38, '#8a5a2a')
    + lab(400, 590, 'A cart wheel: a dark iron hoop around the wood', 's'))
put(H, 28, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(60, 300, 280, 170, '#e8f6ff', 12) + f'<rect x="76" y="330" width="248" height="124" fill="{WAT}"/>' + lab(200, 510, 'water')
    + rect(460, 300, 280, 170, '#e8f6ff', 12) + ''.join(f'<rect class="o" x="{480 + (k % 3) * 80}" y="{330 + (k // 3) * 62}" width="64" height="52" rx="8" fill="#e0f4ff"/>' for k in range(6)) + lab(600, 510, 'ice cubes')
    + arrow(360, 385, 440, 385) + lab(400, 350, 'cold') + lab(400, 100, 'Freeze: water turns into ice', 't'))
put(H, 32, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + circ(400, 220, 130, '#fff') + ''.join(line([(400 + 100 * math.cos(a), 220 + 100 * math.sin(a)), (400 + 118 * math.cos(a), 220 + 118 * math.sin(a))], 4) for a in [k * math.pi / 6 for k in range(12)])
    + line([(400, 220), (400, 150)], 8) + line([(400, 220), (460, 240)], 6) + line([(400, 350), (400, 450)], 8) + circ(400, 480, 38, '#c9a36a')
    + '<path class="o n" d="M300,520 Q400,570 500,520" style="stroke-dasharray:8 8"/>' + arrow(330, 440, 300, 500) + arrow(470, 440, 500, 500) + lab(400, 70, 'Pendulum: a weight swinging below a clock', 't'))
put(H, 34, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(0, 460, 800, 140, '#8f8f98').replace('class="o"', 'class="o"') + '<path class="o" d="M230,300 H570 L550,430 H250 Z" fill="#c9ced8"/><rect class="o" x="200" y="290" width="400" height="20" fill="#8f8f98"/>'
    + rect(570, 340, 90, 14, '#8f8f98') + ''.join(f'<path d="M{300 + k * 100},{270} q-30,-40 0,-80 t0,-80" fill="none" stroke="#9bb5c8" stroke-width="10" stroke-linecap="round" opacity=".8"/>' for k in range(3))
    + flame(400, 520, .7) + flame(330, 520, .6) + flame(470, 520, .6) + lab(400, 580, 'Steam: water that has boiled into a gas', 't').replace('class="t"', 'class="t"'))
put(H, 37, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path class="o" d="M200,160 H600 Q640,320 560,470 Q400,510 240,470 Q160,320 200,160 Z" fill="#c0541e"/>'
    + ''.join(dot(250 + (k * 71) % 300, 200 + (k * 53) % 240, 6, '#7a2f0a') for k in range(18)) + f'<path d="M560,470 Q600,520 580,560" stroke="#4aa3df" stroke-width="10" fill="none" stroke-linecap="round"/>'
    + circ(582, 566, 10, '#4aa3df') + lab(400, 100, 'Porous: tiny holes let water seep through', 't'))
put(H, 8, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(250, 240, 300, 250, '#e8f6ff', 24) + rect(250, 200, 300, 52, '#8f8f98', 14) + arrow(120, 220, 250, 225) + arrow(120, 380, 260, 380) + lab(120, 190, 'steel lid') + lab(120, 345, 'glass jar')
    + lab(400, 80, 'Materials: what a thing is made of', 't'))

# ---- switches ----
put(E, 9, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + circ(400, 300, 230, '#fffdf5').replace('class="o"', 'class="o" style="stroke-width:7"')
    + rect(160, 240, 190, 18, STEEL) + circ(430, 250, 22, '#8f8f98') + rect(445, 238, 190, 18, STEEL).replace('x="445"', 'x="460"') + '<path class="o n" d="M350,250 L430,250" style="stroke-dasharray:6 8"/>'
    + lab(400, 400, 'a tiny gap: no touch, no electricity') + lab(400, 560, 'Gap', 't'))
put(E, 14, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(150, 180, 500, 280, '#d8b98a') + circ(400, 300, 26, '#e8c36a') + line([(400, 300), (330, 380)], 12, 'stroke="#e8c36a"') + line([(400, 300), (470, 380)], 12, 'stroke="#e8c36a"')
    + lab(400, 130, 'Split pin: the legs bend flat behind the card', 't') + lab(400, 520, 'front of the card'))
put(E, 22, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(0, 440, 800, 160, '#a07048') + rect(250, 90, 190, 350, '#f4f6f8', 14) + rect(262, 120, 166, 6, '#c9ced8') + line([(440, 260), (500, 260), (500, 440), (500, 560)], 8, 'stroke="#4f9d3a"')
    + line([(440, 264), (504, 264), (504, 440)], 3, 'stroke="#f6c744"').replace('stroke-width:3', 'stroke-width:3;stroke-dasharray:14 10') + '<path class="o n" d="M440,560 H560 M470,580 H530 M490,600 H510" style="stroke-width:5"/>'.replace('M490,600 H510', '')
    + lab(400, 60, 'Earth wire: carries stray current into the ground', 't'))
put(E, 25, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(260, 140, 280, 300, '#e9ecef', 14) + rect(350, 200, 100, 180, '#fff', 8) + '<path class="o" d="M400,230 L370,330 L430,330 Z" fill="#e8593b"/>'.replace('M400,230 L370,330 L430,330 Z', 'M385,235 H415 V330 H385 Z')
    + arrow(470, 260, 470, 340) + lab(400, 100, 'Trip: the breaker snaps off', 't') + lab(400, 490, 'too much current: the lever drops'))
put(E, 36, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(150, 270, 400, 36, '#8f8f98', 8) + ''.join(f'<ellipse class="o n" cx="{200 + k * 38}" cy="288" rx="20" ry="46" style="stroke:{COPPER};stroke-width:8"/>' for k in range(9))
    + rect(580, 230, 100, 120, '#e8c36a', 10) + lab(630, 300, 'cell') + wire([(580, 260), (560, 260), (556, 200), (200, 200), (200, 245)]) + wire([(580, 330), (560, 330), (556, 390), (150, 390), (150, 288), (186, 288)])
    + lab(300, 460, 'Coil: wire wound round an iron nail', 's') + lab(400, 100, 'Coil', 't'))
put(E, 35, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + rect(120, 300, 180, 80, '#8f8f98', 8) + ''.join(f'<ellipse class="o n" cx="{140 + k * 28}" cy="340" rx="14" ry="50" style="stroke:{COPPER};stroke-width:7"/>' for k in range(6))
    + rect(340, 330, 12, 100, '#8f8f98') + '<path class="o" d="M345,310 L560,310" style="stroke-width:22;stroke:#c9ced8"/>' + circ(560, 350, 14, COPPER) + rect(500, 380, 120, 30, '#6b6b78') + arrow(300, 300, 330, 300)
    + lab(210, 230, 'coil pulls') + lab(560, 460, 'contact') + lab(400, 80, 'Relay: a small current switches a big one', 't'))
put(E, 39, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<path d="M40,300 q15,-14 30,0 t30,0 t30,0" fill="none" stroke="#1f2440" stroke-width="5"/>' + arrow(160, 300, 250, 300)
    + '<polygon class="o" points="260,200 260,400 480,300" fill="#fff"/>' + lab(335, 310, 'amp', 's') + arrow(500, 300, 560, 300)
    + '<path d="M580,300 q40,-120 80,0 t80,0" fill="none" stroke="#1f2440" stroke-width="7"/>' + lab(70, 340, 'small signal') + lab(660, 400, 'big signal') + lab(400, 100, 'Amplifier: makes a signal bigger', 't'))
put(E, 42, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + ''.join(
    line([(300 + 120 * math.sin(k * .55), 80 + k * 38), (500 - 120 * math.sin(k * .55), 80 + k * 38)], 9, f'stroke="{["#e8593b", "#4aa3df", "#f6c744", "#7ab648"][k % 4]}"') for k in range(13))
    + '<path class="o n" d="' + ' '.join(('M' if k == 0 else 'L') + f'{300 + 120 * math.sin(k * .55)},{80 + k * 38}' for k in range(13)) + '" style="stroke-width:9"/><path class="o n" d="' + ' '.join(('M' if k == 0 else 'L') + f'{500 - 120 * math.sin(k * .55)},{80 + k * 38}' for k in range(13)) + '" style="stroke-width:9"/>'
    + lab(660, 300, 'DNA: a twisted ladder', 's'))
put(E, 54, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + circ(400, 220, 110, '#fff') + '<path class="o n" d="M300,260 A100,100 0 0 1 500,260"/>' + line([(400, 250), (460, 170)], 8)
    + circ(400, 250, 10, INK) + lab(400, 310, 'A', 't') + rect(130, 400, 100, 120, '#e8c36a', 10) + lab(180, 470, 'cell') + wire([(180, 400), (180, 340), (330, 340)]) + wire([(470, 340), (620, 340), (620, 430)]) + bulb(620, 470) + wire([(180, 520), (180, 570), (620, 570), (620, 548)])
    + lab(400, 60, 'Ammeter: a meter that measures the current', 't'))
put(E, 55, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + line([(60, 520), (260, 280)], 70, f'stroke="{COPPER}"') + circ(560, 270, 200, '#fffdf5').replace('class="o"', 'class="o" style="stroke-width:6"')
    + circ(560, 270, 18, '#e8593b') + '<ellipse class="o n" cx="560" cy="270" rx="100" ry="38" style="stroke-dasharray:6 8"/>' + circ(660, 270, 10, '#4aa3df') + arrow(330, 330, 380, 300)
    + lab(560, 520, 'Atom: a tiny centre with a tiny speck around it', 's') + lab(400, 60, 'Atom', 't'))
put(E, 51, rect(0, 0, 800, 600, '#fff6e0').replace('class="o"', '') + '<rect class="o" x="120" y="200" width="320" height="130" rx="65" fill="#d9dde3"/><ellipse class="o" cx="120" cy="265" rx="40" ry="65" fill="#eef1f5"/>'
    + '<path class="o" d="M480,330 L720,300 L740,360 L500,400 Z" fill="#dfe3ea"/>' + lab(280, 380, 'a roll of foil') + lab(620, 440, 'a strip, folded') + lab(400, 100, 'Foil: a thin sheet of metal', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
