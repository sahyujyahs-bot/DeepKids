"""Step pictures for "The lost letters" (sci.genetics.dna-and-rna.L5, a1).
python3 app/build/drawings_py/l5_lost_letters.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK
from l45_h4 import rect, T, RED

U, MSG = 'sci.genetics.dna-and-rna.L5', 'THEBIGCATSAWTHEHEN'
WHITE, GROUP, TEAL = '#ffffff', ('#cfe4f2', '#f9e0a2'), '#0f766e'

def big(x, y, s, size=34, col=INK): return T(x, y, s, 't').replace('class="t"', f'class="t" style="font-size:{size}px;fill:{col};stroke-width:0"')
def tile(x, y, c, w=76, f=WHITE, col=INK): return rect(x, y, w - 6, w, f, 10, f'style="stroke:{col}"') + big(x + (w - 6) / 2, y + w * .69, c, int(w * .56), col)
def rows(out=(), groups=False):  # the message in two lines of nine; letters taken out are lifted up in red
    b = ''
    for k, c in enumerate(MSG):
        r, i = divmod(k, 9)
        x, y = 40 + i * 78 + (i // 3 * 12 if groups else 0), 190 + r * 170
        gone = k in out
        b += tile(x, y - (62 if gone else 0), c, f=GROUP[(k // 3) % 2] if groups else WHITE, col=RED if gone else INK)
    return b
def line(y, label, left):  # what is left, read in threes
    b, x = big(400, y, label, 30, TEAL), 400 - (len(left) * 40 + (len(left) - 1) // 3 * 14) / 2
    for k, c in enumerate(left): b += tile(x + k * 40 + k // 3 * 14, y + 18, c, 40, GROUP[(k // 3) % 2])
    return b

out = {
    'flow.a1': rows({3}),
    'setup.a1.0': rows(),
    'setup.a1.1': rows(groups=True) + big(400, 130, 'Read three letters at a time'),
    'setup.a1.2': rows({3}) + big(400, 90, 'Take out 1 letter'),
    'setup.a1.3': rows({3, 4, 5}) + big(400, 90, 'Take out 3 letters'),
    'setup.a1.4': rows({4, 5, 6}) + big(400, 90, 'Take out 3 letters'),
    'setup.a1.5': line(150, '1 letter out', MSG[:3] + MSG[4:]) + line(290, '3 letters out', MSG[:3] + MSG[6:]) + line(430, '3 letters out', MSG[:4] + MSG[7:]),
}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{U}__{k}.svg'), 'w').write(wrap(v))
