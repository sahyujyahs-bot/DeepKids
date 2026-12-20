"""Code-drawn diagrams and flat-lays for Science L5 units (electricity, energy, environment, evolution, food).
python3 app/build/drawings_py/l45_h503.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WHITE, PAPER, DARK = '#ffffff', '#fffdf5', '#2a2f45'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def wavy(x, y, h, col=RED, w=4):
    pts = [(x + 7 * math.sin(i / 7), y - i) for i in range(0, int(h) + 1, 3)]
    return f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def arr(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="5" stroke-linecap="round" marker-end="url(#a)"/>'

# ---------- icons for flat-lays (centred on 0,0, about 170 x 120) ----------
def i_paper(): return rect(-55, -60, 110, 120, PAPER, 4) + ''.join(thin(-38, y, 38, y, '#b8c4d8', 3) for y in range(-30, 50, 22))
def i_pencil(): return g(rect(-62, -9, 90, 18, YEL, 2) + poly([(28, -9), (54, 0), (28, 9)], '#f1d3a5') + poly([(46, -3), (54, 0), (46, 3)], INK) + rect(-76, -9, 16, 18, PINK, 3), 0, 0, 1, -20)
def i_window(): return rect(-65, -60, 130, 120, SKY, 6) + thin(0, -60, 0, 60, INK, 5) + thin(-65, 0, 65, 0, INK, 5) + circ(-30, -30, 14, YEL)
def i_stove(): return rect(-70, -20, 140, 55, STEEL, 8) + ''.join(circ(x, -8, 17, '#555a6a') + circ(x, -8, 7, ORG) for x in (-35, 35)) + ''.join(circ(x, 22, 6, GREY) for x in (-40, 0, 40))
def i_clock(): return circ(0, 0, 58, WHITE) + thin(0, 0, 0, -38, INK, 6) + thin(0, 0, 28, 14, INK, 6) + dot(0, 0, 5) + ''.join(thin(46 * math.sin(a * math.pi / 6), -46 * math.cos(a * math.pi / 6), 52 * math.sin(a * math.pi / 6), -52 * math.cos(a * math.pi / 6), INK, 3) for a in range(12))
def i_phone(): return rect(-32, -62, 64, 124, DARK, 12) + rect(-24, -48, 48, 80, '#8fd0f0', 3) + circ(0, 46, 8, GREY) + circ(0, -12, 12, RED) + circ(0, -12, 5, WHITE)
def i_book(c=BLUE): return rect(-60, -50, 120, 100, c, 5) + rect(-60, 36, 120, 14, PAPER, 3) + thin(-42, -50, -42, 36, INK, 3) + rect(-26, -30, 66, 22, PAPER, 3)
def i_foil(): return poly([(-65, 40), (-50, -45), (60, -55), (68, 35)], '#dfe3ea') + thin(-30, -30, -20, 25, WHITE, 4) + thin(10, -35, 20, 20, WHITE, 4)
def i_fan(): return ''.join(poly([(-56 + k * 28, -40 + (k % 2) * 6), (-28 + k * 28, -40 + ((k + 1) % 2) * 6), (-28 + k * 28, 20), (-56 + k * 28, 20)], '#f6d38a' if k % 2 else '#eec26a') for k in range(4)) + rect(-8, 20, 16, 40, BROWN, 3)
def i_notebook(): return rect(-58, -60, 116, 120, GREEN, 6) + rect(-46, -48, 92, 96, PAPER, 3) + ''.join(thin(-34, y, 34, y, '#b8c4d8', 3) for y in range(-28, 40, 20)) + ''.join(circ(-58, y, 6, DARK) for y in (-40, -10, 20, 50))
def i_ruler(): return g(rect(-85, -16, 170, 32, YEL, 3) + ''.join(thin(-75 + k * 14, -16, -75 + k * 14, -6 if k % 2 else 2, INK, 3) for k in range(12)), 0, 0, 1, -8)
def i_scissors(): return thin(-45, 30, 45, -40, STEEL, 9) + thin(-45, -30, 45, 40, STEEL, 9) + thin(-45, 30, 45, -40, INK, 3) + circ(-55, 38, 14, RED) + circ(-55, -38, 14, RED) + circ(-55, 38, 7, CREAM) + circ(-55, -38, 7, CREAM)
def i_pins(): return ''.join(thin(x, -40, x + 8, 40, STEEL, 4) + circ(x, -42, 9, c) for x, c in ((-45, RED), (-5, BLUE), (35, YEL)))
def i_marker(c=RED): return g(rect(-70, -16, 120, 32, c, 8) + rect(50, -11, 20, 22, INK, 4) + rect(-70, -16, 38, 32, WHITE, 8), 0, 0, 1, -15)
def i_jar(): return rect(-45, -35, 90, 90, '#dff1f8', 14) + rect(-50, -55, 100, 24, STEEL, 5) + ''.join(circ(x, y, 9, c) for x, y, c in ((-18, 35, RED), (8, 38, YEL), (-4, 18, PINK), (20, 22, GREEN)))
def i_spoon(): return g(el(-62, 0, 24, 15, STEEL) + rect(-40, -5, 110, 10, STEEL, 4), 0, 0, 1, -10)
def i_bowl(c='#e9c46a', rim=STEEL): return path('M-65,-10 Q0,-40 65,-10 Q60,50 0,52 Q-60,50 -65,-10Z', rim) + el(0, -14, 56, 14, c)
def i_stone(): return path('M-50,25 Q-60,-20 -15,-38 Q40,-48 58,-5 Q62,35 10,40 Q-30,42 -50,25Z', '#a8a39a') + thin(-20, -10, 10, -18, '#c8c4bb', 5)
def i_board(): return rect(-70, -40, 140, 80, '#d9a45f', 10) + circ(52, 0, 8, CREAM) + ''.join(thin(-50, y, 30, y, '#b9823f', 3) for y in (-18, 0, 18))
def i_plate(): return circ(0, 0, 62, STEEL) + circ(0, 0, 44, '#dfe3ea')
def i_nuts(): return ''.join(el(x, y, 24, 14, '#c99a5b', r) + thin(x - 12, y, x + 12, y, '#a37a40', 2) for x, y, r in ((-35, -18, -20), (20, -28, 15), (-8, 10, 5), (40, 14, -15), (-50, 28, 25)))
def i_thermo(): return g(rect(-80, -9, 140, 18, WHITE, 9) + circ(-80, 0, 17, RED) + rect(-75, -4, 80, 8, RED, 3), 0, 0, 1, -20)
def i_tomato(): return circ(0, 5, 48, RED) + poly([(-24, -36), (0, -26), (24, -36), (8, -44), (0, -56), (-8, -44)], GREEN)
def i_knife(): return g(poly([(-85, -14), (40, -14), (80, 10), (-85, 14)], STEEL) + rect(-125, -12, 50, 24, BROWN, 6), 20, 0, 1, -10)
def i_beans(c=RED): return ''.join(el(x, y, 15, 10, c, r) for x, y, r in ((-40, -20, 20), (0, -30, -10), (36, -14, 30), (-20, 8, -25), (20, 14, 10), (-50, 30, 5), (50, 32, -20), (0, 40, 40)))
def i_cpencils(a=RED, b=BLUE): return ''.join(g(rect(-60, -8, 100, 16, c, 2) + poly([(40, -8), (62, 0), (40, 8)], '#f1d3a5'), 0, y, 1, r) for y, c, r in ((-18, a, -14), (18, b, -6)))
def i_chart(): return rect(-70, -55, 140, 110, PAPER, 3) + path('M-50,35 L-20,-10 L10,15 L40,-30', 'none', 5, BLUE)
def i_coin(): return circ(0, 0, 36, YEL) + circ(0, 0, 25, '#f9de7d') + T(0, 8, '1', 't')
def i_bottle(): return rect(-24, -20, 48, 78, '#cfeaf5', 12) + rect(-12, -50, 24, 34, '#cfeaf5', 4) + rect(-14, -60, 28, 12, BLUE, 3)
def i_tumbler(): return path('M-34,-45 L34,-45 L26,50 L-26,50Z', STEEL) + el(0, -45, 34, 8, '#dfe3ea')
def i_news(): return rect(-60, -55, 120, 110, '#e6e2d3', 3) + rect(-48, -42, 96, 18, '#8d8a80', 2) + ''.join(thin(-48, y, 48, y, '#8d8a80', 3) for y in (-8, 6, 20, 34))
def i_packet(c=ORG): return poly([(-42, -55), (42, -55), (50, -45), (46, 55), (-46, 55), (-50, -45)], c) + circ(0, 0, 22, WHITE) + ''.join(thin(-30, y, 30, y, WHITE, 3) for y in (-45, 45))
def i_lens(): return circ(-12, -10, 36, '#dff1f8') + thin(14, 16, 55, 52, BROWN, 12) + circ(-12, -10, 36, 'none')
def i_bills(): return ''.join(g(rect(-34, -50, 68, 100, PAPER, 3) + ''.join(thin(-22, y, 22, y, '#b8c4d8', 3) for y in range(-30, 40, 16)), x, 0, 1, r) for x, r in ((-35, -8), (35, 8)))
def i_calc(): return rect(-40, -58, 80, 116, DARK, 8) + rect(-30, -48, 60, 24, '#bfe8d0', 3) + ''.join(rect(-30 + c * 22, -14 + r * 20, 16, 14, STEEL, 3) for r in range(3) for c in range(3))
def i_egg(): return ''.join(el(x, 0, 24, 32, '#fff1d6', 5) for x in (-30, 30))
def i_milk(): return path('M-32,-42 L32,-42 L26,48 L-26,48Z', '#eef6fb') + path('M-30,-22 L30,-22 L26,48 L-26,48Z', WHITE)
def i_pot(): return rect(-52, -30, 104, 70, STEEL, 10) + rect(-62, -34, 124, 12, '#dfe3ea', 4) + rect(-64, -4, 14, 10, STEEL, 3) + rect(50, -4, 14, 10, STEEL, 3)
def i_banana(): return path('M-60,-20 Q0,50 60,-30 Q64,-8 40,15 Q0,50 -52,10Z', YEL)
def i_mortar(): return path('M-50,-10 L50,-10 Q46,48 0,50 Q-46,48 -50,-10Z', '#b8b2a6') + g(rect(-8, -70, 16, 80, '#d9d3c5', 6), 20, 0, 1, 20)
def i_seeds(c='#6b4a3a'): return ''.join(circ(x, y, 9, c) for x, y in ((-30, -10), (-6, -22), (20, -8), (-18, 14), (8, 10), (34, 20), (-40, 24), (0, 34)))
def i_tub(): return path('M-70,-20 L70,-20 L58,48 L-58,48Z', STEEL) + el(0, -20, 70, 14, '#8fd0f0')
def i_tape(): return circ(0, 0, 42, '#e8d9a8') + circ(0, 0, 18, CREAM)
def i_bag(): return rect(-60, -40, 120, 85, '#eaf6fb', 8) + rect(-60, -40, 120, 12, BLUE, 4)
def i_jelly(): return rect(-30, -30, 60, 70, '#e8f3f8', 8) + rect(-34, -46, 68, 18, BLUE, 4)
def i_eraser(): return g(rect(-40, -16, 80, 32, PINK, 6) + rect(-10, -16, 20, 32, BLUE, 2), 0, 0, 1, -10)
def i_slips(): return ''.join(g(rect(-28, -18, 56, 36, PAPER, 2), x, y, 1, r) for x, y, r in ((-35, -20, -10), (30, -25, 12), (-5, 22, 4), (40, 24, -8)))
def i_card(): return g(rect(-52, -36, 104, 72, '#f9e3a6', 4) + thin(-34, -8, 34, -8, '#c9a54d', 3) + thin(-34, 8, 20, 8, '#c9a54d', 3), 0, 0, 1, -8)
def i_glue(): return rect(-24, -30, 48, 70, GREEN, 8) + rect(-18, -46, 36, 20, WHITE, 3)
def i_sheets(): return ''.join(rect(-48 + k * 8, -40 + k * 8, 88, 88, PAPER, 3) for k in range(3))
def i_dots(): return ''.join(circ(x, y, 7, c) for x, y, c in ((-20, -15, RED), (10, -20, BLUE), (-5, 10, GREEN), (25, 12, YEL)))
def i_oil(): return circ(0, 18, 34, '#f2c14e') + rect(-14, -40, 28, 40, '#f2c14e', 5) + rect(-10, -52, 20, 14, RED, 3)
def i_rice(): return i_bowl('#fff6e0') + ''.join(thin(x, -20, x + 6, -14, '#e6dcc0', 3) for x in (-25, -5, 15, 30))
def i_dal(): return i_bowl('#f0b830')
def i_veg(): return i_bowl('#6aa84f')
def i_gnut(): return i_bowl('#c99a5b')
def i_chilli(): return path('M-55,-20 Q20,-30 55,20 Q10,0 -55,5Z', GREEN) + rect(-70, -26, 20, 14, '#3f7d2c', 3)

def flatlay(uid, key, name, items, sc_=1.0):
    n = len(items); cols = 3 if n in (3, 5, 6, 9) else 4 if n >= 7 else n if n <= 4 else 3
    cols = min(cols, 4)
    rows = math.ceil(n / cols)
    cw = 760 / cols; ch = (500 if rows > 1 else 330) / rows
    b = title(name)
    for k, (lab, fn) in enumerate(items):
        r, c = divmod(k, cols)
        inrow = cols if r < rows - 1 else n - r * cols
        x = 400 + (c - (inrow - 1) / 2) * cw
        y = 100 + ch * r + ch / 2 + (90 if rows == 1 else 0) + (-10 if rows > 1 else 0)
        s = min(1.2, ch / 190, cw / 190) * sc_ * (1.15 if rows == 1 else 1)
        b += '<g>' + sc(fn(), x, y - 14, s) + T(x, y + 82 * s + 14, lab, 's') + '</g>'
    put(uid, key, b)

E = 'sci.energy.energy-around-us.L5'
flatlay(E, 'flow.a3', 'Light out for half an hour', [('paper', i_paper), ('pencil', i_pencil), ('window', i_window), ('gas stove', i_stove), ('wall clock', i_clock)])
flatlay(E, 'flow.a5', 'Before the machine', [('paper', i_paper), ('pencil', i_pencil), ('voice recorder', i_phone)])
H = 'sci.energy.heat-moves.L5'
flatlay(H, 'flow.a1', 'Palm and cheek', [('card or book', i_book), ('sheet of foil', i_foil)])
flatlay(H, 'flow.p1', 'Heat leaks at home', [('paper fan', i_fan), ('paper', i_paper), ('pencil', i_pencil)])
S = 'sci.energy.sources-and-saving.L5'
flatlay(S, 'flow.e2', 'The puff test', [('paper', i_sheets), ('pencils', i_pencil), ('pins', i_pins), ('card fan', i_card), ('ruler', i_ruler), ('red marker', i_marker), ('scissors', i_scissors)])
flatlay(S, 'flow.a5', 'The street count', [('clipboard', i_book), ('paper', i_paper), ('pencil', i_pencil), ('timer', i_phone)])
flatlay(S, 'flow.p1', 'The soot catchers', [('white cards', i_card), ('hair oil', i_oil), ('zip bag', i_bag), ('pencil', i_pencil), ('cotton bud', i_eraser), ('paper', i_paper), ('hand lens', i_lens), ('sticky tape', i_tape)])
C = 'sci.evolution.closest-cousins.L5'
flatlay(C, 'flow.e2', 'The copycat test', [('clear jar', i_jar), ('steel spoon', i_spoon), ('notebook', i_notebook), ('pencil', i_pencil)])
flatlay(C, 'flow.a5', 'Hammer and anvil', [('groundnuts', i_nuts), ('smooth stone', i_stone), ('wooden board', i_board), ('steel plate', i_plate)])
flatlay(C, 'flow.a6', 'Talking without words', [('paper slips', i_slips), ('bowl', i_bowl), ('pencil', i_pencil)])
F = 'sci.evolution.family-tree-of-life.L5'
flatlay(F, 'flow.a2', 'Fewest changes', [('notebook', i_notebook), ('pencil', i_pencil)])
flatlay(F, 'flow.a3', 'The whale case', [('notebook', i_notebook), ('pencil', i_pencil)])
flatlay(F, 'flow.a5', 'The brinjal family on a ruler', [('tomato', i_tomato), ('knife', i_knife), ('board', i_board), ('paper', i_paper)])
HO = 'sci.evolution.human-origins.L5'
flatlay(HO, 'flow.e2', 'The teaching test', [('paper squares', i_sheets), ('beans', i_beans), ('timer', i_clock), ('notebook', i_notebook), ('pencil', i_pencil)])
flatlay(HO, 'flow.a2', 'Whose child?', [('paper', i_paper), ('pencil', i_pencil), ('colour pencils', i_cpencils)])
flatlay(HO, 'flow.p1', 'The human bush', [('chart paper', i_chart), ('colour pens', i_cpencils), ('paper slips', i_slips), ('glue', i_glue), ('time line', i_ruler)])
I = 'sci.evolution.inheritance.L5'
flatlay(I, 'flow.e1', 'The sibling share test', [('squared paper', i_paper), ('colour pencils', i_cpencils), ('red pencil', i_pencil), ('coin', i_coin), ('ruler', i_ruler)])
flatlay(I, 'flow.a2', 'One letter in a thousand', [('old newspaper', i_news), ('pencil', i_pencil), ('red pen', i_marker)])
flatlay(I, 'flow.p1', 'Me in two columns', [('notebook', i_notebook), ('pencil', i_pencil), ('chart paper', i_chart), ('colour pencils', i_cpencils)])
flatlay(I, 'flow.c1', 'Four letters, twenty-six sounds', [('paper', i_paper), ('pencil', i_pencil)])
N = 'sci.evolution.natural-selection.L5'
flatlay(N, 'flow.p1', 'An Indian animal at risk', [('wildlife book', i_book), ('notebook', i_notebook), ('pencil', i_pencil), ('five cards', i_card)])
P = 'sci.evolution.population-change.L5'
flatlay(P, 'flow.c1', 'The wide crossing', [('newspaper', i_news), ('sticky tape', i_tape), ('ruler', i_ruler), ('scissors', i_scissors), ('water bottle', i_bottle), ('steel tumbler', i_tumbler)])
B = 'sci.food.balanced-diet.L5'
flatlay(B, 'flow.a2', 'Seven people, one pot', [('paper slips', i_slips), ('notebook', i_notebook), ('pencil', i_pencil), ('menu', i_paper)])
flatlay(B, 'flow.a4', 'What does a rupee buy?', [('dal', i_dal), ('groundnuts', i_gnut), ('two eggs', i_egg), ('milk', i_milk), ('raw rice', i_rice), ('snack packet', i_packet), ('shop bill', i_bills), ('calculator', i_calc)])
flatlay(B, 'flow.p1', 'Bills and one meal', [('shop bills', i_bills), ('notebook', i_notebook), ('pencil', i_pencil), ('rice', i_rice), ('dal', i_dal), ('vegetable', i_veg), ('banana', i_banana), ('steel pot', i_pot)])
FS = 'sci.food.food-safety.L5'
flatlay(FS, 'flow.c1', 'Cool the feast pot', [('hot rice', i_rice), ('steel plates', i_plate), ('cold water tub', i_tub), ('hand fan', i_fan), ('thin cloth', i_news), ('thermometer', i_thermo), ('clock', i_clock)])
PU = 'sci.food.is-my-food-pure.L5'
flatlay(PU, 'flow.a4', 'Read three packets', [('three packets', lambda: sc(i_packet(ORG), -50, 0, .8) + sc(i_packet(BLUE), 0, 0, .8) + sc(i_packet(GREEN), 50, 0, .8)), ('pencil', i_pencil), ('table to fill', i_paper), ('hand lens', i_lens)])
flatlay(PU, 'flow.a7', 'Ask three people', [('notebook', i_notebook), ('pencil', i_pencil)])
flatlay(PU, 'flow.p1', 'Whole or powder', [('whole seeds', i_seeds), ('powder', lambda: i_bowl('#b5651d')), ('mortar', i_mortar), ('hand lens', i_lens), ('two tumblers', i_tumbler)])

# ---------- diagrams ----------
def battery(x, y): return rect(x, y, 54, 80, BLUE, 6) + rect(x + 16, y - 12, 22, 14, INK, 2) + T(x + 27, y + 50, '+', 't')
def capacitor(x, y): return rect(x, y, 26, 70, ORG, 4) + rect(x + 36, y, 26, 70, ORG, 4)
def bulb(x, y): return circ(x, y, 34, '#fff3b0') + rect(x - 16, y + 30, 32, 22, STEEL, 3) + path(f'M{x-12},{y+8} L{x-6},{y-8} L{x+6},{y+8} L{x+12},{y-8}', 'none', 3, ORG)
def loop(x0, y0, x1, y1): return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{INK}" stroke-width="4"/>'
U = 'sci.electricity.static-and-charge.L5'
put(U, 'term.12', title('Tiny pinch, huge heap') + rect(380, 420, 40, 20, BROWN, 4) + thin(400, 250, 400, 420, INK, 8) + rect(200, 440, 400, 20, BROWN, 6)
    + thin(220, 195, 580, 235, INK, 8) + circ(400, 215, 14, YEL)
    + thin(220, 195, 185, 280, INK, 3) + thin(220, 195, 265, 280, INK, 3) + path('M160,280 L290,280 Q280,328 225,328 Q170,328 160,280Z', STEEL)
    + ''.join(circ(200 + dx, 273, 6, BLUE) for dx in (0, 14, 28)) + T(225, 375, 'a pinch', 's')
    + thin(580, 235, 520, 320, INK, 3) + thin(580, 235, 640, 320, INK, 3) + path('M490,320 L670,320 Q650,385 580,385 Q510,385 490,320Z', STEEL)
    + ''.join(circ(512 + (i * 29) % 136, 313 - (7 - abs(i * 29 % 136 - 68) // 9), 6, BLUE) for i in range(36)) + T(580, 430, 'a huge heap', 's'))
put(U, 'term.32', title('A patent, 1888') + rect(170, 100, 460, 410, PAPER, 6) + ''.join(thin(210, y, 480, y, '#b8c4d8', 3) for y in (430, 455, 480))
    + ''.join(thin(400 + 56 * math.cos(a), 290 + 56 * math.sin(a), 400 + 76 * math.cos(a), 290 + 76 * math.sin(a), INK, 8) for a in [k * math.pi / 4 for k in range(8)])
    + circ(400, 290, 56, '#dfe3ea') + circ(400, 290, 38, GREEN) + circ(400, 290, 10, INK) + T(400, 400, 'electric motor', 's')
    + T(205, 150, 'patent', 't', 'start') + T(560, 150, '1888', 't', 'start')
    + poly([(560, 440), (548, 500), (575, 485), (600, 500), (590, 440)], RED) + circ(575, 430, 34, RED) + circ(575, 430, 22, '#f48a73'))
put(U, 'term.33', title('A message that fades away') + '<defs><radialGradient id="f" cx="50%" cy="50%" r="50%"><stop offset="0.5" stop-color="#ffffff" stop-opacity="1"/><stop offset="1" stop-color="#fff6e0" stop-opacity="1"/></radialGradient></defs>'
    + '<path d="M120,130 Q400,60 680,130 Q760,260 680,380 Q400,440 300,400 L200,500 L230,400 Q80,340 120,130Z" fill="#ffffff" stroke="#1f2440" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round" opacity=".6"/>'
    + ''.join(f'<text class="s" x="{x}" y="270" text-anchor="middle" opacity="{o}" style="font-size:52px;stroke:none">{ch}</text>' for x, ch, o in ((220, 'h', 1), (290, 'e', .85), (350, 'l', .65), (400, 'l', .5), (460, 'o', .35), (540, '.', .22), (580, '.', .12))))
put(U, 'term.37', title('A proton is never alone inside') + circ(300, 340, 150, '#e9eef7')
    + circ(255, 305, 30, RED) + circ(345, 310, 30, BLUE) + circ(300, 385, 30, GREEN)
    + arr(560, 270, 380, 308) + T(570, 265, 'a quark', 's', 'start') + T(300, 155, 'proton', 't') + T(300, 545, 'three quarks, never alone', 's') )
U = 'sci.electricity.storing-charge.L5'
put(U, 'term.23', title('Charged at each stop') + thin(30, 400, 770, 400, INK, 5)
    + rect(90, 250, 300, 120, YEL, 16) + ''.join(rect(110 + k * 70, 270, 54, 44, SKY, 4) for k in range(4)) + thin(90, 340, 390, 340, INK, 3)
    + circ(150, 376, 26, DARK) + circ(330, 376, 26, DARK) + circ(150, 376, 9, GREY) + circ(330, 376, 9, GREY) + thin(240, 250, 240, 215, INK, 4)
    + rect(500, 130, 110, 40, '#2e8b57', 8) + T(555, 158, 'stop', 's') + thin(555, 170, 555, 400, INK, 5)
    + thin(555, 400, 555, 480, INK, 4) + thin(555, 480, 650, 480, INK, 4) + rect(650, 400, 110, 150, STEEL, 24) + rect(650, 400, 110, 36, '#7aa3d9', 24) + T(705, 495, '+  -', 't')
    + T(705, 585, 'supercapacitor', 's') + T(240, 205, 'bus', 's'))
put(U, 'term.27', title('Only one thing changes') + thin(400, 100, 400, 560, GREY, 3)
    + ''.join(loop(x0, 280, x0 + 300, 460) + rect(x0 - 28, 330, 56, 80, BLUE, 6) + T(x0, 380, '+', 't') + bulb(x0 + 300, 370)
        + ''.join(rect(x0 + 70 + k * 90, 245, 58, 70, ORG, 4) for k in range(n)) + T(x0 + 150, 515, lab, 's')
        for x0, n, lab in ((70, 1, 'one capacitor'), (470, 2, 'two capacitors')))
    + T(110, 190, 'battery', 's') + T(500, 190, 'battery', 's'))

def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def sun(x, y, r=40): return circ(x, y, r, YEL) + ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)])
def flame(x, y, s=1): return g('<path d="M0,-20 C12,-6 14,4 0,16 C-14,4 -12,-6 0,-20Z" fill="#e8593b" stroke="#1f2440" stroke-width="3"/>', x, y, s)
def flake(x, y, s=1): return g(''.join(f'<line x1="0" y1="0" x2="{18*math.cos(a):.0f}" y2="{18*math.sin(a):.0f}" stroke="#2a7fc0" stroke-width="4" stroke-linecap="round"/>' for a in [k * math.pi / 3 for k in range(6)]), x, y, s)
def tongue(): return path('M-150,-10 Q-150,-70 0,-70 Q150,-70 150,-10 Q150,70 60,85 Q0,92 -60,85 Q-150,70 -150,-10Z', '#f08a9a') + thin(0, -66, 0, 40, '#c95a70', 4)
H = 'sci.energy.heat-moves.L5'
put(H, 'term.27', title('Sweat evaporating cools the skin') + sun(130, 140, 34)
    + rect(60, 350, 680, 60, PINK, 4) + rect(60, 410, 680, 140, '#f0b8a0', 4) + T(400, 490, 'skin', 't')
    + ''.join(drop(x, 330, 1.0) for x in (180, 380, 580)) + ''.join(wavy(x + 40, 330, 120, RED) for x in (180, 380, 580))
    + T(430, 175, 'sweat dries: it takes heat away', 's'))
H2 = 'sci.energy.heat.L5'
chilli = path('M-90,-30 Q30,-50 90,30 Q20,0 -90,10Z', GREEN) + rect(-110, -38, 30, 22, '#3f7d2c', 6)
mint = el(0, 0, 70, 44, '#4caf6a', -15) + thin(-60, 22, 62, -22, '#2f7d46', 4) + ''.join(thin(x, y, x + 20, y - 26, '#2f7d46', 3) for x, y in ((-20, 10), (10, -2), (36, -12))) + thin(-70, 32, -105, 50, '#2f7d46', 5)
put(H2, 'term.9', title('Capsaicin feels hot') + sc(chilli, 170, 330, 1.4) + T(170, 440, 'green chilli', 's') + sc(tongue(), 550, 330, 1.1)
    + ''.join(flame(x, y, 1.2) for x, y in (( 490, 300), (570, 300), (530, 355), (610, 345), (450, 345))) + T(550, 440, 'tongue', 's') + arr(280, 330, 400, 330))
put(H2, 'term.10', title('Menthol feels cool') + sc(mint, 170, 330, 1.4) + T(170, 440, 'mint leaf', 's') + sc(tongue(), 550, 330, 1.1)
    + ''.join(flake(x, y, 1.2) for x, y in ((490, 300), (570, 300), (530, 355), (610, 345), (450, 345))) + T(550, 440, 'tongue', 's') + arr(280, 330, 400, 330))

put(H2, 'expl.0', title('Heat runs up the steel spoon') + rect(150, 300, 200, 250, '#dff1f8', 16) + rect(153, 380, 194, 168, '#b9651f', 14)
    + g(rect(-13, -260, 26, 300, STEEL, 10) + el(0, 60, 26, 44, STEEL), 250, 430, 1, 0)
    + ''.join(wavy(x, 285, 50, ORG) for x in (190, 250, 310)) + T(250, 585, 'hot tea', 's')
    + ''.join(arr(385, 440 - k * 70, 385, 380 - k * 70, RED) for k in (0, 1, 2)) + T(430, 270, 'heat travels', 's', 'start') + T(430, 300, 'up the handle', 's', 'start')
    )

# ---------- diagrams, second set ----------
def blanket(x, y, w, h): return rect(x, y, w, h, '#f4a259', 30) + ''.join(thin(x + 24 + k * 36, y + 12, x + 24 + k * 36, y + h - 12, '#e8793b', 6) for k in range((w - 40) // 36 + 1))
put(H2, 'expl.8', title('A blanket holds heat in, or out') + thin(400, 100, 400, 570, GREY, 3)
    + el(200, 360, 85, 55, '#f6c8a8') + blanket(80, 370, 240, 110) + T(200, 170, 'a sleeper, wrapped up', 's')
    + ''.join(wavy(x, 300, 60, RED) for x in (150, 200, 250)) + T(200, 535, 'body heat stays in', 's')
    + rect(500, 300, 200, 100, '#dff4ff', 10) + thin(530, 320, 570, 320, WHITE, 6) + blanket(480, 370, 240, 110) + T(600, 170, 'ice, wrapped up', 's')
    + ''.join(wavy(x, 250, 40, RED) for x in (540, 600, 660)) + T(600, 535, 'room heat stays out', 's'))
CC = 'sci.energy.heat.L5'
def stage(x, label, body): return rect(x - 72, 190, 144, 170, '#ffffff', 12) + sc(body, x, 275, 1) + T(x, 395, label, 's')
cold_room = rect(-55, -50, 110, 90, '#dff4ff', 6) + rect(-18, -10, 36, 50, STEEL, 3) + flake(0, -32, 1.1)
truck = rect(-60, -30, 85, 60, '#dff4ff', 6) + rect(25, -10, 36, 40, BLUE, 6) + circ(-30, 36, 13, DARK) + circ(38, 36, 13, DARK) + flake(-18, 0, .9)
fridge = rect(-35, -52, 70, 100, '#dff4ff', 8) + thin(-35, -10, 35, -10, INK, 3) + flake(0, 20, 1.1) + circ(-22, -28, 4, INK)
box = rect(-45, -22, 90, 60, '#4aa3df', 8) + rect(-45, -32, 90, 16, '#7ac0ee', 6) + path('M-18,-32 Q0,-60 18,-32', 'none', 5) + flake(0, 10, 1)
put(CC, 'expl.15', title('Keeping vaccines cold all the way') + stage(120, 'cold room', cold_room) + stage(307, 'cold truck', truck) + stage(493, 'health centre', fridge) + stage(680, 'village path', box)
    + ''.join(arr(x, 275, x + 26, 275) for x in (203, 390, 576)) + T(400, 480, 'one cold box after another', 's'))
S = 'sci.energy.sources-and-saving.L5'
put(S, 'term.49', title('Rebound effect') + sc(bulb(0, 0), 250, 270, 1.8) + rect(120, 430, 260, 24, STEEL, 6) + T(250, 495, 'LED bulb', 's')
    + circ(560, 250, 40, YEL) + circ(560, 250, 28, '#f9de7d') + T(560, 260, '1', 't') + T(560, 325, 'money saved', 's')
    + rect(560, 400, 90, 100, '#dfe3ea', 8) + rect(595, 420, 20, 36, STEEL, 3).replace(STEEL, DARK) + T(605, 535, 'wall switch', 's')
    + curve('M340,290 C420,360 460,430 550,445').replace('class="o n"', 'class="o n" style="stroke:#e8593b"'))
W = 'sci.energy.work-and-power.L5'
put(W, 'term.38', title('Movement is everywhere') + path('M20,500 L200,230 L330,380 L420,300 L560,500Z', '#8e8b7d') + poly([(200, 230), (166, 288), (200, 270), (236, 290)], WHITE)
    + path('M0,560 C200,520 300,570 800,520 L800,600 L0,600Z', BLUE) + arr(110, 545, 260, 560) + arr(430, 545, 600, 530)
    + circ(640, 160, 0, WHITE) + path('M600,260 Q660,190 720,260 Q660,330 600,260Z', GREEN) + thin(610, 258, 710, 262, '#3f7d2c', 3) + thin(655, 320, 660, 360, BROWN, 4)
    + arr(690, 200, 740, 150) + arr(640, 330, 600, 380))

# ---------- diagrams, third set ----------
LT = ' style="fill:#fff6e0;stroke:#2a3a6a"'
def tl(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}"{LT}>{s}</text>'
def stars(n): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%300+70}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def moon(x, y): return f'<path class="o" d="M{x},{y-40} A40,40 0 1 0 {x+40},{y+25} A32,32 0 1 1 {x},{y-40}Z" fill="#f6e08a"/>'
PO = 'sci.environment.pollution.L5'
put(PO, 'term.37', '<rect width="800" height="600" fill="#2a3a6a"/>' + tl(400, 52, 'Noise at night', 't') + moon(650, 150) + stars(24)
    + thin(110, 250, 110, 560, '#b9b4a8', 12) + rect(70, 200, 90, 60, STEEL, 10) + poly([(160, 215), (215, 185), (215, 275), (160, 245)], RED)
    + ''.join(f'<path d="M{235+k*38},{200} Q{262+k*38},230 {235+k*38},262" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linecap="round"/>' for k in range(5))
    + rect(470, 250, 220, 250, '#d9a45f', 6) + rect(490, 270, 180, 210, '#6f86b8', 4) + thin(580, 270, 580, 480, INK, 5) + thin(490, 375, 670, 375, INK, 5) + tl(580, 535, 'closed window', 's'))
put(PO, 'term.40', title('Technology') + rect(30, 440, 740, 24, '#d9a45f', 6)
    + sc(rect(-26, -80, 52, 120, STEEL, 6) + rect(-40, 40, 80, 20, DARK, 4) + thin(26, -60, 70, -60, INK, 8) + drop(70, -30, .7), 110, 372, 1.3) + T(110, 530, 'borewell pump', 's')
    + sc(el(-48, 36, 24, 24, DARK) + el(48, 36, 24, 24, DARK) + rect(-40, 4, 90, 18, ORG, 8) + thin(40, 4, 52, -50, INK, 6) + thin(30, -50, 70, -50, INK, 6) + rect(-48, -12, 50, 16, DARK, 6), 290, 372, 1.3) + T(290, 530, 'scooter', 's')
    + sc(rect(-90, -14, 180, 28, '#f6f6ee', 14) + thin(-100, 0, -90, 0, INK, 4) + thin(90, 0, 100, 0, INK, 4) + rect(-70, -10, 140, 20, '#fff7a8', 10), 500, 400, 1) + T(500, 530, 'tubelight', 's')
    + sc(path('M-34,-50 L34,-50 L44,50 L-44,50Z', '#eaf6fb') + path('M-24,-50 Q-24,-80 -10,-80 M24,-50 Q24,-80 10,-80', 'none', 4), 670, 372, 1.3) + T(670, 530, 'plastic bag', 's'))
CO = 'sci.evolution.closest-cousins.L5'
put(CO, 'term.8', title('A brush tip') + path('M60,330 L430,300 L430,380 L60,360Z', '#8bbd4c') + ''.join(thin(430, 305 + k * 8, 590 + (k % 3) * 25, 270 + k * 18, '#cfe08a', 5) for k in range(10))
    + ''.join(g(el(0, 0, 20, 9, '#e8d3a0') + circ(-18, 0, 7, '#a8895a') + ''.join(thin(x, 4, x + 3, 16, INK, 3) for x in (-6, 2, 10)), x, y, 1, r) for x, y, r in ((575, 270, -35), (610, 330, 40), (545, 395, 20), (600, 405, 60)))
    + T(240, 440, 'stem chewed to a brush', 's') + T(580, 480, 'termites grip the fibres', 's'))
HO = 'sci.evolution.human-origins.L5'
put(HO, 'term.12', title('Contamination') + rect(130, 270, 540, 220, '#c9ced8', 14) + path('M300,330 Q380,290 470,340 Q520,380 440,440 Q360,470 310,410Z', '#e6d9b8')
    + ''.join(f'<text class="s" x="{x}" y="{y}" style="font-size:24px;stroke:none;fill:#7a6a4a" transform="rotate({r} {x} {y})">{c}</text>' for x, y, c, r in ((335, 370, 'a', 20), (375, 345, 'c', -30), (420, 350, 'g', 40), (455, 385, 't', 15), (345, 415, 'g', -20), (405, 425, 'a', 60), (385, 385, 'c', 10), (430, 405, 't', -40)))
    + g(thin(0, 0, 150, 0, INK, 12) + thin(0, 0, 150, 0, STEEL, 6), 520, 400, 1, 30) + g(thin(0, 6, 150, 6, INK, 12) + thin(0, 6, 150, 6, STEEL, 6), 520, 400, 1, 36) + T(400, 140, 'a smudged fingerprint', 's') + arr(400, 160, 400, 270))

# ---------- diagrams, fourth set ----------
def strand(pts, col, w=14):
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def rope(x0, x1, y, amp=22):
    xs = range(x0, x1 + 1, 6)
    return strand([(x, y + amp * math.sin((x - x0) / 22)) for x in xs], '#d9a45f') + strand([(x, y - amp * math.sin((x - x0) / 22)) for x in xs], '#f2c27a') + strand([(x, y + amp * math.sin((x - x0) / 22 + 2.1)) for x in xs], '#c0833f')
put(HO, 'term.13', title('Inside bone: collagen') + path('M60,160 Q120,130 200,140 L600,140 Q680,130 740,160 L740,250 Q680,280 600,262 L200,262 Q120,280 60,250Z', '#efe3c4')
    + ''.join(thin(130, y, 670, y, '#c9b88c', 4) for y in (170, 195, 220, 245)) + T(400, 108, 'bone, cut across', 's') + arr(400, 285, 400, 345)
    + rope(140, 660, 440) + T(400, 540, 'one fibre drawn large: collagen', 's'))
put(HO, 'story.2', title('One splinter among many') + rect(70, 110, 660, 410, '#c9ced8', 16) + ''.join(g(path('M-26,-8 L10,-14 L26,0 L2,12 L-22,8Z', '#e6d9b8'), 130 + (k % 5) * 135, 180 + (k // 5) * 85, 1, (k * 47) % 90) for k in range(15) if k not in (7,))
    + circ(470, 330, 42, YEL) + circ(470, 330, 30, '#f9de7d') + T(470, 342, '1', 't') + g(path('M-26,-8 L10,-14 L26,0 L2,12 L-22,8Z', '#e6d9b8'), 340, 330, 1.4, 20)
    + T(340, 400, 'splinter', 's') + T(470, 400, 'coin', 's') + T(400, 560, 'a tray of tiny pieces', 's'))
put(HO, 'story.6', title('Two strips, two parents') + rect(100, 160, 600, 70, BLUE, 8) + rect(100, 330, 600, 70, ORG, 8) + T(400, 145, 'from mother', 's') + T(400, 315, 'from father', 's')
    + ''.join(thin(100 + k * 60, 160, 100 + k * 60, 230, INK, 3) for k in range(1, 10)) + ''.join(thin(100 + k * 60, 330, 100 + k * 60, 400, INK, 3) for k in range(1, 10))
    + T(400, 480, 'each strip is one colour all along', 's'))
SL = 'sci.evolution.story-of-life.L5'
put(SL, 'term.14', title('Life: a very long ribbon') + path('M40,360 L760,320 L760,380 L40,420Z', '#6f86b8') + ''.join(thin(40 + k * 90, 360 - k * 5, 40 + k * 90, 420 - k * 5, '#8ea4d0', 3) for k in range(1, 8))
    + path('M700,325 L760,320 L760,380 L705,383Z', '#e8593b') + T(700, 255, 'people', 's') + T(300, 470, 'time since life began', 's'))
BD = 'sci.food.balanced-diet.L5'
put(BD, 'term.6', title('A speck the size of a full stop') + path('M70,520 Q60,360 140,320 Q200,300 240,350 L260,520Z', '#f0b8a0') + circ(165, 335, 4, INK)
    + arr(280, 340, 390, 340) + circ(580, 300, 150, WHITE) + path('M480,300 Q500,220 590,230 Q670,250 665,310 Q650,380 580,385 Q500,385 480,300Z', '#8a8f9c')
    + ''.join(circ(x, y, 7, '#b9bfcc') for x, y in ((540, 270), (600, 330), (630, 280), (560, 340), (590, 255))) + T(165, 570, 'fingertip', 's') + T(580, 490, 'about 100 micrograms', 's') + T(580, 520, 'enlarged', 's'))
FS = 'sci.food.food-safety.L5'
put(FS, 'term.7', title('An enzyme cuts protein') + el(150, 300, 85, 45, '#9bc87a') + ''.join(thin(110 + k * 22, 285, 112 + k * 22, 315, '#6fa04e', 3) for k in range(4)) + T(150, 395, 'bacterium', 's') + arr(260, 300, 340, 300)
    + ''.join(thin(350 + k * 42, 230 + (k % 2) * 16, 350 + (k + 1) * 42, 230 + ((k + 1) % 2) * 16, INK, 3) for k in (0, 1)) + ''.join(thin(500 + 42 * k, 250 + (k % 2) * 16, 500 + 42 * (k + 1), 250 + ((k + 1) % 2) * 16, INK, 3) for k in (0,))
    + ''.join(circ(350 + k * 42 + (50 if k > 2 else 0), 230 + (k % 2) * 16 + (20 if k > 2 else 0), 17, c) for k, c in enumerate((RED, BLUE, YEL, GREEN, ORG, PINK)))
    + T(530, 175, 'protein chain', 's')
    + g(path('M-10,-30 L0,0 L10,-30', 'none', 8, '#555a6a') + circ(-10, -34, 8, STEEL) + circ(10, -34, 8, STEEL), 470, 400, 2.2) + T(470, 470, 'enzyme', 't') + T(470, 520, 'cutting it into short pieces', 's'))
PU = 'sci.food.is-my-food-pure.L5'
put(PU, 'term.48', title('Protein foods build muscle') + sc(i_dal(), 120, 230, 1.3) + T(120, 320, 'dal', 's') + sc(i_egg(), 290, 230, 1.3) + T(290, 320, 'egg', 's')
    + sc(i_milk(), 440, 230, 1.3) + T(440, 320, 'milk', 's') + sc(rect(-50, -30, 100, 60, '#fff1d6', 6), 600, 235, 1.3) + T(590, 320, 'paneer', 's')
    + arr(360, 360, 360, 430) + path('M240,520 Q290,440 400,460 Q500,470 540,510 Q500,570 400,555 Q300,570 240,520Z', '#e0795f') + ''.join(thin(300 + k * 40, 485 + (k % 2) * 8, 330 + k * 40, 540, '#b8553d', 4) for k in range(5)) + T(570, 530, 'muscle', 's', 'start'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
