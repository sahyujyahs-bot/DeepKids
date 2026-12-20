"""Redrawn diagrams for slots whose first picture was dropped (h702).
python3 app/build/drawings_py/l45_h702.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, extra=''): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(d, col=INK, w=4): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="4 12" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 26), y + math.sin(a) * (r + 26), '#f2a516', 6) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def sack(x, y, s=1): return g(path('M-22,20 Q-30,-6 -12,-22 L12,-22 Q30,-6 22,20Z', '#e9d8a6') + thin(-12, -22, 12, -22, INK, 4), x, y, s)

# 1 pterosaur
def pterosaur():
    b = rect(-10, 470, 820, 140, BLUE, 0) + path('M-10,470 Q60,430 120,440 L190,300 L260,300 L300,600 L-10,600Z', '#b9a07a')
    b += thin(120, 440, 190, 440, INK, 3) + thin(150, 500, 250, 500, INK, 3)
    b += T(560, 570, 'sea', 's')
    # wing membrane: arm to wrist, long finger to tip
    wing = path('M400,230 L560,120 L690,110 L760,130 L640,250 L560,270 L500,300 L440,290Z', '#d9a066')
    wing += thin(400, 230, 560, 120, INK, 6) + thin(560, 120, 760, 130, INK, 8)
    wing += thin(560, 120, 640, 250, INK, 3) + thin(560, 120, 500, 300, INK, 3)
    b += wing
    b += path('M330,240 Q380,205 450,235 Q470,290 420,310 Q350,300 330,240Z', '#a0522d')
    b += path('M340,235 Q300,215 270,170 L215,148 L205,158 L262,190 Q290,235 335,260Z', '#a0522d')
    b += path('M215,148 L150,175 L210,162Z', '#f2d16b') + path('M262,160 L300,125 L285,185Z', '#e8593b')
    b += circ(240, 170, 5, INK) + dot(240, 170, 5)
    b += thin(420, 305, 470, 360, INK, 6) + thin(470, 360, 450, 385, INK, 5)
    b += T(430, 440, 'PTEROSAUR', 't')
    return b
put('sci.evolution.fossils-and-extinction.L4', 'term.31', pterosaur())

# 2 falling paper
def paper():
    b = sun(0, 0, 0)[:0]
    b += thin(0, 0, 0, 0)
    b += path('M300,230 L520,190 L560,230 L340,275Z', '#ffffff')
    b += thin(330,240,470,214,GREY,3)+thin(345,255,495,228,GREY,3)
    for x in (340, 420, 500):
        b += arrow(x, 340, x, 290)
    b += arrow(430, 250, 430, 500)
    b += T(430, 385, 'air resistance', 's').replace('x="430"', 'x="620"').replace('y="385"', 'y="330"')
    b += T(520, 440, 'gravity', 's').replace('x="520"', 'x="530"')
    b += T(400, 70, 'A sheet falling', 't')
    return b
put('sci.motion.newtons-laws.L4', 'term.12', paper())

# 3 coins
def coins():
    b = T(400, 60, 'Five heads in a row', 't')
    for i in range(5):
        x = 110 + i * 110
        b += circ(x, 190, 42, '#f6c744') + circ(x, 190, 30, '#f9dc80') + T(x, 202, 'H', 't')
    b += circ(660, 190, 42, '#dcdce2') + T(660, 215, '?', 't').replace('font', 'font')
    b += dashed('M660,250 Q640,330 560,380')
    b += thin(560, 380, 575, 358, INK, 4) if False else ''
    b += rect(150, 390, 460, 90, '#ffffff', 14) + thin(150, 435, 610, 435, RED, 12) + T(380, 450, 'tails must come next?', 't')
    b += T(400, 560, 'No. The next toss is still 50-50.', 's')
    return b
put('sci.order-chaos.chance.L4', 'term.12', coins())

# 4 evidence
def evidence():
    b = rect(80, 90, 340, 440, '#ffffff', 10)
    b += T(250, 150, '100 tosses', 't')
    for lab, n, y in (('heads', 52, 250), ('tails', 48, 390)):
        b += T(120, y, lab, 't', 'start') + T(380, y, str(n), 't', 'end') + thin(110, y + 30, 390, y + 30, GREY, 3)
    b += circ(600, 330, 92, '#e9f5ff') + circ(600, 330, 92, 'none')
    b += thin(666, 396, 750, 480, '#6b4a3a', 20)
    b += T(600, 322, '52', 't') + T(600, 358, 'heads', 's')
    b += circ(560, 530, 36, '#e8593b') + circ(560, 530, 24, '#f4856c')
    b += T(600, 80, 'evidence', 't')
    return b
put('sci.order-chaos.chance.L4', 'term.29', evidence())

# 5 ocean crust, scale 5 px per km
def crust():
    b = rect(0, 330, 800, 270, '#f28c28', 0) + T(400, 560, 'mantle', 't')
    b += path('M-10,150 L360,150 L360,330 L-10,330Z', '#7a5a3a', extra='')  # continental crust (35 km = 175 px)
    b = b.replace('M-10,150 L360,150 L360,330 L-10,330Z', 'M-10,155 L330,155 L330,330 L-10,330Z')
    b += path('M330,230 L810,230 L810,300 L330,300Z', '#5db8e8') if False else ''
    b += path('M330,200 L810,200 L810,295 L330,295Z', '#4aa3df', extra='')
    b += path('M330,295 L810,295 L810,330 L330,330Z', '#3b3f58')
    b += T(165, 245, 'continental', 's') + T(165, 275, 'crust', 's') + T(165, 305, '~35 km', 's')
    b += T(570, 265, 'ocean', 't')
    b += T(570, 320, 'oceanic crust ~7 km', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#3b3f58;stroke-width:5px"')
    b += T(400, 60, 'Same scale: thin sea floor', 't')
    return b
put('sci.planet-earth.structure-of-earth.L4', 'term.23', crust())

# 6 moong shoots
def shoots():
    b = rect(0, 0, 150, 600, '#fff6e0', 0) + rect(20, 110, 110, 340, '#bfe3f5', 6) + thin(75, 110, 75, 450, INK, 5) + thin(20, 280, 130, 280, INK, 5)
    b += sun(60, 60, 0) if False else ''
    for y in (170, 270, 370):
        b += arrow(10, y, 120, y + 30) if False else ''
    b += sun(70, 520, 0) if False else ''
    for y in (150, 250, 350):
        b += thin(155, y, 230, y + 25, '#f2a516', 8)
    b += rect(250, 470, 520, 70, '#c9a46a', 10)
    for x in (320, 420, 520, 620, 710):
        b += f'<path d="M{x},470 C{x},400 {x-10},340 {x-60},300" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{x},470 C{x},400 {x-10},340 {x-60},300" fill="none" stroke="{GREEN}" stroke-width="14" stroke-linecap="round"/>'
        b += el(x - 72, 290, 22, 12, '#4f9a38', -35)
    b += T(520, 80, 'phototropism', 't')
    b += T(520, 580, 'All shoots bend to the light', 's')
    return b
put('sci.plants.plant-senses.L4', 'term.4', shoots())

# 7 auxin
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0], u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1])
def auxin():
    P = ((420, 540), (420, 400), (400, 300), (300, 230))
    d = 'M420,540 C420,400 400,300 300,230'
    b = rect(0, 560, 800, 40, '#c9a46a', 0)
    b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="82" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#d9efb8" stroke-width="74" stroke-linecap="round"/>'
    for t in [0.18, 0.3, 0.42, 0.54, 0.66, 0.78]:
        x, y = bez(*P, t); x2, y2 = bez(*P, t + .01)
        dx, dy = x2 - x, y2 - y; n = math.hypot(dx, dy); nx, ny = -dy / n, dx / n  # right/lower side normal
        b += circ(round(x + nx * 24), round(y + ny * 24), 9, ORG)
    b += sun(90, 130, 44)
    for y in (250, 310):
        b += arrow(150, y - 40, 240, y - 10) if False else ''
    b += thin(150, 210, 230, 240, '#f2a516', 8) + thin(130, 250, 210, 290, '#f2a516', 8)
    b += T(400, 60, 'Why a shoot bends', 't')
    b += T(600, 330, 'auxin', 's')
    b += thin(570, 345, 500, 400, INK, 3)
    b += T(630, 430, 'shady side:', 's') + T(630, 458, 'longer', 's')
    b += T(190, 440, 'lit side:', 's') + T(190, 468, 'shorter', 's')
    b += thin(260, 410, 340, 400, INK, 3)
    return b
put('sci.plants.plant-senses.L4', 'term.6', auxin())

# 8 mango
def mango():
    b = path('M0,150 Q200,110 420,80 L800,70 L800,0 L0,0Z', '#6b4a3a') if False else ''
    b += rect(0, 0, 800, 70, '#5fae4a', 0)
    for x in (80, 260, 450, 640):
        b += el(x, 55, 60, 28, '#4f9a38')
    b += thin(400, 70, 400, 120, INK, 4)
    b += g(path('M0,-60 Q50,-40 45,10 Q40,60 0,62 Q-40,60 -45,10 Q-50,-40 0,-60Z', '#f2a516') + el(10, -55, 22, 10, '#4f9a38', -20), 400, 190, 1)
    b += circ(400, 1020, 560, '#4aa3df') + circ(400, 1020, 530, '#7ab648')
    b += path('M300,500 Q340,470 390,480 Q410,520 360,540 Q310,550 300,500Z', '#4f9a38', extra='') if False else ''
    b += arrow(400, 270, 400, 375) + arrow(560, 465, 560, 360)
    b += T(400, 300, 'Earth pulls mango', 's').replace('x="400"', 'x="220"').replace('y="300"', 'y="330"')
    b += T(690, 400, 'mango pulls Earth', 's').replace('x="690"', 'x="670"').replace('y="400"', 'y="420"')
    b += T(400, 580, 'Earth', 't').replace('fill', 'fill') if False else ''
    b += T(400, 560, 'Earth', 't') + T(630, 150, 'gravity pulls', 't') + T(630, 184, 'both equally', 't')
    b += T(400, 130, 'gravity pulls both equally', 't').replace('y="130"', 'y="590"') if False else ''
    return b
put('sci.sky.birth-of-solar-system.L4', 'term.7', mango().replace('</svg>', ''))

# 9 sun-moon flat lay
def flat():
    b = rect(30, 60, 480, 480, '#ffffff', 6)
    b += circ(270, 300, 150, '#f4f4f0')
    for (x, y, rx, ry, rot) in ((210, 240, 50, 32, -20), (310, 230, 38, 28, 25), (240, 340, 55, 34, 10), (330, 330, 36, 30, -15), (270, 285, 30, 20, 0), (190, 310, 24, 20, 0), (340, 270, 24, 18, 0)):
        b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#9a9aa4" opacity=".75" transform="rotate({rot} {x} {y})"/>'
    b += circ(270, 300, 150, 'none')
    b += poly([(560, 120), (750, 80), (755, 108), (565, 148)], '#f6c744') + poly([(750, 80), (780, 86), (780, 102), (755, 108)], '#e8a0a0') + poly([(560, 120), (535, 136), (565, 148)], '#d9b27a')
    b += T(660, 190, 'pencil', 's')
    b += rect(560, 220, 190, 36, '#8f8f98', 10) + T(655, 285, 'crayon', 's')
    b += circ(655, 370, 50, '#e9d8a6') + circ(655, 370, 36, '#fff6e0') + T(655, 450, 'lid', 's')
    b += circ(590, 500, 8, '#ffffff') + circ(625, 520, 6, '#ffffff')
    b += el(690, 540, 90, 45, '#ffffff')
    rab = el(690, 552, 26, 16, '#c9c9d0') + circ(718, 532, 12, '#c9c9d0') + el(716, 506, 5, 16, '#c9c9d0', -10) + el(728, 508, 5, 16, '#c9c9d0', 10) + dot(722, 531, 2.5)
    return b + rab
put('sci.sky.sun-moon-stars.L2', 'flow.a2', flat())

# 10 salt pan
def pan():
    b = rect(0, 0, 800, 120, '#4aa3df', 0) + T(400, 80, 'sea', 't')
    b += rect(0, 120, 800, 480, '#d9c79a', 0)
    for r in range(3):
        for c in range(4):
            x, y = 40 + c * 185, 185 + r * 110
            b += rect(x, y, 160, 85, '#8ed0ee', 4)
            b += thin(x + 30, y + 45, x + 70, y + 45, '#ffffff', 4) + thin(x + 90, y + 62, x + 130, y + 62, '#ffffff', 4)
    for x in (100, 330, 560, 700):
        b += poly([(x - 46, 570), (x, 515), (x + 46, 570)], '#ffffff')
    b += T(400, 160, 'salt pan', 't')
    return b
put('sci.states.dissolving.L5', 'term.23', pan())

# 11 soap
def tadpole(cx, cy, R, ang):
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a)
    hx, hy = cx + (R + 48) * dx, cy + (R + 48) * dy
    tx, ty = cx + (R - 28) * dx, cy + (R - 28) * dy
    return thin(hx, hy, tx, ty, INK, 5) + circ(round(hx), round(hy), 18, RED), (hx, hy), (tx, ty)
def soap():
    b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(60, 490, 680, 60, STEEL, 8)
    cx, cy, R = 400, 490, 120
    b += path(f'M{cx-R},490 A{R},{R} 0 0 1 {cx+R},490Z', '#f6c744')
    b += T(cx, 475, 'grease', 't')
    pts = {}
    for ang in (-160, -125, -90, -55, -20):
        s_, h, t = tadpole(cx, cy, R, ang); b += s_; pts[ang] = (h, t)
    b += T(400, 55, 'Soap pulls grease off', 't')
    h = pts[-160][0]; b += thin(150, 250, h[0] - 14, h[1] - 12, INK, 3) + T(150, 200, 'water-loving', 's', 'middle') + T(150, 228, 'end', 's')
    t = pts[-55][1]; b += thin(610, 250, t[0] + 8, t[1] - 4, INK, 3) + T(610, 150, 'grease-loving', 's') + T(610, 178, 'end', 's') + T(610, 206, '(tail in grease)', 's') if False else ''
    t = pts[-55][1]; b += thin(640, 250, t[0] + 6, t[1] - 6, INK, 3) + T(640, 200, 'grease-loving', 's') + T(640, 228, 'end', 's')
    return b
put('sci.states.properties-of-water.L5', 'term.31', soap())

# 12 dhow
def dhow():
    b = rect(0, 0, 800, 362, '#cdeaf7', 0) + sun(690, 90, 36)
    b += rect(0, 360, 800, 240, '#4aa3df', 0)
    b += path('M-10,330 L150,330 Q190,350 170,380 L170,600 L-10,600Z', '#d9c79a') + path('M650,330 L810,330 L810,600 L630,600 L630,380 Q610,350 650,330Z', '#d9c79a')
    b += T(70, 300, 'Gujarat', 't').replace('y="300"', 'y="290"') + T(730, 290, 'East Africa', 't') .replace('x="730"', 'x="715"')
    b += dashed('M170,500 Q400,560 630,500', INK)
    b += thin(420, 400, 420, 150, INK, 8)
    b += poly([(300, 395), (470, 140), (480, 395)], '#fffdf5') if False else poly([(410, 390), (410, 135), (290, 390)], '#fffdf5') if False else poly([(300, 390), (430, 140), (470, 390)], '#fffdf5')
    b += poly([(260, 400), (580, 400), (540, 470), (300, 470)], '#a9794a')
    b += sack(350, 380, .8) + sack(520, 380, .8)
    b += rect(395, 425, 0, 0, 'none') if False else ''
    b += rect(430, 360, 50, 40, '#d2a066', 4)
    b += thin(260, 560, 300, 560, '#ffffff', 5)
    return b
put('sci.weather.wind-and-air.L5', 'term.34', dhow())

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
