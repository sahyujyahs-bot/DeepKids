"""The pictures of sci.magnets.magnets-and-materials.L4: cards, every step, things needed, a few flashcards.
python3 app/build/drawings_py/rw_magnets_and_materials_l4.py <out dir>   writes <key>.svg; render with render_svg.js and add
with app/build/add_drawing.py. Everywhere: red N, blue S; a small arrow inside iron points to the north side of its atoms."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big
from people_scene import person as people
O = sys.argv[1]
RED, BLUE, STEEL, DARK, WOOD, SKIN, FOAM, WATER, CLAY = '#e8583b', '#4aa3df', '#c9ced8', '#5b6070', '#c9a06a', '#b9805a', '#ffffff', '#a8d8f2', '#a9683a'
GREEN, GREY, AMB, PALE = '#1d7a68', '#8a93a6', '#f2b632', '#fffdf5'
def save(key, title, body): open(f'{O}/{key}.svg', 'w').write(wrap((big(400, 50, title, 32 if len(title) < 42 else 27) if title else '') + body))
def arr(x1, y1, x2, y2, col=INK, w=7, h=20):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.5), (x2, y2), p(-.5)], w, st)
def dbl(x1, y1, x2, y2): return arr(x1, y1, x2, y2, INK, 4, 13) + arr(x2, y2, x1, y1, INK, 4, 13)
def mag(x, y, w=150, h=52, l='N', r='S', fs=28):
    c = {'N': RED, 'S': BLUE}
    return rect(x - w / 2, y - h / 2, w / 2, h, c[l], 2) + rect(x, y - h / 2, w / 2, h, c[r], 2) + (big(x - w / 4, y + fs * .36, l, fs) + big(x + w / 4, y + fs * .36, r, fs) if fs else '')
def vmag(x, y, w=90, h=110, t='S', b='N', fs=30):
    c = {'N': RED, 'S': BLUE}
    return rect(x - w / 2, y - h / 2, w, h / 2, c[t], 2) + rect(x - w / 2, y, w, h / 2, c[b], 2) + (big(x, y - h / 4 + fs * .36, t, fs) + big(x, y + h / 4 + fs * .36, b, fs) if fs else '')
def nail(x, y, L=150, rot=0, t=12, f=STEEL): # the head is at x, y; rot 0 points right, 90 down
    return g(poly([(8, -t / 2), (L - 18, -t / 2), (L, 0), (L - 18, t / 2), (8, t / 2)], f) + rect(0, -t * 1.15, 9, t * 2.3, f, 2), x, y, 1, rot)
def needle(x, y, L=170, rot=0, f='#dfe4ee'): return g(path(f'M0,-5 L{L*.75},-4 L{L},0 L{L*.75},4 L0,5 Z', f, 3, INK) + el(14, 0, 7, 2, '#fff6e0'), x, y, 1, rot)
def pin(x, y, L=46, rot=90): return g(line([(0, 0), (L, 0)], 4) + circ(0, 0, 7, RED), x, y, 1, rot)
def bolt(x, y, L=150, rot=90, w=46): return g(rect(0, -w * .9, 26, w * 1.8, '#aab2c0', 4) + rect(26, -w / 2, L - 26, w, '#aab2c0', 4) + ''.join(line([(k, -w / 2), (k + 8, w / 2)], 3) for k in range(int(L * .5), int(L) - 8, 15)), x, y, 1, rot)
def clip(x, y, s=1, rot=0): return g(f'<path d="M10,-8 L10,26 A11,11 0 0 1 -12,26 L-12,-22 A15,15 0 0 1 18,-22 L18,32 A19,19 0 0 1 -20,32 L-20,-10" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>', x, y, s, rot)
def washer(x, y, r=30): return circ(x, y, r, '#aab2c0') + circ(x, y, r * .42, '#fff6e0')
def hand(x, y, rot=0, s=1): # fingertips at x, y; rot 0: the arm goes off to the right
    return g(rect(95, -30, 400, 60, '#3f8f86', 6) + rect(70, -24, 50, 48, SKIN, 10) + el(70, 0, 44, 32, SKIN) + el(28, -11, 38, 12, SKIN, 8) + el(30, 13, 34, 11, SKIN, -10), x, y, s, rot)
def table(y, x=-10, w=820): return rect(x, y, w, 26, WOOD, 3)
def clay(x, y, s=1): return g(path('M-30,0 Q-34,-26 -8,-28 Q8,-36 24,-22 Q40,-14 30,0 Z', CLAY, 4, INK), x, y, s)
def qm(x, y, fs=70): return big(x, y, '?', fs, '#8b2f6b')
def raft(x, y, w=170): return rect(x - w / 2, y - 14, w, 32, FOAM, 5)
def pool(y=330, h=200, x=30, w=740): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{WATER}"/>' + line([(x, y), (x + w, y)], 4, 'stroke="#3b88b8"') + line([(x, y - 60), (x, y + h), (x + w, y + h), (x + w, y - 60)], 7)
def smag(x, y): return rect(x - 46, y - 78, 92, 50, '#fff6e0', 0).replace('class="o"', '') + mag(x, y - 50, 104, 42, 'S', 'N', 25) + clay(x, y - 14, .9) # a magnet held in clay
def nails(x, y): return ''.join(nail(x - 55 + k * 8, y - 20 - k * 13, 105, 0, 8) for k in range(3))
def bag(x, y, w, h, f): return rect(x - w / 2, y - h, w, h, f, 16) + path(f'M{x-w*.2},{y-h} Q{x},{y-h-46} {x+w*.2},{y-h}', 'none', 6, INK)
def thread(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3, 'stroke="#a04a7c"')
def pencil(x, y, L=130, rot=0): return g(rect(0, -8, L - 20, 16, AMB, 2) + poly([(L - 20, -8), (L, 0), (L - 20, 8)], '#f6dcae') + rect(-10, -8, 12, 16, '#e58aa0', 2), x, y, 1, rot)
def tape(x, y, w=70, h=26, rot=0): return g(f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#f3e3a0" stroke="#b79a3e" stroke-width="2" opacity=".9"/>', x, y, 1, rot)
def page(x, y, w, h): return rect(x, y, w, h, '#ffffff', 6)
def rows(x, y, w, n, gap=52): return ''.join(line([(x, y + k * gap), (x + w, y + k * gap)], 2, 'stroke="#b9c3d3"') for k in range(n))
def card(x, y, w, h, t, f='#ffffff', fs=26):
    ls = t.split('|'); return rect(x, y, w, h, f, 12) + ''.join(big(x + w / 2, y + h / 2 + fs * .36 + (k - (len(ls) - 1) / 2) * fs * 1.25, s, fs) for k, s in enumerate(ls))
def cup(x, y, w=90, h=100, rice=0): # x, y = middle of the rim
    b = f'<path class="o" d="M{x-w/2},{y} L{x+w/2},{y} L{x+w/2-12},{y+h} L{x-w/2+12},{y+h}Z" fill="#f7d7c4"/>'
    return b + (path(f'M{x-w/2+4},{y+4} Q{x},{y-34} {x+w/2-4},{y+4} Z', '#fffdf5', 3, INK) if rice else '')
def spoon(x, y, rot=0, rice=0): return g(rect(20, -6, 120, 12, STEEL, 6) + el(0, 0, 34, 20, STEEL) + (el(0, -8, 26, 11, '#fffdf5') if rice else ''), x, y, 1, rot)
def cushion(x, y): return path(f'M{x-120},{y} Q{x-130},{y-46} {x-100},{y-44} Q{x},{y-58} {x+100},{y-44} Q{x+130},{y-46} {x+120},{y} Z', '#c9a2d6', 4, INK)
def person(x, y, dress, s=1, face=1, skates=False, arms='push', hair=INK): # feet at x, y
    b = line([(-14, -75), (-20, -12)], 14, 'stroke="#4b5a86"') + line([(14, -75), (20, -12)], 14, 'stroke="#4b5a86"')
    for fx in (-20, 20): b += (rect(fx - 20, -20, 44, 12, '#ffffff', 4) + circ(fx - 10, -2, 8, DARK) + circ(fx + 14, -2, 8, DARK)) if skates else el(fx + 6, -6, 20, 8, DARK)
    b += path('M-22,-165 L22,-165 L40,-65 L-40,-65 Z', dress, 4, INK) + circ(0, -195, 32, SKIN) + path('M-32,-195 Q-34,-236 0,-234 Q34,-236 30,-200 Q8,-212 -14,-212 Q-22,-190 -32,-172 Z', hair, 3, INK) + dot(16, -194, 4)
    if arms == 'push': b += line([(12, -148), (88, -140)], 13, f'stroke="{SKIN}"') + line([(8, -130), (88, -118)], 13, f'stroke="{SKIN}"')
    if arms == 'down': b += line([(-20, -150), (-38, -95)], 12, f'stroke="{SKIN}"') + line([(20, -150), (40, -95)], 12, f'stroke="{SKIN}"')
    return f'<g transform="translate({x} {y}) scale({s*face} {s})">{b}</g>'
def ghost(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="9 8"/>'
def almirah(x, y, w=190, h=330): return rect(x, y - h, w, h, '#9fb0c8', 6) + line([(x + w / 2, y - h), (x + w / 2, y)], 4) + rect(x + w / 2 - 20, y - h * .55, 8, 40, INK, 3) + rect(x + w / 2 + 12, y - h * .55, 8, 40, INK, 3) + rect(x + 8, y, 22, 14, DARK, 2) + rect(x + w - 30, y, 22, 14, DARK, 2)
def scale(x, y, n=''): return rect(x - 110, y, 220, 70, '#e8e0d0', 12) + rect(x - 100, y - 16, 200, 16, STEEL, 4) + rect(x - 52, y + 18, 104, 38, '#dff0dc', 5) + big(x, y + 46, n, 25)
def car(x, y, f, s=1, face=1): return f'<g transform="translate({x} {y}) scale({s*face} {s})">' + path('M-85,-20 L-85,-56 L-45,-62 L-25,-96 L40,-96 L58,-60 L85,-54 L85,-20 Z', f, 4, INK) + rect(-16, -86, 44, 24, '#dff1fb', 4) + circ(-48, -16, 20, DARK) + circ(48, -16, 20, DARK) + '</g>'
PATCH = ['#f7d7c4', '#d5ecd2', '#d6e4f5', '#f6e6ad', '#e6d6ef', '#cfe9e5']
def patches(x, y, w, h, angs, same=False): # six patches with small arrows in each
    b = ''; cw, ch = w / 3, h / 2
    xs = [[0, 1.1, 1.9, 3], [0, .85, 2.1, 3]]
    for r in range(2):
        for c in range(3):
            x0, x1 = x + xs[r][c] * cw, x + xs[r][c + 1] * cw; y0 = y + r * ch
            b += rect(round(x0), round(y0), round(x1 - x0), round(ch), PATCH[r * 3 + c], 0)
            a = math.radians(angs[r * 3 + c]); n = 2 if x1 - x0 < 110 else 3; L = min(36, ch * .24)
            for i in range(n):
                for j in range(2):
                    cx, cy = x0 + (i + .5) * (x1 - x0) / n, y0 + (j + .5) * ch / 2
                    b += arr(cx - L / 2 * math.cos(a), cy - L / 2 * math.sin(a), cx + L / 2 * math.cos(a), cy + L / 2 * math.sin(a), INK, 4, 11)
    return b
def squares(x, y, ud, s=56, heads=None, cols=None):
    b = ''
    for k, u in enumerate(ud):
        cx = x + k * s + s / 2; b += rect(x + k * s, y, s, s * 1.2, '#ffffff', 2)
        if heads: b += big(cx, y - 14, heads[k], 28)
        if u in 'UD':
            p, q = (y + s * 1.0, y + s * .2) if u == 'U' else (y + s * .2, y + s * 1.0)
            b += arr(cx, p, cx, q, (cols or {}).get(k, INK), 6, 15)
    return b
W16 = ['16', '8', '4', '2', '1']
# ------------------------------------------------ opening
save('hook', 'Only one of them moves. Why?', line([(400, 90), (400, 560)], 3, f'stroke="{GREY}"') + table(480, 20, 350) + hand(208, 190, 0, .42) + vmag(180, 205, 60, 90) + nail(180, 300, 130, 90) + path('M130,430 Q118,380 140,340', 'none', 4, GREY) + path('M232,430 Q244,380 222,340', 'none', 4, GREY) + big(195, 550, 'the nail jumps', 27) + almirah(600, 500, 170, 380) + mag(500, 300, 66, 34, 'S', 'N', 20) + path('M420,284 L448,284 M414,300 L448,300 M420,316 L448,316', 'none', 4, GREY) + big(590, 550, 'the magnet jumps', 27))
save('intro.0', 'What two poles do', mag(210, 190, 200, 70) + mag(590, 190, 200, 70) + arr(320, 190, 385, 190, GREEN) + arr(480, 190, 415, 190, GREEN) + big(400, 285, 'N and S: they pull each other', 29) + mag(200, 410, 200, 70, 'S', 'N') + mag(600, 410, 200, 70, 'N', 'S') + arr(375, 410, 312, 410, RED) + arr(425, 410, 488, 410, RED) + big(400, 505, 'N and N: they push each other away', 29) + big(400, 550, 'S and S do the same', 27))
# ------------------------------------------------ cards
def rafts(x1, x2, y=340, l=170, ex=''): return pool(y + 8, 110) + raft(x1, y, l) + smag(x1, y) + raft(x2, y, l) + nails(x2, y) + ex
save('expl.0.0', 'The nail is held still', pool(348, 150) + raft(220, 340) + smag(220, 340) + arr(290, 290, 400, 290, GREEN) + raft(300, 340, 0).replace('class="o"', '') + nail(700, 290, 150, 180) + hand(690, 290) + big(345, 245, 'the pull of the nail', 27, GREEN) + big(220, 430, 'free to move', 27) + big(650, 220, 'held still', 27))
save('expl.0.1', 'Each one pulls the other', rafts(190, 610) + arr(260, 290, 370, 290, GREEN) + arr(540, 290, 430, 290, GREEN) + big(400, 200, 'two arrows, equally long', 29, GREEN) + big(190, 420, 'magnet', 27) + big(610, 420, 'nails', 27))
save('expl.0.2', 'The wall pushes her back', rect(560, 90, 110, 430, '#d9b48c', 2) + ''.join(line([(560, y), (670, y)], 3) for y in range(133, 520, 43)) + table(520) + person(430, 520, '#d6567c', 1.45, 1, True) + arr(570, 290, 655, 290, INK, 9) + arr(552, 400, 490, 400, GREEN, 9) + big(735, 290, 'she', 27) + big(735, 322, 'pushes', 27) + big(230, 390, 'the wall', 27, GREEN) + big(230, 422, 'pushes back', 27, GREEN))
save('expl.1.0', 'The same push for both bags', table(280, 40, 720) + ghost(90, 180, 90, 100) + arr(20, 232, 82, 232, GREEN, 9) + bag(590, 280, 90, 100, '#f6a98a') + dashed([(190, 230), (530, 230)], GREY, 4) + big(590, 130, 'a towel inside: it slides far', 26, INK, 'middle') + table(500, 40, 720) + ghost(90, 380, 130, 120) + arr(20, 440, 82, 440, GREEN, 9) + bag(200, 500, 130, 120, '#7f9fd0') + big(460, 450, 'full of books:', 27) + big(460, 485, 'it hardly moves', 27))
def pair(y, lx, nx, sx1, sx2, heavy, t): return pool(y, 62, 40, 720) + ghost(sx1 - 55, y - 22, 110, 28) + ghost(sx2 - 55, y - 22, 110, 28) + g(raft(0, 0, 110) + mag(0, -34, 80, 32, 'S', 'N', 20), lx, y - 6) + g(raft(0, 0, 110) + nail(-40, -22, 80, 0, 8) + (clay(8, -28, 1.5) if heavy else ''), nx, y - 6) + big(400, y + 42, t, 25)
save('expl.1.1', 'Where do they meet?', pair(210, 343, 457, 120, 680, False, 'equal mass: they meet in the middle') + pair(450, 483, 597, 120, 708, True, 'nail raft 3 times as heavy: it moves only a little'))
save('expl.1.2', 'Equal pulls, but one is very heavy', almirah(440, 500, 230, 390) + table(514) + mag(250, 290, 80, 40, 'S', 'N', 22) + arr(300, 290, 360, 290, GREEN, 8) + arr(430, 290, 370, 290, GREEN, 8) + ''.join(line([(x, 528), (x + 14, 516)], 4, f'stroke="{RED}"') for x in (436, 450, 474, 632, 648, 668)) + big(250, 240, 'light', 28) + big(555, 180, 'very heavy', 28) + big(555, 575, 'the feet rub on the floor', 26, '#b3261e'))
save('expl.2.0', 'Inside a plain nail', nail(40, 150, 250, 0, 26) + rect(140, 138, 24, 24, 'none', 0).replace('stroke', 'x').replace('fill="none"', f'fill="none" stroke="{RED}" stroke-width="4"') + line([(140, 162), (250, 200)], 3, f'stroke="{RED}"') + line([(164, 138), (760, 200)], 3, f'stroke="{RED}"') + patches(250, 200, 510, 300, [-90, 180, 30, 60, -40, 130]) + big(130, 330, 'one patch =', 27) + big(130, 364, 'one domain', 27) + arr(205, 345, 262, 330, INK, 4, 13) + big(505, 550, 'The patches point in all directions.', 27))
save('expl.3.0', 'What a magnet does to the patches', patches(40, 200, 330, 250, [-90, 180, 30, 60, -40, 130]) + big(205, 500, 'no magnet near', 28) + patches(430, 200, 330, 250, [90] * 6) + vmag(595, 130, 170, 100) + big(595, 500, 'a magnet near', 28) + big(595, 535, 'all point the same way', 27))
save('expl.3.1', 'The nail has poles now', vmag(330, 155, 130, 150) + nail(330, 232, 250, 90, 34) + big(440, 262, 'S', 36, '#1c6ea8') + big(440, 480, 'N', 36, '#c0391f') + arr(330, 300, 330, 400, INK, 5, 14) + big(590, 262, 'the head', 28) + big(590, 480, 'the tip', 28))
save('expl.3.2', 'Each one holds the next', vmag(300, 130, 100, 110, 'S', 'N', 28) + nail(300, 186, 150, 90, 20) + clip(302, 366, 1.1) + clip(302, 442, 1.1) + ''.join(big(370, y, t, 28, c) for y, t, c in ((214, 'S', '#1c6ea8'), (328, 'N', '#c0391f'), (362, 'S', '#1c6ea8'), (406, 'N', '#c0391f'), (440, 'S', '#1c6ea8'), (486, 'N', '#c0391f'))) + big(540, 135, 'magnet', 28) + big(540, 270, 'nail', 28) + big(540, 385, 'paper clip', 28) + big(540, 465, 'paper clip', 28) + big(400, 560, 'An N and an S meet at every joint.', 27))
save('expl.4.0', 'Two tips of the same kind', vmag(400, 145, 220, 130) + nail(372, 212, 240, 108, 20) + nail(428, 212, 240, 72, 20) + big(310, 250, 'S', 32, '#1c6ea8') + big(490, 250, 'S', 32, '#1c6ea8') + big(262, 455, 'N', 36, '#c0391f') + big(540, 455, 'N', 36, '#c0391f') + arr(385, 425, 322, 425, RED, 7) + arr(415, 425, 478, 425, RED, 7) + big(400, 510, 'N and N push each other away.', 28))
def hang(x, y, dx=0, n=1): return pencil(x - 80, y - 110, 130) + thread(x, y - 102, x + dx, y) + rect(x + dx - 75, y - 9, 75, 18, BLUE, 4) + rect(x + dx, y - 9, 75, 18, RED, 4) + big(x + dx - 92, y + 9, 'S', 25) + (big(x + dx + 40, y + 38, 'N', 25))
save('expl.5.0', 'A plain nail pulls with both ends', hang(230, 220, 26) + nail(390, 220, 200) + arr(190, 285, 250, 285, GREEN) + big(600, 285, 'the head pulls', 27) + hang(230, 450, 26) + nail(590, 450, 200, 180) + arr(190, 515, 250, 515, GREEN) + big(600, 515, 'the tip pulls too', 27))
save('expl.5.1', 'A real magnet pulls and pushes', hang(230, 220, 30) + mag(510, 220, 180, 50, 'S', 'N') + arr(190, 285, 250, 285, GREEN) + big(590, 290, 'S to N: it pulls', 27) + hang(230, 450, -30) + mag(510, 450, 180, 50, 'N', 'S') + arr(250, 515, 190, 515, RED) + big(590, 520, 'N to N: it pushes', 27))
save('expl.6.0', 'When the magnet has gone', line([(400, 90), (400, 500)], 3, f'stroke="{GREY}"') + needle(70, 240, 240) + pin(288, 252, 60) + big(200, 180, 'needle', 28) + big(200, 420, 'still holds a pin', 28) + nail(480, 240, 230, 0, 18) + big(600, 180, 'nail', 28) + table(440, 430, 340) + pin(520, 430, 50, 0) + pin(610, 428, 50, 20) + pin(700, 432, 50, 170) + big(600, 510, 'its pins have dropped', 28))
def crane(x, on): return rect(x + 20, 440, 130, 50, AMB, 6) + circ(x + 45, 496, 18, DARK) + circ(x + 125, 496, 18, DARK) + line([(x + 80, 440), (x + 230, 130)], 12, f'stroke="{DARK}"') + line([(x + 230, 130), (x + 230, 210)], 4) + rect(x + 170, 210, 120, 36, '#7a8aa3', 5) + big(x + 170, 110, 'switch on' if on else 'switch off', 28, GREEN if on else '#b3261e')
save('expl.6.1', 'A magnet that lets go', line([(400, 90), (400, 560)], 3, f'stroke="{GREY}"') + table(514) + crane(30, 1) + car(262, 352, '#d9795d', .9) + crane(420, 0) + car(695, 528, '#d9795d', .9) + big(200, 575, 'holds the car', 27) + big(610, 575, 'drops the car', 27))
R = [(70 + (k * 67) % 270, 190 + (k * 97) % 270) for k in range(16)]
save('expl.7.0', 'What holds the edge of a patch?', ''.join(rect(x, 170, 160, 310, PATCH[1], 0) + rect(x + 160, 170, 150, 310, PATCH[0], 0) + ''.join(arr(x + 45 + k * 50, 260 + j * 130, x + 45 + k * 50, 215 + j * 130, GREY, 4, 11) for k in (0, 1) for j in (0, 1)) + ''.join(arr(x + 220 + k * 50, 215 + j * 130, x + 220 + k * 50, 260 + j * 130, GREY, 4, 11) for k in (0, 1) for j in (0, 1)) for x in (50, 440)).replace('class="o"', '') + path('M600,170 Q606,200 605,230 Q600,270 578,300 Q598,330 612,370 Q606,400 586,432 Q596,460 600,480 L640,480 L640,170 Z', PATCH[0], 0, 'none') + rect(440, 170, 142, 310, PATCH[1], 0).replace('class="o"', '') + ''.join(arr(485 + k * 50, 260 + j * 130, 485 + k * 50, 215 + j * 130, GREY, 4, 11) for k in (0, 1) for j in (0, 1)) + ''.join(rect(x, 170, 310, 310, 'none', 0) for x in (50, 440)) + line([(210, 170), (210, 480)], 8, f'stroke="{RED}"') + dbl(180, 440, 240, 440) + ''.join(dot(440 + a, 170 + b, 8, '#7a4a24') for a, b in ((20, 30), (90, 24), (25, 130), (95, 155), (30, 260), (110, 285), (165, 60), (138, 130), (172, 200), (146, 262), (250, 20), (290, 75), (200, 130), (285, 160), (215, 250), (290, 290))) + path('M600,170 Q606,200 605,230 Q600,270 578,300 Q598,330 612,370 Q606,400 586,432 Q596,460 600,480', 'none', 8, RED) + big(205, 140, 'nearly pure iron', 28) + big(595, 140, 'hard steel', 28) + big(205, 525, 'the edge slides easily', 27) + big(595, 525, 'the edge is caught', 27))
def flame(x, y, s=1): return g(path('M0,0 Q-46,-20 -30,-62 Q-20,-48 -12,-50 Q-16,-90 8,-112 Q8,-80 26,-66 Q48,-30 0,0 Z', '#f28a2e', 4, INK) + path('M0,-4 Q-20,-16 -8,-42 Q2,-54 8,-36 Q18,-18 0,-4 Z', '#ffd84a', 2, INK), x, y, s)
save('expl.8.0', 'What makes a magnet weaker', mag(140, 230, 150, 50) + flame(110, 390) + flame(170, 390) + big(140, 450, 'strong heat', 28) + g(mag(0, 0, 150, 50), 400, 290, 1, 60) + table(390, 300, 200) + path('M330,380 L306,350 M352,372 L340,340 M470,380 L494,350', 'none', 5, RED) + big(400, 450, 'hard knocks', 28) + mag(596, 300, 76, 34, 'S', 'N', 20) + mag(718, 300, 110, 90, 'N', 'S') + big(655, 430, 'a strong magnet,', 27) + big(655, 464, 'N facing N', 27))
save('expl.8.1', 'Two ways to use a keeper', f'<path class="o" d="M90,400 L90,260 A110,110 0 0 1 310,260 L310,400 L245,400 L245,260 A45,45 0 0 0 155,260 L155,400 Z" fill="#8a93a6"/>' + rect(90, 340, 65, 60, RED, 0) + rect(245, 340, 65, 60, BLUE, 0) + big(122, 381, 'N', 30) + big(278, 381, 'S', 30) + rect(75, 404, 250, 34, STEEL, 4) + big(200, 485, 'keeper', 28) + rect(430, 200, 30, 220, STEEL, 4) + rect(740, 200, 30, 220, STEEL, 4) + mag(600, 250, 272, 80) + mag(600, 370, 272, 80, 'S', 'N') + big(600, 485, 'a keeper at each end', 28))
def fr(x, w): return rect(x, 100, w, 460, '#e3ecf5', 14) + rect(x + 20, 230, 14, 100, STEEL, 6)
save('expl.9.0', 'The same magnet, both ways', fr(50, 320) + fr(430, 320) + rect(150, 230, 130, 100, '#4b4f5e', 8) + rect(142, 222, 130, 100, '#f6c56a', 8) + circ(207, 262, 20, '#ffffff') + path('M170,312 Q207,280 244,312', 'none', 5, INK) + big(210, 410, 'dark side to the door:', 25) + big(210, 442, 'it holds', 27, GREEN) + ghost(530, 190, 130, 100) + rect(530, 330, 130, 100, '#4b4f5e', 8) + arr(595, 235, 595, 318, RED) + big(594, 480, 'picture to the door:', 25) + big(594, 512, 'it slides down', 27, '#b3261e'))
def bendy(y=240, lab=True):
    b = ''; seq = 'DLURDLUR'; w = 80; x0 = 80
    for k, c in enumerate(seq):
        x = x0 + k * w; b += rect(x, y, w, 90, {'D': '#f6b5a3', 'U': '#b5d7ef'}.get(c, '#e9e4da'), 0); cx, cy = x + w / 2, y + 45; dx, dy = {'D': (0, 26), 'U': (0, -26), 'L': (-26, 0), 'R': (26, 0)}[c]; b += arr(cx - dx, cy - dy, cx + dx, cy + dy, INK, 5, 14)
    for a, z in ((0, 2), (4, 2), (4, 6)):
        xa, xz = x0 + a * w + 40, x0 + z * w + 40; b += path(f'M{xa},{y+124} C{xa},{y+200} {xz},{y+200} {xz},{y+124}', 'none', 6, GREEN) + arr(xz, y + 138, xz, y + 122, GREEN, 6, 15)
        b += path(f'M{xa},{y-4} Q{(xa+xz)/2},{y-28} {xz},{y-4}', 'none', 2, GREY)
    for k, c in enumerate(seq): b += big(x0 + k * w + 40, y + 118, 'N', 28, '#c0391f') if c == 'D' else big(x0 + k * w + 40, y + 118, 'S', 28, '#1c6ea8') if c == 'U' else ''
    return b
save('expl.9.1', 'A bendy magnet from its edge', bendy() + big(400, 185, 'picture side: almost no pull', 28) + big(400, 480, 'dark side: a strong pull', 28, GREEN) + big(400, 545, 'N, S, N, S: one stripe after the other', 27))
save('expl.10.0', 'A code for letters', squares(260, 130, 'DDDDU', 70) + big(150, 190, 'A', 54) + squares(260, 310, 'DDDUD', 70) + big(150, 370, 'B', 54) + big(400, 480, 'up or down, five in a row', 29))
def harddisk(): return rect(40, 110, 420, 420, '#7b8496', 20) + circ(230, 320, 180, '#dfe4ee') + circ(230, 320, 40, '#8a93a6') + path('M420,490 L350,300', 'none', 22, INK) + path('M420,490 L350,300', 'none', 13, AMB) + circ(420, 490, 24, AMB) + circ(350, 296, 20, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED}"') + line([(368, 286), (520, 200)], 3, f'stroke="{RED}"') + line([(362, 312), (520, 390)], 3, f'stroke="{RED}"') + rect(520, 180, 250, 220, PALE, 8) + rect(615, 200, 60, 60, AMB, 6) + squares(535, 290, 'UDDUD', 44)
save('expl.10.1', 'Inside a hard disk', harddisk() + big(645, 440, 'tiny spots, drawn', 25) + big(645, 470, 'much bigger', 25) + big(230, 240, 'plate', 28) + big(645, 168, 'tip of the arm', 26) + big(330, 515, 'arm', 27, '#ffffff').replace('class="t"', 'class="t" ').replace('stroke-width:0', 'stroke:none'))
def askbox(x, y, x1, y1, x2, y2, w=180, h=52): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6) + rect(x, y, w, h, '#ffffff', 8)  # an empty box for a name, with a line to the part
save('ws.ws-stretch.11', 'A hard disk from above', harddisk() + askbox(70, 540, 150, 545, 150, 430) + askbox(300, 540, 395, 545, 394, 420) + askbox(555, 440, 645, 445, 645, 322))
save('ws.ws-challenge.12', 'A bendy magnet from its edge', bendy() + askbox(110, 110, 170, 160, 120, 252) + line([(230, 160), (280, 252)], 3) + dot(280, 252, 6) + askbox(510, 110, 600, 160, 600, 232) + askbox(430, 490, 520, 495, 520, 424))
def dust():
    b = ''
    for s in (-1, 1):
        for k, (rx, h) in enumerate(((120, 60), (165, 115), (215, 175))):
            for i in range(0, 25):
                t = math.pi * (i + .5) / 25; x, y = 400 - rx * math.cos(t), 330 + s * (20 + h * math.sin(t)); tx, ty = rx * math.sin(t), s * h * math.cos(t); n = math.hypot(tx, ty)
                b += line([(x - 9 * tx / n, y - 9 * ty / n), (x + 9 * tx / n, y + 9 * ty / n)], 4, 'stroke="#55524f"')
    for s in (-1, 1):
        for a in (-35, -12, 12, 35):
            for r in range(0, 110, 26):
                c, d = math.cos(math.radians(a)), math.sin(math.radians(a)); x, y = 400 + s * (125 + r * c + 10), 330 + d * (30 + r)
                b += line([(x - 8 * c, y - 8 * d * s * s), (x + 8 * c, y + 8 * d)], 4, 'stroke="#55524f"')
    return b
save('expl.11.0', 'Iron dust on paper', page(90, 90, 620, 440) + f'<g opacity=".45">{mag(400, 330, 230, 60)}</g>' + dust() + big(400, 565, 'The magnet lies under the paper.', 27))
def bits(x, y, n=5): return ''.join(g(rect(-12, -9, 24, 18, '#ffffff', 1), x + k * 42, y - (k % 2) * 10, 1, k * 25) for k in range(n))
save('expl.12.0', 'Who picks up what?', line([(400, 90), (400, 520)], 3, f'stroke="{GREY}"') + rect(100, 130, 200, 32, '#d6567c', 8) + ''.join(rect(106 + k * 16, 160, 9, 44, '#d6567c', 2) for k in range(12)) + bits(120, 228, 5) + table(440, 30, 345) + pin(90, 430, 50, 0) + pin(180, 432, 50, 10) + pin(280, 430, 50, 0) + big(200, 510, 'the comb: paper', 28) + vmag(600, 165, 110, 100) + pin(570, 224, 50, 100) + pin(600, 226, 50, 90) + pin(630, 224, 50, 80) + table(440, 425, 345) + bits(460, 428, 7) + big(600, 510, 'the magnet: pins', 28))
save('expl.13.0', 'Both are full', vmag(210, 125, 110, 80, 'S', 'N', 25) + rect(185, 166, 50, 230, STEEL, 3) + ''.join(arr(210, 180 + k * 54, 210, 222 + k * 54, INK, 5, 13) for k in range(4)) + clip(212, 432, .95) + vmag(560, 125, 220, 80, 'S', 'N', 25) + rect(450, 166, 220, 230, '#aab2c0', 3) + ''.join(arr(482 + j * 52, 180 + k * 54, 482 + j * 52, 222 + k * 54, INK, 5, 13) for k in range(4) for j in range(4)) + ''.join(clip(484 + j * 52, 432, .95) for j in range(4)) + big(210, 520, 'thin nail', 28) + big(560, 520, 'fat bolt', 28) + big(400, 565, 'all arrows already point the same way', 26))
save('expl.14.0', 'Listening to iron', vmag(75, 330, 60, 110) + arr(120, 330, 190, 330, GREEN) + rect(200, 315, 200, 30, STEEL, 4) + ''.join(el(235 + k * 18, 330, 9, 30, 'none').replace('fill="none"', f'fill="none" style="stroke:#c9733a;stroke-width:5"') for k in range(8)) + path('M235,360 L235,450 L500,450 L500,390 M361,360 L361,420 L470,420 L470,390', 'none', 4, '#c9733a') + rect(450, 280, 110, 110, '#e8e0d0', 8) + line([(560, 335), (620, 335)], 4) + poly([(620, 300), (650, 300), (700, 250), (700, 420), (650, 370), (620, 370)], '#8a93a6') + path('M720,300 l16,-14 M725,335 l22,0 M720,370 l16,14', 'none', 5, RED) + big(75, 250, 'magnet', 26) + big(300, 275, 'iron rod', 26) + big(290, 490, 'coil of wire', 26) + big(505, 255, 'amplifier', 26) + big(665, 465, 'loudspeaker', 26))
save('expl.15.0', 'The magnet wins, close up', f'<circle cx="400" cy="1040" r="540" fill="#5aa9dd" stroke="{INK}" stroke-width="4"/>' + path('M180,552 Q250,500 340,512 Q360,540 300,560 Q230,590 170,600 Z', '#6fbf5a', 3, INK) + path('M480,520 Q560,510 620,560 Q580,600 520,580 Z', '#6fbf5a', 3, INK) + vmag(400, 130, 110, 90) + nail(400, 205, 150, 90, 18) + arr(330, 350, 330, 190, GREEN, 9) + arr(470, 300, 470, 360, RED, 9) + big(200, 270, "the magnet's pull", 27, GREEN) + big(610, 340, "the Earth's pull", 27, '#b3261e') + big(400, 470, 'the Earth (not to scale)', 26))
# ------------------------------------------------ a1
def edge(): return table(150, -10, 330) + pencil(210, 142, 260) + tape(250, 142, 60, 34, 0)
def dmag(x, y): return rect(x - 15, y - 38, 15, 76, RED, 3) + rect(x, y - 38, 15, 76, BLUE, 3)
save('setup.a1.0', 'A magnet that can move', edge() + thread(420, 150, 420, 330) + dmag(420, 368) + big(560, 260, 'thread', 27) + big(595, 360, 'round magnet,', 26) + big(595, 392, 'seen from its edge', 26) + big(110, 225, 'table', 27))
save('setup.a1.1', 'The nail comes near', edge() + thread(350, 150, 350, 330) + dmag(350, 368) + nail(660, 368, 160, 180) + hand(650, 368) + dbl(374, 440, 498, 440) + big(436, 485, '5 cm', 29))
save('setup.a1.2', 'Now the nail hangs', edge() + thread(330, 150, 330, 362) + nail(250, 368, 160) + dmag(560, 368) + hand(566, 368) + dbl(416, 440, 540, 440) + big(478, 485, '5 cm', 29))
save('setup.a1.3', '', page(110, 50, 580, 500) + ghost(150, 130, 240, 230) + ghost(420, 130, 240, 230) + big(270, 110, 'without the nail', 27) + big(540, 110, 'with the nail near', 27) + rows(150, 430, 510, 3, 45) + pencil(600, 470, 130, 210))
# ------------------------------------------------ e1
def top(x1, x2, what='nails', gap=True, ex=''):
    b = rect(40, 120, 720, 400, '#7f9fd0', 26) + rect(62, 142, 676, 356, WATER, 16) + rect(x1 - 75, 245, 150, 150, FOAM, 6) + mag(x1, 320, 110, 44, 'S', 'N', 25) + rect(x2 - 75, 245, 150, 150, FOAM, 6)
    b += ''.join(nail(x2 + 55, 290 + k * 30, 110, 180, 9) for k in range(3)) if what == 'nails' else pencil(x2 - 52, 320, 110)
    return b + (dbl(x1 + 80, 430, x2 - 80, 430) + big((x1 + x2) / 2, 470, '8 cm', 29) if gap else '') + ex
def ruler(x, y, w=640, n=16): return rect(x, y, w, 46, '#ffe08a', 4) + ''.join(line([(x + 15 + k * (w - 30) / n, y + 46), (x + 15 + k * (w - 30) / n, y + (24 if k % 5 == 0 else 32))], 3) for k in range(n + 1))
save('setup.e1.0', 'What will happen?', top(200, 600, ex=qm(400, 345)))
save('setup.e1.1', 'Two rafts, equally heavy', rafts(210, 590, 340) + clay(660, 326, .6) + big(210, 205, 'a magnet held in clay', 27) + big(590, 205, 'nails pointing at it', 27) + big(480, 530, 'a bit of clay on the lighter raft', 27) + line([(640, 500), (660, 330)], 3))
save('setup.e1.2', 'First with a pencil', top(200, 600, 'pencil'))
save('setup.e1.3', 'The nail raft is held', top(200, 600, ex=ruler(80, 165) + hand(672, 320, 0, .8)))
save('setup.e1.4', 'Let go of both', top(200, 600, ex=ruler(80, 165) + hand(672, 290, -20, .8) + g(hand(0, 0, 0, .8), 128, 350, 1, 160)))
save('setup.e1.5', 'Now one raft is heavy', pool(348, 110) + raft(210, 340) + smag(210, 340) + raft(590, 356) + nails(590, 356) + clay(620, 312, 2.1) + big(210, 205, 'the same as before', 27) + big(600, 205, 'a big lump of clay', 27) + big(400, 510, 'The nails and the gap are the same too.', 27))
save('setup.e1.6', '', page(110, 50, 580, 500) + line([(200, 110), (200, 440), (640, 440)], 5) + ''.join(line([(190, 440 - k * 75), (210, 440 - k * 75)], 3) + big(172, 449 - k * 75, str(k * 2), 25) for k in range(5)) + big(310, 485, 'magnet raft', 26) + big(530, 485, 'nail raft', 26) + big(290, 95, 'centimetres moved', 26) + ghost(270, 200, 80, 236) + ghost(490, 200, 80, 236) + qm(310, 340) + qm(530, 340))
# ------------------------------------------------ e2
save('setup.e2.0', 'Which one will it be?', vmag(400, 130, 200, 70, 'S', 'N', 25) + ''.join(nail(x - 16, 250, 130, a, 12) + nail(x + 16, 250, 130, b, 12) + big(x, 440, t, 27) for x, a, b, t in ((150, 90, 90, 'straight'), (400, 81, 99, 'together'), (650, 105, 75, 'apart'))) + qm(400, 530))
save('setup.e2.1', 'First one, then two', hand(520, 140) + vmag(400, 150, 210, 80, 'S', 'N', 26) + nail(385, 192, 150, 90, 14) + nail(560, 330, 150, 130, 14) + hand(560, 320, 10, .9) + arr(510, 300, 430, 225, GREEN, 5, 15) + table(530))
save('setup.e2.2', 'From tip to tip', vmag(400, 145, 210, 80, 'S', 'N', 26) + nail(380, 187, 190, 103, 14) + nail(420, 187, 190, 77, 14) + ruler(150, 385, 500, 12) + line([(337, 378), (337, 480)], 3, f'stroke="{RED}"') + line([(463, 378), (463, 480)], 3, f'stroke="{RED}"') + dbl(340, 470, 460, 470) + big(400, 520, '? cm', 32))
save('setup.e2.3', 'Now the long nails', hand(520, 140) + vmag(400, 150, 210, 80, 'S', 'N', 26) + nail(150, 260, 300, 0, 15) + nail(150, 310, 300, 0, 15) + big(590, 295, 'two long nails', 27) + path('M500,440 Q510,520 600,520 Q690,520 700,440 Z', '#f6a98a', 4, INK) + nail(540, 430, 130, 10, 11) + nail(555, 412, 130, 6, 11) + big(600, 565, 'the short ones', 26) + ruler(60, 440, 360, 10))
save('setup.e2.4', 'And a third one?', vmag(400, 145, 230, 80, 'S', 'N', 26) + nail(360, 187, 190, 103, 14) + nail(400, 187, 190, 78, 14) + nail(620, 330, 190, 130, 14) + hand(620, 320, 10, .9) + arr(570, 300, 470, 215, GREEN, 5, 15) + qm(330, 500))
# ------------------------------------------------ e3
four = lambda y: nail(50, y, 170, 0, 16) + needle(260, y, 150) + pin(460, y, 90, 0) + clip(670, y, 1.1, 90)
save('setup.e3.0', 'Which one stays a magnet?', four(330) + qm(400, 230) + ''.join(big(x, 420, t, 27) for x, t in ((130, 'nail'), (335, 'needle'), (500, 'pin'), (670, 'paper clip'))) + line([(40, 460), (760, 460)], 3) + big(130, 510, 'longest', 27) + big(670, 510, 'shortest', 27))
save('setup.e3.1', 'One stroke', table(460) + nail(170, 446, 460, 0, 24) + g(vmag(0, 0, 60, 110, 'S', 'N', 26), 250, 375) + arr(300, 400, 560, 400, GREEN) + path('M600,390 C660,150 200,130 240,290', 'none', 6, GREY) + arr(232, 250, 240, 300, GREY, 6, 18) + big(440, 380, 'slide', 27, GREEN) + big(430, 165, 'lift, and back through the air', 27) + big(180, 525, 'head', 27) + big(600, 525, 'tip', 27))
staples = lambda x, y, n=12: ''.join(g(path('M-14,10 L-14,-6 L14,-6 L14,10', 'none', 4, INK), x + (k * 37) % 170 - 80, y - (k * 23) % 34, 1, (k * 47) % 180) for k in range(n))
save('setup.e3.2', 'Dip the tip in the staples', el(400, 470, 210, 40, '#ffffff') + staples(400, 468) + nail(400, 170, 220, 90, 22) + hand(412, 180, -12) + arr(330, 250, 330, 370, GREEN) + big(400, 560, 'How many will hang on?', 28))
save('setup.e3.3', 'Wait, and then tap', circ(190, 290, 130, '#ffffff') + path('M190,290 L190,160 A130,130 0 0 1 302,225 Z', '#f6e6ad', 3, INK) + line([(190, 290), (190, 190)], 7) + line([(190, 290), (276, 240)], 5) + ''.join(dot(190 + 112 * math.sin(k * math.pi / 6), 290 - 112 * math.cos(k * math.pi / 6), 5) for k in range(12)) + big(190, 480, 'wait 10 minutes', 27) + table(420, 420, 360) + nail(660, 340, 190, 155, 18) + hand(655, 335, -20, .9) + path('M470,400 l-22,-14 M490,392 l-10,-24 M462,412 l-26,0', 'none', 5, RED) + big(590, 500, 'tap 20 times', 27))
save('setup.e3.4', '', page(80, 50, 640, 500) + line([(150, 100), (150, 450), (690, 450)], 5) + big(290, 95, 'number of staples', 26) + ''.join(ghost(x - 44, 250, 36, 196) + ghost(x + 6, 250, 36, 196) + big(x, 490, t, 26) for x, t in ((220, 'nail'), (350, 'needle'), (480, 'pin'), (610, 'clip'))) + big(400, 530, 'first bar: after stroking, second bar: next day', 23))
save('setup.e3.5', 'Were you right?', page(60, 130, 680, 170) + big(150, 115, 'my guess yesterday', 27, INK, 'start') + g(four(0), 90, 215, .85) + page(60, 380, 680, 150) + big(150, 365, 'what I found', 27, INK, 'start') + ''.join(ghost(100 + k * 165, 410, 130, 90) + qm(165 + k * 165, 478, 50) for k in range(4)))
# ------------------------------------------------ a2
def tester(x, y): return thread(x, 150, x, y) + rect(x - 90, y - 6, 120, 12, '#dfe4ee', 5) + rect(x + 30, y - 6, 60, 12, RED, 5)
def tag(x, y, t): return rect(x - 22, y - 20, 44, 40, '#ffffff', 6) + big(x, y + 10, t, 27)
def parcel(x, y, w, h): # a mystery piece in thin paper, with a 1 and a 2 at its ends
    return rect(x - w / 2, y - h / 2, w, h, '#fffdf5', 5) + line([(x - w * .2, y - h / 2), (x - w * .1, y + h / 2)], 2, f'stroke="{GREY}"') + line([(x + w * .22, y - h / 2), (x + w * .14, y + h / 2)], 2, f'stroke="{GREY}"') + big(x - w / 2 + 13, y + 8, '1', 21) + big(x + w / 2 - 13, y + 8, '2', 21)
five = lambda y: ''.join(parcel(x, y, w, h) + tag(x, y + 62, t) for x, w, h, t in ((95, 110, 30, 'A'), (245, 112, 32, 'B'), (385, 92, 42, 'C'), (530, 110, 46, 'D'), (690, 142, 42, 'E')))
save('setup.a2.0', 'Your tester', table(130, -10, 440) + pencil(330, 122, 200) + tape(370, 122, 60, 34) + tester(480, 270) + big(655, 190, 'a needle, made', 26) + big(655, 222, 'into a magnet', 26) + big(545, 320, 'marked end', 26, '#c0391f') + table(540) + five(440))
save('setup.a2.1', 'Slowly, and never touching', table(130, -10, 260) + pencil(180, 122, 170) + tester(290, 330) + parcel(615, 330, 110, 36) + tag(615, 385, 'A') + hand(655, 330) + arr(545, 330, 480, 330, GREEN) + dbl(390, 400, 555, 400) + big(470, 445, 'start 15 cm away', 27) + big(390, 300, 'marked end', 26, '#c0391f'))
save('setup.a2.2', 'Which heap?', five(160) + card(70, 300, 300, 200, 'real magnet', '#f9d3c9') + card(430, 300, 300, 200, 'only steel', '#dbe2ee') + qm(400, 290, 50))
save('setup.a2.3', 'Now you are the teacher', table(400) + person(130, 600, '#4f9bc4', 1.2, 1, False, 'down') + rect(230, 290, 110, 110, '#7f9fd0', 6) + big(285, 352, '?', 50) + person(660, 620, '#6a9f5b', 1.45, -1, False, 'down', '#6b6f86') + pencil(440, 150, 130) + rect(430, 142, 20, 260, WOOD, 3) + thread(540, 158, 540, 300) + rect(480, 294, 80, 12, '#dfe4ee', 5) + rect(560, 294, 44, 12, RED, 5))
# ------------------------------------------------ a3
def sheets(x, y, n=5): return ''.join(rect(x + k * 8, y + k * 8, 120, 110, '#ffffff', 2) for k in range(n))
save('setup.a3.0', 'How many sheets?', fr(60, 380) + rect(170, 210, 170, 150, '#ffffff', 2) + rect(200, 230, 110, 100, '#f6c56a', 8) + circ(255, 268, 18, '#ffffff') + big(255, 420, 'one sheet of paper', 26) + big(255, 452, 'under the magnet', 26) + sheets(540, 230, 6) + big(620, 420, 'more sheets', 27))
save('setup.a3.1', 'The other side', fr(60, 380) + rect(330, 250, 130, 110, '#4b4f5e', 8) + hand(450, 305) + arr(320, 305, 240, 305, GREEN) + big(600, 220, 'dark side to us', 27) + big(600, 440, 'picture side', 27) + big(600, 475, 'to the door', 27))
save('setup.a3.2', 'Cut it in two', rect(220, 200, 360, 210, '#4b4f5e', 10) + dashed([(400, 190), (400, 420)], '#ffffff', 6) + g(line([(0, 0), (-28, -130)], 14, f'stroke="{GREY}"') + line([(0, 0), (28, -130)], 14, f'stroke="{GREY}"') + circ(-34, 44, 28, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED};stroke-width:12"') + circ(34, 44, 28, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED};stroke-width:12"') + line([(0, 0), (-20, 20)], 10, f'stroke="{RED}"') + line([(0, 0), (20, 20)], 10, f'stroke="{RED}"') + dot(0, 0, 7), 400, 480) + big(590, 500, 'a grown-up cuts', 27))
save('setup.a3.3', 'Dark side on dark side', g(rect(0, 0, 320, 30, '#f6c56a', 4) + rect(0, 30, 320, 22, '#4b4f5e', 2), 260, 240) + g(rect(0, 0, 320, 22, '#4b4f5e', 2) + rect(0, 22, 320, 30, '#f6c56a', 4), 180, 296) + arr(600, 265, 710, 265, GREEN) + big(655, 235, 'pull', 27, GREEN) + big(150, 240, 'picture', 26) + big(400, 420, 'The two dark sides touch.', 28) + qm(400, 520))
# ------------------------------------------------ a4
def rig(what='nail', cupy=400, x=400, rice=0, cus=True):
    b = table(130, -10, x + 130) + rect(x - 45, 156, 90, 22, RED, 2) + rect(x - 45, 178, 90, 18, BLUE, 2) + tape(x - 50, 176, 40, 30) + tape(x + 50, 176, 40, 30)
    b += nail(x, 198, 100, 90, 14) if what == 'nail' else bolt(x, 198, 110, 90, 30)
    return b + thread(x, 215, x, cupy - 60) + thread(x, cupy - 60, x - 42, cupy) + thread(x, cupy - 60, x + 42, cupy) + cup(x, cupy, 90, 90, rice) + (cushion(x, 580) if cus else '')
save('setup.a4.0', 'Magnet, nail and cup', rig() + big(150, 190, 'table', 27) + big(590, 190, 'magnet', 27) + big(530, 270, 'nail', 27) + big(540, 340, 'thread', 27) + big(550, 450, 'cup', 27) + big(620, 560, 'cushion', 27))
save('setup.a4.1', 'One spoon at a time', rig(rice=1) + spoon(480, 350, -14, 1) + hand(600, 320, -14, .8) + ''.join(dot(450 - k * 5, 365 + k * 9, 4, '#8a7a55') for k in range(3)))
def small(x, top_): return rect(x - 45, 140, 90, 22, RED, 2) + rect(x - 45, 162, 90, 18, BLUE, 2) + top_ + qm(x, 480)
save('setup.a4.2', 'More, or less?', line([(400, 90), (400, 540)], 3, f'stroke="{GREY}"') + small(200, rect(120, 184, 160, 8, '#ffffff', 0) + nail(200, 196, 150, 90, 14)) + big(310, 222, 'paper', 26) + small(600, bolt(600, 184, 170, 90, 44)) + big(200, 530, 'paper in between', 27) + big(600, 530, 'a bolt', 27))
save('setup.a4.3', 'What weighs the same?', scale(230, 380, '? g') + circ(230, 316, 48, '#c96a8a') + path('M230,268 Q222,240 212,232 M230,268 Q236,240 250,236', 'none', 6, '#7a8a3a') + page(430, 150, 310, 330) + ''.join(big(450, 215 + k * 95, t, 26, INK, 'start') + line([(620, 222 + k * 95), (700, 222 + k * 95)], 3) + big(722, 215 + k * 95, 'g', 26) for k, t in enumerate(('nail', 'with paper', 'bolt'))))
# ------------------------------------------------ a5
save('setup.a5.0', '', page(150, 40, 500, 520) + big(400, 95, 'Is there a magnet inside?', 29) + ''.join(rect(190, 125 + k * 68, 36, 36, '#ffffff', 4) + big(250, 153 + k * 68, t, 28, INK, 'start') for k, t in enumerate(('fridge door seal', 'cupboard catch', 'loudspeaker', 'bag flap', 'almirah', 'steel plate'))))
save('setup.a5.1', 'Clip first, then magnet', rect(40, 100, 250, 440, WOOD, 4) + rect(230, 260, 60, 90, '#ffffff', 6) + rect(270, 280, 20, 50, GREY, 2) + big(150, 200, 'cupboard', 27) + big(150, 400, 'catch', 27) + clip(400, 250, 1.1) + hand(415, 240, -14, .9) + mag(470, 430, 90, 40, 'N', 'S', 22) + hand(505, 440, 10, .9) + big(440, 190, '1', 36) + big(470, 395, '2', 36))
save('setup.a5.2', '', page(60, 60, 680, 470) + ''.join(big(173 + k * 227, 110, t, 27) + rows(85 + k * 227, 200, 180, 5, 65) for k, t in enumerate(('real magnet', 'plain steel', 'not magnetic'))) + line([(287, 75), (287, 510)], 3) + line([(513, 75), (513, 510)], 3))
save('setup.a5.3', '', rect(60, 40, 680, 530, '#e3ecf5', 14) + page(190, 110, 420, 360) + circ(400, 120, 26, RED) + big(400, 200, 'Keep cards away', 31) + big(400, 240, 'from these places', 31) + rect(230, 290, 170, 110, '#4f7cc0', 10) + rect(230, 312, 170, 26, INK, 0) + mag(490, 345, 110, 44, 'N', 'S', 24) + line([(430, 290), (550, 400)], 9, f'stroke="{RED}"') + line([(550, 290), (430, 400)], 9, f'stroke="{RED}"'))
# ------------------------------------------------ a6
save('setup.a6.0', 'How to write C', squares(200, 200, 'DDDUU', 80, W16) + big(400, 370, 'up: count this place', 28) + big(400, 410, 'down: leave it out', 28) + big(400, 500, 'C = 3 = 2 + 1', 40))
save('setup.a6.1', 'How to write K', squares(200, 160, 'DUDUU', 80, W16) + big(400, 330, 'K = 11 = 8 + 2 + 1', 38) + squares(75, 410, '.' * 25, 26) + big(400, 500, 'your strip: 25 squares', 27))
save('setup.a6.2', 'Swap the strips', hand(560, 250, -8) + squares(200, 225, 'DUDUU.DDDDU', 36) + g(hand(0, 0), 240, 420, 1, 172) + squares(240, 395, 'DDDUD.DUDDU', 36))
save('setup.a6.3', 'Three arrows turned round', squares(70, 260, 'DUDUU.DDUDU', 60, None, {2: RED, 6: RED, 9: RED}).replace('', '') + hand(460, 340, 40, .9) + big(400, 200, 'the red arrows are being turned', 27, '#c0391f'))
# ------------------------------------------------ p1
save('setup.p1.0', 'How could they join?', table(330) + car(180, 332, RED, 1.2) + car(600, 332, BLUE, 1.2) + qm(390, 290) + mag(180, 450, 90, 40, 'N', 'S', 22) + ''.join(nail(310, 430 + k * 22, 110, 0, 9) for k in range(3)) + clay(560, 470, 1.4) + big(180, 520, 'magnet', 26) + big(365, 520, 'nails', 26) + big(562, 520, 'clay', 26))
def train(x1, x2, ex=''): return table(350) + car(x1, 352, RED, 1.2, -1) + rect(x1 + 102, 296, 12, 44, '#c0391f', 2) + rect(x1 + 114, 296, 12, 44, BLUE, 2) + tape(x1 + 92, 318, 50, 20) + car(x2, 352, AMB, 1.2) + ''.join(nail(x2 - 130, 300 + k * 16, 70, 0, 7) for k in range(3)) + tape(x2 - 82, 318, 30, 62) + big(x1, 440, 'engine', 27) + big(x2, 440, 'carriage', 27) + ex
save('setup.p1.1', 'Two centimetres apart', train(215, 536, ruler(150, 470, 500, 12) + dbl(344, 260, 402, 260) + big(373, 235, '2 cm', 29)))
save('setup.p1.2', 'How far can it be?', train(160, 640, ruler(80, 470, 640, 16) + dbl(292, 260, 504, 260) + big(398, 235, '? cm', 31)))
save('setup.p1.3', 'Make it softer', train(190, 590, clay(600, 236, 1.5) + hand(630, 200, -25, .9) + mag(200, 520, 120, 54, 'N', 'S', 26) + mag(480, 520, 70, 34, 'N', 'S', 18) + big(200, 575, 'strong', 25) + big(480, 575, 'weaker', 25)))
save('setup.p1.4', 'Show it to somebody', person(140, 580, '#d6567c', 1.4, 1, False, 'push') + person(660, 590, '#8aa05a', 1.6, -1, False, 'down', '#c9ced8') + table(400, 250, 300) + car(325, 402, RED, .75) + rect(390, 365, 20, 20, GREY, 2) + car(475, 402, AMB, .75))
# ------------------------------------------------ c1
save('setup.c1.0', 'Which steel, and which way?', table(130, -10, 430) + rect(330, 156, 90, 22, RED, 2) + rect(330, 178, 90, 18, BLUE, 2) + tape(325, 176, 40, 30) + tape(425, 176, 40, 30) + big(540, 190, 'magnet', 27) + qm(375, 280) + table(460) + nail(50, 440, 120, 0, 14) + bolt(210, 424, 110, 0, 36) + washer(390, 426) + spoon(480, 438) + clip(690, 432, .9) + clip(745, 432, .9))
save('setup.c1.1', 'The number to beat', rig('bolt', 420, 400, 1) + spoon(480, 360, -14, 1) + hand(600, 330, -14, .8))
save('setup.c1.2', '', page(90, 60, 620, 460) + big(250, 120, 'what I changed', 27) + big(580, 120, 'grams', 27) + ''.join(big(125, 210 + k * 110, f'{k+1}', 32) + rect(165, 160 + k * 110, 300, 76, '#ffffff', 4) + rect(500, 160 + k * 110, 160, 76, '#ffffff', 4) for k in range(3)))
save('setup.c1.3', 'Who wins the star?', ''.join(rect(50 + k * 245, 170, 210, 250, '#ffffff', 12) + big(155 + k * 245, 455, f'idea {k+1}', 27) + rect(110 + k * 245, 195, 90, 26, GREY, 2) for k in range(3)) + nail(155, 222, 140, 90, 14) + bolt(400, 222, 140, 90, 40) + g(el(0, 0, 55, 12, '#aab2c0'), 645, 234) + bolt(645, 246, 130, 90, 40) + poly([(400 + (34 if k % 2 == 0 else 14) * math.sin(k * math.pi / 5), 515 - (34 if k % 2 == 0 else 14) * math.cos(k * math.pi / 5)) for k in range(10)], AMB) + qm(470, 535, 50))
# ------------------------------------------------ c2
def boxd(door, ex=''): return rect(220, 130, 360, 400, '#d9b07a', 4) + rect(245, 155, 310, 350, '#8a6238', 2) + door + ex
OPEN = poly([(220, 130), (90, 190), (90, 570), (220, 530)], '#e6c590')
save('setup.c2.0', 'Where do they go?', boxd('') + rect(40, 180, 150, 330, '#e6c590', 4) + big(115, 160, 'the door', 26) + big(400, 335, 'the box', 28, '#ffffff').replace('class="t"', 'class="t" stroke="none"') + mag(680, 240, 90, 42, 'N', 'S', 22) + washer(680, 360) + big(680, 300, 'magnet', 26) + big(680, 430, 'washer', 26) + qm(615, 520))
save('setup.c2.1', 'They must meet when it shuts', boxd(OPEN, tape(222, 230, 34, 80) + tape(222, 430, 34, 80) + rect(556, 300, 22, 60, RED, 2) + washer(108, 385, 17) + line([(584, 330), (630, 330)], 3) + big(690, 340, 'magnet', 26) + big(60, 130, 'washer', 26, INK, 'start') + line([(106, 142), (108, 366)], 3)))
save('setup.c2.2', 'One more square of paper', boxd(OPEN, rect(556, 300, 22, 60, RED, 2) + rect(606, 292, 60, 76, '#ffffff', 2) + hand(660, 330, 0, .8) + arr(604, 400, 574, 400, GREEN, 5, 14) + sheets(0, 0, 0) + ''.join(rect(640 + k * 10, 470 + k * 8, 60, 60, '#ffffff', 2) for k in range(4))))
save('setup.c2.3', 'One finger is enough', boxd(rect(220, 130, 350, 400, '#e6c590', 4) + tape(222, 230, 34, 80) + tape(222, 430, 34, 80)) + hand(560, 330, 0, 1) + big(390, 340, 'door', 30) + big(655, 440, 'Pull here', 28))
# ------------------------------------------------ games
save('setup.g1.0', 'Cards and tokens', ''.join(rect(310 + k * 5, 100 - k * 5, 190, 130, '#ffffff', 8) for k in range(4)) + big(420, 155, 'FIRST: …', 27) + big(420, 190, 'SECOND: …', 27) + ''.join(card(25 + k * 190, 330, 180, 130, t, c, 25) for k, (t, c) in enumerate((('First|moves more', '#f9d3c9'), ('Second|moves more', '#d6e4f5'), ('Both|the same', '#d5ecd2'), ('Neither|moves', '#f6e6ad')))) + big(400, 520, 'one of each for every player', 27))
save('setup.g1.1', 'Tokens face down', rect(300, 220, 200, 140, '#ffffff', 8) + big(400, 280, 'FIRST: …', 27) + big(400, 318, 'SECOND: …', 27) + ''.join(rect(x, y, 110, 74, '#8fa8c8', 10) + circ(x + 55, y + 37, 16, '#ffffff') for x, y in ((345, 440), (110, 250), (580, 250))))
save('setup.g1.2', 'No magnet this time', rect(80, 110, 640, 430, '#ffffff', 14) + person(240, 500, '#d6567c', 1.25, 1, True) + person(560, 500, '#4f9bc4', 1.25, -1, True) + path('M350,330 Q400,350 450,330', 'none', 7, WOOD))
save('setup.g1.3', 'What if one were heavier?', rect(50, 110, 700, 420, '#ffffff', 14) + g(pool(330, 110) + raft(220, 322) + smag(220, 322) + raft(580, 322) + nails(580, 322), 40, 70, .9) + clay(560, 220, 1.5) + qm(630, 220) + arr(560, 232, 560, 275, GREEN, 5, 14))
save('setup.g1.4', '', page(180, 60, 440, 460) + big(400, 120, 'Points', 32) + big(290, 180, 'Player 1', 27) + big(510, 180, 'Player 2', 27) + line([(400, 150), (400, 490)], 3) + ''.join(line([(x + k * 20, y), (x + k * 20, y + 46)], 5) for x, y, n in ((240, 220, 4), (240, 300, 2), (460, 220, 4), (460, 300, 1)) for k in range(n)))
mats = lambda y=260: card(50, y, 330, 240, 'KEEP', '#f9d3c9', 46) + card(420, y, 330, 240, 'DROP', '#d6e4f5', 46)
save('setup.g2.0', '', mats(280) + ''.join(rect(310 + k * 5, 70 - k * 5, 180, 130, '#8fa8c8', 8) for k in range(4)) + big(410, 240, 'pile of cards', 26))
save('setup.g2.1', 'KEEP or DROP?', mats(310) + rect(300, 90, 200, 180, '#ffffff', 10) + circ(400, 165, 56, '#eaf4fb') + poly([(400, 118), (410, 165), (390, 165)], RED) + poly([(400, 212), (410, 165), (390, 165)], '#ffffff') + big(400, 256, 'compass', 26) + qm(560, 200))
save('setup.g2.2', 'What is the same about these?', card(60, 110, 680, 400, '', '#d6e4f5') + big(400, 165, 'DROP', 42) + ''.join(rect(110 + k * 150, 220, 120, 160, '#8fa8c8', 8) for k in range(4)) + circ(470, 380, 62, '#ffffff').replace('fill="#ffffff"', 'fill="#ffffff" fill-opacity=".5"') + line([(515, 425), (580, 490)], 16) + qm(470, 404))
def emag(): return rect(200, 220, 46, 110, '#aab2c0', 4) + rect(246, 250, 330, 50, '#aab2c0', 4) + ''.join(path(f'M{275+k*24},244 Q{290+k*24},275 {275+k*24},306', 'none', 9, '#c9733a') for k in range(11)) + path('M275,306 L275,440 L330,440 M515,306 L515,440 L470,440', 'none', 7, '#c9733a') + rect(330, 410, 130, 60, '#3f4658', 6) + rect(460, 425, 12, 30, AMB, 2) + big(355, 449, '−', 32, '#ffffff').replace('class="t"', 'class="t" stroke="none"') + big(437, 449, '+', 32, '#ffffff').replace('class="t"', 'class="t" stroke="none"')
save('setup.g2.3', 'An electromagnet', emag() + big(395, 205, 'coil of wire', 28) + line([(395, 212), (395, 242)], 3) + big(670, 285, 'iron core', 28) + big(400, 515, 'battery', 28))
save('setup.g2.4', '', ''.join(rect(x + k * 5, 180 - k * 5, 130, 180, '#8fa8c8', 8) for x, n in ((90, 5), (290, 4)) for k in range(n)) + page(510, 110, 220, 330) + big(620, 165, 'extra points', 27) + ''.join(line([(560 + k * 24, 210), (560 + k * 24, 260)], 5) for k in range(4)) + ''.join(line([(560 + k * 24, 310), (560 + k * 24, 360)], 5) for k in range(2)) + big(155, 410, 'Player 1', 27) + big(355, 410, 'Player 2', 27))
# ------------------------------------------------ flashcards, roots, a game card
save('term.6', 'The nail has become a magnet', vmag(400, 135, 130, 110) + rect(360, 192, 80, 220, STEEL, 4) + ''.join(arr(x, 205 + k * 50, x, 243 + k * 50, INK, 5, 13) for x in (383, 417) for k in range(4)) + clip(402, 448, 1.1) + big(560, 145, 'magnet', 28) + big(560, 300, 'nail', 28) + big(570, 470, 'paper clip', 28))
save('term.9', 'Too hot to stay a magnet', rect(250, 190, 300, 110, '#f0a08a', 4) + ''.join(arr(290 + (k % 5) * 54 - 15 * math.cos(a), 220 + (k // 5) * 50 - 15 * math.sin(a), 290 + (k % 5) * 54 + 15 * math.cos(a), 220 + (k // 5) * 50 + 15 * math.sin(a), INK, 4, 11) for k, a in enumerate((.3, 2, 4, 5.3, 1.2, 3.3, .9, 5.9, 2.6, 4.6))) + ''.join(flame(290 + k * 73, 450, 1.15) for k in range(4)) + big(400, 510, 'The small arrows point all over the place.', 27))
KEEP = f'<path class="o" d="M90,400 L90,260 A110,110 0 0 1 310,260 L310,400 L245,400 L245,260 A45,45 0 0 0 155,260 L155,400 Z" fill="#8a93a6"/>' + rect(90, 340, 65, 60, RED, 0) + rect(245, 340, 65, 60, BLUE, 0) + big(122, 381, 'N', 30) + big(278, 381, 'S', 30) + rect(75, 404, 250, 34, STEEL, 4)
save('term.10', 'A bar across both poles', g(KEEP, 200, 0) + big(400, 485, 'keeper of soft iron', 28) + big(640, 250, 'horseshoe', 28) + big(640, 284, 'magnet', 28))
save('term.14', 'Same size, different mass', ''.join(scale(x, 330, n) + g(el(0, 0, 34, 20, f) + rect(20, -6, 110, 12, f, 6), x - 50, 296) + big(x, 450, l, 28) for x, n, f, l in ((220, '30 g', STEEL, 'steel spoon'), (580, '4 g', BLUE, 'plastic spoon'))))
save('term.12', 'One patch is one domain', patches(140, 120, 520, 330, [-90, 180, 30, 60, -40, 130]) + big(400, 510, 'In each patch all arrows point the same way.', 27))
save('term.17', 'Small, but very strong', hand(425, 150) + rect(368, 145, 64, 20, '#e6e9f0', 4) + bolt(400, 166, 260, 90, 70) + big(215, 160, 'tiny magnet', 28) + big(560, 360, 'heavy bolt', 28))
save('roots.0', 'Both push, and both pull', g(el(0, 0, 26, 80, SKIN) + rect(-30, 60, 60, 110, '#d6567c', 8), 365, 190, 1, 12) + g(el(0, 0, 26, 80, '#d3a077') + rect(-30, 60, 60, 110, '#3f8f86', 8), 435, 190, 1, -12) + arr(220, 180, 320, 180, GREEN) + arr(580, 180, 480, 180, GREEN) + g(pool(330, 90) + raft(190, 322) + smag(190, 322) + raft(610, 322) + nails(610, 322) + arr(270, 272, 370, 272, GREEN) + arr(530, 272, 430, 272, GREEN), 0, 130))
save('card.g2.10', '', rect(60, 60, 300, 480, WOOD, 4) + rect(440, 60, 300, 480, '#d9b07a', 4) + rect(330, 240, 60, 120, '#ffffff', 6) + rect(372, 265, 22, 70, DARK, 2) + rect(430, 262, 12, 76, STEEL, 2) + big(200, 200, 'cupboard', 30) + big(590, 200, 'door', 30) + big(215, 420, 'magnet', 30) + line([(260, 400), (375, 345)], 3) + big(590, 420, 'steel plate', 30) + line([(540, 395), (440, 340)], 3))
# ------------------------------------------------ things needed
_th = path('M-50,20 C-30,-50 0,50 15,0 S50,-30 50,10', 'none', 5, '#a04a7c'); _sp = spoon(-30, 0).replace('width="120"', 'width="80"')
K = {'thread2': g(_th, 0, -18, .9) + g(_th, 0, 22, .9), 'spoon2': g(_sp, 0, -18, .8) + g(_sp, 0, 22, .8), 'magnet': mag(0, 0, 100, 42, 'N', 'S', 24), 'nail': nail(-50, 0, 100, 0, 12), 'thread': _th, 'pencil': pencil(-55, 0, 115, -12), 'tape': circ(0, 0, 36, '#f3e3a0') + circ(0, 0, 18, '#fff6e0'),
 'needles': needle(-55, -14, 110) + needle(-55, 16, 110), 'needle': needle(-55, 0, 110), 'pen': rect(-50, -9, 80, 18, BLUE, 6) + rect(30, -9, 24, 18, INK, 5), 'bolt': bolt(-45, 0, 95, 0, 28), 'spoon': _sp, 'tags': ''.join(tag(-56 + k * 28, (k % 2) * 16 - 8, 'ABCDE'[k]) for k in range(5)), 'paper': page(-32, -42, 64, 84) + rows(-22, -18, 44, 4, 16),
 'bendy': rect(-46, -36, 92, 72, '#4b4f5e', 7) + rect(-52, -42, 92, 72, '#f6c56a', 7), 'sheets': ''.join(rect(-45 + k * 5, -35 + k * 4, 70, 56, '#ffffff', 2) for k in range(5)), 'fridge': rect(-34, -54, 68, 106, '#e3ecf5', 7) + line([(-34, -14), (34, -14)], 3) + line([(-22, -38), (-22, -22)], 5) + line([(-22, 0), (-22, 20)], 5),
 'scissors': line([(0, 0), (-14, -48)], 9, f'stroke="{GREY}"') + line([(0, 0), (14, -48)], 9, f'stroke="{GREY}"') + circ(-17, 24, 14, '#f9d3c9') + circ(17, 24, 14, '#f9d3c9'), 'cup': cup(0, -40, 70, 80), 'rice': path('M-46,42 L-40,-34 L40,-34 L46,42 Z', '#f6e6ad', 4, INK) + big(0, 16, 'rice', 25), 'scale': g(scale(0, -10), 0, 0, .5), 'sheet': page(-40, -30, 80, 60), 'cushion': g(cushion(0, 30), 0, 0, .55), 'clip': clip(0, -4, 1.1), 'clips': clip(-26, -4, .9) + clip(26, -4, .9), 'notebook': rect(-36, -46, 72, 92, BLUE, 6) + rect(-20, -30, 44, 28, '#ffffff', 3),
 'strip': ''.join(rect(-62 + k * 21, -14, 21, 26, '#ffffff', 1) for k in range(6)), 'arrows': ''.join(arr(-45 + k * 30, 24 if k % 2 else -24, -45 + k * 30, -24 if k % 2 else 24, INK, 6, 16) for k in range(4)), 'tub': path('M-62,-30 L62,-30 L50,36 L-50,36 Z', '#7f9fd0', 4, INK) + line([(-56, -8), (56, -8)], 5, f'stroke="{WATER}"'), 'foam': rect(-56, -26, 50, 44, FOAM, 4) + rect(8, -14, 50, 44, FOAM, 4), 'nails3': ''.join(nail(-46, -24 + k * 24, 92, 0, 9) for k in range(3)),
 'shortp': pencil(-34, 0, 74, -10), 'clay': clay(0, 22, 1.5), 'ruler': g(ruler(-62, -20, 124, 8), 0, 0), 'short2': nail(-32, -14, 64, 0, 9) + nail(-32, 14, 64, 0, 9), 'long2': nail(-60, -14, 120, 0, 10) + nail(-60, 14, 120, 0, 10), 'bowl': path('M-52,-20 Q-46,36 0,36 Q46,36 52,-20 Z', '#f6a98a', 4, INK), 'pin': pin(-35, 0, 76, 0), 'staples': g(staples(0, 14, 10), 0, 0, .7), 'plate': el(0, 0, 58, 22, '#ffffff') + el(0, 0, 38, 12, '#eef1f6'), 'clock': circ(0, 0, 42, '#ffffff') + line([(0, 0), (0, -28)], 5) + line([(0, 0), (18, 10)], 5),
 'cars': car(-34, 6, RED, .38) + car(36, 34, BLUE, .38), 'mag2': mag(-10, -20, 96, 38, 'N', 'S', 20) + mag(8, 24, 60, 28, 'N', 'S', 16), 'washer': washer(0, 0, 32), 'box': rect(-46, -42, 92, 84, '#d9b07a', 3) + rect(-34, -30, 68, 60, '#8a6238', 2), 'board': rect(-50, -36, 100, 72, '#e6c590', 3), 'squares': ''.join(rect(-44 + k * 32, -14 + (k % 2) * 8, 26, 26, '#ffffff', 1) for k in range(3))}
def kit(key, items):
    n = len(items); c = 4 if n > 6 else 3; r = -(-n // c); cw, ch = 760 / c, 560 / r; b = rect(12, 12, 776, 576, '#f3e3c3', 18)
    for k, (i, t) in enumerate(items): b += g(K[i], 20 + cw * (k % c + .5), 20 + ch * (k // c) + ch * .42, min(1.25, ch / 165)) + big(20 + cw * (k % c + .5), 20 + ch * (k // c) + ch * .88, t, 24)
    save('flow.' + key, '', b)
kit('a1', [('magnet', 'small magnet'), ('nail', 'nail'), ('thread2', '2 threads'), ('pencil', 'pencil'), ('tape', 'tape')])
kit('a2', [('magnet', 'magnet'), ('needles', '2 needles'), ('thread', 'thread'), ('tape', 'tape'), ('pen', 'pen'), ('nail', 'nail'), ('magnet', '2nd magnet'), ('bolt', 'steel bolt'), ('spoon', 'steel spoon'), ('tags', 'tags A to E'), ('pencil', 'pencil'), ('paper', 'paper')])
kit('a3', [('bendy', 'bendy magnet'), ('sheets', '10 thin papers'), ('fridge', 'steel door'), ('scissors', 'scissors'), ('pencil', 'pencil'), ('paper', 'paper')])
kit('a4', [('magnet', 'strong magnet'), ('nail', 'nail'), ('bolt', 'thick bolt'), ('thread', 'thread'), ('cup', 'cup'), ('rice', 'rice'), ('spoon', 'spoon'), ('scale', 'kitchen scale'), ('tape', 'strong tape'), ('sheet', 'sheet of paper'), ('cushion', 'cushion')])
kit('a5', [('clip', 'paper clip'), ('magnet', 'small magnet'), ('notebook', 'notebook'), ('pencil', 'pencil')])
kit('a6', [('strip', 'strip, 25 squares'), ('arrows', '25 paper arrows'), ('pencil', 'pencil'), ('paper', 'paper')])
kit('e1', [('tub', 'plastic tub'), ('foam', '2 rafts'), ('magnet', 'strong magnet'), ('nails3', '3 nails'), ('shortp', 'short pencil'), ('clay', 'clay or dough'), ('ruler', 'ruler'), ('paper', 'paper'), ('pencil', 'pencil')])
kit('e2', [('magnet', 'strong magnet'), ('short2', '2 short nails'), ('long2', '2 long nails'), ('ruler', 'ruler'), ('sheet', 'white paper'), ('pencil', 'pencil'), ('bowl', 'bowl')])
kit('e3', [('magnet', 'strong magnet'), ('nail', 'nail'), ('needle', 'needle'), ('pin', 'pin'), ('clip', 'paper clip'), ('staples', '30 staples'), ('plate', 'plate'), ('clock', 'clock'), ('pencil', 'pencil'), ('paper', 'paper')])
kit('p1', [('cars', '2 toy cars'), ('mag2', '2 magnets'), ('nails3', '3 nails'), ('clay', 'clay'), ('tape', 'tape'), ('ruler', 'ruler')])
kit('c1', [('magnet', 'magnet'), ('nail', 'nail'), ('bolt', 'bolt'), ('washer', 'washer'), ('spoon2', '2 spoons'), ('clips', 'paper clips'), ('thread', 'thread'), ('cup', 'cup'), ('rice', 'rice'), ('scale', 'kitchen scale'), ('tape', 'strong tape'), ('cushion', 'cushion')])
kit('c2', [('box', 'cardboard box'), ('board', 'cardboard'), ('magnet', 'magnet'), ('clips', 'paper clips'), ('washer', 'washer'), ('squares', 'paper squares'), ('tape', 'tape'), ('ruler', 'ruler'), ('scissors', 'scissors')])

# ------------------------------------------------ the story
ROOM = rect(-10, -10, 820, 640, '#f0e2c8', 0)
AJJI, REV, SOW = dict(col='#7a3f6e', hair='grey', skirt='#b5473a', grown=True), dict(col='#3f7fb5', hair='plait', skirt='#2f4f7f'), dict(col='#f2b632', skirt='#e8583b', hair='plait')
KHAN, MOH = dict(col='#3f8f86', hair='bun', skirt='#2f6f68', grown=True), dict(col='#dfe4ee', grown=True)
def top(x, y, f): return path(f'M{x-24},{y-34} L{x+24},{y-34} L{x},{y} Z', f, 4, INK) + rect(x - 4, y - 50, 8, 16, f, 2)
def toys(): return rect(480, 130, 300, 16, WOOD, 3) + top(530, 130, RED) + top(600, 130, GREEN) + top(670, 130, AMB) + g(el(0, -26, 34, 24, '#e8583b') + circ(34, -34, 17, '#e8583b') + path('M48,-30 q12,14 4,30', 'none', 8, '#e8583b') + rect(-26, -12, 12, 14, '#e8583b', 2) + rect(10, -12, 12, 14, '#e8583b', 2), 735, 128)
def engine(x, y, s=1, mark=True, face=False): # x = the flat back, on the right; the magnet is inside it
    b = rect(-190, -74, 190, 44, '#c0452f', 6) + rect(-70, -128, 70, 60, '#c0452f', 6) + rect(-52, -114, 34, 28, '#fff6e0', 3) + rect(-160, -104, 22, 32, AMB, 3) + ''.join(circ(k, -20, 20, AMB) + dot(k, -20, 4) for k in (-155, -95, -35))
    if mark: b += f'<rect x="-22" y="-66" width="18" height="30" fill="#5b6070" stroke="{INK}" stroke-width="3" stroke-dasharray="5 4"/>'
    if face: b += circ(-186, -54, 24, '#fff6e0') + dot(-194, -58, 3.5) + dot(-180, -58, 3.5) + path('M-196,-48 q9,9 18,0', 'none', 3, INK)
    return g(b, x, y, s)
def carriage(x, y, s=1, load=0): # x = the flat front, on the left, with the nail in it
    b = nail(0, -52, 46, 0, 9) + f'<path class="o" d="M8,-90 L150,-90 L150,-30 L8,-30 Z" fill="#3f8f4f"/>' + line([(8, -52), (46, -52)], 4, f'stroke="{STEEL}" stroke-dasharray="6 5"') + rect(-1, -62, 9, 20, STEEL, 2) + ''.join(circ(k, -20, 20, AMB) + dot(k, -20, 4) for k in (40, 118))
    return g(b + (clay(80, -88, 1 + .35 * load) if load else ''), x, y, s)
lathe = rect(330, 400, 330, 22, DARK, 4) + rect(330, 320, 46, 82, DARK, 5) + rect(620, 320, 40, 82, DARK, 5) + rect(376, 352, 30, 18, STEEL, 2) + line([(606, 361), (622, 361)], 12, f'stroke="{STEEL}"') + path('M406,344 Q440,322 470,340 Q500,362 530,338 Q570,322 606,350 L606,372 Q570,400 530,384 Q500,362 470,382 Q440,400 406,378 Z', '#e6c594', 4, INK) + path('M406,344 Q440,322 470,340 L470,382 Q440,400 406,378 Z', RED, 4, INK)
spin = ''.join(path(f'M{x},{y} q16,-22 40,-14', 'none', 4, GREY) for x, y in ((520, 316), (560, 318))) + arr(556, 300, 566, 306, GREY, 4, 11)
TAB = lambda y=430: table(y) + rect(30, y + 26, 30, 180, WOOD, 2) + rect(730, y + 26, 30, 180, WOOD, 2)
FLOOR = rect(-10, 545, 820, 70, '#dcc59a', 0)
save('story.0', None, ROOM + FLOOR + toys() + people(560, 262, 1.25, hands=((-62, 54), (34, 52)), mouth='flat', **AJJI) + people(160, 310, 1.35, hands=((-36, 70), (40, 60)), **REV) + TAB(422) + lathe + spin + g(rect(-10, -66, 20, 70, RED, 4), 482, 335, 1, 20))
bagK = g(path('M-16,-34 q16,-34 32,0', 'none', 6, INK) + rect(-30, -34, 60, 60, '#8b2f6b', 6), 752, 500)
save('story.2', None, ROOM + FLOOR + people(405, 300, 1.25, hands=((-76, 42), (90, 42)), **REV) + people(110, 262, 1.3, hands=((-30, 100), (40, 100)), mouth='flat', **MOH) + people(680, 270, 1.3, hands=((-34, 90), (54, 142)), **KHAN) + TAB() + bagK + engine(330, 430) + carriage(480, 430) + arr(600, 312, 530, 312, GREEN) + big(228, 250, 'magnet inside', 24) + line([(262, 262), (316, 360)], 3) + big(520, 505, 'nail', 24) + line([(516, 484), (492, 388)], 3))
save('story.3', None, ROOM + FLOOR + people(440, 205, 1.25, hands=((-100, 64), (44, 60)), mouth='o', **REV) + people(680, 190, 1.3, hands=((-20, 70), (30, 70)), mouth='sad', **MOH) + TAB(370) + engine(330, 370) + carriage(366, 370) + ''.join(path(f'M{x},{y} q-10,14 0,28', 'none', 4, GREY) for x, y in ((118, 280), (104, 286))) + arr(150, 230, 210, 230, GREEN) + people(260, 482, 1, hands=((-30, 44), (34, 44)), mouth='o', sit=1, **SOW) + clay(262, 540, 1))
save('story.4', None, ROOM + FLOOR + people(110, 262, 1.3, hands=((-30, 100), (40, 100)), mouth='o', **AJJI) + people(285, 300, 1.2, hands=((-30, 90), (40, 90)), mouth='o', **REV) + people(480, 250, 1.3, hands=((-34, 100), (34, 100)), mouth='o', **MOH) + people(690, 335, 1.15, hands=((-92, 22), (-62, 44)), **SOW) + TAB() + engine(330, 430) + carriage(470, 430) + arr(352, 250, 420, 250, GREEN) + big(384, 232, 'rolls', 24, GREEN))
save('story.5', None, ROOM + FLOOR + toys() + people(535, 275, 1.3, hands=((-34, 90), (80, 30)), **MOH) + people(715, 340, 1.15, hands=((-46, 20), (30, 74)), **SOW) + people(140, 300, 1.2, hands=((-30, 90), (36, 90)), **REV) + TAB() + engine(300, 430, 1, False, True) + carriage(302, 430) + line([(639, 314), (658, 352)], 3) + circ(660, 370, 19, RED) + circ(660, 370, 9, AMB))

# ------------------------------------------------ three cards of the game KEEP or DROP
save('g2.06', None, rect(190, 90, 420, 440, '#aab2c0', 16) + circ(390, 270, 158, '#e6ebf4') + circ(390, 270, 40, STEEL) + dot(390, 270, 10) + path('M300,180 Q330,140 390,136', 'none', 7, '#ffffff') + path('M545,470 L575,440 L440,262 L420,262 Z', DARK, 4, INK) + circ(556, 462, 26, STEEL) + rect(410, 250, 30, 18, INK, 2) + ''.join(circ(x, y, 9, DARK) for x, y in ((212, 112), (588, 112), (212, 508), (588, 508))) + rect(230, 470, 150, 36, GREEN, 4))
save('g2.09', None, g(path('M0,-13 Q-16,0 0,13 L330,7 L470,0 L330,-7 Z', '#dfe4ee', 5, INK) + el(34, 0, 22, 5, '#fff6e0'), 170, 400, 1, -24) + path('M200,386 Q120,300 210,250 T330,160', 'none', 6, RED))
def bud(x, f): return f'<g transform="translate({x} 210) scale({f} 1)">' + rect(-4, 20, 26, 130, '#ffffff', 12) + circ(0, 0, 48, '#ffffff') + el(-36, 0, 20, 34, DARK) + ''.join(dot(-36 + a, b, 3, '#ffffff') for a, b in ((0, -16), (-6, 0), (6, 0), (0, 16))) + '</g>'
save('g2.12', None, path('M288,360 Q300,440 400,450 Q500,440 512,360', 'none', 9, INK) + path('M400,450 Q400,520 470,520 T600,560', 'none', 9, INK) + bud(280, 1) + bud(520, -1) + rect(388, 436, 24, 34, '#ffffff', 5) + rect(590, 546, 70, 24, DARK, 5) + line([(660, 558), (700, 558)], 10, f'stroke="{AMB}"'))
