"""Code-drawn kit pictures for the flow.<id> and a few setup.<id>.<n> slots of Science L5 units (ecology to forces).
python3 app/build/drawings_py/l45_h166.py <out dir> <slot list>   writes <unit id>__<slot key>.svg; render with
render_svg.js, then add with app/build/add_drawing.py. Reuses the kit machinery and sprites of l45_h165 and adds the
sprites these lists need (cells, bulb, comb, marble, scale, plank, tweezers, envelope, bread, plant, pebbles)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h165 as base
from l45_h165 import rect, path, thin, el, circ, dot, poly, g, wrap, GREEN, RED, BLUE, STEEL, WHITE, PINK

def eraser(): return g(rect(-46, -22, 92, 44, PINK, 8) + rect(-46, -22, 30, 44, BLUE, 8), 0, 0, 1, -12)
def scale(): return rect(-60, 4, 120, 40, '#6a7285', 8) + rect(-50, -14, 100, 18, STEEL, 4) + rect(-22, 14, 44, 16, '#cfe9d4', 3)
def cells(): return rect(-60, -22, 52, 44, '#d9b24a', 6) + rect(-8, -22, 52, 44, '#d9b24a', 6) + rect(44, -12, 10, 24, STEEL, 2) + rect(-52, -22, 14, 44, '#3b4255', 2) + rect(0, -22, 14, 44, '#3b4255', 2)
def bulb(): return circ(0, -14, 34, '#fff3a8') + rect(-18, 18, 36, 34, STEEL, 4) + thin(-18, 30, 18, 30) + thin(-18, 42, 18, 42)
def wire(): return path('M-62,20 C-30,-50 30,60 62,-20', 'none', 7) + circ(-62, 20, 8, RED) + circ(62, -20, 8, RED)
def marble(): return circ(-22, 12, 28, '#6fb7e6') + circ(26, -10, 28, '#e8593b') + dot(-30, 4, 6, WHITE)
def comb(): return rect(-64, -22, 128, 44, '#3b4a8a', 6) + ''.join(thin(x, 22, x, 44, 4) for x in range(-56, 60, 14))
def plank(): return g(rect(-72, -12, 144, 24, '#d9b07a', 3), 0, 0, 1, -12)
def tweezers(): return g(poly([(-62, -4), (50, -14), (50, -4), (-62, 4)], STEEL) + poly([(-62, 4), (50, 4), (50, 14), (-62, 10)], STEEL), 0, 0, 1, -10)
def envelope(): return rect(-58, -38, 116, 76, '#f0e4c0', 4) + path('M-58,-38 L0,6 L58,-38', 'none')
def bread(): return path('M-48,36 L-48,-8 Q-52,-38 -22,-38 Q0,-48 22,-38 Q52,-38 48,-8 L48,36 Z', '#d9a45a')
def plant(): return path('M-30,10 L30,10 L22,56 L-22,56 Z', '#c0623c') + thin(0, 10, 0, -30, 5) + el(-22, -26, 28, 14, GREEN, -25) + el(22, -34, 28, 14, GREEN, 25)
def pebbles(): return el(-30, 14, 26, 18, '#9a8f84', -15) + el(24, 8, 30, 20, '#b0a699', 10) + el(0, -16, 22, 15, '#8a8076', 25)
def soil(): return path('M-56,40 Q-44,-20 0,-30 Q44,-20 56,40 Z', '#6b4a2f') + dot(-18, 10, 4, '#4a301c') + dot(16, 0, 4, '#4a301c')
def bag(): return path('M-44,56 L-50,-20 L50,-20 L44,56 Z', '#e8f4fa') + path('M-50,-20 Q0,-44 50,-20', 'none')
def groundnut(): return el(-18, 4, 34, 22, '#d9b07a', -20) + el(26, 8, 34, 22, '#d9b07a', 15)
def stick(): return g(rect(-70, -5, 140, 10, '#8d6a3a', 5), 0, 0, 1, -30)
def brick(): return rect(-56, -26, 112, 52, '#c0623c', 4)
def holder(): return rect(-50, -18, 100, 36, '#3b4255', 6) + rect(-34, -10, 68, 20, '#d9b24a', 4)
def peppercorn(): return ''.join(dot(x, y, 12, '#2b2b2b') for x, y in ((-24, 6), (22, -4), (0, 24)))
def bhindi(): return g(el(0, 0, 66, 17, '#5aa13c') + poly([(-66, 0), (-76, -5), (-76, 5)], '#3f7a2a'), 0, 0, 1, -15)
def kadai(): return path('M-62,-14 Q-52,46 0,46 Q52,46 62,-14 Z', '#4a4f5c') + rect(-84, -22, 28, 10, '#4a4f5c', 3) + rect(56, -22, 28, 10, '#4a4f5c', 3)

EXTRA = [
    (r'wooden ice-cream|ice-cream stick|ice cream stick|broom|skewer|^stick|straight stick|sticks', stick, ''),
    (r'eraser', eraser, ''),
    (r'kitchen scale|scale that|weighing', scale, ''),
    (r'aa cell|aa cells|\bcells?\b', cells, ''),
    (r'holders?|battery', holder, ''),
    (r'bulb|torch lamp', bulb, ''),
    (r'wires?', wire, ''),
    (r'marbles?', marble, ''),
    (r'comb', comb, ''),
    (r'plank|board about|stiff board', plank, ''),
    (r'tweezers|tongs', tweezers, ''),
    (r'envelope', envelope, ''),
    (r'bread', bread, ''),
    (r'plant|cutting', plant, ''),
    (r'pebbles|clay pot', pebbles, ''),
    (r'soil', soil, ''),
    (r'zip bag|plastic bag|polythene|carry bag', bag, ''),
    (r'groundnut|peanut', groundnut, ''),
    (r'\bbrick', brick, ''),
    (r'peppercorn', peppercorn, ''),
    (r'bhindi', bhindi, ''),
    (r'kadai|tawa', kadai, ''),
    (r'pots? ', None, ''),
]
base.RULES[:0] = [r for r in EXTRA if r[1]]

def build(slots):
    out = {}
    for uid, key, brief in slots:
        m = re.search(r'everything for ".*?": (.*?)\. Bright', brief)
        if not m or not key.startswith('flow.'): continue
        r = base.kit(m.group(1).split(', '))
        if r and len(r[0]) >= 3 and r[1] >= .7:
            out[f'{uid}__{key}'] = wrap(base.layout(r[0][:8]))
    return out

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in build(base.read_slots(sys.argv[2])).items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
