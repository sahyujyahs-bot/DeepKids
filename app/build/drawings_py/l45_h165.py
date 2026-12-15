"""Code-drawn kit pictures (flat-lay of what an experiment, activity or project needs) for the flow.<id> slots.
python3 app/build/drawings_py/l45_h165.py <out dir> <slot list>   writes <unit id>__<slot key>.svg; render with
render_svg.js, then add with app/build/add_drawing.py. The slot list holds '## <unit id>' lines, each followed by
'<slot key><TAB><brief>' lines whose brief names the things the kit needs."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE = (
    '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#ffffff')
UNITS = {'ml', 'millilitre', 'millilitres', 'cm', 'centimetre', 'centimetres', 'metre', 'litre', 'gram', 'grams', 'mm',
         'level', 'small', 'minutes', 'seconds'}
NUMS = {'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'twelve': 12}

def rect(x, y, w, h, f, r=6): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, w=2.5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'

def notebook():
    return rect(-48, -62, 96, 124, BLUE, 8) + rect(-34, -46, 74, 92, '#fffdf2', 4) + ''.join(thin(-26, y, 32, y) for y in (-26, -8, 10, 28)) + ''.join(dot(-48, y, 4, INK) for y in (-45, -15, 15, 45))
def pencil():
    return g(rect(-70, -9, 112, 18, YEL, 3) + poly([(42, -9), (66, 0), (42, 9)], '#f3d9a8') + poly([(60, -3), (66, 0), (60, 3)], INK) + rect(-70, -9, 16, 18, PINK, 3), 0, 0, 1, -35)
def pencils():
    return ''.join(g(rect(-60, -8, 100, 16, c, 3) + poly([(40, -8), (62, 0), (40, 8)], '#f3d9a8'), 0, y, 1, -20) for y, c in ((-34, RED), (0, GREEN), (34, BLUE)))
def ruler(mm=False):
    b = rect(-65, -18, 130, 36, '#f3e2a0', 3) + ''.join(thin(x, -18, x, -6 if i % 5 else -11, 2) for i, x in enumerate(range(-58, 60, 7 if mm else 13)))
    return g(b, 0, 0, 1, -20)
def clock():
    b = circ(0, 0, 54, WHITE) + circ(0, 0, 4, INK) + thin(0, 0, 0, -34, 4) + thin(0, 0, 24, 14, 4)
    return b + ''.join(thin(40 * math.sin(a * math.pi / 6), -40 * math.cos(a * math.pi / 6), 47 * math.sin(a * math.pi / 6), -47 * math.cos(a * math.pi / 6)) for a in range(12)) + rect(-12, -66, 24, 12, RED, 3)
def tumbler(water=False, col=STEEL):
    b = ''
    if water: b += poly([(-38, -20), (38, -20), (30, 52), (-30, 52)], '#7cc4ee')
    return b + f'<path class="o" d="M-42,-55 L42,-55 L32,55 L-32,55 Z" fill="{col if not water else "none"}"/>' + (thin(-36, -20, 36, -20, 3) if water else '')
def clear_cup(): return tumbler(True)
def bowl(food=None):
    b = el(0, -10, 56, 14, '#e8edf5') if food else ''
    if food: b += el(0, -6, 46, 10, food)
    return path('M-60,-12 Q-52,50 0,50 Q52,50 60,-12 Z', STEEL if not food else 'none') + (el(0, -8, 60, 14, 'none') if False else '') + (b if food else el(0, -12, 60, 13, '#dfe4ee'))
def plate():
    return el(0, 8, 70, 30, STEEL) + el(0, 8, 46, 17, '#dfe4ee')
def katori(): return path('M-42,-18 Q-38,32 0,32 Q38,32 42,-18 Z', STEEL) + el(0, -18, 42, 9, '#dfe4ee')
def spoon(): return g(el(-42, 0, 28, 17, STEEL) + rect(-16, -5, 90, 10, STEEL, 5), 0, 0, 1, -25)
def bottle(fill='#7cc4ee'):
    return path('M-26,-30 Q-26,-46 -12,-52 L-12,-66 L12,-66 L12,-52 Q26,-46 26,-30 L26,56 L-26,56 Z', 'none') + poly([(-26, -12), (26, -12), (26, 56), (-26, 56)], fill) + path('M-26,-30 Q-26,-46 -12,-52 L-12,-66 L12,-66 L12,-52 Q26,-46 26,-30 L26,56 L-26,56 Z') + rect(-14, -76, 28, 12, RED, 3)
def jar(): return rect(-40, -34, 80, 92, '#dff1fa', 10) + rect(-44, -52, 88, 20, '#d9b24a', 5) + poly([(-40, 10), (40, 10), (40, 58), (-40, 58)], '#7cc4ee').replace('class="o"', '')
def paper(grid=False, big=False):
    b = poly([(-52, -64), (30, -64), (54, -40), (54, 64), (-52, 64)], WHITE) + poly([(30, -64), (30, -40), (54, -40)], '#e6e0cc')
    if grid:
        b += ''.join(thin(-52 + i * 15, -50 if i else -50, -52 + i * 15, 64, 1.5) for i in range(1, 7)) + ''.join(thin(-52, -40 + j * 14, 54, -40 + j * 14, 1.5) for j in range(1, 8))
    return g(b, 0, 0, 1.1 if big else 1)
def scissors():
    return g(line([(-50, 10), (40, -34)], 7) + line([(-50, -10), (40, 34)], 7) + circ(-52, 24, 17, RED) + circ(-52, -24, 17, RED) + dot(-8, 0, 5), 0, 0, 1, 0)
def tape(): return circ(0, 0, 48, YEL) + circ(0, 0, 24, '#fff6e0') + rect(30, 34, 56, 20, '#f2e17a', 3)
def die(): return rect(-40, -40, 80, 80, WHITE, 12) + ''.join(dot(x, y, 7) for x, y in ((-20, -20), (20, -20), (0, 0), (-20, 20), (20, 20)))
def coin(): return circ(-22, 14, 36, '#e8c04a') + circ(24, -16, 36, '#e8c04a') + circ(24, -16, 22, '#f3d97a')
def magnifier(): return circ(-14, -14, 40, '#dff1fa') + g(rect(-6, 44, 18, 62, BROWN, 6), 0, 0, 1, -45).replace('translate(0 0)', 'translate(-14 -14)')
def thermometer(): return rect(-12, -70, 24, 110, WHITE, 12) + circ(0, 48, 22, RED) + rect(-5, -20, 10, 66, RED, 3) + ''.join(thin(12, y, 22, y) for y in (-50, -34, -18))
def torch(): return g(rect(-60, -18, 90, 36, '#3b6fa8', 6) + poly([(30, -30), (66, -40), (66, 40), (30, 30)], YEL), 0, 0, 1, -15)
def foil(): return rect(-50, -30, 100, 60, '#e1e5ec', 8) + el(-50, 0, 14, 30, '#cfd4de') + path('M-50,30 Q-70,60 -40,64 L40,64 L40,30', '#d9dde6')
def leaves(): return el(-18, 0, 44, 22, '#b3813a', -30) + el(22, 12, 42, 20, '#c9a24a', 25) + el(0, -30, 38, 18, '#8aa04a', 70)
def beans(n=12):
    n = min(n, 24)
    return ''.join(el(-48 + (i % 6) * 19 + (i // 6 % 2) * 9, -30 + (i // 6) * 22, 11, 7, '#b5523b', (i * 37) % 80 - 40) for i in range(n))
def powder(col, kind='dish'):
    return el(0, 30, 60, 18, STEEL) + path('M-48,30 Q-30,-40 0,-44 Q30,-40 48,30 Z', col)
def sack(col): return path('M-44,56 L-52,-20 Q-30,-40 0,-30 Q30,-40 52,-20 L44,56 Z', col)
def knife(): return g(rect(-70, -9, 60, 18, BROWN, 4) + poly([(-10, -9), (66, -9), (66, 9), (-10, 9)], STEEL), 0, 0, 1, -25) + rect(-60, 36, 120, 22, '#d9b07a', 5)
def balloon(): return el(0, -14, 40, 50, RED) + poly([(-8, 36), (8, 36), (0, 46)], RED) + line([(0, 46), (6, 70), (-4, 84)], 3)
def phone(): return rect(-30, -58, 60, 116, '#3b4255', 10) + rect(-24, -46, 48, 84, '#bfe3f5', 3) + circ(0, 48, 5, '#9aa3b8')
def magnet(): return path('M-44,-50 L-44,10 A44,44 0 0 0 44,10 L44,-50 L22,-50 L22,10 A22,22 0 0 1 -22,10 L-22,-50 Z', RED) + rect(-44, -62, 22, 20, STEEL, 2) + rect(22, -62, 22, 20, STEEL, 2)
def nail(): return g(rect(-62, -4, 124, 8, '#7d8696', 3) + rect(-70, -11, 12, 22, '#7d8696', 3), 0, 0, 1, -30)
def thread(): return rect(-24, -40, 48, 80, '#dd5a8a', 6) + rect(-30, -50, 60, 12, '#d9b07a', 4) + rect(-30, 38, 60, 12, '#d9b07a', 4)
def cotton(): return ''.join(circ(x, y, 26, '#fffdf5') for x, y in ((-24, 8), (22, 10), (0, -14), (0, 20)))
def lemon(half=False):
    return (el(0, 0, 54, 40, YEL) + poly([(-54, 0), (-62, -4), (-54, -8)], YEL)) if not half else (circ(0, 0, 42, YEL) + circ(0, 0, 30, '#fff3a8') + ''.join(thin(0, 0, 28 * math.cos(a), 28 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]))
def apple(): return circ(0, 6, 46, RED) + rect(-3, -50, 6, 22, BROWN, 2) + el(16, -42, 16, 8, GREEN, -25)
def cabbage(): return circ(0, 0, 50, '#8b4a9c') + path('M-30,-30 Q0,10 30,-30', 'none') + path('M-40,10 Q0,-20 40,10', 'none')
def straw(): return g(rect(-70, -7, 140, 14, '#ff8fb1', 6), 0, 0, 1, -30) + g(rect(-70, -7, 140, 14, '#7cc4ee', 6), 14, 18, 1, -30)
def marsh(): return rect(-56, -26, 54, 52, '#fff', 14) + rect(8, -20, 44, 44, '#ffd7e6', 12)
def toothpick(): return ''.join(g(rect(-60, -3, 120, 6, '#e3c27a', 3), 0, y, 1, a) for y, a in ((-16, -10), (0, 5), (16, -4)))
def books(): return rect(-56, 8, 112, 30, BLUE, 4) + rect(-50, -22, 104, 30, GREEN, 4) + rect(-60, -50, 100, 28, ORG, 4)
def box(): return poly([(-50, -20), (0, -40), (50, -20), (50, 40), (0, 56), (-50, 40)], '#d9b07a') + poly([(-50, -20), (0, -2), (50, -20)], '#e8c690') + thin(0, -2, 0, 56)
def card(): return g(rect(-56, -40, 112, 80, '#f0d9a8', 4), 0, 0, 1, -8)
def peg(): return rect(-14, -50, 28, 100, '#d9b07a', 5) + rect(-14, -6, 28, 12, '#8d6a3a', 1)
def band(): return el(0, 0, 54, 34, 'none') + el(0, 0, 40, 22, 'none') + '<ellipse cx="0" cy="0" rx="47" ry="28" fill="none" stroke="#d94a4a" stroke-width="10"/>'
def ball(): return circ(0, 0, 44, '#f6efe0') + path('M-44,0 Q0,22 44,0', 'none')
def cucumber(): return g(el(0, 0, 70, 24, '#4f9a3c'), 0, 0, 1, -15) + circ(0, 0, 1, GREEN)
def banana(): return path('M-62,-20 Q0,64 64,-30 L56,-40 Q0,30 -54,-34 Z', YEL)
def potato(): return el(0, 4, 54, 38, '#b78a52', -10) + dot(-14, -4, 4, '#7a5a30') + dot(18, 12, 4, '#7a5a30')
def dough(): return circ(0, 6, 40, '#f1dfb8') + circ(-30, 20, 22, '#f1dfb8') + circ(32, 18, 24, '#f1dfb8')
def towel(): return rect(-60, -40, 120, 80, '#6fb7c9', 8) + ''.join(thin(-60, y, 60, y) for y in (-20, 0, 20))
def calc(): return rect(-36, -56, 72, 112, '#6a7285', 8) + rect(-28, -48, 56, 24, '#cfe9d4', 3) + ''.join(circ(-18 + 18 * c, -6 + 20 * r, 7, WHITE) for r in range(3) for c in range(3))
def protractor(): return path('M-64,36 A64,64 0 0 1 64,36 Z', '#dff1fa') + ''.join(thin(64 * math.cos(math.radians(a)) * .8, 36 - 64 * math.sin(math.radians(a)) * .8, 64 * math.cos(math.radians(a)), 36 - 64 * math.sin(math.radians(a))) for a in range(15, 180, 15))
def dropper(): return g(rect(-8, -50, 16, 80, '#dff1fa', 6) + el(0, -58, 16, 14, RED) + poly([(-5, 30), (5, 30), (0, 52)], '#dff1fa'), 0, 0, 1, 20)
def soap(): return rect(-52, -30, 104, 60, '#f4a6c8', 16)
def mirror(): return circ(0, 0, 50, '#e1f3fb') + path('M-30,-20 L-10,-40', 'none', 6)
def teabag(): return rect(-30, -34, 60, 70, '#d8b98a', 4) + thin(0, -34, 0, -64) + rect(-10, -80, 20, 16, RED, 2)
def ice(): return rect(-52, -20, 46, 46, '#dff1fa', 8) + rect(2, -26, 46, 46, '#cfeaf8', 8)
def sticky(): return rect(-40, -40, 80, 80, '#ffe66e', 3) + rect(-26, -8, 52, 8, '#f6c744', 2)
def marker(): return g(rect(-60, -12, 100, 24, '#2b3a67', 6) + rect(40, -8, 20, 16, INK, 3), 0, 0, 1, -25)
def stapler(): return rect(-56, -10, 112, 24, '#d94a4a', 6) + rect(-56, -26, 100, 18, '#7d8696', 4)
def yeast_bag(): return sack('#e8c690')
def egg_tray(): return ''.join(el(x, 10, 26, 18, '#e8c690') for x in (-52, 0, 52))
def cloth(): return path('M-60,-34 Q-20,-52 20,-34 Q50,-26 60,-34 L60,36 Q20,52 -20,36 Q-50,28 -60,36 Z', '#f0e9d6')
def tissue(): return rect(-40, -30, 80, 60, '#fdf4ff', 12) + path('M-30,0 Q0,-14 30,0', 'none', 2)
def string(): return path('M-60,20 C-30,-60 30,60 60,-20', 'none', 6)
def chalk(): return g(rect(-36, -10, 72, 20, WHITE, 6), 0, 0, 1, -20)

def multi(fn, n, *a):
    cols = 1 if n == 1 else 2 if n <= 4 else 3
    rows = math.ceil(n / cols); s = 1 / max(cols, rows) * 1.4
    return ''.join(g(fn(*a), (i % cols - (cols - 1) / 2) * 105 * s, (i // cols - (rows - 1) / 2) * 105 * s, s) for i in range(n))

# (pattern, drawer, label); first match wins, so specific things come before general ones
RULES = [
    (r'grown-up|helper|volunteer|neighbour|relative|cook|^two$|^low$|^red$|^things$|your own|kitchen with|place that|window sill|^window|^door|fridge|freezer|^tap$|^table$|^chair|^bed|room|wall|floor|clear view|stove|heat-proof|^bucket|\bbathroom|^sink', None, ''),
    (r'colou?r(ed)? pencil|pencils and colours|crayon|sketch pen', pencils, ''),
    (r'notebook|index card|clipboard', notebook, ''),
    (r'pencil', pencil, ''),
    (r'millimetre|ruler|metre scale|tape measure|measuring tape', ruler, ''),
    (r'clock|timer|stopwatch|watch', clock, ''),
    (r'squared paper|graph paper|results table', lambda: paper(True), ''),
    (r'chart paper|large sheet|large paper|newspaper|calendar|tracing|butter paper', lambda: paper(False, True), ''),
    (r'paper|slips|worksheet|labels?|map|newspaper', paper, ''),
    (r'sticky note', sticky, ''),
    (r'katori|bowl|pan\b|vessel|saucer|\bdish', katori, ''),
    (r'plate|thali|tray|lid', plate, ''),
    (r'clear (plastic )?cup|plastic cup|small cups|paper cup|\bcups?\b|measuring cup', clear_cup, ''),
    (r'tumbler|glass', None, 'tumbler'),
    (r'bottle', bottle, ''),
    (r'jar\b|jug', jar, ''),
    (r'spoon|fork|ladle', spoon, ''),
    (r'scissors', scissors, ''),
    (r'tape|masking', tape, ''),
    (r'\bdie\b|dice|ludo', die, ''),
    (r'coin|bottle cap|counter', coin, ''),
    (r'magnifying', magnifier, ''),
    (r'thermometer', thermometer, ''),
    (r'torch|lamp', torch, ''),
    (r'foil|cling', foil, ''),
    (r'dry leaves|leaves of', leaves, ''),
    (r'rajma|chana|bean|moong|gram\b|methi|seed|rice|dal\b|dried', beans, ''),
    (r'turmeric', lambda: powder('#e8a415'), 'turmeric'),
    (r'baking soda|soda', lambda: powder('#f4f4f4'), 'soda'),
    (r'sugar|kalkandu|jaggery', lambda: powder('#f7f1e1'), 'sugar'),
    (r'salt|alum|epsom|citric', lambda: powder('#f4f4f4'), 'salt'),
    (r'washing powder|yeast|flour|atta|cornflour|isabgol|starch', lambda: powder('#f1dfb8'), ''),
    (r'knife|chopping|board|grater|peeler', knife, ''),
    (r'balloon', balloon, ''),
    (r'phone|calculator', phone, ''),
    (r'magnet', magnet, ''),
    (r'nail|pin\b|needle', nail, ''),
    (r'thread|wool|string', thread, ''),
    (r'cotton', cotton, ''),
    (r'lemon', lemon, ''),
    (r'apple|potato|banana|cucumber', None, 'veg'),
    (r'cabbage', cabbage, ''),
    (r'straw', straw, ''),
    (r'marshmallow', marsh, ''),
    (r'toothpick', toothpick, ''),
    (r'book', books, ''),
    (r'box|tin\b|dabba|tiffin|packet|bag\b|pouch', box, ''),
    (r'card|cardboard|carton', card, ''),
    (r'peg|clip|stapler|fastener', peg, ''),
    (r'rubber band', band, ''),
    (r'ball\b', ball, ''),
    (r'dough|clay', dough, ''),
    (r'towel|sock|scarf|dupatta|cloth|handkerchief|shawl|sponge', towel, ''),
    (r'protractor', protractor, ''),
    (r'dropper', dropper, ''),
    (r'soap', soap, ''),
    (r'mirror', mirror, ''),
    (r'tea bag|tea leaves|tea dust|tea strainer|strainer', teabag, ''),
    (r'ice', ice, ''),
    (r'marker|pen\b|pens', marker, ''),
    (r'tissue|kitchen paper', tissue, ''),
    (r'vinegar|oil|milk|juice|water|soda water|decoction|colour|ink|tea\b|coffee', bottle, ''),
]
LABELS = {'vinegar': 'vinegar', 'oil': 'oil', 'milk': 'milk'}

def find(part):
    for pat, fn, tag in RULES:
        if re.search(pat, part):
            return fn, tag
    return False, ''

def count(part):
    m = re.match(r'^(?:about |roughly )?(\d+|%s)\b\s*(\w+)?' % '|'.join(NUMS), part)
    if not m or (m.group(2) or '') in UNITS: return 1
    return NUMS.get(m.group(1)) or int(m.group(1))

def kit(items):
    """items: the comma list from the brief. Returns (list of drawn things, coverage) or None."""
    things, seen, want, got = [], set(), 0, 0
    for item in items:
        for part in re.split(r' and | or |:', item.lower())[:1 if ' or ' in item.lower() and ' and ' not in item.lower() else 3]:
            part = part.strip()
            if not part: continue
            fn, tag = find(part)
            if fn is None and not tag: continue
            want += 1
            if fn is False: continue
            got += 1
            key = (fn, tag)
            if tag == 'tumbler':
                fn, tag = (lambda w=('water' in part): tumbler(w)), ''
                key = ('tumbler',)
            if tag == 'veg':
                fn = {'apple': apple, 'potato': potato, 'banana': banana, 'cucumber': cucumber}[re.search(r'apple|potato|banana|cucumber', part).group()]
                tag, key = '', (fn,)
            if key in seen: continue
            seen.add(key)
            n = count(part)
            lab = tag if tag in ('turmeric', 'soda', 'sugar', 'salt') else ''
            if fn is beans: things.append((lambda n=n: beans(n if n > 1 else 12), lab))
            elif n > 1 and fn in (katori, plate, clear_cup, coin, die) or ('tumbler' in key and n > 1):
                things.append((lambda f=fn, n=min(n, 9): multi(f, n), lab))
            else: things.append((fn, lab))
    return (things, got / want) if want else None

def layout(things):
    n = len(things)
    cols = n if n <= 3 else 3 if n <= 6 else 4
    rows = math.ceil(n / cols)
    cw, ch = 760 / cols, min(260, 520 / rows)
    s = min(cw, ch) / 172
    b = f'<rect class="o" x="24" y="24" width="752" height="552" rx="26" fill="#eed6a4"/>'
    nlab = 0
    for i, (fn, lab) in enumerate(things):
        inrow = min(cols, n - i // cols * cols)
        cx = 400 + (i % cols - (inrow - 1) / 2) * cw
        cy = 300 + (i // cols - (rows - 1) / 2) * (ch + 10)
        b += g(fn(), cx, cy - (10 if lab else 0), s)
        if lab and nlab < 3:
            b += text(cx, cy + 74 * s + 12, lab, 's'); nlab += 1
    return b

def build(slots):
    out = {}
    for uid, key, brief in slots:
        m = re.search(r'everything for ".*?": (.*?)\. Bright', brief)
        if not m or not key.startswith('flow.'): continue
        r = kit(m.group(1).split(', '))
        if r and len(r[0]) >= 3 and r[1] >= .7:
            out[f'{uid}__{key}'] = wrap(layout(r[0][:8]))
    return out

def read_slots(path):
    uid = None
    for line_ in open(path):
        if line_.startswith('## '): uid = line_.split()[1]
        elif line_.strip():
            key, brief = line_.rstrip('\n').split('\t', 1)
            yield uid, key, brief

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in build(read_slots(sys.argv[2])).items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
