"""Code-drawn kit pictures for experiments (flow.<id> slots): python3 app/build/drawings_py/flow_experiments.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow
from vehicles_phones_ripples import rect, lab, ground, YEL, RED, BLUE, GREEN, GREY, STEEL
from expl_heat_sun_water import title, sun, water
from waste_germs_seeds import WAT, BROWN
o = {}
def put(u, k, body): o[f'sci.{u}__flow.{k}'] = wrap(body)
def cell(x, y): return rect(x, y, 70, 120, '#8f8f98', 8) + rect(x + 22, y - 14, 26, 16, '#c9ced8', 3) + lab(x + 35, y + 75, '+', 't')
def bulb(x, y, on=False): return circ(x, y, 42, '#fff3a0' if on else '#e8ecf2') + rect(x - 22, y + 38, 44, 36, '#8f8f98', 4) + ('' if on else '')
def sw(x, y, closed): return dot(x, y, 8) + dot(x + 90, y, 8) + line([(x, y), (x + 90, y) if closed else (x + 80, y - 55)], 7)
def ice(x, y): return rect(x, y, 50, 50, '#cfeefc', 8)

# switches L3 e1: two switches, one bulb
put('electricity.switches.L3', 'e1', title('Two switches, one bulb') + cell(80, 330) + line([(115, 316), (115, 250), (200, 250)], 5) + sw(200, 250, False) + line([(290, 250), (330, 250)], 5) + sw(330, 250, True) + line([(420, 250), (520, 250), (520, 300)], 5) + bulb(520, 345) + line([(520, 420), (520, 500), (115, 500), (115, 450)], 5) + lab(245, 215, 'switch A', 's') + lab(375, 215, 'switch B', 's') + lab(400, 560, 'in a row: both must be closed', 's'))
# switches L3 e2: gap test
put('electricity.switches.L3', 'e2', title('Which things carry the current?') + cell(70, 310) + line([(105, 296), (105, 220), (300, 220)], 5) + dot(300, 220, 9) + dot(460, 220, 9) + line([(460, 220), (560, 220), (560, 300)], 5) + circ(560, 340, 36, '#e8ecf2') + line([(560, 376), (560, 480), (105, 480), (105, 430)], 5) + rect(320, 205, 120, 30, '#c9ced8', 6) + lab(380, 170, 'try in the gap', 's') + ''.join(g(shape, 150 + k * 140, 540) + lab(150 + k * 140, 585, t, 's') for k, (shape, t) in enumerate(((rect(-30, -12, 60, 24, '#d8b88a', 4), 'wood'), (rect(-30, -12, 60, 24, '#b9bec9', 4), 'key'), (rect(-30, -12, 60, 24, '#e8593b', 4), 'rubber'), (rect(-30, -12, 60, 24, '#f4f0e4', 4), 'paper')))))
# renewable e2: sun catcher black vs white
put('energy.renewable-and-not.L3', 'e2', title('Does black catch more of the Sun?') + sun(110, 120, 40) + ''.join(arrow(170 + k * 14, 150 + k * 22, 250 + k * 14, 270 + k * 22) for k in range(0)) + arrow(180, 160, 270, 290) + ''.join(poly([(230 + k * 260, 380), (410 + k * 260 - 100, 380), (410 + k * 260 - 100, 440), (230 + k * 260 - 30, 440)], c) for k, c in ((1, '#fff'),)) + rect(200, 330, 160, 90, '#1f2440', 6) + rect(460, 330, 160, 90, '#ffffff', 6) + rect(250, 270, 22, 60, '#e8ecf2', 4) + rect(510, 270, 22, 60, '#e8ecf2', 4) + dot(261, 320, 9, RED) + dot(521, 320, 9, '#e8a09a') + lab(280, 470, 'black paper', 's') + lab(540, 470, 'white paper', 's') + lab(400, 540, 'same Sun, same minutes: feel each one', 's'))
# using the sun e1: sun box
put('energy.using-the-sun.L3', 'e1', title('Sun box and open cup') + sun(120, 110, 40) + arrow(175, 150, 255, 250) + arrow(215, 125, 330, 220) + rect(240, 330, 220, 130, '#d8b88a', 6) + rect(262, 350, 176, 90, WAT, 6) + '<path class="o" d="M240,330 L280,270 H420 L460,330" fill="#cfeefc" opacity=".75"/>' + rect(520, 380, 70, 80, '#cfeefc', 6) + rect(526, 410, 58, 44, WAT, 2) + rect(620, 380, 70, 80, '#cfeefc', 6) + rect(626, 410, 58, 44, WAT, 2) + lab(350, 500, 'box with clear cover', 's') + lab(600, 500, 'open cups', 's').replace('600', '605') + lab(400, 560, 'same water, same Sun: which gets warmer?', 's'))
# vehicles e1: balloon rocket
put('energy.vehicles-and-fuels.L2', 'e1', title('Balloon rocket on a string') + line([(60, 300), (740, 300)], 4) + ''.join(dot(60 + 0, 300, 0)) + el(300, 330, 90, 55, RED) + poly([(210, 330), (170, 315), (170, 345)], RED) + rect(240, 300, 120, 12, '#d8b88a', 3) + arrow(150, 330, 70, 330) + arrow(400, 330, 560, 330) + lab(110, 380, 'air goes back', 's') + lab(520, 380, 'balloon goes forward', 's') + rect(60, 450, 680, 8, '#c9ced8', 3) + lab(400, 520, 'mark how far it goes each time', 's'))
# clothes L1 e1: sweater and ice
put('basic-needs.clothes.L1', 'e1', title('Which ice cube melts first?') + rect(110, 380, 220, 40, '#cfeefc', 8).replace('fill="#cfeefc"', 'fill="#e8ecf2"') + ice(195, 330) + lab(220, 460, 'ice in the open', 's') + '<path class="o" d="M470,320 q-10,-40 50,-40 h80 q60,0 50,40 v120 h-180 z" fill="#e8593b"/>' + ice(555, 360) + lab(580, 480, 'ice wrapped in a sweater', 's') + lab(400, 560, 'check both every 10 minutes', 's'))
# seed dispersal e2: sink or float
put('seeds-and-life-cycles.seed-dispersal.L3', 'e2', title('Sink or float?') + '<path class="o" d="M130,260 h540 l-40,260 h-460 z" fill="#e8f4fb"/>' + '<path d="M143,330 h514 l-30,190 h-454 z" fill="#8fd3f4" opacity=".85"/>' + ''.join(el(190 + k * 100, 322, 28, 14, '#8a5a2a') for k in range(3)) + circ(520, 322, 22, '#6b4a3a') + el(240, 480, 24, 14, '#8a5a2a') + el(360, 490, 22, 14, '#d9a05a') + el(470, 480, 22, 14, '#6b4a3a') + lab(250, 230, 'floats', 's') + lab(400, 580, 'sinks', 's') + arrow(250, 240, 250, 290).replace('<line', '<line opacity="0"'))
# plants near me e1: rolling drop
put('plants.plants-near-me.L1', 'e1', title('Which leaves push water off?') + ''.join(g(f'<path class="o" d="M-130,70 Q-30,-130 130,-70 Q60,100 -130,70 Z" fill="{c}"/><line class="o" x1="-120" y1="62" x2="110" y2="-60" style="stroke-width:3"/>', 220 + k * 340, 340, 1, -10 + k * 25) for k, c in enumerate(('#5fae4a', '#7ab648'))) + ''.join(circ(190 + k * 40, 320 - k * 25, 13, '#8fd3f4') for k in range(3)) + circ(510, 300, 22, '#8fd3f4') + lab(220, 480, 'drop rolls off', 's') + lab(560, 480, 'drop soaks in or sits', 's') + lab(400, 560, 'use a dropper or a spoon, one drop each', 's'))
# changing motion e2: ramp race
put('forces.changing-motion.L2', 'e2', title('Steeper ramp, faster ball?') + ground(480, '#d8b88a') + poly([(60, 480), (60, 330), (380, 480)], '#d8b88a') + circ(80, 310, 18, RED) + poly([(430, 480), (430, 200), (740, 480)], '#d8b88a') + circ(450, 180, 18, '#4aa3df') + arrow(110, 340, 250, 400).replace('<line', '<line opacity="0"') + lab(220, 540, 'low ramp', 's') + lab(590, 540, 'steep ramp', 's') + lab(400, 100, 'let go together; which gets to the floor first?', 's'))
# plant parts e2: chana
put('plants.plant-parts.L2', 'e2', title('Do seeds drink?') + rect(110, 300, 160, 190, '#e8f4fb', 12) + ''.join(el(150 + (k % 3) * 40, 440 + (k // 3) * -0, 17, 13, '#d9a05a') for k in range(3)) + lab(190, 530, 'dry chana', 's') + arrow(290, 400, 400, 400) + rect(430, 300, 160, 190, '#e8f4fb', 12) + water(433, 340, 154, 147) + ''.join(el(470 + (k % 3) * 40, 450, 26, 20, '#c58f4a') for k in range(3)) + lab(510, 530, 'after a night', 's') + lab(650, 300, 'bigger?', 's') + lab(400, 580, 'measure and count; hold both in your hand', 's'))
# safe at home e2: steel vs wood
put('health.safe-at-home.L2', 'e2', title('Steel or wood: which feels colder?') + rect(120, 330, 210, 40, '#b9bec9', 6) + rect(470, 330, 210, 40, '#d8b88a', 6) + ice(200, 280) + ice(550, 280) + lab(225, 420, 'steel plate', 's') + lab(575, 420, 'wooden board', 's') + lab(400, 520, 'same ice cubes: which melts faster?', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
