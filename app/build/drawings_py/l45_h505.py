"""Code-drawn pictures (objects, flat-lays and diagrams, no people) for several Science L5 units.
python3 app/build/drawings_py/l45_h505.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, title, ground, sc, wl, tube, drop, sun, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)

# ---------- small objects, each drawn around (0,0) ----------
def o_paper(w=110, h=130, rows=4, col='#ffffff'):
    b = rect(-w / 2, -h / 2, w, h, col, 4)
    for i in range(rows): b += thin(-w / 2 + 14, -h / 2 + 24 + i * 20, w / 2 - 14, -h / 2 + 24 + i * 20, '#9aa3b8', 3)
    return b
def o_pencil():
    return g(rect(-60, -9, 100, 18, YEL, 3) + poly([(40, -9), (66, 0), (40, 9)], '#f1d3a5') + poly([(58, -3), (66, 0), (58, 3)], INK) + rect(-70, -9, 14, 18, PINK, 3), 0, 0, 1, -35)
def o_ruler(w=140):
    b = rect(-w / 2, -16, w, 32, '#f6e08a', 3)
    for i in range(int(w / 12)): b += thin(-w / 2 + 8 + i * 12, -16, -w / 2 + 8 + i * 12, -6 if i % 5 else 2, INK, 2)
    return b
def o_tumbler(f=STEEL, water=False, h=80):
    b = path('M-30,-40 L30,-40 L24,40 L-24,40 Z', f)
    if water: b += f'<path d="M-27,-18 L27,-18 L24,38 L-24,38 Z" fill="{SKY}" opacity=".85"/>'
    return b + thin(-26, -40, 26, -40, INK, 4)
def o_cup(f='#f4f0e6', fill=None):
    b = path('M-28,-26 L28,-26 L22,28 L-22,28 Z', f)
    if fill: b += f'<path d="M-25,-8 L25,-8 L22,26 L-22,26 Z" fill="{fill}"/>'
    return b + path('M28,-14 Q48,-12 44,6 Q40,16 24,14', 'none')
def o_bowl(fill=None, col='#f4f0e6'):
    b = path('M-50,-12 L50,-12 Q46,36 0,38 Q-46,36 -50,-12 Z', col)
    if fill: b = el(0, -14, 40, 20, fill) + b.replace('<path class="o"', '<path class="o"') + ''.join(circ(-28 + (i * 17) % 58, -24 + (i % 3) * 5, 7, fill) for i in range(7))
    return b
def o_clock(t=0):
    b = circ(0, 0, 50, '#ffffff')
    for i in range(12):
        a = i * math.pi / 6; b += thin(math.sin(a) * 40, -math.cos(a) * 40, math.sin(a) * 46, -math.cos(a) * 46, INK, 3)
    return b + thin(0, 0, 0, -34, INK, 4) + thin(0, 0, 22, 12, INK, 5) + thin(0, 0, -26, 18, RED, 2) + dot(0, 0, 5)
def o_coin(r=34, mark=''):
    return circ(0, 0, r, '#e8c14a') + circ(0, 0, r - 8, '#f3d878') + (text(0, 9, mark, 't') if mark else '')
def o_bottle(f='#cfeaf7', cap=True, h=120):
    t = -h / 2
    b = path(f'M-14,{t+8} L14,{t+8} L14,{t+26} Q30,{t+40} 30,{t+56} L30,{h/2-8} Q30,{h/2} 20,{h/2} L-20,{h/2} Q-30,{h/2} -30,{h/2-8} L-30,{t+56} Q-30,{t+40} -14,{t+26} Z', f)
    return b + (rect(-16, t - 4, 32, 14, RED, 3) if cap else thin(-14, t + 8, 14, t + 8, INK, 4))
def o_jug():
    return path('M-34,-50 L34,-50 L40,50 L-40,50 Z', SKY) + path('M34,-34 Q70,-30 62,10 Q56,30 38,26', 'none') + thin(-34, -50, 34, -50, INK, 5)
def o_tray(w=240, h=130, deep=True):
    return path(f'M{-w/2},{-h/2} L{w/2},{-h/2} L{w/2-14},{h/2} L{-w/2+14},{h/2} Z', '#c9ced8') + path(f'M{-w/2+16},{-h/2+16} L{w/2-16},{-h/2+16} L{w/2-26},{h/2-14} L{-w/2+26},{h/2-14} Z', '#e4e7ee', 3)
def o_dough(r=42, col='#d9b27a'):
    return el(0, 0, r, r * .75, col) + el(-r * .3, -r * .25, r * .3, r * .15, '#ecd0a2', -20).replace('class="o"', 'class="o" style="stroke-width:0"')
def o_slip(w=70, h=40, col='#ffffff', s='', rot=0):
    return g(rect(-w / 2, -h / 2, w, h, col, 3) + (T(0, 7, s, 's') if s else ''), 0, 0, 1, rot)
def o_box(w, h, f, label=''):
    return rect(-w / 2, -h / 2, w, h, f, 6) + (T(0, 7, label, 's') if label else '')
def o_book(label='', f='#2f5fa8'):
    return rect(-55, -70, 110, 140, f, 5) + rect(-55, -70, 14, 140, '#1d3f78', 3) + (T(7, -4, label, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') if label else '')
def o_lens():
    return circ(-8, -8, 36, '#e5f6ff') + circ(-8, -8, 26, '#ffffff') + g(rect(-9, -4, 18, 70, BROWN, 6), 24, 30, 1, -45)
def o_torch(col=RED):
    return rect(-60, -16, 80, 32, col, 8) + path('M20,-24 L58,-34 L58,34 L20,24 Z', STEEL) + rect(-12, -22, 12, 8, '#333', 2)
def o_scissors():
    return g(thin(-40, 0, 60, 0, INK, 5) + circ(-42, -20, 16, 'none') + circ(-42, 20, 16, 'none') + path('M-30,-8 L60,-2 L-30,8 Z', STEEL), 0, 0, 1, -20)
def o_tape(): return circ(0, 0, 40, '#f4d35e') + circ(0, 0, 18, CREAM)
def o_marker(col): return g(rect(-50, -9, 90, 18, col, 4) + rect(40, -6, 18, 12, INK, 2), 0, 0, 1, -20)
def o_phone(screen='#bfe3f5', s=''):
    return rect(-34, -60, 68, 120, '#333c55', 10) + rect(-28, -48, 56, 90, screen, 3) + (T(0, 2, s, 's') if s else '')
def o_spoon(): return g(el(-40, 0, 24, 16, STEEL) + rect(-18, -5, 80, 10, STEEL, 4), 0, 0, 1, -25)
def o_note(w=190, h=95, col='#e7d0a8', bars=False):
    b = rect(-w / 2, -h / 2, w, h, col, 4) + circ(-w / 2 + 38, 0, 24, '#f6e6c8') + thin(-w / 2 + 38, -12, -w / 2 + 38, 12, '#a9794a', 2) + rect(w / 2 - 36, -h / 2, 8, h, '#8fb0c9', 0)
    return b + T(w / 2 - 60, -h / 2 + 24, '10', 't').replace('class="t"', 'class="s"')
def o_seed_pile(n, col='#d9b02a'):
    return ''.join(circ(-40 + (i * 23) % 80, -20 + (i * 11) % 44, 7, col) for i in range(n))
def o_towel():
    return rect(-60, -40, 120, 80, '#9ad0c2', 6) + ''.join(thin(-60, -24 + i * 16, 60, -24 + i * 16, '#fff', 3) for i in range(4))
def o_shoe():
    return path('M-70,10 Q-70,-20 -30,-24 L10,-20 Q50,-14 72,6 L72,26 L-70,26 Z', '#8b5a2b') + rect(-72, 22, 146, 12, '#3b2a1a', 4) + el(40, 14, 14, 5, '#fff6e8')
def o_chappal():
    return o_shoe()
def o_pack(label, col='#e9b02a'):
    return rect(-40, -55, 80, 110, col, 4) + T(0, 6, label, 's')
def o_soap(): return rect(-45, -26, 90, 52, '#f4b8c8', 14) + T(0, 7, 'soap', 's')
def o_string():
    return path('M-60,20 Q-40,-30 0,0 T60,-10', 'none', 5, '#c4a265') + path('M-60,20 Q-30,40 10,28', 'none', 5, '#c4a265')
def o_bucket():
    return path('M-45,-40 L45,-40 L36,45 L-36,45 Z', '#4aa3df') + path('M-45,-40 Q0,-85 45,-40', 'none')
def o_sheet_clear():
    return g(rect(-70, -50, 140, 100, '#e8f6fb', 4, 'fill-opacity=".6"') + thin(-50, -30, -10, -30, '#fff', 4), 0, 0, 1, -6)
def o_strip(): return rect(-12, -60, 24, 120, '#e6e1d0', 2) + ''.join(thin(-8, -48 + i * 14, 8, -48 + i * 14, '#aaa', 2) for i in range(8))
def o_card(col, s=''): return rect(-38, -50, 76, 100, col, 6) + (T(0, 8, s, 't') if s else '')
def o_chair(): return thin(-18, -40, -18, 40, INK, 5) + rect(-22, -50, 40, 14, '#d9a066', 3) + rect(-22, 0, 52, 14, '#d9a066', 3) + thin(24, 14, 24, 44, INK, 5)
def o_chana(n=9): return ''.join(el(-36 + (i * 19) % 76, -10 + (i * 13) % 28, 9, 7, '#c89a4a') for i in range(n))
def o_plate(): return circ(0, 0, 62, STEEL) + circ(0, 0, 46, '#e4e7ee')
def o_window():
    return rect(-90, -80, 180, 160, '#bfe3f5', 4) + thin(0, -80, 0, 80, INK, 4) + thin(-90, 0, 90, 0, INK, 4) + rect(-100, 76, 200, 16, '#a9794a', 3)
def o_eraser(): return rect(-30, -14, 60, 28, '#f4a6b8', 6) + rect(-30, -14, 22, 28, '#4aa3df', 4)

def lines2(lab, n=17):
    if len(lab) <= n: return [lab]
    w = lab.split(' '); best = None
    for i in range(1, len(w)):
        a, b = ' '.join(w[:i]), ' '.join(w[i:])
        if best is None or max(len(a), len(b)) < max(map(len, best)): best = (a, b)
    return list(best)

def flat(uid, key, title_s, items, sf=1.25):
    """items: (object svg, x, y, label)"""
    b = title(title_s)
    for obj, x, y, lab in items:
        b += g(obj, x, y, sf)
        for j, ln in enumerate(lines2(lab)): b += T(x, y + 70 * sf + 22 + j * 24, ln, 's')
    put(uid, key, b)

def row2(uid, key, ttl, objs, ys=(175, 425)):
    """lay out up to 8 labelled objects in one or two rows"""
    n = len(objs); per = math.ceil(n / 2) if n > 3 else n
    items = []
    for i, (obj, lab) in enumerate(objs):
        r, c = divmod(i, per)
        cnt = per if r == 0 else n - per
        x = 400 + (c - (cnt - 1) / 2) * min(720 / per, 250)
        items.append((obj, x, ys[r] if n > 3 else 270, lab))
    flat(uid, key, ttl, items, 1.2 if n > 3 else 1.35)

# ---------- flat-lays ----------
U = 'sci.habitats.where-life-lives.L5'
row2(U, 'flow.a3', 'Land Bridge in a Tray', [(o_tray(170, 110), 'deep tray'), (o_dough(), 'stiff atta dough or clay'), (o_cup(fill=SKY), 'water in a small cup'), (g(o_ruler(150), 0, 0, 1, -10), 'ruler')])
row2(U, 'flow.c2', 'The Stowaway Check', [(o_seed_pile(15), '15 mustard seeds'), (o_bowl('#e0b040'), 'cup of chana dal'), (o_shoe(), 'chappal, wet atta paste'), (o_towel(), 'folded hand towel'),
    (o_tumbler(water=True), 'tumbler of water'), (o_bowl('#a98a5a', '#f4f0e6'), 'dry soil or sand'), (o_spoon(), 'kitchen tools'), (g(o_ruler(110), 0, 0, 1, 0), 'ruler')][:7])
U = 'sci.health.diseases-and-medicines.L5'
row2(U, 'flow.e3', 'The Label Test', [(o_tumbler(water=True), 'drinking water'), (o_bowl('#ffffff'), 'sugar'), (o_jug(), 'jug'), (o_spoon(), 'spoon'),
    (o_cup(), 'small cups or tumblers'), (g(o_slip(70, 44, '#fff7c2', 'A') + g(o_slip(70, 44, '#d6f0c8', 'B'), 14, 30, 1, 5), 0, 0), 'two paper labels'), (''.join(g(o_slip(46, 30, '#fff', '', r), -20 + i * 22, -14 + (i % 2) * 24) for i, r in enumerate((-8, 6, -4, 9))), 'slips for 4+ tasters')])
row2(U, 'flow.a1', 'Same Symptom, Different Cause', [(''.join(g(o_slip(100, 28, '#fff', '', r), 0, -50 + i * 25) for i, r in enumerate((-4, 3, -2, 5, -3))), 'five paper slips'), (o_pencil(), 'pencil')])
U = 'sci.health.diseases-of-modern-living.L5'
row2(U, 'flow.e2', 'Muscles at Work', [(o_clock(), 'clock with second hand'), (rect(-100, -16, 200, 32, '#e8d9b0', 4) + ''.join(thin(-90 + i * 20, -16, -90 + i * 20, 0, INK, 3) for i in range(10)) + T(0, -30, 'about 10 m', 's'), 'a path of 10 steps'),
    (o_paper(), 'paper'), (o_pencil(), 'pencil')])
row2(U, 'flow.ch1', 'A Movement Break', [(o_paper(), 'paper'), (o_pencil(), 'pencil'), (o_clock(), 'clock or timer'), (''.join(g(o_chair(), -75 + i * 30, 0, .55) for i in range(6)), 'six or more friends')])
U = 'sci.health.feelings-and-wellbeing.L5'
row2(U, 'flow.e1', 'The Hurry Test', [(o_bottle(cap=False), 'empty 1-litre bottle, cap off'), (o_plate(), 'steel plate with a rim'), (o_bowl('#c89a4a'), 'dry chana in a bowl'), (o_ruler(), 'ruler or tape'),
    (o_clock(), 'clock with seconds'), (o_paper(), 'notebook page'), (o_pencil(), 'pencil')])
row2(U, 'flow.e2', 'The Smile Count', [(o_paper(rows=4) + ''.join(thin(-34 + i * 8, 20, -34 + i * 8, 40, INK, 3) for i in range(4)), 'notebook page'), (o_pencil(), 'pencil'), (o_card('#fff3c0', '?'), 'a place where many people pass')])
row2(U, 'flow.a2', 'The E on Your Forehead', [(o_card('#ffffff') + T(0, 14, 'E', 't').replace('class="t"', 'class="t" style="font-size:64px"'), 'how you write it'),
    (o_card('#ffffff') + g(T(0, 14, 'E', 't').replace('class="t"', 'class="t" style="font-size:64px"'), 0, 0, -1, 0), 'how others see it'), (o_pencil(), 'pencil')])
row2(U, 'flow.a5', 'Know Their Name', [(o_paper(), 'notebook page'), (o_pencil(), 'pencil')])
row2(U, 'flow.c2', 'A Notice Without Words', [(o_paper(rows=0), 'white sheet'), (o_pencil(), 'pencil'), (''.join(g(o_card('#fff3c0', '?'), -44 + i * 44, 0, .5) for i in range(3)), '3 people who have not seen it')])
U = 'sci.health.how-diseases-spread.L5'
row2(U, 'flow.a1', 'Coin Chains', [(o_coin(40) + g(o_coin(40, ''), 70, 40), '2 coins'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
row2(U, 'flow.ch1', 'Hands That Stay Clean', [(o_bottle(), 'plastic bottle'), (o_pack('haldi'), 'turmeric packet'), (o_soap(), 'bar of soap'), (o_string(), 'string'),
    (o_bucket(), 'bucket or sink'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
U = 'sci.health.medicines-and-poisons.L5'
row2(U, 'flow.ch1', 'A Warning Label Anyone Can Read', [(o_bottle(), 'clean bottle, only held water'), (o_paper(90, 100, 0) + g(o_paper(90, 100, 0), 12, 12), 'sheets of paper'), (o_marker(RED) + g(o_marker(BLUE), 0, 26), 'markers'),
    (o_tape(), 'tape'), (o_ruler(), 'ruler or tape measure')])
U = 'sci.health.sleep.L5'
row2(U, 'flow.ch1', 'A Beach Lamp for People', [(o_torch(), 'small battery torch'), (rect(-70, -45, 140, 90, '#c9a36a', 4), 'cardboard'), (o_paper(90, 100, 0) + g(o_paper(90, 100, 0), 12, 12), 'two white sheets'),
    (o_tape(), 'paper tape'), (o_scissors(), 'scissors'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
U = 'sci.how-we-know.fair-tests.L5'
row2(U, 'flow.ch1', 'A Reading You Can Trust', [(''.join(g(o_tumbler(h=80), -46 + i * 46, 0, .7) for i in range(3)), 'three tall tumblers'), (''.join(g(o_strip(), -30 + i * 30, 0, .9) for i in range(3)), 'three newspaper strips'),
    (o_ruler(), 'ruler in mm'), (o_pack('haldi'), 'haldi or ink'), (o_phone('#fff', '0:00'), 'phone: camera, stopwatch'), (o_sheet_clear(), 'clear plastic sheet'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
U = 'sci.india.national-identity.L5'
row2(U, 'flow.e1', 'The Seventeen Languages Test', [(o_note(), 'any Indian banknote'), (o_lens(), 'hand lens'), (''.join(g(o_slip(30, 20), -50 + (i % 6) * 20, -22 + (i // 6) * 24) for i in range(17)), '17 small paper slips'),
    (o_pencil() + g(o_eraser(), 0, 40), 'sharp pencil, eraser'), (o_ruler(), 'ruler in mm'), (o_paper(), 'paper')])
row2(U, 'flow.a1', 'Read a Note Line by Line', [(o_note(), 'any Indian banknote'), (o_lens(), 'hand lens'), (o_torch(), 'window or torch'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
U = 'sci.light.colour.L5'
row2(U, 'flow.a2', 'The Window at Dusk', [(''.join(g(rect(-16, -16, 32, 32, c, 3), -64 + i * 32, 0) for i, c in enumerate(('#d83a3a', '#f6c744', '#4aa04a', '#2f6fd0', '#7a3fa0'))), '5 coloured squares'), (g(o_window(), 0, -8, .7), 'window, not facing sunset'),
    (o_clock(), 'clock or phone'), (o_paper(), 'paper'), (o_pencil(), 'pencil')])
row2(U, 'flow.a3', 'More Sensors, More Colours?', [(''.join(g(o_card('#ffffff'), -66 + (i % 4) * 44, -30 + (i // 4) * 62, .4) for i in range(7)), '7 animal cards'), (o_paper(), 'a sheet of paper'), (o_pencil(), 'pencil')])
U = 'sci.light.lasers.L5'
row2(U, 'flow.a3', 'Four Voices on Laser Weapons', [(''.join(g(o_paper(80, 100, 3), -45 + i * 30, -10 + (i % 2) * 14, 1, (-6, 4, -3, 6)[i]) for i in range(4)), 'four sheets of paper'), (o_pencil(), 'pencil')])
U = 'sci.light.shadows.L5'
row2(U, 'flow.a3', 'One Clock or Two?', [(o_paper(), 'paper'), (''.join(g(o_slip(70, 40, '#fff'), 0, -44 + i * 44) for i in range(3)), '3 paper slips')])

# ---------- diagrams ----------
def lab(x, y, s, a='middle'): return T(x, y, s, 's', a)
def star(cx, cy, r1, r2, n, f):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2; a = math.pi * i / n
        pts.append((cx + r * math.sin(a), cy - r * math.cos(a)))
    return poly(pts, f)
def fish(x, y, s=1, f=ORG, flip=1):
    return g(el(0, 0, 50, 26, f) + poly([(-44, 0), (-76, -24), (-76, 24)], f) + dot(26, -6, 5) + thin(8, -16, 8, 16, INK, 3), x, y, s * flip if False else s) if flip == 1 else g(el(0, 0, 50, 26, f) + poly([(-44, 0), (-76, -24), (-76, 24)], f) + dot(26, -6, 5), x, y, 1) 
def bead_chain(x, y, cols, r=9):
    return ''.join(circ(x + i * (2 * r - 2), y, r, c) for i, c in enumerate(cols))
BEADS = ['#e8593b', '#f6c744', '#4aa3df', '#7ab648', '#a05cc0']

U = 'sci.health.medicines-and-poisons.L5'
shelf = rect(60, 380, 680, 22, '#a9794a', 4) + rect(60, 200, 680, 22, '#a9794a', 4) + rect(80, 100, 640, 18, '#a9794a', 3)
box = g(rect(0, 0, 130, 160, '#ffffff', 4) + rect(0, 0, 130, 44, BLUE, 4) + T(65, 32, 'tablets', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + ''.join(circ(30 + (i % 3) * 35, 80 + (i // 3) * 30, 11, '#fff3c0') for i in range(6)), 150, 220)
strip = rect(0, 0, 150, 58, '#d8dde6', 4) + ''.join(circ(24 + i * 34, 29, 12, '#fff3c0') for i in range(4))
note = g(o_paper(150, 190, 0) + T(-48, -62, 'Rx', 't') + ''.join(thin(-50, -34 + i * 22, 48, -34 + i * 22, '#7a86a3', 3) for i in range(6)), 0, 0, 1, 4)
put(U, 'term.0', title('At the pharmacy') + shelf + g(box, 0, 0) + g(strip, 360, 330, 1) + g(note, 580, 290, 1) + sc(rect(0, 0, 130, 80, '#f6e08a', 4) + T(65, 48, 'syrup', 's'), 480, 120, .9).replace('x', 'x', 0)
    + lab(215, 585, 'tablet strip in a box') + lab(580, 585, "doctor's note"))
# expl.23 emergency
bot = o_bottle(cap=False, h=130)
nosalt = g(o_tumbler(water=True), 0, 0) + g(o_spoon(), 55, 20, .8) + thin(-50, -52, 80, 62, RED, 9) + thin(80, -52, -50, 62, RED, 9)
hosp = rect(-60, -60, 120, 120, '#ffffff', 8) + rect(-12, -42, 24, 84, RED, 2) + rect(-42, -12, 84, 24, RED, 2)
ph = rect(-48, -62, 96, 124, '#333c55', 10) + rect(-42, -50, 84, 92, '#ffffff', 3) + T(0, -14, '112', 't') + T(0, 14, '1800', 's').replace('class="s"', 'class="s" style="font-size:18px"') + T(0, 36, '116 117', 's').replace('class="s"', 'class="s" style="font-size:18px"')
put('sci.health.medicines-and-poisons.L5', 'expl.23', title('If someone swallows poison') + g(ph, 140, 250, 1.7) + g(hosp, 400, 250, 1.4) + g(nosalt, 660, 250, 1.4)
    + lab(140, 420, 'call at once') + lab(400, 420, 'go to hospital') + lab(660, 420, 'no salt water') + g(bot, 250, 490, .6) + lab(440, 505, 'take the bottle with you'))
# story.2 notebook with cassava
page = rect(40, 80, 370, 440, '#ffffff', 6) + ''.join(thin(60, 130 + i * 38, 390, 130 + i * 38, '#cfd6e6', 2) for i in range(10)) + thin(80, 80, 80, 520, '#e8a0a0', 3)
chem = rect(95, 250, 56, 50, '#d8ecf9', 6) + T(123, 285, '+', 't') + rect(175, 250, 56, 50, '#fde6c8', 6) + arrow(240, 275, 280, 275) + T(338, 287, 'HCN', 't')
pot = path('M520,330 L720,330 L705,470 Q620,495 535,470 Z', '#8a8f9e') + rect(510, 318, 220, 20, '#aab0bd', 6) + ''.join(el(570 + i * 42, 396 + (i % 2) * 20, 18, 12, '#f1e6c4') for i in range(4)) \
    + path('M730,360 Q770,370 765,410', 'none') + path('M720,330 L760,300 L772,320 L735,350', '#8a8f9e')
pour = ''.join(path(f'M{768+i*8},{338+i*18} Q{776+i*8},{380+i*18} {772+i*8},{410+i*18}', 'none', 4, BLUE) for i in range(2)) + ''.join(drop(770 + i * 12, 478 + (i % 2) * 14, .5) for i in range(3))
put('sci.health.medicines-and-poisons.L5', 'story.2', page + T(225, 140, 'cassava poison', 's') + chem + sc(pot + pour, 16, 20, .85) + lab(225, 560, 'cassava') + lab(560, 560, 'water poured away'))
# story.3 plate on banana leaf
bl = path('M60,330 Q200,170 400,200 Q600,170 740,330 Q600,500 400,490 Q200,500 60,330 Z', '#4f9d3a') + thin(80, 335, 720, 335, '#2f6f2a', 4) + ''.join(thin(200 + i * 55, 335, 215 + i * 55, 250 if i % 2 else 420, '#3a8230', 3) for i in range(8))
kappa = ''.join(g(el(0, 0, 46, 30, '#fffdf2', 0) + thin(-20, -4, 18, 8, '#e6dcc0', 2), 220 + (i % 3) * 66, 300 + (i // 3) * 56 - (i % 3) * 8, 1, (i * 25) % 40 - 20) for i in range(6))
curry = path('M470,260 Q600,230 650,310 Q640,420 520,420 Q430,380 470,260 Z', '#c53a24') + el(560, 340, 70, 22, '#e8743b', -14) + poly([(500, 340), (470, 316), (470, 364)], '#e8743b') + dot(620, 332, 5)
steam = ''.join(path(f'M{250+i*60},230 Q{240+i*60},200 {255+i*60},170 Q{270+i*60},140 {252+i*60},110', 'none', 4, '#b8c4d8') for i in range(3))
put('sci.health.medicines-and-poisons.L5', 'story.3', bl + kappa + curry + steam + lab(260, 560, 'white kappa') + lab(570, 560, 'red fish curry'))

U = 'sci.light.lasers.L5'
def ball(x, y, r, f, s=''): return circ(x, y, r, f) + (T(x, y + 8, s, 's') if s else '')
put(U, 'term.16', title('Ammonia molecule') + ''.join(thin(400, 300, x, y, INK, 9) for x, y in ((290, 400), (510, 400), (400, 160))) + ball(400, 300, 62, '#4a7fd0') + ball(285, 405, 38, '#ffffff') + ball(515, 405, 38, '#ffffff') + ball(400, 160, 38, '#ffffff')
    + T(400, 316, 'N', 't').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + lab(400, 540, 'blue: nitrogen    white: hydrogen'))
bulb = path('M-45,10 Q-70,-50 -30,-90 Q0,-120 30,-90 Q70,-50 45,10 Z', '#fff2a8') + rect(-28, 10, 56, 36, STEEL, 4) + thin(-20, 28, 20, 28, INK, 3) \
    + ''.join(thin(math.cos(a) * 78, -50 + math.sin(a) * 78, math.cos(a) * 100, -50 + math.sin(a) * 100, '#f2a516', 5) for a in [k * math.pi / 6 for k in range(12)])
sw = circ(0, 0, 60, '#ffffff') + rect(-9, -78, 18, 16, STEEL, 3) + thin(0, 0, 0, -44, RED, 5) + dot(0, 0, 6) + T(0, 36, '1 s', 's') + ''.join(star(50 + i * 4, -50 - i * 22, 12, 5, 4, '#f6c744') for i in range(1))
put(U, 'term.28', title('9 watts for one second') + rect(40, 480, 720, 30, '#a9794a', 4) + g(bulb, 220, 400, 1.5) + lab(220, 560, 'LED bulb: 9 watts') + g(sw, 580, 320, 1.5) + lab(580, 560, 'one second')
    + path('M300,260 Q400,220 480,290', 'none') + star(400, 215, 22, 9, 5, '#f6c744') + lab(400, 175, 'a little energy'))
# term.38 designator
wall = rect(420, 130, 340, 380, '#d9c3a0', 4) + ''.join(thin(420, 130 + i * 48, 760, 130 + i * 48, '#bfa77f', 3) for i in range(1, 8)) + ''.join(rect(450 + (i % 3) * 100, 160 + (i // 3) * 140, 50, 70, '#8fb0c9', 3) for i in range(6))
spot = circ(640, 300, 22, '#fff3c0') + circ(640, 300, 10, '#ffd84a').replace('class="o"', 'class="o" style="stroke:#f2a516;stroke-width:3"')
des = g(rect(-50, -26, 100, 52, '#59606f', 8) + rect(46, -10, 26, 20, STEEL, 3), 110, 400)
bomb = g(el(0, 0, 54, 20, '#6a7a52') + poly([(-48, -4), (-76, -26), (-60, 0), (-76, 26), (-48, 4)], '#4f5a3c') + poly([(50, -12), (72, 0), (50, 12)], '#4f5a3c'), 330, 150, 1, 28)
put(U, 'term.38', wall + spot + dashed([(180, 395), (620, 305)], '#e8a000', 4) + des + path('M240,110 Q420,60 560,250', 'none', 3, '#7a86a3', 'stroke-dasharray="6 6"') + bomb
    + lab(660, 345, 'spot') + lab(110, 460, 'designator') + lab(110, 490, 'invisible beam').replace('class="s"', 'class="s" style="font-size:19px"'))
# term.40 laser vehicle and drone
veh = rect(-110, -30, 220, 56, '#6a7a52', 8) + rect(40, -64, 70, 36, '#5a6a44', 6) + circ(-70, 34, 22, '#333') + circ(0, 34, 22, '#333') + circ(70, 34, 22, '#333') + rect(-80, -70, 60, 40, '#59606f', 6) + g(rect(0, -9, 70, 18, STEEL, 4), -50, -66, 1, -25)
drone = g(rect(-26, -10, 52, 20, '#59606f', 6) + thin(-60, -22, 60, -22, INK, 5) + thin(0, -10, 0, -22, INK, 4) + thin(-46, -22, -46, -30, INK, 3) + thin(46, -22, 46, -30, INK, 3), 600, 110)
smoke = ''.join(circ(640 + i * 22, 130 - i * 18 - (i % 2) * 6, 10 + i * 3, '#9aa0ac') for i in range(3))
put(U, 'term.40', rect(-10, 470, 820, 140, '#c9b17a', 0) + g(veh, 220, 430, 1.1) + thin(240, 345, 585, 120, '#e8203a', 7) + thin(240, 345, 585, 120, '#ffd0d8', 2) + drone + smoke + lab(220, 560, 'laser on a vehicle') + lab(600, 60, 'drone'))
# term.50 particle
put(U, 'term.50', title('How small is a particle?') + circ(170, 280, 100, '#ffffff') + dot(170, 280, 3, RED) + arrow(290, 280, 400, 280)
    + circ(580, 280, 130, '#ffffff') + circ(580, 280, 36, '#e8593b') + thin(490, 450, 560, 450, INK, 5) + thin(490, 440, 490, 460, INK, 3) + thin(560, 440, 560, 460, INK, 3) + lab(525, 485, 'tiny ruler mark') + lab(580, 450, 'particle').replace('x="580"', 'x="660"') + lab(170, 440, 'looks like a dot'))
U = 'sci.life-chemistry.enzymes.L5'
# term.17 balance
beam = g(rect(-230, -8, 460, 16, '#a9794a', 4), 400, 190, 1, -4)
put(U, 'term.17', title('Rice is heavy. Vitamin B1 is tiny.') + rect(385, 190, 30, 300, '#a9794a', 4) + rect(300, 480, 200, 30, '#a9794a', 6) + circ(400, 190, 12, YEL) + beam
    + thin(172, 207, 172, 290, INK, 3) + thin(628, 173, 628, 250, INK, 3) + thin(172, 290, 120, 330, INK, 3) + thin(172, 290, 224, 330, INK, 3)
    + g(path('M-70,0 L70,0 Q60,38 0,40 Q-60,38 -70,0 Z', '#d8dde6') + el(0, -2, 62, 26, '#c9a46a') + ''.join(el(-40 + (i * 23) % 80, -8 + (i % 3) * 7, 7, 3, '#e8d0a0', 20) for i in range(8)), 172, 330) 
    + g(path('M-60,0 L60,0 Q50,26 0,28 Q-50,26 -60,0 Z', '#d8dde6') + ''.join(circ(-6 + i * 5, -4 - (i % 2) * 3, 3, '#c9a46a') for i in range(4)), 628, 252)
    + lab(172, 410, 'brown rice') + lab(628, 322, 'vitamin B1'))
# term.37 select and copy
def enz(x, y, kind, f='#7ab648', s=1):
    notches = {0: 'M-30,-10 Q-34,-34 0,-32 Q34,-34 30,-6 Q40,26 8,30 L0,6 L-8,30 Q-40,26 -30,-10 Z', 1: 'M-34,0 Q-30,-34 4,-30 Q36,-28 32,2 Q26,30 -4,28 L-6,8 Q-12,-4 -34,0 Z',
               2: 'M-28,-16 Q-10,-36 24,-26 Q40,0 22,26 Q-14,34 -30,10 L-10,0 Z', 3: 'M-32,-6 Q-24,-34 10,-30 Q38,-20 30,10 L8,2 L4,32 Q-30,30 -32,-6 Z'}
    return g(path(notches[kind % 4], f), x, y, s)
many = ''.join(enz(60 + (i % 3) * 62, 190 + (i // 3) * 58, i, ('#7ab648', '#8fc660', '#6aa83c', '#9bd070')[i % 4], .8) for i in range(9))
sieve = poly([(250, 160), (400, 160), (350, 300), (300, 300)], '#d8dde6') + ''.join(thin(262 + i * 14, 168, 306 + i * 7, 296, INK, 2) for i in range(8)) + ''.join(thin(262 + i * 7, 195 + i * 22, 388 - i * 8, 195 + i * 22, INK, 2) for i in range(5))
copies = ''.join(enz(590 + (i % 2) * 76, 190 + (i // 2) * 70, 1, '#f6c744', .8) for i in range(4))
put(U, 'term.37', many + sieve + arrow(205, 220, 245, 220) + enz(325, 400, 1, '#f6c744', 1.1) + arrow(325, 305, 325, 360) + arrow(380, 400, 520, 330) + copies
    + lab(325, 120, 'test') + lab(325, 470, 'keep the best') + lab(630, 120, 'copy') + lab(130, 120, 'many shapes'))
# term.25 hormone
vessel = rect(-20, 410, 840, 110, '#e8593b', 0) + rect(-20, 410, 840, 12, '#b83a2a', 0) + rect(-20, 508, 840, 12, '#b83a2a', 0) + ''.join(el(60 + i * 140, 465 + (i % 2) * 14, 24, 11, '#f08a76', 0) for i in range(6))
cell = path('M430,70 Q560,10 690,80 Q760,190 660,270 Q560,320 450,270 Q380,170 430,70 Z', '#f9e0a8') + circ(560, 150, 36, '#a05cc0') + '<path class="o" d="M526,296 A34,34 0 0 0 594,296 Z" fill="#fff6e0"/>'
put(U.replace('enzymes', 'molecules-of-life'), 'term.25', vessel + sc(cell, 67, 40, .88) + circ(560, 306, 26, '#7ab648') + circ(150, 462, 24, '#7ab648') + arrow(190, 462, 300, 462) + curve('M330,440 Q400,330 520,318')
    + lab(150, 400, 'hormone') + lab(120, 560, 'blood') + lab(560, 235, 'cell'))

U = 'sci.life-chemistry.molecules-of-life.L5'
foods = [
    (o_bowl('#c68a3a'), 'dal'), (o_tumbler('#ffffff', True) .replace(SKY, '#ffffff'), 'milk'),
    (el(0, 4, 38, 48, '#fffdf2') + circ(0, 10, 18, '#f6c744'), 'egg'),
    (el(0, 0, 54, 28, '#e8743b') + poly([(-48, 0), (-82, -26), (-82, 26)], '#e8743b') + dot(30, -6, 5), 'fish'), (o_bowl('#b7b44a'), 'soya')]
b = title('Amino acids in everyday food') + rect(30, 430, 740, 20, '#a9794a', 4)
for i, (obj, nm) in enumerate(foods):
    x = 100 + i * 150
    b += g(obj, x, 380, 1.1) + bead_chain(x - 40, 250, [BEADS[(i + k) % 5] for k in range(5)], 9) + thin(x - 40, 262, x - 40, 330, '#9aa3b8', 2) + thin(x + 32, 262, x + 32, 330, '#9aa3b8', 2) + lab(x, 500, nm)
put(U, 'term.29', b + lab(400, 215, 'small beads: amino acids'))
# term.41 ATP
atp = circ(0, 0, 70, '#f6c744') + T(0, 10, 'ATP', 't') + ''.join(circ(-52 + i * 0, 0, 0, 'none') for i in range(0))
tail = ''.join(circ(85 + i * 26, 0, 12, '#e8593b') for i in range(3))
work = path('M-70,-60 Q0,-100 70,-60 Q110,0 70,60 Q0,100 -70,60 Q-100,0 -70,-60 Z', '#8fb0c9') + '<path class="o" d="M-72,-22 Q-40,0 -72,22 Z" fill="#fff6e0"/>'
put(U, 'term.41', g(atp + tail, 130, 250) + g(work, 600, 330, 1.2) + circ(430, 270, 12, '#e8593b') + curve('M300,240 Q380,190 430,250') + curve('M445,285 Q500,330 515,325')
    + lab(330, 170, 'energy bead') + lab(600, 480, 'working molecule'))
# living light
U = 'sci.light.living-light.L5'
sea = rect(-10, -10, 820, 620, '#0d2a4a', 0)
plank = ''.join(circ(80 + (i * 97) % 340, 110 + (i * 61) % 340, 5, '#7dffd8').replace('class="o"', 'class="o" style="stroke-width:0"') + circ(80 + (i * 97) % 340, 110 + (i * 61) % 340, 12, '#7dffd8').replace('class="o"', 'class="o" style="stroke-width:0;opacity:.25"') for i in range(14))
big = g(el(0, 0, 100, 52, '#4f6f8f') + poly([(-90, 0), (-150, -48), (-150, 48)], '#4f6f8f') + dot(55, -10, 8, '#fff'), 590, 400, 1)
small = g(el(0, 0, 40, 22, ORG) + poly([(-34, 0), (-62, -20), (-62, 20)], ORG) + dot(20, -4, 4), 300, 280)
flash = circ(300, 280, 80, '#7dffd8').replace('class="o"', 'class="o" style="stroke-width:0;opacity:.28"') + circ(300, 280, 50, '#7dffd8').replace('class="o"', 'class="o" style="stroke-width:0;opacity:.3"')
lt = lambda s, x, y: T(x, y, s, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#0d2a4a;stroke-width:5px;paint-order:stroke"')
put(U, 'term.21', sea + plank + flash + small + big + lt('flash', 300, 200) + lt('bigger hunter', 590, 495), '#0d2a4a')
put(U, 'term.35', circ(400, 300, 230, '#e8f6e8') + path('M400,70 A230,230 0 1 1 399,70 Z', 'none') + g(circ(0, 0, 30, '#7ab648') + circ(34, -14, 18, '#7ab648') + circ(-30, 18, 16, '#7ab648'), 220, 300, 1) + g(star(0, 0, 44, 22, 8, '#e8593b'), 400, 400, 1) + arrow(260, 330, 340, 380) 
    + arrow(450, 380, 520, 330) + g(star(0, 0, 40, 12, 8, '#4aa3df'), 560, 260, 1) + g(star(0, 0, 18, 6, 6, '#bfe3f5'), 620, 330, 1) + lab(220, 376, 'luciferin') + lab(400, 480, 'reactive oxygen') + lab(570, 205, 'harmless blue spark'))
# invisible light
U = 'sci.light.invisible-light.L5'
dish = g(path('M-60,0 Q0,70 60,0 Z', '#d8dde6') + thin(0, 30, 0, 80, INK, 6) + thin(-30, 80, 30, 80, INK, 6) + thin(0, 0, 0, -26, INK, 4) + circ(0, -30, 6, RED), 130, 360, 1.2, -20)
put(U, 'term.19', title('Two dots, very close') + dish + poly([(190, 300), (640, 188), (640, 232)], '#fff1c0') + thin(190, 300, 640, 188, INK, 3) + thin(190, 300, 640, 232, INK, 3) + dot(640, 188, 8, '#f6a000') + dot(640, 232, 8, '#f6a000')
    + lab(400, 400, 'about 2 arcseconds') + lab(130, 470, 'radio dishes') + circ(640, 480, 8, '#e8c14a') + lab(640, 530, 'a coin, far away'))
# term.33 Kodaikanal
hill = path('M-20,600 L-20,420 Q200,330 400,380 Q620,320 820,420 L820,600 Z', '#6fb04a')
dome = g(path('M-110,0 A110,110 0 0 1 110,0 Z', '#ffffff') + rect(-110, 0, 220, 80, '#f4efe0', 2) + path('M-18,-110 L18,-110 L26,0 L-26,0 Z', '#2a2f45') + thin(-70, -70, -70, -10, '#cfd6e6', 3) + thin(70, -70, 70, -10, '#cfd6e6', 3), 400, 340, 1.1)
tel = g(rect(-6, -60, 12, 70, STEEL, 3), 405, 290, 1, 12)
plates = ''.join(g(rect(-34, -34, 68, 68, '#2a2f45', 3) + circ(0, 0, 20, '#f6c744') , 100 + i * 8, 500 - i * 12) for i in range(4))
put(U, 'term.33', hill + sun(660, 110, 42) + dome + tel + plates + lab(160, 585, 'glass plates') + lab(400, 585, 'a hundred years of the Sun'), '#cfe9f7')
# term.36 gamma ray burst
sat = g(rect(-14, -14, 28, 28, '#c9ced8', 3) + rect(-58, -8, 40, 16, '#2f5fa8', 2) + rect(18, -8, 40, 16, '#2f5fa8', 2), 0, 0)
sats = ''.join(g(sat, x, y, .9) + star(x - 24, y - 26, 12, 5, 6, '#f6c744') for x, y in ((560, 130), (680, 270), (560, 420), (700, 480)))
put(U, 'term.36', rect(-10, -10, 820, 620, '#10183a', 0) + star(110, 300, 80, 30, 10, '#fff3a0') + circ(110, 300, 36, '#ffffff') + ''.join(dashed([(170, 300), (x - 40, y)], '#fff3a0', 3) for x, y in ((560, 130), (680, 270), (560, 420), (700, 480))) + sats
    + T(110, 410, 'gamma-ray burst', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#10183a;stroke-width:5px;paint-order:stroke"') + ''.join(dot(60 + (i * 211) % 700, 30 + (i * 97) % 560, 2, '#fff') for i in range(30)), '#10183a')

# refraction
U = 'sci.light.refraction.L5'
shore = path('M-10,300 Q200,270 400,300 T810,300 L810,610 L-10,610 Z', '#7fc8ea', 0) + ''.join(thin(90 + i * 120, 420 + (i % 2) * 60, 130 + i * 120, 420 + (i % 2) * 60, '#fff', 3) for i in range(6))
sand = rect(-10, -10, 820, 300, '#efd9a0', 0)
Ax, Ay, Bx, By = 140, 130, 640, 500
put(U, 'term.27', sand + shore + dashed([(Ax, Ay), (Bx, By)], GREY, 4) + line([(Ax, Ay), (430, 292), (Bx, By)], 7, 'stroke="#e8593b"') + circ(Ax, Ay, 22, '#e8593b') + T(Ax, Ay + 8, 'A', 's') + circ(Bx, By, 22, '#f6c744') + T(Bx, By + 8, 'B', 's')
    + lab(80, 60, 'sand', 'start') + lab(80, 585, 'sea', 'start') + lab(470, 245, 'least time') + lab(470, 275, '(not the straight line)').replace('class="s"', 'class="s" style="font-size:18px"'))
# story.3 lotus kolam on step
step = rect(-10, -10, 820, 620, '#9a9a96', 0) + ''.join(thin(20 + i * 130, 40 + (i * 53) % 500, 60 + i * 130, 90 + (i * 53) % 500, '#6f6f6b', 3) for i in range(6)) + path('M600,40 L560,190 L610,300', 'none', 4, '#5a5a56')
cx, cy = 300, 300
kol = ''
for k in range(8):
    a = k * math.pi / 4
    kol += f'<path d="M{cx},{cy} Q{cx+math.cos(a-.35)*110},{cy+math.sin(a-.35)*110} {cx+math.cos(a)*150},{cy+math.sin(a)*150} Q{cx+math.cos(a+.35)*110},{cy+math.sin(a+.35)*110} {cx},{cy} Z" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
dots = ''.join(dot(cx + i * 38, cy + j * 38, 4, '#fff') for i in range(-4, 5) for j in range(-4, 5) if (i + j) % 2 == 0 and abs(i) + abs(j) <= 6)
def ant1(x, y, rot):
    legs = ''.join(thin(dx, 0, dx + 3, sy * 14, '#2a2a2a', 2.5) for dx in (-8, 0, 8) for sy in (-1, 1))
    return g(legs + el(-14, 0, 10, 7, '#2a2a2a') + el(0, 0, 7, 6, '#2a2a2a') + circ(12, 0, 6, '#2a2a2a') + circ(-14, -13, 5, '#ffffff'), x, y, 1.3, rot)
ants = ''.join(ant1(cx + 60 + i * 52, cy - 60 - i * 52, 135) for i in range(3))
zoom = circ(640, 400, 120, '#f4f0e6') + ''.join(g(poly([(-20, 0), (-8, -18), (14, -14), (20, 4), (6, 18), (-12, 14)], '#fff'), 590 + (i % 2) * 64, 365 + (i // 2) * 60, .8, i * 25) for i in range(4))
put(U, 'story.3', step + kol + dots + ants + zoom + thin(412, 218, 560, 340, INK, 3) + lab(300, 540, 'lotus kolam in rice flour') + lab(640, 560, 'starch grains, zoomed'))
# fair tests bars
U = 'sci.how-we-know.fair-tests.L5'
pg = rect(60, 60, 680, 480, '#ffffff', 6) + ''.join(thin(80, 120 + i * 40, 720, 120 + i * 40, '#cfd6e6', 2) for i in range(11)) + thin(110, 60, 110, 540, '#e8a0a0', 3)
vals = (320, 150, 250, 150)
cols = (BLUE, '#e8a0a0', BLUE, '#e8a0a0')
bars = ''.join(rect(190 + i * 120, 500 - v, 70, v, c, 3) for i, (v, c) in enumerate(zip(vals, cols)))
b1 = f'<path d="M170,160 Q170,120 310,120 Q440,120 440,160" fill="none" stroke="#2f6fd0" stroke-width="5"/>'
b2 = f'<path d="M430,215 Q430,175 560,175 Q690,175 690,215" fill="none" stroke="#e8593b" stroke-width="5"/>'
put(U, 'story.3', pg + bars + b1 + b2 + ''.join(lab(225 + i * 120, 530, c) for i, c in enumerate('ABCD')) + lab(310, 104, 'one pair'.replace('one', 'first')) + lab(560, 160, 'second pair'))
# heritage
U = 'sci.india.heritage.L5'
cliff = path('M-10,610 L-10,150 Q120,60 400,90 Q680,60 810,150 L810,610 Z', '#b88a5a') + ''.join(thin(40 + i * 90, 130 + (i % 3) * 40, 90 + i * 90, 200 + (i % 3) * 30, '#9a7144', 3) for i in range(8))
face = rect(150, 270, 500, 280, '#c99c68', 4) + ''.join(rect(180 + i * 100, 300, 28, 250, '#d8b080', 3) for i in range(5)) + ''.join(rect(180 + i * 100, 288, 40, 14, '#a9794a', 2) for i in range(5)) \
    + path('M330,550 L330,420 Q400,330 470,420 L470,550 Z', '#3a2f26') + thin(150, 270, 650, 270, INK, 5)
plaque = circ(400, 200, 54, '#2f6fd0') + circ(400, 200, 38, '#bfe3f5') + star(400, 200, 26, 10, 4, '#f6c744')
put(U, 'term.21', cliff + face + plaque + lab(400, 585, 'World Heritage Site') , '#cfe9f7')
# UNESCO
build = poly([(120, 250), (400, 130), (680, 250)], '#e8dfc8') + rect(120, 250, 560, 40, '#e8dfc8', 2) + ''.join(rect(150 + i * 80, 290, 34, 200, '#f4efe0', 3) for i in range(7)) + rect(110, 490, 580, 30, '#d8cfb8', 3) + rect(90, 520, 620, 24, '#c9c0a8', 3)
emblem = circ(400, 205, 38, '#2f6fd0') + circ(400, 205, 26, '#4aa3df') + thin(380, 205, 420, 205, '#fff', 4) + thin(400, 185, 400, 225, '#fff', 4)
ban = rect(250, 330, 300, 120, '#fff3c0', 6)
bk = rect(280, 360, 40, 50, '#c53a24', 3) + thin(288, 372, 312, 372, '#fff', 3)
tt = g(rect(-6, -30, 12, 50, '#e8f6fb', 3) + rect(-6, -2, 12, 22, '#7ab648', 0), 400, 390) 
mask = el(500, 385, 24, 30, '#f2a516') + dot(492, 380, 3) + dot(508, 380, 3) + thin(490, 398, 510, 398, INK, 3)
put(U, 'term.22', build + emblem + ban + bk + tt + mask + lab(400, 585, 'UNESCO') + lab(400, 438, 'books  ·  science  ·  dance').replace('class="s"', 'class="s" style="font-size:17px"'))

U = 'sci.india.national-identity.L5'
def note_back(w=300, h=160, f='#e7d0a8'): return rect(0, 0, w, h, f, 6)
def sunwin(): return rect(-10, -10, 820, 620, '#ffe9a0', 0) + ''.join(thin(400 + math.cos(a) * 100, 280 + math.sin(a) * 100, 400 + math.cos(a) * 340, 280 + math.sin(a) * 340, '#fff6c8', 14) for a in [k * math.pi / 8 for k in range(16)])
ghost = f'<ellipse cx="270" cy="200" rx="46" ry="58" fill="#ffffff" opacity=".75"/><path d="M200,300 Q270,240 340,300 Z" fill="#ffffff" opacity=".75"/>'
thr = f'<rect x="440" y="100" width="12" height="360" fill="#6b7280" opacity=".8"/>'
nt = lambda extra: g(rect(0, 0, 560, 270, '#d9bd90', 8) + rect(30, 20, 50, 30, '#cfae7c', 2) + T(500, 60, '10', 't') + ghost.replace('cx="270" cy="200"', 'cx="270" cy="150"').replace('M200,300 Q270,240 340,300', 'M200,250 Q270,190 340,250') + extra, 120, 160)
put(U, 'term.30', '<rect width="800" height="600" fill="#ffe9a0"/>' + sunwin() + nt(thr.replace('y="100"', 'y="-10"').replace('x="440"', 'x="360"').replace('height="360"', 'height="290"')) + lab(210, 480, 'watermark') + lab(460, 480, 'thread') + arrow(240, 460, 250, 380).replace('M', 'M', 0) + arrow(470, 460, 490, 410))
put(U, 'term.31', sunwin() + g(rect(0, 0, 560, 270, '#d9bd90', 8) + rect(30, 20, 50, 30, '#cfae7c', 2) + T(500, 60, '10', 't') + f'<ellipse cx="210" cy="120" rx="46" ry="58" fill="#ffffff" opacity=".8"/><path d="M140,235 Q210,170 280,235 Z" fill="#ffffff" opacity=".8"/>', 120, 160) + lab(330, 480, 'watermark') + arrow(300, 455, 250, 360))
# term.42 back of note
panel = rect(560, 80, 150, 270, '#f8f0dc', 3).replace('stroke-width:4', 'stroke-width:4') 
lines = ''.join(thin(572, 98 + i * 16.5, 698 - (i % 3) * 14, 98 + i * 16.5, '#6b7280', 2.5) for i in range(15))
put(U, 'term.42', rect(70, 60, 660, 300, '#c9d89a', 8) + circ(250, 210, 86, '#a8c070') + path('M170,260 L250,140 L330,260 Z', '#8fa860') + rect(560, 80, 150, 270, '#f8f0dc', 3) + lines
    + f'<rect x="552" y="72" width="166" height="286" fill="none" stroke="#e8203a" stroke-width="7" rx="6"/>' + lab(635, 410, 'language panel') + lab(635, 440, '15 lines of writing').replace('class="s"', 'class="s" style="font-size:18px"') + lab(250, 400, 'back of the note'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
