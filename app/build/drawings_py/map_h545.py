"""Code-drawn set-up and spot pictures (batch h545) for Science units: tools, tables, plans, everyday objects.
Flat style: bold dark outline, flat colour. No people. Made-up schematics, not real places.
python3 app/build/drawings_py/map_h545.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
W, PAPER, WOOD, GREY, LG, RED, ORG, YEL, BLUE, GREEN, PINK, STEEL = '#ffffff', '#fffdf5', '#d9a766', '#9aa0b4', '#e3e6ee', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#f4a6c0', '#c9ced9'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def rect(x, y, w, h, fill, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def poly(ps, fill, sw=4, extra=''):
    st = '' if 'stroke=' in extra else f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"'
    return f'<polygon points="{pts(ps)}" fill="{fill}" {st} {extra}/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=4, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 18
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def lbl(x, y, s, size=20, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def table(x, y, widths, rh, rows, head=True, size=20):
    """rows: list of lists of strings; first row is header if head"""
    tw = sum(widths); s = rect(x, y, tw, rh * len(rows), PAPER, 6)
    for i, r in enumerate(rows):
        if head and i == 0: s += rect(x, y, tw, rh, '#e6f0d8', 6)
        cx = x
        for j, c in enumerate(r):
            s += lbl(cx + widths[j] / 2, y + i * rh + rh / 2 + size * .35, c, size, w=700 if head and i == 0 else 600)
            cx += widths[j]
    for i in range(1, len(rows)): s += ln(x, y + i * rh, x + tw, y + i * rh, INK, 2.5)
    cx = x
    for w in widths[:-1]: cx += w; s += ln(cx, y, cx, y + rh * len(rows), INK, 2.5)
    return s
def pencil(x, y, rot=0, L=150):
    b = rect(0, -9, L, 18, YEL, 0, 3.5) + poly([(L, -9), (L + 28, 0), (L, 9)], '#f2d6a8', 3.5) + poly([(L + 20, -3.5), (L + 28, 0), (L + 20, 3.5)], INK, 2) + rect(-18, -9, 18, 18, '#f4a6c0', 3, 3.5) + rect(0, -9, 14, 18, STEEL, 0, 3.5)
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def notebook(x, y, w, h):
    b = rect(x, y, w, h, PAPER, 8, 4)
    for k in range(int(h // 34)): b += ln(x + 14, y + 40 + k * 34, x + w - 14, y + 40 + k * 34, '#c8d4e8', 2) if y + 40 + k * 34 < y + h - 10 else ''
    return b + ln(x + 40, y + 6, x + 40, y + h - 6, '#e8593b', 2)
def strip(x, y, w, h, fill=PAPER, sw=3.5): return rect(x, y, w, h, fill, 3, sw)
def desk(): return rect(20, 470, 760, 110, '#e8c690', 8, 4)

U = 'sci.gravity.orbits.L4'
body = rect(40, 80, 720, 480, PAPER, 14, 5)
body += pth('M180,320 C180,215 290,205 400,205 C510,205 620,215 620,320 C620,425 510,435 400,435 C290,435 180,425 180,320Z', 'none', 5, 'stroke-dasharray="3 12" style="stroke:#8a4fb3"')
body += f'<polygon points="300,320 500,320 568,232" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>'
for x in (300, 500): body += circ(x, 320, 12, STEEL, 4) + circ(x, 320, 4, INK, 1)
body += pencil(650, 132, 130, 100)
body += T(300, 366, 'pin', 's') + T(500, 366, 'pin', 's') + T(400, 170, 'the oval it draws', 's') + T(400, 540, 'Loop of string round two pins', 's')
put(U, 'setup.a3.1', body + title('Pencil keeps the loop tight'))

# ===== city nature: card cone round torch, opening down =====
U = 'sci.habitats.city-nature.L3'
body = desk() + rect(120, 490, 560, 6, '#c99a5a', 0, 0)
# torch pointing down: head at top? torch held with head down inside cone
body += rect(350, 90, 100, 150, '#4aa3df', 12, 5) + rect(335, 235, 130, 40, STEEL, 6, 5)  # body, head
body += poly([(340, 275), (460, 275), (520, 470), (280, 470)], '#fff0c8', 5, 'fill-opacity=".85"')
body += ln(300, 360, 500, 360, '#c8b88a', 2, '8 6') + elp(400, 470, 120, 22, '#fff8de', 5)
body += f'<path d="M340,275 L460,275" stroke="{INK}" stroke-width="5"/>'
body += ln(398, 240, 402, 240, INK, 1) + circ(400, 160, 14, '#f6c744', 3)
body += arr(600, 300, 600, 440, RED, 6) + T(600, 270, 'opening', 's') + T(600, 295, 'points down', 's')
body += T(180, 330, 'card cone', 's') + ln(225, 340, 300, 370, INK, 3) + T(220, 140, 'torch', 's') + ln(255, 150, 345, 165, INK, 3)
put(U, 'setup.ch1.1', body + title('Cone round the torch'))

# ===== Sleep: score table =====
U = 'sci.health.sleep.L5'
rows = [['Path', 'Sea side', 'Hood name']] + [['', '', ''] for _ in range(5)]
body = table(90, 110, [200, 220, 200], 62, rows, True, 24) + pencil(640, 530, -20, 90) + T(400, 520, 'Fill in one row for each score', 's')
put(U, 'setup.ch1.2', body + title('Table of scores'))

# ===== a1.0 twelve strips and pencil =====
U = 'sci.how-we-know.science-and-right-wrong.L4'
body = desk()
for i in range(12): body += strip(60 + i * 56, 200, 42, 220, PAPER)
body += pencil(190, 520, 0, 260) + T(400, 150, 'Twelve paper strips in a row', 's')
put(U, 'setup.a1.0', body + title('Strips on the table'))

# ===== molecules ch1.0: eight snack packets and notebook =====
U = 'sci.life-chemistry.molecules-of-life.L5'
body = desk()
cols = [RED, YEL, BLUE, GREEN, ORG, '#8a4fb3', PINK, '#e8c690']
for i in range(8):
    x = 50 + (i % 4) * 100; y = 120 + (i // 4) * 170
    body += poly([(x, y + 4), (x + 4, y - 4), (x + 78, y - 4), (x + 82, y + 4), (x + 82, y + 130), (x, y + 130)], cols[i], 4)
    body += ln(x + 6, y + 6, x + 76, y + 6, INK, 2, '4 4') + circ(x + 41, y + 62, 18, W, 3)
body += notebook(470, 120, 290, 330) + T(615, 170, 'Notebook', 's') + pencil(520, 420, 0, 110)
put(U, 'setup.ch1.0', body + T(210, 530, 'Eight snack packets', 's') + title('Packets and notebook'))

# ===== lasers a4.1 pencil writing numbers in two rows =====
U = 'sci.light.lasers.L4'
body = notebook(80, 90, 640, 440)
body += lbl(130, 170, 'Odd places', 22, a='start', w=700) + lbl(130, 330, 'Even places', 22, a='start', w=700)
for i, n in enumerate('1 3 5 7 9'.split()): body += lbl(150 + i * 90, 220, n, 38, w=700)
for i, n in enumerate('2 4 6 8'.split()): body += lbl(150 + i * 90, 380, n, 38, w=700)
body += pencil(600, 500, -20, 90)
put(U, 'setup.a4.1', body + title('Two rows of numbers'))

import random
def star(x, y, r, fill=YEL, sw=3):
    ps = [(x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5)) for k in range(10)]
    return poly(ps, fill, sw)
def sun(x, y, r=34):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return rays + circ(x, y, r, '#ffd84a')
def phone(x, y, w=90, h=170, screen='#cfe6f5', rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, h, '#3b4260', 14, 4.5) + rect(8, 18, w - 16, h - 40, screen, 4, 2.5) + circ(w / 2, h - 11, 5, GREY, 1.5) + '</g>'
def bar_magnet(x, y, w=170, h=44, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w / 2, h, RED, 0, 4) + rect(w / 2, 0, w / 2, h, BLUE, 0, 4) + lbl(w / 4, h / 2 + 8, 'N', 22, W, w=800) + lbl(3 * w / 4, h / 2 + 8, 'S', 22, W, w=800) + '</g>'
def floor(): return rect(0, 500, 800, 100, '#e8c690', 0, 0) + ln(0, 500, 800, 500, INK, 4)

# ===== tyre with rainwater =====
U = 'sci.health.how-diseases-spread.L2'
body = rect(0, 400, 800, 200, '#cdbf9c', 0, 0) + ln(0, 400, 800, 400, INK, 3)
body += elp(400, 400, 290, 130, '#4a4f60', 5) + elp(400, 395, 205, 80, '#7fb7e6', 4) + elp(400, 388, 190, 70, '#9ccbee', 0)
for x, y, r in [(310, 395, 20), (365, 375, 160), (440, 400, 30), (500, 380, 190), (400, 420, 100), (330, 412, 240)]:
    body += f'<g transform="translate({x} {y}) rotate({r})"><path d="M0,0 q10,-14 20,0 t20,0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>' + circ(0, 0, 5, INK, 1) + '</g>'
for x, y in [(210, 150), (400, 110), (590, 160), (500, 210), (300, 230)]: body += poly([(x, y - 14), (x + 8, y + 4), (x - 8, y + 4)], '#7fb7e6', 3) + circ(x, y + 6, 8, '#7fb7e6', 3)
body += T(400, 575, 'Old tyre holding rainwater, small shapes wriggling', 's')
put(U, 'spot.3', body + title('Spot it: a tyre full of rain'))

# ===== stove with two pans =====
U = 'sci.health.safe-at-home.L2'
body = rect(120, 110, 560, 380, '#dfe3ec', 14, 5)
for x, y in [(240, 210), (560, 210), (240, 370), (560, 370)]: body += circ(x, y, 52, '#555b70', 4) + circ(x, y, 30, '#6b7288', 3)
body += rect(268, 198, 120, 24, '#8a4a2a', 8, 4) + circ(240, 210, 56, '#9aa0b4', 5) + circ(240, 210, 40, '#c9ced9', 3)
body += rect(548, 400, 24, 130, '#8a4a2a', 8, 4) + circ(560, 370, 56, '#9aa0b4', 5) + circ(560, 370, 40, '#c9ced9', 3)
body += T(250, 290, 'Handle turned in', 's') + T(400, 565, 'Handle sticking out over the front edge', 's') + arr(500, 535, 540, 515, INK, 3) if False else ''
body += T(240, 290, 'Handle turned in', 's') + T(560, 570, 'Handle sticking out', 's')
put(U, 'spot.3', body + title('Spot it: the stove, from above'))

# ===== safe touch sheet =====
U = 'sci.health.safe-touch.L2'
body = poly([(90, 90), (710, 90), (710, 570), (90, 570)], PAPER, 5)
body += lbl(400, 185, 'My body is mine', 54, INK, w=800)
body += pth('M215,205 q95,-14 190,0 t180,0', 'none', 5, f'style="stroke:{RED}"')
for k in range(5): body += ln(150, 280 + k * 50, 650, 280 + k * 50, '#c8d4e8', 3)
put(U, 'setup.p1.0', body + title('The big sheet'))

# ===== daylight shaft in dim room =====
U = 'sci.light.colour.L5'
body = rect(0, 0, 800, 600, '#2b2c4a', 0, 0) + poly([(0, 470), (800, 470), (800, 600), (0, 600)], '#3a3556', 0, 'stroke="none"') + ln(0, 470, 800, 470, '#171a33', 4)
body += poly([(110, 300), (260, 300), (590, 520), (330, 520)], '#fff2b0', 0, 'fill-opacity=".38" stroke="none"')
body += rect(110, 110, 150, 190, '#fff2b0', 4, 6) + ln(185, 110, 185, 300, INK, 4) + ln(110, 205, 260, 205, INK, 4)
rnd = random.Random(3)
for _ in range(60):
    t = rnd.random(); u = rnd.random(); ax, bx = 110 + 220 * t, 260 + 330 * t
    body += f'<circle cx="{ax + (bx - ax) * u:.0f}" cy="{300 + 220 * t:.0f}" r="{rnd.choice([2, 2.5, 3.5])}" fill="#fffbe0"/>'
LT = lambda s, c: T(400, 575 if c == 's' else 44, s, c).replace(f'class="{c}"', f'class="{c}" style="fill:#fff6e0;stroke:#2b2c4a"')
put(U, 'spot.0', body + LT('A beam of daylight in a dim room, dust specks glowing', 's') + LT('Spot it: the beam in the room', 't'))

# ===== road mirage =====
U = 'sci.light.refraction.L5'
body = rect(0, 0, 800, 250, '#bfe3f5', 0, 0) + sun(690, 90, 38) + rect(0, 250, 800, 350, '#e9d9a8', 0, 0) + ln(0, 250, 800, 250, INK, 3)
body += poly([(370, 250), (430, 250), (800, 600), (0, 600)], '#6b6f80', 4)
for y, w in [(300, 4), (360, 8), (440, 14), (540, 22)]: body += poly([(400 - w / 2, y), (400 + w / 2, y), (400 + w, y + 26 + w), (400 - w, y + 26 + w)], '#fff6e0', 0, 'stroke="none"')
body += pth('M300,330 q100,-10 200,0 q-10,16 -90,16 q-90,0 -110,-16Z', '#9ad0f0', 4, 'fill-opacity=".85"')
body += pth('M320,338 q20,-6 40,0 t40,0 t40,0 t40,0', 'none', 3, 'style="stroke:#fff"')
body += arr(590, 330, 520, 332, RED, 5) + T(660, 338, 'looks like water', 's') + T(400, 575, 'A hot road far ahead', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#6b6f80"')
put(U, 'spot.5', body + title('Spot it: water on the road'))

# ===== card at metro gate =====
U = 'sci.magnets.electricity-from-magnets.L4'
body = rect(0, 480, 800, 120, '#cfd3de', 0, 0) + ln(0, 480, 800, 480, INK, 4)
body += poly([(430, 480), (430, 250), (565, 275), (700, 250), (700, 480)], '#e6e9f2', 5) + poly([(430, 250), (565, 215), (700, 250), (565, 275)], '#c9ced9', 5)
body += circ(565, 245, 11, '#4ad37a', 3.5)
body += '<g transform="translate(240 300) rotate(-14)">' + rect(0, 0, 200, 126, BLUE, 12, 5) + rect(18, 22, 50, 38, YEL, 6, 3.5) + ln(18, 92, 150, 92, W, 5) + ln(18, 108, 110, 108, W, 5) + '</g>'
body += T(565, 160, 'green light', 's') + ln(565, 170, 565, 226, INK, 3) + T(300, 270, 'card', 's') + T(400, 570, 'A card held to the reader at a metro gate', 's')
put(U, 'spot.2', body + title('Spot it: tap the card'))

# ===== filings over paper on a magnet =====
U = 'sci.magnets.electromagnets.L4'
body = rect(0, 480, 800, 120, '#e8c690', 0, 0) + bar_magnet(220, 450, 360, 36) + poly([(150, 420), (650, 420), (690, 448), (110, 448)], PAPER, 4.5)
rnd = random.Random(9)
for _ in range(70):
    y = rnd.uniform(160, 405); sp = (y - 150) / 250; x = 400 + rnd.uniform(-1, 1) * (20 + 140 * sp); a = math.radians(rnd.uniform(0, 180))
    body += ln(round(x - 6 * math.cos(a)), round(y - 6 * math.sin(a)), round(x + 6 * math.cos(a)), round(y + 6 * math.sin(a)), INK, 3)
body += T(400, 130, 'iron filings sprinkled lightly from a pinch', 's') + T(130, 410, 'paper', 's') + T(400, 540, 'magnet under the paper', 's')
put(U, 'setup.a4.1', body + title('Sprinkle the filings'))

# ===== mixer grinder =====
U = 'sci.magnets.electromagnets.L5'
body = floor() + poly([(250, 500), (550, 500), (530, 330), (270, 330)], BLUE, 5) + rect(250, 480, 300, 20, '#2f78a8', 0, 4)
body += circ(330, 420, 22, LG, 4) + ln(330, 420, 340, 400, INK, 4) + rect(400, 405, 100, 32, PAPER, 4, 3.5) + lbl(450, 428, 'W', 22, w=800)
body += poly([(290, 330), (510, 330), (540, 130), (260, 130)], '#e8f4fb', 5) + rect(250, 100, 300, 34, LG, 10, 4.5)
body += poly([(370, 330), (430, 330), (420, 300), (380, 300)], STEEL, 4) + poly([(330, 285), (400, 262), (470, 285), (400, 300)], STEEL, 3.5)
body += T(650, 130, 'jar', 's') + ln(620, 138, 545, 170, INK, 3) + T(660, 395, 'label with', 's') + T(660, 420, 'the watts', 's') + ln(600, 418, 504, 421, INK, 3) + T(400, 570, 'A mixer-grinder in the kitchen', 's')
put(U, 'spot.1', body + title('Spot it: the mixer-grinder'))

# ===== strip over two stacked magnets =====
U = 'sci.magnets.electromagnets.L5'
body = floor() + bar_magnet(280, 400, 240, 50) + bar_magnet(280, 450, 240, 50)
d = 'M215,495 L215,350 C215,290 250,300 290,330 C330,350 470,350 510,330 C550,300 585,290 585,350 L585,495'
body += pth(d, 'none', 14) + pth(d, 'none', 8, 'style="stroke:#c9ced9"')
body += T(140, 280, 'long, narrow strip', 's') + T(400, 560, 'two magnets stacked, strip hanging loose over them', 's')
put(U, 'setup.ch1.1', body + title('A strip over the magnets'))

# ===== poles spot.3: whiteboard with magnets =====
U = 'sci.magnets.poles.L4'
body = rect(80, 90, 640, 400, W, 10, 6) + rect(80, 490, 640, 16, STEEL, 0, 4) + rect(100, 500, 600, 30, '#e8c690', 0, 0) if False else rect(80, 90, 640, 400, W, 10, 6) + rect(80, 490, 640, 18, STEEL, 0, 4)
for x, y, r, c in [(180, 130, -4, '#fff2b0'), (400, 140, 3, '#cfe9c4'), (560, 150, -3, '#f9d0d0')]:
    body += f'<g transform="translate({x} {y}) rotate({r})">' + rect(0, 0, 150, 190, c, 2, 3.5) + ''.join(ln(14, 40 + k * 26, 136, 40 + k * 26, '#8a8fa6', 3) for k in range(5)) + '</g>'
for x, y, c in [(255, 134, RED), (475, 144, BLUE), (635, 154, YEL), (180, 134, GREEN)]: body += circ(x, y, 16, c, 4) + circ(x, y, 5, W, 0)
body += T(400, 400, 'Round magnets hold the sheets up', 's') + T(400, 545, 'A whiteboard in a classroom', 's')
put(U, 'spot.3', body + title('Spot it: magnets on the board'))

# ===== poles spot.6: loudspeaker =====
U = 'sci.magnets.poles.L4'
body = poly([(150, 150), (650, 150), (650, 470), (150, 470)], '#e6e9f2', 5)
body += poly([(170, 170), (630, 170), (520, 330), (280, 330)], '#9aa0b4', 5) + poly([(280, 330), (520, 330), (520, 400), (280, 400)], '#4a4f60', 5, '') if False else ''
body += poly([(180, 190), (620, 190), (500, 330), (300, 330)], '#c9ced9', 5)
body += rect(300, 330, 200, 36, '#e8c690', 0, 4)
body += rect(290, 366, 70, 80, '#4a4f60', 6, 5) + rect(440, 366, 70, 80, '#4a4f60', 6, 5) + rect(372, 366, 56, 50, YEL, 0, 4) + lbl(522, 424, 'voice coil', 19, a='start') + ln(428, 392, 516, 418, INK, 3)
body += T(660, 190, 'cone', 's') + ln(640, 200, 590, 235, INK, 3) + T(170, 420, 'ring-shaped', 's') + T(170, 445, 'magnet', 's') + ln(235, 410, 288, 405, INK, 3)
body += T(400, 500, 'Loudspeaker cut open: cone at the front, magnet at the back', 's').replace('y="500"', 'y="525"')
put(U, 'spot.6', body + title('Spot it: inside a loudspeaker'))

# ===== microbes ch1.2: cap of water on print =====
U = 'sci.microorganisms.microbes-everywhere.L4'
body = rect(60, 80, 680, 440, PAPER, 8, 5)
for k in range(9): body += lbl(100, 135 + k * 42, 'the quick brown fox jumps over a lazy dog', 21, '#6b7288', 'start', 500)
body += circ(400, 310, 100, '#cfe9f7', 5, 'fill-opacity=".92"') + pth('M310,262 q40,-34 100,-30', 'none', 6, 'style="stroke:#fff"')
body += lbl(400, 300, 'quick', 52, w=800) + lbl(400, 358, 'brown', 52, w=800)
body += T(580, 200, 'clear bottle cap', 's') + ln(550, 210, 490, 250, INK, 3) + T(580, 232, 'with water', 's') + T(400, 555, 'A cap of water standing on a page of print', 's')
put(U, 'setup.ch1.2', body + title('Water drop lens'))

# ===== speed sign =====
U = 'sci.motion.speed.L2'
body = rect(0, 0, 800, 600, '#bfe3f5', 0, 0) + rect(0, 380, 800, 220, '#6b6f80', 0, 0) + rect(0, 340, 800, 40, '#9ad07a', 0, 0) + ln(0, 340, 800, 340, INK, 3)
for x in range(0, 800, 160): body += rect(x + 30, 490, 90, 14, '#fff6e0', 3, 0)
body += rect(395, 250, 14, 150, STEEL, 0, 4) + circ(402, 190, 84, W, 5) + f'<circle cx="402" cy="190" r="70" fill="none" stroke="{RED}" stroke-width="22"/>' + lbl(402, 213, '60', 64, w=800)
body += T(402, 570, 'A road sign by a highway', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#6b6f80"')
put(U, 'spot.3', body + title('Spot it: the number on the sign'))

# ===== speed L5: floor with two start lines and middle mark =====
U = 'sci.motion.speed.L5'
body = rect(60, 130, 680, 400, '#e8c690', 10, 5)
for x, c in [(150, BLUE), (650, RED)]: body += rect(x - 5, 205, 10, 305, c, 0, 0) + ln(x, 205, x, 510, INK, 3)
body += rect(396, 270, 8, 120, YEL, 0, 3.5)
body += arr(190, 330, 370, 330, BLUE, 5) + arr(610, 330, 430, 330, RED, 5)
body += T(150, 185, 'start line', 's') + T(650, 185, 'start line', 's') + T(400, 250, 'tape mark', 's') + T(400, 410, 'exact middle', 's') + T(400, 565, 'Floor seen from above', 's')
put(U, 'setup.ch1.0', body + title('Two lines, one middle'))

# ===== chance a2.0: slips in steel bowl =====
U = 'sci.order-chaos.chance.L4'
body = floor() + pth('M170,330 L630,330 C620,470 520,510 400,510 C280,510 180,470 170,330Z', STEEL, 5) + elp(400, 330, 230, 34, '#e3e6ee', 5) + elp(400, 336, 205, 26, '#aab0c0', 3)
rnd = random.Random(2)
for k, (x, y, r) in enumerate([(300, 320, -20), (360, 312, 15), (440, 318, -10), (500, 324, 25), (400, 335, 5), (330, 340, 30), (470, 342, -25)]):
    body += f'<g transform="translate({x} {y}) rotate({r})">' + rect(-20, -16, 40, 32, PAPER, 2, 3.5) + ln(-20, 0, 20, 0, '#c8d4e8', 2) + lbl(0, 9, str(k * 4 + 3), 15, w=800) + '</g>'
for x, y, r in [(340, 190, 25), (445, 150, -18), (395, 230, 8)]: body += f'<g transform="translate({x} {y}) rotate({r})">' + rect(-20, -16, 40, 32, PAPER, 2, 3.5) + lbl(0, 6, str(x % 29 + 1), 16, w=800) + '</g>'
body += arr(420, 175, 420, 280, INK, 4) if False else ''
body += T(660, 190, 'folded slips,', 's') + T(660, 215, 'numbered 1 to 30', 's') + T(400, 565, 'Thirty slips dropped into a steel bowl', 's')
put(U, 'setup.a2.0', body + title('Slips in the bowl'))

# ===== zero-sum notebook =====
U = 'sci.order-chaos.zero-sum.L4'
body = notebook(60, 90, 680, 440)
for i, (h, c) in enumerate([('Fixed pie', ORG), ('Win-win', GREEN), ('Lose-lose', RED)]):
    x = 100 + i * 210
    body += rect(x, 120, 190, 56, c, 8, 4) + lbl(x + 95, 157, h, 26, W if False else INK, w=800) + ln(x + 95, 190, x + 95, 500, '#c8d4e8', 3, '8 8')
put(U, 'setup.p1.0', body + title('Three headings'))

# ===== rocks a8.1: egg tray with three stones =====
U = 'sci.planet-earth.rocks.L4'
body = rect(60, 180, 680, 230, '#d9cdb4', 14, 5)
for r in range(2):
    for c in range(6):
        x, y = 120 + c * 112, 245 + r * 100
        body += elp(x, y, 42, 36, '#c4b699', 4) + elp(x, y + 4, 30, 24, '#b3a584', 0)
stones = [(0, 0, '#8a7a62', 'A'), (3, 0, '#c9a36a', 'B'), (5, 1, '#6f7686', 'C')]
for c, r, col, n in stones:
    x, y = 120 + c * 112, 245 + r * 100
    body += pth(f'M{x-30},{y+8} C{x-34},{y-18} {x-6},{y-30} {x+16},{y-24} C{x+38},{y-14} {x+34},{y+16} {x+8},{y+22} C{x-12},{y+26} {x-24},{y+22} {x-30},{y+8}Z', col, 4)
    body += f'<g transform="translate({x} {y+62}) rotate(-4)">' + rect(-22, -4, 44, 28, PAPER, 2, 3) + lbl(0, 17, n, 20, w=800) + '</g>' if r == 0 else ''
    body += f'<g transform="translate({x} {y-62}) rotate(4)">' + rect(-22, -4, 44, 28, PAPER, 2, 3) + lbl(0, 17, n, 20, w=800) + '</g>' if r == 1 else ''
body += T(400, 480, 'An egg tray: one stone in a cup, a paper label by each', 's')
put(U, 'setup.a8.1', body + title('Stones in the egg tray'))

# ===== celery in red water =====
U = 'sci.plants.inside-plants.L4'
body = floor() + cup(290, 330, 220, 210, '#e8f4fb', '#b0232f', .72) if False else floor()
body += poly([(300, 340), (500, 340), (470, 495), (330, 495)], '#b0232f', 0, 'stroke="none" fill-opacity=".9"')
body += pth('M385,500 L385,230', 'none', 20) + pth('M385,500 L385,230', 'none', 12, 'style="stroke:#a8d77a"') + pth('M372,500 L372,240 M398,500 L398,240', 'none', 2, 'style="stroke:#7fb85a"')
for dx, dy, r in [(-60, -50, -60), (60, -55, 60), (0, -80, 0), (-30, 20, -50), (35, 25, 50)]:
    body += f'<g transform="translate({385 + dx * .2} {235 + dy * .3}) rotate({r})">' + elp(0, -40, 26, 42, '#5fae4a', 4) + ln(0, -2, 0, -70, '#3f8a3a', 2.5) + '</g>'
body += poly([(290, 330), (510, 330), (475, 500), (325, 500)], 'none', 5) + ln(290, 330, 510, 330, INK, 5)
body += T(640, 430, 'dark red water', 's') + ln(560, 420, 480, 420, INK, 3) + T(160, 150, 'celery stalk', 's') + ln(160, 165, 360, 250, INK, 3) + T(400, 565, 'A clear cup of dark red water with a celery stalk', 's')
put(U, 'setup.a3.0', body + title('Celery in the cup'))

# ===== soil p1.3: two bottles over cups =====
U = 'sci.planet-earth.soil-and-crops.L5'
body = floor()
for x, shoots in ((70, True), (410, False)):
    body += f'<g transform="translate({x} 250) rotate(14)">' + rect(0, 0, 240, 110, '#e8f4fb', 22, 5) + rect(10, 40, 220, 64, '#7a5638', 14, 0) + poly([(240, 30), (290, 50), (290, 70), (240, 90)], '#e8f4fb', 5) + rect(290, 48, 14, 24, BLUE, 3, 3.5)
    if shoots:
        for k in range(5): body += ln(40 + k * 40, 42, 40 + k * 40, 8, '#3f8a3a', 5) + elp(40 + k * 40 - 8, 10, 12, 6, '#5fae4a', 3, -20) + elp(40 + k * 40 + 8, 14, 12, 6, '#5fae4a', 3, 20)
    body += '</g>'
    body += poly([(x + 270, 410), (x + 360, 410), (x + 345, 500), (x + 285, 500)], '#e8f4fb', 4.5)
body += T(190, 215, 'green shoots', 's') + T(530, 215, 'bare soil', 's') + T(400, 560, 'Each bottle tipped over its own cup', 's')
put(U, 'setup.p1.3', body + title('Two bottles, two cups'))

# ===== plant senses a2.0 / a2.2 =====
U = 'sci.plants.plant-senses.L4'
body = floor() + strip(330, 150, 56, 330, PAPER, 4) + strip(430, 270, 56, 210, PAPER, 4)
body += T(358, 125, 'longer', 's') + T(458, 245, 'shorter', 's') + T(400, 560, 'Two paper strips side by side', 's')
put(U, 'setup.a2.0', body + title('Two strips'))
body = floor() + strip(330, 150, 56, 330, PAPER, 4) + strip(430, 270, 56, 210, PAPER, 4)
body += sun(110, 300, 36) + arr(185, 360, 420, 360, RED, 6) + T(300, 330, 'light', 's') + T(458, 245, 'shorter', 's') + T(358, 125, 'longer', 's') + T(400, 560, 'Light comes from the side of the shorter strip', 's')
put(U, 'setup.a2.2', body + title('Light from the side'))

# ===== solar system cards in a row =====
U = 'sci.sky.birth-of-solar-system.L5'
names = [('Mercury', 12, '#a8a49c'), ('Venus', 20, '#e8c27a'), ('Earth', 21, '#4aa3df'), ('Mars', 15, '#d0674a'), ('Jupiter', 44, '#d9a066'), ('Saturn', 38, '#e8d08a'), ('Uranus', 28, '#8fd3d8'), ('Neptune', 27, '#4a6fd0')]
body = rect(10, 150, 780, 330, '#e8c690', 8, 4) if False else ''
body += circ(60, 300, 40, '#ffd84a', 4) + lbl(60, 365, 'Sun', 20, w=700)
for i, (n, r, c) in enumerate(names):
    x = 110 + i * 85
    body += rect(x, 190, 75, 220, PAPER, 8, 3.5) + circ(x + 37, 300, r * .9, c, 3.5) + f'<text transform="translate({x+37} 395) rotate(0)" text-anchor="middle" style="font:700 15px sans-serif;fill:{INK}">{n}</text>'
body += arr(110, 160, 740, 160, INK, 5) + T(140, 140, 'nearest to the Sun', 's', 'start') + T(740, 140, 'farthest', 's', 'end') + T(400, 520, 'Cards in a row, nearest to farthest from the Sun', 's')
body += T(400, 560, 'sizes not to scale', 's')
put(U, 'setup.a1.1', body + title('The cards in order'))

# ===== space station ring =====
U = 'sci.sky.exploring-space.L5'
body = rect(0, 0, 800, 600, '#1e1436', 0, 0)
rnd = random.Random(4)
for _ in range(50): body += circ(rnd.randint(10, 790), rnd.randint(60, 330), rnd.choice([1.5, 2, 2.5]), '#fff6e0', 0)
body += circ(400, 1010, 600, '#bfe3f5', 0, 'stroke="none"') if False else ''
body += f'<circle cx="400" cy="1080" r="700" fill="#2f6fb5" stroke="{INK}" stroke-width="5"/><circle cx="400" cy="1080" r="660" fill="#4aa3df"/>'
body += f'<path d="M180,389 A725,725 0 0 1 620,389" fill="none" stroke="#fff6e0" stroke-width="6" stroke-dasharray="3 12" stroke-linecap="round"/>'
body += f'<circle cx="400" cy="1080" r="618" fill="none" stroke="#fff6e0" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round" transform="translate(0 0)"/>' if False else ''
body += pth('M180,500 A700,700 0 0 1 620,500', 'none', 6, 'style="stroke:#f6c744" stroke-dasharray="4 14"') if False else ''
body += f'<g transform="translate(400 355)">' + rect(-50, -5, 100, 10, STEEL, 2, 3) + rect(-70, -22, 28, 44, '#f6c744', 2, 3.5) + rect(42, -22, 28, 44, '#f6c744', 2, 3.5) + rect(-14, -14, 28, 28, W, 4, 4) + '</g>'
body += T(400, 300, 'space station', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"') + ln(400, 310, 400, 328, '#fff6e0', 3)
body += T(400, 545, 'Earth\'s edge, with a thin ring just outside it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"') + T(400, 578, 'not to scale', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"')
put(U, 'setup.p1.1', body + T(400, 44, 'The ring just outside Earth', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1e1436"'))

# ===== calendar with moons =====
U = 'sci.sky.moon-phases.L3'
body = rect(100, 80, 600, 450, PAPER, 14, 5) + rect(100, 80, 600, 70, '#e6f0d8', 14, 5) + rect(100, 120, 600, 30, '#e6f0d8', 0, 0) + ln(100, 150, 700, 150, INK, 4)
for r in range(5):
    for c in range(7):
        n = r * 7 + c + 1
        if n > 31: continue
        x, y = 100 + c * 600 / 7, 150 + r * 76
        body += ln(x, y, x, y + 76, '#c8d4e8', 2) + ln(100, y, 700, y, '#c8d4e8', 2) + lbl(x + 8, y + 22, str(n), 15, '#6b7288', 'start', 600)
        if n in (3, 11, 18, 26): body += circ(x + 43, y + 48, 17, INK if n in (3, 26) else '#fff2b0', 3.5)
body += rect(100, 80, 600, 450, 'none', 14, 5) + T(400, 117, 'A calendar page', 's') + T(400, 570, 'Dark circles and bright circles on some dates', 's')
put(U, 'spot.0', body + title('Spot it: moons on the calendar'))

# ===== grid paper circles =====
U = 'sci.sky.other-worlds.L5'
body = rect(80, 90, 640, 440, PAPER, 8, 5)
for k in range(1, 16): body += ln(80 + k * 40, 90, 80 + k * 40, 530, '#b8d4e8', 2)
for k in range(1, 11): body += ln(80, 90 + k * 40, 720, 90 + k * 40, '#b8d4e8', 2)
body += circ(400, 310, 170, 'none', 6, f'stroke="{INK}"') if False else f'<circle cx="400" cy="310" r="170" fill="none" stroke="{INK}" stroke-width="6"/>' + circ(460, 340, 55, '#fff2b0', 5)
body += T(400, 570, 'A big circle on grid paper, a smaller circle inside', 's')
put(U, 'setup.a2.0', body + title('Circle inside a circle'))

# ===== three stars and a red star over skyline =====
U = 'sci.sky.stargazing.L3'
body = rect(0, 0, 800, 600, '#1e1436', 0, 0)
rnd = random.Random(8)
for _ in range(45): body += circ(rnd.randint(10, 790), rnd.randint(70, 420), rnd.choice([1.5, 2, 2.5]), '#fff6e0', 0)
for x in (300, 400, 500): body += star(x, 300, 20, '#fffbe0', 3)
body += star(330, 190, 26, '#e8593b', 3)
sk = [(0, 480), (0, 420), (60, 420), (60, 380), (130, 380), (130, 450), (190, 450), (190, 360), (250, 360), (250, 430), (330, 430), (330, 400), (400, 400), (400, 440), (470, 440), (470, 350), (540, 350), (540, 420), (620, 420), (620, 380), (700, 380), (700, 440), (800, 440), (800, 480)]
body += poly(sk + [(800, 600), (0, 600)], '#0e0a1e', 4)
for x, y in [(80, 400), (215, 380), (350, 450), (495, 370), (655, 400), (740, 460)]: body += rect(x, y, 14, 16, '#ffd84a', 0, 0)
body += T(560, 190, 'red star', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"') + ln(500, 190, 360, 190, '#fff6e0', 3) if False else ''
body += T(580, 200, 'a red star above', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"') + ln(480, 195, 365, 192, '#fff6e0', 3)
body += T(400, 345, 'three stars in a line', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"')
put(U, 'spot.2', body + T(400, 44, 'Spot it: stars over the city', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1e1436"'))

# ===== lamps with thin moon =====
U = 'sci.sky.sun-moon-stars.L2'
body = rect(0, 0, 800, 600, '#1e1436', 0, 0)
body += f'<path d="M560,110 A70,70 0 1 0 640,200 A56,56 0 1 1 560,110Z" fill="#fff2b0" stroke="{INK}" stroke-width="4"/>'
for x, y in [(90, 90), (220, 140), (340, 70), (150, 230), (450, 200), (720, 90), (700, 260), (60, 320)]: body += star(x, y, 9, '#fffbe0', 1)
body += rect(0, 440, 800, 160, '#8a6a4a', 0, 0) + rect(0, 440, 800, 20, '#a8825a', 0, 4)
for i in range(6):
    x = 90 + i * 124
    body += pth(f'M{x-42},{410} Q{x},{470} {x+42},{410}Z', '#d0674a', 4) + f'<path d="M{x},{410} C{x-18},{385} {x-6},{365} {x},{345} C{x+6},{365} {x+18},{385} {x},{410}Z" fill="#ffb02e" stroke="{INK}" stroke-width="3"/>' + f'<path d="M{x},{405} C{x-8},{392} {x-2},{380} {x},{372} C{x+2},{380} {x+8},{392} {x},{405}Z" fill="#fff2b0"/>'
body += T(400, 535, 'A row of lit lamps on a ledge', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#8a6a4a"') + T(400, 570, 'with a thin Moon in the sky behind', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#8a6a4a"')
put(U, 'spot.3', body + T(400, 44, 'Spot it: lamps and the Moon', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1e1436"'))

# ===== string with 30 knots =====
U = 'sci.sky.sun-moon-stars.L2'
body = ln(40, 320, 760, 320, '#a8825a', 7)
xs = [40 + k * 720 / 29 for k in range(30)]
for k, x in enumerate(xs): body += circ(round(x), 320, 7, '#c9a36a', 3)
cx = xs[11]
body += rect(round(cx) - 16, 270, 32, 70, STEEL, 6, 4) + ln(round(cx), 270, round(cx), 340, INK, 3)
body += lbl(round(cx), 245, 'clip on the 12th knot', 22) + arr(round(cx), 250, round(cx), 266, INK, 3) if False else T(round(cx), 235, 'clip on the 12th knot', 's')
body += T(40, 385, 'knot 1', 's', 'start') + T(760, 385, 'knot 30', 's', 'end') + T(400, 520, 'A string with 30 knots tied along it', 's')
put(U, 'setup.ch1.0', body + title('Knots on a string'))

# ===== sound: score sheet four rounds =====
U = 'sci.sound.adding-waves.L5'
rows = [['Round', 'Winner']] + [[str(i), ''] for i in range(1, 5)]
body = table(170, 110, [180, 280], 70, rows, True, 28)
put(U, 'setup.g1.2', body + T(400, 520, 'Put a mark for the winner of each round', 's') + title('Score sheet'))

# ===== sound-moves floor plan =====
U = 'sci.sound.sound-moves.L2'
body = rect(90, 100, 620, 400, '#f1e2b0', 8, 6) + rect(330, 490, 140, 16, '#fff6e0', 0, 4) + T(400, 535, 'door', 's')
for k, (x, y) in enumerate([(200, 300), (400, 300), (600, 300)], 1): body += star(x, y, 40, YEL, 4) + lbl(x, y + 78, f'Spot {k}', 24, w=700)
body += T(400, 170, 'A room, with three listening spots', 's') + T(400, 580, 'Plan seen from above', 's')
put(U, 'setup.p1.0', body + title('Plan of the room'))

# ===== phone volume bar =====
U = 'sci.sound.volume-and-pitch.L5'
body = rect(250, 60, 300, 500, '#3b4260', 36, 6) + rect(268, 100, 264, 420, '#fffdf5', 14, 3)
body += circ(400, 220, 60, '#8a4fb3', 5) + circ(400, 220, 14, W, 3) + T(400, 330, 'a song is playing', 's')
body += rect(300, 400, 200, 22, LG, 11, 4) + rect(300, 400, 100, 22, BLUE, 11, 0) + rect(300, 400, 200, 22, 'none', 11, 4) + circ(400, 411, 15, W, 4)
body += T(400, 460, 'volume bar half full', 's')
put(U, 'spot.7', body)

# ===== phone in steel tin =====
U = 'sci.sound.waves.L5'
body = floor() + rect(250, 330, 230, 170, STEEL, 10, 5) + rect(240, 305, 250, 36, '#aab0c0', 8, 5)
body += phone(310, 345, 60, 120, '#cfe6f5').replace('stroke="#1f2440"', 'stroke="#1f2440" stroke-dasharray="6 5"')
body += phone(600, 300, 100, 190, '#cfe6f5') + T(650, 270, 'helper\'s phone', 's') + T(365, 280, 'closed steel tin', 's') + T(380, 565, 'The helper phones the phone hidden in the tin', 's').replace('x="380"', 'x="400"')
body += pth('M590,330 C520,250 440,260 400,330', 'none', 4, 'stroke-dasharray="3 12"') + T(365, 520, 'phone inside', 's') if False else pth('M590,330 C520,250 460,270 430,320', 'none', 4, 'stroke-dasharray="3 12"')
put(U, 'setup.a2.1', body + title('Ringing inside a tin'))

# ===== time: cup with marks every 5 mm, stopwatch phone =====
U = 'sci.space-time.time.L4'
body = floor() + poly([(160, 150), (400, 150), (370, 500), (190, 500)], '#e8f4fb', 5)
for k in range(0, 14):
    y = 480 - k * 22
    if y < 170: break
    body += ln(190 + (500 - y) * .0 + 4, y, 232, y, INK, 3 if k % 2 else 3)
body += T(300, 120, 'marks every 5 millimetres', 's') + T(130, 420, 'lower cup', 's') if False else T(300, 120, 'marks every 5 millimetres on the cup', 's')
body += phone(520, 190, 150, 260, '#fffdf5') + lbl(595, 330, '00:00', 34, w=800) + T(595, 480, 'phone stopwatch', 's') + T(300, 560, 'Lower cup, with its marks', 's').replace('x="300"', 'x="400"')
put(U, 'setup.ch1.1', body + title('Marks and a stopwatch'))

# ===== dissolving a2.1: chromatography strip =====
U = 'sci.states.dissolving.L5'
body = rect(300, 90, 120, 400, PAPER, 4, 5)
body += rect(300, 200, 120, 40, BLUE, 0, 0) + rect(300, 250, 120, 40, RED, 0, 0) + rect(300, 300, 120, 40, YEL, 0, 0) + rect(300, 90, 120, 400, 'none', 4, 5)
body += circ(360, 440, 12, INK, 2) + T(520, 450, 'the dot', 's') + ln(480, 446, 380, 442, INK, 3)
body += T(520, 220, 'blue band', 's') + T(520, 270, 'red band', 's') + T(520, 320, 'yellow band', 's') + T(180, 440, 'start', 's') + T(400, 560, 'The paper strip, with bands above the dot', 's')
put(U, 'setup.a2.1', body + title('Bands above the dot'))
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
