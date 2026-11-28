"""Code-drawn diagrams for the Insects L3 unit (flat style: bold dark outline, flat colour).
python3 app/build/drawings_py/insects_l3.py <out dir>   writes <key>.svg files; render to PNG with render_svg.js and
add with app/build/add_drawing.py."""
import math, os, sys
INK = '#1f2440'
CSS = ('.o{stroke:#1f2440;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.n{fill:none}'
       '.t{font:700 26px sans-serif;fill:#1f2440}.s{font:600 21px sans-serif;fill:#1f2440}.t,.s{paint-order:stroke;stroke:#fff6e0;stroke-width:6px;stroke-linejoin:round}')

def wrap(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600"><defs>'
            '<marker id="a" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#1f2440"/></marker>'
            f'</defs><style>{CSS}</style><rect width="800" height="600" fill="#fff6e0"/>{body}</svg>')

def el(cx, cy, rx, ry, f, rot=0, extra=''):
    return f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {cx} {cy})" {extra}/>'
def circ(cx, cy, r, f): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def dot(cx, cy, r, f=INK): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def line(pts, w=None, extra=''):
    col = extra.split('"')[1] if extra.startswith('stroke=') else None
    st = f' style="stroke-width:{w or 4}' + (f';stroke:{col}' if col else '') + '"' if (w or col) else ''
    extra = '' if col else extra
    return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}"{st} {extra}/>'
