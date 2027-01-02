"""Pictures for sci.body.skeleton.L2 (Bones and joints). python3 app/build/drawings_py/rw_skeleton_l2.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SK, SK2, BN, RED, ORG, PUR, NIGHT, YEL, PALE = '#b97a4e', '#e9b990', '#fffdf2', '#d6402b', '#f39a3a', '#6b5a8e', '#3d4166', '#ffe98a', '#f6dcc0'
def save(k, b, bg=None):
    open(f'{OUT}/{k}.svg', 'w').write(wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + b))
def pl(pts, w, c): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def limb(pts, w, c): return pl(pts, w + 8, INK) + pl(pts, w, c)
def bone(a, b, w=18, k=None):
    k = k or w * .62; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy); px, py = -dy / n * k * .75, dx / n * k * .75
    ends = [(a[0] + px, a[1] + py), (a[0] - px, a[1] - py), (b[0] + px, b[1] + py), (b[0] - px, b[1] - py)]
    return pl([a, b], w + 7, INK) + ''.join(dot(x, y, k + 3.5) for x, y in ends) + pl([a, b], w, BN) + ''.join(dot(x, y, k, BN) for x, y in ends)
def lab(x, y, s, size=28, col=INK, a='middle'): return big(x, y, s, size, col, a)
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6)
def ring(x, y, r, c=RED): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="13 9"/>'
def rarc(d, two=True):
    return (f'<defs><marker id="r" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 9 9" refX="5" refY="4.5" orient="auto-start-reverse"><path d="M0,0 L9,4.5 L0,9z" fill="{RED}"/></marker></defs>'
            f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round" marker-end="url(#r)"' + (' marker-start="url(#r)"' if two else '') + '/>')
def skull(x, y, s=1):
    return g(path('M-44,0 Q-46,-52 0,-54 Q46,-52 44,0 Q42,22 24,28 L22,50 L-22,50 L-24,28 Q-42,22 -44,0Z', BN) + el(-17, 0, 11, 13, INK) + el(17, 0, 11, 13, INK) + poly([(0, 14), (-6, 25), (6, 25)], INK)
             + ''.join(line([(i, 36), (i, 48)], 2.5) for i in (-12, -4, 4, 12)), x, y, s)
def ribs(cx, top, n=7, w=62, gap=17):
    b = ''
    for i in range(n):
        y = top + i * gap; W = w * (.66 + .34 * math.sin((i + 1) / (n + 1) * 2.2)); e = min(y + 18, top + 88)
        for s in (-1, 1):
            d = f'M{cx},{y} C{cx + s * W * 1.25:.0f},{y - 12} {cx + s * W * 1.25:.0f},{y + 30} {cx + s * (8 if i < 5 else 26)},{e if i < 5 else y + 26}'
            b += path(d, 'none', 10) + f'<path d="{d}" fill="none" stroke="{BN}" stroke-width="5" stroke-linecap="round"/>'
    return b
def spine(cx, y0, y1, w=18):
    n = int((y1 - y0) / 14); return ''.join(rect(cx - w / 2, y0 + i * 14, w, 11, BN, 4, 'style="stroke-width:2.5"') for i in range(n))
def hipb(cx, y, s=1): return g(path('M-6,20 Q-20,-30 -58,-34 Q-66,0 -46,30 Q-36,46 -20,44 Q-8,58 0,44 Q8,58 20,44 Q36,46 46,30 Q66,0 58,-34 Q20,-30 6,20Z', BN), cx, y, s)
def skeleton(cx=400, arms=True, legs=True, skin=True):
    b = ''
    if skin:
        for s in (-1, 1):
            b += pl([(cx + s * 72, 175), (cx + s * 112, 280), (cx + s * 132, 392)], 50, PALE) + pl([(cx + s * 40, 330), (cx + s * 46, 440), (cx + s * 48, 548)], 66, PALE) + pl([(cx + s * 48, 560), (cx + s * 66, 564)], 34, PALE)
        b += f'<path d="M{cx-88},160 Q{cx},130 {cx+88},160 L{cx+74},350 L{cx-74},350Z" fill="{PALE}"/>' + dot(cx, 78, 62, PALE) + f'<rect x="{cx-22}" y="120" width="44" height="40" fill="{PALE}"/>'
    b += spine(cx, 132, 318) + ribs(cx, 170) + rect(cx - 7, 176, 14, 70, BN, 6, 'style="stroke-width:2.5"') + skull(cx, 76, .92)
    for s in (-1, 1):
        b += bone((cx + s * 12, 164), (cx + s * 66, 158), 7)
        if arms:
            b += bone((cx + s * 76, 178), (cx + s * 108, 272), 11) + bone((cx + s * 105, 292), (cx + s * 120, 374), 6) + bone((cx + s * 120, 288), (cx + s * 134, 370), 6)
            b += ''.join(pl([(cx + s * (128 + i * 1), 388), (cx + s * (118 + i * 9), 424 - abs(i - 2) * 4)], 8, INK) + pl([(cx + s * (128 + i), 388), (cx + s * (118 + i * 9), 424 - abs(i - 2) * 4)], 4, BN) for i in range(5))
    if legs:
        for s in (-1, 1):
            b += bone((cx + s * 40, 352), (cx + s * 44, 440), 14) + bone((cx + s * 40, 468), (cx + s * 42, 544), 11) + bone((cx + s * 60, 470), (cx + s * 60, 542), 5, 4) + circ(cx + s * 45, 454, 9, BN) + limb([(cx + s * 48, 562), (cx + s * 74, 568)], 10, BN)
    return b + hipb(cx, 325, .95)
def kid(x, y, arm, s=1, tip=False, bend=False, bottle='', shirt=ORG, hair=True, far=None):
    "a child (or a grown-up, by size) seen from the side, looking right; feet at y; arm: points from the shoulder (0,-226)"
    k = 14 if bend else 0
    b = (limb([(0, -126), (k, -66), (-4, -16 if not tip else -30)], 26, PUR) + (limb([(-4, -28), (18, -6)], 15, SK) if tip else limb([(-4, -8), (22, -6)], 15, SK)))
    if far: b += limb(far, 20, SK)
    b += path('M-36,-240 Q0,-256 32,-238 L36,-120 L-34,-120Z', shirt) + rect(-13, -266, 26, 26, SK, 4)
    b += circ(0, -302, 43, SK) + path('M14,-342 Q-50,-358 -46,-298 Q-44,-272 -22,-268 Q-26,-300 -6,-318 Q20,-322 34,-326 Q28,-340 14,-342Z', '#2b2440')
    b += (circ(-46, -322, 17, '#2b2440') if hair else '') + dot(22, -304, 4.5) + path('M20,-282 Q30,-276 36,-286', 'none', 4) + path('M42,-300 Q52,-294 42,-290', SK, 4)
    mid = (arm[0][0] + (arm[1][0] - arm[0][0]) * .6, arm[0][1] + (arm[1][1] - arm[0][1]) * .6)
    b += limb(arm, 21, SK) + limb([arm[0], mid], 24, shirt) + bottle
    return g(b, x, y, s)
def torch(x, y, rot=0, s=1): return g(rect(-34, -12, 66, 24, '#9aa3b2', 5) + rect(-14, -12, 14, 24, RED, 3) + poly([(32, -12), (54, -24), (54, 24), (32, 12)], '#5b6070') + el(54, 0, 6, 24, YEL), x, y, s, rot)
def beam(x, y, x2, y2, r): return f'<polygon points="{x},{y-14} {x2},{y2-r} {x2},{y2+r} {x},{y+14}" fill="{YEL}" opacity=".28"/>' + f'<ellipse cx="{x2+4}" cy="{y2}" rx="{r*.42}" ry="{r}" fill="{YEL}"/>'
ROOM = f'<rect width="800" height="600" fill="{NIGHT}"/><rect y="500" width="800" height="100" fill="#262a47"/><rect x="690" width="110" height="600" fill="#9ea3c4"/>'
def wl(x, y, s, size=27, a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:700 {size}px sans-serif;fill:#fff">{s}</text>'
def palm(x, y, s=1, rot=0, f=SK, curl=False):
    "an open hand, fingers up, back of the hand showing"
    b = ''.join(limb([(a, 0), (a2, -l)], 27, f) for a, a2, l in ((-48, -60, 105), (-16, -19, 128), (16, 20, 122), (47, 58, 98))) + limb([(-58, 62), (-104, 4)], 30, f)
    return g(b + path('M-64,-6 Q-70,90 -40,104 L40,104 Q66,90 64,-6 Q0,-22 -64,-6Z', f) + f'<rect x="-61" y="-14" width="122" height="22" fill="{f}"/>' + rect(-36, 100, 72, 70, f, 6), x, y, s, rot)
def sock(x, y, w=430): return path(f'M{x},{y-42} L{x+w-40},{y-42} Q{x+w+20},{y-42} {x+w+20},{y} Q{x+w+20},{y+42} {x+w-40},{y+42} L{x},{y+42}Z', '#3fb0a5') + rect(x - 6, y - 48, 46, 96, '#2b8a81', 8)
def pencil(x, y, l=170): return rect(x, y - 11, l, 22, '#f6c744', 4) + rect(x, y - 11, 22, 22, '#e87a7a', 4) + line([(x + 22, y - 11), (x + 22, y + 11)], 3)
def ruler(x, y, l=320): return rect(x, y - 24, l, 48, '#f2d28a', 4) + ''.join(line([(x + i * l / 30, y - 24), (x + i * l / 30, y - (4 if i % 5 == 0 else 13))], 2) for i in range(1, 30))

# --- cards
b = skeleton()
for t, x, y, tx, ty, a in (('skull', 190, 70, 358, 66, 'end'), ('ribs', 190, 205, 346, 210, 'end'), ('arm bones', 190, 300, 290, 320, 'end'), ('thigh bone', 190, 405, 350, 398, 'end'), ('backbone', 610, 130, 411, 148, 'start'), ('hip bone', 610, 325, 446, 325, 'start'), ('kneecap', 610, 440, 455, 454, 'start'), ('shin bone', 610, 515, 447, 506, 'start')):
    b += lead(x + (10 if a == 'end' else -10), y - 9, tx, ty) + lab(x, y, t, 30, INK, a)
save('expl.0', b)
b = ruler(90, 110, 620).replace('320', '620') + lab(400, 65, 'a 30-centimetre ruler', 27) + bone((70, 215), (740, 215), 34, 26) + lab(400, 285, 'a grown-up\'s thigh bone is even longer', 28)
b += line([(40, 320), (760, 320)], 3) + circ(400, 444, 112, '#eaf4fb') + el(355, 455, 26, 62, '#fffef8', 12) + path('M440,410 L440,425 M440,425 Q412,455 420,490 M440,425 Q470,455 462,490 M414,492 L468,492', 'none', 16) + path('M440,410 L440,425 M440,425 Q412,455 420,490 M440,425 Q470,455 462,490 M414,492 L468,492', 'none', 8, BN)
b += lab(150, 440, 'grain of rice', 27) + lead(240, 432, 342, 440) + lab(655, 440, 'the smallest', 27) + lab(655, 472, 'ear bone', 27) + lead(566, 438, 458, 438) + lab(400, 588, 'this part is drawn much bigger', 25)
save('expl.0.0', b)
b = ''.join(rect(x, 20, 246, 560, f, 14) for x, f in ((10, '#fdf3dc'), (277, '#e3f1f8'), (544, '#fdf3dc')))
b += path('M133,120 Q50,122 50,215 Q50,270 84,286 L88,350 L178,350 L182,286 Q216,270 216,215 Q216,122 133,120Z', BN, 7) + path('M133,142 Q72,146 72,208 Q72,256 133,256 Q194,256 194,208 Q194,146 133,142Z', '#f3a3b8') + path('M92,200 Q112,176 130,200 T170,196 M100,228 Q122,212 140,230 T176,222', 'none', 4)
b += lab(133, 420, 'skull', 31) + lab(133, 460, 'keeps the brain', 27) + lab(133, 492, 'safe', 27) + lab(133, 80, 'brain', 26) + lead(133, 88, 133, 160)
b += el(362, 245, 36, 74, '#9cc7e6') + el(438, 245, 36, 74, '#9cc7e6') + el(410, 262, 22, 28, RED) + g(ribs(0, 0, 7, 74, 25), 400, 150) + spine(400, 130, 330) + lab(400, 420, 'ribs', 31) + lab(400, 460, 'keep the heart', 27) + lab(400, 492, 'and lungs safe', 27) + lab(345, 80, 'lungs', 26) + lead(345, 88, 350, 205) + lab(460, 80, 'heart', 26) + lead(460, 88, 414, 258)
b += g(path('M-50,-150 L50,-150 L44,-40 L-44,-40Z', ORG) + circ(0, -195, 38, SK) + path('M-38,-200 Q-34,-240 0,-238 Q34,-240 38,-200 Q0,-222 -38,-200Z', '#2b2440') + dot(-12, -192, 4) + dot(12, -192, 4) + path('M-10,-176 Q0,-168 10,-176', 'none', 4) + limb([(-54, -136), (-70, -60)], 18, SK) + limb([(54, -136), (70, -60)], 18, SK)
       + hipb(0, -25, .7) + ''.join(bone((s * 24, -2), (s * 25, 62), 11) + bone((s * 25, 82), (s * 25, 140), 9) + limb([(s * 26, 154), (s * 42, 156)], 9, BN) for s in (-1, 1)), 667, 245, .86)
b += line([(560, 385), (774, 385)], 4) + lab(667, 420, 'leg bones', 31) + lab(667, 460, 'hold you up', 27)
save('expl.1', b)
def finger():
    P = [(70, 300), (255, 262), (435, 280), (560, 355), (628, 460)]
    b = limb([(-30, 330), (150, 320)], 190, SK2) + limb(P, 104, SK2) + pl([(-30, 330), (150, 320)], 190, SK2) + pl(P, 104, SK2)
    for i, (p, q) in enumerate(zip(P, P[1:])):
        dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy); t = 20 / n; u = 10 / n if i == 3 else t
        b += bone((p[0] + dx * t, p[1] + dy * t), (q[0] - dx * u, q[1] - dy * u), 26 - i * 2)
    return b + ''.join(ring(*p, 40) for p in P[1:4])
b = finger() + ''.join(lab(x, y, 'joint', 30, RED) + line([(x, y + 10), (px, py)], 3) for x, y, px, py in ((255, 150, 255, 222), (470, 160, 444, 240), (660, 260, 592, 332)))
b += lab(130, 500, 'bone in the palm', 27) + lead(130, 474, 150, 296) + lab(340, 420, 'finger bone 1', 27) + lead(340, 394, 340, 276) + lab(455, 490, 'finger bone 2', 27) + lead(478, 464, 500, 322) + lab(440, 560, 'finger bone 3', 27) + lead(545, 550, 592, 408)
save('expl.2', b)
b = limb([(400, -40), (400, 640)], 300, '#f3cfae')
b += path('M340,-20 L340,150 Q310,180 312,215 Q316,262 400,262 Q484,262 488,215 Q490,180 460,150 L460,-20Z', BN) + path('M340,620 L340,450 Q310,420 312,385 Q316,338 400,338 Q484,338 488,385 Q490,420 460,450 L460,620Z', BN)
b += path('M312,205 Q312,262 400,262 Q488,262 488,205 Q492,284 400,284 Q308,284 312,205Z', '#7cc0dc') + path('M312,395 Q312,338 400,338 Q488,338 488,395 Q492,316 400,316 Q308,316 312,395Z', '#7cc0dc') + f'<path d="M330,286 Q400,294 470,286 L470,314 Q400,306 330,314Z" fill="#ffe27a"/>'
for s in (-1, 1): b += limb([(400 + s * 80, 180), (400 + s * 108, 300), (400 + s * 80, 420)], 13, '#c98bb0')
b += lab(400, 90, 'bone', 32) + lab(400, 540, 'bone', 32) + lab(130, 210, 'smooth', 27) + lab(130, 242, 'cartilage', 27) + lead(205, 226, 330, 256) + lab(130, 395, 'slippery', 27) + lab(130, 427, 'liquid', 27) + lead(188, 400, 348, 300) + lab(680, 290, 'ligament', 28) + lead(614, 282, 512, 296) + lab(680, 322, '(strong band)', 25)
save('expl.3', b)
b = rect(10, 20, 385, 560, '#fdf3dc', 14) + rect(405, 20, 385, 560, '#e3f1f8', 14)
b += rect(40, 290, 90, 60, '#9a8f86', 4) + limb([(150, 320), (292, 180)], 22, '#c98a4b') + dashed([(150, 320), (350, 320)], INK, 4) + circ(142, 320, 22, '#aab4c6') + dot(142, 320, 6) + rarc('M310,215 Q340,258 340,300') + lab(85, 390, 'wall', 26) + lab(165, 255, 'hinge', 26, INK, 'end') + line([(128, 264), (138, 296)], 3) + lab(310, 140, 'door', 26) + lab(202, 480, 'a door, seen', 28) + lab(202, 514, 'from above', 28)
b += limb([(520, 130), (520, 330), (716, 218)], 96, SK2) + pl([(520, 130), (520, 330), (716, 218)], 96, SK2) + bone((520, 122), (520, 292), 26) + bone((560, 308), (712, 220), 20)
b += path('M566,302 Q560,362 518,366 Q470,362 476,312', 'none', 27) + path('M566,302 Q560,362 518,366 Q470,362 476,312', 'none', 19, BN) + circ(520, 318, 29, BN) + dashed([(520, 384), (520, 440)], INK, 4) + rarc('M735,290 Q715,395 600,432')
b += lab(520, 54, 'upper arm bone', 25) + lab(690, 150, 'forearm bone', 25) + lab(598, 500, 'your elbow,', 28) + lab(598, 534, 'from the side', 28)
save('expl.4', b)
def ballarm(hip=False):
    if hip:
        b = pl([(150, 120), (330, 260), (500, 330), (520, 700)], 330, '#f3cfae') + path('M40,70 Q170,30 250,110 Q350,150 420,210 L400,235 Q330,200 292,262 Q280,330 350,366 L338,400 Q240,410 190,330 Q60,250 40,70Z', BN)
        b += limb([(372, 296), (500, 352)], 52, BN) + limb([(520, 372), (528, 620)], 58, BN) + pl([(372, 296), (500, 352), (520, 372), (528, 620)], 52, BN) + circ(362, 292, 60, BN)
        return b + lab(150, 190, 'hip bone', 30) + lab(600, 130, 'deep cup (socket)', 28) + lead(590, 142, 404, 222) + lab(660, 260, 'ball', 30) + lead(628, 252, 400, 284) + lab(685, 480, 'thigh bone', 30) + lead(590, 470, 540, 470)
    b = pl([(190, 300), (400, 240)], 300, '#f3cfae') + pl([(430, 240), (500, 640)], 190, '#f3cfae') + path('M110,150 L300,160 Q350,170 356,200 Q336,240 362,286 Q330,300 300,290 L170,500 Q120,330 110,150Z', BN)
    return b + limb([(430, 260), (500, 560)], 46, BN) + circ(418, 240, 62, BN) + pl([(440, 290), (500, 560)], 46, BN)
b = ballarm() + f'<path d="M420,540 a84,26 0 1,0 60,-24" fill="none" stroke="{RED}" stroke-width="0"/>' + lab(190, 250, 'shoulder', 28) + lab(190, 282, 'blade', 28) + lab(300, 70, 'shallow cup (socket)', 28) + lead(310, 82, 352, 220) + lab(620, 170, 'round ball', 29) + lead(548, 176, 456, 222) + lab(672, 360, 'upper arm bone', 28) + lead(545, 352, 462, 372)
b += rarc('M600,470 C650,520 560,590 470,584 C380,578 380,520 430,500', False) + lab(690, 560, 'goes round', 28, RED)
save('expl.5', b)
b = g(path('M-150,10 L150,10 Q140,150 60,165 L-60,165 Q-140,150 -150,10Z', '#c4ccd8'), 400, 330) + circ(400, 300, 92, '#f5a63a') + ''.join(dot(x, y, 6, '#c9761c') for x, y in ((360, 270), (430, 250), (400, 300), (345, 310), (450, 300), (385, 235))) + path('M252,340 Q400,372 548,340 Q540,480 460,495 L340,495 Q260,480 252,340Z', '#c4ccd8')
b += rarc('M330,170 Q400,130 470,170') + rarc('M262,300 Q240,220 290,190') + rarc('M538,300 Q560,220 510,190') + lab(400, 90, 'the laddu rolls every way', 30) + lab(400, 435, 'steel cup', 29)
save('expl.5.0', b); save('expl.5.1', ballarm(True))
def armp(cx, bent):
    S, E = (cx, 130), (cx, 330); H = (cx + 150, 232) if bent else (cx + 12, 440)
    b = limb([S, E, H], 124 if bent else 118, SK2) + pl([S, E, H], 120, SK2) + bone(S, (cx, 312), 18) + bone((cx + 14, 330) if bent else (cx + 1, 350), H, 15)
    fr, bk = (RED, '#eeb0a0') if bent else ('#eeb0a0', RED)
    tip = (cx + 46, 308) if bent else (cx + 12, 372)
    b += pl([(cx + 16, 140), (cx + 34, 220), tip], 7, '#fff') + el(cx + 33, 222, 27 if bent else 15, 48 if bent else 76, fr) + line([(cx + 33, 272 if bent else 298), tip], 7, 'stroke="#8a6d3b"')
    b += el(cx - 34, 222, 15 if bent else 25, 76 if bent else 50, bk) + line([(cx - 34, 298 if bent else 272), (cx - 10, 340)], 7, 'stroke="#8a6d3b"')
    return b
b = rect(10, 20, 385, 560, '#fdf3dc', 14) + rect(405, 20, 385, 560, '#e3f1f8', 14) + armp(110, True) + armp(590, False)
for x, c, ws in ((320, RED, ('front', 'muscle', 'pulls')), (463, RED, ('back', 'muscle', 'pulls')), (722, INK, ('front', 'muscle', 'is long'))): b += ''.join(lab(x, (70 if c == RED else 330) + i * 32, t, 27, c) for i, t in enumerate(ws))
b += line([(270, 110), (160, 200)], 3) + line([(500, 130), (548, 200)], 3) + line([(684, 312), (628, 250)], 3) + lab(202, 550, 'The arm bends.', 30) + lab(598, 550, 'The arm opens.', 30) + lab(230, 450, 'tendon', 27) + lead(214, 422, 148, 298)
save('expl.6', b)
b = ''
for i, (t1, t2) in enumerate((('the bone', 'breaks'), ('cells build new', 'bone across it'), ('joined, a bit', 'thicker there'))):
    cx = 135 + i * 265; b += rect(cx - 125, 20, 250, 560, '#232a4d', 14) + bone((cx, 90), (cx, 440), 46, 36)
    if i == 1: b += path(f'M{cx-30},228 Q{cx-58},265 {cx-30},302 L{cx+30},302 Q{cx+58},265 {cx+30},228Z', '#ffd9a0') + ''.join(dot(cx + x, 265 + y, 5, '#b5651d') for x, y in ((-28, -12), (-10, 14), (12, -14), (28, 8), (-36, 10), (0, -4), (20, 22)))
    if i == 2: b += path(f'M{cx-25},225 Q{cx-42},265 {cx-25},305 L{cx+25},305 Q{cx+42},265 {cx+25},225Z', BN, 4) + f'<rect x="{cx-22}" y="218" width="44" height="94" fill="{BN}"/>'
    if i < 2: b += pl([(cx - 26, 262), (cx - 8, 274), (cx + 6, 256), (cx + 26, 268)], 9 if i == 0 else 4, '#232a4d')
    b += wl(cx, 515, t1, 27) + wl(cx, 549, t2, 27)
save('expl.7', b)
b = path('M40,140 L450,140 Q480,230 450,320 L40,320 Q70,230 40,140Z', BN, 5) + path('M52,178 L462,178 Q474,230 462,282 L52,282 Q62,230 52,178Z', '#d9594c') + line([(60, 215), (200, 232), (330, 212), (455, 228)], 6, 'stroke="#8e1f1a"') + line([(200, 232), (240, 160), (290, 150)], 5, 'stroke="#8e1f1a"') + line([(330, 212), (360, 300)], 5, 'stroke="#8e1f1a"')
b += lab(120, 90, 'hard bone', 28) + lead(120, 100, 120, 158) + lab(130, 400, 'soft marrow', 28) + lead(130, 372, 130, 262) + lab(340, 90, 'blood vessel', 28) + lead(330, 100, 288, 148)
b += circ(600, 400, 165, '#fff7e0') + dashed([(440, 152), (520, 256)], INK, 3) + dashed([(425, 160), (440, 360)], INK, 3)
for x, y in ((540, 320), (650, 330), (590, 410), (700, 420), (510, 430), (640, 490)):
    b += ''.join(line([(x, y), (x + 34 * math.cos(a), y + 30 * math.sin(a))], 4, 'stroke="#2f7f8f"') for a in (0.3, 1.3, 2.4, 3.5, 4.4, 5.5)) + el(x, y, 17, 12, '#59b6c4') + dot(x, y, 5)
b += lab(620, 205, 'bone cells', 28) + lab(365, 500, 'seen much', 26) + lab(365, 532, 'bigger', 26)
save('expl.7.0', b)
b = g(limb([(0, 150), (0, 330)], 100, SK2) + palm(0, 0, 1.5, 0, SK2).replace('rotate(0)', 'rotate(0)'), 400, 250, 1)
b = limb([(400, 440), (400, 640)], 112, SK2) + palm(400, 260, 1.55, 0, SK2) + pl([(400, 430), (400, 640)], 104, SK2)
for a, a2, l in ((-48, -60, 105), (-16, -19, 128), (16, 20, 122), (47, 58, 98)):
    X = lambda t: 400 + 1.55 * (a + (a2 - a) * t); Y = lambda t: 260 - 1.55 * l * t
    b += bone((400 + a * .95, 372), (X(.02), Y(0) + 16), 9) + ''.join(bone((X(u), Y(u)), (X(v), Y(v)), 8) for u, v in ((.06, .42), (.52, .74), (.84, .98)))
b += bone((345, 372), (316, 340), 9) + bone((300, 326), (266, 294), 8) + bone((258, 284), (242, 268), 7)
b += ''.join(circ(x, y, 13, BN) for x, y in ((358, 396), (386, 393), (414, 393), (442, 396), (364, 424), (390, 422), (415, 422), (440, 424))) + bone((376, 458), (376, 620), 20) + bone((428, 458), (428, 620), 13)
b += lab(640, 400, 'eight small', 28) + lab(640, 434, 'wrist bones', 28) + lead(556, 410, 456, 410) + lab(640, 545, 'two forearm bones', 27) + lead(510, 536, 440, 536) + rarc('M250,80 Q180,110 155,190', False) + rarc('M560,80 Q630,110 655,190', False) + lab(120, 235, 'side to side', 27, RED) + lab(130, 480, 'It moves up', 26) + lab(130, 512, 'and down too.', 26)
save('expl.8', b)
b = limb([(-20, 250), (330, 270)], 190, SK2) + limb([(330, 275), (520, 290)], 120, SK2) + pl([(-20, 250), (330, 270), (520, 290)], 112, SK2) + pl([(-20, 250), (330, 270)], 184, SK2) + limb([(540, 262), (660, 262), (690, 340), (620, 380)], 50, SK2) + pl([(500, 280), (560, 262), (660, 262), (690, 340), (620, 380)], 50, SK2)
b += bone((20, 215), (400, 250), 20) + bone((440, 252), (535, 258), 16) + bone((562, 260), (650, 262), 14) + bone((668, 280), (686, 330), 12) + bone((674, 352), (626, 376), 10)
b += pl([(300, 308), (420, 300), (545, 284), (640, 284), (662, 335), (640, 356)], 12, INK) + pl([(300, 308), (420, 300), (545, 284), (640, 284), (662, 335), (640, 356)], 6, '#f4e7c0') + el(190, 300, 130, 34, RED, 4)
b += lab(190, 440, 'muscle in the forearm', 28) + lead(190, 414, 190, 318) + lab(430, 500, 'long tendon', 28) + lead(430, 474, 430, 302) + lab(120, 110, 'forearm bone', 27) + lead(120, 120, 140, 224) + lab(630, 150, 'finger bones', 28) + lead(630, 160, 612, 256) + lab(660, 470, 'curled finger', 27)
b += rarc('M350,365 L250,362', False) + lab(330, 400, 'pulls', 26, RED, 'start')
save('expl.9', b)
b = path('M310,250 Q400,225 490,250 L478,600 L322,600Z', ORG) + rect(378, 205, 44, 40, SK, 4) + circ(400, 150, 62, SK) + path('M338,150 Q336,80 400,82 Q464,80 462,150 Q440,108 400,110 Q360,108 338,150Z', '#2b2440') + dot(380, 152, 5) + dot(420, 152, 5) + path('M384,178 Q400,190 416,178', 'none', 4) + path('M460,130 Q510,120 500,190', 'none', 16, '#2b2440')
b += limb([(305, 275), (210, 370), (150, 230)], 62, SK2) + limb([(495, 275), (590, 370), (650, 230)], 62, SK2) + bone((292, 290), (224, 356), 23) + bone((204, 352), (160, 250), 17) + bone((508, 290), (576, 356), 15) + bone((596, 352), (640, 250), 11)
b += limb([(150, 205), (120, 150)], 10, '#8a5a2b') + el(95, 90, 52, 66, '#fff', -28) + ''.join(line([(95 + i, 40), (95 + i, 140)], 2) for i in (-24, -8, 8, 24)) + ''.join(line([(56, 90 + i), (136, 90 + i)], 2) for i in (-24, 0, 24)) + lab(150, 470, 'racket arm:', 29) + lab(150, 504, 'thicker bones', 29) + lab(655, 470, 'other arm', 29)
save('expl.10', b)
b = rect(30, 210, 110, 180, '#8a93a8', 10) + lab(85, 430, 'X-ray', 27) + lab(85, 462, 'machine', 27) + el(430, 300, 92, 135, SK2) + circ(430, 300, 52, BN) + lab(430, 308, 'bone', 27)
for y in (195, 240, 285, 318, 360, 405): b += (rarc(f'M150,{y} L{368 if 250 < y < 350 else 625},{y}', False).replace(RED, '#2f7fb8'))
b += circ(430, 300, 52, BN) + lab(430, 309, 'bone', 27) + rect(645, 150, 40, 300, '#262a47', 4) + rect(645, 250, 40, 100, '#fff', 0) + lab(430, 100, 'a finger, cut across', 28) + lab(430, 490, 'skin and muscle', 27) + lead(430, 464, 430, 400) + lab(665, 120, 'plate', 28) + lab(740, 306, 'white', 26) + lab(740, 200, 'dark', 26) + lab(740, 420, 'dark', 26) + lab(240, 165, 'X-rays', 27, '#2f7fb8')
save('expl.11.0', b)
b = ''
BB = lambda pts: pl(pts, 15, INK) + f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{ORG}" stroke-width="10" stroke-dasharray="9 4"/>'
for i, n in enumerate(('child', 'cat', 'crow', 'fish')): b += rect(10 + (i % 2) * 395, 14 + (i // 2) * 292, 385, 280, '#fdf3dc' if i in (0, 3) else '#e3f1f8', 14) + lab(70 + (i % 2) * 395, 274 + (i // 2) * 292, n, 29)
GR = '#d9d3c7'
b += g(circ(0, -92, 32, GR) + limb([(-40, -40), (-62, 30)], 16, GR) + limb([(40, -40), (62, 30)], 16, GR) + limb([(-18, 30), (-20, 108)], 22, GR) + limb([(18, 30), (20, 108)], 22, GR) + path('M-40,-54 Q0,-66 40,-54 L32,40 L-32,40Z', GR) + BB([(0, -62), (0, 36)]), 215, 160)
b += limb([(665, 120), (735, 90), (750, 50)], 12, GR) + ''.join(limb([(x, 150), (x, 225)], 17, GR) for x in (560, 590, 640, 665)) + el(612, 140, 76, 38, GR) + poly([(498, 84), (500, 48), (520, 70)], GR) + poly([(530, 68), (550, 46), (552, 84)], GR) + circ(525, 100, 34, GR) + dot(512, 98, 4) + BB([(548, 116), (600, 112), (665, 120), (735, 90), (748, 56)])
b += limb([(215, 490), (205, 525), (215, 556)], 7, '#8a8577') + limb([(240, 490), (232, 525), (244, 556)], 7, '#8a8577') + path('M300,350 Q270,340 262,380 Q190,400 150,470 L90,520 L165,512 Q240,520 285,460 Q300,420 296,384 L340,374Z', GR) + dot(290, 368, 5) + BB([(276, 384), (264, 420), (225, 460), (170, 492)])
b += path('M470,455 Q560,370 680,440 L745,395 L735,455 L745,515 L680,470 Q560,540 470,455Z', GR) + dot(505, 445, 5) + BB([(530, 455), (620, 452), (735, 455)]) + lab(322, 90, 'backbone', 25) + lead(312, 100, 222, 130)
save('expl.13', b)
def legs(named):
    b = rect(10, 20, 385, 560, '#fdf3dc', 14) + rect(405, 20, 385, 560, '#e3f1f8', 14)
    H = [(170, 60), (225, 240), (165, 430), (235, 500)]; C = [(590, 120), (640, 225), (560, 360), (610, 500)]
    b += limb(H[:3], 74, SK) + limb(H[2:], 40, SK) + pl(H, 40, SK) + path('M455,20 L790,20 L790,90 Q760,250 650,268 Q560,262 455,190Z', '#4a4858') + limb(C[1:], 15, '#77736c') + limb([(590, 502), (668, 502)], 10, '#77736c') + dashed([C[0], C[1]], '#fff', 5)
    col = ('#f2a33a', '#2fa79b', '#8b6bb5')
    for P in (H, C):
        for p, c in zip(P[1:], col): b += circ(*p, 20, c if named else '#fff')
    if named:
        for (x, y), t in zip(((305, 250), (262, 428), (300, 515)), ('knee', 'ankle', 'toes')): b += lab(x, y, t, 30)
        b += f'<text x="715" y="180" text-anchor="middle" style="font:700 30px sans-serif;fill:#fff">knee</text>' + lab(480, 370, 'ankle', 30) + lab(706, 545, 'toes', 30)
    return b + lab(110, 565, 'you, on tiptoe', 27) .replace('x="110"', 'x="150"') + lab(500, 565, 'a crow', 28)
save('expl.13.1', legs(True))
b = lab(210, 60, 'ant: hard outside', 30) + lab(600, 60, 'earthworm: water inside', 28).replace('x="600"', 'x="605"')
for x, k in ((190, -1), (220, 0), (250, 1)): b += limb([(x, 300), (x + k * 50 - 20, 380), (x + k * 75 - 10, 480)], 8, '#7a3f22') + dot(x + k * 50 - 20, 380, 10, YEL) + f'<circle cx="{x+k*50-20}" cy="380" r="10" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
b += el(110, 280, 78, 52, '#c98b66') + el(220, 280, 44, 32, '#c98b66') + circ(310, 262, 42, '#c98b66') + dot(326, 250, 6) + line([(330, 226), (360, 180), (385, 190)], 5) + path('M38,262 Q110,200 182,262', 'none', 9, '#7a3f22')
b += lab(120, 165, 'hard covering', 27) + lead(120, 176, 110, 230) + lab(300, 540, 'joints in the legs', 27) + lead(290, 512, 281, 390)
W = 'M460,330 Q520,210 590,310 T740,290'
b += path(W, 'none', 78) + path(W, 'none', 70, '#d98f86') + path(W, 'none', 38, '#8fd0ea') + lab(600, 440, 'water in here', 28) + lead(600, 412, 600, 322) + lab(600, 190, 'soft skin and muscles', 26) + lead(560, 200, 532, 238)
save('expl.14', b)

# --- opening, flashcards
b = rect(10, 20, 385, 560, '#fdf3dc', 14) + rect(405, 20, 385, 560, '#e3f1f8', 14)
b += limb([(60, 420), (60, 330)], 110, SK) + limb([(80, 330), (180, 230), (290, 250), (330, 350)], 52, SK) + pl([(60, 420), (70, 330), (180, 230)], 52, SK) + lab(202, 540, 'Where does it bend?', 29)
b += g(kid(0, 0, [(0, -226), (70, -226), (134, -226)], 1.1), 540, 500) + rarc('M690,190 C760,200 770,320 690,330', False) + lab(598, 540, 'Which joint goes round?', 27)
save('hook', b)
b = ROOM + beam(330, 270, 700, 250, 88) + kid(150, 520, [(0, -226), (50, -208), (36, -150)], 1.28, shirt='#4a90c2') + kid(240, 520, [(0, -226), (52, -236), (100, -240)], .9) + torch(345, 304, -3, .8) + rarc('M640,140 Q600,250 640,370') + f'<text x="520" y="120" style="font:700 80px sans-serif;fill:#fff">?</text>'
b = ROOM + beam(385, 304, 700, 250, 88) + kid(130, 520, [(0, -226), (-20, -180), (-10, -130)], 1.28, shirt='#4a90c2') + kid(250, 520, [(0, -226), (52, -236), (100, -240)], .95) + torch(365, 292, -4, .85) + f'<text x="540" y="140" style="font:700 84px sans-serif;fill:#fff">?</text>'
save('summary', b)
b = rect(10, 20, 385, 560, '#fdf3dc', 14) + rect(405, 20, 385, 560, '#e3f1f8', 14) + circ(200, 270, 80, '#f5a63a') + path('M75,290 Q200,320 325,290 Q318,410 250,425 L150,425 Q82,410 75,290Z', '#c4ccd8') + lab(200, 500, 'a laddu in a cup', 29)
b += f'<svg x="409" y="24" width="377" height="552" viewBox="409 24 377 552">{g(ballarm(), 400, 120, .6)}</svg>' + lab(600, 548, 'your shoulder', 29) + lab(500, 80, 'cup', 29) + lead(515, 92, 615, 246) + lab(700, 80, 'ball', 29) + lead(698, 92, 660, 250)
save('term.4', b)
b = limb([(330, 40), (380, 260), (330, 420)], 120, SK2) + limb([(330, 430), (480, 520)], 70, SK2) + pl([(330, 40), (380, 260), (330, 420), (420, 484)], 76, SK2) + pl([(330, 40), (380, 260), (335, 400)], 112, SK2) + line([(40, 566), (760, 566)], 4)
b += el(312, 170, 36, 100, RED, -10) + pl([(324, 268), (322, 340), (292, 430)], 18, INK) + pl([(324, 268), (322, 340), (292, 430)], 11, '#f4e7c0') + el(318, 446, 40, 24, BN, 25) + lab(130, 160, 'calf muscle', 30) + lead(216, 152, 296, 160) + lab(150, 350, 'tendon', 32, RED) + lead(206, 342, 312, 362) + lab(130, 480, 'heel bone', 30) + lead(206, 470, 300, 450)
save('term.6', b)

# --- steps
def sidehand(dots=False, bend=True):
    b = limb([(-30, 400), (150, 400)], 100, ORG) + limb([(190, 400), (330, 400)], 130, SK) + limb([(360, 440), (440, 440)], 40, SK) + limb([(360, 400), (450, 400)], 40, SK)
    P = [(360, 345), (500, 290), (600, 340), (640, 430)]
    return b + limb(P, 44, SK) + pl([(300, 380), P[0], P[1]], 44, SK)
save('setup.a1.0', sidehand() + rarc('M560,200 Q680,220 712,330', False) + lab(400, 110, 'bend it very slowly', 32))
H = palm(400, 300, 1.7); D = ''
for a, a2, l in ((-48, -60, 105), (-16, -19, 128), (16, 20, 122), (47, 58, 98)): D += ''.join(dot(400 + 1.7 * (a + (a2 - a) * t), 300 - 1.7 * l * t, 9, RED) for t in (0, .47, .78))
D += dot(400 - 1.7 * 66, 300 + 1.7 * 52, 9, RED) + dot(400 - 1.7 * 86, 300 + 1.7 * 26, 9, RED)
save('setup.a1.2', H + D + limb([(820, 150), (680, 170)], 90, '#4a90c2') + limb([(640, 172), (580, 165), (446, 182)], 34, '#a5683f') + limb([(650, 180), (620, 190)], 62, '#a5683f') + lab(640, 300, 'touch and count', 29))
b = palm(300, 290, 1.2) + g(rect(-13, -90, 26, 130, '#fff', 6) + rect(-13, -90, 26, 44, RED, 6) + poly([(-10, 40), (10, 40), (0, 66)], RED), 600, 250, 1.4, 20) + lab(300, 560, 'your hand', 30) + lab(600, 400, 'a washable', 29) + lab(600, 434, 'sketch pen', 29)
save('flow.a1', b)
save('setup.a2.0', sock(180, 300) + rarc('M60,300 L155,300', False) + lab(400, 440, 'an empty sock', 31) + lab(92, 250, 'hold here', 28, RED))
save('setup.a2.1', ruler(20, 290, 300) + sock(330, 290, 400) + rarc('M100,210 L290,210', False) + lab(170, 370, 'ruler', 31) + lab(540, 410, 'sock', 31) + lab(195, 180, 'push in', 29, RED))
save('setup.a2.2', pencil(20, 290, 130) + pencil(170, 290, 130) + sock(330, 290, 400) + rarc('M100,210 L290,210', False) + lab(160, 370, 'two pencils', 31) + lab(540, 410, 'sock', 31) + lab(195, 180, 'push in', 29, RED))
save('flow.a2', sock(170, 140) + ruler(170, 320, 420) + pencil(170, 450, 200) + pencil(410, 450, 200) + lab(400, 235, 'an old long sock', 29) + lab(380, 390, 'a 30-centimetre ruler', 29) + lab(390, 520, 'two pencils', 29))
b = g(rect(-60, -170, 120, 330, '#b9d6ea', 24) + rect(-56, -60, 112, 216, '#5aa7dc', 20) + rect(-34, -215, 68, 50, '#2f66b0', 8), 400, 300) + lab(400, 530, 'a bottle full of water', 32)
save('flow.a3', b)
CH = lambda x: rect(x, 365, 130, 20, '#d9a050', 4) + limb([(x + 14, 385), (x + 14, 525)], 10, '#d9a050') + limb([(x + 116, 385), (x + 116, 525)], 10, '#d9a050') + limb([(x + 120, 365), (x + 120, 250)], 12, '#d9a050')
save('setup.a4.1', line([(30, 540), (770, 540)], 4) + CH(470) + kid(300, 540, [(0, -226), (50, -190), (122, -178)], 1.45, tip=True, bend=True) + lab(140, 300, 'look from', 29) + lab(140, 334, 'the side', 29))
save('setup.a4.2', legs(False))
b = limb([(-30, 250), (420, 250)], 120, SK) + limb([(440, 260), (600, 260)], 96, SK) + pl([(300, 250), (560, 258)], 92, SK) + limb([(600, 225), (690, 235), (690, 300), (620, 300)], 34, SK) + limb([(600, 262), (670, 270)], 30, SK)
b += limb([(190, 640), (190, 420)], 84, '#a5683f') + path('M140,330 Q130,420 160,440 L225,440 Q250,420 240,330Z', '#a5683f') + ''.join(limb([(x, 340), (x, 190)], 22, '#a5683f') for x in (150, 176, 202, 228)) + rarc('M730,180 Q780,260 720,340', False) + lab(560, 130, 'curl your fingers', 30) + lab(430, 430, 'feel your forearm', 30, INK, 'start').replace('x="430"', 'x="300"')
save('setup.c1.0', b)
def table(x0=60, y0=50, q=False):
    rows = ('shoulder', 'elbow', 'wrist', 'big knuckle', 'middle joint'); b = rect(x0, y0, 680, 500, '#fff', 6)
    for i, h in enumerate(('Joint', 'My guess', 'The light drew')): b += lab(x0 + (20, 250, 455)[i], y0 + 50, h, 28, TEAL, 'start')
    for i, r in enumerate(rows): b += line([(x0, y0 + 75 + i * 85), (x0 + 680, y0 + 75 + i * 85)], 3) + lab(x0 + 20, y0 + 128 + i * 85, r, 29, INK, 'start')
    return b + line([(x0 + 230, y0), (x0 + 230, y0 + 500)], 3) + line([(x0 + 435, y0), (x0 + 435, y0 + 500)], 3)
PC = lambda x, y, r: g(rect(-60, -10, 120, 20, '#f6c744', 3) + poly([(60, -10), (60, 10), (86, 0)], '#f2d9b0'), x, y, 1, r)
save('setup.e1.0', table() + PC(405, 190, 215)); save('setup.e1.6', table() + ''.join(lab(595, 185 + i * 85, '?', 44, RED) for i in range(5)))
save('setup.e1.1', ROOM + beam(300, 297, 700, 290, 46) + kid(200, 520, [(0, -226), (30, -170), (70, -208)], 1.05) + torch(287, 300, -2, .8) + f'<path d="M210,548 L680,548" stroke="#fff" stroke-width="4" stroke-dasharray="12 9"/>' + wl(440, 585, 'two big steps', 28))
save('setup.e1.2', ROOM + beam(365, 278, 700, 270, 50) + kid(180, 520, [(0, -226), (66, -228), (128, -230)], 1.08) + torch(338, 272, 0, .85) + ring(180, 276, 36, '#fff') + wl(330, 110, 'move only here', 29) + f'<path d="M300,122 L204,240" stroke="#fff" stroke-width="4"/>' + wl(300, 220, 'arm straight', 25, 'start'))
save('setup.e1.3', ROOM + beam(330, 372, 700, 365, 50) + kid(190, 520, [(0, -226), (0, -140), (84, -140)], 1.08) + torch(302, 369, 0, .85) + limb([(20, 300), (130, 312), (186, 318)], 34, '#a5683f') + limb([(-20, 300), (60, 304)], 48, '#4a90c2') + ring(190, 369, 36, '#fff') + wl(330, 490, 'move only here', 29) + f'<path d="M300,464 L220,394" stroke="#fff" stroke-width="4"/>' + wl(140, 90, 'a grown-up holds', 26) + wl(140, 122, 'your upper arm still', 26).replace('x="140"', 'x="150"') )
save('setup.e1.4', ROOM + beam(520, 300, 700, 295, 40) + rect(0, 345, 385, 30, '#d9a050', 4) + rect(40, 375, 26, 225, '#b9823c', 2) + limb([(-20, 306), (230, 308)], 56, ORG) + limb([(250, 310), (345, 310)], 40, SK) + limb([(380, 308), (425, 306)], 54, SK) + torch(480, 302, 0, .95) + limb([(190, 120), (190, 250)], 62, '#4a90c2') + limb([(166, 268), (214, 268)], 44, '#a5683f') + ring(362, 310, 44, '#fff') + wl(400, 470, 'move only here', 29) + '<path d="M390,442 L368,360" stroke="#fff" stroke-width="4"/>' + wl(330, 110, 'a grown-up presses', 26, 'start') + wl(330, 142, 'your arm down gently', 26, 'start'))
def up_hand(cx, low):
    b = limb([(cx, 640), (cx, 430)], 76, SK) + rect(cx - 62, 300, 124, 130, SK, 24) + limb([(cx + 50, 320), (cx + 58, 250)], 27, SK) + limb([(cx + 22, 310), (cx + 26, 236)], 28, SK) + pl([(cx, 420), (cx, 330)], 90, SK)
    b += limb([(cx - 36, 310), (cx - 40, 110)], 31, SK) + dot(cx - 40, 108, 10, RED) + limb([(cx - 48, 390), (cx - 96, 340)], 27, SK)
    G = '#8a5433'
    if low: b += limb([(cx - 190, 255), (cx - 120, 255)], 50, '#4a90c2') + limb([(cx - 110, 246), (cx - 20, 246)], 22, G) + limb([(cx - 110, 272), (cx - 22, 272)], 20, G) + ring(cx - 38, 205, 27)
    else: b += limb([(cx + 180, 385), (cx + 130, 385)], 50, '#4a90c2') + limb([(cx + 110, 372), (cx - 30, 372)], 24, G) + limb([(cx + 110, 402), (cx - 26, 402)], 24, G) + ring(cx - 36, 302, 30)
    return b
save('setup.e1.5', rect(8, 20, 388, 560, '#fdf3dc', 14) + rect(404, 20, 388, 560, '#e3f1f8', 14) + f'<svg x="12" y="24" width="380" height="552" viewBox="12 24 380 552">{up_hand(190, False)}</svg><svg x="408" y="24" width="380" height="552" viewBox="408 24 380 552">{up_hand(620, True)}</svg>' + lab(280, 70, 'big knuckle', 28, RED) + lab(660, 70, 'middle joint', 28, RED))
b = line([(20, 560), (780, 560)], 4) + kid(560, 560, [(0, -226), (-60, -150), (-10, -96)], 1.5, shirt='#4a90c2', hair=False).replace('scale(1.5)', 'scale(-1.45 1.45)') + kid(200, 560, [(0, -226), (64, -190), (130, -206)], 1.1)
b += rect(40, 30, 330, 84, '#fff', 20) + poly([(215, 112), (255, 112), (228, 150)], '#fff') + lab(205, 82, 'May I press here?', 31)
save('setup.e2.2', b)
b = rect(130, 50, 540, 500, '#fff', 8)
for y, c, t in ((190, RED, 'hard bone'), (390, '#3f86d6', 'squashes or bends')): b += circ(200, y, 30, c) + lab(250, y + 10, t, 31, INK, 'start') + rect(550, y - 45, 90, 90, '#fff7e0', 8)
save('setup.e2.3', b + lab(588, 108, 'how many?', 25))
b = rect(130, 60, 540, 480, '#fff', 8) + lab(400, 120, 'Points', 34, TEAL)
for i, (n, c) in enumerate((('Player 1', 3), ('Player 2', 2), ('Player 3', 4))): b += line([(130, 150 + i * 130), (670, 150 + i * 130)], 3) + lab(160, 228 + i * 130, n, 31, INK, 'start') + ''.join(line([(380 + j * 36, 190 + i * 130), (380 + j * 36, 245 + i * 130)], 7, f'stroke="{RED}"') for j in range(c))
save('setup.g1.3', b)
def card(x, y, w, h, body, r=0): return g(rect(-w / 2, -h / 2, w, h, '#fff', 8) + body, x, y, 1, r)
b = card(400, 60, 90, 90, skull(0, 4, .68)) + card(400, 175, 150, 120, ribs(0, -42, 6, 46, 14)) + card(400, 265, 60, 50, spine(0, -20, 20)) + card(400, 335, 120, 76, hipb(0, -5, .7))
for s in (-1, 1): b += card(400 + s * 130, 170, 56, 110, bone((0, -38), (0, 38), 12)) + card(400 + s * 130, 290, 56, 110, bone((-9, -38), (-9, 38), 7) + bone((11, -38), (11, 38), 6)) + card(400 + s * 48, 430, 60, 100, bone((0, -34), (0, 34), 14)) + card(400 + s * 48, 545, 60, 100, bone((-10, -34), (-10, 34), 9) + bone((13, -34), (13, 34), 5))
save('setup.g2.2', b + limb([(820, 440), (690, 400)], 74, ORG) + limb([(640, 380), (600, 370), (556, 246)], 30, SK).replace('556,246', '560.0,240') + limb([(660, 390), (620, 385)], 66, SK) + lab(190, 440, 'Which kind', 30).replace('x="190"', 'x="150"') + lab(150, 476, 'of joint?', 30))
CD = ((150, 200, -9, skull(0, -20, 1.2), 'skull'), (400, 170, 4, ribs(0, -75, 7, 62, 17) + spine(0, -80, 45, 14), 'ribs'), (650, 200, 9, bone((-34, 42), (34, -66), 20), 'thigh bone'), (270, 440, -5, spine(0, -85, 50, 30), 'backbone'), (530, 440, 6, hipb(0, -25, 1.3), 'hip bone'))
save('flow.g2', ''.join(card(x, y, 205, 235, bd + lab(0, 98, t, 27), r) for x, y, r, bd, t in CD))
b = rect(190, 10, 420, 580, '#f2efe4', 4) + ''.join(line([(190, y), (610, y)], 2, 'stroke="#d8d2c0"') for y in range(40, 590, 30)) + path('M345,128 Q338,20 400,18 Q462,20 455,128 Q500,138 520,190 L565,410 L530,416 L484,250 L488,360 L492,575 L412,575 L402,380 L392,575 L310,575 L312,360 L316,250 L270,416 L235,410 L280,190 Q300,138 345,128Z', '#fffdf5') + skeleton(400, True, True, False) + ring(445, 454, 34) + lab(690, 440, 'a joint', 30, RED) + line([(640, 436), (482, 450)], 4, f'stroke="{RED}"') + lab(95, 400, 'leg', 29) + lab(95, 434, 'bones', 29) + lead(135, 410, 350, 400)
save('setup.p1.2', b)

# --- drawn in place of photographs
b = rect(225, 20, 350, 560, '#20253b', 10)
GREY = '#59617a'
b += pl([(400, 440), (400, 526)], 96, GREY) + ''.join(pl([(400 + 1.35 * a, 270), (400 + 1.35 * a2, 270 - 1.35 * l)], 34, GREY) for a, a2, l in ((-48, -60, 105), (-16, -19, 128), (16, 20, 122), (47, 58, 98))) + pl([(330, 365), (262, 285)], 36, GREY) + f'<rect x="316" y="250" width="168" height="180" rx="40" fill="{GREY}"/>'
wb = lambda p, q, w: pl([p, q], w, '#f4f6ff') + dot(*p, w * .8, '#f4f6ff') + dot(*q, w * .8, '#f4f6ff')
for a, a2, l in ((-48, -60, 105), (-16, -19, 128), (16, 20, 122), (47, 58, 98)):
    X = lambda t: 400 + 1.35 * (a + (a2 - a) * t); Y = lambda t: 270 - 1.35 * l * t
    b += wb((400 + a * .85, 366), (X(0), 282), 9) + ''.join(wb((X(u), Y(u)), (X(v), Y(v)), 8) for u, v in ((.05, .42), (.53, .74), (.85, .98)))
b += wb((350, 372), (322, 344), 9) + wb((308, 330), (284, 304), 8) + wb((275, 294), (264, 282), 7)
b += ''.join(dot(x, y, 11, '#f4f6ff') for x, y in ((364, 386), (388, 384), (412, 384), (436, 386), (368, 411), (391, 409), (414, 409), (437, 411))) + pl([(380, 442), (380, 540)], 22, '#f4f6ff') + pl([(424, 442), (424, 540)], 15, '#f4f6ff')
b += lab(110, 190, 'bones look', 29) + lab(110, 224, 'white', 29) + line([(190, 205), (225, 205)], 3) + line([(225, 205), (372, 205)], 3, 'stroke="#ffe98a"') + dot(372, 205, 6, YEL) + lab(688, 340, 'skin and', 27) + lab(688, 372, 'muscle look', 27) + lab(688, 404, 'grey', 27) + line([(575, 332), (618, 332)], 3) + line([(474, 332), (575, 332)], 3, 'stroke="#ffe98a"') + dot(474, 332, 6, YEL)
save('expl.11', b); save('term.11', b)
b = rect(20, 20, 250, 560, '#e9dcc3', 4) + rect(290, 20, 490, 560, '#c98a4b', 4) + ''.join(line([(310, y), (760, y + 8)], 2, 'stroke="#a8703a"') for y in range(70, 580, 62))
b += rect(150, 170, 122, 260, '#b4bdcc', 8) + rect(288, 170, 122, 260, '#b4bdcc', 8) + ''.join(rect(262, 166 + i * 54, 36, 52, '#8f99ab' if i % 2 else '#cfd6e2', 6) for i in range(5))
b += ''.join(circ(x, y, 12, '#7c8596') + line([(x - 7, y - 7), (x + 7, y + 7)], 3) for x in (190, 370) for y in (210, 300, 390))
b += lab(145, 110, 'door frame', 30) + lab(550, 110, 'door', 30) + lab(590, 290, 'The door turns', 29) + lab(590, 324, 'round this pin.', 29) + lead(484, 300, 290, 300)
save('expl.4.0', b)
b = rect(10, 20, 385, 560, '#fdf3dc', 14) + rect(405, 20, 385, 560, '#e3f1f8', 14)
Gp = [(120 + i * 22, 130 + i * 50) for i in range(8)]
b += pl([(95, 95), (280, 500), (400, 560)], 0, INK) + limb([(108, 118), (276, 486)], 92, '#f0cf8f') + limb([(118, 92), (50, 130)], 46, '#f0cf8f') + pl([(108, 118), (276, 486)], 88, '#f0cf8f') + limb([(118, 62), (122, 40)], 8, '#8a5a2b') + dot(92, 98, 6)
for i in range(7): x, y = Gp[i]; b += bone((x, y), (x + 18, y + 41), 20, 12) + lab(x + 76, y + 32, str(i + 1), 26)
b += limb([(598, 250), (598, 400)], 90, SK2) + circ(598, 180, 88, SK2) + limb([(510, 440), (686, 440)], 80, SK2) + pl([(598, 250), (598, 440)], 86, SK2) + pl([(510, 440), (686, 440)], 76, SK2) + ''.join(rect(576, 268 + i * 19, 44, 15, BN, 5, 'style="stroke-width:3"') for i in range(7))
b += ''.join(lab(660 + (i % 2) * 30, 282 + i * 19, str(i + 1), 23) for i in range(7)) + lab(202, 560, 'giraffe: 7 long bones', 29) + lab(598, 560, 'you: 7 short bones', 29)
save('expl.13.0', b)
# a3: a child on a chair, seen from the front, one arm hanging past the edge of the seat; g1 step 3; the backbone
def sitting(up):
    b = rect(310, 200, 200, 200, '#d9a050', 10) + line([(40, 560), (760, 560)], 4) + ''.join(limb([(x, 430), (x, 552)], 14, '#d9a050') for x in (306, 514)) + rect(290, 408, 240, 30, '#d9a050', 6)
    b += ''.join(limb([(x, 410), (x + d, 535)], 40, PUR) + el(x + d * 1.4, 552, 34, 14, SK) for x, d in ((372, -6), (448, 6)))
    b += path('M335,232 Q410,208 485,232 L492,420 L328,420Z', ORG) + rect(394, 196, 32, 30, SK, 4) + circ(410, 140, 64, SK) + path('M346,140 Q344,68 410,70 Q476,68 474,140 Q450,100 410,102 Q370,100 346,140Z', '#2b2440') + circ(352, 84, 20, '#2b2440') + circ(468, 84, 20, '#2b2440')
    b += dot(388, 148, 5.5) + dot(432, 148, 5.5) + line([(392, 172), (410, 180), (428, 172)], 4)
    bot = lambda x, y: rect(x - 19, y, 38, 84, '#8fd0f2', 9) + rect(x - 11, y - 16, 22, 18, '#2f6fb0', 4)
    a = [(340, 256), (262, 330), (212, 246)] if up else [(340, 256), (264, 330), (250, 428)]
    if up: b += bot(212, 190) + limb(a, 26, SK) + el(212, 244, 24, 18, SK)
    else: b += limb(a, 26, SK) + bot(250, 446) + el(250, 440, 22, 18, SK)
    b += limb([a[0], ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)], 32, ORG) + (el(296, 284, 26, 20, SK, -45) if up else '')
    return b + limb([(480, 256), (506, 340), (400, 336), (304, 290)], 24, SK) + el(300, 288, 22, 17, SK, 30)
save('setup.a3.0', sitting(False) + lab(140, 215, 'feel here') + lead(150, 226, 282, 284) + lab(118, 400, 'arm hangs') + lab(118, 434, 'straight down') + lab(660, 300, 'The arm hangs', 26) + lab(660, 332, 'past the edge', 26) + lab(660, 364, 'of the chair.', 26))
save('setup.a3.1', sitting(True) + rarc('M128,400 Q92,300 142,214', False) + lab(120, 448, 'lift slowly') + lab(672, 280, 'keep feeling') + lab(672, 314, 'the upper arm') + lead(566, 296, 322, 290))
chair = limb([(470, 262), (470, 545)], 13, '#d9a050') + limb([(600, 415), (600, 545)], 13, '#d9a050') + rect(460, 402, 152, 22, '#d9a050', 5) + limb([(470, 480), (600, 480)], 8, '#d9a050')
heel = circ(672, 168, 108, '#dff0f8') + f'<clipPath id="hc"><circle cx="672" cy="168" r="104"/></clipPath><g clip-path="url(#hc)">' + path('M640,40 L724,40 C716,110 700,140 716,170 L780,232 L760,262 L690,236 C660,236 630,226 634,196 C644,160 646,110 640,40Z', SK) + pl([(663, 50), (665, 130), (656, 192)], 21, INK) + pl([(663, 50), (665, 130), (656, 192)], 14, BN) + '</g>'
save('setup.a3.2', line([(30, 550), (770, 550)], 4) + chair + kid(290, 548, [(0, -226), (60, -196), (122, -200)], 1.4, tip=True) + heel + lab(672, 312, 'the cord') + lab(672, 344, 'above your heel', 26) + arrow(150, 440, 262, 496) + lab(130, 395, 'feel the cord', 27) + lab(130, 427, 'here', 27))
girl = path('M215,600 Q215,440 330,425 L470,425 Q585,440 585,600Z', '#e77ba8') + rect(372, 372, 56, 62, SK, 6) + ''.join(limb([(400 + m * 118, 300), (400 + m * 134, 400), (400 + m * 124, 470)], 26, '#2b2440') + circ(400 + m * 130, 420, 12, RED) for m in (-1, 1)) + circ(400, 255, 132, SK) + path('M268,262 Q258,112 400,114 Q542,112 532,262 Q500,180 400,172 Q300,180 268,262Z', '#2b2440')
girl += dot(348, 250, 9) + dot(452, 250, 9) + path('M388,270 Q378,300 400,304 Q422,300 412,270', 'none', 5) + path('M360,338 Q400,366 440,338', 'none', 6)
save('setup.g1.2', girl + limb([(585, 590), (690, 470), (600, 330)], 40, SK) + limb([(590, 322), (500, 300), (430, 294)], 22, SK) + el(604, 330, 40, 34, SK) + limb([(215, 590), (120, 500)], 40, SK) + rect(40, 300, 170, 200, '#fffdf4', 10) + lab(125, 375, 'The tip', 26) + lab(125, 410, 'of your', 26) + lab(125, 445, 'nose', 26) + el(128, 498, 40, 24, SK))
b = line([(40, 560), (760, 560)], 4) + limb([(262, 330), (268, 440), (262, 545)], 50, PUR) + el(280, 553, 42, 14, SK) + limb([(545, 320), (560, 420), (556, 500)], 26, SK)
bumps = [(252, 262), (276, 238), (304, 219), (334, 206), (366, 198), (400, 195), (434, 196), (468, 202), (500, 212), (530, 227), (556, 246)]
b += ''.join(circ(x, y + 5, 14, ORG) for x, y in bumps) + path('M225,350 C230,240 320,190 420,196 C520,200 590,250 590,320 C588,368 540,366 500,340 C430,300 350,330 300,372 Q240,390 225,350Z', ORG) + circ(622, 378, 56, SK) + path('M572,404 Q560,330 606,320 Q668,314 680,372 Q640,352 612,376 Q606,410 572,404Z', '#2b2440') + dot(648, 398, 5)
b += limb([(760, 60), (640, 96), (520, 130)], 36, '#a5683f') + limb([(520, 130), (478, 158), (470, 184)], 17, '#a5683f') + rarc('M430,150 Q320,150 246,216', False)
save('term.10', b + lab(200, 70, 'A row of bumps:', 29) + lab(200, 106, 'the backbone', 29) + lab(640, 190, "a grown-up's finger", 25))
# a picture card of the game: Your hip
b = f'<rect width="800" height="600" fill="#f3e4cb"/>' + ''.join(limb([(x, 440), (x + d, 640)], 92, '#4f7f9c') for x, d in ((345, -14), (455, 14))) + limb([(285, 110), (212, 260), (262, 372)], 42, SK) + limb([(515, 110), (590, 250), (606, 420)], 42, SK) + limb([(285, 110), (244, 190)], 56, '#e0a030') + limb([(515, 110), (556, 190)], 56, '#e0a030')
b += path('M280,60 Q400,20 520,60 L514,300 L540,470 Q400,500 260,470 L286,300Z', '#e0a030') + path('M262,452 Q400,484 538,452', 'none', 10, '#a8442a') + rect(364, -30, 72, 80, SK, 10) + path('M350,38 Q400,92 450,38', 'none', 8, '#a8442a') + line([(400, 76), (400, 190)], 4) + ''.join(dot(400, y, 7, '#a8442a') for y in (110, 145, 180)) + el(268, 376, 34, 26, SK, 30)
save('card.skeleton-L2-g1-0-15', b + f'<circle cx="502" cy="378" r="72" fill="none" stroke="{RED}" stroke-width="13"/>')
