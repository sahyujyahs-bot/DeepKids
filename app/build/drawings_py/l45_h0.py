"""Code-drawn diagrams for Science L4/L5 units (air, engines and fridges, science and right/wrong, flower parts).
python3 app/build/drawings_py/l45_h0.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def ctext(x, y, s, c='s', anchor='middle'): return text(x, y, s, c, anchor)
def jar(x, y, w, h, f='#e6f4fb'): return rect(x, y, w, h, f, 14)
def scatter(x0, y0, x1, y1, n, cols, r=7, seed=1):
    rnd = random.Random(seed); b = ''
    for i in range(n):
        b += f'<circle cx="{rnd.uniform(x0, x1):.0f}" cy="{rnd.uniform(y0, y1):.0f}" r="{r}" fill="{cols[i % len(cols)]}" stroke="{INK}" stroke-width="1.5"/>'
    return b
def sky(f='#cfe9f7'): return f'<rect x="0" y="0" width="800" height="600" fill="{f}"/>'
def ground(y, f='#8bbf5a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def cloud(x, y, s=1, f='#ffffff'): return g(circ(-30, 6, 24, f) + circ(0, -8, 32, f) + circ(32, 6, 25, f) + rect(-30, 6, 62, 24, f, 0).replace('class="o"', 'class="o" stroke="none"') , x, y, s)
def mol(x, y, r, f, lab=''): return circ(x, y, r, f) + (text(x, y + 7, lab, 's') if lab else '')
def thermo(x, y, h, frac, col='#e23b3b'):
    top = y + h * (1 - frac)
    return (rect(x - 9, y, 18, h, '#fff', 9) + f'<rect x="{x-5}" y="{top}" width="10" height="{y+h-top}" fill="{col}"/>' + circ(x, y + h + 14, 18, col))
def flame(x, y, s=1): return g(path('M0,0 C-26,-20 -18,-44 -4,-70 C0,-50 22,-40 24,-18 C26,-6 14,0 0,0Z', '#ff8a1f') + path('M0,0 C-12,-8 -8,-24 0,-34 C8,-22 14,-10 0,0Z', '#ffd84a'), x, y, s)
def box_arrow(x1, y1, x2, y2, col='#e23b3b'):
    return ('<defs><marker id="b" markerWidth="4" markerHeight="4" refX="2.5" refY="2" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L4,2 L0,4z" fill="context-stroke"/></marker></defs>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="7" stroke-linecap="round" marker-end="url(#b)"/>')

# ============ AIR L5 ============
A = 'sci.air.air-around-us.L5'
put(A, 'term.0', jar(0, 0, 0, 0, 'none').replace('class="o"', '') and (el(400, 270, 150, 175, '#f6a6b8') + path('M385,442 L415,442 L405,468 L395,468Z', '#e07a92') + path('M400,468 Q430,520 395,560', 'none')
    + scatter(310, 190, 490, 350, 14, ['#3a8fd6', '#f2a516', '#e23b3b'], 9) + ctext(400, 590, 'Gas particles flying inside a balloon')))
put(A, 'term.1', circ(400, 290, 200, '#d8effa') + scatter(250, 160, 550, 420, 70, ['#3a8fd6', '#e23b3b'], 12, 3) + ctext(400, 560, 'A water drop, zoomed in: many tiny particles'))
put(A, 'term.3', circ(330, 270, 85, '#e23b3b') + circ(470, 270, 85, '#e23b3b') + text(330, 282, 'O', 't') + text(470, 282, 'O', 't') + text(400, 440, 'Oxygen: two atoms joined', 't') + text(400, 480, 'written O2', 's'))
put(A, 'term.4', rect(40, 250, 300, 170, '#f0d9a6', 30) + ''.join(circ(90 + i * 36, 290 + (i % 2) * 14, 11, '#fff') for i in range(7)) + ''.join(circ(100 + i * 40, 355, 10, '#e0a030') for i in range(6)) + ctext(190, 470, 'Rice, dal, salt: a mixture')
    + jar(440, 170, 310, 270) + scatter(460, 190, 730, 420, 36, ['#3a8fd6', '#e23b3b', '#f2c516'], 10, 2) + ctext(595, 475, 'Air: gases mixed, not joined') + ctext(400, 100, 'A mixture', 't'))
put(A, 'term.5', circ(400, 280, 70, '#e23b3b') + circ(300, 370, 40, '#fff') + circ(500, 370, 40, '#fff') + thin(360, 330, 330, 345) + thin(440, 330, 470, 345) + ctext(400, 290, 'O') + ctext(300, 378, 'H') + ctext(500, 378, 'H') + ctext(400, 500, 'Water: 1 oxygen + 2 hydrogen', 't'))
grid = lambda x0, y0, n, special, cols: ''.join(circ(x0 + (i % 10) * 28, y0 + (i // 10) * 28, 11, cols[1] if i in special else cols[0]) for i in range(n))
put(A, 'term.6', jar(200, 70, 400, 420) + grid(250, 120, 100, set(range(78)), ('#f6e7b0', '#3a8fd6')).replace('r="11"', 'r="11"') + ctext(400, 540, '78 of every 100 particles are nitrogen (blue)', 't'))
put(A, 'term.8', jar(200, 70, 400, 420) + grid(250, 120, 100, {99}, ('#f6e7b0', '#9b4fd0')) + line([(560, 400), (620, 480)], 3) + ctext(630, 520, 'argon: about 1', 's') + ctext(400, 570, 'Argon is a rare gas in air', 't').replace('400,570', '300,570'))
def gasjar(x, name, col):
    return jar(x - 80, 190, 160, 250) + scatter(x - 65, 210, x + 65, 420, 10, [col], 10, hash(name) % 50) + rect(x - 90, 170, 180, 28, '#c9d6de', 6) + ctext(x, 490, name, 't')
put(A, 'term.9', gasjar(160, 'helium', '#f28c28') + gasjar(400, 'argon', '#9b4fd0') + gasjar(640, 'neon', '#e23b3b') + ctext(400, 90, 'Three noble gases', 't') + ctext(400, 570, 'They hardly join with anything', 's'))
put(A, 'term.10', sky() + el(400, 230, 120, 150, '#e23b3b') + path('M400,380 Q380,440 410,490 Q430,540 395,580', 'none') + ground(560) + ctext(400, 60, 'Helium is lighter than air', 't'))
put(A, 'term.11', sky('#e9f7e3') + el(400, 320, 190, 110, '#5fae4a', -20) + thin(220, 400, 580, 240, INK, 3) + arrow(100, 150, 270, 260) + ctext(130, 120, 'carbon dioxide in', 's') + arrow(560, 250, 700, 140) + ctext(660, 120, 'oxygen out', 's') + ctext(400, 560, 'A leaf takes in a gas from the air', 't'))
put(A, 'term.12', rect(270, 180, 260, 300, '#c9d6de', 20) + ''.join(el(290 + (i * 53) % 220, 220 + (i * 71) % 240, 6, 9, '#6bb6e8') for i in range(14)) + ctext(400, 540, 'Cold steel tumbler: drops outside', 't'))
put(A, 'term.13', rect(0, 0, 800, 600, '#3d3a4f', 0) + poly([(60, 30), (160, 20), (700, 560), (480, 580)], '#fff1b0') + scatter(280, 180, 600, 500, 25, ['#ffffff'], 4, 5) + ctext(560, 120, 'Dust floats in the sunbeam', 't').replace('class="t"', 'class="t"'))
put(A, 'term.14', ground(260, '#a9794a') + line([(400, 250), (400, 330), (330, 440), (300, 520)], 7) + line([(400, 330), (470, 430), (520, 510)], 7) + line([(400, 250), (400, 150)], 7) + leaf(360, 150, 50, 22, -30) + leaf(440, 140, 50, 22, 30)
    + ''.join(circ(x, y, 14, '#f6e7b0') for x, y in ((345, 410), (310, 470), (490, 420), (505, 480), (430, 395))) + ctext(400, 580, 'Root lumps (nodules) hold bacteria that take in nitrogen', 's'))
put(A, 'term.16', rect(120, 90, 560, 410, '#7a8c99', 8) + ''.join(thin(x, 100, x, 490, INK, 8) for x in (180, 270, 360, 450, 540, 630)) + ''.join(el(x, y, 28, 20, '#b5562a') for x, y in ((190, 180), (360, 300), (540, 420), (270, 440), (620, 200))) + ctext(400, 560, 'Iron gate with rust patches', 't'))
put(A, 'term.17', circ(400, 290, 200, '#3b3b45') + circ(400, 290, 120, '#fff6e0') + ''.join(box_arrow(400 + math.cos(a) * 125, 290 + math.sin(a) * 125, 400 + math.cos(a) * 185, 290 + math.sin(a) * 185, '#3a8fd6') for a in [k * math.pi / 4 for k in range(8)]) + ctext(400, 295, 'air', 't') + ctext(400, 560, 'Air pushes outward on the tyre walls', 't'))
put(A, 'term.18', rect(480, 200, 200, 200, '#f0c9a0', 40) + ''.join(box_arrow(x, y, x2, y2, '#3a8fd6') for x, y, x2, y2 in ((400, 160, 470, 210), (330, 300, 470, 300), (400, 440, 470, 390), (580, 120, 580, 190), (730, 300, 690, 300))) + scatter(80, 120, 360, 480, 18, ['#3a8fd6'], 8, 4) + ctext(400, 560, 'Air particles hit the hand from every side', 's'))
put(A, 'term.20', circ(400, 290, 190, '#f4f1e8') + circ(400, 290, 150, '#fff') + ''.join(thin(400 + math.cos(a) * 130, 290 + math.sin(a) * 130, 400 + math.cos(a) * 150, 290 + math.sin(a) * 150) for a in [k * math.pi / 6 for k in range(12)]) + thin(400, 290, 470, 220, '#e23b3b', 7) + circ(400, 290, 12, INK) + ctext(400, 390, 'hPa', 's') + ctext(400, 560, 'A barometer shows air pressure', 't'))
put(A, 'term.21', circ(400, 300, 190, '#9fd0ea') + circ(400, 300, 160, '#3a8fd6') + circ(400, 300, 140, '#5fae4a') + path('M300,230 Q360,200 420,250 Q470,300 400,340 Q330,330 300,230Z', '#e8d9a0') + ctext(400, 565, 'Thin blue ring: the air round the Earth', 't').replace('565', '580'))
put(A, 'term.22', rect(0, 0, 800, 600, '#fff6e0', 0) + el(400, 190, 24, 60, '#c9d6de', 20) + circ(380, 250, 22, '#c9d6de') + box_arrow(400, 280, 400, 480) + ctext(400, 560, 'Gravity pulls the spoon down', 't'))
put(A, 'term.23', rect(220, 330, 360, 60, '#555', 10) + el(400, 330, 130, 20, '#fff6e0') + rect(280, 190, 240, 150, '#c9d6de', 20) + ''.join(circ(330 + 35 * i, 240 + (i % 2) * 30, 14 + i % 2 * 6, '#fff') for i in range(5)) + ''.join(flame(300 + 50 * i, 395, .55) for i in range(5)) + ctext(400, 100, 'Water boiling at 100 C', 't').replace('100 C', '100 degrees C') + ctext(400, 540, 'Bubbles of water vapour', 's'))
put(A, 'term.24', rect(240, 200, 320, 200, '#c9d6de', 30) + rect(340, 150, 120, 60, '#8a96a0', 8) + rect(385, 110, 30, 50, '#555', 4) + ''.join(el(400 + dx, 90 - k * 28, 22 + k * 8, 18 + k * 4, '#fff') for k, dx in enumerate((0, 20, -10))) + rect(190, 260, 50, 24, '#555', 8) + ctext(400, 500, 'Steam escapes through the valve', 't'))
put(A, 'term.27', sky('#2a2250') + rect(0, 380, 800, 220, '#2a2250', 0) + rect(0, 300, 800, 90, '#b58cf0', 0) + ctext(400, 355, 'Ozone layer', 't').replace('class="t"', 'class="t"') + ctext(400, 150, 'the thin purple band that blocks harmful sunlight', 's') + ground(520, '#5b6a8a'))
put(A, 'term.28', sky('#dff1fa') + sun(120, 110, 50) + thin(170, 150, 360, 270, '#f2a516', 8) + dashed([(360, 270), (440, 320), (520, 370), (600, 420)], '#9b4fd0', 6) + ctext(560, 330, 'invisible part', 's') + ground(500) + ctext(400, 575, 'Some sunlight we cannot see', 't'))
put(A, 'term.29', sky('#1a1a3a') + dashed([(150, 40), (300, 190), (420, 310), (540, 430)], '#ff9a2a', 8) + circ(150, 40, 20, '#ffd84a') + rect(0, 200, 800, 160, '#3a3a6a', 0) + ctext(400, 290, 'A dark layer of the air', 't') + ctext(400, 560, 'A meteor burns as it falls', 's'))
put(A, 'term.30', sky('#141a40') + ''.join(circ(x, y, 3, '#fff') for x, y in ((80, 80), (200, 150), (320, 60), (500, 100), (620, 180), (720, 70), (150, 300), (650, 330), (400, 220), (90, 420), (730, 450))) + thin(560, 120, 280, 280, '#fff1b0', 10) + circ(570, 115, 14, '#fff') + thin(520, 130, 300, 260, '#fff', 3) + ground(520, '#222') + ctext(400, 575, 'A shooting star', 't'))
put(A, 'term.31', sky('#12163a') + rect(300, 260, 200, 40, '#c9d6de', 8) + rect(190, 230, 100, 100, '#4a78d0', 4) + rect(510, 230, 100, 100, '#4a78d0', 4) + circ(400, 280, 28, '#fff') + ctext(400, 440, 'Space station in the thin, dark layer', 't') + ''.join(circ(x, y, 3, '#fff') for x, y in ((80, 80), (200, 150), (620, 90), (720, 70), (150, 420), (650, 400))))
put(A, 'term.32', sky('#dff1fa') + rect(0, 190, 800, 60, '#d9c8ff', 0) + ctext(400, 232, 'high layer', 's') + rect(80, 480, 60, 80, '#8a96a0', 4) + thin(110, 480, 110, 440) + dashed([(120, 440), (300, 250)], '#e23b3b', 5) + dashed([(300, 250), (560, 450)], '#e23b3b', 5) + ground(550) + ctext(400, 100, 'A radio wave bounces off a high layer', 't').replace('400,100', '400,110'))
put(A, 'term.33', sky('#101a30') + path('M0,350 Q200,160 400,260 Q600,100 800,320 L800,330 Q600,200 400,330 Q200,240 0,430Z', '#5fe0a0') + path('M0,380 Q220,250 400,320 Q600,200 800,360 L800,380 Q600,260 400,370 Q220,310 0,450Z', '#b78cf0') + path('M0,520 Q150,400 300,470 Q500,380 800,500 L800,620 L0,620Z', '#f4f8ff') + ctext(400, 575, 'Aurora over a snowy hill', 't').replace('class="t"', 'class="t"'))
put(A, 'term.34', sky('#0f1030') + scatter(40, 60, 200, 540, 18, ['#c9d6de'], 10, 7) + scatter(220, 60, 440, 540, 8, ['#c9d6de'], 8, 8) + scatter(460, 60, 640, 540, 3, ['#c9d6de'], 6, 9) + ctext(400, 580, 'Air thins out into space', 't'))
put(A, 'term.35', sky('#6fb1ea') + rect(0, 0, 800, 150, '#1a1a3a', 0) + rect(0, 150, 800, 450, '#6fb1ea', 0) + dashed([(0, 150), (800, 150)], '#fff', 5) + ctext(400, 135, '100 km', 's') + g(rect(-18, -70, 36, 110, '#e8e8e8', 14) + poly([(-18, -30), (-40, 36), (-18, 20)], '#e23b3b') + poly([(18, -30), (40, 36), (18, 20)], '#e23b3b') + poly([(-16, -70), (0, -105), (16, -70)], '#e23b3b'), 400, 90, 1, 0) + ground(540, '#5fae4a'))
put(A, 'term.36', rect(300, 340, 200, 160, '#e8b86a', 30) + rect(480, 380, 40, 60, '#e8b86a', 20) + el(400, 345, 90, 16, '#b5562a') + thermo(400, 150, 190, .55) + ctext(400, 570, 'A thermometer measures heat in the tea', 's'))
put(A, 'term.37', rect(120, 330, 160, 40, '#555', 10) + rect(90, 360, 220, 30, '#555', 10) + ctext(200, 300, 'hot pan', 's') + rect(520, 350, 160, 20, '#c9d6de', 8) + ctext(600, 330, 'cold plate', 's') + box_arrow(300, 350, 510, 350) + ctext(400, 400, 'heat moves from hot to cold', 's') + sky('none').replace('fill="none"', 'fill="none"'))
put(A, 'term.40', circ(400, 300, 50, '#e23b3b') + path('M400,300 m-160,0 a160,160 0 1,0 320,0 a160,160 0 1,0 -320,0', 'none') + circ(560, 300, 14, '#3a8fd6') + ctext(400, 560, 'An atom: a core with a tiny electron round it', 's') + ctext(400, 90, 'Not to scale', 's'))
put(A, 'term.41', circ(300, 300, 130, '#3a8fd6') + path('M300,300 m-60,-40 a110,110 0 0,1 120,70', 'none') + path('M170,300 A130,130 0 0,1 300,170', 'none') + path('M440,160 Q600,200 600,320 Q600,430 440,470', 'none') + circ(600, 320, 22, '#c9d6de') + ctext(300, 310, 'Earth', 't') + ctext(600, 380, 'orbit', 's') + ctext(400, 560, 'A satellite falls round and round the Earth', 's'))
put(A, 'term.42', sky('#12163a') + circ(400, 300, 190, '#ffe9a0') + circ(400, 300, 130, '#ffd84a') + circ(400, 300, 120, '#1a1a1a') + ctext(400, 580, 'The Moon covers the Sun: a bright ring shows', 's'))

# ============ ENERGY: engines and fridges L4 ============
E = 'sci.energy.engines-and-fridges.L4'
def wavy(x, y, h, n=3, col='#e23b3b'):
    return ''.join(f'<path d="M{x+i*26},{y} q-12,{-h/4} 0,{-h/2} q12,{-h/4} 0,{-h/2}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>' for i in range(n))
def cyl(x, y, w, h, pist, f='#dfe8ee', rod=True):
    """cylinder with open top at (x,y); piston top at y+pist"""
    b = f'<path class="o" d="M{x},{y} L{x},{y+h} L{x+w},{y+h} L{x+w},{y}" fill="{f}"/>'
    b += rect(x + 4, y + pist, w - 8, 26, '#8a96a0', 4)
    if rod: b += rect(x + w / 2 - 8, y + pist - 120, 16, 124, '#8a96a0', 3)
    return b
def tumbler(x, y, w, h, f='#c9d6de', liquid='#b5651d', lv=.7):
    return f'<polygon class="o" points="{x},{y} {x+w},{y} {x+w-20},{y+h} {x+20},{y+h}" fill="#fff"/>' + f'<polygon points="{x+4},{y+h*(1-lv)} {x+w-4},{y+h*(1-lv)} {x+w-22},{y+h-3} {x+22},{y+h-3}" fill="{liquid}"/>'
put(E, 'term.0', tumbler(200, 260, 200, 250) + wavy(260, 240, 90, 3) + el(540, 330, 14, 80, '#c9d6de', 40) + circ(480, 262, 28, '#c9d6de') + ctext(400, 570, 'Heat from hot tea goes into the cold spoon', 's'))
put(E, 'term.1', thermo(520, 150, 270, .35, '#3a8fd6') + tumbler(210, 250, 200, 250, liquid='#6bb6e8', lv=.8) + ctext(400, 570, 'A thermometer shows how hot or cold', 's'))
put(E, 'term.3', circ(400, 290, 200, '#fff') + scatter(260, 170, 540, 410, 14, ['#e23b3b', '#3a8fd6'], 11, 11) + ctext(400, 560, 'Fast particles of air inside a football', 's'))
put(E, 'term.4', path('M400,100 C350,200 250,260 250,360 C250,450 320,500 400,500 C480,500 550,450 550,360 C550,260 450,200 400,100Z', '#cfe9f7') + scatter(310, 300, 490, 460, 16, ['#3a8fd6', '#e23b3b'], 10, 12) + ctext(400, 565, 'Inside a drop: tiny moving particles', 's'))
put(E, 'term.5', rect(120, 120, 560, 360, '#e6f4fb', 20) + scatter(260, 160, 560, 440, 9, ['#3a8fd6'], 11, 13) + ''.join(box_arrow(560 + i * 0, 200 + i * 90, 665, 200 + i * 90, '#e23b3b') for i in range(3)) + ''.join(circ(640, 200 + i * 90 - 0, 11, '#3a8fd6') for i in range(0)) + ctext(400, 560, 'Particles hit the wall of the container', 's'))
put(E, 'term.6', rect(120, 220, 560, 160, '#dfe8ee', 10) + rect(330, 230, 50, 140, '#8a96a0', 4) + rect(380, 285, 230, 30, '#8a96a0', 4) + ctext(400, 460, 'A plug (piston) slides inside a tube', 't').replace('400,460', '400,470') + box_arrow(500, 180, 620, 180, '#3a8fd6'))
put(E, 'term.9', rect(230, 300, 340, 180, '#c9d6de', 30) + rect(210, 270, 380, 50, '#a9b5bf', 14) + rect(380, 235, 40, 40, '#555', 6) + ''.join(el(400 + dx, y, r, r * .75, '#fff') for dx, y, r in ((0, 190, 26), (30, 140, 34), (-10, 85, 40))) + rect(170, 330, 50, 22, '#555', 8) + ctext(400, 540, 'Pressure cooker: lid with a puff of steam', 's'))
put(E, 'term.12', cyl(280, 150, 240, 320, 20, rod=True) + flame(400, 420, 1.1) + ''.join(thin(x, 300, x + 20, 330, '#f2c516', 5) for x in (350, 430)) + ctext(400, 540, 'Spark and a small flame inside the cylinder', 's'))
put(E, 'term.13', cyl(110, 140, 200, 300, 20, rod=True) + cyl(490, 140, 200, 300, 220, rod=True) + ctext(210, 495, 'top', 't') + ctext(590, 495, 'bottom', 't') + ctext(400, 575, 'The piston moves up and down', 's'))
put(E, 'term.14', circ(270, 320, 16, '#555') + circ(530, 320, 16, '#555') + thin(270, 320, 270, 400) + thin(530, 320, 530, 400) + ''.join(thin(300 + i * 40, 320 + (-1) ** i * 24, 340 + i * 40, 320 - (-1) ** i * 24, '#f2c516', 8) for i in range(5)) + ctext(400, 500, 'A spark jumps across the gap', 't'))
put(E, 'term.15', rect(120, 290, 380, 70, '#a9b5bf', 10) + ''.join(el(520 + i * 40, 320 - i * 25, 40 + i * 12, 30 + i * 8, '#9aa3ab') for i in range(4)) + ctext(400, 500, 'A pipe letting grey gas out', 't'))
put(E, 'term.17', circ(160, 380, 55, '#f6a6b8') + circ(400, 340, 95, '#f6a6b8') + circ(650, 290, 140, '#f6a6b8') + ctext(400, 560, 'A balloon growing bigger as it is filled', 't').replace('t', 't'))
put(E, 'term.19', rect(100, 270, 600, 80, '#e8e8e8', 10) + rect(100, 270, 150, 80, '#3a8fd6', 10) + rect(250, 270, 450, 80, '#e23b3b', 0) + ctext(175, 320, 'movement', 's') + ctext(475, 320, 'waste heat', 't') + ctext(400, 480, 'Only a small part becomes movement', 't'))
put(E, 'term.21', thermo(160, 120, 360, .9) + thin(190, 140, 600, 140, '#e23b3b', 8) + thin(190, 500, 600, 500, '#3a8fd6', 8) + ctext(660, 148, 'hot', 't') + ctext(660, 508, 'cold', 't') + box_arrow(400, 150, 400, 490, '#555'))
put(E, 'term.24', sky() + ground(520, '#e8d9a0') + rect(0, 520, 800, 100, '#3a8fd6', 0) + g(rect(-24, -120, 48, 170, '#f4f4f4', 20) + poly([(-24, -70), (-60, 60), (-24, 20)], '#e23b3b') + poly([(24, -70), (60, 60), (24, 20)], '#e23b3b') + poly([(-22, -115), (0, -170), (22, -115)], '#e23b3b') + flame(0, 120, 1.6).replace('M0,0', 'M0,0'), 400, 280, 1, 0) + ctext(400, 575, 'Rocket rising over a coast', 't').replace('class="t"', 'class="t"'))
put(E, 'term.25', sky('#dff1fa') + rect(0, 400, 800, 200, '#3a8fd6', 0) + path('M470,400 L800,400 L800,360 L560,360 Q500,370 470,400Z', '#e8d9a0') + box_arrow(140, 360, 440, 300, '#3a8fd6') + ctext(200, 440, 'sea', 't') + ctext(660, 450, 'land', 't') + ctext(400, 90, 'Sea breeze: air goes from sea to land', 't'))
put(E, 'term.29', rect(240, 90, 260, 420, '#f4f4f4', 20) + thin(240, 250, 500, 250) + ''.join(wavy(290 + i * 40, 560, 120, 1) for i in range(0)) + ''.join(box_arrow(530 + i * 40, 300 + 80 * i % 160, 620 + i * 40, 300 + 80 * i % 160, '#e23b3b') for i in range(0)) + ''.join(box_arrow(510, 190 + i * 90, 640, 190 + i * 90, '#e23b3b') for i in range(3)) + ctext(370, 330, 'inside', 't') + ctext(600, 150, 'heat leaves', 't').replace('600,150', '600,140') + ctext(400, 570, 'A fridge pushes heat out at the back', 's'))
put(E, 'term.30', rect(280, 100, 240, 400, '#8a96a0', 50) + rect(310, 130, 180, 340, '#fff6e0', 30) + ctext(400, 540, 'Thick walls keep heat from crossing', 's') + ctext(400, 310, 'hot tea', 't'))
put(E, 'term.31', path('M200,160 L600,160 Q660,160 660,220 L660,380 Q660,440 600,440 L200,440 Q140,440 140,380 L140,220 Q140,160 200,160Z', 'none', 22, '#a9b5bf') + path('M200,160 L600,160 Q660,160 660,220 L660,380 Q660,440 600,440 L200,440 Q140,440 140,380 L140,220 Q140,160 200,160Z', 'none', 6, INK).replace('class="o"', 'class="n"') + box_arrow(330, 160, 470, 160, '#3a8fd6') + box_arrow(470, 440, 330, 440, '#3a8fd6') + box_arrow(660, 260, 660, 340, '#3a8fd6') + box_arrow(140, 340, 140, 260, '#3a8fd6') + ctext(400, 300, 'a loop of pipe', 't') + ctext(400, 540, 'The liquid goes round and round', 's'))
put(E, 'term.34', ''.join(wavy(250 + i * 50, 240, 120, 1, '#aaa') for i in range(4)) + arrow(400, 260, 400, 350) + ''.join(el(300 + i * 70, 420 + (i % 2) * 15, 16, 24, '#6bb6e8') for i in range(4)) + ctext(400, 70, 'Steam', 't') + ctext(400, 540, 'turns back into water drops', 't'))
put(E, 'term.37', path('M300,200 C220,260 230,420 330,470 L470,470 C570,420 580,260 500,200Z', '#c0643a') + rect(280, 180, 240, 40, '#a8502a', 10) + ''.join(el(x, y, 7, 11, '#6bb6e8') for x, y in ((290, 300), (270, 360), (320, 420), (510, 310), (540, 380), (480, 440), (260, 300), (560, 330))) + ctext(400, 540, 'Clay pot with drops on the outside', 's') + ctext(400, 120, 'water seeps through and cools it', 's'))
put(E, 'term.38', circ(400, 300, 180, '#9fd0ea') + circ(400, 300, 135, '#5fae4a') + path('M330,250 Q400,210 450,260 Q480,320 420,360 Q350,340 330,250Z', '#e8d9a0') + ctext(400, 575, 'A pale blue shell (air) around the Earth', 's'))
put(E, 'term.42', rect(100, 400, 400, 40, '#a9b5bf', 10) + rect(480, 410, 40, 20, '#555', 6) + ''.join(circ(570 + i * 35, 390 - i * 30 + (i % 2) * 15, 14 + i * 4, '#aaa') for i in range(5)) + ctext(400, 530, 'Dots of smoke and gas above an exhaust pipe', 's'))
put(E, 'term.43', poly([(120, 160), (120, 200), (620, 400), (620, 360)], '#e8b86a').replace('class="o"', 'class="o"') + box_arrow(180, 210, 520, 370, '#e23b3b') + box_arrow(560, 380, 280, 250, '#3a8fd6') + ctext(200, 150, 'hot', 't') + ctext(640, 450, 'cold', 't') + ctext(400, 540, 'Heat runs downhill by itself', 't'))
put(E, 'term.45', thermo(260, 130, 300, .5, '#e23b3b') + thermo(540, 130, 300, .5, '#e23b3b') + ctext(260, 580, '30', 't') + ctext(540, 580, '30', 't') + ctext(400, 90, 'Same reading: same temperature', 't'))
put(E, 'term.46', thin(100, 400, 660, 400, '#8a96a0', 14) + dashed([(400, 400), (400, 160)], '#999') + thin(160, 120, 400, 400, '#f2a516', 7) + thin(400, 400, 640, 120, '#f2a516', 7) + ctext(400, 480, 'A light ray bounces off a mirror', 't') + ctext(200, 180, 'in', 's') + ctext(600, 180, 'out', 's'))
put(E, 'term.47', rect(250, 380, 300, 22, '#c9d6de', 8) + ''.join(wavy(290 + i * 70, 370, 140, 1, '#e23b3b') for i in range(4)) + ctext(400, 500, 'Warm cloth: heat rising off it', 't'))

# ============ PLANTS: flower parts L5 ============
F = 'sci.plants.flower-parts-and-sexes.L5'
GREEN, RED, YEL = '#4f9f3f', '#e23b3b', '#f7d046'
def hibiscus_cut(x, y, anther=YEL, petal='#ee4a4a'):
    """side cut of a hibiscus; (x,y) is the base of the flower, the flower rises about 330 px"""
    b = rect(x - 7, y, 14, 90, '#6bbf4e', 4)
    b += path(f'M{x-8},{y} C{x-70},{y-40} {x-150},{y-150} {x-190},{y-300} C{x-120},{y-290} {x-60},{y-200} {x-8},{y-40}Z', petal)
    b += path(f'M{x+8},{y} C{x+70},{y-40} {x+150},{y-150} {x+190},{y-300} C{x+120},{y-290} {x+60},{y-200} {x+8},{y-40}Z', petal)
    b += el(x, y - 10, 30, 28, '#f2a24a')
    b += rect(x - 9, y - 250, 18, 230, anther, 6)
    for k in range(7): b += circ(x - 20 + (k % 2) * 40, y - 100 - k * 22, 9, anther)
    b += rect(x - 3, y - 320, 6, 80, RED, 2)
    for dx in (-18, -9, 0, 9, 18): b += circ(x + dx, y - 328, 8, RED)
    b += path(f'M{x-40},{y+10} Q{x-30},{y-30} {x-8},{y-20} L{x-8},{y+10}Z', GREEN) + path(f'M{x+40},{y+10} Q{x+30},{y-30} {x+8},{y-20} L{x+8},{y+10}Z', GREEN)
    return b
put(F, 'term.11', hibiscus_cut(400, 480, '#f4e4a0') + ctext(400, 580, 'Cut in half: the carpel (red) in the centre', 's'))
put(F, 'term.18', hibiscus_cut(400, 480) + ctext(600, 330, 'stamens: yellow', 's') + ctext(600, 160, 'carpel: red', 's') + ctext(400, 585, 'One flower with both', 't'))
put(F, 'expl.0', hibiscus_cut(400, 480) + ctext(150, 520, 'sepals', 's') + thin(190, 505, 365, 490, INK, 2) + ctext(130, 330, 'petals', 's') + thin(160, 320, 270, 300, INK, 2) + ctext(670, 400, 'stamen tube', 's') + thin(640, 395, 415, 380, INK, 2) + ctext(650, 130, 'carpel, 5 red pads', 's') + thin(580, 140, 430, 155, INK, 2))
put(F, 'term.0', rect(380, 330, 40, 250, '#6bbf4e', 8) + el(300, 480, 40, 18, '#6bbf4e', -30) + el(500, 440, 40, 18, '#6bbf4e', 30)
    + ''.join(el(400 + math.cos(a) * 85, 220 + math.sin(a) * 85, 80, 52, '#ee4a4a', math.degrees(a)) for a in [k * 2 * math.pi / 5 + .3 for k in range(5)]) + circ(400, 220, 30, '#f7d046') + thin(400, 220, 470, 140, RED, 6) + circ(473, 136, 10, RED)
    + el(570, 450, 22, 34, '#c8403a') + ctext(400, 595, 'Hibiscus flower on its stem, with a bud', 's'))
put(F, 'term.2', f'<ellipse class="o" cx="400" cy="350" rx="150" ry="190" fill="#6b3a7a"/>' + path('M320,190 Q400,140 480,190 L450,225 L400,205 L350,225Z', GREEN) + ''.join(poly([(400 + dx, 200), (400 + dx * 1.6, 255), (400 + dx * .5, 215)], GREEN) for dx in (-60, 60)) + rect(392, 110, 16, 70, GREEN, 4) + ctext(400, 580, 'Brinjal with its green cap of sepals', 's'))
put(F, 'term.15', rect(380, 440, 40, 160, '#6bbf4e', 8) + ''.join(el(400 + math.cos(a) * 75, 290 + math.sin(a) * 75, 70, 40, '#f7b83a', math.degrees(a)) for a in [k * math.pi / 3 - .3 for k in range(6)]) + circ(400, 290, 22, '#f08a1f') + circ(400, 420, 55, '#5ea84a') + ctext(470, 410, 'small green ball:', 's', 'start') + ctext(470, 436, 'the ovary', 's', 'start') + ctext(400, 60, 'Pumpkin: seed-making flower', 't'))
def bhindi():
    n = lambda r, k: (400 + r * math.cos(math.radians(-90 + 72 * k)), 300 + r * math.sin(math.radians(-90 + 72 * k)))
    b = poly([n(190, k) for k in range(5)], '#7bbf4e') + poly([n(165, k) for k in range(5)], '#d9efb0')
    for k in range(5): b += thin(400, 300, *n(165, k), INK, 4)
    for k in range(5):
        a = math.radians(-90 + 72 * k + 36)
        for t in (55, 85, 115):
            for dd in (-11, 11): b += circ(400 + t * math.cos(a) - dd * math.sin(a), 300 + t * math.sin(a) + dd * math.cos(a), 9, '#3d6b2e')
    return b
put(F, 'term.16', bhindi() + ctext(400, 585, 'Bhindi cut across: five chambers, seeds in rows', 's'))
put(F, 'term.19', thin(200, 220, 200, 560, GREEN, 12) + ''.join(el(200 + math.cos(a) * 65, 160 + math.sin(a) * 55, 55, 32, '#f7b83a', math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)]) + rect(190, 120, 20, 70, '#f08a1f', 8) + circ(200, 120, 14, '#f7d046')
    + thin(600, 340, 600, 570, GREEN, 12) + circ(600, 335, 42, '#5ea84a') + ''.join(el(600 + math.cos(a) * 75, 250 + math.sin(a) * 55, 55, 32, '#f7b83a', math.degrees(a)) for a in [k * math.pi / 3 + .5 for k in range(6)]) + circ(600, 250, 18, '#f08a1f') + ctext(200, 60, 'pollen flower', 't') + ctext(600, 60, 'seed-making flower', 't') + ctext(200, 590, 'a column of pollen', 's') + ctext(600, 595, 'small ball below', 's'))
put(F, 'term.20', sky('#e9f7e3') + ground(540) + thin(400, 540, 400, 120, '#5fae4a', 14) + ''.join(leaf(400 + sg * 90, 460 - k * 70, 90, 20, sg * -20, '#5fae4a') for k, sg in ((0, -1), (1, 1), (2, -1))) + ''.join(thin(400, 130, 400 + dx, 50 + abs(dx) // 3, '#c8a23a', 5) for dx in (-40, -20, 0, 20, 40)) + el(480, 330, 24, 70, '#f2d46a', 10) + ''.join(thin(484, 262, 500 + dx, 232, '#c8a23a', 3) for dx in (-10, 0, 10)) + ctext(250, 80, 'tassel (pollen)', 's') + ctext(590, 330, 'cob', 's') + ctext(400, 590, 'Maize: tassel at top, cob lower down', 's'))
def papaya(x, kind):
    b = rect(x - 12, 250, 24, 320, '#b89560', 6) + ''.join(thin(x, 250, x + dx, 190, '#5a9a3a', 6) + el(x + dx * 1.3, 180, 40, 22, '#5fae4a', -20 * (1 if dx > 0 else -1)) for dx in (-80, -40, 0, 40, 80))
    if kind == 'm':
        for dx in (-1, 1):
            b += path(f'M{x},300 Q{x+dx*60},320 {x+dx*70},400', 'none') + ''.join(circ(x + dx * 70 + k * 9 * dx, 405 + k * 4, 8, '#f7e4a0') for k in range(3))
    else:
        for dy in (290, 360): b += el(x + 40, dy + 20, 28, 40, '#e8a83a') + el(x - 40, dy + 50, 28, 40, '#8bbf5a')
    return b
put(F, 'term.21', ground(560) + papaya(200, 'm') + papaya(600, 'f') + ctext(200, 100, 'long pollen-flower stalks', 's') + ctext(600, 100, 'plant with fruit', 's'))
def flat_flower(cx, cy, bee):
    b = ''.join(el(cx + math.cos(a) * 62, cy + math.sin(a) * 62, 36, 56, YEL, math.degrees(a) + 90) for a in [k * 2 * math.pi / 5 - math.pi / 2 for k in range(5)])
    b += circ(cx, cy, 24, '#e8903b' if not bee else '#4a2a7a')
    if bee: b += circ(cx, cy, 52, 'none').replace('fill="none"', 'fill="#6b3d9a" opacity=".55"')
    return b
put(F, 'term.26', flat_flower(200, 290, False) + flat_flower(600, 290, True) + ctext(200, 470, 'As we see it', 't') + ctext(600, 470, 'With the dark centre bees see', 's').replace('As', 'As'))
put(F, 'term.29', rect(240, 90, 320, 60, '#f7a8c8', 20) + circ(310, 100, 18, '#f7d046') + circ(500, 105, 14, '#f7d046') + path('M340,150 C340,230 450,260 400,340 C360,400 420,430 420,470', 'none', 7, '#8bbf5a') + el(420, 520, 70, 55, '#f2a24a') + circ(420, 520, 18, '#fff6e0') + circ(360, 140, 0, '#000') + ctext(620, 130, 'stigma', 's') + ctext(600, 525, 'ovule', 's') + ctext(150, 300, 'pollen tube', 's') + ctext(150, 350, 'growing down', 's') + ctext(400, 590, 'A pollen grain sends a tube to the ovule', 's'))
put(F, 'term.30', el(400, 300, 190, 150, '#f2a24a') + circ(400, 330, 70, '#fff6e0') + circ(400, 330, 24, '#d98a2a') + circ(370, 190, 16, '#3a8fd6') + path('M350,130 Q360,170 385,300', 'none', 7, '#8bbf5a') + ctext(400, 540, 'A male cell meets the egg cell inside the ovule', 's') + ctext(150, 200, 'male cell', 's') + ctext(520, 340, 'egg cell', 's', 'start'))
def veg(kind, x, y):
    if kind == 'tomato': return circ(x, y, 70, '#e23b3b') + path(f'M{x-30},{y-60} L{x},{y-40} L{x+30},{y-60} L{x+12},{y-34} L{x},{y-28} L{x-12},{y-34}Z', GREEN)
    if kind == 'bhindi': return path(f'M{x-120},{y+20} Q{x},{y-50} {x+120},{y-30} Q{x},{y+20} {x-120},{y+20}Z', '#7bbf4e') + rect(x - 135, y - 10, 24, 36, '#4f9f3f', 6)
    return el(x, y, 120, 36, '#6bbf4e', -10) + el(x, y, 60, 14, '#a8d880', -10)
put(F, 'term.34', el(400, 400, 330, 110, '#c9d6de') + el(400, 385, 300, 90, '#e4ecf1') + veg('tomato', 190, 350) + veg('bhindi', 440, 400) + veg('cucumber', 600, 340) + ctext(190, 480, 'tomato', 's') + ctext(450, 500, 'bhindi', 's') + ctext(600, 450, 'cucumber', 's') + ctext(400, 100, 'All three are fruits', 't'))
put(F, 'term.39', sky('#dff1fa') + path('M0,420 Q200,220 420,300 Q640,380 800,260 L800,620 L0,620Z', '#5fae4a') + path('M0,520 Q250,380 480,440 Q680,490 800,420 L800,620 L0,620Z', '#4f9f3f') + ''.join(circ(30 + (i * 37) % 780, 330 + (i * 53) % 260 if True else 0, 9, '#4a6fe0') for i in range(40)) + ctext(400, 80, 'A hillside of blue kurinji flowers', 't'))
put(F, 'term.42', rect(190, 150, 420, 330, '#9aa0a8', 60) + path('M300,420 Q300,260 400,200 Q500,260 500,420 Q400,450 300,420Z', '#7d838c') + thin(400, 200, 400, 440, '#656b73', 4) + ''.join(thin(400, 250 + k * 40, 400 + sg * 60, 220 + k * 40, '#656b73', 3) for k in range(5) for sg in (-1, 1)) + ctext(400, 560, 'A leaf pressed into stone: a fossil', 's'))

# ============ HOW WE KNOW: science and right/wrong L4 ============
R = 'sci.how-we-know.science-and-right-wrong.L4'
def mouse(cx, cy, calm):
    b = circ(cx - 85, cy - 75, 40, '#f4c2c2') + circ(cx + 85, cy - 75, 40, '#f4c2c2')
    if not calm: b = circ(cx - 95, cy - 55, 40, '#f4c2c2') + circ(cx + 95, cy - 55, 40, '#f4c2c2')
    b += el(cx, cy, 120, 105, '#d9d2c8')
    b += el(cx, cy + 40, 40, 28, '#f4c2c2') + circ(cx, cy + 30, 10, '#b04a5a')
    ey = 14 if calm else 6
    b += el(cx - 45, cy - 15, 16, ey, '#fff') + el(cx + 45, cy - 15, 16, ey, '#fff') + dot(cx - 45, cy - 15, 6 if calm else 4) + dot(cx + 45, cy - 15, 6 if calm else 4)
    wy = (0, 20, 40) if calm else (-5, 5, 15)
    for sg in (-1, 1):
        for w in wy: b += thin(cx + sg * 30, cy + 45 + (w - 20) * .4, cx + sg * (120 + (0 if calm else -10)), cy + 40 + w - 20 + (0 if calm else 0), INK, 2.5)
    return b
put(R, 'term.9', mouse(200, 300, True) + mouse(600, 300, False) + ctext(200, 500, 'calm', 't') + ctext(600, 500, 'a pain grimace', 't'))
put(R, 'expl.6', mouse(200, 300, True) + mouse(600, 300, False) + ctext(200, 130, 'relaxed', 't') + ctext(600, 130, 'pulled back', 't') + ctext(200, 500, 'round eyes, ears forward', 's') + ctext(600, 500, 'narrowed eyes, ears back', 's'))
put(R, 'term.11', circ(260, 330, 110, '#f6c9d4') + ''.join(circ(260 + math.cos(a) * r, 330 + math.sin(a) * r, 14, '#e8789a') for a, r in ((0, 0), (1, 50), (2.2, 55), (3.4, 50), (4.6, 55), (5.6, 50))) + ctext(260, 500, 'cells grown in a dish', 's')
    + el(570, 330, 80, 55, '#e8e8e8') + circ(640, 290, 32, '#e8e8e8') + el(630, 245, 12, 28, '#f4c2c2') + dot(648, 285, 4) + thin(520, 270, 640, 400, RED, 14) + thin(640, 270, 520, 400, RED, 14) + ctext(570, 500, 'no animal needed', 's'))
put(R, 'term.15', rect(250, 170, 300, 260, '#dfeef7', 28) + rect(250, 270, 300, 60, '#f4c2c2', 0) + ''.join(circ(275 + i * 36, 300, 14, '#e8789a') for i in range(8)) + rect(280, 220, 240, 26, '#9fd0ea', 13) + rect(280, 354, 240, 26, '#9fd0ea', 13) + ctext(400, 150, 'a chip the size of a thumb', 't') + ctext(400, 215, '', 's') + ctext(650, 238, 'channel', 's') + ctext(650, 375, 'channel', 's') + ctext(150, 305, 'cells', 's') + ctext(400, 520, 'Cells between two channels', 's'))
put(R, 'term.17', circ(400, 290, 220, '#fbe6c8') + circ(400, 290, 80, '#9b6bd0') + ''.join(thin(330 + k * 10 - 14 + 0, 230 + k * 20 + 0, 470 - k * 10 + 14, 230 + k * 20 + 14 - 14, '#fff', 4) for k in range(0)) + path('M345,230 C390,210 410,270 455,250 M345,270 C390,250 410,310 455,290 M345,310 C390,290 410,350 455,330', 'none', 6, '#fff') + ctext(400, 580, 'DNA: a twisted ladder inside a cell', 't').replace('400,580', '400,575').replace('class="t"', 'class="s"'))
put(R, 'term.18', ''.join(circ(150 + i * 40, 300 + 40 * math.sin(i), 20, ['#e23b3b', '#3a8fd6', '#f2c516', '#5fae4a'][i % 4]) for i in range(14)) + ctext(400, 480, 'A string of beads...', 's') )
put(R, 'term.19', ground(520, '#a9794a') + ''.join(thin(130 + i * 270, 520, 130 + i * 270, 520 - 110 - i * 90, '#5fae4a', 10) + ''.join(thin(130 + i * 270, 520 - 60 - i * 40, 130 + i * 270 + sg * 40, 520 - 100 - i * 40 - 20, '#5fae4a', 8) for sg in (-1, 1)) for i in range(3)) + ctext(400, 580, 'Three rows of grain plants, each taller than the last', 's'))
put(R, 'term.24', thin(80, 300, 720, 300, '#e8b86a', 16) + ''.join(thin(100 + i * 36, 300 - 24 * (-1) ** i, 100 + i * 36, 300 + 24 * (-1) ** i, ['#e23b3b', '#3a8fd6', '#f2c516', '#5fae4a'][i % 4], 8) for i in range(18) if not 8 <= i <= 9) + ctext(400, 480, 'A DNA strand cut at one spot', 's') + ctext(400, 220, 'a small gap', 's'))
put(R, 'term.29', el(400, 300, 190, 120, '#9a9a9a') + rect(280, 380, 40, 120, '#8a8a8a', 10) + rect(480, 380, 40, 120, '#8a8a8a', 10) + path('M590,260 Q650,240 640,330 Q630,380 580,370', '#9a9a9a') + el(210, 250, 30, 90, '#8a8a8a', 20) + ctext(400, 570, 'Many ways to touch one elephant: many views', 's'))
put(R, 'term.30', rect(250, 120, 300, 340, '#a9b5bf', 40) + rect(270, 150, 260, 290, '#e6f4fb', 28) + ''.join(el(300 + (i * 61) % 200, 190 + (i * 83) % 220, 16, 7, '#5fae4a', (i * 47) % 180) for i in range(14)) + ctext(400, 520, 'A steel tank with tiny bacteria inside', 's'))
put(R, 'term.32', el(220, 330, 100, 70, '#c9a46a') + circ(310, 290, 38, '#c9a46a') + el(300, 245, 12, 28, '#c9a46a', -10) + el(580, 330, 100, 70, '#a98a5a') + circ(670, 290, 38, '#a98a5a') + el(660, 245, 12, 28, '#a98a5a', -10) + ctext(220, 470, 'animal A', 't') + ctext(580, 470, 'animal B', 't') + ctext(400, 100, 'Look alike, but different kinds', 't'))
put(R, 'expl.3', ''.join(path(f'M{250+i*18},{200+i*10} q-70,{60-i*8} {10*i},{120} q70,{40} {-20+i*6},{80}', 'none', 5) for i in range(0)) + circ(190, 250, 100, '#e0b08a') + ''.join(path(f'M{110+i*30},{240-10*i} q60,{40*(-1)**i} 160,{20+10*i}', 'none', 6, ['#e23b3b', '#3a8fd6', '#f2c516', '#5fae4a'][i % 4]) for i in range(5)) + ctext(190, 400, 'the argument', 't') + thin(300, 260, 470, 220, INK, 3) + ''.join(thin(470, 200 + k * 30, 700, 200 + k * 30, ['#3a8fd6', '#5fae4a', '#f2c516'][k], 10) for k in range(3)) + ctext(590, 140, 'facts we can check', 's') + circ(600, 460, 40, '#e0b08a') + ctext(600, 540, 'what matters most', 's'))
put(R, 'expl.12', path('M380,420 Q400,300 380,200', 'none', 12, '#6bbf4e') + ''.join(leaf(380 + sg * 38, 240 + k * 50, 34, 14, sg * 25, '#6bbf4e') for k in range(3) for sg in (-1, 1)) + ctext(400, 160, 'wild cliff plant', 's').replace('400,160', '380,130')
    + circ(120, 130, 48, '#9bd070') + ctext(120, 215, 'cabbage', 's') + circ(680, 130, 48, '#f4f4e8') + ''.join(circ(670 + k * 12, 118 + (k % 2) * 14, 14, '#f4f4e8') for k in range(3)) + ctext(680, 215, 'cauliflower', 's')
    + circ(120, 450, 44, '#3d8f4a') + ''.join(circ(100 + k * 20, 435 + (k % 2) * 14, 18, '#3d8f4a') for k in range(3)) + ctext(120, 530, 'broccoli', 's') + circ(680, 450, 46, '#b8dc8a') + ctext(680, 530, 'knol-khol', 's')
    + arrow(330, 230, 180, 150) + arrow(430, 230, 620, 150) + arrow(330, 330, 180, 430) + arrow(430, 330, 620, 430))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
