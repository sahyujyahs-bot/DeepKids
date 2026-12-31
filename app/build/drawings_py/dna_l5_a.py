"""DNA and RNA L5, the copying cards (expl.0 to expl.7, without expl.4): every idea drawn and named.
python3 app/build/drawings_py/dna_l5_a.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, poly, arrow, curve, INK
from l45_h4 import rect, path, thin, T, title, RED, GREEN, YEL, ORG, PINK
from l45_h112 import DNA, BASE, PAIR, DARK, LIGHT, FIVE, THREE, tube, chromosome

out = {}
def put(key, body): out[f'{DNA}__{key}'] = wrap(body)

TEAL, MID, GENE = '#3bb6a6', '#8b83b3', '#c9a8e8'
def num(x, y, n): return circ(x, y, 17, '#fff') + T(x, y + 7, str(n))
def step(x, y, n, s): return num(x, y - 7, n) + T(x + 28, y, s, 's', 'start')
def tile(x, y, ch, w=40, h=34, rot=0, dash=False):
    box = rect(x - w / 2, y, w, h, BASE[ch], 7, 'stroke-dasharray="5 5"' if dash else '')
    b = box + f'<text x="{x}" y="{y + h / 2 + 7}" text-anchor="middle" style="font:700 20px sans-serif;fill:{INK}">{ch}</text>'
    return f'<g transform="rotate({rot} {x} {y + h / 2})">{b}</g>' if rot else b
def slot(x, y, w=40, h=34): return rect(x - w / 2, y, w, h, '#fffdf5', 7, 'stroke-dasharray="6 6"')
def rail(xs, i0, i1, y, col, w=40, h=10): return rect(xs[i0] - w / 2 - 3, y, xs[i1] - xs[i0] + w + 6, h, col, 5)
def duplex(xs, y0, old, new, rails, w=40, h=34, flip=False, bonds=True):
    """An old strand (dark rail) with the letters of a new strand paired on. new: a letter or a space for each place;
    rails: (first, last, colour) for each stretch of the new strand's rail. flip puts the old strand on top."""
    ro, to, tn, rn = (y0 + 2 * h + 22, y0 + h + 20, y0 + 12, y0) if not flip else (y0, y0 + 14, y0 + h + 22, y0 + 2 * h + 24)
    b = rail(xs, 0, len(old) - 1, ro, DARK, w, 12) + ''.join(rail(xs, i0, i1, rn, c, w) for i0, i1, c in rails)
    for i, c in enumerate(old): b += tile(xs[i], to, c, w, h)
    for i, c in enumerate(new):
        if c != ' ':
            b += tile(xs[i], tn, c, w, h)
            if bonds: b += thin(xs[i], min(to, tn) + h + 1, xs[i], max(to, tn) - 1, INK, 4)
    return b
def blob(cx, y, w, h, col): return rect(cx - w / 2, y, w, h, col, min(w, h) / 2.4)
def sarrow(x1, y1, x2, y2, col=INK):
    L = math.dist((x1, y1), (x2, y2)); ux, uy = (x2 - x1) / L, (y2 - y1) / L; hx, hy = x2 - ux * 16, y2 - uy * 16
    return thin(x1, y1, hx, hy, col, 5) + f'<polygon points="{x2},{y2} {hx - uy * 9},{hy + ux * 9} {hx + uy * 9},{hy - ux * 9}" fill="{col}"/>'
def swatch(x, y, col, s): return rect(x, y - 16, 44, 16, col, 6) + T(x + 56, y, s, 's', 'start')

# expl.0: Meselson and Stahl
def mini(cx, y, left, right):
    return ''.join(thin(cx - 12, y + 12 + k * 20, cx + 12, y + 12 + k * 20, '#8f8f98', 5) for k in range(4)) + rect(cx - 20, y, 11, 84, left, 5) + rect(cx + 9, y, 11, 84, right, 5)
b = title('The test: each new DNA keeps one old strand')
COLS = ((130, 'Start', ((0, DARK, DARK),), ((432, DARK, 'Heavy'),)),
        (385, 'After 1 copying', ((-32, DARK, LIGHT), (32, LIGHT, DARK)), ((362, MID, 'Midway'),)),
        (640, 'After 2 copyings', ((-93, DARK, LIGHT), (-31, LIGHT, LIGHT), (31, LIGHT, LIGHT), (93, LIGHT, DARK)), ((362, MID, 'Midway'), (292, LIGHT, 'Light'))))
