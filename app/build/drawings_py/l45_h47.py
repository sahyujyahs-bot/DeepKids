"""Code-drawn diagrams for Science units: city nature L4, habitats L4, lands and lives L4, how diseases spread L4,
asking questions L4. python3 app/build/drawings_py/l45_h47.py <out dir>   writes <unit id>__<slot key>.svg;
render with render_svg.js, then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#a9794a'
CY, HB, LB, LD, HL = 'sci.habitats.city-nature.L4', 'sci.habitats.habitats.L4', 'sci.habitats.lands-and-lives.L4', 'sci.health.how-diseases-spread.L4', 'sci.how-we-know.asking-questions.L4'

def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none'): return f'<path class="o" d="{d}" fill="{f}"/>'
def thin(x1, y1, x2, y2, col=INK, w=3, dash=False): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (' stroke-dasharray="8 7"' if dash else '') + '/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def tree(x, y, s=1): return g(rect(-6, 0, 12, 40, BROWN, 3) + circ(0, -12, 30, GREEN), x, y, s)
def bld(x, y, w, h, f='#b9a9c9'): return rect(x, y, w, h, f, 3) + ''.join(rect(x + 10 + i * 24, y + 12 + j * 30, 12, 14, '#fff2a0', 2) for i in range((w - 14) // 24) for j in range((h - 20) // 30))
def sun(x, y, r=34): return ''.join(thin(x, y, x + math.cos(a * math.pi / 4) * (r + 24), y + math.sin(a * math.pi / 4) * (r + 24), YEL, 6) for a in range(8)) + circ(x, y, r, YEL)

# ---- city nature ----
put(CY, 'term.4', title('City centre at night') + rect(-10, 440, 820, 170, '#6b8f4e', 0) + ''.join(tree(x, 400, .9) for x in (70, 150, 650, 740)) + ''.join(bld(x, y, w, 440 - y) for x, y, w in ((260, 280, 70), (340, 200, 90), (440, 250, 80), (530, 310, 60))) +
    '<path d="M20,190 L220,190 Q300,190 330,120 L530,120 Q560,190 640,190 L780,190" fill="none" stroke="#e8593b" stroke-width="7" stroke-linecap="round"/>' + T(100, 160, 'villages: cooler', 's') + T(430, 100, 'city: several degrees hotter', 's'))
put(CY, 'term.30', title('A rain garden in a sponge city') + path('M-10,300 L330,380 L330,440 L-10,440Z', '#c9b17a') + path('M470,380 L810,300 L810,440 L470,440Z', '#c9b17a') + path('M330,380 Q400,470 470,380 L470,440 L330,440Z', '#7a5a3a') +
    ''.join(tree(x, 405, .6) for x in (370, 400, 432)) + thin(0, 290, 330, 365, INK, 7) + thin(470, 365, 800, 290, INK, 7) + ''.join(arrow(x, y, x + 60, y + 14) for x, y in ((60, 250), (180, 280))) + ''.join(drop(x, y, .7) for x, y in ((130, 200), (240, 170), (540, 190), (660, 160))) +
    ''.join(arrow(400, 480, 400, 545) for _ in (0,)) + T(400, 590, 'water sinks in, not rushes away', 's') + T(400, 250, 'low end of the road', 's'))

# ---- habitats ----
def ice(x, y, s): return rect(x, y, 26 * s, 26 * s, '#d6f1fb', 4)
def panel_plate(cx, cy, cubes=3, melt=0): return path(f'M{cx - 70},{cy} L{cx + 70},{cy} L{cx + 55},{cy + 18} L{cx - 55},{cy + 18}Z', '#fff') + ''.join(ice(cx - 44 + i * 32, cy - 26 + melt * 8, 1 if not melt else .8) for i in range(cubes)) + (f'<ellipse cx="{cx}" cy="{cy + 2}" rx="{40 + melt * 10}" ry="5" fill="#8fd0f0"/>' if melt else '')
put(HB, 'summary', title('Four places for four ice cubes') + ''.join(rect(x, 90, 175, 400, '#fffaf0', 10) for x in (20, 215, 410, 605)) +
    rect(20, 200, 175, 14, '#c9b17a', 2) + sun(80, 150, 22) + panel_plate(108, 190, 3, 2) +
    rect(215, 90, 175, 400, '#9b9bb5', 10) + rect(215, 440, 175, 50, '#a9794a', 4) + panel_plate(302, 430, 3, 1) +
    rect(410, 90, 175, 400, '#fffaf0', 10) + panel_plate(497, 440, 3, 0) + path('M430,440 Q497,300 564,440Z', '#8fb8d8') +
    rect(605, 90, 175, 400, '#7a5a3a', 10) + panel_plate(692, 440, 3, 0) + rect(615, 100, 155, 10, '#5a3d28', 2) +
    ''.join(T(x, 530, t, 's') for x, t in ((107, 'sunny sill'), (302, 'shaded floor'), (497, 'under a bowl'), (692, 'in a cupboard'))) + T(400, 575, 'same ice, different small places', 's'))
rice = lambda x, y: el(x, y, 38, 15, '#fff4d8')
put(HB, 'term.7', title('One grain of rice') + rice(400, 260) + thin(360, 330, 440, 330, RED, 5) + thin(360, 318, 360, 342, RED, 5) + thin(440, 318, 440, 342, RED, 5) +
    T(400, 380, 'about 6 millimetres long', 't') + rect(150, 450, 500, 50, '#e8d9a0', 4) + ''.join(thin(150 + i * 25, 450, 150 + i * 25, 470 if i % 5 else 485, INK, 2) for i in range(1, 20)) + T(400, 545, 'a ruler: each long mark is 1 centimetre', 's') + T(400, 150, 'tiny, yet a whole seed', 's'))
put(HB, 'term.37', title('One hectare: about a football ground') + rect(190, 110, 420, 330, '#7cc45a', 6) + ''.join(thin(400 - 0, 110, 400, 440, '#fff', 4) for _ in (0,)) + circ(400, 275, 46, 'none').replace('fill="none"', 'fill="none" stroke="#fff" stroke-width="4"') + rect(190, 210, 60, 130, 'none', 0).replace('fill="none"', 'fill="none" stroke="#fff" stroke-width="4"') + rect(550, 210, 60, 130, 'none', 0).replace('fill="none"', 'fill="none" stroke="#fff" stroke-width="4"') +
    T(400, 480, '100 m', 't') + thin(190, 455, 610, 455, INK, 3) + T(160, 285, '100 m', 's', 'end') + T(400, 560, '100 m x 100 m = 1 hectare', 't'))
put(HB, 'expl.16', title('Habitat bands climb as the world warms') + path('M60,540 L400,140 L740,540Z', '#e8e8e8') + path('M135,452 L400,140 L665,452Z', '#c8d58a') + path('M200,376 L400,140 L600,376Z', '#7ab648') + path('M270,294 L400,140 L530,294Z', '#4f8f3a') + path('M345,204 L400,140 L455,204Z', '#f2f2f2') +
    ''.join(arrow(x, y, x + dx, y - 60) for x, y, dx in ((170, 480, 40), (250, 400, 40), (610, 400, -40), (540, 330, -30))) + T(400, 580, 'each band moves up the slope', 's') + T(560, 170, 'the top band', 's', 'start') + T(560, 200, 'runs out of mountain', 's', 'start'))
def quilt(x, y):
    cols = ['#4f8f3a', '#7ab648', '#a9d27a', '#c8d58a', '#6aa844', '#3f7a2f', '#8fc65a', '#b8dc8a', '#5a9a3a']
    return ''.join(rect(x + (i % 3) * 100, y + (i // 3) * 100, 100, 100, cols[i], 2) for i in range(9)) + ''.join(tree(x + (i % 3) * 100 + 50, y + (i // 3) * 100 + 40, .45 + (i % 4) * .1) for i in range(9))
put(HB, 'expl.12', title('One grand forest, or a patchwork?') + ''.join(rect(40 + i * 68, 440 - i * 70, 68, 70 + i * 70, c, 2) for i, c in enumerate(['#d8d8a0', '#a9d27a', '#7ab648', '#4f8f3a'])) + tree(274, 140, 1.1) +
    T(160, 575, 'old idea: one end forest', 's').replace('y="575"','y="575"') + quilt(450, 150) + T(600, 520, 'newer view: a quilt of', 's') + T(600, 550, 'patches of many ages', 's'))

# ---- lands and lives ----
put(LB, 'term.5', title('A plateau') + rect(-10, 380, 820, 230, '#9bd36b', 0) + path('M200,380 L260,250 L560,250 L620,380Z', '#c9b17a') + rect(260, 235, 300, 20, '#8fc65a', 4) + T(410, 215, 'high flat top', 's') + T(90, 450, 'lowland', 's') + T(710, 450, 'lowland', 's'))
put(LB, 'term.6', title('Flood water leaves silt') + rect(-10, 380, 820, 230, '#9bd36b', 0) + rect(-10, 360, 820, 22, '#8a6a4a', 0) + rect(-10, 120, 820, 240, '#6fb4e0', 0) + T(400, 240, 'brown water spreads', 's') + ''.join(thin(x, 200, x, 340, '#8a6a4a', 3, True) for x in (150, 300, 450, 600)) + T(400, 440, 'a thin layer of silt stays on the field', 's').replace('class="s"', 'class="s" style="fill:#1f2440"'))
put(LB, 'term.33', title('Water filling the ground') + rect(-10, 120, 820, 100, '#9bd36b', 0) + rect(-10, 220, 820, 130, '#b8946a', 0) + rect(-10, 350, 820, 250, '#7a5a3a', 0) + path('M-10,430 Q200,400 400,440 T810,420 L810,600 L-10,600Z', '#4aa3df') + T(400, 290, 'soil and gravel', 's') + T(400, 520, 'groundwater fills the lower layers', 's').replace('class="s"', 'class="s" style="fill:#1f2440"') + ''.join(arrow(x, 150, x, 215) for x in (200, 400, 600)) + ''.join(drop(x, 130, .5) for x in (200, 400, 600)))
put(LB, 'expl.8', title('A mountain, in bands') + path('M60,560 L400,120 L740,560Z', '#9bd36b') + ''.join(path(p, c) for p, c in (('M60,560 L740,560 L685,490 L115,490Z', '#3f7a2f'), ('M115,490 L685,490 L630,420 L170,420Z', '#4f8f5a'), ('M170,420 L630,420 L580,355 L220,355Z', '#b8c870'), ('M220,355 L580,355 L520,280 L280,280Z', '#c8d58a'), ('M280,280 L520,280 L455,190 L345,190Z', '#a9a9a9'), ('M345,190 L455,190 L400,120Z', '#f2f2f2'))) +
    T(400, 535, 'broad-leaved forest', 's') + T(400, 465, 'pine forest', 's') + T(400, 398, 'fields and a village', 's') + T(400, 322, 'grass', 's') + T(400, 242, 'bare rock', 's') + T(400, 168, 'snow', 's'))
put(LB, 'expl.18', title('Rain stops at the mountains') + rect(-10, 500, 820, 110, '#9bd36b', 0) + path('M260,500 L420,170 L580,500Z', '#8a8a9a') + path('M390,235 L420,170 L450,235Z', '#fff') + path('M600,500 L810,500 L810,470 Z', '#d9c28a') + rect(580, 470, 230, 40, '#e2cc94', 0) + ''.join(g(el(0, 0, 50, 24, '#b8c4d4') + el(-30, 8, 30, 18, '#b8c4d4') + el(30, 10, 30, 16, '#b8c4d4'), x, y) for x, y in ((90, 220), (200, 250))) + arrow(260, 250, 330, 280) + ''.join(thin(x, y, x - 6, y + 28, BLUE, 4) for x, y in ((310, 350), (340, 330), (370, 370))) + T(190, 430, 'wet side', 's') + T(690, 440, 'dry side', 's') + T(300, 580, 'rain falls here', 's', 'start').replace('x="300"', 'x="130"') + T(690, 580, 'little rain here', 's'))

# ---- how diseases spread ----


put(LD, 'expl.2', title('A sneeze, seen from the side') + rect(-10, 500, 820, 110, '#c9b17a', 0) + circ(110, 270, 50, '#f4c9a0') + ''.join(circ(x, y, r, BLUE) for x, y, r in ((190, 280, 8), (250, 330, 8), (310, 400, 8), (350, 460, 8), (240, 290, 6), (300, 350, 6))) + ''.join(dot(x, y, 3, '#7a8fa8') for x in range(220, 760, 38) for y in (190 + (x % 5) * 20, 300 + (x % 7) * 14, 120 + (x % 3) * 30)) +
    thin(110, 485, 480, 485, RED, 4) + T(300, 560, 'big drops fall within about 2 m', 's') + T(560, 90, 'tiny specks drift across the room', 's'))

# ---- asking questions ----
put(HL, 'expl.6', title('Inside the cold steel tumbler') + path('M270,150 L530,150 L505,470 L295,470Z', '#c9ced8') + path('M290,330 L510,330 L498,460 L302,460Z', '#8fd0f0') + ''.join(circ(x, y, 6, '#7a8fa8') for x, y in ((130, 200), (110, 280), (170, 360), (150, 440))) + ''.join(arrow(x, y, 258, y + 20) for x, y in ((140, 205), (120, 285), (180, 365), (160, 445))) + ''.join(drop(x, y, .5) for x, y in ((250, 260), (248, 330), (252, 400))) +
    T(130, 140, 'water vapour in air', 's') + T(400, 410, 'clear water inside', 's') + T(400, 530, 'drops grow on the outer wall', 's') + T(400, 565, 'the steel wall lets nothing through', 's'))
put(HL, 'term.7', title('A fork in the path') + '<path d="M400,520 L400,380 L220,220 M400,380 L580,220" fill="none" stroke="#a9794a" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>' + T(220, 170, 'the drops come', 's') + T(220, 200, 'from the air', 's') + T(580, 170, 'water seeps', 's') + T(580, 200, 'through the steel', 's') + T(400, 330, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(400, 575, 'a test tells the paths apart', 's'))
put(HL, 'expl.8', title('Age goes with both, but shoes and reading do not') + circ(400, 160, 70, '#f6d56b') + circ(180, 430, 70, '#a5c5d9') + circ(620, 430, 70, '#d9a5a5') + T(400, 150, 'age', 't') + T(180, 420, 'shoe size', 's') + T(620, 420, 'reading', 's') + T(620, 450, 'level', 's') + arrow(350, 215, 225, 375) + arrow(450, 215, 575, 375) + thin(260, 430, 540, 430, GREY, 4, True) + T(400, 480, 'no arrow between them', 's') + T(400, 560, 'two things that rise together need not cause each other', 's'))
sign = lambda x, y, a, t1, t2: thin(x, y + 20, x, y + 150, BROWN, 12) + poly([(x - 150 * a, y - 40), (x + 40 * a, y - 40), (x + 80 * a, y), (x + 40 * a, y + 40), (x - 150 * a, y + 40)], '#f6e0a0') + T(x - 55 * a, y - 4, t1, 's') + T(x - 55 * a, y + 24, t2, 's')
put(HL, 'expl.13', title('Which questions can we test?') + sign(240, 190, 1, 'can be', 'tested') + sign(560, 190, -1, 'needs', 'arguing about') + rect(60, 330, 340, 90, '#fffaf0', 6) + T(230, 385, 'Does it rain more in July?', 's') + rect(430, 330, 310, 90, '#fffaf0', 6) + T(585, 385, 'Which tea is nicer?', 's') + T(400, 520, 'count, measure, compare: that is testing', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
