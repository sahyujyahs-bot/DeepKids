"""Code-drawn diagrams for sci.plants.flower-parts-and-sexes.L5: python3 app/build/drawings_py/flowers_l5.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK
from photosyn_l4 import path
from fairtests_l4 import box
RED, YEL, GRN, PNK = '#d7372b', '#f2b01e', '#4fa84a', '#e8527a'
def petals(n=5, r=95, f=RED, w=52):
    return ''.join(el(r * math.cos(a), r * math.sin(a), r, w, f, math.degrees(a)) for a in [2 * math.pi * i / n - math.pi / 2 for i in range(n)])
def top(x, y, s=1, f=RED, stam=True):
    b = petals(5, 70, f, 48) + circ(0, 0, 22, '#8a2a1a')
    if stam: b += ''.join(circ(24 * math.cos(a), 24 * math.sin(a), 6, YEL) for a in [i * .9 for i in range(7)])
    return g(b, x, y, s)
def stem(x, y0, y1): return line([(x, y0), (x, y1)], 10, f'stroke="{GRN}"')
def sepals(x, y, s=1): return g(''.join(el(0, 0, 14, 40, GRN, a).replace('cx="0"', f'cx="{k}"') for k, a in ((-26, 25), (0, 0), (26, -25))), x, y, s)
def side(x, y, s=1, cut=False, lab=False):
    b = '<path class="o" d="M-110,-150 Q-40,-20 -14,40 L14,40 Q40,-20 110,-150 Q0,-90 -110,-150 Z" fill="#e8527a"/>'
    b += f'<rect class="o" x="-10" y="-130" width="20" height="170" rx="8" fill="#fff0c0"/>' + ''.join(circ(sx, sy, 6, YEL) for sx, sy in ((-14, -100), (14, -90), (-14, -70), (14, -60), (-14, -40))) + ''.join(circ(sx, -150, 8, RED) for sx in (-14, 0, 14)) + line([(0, -125), (0, -150)], 5)
    b += f'<ellipse class="o" cx="0" cy="55" rx="30" ry="20" fill="{GRN}"/>' + ''.join(el(k, 70, 12, 36, GRN, a) for k, a in ((-30, 35), (30, -35)))
    return g(b, x, y, s)
def seed(x, y, r, f='#c9a36a'): return el(x, y, r, r * .65, f, -20)
o = {}
o['term.0'] = wrap(stem(300, 330, 560) + el(260, 460, 50, 18, GRN, -30) + top(300, 250, 1.5) + sepals(560, 470) .replace('<g', '<g') + g(el(0, 0, 26, 42, GRN) + el(0, 20, 14, 26, '#7ab648'), 560, 400) + text(300, 100, 'Flower', 't') + text(560, 330, 'Bud', 't'))
o['term.1'] = wrap(g(el(0, 0, 44, 90, GRN) + el(0, -10, 30, 76, '#7ab648'), 180, 300) + stem(180, 390, 560) + top(540, 280, 1.5) + stem(540, 380, 560) + text(180, 150, 'Closed bud', 't') + text(540, 100, 'Open flower', 't'))
o['term.3'] = wrap(top(260, 300, 1.4).replace(petals(5, 70, RED, 48), petals(4, 70, RED, 48)) + g(el(0, 0, 110, 48, RED, 30), 620, 330) + text(260, 500, 'Flower with a petal gone', 's') + text(620, 440, 'The petal', 's'))
anther = lambda x, y, s=1: g(line([(0, 0), (0, 90)], 9) + el(0, -6, 26, 18, YEL), x, y, s)
o['term.6'] = wrap(g(line([(0, 20), (0, 180)], 9, f'stroke="{INK}"') + el(0, 0, 50, 34, YEL), 400, 200, 1.6) + text(640, 450, 'Filament: the stalk', 't') + text(640, 180, 'Anther: holds pollen', 't')[:0] + text(400, 80, 'One stamen', 't'))
o['term.5'] = wrap('<rect class="o" x="360" y="120" width="80" height="340" rx="30" fill="#fff0c0"/>' + ''.join(circ(380 + (i * 37) % 40, 150 + i * 22, 9, YEL) for i in range(14)) + anther(600, 200, 2) + arrow(448, 250, 540, 250) + text(400, 70, 'Stamens on the tube', 't') + text(600, 480, 'One stamen, drawn large', 's'))
o['term.9'] = wrap(circ(400, 300, 200, '#fffdf5') + ''.join(circ(400 + 130 * math.cos(i * 2.4) * (i % 4 + 1) / 4 * 1.2, 300 + 130 * math.sin(i * 2.4) * (i % 4 + 1) / 4 * 1.2, 20, YEL) for i in range(18)) + text(400, 570, 'Pollen grains stuck on sticky tape, magnified', 's') + text(400, 60, 'Pollen close up', 't'))
o['term.10'] = wrap(circ(400, 300, 180, YEL) + circ(340, 300, 46, '#fff0c0') + circ(460, 300, 30, '#f4a46a') + text(340, 305, 'tube', 's')[:0] + text(400, 100, 'A pollen grain cut open', 't') + text(400, 540, 'Two small cells inside', 's'))
o['term.11'] = wrap(side(400, 330, 1.2) + text(400, 70, 'Carpel: the seed-making part', 't')[:0] + circ(400, 380, 36, '#7ab648').replace('class="o"', 'class="o"')[:0] + text(400, 70, 'Half a flower', 't') + text(620, 360, 'Carpel', 't') + arrow(590, 350, 430, 340))
carp = lambda x, y, s=1: g(''.join(circ(k, -130, 11, RED) for k in (-24, -12, 0, 12, 24)) + '<rect class="o" x="-7" y="-130" width="14" height="150" fill="#fff0c0"/>' + '<ellipse class="o" cx="0" cy="45" rx="48" ry="42" fill="#9bd16a"/>' + ''.join(circ(k, 50, 9, '#fff3c2') for k in (-20, 0, 20)), x, y, s)
o['expl.3'] = wrap(carp(400, 320, 1.7)[:0] + carp(260, 340, 1.4) + text(560, 150, 'Stigma pads', 't') + text(560, 290, 'Style', 't') + text(560, 450, 'Ovary with ovules', 't') + arrow(480, 160, 330, 210)[:0] + text(400, 60, 'A carpel on its own', 't'))
o['expl.15'] = wrap(''.join(g(*a) for a in ()) + g(top(0, 0, .6, '#9b5fd0'), 120, 220) + g(top(0, 0, .45, '#9b5fd0') + ''.join(el(30 * k, 60, 10, 20, '#9b5fd0', 30 * k) for k in (-1, 1)), 330, 220)[:0] + top(330, 220, .45, '#b58be0') + el(540, 240, 36, 44, GRN) + g(el(0, 0, 60, 90, '#5b2a7a') + el(0, -80, 60, 18, GRN), 700, 260) + ''.join(arrow(180 + i * 210, 230, 260 + i * 210, 230) for i in range(3)) + text(120, 360, 'Flower', 's') + text(330, 360, 'Petals fall', 's') + text(540, 360, 'Small swelling', 's') + text(700, 400, 'Brinjal', 's') + text(400, 80, 'From flower to fruit', 't'))
o['term.16'] = wrap(circ(400, 300, 200, '#c9d98a') + ''.join(g(el(0, 0, 80, 50, '#b8d26a').replace('#b8d26a', '#a8c456'), 400 + 0, 300, 1, 72 * i) for i in range(5)) .replace('<g', '<g') + ''.join(circ(400 + 90 * math.cos(math.radians(72 * i - 90)) * k, 300 + 90 * math.sin(math.radians(72 * i - 90)) * k, 9, '#5b7a2a') for i in range(5) for k in (.9, 1.3, 1.7)) + text(400, 70, 'A bhindi cut across', 't') + text(400, 560, 'Five chambers, seeds in rows', 's'))
o['term.17'] = wrap(el(400, 300, 150, 190, '#fff0c0') + circ(400, 300, 70, '#f4a46a') + text(400, 308, 'egg', 't') + text(400, 80, 'An ovule cut open', 't') + text(400, 540, 'One large egg cell inside', 's'))
o['term.18'] = wrap(side(400, 340, 1.3) + text(400, 70, 'Stamens and carpel in one flower', 't') + text(170, 330, 'Stamens', 't') + text(650, 300, 'Carpel', 't'))
o['term.20'] = wrap(stem(400, 150, 560) + ''.join(line([(400, 140), (400 + 40 * k, 60)], 5, 'stroke="#c9a36a"') for k in (-3, -2, -1, 0, 1, 2, 3)) + g(el(0, 0, 40, 95, '#f2d23c') + ''.join(line([(0, 60), (-20 + 8 * k, 140)], 3, 'stroke="#a78a2a"') for k in range(6)), 520, 400) + ''.join(el(400 + k * 90, 480, 90, 24, GRN, k * 15) for k in (-1, 1)) + text(400, 40, 'Tassel: pollen flowers', 't') + text(620, 330, 'Cob: seed flowers', 's'))
o['expl.9'] = wrap(stem(160, 200, 560) + ''.join(line([(160, 190), (160 + 40 * k, 120)], 5, 'stroke="#c9a36a"') for k in (-2, -1, 0, 1, 2)) + ''.join(dot(230 + i * 34, 140 + (i * 23) % 60, 6, YEL) for i in range(10)) + arrow(250, 220, 520, 260) + stem(620, 250, 560) + g(el(0, 0, 40, 95, '#f2d23c') + ''.join(line([(0, -20), (-30 + 12 * k, -80)], 3, 'stroke="#e8c15a"') for k in range(6)), 620, 330) + text(160, 80, 'Tassel', 't') + text(620, 180, 'Silk threads', 't') + text(400, 40, 'Pollen blows on the wind', 's'))
o['term.29'] = wrap('<rect class="o" x="320" y="160" width="160" height="40" rx="14" fill="#f9a8c0"/>' + circ(400, 160, 34, YEL) + '<rect class="o" x="345" y="196" width="110" height="260" fill="#fff0c0"/>' + line([(400, 190), (400, 410)], 6, 'stroke="#e8c15a"') + el(400, 470, 80, 60, '#9bd16a') + circ(400, 470, 28, '#fff3c2') + text(400, 100, 'A tube grows down', 't')[:0] + text(560, 160, 'Pollen grain on stigma', 's') + text(560, 330, 'Pollen tube', 's') + text(560, 480, 'Ovule', 's'))
o['term.30'] = wrap(el(400, 300, 200, 150, '#fff0c0') + circ(400, 340, 60, '#f4a46a') + circ(400, 235, 22, '#4a90d9') + line([(400, 120), (400, 215)], 7, 'stroke="#e8c15a"') + text(560, 250, 'Male cell', 's') + text(560, 360, 'Egg cell', 's') + text(400, 70, 'The two meet inside the ovule', 't'))
o['term.31'] = wrap(el(400, 300, 200, 130, '#c98a5a') + el(400, 300, 170, 100, '#fff3c2') + el(380, 310, 60, 36, '#9bd16a') + text(400, 100, 'A bean seed split open', 't') + text(400, 500, 'The embryo: a baby plant', 's'))
o['term.32'] = wrap(el(400, 300, 100, 190, '#f2e6c4', 0) + el(400, 440, 40, 32, '#9bd16a') + text(400, 80, 'A rice grain cut open', 't') + text(620, 300, 'White store of food', 's') + text(620, 450, 'Embryo', 's'))
o['term.35'] = wrap(circ(400, 300, 190, '#fff3c2') + ''.join(circ(400 + 55 * math.cos(i * 2.1), 300 + 55 * math.sin(i * 2.1), 7, '#3a2a1a') for i in range(6)) + text(400, 70, 'A banana cut across', 't') + text(400, 550, 'Tiny black specks: seeds that never grow', 's'))
o['expl.0'] = wrap(side(300, 320, 1.4) + text(640, 120, '1 Sepals', 't', 'start') + text(640, 200, '2 Petals', 't', 'start') + text(640, 280, '3 Stamen tube', 't', 'start') + text(640, 360, '4 Carpel', 't', 'start') + text(400, 50, 'Four rings of a flower', 't'))
o['expl.13'] = wrap('<rect class="o" x="300" y="130" width="200" height="30" rx="12" fill="#f9a8c0"/>' + circ(400, 120, 18, YEL) + '<rect class="o" x="350" y="160" width="100" height="270" fill="#fff0c0"/>' + line([(400, 140), (400, 400)], 7, 'stroke="#e8c15a"') + el(400, 470, 90, 50, '#9bd16a') + circ(400, 470, 22, '#fff3c2') + text(400, 60, 'Pollen tube reaches the ovule', 't'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