for k, (x, name, ladders, bands) in enumerate(COLS):
    b += step(x - 100 + (30 if k == 0 else 0), 100, k + 1, name) + ''.join(mini(x + dx, 118, l, r) for dx, l, r in ladders) + tube(x, 222, 270, 90)
    for y, c, word in bands: b += rect(x - 40, y, 80, 30, c, 8) + T(x + 58, y + 23, word, 's', 'start')
b += arrow(48, 250, 48, 478) + T(28, 530, 'Heavier DNA sinks lower in the tube', 's', 'start')
put('expl.0', b + swatch(60, 578, DARK, 'Old heavy strand') + swatch(430, 578, LIGHT, 'New light strand'))

# expl.1: the two strands run opposite ways
def link(x, y, d): return poly([(x - 38 * d, y - 18), (x + 22 * d, y - 18), (x + 40 * d, y), (x + 22 * d, y + 18), (x - 38 * d, y + 18), (x - 22 * d, y)], MID)
def white_arrow(x, y, d): return f'<path d="M{x - 40 * d},{y} H{x + 18 * d}" stroke="#fff" stroke-width="7" stroke-linecap="round"/><polygon points="{x + 42 * d},{y} {x + 16 * d},{y - 13} {x + 16 * d},{y + 13}" fill="#fff"/>'
def car(x, y, col, d): return rect(x - 42, y - 19, 84, 38, col, 12) + rect(x + (4 if d > 0 else -26), y - 13, 22, 26, '#dff1fb', 5)
b = title('The two strands run opposite ways')
xs = [160 + i * 80 for i in range(7)]
for i, c in enumerate('ATGCCGA'):
    b += link(xs[i], 150, 1) + link(xs[i], 302, -1) + tile(xs[i], 172, c, 50, 44) + tile(xs[i], 236, PAIR[c], 50, 44) + thin(xs[i], 217, xs[i], 235, INK, 4)
b += T(62, 159, FIVE + ' end', 't') + T(740, 159, THREE + ' end', 't') + T(62, 311, THREE + ' end', 't') + T(740, 311, FIVE + ' end', 't')
b += T(370, 110, f'This strand runs {FIVE} to {THREE} this way') + arrow(600, 103, 690, 103)
b += T(440, 352, f'The partner runs {FIVE} to {THREE} the other way') + arrow(205, 345, 115, 345)
b += T(400, 392, 'In between: A pairs with T, G pairs with C')
b += rect(150, 420, 500, 120, '#6a6a74', 10) + ''.join(thin(x, 480, x + 30, 480, '#fff', 5) for x in range(175, 630, 60))
b += car(250, 450, ORG, 1) + white_arrow(370, 450, 1) + car(550, 510, TEAL, -1) + white_arrow(430, 510, -1)
put('expl.1', b + T(400, 580, 'Like a two-lane road: each side goes one way'))

# expl.2: a team of enzymes, many origins
BUBBLES = ((150, 90), (400, 150), (640, 80))
b = title('A team of enzymes copies DNA from many starts') + step(40, 106, 1, 'The ladder opens at thousands of origins (start places)')
edges = [40] + [e for cx, w in BUBBLES for e in (cx - w / 2, cx + w / 2)] + [760]
for k in range(0, len(edges), 2):
    for y in (152, 176): b += thin(edges[k], y, edges[k + 1], y, DARK, 8)
for cx, w in BUBBLES:
    b += path(f'M{cx - w / 2},152 Q{cx},92 {cx + w / 2},152 M{cx - w / 2},176 Q{cx},236 {cx + w / 2},176', 'none', 8, DARK)
    b += sarrow(cx - w / 2 + 6, 218, cx - w / 2 - 34, 218) + sarrow(cx + w / 2 - 6, 218, cx + w / 2 + 34, 218)
b += T(400, 258, 'Each bubble grows both ways') + step(40, 304, 2, 'Inside one bubble: two teams work outwards')
for x0 in (30, 650):
    b += ''.join(thin(x, 410, x, 430, BASE['ATGC'[i]], 8) for i, x in enumerate(range(x0 + 18, x0 + 120, 28))) + thin(x0, 406, x0 + 120, 406, DARK, 10) + thin(x0, 434, x0 + 120, 434, DARK, 10)
b += path('M150,406 C230,406 230,335 310,335 H490 C570,335 570,406 650,406 M150,434 C230,434 230,525 310,525 H490 C570,525 570,434 650,434', 'none', 10, DARK)
xs = [332 + i * 45 for i in range(4)]
for cx in (296, 504): b += blob(cx, 362, 52, 52, ORG) + blob(cx, 446, 52, 52, ORG)
for i, c in enumerate('TGCA'):
    b += tile(xs[i], 341, c, 38, 28) + tile(xs[i], 373, PAIR[c], 38, 28) + tile(xs[i], 491, PAIR[c], 38, 28) + tile(xs[i], 459, c, 38, 28)
