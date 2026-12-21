"""Code-drawn diagrams for ice ages, wind and air, cells and cells-divide (flat style).
python3 app/build/drawings_py/l45_h131.py <out dir>   writes <unit id>__<slot key>.svg files."""
import math, os, sys
from insects_l3 import wrap, el, circ, dot, line, text, g, arrow, curve, swatch

SKY, WATER, ICE, RED, GREEN, YEL, BLUE, BROWN = '#bfe3f5', '#5aa9d6', '#dff1fa', '#e8593b', '#5fae4a', '#f6c445', '#3b82c4', '#a9794a'
ICEU, WIND, LIFE, CELLS = 'sci.weather.ice-ages.L5', 'sci.weather.wind-and-air.L5', 'sci.what-is-life.cells-divide.L5', 'sci.what-is-life.cells.L5'

def rect(x, y, w, h, f, r=0): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def ring(cx, cy, r, a0, a1):
    p = lambda a: (round(cx + r * math.cos(math.radians(a))), round(cy + r * math.sin(math.radians(a))))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return curve(f'M{x0},{y0} A{r},{r} 0 0 1 {x1},{y1}')
def cell(cx, cy, rx, ry, f='#f7c6d0', nuc=True):
    return el(cx, cy, rx, ry, f) + (el(cx, cy, rx * .38, ry * .38, '#9b6bb5') if nuc else '')
def chrom(x, y, col, s=1, rot=0):
    b = el(-6 * s, 0, 5 * s, 16 * s, col, 25) + el(6 * s, 0, 5 * s, 16 * s, col, -25)
    return g(b, x, y, 1, rot)
def graph_axes(x0=70, y0=500, x1=740, y1=80):
    return f'<polyline class="o n" points="{x0},{y1} {x0},{y0} {x1},{y0}"/>'

def circle_of_arrows():
    return wrap(''.join(ring(400, 300, 150, a, a + 70) for a in (-80, 10, 100, 190)))
def orbit():
    b = el(400, 300, 300, 200, 'none', 0, 'stroke-dasharray="3 12"') + circ(560, 300, 50, YEL) + circ(100, 300, 26, WATER)
    return wrap(b + text(560, 395, 'Sun', 's') + text(100, 355, 'planet', 's', 'start') + text(400, 70, 'orbit', 't'))
def circle_oval():
    b = circ(200, 300, 130, '#e9f4d8') + el(590, 300, 190, 95, '#fbe2c0') + circ(590, 300, 22, YEL)
    return wrap(b + text(200, 500, 'a circle', 't') + text(590, 500, 'a stretched oval', 't'))
def ice_bubbles():
    b = path('M180,180 L560,150 L620,420 L230,470 Z', ICE)
    for x, y, r in ((300, 250, 14), (410, 220, 10), (480, 320, 16), (340, 370, 11), (440, 410, 9), (530, 240, 8)): b += circ(x, y, r, '#fff')
    return wrap(b + text(400, 548, 'tiny air bubbles', 't') + arrow(620, 90, 500, 305) + text(655, 80, 'bubble', 's'))
def water_molecule():
    b = line([(400, 280), (260, 400)], 8) + line([(400, 280), (540, 400)], 8) + circ(400, 280, 80, RED) + circ(260, 400, 45, '#cfd8e8') + circ(540, 400, 45, '#cfd8e8')
    return wrap(b + text(400, 295, 'O', 't') + text(260, 412, 'H', 't') + text(540, 412, 'H', 't') + text(400, 80, 'water: H₂O', 't') + text(400, 540, 'oxygen and 2 hydrogen', 's'))
def two_spheres():
    b = circ(200, 300, 80, '#7aa6d6') + circ(600, 300, 50, '#f2b36b') + arrow(300, 300, 380, 300) + arrow(500, 300, 420, 300)
    return wrap(b + text(400, 130, 'gravity pulls both', 't') + text(200, 430, 'big', 's') + text(600, 400, 'small', 's'))
def u_and_v():
    b = path('M30,160 L130,160 Q160,430 230,470 Q300,430 340,160 L370,160 L370,520 L30,520 Z', '#c9b8a0')
    b += path('M430,160 L520,160 L590,400 L660,160 L770,160 L770,520 L430,520 Z', '#c9b8a0') + path('M565,470 L590,400 L615,470 Z', WATER)
    b += path('M130,160 Q160,430 230,470 Q300,430 340,160 Z', ICE)
    return wrap(b + text(200, 100, 'glacier: a U', 't') + text(600, 100, 'river: a V', 't'))
def holocene():
    b = rect(60, 230, 600, 120, '#aac4dd') + rect(660, 230, 80, 120, GREEN)
    return wrap(b + text(360, 300, 'long ice age', 't') + text(700, 450, 'Holocene', 's') + arrow(700, 415, 700, 355) + text(400, 160, 'the last 11,700 years', 't') + arrow(700, 175, 700, 225))
