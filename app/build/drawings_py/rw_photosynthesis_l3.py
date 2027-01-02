"""Pictures for Photosynthesis L3 (cards, steps, flashcards).
python3 app/build/drawings_py/rw_photosynthesis_l3.py <out dir>   writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, el, poly, line, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big

RED, BLUE, GREEN, LEAF, DARKL, BROWN, GOLD, WATER, TAN, PURPLE, GREY = '#d9412b', '#2f6fd0', '#2f8f3a', '#5fae4a', '#3f7d33', '#8b5a2b', '#ffc93c', '#cfe8fa', '#f0d9b5', '#2b2a5c', '#c9ccd6'
out = {}
def t(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def arr(x1, y1, x2, y2, col=INK, w=6):
    an = math.atan2(y2 - y1, x2 - x1); h = 12 + w * 1.6
    bx, by = x2 - h * math.cos(an), y2 - h * math.sin(an)
    p = [(x2, y2)] + [(bx + s * h * .55 * math.sin(an), by - s * h * .55 * math.cos(an)) for s in (1, -1)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in p)}" fill="{col}"/>'
def sun(x, y, r=42):
    return ''.join(thin(x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a), x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a), '#f0a020', 5) for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, r, GOLD)
def lf(x, y, s=1, rot=0, f=LEAF, vein=True):
    b = path('M-130,0 Q-50,-75 130,0 Q-50,75 -130,0 Z', f) + path('M-165,0 L110,0', w=3)
    if vein: b += ''.join(path(f'M{k},0 L{k + 26},{-26 if k < 30 else -14} M{k},0 L{k + 26},{26 if k < 30 else 14}', w=2.5) for k in (-85, -45, -5, 40))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def discs(x, y, n=10, per=5, gap=21):
    return ''.join(f'<ellipse class="o" style="stroke-width:2.5" cx="{x + (k % per - (per - 1) / 2) * gap}" cy="{y - (k // per) * 14}" rx="10" ry="6" fill="{LEAF}"/>' for k in range(n))
def cup(x, y, w=130, h=170, lvl=.4, d=0, lab=None, f=WATER, top=False):
    wy = y - h * lvl; i = 8
    b = path(f'M{x - w / 2 + i},{wy} L{x - w / 2 + 14},{y - 3} L{x + w / 2 - 14},{y - 3} L{x + w / 2 - i},{wy} Z', f, 1, '#9cc4e4') if lvl else ''
    b += path(f'M{x - w / 2},{y - h} L{x - w / 2 + 12},{y} L{x + w / 2 - 12},{y} L{x + w / 2},{y - h}')
    if d: b += discs(x, wy + 20 if top else y - 12, d)
    if lab: b += t(x, y + 42, lab, 34)
    return b
def table(y=480, f=TAN): return rect(-10, y, 820, 400, f, 0)
def A(x, y, k, r=26):
    f = {'C': '#33343f', 'O': RED, 'H': '#ffffff'}[k]
    return circ(x, y, r * (.72 if k == 'H' else 1), f)
def co2(x, y, r=26): return thin(x - r * 1.9, y, x + r * 1.9, y, INK, 7) + A(x - r * 1.95, y, 'O', r) + A(x + r * 1.95, y, 'O', r) + A(x, y, 'C', r)
def h2o(x, y, r=26): return A(x - r * .95, y + r * .85, 'H', r) + A(x + r * .95, y + r * .85, 'H', r) + A(x, y, 'O', r)
def o2(x, y, r=26): return A(x - r * .95, y, 'O', r) + A(x + r * .95, y, 'O', r)
def sugar(cx, cy, s=1):
    R, r = 82 * s, 20 * s; b = a = ''
    def P(an, q): return cx + q * math.cos(an), cy + q * math.sin(an)
    ang = [math.radians(-30 + 60 * k) for k in range(6)]  # 0 = C5 … the ring oxygen is the last one
    kinds = 'CCCCCO'; ring = [P(x, R) for x in ang]
    for k in range(6): b += thin(*ring[k], *ring[(k + 1) % 6], INK, 6 * s)
    def bond(p, q, k): return thin(*p, *q, INK, 5 * s), A(*q, k, r)
    for k in range(5):
        an, p = ang[k], ring[k]
        if k < 4:
            o = P(an + .24, R + 58 * s); h = P(an + .33, R + 92 * s); h2 = P(an - .32, R + 44 * s)
            for z in (bond(p, h2, 'H'), bond(p, o, 'O'), bond(o, h, 'H')): b += z[0]; a += z[1]
        else:
            c = P(an, R + 62 * s); h0 = P(an - .36, R + 42 * s)
            o = (c[0] + 4 * s, c[1] - 58 * s); h = (c[0] + 36 * s, c[1] - 78 * s); h3 = (c[0] - 45 * s, c[1] - 24 * s); h4 = (c[0] - 42 * s, c[1] + 26 * s)
            for z in (bond(p, c, 'C'), bond(c, o, 'O'), bond(o, h, 'H'), bond(c, h3, 'H'), bond(c, h4, 'H'), bond(p, P(an + .42, R + 42 * s), 'H')): b += z[0]; a += z[1]
    for k in range(6): a += A(*ring[k], kinds[k], r)
    return b + a
def key(y=560, xs=(150, 380, 610)):
    return ''.join(A(x, y, k, 18) + t(x + 28, y + 9, n, 25, a='start') for x, k, n in zip(xs, 'COH', ('carbon', 'oxygen', 'hydrogen')))
def child(x, y, s=1, shirt='#f2994a', hands=((-62, -110), (62, -110)), skin='#a8693f', hair='plait', legs='#3d4f8a', extra=''):
    b = rect(-30, -95, 24, 92, legs, 8) + rect(6, -95, 24, 92, legs, 8) + el(-20, 0, 20, 9, '#4a3326') + el(20, 0, 20, 9, '#4a3326')
    for sx, (hx, hy) in zip((-1, 1), hands):
        b += f'<path d="M{sx * 32},-185 L{hx},{hy}" stroke="{INK}" stroke-width="25" stroke-linecap="round" fill="none"/><path d="M{sx * 32},-185 L{hx},{hy}" stroke="{skin}" stroke-width="17" stroke-linecap="round" fill="none"/>'
    b += path('M-38,-88 L-36,-190 Q-34,-206 -14,-206 L14,-206 Q34,-206 36,-190 L38,-88 Z', shirt)
    if hair == 'plait': b += path('M-34,-262 Q-58,-230 -48,-196 M34,-262 Q58,-230 48,-196', w=14, col='#1b1b24')
    b += circ(0, -246, 40, skin) + path('M-41,-246 Q-44,-292 0,-292 Q44,-292 41,-246 Q24,-274 0,-272 Q-24,-274 -41,-246 Z', '#1b1b24', 2)
    b += dot(-14, -244, 4.5) + dot(14, -244, 4.5) + path('M-11,-225 Q0,-216 11,-225', w=3) + extra
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def pot(x, y, w=150, h=120): return path(f'M{x - w / 2},{y - h} L{x - w / 2 + 20},{y} L{x + w / 2 - 20},{y} L{x + w / 2},{y - h} Z', '#c8683c') + rect(x - w / 2 - 10, y - h - 18, w + 20, 26, '#d97c4c', 5)
def plant(x, y, s=1, f=LEAF):
    b = path(f'M{x},{y} L{x},{y - 180 * s}', w=8, col=DARKL)
    for k, (dy, r) in enumerate(((-50, -25), (-80, 205), (-120, -35), (-150, 215), (-180, -90))): b += lf(x + (0 if r == -90 else 62 * s * (1 if k % 2 == 0 else -1)), y + dy * s - (35 * s if r == -90 else 24 * s), .42 * s, r, f, False)
    return b
def tree(x, y, s=1):
    return path(f'M{x - 26 * s},{y} Q{x - 14 * s},{y - 90 * s} {x - 30 * s},{y - 170 * s} L{x + 30 * s},{y - 170 * s} Q{x + 14 * s},{y - 90 * s} {x + 26 * s},{y} Z', BROWN) + ''.join(circ(x + a * s, y - b * s, c * s, '#4c9a3f') for a, b, c in ((-75, 205, 62), (75, 205, 62), (0, 265, 78), (0, 190, 55)))
def stone(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path('M-60,0 Q-50,-38 5,-36 Q62,-30 60,4 Q52,36 0,36 Q-52,34 -60,0 Z', '#d8b878') + path('M-44,-6 Q0,-22 46,-4 M-42,8 Q0,2 46,12 M-30,20 Q4,18 34,22', w=2.5, col='#a98348') + '</g>'
def hand(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-190,70 L-90,20 Q-70,-20 -40,-10 L110,-10 Q128,-4 112,12 L60,16 L124,20 Q138,30 120,38 L60,40 L108,48 Q118,60 98,64 L10,72 Q-60,96 -190,120 Z', '#a8693f') + '</g>'
def page(title, lines, x=130, w=540, gap=130, y0=170):
    b = table(520) + rect(x, 40, w, 500, '#ffffff', 10) + (t(x + w / 2, 95, title, 31) if title else '')
    for k, l in enumerate(lines):
        y = y0 + k * gap; b += t(x + 35, y, l, 28, a='start') + thin(x + 35, y + 55, x + w - 35, y + 55, '#b9bccb', 3)
    return b + f'<g transform="translate({x + w + 48} 400) rotate(20)">' + rect(-12, -120, 24, 180, GOLD, 3) + poly([(-12, 60), (12, 60), (0, 92)], '#e9c9a0') + '</g>'
def scale(x, y, w=230): return rect(x - w / 2, y - 64, w, 64, '#dfe3ea', 10) + rect(x - w / 2 + 12, y - 78, w - 24, 16, '#aab0bf', 5) + rect(x - 50, y - 50, 100, 36, '#eef7e4', 4) + t(x + 30, y - 23, 'g', 25)
def bowl(x, y, w=180, h=70, f=GREY): return path(f'M{x - w / 2},{y - h} Q{x - w / 2 + 14},{y} {x},{y} Q{x + w / 2 - 14},{y} {x + w / 2},{y - h} Z', f)
def box(x, y, w, h): return rect(x, y, w, h, '#c99a5b', 4) + thin(x, y + 24, x + w, y + 24, INK, 3)
def carton(x, y, w=170, h=210): return path(f'M{x - w / 2},{y} L{x - w / 2},{y - h} L{x + w / 2},{y - h} L{x + w / 2},{y} L{x + w / 2 - 14},{y} L{x + w / 2 - 14},{y - h + 14} L{x - w / 2 + 14},{y - h + 14} L{x - w / 2 + 14},{y} Z', '#c99a5b') + f'<rect x="{x - w / 2 + 16}" y="{y - h + 16}" width="{w - 32}" height="{h - 16}" fill="#3a3550"/>'
def clock(x, y, r=45): return circ(x, y, r, '#fff') + thin(x, y, x, y - r * .65, INK, 5) + thin(x, y, x + r * .45, y + r * .2, INK, 5)
def eye(x, y): return path(f'M{x - 42},{y} Q{x},{y - 40} {x + 42},{y} Q{x},{y + 40} {x - 42},{y} Z', '#fff') + circ(x, y, 15, '#6b4a3a') + dot(x, y, 6)
def dropper(x, y, drop=True): return path(f'M{x - 9},{y - 100} L{x - 9},{y - 30} L{x},{y} L{x + 9},{y - 30} L{x + 9},{y - 100} Z', '#a8683a') + rect(x - 15, y - 150, 30, 52, '#4a3140', 10) + (path(f'M{x},{y + 12} Q{x + 14},{y + 36} {x},{y + 40} Q{x - 14},{y + 36} {x},{y + 12} Z', '#8a4a1c', 2.5) if drop else '')
def star(x, y, r, f): return poly([(round(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5)), round(y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5))) for k in range(10)], f)
def card(x, y, s, f, w=150, h=90): return rect(x - w / 2, y - h / 2, w, h, f, 10) + ''.join(t(x, y + 9 + (k - (len(s) - 1) / 2) * 30, l, 24) for k, l in enumerate(s))
def bean(x, y, r=0, f='#7b2d26'): return el(x, y, 15, 10, f, r)
def lamp(x, y, off=False): return rect(x - 45, y - 12, 80, 12, '#5b6270', 5) + path(f'M{x - 5},{y - 12} L{x - 28},{y - 90} L{x + 4},{y - 150}', w=9) + poly([(x - 12, y - 178), (x + 22, y - 190), (x + 52, y - 128), (x + 6, y - 126)], '#2aa198') + ('' if off else el(x + 32, y - 122, 22, 9, GOLD, -5))
def bubbles(x, y, n=5, d=-34, r=9): return ''.join(circ(x + (8 if k % 2 else -8), y + k * d, r - k % 3, '#ffffff') for k in range(n))
def sprig(x, y, h=130): return path(f'M{x},{y} L{x},{y - h}', w=6, col=DARKL) + ''.join(path(f'M{x},{y - k} q-22,-4 -30,-16 M{x},{y - k} q22,-4 30,-16', w=5, col=LEAF) for k in range(8, int(h) - 8, 17)) + rect(x - 9, y - 24, 18, 32, 'none', 9)
def arrow_lab(x1, y1, x2, y2, s, lx, ly, col=INK, size=27, a='middle'): return arr(x1, y1, x2, y2, col) + t(lx, ly, s, size, col, a)

# ---- opening and cards
lorry = rect(500, 420, 150, 84, '#e08a3c', 6) + path('M650,504 L650,440 L696,440 L722,472 L722,504 Z', '#3f86c9') + circ(545, 508, 21, '#3a3a44') + circ(690, 508, 21, '#3a3a44')
out['hook'] = '<rect width="800" height="600" fill="#dff0fb"/>' + table(505, '#cfe3b0') + tree(610, 480, 1.28).replace('#4c9a3f', '#3f8f3a') + lorry + hand(215, 385, 1.2) + stone(200, 332, 1.0, -6) + t(200, 265, 'a mango stone') + t(400, 575, 'How does this turn into a whole tree?', 32)
def heavy(x, s, a, b, top): return pot(x, 400, 190, 110) + tree(x, 282, s) + t(x, 40, top, 30) + t(x, 450, 'tree: ' + a, 29, GREEN) + t(x, 492, 'dry soil: ' + b, 29, BROWN)
out['expl.0'] = heavy(200, .28, 'about 2 kg', '91 kg', 'at the start') + heavy(590, .66, 'about 77 kg', '60 g less', 'five years later') + arr(330, 300, 450, 300, INK, 8) + t(400, 560, 'He gave the tree only water. (Not to scale.)', 28)
out['expl.0.0'] = ''.join(rect(60 + (k % 15) * 26, 420 - (k // 15) * 56, 23, 50, '#f3d9a0', 3) for k in range(75)) + t(255, 120, 'what the tree gained', 29, GREEN) + t(255, 515, '75 packets of 1 kg', 29) + t(630, 120, 'what the soil lost', 29, BROWN) + ''.join(el(560 + (k % 2) * 130, 300 + (k // 2) * 100, 42, 24, GREY) + path(f'M{530 + (k % 2) * 130},{296 + (k // 2) * 100} q30,-38 60,0 Z', BROWN, 3) + rect(600 + (k % 2) * 130, 294 + (k // 2) * 100, 38, 12, GREY, 6) for k in range(4)) + t(630, 475, '60 grams,', 29) + t(630, 515, 'about 4 tablespoons', 29)
out['expl.1.0'] = t(400, 62, 'What goes in, and what comes out', 32) + card(140, 230, ['carbon', 'dioxide'], '#d7dbe3', 190, 110) + t(140, 322, 'from the air', 25) + card(140, 420, ['water'], WATER, 190, 110) + t(140, 512, 'from the roots', 25) + arr(245, 235, 300, 285) + arr(245, 415, 300, 365) + lf(425, 325, .78) + sun(425, 145, 34) + t(510, 155, 'light', 27, a='start') + arr(425, 208, 425, 262, '#f0a020', 7) + arr(545, 285, 590, 240) + arr(545, 365, 590, 410) + card(685, 230, ['sugar'], '#ffe9b0', 180, 110) + t(685, 322, 'stays in the plant', 25) + card(685, 420, ['oxygen'], '#f7c9c0', 180, 110) + t(685, 512, 'goes into the air', 25)
def stoma(x, y, s, op):
    g = 30 if op else 6
    return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 50, 92, '#8fce74') + (path(f'M0,-62 Q{g},0 0,62 Q{-g},0 0,-62 Z', '#22301f') if op else path('M0,-70 L0,70', w=6)) + (path('M0,-92 L0,-62 M0,62 L0,92', w=4) if op else path('M0,-92 L0,92', w=3)) + '</g>'
cells = ''.join(rect(330 + (k % 7) * 64 - (k // 7 % 2) * 30, 120 + (k // 7) * 62, 60, 58, '#d5ecbd', 14, 'style="stroke-width:2"') for k in range(49))
out['expl.2'] = '<clipPath id="z"><circle cx="530" cy="310" r="205"/></clipPath>' + f'<g clip-path="url(#z)"><rect x="300" y="80" width="460" height="460" fill="#c1dfa5"/>{cells}' + stoma(450, 235, .62, True) + stoma(605, 265, .62, True) + stoma(515, 410, .62, True) + '</g><circle cx="530" cy="310" r="205" fill="none" stroke="#1f2440" stroke-width="5"/>' + lf(150, 300, .85, -20, '#8cc674') + circ(150, 300, 15, 'none').replace('fill="none"', 'fill="none" style="stroke-width:4"') + thin(160, 288, 372, 180, INK, 3) + thin(160, 312, 372, 440, INK, 3) + t(140, 430, 'the underside') + t(140, 462, 'of a leaf') + t(530, 72, 'seen through a microscope', 28) + t(530, 562, 'three stomata, the holes in the leaf', 28)
out['expl.2.0'] = t(210, 62, 'open', 34) + t(590, 62, 'closed', 34) + stoma(210, 270, 1.7, True) + stoma(590, 270, 1.7, False) + t(400, 200, 'guard', 27) + t(400, 232, 'cells', 27) + thin(362, 215, 298, 235, INK, 3) + thin(438, 215, 518, 235, INK, 3) + arr(60, 430, 180, 305, '#4d4f5c', 7) + t(112, 466, 'carbon dioxide') + t(112, 498, 'goes in') + arr(222, 310, 330, 410, RED, 7) + t(345, 466, 'oxygen', 27, RED) + t(345, 498, 'goes out', 27, RED) + t(590, 477, 'water is saved, but') + t(590, 510, 'no air gets in') + t(215, 548, 'some water escapes too', 27, BLUE)
def rays(x, y, cols, dx, dy, L): return ''.join(arr(x + k * 46, y, x + k * 46 + dx, y + dy, c, 9) for k, c in enumerate(cols))
out['expl.3'] = sun(90, 90, 44) + t(90, 190, 'sunlight') + arr(200, 120, 330, 360, RED, 11) + arr(270, 100, 400, 350, BLUE, 11) + t(178, 262, 'red', 29, RED, 'end') + t(228, 262, '', 29) + t(345, 190, 'blue', 29, BLUE, 'start') + arr(460, 345, 620, 165, GREEN, 11) + t(570, 290, 'green', 29, GREEN, 'start') + eye(660, 125) + t(660, 75, 'your eye') + lf(400, 400, 1.5) + t(400, 535, 'Red and blue go in. More of the green bounces back.', 27)
def obj(x, body, col, name): return body + t(x, 540, name, 28)
def light3(x, y): return ''.join(arr(x + dx, 130, x + dx * .55 + 8, y, c, 8) for dx, c in ((-95, RED), (-60, GREEN), (-25, BLUE)))
out['expl.3.0'] = t(400, 60, 'white light is many colours mixed', 30) + arr(180, 130, 330, 290, RED, 10) + arr(240, 110, 375, 265, GREEN, 10) + arr(300, 100, 415, 250, BLUE, 10) + arr(500, 290, 640, 190, RED, 10) + eye(690, 155) + t(690, 105, 'your eye') + circ(420, 380, 120, '#e2452f') + path('M420,268 q-40,-20 -56,6 M420,268 q40,-20 56,6 M420,268 l0,-22', w=9, col=GREEN) + t(600, 290, 'only red', 27, RED, 'start') + t(600, 322, 'bounces off', 27, RED, 'start') + t(190, 400, 'green and blue') + t(190, 432, 'are soaked up') + t(420, 560, 'a tomato', 29)
def sprouts(x, y, leafc, stem): return ''.join(path(f'M{x + k * 30},{y} q{6 * (-1) ** k},-60 0,-{120 + 14 * (k % 3)}', w=7, col=stem) + el(x + k * 30 - 13, y - 126 - 14 * (k % 3), 15, 8, leafc, 25) + el(x + k * 30 + 13, y - 126 - 14 * (k % 3), 15, 8, leafc, -25) for k in range(-3, 4))
out['expl.3.1'] = rect(50, 110, 320, 370, '#3a3550', 10) + sprouts(210, 410, '#f1dc6a', '#f5eecb') + bowl(210, 470, 250, 75) + t(210, 80, 'in a dark cupboard', 29) + t(210, 530, 'pale yellow', 29) + rect(430, 110, 320, 370, '#dff0fb', 10) + sun(690, 170, 30) + sprouts(590, 410, '#4fa63e', '#b9d98b') + bowl(590, 470, 250, 75) + t(590, 80, 'near a window', 29) + t(590, 530, 'green', 29)
def two(titleA, titleB): return table(440) + sun(70, 80, 34) + t(210, 90, titleA, 29) + t(590, 90, titleB, 29)
out['expl.4'] = two('in the light', 'in the dark') + cup(210, 440, 170, 220, .62, 10) + carton(590, 440, 240, 290) + cup(590, 438, 170, 220, .62, 10) + t(210, 490, 'same water') + t(210, 524, 'same 10 circles') + t(590, 490, 'same water') + t(590, 524, 'same 10 circles') + t(400, 575, 'Only the light is different.', 31, GREEN)
out['expl.4.0'] = two('in the light', 'in the dark') + cup(210, 440, 170, 220, .62, 10, None, '#e9f3dc') + carton(590, 440, 240, 290) + cup(590, 438, 170, 220, .62, 10) + t(210, 490, 'with baking soda') + t(590, 490, 'plain water') + t(400, 560, 'Two things are different. Not fair!', 31, RED)
def bead(x, y, r=20): return circ(x, y, r, '#ffdf7a')
def chain(pts, r=20): return path('M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in pts), w=6) + ''.join(bead(a, b, r) for a, b in pts)
out['expl.5'] = t(150, 110, 'single sugars', 29) + ''.join(bead(x, y, 22) for x, y in ((80, 190), (160, 170), (230, 220), (100, 270), (190, 300), (90, 360), (170, 390), (240, 340))) + arr(290, 280, 370, 280, INK, 8) + t(580, 110, 'a chain of sugars: starch', 29) + chain([(420 + k * 28, 280 + 70 * math.sin(k * .75)) for k in range(13)]) + t(400, 480, 'A real chain has hundreds of sugars or more.', 28) + t(400, 520, 'Each yellow ball is one sugar.', 28)
potato = path('M-130,0 Q-110,-75 0,-70 Q120,-70 130,5 Q110,72 0,70 Q-118,72 -130,0 Z', '#f6e3a4') + path('M-130,0 Q-110,-75 0,-70 Q120,-70 130,5 Q110,72 0,70 Q-118,72 -130,0 Z', w=10, col='#b98a4b')
out['expl.5.0'] = f'<g transform="translate(210 380)">{potato}</g>' + el(210, 378, 46, 28, PURPLE) + dropper(210, 290) + t(210, 500, 'raw potato') + t(210, 540, 'blue-black: starch', 28, PURPLE) + path('M470,420 Q520,330 590,325 Q660,330 710,420 Z', '#ffffff') + el(590, 352, 40, 20, '#a85f28') + dropper(590, 268) + t(590, 500, 'sugar') + t(590, 540, 'still brown: no starch', 28, '#8a4a1c') + t(400, 62, 'a drop of brown iodine on each', 30)
out['expl.5.1'] = rect(60, 60, 680, 430, '#3a3550', 10) + f'<g transform="translate(400 400) scale(1.1)">' + ''.join(path(d, w=15, col='#f3e6c4') for d in ('M-60,-50 Q-100,-150 -60,-240', 'M10,-60 Q30,-170 -5,-270', 'M70,-45 Q130,-130 110,-220')) + path('M-130,0 Q-110,-75 0,-70 Q120,-70 130,5 Q110,72 0,70 Q-118,72 -130,0 Z', '#c99a5b') + ''.join(dot(x, y, 5, '#7c5228') for x, y in ((-60, -10), (20, 20), (70, -15), (-20, 40))) + '</g>' + t(610, 180, 'pale', 28, '#fff6e0') + t(610, 212, 'shoots', 28, '#fff6e0') + t(400, 545, 'a potato in a dark cupboard, after a month', 29)
rice = ''.join(el(x, y, 15, 6, '#fff', r, 'style="stroke-width:2"') for x, y, r in ((-40, -62, 20), (-15, -72, -15), (12, -74, 30), (38, -62, -20), (-25, -56, 0), (18, -58, 10)))
def at(x, y, b): return f'<g transform="translate({x} {y})">{b}</g>'
def cotton(x, y): return ''.join(circ(x + a, y + b, 32, '#ffffff') for a, b in ((-28, 0), (28, 0), (0, -28))) + path(f'M{x - 40},{y + 26} Q{x},{y + 56} {x + 40},{y + 26} L{x},{y + 20} Z', BROWN)
def log(x, y, s=1): return at(x, y, f'<g transform="scale({s})">' + rect(-95, -34, 180, 68, '#a5713d', 30) + el(85, 0, 24, 34, '#e8c48c') + el(85, 0, 12, 18, '#d3a766') + path('M-60,-12 L20,-12 M-40,12 L40,12', w=3) + '</g>')
out['expl.6'] = bead(400, 300, 48) + t(400, 309, 'sugar', 26) + arr(400, 240, 400, 190) + arr(455, 275, 555, 225) + arr(445, 340, 540, 410) + arr(355, 340, 260, 410) + arr(345, 275, 245, 225) + at(400, 165, bowl(0, 0, 130, 50) + rice) + t(400, 62, 'rice (starch)') + log(650, 190, .9) + t(650, 265, 'wood') + cotton(620, 440) + t(620, 530, 'cotton') + rect(160, 420, 70, 100, '#f2c230', 10) + rect(180, 392, 30, 30, '#4a7a3a', 4) + t(195, 560, 'oil') + at(140, 210, bowl(0, 0, 150, 58) + el(0, -58, 72, 15, '#f0b53a')) + t(140, 255, 'dal (protein)')
out['expl.6.0'] = t(210, 70, 'starch: food', 30) + chain([(210 + 27 * math.sqrt(k + 2) * math.cos(1.95 * math.sqrt(k * 2 + 3)), 295 + 27 * math.sqrt(k + 2) * math.sin(1.95 * math.sqrt(k * 2 + 3))) for k in range(26)], 14) + t(210, 520, 'curled, easy to', 27) + t(210, 552, 'cut apart again', 27) + t(590, 70, 'cellulose: wood, cotton', 30) + ''.join(chain([(440 + k * 33, 150 + r * 62) for k in range(10)], 15) for r in range(6)) + ''.join(dashed([(456 + k * 66, 168 + r * 62), (456 + k * 66, 194 + r * 62)], '#8a8fa3', 3) for r in range(5) for k in range(5)) + t(590, 520, 'straight, side by side,', 27) + t(590, 552, 'holding on to each other', 27)
fire = path('M-60,0 Q-90,-70 -30,-120 Q-30,-70 0,-80 Q0,-140 30,-170 Q30,-100 60,-90 Q90,-40 55,0 Z', '#f2893a') + path('M-28,0 Q-44,-44 -6,-76 Q0,-40 24,-50 Q40,-18 24,0 Z', '#ffd24d', 3)
out['expl.7.0'] = table(470, '#d9cbb0') + log(180, 436) + t(180, 530, 'a dry log') + arr(290, 430, 345, 430, INK, 7) + at(450, 465, fire) + t(450, 530, 'burning') + arr(430, 275, 360, 165, '#5b6270', 8) + arr(480, 275, 550, 165, BLUE, 8) + t(310, 100, 'carbon dioxide', 28, '#4d4f5c') + t(310, 134, 'into the air', 28, '#4d4f5c') + t(600, 100, 'water vapour', 28, BLUE) + t(600, 134, 'into the air', 28, BLUE) + arr(545, 430, 600, 430, INK, 7) + path('M640,468 Q680,425 720,468 Z', '#a9a9ad') + t(680, 530, 'a little ash')
def dn(x, sky, c): return f'<rect x="{x}" width="400" height="600" fill="{sky}"/>' + pot(x + 200, 490, 150, 100) + plant(x + 200, 375, .95)
W1 = '#ffffff'
out['expl.8'] = dn(0, '#cfe9fa', INK) + dn(400, '#2c2f5e', W1) + sun(60, 70, 32) + path('M730,40 a36,36 0 1 0 26,56 a30,30 0 0 1 -26,-56 Z', '#ffe9a8') + t(200, 50, 'day', 32) + t(590, 50, 'night', 32, W1) + arr(280, 240, 352, 150, RED, 16) + t(300, 110, 'a lot of', 26, RED) + t(310, 138, '', 26) + t(345, 84, '', 26) + t(300, 82, 'oxygen out:', 26, RED) + arr(40, 200, 125, 270, '#4d4f5c', 12) + t(92, 152, 'carbon', 26) + t(92, 182, 'dioxide in', 26) + arr(480, 180, 530, 250, '#ff9a86', 6) + t(482, 130, 'a little', 26, '#ffb5a6') + t(482, 160, 'oxygen in', 26, '#ffb5a6') + arr(675, 250, 725, 190, '#d7dbe3', 6) + t(700, 145, 'a little carbon', 25, '#e6e8ee') + t(700, 173, 'dioxide out', 25, '#e6e8ee') + t(200, 540, 'makes sugar, and', 27) + t(200, 574, 'uses some', 27) + t(600, 540, 'only uses sugar', 27, W1)
out['expl.8'] = out['expl.8'].replace('>a lot of<', '>a lot<').replace('>oxygen out:<', '>oxygen out,<')
grass = ''.join(path(f'M{k * 12},30 q{(k - 1) * 7},-40 {(k - 1) * 14},-70', w=8, col=GREEN) for k in range(-3, 5))
goat = el(0, 0, 44, 24, '#b58a5f') + ''.join(rect(x, 18, 9, 36, '#9a7048', 3, 'style="stroke-width:3"') for x in (-34, -18, 16, 30)) + el(50, -28, 20, 14, '#b58a5f', 20) + path('M40,-42 q-4,-22 -18,-24 M50,-44 q0,-22 -12,-28', w=5) + dot(54, -32, 3) + path('M58,-16 l0,14', w=5)
leop = el(0, 0, 50, 22, '#efb84a') + ''.join(rect(x, 14, 10, 36, '#efb84a', 3, 'style="stroke-width:3"') for x in (-40, -22, 18, 34)) + circ(56, -18, 19, '#efb84a') + circ(46, -36, 6, '#efb84a') + circ(66, -36, 6, '#efb84a') + path('M-48,-4 q-32,-8 -28,-36', w=8, col='#c98f2a') + ''.join(dot(x, y, 4.5) for x, y in ((-30, -6), (-14, 6), (0, -8), (16, 6), (28, -6), (-4, 10))) + dot(52, -20, 3) + dot(62, -20, 3)
fish = el(0, 0, 50, 20, '#8fb3cf') + poly([(-46, 0), (-76, -20), (-76, 20)], '#8fb3cf') + dot(32, -5, 4)
shr = path('M-26,14 Q-20,-22 14,-18 Q34,-12 30,6 Q14,-4 0,2 Q-8,8 -12,20 Z', '#f3a58d', 3) + path('M28,-10 l26,-14 M28,-6 l28,0', w=2.5) + dot(20, -10, 3)
alg = ''.join(circ(x, y, 7, '#63b04b') for x, y in ((-34, -14), (-12, 10), (8, -18), (28, 6), (-30, 24), (16, 30), (40, -22)))
xs = (80, 250, 440, 650)
out['expl.9'] = t(400, 50, 'on land', 30) + sun(xs[0], 160, 36) + at(xs[1] - 5, 175, '<g transform="scale(.75)">' + grass + '</g>') + at(xs[2], 165, goat) + at(xs[3], 165, leop) + ''.join(arr(a, 165, b, 165) for a, b in ((148, 192), (318, 375), (530, 570))) + ''.join(t(x, 262, n) for x, n in zip(xs, ('the Sun', 'grass', 'goat', 'leopard'))) + thin(40, 300, 760, 300, '#b9bccb', 3) + rect(160, 365, 480, 145, WATER, 14) + t(400, 342, 'in the sea', 30) + sun(xs[0], 435, 30) + at(220, 435, alg) + at(390, 440, shr) + at(560, 435, fish) + ''.join(arr(a, 435, b, 435) for a, b in ((140, 172), (275, 340), (450, 475), (622, 655))) + child(710, 500, .42) + ''.join(t(x, 548, n, 25) for x, n in ((80, 'the Sun'), (220, 'tiny algae'), (390, 'shrimp'), (560, 'fish'), (705, 'a person')))
out['expl.10'] = t(400, 60, 'three kinds of molecule', 32) + co2(150, 240, 42) + t(150, 350, 'carbon dioxide') + t(150, 385, '1 carbon', 25) + t(150, 415, '2 oxygen', 25) + h2o(400, 225, 48) + t(400, 350, 'water') + t(400, 385, '1 oxygen', 25) + t(400, 415, '2 hydrogen', 25) + o2(650, 240, 46) + t(650, 350, 'oxygen') + t(650, 385, '2 oxygen', 25) + t(400, 480, 'Each ball is one atom:', 27) + key(530)
six = lambda f, x, y, dx, dy, r: ''.join(f(x + (k % 2) * dx, y + (k // 2) * dy, r) for k in range(6))
out['expl.10.0'] = t(165, 50, 'before', 32) + t(590, 50, 'after', 32) + six(co2, 90, 105, 145, 48, 17) + t(165, 245, '6 carbon dioxide') + six(h2o, 105, 300, 115, 55, 20) + t(165, 485, '6 water') + arr(325, 275, 395, 275, INK, 9) + sugar(545, 250, .78) + t(540, 485, '1 sugar') + ''.join(o2(755, 110 + k * 58, 17) for k in range(6)) + t(725, 485, '6 oxygen') + key()
out['expl.11'] = sun(80, 90, 40) + arr(140, 130, 205, 205, '#f0a020', 9) + t(190, 90, 'light', 28, a='start') + A(265, 315, 'H', 54) + A(375, 315, 'H', 54) + A(320, 265, 'O', 54) + t(320, 400, 'a water molecule') + arr(420, 240, 540, 150, RED, 8) + A(600, 120, 'O', 48) + t(665, 215, 'the oxygen leaves', 27, RED) + arr(430, 325, 530, 370, INK, 8) + A(580, 390, 'H', 48) + A(660, 390, 'H', 48) + t(620, 470, 'the hydrogen stays') + t(620, 504, 'to build sugar') + key(560)
out['expl.11.0'] = rect(270, 170, 250, 250, WATER, 20) + ''.join(circ(x, y, 17, LEAF) for x, y in ((320, 240), (380, 300), (450, 230), (340, 360), (470, 350), (410, 380))) + t(395, 462, 'living green cells') + t(395, 496, 'in the light') + h2o(110, 200, 30) + dot(110, 200, 11, GOLD) + t(110, 120, 'heavy water') + arr(170, 215, 262, 240) + co2(105, 380, 24) + t(112, 440, 'ordinary') + t(112, 472, 'carbon dioxide') + arr(175, 370, 262, 345) + arr(528, 250, 610, 220, RED, 8) + o2(680, 205, 30) + dot(651, 205, 11, GOLD) + dot(709, 205, 11, GOLD) + t(670, 275, 'the oxygen') + t(670, 307, 'that comes') + t(670, 339, 'out is heavy') + dot(250, 561, 11, GOLD) + t(275, 570, 'yellow dot: heavy oxygen', 26, a='start') + t(400, 60, 'the test of 1941', 31)
def bigcell(x, inner): return el(x, 290, 112, 130, '#f6d7c3') + circ(x - 38, 350, 27, '#b6a1d6') + inner
cy = lambda x, y, s=1: el(x, y, 36 * s, 21 * s, '#3ea58a') + path(f'M{x - 20 * s},{y} L{x + 20 * s},{y}', w=3)
out['expl.13.0'] = bigcell(140, '') + cy(252, 190) + arr(232, 208, 196, 240, INK, 5) + t(140, 470, 'a bigger cell takes in') + t(140, 502, 'a cyanobacterium') + arr(262, 300, 290, 300, INK, 7) + bigcell(410, cy(425, 255)) + t(415, 470, 'they go on') + t(415, 502, 'living together') + arr(532, 300, 560, 300, INK, 7) + bigcell(680, el(690, 250, 44, 25, LEAF) + path('M665,250 h50 M672,241 h36 M672,259 h36', w=3)) + t(680, 470, 'the one inside is') + t(680, 502, 'now a chloroplast', 26) + t(400, 70, 'over a very long time', 31) + t(400, 560, 'Not to scale.', 25)
def jar(x, b): return b + path(f'M{x - 90},410 L{x - 90},190 Q{x - 90},130 {x},130 Q{x + 90},130 {x + 90},190 L{x + 90},410 Z', '#cfe8fa', extra='fill-opacity=".35"')
def candle(x, lit): return rect(x - 15, 320, 30, 88, '#fff', 4) + thin(x, 320, x, 304, INK, 4) + (path(f'M{x},262 Q{x + 20},294 {x},306 Q{x - 20},294 {x},262 Z', '#ffb43a', 3) if lit else path(f'M{x},298 q-12,-16 0,-30 q12,-14 0,-30', w=4, col='#8a8fa3'))
mint = lambda x: path(f'M{x},408 L{x},250', w=6, col=DARKL) + ''.join(el(x + s * 20, y, 20, 10, LEAF, -s * 25) for y in (370, 330, 290) for s in (-1, 1)) + el(x, 245, 10, 18, LEAF)
out['expl.19.0'] = table(410) + jar(140, candle(140, False)) + jar(400, mint(400)) + jar(660, candle(660, True)) + sun(400, 65, 28) + arr(245, 290, 290, 290) + arr(505, 290, 550, 290) + t(140, 460, 'the candle') + t(140, 494, 'goes out') + t(400, 460, 'mint in the same') + t(400, 494, 'air, in the light') + t(660, 460, 'ten days later') + t(660, 494, 'a candle burns')

# ---- flashcards
wheat = path('M0,120 L0,-60', w=6, col='#b98a2e') + ''.join(el(s * 17, y, 11, 22, '#e6b94a', s * 28) for y in (-50, -15, 20, 55) for s in (-1, 1)) + el(0, -85, 11, 22, '#e6b94a')
out['term.5'] = at(130, 270, wheat) + t(130, 450, 'wheat') + el(330, 330, 105, 62, '#e7bd7e') + ''.join(dot(x, y, 7, '#a8713a') for x, y in ((290, 320), (340, 350), (370, 310), (320, 300), (390, 345))) + t(330, 450, 'roti') + thin(400, 300, 480, 190, INK, 3) + thin(400, 360, 500, 400, INK, 3) + circ(600, 270, 165, '#ffffff') + chain([(480 + k * 30, 270 + 60 * math.sin(k * .9)) for k in range(9)], 17) + t(600, 490, 'a chain of sugars') + t(400, 555, 'Starch is many sugars joined in a chain.', 29)
out['term.6'] = dropper(210, 260) + dropper(590, 260) + el(210, 370, 110, 50, '#ffffff') + el(210, 368, 46, 24, PURPLE) + el(590, 370, 110, 50, '#ffffff') + el(590, 368, 46, 24, '#a85f28') + t(210, 470, 'starch here') + t(210, 506, 'blue-black', 30, PURPLE) + t(590, 470, 'no starch here') + t(590, 506, 'stays brown', 30, '#8a4a1c') + t(400, 65, 'a drop of brown iodine', 31)

# ---- Rising Leaf Discs
def glass2(x, s1): return cup(x, 440, 150, 220, .78) + t(x, 485, s1)
spoon = lambda x, y, f: thin(x + 20, y - 20, x + 90, y - 80, '#8d93a3', 9) + el(x, y, 28, 16, GREY, -40) + el(x, y - 5, 18, 9, f, -40)
out['setup.e1.0'] = table(440) + glass2(130, 'baking soda') + t(130, 518, 'water') + spoon(120, 180, '#fff') + t(130, 60, '1/4 teaspoon') + t(130, 92, 'baking soda', 26) + glass2(330, 'plain boiled') + t(330, 518, 'water') + ''.join(path(f'M{x},150 q14,24 0,30 q-14,-6 0,-30 Z', '#f2a7d0', 3) for x in (180, 330)) + t(330, 110, '1 drop of soap') + t(330, 140, 'in each', 26) + cup(500, 440, 90, 130, 0, 0, 'A') + cup(605, 440, 90, 130, 0, 0, 'B') + cup(710, 440, 90, 130, 0, 0, 'C') + t(605, 270, 'three empty cups')
def abc(top=False):
    return table(430) + sun(140, 75, 38) + sun(660, 75, 38) + cup(140, 430, 150, 200, .42, 10) + carton(400, 430, 220, 270) + cup(400, 428, 150, 200, .42, 10) + cup(660, 430, 150, 200, .42, 10) + ''.join(t(x, 475, a, 34) for x, a in ((140, 'A'), (400, 'B'), (660, 'C'))) + t(140, 515, 'baking soda water', 25) + t(140, 548, 'light', 27, '#b97a00') + t(400, 515, 'baking soda water', 25) + t(400, 548, 'dark, under a box', 27) + t(660, 515, 'plain water', 25) + t(660, 548, 'light', 27, '#b97a00')
out['setup.e1.3'] = out['flow.e1'] = abc()
rows = range(0, 27, 3)
out['setup.e1.4'] = rect(60, 50, 510, 500, '#fff', 6) + ''.join(thin(60, 100 + k * 50, 570, 100 + k * 50, INK, 3) for k in range(9)) + ''.join(thin(x, 50, x, 550, INK, 3) for x in (210, 330, 450)) + t(135, 84, 'minutes') + ''.join(t(x, 86, a, 32) for x, a in ((270, 'A'), (390, 'B'), (510, 'C'))) + ''.join(t(135, 135 + k * 50, r, 28) for k, r in enumerate(rows)) + ''.join(t(x, 135, '0', 28) for x in (270, 390, 510)) + clock(685, 180, 60) + t(685, 285, 'every') + t(685, 318, '3 minutes') + t(685, 440, 'up to 25', 27) + t(685, 473, 'minutes', 27)
coin = lambda x, y: el(x, y, 34, 12, '#e3b341')
out['setup.e1.5'] = table(420) + ''.join(el(x, 440, 62, 18, '#fff6e0') + t(x, 510, a, 36) for x, a in ((130, 'A'), (300, 'B'), (470, 'C'))) + ''.join(coin(650 + dx, 430 - dy) for dx, dy in ((-40, 0), (40, 0), (0, 12), (-30, 22), (30, 24), (0, 36))) + t(650, 510, 'coins') + t(400, 90, 'one coin for each circle', 31) + t(400, 130, 'that floated', 31) + ''.join(dashed([(x, 400), (x, 220)], '#8a8fa3', 4) + t(x, 200, '?', 40, '#8a8fa3') for x in (130, 300, 470))
for k in ('e1.6', 'e2.5', 'e3.4', 'p1.5'): out['setup.' + k] = page(None, ['I think …', 'I saw …', 'I think it happened because …'], gap=150, y0=130)

# ---- Starch Picture
plate = lambda x, y, rx, ry: el(x, y, rx, ry, '#ffffff') + el(x, y, rx * .8, ry * .78, '#f7f7f2')
small = lambda x, y: path(f'M{x - 55},{y + 25} Q{x - 30},{y - 28} {x},{y - 30} Q{x + 30},{y - 28} {x + 55},{y + 25} Z', '#ffffff') + ''.join(dot(x + a, y + b, 2.5, '#9aa') for a, b in ((-25, 8), (0, -10), (20, 10), (-5, 12), (28, 0)))
out['setup.e2.0'] = plate(330, 330, 300, 215) + at(220, 240, f'<g transform="scale(.6)">{potato}</g>') + t(220, 315, 'raw potato', 26) + at(440, 325, '<g transform="translate(0 5) scale(1.15)">' + rice + '</g>')  + t(440, 315, 'cooked rice', 26) + small(220, 400) + t(220, 460, 'sugar', 26) + small(440, 400) + t(440, 460, 'salt', 26) + dropper(710, 330) + t(700, 420, 'iodine') + t(700, 452, 'and water', 26) + t(400, 60, 'Which of these have starch?', 32)
out['setup.e2.2'] = table(430) + bowl(300, 440, 400, 190) + el(300, 250, 200, 34, '#dbeefb') + rect(235, 130, 130, 190, '#c4c9d4', 10) + el(300, 132, 65, 18, '#d8ecc4') + lf(300, 105, .42, -60) + el(300, 318, 72, 12, '#dbeefb').replace('class="o"', '') + arr(520, 130, 378, 150, INK, 5) + t(530, 120, 'spirit in a', 27, a='start') + t(530, 152, 'small tumbler', 27, a='start') + arr(560, 255, 478, 258, INK, 5) + t(570, 245, 'very hot water', 27, a='start') + t(570, 277, 'in a bowl', 27, a='start') + rect(560, 370, 190, 60, '#5b6270', 8) + el(655, 368, 60, 10, '#333') + t(655, 470, 'stove off', 29, RED) + t(300, 490, '10 to 15 minutes', 28) + t(400, 560, 'Only a grown-up does this. No flame near it.', 28, RED)
out['setup.e2.3'] = plate(360, 400, 320, 150) + lf(370, 400, 1.55, 0, '#eee3a8') + dropper(360, 250) + dropper(500, 270) + t(430, 75, 'drops of iodine and water') + t(360, 585, 'the pale leaf on a white plate', 28)
def frame(x, b, n): return rect(x - 165, 120, 330, 330, '#ffffff', 6) + b + t(x, 500, n, 28)
out['setup.e2.4'] = frame(205, lf(205, 285, 1.05) + star(200, 285, 46, '#1b1b24'), 'photo from the first day') + frame(595, lf(595, 285, 1.05, 0, '#ffffff', False) + t(595, 300, '?', 50), 'your leaf today') + t(400, 70, 'Does the shape match?', 32)
out['flow.e2'] = frame(400, lf(400, 285, 1.05) + star(395, 285, 46, '#1b1b24'), 'black paper on a leaf, for two sunny days')

# ---- Count the Bubbles
out['setup.e3.2'] = table(360) + cup(110, 360, 110, 230, .85) + sprig(110, 345, 130) + ''.join(f'<g transform="translate({x} 0) scale(-1 1)">' + lamp(-20, 360) + '</g>' for x in (255, 420)) + ''.join(thin(165, 385, x, 385, INK, 4) + thin(x, 375, x, 395, INK, 4) + t(x, 425, n, 27) for x, n in ((265, '20 cm'), (430, '40 cm'))) + thin(165, 375, 165, 395, INK, 4) + thin(520, 40, 520, 580, '#b9bccb', 3) + carton(650, 360, 190, 270) + cup(650, 358, 110, 230, .85) + sprig(650, 343, 130) + t(650, 425, 'lamp off,') + t(650, 458, 'under a box') + t(270, 480, 'first 20 cm, then 40 cm') + t(270, 530, 'Wait 3 minutes, then count twice.', 26)
out['setup.e3.3'] = ''.join(rect(60, 60 + k * 110, 480, 84, '#fff', 8) + t(85, 112 + k * 110, n, 29, a='start') + dashed([(220, 102 + k * 110), (515, 102 + k * 110)], '#b9bccb', 4) for k, n in enumerate(('10 cm', '20 cm', '40 cm', 'lamp off'))) + ''.join(bean(660 + a, 300 + b, a) for a, b in ((-40, 0), (0, 5), (40, -2), (-22, -18), (20, -20), (0, -38), (-55, 18), (55, 18), (-15, 22), (22, 24))) + t(660, 380, 'dried beans') + t(400, 550, 'one bean for each bubble in the average', 29)

# ---- activities
out['setup.a1.0'] = '<rect width="800" height="600" fill="#dff0fb"/>' + table(470, '#cfe3b0') + tree(590, 480, 1.35) + hand(230, 420, 1.2) + stone(215, 368, .95, -6) + t(210, 300, 'a seed in your hand')
out['flow.a1'] = out['setup.a1.0']
def four(x, y, b, n): return rect(x - 85, y - 75, 170, 150, '#ffffff', 12) + b + t(x, y + 58, n, 27)
out['setup.a1.1'] = tree(400, 520, 1.45) + t(400, 400, '?', 64, '#fff6e0') + four(115, 160, path('M65,175 Q115,105 165,175 Z', BROWN), 'soil') + four(685, 160, path('M685,95 Q722,150 685,166 Q648,150 685,95 Z', '#7fbce8'), 'water') + four(115, 420, path('M62,395 q25,-22 50,0 t50,0 M62,422 q25,-22 50,0 t50,0', w=6, col='#8fa6bd'), 'air') + four(685, 420, sun(685, 405, 22), 'sunlight') + t(400, 575, 'Where did most of the wood come from?', 30)
def g3(x, n1, n2, b): return b + t(x, 480, n1) + t(x, 514, n2)
chw = lambda x, lv: path(f'M{x - 55},{440 - lv} L{x - 48},437 L{x + 48},437 L{x + 55},{440 - lv} Z', '#ffffff', 2)
out['setup.a2.0'] = table(440) + g3(130, 'stir 1 teaspoon', 'of chuna in water', cup(130, 440, 130, 200, .75, f='#eef1f4') + spoon(130, 200, '#fff')) + arr(215, 350, 290, 350) + g3(390, 'overnight, white', 'part sinks', cup(390, 440, 130, 200, .75) + chw(390, 32)) + arr(475, 350, 550, 350) + g3(670, 'pour the clear part', 'into a clean glass', cup(670, 440, 130, 200, .6)) + path('M385,60 a36,36 0 1 0 26,56 a30,30 0 0 1 -26,-56 Z', '#ffe9a8') + t(400, 565, 'A grown-up does this. Chuna hurts eyes and skin.', 27, RED)
blow = table(470) + child(250, 590, 1.3, hands=((-62, -110), (80, -180))) + cup(520, 470, 170, 250, .6, f='#e3f1fa') + thin(268, 306, 400, 260, INK, 15) + thin(268, 306, 400, 260, '#f28fb0', 9) + thin(400, 260, 512, 440, INK, 15) + thin(400, 260, 512, 440, '#f28fb0', 9) + bubbles(540, 430, 3, -32) + t(655, 420, 'clear', 27, a='start') + t(655, 452, 'limewater', 27, a='start')
out['setup.a2.1'] = blow + t(560, 130, 'Blow slowly.', 32) + t(560, 172, 'Never suck.', 32, RED)
out['flow.a2'] = blow + t(560, 150, 'What is in your breath?', 30)
mango = lambda x, y, s=1: at(x, y, f'<g transform="scale({s})">' + path('M-50,10 Q-55,-45 5,-48 Q60,-45 52,10 Q40,52 0,50 Q-42,48 -50,10 Z', '#f6b93b') + path('M5,-48 l4,-22', w=6, col=BROWN) + '</g>')
out['setup.a2.2'] = child(120, 470, 1.15) + arr(190, 190, 300, 190, '#4d4f5c', 7) + t(245, 120, 'carbon', 26) + t(245, 150, 'dioxide', 26) + lf(420, 200, .8, -10) + t(420, 300, 'a leaf takes it in') + arr(530, 200, 600, 200, INK, 7) + mango(675, 200, 1.1) + t(675, 300, 'a mango?') + t(400, 545, 'What else could the plant make from it?', 30)
out['setup.a2.3'] = table(470) + child(210, 560, 1.25, '#5b8def') + pot(580, 470, 150, 110) + plant(580, 342, 1.05) + arr(300, 235, 430, 235, '#4d4f5c', 7) + t(365, 190, 'breathe out') + arr(430, 320, 300, 320, RED, 7) + t(365, 372, 'breathe in', 27, RED) + t(400, 60, 'five times, slowly', 31)
chalk = lambda x, y, h, f='#fff': rect(x - 28, y - h, 56, h, f, 8)
out['setup.a3.3'] = rect(70, 50, 470, 500, '#ffffff', 6) + chalk(300, 470, 340) + t(300, 100, 'my chalk', 30) + t(300, 520, 'this end was in the liquid', 26) + ''.join(at(600 + k * 60, 320, rect(-14, -120, 28, 200, c, 3) + poly([(-14, 80), (14, 80), (0, 115)], '#e9c9a0')) for k, c in enumerate((GREEN, '#f5d23c', '#f0903a')))
out['flow.a3'] = bowl(400, 500, 440, 170) + el(400, 332, 218, 36, '#2f6b2c') + chalk(400, 340, 250) + lf(130, 250, .7, -40) + lf(680, 250, .7, -140) + t(400, 560, 'Which colours are in a green leaf?', 31)
out['setup.a4.1'] = sugar(370, 300, 1.45) + key(570) + t(690, 90, 'You need', 27) + t(690, 130, '6 black', 27) + t(690, 166, '12 white', 27) + t(690, 202, '6 red', 27, RED)
out['flow.a4'] = six(co2, 110, 130, 175, 62, 20) + six(h2o, 125, 350, 140, 62, 22) + arr(390, 280, 480, 280, INK, 9) + t(620, 310, '?', 110) + t(620, 400, 'What can you', 28) + t(620, 434, 'build from these?', 28) + key()
out['setup.a4.2'] = el(330, 280, 310, 245, '#ffffff') + el(330, 280, 270, 210, '#f7f7f2') + t(330, 62, 'OUT', 30) + sugar(290, 300, .9) + o2(505, 250, 20) + ''.join(A(x, y, 'O', 20) for x, y in ((690, 190), (740, 230), (680, 260), (735, 300), (690, 335), (745, 370))) + arr(655, 240, 560, 248, INK, 6) + t(400, 575, 'Join the red balls that are left, two by two.', 28)
def ptab(x, n): return el(x, 150, 165, 95, '#ffffff') + t(x, 165, n, 38) + ''.join(A(x - 90, 310 + k * 80, c, 24) + t(x - 45, 320 + k * 80, '=', 32) + rect(x - 15, 283 + k * 80, 100, 56, '#ffffff', 6) for k, c in enumerate('CHO'))
out['setup.a4.3'] = ptab(205, 'IN') + ptab(595, 'OUT') + t(400, 565, 'How many of each? Is it the same on both sides?', 29)
twigs = ''.join(thin(x1, y1, x2, y2, c, 8) for x1, y1, x2, y2, c in ((-85, -72, 60, -98, BROWN), (-60, -95, 90, -70, '#6b4423'), (-75, -84, 75, -86, '#a5713d'), (-40, -108, 50, -72, BROWN), (-20, -70, 95, -102, '#6b4423')))
out['setup.a5.0'] = table(440) + scale(230, 440) + bowl(230, 362, 190, 80) + t(230, 500, 'first the empty bowl') + arr(375, 380, 430, 380, INK, 7) + scale(580, 440) + at(580, 362, twigs) + bowl(580, 362, 190, 80) + t(580, 500, 'then bowl and twigs') + t(400, 90, 'Write down both numbers.', 31)
out['flow.a5'] = table(440) + scale(400, 440, 300) + at(400, 362, twigs) + bowl(400, 362, 220, 80) + t(400, 130, 'How much will be left after burning?', 31)
out['setup.a5.2'] = table(440) + scale(210, 440) + bowl(210, 362, 190, 80) + t(210, 500, 'when the bowl is cold') + rect(420, 110, 320, 300, '#fff', 8) + t(440, 180, 'twigs: ____ g', 29, a='start') + t(440, 260, 'what is left:', 29, a='start') + t(440, 320, '____ g', 29, a='start')
def curl(x, f): return path(f'M{x - 85},500 Q{x - 90},400 {x},395 Q{x + 80},400 {x + 85},500 Z', f) + circ(x + 92, 472, 30, '#a8693f') + path(f'M{x + 62},472 Q{x + 62},438 {x + 94},440 Q{x + 124},444 {x + 122},468 Q{x + 92},452 {x + 62},472 Z', '#1b1b24', 2)
cloth = lambda x, y, f: path(f'M{x},{y} q30,-14 56,4 l-6,80 q-26,-16 -52,-2 Z', f)
out['setup.a6.0'] = '<rect width="800" height="600" fill="#8f93b8"/>' + table(500, '#6d6f92') + curl(170, LEAF) + curl(390, LEAF) + child(655, 560, 1.1, '#f2c230', ((-60, -110), (70, -120)), extra=cloth(58, -126, GOLD)) + t(290, 360, 'two leaves, asleep', 29) + t(655, 205, 'the sunbeam', 29) + t(400, 70, 'night', 34)
out['setup.a6.1'] = '<rect width="800" height="600" fill="#fff3c4"/>' + table(540, TAN) + child(250, 570, 1.4, '#f2c230', ((-80, -250), (108, -185)), extra=cloth(-136, -262, GOLD)) + child(540, 570, 1.4, LEAF, ((-85, -270), (85, -270)), hair='short', skin='#8a5433') + t(250, 90, 'sunbeam', 30) + t(540, 90, 'leaf', 30)
out['flow.a6'] = out['setup.a6.1']
out['setup.a6.2'] = '<rect width="800" height="600" fill="#dff0fb"/>' + table(540, '#cfe3b0') + child(270, 570, 1.3, '#f2c230', ((-50, -320), (30, -330))) + child(530, 570, 1.3, '#5b8def', ((-30, -330), (50, -320))) + child(400, 585, 1.35, LEAF, ((-45, -330), (45, -330)), hair='short', skin='#8a5433') + t(400, 60, 'one tree, with arms for branches', 31)

# ---- project, challenges
out['setup.p1.0'] = table(420) + sun(90, 90, 40) + poly([(60, 500), (110, 400), (440, 400), (480, 500)], '#eeeae0') + path('M110,480 Q140,415 260,410 Q400,415 440,480 Z', BROWN) + t(270, 545, 'soil in the sun for a day') + scale(640, 440, 200) + ''.join(bean(600 + (k % 3) * 38, 352 - (k // 3) * 20, 15) for k in range(6)) + t(640, 490, '6 dry seeds')
beanp = lambda x, h: path(f'M{x},352 q-6,-{h // 2} 0,-{h}', w=6, col=DARKL) + el(x - 20, 352 - h, 22, 12, LEAF, 25) + el(x + 20, 352 - h, 22, 12, LEAF, -25) + el(x + 16, 352 - h * .55, 18, 10, LEAF, -25)
out['setup.p1.2'] = table(470) + sun(90, 90, 40) + ''.join(beanp(x, h) for x, h in ((215, 120), (255, 160), (295, 140), (335, 190), (375, 150), (410, 125))) + pot(310, 470, 270, 110) + rect(470, 120, 40, 232, '#f5cf62', 3) + ''.join(thin(470, 140 + k * 21, 486, 140 + k * 21, INK, 3) for k in range(10)) + t(490, 90, 'ruler') + path('M600,470 L610,310 L720,310 L730,470 Z', WATER) + path('M722,340 q50,20 6,80', w=10) + t(665, 280, 'plain water') + t(310, 530, '6 plants')
out['setup.p1.3'] = table(480) + pot(400, 540, 360, 150) + el(400, 385, 168, 24, BROWN) + path('M400,300 L400,70', w=8, col=DARKL) + ''.join(el(400 + s * 40, y, 42, 20, LEAF, -s * 22) for y, s in ((90, 1), (130, -1), (185, 1), (225, -1))) + ''.join(path(d, w=5, col='#e8d3a6') for d in ('M400,296 q-30,20 -36,60', 'M400,296 q4,30 -4,66', 'M400,296 q30,20 38,56', 'M400,296 q-12,24 -18,60', 'M400,296 q14,24 18,58')) + ''.join(dot(x, y, 5, BROWN) for x, y in ((370, 345), (392, 362), (424, 350), (440, 340), (380, 320), (415, 325))) + hand(300, 245, .85) + '<g transform="translate(530 335) scale(-.85 .85)">' + hand(0, 0) + '</g>' + t(170, 195, 'hold the stem') + t(630, 285, 'brush the soil off') + t(400, 580, 'all of it back into the pot', 28)
out['setup.c1.1'] = ''.join(rect(40 + k * 250, 130, 220, 330, '#ffffff', 10) + t(150 + k * 250, 185, f'idea {k + 1}', 31) for k in range(3)) + t(400, 75, 'my greenhouse on Mars', 33) + t(400, 530, 'write or draw, as strange as you like', 28)
out['setup.c1.2'] = rect(260, 200, 280, 230, '#d8a868', 6) + rect(285, 225, 230, 180, '#eaf6fb', 4) + ''.join(plant(x, 400, .5) for x in (330, 400, 470)) + t(400, 470, 'shoebox and cling film', 26) + ''.join(arr(165, y, 250, y2, c, 7) + t(155, y + 9, n, 27, c, 'end') for y, y2, n, c in ((180, 235, 'light', '#b97a00'), (315, 315, 'water', BLUE))) + t(155, 440, 'carbon', 27, a='end') + t(155, 472, 'dioxide', 27, a='end') + arr(165, 440, 250, 390, INK, 7) + arr(550, 250, 640, 215, GREEN, 7) + t(650, 220, 'food', 27, GREEN, 'start') + arr(550, 370, 640, 405, RED, 7) + t(650, 415, 'oxygen', 27, RED, 'start') + t(130, 90, 'goes in', 31) + t(690, 90, 'comes out', 31) + t(400, 550, 'Where does each one come from?', 29)
out['setup.c2.1'] = page('Which one thing will you change?', ['1. I will change', '2. I will change', '3. I will change'], gap=130, y0=180)
out['setup.c2.3'] = rect(70, 60, 660, 440, '#ffffff', 6) + ''.join(thin(70, 145 + k * 89, 730, 145 + k * 89, INK, 3) for k in range(4)) + thin(510, 60, 510, 500, INK, 3) + t(290, 113, 'what I changed', 28) + t(620, 113, 'minutes', 28) + t(95, 200, 'nothing, just like last time', 27, a='start') + ''.join(t(95, 289 + k * 89, f'idea {k + 1}: ________', 27, a='start') for k in range(3)) + t(400, 560, 'Which one was the fastest?', 31)

# ---- Leaf Kitchen
def pile(x, y, s, f): return ''.join(rect(x - 62 + k * 5, y - 45 - k * 5, 124, 90, '#fff', 8) for k in range(3)) + card(x + 10, y - 10, s, f, 124, 90)
def mat(x, y, s=1, coins=(), w=300): 
    b = rect(0, 0, 300, 440, '#ffffff', 10); sp = (('seed', 4), ('flower', 3), ('leaf 3', 2), ('leaf 2', 2), ('leaf 1', 0), ('stem', 2), ('root', 2))
    for k, (n, c) in enumerate(sp): b += rect(14, 14 + k * 60, 272, 52, '#e3f2d3' if 'leaf' in n else TAN, 8) + t(28, 49 + k * 60, n, 28, a='start') + (t(226, 49 + k * 60, f'{c} sugars' if c else 'yours', 24, a='end') if s > .8 else '') + (circ(252, 40 + k * 60, 17, '#e3b341') if n in coins else circ(252, 40 + k * 60, 17, '#ffffff'))
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
out['setup.g1.0'] = mat(30, 90, .62, ('leaf 1',)) + mat(584, 90, .62, ('leaf 1',)) + t(123, 400, 'plant mat') + t(677, 400, 'plant mat') + pile(315, 140, ['sunlight'], '#ffe9b0') + pile(470, 140, ['water'], WATER) + pile(315, 270, ['carbon', 'dioxide'], '#d7dbe3') + pile(470, 270, ['weather'], '#f7d9e6') + ''.join(rect(290 + (k % 4) * 28, 370 + (k // 4) * 28, 24, 24, '#fff', 3) for k in range(8)) + t(345, 460, 'sugars') + ''.join(circ(450 + (k % 4) * 28, 382 + (k // 4) * 28, 12, '#9fd0f2') for k in range(8)) + t(495, 460, 'oxygen') + t(400, 545, 'One mat each. Everything else in the middle.', 29)
out['setup.g1.2'] = mat(60, 80, 1, ('root', 'stem', 'leaf 1', 'leaf 2')) + rect(520, 110, 46, 46, '#fff', 4) + rect(580, 110, 46, 46, '#fff', 4) + t(573, 195, '2 sugars') + arr(500, 150, 372, 215, INK, 6) + t(570, 300, 'Pay the price on the', 27) + t(570, 334, 'space, then put a', 27) + t(570, 368, 'coin on it.', 27) + t(570, 450, 'flower first, then seed', 27)
out['setup.g1.3'] = el(400, 320, 330, 190, '#d8a868') + ''.join(circ(400 + 62 * math.sqrt(k + .6) * math.cos(k * 2.4), 320 + 33 * math.sqrt(k + .6) * math.sin(k * 2.4), 22, '#9fd0f2') for k in range(16)) + t(400, 75, 'How many oxygen bubbles?', 32) + t(400, 570, 'the middle of the table', 27)
out['setup.g1.4'] = mat(80, 80, 1, ('seed', 'flower', 'leaf 3', 'leaf 2', 'leaf 1', 'stem', 'root')) + plant(590, 410, 1.3) + circ(590, 120, 26, '#f28fb0') + dot(590, 120, 10, GOLD) + ''.join(path(d, w=6, col='#b98a4b') for d in ('M590,410 q-30,30 -50,60', 'M590,410 q0,40 4,75', 'M590,410 q30,30 52,56')) + t(590, 545, 'your whole plant') + arr(480, 300, 400, 300, INK, 6)

# ---- Photon Relay
baton = lambda x, y: rect(x - 6, y - 26, 12, 52, GOLD, 5)
def who(x, n, k, f): return card(x, 130, [n], f, 148 if len(n) > 9 else 130, 70) + (circ(x - 32, 235, 21, '#2a2a33') + ''.join(baton(x + 6 + j * 18, 235) for j in range(k)) if n != 'Sun' else ''.join(baton(x - 18 + j * 18, 235) for j in range(3)))
gx = (75, 230, 400, 560, 715)
out['setup.g2.1'] = who(gx[0], 'Sun', 3, GOLD) + who(gx[1], 'leaf', 3, '#cfe8b8') + who(gx[2], 'caterpillar', 2, '#f7d9e6') + who(gx[3], 'bird', 1, '#f7d9e6') + who(gx[4], 'mongoose', 0, '#f7d9e6') + ''.join(arr(a, 190, b, 190, INK, 5) for a, b in ((115, 185), (275, 340), (455, 510), (610, 665))) + ''.join(arr(x, 275, 435 + k * 30, 395, '#e07a1f', 5) for k, x in enumerate((245, 405, 555))) + bowl(465, 490, 240, 95, '#e9b08a') + t(465, 530, 'warmth bucket') + bowl(190, 490, 200, 95, '#c99a5b') + ''.join(circ(x, 392, 19, '#2a2a33') for x in (150, 190, 230)) + t(190, 530, 'air basket') + arr(190, 365, 205, 268, INK, 5)
out['setup.g2.1'] = out['setup.g2.1'] + t(400, 52, 'one roll drops out each time the sugar is passed on', 27) + t(715, 300, 'no rolls left', 25) + t(692, 400, 'fungus puts the', 24) + t(692, 430, 'ball back in', 24) + t(692, 460, 'the basket', 24)
def sign(s, f): return rect(-46, -180, 92, 62, f, 8) + t(0, -140, s, 27)
out['setup.g2.2'] = table(520, TAN) + child(130, 560, 1.3, '#f2994a', ((-62, -110), (95, -190)), extra=sign('SUN', GOLD)) + child(400, 560, 1.3, '#5b8def', ((-100, -200), (100, -200)), hair='short', skin='#8a5433', extra=sign('CLOUD', '#ffffff').replace('27px', '24px')) + child(670, 560, 1.3, '#f28fb0', ((-62, -110), (62, -110)), extra=sign('LEAF', '#cfe8b8')) + baton(262, 300) + t(400, 90, 'no light for 10 seconds', 32)
out['setup.g2.3'] = rect(50, 50, 400, 500, '#ffffff', 6) + t(250, 105, 'Energy chain sheet', 30) + ''.join(thin(80, 180 + k * 62, 420, 180 + k * 62, '#b9bccb', 3) for k in range(6)) + ''.join(baton(560 + k * 24, 200) for k in range(6)) + bowl(620, 270, 230, 85, '#e9b08a') + t(620, 312, 'count the rolls') + ''.join(circ(x, 415, 19, '#2a2a33') for x in (580, 620, 660)) + bowl(620, 500, 210, 85, '#c99a5b') + t(620, 542, 'count the balls')

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, b in out.items(): open(f'{d}/{k}.svg', 'w').write(wrap(b))
    print(len(out))
