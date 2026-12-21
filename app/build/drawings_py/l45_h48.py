"""Code-drawn diagrams for Science L4 units: fair tests, measuring things, questioning evidence, safe practical work,
stories of discovery, colour, how we see, enzymes, molecules of life.
python3 app/build/drawings_py/l45_h48.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import leaf, wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import (tube, wl, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN, rect, path, thin, dashed, T,
                    title, ground, pol, arc, drop, sun)

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{CREAM}"/>' + body)
def coin(x, y, r=34, mark='H', f='#e6b84a'):
    return circ(x, y, r, f) + f'<circle cx="{x}" cy="{y}" r="{r*.72:.0f}" fill="none" stroke="{INK}" stroke-width="2.5"/>' + (T(x, y + 8, mark, 's') if mark else '')
def spinner(x, y, s=1, rot=0):
    b = rect(-6, -10, 12, 80, '#d9b98a', 3) + poly([(-6, -10), (-64, -34), (-64, -64), (-6, -42)], '#7fc3e8') + poly([(6, -10), (64, -34), (64, -64), (6, -42)], '#f4a6b8')
    return g(b, x, y, s, rot)
def ruler(x, y, w, step, h=56, f='#f6d77a', n=None):
    b = rect(x, y, w, h, f, 4)
    for k in range(int(w // step) + 1):
        b += thin(x + k * step, y, x + k * step, y + (h * .55 if k % 5 == 0 else h * .3), INK, 2.5)
    return b
def cup(x, y, w=110, h=100, f='#e8593b'):
    return poly([(x - w / 2, y), (x + w / 2, y), (x + w * .38, y + h), (x - w * .38, y + h)], f)
def axes(x0, y0, w, h, xl='', yl=''):
    return (arrow(x0, y0, x0 + w, y0) + arrow(x0, y0, x0, y0 - h) + T(x0 + w / 2, y0 + 40, xl, 's') + g(T(0, 0, yl, 's'), x0 - 30, y0 - h / 2, 1, -90))
def house(x, y, w, f, roof='#c0543a'):
    return rect(x, y, w, 90, f, 4) + poly([(x - 8, y), (x + w / 2, y - 45), (x + w + 8, y)], roof) + rect(x + w / 2 - 12, y + 40, 24, 50, '#8a5a3a', 3)

U = 'sci.how-we-know.fair-tests.L4'
put(U, 'term.7', title('Five drops, same way every time') + thin(60, 130, 740, 130, GREY, 3) + T(60, 118, 'same height', 's', 'start')
    + ''.join(spinner(130 + k * 135, 230, .9) + arrow(130 + k * 135, 330, 130 + k * 135, 400) + T(130 + k * 135, 450, str(k + 1), 't') for k in range(5)) + T(400, 540, 'one after another', 's'))
put(U, 'term.17', title('Heads or tails?') + g(el(0, 0, 70, 22, '#e6b84a') + el(0, 5, 70, 22, '#c99a30') + el(0, 0, 70, 22, '#e6b84a'), 400, 300, 1, -20)
    + curve('M250,420 Q300,320 330,290') + T(250, 460, 'flip', 's') + T(500, 190, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(580, 250, '?', 't').replace('class="t"', 'class="t" style="font-size:44px"') + T(630, 320, '?', 't') + T(400, 540, 'we cannot know before it lands', 's'))
put(U, 'expl.13', title('Why the spinner falls slowly') + spinner(400, 300, 2.2, 0)
    + ''.join(arrow(x, 250, x, 150) for x in (250, 550)) + T(250, 120, 'air pushes up', 's') + T(550, 120, 'air pushes up', 's') + arrow(400, 430, 400, 540) + T(400, 575, 'weight', 's')
    )
put(U, 'expl.11', title('A notebook page for a fair test')
    + rect(150, 90, 500, 460, '#fffdf5', 8) + ''.join(thin(170, 140 + k * 70, 630, 140 + k * 70, '#cfe0f0', 2) for k in range(6))
    + rect(185, 120, 430, 90, '#ffe9a8', 8) + T(200, 175, 'claim', 't', 'start') + rect(185, 230, 430, 90, '#cdeccb', 8) + T(200, 285, 'evidence', 't', 'start')
    + rect(185, 340, 430, 90, '#cfe6f7', 8) + T(200, 395, 'reasoning', 't', 'start') + g(rect(0, 0, 150, 90, '#f4a6b8', 4) + T(75, 55, 'limits', 't'), 560, 460, 1, 6))
put(U, 'expl.6', title('How many drops are enough?')
    + ''.join(circ(150 + c * 56 + r * 28, 430 - r * 50, 26, [RED, BLUE, GREEN, ORG][r]) for r in range(4) for c in range(4 - r))
    + T(235, 500, 'ten spinner drops', 's') + rect(470, 420, 220, 22, STEEL, 6) + rect(560, 330, 40, 90, STEEL, 4) + rect(500, 300, 160, 40, '#fff', 8) + T(580, 330, '?', 't')
    + arrow(330, 330, 470, 320))

U = 'sci.how-we-know.measuring-things.L4'
def level_y(c): return 470 - (c - 35) * 44
put(U, 'term.38', title('Two scales, one fever') + rect(350, 120, 100, 370, '#fff', 40) + rect(385, level_y(37), 30, 470 - level_y(37) + 10, RED, 12) + circ(400, 500, 40, RED)
    + ''.join(thin(350, level_y(c), 372, level_y(c), INK, 3) + T(340, level_y(c) + 7, str(c), 's', 'end') for c in (36, 37, 38, 39, 40, 41))
    + ''.join(thin(428, level_y((f - 32) / 1.8), 450, level_y((f - 32) / 1.8), INK, 3) + T(462, level_y((f - 32) / 1.8) + 7, str(f), 's', 'start') for f in (96, 98, 100, 102, 104, 106))
    + T(320, 95, 'degrees C', 't', 'end') + T(480, 95, 'degrees F', 't', 'start') + thin(340, level_y(37), 460, level_y(37), RED, 3) + T(400, 575, '37 C is 98.6 F', 't'))
put(U, 'term.42', title('Look straight at the mark') + ruler(120, 430, 560, 28, 90) + arrow(400, 270, 400, 425)
    + path('M300,200 Q400,110 500,200 Q400,270 300,200Z', '#fff') + circ(400, 195, 32, '#6b8e4e') + circ(400, 195, 14, INK) + T(400, 540, 'look straight down, not from the side', 's'))
def coast(seed, n=6, x0=0, x1=240, y0=0, amp=150):
    pts = [(x0, y0), (x1, y0)]; s = seed
    for lev in range(n):
        new = []
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            s = (s * 1103515245 + 12345) % 2147483648
            r = (s / 2147483648 - .5) * 2 * amp / (1.75 ** lev)
            new += [(ax, ay), ((ax + bx) / 2, (ay + by) / 2 + r)]
        pts = new + [pts[-1]]
    return pts
def walk(pts, L):
    cur = pts[0]; found = [cur]; i = 1
    while i < len(pts):
        while i < len(pts) and math.dist(cur, pts[i]) < L: i += 1
        if i >= len(pts): break
        (ax, ay), (bx, by) = pts[i - 1], pts[i]
        lo, hi = 0.0, 1.0
        for _ in range(30):
            mid = (lo + hi) / 2
            if math.dist(cur, (ax + (bx - ax) * mid, ay + (by - ay) * mid)) < L: lo = mid
            else: hi = mid
        cur = (ax + (bx - ax) * hi, ay + (by - ay) * hi); found.append(cur)
    return found
COAST = coast(7)
body = title('A coast is longer the smaller your step')
for k, L in enumerate((90, 45, 22)):
    ox, oy = 28 + k * 255, 270
    pts = [(ox + x, oy + y) for x, y in COAST]
    steps = walk(COAST, L); steps = [(ox + x, oy + y) for x, y in steps]
    body += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="#b9ab84" stroke-width="3"/>'
    body += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in steps)}" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>'
    body += ''.join(dot(x, y, 4 if L < 30 else 7, INK) for x, y in steps)
    body += T(ox + 120, 420, ['few big steps', 'more medium steps', 'many tiny steps'][k], 's') + T(ox + 120, 470, f'{(len(steps) - 1) * L / 10:.0f}', 't')
put(U, 'expl.14', body)

def thermo(x, top, bottom, f=RED, w=40):
    return rect(x - w / 2, top, w, bottom - top, '#fff', w / 2) + rect(x - w / 5, top + 40, w * .4, bottom - top - 30, f, 8) + circ(x, bottom + 8, w * .75, f)
def labY(c): return 480 - (c + 10) * 3.1
put(U, 'expl.10', title('A short range and a long range') + thermo(250, 150, 450, RED, 34) + thermo(540, 110, 480, BLUE, 34)
    + ''.join(thin(555, labY(c), 575, labY(c), INK, 2.5) for c in range(-10, 111, 10))
    + rect(510, labY(42), 40, labY(35) - labY(42), '#ffd84a', 3) + T(250, 100, 'fever thermometer', 's') + T(250, 590, '35 to 42', 's') + T(540, 90, 'laboratory thermometer', 's') + T(540, 590, '-10 to 110', 's')
    + dashed([(275, 190), (510, labY(42))], RED, 3) + dashed([(275, 440), (510, labY(35))], RED, 3))
def ant_legs(leg):
    b = ''
    for sg in (-1, 1):
        for x, dx in ((-38, -22), (-20, 0), (0, 26)):
            b += line([(x, sg * 8), (x + dx * .5, sg * (8 + leg * .5)), (x + dx, sg * (8 + leg))])
    return b + el(60, 0, 40, 26, '#6b4a3a') + el(-12, 0, 26, 15, '#6b4a3a') + el(-62, 0, 20, 17, '#6b4a3a') + dot(-70, -7, 3, CREAM) + dot(-70, 7, 3, CREAM)
put(U, 'expl.18', title('Desert ants count their steps') + rect(0, 90, 800, 520, '#f0d9a0', 0)
    + ''.join(circ(200, y, 26, '#5a3d28') + T(200, y + 62, 'nest', 's') for y in (170, 340, 510))
    + g(ant_legs(26), 312, 170, 1) + g(ant_legs(44), 200, 340, 1) + g(ant_legs(14), 400, 510, 1)
    + T(780, 180, 'normal legs: stop at nest', 's', 'end') + T(780, 350, 'stilts: run past', 's', 'end') + T(780, 520, 'short legs: stop before', 's', 'end'))
# Eratosthenes: well and pillar on the curve of the Earth
EC = (400, 570); ER = 300
def on_earth(deg, r=ER): return pol(EC[0], EC[1], r, deg)
wx, wy = on_earth(0); px, py = on_earth(22); ptx, pty = on_earth(22, ER + 75)
put(U, 'expl.17', title('Two places, one Sun') + f'<circle cx="{EC[0]}" cy="{EC[1]}" r="{ER}" fill="#bfe3f5" stroke="{INK}" stroke-width="4"/>'
    + sun(400, 125, 30) + arrow(400, 175, 400, wy - 50) + arrow(ptx, 175, ptx, pty - 12)
    + rect(wx - 22, wy - 6, 44, 40, '#5a7ab0', 4) + T(wx - 60, wy - 15, 'well', 's', 'end') + circ(wx, wy + 14, 10, INK)
    + thin(px, py, ptx, pty, INK, 9) + thin(px, py, px + 50, py + 20, '#6b6f80', 8) + T(px + 80, py - 40, 'pillar', 's', 'start') + T(px + 60, py + 50, 'short shadow', 's', 'start')
    + dashed([(wx, wy), EC], INK, 3) + dashed([(px, py), EC], INK, 3) + arc(EC[0], EC[1], 110, 0, 22, False) + T(EC[0] + 60, EC[1] - 125, 'same angle', 's', 'start') + T(380, 330, 'no shadow in the well', 's', 'end'))

def lineplot(pts, col): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def bars_chart(x0, y0, items, w=70, gap=40, base=''):
    b = thin(x0 - 20, y0, x0 + len(items) * (w + gap), y0, INK, 3)
    for k, (h, c, lab) in enumerate(items):
        b += rect(x0 + k * (w + gap), y0 - h, w, h, c, 3) + T(x0 + k * (w + gap) + w / 2, y0 + 30, lab, 's')
    return b
def fly(x, y, s=1):
    return g(el(-9, -9, 12, 6, '#dbeaf5', -30) + el(9, -9, 12, 6, '#dbeaf5', 30) + el(0, 0, 8, 12, '#3a3a45') + dot(0, -13, 5, '#3a3a45'), x, y, s)
def jar(x, y, w=140, h=170): return f'<rect class="o" x="{x - w / 2}" y="{y}" width="{w}" height="{h}" rx="16" fill="#e4f3fa" opacity=".9"/>'
def meat(x, y): return el(x, y, 46, 24, '#b8473a') + el(x - 12, y - 6, 14, 7, '#e07b6f')
def star(cx, cy, r, f=YEL):
    pts = [(cx + (r if k % 2 == 0 else r * .45) * math.sin(math.pi * k / 5), cy - (r if k % 2 == 0 else r * .45) * math.cos(math.pi * k / 5)) for k in range(10)]
    return poly(pts, f)

U = 'sci.how-we-know.questioning-evidence.L4'
put(U, 'term.0', title('Two things that rise together') + axes(100, 500, 600, 370, 'time', '') + lineplot([(130, 440), (300, 360), (450, 280), (660, 170)], RED) + lineplot([(130, 470), (300, 400), (450, 330), (660, 240)], BLUE)
    + T(660, 150, 'one thing', 's', 'end') + T(660, 290, 'another thing', 's', 'end'))
put(U, 'term.3', title('A coin spinning in the air') + rect(200, 460, 400, 40, STEEL, 6) + g(el(0, 0, 60, 18, '#e6b84a') + el(0, 5, 60, 18, '#c99a30') + el(0, 0, 60, 18, '#e6b84a'), 400, 250, 1, -15)
    + curve('M300,420 Q290,330 330,280').replace('marker-end="url(#a)"', '') + dashed([(400, 300), (400, 440)], GREY, 3) + T(400, 545, 'steel plate', 's'))
put(U, 'term.4', title('Five heads in a row') + rect(60, 330, 680, 40, '#a9794a', 6) + ''.join(coin(150 + k * 125, 290, 48) for k in range(5)) + T(400, 450, 'luck, or a trick coin?', 't'))
dotrow = lambda y, xs, c: thin(120, y, 680, y, INK, 3) + ''.join(circ(x, y - 20, 9, c) for x in xs)
put(U, 'term.6', title('Spread out or close together') + T(400, 180, 'spread wide', 's') + dotrow(250, (150, 230, 340, 450, 560, 650, 280, 500), ORG)
    + T(400, 380, 'close together', 's') + dotrow(450, (350, 370, 390, 410, 430, 450, 470, 360), BLUE))
def banana(x, y, rot=0): return g(path('M-90,0 Q-30,70 70,10 Q10,100 -90,0Z', '#f6d03c') + rect(58, -4, 22, 16, '#7a6a2e', 3), x, y, 1, rot)
put(U, 'term.7', title('Same bunch, one with foil') + el(400, 380, 300, 80, '#fff') + banana(260, 320) + banana(530, 320)
    + g(poly([(0, 0), (30, -6), (36, 28), (4, 32)], '#d0d4dc'), 305, 300) .replace('translate(305 300)', 'translate(302 300)') + T(260, 500, 'foil on the stalk', 's') + T(530, 500, 'no foil', 's'))
put(U, 'term.8', title('Which cup will it land in?') + cup(280, 330) + cup(520, 330, f=BLUE) + coin(400, 140, 40, '') + arrow(400, 190, 400, 270) + T(280, 480, 'cup 1', 's') + T(520, 480, 'cup 2', 's'))
def spoon(x, y): return g(el(0, 0, 80, 40, STEEL) + rect(60, -8, 200, 16, STEEL, 8), x, y)
put(U, 'term.10', title('Two pills that look the same') + spoon(250, 300) + el(220, 292, 30, 16, '#fff') + el(285, 292, 30, 16, '#fff') + star(285, 292, 10) + T(400, 450, 'one has a small star on the back', 's'))
def street(houses, crosses, pipes):
    b = ''.join(house(40 + k * 90, 210, 74, '#f2d9b0') + rect(40 + k * 90 + 78, 230, 8, 70, pipes[k], 2) + (T(40 + k * 90 + 37, 290, 'x', 't').replace('class="t"', 'class="t" style="fill:#e8593b;font-size:44px"') if k in crosses else '') for k in range(houses))
    return rect(0, 340, 800, 70, '#8f8f98', 0) + b
put(U, 'term.14', title('Some pipes blue, some green') + street(8, (), [BLUE, BLUE, GREEN, BLUE, GREEN, GREEN, BLUE, GREEN]) + T(400, 480, 'blue pipe or green pipe?', 's'))
def bubbles(x, y): return circ(x, y, 8, '#fff') + circ(x + 22, y - 16, 6, '#fff')
put(U, 'term.15', title('Clear water, and boiling water') + rect(110, 250, 190, 230, '#dff1fb', 18) + rect(110, 330, 190, 150, '#bfe3f5', 18) + T(205, 530, 'a glass of water', 's')
    + rect(440, 300, 260, 180, STEEL, 20) + rect(430, 290, 280, 26, '#aab0bc', 10) + ''.join(bubbles(480 + k * 70, 320) for k in range(3)) + ''.join(wl([(500 + k * 80 + 10 * math.sin(i / 8), 270 - i) for i in range(0, 90, 6)], '#b9c4d4', 5) for k in range(3))
    + T(570, 530, 'a steel pot', 's'))
sc_pts = [(150, 440), (210, 400), (260, 420), (310, 350), (370, 360), (420, 290), (470, 300), (530, 230), (580, 240), (640, 170)]
put(U, 'expl.0', title('Dots climb from left to right') + axes(100, 500, 620, 380, 'Golas sold', 'Sunburn cases') + ''.join(circ(x, y, 12, ORG) for x, y in sc_pts))
put(U, 'expl.1', title('Sun, gola and sunburn') + sun(400, 150, 50)
    + arrow(330, 190, 200, 300) + arrow(470, 190, 600, 300)
    + circ(180, 340, 38, '#f4a6b8') + poly([(150, 360), (210, 360), (180, 450)], '#e9c58a') + T(180, 500, 'gola', 's')
    + el(620, 360, 70, 45, '#f2b8a0') + el(640, 355, 28, 22, RED) + T(620, 500, 'sunburnt shoulder', 's')
    + dashed([(235, 345), (555, 360)], GREY, 4) + T(395, 350, 'X', 't').replace('class="t"', 'class="t" style="fill:#e8593b;font-size:48px"') + T(395, 420, 'no arrow between them', 's'))
heads = [0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0]
put(U, 'expl.3', title('Four heads in a row') + ''.join(coin(54 + k * 36.5, 280, 16, 'H' if h else 'T', '#e6b84a' if h else '#cbd0d8').replace('class="s"', 'class="s" style="font-size:14px"') for k, h in enumerate(heads))
    + f'<path d="M{54 + 3 * 36.5 - 16},320 v14 h{3 * 36.5 + 32} v-14" fill="none" stroke="{INK}" stroke-width="4"/>' + T(54 + 4.5 * 36.5, 380, 'luck', 't'))
put(U, 'expl.4', title('More flips, closer to the middle') + T(220, 130, '10 flips', 't') + bars_chart(110, 440, ((90, BLUE, 'heads'), (210, ORG, 'tails')), 80, 40) + T(590, 130, '200 flips', 't') + bars_chart(480, 440, ((148, BLUE, 'heads'), (152, ORG, 'tails')), 80, 40) + dashed([(460, 292), (700, 292)], GREY, 3))
def pot(x, tall, label):
    return rect(x - 55, 400, 110, 90, '#c0543a', 6) + rect(x - 65, 390, 130, 20, '#a9442a', 6) + tube(f'M{x},390 L{x},{390 - tall}', 8, GREEN) + leaf(x - 30, 390 - tall + 20, 28, 12, -30) + leaf(x + 30, 390 - tall + 20, 28, 12, 30) + T(x, 540, label, 't')
put(U, 'expl.5', title('Same window, same sun') + rect(80, 90, 640, 330, SKY, 10) + thin(400, 90, 400, 420, INK, 6) + sun(640, 160, 28) + pot(230, 120, 'Test') + pot(570, 120, 'Control'))
put(U, 'expl.8', title('Same two numbers, two charts') + bars_chart(90, 440, ((250, BLUE, '95'), (258, ORG, '97')), 70, 40) + T(215, 515, 'starts at zero', 's') + T(80, 445, '0', 's', 'end') + bars_chart(480, 440, ((30, BLUE, '95'), (230, ORG, '97')), 70, 40) + T(605, 515, 'starts at 90', 's') + T(470, 445, '90', 's', 'end'))
put(U, 'expl.9', title('Where do the red crosses fall?') + street(8, (0, 1, 3, 6), [BLUE, BLUE, BLUE, BLUE, GREEN, GREEN, GREEN, GREEN]) + T(220, 460, 'blue pipes', 's') + T(580, 460, 'green pipes', 's'))


U = 'sci.how-we-know.safe-practical-work.L4'
put(U, 'term.7', title('A teaspoon and a litre') + g(el(0, 0, 38, 22, STEEL) + rect(30, -7, 120, 14, STEEL, 7), 150, 400) + rect(430, 160, 130, 320, '#bfe3f5', 20) + rect(470, 110, 50, 60, '#bfe3f5', 8) + rect(465, 100, 60, 16, ORG, 4)
    + rect(430, 330, 130, 150, '#7fc3e8', 20) + T(495, 290, '1 litre', 't') + T(400, 550, 'about 5 of these are 25', 's') + T(150, 460, 'teaspoon', 's'))
put(U, 'term.8', title('Big marks, tiny marks') + rect(120, 160, 190, 300, '#dff1fb', 14) + ''.join(thin(120, 160 + k * 60, 170, 160 + k * 60, INK, 3) + T(180, 167 + k * 60, str(1000 - k * 200), 's', 'start') for k in range(5))
    + path('M310,200 Q380,200 360,320', 'none', 8) + rect(500, 310, 110, 150, '#dff1fb', 10) + ''.join(thin(500, 340 + k * 24, 525, 340 + k * 24, INK, 2) for k in range(5))
    + T(215, 510, 'jug', 's') + T(555, 510, 'medicine cup', 's') + T(215, 135, 'big marks', 's') + T(555, 290, 'tiny marks', 's'))
put(U, 'term.9', title('Start at zero, not at the end') + rect(100, 240, 600, 120, '#f6d77a', 6) + rect(100, 240, 80, 120, '#e6c25a', 6) + ''.join(thin(180 + k * 28, 240, 180 + k * 28, 240 + (50 if k % 5 == 0 else 28), INK, 3) for k in range(0, 18))
    + T(180, 300, '0', 't') + arrow(180, 160, 180, 235) + T(180, 140, 'zero mark', 's') + T(140, 400, 'blank end', 's') + thin(140, 380, 140, 362, INK, 3))
put(U, 'term.23', title('A tray catches the spill') + rect(100, 360, 600, 40, '#9aa3b2', 8) + rect(100, 345, 600, 22, '#8a93a2', 6) + ''.join(cup(200 + k * 200, 250, 90, 100, c) for k, c in enumerate((RED, BLUE, GREEN)))
    + el(400, 372, 70, 10, '#7fc3e8') + T(400, 460, 'the spill stays inside the rim', 's'))
tiles = ''.join(thin(0, y, 800, y, '#b9c4d4', 3) for y in range(300, 600, 70)) + ''.join(thin(x, 260, x, 600, '#b9c4d4', 3) for x in range(0, 801, 110))
put(U, 'term.26', title('A tumbler tipped over') + rect(0, 260, 800, 340, '#e5edf4', 0) + tiles + el(470, 430, 280, 90, '#9fd3ee') + g(rect(0, -50, 170, 100, '#dff1fb', 10) + rect(0, -40, 120, 80, '#bfe3f5', 6), 150, 420, 1, 8) + T(400, 560, 'water spreads across the tiles', 's'))
put(U, 'term.40', title('Sugar sinks and dissolves') + ''.join(rect(60 + k * 250, 200, 160, 230, '#dff1fb', 12) + rect(60 + k * 250, 235, 160, 195, '#bfe3f5', 12) + ''.join(el(90 + k * 250 + dx, 390 - dy, r, r, '#fff') for dx, dy, r in [[(20, 10, 14), (60, 0, 13), (45, 30, 11)], [(30, 10, 8), (65, 5, 7), (48, 22, 6)], [(40, 8, 4), (62, 12, 3), (52, 4, 3)]][k]) + T(140 + k * 250, 480, ['at first', 'later', 'later still'][k], 's') for k in range(3))
    + arrow(235, 320, 300, 320) + arrow(485, 320, 550, 320))
put(U, 'term.42', title('Two bars, one gap') + rect(120, 200, 400, 60, BLUE, 6) + rect(120, 330, 560, 60, ORG, 6) + thin(520, 265, 520, 325, INK, 2) + thin(680, 395, 680, 330, INK, 2)
    + f'<path d="M520,420 v20 h160 v-20" fill="none" stroke="{INK}" stroke-width="4"/>' + T(600, 480, 'difference', 't') + dashed([(520, 200), (520, 400)], GREY, 3))
put(U, 'term.50', title('How far from the target?') + ''.join(circ(260, 300, r, c) for r, c in ((150, '#fff'), (120, RED), (90, '#fff'), (60, RED), (30, YEL))) + thin(650, 300, 450, 300, BROWN, 6) + poly([(450, 290), (430, 300), (450, 310)], STEEL)
    + dashed([(260, 300), (260, 450)], GREY, 3) + dashed([(430, 310), (430, 450)], GREY, 3) + f'<path d="M260,470 v14 h170 v-14" fill="none" stroke="{INK}" stroke-width="4"/>' + T(345, 530, 'the gap', 't'))
def spoon_side(x, y, heap):
    return path(f'M{x - 90},{y} Q{x},{y + 70} {x + 90},{y}Z', STEEL) + rect(x + 70, y - 8, 160, 14, STEEL, 7) + (path(f'M{x - 80},{y} Q{x},{y - 90} {x + 80},{y}Z', '#fff') if heap else rect(x - 82, y - 6, 164, 8, '#fff', 2))
put(U, 'term.51', title('Heaped or level?') + spoon_side(200, 230, True) + T(600, 250, 'heaped', 't') + spoon_side(200, 430, False) + T(600, 450, 'level', 't'))


U = 'sci.how-we-know.stories-of-discovery.L4'
put(U, 'term.3', title('A straw in a tumbler') + rect(280, 180, 240, 300, '#eaf6fc', 14) + rect(280, 280, 240, 200, '#bfe3f5', 14) + thin(360, 90, 405, 280, '#e8593b', 12) + thin(385, 280, 418, 440, '#e8593b', 12)
    + T(400, 540, 'looks broken at the water', 's') + thin(280, 280, 520, 280, '#4aa3df', 3))
put(U, 'term.4', title('A magnifying glass') + ''.join(dashed([(120, 420 + k * 34), (680, 420 + k * 34)], INK, 3) for k in range(3))
    + thin(400, 330, 540, 480, BROWN, 22) + circ(320, 250, 120, '#eaf6fc') + T(320, 270, 'Aa Bb', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(400, 570, 'small print looks bigger', 's'))
put(U, 'term.5', title('A school microscope') + rect(240, 500, 320, 40, '#4a4f66', 8) + path('M450,500 Q560,420 520,260 Q500,180 440,160', 'none', 26)
    + rect(405, 130, 50, 130, '#4a4f66', 6) + rect(395, 100, 70, 30, '#2a2f45', 6) + rect(415, 260, 30, 24, '#9aa0ab', 4) + rect(300, 380, 200, 22, '#4a4f66', 6) + rect(350, 364, 100, 16, '#bfe3f5', 2) + T(400, 580, 'slide on the stage', 's'))
put(U, 'term.9', title('A jar covered with thin cloth') + jar(400, 260, 220, 250) + path('M290,262 Q400,300 510,262 L510,276 Q400,314 290,276Z', '#fffdf5') + rect(285, 270, 230, 12, '#e8593b', 5) + el(400, 360, 60, 28, '#b8473a') + fly(400, 244, 1.6) + T(400, 560, 'a fly rests on the cloth', 's'))
put(U, 'term.10', title('A well and a bucket') + rect(250, 380, 300, 90, '#a9a9b5', 10) + ''.join(thin(250 + k * 50, 380, 250 + k * 50, 470, INK, 3) for k in range(1, 6)) + rect(255, 160, 14, 230, BROWN, 3) + rect(531, 160, 14, 230, BROWN, 3) + rect(245, 150, 310, 18, BROWN, 4)
    + circ(400, 200, 24, '#d9b98a') + thin(376, 200, 376, 330, INK, 4) + thin(424, 200, 424, 260, INK, 4) + path('M355,330 h44 l-6 50 h-32Z', '#7a7f8c') + T(400, 540, 'rope, pulley and bucket', 's'))
put(U, 'term.14', title('A rain gauge') + ground(430, '#a8d18a') + rect(210, 280, 130, 170, '#dff1fb', 10) + poly([(190, 280), (360, 280), (300, 230), (250, 230)], STEEL) + rect(470, 150, 60, 300, '#dff1fb', 8) + rect(470, 330, 60, 120, '#7fc3e8', 8)
    + ''.join(thin(470, 150 + k * 30, 495, 150 + k * 30, INK, 2.5) for k in range(1, 10)) + T(275, 520, 'gauge in open field', 's') + T(500, 520, 'measuring tube', 's') + ''.join(drop(x, 110 + (x % 40), .6) for x in (250, 290, 330)))
put(U, 'term.15', title('Tiny creatures in a drop') + circ(400, 310, 220, '#bfe3f5') + ''.join(el(x, y, 28, 18, '#f4c76a', r) + dot(x - 8, y - 4, 3) for x, y, r in ((300, 240, 20), (450, 220, -30), (390, 330, 70), (500, 360, 10), (290, 390, -20))) + ''.join(circ(x, y, 18, '#9ad37f') for x, y in ((360, 190), (470, 300), (330, 320), (420, 430))) + T(400, 580, 'seen under a lens', 's'))
put(U, 'expl.5', title('Three jars of meat') + ''.join(jar(140 + k * 260, 220, 160, 220) + meat(140 + k * 260, 400) for k in range(3))
    + fly(110, 150, 1.4) + fly(180, 120, 1.4) + fly(95, 330, 1.2) + rect(580, 215, 160, 12, '#fffdf5', 4) + fly(640, 195, 1.4) + fly(700, 195, 1.4) + rect(320, 205, 160, 20, ORG, 4)
    + T(140, 500, 'open: flies', 's') + T(400, 500, 'sealed: no flies', 's') + T(660, 500, 'cloth: flies on cloth', 's'))


def clipc(i, cx, cy, r): return f'<clipPath id="c{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
def light2(a, b, ca, cb, cab, ra=130):
    return (clipc(1, *a, ra) + clipc(2, *b, ra) + f'<circle cx="{a[0]}" cy="{a[1]}" r="{ra}" fill="{ca}"/><circle cx="{b[0]}" cy="{b[1]}" r="{ra}" fill="{cb}"/>'
            + f'<g clip-path="url(#c1)"><circle cx="{b[0]}" cy="{b[1]}" r="{ra}" fill="{cab}"/></g>')
def light3(cols, mixes, ctr=(400, 330), d=85, r=130):
    pts = [(ctr[0] - d, ctr[1] - d * .55), (ctr[0] + d, ctr[1] - d * .55), (ctr[0], ctr[1] + d)]
    b = ''.join(clipc(i + 1, x, y, r) for i, (x, y) in enumerate(pts)) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for (x, y), c in zip(pts, cols))
    for (i, j), c in zip(((0, 1), (1, 2), (0, 2)), mixes):
        b += f'<g clip-path="url(#c{i + 1})"><circle cx="{pts[j][0]}" cy="{pts[j][1]}" r="{r}" fill="{c}"/></g>'
    return b + f'<g clip-path="url(#c1)"><g clip-path="url(#c2)"><circle cx="{pts[2][0]}" cy="{pts[2][1]}" r="{r}" fill="#fff"/></g></g>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>' for x, y in pts), pts
RGB, MIXES = ('#ff3b3b', '#3bd45a', '#3b6bff'), ('#ffee33', '#33e6e6', '#ff33d6')
U = 'sci.light.colour.L4'
def wall(): return rect(60, 80, 680, 500, '#f4efe4', 6)
put(U, 'term.0', title('Red light and green light') + wall() + light2((330, 310), (470, 310), '#ff3b3b', '#3bd45a', '#ffee33') + circ(330, 310, 130, 'none') + circ(470, 310, 130, 'none') + T(400, 480, 'yellow where they meet', 's'))
def lights(labels):
    body, pts = light3(RGB, MIXES)
    return wall() + body + labels
put(U, 'term.1', title('Three lights make white') + lights('') + T(400, 330, 'white', 's'))
put(U, 'term.2', title('Where the lights overlap') + lights(T(400, 255, 'yellow', 's') + T(470, 365, 'cyan', 's') + T(330, 365, 'magenta', 's')) + T(400, 330, 'white', 's'))
put(U, 'expl.0', title('Add coloured light') + lights(T(400, 255, 'yellow', 's') + T(470, 365, 'cyan', 's') + T(330, 365, 'magenta', 's') + T(400, 330, 'white', 's')) + ''.join(T(x, y, t, 's') for x, y, t in ((250, 170, 'red'), (550, 170, 'green'), (400, 520, 'blue'))))
put(U, 'term.5', title('Paint takes light away') + rect(150, 80, 500, 440, '#fffdf5', 6) + rect(150, 200, 500, 100, '#f6d03c', 0) + rect(330, 80, 100, 440, '#3b9be0', 0) + rect(330, 200, 100, 100, '#2e8a4a', 0) + T(400, 570, 'where they cross: dark green', 's'))
def torch(x, y, col, flip=1): return g(rect(-60, -22, 90, 44, '#6a7080', 8) + poly([(30, -22), (70, -40), (70, 40), (30, 22)], col), x, y, flip)
def pencil_shadows(labels):
    return (rect(160, 110, 480, 380, '#ffee33', 6) + rect(300, 110, 90, 380, '#ff3b3b', 0) + rect(410, 110, 90, 380, '#3bd45a', 0) + rect(390, 130, 20, 340, '#f6a54a', 4) + poly([(390, 130), (410, 130), (400, 100)], '#e9c58a')
            + torch(80, 300, '#ff6a5a') + torch(720, 300, '#6adf7a', -1) + labels)
put(U, 'term.10', title('Two coloured shadows') + pencil_shadows(T(300, 525, 'red shadow', 's', 'end') + T(500, 525, 'green shadow', 's', 'start')))
put(U, 'expl.2', title('Lights from both sides') + pencil_shadows(T(300, 525, 'red shadow', 's', 'end') + T(500, 525, 'green shadow', 's', 'start') + T(80, 350, 'red torch', 's') + T(720, 350, 'green torch', 's')))
def wedges(cx, cy, r, cols):
    b = ''
    for k, c in enumerate(cols):
        x0, y0 = pol(cx, cy, r, k * 60); x1, y1 = pol(cx, cy, r, (k + 1) * 60)
        b += f'<path d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}Z" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    return b
put(U, 'term.11', title('Opposite colours') + wedges(400, 310, 210, ('#ff3b3b', '#ffee33', '#3bd45a', '#33e6e6', '#3b6bff', '#ff33d6'))
    + ''.join(f'<line x1="{pol(400, 310, 150, a)[0]:.0f}" y1="{pol(400, 310, 150, a)[1]:.0f}" x2="{pol(400, 310, 150, a + 180)[0]:.0f}" y2="{pol(400, 310, 150, a + 180)[1]:.0f}" stroke="{INK}" stroke-width="5" stroke-dasharray="2 10" stroke-linecap="round"/>' for a in (30, 90, 150)))
put(U, 'term.13', title('Dots blend from far away') + ''.join(circ(100 + c * 36, 200 + r * 36, 12, RED if (r + c) % 2 else '#3bd45a') for r in range(6) for c in range(6)) + T(190, 450, 'close up: dots', 's')
    + rect(470, 190, 220, 220, '#e8c43c', 6) + T(580, 450, 'far away: one patch', 's') + arrow(340, 300, 460, 300))
put(U, 'term.14', title('Newspaper photo, up close') + rect(60, 120, 300, 300, '#d8d8dc', 6) + T(210, 280, 'photo', 's') + circ(210, 270, 60, 'none') + arrow(280, 270, 440, 270)
    + circ(580, 280, 150, '#fff') + ''.join(circ(580 + dx * 40, 280 + dy * 40, 14, c) for dx, dy, c in ((-1, -1, '#33e6e6'), (0, -1, '#ff33d6'), (1, -1, '#ffee33'), (-1, 0, '#1f2440'), (0, 0, '#33e6e6'), (1, 0, '#ff33d6'), (-1, 1, '#ffee33'), (0, 1, '#1f2440'), (1, 1, '#33e6e6'))) + T(580, 500, 'cyan, magenta, yellow, black', 's'))
put(U, 'expl.3', title('Two filters leave only green') + torch(90, 300, '#fffdf5') + rect(300, 190, 30, 220, '#ffe84a', 4) + rect(500, 190, 30, 220, '#4adce0', 4)
    + ''.join(thin(170, y, 298, y, c, 8) for y, c in ((250, '#ff3b3b'), (300, '#3bd45a'), (350, '#3b6bff'))) + ''.join(thin(332, y, 498, y, c, 8) for y, c in ((250, '#ff3b3b'), (300, '#3bd45a')))
    + thin(530, 300, 730, 300, '#3bd45a', 10) + T(315, 440, 'yellow', 's') + T(515, 440, 'cyan', 's') + T(730, 270, 'green only', 's', 'end') + T(190, 220, 'red, green, blue', 's') + T(315, 175, 'blue stopped', 's') + T(515, 175, 'red stopped', 's'))
put(U, 'expl.4', title('Three inks, many colours') + rect(70, 140, 280, 260, '#e9e3d6', 14) + ''.join(rect(95 + k * 62, 170, 50, 130, c, 8) + T(120 + k * 62, 340, t, 's').replace('class="s"', 'class="s" style="font-size:17px"') for k, (c, t) in enumerate((('#22c8e8', 'C'), ('#f03cb4', 'M'), ('#ffe433', 'Y'), ('#2a2a33', 'K'))))
    + rect(450, 110, 260, 340, '#fffdf5', 6) + rect(480, 150, 120, 120, '#22c8e8', 0) + rect(540, 150, 120, 120, '#f03cb4', 0) + rect(510, 210, 120, 120, '#ffe433', 0)
    + rect(540, 150, 60, 120, '#3a3fa8', 0) + rect(510, 210, 90, 60, '#2e9a4a', 0) + rect(540, 210, 90, 60, '#e0302e', 0) + rect(540, 210, 60, 60, '#3a2a30', 0)
    + T(210, 450, 'four tanks of ink', 's') + T(580, 490, 'overlap makes new colours', 's'))



U = 'sci.light.how-we-see.L4'
def eye_side(x, y, s=1): return g(path('M-70,0 Q0,-60 70,0 Q0,60 -70,0Z', '#fff') + circ(0, 0, 24, '#6b8e4e') + circ(0, 0, 11, INK), x, y, s)
def lamp_mango_eye(extra=''):
    return (sun(110, 300, 36) + arrow(180, 300, 330, 300) + el(400, 300, 60, 45, '#f6b73c', -20) + leaf(375, 255, 22, 10, -40) + arrow(470, 300, 600, 300) + eye_side(690, 300, .8)
            + T(110, 390, 'lamp', 's') + T(400, 380, 'mango', 's') + T(690, 360, 'eye', 's') + extra)
put(U, 'term.1', title('Light reaches the eye in straight lines') + lamp_mango_eye())
put(U, 'expl.1', title('Straight lines, lamp to mango to eye') + lamp_mango_eye(thin(190, 345, 600, 345, GREY, 2) + T(400, 460, 'drawn with a ruler', 's')))
def cards_scene(y, shift):
    b = rect(618, y - 100, 16, 200, '#bfc4cf', 3) + torch(80, y, '#ffe866')
    for k, x in enumerate((220, 340, 460)):
        hy = y - (shift if k == 1 else 0)
        b += rect(x - 9, y - 90, 18, hy - 16 - (y - 90), '#c9a46a', 3) + rect(x - 9, hy + 16, 18, y + 90 - hy - 16, '#c9a46a', 3)
    stop = 331 if shift else 618
    b += f'<rect x="140" y="{y - 6}" width="{stop - 140}" height="12" fill="#ffe866"/>'
    return b + (circ(626, y, 14, '#ffe866') if not shift else T(560, y + 6, 'no light', 's'))
put(U, 'expl.0', title('Cut the straight line, lose the light') + cards_scene(170, 0) + T(400, 295, 'holes in a line: light reaches the wall', 's') + cards_scene(440, 50) + T(400, 570, 'one card moved: light stops', 's'))
def eye_panel(y0, glasses, hyper):
    f = 700 if hyper else 590
    b = (f'<ellipse class="o" cx="520" cy="{y0}" rx="110" ry="80" fill="#fff"/>' + el(440, y0, 12, 40, '#cfe6f7')
         + path(f'M{520 + 110 * math.cos(math.radians(-55)):.0f},{y0 + 80 * math.sin(math.radians(-55)):.0f} A110,80 0 0 1 {520 + 110 * math.cos(math.radians(55)):.0f},{y0 + 80 * math.sin(math.radians(55)):.0f}', 'none', 8, RED))
    for d in (-30, 0, 30):
        if glasses: pts = [(80, y0 + d), (250, y0 + d), (412, y0 + d * (17.2 if hyper else 42) / 30), (630, y0)]
        else: pts = [(80, y0 + d), (412, y0 + d), (630, y0 + d * (f - 630) / (f - 412))]
        b += wl(pts, '#e8a317', 4)
    if glasses: b += rect(230, y0 - 55, 40, 110, '#bfe3f5', 20) if hyper else path(f'M236,{y0 - 55} Q256,{y0} 236,{y0 + 55} L270,{y0 + 55} Q250,{y0} 270,{y0 - 55}Z', '#bfe3f5')
    return b
put(U, 'term.11', title('A long-shaped eye, and its glasses') + eye_panel(165, False, False) + T(300, 255, 'rays meet in front of the retina', 's') + eye_panel(430, True, False) + T(300, 520, 'glasses push the meeting point back', 's'))
put(U, 'term.12', title('A short-shaped eye, and its reading lens') + eye_panel(165, False, True) + T(300, 255, 'rays would meet behind the retina', 's') + eye_panel(430, True, True) + T(300, 520, 'a reading lens pulls the point forward', 's'))
def window(x, y, w, h): return rect(x, y, w, h, '#bfe3f5', 3) + thin(x + w / 2, y, x + w / 2, y + h, INK, 3) + thin(x, y + h / 2, x + w, y + h / 2, INK, 3)
put(U, 'term.4', title('The picture on the retina is upside down') + circ(380, 300, 150, '#fff') + el(300, 300, 14, 50, '#cfe6f7')
    + path('M500,180 A150,150 0 0 1 500,420', 'none', 9, RED) + wl([(120, 215), (300, 300), (508, 392)], '#e8a317', 3) + wl([(120, 385), (300, 300), (508, 208)], '#e8a317', 3)
    + window(100, 215, 40, 170) + rect(95, 385, 50, 10, BROWN, 2) + g(window(-12, -50, 24, 100) + rect(-16, -62, 32, 10, BROWN, 2), 520, 300, 1) + T(120, 440, 'window', 's') + T(560, 470, 'upside down', 's'))
put(U, 'term.5', title('The sharpest spot of the retina') + circ(400, 300, 200, '#fff') + path('M510,152 A200,200 0 0 1 510,448', 'none', 14, RED) + el(595, 300, 14, 36, YEL) + el(220, 300, 16, 70, '#cfe6f7')
    + wl([(30, 260), (230, 290), (590, 300)], '#e8a317', 3) + wl([(30, 340), (230, 310), (590, 300)], '#e8a317', 3) + arrow(690, 220, 612, 285) + T(700, 195, 'fovea', 't') + T(400, 560, 'light from the middle lands here', 's'))
put(U, 'term.15', title('Same length, or not?') + thin(200, 210, 600, 210, INK, 6) + ''.join(thin(x, 210, x + d * 40, 170, INK, 6) + thin(x, 210, x + d * 40, 250, INK, 6) for x, d in ((200, 1), (600, -1)))
    + thin(200, 420, 600, 420, INK, 6) + ''.join(thin(x, 420, x + d * 40, 380, INK, 6) + thin(x, 420, x + d * 40, 460, INK, 6) for x, d in ((200, -1), (600, 1)))
    + dashed([(200, 120), (200, 500)], RED, 3) + dashed([(600, 120), (600, 500)], RED, 3) + T(400, 560, 'the red lines show: the same length', 's'))
def candle(x, y): return rect(x - 10, y - 40, 20, 40, '#fffdf5', 3) + el(x, y - 58, 9, 18, '#ffb347')
put(U, 'expl.3', title('A lens makes an upside-down picture') + thin(40, 320, 760, 320, GREY, 2) + candle(170, 320) + el(400, 320, 18, 95, '#bfe3f5') + rect(651, 210, 10, 220, '#d9dde6', 3)
    + g(candle(0, 0), 656, 320, 1, 180) + wl([(170, 240), (400, 240), (651, 407)], '#e8a317', 4) + wl([(170, 240), (400, 320), (651, 407)], '#e8a317', 4)
    + dot(520, 320, 5) + T(520, 350, 'focus', 's') + T(170, 390, 'candle', 's') + T(400, 450, 'lens', 's') + T(656, 480, 'screen', 's'))
def view(cx, cy, d0, d1, col, r=170):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if d1 - d0 > 180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{col}" opacity=".45"/>'
put(U, 'expl.9', title('Who sees what')
    + view(200, 330, -70, 40, BLUE) + view(200, 330, -40, 70, ORG) + el(200, 330, 30, 36, '#9a7b52') + poly([(192, 300), (208, 300), (200, 282)], YEL) + circ(186, 322, 7, '#fff') + circ(214, 322, 7, '#fff') + dot(186, 320, 3) + dot(214, 320, 3) + T(200, 540, 'owl: both eyes see the front', 's')
    + view(600, 330, -170, 10, BLUE) + view(600, 330, -10, 170, ORG) + el(600, 330, 24, 40, '#a9794a') + dot(578, 330, 5) + dot(622, 330, 5) + T(600, 540, 'deer: nearly all around', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
