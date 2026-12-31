"""Pictures for the cards on which way a DNA strand faces (sci.genetics.dna-and-rna.L5, expl.1 and expl.4).
python3 app/build/drawings_py/l5_two_strands.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, poly, INK
from l45_h4 import T, thin

U = 'sci.genetics.dna-and-rna.L5'
TEAL, ORANGE, OLD, BASES = '#0f766e', '#d9622b', '#4d4660', ('#e8593b', '#4aa3df', '#7ab648', '#f6c744')

def big(x, y, s, size=30, col=INK, a='middle'): return T(x, y, s, 't', a).replace('class="t"', f'class="t" style="font-size:{size}px;fill:{col};stroke-width:0"')
def link(x, y, up, f):  # one link of a strand: a block with a pointed front and a notched back
    p = [(-34, 34), (-34, -14), (0, -42), (34, -14), (34, 34), (0, 6)]
    return poly([(x + a, y + (b if up else -b)) for a, b in p], f)
def ladder():
    b = ''
    for k in range(5):
        y, c = 170 + k * 66, BASES[k % 4]
        b += thin(284, y, 400, y, c, 14) + thin(400, y, 516, y, BASES[(k % 4) ^ 1], 14)
        b += link(250, y, True, '#8fd0c6') + link(550, y, False, '#f7b894')
    for x, top, bot, col in ((250, 'front', 'back', TEAL), (550, 'back', 'front', ORANGE)):
        b += big(x, 104, top, 34, col) + big(x, 520, bot, 34, col)
    return b + big(120, 310, 'faces', 30, TEAL) + big(120, 346, 'up', 30, TEAL) + big(680, 310, 'faces', 30, ORANGE) + big(680, 346, 'down', 30, ORANGE)
def old(d): return f'<path d="{d}" fill="none" stroke="{OLD}" stroke-width="14" stroke-linecap="round"/>'
def arrow(x1, x2, y, col):
    s = 1 if x2 > x1 else -1
    return thin(x1, y, x2 - s * 20, y, col, 12) + f'<polygon points="{x2},{y} {x2 - s * 30},{y - 20} {x2 - s * 30},{y + 20}" fill="{col}"/>'
def fork():
    b = old('M40,170 L460,170 L570,290 L765,290') + old('M40,450 L460,450 L570,330 L765,330')
    b += ''.join(thin(x, 297, x, 323, BASES[k % 4], 8) for k, x in enumerate(range(600, 760, 36)))
    b += arrow(60, 470, 212, TEAL) + ''.join(arrow(x + 115, x, 408, ORANGE) for x in (60, 200, 340))
    b += big(250, 262, 'one long piece', 30, TEAL) + big(250, 374, 'many short pieces', 30, ORANGE)
    b += big(40, 140, 'old strand', 24, OLD, 'start') + big(40, 492, 'old strand', 24, OLD, 'start')
    return b + arrow(610, 750, 215, INK) + big(660, 180, 'the zip opens', 28)

out = {'expl.1': ladder(), 'expl.4': fork()}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{U}__{k}.svg'), 'w').write(wrap(v))
