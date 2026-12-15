"""Code-drawn kit pictures (flow.<id> slots): one flat-lay of the things an activity needs.
python3 app/build/drawings_py/l45_h162.py <out dir> [briefs file]   writes <unit id>__<slot key>.svg; render with
render_svg.js, then add with add_drawing.py. Objects are found by name in each brief's list of things."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g

STEEL, GLASS, WATER, PAPER, WOOD, RED, BLUE, GREEN, YEL, ORG, GREY = (
    '#c9ced8', '#e4f4fb', '#7cc6ee', '#ffffff', '#c8934f', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#8f8f98')


def rect(x, y, w, h, f, r=6, extra=''):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'


def path(d, f='none', extra=''):
    return f'<path class="o" d="{d}" fill="{f}" {extra}/>'


def thin(x1, y1, x2, y2, w=2.5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#1f2440" stroke-width="{w}" stroke-linecap="round"/>'


def cup(f=GLASS, water=True, w=56, h=70):
    b = path(f'M{-w/2},{-h/2} L{w/2},{-h/2} L{w/2-8},{h/2} L{-w/2+8},{h/2} Z', f)
    if water: b += path(f'M{-w/2+3},{-h/6} L{w/2-3},{-h/6} L{w/2-9},{h/2-3} L{-w/2+9},{h/2-3} Z', WATER, 'style="stroke-width:0"')
    return b


def steel_cup(): return cup(STEEL, False) + thin(-22, -26, 22, -26, 3)
def glass(): return cup(GLASS, True)
def jar(): return rect(-28, -40, 56, 80, GLASS, 8) + rect(-30, -48, 60, 12, GREY, 4) + path('M-25,-5 H25 V35 Q25,38 22,38 H-22 Q-25,38 -25,35Z', WATER, 'style="stroke-width:0"')
def bowl(f=STEEL): return path('M-46,-8 H46 Q40,40 0,40 Q-40,40 -46,-8Z', f) + el(0, -8, 46, 10, '#eef0f4')
def pot(): return path('M-38,-30 H38 V30 Q38,40 28,40 H-28 Q-38,40 -38,30Z', STEEL) + thin(-52, -18, -38, -18, 5) + thin(38, -18, 52, -18, 5) + thin(-30, -18, 30, -18, 3)
def plate(): return el(0, 10, 48, 22, STEEL) + el(0, 8, 32, 12, '#eef0f4')
def tray(): return path('M-48,-24 H48 L40,26 H-40Z', STEEL) + path('M-40,-18 H40 L34,20 H-34Z', '#eef0f4', 'style="stroke-width:2"')
def pan(): return el(0, 4, 36, 26, '#4a4f60') + el(0, -2, 28, 18, '#6b7080', 0, 'style="stroke-width:2"') + rect(34, -4, 28, 10, '#4a4f60', 4)
def bottle(): return rect(-20, -20, 40, 66, GLASS, 10) + rect(-10, -38, 20, 18, GLASS, 3) + rect(-12, -46, 24, 10, BLUE, 3) + path('M-17,10 H17 V40 Q17,43 14,43 H-14 Q-17,43 -17,40Z', WATER, 'style="stroke-width:0"')
def bucket(): return path('M-36,-30 H36 L28,40 H-28Z', BLUE) + path('M-36,-30 Q0,-70 36,-30', 'none')
def jug(): return path('M-26,-36 H22 L26,38 H-30Z', GLASS) + path('M22,-24 Q50,-24 46,0 Q42,14 26,14', 'none') + path('M-26,-6 H26 L26,38 H-30Z', WATER, 'style="stroke-width:0"')
def spoon(): return g(el(0, -28, 14, 20, STEEL) + rect(-4, -10, 8, 58, STEEL, 4), 0, 0, 1, 35)
def ruler():
    b = rect(-52, -12, 104, 26, '#f6d77a', 3)
    return b + ''.join(thin(-44 + k * 8, -12, -44 + k * 8, -4 if k % 2 else 2, 2) for k in range(12))
def tape_roll(): return circ(0, 0, 32, '#f3e3a4') + circ(0, 0, 16, '#fff6e0') + poly([(24, 24), (50, 30), (44, 40), (22, 34)], '#f3e3a4')
def string(): return circ(0, 0, 34, '#e8743b') + ''.join(f'<path d="M-30,{k * 11 - 6} Q0,{k * 11 + 14} 30,{k * 11 - 6}" fill="none" stroke="#1f2440" stroke-width="2"/>' for k in (-1, 0, 1)) + thin(30, 20, 52, 40, 3)
def scissors(): return circ(-16, 24, 12, 'none') + circ(16, 24, 12, 'none') + thin(-12, 14, 24, -44, 5) + thin(12, 14, -24, -44, 5)
def paper(): return g(rect(-34, -44, 68, 88, PAPER, 3) + ''.join(thin(-24, -26 + k * 14, 24, -26 + k * 14, 2) for k in range(5)), 0, 0, 1, -6)
def newspaper(): return g(rect(-36, -44, 72, 88, '#ece6d6', 3) + rect(-26, -36, 52, 12, '#b8b2a0', 1) + ''.join(thin(-26, -12 + k * 12, 26, -12 + k * 12, 2) for k in range(5)), 0, 0, 1, 5)
def graph_paper(): return rect(-40, -40, 80, 80, PAPER, 3) + ''.join(thin(-40 + k * 16, -40, -40 + k * 16, 40, 1.2) + thin(-40, -40 + k * 16, 40, -40 + k * 16, 1.2) for k in range(1, 5))
def notebook(): return rect(-34, -44, 68, 88, '#4aa3df', 5) + rect(-20, -30, 44, 30, PAPER, 2) + ''.join(circ(-34, -34 + k * 17, 3, '#1f2440') for k in range(5))
def card(): return g(rect(-40, -26, 80, 52, '#f4c06a', 3), 0, 0, 1, -8)
def strip(): return g(rect(-46, -8, 92, 16, PAPER, 2), 0, 0, 1, -12)
def envelope(): return rect(-42, -28, 84, 56, PAPER, 3) + line([(-42, -28), (0, 4), (42, -28)], 3)
def pencil(): return g(rect(-50, -7, 82, 14, YEL, 2) + poly([(32, -7), (52, 0), (32, 7)], '#f1d3a4') + rect(-58, -7, 10, 14, '#f4a6b8', 3), 0, 0, 1, -35)
def pens(): return ''.join(g(rect(-40, -6, 76, 12, c, 4) + rect(36, -4, 10, 8, '#1f2440', 2), 0, k * 20 - 20, 1, -12) for k, c in enumerate((RED, GREEN, BLUE)))
def crayons(): return ''.join(g(rect(-42, -5, 76, 10, c, 2) + poly([(34, -5), (48, 0), (34, 5)], c), 0, k * 14 - 21, 1, -12) for k, c in enumerate((RED, YEL, GREEN, BLUE)))
def phone(): return rect(-24, -44, 48, 88, '#2a2f45', 8) + rect(-19, -34, 38, 62, '#bfe3f5', 3) + circ(0, -4, 12, PAPER) + thin(0, -4, 0, -12, 2) + thin(0, -4, 6, 0, 2)
def clock(): return circ(0, 0, 40, PAPER) + thin(0, 0, 0, -26, 3) + thin(0, 0, 16, 8, 3) + ''.join(dot(34 * math.sin(k * math.pi / 6), -34 * math.cos(k * math.pi / 6), 2) for k in range(12))
def torch(): return g(rect(-46, -12, 70, 24, RED, 6) + path('M24,-18 L48,-26 V26 L24,18Z', GREY) + rect(-60, -8, 14, 16, '#4a4f60', 4), 0, 0, .8, -20) + ''.join(thin(28 + 6 * k, -38 + 20 * k, 44 + 10 * k, -46 + 28 * k, 3).replace('#1f2440', '#f2a516') for k in range(0))
def mirror(): return rect(-36, -44, 72, 88, '#b57d3f', 8) + rect(-28, -36, 56, 72, '#d8f0fa', 4) + thin(-18, -10, 4, -30, 4).replace('#1f2440', '#fff')
def magnet(): return g(rect(-46, -14, 46, 28, RED, 4) + rect(0, -14, 46, 28, BLUE, 4) + text(-23, 8, 'N', 's') + text(23, 8, 'S', 's'), 0, 0, 1, -15)
def compass(): return circ(0, 0, 38, '#4a4f60') + circ(0, 0, 31, PAPER) + poly([(0, -26), (7, 0), (-7, 0)], RED) + poly([(0, 26), (7, 0), (-7, 0)], '#bfc3cf') + dot(0, 0, 3)
def clip(): return '<path class="o n" d="M-12,-30 V22 A10,10 0 0 0 8,22 V-24 A16,16 0 0 0 -24,-24 V28 A18,18 0 0 0 12,28 V-10" style="stroke-width:3.5"/>'
def nail(): return g(poly([(-46, 0), (-36, -5), (30, -5), (30, 5), (-36, 5)], STEEL) + rect(30, -11, 8, 22, GREY, 2), 0, 0, 1, -30)
def coin(): return circ(0, 0, 28, '#e5b73b') + circ(0, 0, 20, '#f2cf6a', ) + thin(-8, 0, 8, 0, 3)
def ball(): return circ(0, 0, 36, RED) + el(-12, -14, 9, 6, '#fff', -35, 'style="stroke-width:0"')
def marble(): return circ(0, 0, 22, '#9fd6ef') + path('M-12,-4 Q0,-16 12,-4 Q0,10 -12,-4Z', '#6b4fbb', 'style="stroke-width:2"') + el(-9, -12, 5, 3, '#fff', -35, 'style="stroke-width:0"')
def orange(): return circ(0, 0, 38, ORG) + path('M0,-38 Q10,-52 22,-44 Q10,-36 0,-38', GREEN)
def apple(): return path('M0,-26 C-14,-40 -44,-24 -38,6 C-34,34 -12,42 0,34 C12,42 34,34 38,6 C44,-24 14,-40 0,-26Z', RED) + thin(0, -26, 4, -42, 4)
def lemon(): return el(0, 0, 40, 28, '#f6e24c', -15) + circ(40, -10, 4, '#f6e24c')
def potato(): return el(0, 0, 40, 28, '#b98f5e', -15) + dot(-10, -4, 3, '#7a5a35') + dot(12, 8, 3, '#7a5a35')
def cucumber(): return el(0, 0, 52, 20, '#5fae4a', -20) + ''.join(dot(-20 + 14 * k, -6 + 6 * k * .5, 2.5, '#3f7d35') for k in range(4))
def okra(): return ''.join(g(path('M-40,0 Q-10,-14 40,-4 Q10,16 -40,0Z', '#6fbf4a') + circ(-42, 0, 5, '#3f7d35'), 0, k * 22 - 22, 1, -12) for k in range(2))
def banana(): return path('M-44,-6 Q0,40 44,-24 Q40,-6 6,14 Q-26,26 -44,-6Z', '#f6dc4a')
def tomato(): return circ(0, 4, 34, RED) + path('M-12,-26 L0,-34 L12,-26 L4,-24 L0,-20Z', GREEN)
def heap(f): return path('M-48,30 Q-30,-30 0,-34 Q30,-30 48,30Z', f) + ''.join(dot(x, y, 2.5, '#8a7a5a') for x, y in ((-18, 12), (8, 0), (20, 18), (-4, 22), (-30, 24)))
def seeds(): return ''.join(el(x, y, 9, 6.5, '#7ab648', a) for x, y, a in ((-22, 14, 20), (0, 8, -10), (22, 16, 30), (-8, 26, 5), (12, 28, -20), (-32, 28, 40), (30, 30, 0)))
def lump(f): return el(0, 4, 38, 26, f, -8) + dot(-12, -4, 2.5, '#00000033')
def cloth(): return rect(-38, -34, 76, 68, '#9ec8e8', 3) + ''.join(thin(-38, -20 + k * 14, 38, -20 + k * 14, 2) for k in range(4)) + rect(-38, 18, 76, 16, '#7fb2da', 3)
def towel(): return rect(-40, -30, 80, 60, '#f4a6b8', 6) + rect(-40, -8, 80, 10, PAPER, 0)
def magnifier(): return circ(-10, -10, 28, GLASS) + g(rect(-4, 4, 12, 44, WOOD, 5), 0, 0, 1, -45).replace('translate(0 0)', 'translate(14 16)')
def foil(): return poly([(-40, -30), (36, -36), (44, 28), (-30, 36)], '#e0e4ec') + line([(-20, -20), (0, 4), (26, -10)], 2) + line([(-6, 20), (20, 8)], 2)
def books(): return rect(-44, 8, 88, 22, BLUE, 3) + rect(-38, -14, 78, 22, RED, 3) + rect(-42, -36, 84, 22, GREEN, 3)
def box(): return rect(-44, -22, 88, 56, '#d4a870', 4) + rect(-48, -34, 96, 16, '#c0935b', 3)
def board(): return rect(-48, -30, 96, 60, '#d4a870', 4)
def cell_aa(): return rect(-14, -34, 28, 70, '#d9a43a', 5) + rect(-7, -44, 14, 10, GREY, 2) + text(0, 12, '+', 's')
def wire(): return ''.join(el(-36 + 18 * k, 0, 9, 24, 'none', 0, 'style="stroke:#d9742b;stroke-width:5"') for k in range(5)) + thin(-48, 24, -36, 22, 4)
def motor(): return rect(-32, -22, 64, 44, GREY, 8) + rect(32, -5, 24, 10, STEEL, 2) + circ(-32, 0, 5, '#1f2440')
def led(): return path('M-14,26 V-6 A14,14 0 0 1 14,-6 V26Z', '#f08a80') + thin(-6, 26, -6, 46, 3) + thin(6, 26, 6, 40, 3)
def fan(): return circ(0, -8, 34, '#dfe6f0') + ''.join(el(0, -8, 8, 28, BLUE, k * 90, f'transform-origin="0 -8"') for k in (0,)) + rect(-6, 20, 12, 28, GREY, 2) + rect(-24, 44, 48, 8, GREY, 3)
def ice():
    return rect(-40, -14, 38, 38, '#d9f1fb', 6) + rect(-4, -26, 38, 38, '#cfeefc', 6) + rect(-18, 6, 34, 34, '#e4f7fd', 6)
def balloon(): return el(0, -10, 28, 36, RED) + thin(0, 26, 4, 46, 2.5)
def sandpaper(): return rect(-40, -30, 80, 60, '#c9a57a', 2) + ''.join(dot(-30 + (k * 17) % 60, -20 + (k * 11) % 40, 1.6, '#7a5a35') for k in range(20))
def glow(): return g(rect(-46, -9, 92, 18, '#9dff6a', 9), 0, 0, 1, -20)
def leafd(): return el(0, 0, 44, 22, GREEN, -25) + thin(-30, 14, 30, -14, 2.5)
def disc(): return circ(0, 0, 40, '#dfe4ef') + circ(0, 0, 10, '#fff6e0') + path('M-30,-14 A34,34 0 0 1 14,-30', 'none', 'style="stroke:#c36bd8;stroke-width:5"')
def sunglasses(): return el(-22, 0, 20, 15, '#3a3f58') + el(22, 0, 20, 15, '#3a3f58') + thin(-2, -4, 2, -4, 4) + thin(-42, -2, -52, -10, 4) + thin(42, -2, 52, -10, 4)
def candle(): return rect(-12, -10, 24, 56, '#fff1c9', 3) + path('M0,-34 Q12,-18 0,-10 Q-12,-18 0,-34Z', ORG)
def tissue(): return rect(-34, -34, 68, 68, '#fde7ef', 6) + rect(-24, -24, 48, 48, '#ffd3e0', 4)
def funnel(): return path('M-34,-30 H34 L8,10 V40 H-8 V10Z', '#e8743b')
def strainer(): return circ(0, -6, 32, GLASS) + ''.join(thin(-26 + k * 13, -6 - 22, -26 + k * 13, -6 + 22, 1.5) for k in range(5)) + rect(-5, 24, 10, 28, STEEL, 3)
def thermometer(): return rect(-8, -46, 16, 74, PAPER, 8) + circ(0, 34, 13, RED) + rect(-3, -14, 6, 46, RED, 1)
def calculator(): return rect(-30, -44, 60, 88, '#4a4f60', 6) + rect(-22, -36, 44, 16, '#cfe8d0', 2) + ''.join(dot(-14 + 14 * (k % 3), -8 + 16 * (k // 3), 4, '#e8ecf2') for k in range(9))
def car(): return rect(-44, -14, 88, 30, ORG, 8) + rect(-24, -32, 46, 20, ORG, 6) + circ(-24, 20, 11, '#2a2f45') + circ(26, 20, 11, '#2a2f45')
def window(): return rect(-44, -48, 88, 96, '#bfe3f5', 4) + thin(0, -48, 0, 48, 4) + thin(-44, 0, 44, 0, 4) + circ(-20, -22, 8, '#ffd84a')
def tv(): return rect(-48, -34, 96, 62, '#2a2f45', 6) + rect(-40, -28, 80, 50, '#bfe3f5', 3) + rect(-18, 28, 36, 8, GREY, 2)
def laptop(): return rect(-38, -34, 76, 50, '#2a2f45', 4) + rect(-32, -28, 64, 38, '#bfe3f5', 2) + rect(-48, 16, 96, 12, GREY, 3)
def zipbag(): return rect(-38, -34, 76, 68, '#eef8fc', 6) + thin(-38, -24, 38, -24, 3)
def beads(): return ''.join(circ(-36 + 12 * k, 20 - 10 * math.sin(k * .5), 7, c) for k, c in enumerate((RED, BLUE, YEL, GREEN, ORG, RED, BLUE, YEL)))
def dropper(): return rect(-5, -4, 10, 54, GLASS, 3) + path('M-9,-4 V-30 Q0,-44 9,-30 V-4Z', RED)
def protractor(): return path('M-46,24 A46,46 0 0 1 46,24Z', GLASS) + ''.join(thin(46 * math.cos(math.pi * k / 6), 24 - 46 * math.sin(math.pi * k / 6), 38 * math.cos(math.pi * k / 6), 24 - 38 * math.sin(math.pi * k / 6), 2) for k in range(1, 6))
def oilbottle(): return rect(-16, -14, 32, 58, '#f6d34a', 8) + rect(-8, -34, 16, 22, '#f6d34a', 3)
def foodcolour(): return rect(-14, -8, 28, 44, GLASS, 6) + rect(-8, -26, 16, 18, RED, 3) + rect(-12, 6, 24, 24, RED, 2, 'style="stroke-width:0"')
def soap(): return rect(-34, -18, 68, 36, '#f7c7da', 12)
def sticky(): return rect(-30, -30, 60, 60, '#ffe66b', 2) + thin(-20, -10, 20, -10, 2) + thin(-20, 4, 12, 4, 2)
def cards(): return ''.join(g(rect(-28, -38, 56, 76, c, 4), 0, 0, 1, a) for c, a in (('#f4a6b8', -18), ('#9ec8e8', 0), ('#f6e07a', 18)))
def clay(): return lump('#d95a8a')
def dough(): return lump('#f1deb4')
def basket(): return path('M-44,-14 H44 L34,38 H-34Z', '#c8934f') + path('M-44,-14 Q0,-60 44,-14', 'none') + ''.join(thin(-30 + k * 15, -10, -26 + k * 12, 34, 1.5) for k in range(5))
def pipe(): return rect(-46, -14, 92, 28, '#b87f4a', 6) + el(46, 0, 5, 14, '#6b4a3a')
def tub(): return path('M-46,-22 H46 L38,34 H-38Z', '#9ec8e8') + rect(-50, -30, 100, 10, '#7fb2da', 3)
def hanger(): return path('M0,-34 V-20 L-44,20 H44 L0,-20', 'none')


# (pattern, drawer, label if unclear, tiny: many copies drawn small). Longest wording first; matches are masked.
OBJECTS = [
    (r'paper clips?|stapler pins?|staples', clip, 'paper clip'),
    (r'paper tape|masking tape|sticky tape|clear tape|transparent tape|packing tape|reflective tape|tape', tape_roll, 'tape'),
    (r'sticky notes?', sticky, ''),
    (r'phone torch|small led torch|led key-ring torch(?:es)?|torch(?:es)?|flashlight|uv torch', torch, 'torch'),
    (r'phone|stopwatch|smartphone', phone, ''),
    (r'(?:kitchen )?clock|timer|watch|metronome', clock, ''),
    (r'magnifying glass|magnifier', magnifier, 'magnifier'),
    (r'glass marbles?|marbles?', marble, 'marble'),
    (r'polarising (?:lens|sunglasses)|sunglasses', sunglasses, ''),
    (r'compass(?:es)?', compass, 'compass'),
    (r'bar magnet|strong magnet|fridge magnet|magnets?|ceramic', magnet, 'magnet'),
    (r'iron nails?|steel nails?|nails?|bolts?|steel pins?|pins?|sewing needles?|needles?', nail, ''),
    (r'coins?|one-rupee', coin, ''),
    (r'mirrors?', mirror, 'mirror'),
    (r'kitchen foil|aluminium foil|foil', foil, 'foil'),
    (r'steel (?:tumbler|glass)s?', steel_cup, ''),
    (r'tumblers?|glasses|glass of water|cups?|beakers?', glass, ''),
    (r'jars?', jar, ''),
    (r'katoris?|bowls?|saucers?', bowl, ''),
    (r'pots?|steel vessels?|vessels?', pot, ''),
    (r'pans?|tawa', pan, ''),
    (r'trays?|thali|baking dish', tray, ''),
    (r'plates?|lids?', plate, ''),
    (r'bottles?', bottle, ''),
    (r'buckets?', bucket, ''),
    (r'jugs?|measuring cup', jug, ''),
    (r'tea strainer|colander|sieve|strainer', strainer, 'strainer'),
    (r'funnel', funnel, 'funnel'),
    (r'spoons?|teaspoon|tablespoon', spoon, ''),
    (r'food colour|ink', foodcolour, 'food colour'),
    (r'oil', oilbottle, 'oil'),
    (r'droppers?|syringe', dropper, 'dropper'),
    (r'soap', soap, 'soap'),
    (r'rulers?|measuring tape|tape measure|tailor.s tape|metre stick', ruler, ''),
    (r'protractor', protractor, ''),
    (r'scissors', scissors, ''),
    (r'thread|string|wool|rope|rubber bands?', string, 'string'),
    (r'graph paper|squared paper|dot plots', graph_paper, ''),
    (r'notebooks?', notebook, ''),
    (r'newspapers?|magazine', newspaper, 'newspaper'),
    (r'envelopes?', envelope, ''),
    (r'cards?|chits?|cut-outs?', cards, ''),
    (r'paper strips?|paper slips?|strips?|slips?', strip, ''),
    (r'coloured pencils|crayons', crayons, ''),
    (r'felt pens?|pens?|markers?', pens, ''),
    (r'pencils?', pencil, ''),
    (r'tissues?|napkins?|coffee filters?|filter paper', tissue, ''),
    (r'sheets? of paper|paper|chart|printer paper|pages?', paper, ''),
    (r'cardboard|stiff card|boards?', board, 'card'),
    (r'books?', books, ''),
    (r'shoebox|boxes|box|lunch box|carton', box, ''),
    (r'cloths?|muslin|scarf|bedsheet', cloth, 'cloth'),
    (r'towels?', towel, ''),
    (r'sandpaper', sandpaper, 'sandpaper'),
    (r'cell|batter(?:y|ies)', cell_aa, ''),
    (r'wires?', wire, 'wire'),
    (r'motors?', motor, ''),
    (r'led', led, ''),
    (r'fan', fan, ''),
    (r'ice cubes?|ice', ice, ''),
    (r'balloons?', balloon, ''),
    (r'glow sticks?|glow-in-the-dark', glow, ''),
    (r'leaf|leaves', leafd, ''),
    (r'cd|dvd|disc', disc, 'old CD'),
    (r'candle', candle, ''),
    (r'thermometer', thermometer, ''),
    (r'calculator', calculator, ''),
    (r'toy cars?|cars', car, ''),
    (r'window|windowsill|sill', window, ''),
    (r'tv|television', tv, ''),
    (r'laptop|tablet', laptop, ''),
    (r'zip.?bag|plastic bag', zipbag, ''),
    (r'beads?', beads, ''),
    (r'balls?', ball, ''),
    (r'oranges?', orange, ''),
    (r'apples?', apple, ''),
    (r'lemons?', lemon, 'lemon'),
    (r'potato(?:es)?', potato, ''),
    (r'cucumbers?', cucumber, ''),
    (r'okra pods?', okra, ''),
    (r'bananas?', banana, ''),
    (r'tomato|mango', tomato, ''),
    (r'moong|seeds?|beans?|chickpeas|mustard', seeds, 'seeds'),
    (r'rice|rava', lambda: heap('#f6f1e2'), 'rice'),
    (r'dal|chana|toor', lambda: heap('#e5b73b'), 'dal'),
    (r'atta|flour|maida|fenugreek|ragi|wheat|grain', lambda: heap('#e8d2a2'), 'flour'),
    (r'salt|sugar|powder|kolam', lambda: heap('#ffffff'), ''),
    (r'soil|sand|iron filings', lambda: heap('#8a6a4a'), 'soil'),
    (r'porridge|batter|curd|milk', lambda: bowl('#f6f1e2'), ''),
    (r'clay|plasticine|modelling clay', clay, ''),
    (r'dough', dough, ''),
    (r'cotton wool', lambda: lump('#ffffff'), 'cotton wool'),
    (r'water|tap water', lambda: glass(), ''),
    (r'tubes?', pipe, ''),
    (r'tubs?|basins?', tub, ''),
    (r'baskets?', basket, ''),
    (r'hanger', hanger, ''),
]
NUMS = {'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'twelve': 12}


def count_before(txt, start):
    m = re.search(r'(\d+|two|three|four|five|six|seven|eight|nine|ten|twelve)\s+(?:[\w-]+\s+){0,2}$', txt[max(0, start - 36):start])
    if not m or re.search(r'\b(?:cm|centimetres?|metres?|millimetres?|millilitres?|ml|grams?|litres?|kilograms?|volt|turns|tablespoons?|teaspoons?|minutes|days|seconds)\b', m.group(0)): return 1
    return int(m.group(1)) if m.group(1).isdigit() else NUMS[m.group(1)]


def things(txt):
    """[(drawer, label, count)] in the order the brief names them."""
    low, found, masked = txt.lower(), [], txt.lower()
    for pat, fn, label in OBJECTS:
        for m in re.finditer(r'(?<![\w-])(?:' + pat + r')(?![\w])', masked):
            found.append((m.start(), fn, label, count_before(low, m.start())))
            masked = masked[:m.start()] + ' ' * (m.end() - m.start()) + masked[m.end():]
    found.sort(key=lambda t: t[0])
    seen, out = {}, []
    for _, fn, label, n in found:
        key = fn.__name__ if fn.__name__ != '<lambda>' else label
        if key in seen: out[seen[key]][2] = max(out[seen[key]][2], n); continue
        seen[key] = len(out); out.append([fn, label, n])
    return out


def many(fn, n):
    """Draw n small copies of one object in a tight grid (at most 9 shown; the count is written when n is bigger)."""
    shown, cols = min(n, 9), math.ceil(math.sqrt(min(n, 9)))
    rows = math.ceil(shown / cols)
    s = .95 / cols
    return ''.join(g(fn(), (k % cols - (cols - 1) / 2) * 100 * s, (k // cols - (rows - 1) / 2) * 100 * s, s) for k in range(shown))


def kit(txt):
    objs = things(txt)[:12]
    if len(objs) < 2: return None
    n = len(objs)
    cols = 2 if n <= 2 else 3 if n <= 6 else 4 if n > 9 else 3
    cols = n if n <= 3 else cols
    rows = math.ceil(n / cols)
    cw, ch = 700 / cols, 480 / rows
    s = min(cw, ch - 30) / 115
    s = min(s, 2.6)
    body = rect(50, 50, 700, 500, '#f1deb4', 24, 'style="stroke-width:3"')
    labelled = 0
    for i, (fn, label, c) in enumerate(objs):
        inrow = min(cols, n - i // cols * cols)
        cx, cy = 400 + cw * (i % cols - (inrow - 1) / 2), 50 + ch * (i // cols + .5) - 10
        shown_n = 1 if fn in (seeds, beads) or fn.__name__ == '<lambda>' else c
        pic = many(fn, c) if shown_n > 1 else fn()
        body += g(pic, cx, cy, s)
        if shown_n > 9: body += text(cx, cy + 58 * s * .9 + 20, f'{c} in all', 's')
        elif label and labelled < 3:
            body += text(cx, cy + 55 * s * .9 + 22, label, 's'); labelled += 1
    return wrap(body)


def build(path_in):
    out, uid = {}, None
    for ln in open(path_in):
        if ln.startswith('## '): uid = ln[3:].split()[0]
        elif ln.startswith('flow.'):
            key, brief = ln.rstrip('\n').split('\t', 1)
            svg = kit(brief.split(' Bright, simple')[0].split('":', 1)[-1])
            if svg: out[f'{uid}__{key}'] = svg
    return out


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    res = build(sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/s/794424003747/scratchpad/h/h162.txt')
    for k, v in res.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(res), 'drawn')