b += rail(xs, 0, 3, 402, LIGHT, 38) + rail(xs, 0, 3, 448, LIGHT, 38) + T(400, 438, 'New strands')
b += poly([(112, 420), (172, 388), (172, 452)], PINK) + poly([(688, 420), (628, 388), (628, 452)], PINK)
b += T(104, 346, 'Helicase', 't') + T(104, 374, 'opens the ladder') + T(690, 360, 'Helicase', 't')
b += arrow(150, 482, 60, 482) + T(100, 516, 'Team goes') + T(100, 542, 'this way') + arrow(650, 482, 740, 482) + T(700, 516, 'Team goes') + T(700, 542, 'this way')
put('expl.2', b + circ(180, 572, 13, ORG) + T(204, 580, 'DNA polymerase builds each new strand', 's', 'start'))

# expl.3: polymerase needs a primer and builds one way
OLD = 'TACGATCGGATC'
xs = [130 + i * 50 for i in range(12)]
b = title('Polymerase needs a starter and builds one way') + step(40, 96, 1, 'Primase lays a short RNA starter, called a primer')
b += blob(xs[3] + 8, 98, 84, 124, TEAL) + duplex(xs, 112, OLD, 'AUGC', ((0, 3, PINK),)) + T(340, 146, 'Primase', 's', 'start') + T(590, 146, 'Old DNA strand')
b += step(40, 246, 2, 'DNA polymerase adds DNA letters to the primer, one by one')
b += blob(455, 250, 120, 126, ORG) + duplex(xs, 264, OLD, 'AUGCTAG', ((0, 3, PINK), (4, 6, LIGHT))) + slot(xs[7], 276)
b += tile(600, 268, 'C') + sarrow(576, 286, xs[7] + 26, 292) + T(632, 293, 'Next letter', 's', 'start')
b += T(455, 400, 'DNA polymerase') + T(130, 430, 'The new strand grows this way only', 's', 'start') + arrow(530, 423, 650, 423)
b += step(40, 466, 3, 'Later the RNA primer is swapped for DNA (U becomes T)')
b += duplex(xs, 480, OLD, 'ATGCTAGCCTAG', ((0, 11, LIGHT),)) + rect(xs[0] - 27, 472, 204, 58, 'none', 10, 'stroke-dasharray="7 7"')
put('expl.3', b)

# expl.5: proofreading
xs = [70 + i * 56 for i in range(6)]
def proof(y0, new, shift=0): return blob(xs[3] - shift, y0 - 22, 96, 138, ORG) + duplex(xs, y0, 'GACTGA', new, ((0, len(new.rstrip()) - 1, LIGHT),), 44, 38)
def cross(x, y): return thin(x - 11, y - 11, x + 11, y + 11, RED, 7) + thin(x - 11, y + 11, x + 11, y - 11, RED, 7)
def said(y, n, one, two): return num(432, y + 43, n) + T(462, y + 37, one, 's', 'start') + T(462, y + 65, two, 's', 'start')
b = title('Proofreading: wrong letter out, right letter in')
b += proof(126, 'CTG') + tile(xs[3] + 5, 132, 'G', 44, 38, 14) + cross(xs[3] + 50, 150) + T(xs[3], 94, 'DNA polymerase') + said(126, 1, 'A wrong letter goes in:', 'G does not fit with T')
b += proof(286, 'CTG', 18) + slot(xs[3], 298, 44, 38) + tile(338, 262, 'G', 44, 38, 24) + sarrow(266, 302, 306, 286) + cross(384, 270)
b += said(286, 2, 'Polymerase steps back and', 'cuts the wrong letter off')
b += proof(446, 'CTGA') + path(f'M{xs[3] + 32},476 l10,11 l18,-24', 'none', 7, '#3f7d35') + said(446, 3, 'The right letter goes in:', 'A pairs with T')
put('expl.5', b + T(400, 593, 'After all the checks: about 1 slip in 100 crore letters'))

