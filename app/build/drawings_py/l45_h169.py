"""Code-drawn flat-lay kits (the opening picture of an experiment, activity, project or challenge) for Science L5 units.
python3 app/build/drawings_py/l45_h169.py <out dir>   writes <unit id>__flow.<id>.svg; render with render_svg.js,
then add with app/build/add_drawing.py. The kit lists come from the briefs in the slot list: each thing is matched to a drawer."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g

BLUE, WATER, STEEL, YEL, RED, GREEN, WOOD, PINK, WHITE, DARK = '#4aa3df', '#a8d8f0', '#c9ced8', '#f6c744', '#e8593b', '#7ab648', '#d9a66b', '#f4a6b8', '#ffffff', '#3a3f5c'

def rect(x, y, w, h, f, r=6): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, w=2.5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#1f2440" stroke-width="{w}" stroke-linecap="round"/>'

def pencil(c=YEL):
    return g(rect(-70, -9, 110, 18, c) + poly([(40, -9), (70, 0), (40, 9)], '#f1d3a0') + poly([(60, -3), (70, 0), (60, 3)], DARK) + rect(-84, -9, 16, 18, PINK, 4) + thin(-52, -9, -52, 9), 0, 0, 1, -28)
def paper(lines=True, f=WHITE):
    b = path('M-55,-70 L35,-70 L55,-50 L55,70 L-55,70Z', f) + path('M35,-70 L35,-50 L55,-50', '#e6e2d4', 3)
    return b + (''.join(thin(-38, y, 38, y, 2) for y in (-30, -10, 10, 30, 50)) if lines else '')
def notebook(f='#e8593b'):
    return rect(-50, -70, 100, 140, f, 8) + rect(-28, -42, 64, 70, '#fff6e0', 4) + ''.join(circ(-50, y, 5, STEEL) for y in range(-55, 70, 22))
def ruler(mm=True):
    b = rect(-75, -20, 150, 40, '#f6e3a1', 4)
    for i in range(-70, 71, 10): b += thin(i, -20, i, -6 if i % 20 == 0 else -12, 2)
    return g(b, 0, 0, 1, -20)
def phone(on=True):
    return rect(-32, -66, 64, 132, DARK, 12) + rect(-26, -54, 52, 104, '#bfe3f5' if on else '#555', 4) + circ(0, -10, 18, WHITE) + thin(0, -10, 0, -22, 3) + thin(0, -10, 9, -4, 3)
def spoon(c=STEEL):
    return g(el(-40, 0, 30, 20, c) + path('M-12,-6 L70,-5 L70,5 L-12,6Z', c), 0, 0, 1, -25)
def scissors():
    b = g(el(-14, 0, 60, 8, STEEL) + circ(-62, 0, 14, RED), 0, 0, 1, 20) + g(el(-14, 0, 60, 8, STEEL) + circ(-62, 0, 14, RED), 0, 0, 1, -20)
    return g(b, 20, 0, 1, 180)
def tumbler(c=WATER, steel=False, level=.6):
    wall = STEEL if steel else '#e6f4fb'
    h = 120 * level
    b = path('M-45,-60 L45,-60 L36,60 L-36,60Z', wall)
    return b + (path(f'M{-45 + (60 - (60 - h)) * 0.0675:.0f},{60 - h:.0f} L{45 - h * 0.0675:.0f},{60 - h:.0f} L36,60 L-36,60Z', c) if not steel else '') + thin(-45, -60, 45, -60, 5)
def katori(c=STEEL): return path('M-62,-10 L62,-10 Q55,45 0,48 Q-55,45 -62,-10Z', c) + el(0, -10, 62, 12, '#e8ecf2')
def plate(c=WHITE): return el(0, 5, 78, 30, c) + el(0, 3, 52, 18, '#eef2f6')
def tray(): return path('M-80,-30 L80,-30 L66,40 L-66,40Z', STEEL) + path('M-68,-20 L68,-20 L58,32 L-58,32Z', '#e8ecf2', 2.5)
def bowl(c=STEEL, fill=None):
    return path('M-65,-20 L65,-20 Q55,55 0,58 Q-55,55 -65,-20Z', c) + (el(0, -20, 65, 14, fill) if fill else el(0, -20, 65, 14, '#e8ecf2'))
def granules(fill):
    b = bowl(WOOD if False else STEEL, fill)
    return b + ''.join(dot(x, -20 + y, 3, '#fff6e0' if fill in ('#f5f0e6',) else '#8a5a2a') for x, y in ((-30, 0), (0, 4), (30, -3), (-12, -6), (15, 6)))
def bottle(c='#e6f4fb', cap=RED, lab=None):
    b = rect(-28, -30, 56, 100, c, 12) + rect(-12, -60, 24, 32, c, 4) + rect(-14, -72, 28, 14, cap, 3)
    return b + (rect(-28, 5, 56, 30, lab, 2) if lab else '')
def jug():
    return path('M-38,-60 L38,-60 L32,60 L-32,60Z', '#e6f4fb') + path('M38,-45 Q70,-45 62,-10 Q58,10 36,10', 'none', 6) + thin(-38, -60, -52, -70, 5) + ''.join(thin(-38 + (i % 2) * 0 + 4, y, -22, y, 2.5) for i, y in enumerate((-30, 0, 30)))
def bucket(): return path('M-52,-45 L52,-45 L40,60 L-40,60Z', '#e8593b') + el(0, -45, 52, 10, '#c93f25') + path('M-50,-45 Q0,-110 50,-45', 'none', 3)
def jar(): return rect(-40, -40, 80, 100, '#e6f4fb', 10) + rect(-44, -60, 88, 22, STEEL, 4)
def box(c='#c9a066'): return path('M-60,-30 L60,-30 L60,50 L-60,50Z', c) + path('M-60,-30 L-40,-52 L80,-52 L60,-30Z', '#dcb77c') + path('M60,-30 L80,-52 L80,28 L60,50Z', '#b88e50')
def pot(): return rect(-52, -40, 104, 90, STEEL, 8) + thin(-52, -20, 52, -20, 4) + rect(-70, -34, 20, 12, STEEL, 4) + rect(50, -34, 20, 12, STEEL, 4)
def tape(c='#f4e2a0'): return circ(0, 0, 55, c) + circ(0, 0, 22, '#fff6e0') + poly([(40, 38), (72, 60), (52, 66), (30, 48)], c)
def rubber_band(): return f'<ellipse class="o n" cx="0" cy="0" rx="58" ry="32" style="stroke-width:11;stroke:#e8593b"/>'
def string(c='#b5651d'):
    return ''.join(f'<ellipse class="n" cx="0" cy="0" rx="{60 - i * 9}" ry="{40 - i * 6}" fill="none" stroke="{c}" stroke-width="5"/>' for i in range(4)) + path('M40,30 Q70,60 30,70', 'none', 4)
def straw(c=RED): return g(rect(-75, -7, 150, 14, '#fff', 6) + ''.join(poly([(x, -7), (x + 12, -7), (x + 24, 7), (x + 12, 7)], c) for x in range(-70, 60, 28)), 0, 0, 1, -30)
def calculator(): return rect(-42, -62, 84, 124, '#4a4f6e', 10) + rect(-32, -52, 64, 22, '#cfe8c0', 3) + ''.join(rect(-32 + c * 22, -20 + r * 22, 18, 16, '#e8e8f0', 3) for r in range(4) for c in range(3))
def clock(stop=False): return circ(0, 5, 52, WHITE) + (rect(-8, -62, 16, 12, STEEL, 3) if stop else '') + thin(0, 5, 0, -30, 5) + thin(0, 5, 24, 18, 5) + ''.join(dot(*[round(v) for v in (46 * math.sin(a * math.pi / 6), 5 - 46 * math.cos(a * math.pi / 6))], 3) for a in range(12))
def coin(): return circ(0, 0, 40, '#e6b84a') + circ(0, 0, 28, '#f3cf6a')
def torch(): return g(rect(-70, -16, 90, 32, DARK, 6) + poly([(20, -16), (62, -32), (62, 32), (20, 16)], STEEL) + el(62, 0, 8, 32, '#fff3a0'), 0, 0, 1, -15)
def balloon(): return el(0, -15, 50, 62, '#e8593b') + poly([(-8, 44), (8, 44), (0, 54)], '#c93f25') + path('M0,54 Q-14,70 4,80', 'none', 3)
def cloth(c=BLUE): return rect(-65, -42, 130, 84, c, 8) + ''.join(thin(x, -42, x, 42, 2.5) for x in range(-45, 65, 30))
def magnifier(): return circ(-15, -15, 42, '#dff2fb') + g(rect(0, -9, 62, 18, WOOD, 6), 22, 22, 1, 45)
def marker(c=BLUE): return g(rect(-60, -12, 100, 24, c, 6) + rect(40, -8, 22, 16, DARK, 3) + rect(-60, -12, 24, 24, WHITE, 4), 0, 0, 1, -25)
def thermometer(): return g(rect(-8, -62, 16, 100, WHITE, 8) + rect(-3, -20, 6, 58, RED, 3) + circ(0, 46, 14, RED), 0, 0, 1, 25)
def scale(): return rect(-65, -10, 130, 62, '#9aa4b8', 12) + rect(-30, 0, 60, 16, '#cfe8c0', 3) + el(0, -22, 55, 14, STEEL)
def ice(): return rect(-48, -22, 44, 44, '#d8f1fb', 8) + rect(2, -2, 44, 44, '#d8f1fb', 8) + rect(-20, -50, 40, 40, '#e8f8ff', 8)
def clay(c='#c7774a'): return el(0, 8, 52, 38, c) + el(-12, -4, 18, 10, '#d99067')
def books(): return rect(-70, 15, 140, 28, BLUE, 4) + rect(-60, -13, 120, 28, GREEN, 4) + rect(-65, -41, 125, 28, RED, 4)
def paperclip(): return '<path class="n" d="M-30,-50 L-30,40 Q-30,60 -10,60 Q10,60 10,40 L10,-30 Q10,-45 -4,-45 Q-18,-45 -18,-30 L-18,30" fill="none" stroke="#9aa4b8" stroke-width="7" stroke-linecap="round"/>'
def card(): return g(rect(-60, -40, 120, 80, '#f3c6a0', 4), 0, 0, 1, -8)
def mirror(): return el(0, 0, 50, 62, '#e6f4fb') + el(0, 0, 38, 50, '#bfe3f5') + poly([(-20, -30), (-6, -38), (-30, -6)], WHITE)
def magnet(): return path('M-45,60 L-45,-5 A45,45 0 0 1 45,-5 L45,60 L22,60 L22,-5 A22,22 0 0 0 -22,-5 L-22,60Z', RED) + rect(-45, 40, 23, 20, STEEL, 0) + rect(22, 40, 23, 20, STEEL, 0)
def protractor(): return path('M-70,40 A70,70 0 0 1 70,40Z', '#dff2fb') + ''.join(thin(70 * math.cos(a * math.pi / 18) * .92, 40 - 70 * math.sin(a * math.pi / 18) * .92, 70 * math.cos(a * math.pi / 18), 40 - 70 * math.sin(a * math.pi / 18), 2) for a in range(1, 18))
def compass(): return thin(0, -55, -30, 55, 7) + thin(0, -55, 30, 55, 7) + circ(0, -55, 11, STEEL) + poly([(-34, 55), (-26, 55), (-30, 72)], DARK) + poly([(26, 55), (34, 55), (30, 72)], RED)
def foil(): return rect(-60, -25, 120, 50, '#dfe3ea', 25) + el(-60, 0, 14, 25, '#c0c6d2') + path('M60,10 L80,52 L40,52Z', '#dfe3ea')
def sponge(): return rect(-52, -30, 104, 60, '#f2d84a', 10) + rect(-52, 12, 104, 18, GREEN, 8) + ''.join(dot(x, y, 4, '#d0b830') for x, y in ((-30, -12), (-5, -18), (25, -8), (-15, 0), (35, 4)))
def syringe(): return g(rect(-60, -14, 90, 28, '#e6f4fb', 6) + rect(30, -4, 36, 8, STEEL, 2) + rect(-84, -10, 26, 20, '#cfd4de', 3) + thin(-70, 0, -50, 0, 2) + ''.join(thin(x, -14, x, -6, 2) for x in range(-50, 30, 12)), 0, 0, 1, -15)
def dropper(c=RED): return rect(-24, -20, 48, 80, c, 12) + rect(-12, -45, 24, 26, '#cfd4de', 4) + rect(-8, -68, 16, 24, DARK, 8)
def beads(c1=RED, c2=BLUE): return ''.join(circ(x, y, 13, c1 if (x + y) % 3 else c2) for x, y in ((-30, -20), (0, -26), (30, -16), (-40, 14), (-10, 10), (22, 16), (46, 8), (-20, 40), (14, 44)))
def matchbox(): return rect(-60, -28, 120, 56, '#c93f25', 5) + rect(-48, -18, 96, 36, '#f0e0b0', 3)
def potato(): return el(0, 5, 58, 40, '#b88e50', -10) + ''.join(dot(x, y, 4, '#8a6a30') for x, y in ((-25, 0), (10, -12), (28, 14), (-5, 22)))
def comb(): return rect(-65, -30, 130, 22, '#e8593b', 5) + ''.join(rect(x, -10, 5, 40, '#e8593b', 2) for x in range(-62, 62, 11))
def bag(): return path('M-45,-45 L45,-45 L55,60 L-55,60Z', '#e6f4fb') + path('M-25,-45 Q0,-90 25,-45', 'none', 4)
def funnel(): return poly([(-55, -45), (55, -45), (10, 20), (10, 62), (-10, 62), (-10, 20)], STEEL)
def strainer(): return circ(-10, -10, 42, '#e8ecf2') + ''.join(thin(-10 - 36 + i * 12, -10, -10 - 36 + i * 12, -10, 1) for i in range(0)) + g(rect(0, -7, 70, 14, STEEL, 6), 22, 22, 1, 45)
def stick(): return g(rect(-70, -9, 140, 18, '#e9c98f', 8), 0, 0, 1, -20)
def cloth_pegs(): return rect(-12, -45, 24, 90, '#c9a066', 4) + thin(0, -45, 0, 5, 2.5)
def tube(): return g(rect(-75, -20, 150, 40, '#c9a066', 6) + el(75, 0, 10, 20, '#a8803f'), 0, 0, 1, -15)
def hanger(): return '<path class="o n" d="M0,-40 Q0,-60 15,-60 Q30,-60 30,-45 Q30,-35 0,-30 L-70,40 L70,40 L0,-30" fill="none"/>'
def leaf(): return el(0, 0, 60, 30, GREEN, -30) + thin(-45, 20, 45, -20, 3)
def dominoes(): return ''.join(g(rect(-12, -34, 24, 68, WHITE, 3) + thin(-12, 0, 12, 0, 2) + dot(0, -16, 3) + dot(0, 18, 3), x, 0, 1, a) for x, a in ((-40, -8), (0, 0), (40, 8)))
def toothbrush(): return g(rect(-75, -7, 110, 14, BLUE, 6) + rect(35, -12, 36, 24, WHITE, 4) + ''.join(thin(x, -12, x, -24, 3) for x in range(40, 70, 6)), 0, 0, 1, -20)

N = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
SALTY, FLOUR, BROWNG, GREENG = '#f5f0e6', '#fbf3df', '#b5651d', '#7a9a3a'
# (regex on one thing in a kit list, key, drawer); first match wins, so the specific comes before the general
KINDS = [
    (r'syringe', 'syringe', syringe), (r'thermometer', 'thermometer', thermometer), (r'\bscale\b', 'scale', scale),
    (r'magnif', 'magnifier', magnifier), (r'scissors', 'scissors', scissors), (r'protractor', 'protractor', protractor),
    (r'school compass', 'compass', compass), (r'ruler|measuring tape|tape measure', 'ruler', ruler),
    (r'phone|earphone', 'phone', phone), (r'stopwatch', 'stopwatch', lambda: clock(True)), (r'clock|watch|timer', 'clock', clock),
    (r'calculator', 'calculator', calculator), (r'rubber band|clothes clips?', 'band', rubber_band),
    (r'marker|sketch pen|felt pen|\bpen\b', 'marker', marker), (r'pencil|crayon', 'pencil', pencil), (r'eraser|\brubber\b', 'eraser', lambda: rect(-35, -20, 70, 40, PINK, 8)),
    (r'notebook|exercise book|maths book', 'notebook', notebook), (r'\bbooks?\b|blocks?', 'books', books),
    (r'paper clip', 'clip', paperclip), (r'paper cup', 'cup', lambda: tumbler(WATER, False, .01)),
    (r'masking tape|paper tape|sticky tape|clear tape|\btape\b', 'tape', tape), (r'stiff card|\bcard\b|cardboard sheet', 'card', card),
    (r'tissue|paper|slips|chart|newspaper|magazine|strips?\b', 'paper', paper),
    (r'foil|cling', 'foil', foil), (r'string|thread|wool|rope|hairs?\b', 'string', string), (r'straws?\b', 'straw', straw),
    (r'tube', 'tube', tube), (r'balloon', 'balloon', balloon), (r'torch', 'torch', torch), (r'mirror', 'mirror', mirror),
    (r'magnet', 'magnet', magnet), (r'coin|bottle caps?|button', 'coin', coin), (r'beads?|counters|marble|peppercorn', 'beads', beads),
    (r'domino', 'dominoes', dominoes), (r'measuring (cup|jug)|\bjug', 'jug', jug), (r'steel (tumbler|glass)|tumbler.*steel', 'steel tumbler', lambda: tumbler(steel=True)),
    (r'tumbler|\bglass\b|\bcups?\b|mug', 'tumbler', tumbler), (r'katori|saucer', 'katori', katori), (r'tray|thali', 'tray', tray),
    (r'^((small|white|dark|steel|second|large|flat) )*(plate|lid)\b|plate', 'plate', plate), (r'bowl|basin', 'bowl', bowl), (r'bucket|\btub\b|vessel', 'bucket', bucket), (r'bottle', 'bottle', bottle),
    (r'\bjar', 'jar', jar), (r'dabba|\bbox|container', 'box', box), (r'\bpan\b|\bpot\b', 'pot', pot), (r'funnel', 'funnel', funnel),
    (r'strainer', 'strainer', strainer), (r'sponge', 'sponge', sponge), (r'towel|cloth|handkerchief|scarf|bedsheet|blanket|quilt', 'cloth', cloth),
    (r'spoon|teaspoon|tablespoon', 'spoon', spoon),
    (r'salt|sugar|rice|rava|flour|atta|talcum|sand|soil', 'granules', lambda: granules(SALTY)),
    (r'dal|moong|chana|rajma|beans|pulses|peas|pepper', 'pulses', lambda: granules(BROWNG)),
    (r'\boil\b|vinegar|vanilla|soap|nail polish|food colo|\bink\b|liquid', 'dropper', dropper), (r'\bice\b(?!-)', 'ice', ice),
    (r'clay|plasticine|dough|play dough', 'clay', clay), (r'potato', 'potato', potato), (r'matchbox', 'matchbox', matchbox),
    (r'comb\b', 'comb', comb), (r'zip|plastic bag|\bbag\b', 'bag', bag), (r'peg', 'peg', cloth_pegs), (r'ice-cream stick', 'stick', stick),
    (r'toothbrush', 'toothbrush', toothbrush), (r'\bleaf|leaves|stalks?|stems?', 'leaf', leaf),
]

# (unit id, slot key) -> the things the experiment needs, as listed in its brief
KITS = {
    ('sci.sound.doppler-and-shock.L5', 'flow.a1'): 'two sheets of plain paper in landscape position, school compass, 30 centimetre ruler, protractor, pencil',
    ('sci.sound.doppler-and-shock.L5', 'flow.a2'): 'sheet of plain paper, coloured pencils in blue, 30 centimetre ruler with millimetres, sharp pencil',
    ('sci.sound.doppler-and-shock.L5', 'flow.a3'): 'balloon, marker pen, piece of string 40 centimetres long, 30 centimetre ruler, paper and a pencil',
    ('sci.sound.doppler-and-shock.L5', 'flow.a4'): 'grown-up, paper and a pencil on a clipboard or book',
    ('sci.sound.doppler-and-shock.L5', 'flow.p1'): "book or a grown-up's phone, calculator or phone, plain paper, pencil",
    ('sci.sound.doppler-and-shock.L5', 'flow.ch1'): 'tray, phone with a stopwatch and a video camera, small plastic bottle with a tiny hole in the cap, paper tape, paper and a pencil, calculator',
    ('sci.sound.music.L5', 'flow.e1'): 'stiff plastic ruler of about 30 centimetres, heavy book or block, second ruler or a measuring tape, phone with a free tuner app, paper and a pencil',
    ('sci.sound.music.L5', 'flow.e2'): 'eight cards or slips of paper, steel glass, phone, pencil, rating sheet drawn on paper',
    ('sci.sound.music.L5', 'flow.a1'): 'paper and a pencil',
    ('sci.sound.music.L5', 'flow.a2'): 'paper strips or two sheets of A4 paper, ruler with millimetres, masking tape, pencil',
    ('sci.sound.music.L5', 'flow.a3'): 'phone with a free piano app, paper and a pencil',
    ('sci.sound.music.L5', 'flow.a4'): 'phone with a free metronome app, helper',
    ('sci.sound.music.L5', 'flow.p1'): 'notebook and a pencil, window or a place',
    ('sci.sound.music.L5', 'flow.ch1'): 'six plain drinking straws about 0.6 centimetres wide, scissors, masking tape, ruler with millimetres, phone with a free tuner app',
    ('sci.sound.noise-and-ears.L5', 'flow.e2'): 'phone with a free sound-meter app, second phone, sheet of paper stood up on its edge, wall of 6, thick folded blanket or quilt, tape measure, quiet room with the door shut and the fan off',
    ('sci.sound.noise-and-ears.L5', 'flow.a1'): 'paper cut into 12 small slips, pencil, sheet of paper folded into four boxes',
    ('sci.sound.noise-and-ears.L5', 'flow.a3'): 'steel spoon and a steel tumbler, helper, scarf',
    ('sci.sound.noise-and-ears.L5', 'flow.a4'): 'radio or a phone playing quiet talking at the volume of a conversation, steel spoon and tumbler, rubber band stretched over a bowl, whistle or a small bell, helper in the next room, paper and a pencil',
    ('sci.sound.noise-and-ears.L5', 'flow.a5'): 'phone with a sound-meter app, paper and a pencil',
    ('sci.sound.noise-and-ears.L5', 'flow.p1'): "sheet of squared paper, pencil, phone or earphones, clock or the phone's own screen-time or listening record",
    ('sci.sound.noise-and-ears.L5', 'flow.p2'): 'phone with a sound-meter app, paper, grown-up',
    ('sci.sound.noise-and-ears.L5', 'flow.ch1'): 'shoebox or a small cardboard box with a window cut in one side, phone playing a steady traffic or fan sound, phone with a sound-meter app placed inside the box, scraps of cloth, scissors',
    ('sci.sound.sound-moves.L5', 'flow.e1'): 'two wooden spoons or two flat wooden blocks, phone with a stopwatch, helper, measuring tape of 3 metres, paper and a pencil',
    ('sci.sound.sound-moves.L5', 'flow.e2'): 'two wooden spoons, phone with a stopwatch, helper, quilt, tall empty steel pot and a folded towel',
    ('sci.sound.sound-moves.L5', 'flow.a1'): 'small battery torch, steel plate and a spoon, phone with a stopwatch, helper',
    ('sci.sound.sound-moves.L5', 'flow.a2'): 'large flat board or a big steel tray, folded blanket, chair, helper, paper and a pencil',
    ('sci.sound.sound-moves.L5', 'flow.a3'): 'paper and a pencil, friend or a grown-up, toy xylophone or steel glasses of water',
    ('sci.sound.sound-moves.L5', 'flow.a4'): 'wide flight of equal stone steps, measuring tape, two wooden spoons, phone with a free tuner app',
    ('sci.sound.sound-moves.L5', 'flow.ch1'): 'two wooden spoons or a steel plate and a spoon, phone stand or a stack of books, phone with a stopwatch, helper, paper and a pencil',
    ('sci.sound.vibration.L5', 'flow.e1'): 'plastic comb with at least 40 teeth of the same size, stiff card about 5 cm by 8 cm, sketch pen or a dab of nail polish, phone stopwatch, notebook page and a pencil',
    ('sci.sound.vibration.L5', 'flow.e2'): 'steel bowl or a wide steel tumbler, cling film, strong rubber band that fits round the bowl, rava, steel plate, ruler or a measuring tape',
    ('sci.sound.vibration.L5', 'flow.e3'): 'steel tablespoon, cotton string, knitting wool, rubber bands, plastic bucket or a large steel vessel',
    ('sci.sound.vibration.L5', 'flow.a2'): 'rubber bands, chair, clothes peg',
    ('sci.sound.vibration.L5', 'flow.a3'): 'cardboard tubes from kitchen foil or cling film, scissors or a knife, empty plastic bottle with its cap',
    ('sci.sound.vibration.L5', 'flow.p1'): 'paper cup, balloon, rubber band, small flat mirror about 1 cm across, glue or double-sided tape, torch or a phone torch, ruler',
    ('sci.sound.vibration.L5', 'flow.c1'): 'phone set, steel plate, kitchen sponge, bottle caps, handful of rice in a shallow lid',
    ('sci.sound.volume-and-pitch.L5', 'flow.e1'): 'thin, table with a leg you can tie the string to, 1-litre plastic bottle with its cap, small cloth bag or plastic carry bag with two handles, four tumblers, pencils with round sides, smooth round pen and sticky tape',
    ('sci.sound.volume-and-pitch.L5', 'flow.e2'): 'Water-Bottle String from the first experiment, ruler, phone with a free sound meter app and a free tuner app, stopwatch',
    ('sci.sound.volume-and-pitch.L5', 'flow.e3'): 'phone that can play an alarm tune or a song, second phone with a free sound meter app, cotton bath towel, steel dabba with a lid, ruler or measuring tape, sticky tape or chalk',
    ('sci.sound.volume-and-pitch.L5', 'flow.a1'): 'your own voice, paper and a pencil',
    ('sci.sound.volume-and-pitch.L5', 'flow.a2'): 'phone with a free sound meter app, measuring tape or a ruler, squared paper, pencil and a red pencil',
    ('sci.sound.volume-and-pitch.L5', 'flow.a3'): 'tall, jug or a mug with a spout, bucket or a sink, ruler',
    ('sci.sound.volume-and-pitch.L5', 'flow.a4'): 'rubber band about 8 cm long when it lies flat, door handle or a window grille, ruler',
    ('sci.sound.volume-and-pitch.L5', 'flow.a5'): 'real instrument at home if you have one, paper and a pencil',
    ('sci.sound.volume-and-pitch.L5', 'flow.p1'): 'bottles of the same size and shape, water and a jug, Water-Bottle String from the first experiment, strips of paper and sticky tape, ruler, phone with a free tuner app',
    ('sci.sound.volume-and-pitch.L5', 'flow.c1'): 'about 2 metres of thin strong string, empty box, pencils, bottle of water, paper cup or a steel tumbler',
    ('sci.sound.waves.L5', 'flow.e1'): 'three stiff tubes, ruler with millimetres or a measuring tape, phone with a free tuner app, paper and a pencil',
    ('sci.sound.waves.L5', 'flow.e2'): 'baking tray or a large steel thali with a flat bottom, two pencil boxes or two rulers, little water, phone torch, flat spoon, paper and a pencil',
    ('sci.sound.waves.L5', 'flow.a1'): 'paper tape or masking tape, tape measure or a ruler, phone with a stopwatch, corridor or room about 6 metres long',
    ('sci.sound.waves.L5', 'flow.a2'): 'phone that rings, helper with another phone, steel tin with a tight lid, aluminium foil, plastic tub with a lid, paper and a pencil',
    ('sci.sound.waves.L5', 'flow.a3'): '20 dominoes, ruler or measuring tape, phone with a camera, phone stand or books',
    ('sci.sound.waves.L5', 'flow.p1'): 'stiff wrapping-paper rolls or rolled card, ruler with millimetres or a measuring tape, masking tape, phone with a free tuner app, graph paper or squared paper',
    ('sci.sound.waves.L5', 'flow.ch1'): 'baking tray or a large steel thali, modelling clay or plasticine, two pencil boxes or small blocks, phone torch, paper and a pencil',
    ('sci.states.evaporation-and-condensation.L5', 'flow.e1'): 'clear glass or jar with straight sides, ruler marked in millimetres, steel plate with a rim, steel bowl, steel tumbler, jar with a screw lid, tap water',
    ('sci.states.evaporation-and-condensation.L5', 'flow.e2'): 'small steel bowls of the same size, hot water: one tumbler of boiling water mixed with two tumblers of tap water in a steel jug, cooking oil, tablespoon, cold, clock, thermometer that reads up',
    ('sci.states.evaporation-and-condensation.L5', 'flow.e3'): 'coat hanger, clothes clips, cotton handkerchiefs of the same kind, bowl of water and a teaspoon, sheet of paper, ceiling fan or table fan, chair',
    ('sci.states.evaporation-and-condensation.L5', 'flow.a1'): 'steel tumbler, davara, hot water: one tumbler of boiling water mixed with two tumblers of tap water, steel jug and a clock',
    ('sci.states.evaporation-and-condensation.L5', 'flow.a2'): 'steel plate with a low rim, whole dry chana or dry peas, bedsheet or a big tray, second plate, clock that shows seconds',
    ('sci.states.evaporation-and-condensation.L5', 'flow.a3'): 'sheet of plain paper, pencil, coin',
    ('sci.states.evaporation-and-condensation.L5', 'flow.a4'): 'steel pan, tap water, stove, cold',
    ('sci.states.evaporation-and-condensation.L5', 'flow.a5'): 'large sheet of paper, pencils or crayons, steel tumbler, your drawing from Draw the Particles',
    ('sci.states.evaporation-and-condensation.L5', 'flow.a6'): 'shiny steel tumbler, tap water, ice cubes, room, spoon and a dry cloth, weather app that shows the dew point',
    ('sci.states.evaporation-and-condensation.L5', 'flow.c1'): 'two large bowls of about the same size, two small steel katoris, clear cling film, string or large rubber bands, two small stones or coins, salt, teaspoon',
    ('sci.states.evaporation-and-condensation.L5', 'flow.c2'): '24 ice cubes, steel tumblers, two dry trays or large plates, two dry handkerchiefs of the same kind, hanger balance from The Tilting Hanger, tap water and salt, clock',
    ('sci.states.expanding-when-hot.L5', 'flow.e1'): 'plain single-wall steel water bottle of 300, clear plastic straw, modelling clay, dropper and a drop of food colour, fridge-cold water with plenty of ice, bath-warm water in a second deep, third deep',
    ('sci.states.expanding-when-hot.L5', 'flow.a1'): 'one cucumber slice about 5 millimetres thick, small plate, freezer and a fridge',
    ('sci.states.expanding-when-hot.L5', 'flow.a2'): "paper and a pencil, chemist's shop",
    ('sci.states.expanding-when-hot.L5', 'flow.p1'): 'digital clinical thermometer, soap and water, paper and pencil',
    ('sci.states.expanding-when-hot.L5', 'flow.ch1'): 'steel-bottle thermometer from the Halfway Test, thinner clear straws, modelling clay, same two baths as in the Halfway Test, ruler with millimetres',
    ('sci.states.gas-laws.L5', 'flow.e1'): 'plain 10-millilitre syringe with no needle, soft clay, kitchen scale that shows grams, ruler in centimetres, tray or a large plate, pencil and paper',
    ('sci.states.gas-laws.L5', 'flow.e2'): 'small clear plastic bottle of about 200 millilitres, clear drinking straw, soft clay or plasticine, cup of water with a few drops of food colouring or ink, ruler in centimetres, clock or phone with a timer, towel',
    ('sci.states.gas-laws.L5', 'flow.a1'): 'kitchen scale that shows grams, cup of dry rice, spoon',
    ('sci.states.gas-laws.L5', 'flow.a2'): 'cup of rice, small handful of moong dal, few chana dal, 4 small steel bowls or katoris, paper and pencil',
    ('sci.states.gas-laws.L5', 'flow.a3'): '10-millilitre syringe with no needle, tall clear plastic cup of water, drinking straw, tray',
    ('sci.states.gas-laws.L5', 'flow.a4'): '2 clear plastic cups, cold water from the fridge, tap water that has stood in the room all day, marker pen and a clock',
    ('sci.states.gas-laws.L5', 'flow.p1'): 'phone or computer with a weather page that shows air pressure, notebook and a pencil, squared paper',
    ('sci.states.gas-laws.L5', 'flow.ch1'): 'strong zip-lock bag or thick plastic bag, drinking straw or a short tube, books, flat board, tape, kitchen scale',
    ('sci.states.particles.L5', 'flow.e1'): 'three identical clear plastic tumblers of about 250 millilitres, fridge-cold water, food colour or ink, dropper or a clean teaspoon, sheet of white paper, phone with a stopwatch, marker pen',
    ('sci.states.particles.L5', 'flow.e2'): 'four identical clear plastic tumblers, about 150 millilitres of fridge-cold water, four level teaspoons of sugar, two clean spoons, phone with a stopwatch, torch',
    ('sci.states.particles.L5', 'flow.a1'): 'steel or plastic tray with a rim, one cup of rice or small dal grains, big cardboard box or a large tray with a lid',
    ('sci.states.particles.L5', 'flow.a2'): 'cotton ball, few drops of vanilla essence, three chairs or cushions placed 1, phone with a stopwatch, small plate or lid',
    ('sci.states.particles.L5', 'flow.p1'): 'china grass, two small clear plastic cups with straight sides, food colour and a toothpick, ruler with millimetres, cling wrap or a plate, fridge',
    ('sci.states.particles.L5', 'flow.ch1'): 'sugar and a measuring spoon, tap water and a plastic tumbler, clean spoon, phone with a stopwatch and a torch, paper and a pencil',
    ('sci.states.phase-maps.L5', 'flow.e1'): '20-millilitre syringe with no needle, soft clay, sink or a large tray, clear glass or steel tumbler of tap water, steel tumbler of water cooled in the fridge, steel tumbler of fresh tap water, clock or phone timer',
    ('sci.states.phase-maps.L5', 'flow.e2'): 'clean cotton cloth, zip-lock bag, small tray or plate, kitchen scale that shows grams, freezer',
    ('sci.states.phase-maps.L5', 'flow.p1'): '2 camphor tablets from a puja shop, small saucer, small closed steel box or a jar with a lid, sheet of paper',
    ('sci.states.phase-maps.L5', 'flow.ch1'): 'whole green moong, split moong, 4 small steel bowls, water, spoon',
    ('sci.states.properties-of-water.L5', 'flow.e1'): 'two clear plastic cups of the same size, water from the tap, coconut oil, marker pen, freezer with a level shelf, bowl of tap-warm water, clear plastic tumbler',
    ('sci.states.properties-of-water.L5', 'flow.e2'): 'steel plate or a shallow bowl, spoonful of ground black pepper, few drops of liquid soap or dish wash, paper clip, clean coin, second small cup, towel',
    ('sci.states.properties-of-water.L5', 'flow.a1'): 'two clear plastic cups or tumblers, 3 ice cubes, tap water, spoon',
    ('sci.states.properties-of-water.L5', 'flow.a2'): 'strips about 2 centimetres wide and 15 centimetres long of kitchen tissue, tall glass or steel tumbler of water with a few drops of food colour or ink, ruler, clothes peg or tape',
    ('sci.states.properties-of-water.L5', 'flow.p1'): '3 fresh stalks of celery with leaves, 3 tumblers, food colour or ink, ruler and a pencil, grown-up with a knife',
    ('sci.states.properties-of-water.L5', 'flow.ch1'): 'four empty plastic bottles of the same kind, piece of string and a ruler, old cloth, freezer, paper and a pencil',
    ('sci.states.solids-liquids-gases.L5', 'flow.e1'): 'round balloons from the same packet, empty, white vinegar, baking soda, sheet of paper rolled into a funnel, coat hanger, sewing thread',
    ('sci.states.solids-liquids-gases.L5', 'flow.e2'): 'kitchen scale that shows single grams, white vinegar, baking soda, tall steel tumbler, empty fizzy-drink bottle of 1.25, small piece of tissue paper',
    ('sci.states.solids-liquids-gases.L5', 'flow.e3'): 'strong smell: two puffs of perfume or deodorant on a cotton ball, small steel dabba with a lid, phone timer, room with a ceiling fan or a table fan',
    ('sci.states.solids-liquids-gases.L5', 'flow.a1'): 'bucket or deep tub, clear tumblers of the same size, towel',
    ('sci.states.solids-liquids-gases.L5', 'flow.a2'): 'clear glass jars or glass tumblers with mouths of the same size, agarbatti and a matchbox, stiff card, katori of water',
    ('sci.states.solids-liquids-gases.L5', 'flow.a3'): 'empty two-litre plastic bottle with its cap, 500 ml bottle or a measuring jug, bucket or tub half full of water, clean flexible tube about 50 cm long, towel',
    ('sci.states.solids-liquids-gases.L5', 'flow.a4'): 'raw rice, moong dal, black peppercorn and a clove, steel plate and a teaspoon',
    ('sci.states.solids-liquids-gases.L5', 'flow.a5'): 'coins of the same kind, 30 cm ruler, clear patch of floor, two long books or rulers',
    ('sci.states.solids-liquids-gases.L5', 'flow.a6'): 'cooking gas cylinder at home, torch, last gas bill or booking message, if your home has piped gas or no gas: a deodorant can',
    ('sci.states.solids-liquids-gases.L5', 'flow.a7'): 'plastic bottles of the same size, water, dry sand, steel spoon and a bowl',
    ('sci.states.solids-liquids-gases.L5', 'flow.p1'): 'pieces of clear stiff plastic or white card, petroleum jelly, marker pen, magnifying glass, sheet of white paper, weather app that shows the Air Quality Index',
    ('sci.states.solids-liquids-gases.L5', 'flow.c1'): 'dry squeezy bottle, half a teaspoon of talcum powder or fine rice flour, steel bowl about 12 cm across, rubber bands, cotton handkerchief, strip of tissue paper about 2 cm wide and 15 cm long',
    ('sci.states.solids-liquids-gases.L5', 'flow.c2'): 'small plastic bottle of 250, two-litre bottle marked every 250 ml, bucket half full of water, flexible tube about 50 cm long, atta dough or modelling clay, 100 ml of vinegar',
    ('sci.story-of-universe.dark-matter-and-energy.L5', 'flow.e2'): 'clear plastic bottle of about half a litre, page of large print or a drawing of a row of dots, table, ruler, paper and a pencil',
    ('sci.story-of-universe.dark-matter-and-energy.L5', 'flow.a1'): 'sheet of squared paper or graph paper, pencil, table of speeds in the steps below',
    ('sci.story-of-universe.dark-matter-and-energy.L5', 'flow.a2'): 'sheet of squared paper, three coloured pencils, ruler',
    ('sci.story-of-universe.dark-matter-and-energy.L5', 'flow.p1'): 'fridge magnet or a small strong magnet, 2 paper clips, about 40 sheets of paper, ticking watch, 30 centimetres of thread, notebook and a pencil',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.e1'): 'squared paper sheets, sharp pencil and a rubber, ruler, three number tables',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.e2'): 'long paper strip, marker pen, clear tape, ruler, paper and a pen',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.a1'): 'small cards or paper slips, pen, three sheets of paper',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.a2'): 'plain paper sheets, pencil and colours, ruler',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.a3'): 'bottle caps or small coins, newspaper sheets, measuring tape or long ruler, paper and a pen',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.p1'): 'kitchen thermometer, two steel tumblers of the same size, clock or phone timer, squared exercise book, thin cotton towel',
    ('sci.story-of-universe.fate-of-universe.L5', 'flow.c1'): 'large paper, pencils and colours, sticky notes',
    ('sci.the-very-small.antimatter.L5', 'flow.e1'): 'dark dried beans or pulses, pale dried beans or pulses, steel bowl or a plate, paper and a pencil',
    ('sci.the-very-small.antimatter.L5', 'flow.a2'): '12 paper slips, pencil, sheet of paper',
    ('sci.the-very-small.antimatter.L5', 'flow.p1'): 'notebook or paper, pencil, small mirror or a steel plate',
    ('sci.the-very-small.antimatter.L5', 'flow.ch1'): 'steel paper clip, magnet, thin thread about 30 centimetres long, drinking straw, small ball of crumpled foil or paper, sticky tape, clock or a phone stopwatch',
    ('sci.the-very-small.atoms.L5', 'flow.e1'): '300 or so beads in three colours, three small bowls or cups, sheet of A4 paper and a pencil, measuring tape, ruler with millimetres, few hairs, calculator or a phone',
    ('sci.the-very-small.atoms.L5', 'flow.a1'): '7 small beads in two colours, thread or thin string, paper strips and a pencil',
    ('sci.the-very-small.atoms.L5', 'flow.a2'): 'paper strips 6 centimetres long, ruler with millimetres, coloured pencils, sharp pencil',
    ('sci.the-very-small.atoms.L5', 'flow.a3'): 'paper and a pencil, calculator',
    ('sci.the-very-small.molecules.L5', 'flow.e1'): 'newspaper, tape, string, felt pen, round stickers or ink dots, ruler with centimetres, ball of clay or play dough',
    ('sci.the-very-small.molecules.L5', 'flow.a1'): 'marble or a small hard ball, 2 stiff pieces of card, books, cup, ruler with centimetres',
    ('sci.the-very-small.molecules.L5', 'flow.a2'): 'thick paper or card, blunt scissors, pencil and a ruler',
    ('sci.the-very-small.molecules.L5', 'flow.a3'): 'coin, button, paper strip marked in centimetres, pencil and paper',
    ('sci.the-very-small.molecules.L5', 'flow.p1'): 'plain cooked rice, plain roti and one cooked potato, glass of water, tissues, clock or a phone, paper and a pencil',
    ('sci.the-very-small.molecules.L5', 'flow.ch1'): 'drinking straws, clay or play dough, light notebook or paperback, ruler',
    ('sci.the-very-small.particle-zoo.L5', 'flow.e1'): 'small paper cards or slips, pencil, sheet of paper',
    ('sci.the-very-small.particle-zoo.L5', 'flow.a1'): '1 kilogram packet of rice, teaspoon, small bowl of rice, kitchen scale',
    ('sci.the-very-small.particle-zoo.L5', 'flow.p1'): 'large sheet of chart paper or four sheets joined together, coloured pencils or sketch pens, pencil and a ruler',
    ('sci.the-very-small.particle-zoo.L5', 'flow.ch1'): '3 shallow trays or plates, about 2 cups of atta or any fine flour, 3 small hidden objects, ruler and paper, 6 other small objects',
    ('sci.the-very-small.quantum.L5', 'flow.e1'): '2 coins of the same kind, paper, 2 pencils, book or a cardboard sheet, clock or a phone timer',
    ('sci.the-very-small.quantum.L5', 'flow.a1'): 'hardback book or stiff cardboard, 4 books of the same thickness, small eraser or a small toy, pencil and paper',
    ('sci.the-very-small.quantum.L5', 'flow.a2'): 'coin, sheet of paper and a pencil, steel plate',
    ('sci.the-very-small.quantum.L5', 'flow.a3'): 'sheet of paper and a pencil, 14 small paper slips cut from a page, steel bowl or a bag, grown-up',
    ('sci.the-very-small.quantum.L5', 'flow.a4'): '4 sheets of paper, pencil',
    ('sci.the-very-small.quantum.L5', 'flow.p1'): 'notebook or 5 sheets of paper, pencil, grown-up',
    ('sci.the-very-small.unfinished-theories.L5', 'flow.e1'): "page of a newspaper with a colour photograph, page from a magazine with a colour photograph, phone with a bright picture on its screen, measuring tape or a 30 centimetre ruler and a long piece of string, one drop of water on a spoon or a clean dropper, magnifying glass or the phone camera's zoom, paper and a pencil",
    ('sci.the-very-small.unfinished-theories.L5', 'flow.a2'): 'bedsheet or a thin blanket, orange or a small ball, marble or a small ball, paper tape or chalk, paper and a pencil',
    ('sci.the-very-small.unfinished-theories.L5', 'flow.p1'): 'roll of paper or 6 sheets of A4 taped end, ruler and a pencil, coloured pencils, scissors and tape',
    ('sci.the-very-small.unfinished-theories.L5', 'flow.ch1'): 'school ruler with millimetre marks, pile of 100 or more sheets of paper, pencil, thin thread or a hair, paper',
    ('sci.waste.compost-and-disposal.L5', 'flow.e1'): 'empty clear plastic drink bottle, rinsed and dried milk packet or oil packet, clear or white plastic takeaway box, other clean plastic things from the dry waste, strong scissors, large clear bowl, clear glass tumbler',
    ('sci.waste.compost-and-disposal.L5', 'flow.e2'): 'piece of kitchen aluminium foil, empty chips or mixture packet, empty biscuit wrapper that is shiny inside, toffee or chocolate wrapper, empty juice, torch, scissors',
    ('sci.waste.compost-and-disposal.L5', 'flow.e3'): 'clean, bucket of 10, ruler or a measuring tape, notebook and a pencil',
    ('sci.waste.compost-and-disposal.L5', 'flow.a1'): 'fresh banana peel or vegetable peel, sheet of newspaper, wooden ice-cream stick or a piece of coconut shell, glass jar, empty plastic bottle and a rinsed milk packet, slips of paper and a pencil',
    ('sci.waste.compost-and-disposal.L5', 'flow.a2'): 'notebook, scrap dealer or kabadiwala',
    ('sci.waste.compost-and-disposal.L5', 'flow.a3'): 'six things used today, notebook and a pencil',
    ('sci.waste.compost-and-disposal.L5', 'flow.a4'): 'square of coloured paper, scissors, large steel plate or tray, small piece of thermocol from old packing, damp paper napkin',
    ('sci.waste.compost-and-disposal.L5', 'flow.a5'): 'large sheet of paper, pencil',
    ('sci.waste.compost-and-disposal.L5', 'flow.a6'): 'two buckets, paper, notebook and a pencil',
    ('sci.waste.compost-and-disposal.L5', 'flow.c1'): 'plastic bottle cut in half by a grown-up, 2 glass tumblers, used tea leaves, newspaper, lump of kneaded atta dough the size of a lemon, drinking straw or a spoon, measuring cup and a watch',
    ('sci.waste.compost-and-disposal.L5', 'flow.c2'): 'one roasted papad broken into 12 pieces, steel box or a glass jar with a lid, newspaper, banana leaf, string or a rubber band, empty chips packet and a clip',
    ('sci.water.rivers.L5', 'flow.e1'): 'baking tray with a rim, about 2 kilograms of fine sand, plastic bottle with a screw cap, measuring cup or a mug, large plastic tub, old newspapers, ruler with centimetres',
    ('sci.water.rivers.L5', 'flow.a2'): 'plastic cups of about 200 millilitres, pin or a needle, clean sand, small piece of thin cloth, measuring cup or a mug, phone or clock with a stopwatch, paper and a pencil',
    ('sci.water.rivers.L5', 'flow.a3'): 'tray, small pieces of paper folded into tents, ruler with centimetres, measuring cup, large tub or a bucket, pencil and paper',
    ('sci.water.rivers.L5', 'flow.a5'): 'plastic bottle with a screw cap, rope or a long strip of old cloth about 6 metres long, mat, clear corridor, phone',
    ('sci.water.rivers.L5', 'flow.ch1'): 'same tray, four small paper tent houses and one small paper farm, tablespoon, small pebbles or a strip of card, tub or a bucket, ruler',
    ('sci.water.saving-water.L5', 'flow.e1'): 'tap set, steel or plastic tumbler of about 250 millilitres, level tablespoon of 15 millilitres, watch or phone timer that shows seconds, notebook and pencil, plant or a bucket',
    ('sci.water.saving-water.L5', 'flow.e2'): 'box or tray with straight sides and a flat bottom, ruler with millimetres, steel tumbler of about 250 millilitres, level tablespoon, small jug of water, tray or towel',
    ('sci.water.saving-water.L5', 'flow.e3'): '6 clear plastic cups or the cut bottoms of bottles, 2 tablespoons of soil, few drops of red or green food colour, old thin cotton cloth, rubber band, tumbler and a spoon, marker and labels',
    ('sci.water.saving-water.L5', 'flow.a1'): 'bucket or a large jug with litre marks, watch or timer, plant or another use, notebook',
    ('sci.water.saving-water.L5', 'flow.a2'): 'measuring tape, notebook and a pencil, newspaper or a weather website, calculator',
    ('sci.water.saving-water.L5', 'flow.a3'): 'plastic tub or a big steel vessel, 5 or 6 small books or blocks in different sizes, jug of water and a tumbler, small toy figure or a pencil as a walker, tray or towel',
    ('sci.water.saving-water.L5', 'flow.a4'): '6 slips of paper, pencil, 10 small objects, plate',
    ('sci.water.saving-water.L5', 'flow.a5'): 'few drops of food colour, dry paper towel or a sheet of newspaper, notebook and a pencil, torch if you have one',
    ('sci.water.saving-water.L5', 'flow.p1'): 'bucket with a lid or a large steel vessel, 1 litre bottle or jug with litre marks, notebook, plant or a mop or a bucket',
    ('sci.water.saving-water.L5', 'flow.ch1'): 'card, 1 litre bottle, piece of old cloth and a rubber band, measuring jug or a tumbler, small bottle with five holes in its cap, torn bits of leaf or paper, tray or a bathroom floor',
    ('sci.water.water-cycle.L5', 'flow.e1'): 'three tall, at least 10 leafy stems from a market bunch of mint, tap water, cooking oil, marker pen or rubber bands, scissors, bright windowsill with no fan and no hot',
    ('sci.water.water-cycle.L5', 'flow.e2'): 'wide steel bowl or pan, warm tap water, 2 tablespoons of salt, steel plate or a pan lid that covers the bowl, 5 or 6 ice cubes, clean spoon',
    ('sci.water.water-cycle.L5', 'flow.a1'): '1 litre bottle or jug of water, measuring jug or cup with millilitres, 3 small bowls, paper and a pencil',
    ('sci.water.water-cycle.L5', 'flow.a2'): 'plastic or steel tray, plastic bag or sheet, measuring cup, second tray or large bowl at the lower end, jug of water and a clock',
    ('sci.water.water-cycle.L5', 'flow.a3'): 'large tray or a washing tub, about 2 kilograms of soil or sand from a plant pot or a building site, mug of water and a spoon, book, small stone or two, paper and a pencil',
    ('sci.water.water-cycle.L5', 'flow.p1'): '1 litre bottle and a mug, notebook and a pencil, clock or a phone stopwatch, bucket',
    ('sci.water.water-cycle.L5', 'flow.ch1'): 'tray tilted on a book, plastic sheet, sponges, measuring cup and a mug, paper and a pencil',
    ('sci.water.water-sources-and-uses.L5', 'flow.e1'): 'small steel bowls or steel dabbas of the same size, 200 ml tumbler, table salt, teaspoon and a tablespoon, small katoris, tea strainer, freezer',
    ('sci.water.water-sources-and-uses.L5', 'flow.e2'): 'large raw potato, knife and a chopping board, ruler marked in millimetres, tumblers of 200 ml, table salt, teaspoon',
    ('sci.water.water-sources-and-uses.L5', 'flow.e3'): 'clear straight-sided tumblers of the same size, tea strainer wide enough, ice cubes from one tray, measuring cup or a tumbler, two rubber bands or a marker pen, ruler marked in millimetres, clock',
    ('sci.water.water-sources-and-uses.L5', 'flow.a1'): 'clean 1-litre bottle, teaspoon, small steel katori, drinking straw, dark plate, 4 paper labels and a pencil',
    ('sci.water.water-sources-and-uses.L5', 'flow.a2'): 'clean plastic cup or a small plastic bottle with the top cut off, water, strip of tape or a marker pen, ruler marked in millimetres, freezer, glass of water and one ice cube, notebook and a pencil',
    ('sci.water.water-sources-and-uses.L5', 'flow.a3'): 'clear tall jar or tumbler, table salt, tablespoon and a teaspoon, food colour or ink, drinking straws, white plate, measuring cup or a tumbler',
    ('sci.water.water-sources-and-uses.L5', 'flow.a5'): 'table salt, tumbler of 200 ml, small katoris, teaspoon, tumbler of plain water, notebook and a pencil',
    ('sci.water.water-sources-and-uses.L5', 'flow.p1'): 'notebook and a pencil, measuring tape, calculator, yearly rain of your town',
    ('sci.water.water-sources-and-uses.L5', 'flow.c1'): 'salt, 200 ml tumbler, 2 small steel bowls, tea strainer, freezer, small katoris and teaspoons, plain drinking water',
    ('sci.water.water-sources-and-uses.L5', 'flow.c2'): 'paper and a pencil, calculator, coloured pencils',
    ('sci.weather.climate-science.L5', 'flow.e1'): 'strip of paper about 35 centimetres long, 6 white counters: paper circles, second strip of paper, marker: a coloured paper clip, pencil and a sheet of paper',
    ('sci.weather.climate-science.L5', 'flow.e2'): '2 identical steel tumblers, hot tap water, warm water, digital kitchen thermometer with a plastic probe, clock or phone timer, measuring cup, cloth',
    ('sci.weather.climate-science.L5', 'flow.a1'): '2 steel plates or trays of the same kind, 1 sheet of black paper and 1 sheet of white paper, 2 ice cubes of the same size, sunny window sill or balcony, clock or phone timer, paper and a pencil',
    ('sci.weather.climate-science.L5', 'flow.a3'): 'coin, paper and a pencil, bowl or a plate',
    ('sci.weather.climate-science.L5', 'flow.a4'): 'four players, paper and a pencil',
    ('sci.weather.climate-science.L5', 'flow.p1'): 'digital kitchen thermometer with a plastic probe, shaded spot outside, notebook and a pencil, ruler and graph paper',
    ('sci.weather.climate-science.L5', 'flow.ch1'): '2 shoeboxes or cartons of the same size, white paper, small piece of cloth and a little water, digital kitchen thermometer with a plastic probe, scissors and a pencil, tape, sunny sill or balcony',
    ('sci.weather.forecasting.L5', 'flow.p1'): 'notebook, window',
    ('sci.weather.forecasting.L5', 'flow.ch1'): 'straight-sided clear plastic bottle about 8 centimetres wide, small funnel, narrow clear jar or tube about 2 centimetres wide, ruler, measuring jug marked in millilitres',
    ('sci.weather.monsoon-and-oceans.L5', 'flow.e1'): 'long shallow plastic or steel tray or box, cool tap water, drinking straw, 10 small bits of paper, ruler that reads in millimetres',
    ('sci.weather.monsoon-and-oceans.L5', 'flow.a1'): 'long tray from the Trade Wind Tray, phone or clock with seconds',
    ('sci.weather.monsoon-and-oceans.L5', 'flow.p1'): 'notebook ruled into columns, friend or relative in a town or city at least 300 kilometres away',
    ('sci.weather.monsoon-and-oceans.L5', 'flow.ch1'): 'long tray, kitchen sponge, card, few plastic lids or a thin plastic sheet',
    ('sci.weather.wind-and-air.L5', 'flow.e1'): 'clear plastic box or container, room-temperature tap water, 6, blue colour: food colour, red colour: food colour, two teaspoons or droppers, sheet of white paper',
    ('sci.weather.wind-and-air.L5', 'flow.e2'): 'empty 1 litre plastic bottle, balloon that is not blown up, two large bowls, warm tap water, ice water: cold tap water with ice cubes, piece of string and a ruler',
    ('sci.weather.wind-and-air.L5', 'flow.a1'): 'drinking straw, sharp-ended pencil with a rubber at the end, piece of stiff card or an old cereal box, sticky tape and scissors, small plastic bottle or lump of clay, compass',
    ('sci.weather.wind-and-air.L5', 'flow.a2'): 'measuring tape or a long ruler or a piece of string marked every 10 centimetres, paper and a pencil',
    ('sci.weather.wind-and-air.L5', 'flow.a4'): 'two small steel cups or katoris of the same size, dry sand or dry soil, cold tap water, large bowl of warm tap water, thermometer, clock',
    ('sci.weather.wind-and-air.L5', 'flow.p1'): 'wind vane from the activity, compass or phone compass, notebook and a pencil',
    ('sci.weather.wind-and-air.L5', 'flow.ch1'): 'cardboard box, scissors, tissue paper, sticky tape, piece of card, paper and a pencil',
    ('sci.what-is-life.cells-divide.L5', 'flow.e1'): 'fresh bunch of pudina, small scissors, glass tumbler, steel katoris or saucers, paper slips and a pencil, ruler, magnifying glass',
    ('sci.what-is-life.cells-divide.L5', 'flow.a2'): 'rajma, steel katoris, 14 slips of paper, two sketch pens',
    ('sci.what-is-life.cells-divide.L5', 'flow.a3'): 'paper strips: 4 long and 4 short, red and blue sketch pens, paper clips, piece of string about 1 metre long, scissors and sticky tape',
    ('sci.what-is-life.cells-divide.L5', 'flow.a4'): 'paper and a pencil, magnifying glass',
    ('sci.what-is-life.cells-divide.L5', 'flow.p1'): "onion, carrot with the top still on, potato with small 'eyes' on the skin, garlic cloves, saucers or shallow katoris, knife, magnifying glass",
    ('sci.what-is-life.cells-divide.L5', 'flow.c1'): '16 paper slips numbered 1, scarf, two cloth bags or two katoris, paper clips, table',
    ('sci.what-is-life.cells.L5', 'flow.e1'): 'liquid food colour, teaspoon and a small katori, coconut oil or lip balm, toothbrush and toothpaste, mirror and a torch or a phone light, tumbler of water, old towel',
    ('sci.what-is-life.cells.L5', 'flow.e2'): 'dry kabuli chana or rajma, small steel tumbler, tablespoon, steel plate, teaspoon and about a tumbler of uncooked rice, notebook and pencil',
    ('sci.what-is-life.cells.L5', 'flow.a1'): 'mug of cold water, mug of warm water, towel, notebook and pencil',
    ('sci.what-is-life.cells.L5', 'flow.a2'): 'phone calculator, notebook',
    ('sci.what-is-life.cells.L5', 'flow.a4'): 'sheet of paper folded into six boxes, pencil and colour pencils',
    ('sci.what-is-life.cells.L5', 'flow.p1'): 'nail polish in a dark colour, ruler marked in millimetres, strip of white paper and a sharp pencil, notebook',
    ('sci.what-is-life.cells.L5', 'flow.c1'): 'maths notebook with squared paper, red pencil and an ordinary pencil, eraser',
}

def parts(text):
    """The kit list: (key, drawer, how many) for each thing that can be drawn, one per kind."""
    seen, found = set(), []
    for item in re.split(r',|;| and |:', text.lower()):
        item = item.strip()
        n = 1
        m = re.match(r'(\d+|one|two|three|four|five|six)\b', item)
        if m: n = int(m.group(1)) if m.group(1).isdigit() else N[m.group(1)]
        for alt in item.split(' or '):
            hit = next(((k, d) for rx, k, d in KINDS if re.search(rx, alt)), None)
            if hit:
                if hit[0] not in seen: seen.add(hit[0]); found.append((hit[0], hit[1], min(n, 3)))
                break
    return found

def kit(items):
    n = len(items)
    cols = 1 if n == 1 else 2 if n <= 2 else 3 if n <= 6 else 4
    rows = math.ceil(n / cols)
    cw, ch = 740 / cols, 540 / rows
    s = min(cw, ch) / 175
    s = min(s, 1.9)
    b = '<rect x="30" y="30" width="740" height="540" rx="26" fill="#f3dca8" stroke="#1f2440" stroke-width="4"/>'
    for i, (_, draw, cnt) in enumerate(items):
        r, c = divmod(i, cols)
        inrow = cols if r < rows - 1 else n - r * cols
        x = 400 + (c - (inrow - 1) / 2) * cw
        y = 300 + (r - (rows - 1) / 2) * ch
        for k in range(cnt):
            dx, dy = (k - (cnt - 1) / 2) * 22 * s, (k - (cnt - 1) / 2) * 26 * s
            b += g(draw(), round(x + dx), round(y + dy), round(s * (0.8 if cnt > 1 else 1), 2))
    return wrap(b)

if __name__ == '__main__':
    folder = sys.argv[1]
    os.makedirs(folder, exist_ok=True)
    for (uid, slot), desc in KITS.items():
        items = parts(desc)
        if len(items) >= 2:
            open(os.path.join(folder, f'{uid}__{slot}.svg'), 'w').write(kit(items[:12]))
