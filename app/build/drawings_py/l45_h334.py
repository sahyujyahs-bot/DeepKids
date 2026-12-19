"""Code-drawn diagrams for Science L5 units (earth, plants, sky, sound, dissolving).
python3 app/build/drawings_py/l45_h334.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def night(): return '<rect width="800" height="600" fill="#1f2a55"/>' + stars(60)
def tx(x, y, s, a='middle'): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="fill:#fff6e0;stroke:#1f2a55">{s}</text>'
def satellite(x, y, s=1, rot=0):
    b = rect(-22, -16, 44, 32, '#d7dbe6', 4) + rect(-92, -10, 62, 20, '#3a6ea5', 2) + rect(30, -10, 62, 20, '#3a6ea5', 2) + circ(0, 24, 10, YEL) + thin(0, 16, 0, 22, INK, 3)
    return g(b, x, y, s, rot)
def earth_layers(cx, cy, k=1):
    return circ(cx, cy, 230 * k, '#b79d6b') + circ(cx, cy, 212 * k, '#e8893b') + circ(cx, cy, 120 * k, YEL) + circ(cx, cy, 52 * k, RED)

# ---------- Earth ----------
U = 'sci.planet-earth.structure-of-earth.L5'
put(U, 'term.7', title('P waves cross the liquid outer core') + earth_layers(400, 330, .88)
    + wl([(400 + 14 * math.sin(i / 7), 135 + i) for i in range(0, 395, 3)], BLUE, 6)
    + arrow(400, 520, 400, 548).replace('class="o"', 'class="o" style="stroke:#4aa3df"') + dot(400, 135, 9, RED) + T(450, 128, 'quake', 's', 'start')
    + T(120, 290, 'liquid', 't') + T(120, 322, 'outer core', 's') + thin(180, 320, 280, 330, INK, 3)
    + T(680, 370, 'solid', 't') + T(680, 402, 'inner core', 's') + thin(610, 380, 440, 345, INK, 3) + T(680, 200, 'P waves', 't', 'middle') + thin(630, 205, 420, 220, BLUE, 3))
put(U, 'term.4', title('Inge Lehmann, 1936: a solid inner core') + earth_layers(400, 335, .86)
    + wl([(300, 160), (345, 250), (385, 320)], BLUE, 5) + wl([(385, 320), (410, 345), (425, 395)], BLUE, 3) + wl([(425, 395), (440, 470), (470, 540)], BLUE, 2)
    + dot(300, 158, 9, RED) + T(300, 140, 'quake', 's') + T(620, 240, 'faint P waves', 't') + thin(610, 250, 450, 410, INK, 3)
    + T(140, 360, 'inner', 't') + T(140, 392, 'core', 't') + thin(180, 375, 365, 340, INK, 3))
def blob(f, extra=''):
    return f'<path class="o" d="M200,200 Q260,120 360,140 Q440,100 520,150 Q620,170 600,260 Q640,330 560,380 Q540,460 450,470 Q400,540 340,470 Q250,480 230,400 Q150,340 200,260Z" fill="{f}" {extra}/>'
OCEAN = '<rect width="800" height="600" fill="#9fd3ee"/>'
put(U, 'term.28', OCEAN + title('Pangaea: one big land') + blob('#7ab648') + T(400, 310, 'Pangaea', 't') + T(400, 560, 'one ocean all round it', 's'))
put(U, 'term.27', OCEAN + title('Gondwana: the southern half') + '<clipPath id="k"><rect x="0" y="300" width="800" height="300"/></clipPath><clipPath id="k2"><rect x="0" y="0" width="800" height="300"/></clipPath>'
    + '<g clip-path="url(#k2)">' + blob('#d9e8c4') + '</g><g clip-path="url(#k)">' + blob('#e8893b') + '</g><line x1="150" y1="300" x2="650" y2="300" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>'
    + T(400, 240, 'north part', 's') + T(400, 400, 'Gondwana', 't') + T(400, 560, 'India was here, in the south', 's'))
# ---------- Volcanoes ----------
U = 'sci.planet-earth.volcanoes-and-earthquakes.L5'
def house(x, y, w, h, rot=0, f='#f6c744'):
    return g(rect(-w / 2, -h, w, h, f, 3) + poly([(-w / 2 - 8, -h), (0, -h - 34), (w / 2 + 8, -h)], RED) + rect(-9, -32, 18, 32, '#8a5a2b', 2), x, y, 1, rot)
put(U, 'term.11', title('Soft clay shakes much harder than rock') + '<rect x="0" y="330" width="800" height="270" fill="#9a9aa4" class="o"/>'
    + '<path class="o" d="M230,330 Q290,470 400,480 Q510,470 570,330Z" fill="#d9b27a"/>' + house(110, 330, 60, 60) + house(680, 330, 60, 60) + house(400, 395, 70, 70, 6)
    + wl(sine(40, 450, 160, 5, 40), INK, 4) + wl(sine(300, 420, 200, 22, 40), RED, 5) + wl(sine(600, 450, 150, 5, 40), INK, 4)
    + T(130, 520, 'rock', 't') + T(130, 550, 'small shaking', 's') + T(400, 540, 'soft clay: big shaking', 't') + T(400, 120, 'Mexico City, 1985', 's'))
put(U, 'story.3', '<rect width="800" height="600" fill="#bfe3f5"/>' + '<rect class="o" x="-10" y="430" width="820" height="180" fill="#e9cf9a"/>'
    + g(poly([(-60, 0), (-45, -230), (45, -230), (60, 0)], '#d9b27a') + poly([(-55, -230), (-45, -260), (-25, -230), (-10, -262), (10, -230), (28, -262), (45, -230)], '#d9b27a')
        + rect(-14, -170, 28, 44, '#bfe3f5', 3), 330, 520, 1, -10)
    + '<path class="o" d="M470,560 Q540,380 800,380 L800,600 L470,600Z" fill="#4aa3df"/>' + wl(sine(480, 470, 300, 8, 60), '#fff', 5) + T(640, 580, 'wave', 't', 'middle') + T(250, 120, 'the sand under it gives way', 's', 'start'))
# ---------- Plants ----------
U = 'sci.plants.inside-plants.L5'
def cells(cx, cy, r, f='#fff3b8'):
    b = ''
    for k in range(7):
        a = k * 51 * math.pi / 180; b += circ(round(cx + math.cos(a) * r * .55), round(cy + math.sin(a) * r * .55), round(r * .3), f)
    return b + circ(cx, cy, round(r * .3), f)
put(U, 'term.16', title('Two growing tips of tiny cells')
    + rect(130, 250, 70, 270, GREEN, 6) + path('M120,260 Q165,120 210,260Z', '#8fcf6a') + circ(165, 215, 62, '#ffe98a').replace('class="o"', 'class="o" opacity=".6"') + cells(165, 215, 50) + T(165, 130, 'shoot tip', 't')
    + path('M600,140 L670,140 L650,430 Q635,480 620,430Z', '#f3e3c3') + path('M590,430 Q635,520 680,430 Q635,455 590,430Z', '#c9b17a') + circ(635, 450, 52, '#ffe98a').replace('class="o"', 'class="o" opacity=".6"') + cells(635, 450, 40) + T(635, 100, 'root tip', 't')
    + T(400, 330, 'tiny cells', 's') + T(400, 360, 'keep dividing here', 's') + thin(330, 320, 235, 235, INK, 3) + thin(470, 320, 570, 430, INK, 3))
put(U, 'story.5', '<rect width="800" height="600" fill="#cfe8f2"/><rect class="o" x="120" y="-10" width="560" height="640" fill="#8a5a2b"/>'
    + ''.join(thin(x, 0, x + dx, 600, '#5e3b18', 5) for x, dx in ((200, 14), (290, -10), (400, 12), (510, -8), (600, 10)))
    + '<path class="o" d="M120,230 Q400,170 680,230 L680,300 Q400,330 120,300Z" fill="#b57d44" opacity=".0"/>'
    + path('M120,250 Q250,240 400,262 Q560,250 680,235 L680,335 Q560,330 400,340 Q250,350 120,330Z', '#a06a35')
    + f'<rect x="120" y="278" width="560" height="22" fill="#8f8f98" stroke="{INK}" stroke-width="4"/>' + ''.join(thin(130 + k * 70, 285, 150 + k * 70, 293, '#5d5d66', 3) for k in range(8))
    + rect(300, 430, 40, 170, '#d9b27a', 2) + T(130, 130, 'wire sunk deep into the bark', 't', 'start') + T(400, 560, 'one smooth strip of bark', 's', 'start').replace('x="400"', 'x="360"') + thin(355, 540, 322, 500, INK, 3))
U = 'sci.seeds-and-life-cycles.plant-life-cycle.L5'
put(U, 'term.1', title('A moong seed begins to sprout') + g(el(0, 0, 150, 105, '#7ab648') + path('M-150,0 Q-60,-70 20,-40 Q-30,0 20,40 Q-60,70 -150,0Z', '#e3f0b8') + path('M-20,-20 Q-100,20 -140,-6', 'none', 4), 400, 280, 1, -12)
    + path('M255,290 Q215,350 170,420 Q150,450 175,455 Q215,430 250,350', '#fff', 4) + T(190, 500, 'first root', 's') + T(600, 190, 'coat splits open', 's') + thin(560, 200, 480, 240, INK, 3))
U = 'sci.seeds-and-life-cycles.pollination.L5'
put(U, 'term.5', title('A grass flower in the wind') + rect(300, 330, 14, 270, GREEN, 4) + path('M310,340 Q320,260 380,230', 'none', 5, GREEN)
    + path('M330,215 Q380,160 430,215 Q380,260 330,215Z', '#bfe08a') + ''.join(thin(x, 230, x + dx, 330, INK, 3) + el(x + dx, 345, 10, 34, YEL, 0) for x, dx in ((350, -40), (380, 0), (410, 40)))
    + path('M360,215 L380,150 L400,215Z', '#f4a6b8') + T(500, 400, 'anthers dangle', 't', 'start') + T(500, 432, 'on thread-like stalks', 's', 'start') + thin(490, 395, 445, 360, INK, 3) + T(560, 150, 'feathery tip', 's') + thin(480, 160, 420, 175, INK, 3)
    + ''.join(wl([(560 + i, y + 6 * math.sin(i / 14)) for i in range(0, 200, 8)], '#9fd3ee', 4) for y in (500, 540)) + T(660, 580, 'wind', 's'))
put(U, 'term.21', title('Inside a split chana seed') + path('M250,160 Q150,300 250,450 Q330,450 360,300 Q330,160 250,160Z', '#d9a65a') + path('M550,160 Q650,300 550,450 Q470,450 440,300 Q470,160 550,160Z', '#d9a65a')
    + path('M382,420 Q410,360 410,300', 'none', 6, '#fff') + path('M410,300 Q400,240 430,215', 'none', 6, '#9fd36b') + T(400, 120, 'seed leaves', 's') + thin(270, 135, 285, 190, INK, 3) + thin(530, 135, 520, 190, INK, 3)
    + T(250, 540, 'tiny root', 's') + thin(300, 520, 390, 440, INK, 3) + T(560, 540, 'tiny shoot', 's') + thin(520, 520, 440, 230, INK, 3))
U = 'sci.seeds-and-life-cycles.seed-dispersal.L5'
put(U, 'term.13', title('Balsam pod bursts open') + path('M330,320 Q300,220 380,180 Q440,200 450,300 Q440,330 380,340Z', '#7ab648')
    + path('M380,180 Q330,120 250,150 Q300,190 340,230', 'none', 8, '#5a9a3a') + path('M450,300 Q520,300 560,260 Q580,230 550,215 Q520,235 500,260', 'none', 8, '#5a9a3a') + path('M380,340 Q420,420 500,420 Q540,400 520,380 Q480,390 450,370', 'none', 8, '#5a9a3a')
    + ''.join(el(x, y, 11, 8, '#5b3a1a', 0) for x, y in ((190, 100), (150, 190), (230, 300), (620, 140), (690, 250), (650, 380), (560, 520), (330, 500), (260, 420))) + T(120, 540, 'coils spring tight', 't', 'start') + T(120, 570, 'seeds fly out', 's', 'start')
    + ''.join(arrow(x1, y1, x2, y2) for x1, y1, x2, y2 in ((330, 240, 260, 160), (470, 260, 600, 170), (400, 330, 300, 470))))
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L5'
put(U, 'story.4', title('A damp cloth roll by the fire') + rect(0, 520, 800, 80, '#c9b17a', 0)
    + ''.join(path(f'M{x},520 Q{x-24},460 {x},400 Q{x+10},440 {x+26},400 Q{x+40},470 {x+24},520Z', ORG) for x in (600,)) + path('M580,520 Q600,430 620,520Z', YEL) + rect(540, 505, 140, 22, '#6b6b78', 4)
    + path('M290,330 L310,520 L430,520 L450,330Z', '#d7dbe6') + rect(300, 330, 140, 190, 'none', 0).replace('fill="none"', 'fill="none" opacity="0"') + rect(330, 270, 80, 160, '#f7f2e8', 36) + ''.join(thin(335, y, 405, y, '#b0a690', 3) for y in (300, 330, 360, 390))
    + T(370, 190, 'cloth rolled with seeds', 's') + T(370, 220, 'in a steel tumbler', 's') + T(620, 380, 'warm corner', 's') + thin(620, 392, 620, 420, INK, 3))
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L5'
# ---------- Sky ----------
U = 'sci.sky.exploring-space.L5'
def pan(x, y, w=140): return path(f'M{x-w/2},{y} Q{x},{y+44} {x+w/2},{y}Z', '#d7dbe6')
put(U, 'term.9', title('A big mass pulls harder') + thin(400, 200, 400, 500, INK, 6) + path('M320,540 L480,540 L400,490Z', '#8f8f98')
    + thin(180, 180, 620, 230, INK, 7) + circ(400, 205, 12, RED)
    + thin(180, 180, 150, 270, INK, 3) + thin(180, 180, 210, 270, INK, 3) + thin(620, 230, 590, 320, INK, 3) + thin(620, 230, 650, 320, INK, 3)
    + pan(180, 270, 120) + pan(620, 320, 120) + circ(180, 242, 26, '#4aa3df') + circ(620, 262, 56, '#e8893b')
    + T(180, 340, 'small ball', 's') + T(620, 410, 'huge ball', 's') + T(180, 370, 'light', 's'))
put(U, 'term.13', night() + '' + sun(110, 300, 50)
    + circ(480, 300, 110, '#4aa3df') + path('M420,230 Q470,200 520,240 Q540,290 500,300 Q450,280 420,230Z', '#7ab648') + path('M440,340 Q480,330 520,360 Q490,400 450,380Z', '#7ab648')
    + '<ellipse cx="480" cy="300" rx="38" ry="180" fill="none" stroke="#f6c744" stroke-width="5" stroke-dasharray="10 8" transform="rotate(-18 480 300)"/>'
    + satellite(540, 126, .5, -18) + thin(480, 170, 480, 100, '#fff6e0', 2)
    + tx(110, 390, 'Sun') + tx(480, 560, 'orbit passes over both poles') + tx(480, 70, 'north pole') + arrow(200, 300, 330, 300).replace('class="o"', 'class="o" style="stroke:#f6c744"'))
put(U, 'term.39', night() + '<path class="o" d="M130,540 L200,400 L260,420 L210,540Z" fill="#c9ced8"/>' + g(path('M-90,0 Q0,70 90,0Q0,-30 -90,0Z', '#e8ecf4') + thin(0, 10, 0, 90, '#c9ced8', 10) + thin(0, -8, 0, -26, INK, 4) + circ(0, -30, 7, RED), 230, 420, 1, 50)
    + satellite(630, 150, .45, 15) + ''.join(f'<path d="M{330+k*60},{360-k*45} q30,-60 60,-45" fill="none" stroke="#9fd3ee" stroke-width="4" opacity="{1-k*.2}"/>' for k in range(3))
    + tx(630, 220, 'tiny spacecraft') + tx(230, 580, 'huge dish'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