def ice_timeline():
    b = ''
    x = 60
    for i in range(14):
        w = 80 if i % 2 == 0 else 24
        b += f'<rect class="o" x="{x}" y="220" width="{w}" height="140" fill="{"#8ab8e0" if i % 2 == 0 else "#f6a860"}"/>'
        x += w
    b += arrow(700, 500, 700, 370)
    return wrap(b + text(400, 130, 'the present ice age: 2.6 million years', 't') + text(700, 540, 'we are here', 's') + swatch(110, 430, '#8ab8e0', 'cold') + swatch(250, 430, '#f6a860', 'mild'))
def sawtooth():
    pts = [(90, 150)]
    for i in range(8): pts += [(150 + 80 * i, 380), (170 + 80 * i, 150)]
    return wrap(graph_axes() + line(pts, 5, 'stroke="#3b82c4"') + text(400, 560, '800,000 years ago to today', 's') + text(30, 90, 'warmer', 's', 'start')
                + text(400, 450, 'slow slides, quick climbs', 's') + text(700, 120, 'today', 's'))
def cells_dividing_two():
    return wrap(cell(150, 300, 100, 100) + arrow(270, 300, 350, 300) + cell(500, 210, 85, 85) + cell(500, 400, 85, 85) + text(150, 450, 'one cell', 's') + text(520, 540, 'two identical cells', 's'))
def bucket():
    b = path('M270,200 L290,500 L510,500 L530,200 Z', '#d6e6f0') + path('M277,290 L291,500 L509,500 L523,290 Z', WATER) + rect(380, 100, 40, 25, '#9aa0b0')
    b += arrow(400, 140, 400, 260) + arrow(400, 505, 400, 565)
    return wrap(b + text(520, 145, 'new cells in', 's', 'start') + text(430, 570, 'old cells out', 's', 'start') + text(400, 360, 'steady level', 's'))
def doubling():
    b, ys = '', lambda n, j: 300 + (j - (n - 1) / 2) * 30
    for i, n in enumerate((1, 2, 4, 8, 16)):
        x = 80 + i * 160
        for j in range(n):
            if i < 4:
                for k in (0, 1): b += line([(x, ys(n, j)), (x + 160, ys(n * 2, j * 2 + k))], 2.5)
        b += ''.join(circ(x, ys(n, j), 12, '#f7c6d0') for j in range(n)) + text(x, 570, str(n), 't')
    return wrap(b)
def cell_split():
    b = cell(130, 300, 80, 80, '#f7c6d0', False) + arrow(230, 300, 290, 300)
    b += path('M320,300 Q360,215 400,300 Q360,385 320,300', '#f7c6d0') + path('M400,300 Q440,215 480,300 Q440,385 400,300', '#f7c6d0')
    b += arrow(520, 300, 580, 300) + cell(640, 220, 60, 60, '#f7c6d0', False) + cell(640, 390, 60, 60, '#f7c6d0', False)
    return wrap(b + text(130, 430, 'one cell', 's') + text(640, 500, 'two cells', 's'))
def turnover():
    b = circ(400, 300, 70, RED) + circ(400, 300, 24, '#b83a28') + curve('M290,220 A140,140 0 0 1 400,150') + curve('M510,380 A140,140 0 0 1 400,450')
    return wrap(b + text(250, 195, 'new cells in', 's', 'end') + text(550, 495, 'old cells out', 's', 'start') + text(400, 560, 'a drop of blood', 't'))
def cells_pie():
    b = circ(400, 300, 190, RED) + f'<path class="o" d="M400,300 L400,110 A190,190 0 0 1 446,118 Z" fill="#f4e7b0"/>' + f'<path class="o" d="M400,300 L446,118 A190,190 0 0 1 461,121 Z" fill="#cfd8e8"/>'
    return wrap(b + text(250, 330, 'red blood cells', 't') + arrow(560, 90, 440, 112) + text(570, 85, 'platelets', 's', 'start') + arrow(640, 160, 462, 128) + text(580, 190, 'all the rest', 's', 'start'))
def egg_sperm():
    b = circ(280, 300, 130, '#f7d6a0') + circ(280, 300, 40, '#e8b060') + el(600, 300, 28, 18, '#d6e6f0') + line([(570, 300), (500, 340), (450, 300), (400, 340)], 4)
    return wrap(b + text(280, 480, 'egg cell: 23', 't') + text(580, 380, 'sperm: 23', 't'))
def fertilisation():
    b = circ(300, 300, 120, '#f7d6a0') + circ(300, 300, 34, '#e8b060') + el(470, 240, 28, 17, '#d6e6f0', 35) + line([(490, 220), (550, 170), (600, 190)], 4)
    return wrap(b + text(300, 470, 'egg + sperm', 't') + text(400, 80, '23 + 23 = 46', 't') + text(300, 520, 'one cell with 46', 's'))
def mitosis_meiosis():
    b = text(200, 70, 'copies', 't') + text(600, 70, 'half sets', 't')
    b += cell(200, 130, 55, 35) + arrow(200, 170, 200, 215) + cell(130, 270, 55, 40) + cell(270, 270, 55, 40) + text(200, 360, 'one cell → two identical', 's')
    b += cell(600, 130, 55, 35) + arrow(600, 170, 600, 215)
    for x, c in zip((480, 560, 640, 720), ('#f7c6d0', '#f6d98a', '#b9e0a5', '#a9cdf0')): b += cell(x, 270, 36, 36, c)
    return wrap(b + text(600, 360, 'one cell → four different', 's') + line([(400, 100), (400, 400)], 3, 'stroke-dasharray="6 8"'))