def poly(pts, f): return f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}"/>'
def text(x, y, s, c='t', anchor='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'
def g(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def arrow(x1, y1, x2, y2): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)"/>'
def curve(d): return f'<path class="o n" d="{d}" marker-end="url(#a)"/>'
def swatch(x, y, f, label):
    return circ(x, y, 13, f) + text(x + 24, y + 8, label, 's', 'start')
def leaf(cx, cy, rx, ry, rot=0, f='#5fae4a'):
    return el(cx, cy, rx, ry, f, rot) + f'<line class="o" x1="{cx - rx * .8}" y1="{cy}" x2="{cx + rx * .8}" y2="{cy}" transform="rotate({rot} {cx} {cy})" style="stroke-width:2.5"/>'

def ant(hc='#6b4a3a', tc='#6b4a3a', ac='#6b4a3a'):
    b = ''
    for sg in (-1, 1):
        for x, dx in ((-38, -30), (-20, 0), (0, 35)):
            b += line([(x, sg * 8), (x + dx * .5 - 10, sg * 48), (x + dx - 10, sg * 82)])
        b += line([(-108, sg * 10), (-140, sg * 40), (-175, sg * 28)])
    b += el(85, 0, 58, 38, ac) + el(-18, 0, 38, 22, tc) + el(-92, 0, 30, 26, hc)
    return b + dot(-100, -10, 4) + dot(-100, 10, 4)

def hopper(wings='full', body='#7bbf4e', back=None):
    back = back or body
    b = line([(-70, 18), (-95, 50), (-100, 72)]) + line([(-45, 20), (-55, 55), (-60, 74)])
    b += line([(60, -35), (125, 42), (142, 42)], 5)
    b += el(-100, 8, 25, 28, body) + el(-50, 0, 38, 24, body) + el(35, 5, 75, 20, back, 5)
    b += el(20, -12, 45, 13, '#5a9a3a', -30)
    if wings == 'full': b += el(32, -14, 82, 9, '#cfe8a8', 4)
    if wings == 'buds': b += el(-12, -18, 16, 7, '#cfe8a8', 20)
    b += dot(-108, 0, 6) + line([(-110, -18), (-140, -60)])
    return b

def egg_soil(cx, cy):
    b = f'<path class="o" d="M{cx-90},{cy+40} Q{cx},{cy-60} {cx+90},{cy+40} Z" fill="#a9794a"/>'
    for dx, dy in ((-30, 10), (-8, -5), (14, 12), (36, 4), (-14, 26), (20, 30)):
        b += el(cx + dx, cy + dy, 9, 14, '#fff1c9', 20)
    return b

def caterpillar(cx, cy, s=1, col='#6fbf4a', head='#e8743b'):
    b = ''
    for i in range(6): b += line([(cx - 60 * s + i * 24 * s, cy + 12 * s), (cx - 60 * s + i * 24 * s, cy + 26 * s)], 4)
    for i in range(7): b += circ(cx - 60 * s + i * 20 * s, cy, 17 * s, col)
    return b + circ(cx + 82 * s, cy - 2 * s, 17 * s, head) + dot(cx + 88 * s, cy - 6 * s, 3)

def butterfly(cx, cy, s=1):
    b = el(cx - 38 * s, cy - 28 * s, 42 * s, 30 * s, '#f28c28', -25) + el(cx + 38 * s, cy - 28 * s, 42 * s, 30 * s, '#f28c28', 25)
    b += el(cx - 30 * s, cy + 22 * s, 30 * s, 22 * s, '#e8593b', 25) + el(cx + 30 * s, cy + 22 * s, 30 * s, 22 * s, '#e8593b', -25)
    b += el(cx, cy, 7 * s, 38 * s, INK)
    return b + line([(cx, cy - 36 * s), (cx - 18 * s, cy - 66 * s)]) + line([(cx, cy - 36 * s), (cx + 18 * s, cy - 66 * s)])

def pupa(cx, cy, s=1):
    b = el(cx, cy, 22 * s, 48 * s, '#8b5a2b')
    for k in (-24, -8, 8, 24): b += line([(cx - 17 * s, cy + k * s), (cx + 17 * s, cy + k * s)], 2.5)
    return b

def cocoon(cx, cy, rx, ry, f='#fffdf5'):
    b = el(cx, cy, rx, ry, f)
    for k in (-.5, -.15, .2, .55):
        b += f'<path d="M{cx-rx*.9},{cy+ry*k} Q{cx},{cy+ry*k+18} {cx+rx*.9},{cy+ry*k}" fill="none" stroke="{INK}" stroke-width="2" opacity=".45"/>'
    return b

def cut_cocoon(cx, cy, rx=90, ry=140):
    b = el(cx, cy, rx, ry, '#fffdf5') + el(cx, cy, rx - 20, ry - 20, '#d9c9a3')
    b += pupa(cx, cy, (ry - 45) / 48)
    return b

out = {}
# term.0 ant
out['term.0'] = wrap(g(ant('#f4b942', '#e8743b', '#b5483a'), 430, 270, 1.5)
    + swatch(170, 520, '#f4b942', 'Head') + swatch(310, 520, '#e8743b', 'Thorax') + swatch(470, 520, '#b5483a', 'Abdomen')
    + text(400, 580, '3 body parts · 6 legs, all on the thorax', 's'))
# term.2 grasshopper with abdomen coloured
out['term.2'] = wrap(g(hopper('full', '#7bbf4e', '#f08a3c'), 400, 290, 2.2)
    + text(470, 530, 'Abdomen: the back part', 't') + line([(470, 500), (470, 365)], 3))
# term.19 nymph beside adult
out['term.19'] = wrap(g(hopper('buds'), 200, 300, 1.2) + g(hopper('full'), 600, 300, 1.2)
    + text(200, 520, 'Nymph', 't') + text(600, 520, 'Adult', 't')
    + text(200, 130, 'wing buds', 's') + line([(200, 140), (185, 262)], 3)
    + text(610, 130, 'wings', 's') + line([(610, 140), (620, 268)], 3))
# term.20 egg, nymph, adult
out['term.20'] = wrap(egg_soil(130, 280) + g(hopper('buds'), 390, 280, .75) + g(hopper('full'), 670, 280, .75)
    + arrow(228, 290, 278, 290) + arrow(505, 290, 555, 290)
    + text(130, 420, 'Egg', 't') + text(390, 420, 'Nymph', 't') + text(670, 420, 'Adult', 't'))
# term.18 egg, caterpillar, pupa, butterfly
xs = (95, 285, 490, 695)
out['term.18'] = wrap(
    leaf(95, 290, 70, 38, -10) + ''.join(el(78 + i * 14, 285 + (i % 2) * 8, 6, 9, '#fff1c9') for i in range(4))
    + caterpillar(285, 300, .95) + line([(490, 150), (490, 255)], 3) + pupa(490, 300) + butterfly(695, 300, 1.15)
    + arrow(165, 300, 205, 300) + arrow(395, 300, 455, 300) + arrow(525, 300, 580, 300)
    + text(95, 430, 'Egg', 't') + text(285, 430, 'Caterpillar', 't') + text(490, 430, 'Pupa', 't') + text(695, 430, 'Butterfly', 't'))
# term.28 honeycomb
def honey():
    b = ''; r = 50; w = math.sqrt(3) * r
    for row in range(5):
        for col in range(7):
            cx = 100 + col * w + (w / 2 if row % 2 else 0) + 46; cy = 80 + row * r * 1.5
            if col == 6 and row % 2: continue
            f = '#f2b01e' if row < 2 or (row in (2, 3) and col in (0, 1, 5, 6)) else '#fff1c9' if row in (2, 3) else '#f5deaa'
            pts = [(cx + r * math.sin(math.radians(60 * k)), cy - r * math.cos(math.radians(60 * k))) for k in range(6)]
            b += poly(pts, f)
            if f == '#fff1c9': b += el(cx, cy, 20, 13, '#ffffff', 20)
    return b
out['term.28'] = wrap(honey() + swatch(130, 530, '#f2b01e', 'Honey') + swatch(290, 530, '#fff1c9', 'Young bee (grub)') + swatch(560, 530, '#f5deaa', 'Empty cell'))
# term.41 graph
pts = [(150, 150), (230, 190), (310, 175), (400, 270), (490, 300), (580, 360), (660, 400)]
out['term.41'] = wrap(line([(110, 90), (110, 470), (730, 470)], 5) + line(pts, 7, 'stroke="#d7372b"')
    + ''.join(dot(x, y, 9, '#d7372b') for x, y in pts)
    + '<text class="s" transform="translate(60 280) rotate(-90)" text-anchor="middle">How many insects</text>'
    + text(420, 520, 'Years', 't') + arrow(560, 540, 700, 540))
# term.17 cocoon on twig
out['term.17'] = wrap(line([(60, 150), (400, 120), (740, 170)], 14, 'stroke="#7a5230"') + line([(400, 120), (400, 200)], 3)
    + cocoon(400, 320, 80, 125) + leaf(620, 215, 65, 28, 20) + text(400, 520, 'Cocoon', 't'))
# term.16 cocoon cut open
out['term.16'] = wrap(cut_cocoon(400, 300) + text(400, 530, 'Cocoon cut open: the pupa is inside', 't'))
# term.11 flower plain and as bee sees it
def flower(cx, cy, lines):
    b = ''
    for k in range(5):
        a = math.radians(72 * k - 90); px, py = cx + 62 * math.cos(a), cy + 62 * math.sin(a)
        b += el(px, py, 36, 56, '#f7d046', 72 * k)
    b += circ(cx, cy, 24, '#e8903b')
    if lines:
        for k in range(5):
            a = math.radians(72 * k - 90)
            for off in (-.25, 0, .25):
                aa = a + off * .5
                b += f'<line x1="{cx + 30 * math.cos(aa)}" y1="{cy + 30 * math.sin(aa)}" x2="{cx + 95 * math.cos(aa)}" y2="{cy + 95 * math.sin(aa)}" stroke="#4a2a7a" stroke-width="5" stroke-linecap="round"/>'
    return b
out['term.11'] = wrap(flower(200, 290, False) + flower(600, 290, True) + text(200, 470, 'As we see it', 't') + text(600, 470, 'As a bee sees it', 't'))
# term.33 aphids on a rose stem
def aphid(x, y, s):
    b = ''.join(line([(x + k * 7 * s, y + 6 * s), (x + k * 9 * s + (3 if k else 0) * s, y + 17 * s)], 2.5) for k in (-1, 0, 1))
    return b + el(x, y, 14 * s, 10 * s, '#7ccf45', 0) + line([(x - 12 * s, y - 4 * s), (x - 24 * s, y - 14 * s)], 2.5)
stem = line([(70, 520), (400, 300), (740, 90)], 22, 'stroke="#3f7d35"') + ''.join(poly([(x, y), (x + 14, y + 36), (x + 34, y + 16)], '#8b3a2b') for x, y in ((190, 410), (330, 330), (520, 215), (650, 140)))
aph = ''.join(aphid(80 + i * 27, 500 - i * 17.5 + (-24 if i % 2 else 24), 1.1 if i % 3 else .8) for i in range(24))
out['term.33'] = wrap(stem + aph + text(400, 580, 'Aphids on a rose stem', 't'))
# expl.9 silk cycle
sil = lambda cx, cy: ''.join(circ(cx - 45 + i * 18, cy, 15, '#f4efe0') for i in range(6)) + circ(cx + 60, cy - 2, 15, '#f4efe0') + dot(cx + 65, cy - 6, 3)
moth = lambda cx, cy: el(cx - 32, cy - 14, 36, 24, '#f4efe0', -20) + el(cx + 32, cy - 14, 36, 24, '#f4efe0', 20) + el(cx, cy + 6, 9, 30, '#e8dcc0') + line([(cx, cy - 20), (cx - 14, cy - 44)]) + line([(cx, cy - 20), (cx + 14, cy - 44)])
out['expl.9'] = wrap(
    leaf(400, 130, 85, 38, -8) + ''.join(el(370 + i * 20, 125 + (i % 2) * 10, 6, 9, '#fff1c9') for i in range(4)) + text(400, 60, 'Eggs on a mulberry leaf', 's')
    + leaf(650, 300, 70, 28, 0) + sil(640, 285) + text(650, 350, 'Silkworm', 's')
    + cut_cocoon(400, 470, 52, 80).replace('#fffdf5', '#f2b81e') + text(400, 585, 'Cocoon cut open: pupa inside', 's')
    + moth(150, 300) + text(150, 380, 'Moth', 's')
    + curve('M500 130 Q620 130 650 200') + curve('M690 380 Q660 470 520 480') + curve('M290 490 Q170 480 150 410') + curve('M120 230 Q160 140 290 130'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
