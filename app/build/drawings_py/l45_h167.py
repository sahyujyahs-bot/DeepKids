"""Code-drawn kit pictures (a flat-lay of what an experiment, activity or project needs) for Science L5 units.
python3 app/build/drawings_py/l45_h167.py <out dir>   writes <unit id>__<slot key>.svg from the brief list
(/tmp/rows167.json style: unit, key, title, list of things); render with render_svg.js, add with add_drawing.py."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g

WORDS = {'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10}
def rect(x, y, w, h, f, r=6, rot=0): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" transform="rotate({rot} {x + w / 2} {y + h / 2})"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(pts, w=2.5): return line(pts, w)
def sheet(f='#ffffff', rot=-4, rules=True, grid=False):
    b = rect(-48, -62, 96, 124, f, 4, rot)
    for i in range(6):
        if grid: b += g(thin([(-48, -40 + i * 16), (48, -40 + i * 16)], 1.5) + thin([(-32 + i * 16, -62), (-32 + i * 16, 62)], 1.5), 0, 0, 1, rot)
        elif rules and i < 5: b += g(thin([(-34, -34 + i * 18), (34, -34 + i * 18)], 2), 0, 0, 1, rot)
    return b
def pile(col, n=15):
    pts = [(-30, 30), (-10, 34), (12, 32), (32, 28), (-20, 14), (2, 16), (22, 12), (-8, -2), (12, -4), (-26, 4), (34, 8), (2, -18), (-14, -14), (16, -20), (-2, 40)]
    return ''.join(el(x, y, 11, 8, col, (i * 37) % 90) for i, (x, y) in enumerate(pts[:n]))
def coins(n, col='#f2c744'):
    b = ''
    for i in range(min(n, 10)):
        x, y = -56 + (i % 5) * 28, -14 + (i // 5) * 36
        b += circ(x, y, 12, col) + circ(x, y, 6, col).replace('class="o"', 'class="o" style="stroke-width:2"')
    return g(b, 0, 14 if n > 5 else 0)
def buttons(n):
    b = ''
    for i in range(min(n, 10)):
        x, y = -56 + (i % 5) * 28, -14 + (i // 5) * 36
        b += circ(x, y, 12, ['#e8593b', '#4aa3df', '#7ab648', '#f28c28', '#b07fd0'][i % 5]) + dot(x - 4, y - 3, 2) + dot(x + 4, y - 3, 2) + dot(x - 4, y + 4, 2) + dot(x + 4, y + 4, 2)
    return g(b, 0, 14 if n > 5 else 0)
def clips(n):
    one = path('M-9,22 L-9,-14 A9,9 0 0 1 9,-14 L9,18 A15,15 0 0 1 -21,18 L-21,-18 A18,18 0 0 1 15,-18', 'none', 3)
    return ''.join(g(one, (i - (min(n, 4) - 1) / 2) * 44, 0, 1.4, 12 * (i % 2)) for i in range(min(n, 4)))
def bands(n):
    return ''.join(el(0, -8 + i * 14, 48, 22, 'none', 0, 'style="stroke:#e8793b;stroke-width:6"') for i in range(min(n, 3)))
def ruler(n=1):
    b = rect(-72, -16, 144, 32, '#f6d46a', 3)
    for i in range(13): b += thin([(-64 + i * 10.6, -16), (-64 + i * 10.6, -6 if i % 2 else -2)], 2)
    return b
def pencil(col='#f2c744', rot=-30):
    return g(rect(-60, -8, 96, 16, col, 2) + poly([(36, -8), (60, 0), (36, 8)], '#f1d3a4') + poly([(52, -3), (60, 0), (52, 3)], '#1f2440') + rect(-70, -8, 14, 16, '#f4a6b8', 3), 0, 0, 1, rot)
def pencils(): return pencil('#e8593b', -22) + pencil('#4aa3df', -30).replace('translate(0 0)', 'translate(0 18)') + pencil('#7ab648', -38).replace('translate(0 0)', 'translate(0 -18)')
def notebook(col='#4aa3df'):
    return rect(-48, -62, 96, 124, col, 6) + rect(-30, -44, 60, 30, '#fff6e0', 3) + ''.join(circ(-48, -46 + i * 20, 5, '#ffffff') for i in range(6))
def books():
    return rect(-60, 10, 120, 28, '#e8593b', 3) + rect(-52, -18, 108, 28, '#4aa3df', 3, -2) + rect(-44, -46, 96, 28, '#7ab648', 3, 2) + ''.join(thin([(48 - i * 5, 14), (48 - i * 5, 34)], 1.5) for i in range(1))
def tape(col='#e8c98a'):
    return circ(0, 0, 48, col) + circ(0, 0, 22, '#fff6e0') + poly([(40, 30), (70, 40), (56, 56), (28, 44)], col)
def phone(torch=True):
    b = rect(-34, -64, 68, 128, '#2d3254', 12) + rect(-27, -52, 54, 98, '#bfe3f5', 4) + circ(0, 54, 4, '#8f8f98')
    return b + (circ(14, -56, 4, '#f6e27a') if torch else '')
def card(col='#d2a56b'): return rect(-70, -46, 140, 92, col, 5, -4)
def plate(): return circ(0, 0, 66, '#f8f8f4') + circ(0, 0, 42, '#f8f8f4').replace('class="o"', 'class="o" style="stroke-width:2.5"')
def cloth(col='#e8793b'): return poly([(-64, -40), (-10, -52), (40, -40), (68, -10), (60, 40), (4, 52), (-50, 42), (-68, 4)], col) + thin([(-40, -22), (20, -30)], 2) + thin([(-30, 20), (36, 14)], 2) + thin([(-8, -44), (-4, 44)], 2)
def magnet():
    return path('M-52,50 L-52,-4 A52,52 0 0 1 52,-4 L52,50 L24,50 L24,-4 A24,24 0 0 0 -24,-4 L-24,50 Z', '#e8593b') + rect(-52, 28, 28, 22, '#c9ced8', 2) + rect(24, 28, 28, 22, '#c9ced8', 2)
def spool(col='#7ab648'):
    return rect(-34, -46, 68, 12, '#d2a56b', 3) + rect(-34, 34, 68, 12, '#d2a56b', 3) + rect(-26, -34, 52, 68, col, 2) + thin([(-26, -14), (26, -10)], 2) + thin([(-26, 6), (26, 10)], 2) + thin([(26, 20), (60, 40), (66, 56)], 3)
def scissors():
    return line([(-8, 4), (-48, -50)], 5) + line([(8, 4), (48, -50)], 5) + el(-24, 40, 20, 14, 'none', -35) + el(24, 40, 20, 14, 'none', 35) + circ(0, 6, 5, '#c9ced8')
def bottle(col='#bfe3f5'):
    return path('M-14,-62 L14,-62 L14,-44 Q40,-30 40,-6 L40,56 Q40,64 32,64 L-32,64 Q-40,64 -40,56 L-40,-6 Q-40,-30 -14,-44 Z', col) + rect(-17, -76, 34, 16, '#4aa3df', 3) + path('M-40,10 L40,10 L40,56 Q40,64 32,64 L-32,64 Q-40,64 -40,56 Z', '#7fc4ec')
def tumbler(col='#c9ced8', water=False):
    return path('M-38,-50 L38,-50 L30,56 Q29,62 22,62 L-22,62 Q-29,62 -30,56 Z', col) + (path('M-34,-10 L34,-10 L30,56 Q29,62 22,62 L-22,62 Q-29,62 -30,56 Z', '#7fc4ec') if water else '')
def bowl(col='#c9ced8'): return path('M-62,-14 L62,-14 Q58,50 0,52 Q-58,50 -62,-14 Z', col) + el(0, -14, 62, 10, '#e6e9ef')
def tray(): return rect(-72, -34, 144, 68, '#c9ced8', 8) + rect(-58, -22, 116, 44, '#e6e9ef', 4)
def box(col='#d2a56b'): return poly([(-56, -20), (0, -44), (56, -20), (0, 4)], '#e6c593') + poly([(-56, -20), (0, 4), (0, 56), (-56, 32)], col) + poly([(0, 4), (56, -20), (56, 32), (0, 56)], '#b98a52')
def marble(col='#2fb5a8'): return circ(0, 0, 34, col) + circ(-12, -12, 9, '#d8f3ef').replace('class="o"', 'class="o" style="stroke-width:0"')
def calculator():
    b = rect(-40, -62, 80, 124, '#4a4f6e', 8) + rect(-30, -52, 60, 24, '#c9f0d0', 3)
    for r in range(4):
        for c in range(3): b += rect(-30 + c * 21, -18 + r * 20, 17, 15, '#e6e9ef', 3)
    return b
def compass():
    return circ(0, 0, 56, '#e6e9ef') + circ(0, 0, 44, '#fff6e0') + poly([(0, -38), (9, 0), (-9, 0)], '#e8593b') + poly([(0, 38), (9, 0), (-9, 0)], '#4aa3df') + dot(0, 0, 4)
def needle(): return line([(-60, 40), (60, -40)], 4) + el(-50, 34, 5, 12, '#c9ced8', 37)
def spoon(): return el(-36, 0, 30, 20, '#c9ced8') + rect(-8, -6, 68, 12, '#c9ced8', 5)
def jug(): return path('M-44,-50 L44,-50 L36,56 Q35,64 28,64 L-28,64 Q-35,64 -36,56 Z', '#7fc4ec') + path('M44,-36 Q72,-36 72,-6 Q72,22 40,22', 'none', 6) + el(0, -50, 44, 8, '#bfe3f5')
def clock():
    return circ(0, 6, 54, '#f8f8f4') + rect(-9, -64, 18, 12, '#c9ced8', 3) + thin([(0, 6), (0, -30)], 4) + thin([(0, 6), (24, 18)], 4) + dot(0, 6, 4)
def scale():
    return rect(-64, -4, 128, 52, '#8f8f98', 10) + rect(-50, -30, 100, 22, '#e6e9ef', 5) + rect(-20, 14, 40, 18, '#c9f0d0', 3)
def towel(): return rect(-60, -40, 120, 80, '#4aa3df', 6) + rect(-60, -14, 120, 12, '#ffffff', 0) + rect(-60, 8, 120, 12, '#ffffff', 0)
def foil(): return poly([(-60, -30), (-10, -50), (50, -36), (66, 14), (20, 46), (-46, 36)], '#d9dde6') + thin([(-30, -20), (-6, 4), (30, -12)], 2.5) + thin([(0, 14), (28, 28)], 2.5)
def newspaper():
    b = rect(-52, -62, 104, 124, '#e8e6dd', 3, 3) + rect(-40, -50, 80, 18, '#b8b5aa', 2, 3)
    return b + ''.join(thin([(-40, -18 + i * 14), (40, -14 + i * 14)], 2) for i in range(6))
def magnifier(): return circ(-14, -14, 38, '#dff3fb') + line([(14, 14), (56, 56)], 12)
def protractor():
    return path('M-64,36 A64,64 0 0 1 64,36 Z', '#dff3fb') + ''.join(thin([(-56 + i * 14, 36), (-56 + i * 14, 28)], 2) for i in range(9)) + dot(0, 36, 4)
def battery(): return rect(-60, -24, 108, 48, '#7ab648', 6) + rect(48, -10, 14, 20, '#c9ced8', 2) + rect(-60, -24, 30, 48, '#f6c744', 6)
def wire(): return path('M-64,20 C-30,-50 10,60 64,-20', 'none', 7)
def disc(): return circ(0, 0, 60, '#d9dde6') + circ(0, 0, 14, '#fff6e0') + circ(0, 0, 36, 'none').replace('class="o"', 'class="o" style="stroke-width:1.5"')
def jar(): return rect(-36, -44, 72, 100, '#dff3fb', 12) + rect(-40, -62, 80, 20, '#e8593b', 5)
def ball(col='#f28c28'): return circ(0, 0, 44, col) + path('M-44,0 Q0,-24 44,0', 'none', 3)
def nail(): return rect(-8, -62, 16, 100, '#8f8f98', 3) + poly([(-8, 38), (8, 38), (0, 62)], '#8f8f98') + el(0, -62, 28, 8, '#8f8f98')
def straw(): return g(rect(-64, -6, 128, 12, '#e8593b', 4), 0, 0, 1, -25)
def knife(): return g(rect(-64, -9, 60, 18, '#8a5a3a', 6) + poly([(-4, -9), (64, -2), (-4, 14)], '#d9dde6'), 0, 0, 1, -20)
def carton(): return poly([(-34, -40), (34, -40), (34, 62), (-34, 62)], '#f8f8f4') + poly([(-34, -40), (0, -66), (34, -40)], '#4aa3df') + rect(-22, -4, 44, 34, '#4aa3df', 4)
def leaf(col='#5fae4a'): return el(0, 0, 54, 30, col, -25) + thin([(-40, 20), (40, -20)], 3)
def potato(): return el(0, 0, 54, 38, '#c9965a', -10) + dot(-18, -8, 3) + dot(16, 8, 3) + dot(24, -14, 3)
def fruit(col): return circ(0, 4, 42, col) + thin([(0, -36), (6, -54)], 4)
def candle(): return rect(-18, -20, 36, 80, '#fff6e0', 4) + el(0, -40, 10, 18, '#f6a21e') + thin([(0, -22), (0, -18)], 3)
def mirror(): return el(0, 0, 50, 62, '#bfe3f5') + el(-14, -20, 8, 20, '#ffffff', 25).replace('class="o"', 'class="o" style="stroke-width:0"')
def die(): return rect(-40, -40, 80, 80, '#f8f8f4', 10, 8) + dot(-18, -18, 6) + dot(18, 18, 6) + dot(0, 0, 6) + dot(18, -18, 6) + dot(-18, 18, 6)
def bucket(): return path('M-50,-40 L50,-40 L40,58 L-40,58 Z', '#e8593b') + path('M-50,-40 Q0,-100 50,-40', 'none', 3)
def chalk(): return g(rect(-50, -10, 100, 20, '#f8f8f4', 5), 0, 0, 1, -15)
def tweezers(): return path('M-10,60 L-4,-50 L-14,-60 M10,60 L4,-50 L14,-60', 'none', 6)
def stick(): return g(rect(-70, -6, 140, 12, '#a9794a', 5), 0, 0, 1, -20)
def mtape(): return circ(0, 0, 48, '#f6c744') + circ(0, 0, 18, '#fff6e0') + rect(24, 20, 60, 14, '#f6c744', 2, 20)
def lamp(): return poly([(-14, 56), (14, 56), (6, 10), (-6, 10)], '#8f8f98') + path('M-44,-4 Q0,-70 44,-4 Z', '#f6c744') + el(0, 30, 28, 8, '#8f8f98')
def bulb(): return circ(0, -14, 38, '#fff0a8') + rect(-18, 20, 36, 34, '#c9ced8', 4)
def soap(): return rect(-48, -28, 96, 56, '#f4a6b8', 14)
def sponge(): return rect(-50, -36, 100, 72, '#f6c744', 8) + ''.join(dot(-30 + i * 20, -10 + (i % 2) * 22, 5, '#d9a21e') for i in range(4))
def oil(): return path('M-24,-44 L24,-44 L24,-30 L36,-10 L36,56 L-36,56 L-36,-10 L-24,-30 Z', '#f2c744') + rect(-14, -62, 28, 18, '#c9ced8', 3)
def chart(): return sheet('#fff6e0', 0, False) + rect(-30, 0, 14, 40, '#e8593b', 0) + rect(-10, -20, 14, 60, '#4aa3df', 0) + rect(10, 14, 14, 26, '#7ab648', 0)
def slip(): return rect(-40, -26, 80, 52, '#fff3a0', 3, -6)
def sticknotes(): return rect(-32, -32, 64, 64, '#fff3a0', 2, 6) + rect(-24, -38, 64, 64, '#f9c6d8', 2, -4)
def camera(): return rect(-52, -32, 104, 70, '#4a4f6e', 10) + circ(0, 4, 24, '#bfe3f5') + rect(-30, -44, 28, 14, '#4a4f6e', 3)
def pot(): return path('M-54,-24 L54,-24 L46,44 Q44,52 36,52 L-36,52 Q-44,52 -46,44 Z', '#4a4f6e') + rect(-62, -30, 124, 10, '#4a4f6e', 4)
def screen(): return rect(-60, -44, 120, 84, '#2d3254', 6) + rect(-52, -36, 104, 62, '#bfe3f5', 2) + rect(-24, 40, 48, 14, '#8f8f98', 2)
def dropper(): return rect(-12, -26, 24, 66, '#dff3fb', 6) + el(0, -40, 18, 18, '#e8593b') + poly([(-6, 40), (6, 40), (0, 62)], '#dff3fb')

PILES = {'rice': '#f5efe0', 'dal': '#f2c744', 'bean': '#a9794a', 'chana': '#d2a56b', 'moong': '#7ab648', 'rajma': '#a8482f', 'mustard': '#4a3a2e', 'rava': '#f1e4b8', 'sugar': '#ffffff', 'salt': '#ffffff', 'atta': '#f0e2c4', 'pea': '#6fbf4a', 'seed': '#c9965a', 'grain': '#f5efe0', 'groundnut': '#d2a56b', 'peppercorn': '#3a2e28'}
N = r'(?:(\d+|two|three|four|five|six|seven|eight|nine|ten)\s+(?:\w+\s+){0,2}?)?'
# (pattern, icon builder taking the count) in priority order: a later pattern cannot reuse words an earlier one took
KEYS = [
    (r'measuring tape|tape measure', lambda n: mtape()), (r'(?:masking |sticky )?tape\b', lambda n: tape()),
    (N + r'paper clips?|\bclips?\b', lambda n: clips(n or 2)), (N + r'rubber bands?', lambda n: bands(n or 2)), (N + r'\bcoins?\b|rupee', lambda n: coins(n or 5)), (N + r'buttons?', lambda n: buttons(n or 6)),
    (r'squared (?:paper|notebook)|graph paper', lambda n: sheet('#ffffff', -4, False, True)), (r'newspapers?|magazines?', lambda n: newspaper()),
    (r'notebooks?|diary|journal', lambda n: notebook()), (r'coloured pencils|colour pencils|crayons?|sketch pens?|highlighters?|coloured pens|pens\b', lambda n: pencils()),
    (r'pencils?', lambda n: pencil()), (r'\bpen\b|marker', lambda n: pencil('#2d3254', -30)), (r'rulers?|metre rulers?', lambda n: ruler()),
    (r'phone|mobile|smartphone|torch', lambda n: phone()), (r'camera', lambda n: camera()), (r'calculator', lambda n: calculator()),
    (r'magnets?', lambda n: magnet()), (r'compass', lambda n: compass()), (r'sewing thread|thread|string|rope', lambda n: spool()),
    (r'scissors', lambda n: scissors()), (r'protractor', lambda n: protractor()), (r'magnifying|magnifier', lambda n: magnifier()),
    (r'plates?|thali', lambda n: plate()), (r'katoris?|bowls?', lambda n: bowl()), (r'trays?', lambda n: tray()), (r'tumblers?', lambda n: tumbler()),
    (r'glass(?:es)?|cups?', lambda n: tumbler('#dff3fb', True)), (r'bottles?', lambda n: bottle()), (r'jugs?|water\b', lambda n: jug()), (r'buckets?', lambda n: bucket()),
    (r'jars?', lambda n: jar()), (r'pan\b|kadai|tawa|pot\b', lambda n: pot()), (r'\blids?\b|\bcds?\b|\bdvds?\b', lambda n: disc()),
    (r'milk', lambda n: carton()), (r'oil\b', lambda n: oil()), (r'spoons?|teaspoon|tablespoon|ladle', lambda n: spoon()),
    (r'balances?|(?:kitchen |bathroom )?scales?', lambda n: scale()), (r'clock|timer|stopwatch|watch', lambda n: clock()),
    (r'towel|bedsheet', lambda n: towel()), (r'cloth|napkin|dupatta|handkerchief|shirt|banian|cotton|curtains?', lambda n: cloth()), (r'foil', lambda n: foil()),
    (r'marbles?', lambda n: marble()), (r'balls?', lambda n: ball()), (r'books?|hardback|hardbound', lambda n: books()), (r'(?:boxes|box)|carton|shoebox|packets?', lambda n: box()),
    (r'cards?|cardboard|stiff paper', lambda n: card()), (r'index cards?|slips?|chits?|labels?', lambda n: slip()), (r'sticky notes?', lambda n: sticknotes()),
    (r'(?:sheets?|pieces?) of (?:white |plain |used |old )?(?:A4 )?(?:notebook )?paper|plain paper|paper|chart|poster', lambda n: sheet()),
    (r'needles?|pins?\b', lambda n: needle()), (r'nails?|screws?|\bnuts?\b', lambda n: nail()), (r'straws?', lambda n: straw()), (r'knife', lambda n: knife()),
    (r'candle', lambda n: candle()), (r'mirror', lambda n: mirror()), (r'dice|die\b', lambda n: die()), (r'chalk', lambda n: chalk()), (r'tweezers', lambda n: tweezers()),
    (r'broom|rolling pin|sticks?|chopsticks', lambda n: stick()), (r'lamp', lambda n: lamp()), (r'bulbs?', lambda n: bulb()), (r'batter(?:y|ies)', lambda n: battery()),
    (r'wires?', lambda n: wire()), (r'soap', lambda n: soap()), (r'sponge|doormat', lambda n: sponge()), (r'dropper', lambda n: dropper()),
    (r'potato', lambda n: potato()), (r'leaf|leaves|methi|coriander|tea leaves', lambda n: leaf()), (r'lemon|banana|mango|orange|apple', lambda n: fruit('#f2c744')),
    (r'computer|laptop', lambda n: screen()),
]
for w, c in PILES.items(): KEYS.append((r'\b' + w + r's?\b|\b' + w + r'\w*', lambda n, c=c: pile(c)))
SKIP = r'helper|grown-up|friend|child|family'

def things(text):
    low, hits = text.lower(), []
    for pat, fn in KEYS:
        for m in re.finditer(r'\b(?:' + pat + ')', low):
            if low[m.start():m.end()].strip() == '': continue
            gr = m.group(1) if m.re.groups and m.group(1) else None
            n = int(gr) if gr and gr.isdigit() else WORDS.get(gr)
            hits.append((m.start(), fn, n, pat))
            low = low[:m.start()] + ' ' * (m.end() - m.start()) + low[m.end():]
    seen, out = set(), []
    for pos, fn, n, pat in sorted(hits, key=lambda h: h[0]):
        if pat in seen: continue
        seen.add(pat); out.append((fn, n))
    return out

def kit(items):
    n = len(items)
    cols = 3 if n <= 6 else 4 if n <= 8 else 5
    rows = -(-n // cols)
    cw, ch = 700 / cols, 480 / rows
    s = min(cw, ch) / 175
    body = '<rect class="o" x="30" y="40" width="740" height="520" rx="26" fill="#f3dfb4"/>'
    for i, (fn, c) in enumerate(items):
        r, k = divmod(i, cols)
        inrow = min(cols, n - r * cols)
        x = 400 + (k - (inrow - 1) / 2) * cw
        y = 300 + (r - (rows - 1) / 2) * ch
        body += g(f'<ellipse cx="0" cy="62" rx="62" ry="9" fill="#00000022"/>' + fn(c), x, y, min(s, 1.4))
    return wrap(body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    rows = json.load(open('/tmp/rows167.json'))
    for u, k, title, brief in rows:
        if not title: continue
        its = things(brief)[:9]
        if len(its) < 3:
            print('skip', u, k, len(its)); continue
        open(os.path.join(sys.argv[1], f'{u}__{k}.svg'), 'w').write(kit(its))