def sea_breeze():
    b = rect(0, 400, 400, 200, WATER) + rect(400, 400, 400, 200, '#d9b97a') + circ(660, 110, 50, YEL)
    b += curve('M200,380 L560,380') + curve('M640,360 Q700,250 600,180') + curve('M600,170 L200,170') + curve('M180,180 Q120,260 190,350')
    return wrap(b + text(200, 480, 'sea: cooler', 's') + text(600, 480, 'land: warmer', 's') + text(400, 360, 'cool air in', 's') + text(400, 140, 'air returns high', 's'))
def water_box(step):
    b = rect(60, 100, 680, 380, '#fff') + rect(130, 200, 540, 220, '#cfe9f7', 6)
    ice = lambda x: ''.join(rect(x + dx, 340 + dy, 36, 36, '#f4fbff', 4) for dx, dy in ((0, 0), (40, 0), (20, -38)))
    if step == 0: b += ice(135)
    if step == 1: b += ice(135) + circ(190, 230, 9, BLUE) + arrow(190, 160, 190, 215) + circ(640, 211, 9, RED)
    if step == 2:
        b += ice(135) + line([(200, 405), (400, 410), (640, 400)], 9, 'stroke="#3b82c4"') + line([(640, 215), (400, 212), (240, 218)], 9, 'stroke="#e8593b"')
        b += arrow(300, 440, 520, 440) + arrow(520, 180, 300, 180)
    if step == 3:
        b += ice(325) + line([(380, 405), (200, 410)], 9, 'stroke="#3b82c4"') + line([(430, 405), (620, 410)], 9, 'stroke="#3b82c4"')
        b += arrow(330, 445, 200, 445) + arrow(470, 445, 620, 445)
    return wrap(b + text(400, 560, ['still water, a paper behind', 'blue drop, red drop', 'side view: watch the colours move', 'ice in the middle'][step], 's'))
def bowl(cx, f, cubes=False):
    b = path(f'M{cx-120},440 Q{cx-110},540 {cx},545 Q{cx+110},540 {cx+120},440 Z', f)
    return b + (''.join(rect(cx - 50 + i * 40, 455 + (i % 2) * 12, 30, 30, '#f4fbff', 4) for i in range(3)) if cubes else '')
def bottle(cx, balloon, lift=0):
    b = rect(cx - 55, 280 + lift, 110, 200, '#dff1fa', 18) + rect(cx - 22, 220 + lift, 44, 70, '#dff1fa', 6) + rect(cx - 28, 214 + lift, 56, 14, '#9aa0b0', 4)
    if balloon == 'limp': b += el(cx + 40, 210 + lift, 40, 14, '#e8593b', -12)
    if balloon == 'up': b += el(cx, 130 + lift, 62, 92, '#e8593b')
    if balloon == 'sag': b += path(f'M{cx-26},{232+lift} Q{cx},{262+lift} {cx+26},{232+lift}', '#e8593b')
    return b
def bottle_balloon(step):
    if step == 0: b = bowl(130, '#f6b08a') + bowl(670, '#9fd0ee', True) + bottle(400, 'limp') + text(130, 580, 'warm', 's') + text(670, 580, 'ice water', 's')
    if step == 1: b = bottle(400, 'up', -30) + bowl(400, '#f6b08a') + text(400, 585, 'warm water: balloon puffs up', 's')
    if step == 2: b = bottle(400, 'sag', -30) + bowl(400, '#9fd0ee', True) + text(400, 585, 'ice water: balloon sags', 's')
    return wrap(b)

BUILD = {
    (ICEU, 'term.11'): circle_of_arrows, (ICEU, 'term.15'): orbit, (ICEU, 'term.16'): circle_oval, (ICEU, 'term.23'): ice_bubbles,
    (ICEU, 'term.25'): water_molecule, (ICEU, 'term.44'): two_spheres, (ICEU, 'term.10'): u_and_v, (ICEU, 'term.5'): holocene,
    (ICEU, 'expl.5'): ice_timeline, (ICEU, 'expl.6'): sawtooth,
    (WIND, 'summary'): sea_breeze, **{(WIND, f'setup.e1.{i}'): (lambda i=i: water_box(i)) for i in range(4)},
    **{(WIND, f'setup.e2.{i}'): (lambda i=i: bottle_balloon(i)) for i in range(3)},
    (LIFE, 'expl.0'): mitosis_meiosis, (LIFE, 'term.4'): egg_sperm, (LIFE, 'term.5'): fertilisation,
    (CELLS, 'term.5'): cell_split, (CELLS, 'term.6'): doubling, (CELLS, 'term.7'): turnover, (CELLS, 'expl.4'): bucket, (CELLS, 'expl.2'): cells_pie,
}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for (u, k), fn in BUILD.items(): open(os.path.join(sys.argv[1], f'{u}__{k}.svg'), 'w').write(fn())
