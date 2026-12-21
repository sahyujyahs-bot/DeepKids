"""Code-drawn explanation cards for sci.weather.clouds-and-rain.L3, sci.water.rainwater-harvesting.L3 and
sci.seeds-and-life-cycles.seed-dispersal.L3: python3 app/build/drawings_py/expl_weather_rain_seeds.py <out dir>
writes <unit id>__expl.<n>.svg; render with render_svg.js, add with add_all.sh."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
from vehicles_phones_ripples import rect, lab, ground, cloud, puffs, CREAM, SKY, STEEL, RED, BLUE, GREEN, YEL, GREY
from waste_germs_seeds import zoom, rod, flame, WAT, tree, seed, sprout
from expl_heat_sun_water import title, split, sun
from water_plants_messages import water, pipe, pot

W, R, S = 'sci.weather.clouds-and-rain.L3', 'sci.water.rainwater-harvesting.L3', 'sci.seeds-and-life-cycles.seed-dispersal.L3'
o = {}


def thermo_(x, y): return ''


def put(u, k, body, bgc=CREAM): o[f'{u}__expl.{k}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def vap(x, y, n=3, dx=40): return ''.join(f'<path d="M{x + k * dx},{y} q-12,-30 0,-60 t0,-60" fill="none" stroke="#9bb5c8" stroke-width="6" stroke-linecap="round" stroke-dasharray="3 10"/>' for k in range(n))
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-40 Q30,0 0,28 Q-30,0 0,-40 Z" fill="{f}"/>', x, y, s)
def india(x, y, s=1): return g('<path class="o" d="M-60,-150 L40,-160 L90,-110 L70,-60 L110,-20 L60,20 L30,120 L0,160 L-30,110 L-60,40 L-110,-10 L-100,-80 Z" fill="#d8f0c8"/>', x, y, s)
def rainlines(x0, x1, y0, y1, n): return ''.join(f'<line x1="{x0 + k * (x1 - x0) / n}" y1="{y0}" x2="{x0 + k * (x1 - x0) / n - 12}" y2="{y1}" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for k in range(n + 1))

# ---- weather (L3) ----
put(W, 0, title('Water leaves any wet surface, at any temperature') + split() + '<ellipse class="o" cx="200" cy="420" rx="150" ry="30" fill="#8fd3f4"/>' + ''.join(dot(110 + k * 40, 380 - (k % 3) * 40, 6, '#4aa3df') for k in range(7)) + ''.join(arrow(110 + k * 60, 380 - (k % 2) * 20, 110 + k * 60, 300 - (k % 2) * 20).replace('<line', '<line style="stroke-width:3"') for k in range(1, 5)) + lab(200, 500, 'a puddle: dots leave the surface', 's')
    + line([(460, 230), (740, 230)], 5) + ''.join(f'<path class="o" d="M{490 + k * 110},230 v150 q30,14 60,0 v-150 z" fill="{["#4aa3df", "#e86a9a", "#f6c744"][k]}"/>' for k in range(3)) + sun(740, 130, 28) + vap(500, 210, 2, 110) + lab(600, 460, 'wet clothes dry faster in sun and wind', 's'))
put(W, 2, title('Only the water rises; salt and mud stay behind') + sun(100, 120, 36) + '<rect class="o" x="80" y="420" width="640" height="90" fill="#cfe9f7"/>' + ''.join(poly([(130 + k * 150, 420), (190 + k * 150, 420), (160 + k * 150, 350)], '#fff') for k in range(4)) + ''.join(dot(200 + k * 70, 400 - (k % 3) * 50, 7, '#4aa3df') for k in range(8)) + ''.join(arrow(200 + k * 140, 390, 200 + k * 140, 260) for k in range(4)).replace('<line', '<line style="stroke-width:3"') + lab(300, 540, 'blue dots (water) rise', 's').replace('x="300"', 'x="260"') + lab(580, 540, 'white salt stays', 's'))
put(W, 11, title('In tall clouds, rain begins as ice') + '<path class="o" d="M260,500 V240 Q260,120 400,120 Q540,120 540,240 V500 Z" fill="#fffdf5"/>' + ''.join(f'<path d="M{300 + k * 50},{150 + (k % 2) * 20} l10,-10 l10,10 l-10,10 z" fill="#bfe3f5" stroke="#1f2440" stroke-width="2"/>' for k in range(4)) + ''.join(circ(310 + k * 45, 240 + (k % 2) * 20, 10, '#cfe9f7') for k in range(4)) + '<line x1="200" y1="340" x2="600" y2="340" stroke="#e8593b" stroke-width="3" stroke-dasharray="10 8"/>' + lab(660, 345, 'melting line', 's').replace('x="660"', 'x="660"') + ''.join(drop(310 + k * 60, 420 + (k % 2) * 30, .45) for k in range(4)) + lab(660, 150, 'ice and small drops', 's').replace('x="660"', 'x="650"') + lab(660, 430, 'raindrops', 's') + lab(400, 570, 'ice crystals grow, fall, and melt below the line', 's'))
put(W, 12, title('A raindrop is bun-shaped, not teardrop-shaped') + ''.join(g(shape, x, 300) for shape, x in (('<circle class="o" r="22" fill="#4aa3df"/>', 130), ('<path class="o" d="M-50,0 Q-50,-50 0,-52 Q50,-50 50,0 Q50,36 0,32 Q-50,36 -50,0 Z" fill="#4aa3df"/>', 330), ('<path class="o" d="M-60,10 Q-60,-50 0,-50 Q60,-50 60,10 Q60,30 0,50 Q-60,30 -60,10 Z" fill="#4aa3df"/>', 540))) + ''.join(dot(500 + k * 20 + (k % 2) * 10, 240 + (k % 3) * 14, 5, '#4aa3df') for k in range(0)) + '<path class="o" d="M690,260 Q730,320 690,340 Q650,320 690,260 Z" fill="#e8e8e8"/><path d="M660,230 l60,140 m0,-140 l-60,140" stroke="#e8593b" stroke-width="10" stroke-linecap="round"/>' + lab(130, 400, 'small: ball', 's') + lab(330, 400, 'medium: bun', 's') + lab(540, 400, 'large: breaks apart', 's') + lab(690, 420, 'not a teardrop', 's'))
put(W, 14, title('One millimetre of rain is one litre on every square metre') + rect(90, 260, 130, 190, '#e8f6ff', 4) + water(96, 330, 118, 114) + rect(260, 220, 50, 230, '#e8f6ff', 6) + water(266, 330, 38, 114) + line([(340, 450), (340, 230)], 4) + ''.join(line([(340, 450 - k * 40), (362, 450 - k * 40)], 3) for k in range(6)) + '<line x1="90" y1="330" x2="340" y2="330" stroke="#e8593b" stroke-width="3" stroke-dasharray="8 8"/>' + lab(155, 490, 'wide bucket', 's') + lab(285, 520, 'narrow tumbler: same depth', 's')
    + rect(470, 300, 200, 160, '#d8b98a', 0) + '<path class="o" d="M540,260 h60 l-8,60 h-44 z" fill="#e8f6ff"/>' + water(546, 290, 48, 26) + lab(570, 500, '1 m² tile, 1 mm of rain = 1 litre', 's'))


# ---- rainwater (L3) ----
put(R, 2, title('Rain falls in a few months; keep it for the rest') + ''.join(rect(60 + k * 55, 430 - (h * 2.6), 40, h * 2.6, BLUE if h > 30 else '#cfe9f7', 0) + lab(80 + k * 55, 470, m, 's') for k, (m, h) in enumerate(zip('JFMAMJJASOND', (4, 4, 4, 6, 12, 90, 120, 100, 70, 14, 6, 4)))) + lab(400, 130, 'most of India: tall bars June to September', 's') + lab(400, 540, 'the dry months need what was saved', 's'))


# ---- seed dispersal (L3) ----
put(S, 1, title('Seedlings under the parent must share') + split() + ''.join(f'<path class="o" d="M{80 + k * 12},{300} h140 l-18,130 h-104 z" fill="#c0541e"/>'.replace(f'M{80 + k * 12}', 'M100') for k in range(1)) + '<path class="o" d="M100,330 h200 l-20,150 h-160 z" fill="#c0541e"/>' + ''.join(line([(125 + k * 9, 330), (110 + k * 9 + (k % 3) * 8, 220 - (k % 4) * 10)], 3, 'stroke="#7ab648"') for k in range(18)) + '<path class="o" d="M520,330 h200 l-20,150 h-160 z" fill="#c0541e"/>' + ''.join(line([(560 + k * 40, 330), (560 + k * 40, 210)], 11, 'stroke="#4f9d3a"') + el(560 + k * 40 - 20, 205, 22, 10, '#4f9d3a', -20) + el(560 + k * 40 + 20, 205, 22, 10, '#4f9d3a', 20) for k in range(3)) + lab(200, 540, 'crowded: thin and tangled', 's') + lab(620, 540, 'room to grow: sturdy', 's'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