# expl.6: telomeres
b = title('Telomeres: caps on the chromosome tips') + chromosome(120, 205, .62) + T(120, 322, 'Chromosome')
b += thin(172, 122, 228, 108, INK, 3) + T(236, 116, 'Telomere: the cap on each tip', 's', 'start')
xs = [262 + i * 38 for i in range(12)]
for i, c in enumerate('TTAGGGTTAGGG'): b += tile(xs[i], 140, c, 34, 34)
for k in (0, 6): b += f'<path d="M{xs[k] - 17},182 v10 H{xs[k + 5] + 17} v-10" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>' + T((xs[k] + xs[k + 5]) / 2, 220, 'one repeat')
b += ''.join(circ(712 + k * 22, 158, 5, INK) for k in range(3)) + T(505, 262, 'The cap is TTAGGG, repeated thousands of times')
def cap_bar(y, n, ghost=0, new=0):
    b = rect(422, y, 236, 34, GENE, 4) + T(540, y + 25, 'Genes')
    for side in (-1, 1):
        for k in range(n + ghost):
            x = (422 - 34 * (k + 1)) if side < 0 else (658 + 34 * k)
            b += rect(x, y, 34, 34, YEL if k < n else '#fffdf5', 4, '' if k < n else 'stroke-dasharray="5 5"')
            if n - new <= k < n: b += thin(x + 9, y + 17, x + 25, y + 17, INK, 4) + thin(x + 17, y + 9, x + 17, y + 25, INK, 4)
    return b
b += T(371, 352, 'Cap') + T(709, 352, 'Cap')
b += step(34, 388, 1, 'Before copying') + cap_bar(362, 3)
b += step(34, 452, 2, 'After many copyings:') + T(62, 478, 'the caps are shorter', 's', 'start') + cap_bar(437, 1, 2)
b += step(34, 527, 3, 'Telomerase adds') + T(62, 553, 'repeats back', 's', 'start') + cap_bar(512, 2, 0, 1)
put('expl.6', b + blob(748, 503, 52, 52, TEAL) + blob(332, 503, 52, 52, TEAL) + T(334, 584, 'Telomerase') + T(724, 584, 'Telomerase') + T(540, 584, 'Genes stay whole'))

# expl.7: PCR
def thermo(x, y, level, word):
    return rect(x - 9, y, 18, 120, '#fff', 9) + thin(x, y + 128, x, y + 112 - level * 100, RED, 9) + circ(x, y + 132, 16, RED) + T(x, y + 180, word)
TOP, BOT = 'GATCA', 'CTAGT'
b = title('PCR: copying DNA in a tube, round after round')
PCR = (('Heat: the two', 'strands part', .95, 'Hot', '     ', '     ', (), ()), ('Cool: primers', 'settle on', .3, 'Cool', '   GT', 'GA   ', ((3, 4, PINK),), ((0, 1, PINK),)),
       ('Polymerase builds', 'from each primer', .6, 'Warm', '  AGT', 'GAT  ', ((3, 4, PINK), (2, 2, LIGHT)), ((0, 1, PINK), (2, 2, LIGHT))))
for k, (one, two, level, word, top_new, bot_new, rails_t, rails_b) in enumerate(PCR):
    x0 = 8 + k * 266; xs = [x0 + 86 + i * 36 for i in range(5)]; mid = xs[2]
    b += num(x0 + 24, 96, k + 1) + T(x0 + 50, 100, one, 's', 'start') + T(x0 + 50, 126, two, 's', 'start') + thermo(x0 + 26, 160, level, word)
    if k == 2: b += blob(xs[2] - 19, 190, 74, 66, ORG) + blob(xs[2] + 19, 284, 74, 66, ORG)
    b += duplex(xs, 146, TOP, top_new, rails_t, 32, 30, True) + duplex(xs, 296, BOT, bot_new, rails_b, 32, 30)
    b += T(mid, 278, ('Two old strands', 'Primer', 'Polymerase')[k], 's' if k != 1 else 't')
    if k == 1: b += thin(mid + 16, 256, xs[3] + 8, 246, INK, 3) + thin(mid - 16, 285, xs[1] - 8, 295, INK, 3)
b += thin(40, 408, 760, 408, INK, 3) + T(400, 446, 'Every round doubles the copies', 't')
def copies(cx, n):
    b = ''
    for i in range(n):
        x, y = cx - (min(n, 4) - 1) * 14 + (i % 4) * 28, 486 + (i // 4) * 30 - (15 if n > 4 else 0)
        b += thin(x - 9, y - 5, x + 9, y - 5, DARK, 7) + thin(x - 9, y + 5, x + 9, y + 5, MID, 7)
    return b + T(cx, 548, str(n), 't')
for k, n in enumerate((1, 2, 4, 8)): b += copies(110 + k * 190, n) + (arrow(110 + k * 190 + 70, 490, 110 + k * 190 + 118, 490) if k < 3 else '')
put('expl.7', b + T(400, 588, 'After 30 rounds: about 100 crore copies'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
