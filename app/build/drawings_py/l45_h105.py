"""Code-drawn diagrams for Science units: rhythms of nature L5, time zones L5, cycles and decomposers L5, food chains L5,
how ecosystems change L5, interdependence L5, levels of life L5.
python3 app/build/drawings_py/l45_h105.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
D, Z, C, F, E, I, L = ('sci.day-night-seasons.rhythms-of-nature.L5', 'sci.day-night-seasons.time-zones.L5',
                       'sci.ecology.cycles-and-decomposers.L5', 'sci.ecology.food-chains.L5',
                       'sci.ecology.how-ecosystems-change.L5', 'sci.ecology.interdependence.L5', 'sci.ecology.levels-of-life.L5')
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN, DGREEN, PURP = ('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28',
    '#bfe3f5', '#c9ced8', '#a9794a', '#4e8f3a', '#8a5cc4')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None):
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def W(x, y, s): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:600 21px sans-serif;fill:#fff6e0">{s}</text>'
def title(s): return T(400, 52, s, 't')
def pl(d, col, w): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, n, amp, wlen, ph=0): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(n) + 1, 6)]
def ground(y, f='#c9b17a'): return rect(-10, y, 820, 620 - y, f, 0)
def sunray(x, y, r=36):
    return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5)
                   for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def earth(x, y, r):
    return (circ(x, y, r, BLUE) + path(f'M{x-r*.5},{y-r*.5} q{r*.4},-{r*.2} {r*.6},{r*.1} q-{r*.1},{r*.4} -{r*.5},{r*.4}Z', GREEN)
            + path(f'M{x+r*.1},{y+r*.2} q{r*.5},-{r*.1} {r*.5},{r*.3} q-{r*.1},{r*.35} -{r*.45},{r*.25}Z', GREEN))
def flat(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def tree(x, y, s=1, f=DGREEN):
    return g(rect(-7, -10, 14, 50, BROWN, 3) + circ(0, -34, 32, f), x, y, s)
def bush(x, y, s=1): return g(circ(-18, 0, 20, GREEN) + circ(18, 0, 20, GREEN) + circ(0, -14, 22, '#8fc95a'), x, y, s)
def tumbler(x, y, w, h, lv=.6, lc=SKY, cloth=None):
    b = path(f'M{x+3},{y+h*(1-lv)} L{x+w-3},{y+h*(1-lv)} L{x+w-10},{y+h-4} L{x+10},{y+h-4}Z', lc, 2)
    b += f'<path class="o n" d="M{x},{y} L{x+10},{y+h} L{x+w-10},{y+h} L{x+w},{y}"/>'
    return b + (rect(x + 4, y + h * .25, w - 8, h * .6, cloth, 4) if cloth else '')
def cup(x, y, w, h, f='#fff'): return path(f'M{x},{y} L{x+8},{y+h} L{x+w-8},{y+h} L{x+w},{y}Z', f)
def drop(x, y, s=1): return g(path('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', BLUE), x, y, s)
def clock(x, y, r=36): return circ(x, y, r, '#fff') + thin(x, y, x, y - r + 10, INK, 4) + thin(x, y, x + r - 14, y + 6, INK, 4) + dot(x, y, 4)
def bottle(x, y, w, h, fill=None, lv=.5):
    return (path(f'M{x},{y} L{x},{y+h} Q{x},{y+h+8} {x+10},{y+h+8} L{x+w-10},{y+h+8} Q{x+w},{y+h+8} {x+w},{y+h} L{x+w},{y}', '#eaf6ff')
            + (rect(x + 3, y + h * (1 - lv), w - 6, h * lv + 3, fill, 3) if fill else ''))

# ---------- rhythms of nature ----------
put(D, 'term.0', wl(sine(60, 300, 680, 90, 170), RED, 8) + thin(60, 300, 740, 300, GREY, 3) + T(400, 520, 'the same shape, again and again', 's') + title('A rhythm'))
put(D, 'term.1', circ(220, 320, 100, '#fff') + rect(200, 190, 40, 28, STEEL, 6) + thin(220, 320, 220, 250, INK, 6) + thin(220, 320, 270, 345, RED, 6) + dot(220, 320, 8)
    + wl(sine(380, 330, 340, 70, 170), BLUE, 8) + thin(380, 410, 550, 410, INK, 4) + thin(380, 400, 380, 420, INK, 4) + thin(550, 400, 550, 420, INK, 4)
    + T(465, 450, 'one cycle', 's') + T(220, 470, 'timer', 's') + title('How long is one wave?'))
def shore(x, level, label):
    sand = poly([(x, 230), (x + 360, 430), (x + 360, 440), (x, 440)], '#e8d29a')
    return (rect(x, 130, 360, 310, '#cfeaf5', 0) + rect(x, level, 360, 440 - level, '#4aa3df', 0) + sand + thin(x, level, x + 360, level, INK, 3)
            + T(x + 180, 480, label, 's') + rect(x, 130, 360, 310, 'none', 0))
put(D, 'term.2', shore(30, 310, 'high tide') + shore(410, 390, 'low tide') + title('The sea comes and goes'))
def moon(x, y, r, k, label):
    b = circ(x, y, r, '#3a4468')
    if k == 0: b += circ(x, y, r, '#3a4468')
    elif k == 1: b += f'<path class="o" d="M{x},{y-r} A{r},{r} 0 0 1 {x},{y+r} A{r*.5},{r} 0 0 0 {x},{y-r}Z" fill="#ffe9a0"/>'
    elif k == 2: b += f'<path class="o" d="M{x},{y-r} A{r},{r} 0 0 1 {x},{y+r}Z" fill="#ffe9a0"/>'
    else: b = circ(x, y, r, '#ffe9a0')
    return b + T(x, y + r + 40, label, 's')
put(D, 'term.3', ''.join(moon(130 + i * 180, 290, 70, i, l) for i, l in enumerate(('new', 'crescent', 'half', 'full'))) + title('Moon, about a month'))
def helix(x0, y0, L, amp, wlen, rungs=True):
    a, b = sine(x0, y0, L, amp, wlen), sine(x0, y0, L, -amp, wlen)
    r = ''.join(thin(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen), x0 + i, y0 - amp * math.sin(2 * math.pi * i / wlen), ORG, 5) for i in range(15, int(L), 28)) if rungs else ''
    return r + wl(a, BLUE, 8) + wl(b, RED, 8)
put(D, 'term.14', helix(80, 300, 640, 100, 280) + T(400, 520, 'two strands, joined by rungs', 's') + title('A twisted ladder'))
put(D, 'term.33', path('M-20,560 Q200,230 420,330 Q600,400 820,300 L820,620 L-20,620Z', '#9ccf6a') + ''.join(circ(x, y, 11, '#5b7be0') for x, y in (
    (110, 470), (190, 420), (250, 500), (300, 390), (340, 450), (400, 500), (430, 420), (480, 470), (540, 420), (580, 500), (640, 440), (700, 380), (740, 470), (160, 540), (330, 550), (520, 550), (660, 540)))
    + T(400, 150, 'kurinji, once in twelve years', 's') + title('Hill of blue flowers'))
put(D, 'term.40', rect(240, 170, 320, 320, '#3a3f55', 12) + rect(270, 200, 260, 260, '#1b1f33', 8) + rect(380, 400, 40, 60, BROWN, 6) + pl('M400,400 L400,310', GREEN, 8)
    + el(370, 330, 28, 12, GREEN, -25) + el(430, 300, 28, 12, GREEN, 25) + T(400, 530, 'a plant in a box with no light', 's') + title('A dark box'))
put(D, 'term.41', rect(250, 130, 300, 18, BROWN, 6) + thin(400, 148, 280, 400, INK, 4) + circ(280, 400, 36, RED) + thin(400, 148, 400, 436, GREY, 2) + thin(400, 148, 520, 400, GREY, 2) + circ(520, 400, 36, '#f0b1a4') + circ(400, 436, 36, '#f0b1a4')
    + curve('M300,470 Q400,520 500,470') + T(400, 560, 'swings back and forth', 's') + title('A pendulum'))
def compass(x, y, r=70): return circ(x, y, r, '#fff') + path(f'M{x},{y-r+12} L{x+12},{y} L{x-12},{y}Z', RED) + path(f'M{x},{y+r-12} L{x+12},{y} L{x-12},{y}Z', BLUE) + dot(x, y, 5)
def barmag(x, y, w=240, h=70): return rect(x, y, w / 2, h, RED, 4) + rect(x + w / 2, y, w / 2, h, BLUE, 4) + T(x + w / 4, y + 46, 'N', 't') + T(x + 3 * w / 4, y + 46, 'S', 't')
put(D, 'term.47', barmag(110, 280) + compass(600, 315, 75) + T(600, 430, 'needle follows the magnet', 's') + T(230, 400, 'bar magnet', 's') + title('A compass and a magnet'))
put(D, 'setup.e1.2', rect(120, 110, 560, 400, '#fff', 12) + ''.join(thin(120, 190 + k * 80, 680, 190 + k * 80, INK, 3) for k in range(4)) + ''.join(thin(300 + k * 125, 110, 300 + k * 125, 510, INK, 3) for k in range(3))
    + ''.join(T(362 + k * 125, 160, f'Day {k + 1}', 's') for k in range(3)) + ''.join(T(210, 242 + k * 80, l, 's') for k, l in enumerate(('Morning', 'Noon', 'Evening', 'Night'))) + T(400, 560, 'four times, three days', 's'))
put(D, 'setup.e1.3', thin(120, 480, 120, 120, INK, 5) + thin(120, 480, 700, 480, INK, 5) + wl([(120 + i, 400 - 150 * math.sin(math.pi * i / 580)) for i in range(0, 581, 12)], RED, 7)
    + T(410, 540, 'time', 't') + T(78, 130, 'value', 's') + title('A rise and a fall'))

# ---------- time zones ----------
def orange(x, y, r):
    return (thin(x, y - r - 50, x, y + r + 50, STEEL, 7) + circ(x, y, r, ORG) + thin(x, y - r - 50, x, y + r + 50, STEEL, 7)
            + curve(f'M{x+r+30},{y-40} Q{x+r+70},{y} {x+r+30},{y+40}'))
put(Z, 'term.1', orange(400, 310, 130) + T(400, 530, 'a needle for an axis', 's') + title('Spin on a needle'))
put(Z, 'expl.0', orange(400, 310, 130) + T(400, 100, 'North Pole', 's') + T(400, 570, 'South Pole', 's') + title('Earth spins on its axis'))
put(Z, 'term.8', circ(400, 310, 170, '#fff') + f'<path class="o" d="M400,310 L400,140 A170,170 0 0 1 570,310Z" fill="{YEL}"/>' + T(450, 250, '90°', 't') + thin(400, 310, 570, 310, INK, 4) + title('A quarter turn'))
put(Z, 'term.14', ground(450) + sunray(400, 130, 40) + rect(388, 220, 24, 230, BROWN, 4) + el(400, 452, 30, 7, '#7a6a48') + T(560, 500, 'tiny shadow at noon', 's') + title('A pole at midday'))
def globe(x, y, r, n=5):
    b = circ(x, y, r, ORG) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r*k/n:.0f}" ry="{r}" fill="none" stroke="{INK}" stroke-width="3"/>' for k in range(1, n))
    return b + thin(x, y - r - 30, x, y + r + 30, STEEL, 6)
put(Z, 'term.19', globe(400, 310, 170, 4) + T(400, 80, 'North', 's') + T(400, 575, 'South', 's') + title('Lines from pole to pole'))
put(Z, 'term.38', sunray(90, 300, 40) + ''.join(arrow(150, 240 + k * 60, 215, 240 + k * 60) for k in range(2)) + earth(260, 300, 55) + circ(520, 300, 140, '#7a7f9a').replace('class="o"', 'class="o" opacity=".5" stroke-dasharray="10 8"')
    + circ(650, 300, 80, '#ffe9a0') + '<path d="M650,220 A80,80 0 0 0 650,380Z" fill="#3a4468" opacity=".6"/>' + T(520, 520, "Earth's shadow", 's') + T(690, 190, 'Moon', 's'))
put(Z, 'term.48', barmag(90, 260, 200, 70) + arrow(310, 295, 380, 295) + g(rect(-8, -70, 16, 140, STEEL, 4) + el(0, -70, 24, 8, STEEL), 440, 295, 1, 90) + T(300, 420, 'a magnet pulls an iron nail', 's') + title('Attraction'))
put(Z, 'term.49', rect(0, 0, 800, 600, '#1d2240', 0) + poly([(60, 250), (60, 350), (740, 480), (740, 120)], '#fff2b0').replace('class="o"', 'class="o" style="stroke:none"')+ ''.join(dot(130 + (k * 97) % 560, 240 + (k * 53) % 120, 4, '#8a7a40') for k in range(22)))
put(Z, 'term.50', rect(60, 260, 130, 80, GREY, 14) + poly([(190, 275), (190, 325), (400, 450), (400, 150)], '#fff2b0').replace('class="o"', 'class="o" opacity=".6"') + circ(500, 300, 110, '#3a4468') + f'<path class="o" d="M500,190 A110,110 0 0 0 500,410Z" fill="#ffe9a0"/>' + T(500, 500, 'half is lit', 's') + title('Light on a ball'))
def ball_dots(x, y, r):
    return circ(x, y, r, '#f4a6b8') + rect(x - r, y - 14, 2 * r, 28, '#fff', 0).replace('rx="0"', 'rx="0" stroke-width="3"') + ''.join(dot(x - r * .75 + k * r * .3, y, 7, RED) + T(x - r * .75 + k * r * .3, y + 52, 'ABCDEF'[k], 's') for k in range(6))
put(Z, 'setup.e2.0', circ(400, 300, 170, '#9fd0f0') + rect(230, 280, 340, 40, '#fff', 0) + ''.join(dot(260 + k * 56, 300, 11, RED) + T(260 + k * 56, 355, 'ABCDEF'[k], 's') for k in range(6)) + title('Six dots on the equator'))
put(Z, 'setup.e2.2', rect(40, 250, 90, 100, YEL, 12) + poly([(130, 270), (130, 330), (310, 480), (310, 120)], '#fff2b0').replace('class="o"', 'class="o" opacity=".5"') + circ(480, 300, 150, '#9fd0f0') + rect(340, 282, 280, 36, '#fff', 0) + ''.join(dot(370 + k * 46, 300, 10, RED) for k in range(6))
    + curve('M560,140 Q640,170 650,250') + T(400, 540, 'dots enter the light, then leave it', 's') + title('Turn the ball slowly'))

# ---------- cycles and decomposers ----------
def jars(x, w, h, label): return path(f'M{x},{600-90-h} L{x},{510} L{x+w},{510} L{x+w},{600-90-h}', '#eaf6ff') + rect(x - 4, 600 - 90 - h - 14, w + 8, 16, STEEL, 4) + T(x + w / 2, 560, label, 's')
put(C, 'expl.2', jars(40, 70, 40, 'air') + jars(150, 60, 22, 'plants') + jars(250, 110, 90, 'soil') + jars(400, 160, 200, 'sea') + jars(600, 160, 330, 'rock') + T(400, 100, 'Carbon stored in each place, small to huge', 's') + title('Many jars of carbon'))
def waste3(f): return ''.join(bottle(120 + k * 230, 180, 120, 240, f[k], .6) for k in range(3))
put(C, 'setup.e1.0', ground(470, '#d9c9a0') + waste3(('#c9a56a', '#9bc45a', '#b3b36a')) + ''.join(thin(115 + k * 230, 252, 245 + k * 230, 252, RED, 4) for k in range(3)) + ''.join(T(180 + k * 230, 520, l, 's') for k, l in enumerate(('paper, leaves', 'peels', 'mixed'))) + title('Same height in three bottles'))
put(C, 'setup.e1.1', ground(470, '#d9c9a0') + waste3(('#c9a56a', '#9bc45a', '#b3b36a')) + ''.join(rect(110 + k * 230, 160, 140, 36, '#f4f0e6', 6) + thin(120 + k * 230, 225, 240 + k * 230, 225, RED, 4) + thin(110 + k * 230, 180, 250 + k * 230, 180, ORG, 6) for k in range(3)) + T(400, 540, 'cotton cloth, rubber band, a mark at the top of the waste', 's'))
def bowl(x, y, w, f): return path(f'M{x-w/2},{y} Q{x-w/2},{y+w*.55} {x},{y+w*.55} Q{x+w/2},{y+w*.55} {x+w/2},{y}Z', STEEL) + el(x, y, w / 2, 14, f)
put(C, 'setup.e2.0', ground(470, '#d9c9a0') + bowl(330, 330, 260, '#6a4fa8') + ''.join(el(280 + k * 40, 330 + (k % 2) * 8, 26, 10, '#b34a8c', k * 20 - 30) for k in range(4)) + circ(640, 300, 60, '#fff') + thin(600, 300, 680, 300, STEEL, 3) + thin(640, 260, 640, 340, STEEL, 3) + rect(690, 300, 70, 12, STEEL, 4)
    + T(330, 530, 'hot water, cabbage', 's') + T(640, 400, 'strainer', 's') + title('Purple cabbage water'))
put(C, 'setup.e2.2', ground(470, '#fff') + ''.join(tumbler(70 + k * 170, 280, 130, 190, .75, c) for k, c in enumerate(('#6f6bd0', '#8a63c4', '#d77bb0'))) + ''.join(T(135 + k * 170, 520, l, 's') for k, l in enumerate(('plain', 'a little more', 'pink-purple'))) + rect(610, 260, 70, 210, '#7fd0b0', 14) + rect(630, 215, 30, 50, STEEL, 4) + T(645, 520, 'soda water', 's') + title('Compare the colours'))
put(C, 'expl.9', path('M240,180 Q200,300 250,480 L550,480 Q600,300 560,180Z', '#c9663a') + el(400, 180, 160, 22, '#8a4a1e') + flat(266, 190, 268, 80, '#c9a56a') + flat(266, 270, 268, 80, '#9bc45a') + flat(266, 350, 268, 130, '#4a2f1e')
    + ''.join(dot(222 + (k % 2) * 6 + k * 3, 240 + k * 55, 7) for k in range(4)) + ''.join(dot(578 - (k % 2) * 6 - k * 3, 240 + k * 55, 7) for k in range(4)) + T(400, 240, 'dry leaves', 's') + T(400, 318, 'peels', 's') + T(400, 425, 'dark compost', 's') + T(660, 330, 'air holes', 's') + title('A compost pot'))

# ---------- food chains ----------
put(F, 'expl.5', rect(100, 40, 120, 12, STEEL, 4) + rect(100, 52, 36, 18, STEEL, 4) + thin(118, 70, 118, 120, BLUE, 8) + bottle(60, 130, 130, 330, BLUE, .62) + thin(60, 270, 190, 270, RED, 4)
    + wl([(190, 420), (260, 424), (330, 440), (380, 480), (420, 540)], BLUE, 8) + T(480, 250, 'tap fills it at a steady rate', 's') + T(500, 340, 'water leaves through the hole', 's') + T(500, 400, 'the level stays at the mark', 's') + ground(540, '#c9b17a'))
# ---------- how ecosystems change ----------
def stage(x, y, w, h, k, s=1):
    b = rect(x, y, w, h, '#cfeaf5', 0) + rect(x, y + h * .6, w, h * .4, '#a9885a' if k == 0 else '#8fc95a', 0)
    c = x + w / 2
    if k == 1: b += ''.join(thin(c - 40 + j * 20, y + h * .85, c - 40 + j * 20 + (j % 2 * 6 - 3), y + h * .7, DGREEN, 4) for j in range(5))
    if k == 2: b += bush(c - 28, y + h * .72, .8) + bush(c + 30, y + h * .8, .8)
    if k == 3: b += tree(c - 30, y + h * .7, .8, '#8fc95a') + bush(c + 36, y + h * .84, .7)
    if k == 4: b += tree(c - 38, y + h * .66, 1.1) + tree(c + 30, y + h * .62, 1.2)
    return b
for key, n, names, ttl in (('term.2', 4, ('bare', 'weeds', 'bushes', 'trees'), 'The same field, year after year'), ('expl.1', 5, ('bare', 'grass', 'shrubs', 'sun trees', 'tall trees'), 'Five ages of one place')):
    w = 740 // n - 10
    put(E, key, ''.join(stage(30 + i * (w + 10), 150, w, 280, i + (5 - n)) + T(30 + i * (w + 10) + w / 2, 470, names[i], 's') for i in range(n)) + ''.join(arrow(30 + (i + 1) * (w + 10) - 18, 520, 30 + (i + 1) * (w + 10) + 6, 520) for i in range(n - 1)) + title(ttl))
QC = ('#bfe08f', '#8fc95a', '#5aa63e', '#2f6f2a')
QL = ('1 year', '10 years', '40 years', '300 years')
cells = [(k % 4, k // 4, i) for k, i in enumerate((1, 0, 2, 1, 2, 3, 1, 0, 0, 1, 3, 2))]
put(E, 'expl.4', ''.join(rect(60 + c * 170, 130 + r * 130, 170, 130, QC[i], 0) for c, r, i in cells)
    + ''.join((T if i < 3 else W)(145 + c * 170, 200 + r * 130, QL[i]) for c, r, i in [next(x for x in cells if x[2] == i) for i in range(4)]) + title('A forest quilt of ages'))
put(E, 'term.17', ''.join(rect(40 + k * 380, 150, 340, 260, c, 14) for k, c in enumerate(('#9fd8f0', '#6fa83c'))) + ''.join(thin(80 + j * 38, 410, 80 + j * 38, 350 - (j * 17) % 40, DGREEN, 5) for j in range(8)) + ''.join(circ(450 + (k * 61) % 250, 190 + (k * 43) % 200, 14, '#4e8f3a') for k in range(14))
    + T(210, 450, 'clear lake', 's') + T(590, 450, 'green, thick with algae', 's') + arrow(372, 280, 410, 280) + title('A lake changes'))
def grid(x, y, n, m, cs, nums=None):
    b = ''.join(rect(x + i * cs, y + j * cs, cs, cs, '#fff', 0) for i in range(n) for j in range(m))
    return b + ''.join(T(x + i * cs + cs / 2, y - 14, str(i + 1), 's') for i in range(n)) + ''.join(T(x - 22, y + j * cs + cs / 2 + 7, str(j + 1), 's') for j in range(m))
put(E, 'setup.e1.0', grid(190, 130, 6, 6, 70) + title('36 squares, rows and columns 1 to 6'))
put(E, 'setup.e1.2', grid(70, 130, 6, 6, 60) + ''.join(T(70 + c * 60 + 30, 130 + r * 60 + 38, str(v), 't') for c, r, v in ((0, 1, 2), (2, 0, 1), (3, 3, 4), (4, 2, 3), (1, 4, 1), (5, 5, 2), (2, 2, 3))) + rect(470, 150, 270, 330, '#fff', 8)
    + ''.join(thin(470, 210 + k * 55, 740, 210 + k * 55, INK, 2) for k in range(5)) + thin(600, 150, 600, 480, INK, 2) + T(535, 190, 'round', 's') + T(670, 190, 'count', 's') + title('Count, then write it down'))
put(E, 'setup.e2.0', rect(100, 440, 600, 40, '#f4f0e6', 4) + path('M260,440 Q300,330 400,330 Q500,330 540,440Z', '#5b3a24') + thin(430, 400, 540, 300, STEEL, 8) + el(560, 295, 22, 10, STEEL, -30) + cup(130, 400, 90, 80) + cup(600, 400, 90, 80) + T(400, 530, 'mix well, then split in two', 's') + title('Soil on newspaper'))
put(E, 'setup.e2.1', rect(60, 110, 240, 260, '#bfe3f5', 10) + thin(180, 110, 180, 370, INK, 4) + thin(60, 240, 300, 240, INK, 4) + rect(380, 400, 360, 60, '#4a4f5c', 10) + path('M440,340 Q440,420 530,420 Q620,420 620,340Z', '#33363f') + el(530, 340, 90, 18, '#5b3a24') + rect(620, 330, 90, 12, '#33363f', 5)
    + ''.join(circ(430 + k * 90, 480, 8, ORG) for k in range(3)) + T(180, 420, 'window open', 's') + T(530, 290, 'kadai on the stove', 's') + T(530, 540, 'a grown-up does this step', 's') + title('Roasting soil'))
put(E, 'setup.e2.2', rect(0, 440, 800, 30, '#c9a06a', 0) + rect(0, 470, 800, 130, '#a9794a', 0) + ''.join(cup(150 + k * 300, 330, 140, 110, '#fff') + path(f'M{158+k*300},350 L{282+k*300},350 L{274+k*300},440 L{166+k*300},440Z', '#5b3a24') + T(220 + k * 300, 520, l, 't') for k, l in enumerate(('plain', 'roasted'))) + title('Two cups on a windowsill'))
put(E, 'setup.e2.3', rect(0, 440, 800, 30, '#c9a06a', 0) + rect(0, 470, 800, 130, '#a9794a', 0) + ''.join(cup(150 + k * 300, 330, 140, 110, '#fff') + path(f'M{158+k*300},350 L{282+k*300},350 L{274+k*300},440 L{166+k*300},440Z', '#5b3a24') for k in range(2))
    + ''.join(thin(x, 350, x + dx, 350 - h, DGREEN, 5) + el(x + dx, 350 - h, 9, 6, GREEN) for x, dx, h in ((175, 3, 40), (195, -4, 55), (215, 5, 35), (235, -2, 50), (255, 4, 42), (275, -3, 30))) + thin(520, 350, 520, 315, DGREEN, 5) + el(520, 312, 10, 7, GREEN)
    + T(220, 520, 'plain', 't') + T(520, 520, 'roasted', 't') + title('Three weeks later'))

# ---------- interdependence ----------
put(I, 'term.0', path('M200,180 L220,500 L580,500 L600,180Z', '#6b4a2e') + ''.join(pl(f'M{x},180 q{dx},{h/2} {dx*.4},{h}', '#e8d6b0', 4) + thin(x, 180, x, 150, DGREEN, 6) + el(x, 144, 12, 7, GREEN) for x, dx, h in ((260, -20, 220), (330, 25, 250), (400, -15, 200), (470, 20, 240), (540, -25, 210)))
    + ''.join(drop(300 + k * 100, 430 + k % 2 * 30, .5) for k in range(3)) + T(400, 560, 'many roots, few drops of water', 's') + title('Sharing the same water'))
put(I, 'term.1', ground(470, '#8a6a42') + rect(240, 330, 12, 140, DGREEN, 4) + el(246, 320, 40, 20, GREEN) + rect(480, 400, 10, 70, DGREEN, 4) + el(486, 395, 28, 14, '#5aa63e') + poly([(280, 330), (470, 410), (470, 400), (290, 322)], '#3d6a2a').replace('class="o"', 'class="o" opacity=".35"') + sunray(120, 130, 36)
    + T(246, 530, 'tall', 's') + T(486, 530, 'in shade', 's') + title('Taller one shades the shorter'))
put(I, 'term.2', path('M120,220 H300 V270 a35,35 0 1 1 0,70 V400 H120Z', '#e8a24a') + path('M300,220 H480 V400 H300 V340 a35,35 0 1 0 0,-70Z', '#6bb6d9') + T(210, 320, 'being 1', 's') + T(390, 320, 'being 2', 's') + T(300, 470, 'two different living beings, fitted together', 's') + title('Living together'))
put(I, 'term.10', rect(0, 120, 800, 480, '#d8d2c0', 0) + rect(0, 380, 800, 220, '#9ab48a', 0) + circ(400, 300, 200, '#fff6e0') + ''.join(circ(300 + (k * 53) % 200 + 20, 200 + (k * 71) % 200, 24, GREEN) + dot(310 + (k * 53) % 200 + 20, 200 + (k * 71) % 200 - 6, 5, DGREEN) for k in range(9)) + T(400, 580, 'one cell is tiny: you need a microscope', 's') + title('Green film on a wall'))
put(I, 'setup.e1.0', ground(360, '#c9a06a') + ''.join(cup(110 + k * 230, 200, 140, 160) + T(180 + k * 230, 300, 'ABC'[k], 't') + ''.join(circ(135 + k * 230 + (j % 8) * 12, 400 + (j // 8) * 12, 4, '#d8b25a') for j in range(n)) + T(180 + k * 230, 540, f'{n} seeds', 's') for k, n in enumerate((4, 16, 64))) + title('Sow 4, 16 and 64 seeds'))
put(I, 'setup.e2.1', rect(80, 450, 280, 30, STEEL, 10) + path('M150,450 Q220,350 290,450Z', '#a8a47a') + rect(130, 270, 180, 70, '#fff', 8) + T(220, 320, '5 g', 't') + path('M480,450 Q520,360 600,410 Q640,360 690,450Z', '#6a8f4a') + T(220, 520, 'kalpasi (lichen)', 's') + T(590, 520, 'bay leaves', 's') + title('Same weight of each'))
put(I, 'setup.e2.2', ''.join(bowl(190 + k * 330, 340, 230, '#bfe3f5') + T(190 + k * 330, 250, ('lichen', 'bay leaf')[k], 's') + circ(190 + k * 330, 345, 36, ('#a8a47a', '#6a8f4a')[k]) + thin(150 + k * 330, 290, 190 + k * 330, 340, STEEL, 8) for k in range(2)) + clock(400, 150, 40) + T(400, 540, 'hold both under for 10 minutes', 's') + title('Soak them'))
# ---------- levels of life ----------
put(L, 'term.5', earth(400, 300, 150) + '<circle cx="400" cy="300" r="164" fill="none" stroke="#6fc0ec" stroke-width="10" opacity=".7"/>' + T(400, 530, 'a thin layer where life is', 's') + title('Life on Earth'))
put(L, 'term.6', circ(400, 780, 560, '#3d7bd8') + '<circle cx="400" cy="780" r="600" fill="none" stroke="#6fc0ec" stroke-width="28"/>' + T(400, 170, 'a thin band of air', 's') + T(400, 400, 'Earth', 't') + title('The air around the Earth'))
put(L, 'term.13', rect(0, 140, 400, 460, '#f2f6fa', 0) + rect(400, 140, 400, 460, '#5b8fc9', 0) + ''.join(arrow(60 + k * 140, 180, 100 + k * 140, 330) for k in range(2)) + ''.join(thin(100 + k * 140, 330, 150 + k * 140, 250, '#e8b030', 4) for k in range(2)) + ''.join(arrow(470 + k * 140, 180, 500 + k * 140, 400) for k in range(2))
    + T(200, 480, 'white snow bounces light back', 's') + T(600, 480, 'dark water takes light in', 's') + title('Snow and sea under the sun'))
put(L, 'term.15', rect(200, 110, 400, 400, '#fff', 12) + rect(190, 110, 20, 400, '#e8593b', 4) + ''.join(thin(240, 180 + k * 50, 560 - (k % 3) * 40, 180 + k * 50, GREY, 5) for k in range(6)) + f'<ellipse cx="400" cy="280" rx="170" ry="26" fill="none" stroke="{RED}" stroke-width="5"/>' + T(630, 300, '?', 't').replace('26px', '60px') + title('Mark a sentence'))
put(L, 'term.16', earth(400, 300, 120) + ''.join(curve(d) for d in ('M300,150 Q400,60 520,140', 'M610,280 Q660,370 590,450', 'M440,500 Q340,560 240,490', 'M170,380 Q130,260 220,180')) + T(400, 585, 'forests, sea, clouds and rocks, joined', 's') + title(''))
put(L, 'expl.1', ''.join(rect(220, 140 + k * 70, 360, 56, c, 10) + T(400, 177 + k * 70, l, 's') for k, (c, l) in enumerate(zip(('#d9f0c8', '#bfe3f5', '#fde7a6', '#f3c9a8', '#e6d4f0'), ('organism', 'population', 'community', 'ecosystem', 'biosphere')))) + arrow(150, 460, 150, 170) + arrow(650, 170, 650, 460) + title('Levels of life'))
put(L, 'expl.3', circ(400, 310, 190, '#fff1c9') + circ(400, 310, 150, '#e8a24a') + circ(400, 310, 80, '#f2c04a') + f'<path d="M400,120 A190,190 0 0 1 590,310 L400,310Z" fill="#6fa83c" opacity="0"/>' + '<circle cx="400" cy="310" r="192" fill="none" stroke="#4e8f3a" stroke-width="8"/>' + arrow(640, 150, 598, 200) + T(640, 130, 'all of life is here', 's') + title('Earth cut like a fruit'))
bars = (('Venus', (96.5, 3.5, 0)), ('Earth', (0.04, 78, 21)), ('Mars', (95, 2.7, 0.2)))
cols = ('#c0642c', '#9fb0c8', '#6fb050')
def bar(x, name, v):
    b, y = T(x + 70, 525, name, 's'), 480
    for val, c in zip(v, cols):
        h = max(val / 100 * 330, 0)
        if h > 0: y -= h; b += f'<rect x="{x}" y="{y:.0f}" width="140" height="{h:.0f}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    return b
put(L, 'expl.5', ''.join(bar(120 + k * 210, n, v) for k, (n, v) in enumerate(bars)) + ''.join(rect(150 + k * 220, 90, 22, 22, c, 4) + T(180 + k * 220, 110, l, 's', 'start') for k, (c, l) in enumerate(zip(cols, ('carbon dioxide', 'nitrogen', 'oxygen')))) + title('Air on three worlds'))
put(L, 'expl.9', circ(400, 420, 130, '#a8a8b0') + ''.join(circ(340 + (k * 47) % 120, 360 + (k * 61) % 120, 16, c) + dot(340 + (k * 47) % 120, 360 + (k * 61) % 120, 5, '#f6c744') for k, c in enumerate(('#2a2a3a', '#fff', '#2a2a3a', '#fff', '#2a2a3a', '#2a2a3a', '#fff'))) + sunray(400, 120, 50) + T(400, 590, 'dark and pale daisies', 's') + title(''))
put(L, 'expl.11', thin(100, 480, 700, 480, INK, 5) + thin(100, 480, 100, 140, INK, 5) + wl([(100 + i * 12, 440 - i * 1.2 - (i / 50) ** 3 * 150 + 8 * math.sin(i)) for i in range(0, 51)], RED, 7) + T(420, 535, 'years', 's') + T(80, 130, 'CO2 in air', 's', 'start') + title('Carbon dioxide is rising'))
put(L, 'setup.e1.0', rect(90, 130, 380, 304, '#fff', 0) + ''.join(thin(90 + k * 76, 130, 90 + k * 76, 434, INK, 2) for k in range(1, 5)) + ''.join(thin(90, 130 + k * 76, 470, 130 + k * 76, INK, 2) for k in range(1, 4)) + bowl(620, 240, 140, '#2a2a3a') + bowl(620, 410, 140, '#f4f0e6') + T(620, 180, 'dark beans', 's') + T(620, 370, 'pale beans', 's') + title('A grid of 20 squares'))
put(L, 'setup.e1.1', rect(90, 130, 380, 304, '#fff', 0) + ''.join(thin(90 + k * 76, 130, 90 + k * 76, 434, INK, 2) for k in range(1, 5)) + ''.join(thin(90, 130 + k * 76, 470, 130 + k * 76, INK, 2) for k in range(1, 4)) + ''.join(circ(128 + 76 * c, 168 + 76 * r, 17, '#2a2a3a') for c, r in ((0, 0), (2, 0), (4, 1), (1, 2), (3, 2), (2, 3)))
    + rect(520, 130, 240, 300, '#fff', 8) + ''.join(thin(520, 190 + k * 60, 760, 190 + k * 60, INK, 2) for k in range(4)) + T(640, 168, 'round  temperature', 's') + title('Add daisies by the rules'))
put(L, 'setup.e2.0', ground(430, '#c9a06a') + tumbler(130, 220, 140, 210, .6, SKY, '#2a2a3a') + tumbler(330, 220, 140, 210, .6, SKY, '#f4f0e6') + path('M570,280 L570,430 L690,430 L690,280Z', '#eaf6ff') + path('M690,310 q50,0 50,40 q0,30 -50,30', 'none') + curve('M560,260 Q480,150 320,200') + T(200, 480, 'black', 's') + T(400, 480, 'white', 's') + T(630, 480, 'jug', 's') + title('One black, one white'))
put(L, 'setup.e2.1', rect(0, 440, 800, 30, '#c9a06a', 0) + rect(0, 470, 800, 130, '#a9794a', 0) + sunray(100, 110, 40) + tumbler(220, 280, 140, 160, .6, SKY, '#2a2a3a') + tumbler(420, 280, 140, 160, .6, SKY, '#f4f0e6') + clock(670, 340, 42) + T(290, 520, 'black', 't') + T(490, 520, 'white', 't') + title('Same sunlight, 30 minutes'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, svg in out.items(): open(os.path.join(sys.argv[1], name + '.svg'), 'w').write(svg)
    print(len(out), 'svgs')
