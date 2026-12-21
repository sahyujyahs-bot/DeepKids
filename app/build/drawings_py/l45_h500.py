"""Code-drawn pictures for h500 (flat-lay kits and a few diagrams). python3 app/build/drawings_py/l45_h500.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

def rc(x, y, w, h, f, r=6, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def ln(x1, y1, x2, y2, w=3, c=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def pth(d, f='none', w=4, c=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

# ---- objects, centred on 0,0, about 140 x 100 ----
def o_notebook():
    b = rc(-45, -52, 90, 104, '#4a7fc1') + rc(-36, -44, 72, 88, '#fff') + ''.join(ln(-28, -28 + k * 14, 28, -28 + k * 14, 2, '#9bb') for k in range(5))
    return b + ''.join(circ(-45, -38 + k * 19, 5, '#fff6e0') for k in range(5))
def o_pencil(c='#f2c230'):
    return poly([(-70, -9), (40, -9), (40, 9), (-70, 9)], c) + poly([(40, -9), (68, 0), (40, 9)], '#f3d9b1') + poly([(58, -3), (68, 0), (58, 3)], INK) + rc(-80, -9, 14, 18, '#e8743b', 4)
def o_phone():
    return rc(-30, -52, 60, 104, '#2a2f45', 10) + rc(-24, -40, 48, 74, '#8fd0f0', 3) + circ(0, 43, 4, '#9aa0ab')
def o_stopwatch():
    return rc(-6, -58, 12, 12, '#9aa0ab', 3) + circ(0, 0, 44, '#fff') + ln(0, 0, 0, -30, 4) + ln(0, 0, 20, 8, 4) + ''.join(ln(36 * math.sin(a * math.pi / 6), -36 * math.cos(a * math.pi / 6), 42 * math.sin(a * math.pi / 6), -42 * math.cos(a * math.pi / 6), 3) for a in range(12))
def o_binoc():
    return rc(-52, -34, 42, 76, '#3a4a5a', 14) + rc(10, -34, 42, 76, '#3a4a5a', 14) + rc(-14, -8, 28, 24, '#5a6a7a', 4) + circ(-31, 36, 17, '#8fd0f0') + circ(31, 36, 17, '#8fd0f0')
def o_whistle():
    return rc(-40, -16, 78, 36, '#c9ccd6', 16) + circ(-22, 1, 5, INK) + rc(30, -26, 24, 14, '#e8593b', 4) + pth('M-40,2 L-62,2', w=5) + circ(-66, 2, 9, 'none')
def o_coin():
    return circ(0, 0, 36, '#e6c24a') + circ(0, 0, 25, 'none') + text(0, 9, '1', 't')
def o_paper(w=90, h=110, lines=True, grid=False):
    b = rc(-w / 2, -h / 2, w, h, '#fff', 3)
    if lines: b += ''.join(ln(-w / 2 + 12, -h / 2 + 18 + k * 16, w / 2 - 12, -h / 2 + 18 + k * 16, 2, '#9bb') for k in range(int((h - 28) / 16)))
    if grid:
        b += ''.join(ln(-w / 2 + 6, -h / 2 + 6 + k * 12, w / 2 - 6, -h / 2 + 6 + k * 12, 1.5, '#7fb') for k in range(int((h - 6) / 12)))
        b += ''.join(ln(-w / 2 + 6 + k * 12, -h / 2 + 6, -w / 2 + 6 + k * 12, h / 2 - 6, 1.5, '#7fb') for k in range(int((w - 6) / 12)))
    return b
def o_sqpaper(): return o_paper(100, 100, False, True)
def o_pens(cols=('#e8593b', '#2f9e44', '#2f6fd1', '#f2c230')):
    return ''.join(g(rc(-8, -62, 16, 100, c, 5) + rc(-5, 38, 10, 14, INK, 3), -45 + i * 30, 0, 1, 12 * (i - 1.5)) for i, c in enumerate(cols))
def o_ruler():
    return rc(-75, -16, 150, 32, '#f2d27a', 3) + ''.join(ln(-68 + k * 14, -16, -68 + k * 14, -6 if k % 2 else -1, 2) for k in range(11))
def o_scissors():
    return (
        ln(-5, -8, 55, 30, 6, '#9aa0ab') + ln(-5, 8, 55, -30, 6, '#9aa0ab') + el(-30, -16, 22, 14, '#fff6e0', 20) + el(-30, 16, 22, 14, '#fff6e0', -20) + circ(-2, 0, 5, INK))
def o_tape():
    return circ(0, 0, 40, '#f4e2a0') + circ(0, 0, 18, '#fff6e0') + rc(30, 26, 40, 14, '#f4e2a0', 2)
def o_bowl(fill=None, col='#c9ccd6'):
    b = pth('M-55,-12 Q-50,42 0,42 Q50,42 55,-12 Z', col) + el(0, -12, 55, 12, '#8d919c')
    if fill == 'rice': b += el(0, -14, 46, 8, '#fff') + ''.join(el(-30 + k * 12, -20 + (k % 2) * 4, 5, 2.5, '#fff', 20 * k) for k in range(6))
    if fill == 'beans': b += el(0, -14, 46, 8, '#8a3a2a') + ''.join(circ(-30 + k * 12, -16 + (k % 2) * 4, 5, '#a8503a') for k in range(6))
    return b
def o_tumbler(water=True, ice=False, col='#c9ccd6'):
    b = poly([(-30, -45), (30, -45), (24, 45), (-24, 45)], col)
    if water: b = poly([(-30, -45), (30, -45), (24, 45), (-24, 45)], '#e8f6ff') + poly([(-28, -14), (28, -14), (24, 45), (-24, 45)], '#8fd0f0')
    if ice: b += rc(-14, -22, 24, 24, '#dff3ff', 5)
    return b
def o_jar(lid=True, contents=None):
    b = rc(-34, -38, 68, 84, '#e8f6ff', 14)
    if contents: b += rc(-32, 4, 64, 40, contents, 12)
    if lid: b += rc(-38, -52, 76, 18, '#e8593b', 4)
    return b
def o_jug():
    return pth('M-34,-48 L34,-48 L40,46 L-40,46 Z', '#8fd0f0') + pth('M34,-30 Q64,-30 62,0 Q60,24 38,24', w=6) + rc(-34, -48, 68, 12, '#e8f6ff', 3)
def o_towel(col='#7bbf4e'):
    return rc(-62, -38, 124, 76, col, 4) + ''.join(ln(-62, -20 + k * 20, 62, -20 + k * 20, 3, '#fff') for k in range(3))
def o_foam(): return rc(-26, -22, 52, 44, '#f2c230', 8) + ''.join(circ(-12 + (k % 3) * 12, -8 + (k // 3) * 14, 3, '#c89610') for k in range(6))
def o_pebbles(): return circ(-26, 10, 17, '#8a8a95') + circ(8, 14, 20, '#a5a5b0') + circ(36, 8, 14, '#8a8a95') + circ(-6, -14, 14, '#b5b5c0')
def o_rice(): return pth('M-55,30 Q0,-45 55,30 Z', '#fff') + ''.join(el(-20 + k * 10, 18 - abs(k - 2) * 8, 6, 2.5, '#eee', 25 * k) for k in range(5))
def o_beans(c='#a8503a'): return pth('M-55,30 Q0,-45 55,30 Z', c) + ''.join(circ(-25 + k * 12, 18 - abs(k - 2) * 9, 6, '#7a3626') for k in range(5))
def o_cards(n=4):
    return ''.join(g(rc(-24, -32, 48, 64, '#fff') + ''.join(dot(-10 + (j % 2) * 20, -14 + (j // 2) * 14, 4) for j in range(min(k + 1, 6))), -48 + k * 32, 0, 1, -12 + k * 8) for k in range(n))
def o_slips(): return ''.join(g(rc(-20, -14, 40, 28, '#fff', 2), x, y, 1, r) for x, y, r in ((-30, -14, -8), (20, -18, 10), (-8, 12, 4), (36, 16, -12)))
def o_mirror(): return circ(0, -8, 38, '#d6efff') + rc(-7, 28, 14, 38, '#c28a52', 5) + pth('M-22,-24 L-8,-38', c='#fff', w=5)
def o_straw(): return (ln(-62, 30, 60, -30, 14, INK) + ln(-62, 30, 60, -30, 8, '#e8593b'))
def o_spoon(): return el(48, 0, 22, 14, '#c9ccd6') + rc(-60, -5, 78, 10, '#c9ccd6', 5)
def o_thermo(): return rc(-52, -8, 104, 16, '#fff', 8) + rc(-48, -4, 60, 8, '#e8593b', 4) + circ(-52, 0, 12, '#e8593b')
def o_plate(c='#c9ccd6'): return circ(0, 0, 54, c) + circ(0, 0, 36, '#e3e5ec')
def o_cloth(c='#f2a7c0'): return pth('M-60,-30 Q-20,-44 20,-30 Q56,-20 60,10 Q20,44 -20,30 Q-56,20 -60,-30 Z', c)
def o_books(): return rc(-54, 12, 108, 24, '#4a7fc1', 3) + rc(-48, -12, 96, 24, '#e8593b', 3) + rc(-52, -36, 100, 24, '#2f9e44', 3)
def o_foil(): return poly([(-60, 30), (-46, -30), (58, -24), (50, 34)], '#dfe3ea') + ln(-30, -10, 20, -6, 3, '#fff')
def o_tray(): return rc(-65, -34, 130, 68, '#c9ccd6', 8) + rc(-52, -22, 104, 44, '#e3e5ec', 4)
def o_card(): return rc(-62, -42, 124, 84, '#d9b27c', 3)
def o_marker(c='#e8593b'): return rc(-50, -12, 96, 24, c, 6) + rc(46, -7, 14, 14, INK, 3) + rc(-46, -12, 22, 24, '#fff', 4)
def o_bag(): return poly([(-36, -42), (36, -42), (44, 44), (-44, 44)], '#d9b27c') + pth('M-36,-42 L-26,-56 L26,-56 L36,-42', w=4)
def o_lens(): return circ(-10, -10, 30, '#d6efff') + ln(14, 14, 50, 50, 10, '#8a5a2b')
def o_aquarium():
    return rc(-62, -42, 124, 84, '#d6efff', 6) + rc(-62, 6, 124, 36, '#8fd0f0', 4) + el(-10, -4, 18, 10, '#e8743b') + poly([(8, -4), (22, -14), (22, 6)], '#e8743b') + dot(-20, -7, 2.5)
def o_tube(): return rc(-62, -18, 124, 36, '#d9b27c', 18) + el(-62, 0, 9, 18, '#8a6a42') + el(62, 0, 9, 18, '#8a6a42')
def o_mat(): return rc(-65, -30, 130, 60, '#e8a24a', 6) + ''.join(ln(-65 + k * 22, -30, -65 + k * 22, 30, 2, '#b87a24') for k in range(1, 6))
def o_string(): return pth('M-60,20 Q-30,-40 0,10 T60,-10', w=5, c='#c28a52') + circ(-60, 20, 6, '#c28a52')
def o_balloon(c='#e8593b'): return el(0, -10, 30, 38, c) + poly([(-5, 26), (5, 26), (0, 34)], c) + pth('M0,34 Q8,44 0,52', w=3)
def o_sock(): return pth('M-14,-48 L22,-48 L22,12 Q56,22 52,44 Q48,52 20,50 Q-14,48 -14,20 Z', '#7bbf4e')
def o_ball(): return circ(0, 0, 30, '#fff') + pth('M-14,-10 Q0,4 14,-8 M-10,12 Q4,2 16,14', w=2, c='#bbb')
def o_sticks(): return ''.join(ln(-60 + k * 6, 30 - k * 10, 60 + k * 2, -30 + k * 12, 5, '#c28a52') for k in range(3))
def o_bottle(): return rc(-18, -36, 36, 84, '#d6efff', 10) + rc(-9, -52, 18, 18, '#e8593b', 3)
def o_pot(lid=True): return pth('M-34,-26 L34,-26 L40,38 L-40,38 Z', '#c9ccd6') + (rc(-40, -40, 80, 14, '#8d919c', 4) if lid else '') + ln(-40, -10, -54, -10, 6) + ln(40, -10, 54, -10, 6)
def o_cold(): return rc(-34, -20, 68, 40, '#fff', 2) + text(0, 8, 'COLD', 's')
def o_chair(): return rc(-30, -20, 60, 14, '#c28a52', 3) + rc(-30, -50, 8, 40, '#c28a52', 3) + ln(-24, -6, -24, 40, 6, '#c28a52') + ln(24, -6, 24, 40, 6, '#c28a52')
def o_calc(): return rc(-34, -50, 68, 100, '#4a4f66', 8) + rc(-26, -42, 52, 20, '#cfe8a8', 3) + ''.join(circ(-18 + (k % 3) * 18, -6 + (k // 3) * 16, 5, '#fff') for k in range(9))
def o_table(): return rc(-60, -34, 120, 68, '#fff', 3) + ln(-60, -10, 60, -10, 2) + ln(-60, 12, 60, 12, 2) + ln(0, -34, 0, 34, 2)
def o_colpens(): return o_pens(('#2f6fd1', '#e8593b', '#2f9e44'))
def o_dots_cards(): return o_cards(4)
def o_cup(): return pth('M-34,-24 L34,-24 L28,30 L-28,30 Z', '#c9ccd6') + pth('M34,-14 Q54,-12 50,6 Q46,16 30,14', w=5)
def o_bowlice(): return o_bowl() + ''.join(rc(-20 + k * 22, -30, 18, 18, '#dff3ff', 4) for k in range(2))
def o_starch(): return o_bowl() + el(0, -14, 46, 8, '#f4ecd8')
def o_wbowl(c): return o_bowl() + el(0, -14, 46, 8, c)
def o_newsp(): return rc(-48, -52, 96, 104, '#e8e4d8', 2) + ln(-38, -40, 38, -40, 6, '#555') + ''.join(ln(-38, -22 + k * 11, 38, -22 + k * 11, 2, '#999') for k in range(6))
def o_ropes(): return o_string()
def o_catch(): return rc(-50, -20, 100, 40, '#fff', 4)
def o_rubsole(): return pth('M-60,10 Q-62,-16 -30,-24 L40,-20 Q64,-14 60,10 Q40,24 -40,24 Z', '#444') + ''.join(ln(-40 + k * 16, 14, -34 + k * 16, 14, 2, '#888') for k in range(6))
def o_rband(): return pth('M-40,0 Q-40,-30 0,-30 Q40,-30 40,0 Q40,30 0,30 Q-40,30 -40,0', w=8, c='#e8593b')
def o_wing():
    return pth('M-60,10 Q-40,-30 0,-24 Q30,-22 56,-8 Q66,6 52,16 Q20,22 -20,30 Z', '#e0a35c') + ln(-30, -6, 20, 0, 3, '#b87a24')
def o_pasta(): return o_bowl()

OBJ = {
 'notebook': o_notebook, 'pencil': o_pencil, 'phone': o_phone, 'timer': o_stopwatch, 'binoculars': o_binoc, 'whistle': o_whistle,
 'coin': o_coin, 'paper': o_paper, 'squared paper': o_sqpaper, 'pens': o_pens, 'ruler': o_ruler, 'scissors': o_scissors, 'tape': o_tape,
 'bowls': lambda: g(o_bowl(), -22, 8, .75) + g(o_bowl(), 28, -4, .75), 'bowl rice': lambda: o_bowl('rice'), 'bowl beans': lambda: o_bowl('beans'),
 'katori': o_bowl, 'tumbler': o_tumbler, 'jar': o_jar, 'jug': o_jug, 'towel': o_towel, 'foam': o_foam, 'pebbles': o_pebbles, 'rice': o_rice,
 'beans': o_beans, 'cards': o_cards, 'slips': o_slips, 'mirror': o_mirror, 'ice in tumbler': lambda: o_tumbler(True, True), 'straw': o_straw,
 'spoon': o_spoon, 'thermometer': o_thermo, 'plate': o_plate, 'cloth': o_cloth, 'books': o_books, 'foil': o_foil, 'tray': o_tray,
 'cardboard': o_card, 'marker': o_marker, 'bag': o_bag, 'hand lens': o_lens, 'aquarium': o_aquarium, 'tube': o_tube, 'mat': o_mat,
 'string': o_string, 'balloons': lambda: g(o_balloon('#e8593b'), -26, 0, .8) + g(o_balloon('#2f6fd1'), 26, 0, .8), 'sock': o_sock,
 'tissue ball': o_ball, 'broom sticks': o_sticks, 'bottles': lambda: g(o_bottle(), -24, 0, .9) + g(o_bottle(), 24, 0, .9), 'pot': o_pot,
 'cold slips': o_cold, 'chair': o_chair, 'calculator': o_calc, 'cups': lambda: g(o_cup(), -26, 6, .75) + g(o_cup(), 30, -6, .75),
 'newspaper': o_newsp, 'rubber sole': o_rubsole, 'rubber bands': o_rband, 'chicken wing': o_wing, 'colour pencils': lambda: g(o_pencil('#e8593b'), 0, -18, .8) + g(o_pencil('#2f6fd1'), 0, 0, .8) + g(o_pencil('#2f9e44'), 0, 18, .8),
 'warm water bowl': lambda: o_wbowl('#e8a28a'), 'cool water bowl': lambda: o_bowlice(), 'starch paste': o_starch,
 'moong': lambda: o_beans('#7bbf4e'), 'chana': lambda: o_beans('#d9a95a'), 'jar of moong': lambda: o_jar(True, '#7bbf4e'), 'glass tumblers': lambda: g(o_tumbler(False), -28, 4, .8) + g(o_tumbler(False), 28, 4, .8),
}

def flat(items):
    n = len(items); cols = 3 if n <= 9 else 4
    if n <= 4: cols = n if n >= 3 else 2
    rows = (n + cols - 1) // cols
    cw, ch = 760 / cols, 560 / rows
    sc = min(cw * .7 / 150, ch * .55 / 110, 1.5)
    b = rc(20, 20, 760, 560, '#f1d9b0', 18, 'style="stroke-width:3"')
    for i, it in enumerate(items):
        name, label = (it, it) if isinstance(it, str) else it
        r, c = divmod(i, cols)
        cnt = min(cols, n - r * cols)
        x = 400 - cw * cnt / 2 + cw * (c + .5); y = 20 + ch * (r + .5)
        b += g(OBJ[name](), x, y - 22, sc) + text(x, y - 22 + sc * 62 + 20, label, 's')
    return wrap(b)

FLAT = {
 'sci.animal-behaviour.animal-communication.L5__flow.e1': ['whistle', 'coin', 'phone', 'notebook', 'pencil'],
 'sci.animal-behaviour.animal-communication.L5__flow.e2': ['pencil', ('cards', 'dot cards'), 'notebook'],
 'sci.animal-behaviour.animal-communication.L5__flow.a1': ['notebook', 'pencil', ('phone', 'voice recorder')],
 'sci.animal-behaviour.animal-communication.L5__flow.c1': ['whistle', 'paper', ('pens', 'coloured pens')],
 'sci.animal-behaviour.animal-learning.L5__flow.e1': [('timer', 'timer'), 'paper', 'pencil', ('tape', 'sticker or tape')],
 'sci.animal-behaviour.animal-learning.L5__flow.c1': [('jar', 'tall jar'), 'foam', 'pebbles', 'ruler', 'towel', 'jug'],
 'sci.animal-behaviour.animal-societies.L5__flow.e1': ['notebook', 'pencil', ('timer', 'stopwatch'), 'binoculars'],
 'sci.animal-behaviour.born-knowing.L5__flow.a1': ['notebook', 'pencil', 'timer', 'binoculars'],
 'sci.animal-behaviour.born-knowing.L5__flow.c1': [('paper', 'A4 sheet'), 'ruler', ('cardboard', 'thin card'), 'tape', 'notebook'],
 'sci.animal-behaviour.foraging-and-survival.L5__flow.e1': [('bowls', 'six bowls'), ('rice', 'rice'), ('beans', 'rajma or chana'), 'timer', 'paper', 'pencil'],
 'sci.animal-behaviour.foraging-and-survival.L5__flow.e2': [('bowls', 'two bowls'), ('rice', 'rice'), ('beans', 'rajma or chana'), 'timer', 'paper', 'pencil'],
 'sci.animal-behaviour.foraging-and-survival.L5__flow.a1': [('beans', '20 dry beans'), 'marker', ('katori', 'katori'), ('cloth', 'cloth'), 'paper', 'pencil'],
 'sci.animal-behaviour.foraging-and-survival.L5__flow.p1': ['notebook', 'pencil', 'timer', 'binoculars'],
 'sci.animal-behaviour.foraging-and-survival.L5__flow.c1': [('cards', 'paper cards'), ('pens', 'markers'), 'timer', 'notebook'],
 'sci.animals.animal-life-cycles.L5__flow.e1': [('beans', 'rajma'), 'towel', ('tumbler', 'steel tumbler'), 'timer', 'notebook'],
 'sci.animals.animal-life-cycles.L5__flow.a4': ['squared paper', ('colour pencils', 'colour pencils'), 'pencil'],
 'sci.animals.animal-life-cycles.L5__flow.p1': [('moong', 'whole moong'), ('jar', 'clear jar'), 'katori', ('cloth', 'cotton cloth'), ('rubber bands', 'rubber bands'), 'hand lens', 'notebook', 'pencil'],
 'sci.animals.animal-life-cycles.L5__flow.c1': ['books', ('katori', 'steel katoris'), ('foil', 'foil'), 'jug', ('tumbler', 'tumbler'), 'ruler', 'tray'],
 'sci.animals.animal-minds.L5__flow.a1': ['paper', 'pencil', 'ruler'],
 'sci.animals.animal-minds.L5__flow.a2': ['notebook', 'pencil', 'timer'],
 'sci.animals.animal-minds.L5__flow.c1': ['paper', 'pencil', ('plate', 'two lids'), 'coin', ('rice', 'two grains')],
 'sci.animals.body-plans.L5__flow.a1': ['mirror', ('ice in tumbler', 'ice cube')],
 'sci.animals.body-plans.L5__flow.a2': ['paper', 'pencil', ('slips', 'paper slips')],
 'sci.animals.body-plans.L5__flow.a3': ['paper', 'pencil', ('colour pencils', 'colour pencils')],
 'sci.animals.body-plans.L5__flow.p1': [('paper', 'big sheet'), 'pencil', ('colour pencils', 'colour pencils'), 'phone'],
 'sci.animals.body-plans.L5__flow.c1': ['cardboard', 'scissors', 'tape', ('broom sticks', 'broom sticks'), ('bag', 'plastic bag'), ('tissue ball', 'tissue ball'), 'ruler'],
 'sci.animals.courtship-and-mates.L5__flow.e1': [('glass tumblers', 'steel tumblers'), 'jug', ('plate', 'lids'), 'towel', 'newspaper', 'timer', 'thermometer'],
 'sci.animals.courtship-and-mates.L5__flow.a2': ['paper', 'calculator'],
 'sci.animals.courtship-and-mates.L5__flow.a3': ['paper', 'pencil', ('slips', 'scraps of paper')],
 'sci.animals.invertebrates.L5__flow.e1': ['tray', ('chana', 'chana'), 'coin', ('cloth', 'dupatta'), 'timer', 'paper'],
 'sci.animals.invertebrates.L5__flow.a1': [('slips', 'paper slips'), 'pencil'],
 'sci.animals.invertebrates.L5__flow.c1': ['pencil', 'sock', 'balloons', 'paper'],
 'sci.animals.vertebrate-groups.L5__flow.e1': [('glass tumblers', 'glass tumblers'), 'bottles', 'pot', ('cold slips', 'COLD slips')],
 'sci.animals.vertebrate-groups.L5__flow.e2': [('plate', 'steel plate'), ('cloth', 'cotton cloth'), 'straw', 'spoon', ('tumbler', 'tumblers'), 'towel', 'timer'],
 'sci.animals.vertebrate-groups.L5__flow.a3': ['squared paper', ('colour pencils', 'colour pencil')],
 'sci.animals.vertebrate-groups.L5__flow.a4': ['aquarium', 'timer', 'notebook', 'pencil'],
 'sci.animals.vertebrate-groups.L5__flow.a5': ['paper', 'pencil', ('colour pencils', 'colour pencils')],
 'sci.body.digestion.L5__flow.e3': ['mat', 'timer', ('tube', 'cardboard tube'), 'notebook', 'pencil'],
 'sci.body.digestion.L5__flow.a3': [('newspaper', 'newspaper'), ('string', 'string'), 'ruler', 'scissors', 'tape', ('marker', 'marker pen'), 'notebook'],
 'sci.body.digestion.L5__flow.p1': ['notebook', ('colour pencils', 'coloured pencils'), 'ruler'],
 'sci.body.digestion.L5__flow.c1': [('starch paste', 'starch paste'), ('cups', 'small cups'), 'spoon', ('warm water bowl', 'warm water'), ('cool water bowl', 'cool water, ice'), 'plate', 'books'],
 'sci.body.growing-old.L5__flow.ch1': ['jar', ('rubber bands', 'rubber bands'), ('cloth', 'damp cloth'), ('rubber sole', 'rubber sole'), 'spoon', ('string', 'cloth strip'), 'paper', 'pencil'],
}

# ---------------- diagrams ----------------
import random
SPEC = {}
def put(uid, key, body): SPEC[f'{uid}__{key}'] = wrap(body)
def fish(cx, cy, s=1, rot=0, col='#d9893a', belly='#f1c98a'):
    b = poly([(-60, 0), (-92, -26), (-92, 26)], col) + el(0, 0, 62, 28, col) + el(4, 10, 46, 12, belly) + poly([(-10, -26), (20, -26), (6, -44)], col)
    b += pth('M44,-6 Q56,0 44,6', w=3) + dot(40, -8, 4.5, INK) + circ(40, -8, 6, 'none')
    return g(b, cx, cy, s, rot)
def sky(c='#9ed8f5', h=600): return f'<rect width="800" height="{h}" fill="{c}"/>'
def spiky(cx, cy, r, col='#4aa83a'):
    b = ''.join(ln(cx + r * math.cos(a * math.pi / 6), cy + r * math.sin(a * math.pi / 6), cx + (r + 9) * math.cos(a * math.pi / 6), cy + (r + 9) * math.sin(a * math.pi / 6), 4, INK) + circ(cx + (r + 11) * math.cos(a * math.pi / 6), cy + (r + 11) * math.sin(a * math.pi / 6), 3.5, col) for a in range(12))
    return b + circ(cx, cy, r, col)

U = 'sci.air.air-around-us.L5'
# atom
cube = poly([(80, 280), (150, 250), (220, 280), (150, 312)], '#fff') + poly([(80, 280), (150, 312), (150, 390), (80, 358)], '#e9edf3') + poly([(150, 312), (220, 280), (220, 358), (150, 390)], '#d3d9e4')
put(U, 'term.2', cube + text(150, 440, 'grain of salt', 's') + '<polygon points="236,262 330,128 330,472 236,330" fill="#fff6e0" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 6" opacity=".9"/>'
    + circ(560, 300, 200, '#fff') + circ(560, 300, 125, 'none').replace('class="o"', 'class="o" style="stroke-width:3"') + circ(560, 300, 34, '#2f6fd1') + circ(560 + 125 * math.cos(-0.7), 300 + 125 * math.sin(-0.7), 15, '#f28c28')
    + text(560, 532, 'atom', 't'))
U = 'sci.air.fresh-air-in-the-house.L5'
cls = rc(0, 0, 800, 380, '#f3ead2', 0) + rc(0, 380, 800, 220, '#c9a577', 0) + rc(0, 0, 800, 200, '#f6d77a', 0, 'opacity=".55" style="stroke:none"')
cls += rc(0, 0, 800, 70, '#f2b84a', 0, 'opacity=".5" style="stroke:none"')
cls += ''.join(rc(60 + k * 240, 120, 170, 150, '#bfe3f5', 4) + ln(145 + k * 240, 120, 145 + k * 240, 270, 4) + ln(60 + k * 240, 195, 230 + k * 240, 195, 4) for k in range(3))
cls += ln(400, 0, 400, 38, 6) + rc(392, 36, 16, 12, '#8d919c', 3) + ''.join(g(el(46, 0, 52, 9, '#6b7280'), 400, 48, 1, a) for a in (0, 120, 240))
cls += ''.join(pth(f'M{x},{y} q10,-14 0,-28 q-10,-14 0,-28', w=3, c='#c9822a') for x, y in ((120, 110), (270, 100), (520, 105), (680, 110), (400, 100)))
for r, y in ((0, 440), (1, 520)):
    for x in (60, 330, 600):
        cls += rc(x, y - 30, 150, 14, '#8a5a2b', 3) + rc(x + 10, y - 16, 10, 56, '#6b4a22', 2) + rc(x + 130, y - 16, 10, 56, '#6b4a22', 2) + rc(x + 40, y - 62, 36, 32, ['#e8593b', '#2f6fd1', '#2f9e44'][(x // 270 + r) % 3], 8)
cls += rc(250, 330, 300, 44, '#fff6e0', 8, 'style="stroke-width:3"') + text(400, 362, 'stuffy air', 't')
put(U, 'term.6', cls)
# cough drops
c = ''.join(circ(random.Random(k).randint(20, 190), random.Random(k + 9).randint(190, 430), random.Random(k + 3).randint(5, 13), '#bfe3f5').replace('class="o"', 'class="o" style="stroke-width:2.5"') for k in range(36))
big = ''
for (x, y) in ((470, 130), (500, 300), (470, 470)):
    big += ln(120, 310, x - 82, y, 2.5, '#7a8') + circ(x, y, 78, '#e9f6ff') + ''.join(spiky(x + dx, y + dy, 14) for dx, dy in ((-26, -18), (24, -14), (-4, 26)))
put(U, 'term.34', '<rect width="800" height="600" fill="#fff"/>' + c + big + text(110, 130, 'cough drops', 's') + text(640, 300, 'germs', 't').replace('640', '675'))

U = 'sci.animals.body-plans.L5'
def jl(pts): return pth('M' + ' L'.join(f'{x},{y}' for x, y in pts), w=5)
ant_ = el(0, 0, 18, 11, '#6b4a3a') + el(-26, 0, 11, 9, '#6b4a3a') + el(-44, 0, 11, 11, '#6b4a3a') + ''.join(jl([(sx, 6), (sx + d, 30), (sx + d * 1.6, 50)]) for sx, d in ((-30, -8), (-24, 4), (-18, 14))) + ''.join(jl([(sx, 6), (sx + d, -26), (sx + d * 1.6, -44)]) for sx, d in ()) 
ant_ = ''.join(jl([(sx, 4), (sx + d, 26), (sx + 2 * d, 46)]) for sx, d in ((-32, -10), (-22, 2), (-12, 12))) + el(18, 0, 24, 14, '#6b4a3a') + el(-18, 0, 14, 10, '#6b4a3a') + el(-40, 0, 12, 11, '#6b4a3a') + jl([(-48, -8), (-62, -28), (-74, -26)]) + dot(-44, -3, 2.5, '#fff')
crab_ = ''.join(jl([(sg * 40, 14 + 8 * k), (sg * (66 + 6 * k), 30 + 10 * k), (sg * (76 + 6 * k), 60 + 12 * k)]) for sg in (-1, 1) for k in range(3)) + ''.join(jl([(sg * 34, -12), (sg * 64, -28), (sg * 66, -50)]) + el(sg * 68, -62, 14, 16, '#e8593b') for sg in (-1, 1)) + el(0, 4, 44, 30, '#e8593b') + dot(-12, -22, 3.5) + dot(12, -22, 3.5)
spider_ = ''.join(jl([(sg * 14, 0), (sg * (44 + 4 * k), -22 + 16 * k - 14), (sg * (66 + 8 * k), 14 + 22 * k - 20)]) for sg in (-1, 1) for k in range(4)) + el(0, 8, 24, 30, '#5a3a6a') + circ(0, -24, 13, '#5a3a6a') + dot(-4, -27, 2.5, '#fff') + dot(4, -27, 2.5, '#fff')
put(U, 'term.1', rc(70, 70, 660, 470, '#e9f2ff', 28, 'style="stroke-width:6"') + text(400, 130, 'arthropods', 't') + g(ant_, 215, 330, 1.7) + text(215, 450, 'ant', 's') + g(crab_, 410, 330, 1.3) + text(410, 480, 'crab', 's') + g(spider_, 600, 330, 1.35) + text(600, 480, 'spider', 's') + text(400, 515, 'jointed legs', 's'))
# arm and flipper
def bone(x, y, w, h, col): return rc(x, y, w, h, col, h / 2.2) 
A, B, C, D = '#4a7fc1', '#2f9e44', '#f2c230', '#e8593b'
arm = bone(70, 160, 180, 26, A) + bone(262, 138, 130, 18, B) + bone(262, 192, 130, 18, B) + ''.join(bone(404 + (k % 2) * 4, 128 + k * 18, 34, 12, C) for k in range(0, 4)) + ''.join(bone(450, 112 + k * 20, 66 + (k in (1, 2)) * 22, 12, D) for k in range(5))
flip = '<path class="o" d="M60,430 Q200,380 420,382 Q560,400 640,440 Q540,500 420,500 Q200,500 60,470 Z" fill="#cfe3f2" opacity=".9"/>' + bone(70, 424, 80, 26, A) + bone(160, 410, 60, 16, B) + bone(160, 448, 60, 16, B) + ''.join(bone(232, 404 + k * 12, 22, 10, C) for k in range(4)) + ''.join(bone(262, 396 + k * 20, 220 - abs(k - 2) * 30, 12, D) for k in range(5))
put(U, 'term.11', text(400, 60, 'human arm', 't') + arm + text(110, 250, 'one upper bone', 's') + text(330, 250, 'two forearm bones', 's') + text(520, 250, 'fingers', 's')
    + text(400, 345, 'whale flipper', 't') + flip + text(110, 540, 'one upper bone', 's') + text(330, 540, 'two forearm bones', 's') + text(520, 540, 'fingers', 's'))

U = 'sci.body.bones-and-joints.L5'
head_ = ('<path class="o" d="M300,120 Q430,60 520,150 Q540,190 535,240 L580,300 Q585,318 560,322 L540,326 Q548,346 530,360 Q548,384 530,420 Q520,470 440,480 L330,470 Q250,400 250,300 Q250,160 300,120Z" fill="#f4d3b0"/>'
         + el(390, 230, 118, 112, '#fff6e0', -10, 'opacity=".95"') + pth('M300,300 Q340,370 430,380', w=3) 
         + el(272, 310, 22, 44, '#8fd0f0') + circ(562, 304, 20, '#8fd0f0') + circ(468, 258, 7, INK) + pth('M540,360 Q522,366 508,360', w=3))
put(U, 'term.2', head_ + arrow(160, 200, 260, 290).replace('class="o"', 'class="o" style="stroke-width:3"') + text(130, 190, 'cartilage', 's') + arrow(690, 230, 566, 296) + text(700, 218, 'cartilage', 's') + arrow(400, 100, 400, 150) + text(400, 82, 'bone', 's'))
rd = random.Random(5)
def section(cx, cy, n, w):
    b = circ(cx, cy, 120, '#fff6e0')
    for _ in range(n):
        a1, a2 = rd.uniform(0, 6.28), rd.uniform(0, 6.28); r1, r2 = rd.uniform(20, 108), rd.uniform(20, 108)
        b += ln(cx + r1 * math.cos(a1), cy + r1 * math.sin(a1), cx + r2 * math.cos(a2), cy + r2 * math.sin(a2), w, '#a8723a')
    return b + circ(cx, cy, 120, 'none') + circ(cx, cy, 108, 'none').replace('class="o"', 'class="o" style="stroke-width:2"')
put(U, 'term.42', section(190, 290, 110, 5) + text(190, 450, 'before', 't') + section(610, 290, 22, 4) + text(610, 450, 'after', 't')
    + arrow(335, 290, 465, 290).replace('class="o"', 'class="o" style="stroke-width:6"') + text(400, 250, 'oestrogen', 's') + text(400, 340, 'falls', 's'))
U = 'sci.body.growing-old.L5'
def hand(cx, cy, web, s=1):
    b = ''
    angs = [-50, -25, 0, 25, 50]; ln_ = [70, 92, 100, 92, 70]
    tips = [(cx + 105 * s * math.sin(a * math.pi / 180) * (ln_[i] / 80 + .2) * 0 + (ln_[i] + 50) * s * math.sin(a * math.pi / 180), cy - (ln_[i] + 50) * s * math.cos(a * math.pi / 180)) for i, a in enumerate(angs)]
    if web > 0:
        for i in range(4):
            x1, y1 = tips[i]; x2, y2 = tips[i + 1]
            bx, by = cx + 40 * s * math.sin(angs[i] * math.pi / 180), cy - 40 * s
            f = web
            m1 = (bx + (x1 - bx) * f, by + (y1 - by) * f); m2 = (cx + 40 * s * math.sin(angs[i + 1] * math.pi / 180) + (x2 - cx - 40 * s * math.sin(angs[i + 1] * math.pi / 180)) * f, cy - 40 * s + (y2 - cy + 40 * s) * f)
            b += poly([(bx, by), m1, m2, (cx + 40 * s * math.sin(angs[i + 1] * math.pi / 180), cy - 40 * s)], '#f6c9a4')
    for i, a in enumerate(angs):
        b += g(rc(-11 * s, -(ln_[i] + 50) * s, 22 * s, (ln_[i] + 30) * s, '#f6c9a4', 11 * s), cx, cy, 1, a)
    return b + el(cx, cy + 10 * s, 52 * s, 50 * s, '#f6c9a4')
put(U, 'term.12', hand(140, 400, .85) + text(140, 520, 'webbed', 's') + arrow(240, 330, 290, 330) + hand(400, 400, .4) + text(400, 520, 'fading', 's') + arrow(500, 330, 550, 330) + hand(660, 400, 0) + text(660, 520, 'free fingers', 's') + text(400, 60, 'a hand before birth', 't'))
U = 'sci.animal-behaviour.animal-learning.L5'
mouth = ('<path class="o" d="M40,150 Q300,90 470,170 L470,330 Q300,420 40,350 Z" fill="#fbd9cf"/>' + '<path class="o" d="M60,210 Q250,150 450,215 L450,300 Q250,340 60,300Z" fill="#f4a3a3"/>'
         + '<path class="o" d="M70,260 Q250,215 440,260 Q250,330 70,300Z" fill="#e8736b"/>'
         + ''.join(circ(x, y, r, '#8fd0f0') for x, y, r in ((130, 322, 9), (200, 332, 11), (290, 330, 10), (360, 318, 9), (410, 280, 8), (100, 200, 8), (430, 200, 7))))
rice = el(640, 470, 90, 24, '#c9ccd6') + '<path class="o" d="M565,470 Q640,380 715,470Z" fill="#fff"/>' + ''.join(pth(f'M{x},{y} q-14,-24 0,-48 q14,-24 0,-48', w=5, c='#9aa') for x, y in ((600, 380), (640, 360), (680, 380)))
put(U, 'term.25', mouth + rice + arrow(640, 250, 500, 240) + text(255, 410, 'saliva', 't') + text(640, 530, 'hot rice', 's'))
U = 'sci.air.air-around-us.L5'
mount = '<path class="o" d="M0,330 L120,190 L210,270 L330,150 L470,300 L580,200 L800,340 L800,470 L0,470Z" fill="#a9773f"/>'
pack = '<path class="o" d="M230,400 Q260,330 400,330 Q540,330 570,400 Q585,450 560,486 Q400,500 240,486 Q215,450 230,400Z" fill="#f2c230"/>' + pth('M250,350 Q400,300 550,350', w=3) + text(400, 440, 'CHIPS', 't')
put(U, 'story.0', sky('#2f5fb0') + f'<circle cx="650" cy="90" r="42" fill="#fff6e0"/>' + mount + rc(0, 470, 800, 130, '#b9b2a4', 0) + rc(0, 470, 800, 22, '#8d887c', 0) + g(pack, 0, -16)
    + ''.join(el(x, 482, 20, 9, '#f2d27a', r) for x, r in ((90, 10), (130, 40), (690, 20), (730, -10))) + text(400, 40, 'Leh, about 3,500 m', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"'))
U = 'sci.animals.vertebrate-groups.L5'
crack = ''.join(pth(f'M{x},{y} l14,16 l-10,18 l16,14', w=3, c='#6b4a22') for x, y in ((60, 420), (170, 520), (300, 440), (480, 540), (610, 430), (720, 520), (90, 560), (400, 575)))
steps = ''.join(rc(560 + k * 40, 330 - k * 50 + 0, 240 - k * 40, 50, '#b9b2a4', 2) for k in range(3))
pot = '<path class="o" d="M590,250 Q560,230 560,200 L580,186 L650,186 L670,200 Q670,230 640,250 Q690,290 680,320 Q660,334 600,334 Q550,320 590,250Z" fill="#d9a21d"/>' + ln(576, 192, 654, 192, 4) + ln(590, 270, 650, 270, 2, '#a87a10')
put(U, 'story.0', sky('#f7d9a0', 330) + rc(0, 300, 800, 300, '#b98b55', 0) + crack + steps.replace('330', '330') + el(250, 450, 130, 40, '#6b4a22') + el(250, 446, 100, 28, '#8a6a3a') + pot.replace('M590', 'M720') if False else
    sky('#f7d9a0', 330) + rc(0, 300, 800, 300, '#b98b55', 0) + crack + steps + el(240, 470, 140, 44, '#6b4a22') + el(240, 466, 108, 30, '#8a6a3a') + g(pot, 40 + 0, 0, 1) + text(240, 560, 'a tank in May', 's'))
put(U, 'story.2', rc(0, 0, 800, 220, '#cfeaf7', 0) + rc(0, 220, 800, 380, '#9a7a4a', 0) + '<path d="M0,220 Q100,208 200,220 T400,220 T600,220 T800,220" fill="none" stroke="#1f2440" stroke-width="4"/>'
    + ''.join(fish(x, y, .75, -78 + d, '#8f8f98', '#cfcfd6') for x, y, d in ((150, 330, -4), (280, 300, 6), (410, 340, -8), (540, 305, 4), (660, 335, -3), (220, 450, 8), (480, 440, -6))) + ''.join(circ(x, y, 5, '#fff') for x, y in ((190, 250), (330, 238), (590, 244), (700, 260)))
    + text(400, 570, 'carp at the surface', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
snake = fish(410, 150, 1.5, -78 + 0, '#5a4a3a', '#9a8a70')
put(U, 'story.6', sky('#fff6e0') + '<path class="o" d="M280,140 L520,140 L520,200 Q600,260 640,420 Q650,560 520,580 L280,580 Q150,560 160,420 Q200,260 280,200Z" fill="#d9a21d"/>'
    + rc(300, 180, 200, 340, '#8fd0f0', 20, 'opacity=".9"') + rc(300, 132, 200, 14, '#fff6e0', 3) + '<path d="M300,180 Q350,172 400,180 T500,180" fill="none" stroke="#1f2440" stroke-width="3"/>'
    + g(el(-70, 0, 80, 22, '#5a4a3a') + poly([(-140, 0), (-175, -22), (-175, 22)], '#5a4a3a') + el(14, 0, 26, 18, '#5a4a3a') + dot(22, -6, 4, '#fff6e0') + dot(22, -6, 2), 400, 300, 1, 72)
    + circ(450, 160, 9, '#fff').replace('class="o"', 'class="o" style="stroke-width:2.5"') + circ(462, 136, 6, '#fff').replace('class="o"', 'class="o" style="stroke-width:2.5"') + text(400, 80, 'air through the water top', 's') if False else
    sky('#fff6e0') + '<path class="o" d="M300,120 L500,120 L500,200 Q600,250 640,420 Q650,570 520,585 L280,585 Q150,570 160,420 Q200,250 300,200Z" fill="#d9a21d"/>'
    + rc(310, 170, 180, 380, '#8fd0f0', 14) + '<path d="M310,170 Q355,162 400,170 T490,170" fill="none" stroke="#1f2440" stroke-width="3"/>'
    + g(el(-70, 0, 80, 20, '#5a4a3a') + poly([(-140, 0), (-175, -20), (-175, 20)], '#5a4a3a') + el(14, 0, 28, 17, '#5a4a3a') + dot(22, -6, 4, '#fff6e0') + dot(22, -6, 2), 400, 275, 1, -70).replace('rotate(-70)', 'rotate(-70)')
    + circ(455, 190, 9, '#fff') + circ(465, 150, 6, '#fff') + text(400, 70, 'fish at the top of the water', 's') + text(400, 530, 'water in the pot', 's'))
U = 'sci.animals.animal-life-cycles.L5'
def trunk(x, w=70): return rc(x, 120, w, 430, '#6b4a2b', 6) + ''.join(ln(x + 12 + k * 18, 140 + 40 * (k % 2), x + 12 + k * 18, 520, 2, '#4a3018') for k in range(max(1, int(w / 18) - 1)))
def nymph_on(x, y, s=1): return g(el(0, 0, 14, 24, '#8a5a2b') + circ(0, -26, 9, '#8a5a2b') + ln(-12, -6, -26, 4, 4) + ln(12, -6, 26, 4, 4) + ln(-12, 8, -24, 20, 4) + ln(12, 8, 24, 20, 4), x, y, s)
night = rc(0, 0, 800, 600, '#16203f', 0) + ''.join(circ(x, y, r, '#ffe9a0').replace('class="o"', 'class="o" style="stroke:none" opacity=".25"') for x, y, r in ((120, 140, 60), (680, 120, 70), (400, 90, 50)))
night += trunk(90) + trunk(330, 90) + trunk(600, 80) + rc(0, 480, 800, 120, '#4a3622', 0)
night += ''.join(nymph_on(x, y) for x, y in ((120, 220), (110, 330), (360, 200), (390, 300), (350, 400), (630, 260), (620, 370)))
night += ''.join(el(x, y, 16, 7, '#1a1008') for x, y in ((40, 520), (220, 545), (290, 510), (470, 535), (540, 570), (730, 515), (190, 580), (410, 580), (680, 575)))
night += rc(240, 480, 40, 28, '#c9ccd6', 4) + rc(500, 470, 54, 36, '#d9b27c', 6) + poly([(250, 480), (270, 480), (260, 470)], '#c9ccd6')
put(U, 'story.5', night)
twig = ln(60, 470, 740, 180, 36, '#6b4a2b') + ln(60, 470, 740, 180, 26, '#8a6a3a')
slits = ''.join(g(el(0, 0, 13, 3.5, '#2a1a0a'), 160 + k * 100, 438 - k * 41, 1, -23) for k in range(6))
put(U, 'story.7', rc(0, 0, 800, 600, '#e6dcc2', 0) + ''.join(el(x, 540, 60, 14, c, r) for x, c, r in ((100, '#b08a4a', 10), (300, '#7a5a2a', -8), (520, '#c9a560', 14), (700, '#8a6a3a', -4))) + twig + slits + text(400, 90, 'a twig with a row of slits', 's'))
nym = '<g>' + el(0, 0, 42, 30, '#8a5a2b') + circ(-46, -6, 18, '#8a5a2b') + dot(-54, -10, 3.5, '#fff6e0') + ''.join(poly([(-52, 12), (-80, 18 + k * 4), (-92, 38), (-72, 36)], '#6b4a22') for k in range(1)) + ln(10, 20, 30, 48, 4) + ln(24, 20, 46, 46, 4) + '</g>'
put(U, 'term.1', rc(0, 0, 800, 600, '#6b4a2b', 0) + rc(0, 0, 800, 120, '#9ed8f5', 0) + rc(0, 110, 800, 12, '#4aa83a', 0) + '<path class="o" d="M330,120 L470,120 L470,300 Q550,330 540,430 Q480,520 340,500 Q250,440 300,330 Q330,300 330,250Z" fill="#c29a62"/>'
    + rc(480, 110, 60, 20, '#e0b878', 4) + rc(560, 130, 200, 18, '#f0dcc0', 8) + g(nym, 420, 440, 1.2) + text(420, 565, 'nymph', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"') + text(650, 190, 'root: sap', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))

OUT = {}
for k, v in FLAT.items(): OUT[k] = flat(v)
for _k in ('sci.animals.animal-life-cycles.L5__term.1', 'sci.animals.vertebrate-groups.L5__story.0', 'sci.animals.vertebrate-groups.L5__story.6', 'sci.body.bones-and-joints.L5__term.2', 'sci.body.growing-old.L5__term.12'): SPEC.pop(_k)
OUT.update(SPEC)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in OUT.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(OUT), 'drawn')
