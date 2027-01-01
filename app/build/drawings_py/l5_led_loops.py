"""Loops of cells with a bulb or an LED, for the lesson sci.electricity.special-materials.L5: the opening question and each step of
the One-Way Test. python3 app/build/drawings_py/l5_led_loops.py <out dir>   writes <unit id>__<slot key>.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line
from l45_h4 import rect, path
from l5_two_strands import big, TEAL

U, A, B, GREY, RED = 'sci.electricity.special-materials.L5', '#d23c2a', '#2f6fb5', '#c9c9d1', '#b3261e'
def wire(d, col): return path(d, w=9, col=col)
def cells(x, y):  # two cells end to end, plus on the left
    return ''.join(rect(x - 100 + k * 100, y - 26, 96, 52, '#8fd0c6', 8) for k in (0, 1)) + rect(x - 112, y - 12, 12, 24, GREY, 3) + big(x - 78, y + 12, '+', 36) + big(x + 78, y + 12, '−', 36)
def rays(x, y, r): return ''.join(line([(x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 20) * math.cos(a), y + (r + 20) * math.sin(a))], 6, 'stroke="#e8a317"') for a in (math.pi * k / 6 for k in range(6, 13)))
def bulb(x, y, lit):
    b = (rays(x, y, 54) if lit else '') + rect(x - 24, y + 30, 48, 40, GREY, 5) + circ(x, y, 42, '#ffe066' if lit else '#e8ecf2')
    return b + path(f'M{x - 14},{y + 30} L{x - 12},{y} Q{x},{y - 20} {x + 12},{y} L{x + 14},{y + 30}', w=3)
def led(x, y, lit, long_left=True):  # the long leg bends out further, and is marked
    l, r = (58, 34) if long_left else (34, 58)
    legs = path(f'M{x - 14},{y + 34} L{x - 14},{y + 34 + l} L{x - 46},{y + 34 + l}', w=6) + path(f'M{x + 14},{y + 34} L{x + 14},{y + 34 + r} L{x + 46},{y + 34 + r}', w=6)
    return (rays(x, y, 50) if lit else '') + legs + path(f'M{x - 30},{y + 32} L{x - 30},{y - 6} Q{x - 30},{y - 38} {x},{y - 38} Q{x + 30},{y - 38} {x + 30},{y - 6} L{x + 30},{y + 32} Z', '#ff6b57' if lit else '#e9c3bd') + rect(x - 36, y + 26, 72, 12, '#ff6b57' if lit else '#e9c3bd', 4)
def resistor(x, y): return rect(x - 34, y - 14, 68, 28, '#e8cf9f', 10) + ''.join(rect(x - 20 + k * 16, y - 13, 7, 26, c, 0) for k, c in enumerate(('#8a5a2b', '#1f2440', '#8a5a2b')))
def ends(x, top, bot, left, right, swap):  # the two wires, each from its own side of the part down to an end of the cells
    w, L, R = 150, x - 112, x + 96
    if not swap: return wire(f'M{x - left},{top} L{x - w},{top} L{x - w},{bot} L{L},{bot}', A) + wire(f'M{x + right},{top} L{x + w},{top} L{x + w},{bot} L{R},{bot}', B)
    m = top + 34
    return (wire(f'M{x - left},{top} L{x - w},{top} L{x - w},{m} L{x + w},{bot - 52} L{x + w},{bot} L{R},{bot}', A)
            + wire(f'M{x + right},{top} L{x + w},{top} L{x + w},{m} L{x - w},{bot - 52} L{x - w},{bot} L{L},{bot}', B))
def bulb_loop(x, y, swap=False): return ends(x, y + 54, y + 190, 24, 24, swap) + cells(x, y + 190) + bulb(x, y, True)
def led_loop(x, y, lit, swap=False, long_left=True, legs=False):
    l, r = (92, 68) if long_left else (68, 92)
    b = wire(f'M{x - 46},{y + l} L{x - 80},{y + l} L{x - 80},{y + 80} L{x - 112},{y + 80}', A) + wire(f'M{x + 46},{y + r} L{x + 80},{y + r} L{x + 80},{y + 80} L{x + 112},{y + 80}', B)
    b += ends(x, y + 80, y + 216, 110, 110, swap) + cells(x, y + 216) + resistor(x - 112, y + 80) + led(x, y, lit, long_left)
    return b
def say(x, y, s, good): return big(x, y, s, 30, TEAL if good else RED)

def hook():
    b = bulb_loop(200, 84) + bulb_loop(620, 84, True) + led_loop(200, 430, True) + led_loop(620, 430, False, True)
    b += big(410, 145, 'bulb', 34) + big(410, 440, 'LED', 34)
    return big(236, 36, 'Joined', 30) + big(581, 36, 'Wires swapped', 30) + f'<g transform="translate(72 46) scale(.82)">{b}</g>'
def one(body, head, foot, good=True): return big(400, 52, head, 34) + f'<g transform="translate(400 320) scale(1.3) translate(-400 -225)">{body}</g>' + say(400, 575, foot, good)
def guess():
    return big(400, 60, 'If you swap the wires…', 34) + big(215, 480, 'will the bulb light up?', 30) + big(600, 480, 'will the LED light up?', 30) + ''.join(f'<g transform="translate({x} 260) scale(2) translate(-{x} -250)">{p}</g>' for x, p in ((215, bulb(215, 240, False)), (600, led(600, 230, False)))) + big(330, 180, '?', 70, TEAL) + big(710, 180, '?', 70, TEAL)
def legs(lit): return big(400, 52, 'Long leg towards plus' if lit else 'Short leg towards plus', 34) + f'<g transform="translate(400 320) scale(1.3) translate(-400 -255)">{led_loop(400, 160, lit, False, lit)}{big(352 if lit else 448, 280, "long", 22)}{big(448 if lit else 352, 256, "short", 22)}{big(288, 218, "resistor", 22)}</g>' + say(400, 575, 'The LED lights up' if lit else 'The LED stays dark', lit)
def both():
    top, bot = 250, 470
    b = wire(f'M240,{top} L110,{top} L110,{bot} L288,{bot}', A) + wire(f'M290,{top} L470,{top}', '#6b7280') + wire(f'M600,{top} L700,{top} L700,{bot} L496,{bot}', B)
    return big(400, 60, 'The bulb and the LED in one loop', 34) + b + bulb(265, top - 54, False) + resistor(410, top) + led(545, top - 92, True) + wire(f'M591,{top - 24} L600,{top - 24} L600,{top}', B) + wire(f'M499,{top} L470,{top}', '#6b7280') + cells(400, bot) + big(265, top + 62, 'bulb', 28) + big(410, top + 62, 'resistor', 28) + big(560, top + 62, 'LED', 28) + big(400, 560, 'The bulb may be too dim to see.', 28, TEAL)

out = {'hook': hook(), 'setup.e1.0': one(bulb_loop(400, 140), 'A full loop', 'The bulb lights up'), 'setup.e1.1': guess(),
       'setup.e1.2': one(bulb_loop(400, 140, True), 'Swap the two wires on the batteries', 'The bulb still lights up'), 'setup.e1.3': legs(True), 'setup.e1.4': legs(False), 'setup.e1.5': both()}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{U}__{k}.svg'), 'w').write(wrap(v))
