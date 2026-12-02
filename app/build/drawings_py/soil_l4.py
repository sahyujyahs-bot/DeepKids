"""Code-drawn diagrams for sci.planet-earth.soil-and-crops.L4 and sci.materials.using-materials.L4:
python3 app/build/drawings_py/soil_l4.py <out dir>   (writes soil.<key>.svg and mat.<key>.svg)"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
from photosyn_l4 import path
from fairtests_l4 import box
RED, BLU, YEL, GRN, BRN = '#d7372b', '#2f6fb5', '#f2b01e', '#4fa84a', '#7a4f2c'
def cycle(labels, fills, title, cx=400, cy=320, r=170):
    b = text(400, 60, title, 't'); n = len(labels)
    for i, (l, f) in enumerate(zip(labels, fills)):
        a = -math.pi / 2 + 2 * math.pi * i / n; a2 = -math.pi / 2 + 2 * math.pi * (i + .62) / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += box(x - 85, y - 40, 170, 80, l, f, 's')
        b += arrow(cx + r * math.cos(a) * 1 + 0, cy + r * math.sin(a), cx + r * math.cos(a2 + .2), cy + r * math.sin(a2 + .2)) if False else ''
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * (i + .5) / n; ax, ay = cx + (r - 20) * math.cos(a), cy + (r - 20) * math.sin(a)
        b += g(poly([(-16, -14), (16, 0), (-16, 14)], INK), ax, ay, 1, math.degrees(a) + 90)
    return b
def layers(x, y, w, ls):
    b = ''
    for i, (h, f, t) in enumerate(ls):
        b += f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>' + text(x + w / 2, y + h / 2 + 8, t, 's'); y += h
    return b
def tbl(rows, cols, cells, title, x0=170, y0=130, cw=130, rh=70):
    b = text(400, 70, title, 't') + ''.join(text(x0 + cw * (j + .5), y0 - 12, c, 's') for j, c in enumerate(cols))
    for i, r in enumerate(rows):
        b += text(x0 - 10, y0 + rh * (i + .5) + 8, r, 's', 'end')
        for j in range(len(cols)): b += f'<rect class="o" x="{x0 + cw * j}" y="{y0 + rh * i}" width="{cw}" height="{rh}" fill="#fffdf5"/>' + text(x0 + cw * (j + .5), y0 + rh * (i + .5) + 8, cells[i][j], 't')
    return b
o = {}
heap = lambda x, c, l: path(f'M{x - 80},420 Q{x},250 {x + 80},420 Z', c) + text(x, 480, l, 's')
o['soil.term.0'] = wrap(heap(150, '#e8d29a', 'Sand: gritty') + heap(400, '#6b4a2e', 'Pot soil: crumbly') + heap(650, '#b87a4b', 'Wet clay: sticky') + text(400, 80, 'How soil feels', 't'))
o['soil.term.2'] = wrap(layers(150, 120, 500, [(150, '#5b3a22', 'Topsoil: dark, full of roots'), (130, '#b98a5a', 'Subsoil: paler'), (130, '#d9d2c4', 'Rock below')]) + ''.join(line([(200 + i * 90, 120), (200 + i * 90 + 10, 200), (200 + i * 90 - 6, 240)], 4, 'stroke="#e8d29a"') for i in range(5)) + text(400, 75, 'Layers of soil', 't'))
gr = ''.join(circ(110 + (i % 8) * 72 + (i // 8 % 2) * 36, 150 + (i // 8) * 66, 30, c) for i, c in enumerate(('#c9a36a', '#a97c50', '#d9bd8a') * 12) if i < 48)
o['soil.term.3'] = wrap('<rect x="60" y="100" width="680" height="420" fill="#cfe9f7"/>' + gr + text(400, 570, 'Grains of soil, with gaps between them', 's') + text(400, 60, 'Zoomed in', 't'))
pot = lambda x, drip: f'<path class="o" d="M{x - 70},300 L{x + 70},300 L{x + 50},440 L{x - 50},440 Z" fill="#c0763a"/><rect class="o" x="{x - 66}" y="290" width="132" height="24" rx="6" fill="#b3652d"/>' + (''.join(line([(x - 8 + k * 8, 440), (x - 8 + k * 8, 500)], 5, 'stroke="#4aa3df"') for k in range(3)) + text(x, 540, 'Water drains out', 's') if drip else f'<ellipse cx="{x}" cy="300" rx="62" ry="12" fill="#4aa3df"/>' + text(x, 480, 'Water stays on top', 's'))
o['soil.term.4'] = wrap(pot(210, True) + pot(590, False) + ''.join(line([(x, 150), (x, 250)], 5, 'stroke="#4aa3df"') for x in (190, 210, 230, 570, 590, 610)) + text(400, 70, 'Two pots, two soils', 't'))
o['soil.term.5'] = wrap('<rect class="o" x="300" y="180" width="200" height="200" fill="#fffdf5"/><rect x="302" y="290" width="196" height="88" fill="#c0763a" opacity=".65"/>' + '<rect class="o" x="240" y="380" width="320" height="120" rx="18" fill="#e3b377"/>' + arrow(400, 290, 400, 200) + text(400, 140, 'Tea climbs up the sugar', 't') + text(400, 540, 'Water climbs through tiny gaps', 's'))
o['soil.term.9'] = wrap(circ(400, 310, 190, '#8fd3f4') + f'<path class="o" d="M400,310 L400,120 A190,190 0 0 1 {400 + 190 * math.sin(.21 * 2 * math.pi):.0f},{310 - 190 * math.cos(.21 * 2 * math.pi):.0f} Z" fill="{YEL}"/>' + text(330, 330, 'Nitrogen 78%', 't') + text(560, 190, 'Oxygen', 's') + text(400, 560, 'Air is mostly nitrogen, but plants cannot use it as gas', 's'))
def plant(x, name, c=GRN):
    return line([(x, 430), (x, 270)], 6, f'stroke="{c}"') + ''.join(el(x + s * 30, 300 + k * 40, 30, 14, c, s * -25) for k in range(3) for s in (-1, 1)) + el(x + 8, 250, 10, 22, '#9bd16a', 0) + text(x, 490, name, 's')
o['soil.term.11'] = wrap(''.join(plant(90 + i * 155, n) for i, n in enumerate(('moong', 'urad', 'chana', 'groundnut', 'pea'))) + '<rect y="430" width="800" height="30" fill="#7a4f2c"/>' + text(400, 90, 'Legumes: plants with pods', 't'))
o['soil.term.14'] = wrap(cycle(['Year 1: rice', 'Year 2: black gram', 'Year 3: ragi', 'Year 4: groundnut'], ['#fff3c2', '#d8f0c8', '#ffe0b0', '#e8d8f4'], 'A rotation: a different crop each year'))
o['soil.expl.7'] = wrap(cycle(['Rice', 'Black gram', 'Rice', 'Fallow'], ['#fff3c2', '#d8f0c8', '#fff3c2', '#e6dccb'], 'Four fields, taking turns'))
o['soil.expl.0'] = wrap(layers(100, 130, 600, [(40, '#8fd3f4', 'Air'), (150, '#5b3a22', 'Topsoil'), (140, '#b98a5a', 'Subsoil'), (60, '#d9d2c4', 'Rock')])[:0] + layers(100, 150, 600, [(160, '#5b3a22', ''), (140, '#b98a5a', 'Subsoil: paler, less life'), (60, '#d9d2c4', 'Rock')]) + el(250, 190, 40, 14, '#d98a8a') + ''.join(line([(150 + i * 130, 150), (150 + i * 130, 240)], 5, 'stroke="#e8d29a"') for i in range(5)) + ''.join(el(300 + i * 90, 280, 20, 8, '#4fa84a', 20 * i) for i in range(3)) + text(400, 270, 'Topsoil: roots, worm, leaf bits', 's')[:0] + text(400, 100, 'A slice of a garden', 't'))
tube = lambda x, w, h: f'<rect class="o" x="{x - w}" y="{440 - h}" width="{2 * w}" height="{h + 60}" fill="#e8f6ff"/><rect x="{x - w + 2}" y="{440 - h + 2}" width="{2 * w - 4}" height="{h + 56}" fill="none"/><rect x="{x - w + 3}" y="{450 - h}" width="{2 * w - 6}" height="{h + 48}" fill="#4aa3df" opacity=".0"/>'
o['soil.expl.3'] = wrap('<rect y="440" width="800" height="160" fill="#4aa3df"/>' + ''.join(f'<rect class="o" x="{x - w}" y="150" width="{2 * w}" height="400" fill="#e8f6ff" opacity=".85"/><rect x="{x - w + 2}" y="{rise}" width="{2 * w - 4}" height="{440 - rise}" fill="#4aa3df"/>' for x, w, rise in ((170, 40, 360), (400, 22, 270), (630, 10, 190))) + text(170, 140, 'Wide', 's') + text(400, 140, 'Medium', 's') + text(630, 140, 'Narrow: climbs highest', 's') + text(400, 60, 'Narrower tube, higher climb', 't'))
o['soil.expl.11'] = wrap(''.join(f'<rect class="o" x="{60 + i * 52}" y="250" width="52" height="110" fill="{c}"/>' for i, c in enumerate(('#d7372b', '#e8593b', '#f28c28', '#f2b01e', '#c8d84a', '#4fa84a', '#3aa89a', '#2f6fb5', '#5b4fb5', '#7a3fa5', '#9c3fa5', '#a53f7a', '#7a3f5f'))) + text(110, 410, 'Acid', 't') + text(400, 410, 'Neutral (7)', 't') + text(700, 410, 'Alkaline', 't') + text(400, 190, 'pH scale', 't'))
o['soil.term.17'] = wrap(''.join(f'<path class="o" d="M{x - 55},180 L{x + 55},180 L{x + 42},430 L{x - 42},430 Z" fill="#eef5fb"/><path d="M{x - 52},{250} L{x + 52},250 L{x + 40},430 L{x - 40},430 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>' + text(x, 490, l, 's') for x, c, l in ((150, '#e86aa8', 'With vinegar: pink'), (400, '#a05ab8', 'Plain: purple'), (650, '#4fb0a8', 'With soda: blue-green'))) + text(400, 80, 'Cabbage water shows acid or alkali', 't'))
# materials
M = {}
M['term.0'] = wrap(f'<path class="o" d="M290,200 Q400,150 510,200 L520,450 L280,450 Z" fill="{BLU}"/><rect class="o" x="320" y="320" width="160" height="90" rx="10" fill="#2a5a95"/>' + line([(340, 190), (350, 130), (450, 130), (460, 190)], 8) + ''.join(box(40 + i * 190, 500, 170, 60, l, '#fffdf5', 's') for i, l in enumerate(('light', 'strong', 'waterproof', 'cheap'))).replace('x="40"', 'x="30"') + text(400, 70, 'What do we need from a school bag?', 't'))
M['term.1'] = wrap(f'<polygon class="o" points="400,250 350,470 450,470" fill="#8b6a4a"/>' + g(line([(-250, 0), (250, 0)], 10) + '<rect class="o" x="-300" y="14" width="120" height="30" fill="#b9c3d0"/><rect class="o" x="180" y="-70" width="120" height="30" fill="#b9c3d0"/>', 400, 250, 1, 8)[:0] + g(line([(-250, 0), (250, 0)], 10) + '<path class="o" d="M-290,0 L-210,0 L-250,60 Z" fill="#b9c3d0"/><path class="o" d="M210,0 L290,0 L250,60 Z" fill="#b9c3d0"/>' + text(-250, -80, 'Strong', 't') + text(250, -80, 'Light', 't'), 400, 250, 1, 10) + text(400, 80, 'Strong or light? A trade-off', 't'))
M['term.3'] = wrap(tbl(('Steel', 'Paper', 'Clay'), ('Light', 'Strong', 'Cheap'), (('2', '5', '1'), ('5', '1', '5'), ('3', '3', '4')), 'A table of scores', 220, 150, 120, 80))
M['term.4'] = wrap(''.join(circ(x, 400 - r, r, '#b9b9c4') + text(x, 412 - r, str(w), 't') for x, r, w in ((170, 100, 3), (400, 75, 2), (630, 50, 1))) + text(400, 80, 'Importance scores: bigger means it matters more', 't'))
M['term.6'] = wrap('<rect class="o" x="150" y="150" width="500" height="300" rx="12" fill="#b0703a"/>' + ''.join(line([(190 + (i % 5) * 100, 190 + (i // 5) * 80), (250 + (i % 5) * 100, 205 + (i // 5) * 80)], 5, 'stroke="#e8c15a"') for i in range(15)) + text(400, 510, 'Straw fibres inside a mud brick', 's') + text(400, 80, 'Cut open', 't'))
M['term.7'] = wrap(''.join(line([(150, 230 + i * 28), (650, 230 + i * 28)], 7, 'stroke="#c0763a"') for i in range(6)) + arrow(660, 310, 760, 310) + arrow(140, 310, 40, 310) + text(400, 480, 'Thin threads pulled together', 's') + text(400, 100, 'Pull on the ends', 't'))
M['term.10'] = wrap(cycle(['Ground', 'Factory', 'Kitchen', 'Scrapyard'], ['#e8d8c0', '#cfd5e0', '#fff3c2', '#d8d0c8'], 'A material goes round'))
M['term.12'] = wrap('<rect y="470" width="800" height="130" fill="#7a4f2c"/>' + ''.join(f'<rect class="o" x="{100 + i * 70}" y="{180 + (i % 3) * 20}" width="26" height="{290 - (i % 3) * 20}" fill="#9bc45a"/>' + ''.join(f'<line x1="{100 + i * 70}" y1="{240 + k * 70}" x2="{126 + i * 70}" y2="{240 + k * 70}" stroke="{INK}" stroke-width="4"/>' for k in range(3)) for i in range(3)) + '<rect class="o" x="400" y="420" width="50" height="50" fill="#c9a36a"/>' + '<rect class="o" x="500" y="150" width="26" height="320" fill="#b8e070"/>' + text(425, 410, 'Cut', 's')[:0] + text(400, 80, 'Bamboo grows back fast', 't') + text(425, 520, 'Cut stump', 's') + text(540, 520, 'New shoot', 's'))
peel = lambda x, k: g(path('M-50,10 Q0,-50 50,10 Q0,40 -50,10 Z', ('#f2d23c', '#d8b830', '#a78a2a', '#5b3a22')[k]), x, 300)
M['term.14'] = wrap(''.join(peel(120 + i * 187, i) + (arrow(180 + i * 187, 300, 250 + i * 187, 300) if i < 3 else '') + text(120 + i * 187, 380, ('Fresh', 'Spotty', 'Soft', 'Soil')[i], 's') for i in range(4)) + text(400, 100, 'A banana peel goes back to the soil', 't'))
M['term.20'] = wrap(f'<rect class="o" x="150" y="270" width="500" height="50" rx="10" fill="#b9c3d0"/><path class="o" d="M150,270 L90,295 L150,320 Z" fill="#b9c3d0"/><rect class="o" x="440" y="270" width="210" height="50" rx="10" fill="#c0541e"/>' + ''.join(dot(450 + (i * 53) % 190, 280 + (i * 17) % 30, 5, '#8a3a12') for i in range(14)) + text(300, 360, 'Bright iron', 's') + text(545, 360, 'Rust', 's') + text(400, 100, 'Iron and air and water make rust', 't'))
M['term.22'] = wrap(box(200, 90, 400, 120, 'Rs 40', '#fff3c2', 't') + ''.join(f'<line x1="{100 + i * 3.5}" y1="330" x2="{100 + i * 3.5}" y2="{360 + (i % 5 == 0) * 20}" stroke="{INK}" stroke-width="2"/>' for i in range(200)) + arrow(400, 215, 400, 310) + text(400, 450, 'Spread over 200 uses: 20 paise each', 's'))
M['expl.1'] = wrap(tbl(('Steel', 'Paper', 'Clay', 'Plastic'), ('Light', 'Strong', 'Cheap', 'Lasts'), (('2', '5', '1', '5'), ('5', '1', '5', '1'), ('3', '3', '4', '4'), ('5', '3', '5', '3')), 'Scores for each need', 220, 120, 120, 80))
M['expl.12'] = wrap(''.join(box(150 + i * 80, 470 - i * 100, 500 - i * 80, 80, l, c, 't').replace('rx="12"', 'rx="12"') for i, (l, c) in enumerate((('Reduce', '#d8f0c8'), ('Reuse', '#cfe9f7'), ('Repair', '#fff3c2'), ('Recycle', '#ffe0b0')))) if False else ''.join(box(80 + i * 60, 470 - i * 105, 640 - i * 120, 80, l, c, 't') for i, (l, c) in enumerate((('Recycle', '#ffe0b0'), ('Repair', '#fff3c2'), ('Reuse', '#cfe9f7'), ('Reduce first', '#d8f0c8')))) + text(400, 60, 'Climb the ladder: try the top step first', 't')[:0] + text(400, 50, 'Waste ladder: the top step is best', 't'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    for k, v in M.items(): open(os.path.join(sys.argv[1], 'mat.' + k + '.svg'), 'w').write(v)
    print(len(o) + len(M), 'drawn')
