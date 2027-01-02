"""People for story pictures in the flat set-up style: one figure, standing or sitting, with a face, hair and clothes.
from people_scene import person. The neck is at 0, 0; hands are two points measured from there."""
from insects_l3 import INK, circ, dot, el, line, g
from l45_h4 import rect, path
SKIN, HAIR = '#b9774a', '#2b1d16'
def person(x, y, s=1, col='#e8593b', hands=((-46, 70), (46, 70)), hair='short', sit=0, grown=False, mouth='smile', legs='#3b4260', skirt=None):
    """hair: short, plait, bun, grey. sit: 1 or -1 is sitting with the legs to the right or left. skirt: a colour for a skirt or a sari."""
    L = 150 if grown else 110; c = '#9a9aa2' if hair == 'grey' else HAIR; b = ''
    limb = lambda P, w, f: line(P, w + 7) + line(P, w, f'stroke="{f}"')
    if hair == 'plait': b += limb([(24, -34), (38, 10), (34, 52)], 10, c) + el(34, 58, 8, 6, '#d23c2a')
    if hair == 'bun': b += circ(0, -72, 16, c)
    y0 = L * .68
    if sit: b += ''.join(limb([(sit * a, y0), (sit * (62 + a), y0 + 4), (sit * (62 + a), y0 + 66)], 16, skirt or legs) + el(sit * (68 + a), y0 + 74, 15, 8, SKIN) for a in (-8, 10))
    elif skirt: b += ''.join(line([(a, y0), (a, y0 + 92)], 13) for a in (-12, 12)) + path(f'M-28,{y0 - 14} L-44,{y0 + 66} L44,{y0 + 66} L28,{y0 - 14}Z', skirt)
    else: b += ''.join(rect(a, y0 - 10, 19, 102, legs, 7) for a in (-22, 3))
    b += rect(-32, 0, 64, L * .74, col, 16)
    if skirt and grown: b += path(f'M-30,8 L-8,2 L32,{L * .6} L32,{L * .74} L8,{L * .74}Z', skirt)
    for (hx, hy), sx in zip(hands, (-25, 25)): b += limb([(sx, 18), ((sx + hx) / 2 + (6 if hx > sx else -6), (18 + hy) / 2 + 8), (hx, hy)], 13, SKIN) + circ(hx, hy, 10, SKIN)
    b += circ(0, -30, 31, SKIN) + path('M-33,-32 a33,33 0 0 1 66,0 q-20,-18 -34,-15 q-20,1 -32,15Z', c)
    m = {'smile': 'M-9,-15 q9,8 18,0', 'flat': 'M-8,-12 h16', 'sad': 'M-9,-10 q9,-8 18,0', 'o': 'M-5,-12 a5,6 0 1 0 10,0 a5,6 0 1 0 -10,0'}[mouth]
    return g(b + dot(-11, -27, 3.6) + dot(11, -27, 3.6) + path(m, w=3.2), x, y, s)
