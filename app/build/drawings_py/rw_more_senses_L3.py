"""The pictures of sci.senses.more-senses.L3: the opening, the cards, flashcards, steps, things needed and two worksheet drawings.
python3 app/build/drawings_py/rw_more_senses_L3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. All through: yellow is a nerve or receptor, blue is liquid, red arrows are movement or heat."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big
O = sys.argv[1]
RED, WAT, DEEP, SKIN, WOOD, STEEL, YEL, PAPER, PINK, PUR, ORA, JEANS, HAIR, GREY, TEAL = '#d23c2a', '#8cc8ec', '#2456b8', '#b87a50', '#e0a95a', '#c9d1da', '#f6c020', '#ffffff', '#f3a0b4', '#9a7bd0', '#f08c3a', '#5b6db0', '#2b2233', '#8a90a0', '#3aa79a'
def save(k, *b): open(f'{O}/{k}.svg', 'w').write(wrap(''.join(b)))
def ar(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 2.6 * w * math.cos(a), y2 - 2.6 * w * math.sin(a); px, py = 1.7 * w * math.sin(a), -1.7 * w * math.cos(a)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx + px:.0f},{by + py:.0f} {bx - px:.0f},{by - py:.0f}" fill="{col}"/>'
def arc(cx, cy, r, a0, a1, col=RED, w=7, ry=None):  # curved arrow, degrees, clockwise when a1 > a0
    ry = ry or r; n = 24; P = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in P[:-2])}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + ar(*P[-4], *P[-1], col, w)
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6)
def L(x, y, s, size=26, a='middle', col=INK): return ''.join(big(x, y + i * (size + 5), t, size, col, a) for i, t in enumerate(s.split('|')))
def head(s, size=32): return big(400, 54, s, size)
def foot(s, size=27): return big(400, 572, s, size)
def fill(x, y, w, h, f, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{op}"/>'
def panel(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 16)
def limb(pts, col, w=26):
    p = " ".join(f"{x},{y}" for x, y in pts); s = '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
    return s % (p, INK, w + 7) + s % (p, col, w)
def nerve(pts, w=6): p = " ".join(f"{x},{y}" for x, y in pts); return f'<polyline points="{p}" fill="none" stroke="{INK}" stroke-width="{w + 4}" stroke-linejoin="round" stroke-linecap="round"/><polyline points="{p}" fill="none" stroke="{YEL}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def brain(x, y, s=1): return g(path('M-34,10 Q-44,-14 -22,-22 Q-8,-38 10,-28 Q36,-28 36,-4 Q40,18 16,18 L-16,20 Q-30,22 -34,10Z', PINK, 3) + path('M-20,-4 q10,-12 18,0 t18,0', w=3), x, y, s)
def face(x, y, s=1, eyes='open', mouth='smile', hair=True):
    b = circ(0, 0, 46, SKIN)
    if hair: b = circ(40, -12, 19, HAIR) + b + path('M-47,-6 Q-46,-52 0,-52 Q46,-52 47,-6 Q24,-26 0,-26 Q-24,-26 -47,-6Z', HAIR)
    for k in (-17, 17): b += dot(k, 2, 5) if eyes == 'open' else path(f'M{k - 9},2 q9,8 18,0', w=4)
    b += path({'smile': 'M-13,20 q13,12 26,0', 'flat': 'M-11,24 h22', 'sad': 'M-13,28 q13,-11 26,0', 'o': 'M-7,24 a7,8 0 1 0 14,0 a7,8 0 1 0 -14,0'}[mouth], HAIR if mouth == 'o' else 'none', 4)
    return g(b, x, y, s)
def kid(x, y, s=1, arms=None, legs=None, eyes='open', mouth='smile', top=ORA, rot=0):
    """origin at the neck; arms and legs are lists of points from the shoulder or hip"""
    arms = arms or [[(-46, 24), (-62, 78), (-58, 128)], [(46, 24), (62, 78), (58, 128)]]; legs = legs or [[(-20, 130), (-22, 250)], [(20, 130), (22, 250)]]
    b = ''.join(limb(p, JEANS, 30) + el(p[-1][0] + (-6 if p[-1][0] < 0 else 6), p[-1][1] + 12, 22, 11, HAIR) for p in legs) + rect(-16, -14, 32, 30, SKIN, 6) + rect(-46, 4, 92, 136, top, 24)
    for p in arms: b += limb(p, top, 24) + circ(p[-1][0], p[-1][1], 14, SKIN)
    return g(b + face(0, -50, 1, eyes, mouth), x, y, s, rot)
SIT = [[(-20, 130), (-70, 160), (20, 176)], [(20, 130), (70, 160), (-20, 178)]]
def cube(x, y, s=1): return g(poly([(-34, -18), (0, -34), (34, -18), (34, 22), (0, 40), (-34, 22)], '#cdeafa') + line([(-34, -18), (0, -2), (34, -18)], 3) + line([(0, -2), (0, 40)], 3), x, y, s)
def plate(x, y, s=1): return g(el(0, 0, 105, 40, STEEL) + el(0, -3, 76, 25, '#e6ebf0'), x, y, s)
def board(x, y, s=1): return g(poly([(-80, -34), (110, -34), (80, 34), (-110, 34)], WOOD) + poly([(-110, 34), (80, 34), (80, 50), (-110, 50)], '#b87f3a') + line([(-70, -10), (60, -10)], 2) + line([(-80, 12), (40, 12)], 2), x, y, s)
def clock(x, y, s=1): return g(circ(0, 0, 62, PAPER) + ''.join(thin(52 * math.sin(k * math.pi / 6), -52 * math.cos(k * math.pi / 6), 44 * math.sin(k * math.pi / 6), -44 * math.cos(k * math.pi / 6)) for k in range(12)) + thin(0, 0, 0, -40, INK, 6) + thin(0, 0, 26, 12, INK, 6) + dot(0, 0, 6), x, y, s)
def cloth(x, y, s=1, f='#f2b8c6'): return g(rect(-70, -40, 140, 80, f, 10) + line([(-70, -12), (70, -12)], 3) + line([(-70, 16), (70, 16)], 3), x, y, s)
def lid(x, y, s=1): return g(el(0, 10, 100, 40, '#dfe4ea') + el(0, 4, 64, 22, '#eef1f5') + el(0, -10, 16, 12, GREY), x, y, s)
def parrow(x, y, s=1): return g(poly([(-26, -26), (26, -26), (26, 26), (-26, 26)], PAPER) + ar(0, 20, 0, -20, RED, 5), x, y, s)
def bowl(x, y, s=1, arrow=False): return g(path('M-100,-20 Q-90,70 -30,72 L30,72 Q90,70 100,-20Z', STEEL) + el(0, -20, 100, 32, '#e6ebf0') + el(0, -14, 86, 24, WAT) + (g(parrow(0, 0), 0, -14, .5) if arrow else ''), x, y, s)
def mat(x, y, s=1): return g(poly([(-90, -34), (110, -34), (90, 34), (-110, 34)], TEAL) + poly([(-68, -20), (84, -20), (68, 20), (-84, 20)], '#f4d27a'), x, y, s)
def door(x, y, s=1): return g(rect(-70, -100, 140, 200, '#fffaf0', 2) + rect(-84, -100, 18, 200, WOOD, 2) + rect(66, -100, 18, 200, WOOD, 2) + rect(-84, -114, 168, 18, WOOD, 2), x, y, s)
def sweet(x, y, s=1): return g(poly([(-38, 0), (-74, -24), (-74, 24)], '#fff') + poly([(38, 0), (74, -24), (74, 24)], '#fff') + circ(0, 0, 42, PAPER) + path('M0,-42 Q-26,-10 0,0 Q26,10 0,42', w=9, col=RED) + path('M-42,0 Q-10,26 0,0 Q10,-26 42,0', w=9, col=RED) + f'<circle class="o n" cx="0" cy="0" r="42"/>', x, y, s)
def glass(x, y, s=1): return g(poly([(-36, -60), (36, -60), (28, 60), (-28, 60)], PAPER) + poly([(-33, -24), (33, -24), (27, 57), (-27, 57)], WAT), x, y, s)
def pen(x, y, s=1, f=TEAL): return g(rect(-70, -12, 110, 24, f, 6) + rect(-70, -12, 40, 24, '#237a70' if f == TEAL else PINK, 6) + poly([(40, -12), (70, 0), (40, 12)], '#f7e2bd') + dot(66, 0, 5), x, y, s, -18)
def key(x, y, s=1): return g(circ(-46, 0, 28, STEEL) + circ(-46, 0, 11, '#fff6e0') + rect(-20, -7, 92, 14, STEEL, 3) + rect(44, 5, 10, 18, STEEL, 1) + rect(60, 5, 10, 14, STEEL, 1), x, y, s, -20)
def cup(x, y, s=1): return g(path('M-56,-44 L-44,56 L44,56 L56,-44Z', PAPER) + el(0, -44, 56, 18, WAT) + cube(-20, -48, .45) + cube(20, -44, .45), x, y, s)
def gridp(x, y, s=1, blue=()): return g(rect(-64, -64, 128, 128, PAPER, 4) + ''.join(rect(-48 + 24 * c, -48 + 24 * r, 24, 24, '#7db4ea' if (r, c) in blue else PAPER, 0) for r in range(4) for c in range(4)), x, y, s)
def bucket(x, y, s=1): return g(path('M-90,-40 L-66,70 L66,70 L90,-40Z', '#5f9be0') + el(0, -40, 90, 28, '#dff0fb') + el(0, -32, 76, 20, WAT), x, y, s)
def spoon(x, y, s=1): return g(rect(-20, -6, 110, 12, STEEL, 6) + el(-46, 0, 34, 20, STEEL), x, y, s, -20)
def phone(x, y, s=1, t='00:00'): return g(rect(-44, -74, 88, 148, HAIR, 14) + rect(-36, -58, 72, 112, '#dff0fb', 4) + big(0, 6, t, 24), x, y, s)
def dots(x, y, s=1): return g(''.join(rect(-50 + 9 * k, -50 + 9 * k, 80, 80, PAPER, 3) for k in range(4)) + dot(17, 17, 9), x, y, s)
def ruler(x, y, s=1): return g(rect(-90, -20, 180, 40, '#f4d27a', 4) + ''.join(thin(-80 + 16 * k, -18, -80 + 16 * k, -4 if k % 5 else 4) for k in range(11)), x, y, s, -10)
def chair(x, y, s=1): return g(rect(-46, -90, 12, 180, WOOD, 3) + rect(34, 0, 12, 90, WOOD, 3) + rect(-50, -6, 100, 16, WOOD, 4) + rect(-44, -84, 18, 60, '#b87f3a', 3), x, y, s)
def note(x, y, s=1): return g(rect(-60, -76, 120, 152, '#5f9be0', 8) + rect(-42, -50, 84, 34, PAPER, 4) + rect(-60, -76, 16, 152, DEEP, 4), x, y, s)
def mirror(x, y, s=1): return g(rect(-9, 30, 18, 62, '#8a4f2a', 8) + circ(0, -16, 52, '#8a4f2a') + circ(0, -16, 40, '#dff0fb') + thin(-18, -6, 10, -34, '#ffffff', 7), x, y, s)
def cardb(x, y, s=1): return g(poly([(-80, -40), (70, -50), (84, 44), (-70, 52)], '#c99a62') + line([(-76, 6), (78, -2)], 2), x, y, s)
def chap(x, y, s=1): return ''.join(g(path('M-30,70 Q-44,0 -30,-50 Q0,-86 30,-50 Q44,0 28,70 Q0,88 -30,70Z', '#f4d27a') + path('M-30,4 L0,-44 L30,4', w=12, col=TEAL), x + k * 46 * s, y, s * .8) for k in (-1, 1))
def marble(x, y, s=1): return g(circ(0, 0, 32, '#4f8fe0') + path('M-18,-6 Q0,-24 16,4', w=6, col='#ffffff'), x, y, s)
def cotton(x, y, s=1): return g(''.join(f'<circle cx="{a}" cy="{b}" r="30" fill="#fff" stroke="{INK}" stroke-width="4"/>' for a, b in ((-34, 10), (34, 10), (0, -18))) + ''.join(dot(a, b, 27, '#ffffff') for a, b in ((-34, 10), (34, 10), (0, -18), (0, 12))), x, y, s)
def bell(x, y, s=1): return g(circ(0, 0, 24, YEL) + line([(-16, 6), (16, 6)], 4) + dot(0, 12, 5) + circ(0, -28, 6, '#fff6e0'), x, y, s)
def bells(x, y, s=1): return bell(x - 44 * s, y, s) + bell(x + 44 * s, y, s) + bell(x, y - 34 * s, s)
def foil(x, y, s=1): return g(poly([(-60, -40), (-20, -50), (20, -38), (62, -46), (54, 10), (64, 44), (10, 38), (-30, 48), (-64, 34), (-52, 0)], '#dfe4ea') + line([(-40, -20), (-10, 10), (-30, 30)], 3) + line([(20, -24), (34, 6), (14, 24)], 3), x, y, s)
def tape(x, y, s=1): return g(circ(0, 0, 46, '#f7e2bd') + circ(0, 0, 24, '#fff6e0') + poly([(32, 34), (78, 40), (76, 54), (22, 44)], '#f7e2bd'), x, y, s)
def paperp(x, y, s=1): return g(rect(-60, -66, 100, 132, PAPER, 3), x, y, s) + pen(x + 24 * s, y + 20 * s, .8 * s, YEL)
def steelbox(x, y, s=1): return g(path('M-84,-20 L-84,30 Q0,76 84,30 L84,-20Z', STEEL) + el(0, -20, 84, 30, '#e6ebf0') + el(0, -14, 70, 22, '#aeb8c4'), x, y, s)
def pillow_ice(x, y, s=1): return cube(x - 44 * s, y, s) + cube(x + 44 * s, y, s)
# ---- things needed
def needs(k, *it):
    n = len(it); rows = [n] if n <= 3 else [(n + 1) // 2, n // 2]; b = head('What you need', 32); H = 490 / len(rows)
    for r, c in enumerate(rows):
        for i in range(c):
            f, t = it[sum(rows[:r]) + i]; W = 800 / c; x = W * (i + .5); y = 80 + H * r
            b += f(x, y + H * .42, 1 if c < 4 else .82) + L(x, y + H - (40 if '|' in t else 20), t, 24)
    save('flow.' + k, b)
needs('e1', (plate, 'steel plate'), (board, 'wooden board'), (pillow_ice, '2 ice cubes'), (clock, 'clock'), (cloth, 'cloth to wipe up'), (lid, 'aluminium lid|(if you have one)'))
needs('e2', (dots, '10 papers with a dot'), (lambda x, y, s: pen(x, y, s, YEL), 'blunt pencil'), (ruler, 'ruler'), (cloth, 'cloth for the eyes'))
needs('e3', (mat, 'mat in a clear space'), (chair, 'chair, or the floor'), (phone, 'stopwatch'))
needs('a1', (bowl, 'steel bowl, half full of water'), (parrow, 'small paper arrow'), (plate, 'steel plate'), (mat, 'mat on the floor'))
needs('a2', (lambda x, y, s: door(x, y, 1.3), 'a doorway'), (clock, 'clock that shows seconds'))
needs('a3', (sweet, 'peppermint sweet'), (glass, 'glass of drinking water'))
needs('a4', (pen, 'washable sketch pen'), (key, 'steel key'), (cup, 'cup of ice water'), (cloth, 'dry cloth'), (gridp, 'paper with 16 squares'))
needs('a5', (bucket, 'bucket, half full'), (spoon, 'steel spoon'), (lambda x, y, s: cloth(x, y, s, '#bfe0c8'), 'towel'))
needs('p1', (note, 'notebook'), (lambda x, y, s: pen(x, y, s, YEL), 'pencil'))
needs('c1', (paperp, 'paper, pencils'), (mirror, 'hand mirror'), (cardb, 'cardboard'), (chap, 'old chappals'), (cloth, 'cloth'), (cotton, 'cotton wool'), (tape, 'tape'))
needs('c2', (steelbox, 'round steel box'), (marble, 'marble'), (lambda x, y, s: g(rect(-50, -60, 100, 120, PAPER, 3), x, y, s), 'paper'), (tape, 'tape'), (cotton, 'cotton wool'), (bells, 'small bells'), (foil, 'bits of foil'))
# ---- opening
room = fill(0, 0, 800, 430, '#dfeaf5') + fill(0, 430, 800, 170, '#e3c592') + thin(0, 430, 800, 430, INK, 4)
save('hook', g(fill(-200, -200, 1300, 630, '#dfeaf5') + fill(-200, 430, 1300, 400, '#e3c592') + thin(-200, 430, 1100, 430, INK, 4) + rect(90, 170, 130, 130, '#bfe3fa') + line([(155, 170), (155, 300)]) + line([(90, 235), (220, 235)]) + rect(600, 180, 120, 250, WOOD) + dot(700, 310, 7), 0, 0, 1, 7), arc(400, 250, 300, 205, 335, RED, 9, 170), mat(400, 492, 1.7), kid(400, 314, 1, [[(-46, 24), (-86, 80), (-104, 156)], [(46, 24), (86, 80), (104, 156)]], SIT, mouth='flat'), big(400, 46, 'the room seems to go round', 30), big(400, 588, 'she is sitting still', 27))
def icon(x, y, b, t): return circ(x, y, 84, PAPER) + g(b, x, y) + L(x, y + 118, t, 26)
bentarm = limb([(-36, 46), (-30, -16), (40, 20)], SKIN, 26) + dot(-30, -16, 7, YEL)
flame = path('M0,40 Q-34,26 -22,-8 Q-12,-14 -8,-40 Q30,-10 24,16 Q20,38 0,40Z', ORA) + path('M0,34 Q-12,26 -4,6 Q12,16 0,34Z', YEL, 2)
save('intro.0', head('You can also sense…', 32), icon(150, 180, kid(0, -10, .42, [[(-46, 24), (-110, 10)], [(46, 24), (110, 30)]], [[(-20, 130), (-24, 190)], [(20, 130), (60, 180)]], rot=14), 'balance'), icon(400, 180, bentarm, 'body position'), icon(650, 180, cube(-36, 0, .8) + g(flame, 38, 0), 'warmth and cold'), icon(270, 430, limb([(-52, 10), (0, 10)], SKIN, 30) + poly([(18, 2), (18, 18), (64, 10)], '#4d8a3a') + dot(12, 10, 7, RED), 'pain'), icon(530, 430, glass(0, 0, .9), 'thirst and hunger'))
def palm(x, y, s=1): return g(path('M-150,-10 Q-160,-60 -80,-66 L120,-66 L230,-90 L230,-20 L110,0 L-130,0 Q-148,0 -150,-10Z', SKIN) + path('M-110,-30 L-40,-30', w=3) + rect(190, -104, 70, 100, ORA, 8), x, y, s)
save('summary', head('Is the steel really colder?'), plate(210, 400, 1.6), board(590, 395, 1.5), palm(190, 385, .8), palm(560, 385, .8), L(210, 510, 'steel plate', 28), L(590, 510, 'wooden board', 28), foot('both have been in the same room all day'))
# ---- nerve path
def signal(full=True):
    b = kid(300, 210, 1.25, [[(-46, 24), (-62, 78), (-58, 128)], [(46, 24), (130, 40), (220, 40)]], [[(-20, 130), (-22, 240)], [(20, 130), (22, 240)]], eyes='shut') + brain(300, 126, 1.1)
    b += nerve([(570, 260), (460, 260), (355, 246), (300, 250), (300, 140)]) + cube(625, 262, 1) + dot(573, 260, 9, RED) + ar(520, 230, 430, 228)
    return b
save('expl.0.0', signal(), ptr(640, 400, 575, 268), L(640, 430, 'cold receptors|in the finger', 27), ptr(560, 130, 470, 252), L(600, 90, 'nerve, carrying|the signal', 27), ptr(140, 90, 262, 122), L(90, 84, 'brain', 27), ptr(135, 335, 296, 300), L(80, 325, 'up the|back', 25), foot('the red arrow shows which way the signal goes', 26))
save('term.2', signal(), ptr(560, 130, 470, 252), L(600, 110, 'nerve', 32), ptr(140, 90, 262, 122), L(90, 84, 'brain', 30))
# ---- where the receptors are
save('expl.1.0', kid(400, 180, 1.35), dot(345, 118, 11, YEL), dot(455, 118, 11, YEL), dot(478, 285, 11, YEL), dot(428, 440, 11, YEL), dot(322, 350, 11, YEL), dot(400, 320, 11, YEL), dot(371, 500, 11, YEL),
     ptr(580, 92, 462, 116), L(690, 80, 'balance:|inside the ears', 25), ptr(600, 270, 486, 284), ptr(600, 270, 436, 436), L(700, 262, 'body position:|inside muscles|and joints', 25), ptr(200, 372, 314, 352), L(105, 360, 'warmth, cold|and pain:|in the skin', 25), ptr(206, 210, 392, 314), L(112, 190, 'hunger and|thirst: inside|the body', 25))
# ---- the inner ear
def tube(d, w=24): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 8}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#7db4ea" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#c6e2f8" stroke-width="{w / 3:.0f}" stroke-linecap="round"/>'
def ear(x, y, s=1, nerv=True):
    b = nerve([(20, 90), (110, 120), (230, 110)], 14) if nerv else ''
    b += tube('M-20,10 C-190,20 -210,-50 -120,-58 C-60,-62 -10,-30 0,0') + tube('M-10,0 C-130,-60 -130,-220 -50,-210 C20,-200 20,-80 6,0') + tube('M10,0 C0,-90 60,-200 130,-170 C190,-140 110,-30 24,10')
    b += el(4, 24, 46, 32, PUR) + circ(30, 74, 26, PUR)
    return g(b + path('M52,84 Q120,30 150,84 Q160,130 116,128 Q84,122 92,94 Q104,74 122,90 Q128,104 114,106', '#f3d9b8', 5) , x, y, s)
E = ear(330, 320, 1.35)
save('expl.2.0', E, ptr(560, 70, 480, 110), L(655, 60, 'three loops,|full of liquid', 27), ptr(160, 470, 320, 358), L(130, 500, 'small pouches', 27), ptr(660, 500, 590, 470), L(680, 530, 'nerve to the brain', 27), ptr(650, 330, 525, 410), L(690, 290, 'coiled part,|for hearing', 27))
save('term.4', E, L(680, 60, 'three loops,|each facing|a different|way', 27), big(680, 530, 'nerve to the brain', 27))
save('ws.ws-core.10', E, ptr(600, 90, 480, 110), circ(630, 80, 32, PAPER) + big(630, 92, 'A', 36), ptr(160, 460, 320, 358), circ(135, 475, 32, PAPER) + big(135, 487, 'B', 36), ptr(660, 540, 595, 470), circ(690, 545, 32, PAPER) + big(690, 557, 'C', 36))
# ---- one loop with its flap
def loop(x, y, r=110, bend=0, t=34, liquid=None):
    b = circ(x, y, r + t, '#bfe0f6') + circ(x, y, r - t, '#fff6e0')
    R0, R1 = r + t - 2, r - t + 8; P = lambda R, a: (x + R * math.sin(math.radians(a)), y + R * math.cos(math.radians(a)))
    m = bend * .35; A, B, C, D = P(R0, -13), P(R0, 13), P(R1, 9 + bend), P(R1, -9 + bend); q1, q2 = P(r, 11 + m), P(r, -11 + m)
    b += path(f'M{A[0]:.0f},{A[1]:.0f} L{B[0]:.0f},{B[1]:.0f} Q{q1[0]:.0f},{q1[1]:.0f} {C[0]:.0f},{C[1]:.0f} L{D[0]:.0f},{D[1]:.0f} Q{q2[0]:.0f},{q2[1]:.0f} {A[0]:.0f},{A[1]:.0f}Z', PUR, 3)
    for k in (-5, 0, 5): a, c, e = P(R0 - 4, k), P(r, k + m), P(R1 + 12, k + bend * .85); b += f'<path d="M{a[0]:.0f},{a[1]:.0f} Q{c[0]:.0f},{c[1]:.0f} {e[0]:.0f},{e[1]:.0f}" fill="none" stroke="#fff" stroke-width="3"/>'
    if liquid: b += arc(x, y, r, *liquid, DEEP, 6)
    return b
save('expl.2.1', loop(210, 290, 110), loop(590, 290, 110, 26), arc(590, 290, 172, 215, 325), L(210, 90, 'head still', 30), L(590, 62, 'head starts to turn', 30), ptr(90, 500, 205, 412), L(110, 530, 'flap, standing|straight', 25), ptr(600, 500, 628, 394), L(590, 530, 'the liquid is left behind,|so the flap bends', 25), big(210, 296, 'liquid', 25), thin(210, 268, 210, 190, INK, 3) + dot(210, 190, 6), big(590, 285, 'one loop', 25), big(590, 315, 'of the ear', 25))
b = ''
for i, (bend, t1, t2) in enumerate([(26, '1. You start', 'The flap|bends|one way.'), (0, '2. You keep turning', 'The flap|slowly comes|upright.'), (-26, '3. You stop', 'It bends the|other way.'), (0, '4. Seconds later', 'The flap is|upright. The|room is still.')]):
    x, y = (210, 590)[i % 2], (150, 430)[i // 2]; b += panel(x - 184, y - 138, 368, 266) + loop(x - 90, y + 16, 62, bend, 22, (150, 205) if i == 2 else None) + (arc(x - 90, y + 16, 98, 215, 325, RED, 6) if i < 2 else '') + big(x + 6, y - 102, t1, 27) + L(x + 96, y + 10, t2, 23)
save('expl.3.0', b, big(400, 592, 'red arrow: your head turns; blue arrow: the liquid goes on', 24))
# ---- crystals
def jelly(x, y, sl=0, s=1):
    b = rect(-130, 40, 260, 34, PUR, 8)
    for k in range(9): xx = -112 + 28 * k; b += path(f'M{xx},40 Q{xx},14 {xx + sl},-12', w=4)
    b += rect(-130 + sl, -52, 260, 44, '#f4e6a4', 14)
    for k in range(15): b += g(poly([(-9, -5), (0, -10), (9, -5), (9, 5), (0, 10), (-9, 5)], PAPER), -118 + 17 * k + sl, -62 - 9 * (k % 2), 1)
    return g(b, x, y, s)
save('expl.4.0', panel(20, 80, 370, 400), panel(410, 80, 370, 400), L(205, 130, 'head upright', 29), L(595, 130, 'head tilted', 29), jelly(205, 310), g(jelly(0, 0, 26), 590, 310, 1, 20), ar(754, 196, 754, 256, INK, 6), L(660, 184, 'pull of the Earth', 23), L(205, 440, 'hairs straight', 26), L(595, 458, 'crystals slide, hairs bend', 25), foot('white: crystals; yellow: jelly; purple: cells with hairs', 25))
save('term.5', jelly(330, 290, 0, 1.7), ptr(640, 130, 500, 180), L(680, 110, 'crystals', 29), ptr(660, 250, 540, 240), L(715, 260, 'jelly', 29), ptr(660, 340, 520, 325), L(715, 350, 'hairs', 29), ptr(660, 440, 540, 390), L(700, 460, 'cells that|hold the hairs', 26))
# ---- lift
save('term.3', rect(110, 50, 420, 500, '#dfe4ea', 6), line([(320, 50), (320, 550)], 3), kid(320, 250, 1.1, eyes='open'), dot(268, 198, 10, YEL), dot(372, 198, 10, YEL), ar(640, 400, 640, 220, RED, 12), L(645, 450, 'the lift|starts|to go up', 28), ptr(580, 112, 380, 192), L(675, 90, 'receptors|in the ears', 26))
# ---- arm
def arm(x, y, bent):
    up = limb([(0, 0), (190, 0)], SKIN, 84); fo = limb([(190, 4), (360, 4)], SKIN, 56) if not bent else limb([(190, 4), (150, -150)], SKIN, 56)
    b = fo + up + (circ(375, 4, 30, SKIN) if not bent else circ(146, -172, 30, SKIN)) + rect(-50, -56, 70, 112, ORA, 10)
    f = el(100, -20, 70, 15, '#d9584a') if not bent else el(100, -24, 48, 26, '#d9584a'); k = el(100, 22, 66, 15, '#d9584a') if not bent else el(108, 24, 84, 10, '#d9584a')
    return g(b + f + k + ''.join(dot(100 + d, -20, 6, YEL) for d in (-26, 0, 26)) + ''.join(dot(104 + d, 23, 6, YEL) for d in ((-26, 0, 26) if not bent else (-50, 0, 50))), x, y)
save('expl.5.0', arm(90, 150, False), L(640, 100, 'arm straight', 29), arm(90, 440, True), L(560, 290, 'elbow bent', 29), ptr(440, 395, 236, 418), L(590, 380, 'front muscle:|shorter and fatter', 26), ptr(440, 500, 260, 466), L(590, 490, 'back muscle:|stretched', 26), foot('red: muscles; yellow dots: stretch receptors', 27))
save('term.6', fill(0, 0, 800, 600, '#3c3f6e'), fill(0, 500, 800, 100, '#2c2f56'), rect(80, 90, 170, 190, '#20244a') + circ(190, 150, 24, '#f7efc0') + line([(165, 90), (165, 280)]), circ(430, 215, 150, '#565a92'), kid(430, 260, 1.15, [[(-46, 24), (-62, 78), (-58, 128)], [(46, 24), (110, 50), (58, -46)]], [[(-20, 130), (-22, 235)], [(20, 130), (22, 235)]], eyes='shut'), big(690, 90, 'in the dark,', 29, '#ffffff'), big(690, 125, 'eyes shut', 29, '#ffffff'))
# ---- heat
def steam(x, y): return path(f'M{x},{y} q-12,-16 0,-32 t0,-32', w=5, col=GREY)
pot = path('M-170,0 L-150,190 Q0,214 150,190 L170,0Z', STEEL) + el(0, 0, 170, 44, '#f3e3c0')
save('expl.6.0', rect(246, 70, 26, 290, STEEL, 10), fill(249, 74, 20, 282, RED, .75), rect(506, 70, 30, 290, WOOD, 10), fill(510, 290, 22, 66, RED, .75), g(pot, 390, 350), steam(360, 320), steam(420, 320), L(130, 110, 'steel spoon:|hot all the|way up', 27), L(665, 110, 'wooden ladle:|hot only near|the payasam', 27), L(390, 480, 'hot payasam', 28), big(400, 592, 'red shows how far the heat has gone', 26))
def thermo(x, y, s=1, h=.5): return g(rect(-11, -80, 22, 130, PAPER, 11) + circ(0, 60, 20, RED) + fill(-5, 50 - 120 * h, 10, 120 * h, RED), x, y, s)
save('expl.6.1', room, rect(40, 380, 720, 26, WOOD, 4) + rect(80, 406, 24, 170, WOOD, 2) + rect(696, 406, 24, 170, WOOD, 2), plate(220, 350, 1.2), board(560, 335, 1.1), thermo(220, 270, 1), thermo(560, 250, 1), thermo(400, 110, 1), L(465, 110, 'air', 28, 'start'), L(465, 142, '28 degrees', 27, 'start'), L(110, 250, 'steel', 28), L(110, 282, '28 degrees', 27), L(680, 240, 'wood', 28), L(680, 272, '28 degrees', 27), big(400, 490, 'an hour in the same room', 29))
def touch(x, wood):
    b = rect(x - 175, 330, 350, 110, WOOD if wood else STEEL, 6) + palm(x - 30, 328, .82)
    if wood: b += fill(x - 140, 333, 190, 20, RED, .45) + ''.join(ar(x - 105 + 60 * k, 300, x - 105 + 60 * k, 356, RED, 5) for k in range(3))
    else: b += ''.join(ar(x - 125 + 42 * k, 295, x - 125 + 42 * k + (k - 2) * 22, 415, RED, 9) for k in range(5))
    return b
save('expl.7.0', touch(205, False), touch(595, True), L(205, 110, 'steel: heat leaves|the hand quickly', 28), L(595, 110, 'wood: heat leaves|the hand slowly', 28), L(205, 490, 'The heat spreads|through the plate.', 26), L(595, 490, 'The heat stays|under the palm.', 26))
save('expl.7.1', el(200, 330, 130, 24, WAT), rect(30, 340, 340, 60, STEEL, 6), cube(200, 308, .8), rect(430, 340, 340, 90, WOOD, 6), el(600, 338, 60, 11, WAT), cube(600, 288, 1.3), ''.join(ar((60, 110, 155, 245, 290, 340)[k], 388, (125, 155, 182, 218, 245, 275)[k], 350, RED, 6) for k in range(6)), ar(570, 400, 590, 352, RED, 5), ar(640, 400, 618, 352, RED, 5), L(200, 130, 'on steel', 30), L(600, 130, 'on wood', 30), L(200, 460, 'Heat comes quickly,|from the whole plate.', 26), L(600, 480, 'Heat comes slowly.', 26), foot('blue: melted ice; red arrows: heat going into the ice', 26))
# ---- spots, menthol
handb = path('M-90,150 L-100,-20 Q-104,-50 -84,-60 L-88,-150 Q-84,-176 -64,-172 Q-48,-170 -46,-150 L-42,-70 L-38,-180 Q-34,-206 -14,-204 Q6,-202 6,-180 L6,-70 L14,-172 Q18,-196 38,-194 Q56,-190 54,-168 L48,-62 L66,-130 Q74,-150 90,-144 Q106,-136 100,-116 L80,-10 Q150,-50 160,-34 Q170,-16 130,20 L80,80 L76,150Z', SKIN)
cold = [(430, 190), (490, 170), (550, 200), (610, 170), (660, 220), (450, 250), (520, 262), (590, 250), (640, 290), (420, 320), (480, 330), (560, 320), (600, 360), (500, 395), (555, 400), (670, 350)]
save('expl.8.0', g(handb, 180, 340), circ(160, 330, 30, '#c98d63'), thin(185, 310, 400, 190, INK, 3), thin(180, 355, 440, 430, INK, 3), circ(545, 290, 165, '#c98d63'), ''.join(dot(x, y, 10, DEEP) for x, y in cold), ''.join(dot(x, y, 10, RED) for x, y in ((470, 285), (620, 215), (530, 365))), L(545, 60, 'a small piece of skin,|much bigger', 27), foot('blue: cold spots; red: warm spots; between them: only touch', 25))
def rec(x, b, t): return panel(x - 180, 70, 360, 440) + b + path(f'M{x - 40},250 q40,46 80,0 l0,40 q-40,40 -80,0Z', '#7db4ea') + nerve([(x, 308), (x, 440)], 10) + ar(x + 40, 330, x + 40, 430) + L(x - 98, 275, 'cold|receptor', 23) + L(x + 110, 380, 'signal:|cold!', 25) + L(x, 485, 'to the brain', 25) + big(x, 112, t, 27)
leafm = ''.join(g(path('M0,0 Q20,-40 60,-36 Q50,6 0,0Z', '#5fae4a') + thin(4, -3, 44, -26, INK, 2), a, b, 1, r) for a, b, r in ((-64, 10, 0), (-40, -4, -60)))
save('expl.9.0', rec(205, cube(205, 205, .9), 'an ice cube'), rec(595, g(leafm, 535, 180) + ''.join(circ(595 + a, 232 + c, 9, '#a8e0b0') for a, c in ((-18, 0), (4, 10), (24, -4))) + ptr(690, 190, 622, 226) + L(690, 178, 'menthol', 23), 'mint'), foot('The same receptor sends the same signal.'))
# ---- pain
footp = path('M-60,-120 L-60,-10 Q-64,30 -30,30 L120,30 Q146,26 136,4 Q116,-14 60,-30 Q16,-46 14,-120Z', SKIN)
stone = poly([(-16, 12), (-8, -12), (8, -14), (18, 10)], GREY)
def shoe(x, y, s=1): return g(path('M-76,-60 L-72,46 L150,46 Q160,10 120,-8 Q70,-22 30,-62Z', '#5f9be0') + rect(-76, 46, 232, 16, HAIR, 6), x, y, s)
b = ''.join(panel(14 + 262 * k, 90, 248, 400) for k in range(3))
save('expl.10.0', b, g(shoe(0, 0) + footp, 105, 320, .82), g(stone, 150, 345, .8), g(path('M0,-34 L8,-10 L34,-8 L12,8 L20,32 L0,16 L-20,32 L-12,8 L-34,-8 L-8,-10Z', RED, 2), 186, 385, .6), kid(400, 250, .8, [[(-46, 24), (-50, 90), (6, 150)], [(46, 24), (60, 90), (34, 150)]], [[(-20, 130), (-22, 250)], [(20, 130), (80, 180), (4, 190)]], mouth='sad'), g(shoe(0, 0), 660, 250, .78, 115), g(stone, 680, 410, 1), ar(680, 350, 680, 390, RED, 5), L(138, 140, 'A stone hurts.', 26), L(400, 140, 'You stop.', 26), L(662, 140, 'You shake it out.', 26))
spine = ''.join(rect(-13, 22 * k, 26, 18, PAPER, 5) for k in range(6))
def body(x, y, arms, s=1.3): return kid(x, y, s, arms, [[(-20, 130), (-22, 190)], [(20, 130), (22, 190)]], eyes='open', mouth='o') + brain(x, y - 82, 1)
save('expl.11.0', body(260, 210, [[(-46, 24), (-62, 78), (-58, 128)], [(46, 24), (110, 90), (210, 100)]]), g(spine, 260, 225), el(620, 372, 120, 20, HAIR), ''.join(g(flame, 560 + 60 * k, 420, .5) for k in range(3)), dot(534, 340, 9, RED), ar(515, 372, 400, 362, DEEP, 6) + ar(392, 358, 286, 296, DEEP, 6), ar(280, 234, 366, 250, RED, 6), ar(260, 220, 260, 150, TEAL, 6), circ(450, 400, 20, PAPER) + big(450, 409, '1', 25), circ(394, 236, 20, PAPER) + big(394, 245, '2', 25), circ(210, 185, 20, PAPER) + big(210, 194, '3', 25), L(620, 470, 'hot tawa', 27), L(570, 90, '1  to the spinal cord|2  back to the arm: pull away!|3  on to the brain: ouch!', 26), ptr(90, 400, 250, 320), L(90, 430, 'spinal cord', 26))
def stood(x, cut):
    leg = rect(x - 60, 150, 76, 200, SKIN, 10); f = g(footp, x, 390); y0 = 420
    n = nerve([(x + 50, 408), (x - 10, 380), (x - 22, 330 if cut else 180)]) + (nerve([(x - 22, 250), (x - 22, 180)]) + thin(x - 42, 310, x - 4, 272, RED, 6) + thin(x - 4, 310, x - 42, 272, RED, 6) if cut else ar(x + 40, 330, x + 40, 220))
    return leg + f + n
save('expl.12.0', fill(0, 456, 800, 30, '#c9a26a'), g(stone, 256, 440, 1.3), g(stone, 646, 440, 1.3), g(stood(0, False), 200, -50), g(stood(0, True), 590, 4), L(200, 60, 'healthy nerve', 30), L(590, 60, 'damaged nerve', 30), L(320, 250, 'signal', 26), L(700, 290, 'no|signal', 26), L(200, 522, '“Ouch!” The foot is lifted.', 26), L(600, 522, 'Nothing is felt. The foot|stays on the stone.', 26))
body2 = path('M-70,-40 Q-120,-30 -120,40 L-104,330 L104,330 L120,40 Q120,-30 70,-40 L30,-50 L30,-80 L-30,-80 L-30,-50Z', '#e0b490') + face(0, -120, 1.1)
save('expl.13.0', g(body2, 400, 220), el(360, 240, 34, 62, '#f3b8b0') + el(444, 240, 34, 62, '#f3b8b0'), path('M402,232 q-26,-26 -30,4 q4,30 34,48 q30,-20 30,-46 q-8,-28 -34,-6Z', RED), path('M430,318 q40,-6 40,40 q-10,44 -70,34 q-14,-20 12,-24 q26,-8 18,-50Z', '#f0c070'), el(400, 480, 40, 32, '#ffe59a'),
     ptr(200, 210, 330, 224), L(110, 190, 'lungs: you|need more air', 25), ptr(610, 190, 432, 244), L(690, 180, 'heart:|it thumps', 25), ptr(620, 360, 470, 360), L(700, 350, 'stomach:|empty or full', 25), ptr(200, 480, 364, 480), L(110, 470, 'bladder:|time to go', 25))
# ---- animals
def fish(x, y, s=1, rot=0, f='#9db4c8', lab=True): return g(poly([(-110, 0), (-160, -40), (-148, 0), (-160, 40)], '#7d94a8') + poly([(-20, -40), (10, -66), (34, -40)], '#7d94a8') + path('M-120,0 Q-40,-62 60,-44 Q116,-28 126,0 Q116,28 60,40 Q-40,56 -120,0Z', f) + circ(92, -12, 8, PAPER) + dot(93, -12, 4) + path('M70,-34 Q56,0 70,32', w=3) + ''.join(dot(54 - 17 * k, -2, 5, RED) for k in range(10)), x, y, s, rot)
save('expl.14.0', fill(0, 0, 800, 600, '#2f5f8e'), fish(250, 170, 1.1, -24), fish(270, 400, 1.1), fish(620, 300, .9), ''.join(path(f'M{190 + 12 * k},{262 + 22 * k} q70,26 140,-4', w=6, col='#ffffff') for k in range(3)), big(560, 90, 'she turns, and pushes the water', 27, '#ffffff'), thin(440, 104, 360, 130, '#ffffff', 3), big(590, 500, 'the red dots are the lateral line:', 26, '#ffffff'), big(590, 532, 'she feels the push here', 26, '#ffffff'), thin(400, 478, 300, 405, '#ffffff', 3), big(590, 220, 'pushed water', 25, '#ffffff'), thin(500, 226, 346, 282, '#ffffff', 3))
save('term.12', fill(0, 0, 800, 600, '#cfe8f6'), fish(410, 280, 2.1, 0, '#c9a86a'), ptr(400, 470, 400, 284), big(400, 510, 'lateral line', 32), big(400, 70, 'rohu', 34))
def prawn(x, y, s=1):
    b = path('M130,-20 Q300,-60 330,60', w=4, col='#b5563a') + path('M130,-10 Q280,10 300,120', w=4, col='#b5563a')
    for k in range(5): b += limb([(70 - 26 * k, 34), (84 - 26 * k, 76)], '#f0b79a', 5)
    for k in range(4): b += limb([(-60 - 22 * k, 46 + 10 * k), (-50 - 24 * k, 78 + 12 * k)], '#f0b79a', 8)
    for k, (a, c, r) in enumerate([(-170, 92, 24), (-142, 52, 30), (-104, 22, 36), (-62, 4, 40), (-18, -4, 42)]): b += circ(a, c, r, '#f6c9ae')
    b += poly([(-182, 108), (-232, 136), (-196, 150), (-176, 168), (-160, 116)], '#e79a78')
    b += path('M-10,-46 Q60,-54 130,-34 L190,-52 L136,-8 Q120,36 20,40 Q-26,30 -10,-46Z', '#f6c9ae') + dot(122, -22, 9) + limb([(134, -6), (170, -16), (206, -8)], '#e79a78', 7) + limb([(170, -16), (206, -34)], '#e79a78', 5)
    return g(b, x, y, s)
def pit(x, y, tip):
    b = circ(0, 0, 92, '#f6dcc8')
    for a in range(20, 161, 20): r = math.radians(a); b += thin(90 * math.cos(r), 90 * math.sin(r), 60 * math.cos(r), 60 * math.sin(r), INK, 4)
    G = [(-26, 42), (0, 48), (26, 42), (-13, 24), (13, 26)]; c = math.radians(-34 if tip else 0)
    b += ''.join(g(poly([(-13, 4), (-4, -12), (10, -9), (13, 6), (0, 13)], '#d9b36a'), a * math.cos(c) - d_ * math.sin(c), a * math.sin(c) + d_ * math.cos(c)) for a, d_ in G)
    return g(b, x, y)
P_ = prawn(300, 170, 1.05)
save('expl.14.1', P_, circ(447, 166, 20, 'none'), thin(440, 185, 300, 330, INK, 3), thin(460, 182, 560, 330, INK, 3), pit(250, 430, False), pit(590, 430, True), L(200, 560, 'level: sand in the middle', 25), L(590, 560, 'tipped: sand on the low side', 25), L(690, 70, 'the pit is at the|bottom of each|short feeler', 25), thin(590, 90, 470, 158, INK, 3), L(96, 420, 'hairs', 26), ptr(120, 430, 196, 470))
save('term.13', prawn(300, 180, 1.05), circ(447, 176, 20, 'none'), thin(440, 195, 470, 380, INK, 3), thin(466, 182, 600, 350, INK, 3), pit(560, 430, False), L(290, 420, 'sand grains,|lying on hairs', 29), ptr(385, 430, 535, 468), big(560, 560, 'balance pit, much bigger', 26))
mos = el(0, 0, 34, 10, '#4a4048', 20) + circ(38, 8, 12, '#4a4048') + thin(48, 12, 76, 30, INK, 4) + el(-6, -28, 14, 36, '#e8f2fa', 24) + el(18, -28, 12, 32, '#e8f2fa', 40) + ''.join(line([(-10 + 14 * k, 8), (-22 + 20 * k, 34), (-14 + 22 * k, 58)], 3) for k in range(3))
save('expl.15.0', fill(0, 0, 800, 600, '#3c3f6e'), rect(450, 400, 330, 120, '#8a4f2a'), rect(460, 370, 110, 50, PAPER, 20), face(530, 350, 1, 'shut', 'o'), rect(580, 350, 190, 80, '#5f9be0', 30), ''.join(dot(486 - 34 * k + 8 * math.sin(k * 2), 330 - 17 * k + 14 * math.cos(k * 3), 13 - k * .7, '#cfe0ea') for k in range(11)), g(mos, 100, 130, 1.2), path('M170,170 Q300,220 450,310', w=5, col=YEL, extra='stroke-dasharray="14 12"'), big(250, 400, 'carbon dioxide in the breath', 26, '#ffffff'), thin(260, 372, 300, 260, '#ffffff', 3), big(400, 60, 'mosquito (drawn much bigger)', 26, '#ffffff'), big(590, 180, 'yellow line: where she flies', 26, '#ffffff'))
py = path('M20,230 Q60,130 220,140 Q330,150 380,210 Q392,240 350,262 Q220,300 20,300Z', '#b58a4a') + path('M60,210 q40,-40 90,-20 q-20,40 -90,20Z', '#6b4a26') + path('M200,190 q40,-36 80,-10 q-30,30 -80,10Z', '#6b4a26') + path('M384,222 Q260,246 150,246', w=4) + circ(290, 186, 13, YEL) + el(290, 186, 3, 9, INK) + ''.join(el(352 - 24 * k, 214 + 5 * min(k, 3), 7, 5, INK) for k in range(6))
rat = el(0, 0, 70, 42, '#9a8f8a') + circ(-66, 6, 30, '#9a8f8a') + circ(-58, -22, 15, '#d8a8a0') + dot(-78, 2, 5) + dot(-96, 10, 5) + path('M68,10 Q120,-10 130,40', w=6, col='#d8a8a0') + limb([(-30, 38), (-34, 52)], '#d8a8a0', 7) + limb([(34, 38), (34, 52)], '#d8a8a0', 7)
save('expl.15.1', fill(0, 0, 800, 600, '#cfd3ea'), fill(0, 470, 800, 130, '#8d8fb4'), g(py, 0, 90), g(rat, 650, 420), ''.join(path(f'M{540 - 50 * k},{400 - 24 * k} q-14,-24 0,-44 q14,-20 0,-40', w=7, col=RED) for k in range(3)), ptr(280, 460, 300, 326), L(250, 500, 'pits along the lips', 29), L(600, 200, 'heat from the rat’s|warm body', 28), L(650, 540, 'rat', 28))
save('expl.16.0', fill(0, 0, 800, 380, '#cfe8f6'), path('M0,380 L0,250 Q160,140 320,260 Q480,120 800,270 L800,380Z', '#6fb06a'), rect(60, 60, 680, 420, 'none', 40), fill(62, 380, 676, 98, TEAL), rect(240, 200, 220, 260, '#237a70', 30), kid(350, 250, 1, [[(-46, 24), (-70, 84), (-34, 96)], [(46, 24), (70, 84), (34, 96)]], [[(-20, 130), (-30, 190)], [(20, 130), (30, 190)]], mouth='sad'), poly([(-50, -30), (0, -18), (50, -30), (50, 30), (0, 42), (-50, 30)], PAPER).replace('<polygon', '<polygon transform="translate(350 350)"'), rect(540, 100, 190, 84, PAPER, 14), L(635, 134, 'ears: “We are|turning.”', 25), thin(540, 160, 402, 200, INK, 3), rect(76, 100, 190, 84, PAPER, 14), L(171, 134, 'eyes: “Nothing|is moving.”', 25), thin(250, 184, 330, 200, INK, 3), ar(560, 530, 700, 530, RED, 10), big(400, 540, 'the car moves', 28))
four = lambda x, y, c: ''.join(circ(x + 74 * k, y, 30, f) for k, f in enumerate(c))
C4 = ['#7db4ea', '#b9a0e0', '#f0907e', '#8fd0e8']; N4 = ['turning', 'tilting', 'warmth', 'cold']
save('expl.17.0', panel(20, 30, 760, 250), panel(20, 300, 760, 270), L(400, 76, 'Count the receptors: 4 senses', 30), ''.join(circ(130 + 180 * k, 150, 40, C4[k]) + big(130 + 180 * k, 226, N4[k], 27) for k in range(4)), L(400, 346, 'Count what it feels like: 2 senses', 30), rect(60, 370, 320, 130, '#eef4fb', 60), rect(420, 370, 320, 130, '#fbeee8', 60), ''.join(circ((150, 290, 510, 650)[k], 420, 34, C4[k]) + big((150, 290, 510, 650)[k], 484, N4[k], 24) for k in range(4)), L(220, 542, 'balance', 28), L(580, 542, 'temperature', 28))
# ---- worksheet stairs
save('ws.ws-stretch.13', ''.join(rect(180 + 120 * k, 500 - 70 * k, 620 - 120 * k, 100 + 70 * k, '#d9c19a', 0) for k in range(5)), thin(250, 330, 760, 30, '#8a4f2a', 14), ''.join(thin(300 + 120 * k, 300 - 70 * k, 300 + 120 * k, 430 - 70 * k, '#8a4f2a', 7) for k in range(4)), kid(370, 180, 1, [[(-46, 24), (-66, 78), (-50, 120)], [(46, 24), (84, 50), (110, 14)]], [[(-20, 130), (-30, 236)], [(20, 130), (74, 140), (72, 168)]]), ptr(190, 90, 324, 128), circ(165, 84, 32, PAPER) + big(165, 96, 'A', 36), ptr(616, 326, 482, 198), circ(630, 350, 32, PAPER) + big(630, 362, 'B', 36), ptr(560, 430, 440, 326), circ(580, 450, 32, PAPER) + big(580, 462, 'C', 36))
# ---- steps
table = lambda y=430: rect(20, y, 760, 24, WOOD, 4) + rect(60, y + 24, 24, 590 - y, WOOD, 2) + rect(716, y + 24, 24, 590 - y, WOOD, 2)
save('setup.a1.3', table(470), bowl(190, 396, 1.3, True), face(600, 330, 2), big(400, 340, '?', 110, RED), L(190, 250, 'the bowl', 29), L(600, 200, 'your head', 29), big(400, 560, 'which part of you is like the water?', 28, INK))
def doorbig(x): return rect(x - 170, 90, 30, 430, WOOD, 3) + rect(x + 140, 90, 30, 430, WOOD, 3) + rect(x - 170, 70, 340, 28, WOOD, 3)
fl = fill(0, 520, 800, 80, '#e3c592') + thin(0, 520, 800, 520, INK, 4)
save('setup.a2.0', fl, doorbig(330), kid(330, 220, 1.15, [[(-46, 24), (-84, 76), (-104, 128)], [(46, 24), (84, 76), (104, 128)]]), ar(212, 300, 138, 300), ar(448, 300, 522, 300), clock(650, 190, .9), L(650, 290, '30 seconds', 29), L(650, 370, 'press out with|the backs of|your hands', 27))
save('setup.a2.1', fl, doorbig(250), ar(300, 480, 420, 480), kid(520, 220, 1.15), L(690, 200, 'step|forward', 28), L(690, 320, 'arms|loose', 28))
def score(x, y, cols): return rect(x - 110, y - 130, 220, 260, PAPER, 6) + big(x, y - 92, 'how cold?', 27) + big(x, y - 56, '1 to 5', 25) + L(x - 92, y + 2, 'air', 26, 'start') + L(x - 92, y + 72, 'water', 26, 'start') + ''.join(rect(x - 8 + 56 * c, y - 30 + 70 * r, 46, 46, '#fff6e0', 4) for c in range(cols) for r in range(2))
def sip(x, y): return kid(x, y, 1.15, [[(-46, 24), (-62, 78), (-58, 128)], [(46, 24), (96, 50), (62, -24)]], [[(-20, 100), (-20, 104)], [(20, 100), (20, 104)]], eyes='shut', mouth='o') + glass(x + 50, y - 40, .55)
save('setup.a3.0', sip(230, 276), table(), score(580, 270, 1), L(580, 500, '1 = not cold at all|5 = very cold', 27), big(230, 110, 'breathe in, then sip', 29))
save('setup.a3.2', sip(230, 276), table(), score(580, 270, 2), L(540, 500, 'write the new numbers|next to the old ones', 26), big(230, 110, 'the same glass', 29))
save('setup.a5.2', fill(0, 0, 800, 600, '#b99a6a'), ''.join(el(90 + 130 * k, 120 + 90 * (k % 3) + 30 * k, 60, 12, '#a88858').replace('class="o"', '') for k in range(6)), fish(400, 330, 1.5, 0, '#c9a86a'), big(150, 180, '?', 90, RED), big(660, 200, '?', 90, RED), big(560, 520, '?', 90, RED), big(400, 60, 'muddy water', 32))
save('setup.c1.0', rect(150, 40, 500, 520, PAPER, 6), big(400, 96, 'What could hurt the feet?', 30), ''.join(big(190, 170 + 76 * k, f'{k + 1}.', 30, INK, 'start') + thin(250, 176 + 76 * k, 610, 176 + 76 * k, GREY, 3) for k in range(5)), g(stone, 290, 158, 1.2), L(330, 166, 'sharp stone', 27, 'start'), pen(600, 520, 1.2, YEL))
save('setup.c2.0', g(steelbox(0, 0, 2.6) + marble(104, -24, 1.1), 400, 280, 1, 14), arc(400, 300, 300, 235, 300, RED, 9, 210), big(400, 520, 'tip it slowly', 31), big(400, 556, 'where does the marble go?', 28))
save('setup.c2.1', circ(400, 300, 215, STEEL), circ(400, 300, 185, '#eef1f5'), cotton(400, 165, .8), foil(528, 300, .7), bells(400, 440, .8), rect(238, 262, 50, 78, PAPER, 3), marble(400, 300, .9), L(400, 60, 'front: cotton wool', 27), L(708, 300, 'right:|foil', 27), L(400, 560, 'back: bells', 27), L(92, 300, 'left:|paper', 27))
save('setup.e1.2', table(400), plate(210, 378, 1.35), board(590, 370, 1.25), cube(210, 352, 1), cube(590, 342, 1), clock(400, 130, 1.1), L(400, 245, 'look after|5, 10 and 15 minutes', 28), L(210, 500, 'steel plate', 28), L(590, 500, 'wooden board', 28))
fing = lambda x, y: limb([(x + 60, y - 110), (x, y)], SKIN, 26)
save('setup.e1.3', rect(20, 330, 360, 60, STEEL, 6), rect(420, 330, 360, 80, WOOD, 6), cube(90, 306, .8), cube(490, 306, .8), fing(160, 310), fing(300, 310), fing(560, 310), fing(700, 310), L(150, 170, 'close', 27), L(330, 170, 'further', 27), L(560, 170, 'close', 27), L(730, 170, 'further', 27), L(200, 440, 'steel plate', 29), L(600, 460, 'wooden board', 29), big(400, 70, 'How far has the cold spread?', 32))
save('setup.e1.4', rect(90, 30, 620, 540, PAPER, 6), ''.join(rect(120, 56 + 168 * k, 560, 150, '#fff6e0', 12) + big(146, 98 + 168 * k, t, 29, INK, 'start') + thin(146, 142 + 168 * k, 650, 142 + 168 * k, GREY, 3) + thin(146, 180 + 168 * k, 650, 180 + 168 * k, GREY, 3) for k, t in enumerate(['1. What I think now:', '2. What I saw:', '3. Why I think it happened:'])))
save('setup.e2.3', ''.join(rect(24 + 116 * k, 130 + 210 * r, 100, 120, PAPER, 4) + dot(74 + 116 * k, 196 + 210 * r, 12) + big(74 + 116 * k, 170 + 210 * r, f'{"WO"[r]}{k + 1}', 26) for k in range(5) for r in range(2)), L(690, 120, 'total', 29), rect(620, 140, 150, 100, '#fff', 8), rect(620, 350, 150, 100, '#fff', 8), big(730, 205, 'cm', 29), big(730, 415, 'cm', 29), L(400, 70, 'Add up the 5 misses for each hand', 32), foot('W: writing hand; O: other hand'))
save('setup.e3.2', mat(230, 500, 1.5), kid(230, 290, 1.05, [[(-46, 24), (-86, 80), (-96, 150)], [(46, 24), (86, 80), (96, 150)]], SIT), clock(560, 170, 1.1), L(560, 280, 'rest 3 minutes or more', 29), ar(560, 310, 560, 380), L(560, 430, 'then spin 10 times', 29), L(560, 470, 'at the same speed', 27))
save('setup.e3.3', L(400, 70, 'One bean for each second', 32), ''.join(rect(40, 130 + 190 * r, 720, 130, PAPER, 10) + big(60, 205 + 190 * r, f'{(5, 10)[r]} turns', 29, INK, 'start') for r in range(2)), ''.join(el(520 + 36 * k, 516 - 8 * (k % 2), 17, 11, '#a5552e', 20) for k in range(5)), L(300, 526, 'Put the beans in a row.', 28))
save('setup.g1.2', rect(60, 80, 320, 420, PAPER, 6), big(220, 130, 'trios', 32), ''.join(thin(80, 200 + 90 * k, 360, 200 + 90 * k, GREY, 3) for k in range(4)), big(90, 186, 'Player 1', 27, INK, 'start'), big(90, 276, 'Player 2', 27, INK, 'start'), ''.join(thin(240 + 22 * k, 160, 240 + 22 * k, 190, RED, 6) for k in range(4)), ''.join(thin(240 + 22 * k, 250, 240 + 22 * k, 280, RED, 6) for k in range(4)), ''.join(rect(420 + 118 * k, 220, 106, 160, f, 8) + big(473 + 118 * k, 310, t, 23) for k, (f, t) in enumerate([('#f7b27a', 'animal'), ('#ffe08a', 'problem'), ('#a5dbd2', 'sense')])), L(590, 440, 'What if this animal|lost the sense?', 28))
save('setup.g2.2', rect(50, 110, 300, 370, PAPER, 6), big(200, 165, 'points', 32), big(80, 245, 'Player 1', 28, INK, 'start'), big(80, 325, 'Player 2', 28, INK, 'start'), rect(240, 210, 80, 52, '#fff6e0', 4), rect(240, 290, 80, 52, '#fff6e0', 4), rect(440, 90, 300, 130, '#fff', 10), L(590, 140, 'a moment that|used two senses', 27), ar(520, 236, 490, 300), ar(660, 236, 690, 300), rect(430, 314, 130, 170, '#bfe0f6', 10), rect(620, 314, 130, 170, '#f9d3a8', 10), big(495, 412, '?', 70, RED), big(685, 412, '?', 70, RED))
cols = ['balance', 'body|position', 'warm|and cold', 'pain', 'inside|senses']
save('setup.p1.2', rect(20, 50, 760, 480, PAPER, 6), ''.join((thin(20 + 152 * k, 50, 20 + 152 * k, 530, INK, 3) if k else '') + L(96 + 152 * k, 100 if '|' in t else 114, t, 26) + ''.join(path(f'M{44 + 152 * k},{195 + 44 * r} q14,-12 28,0 t28,0 t28,0', w=3, col=GREY) for r in range((3, 4, 2, 1, 5)[k])) + big(96 + 152 * k, 490, str((3, 4, 2, 1, 5)[k]), 36) for k, t in enumerate(cols)), thin(20, 150, 780, 150, INK, 3), thin(20, 440, 780, 440, INK, 3), circ(704, 478, 34, 'none'), foot('count each column', 28))
