"""Code-drawn diagrams and flat-lays for Science units (batch h512).
python3 app/build/drawings_py/l45_h512.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h382 as H
from l45_h382 import *
H.out.clear()
out = H.out

# ---------- extra flat-lay objects ----------
def o_wool(): return circ(0, 0, 34, '#e8593b') + ''.join(f'<path d="M{-30+k*6},{-20+k*8} Q0,{-8+k*6} {30-k*5},{-16+k*9}" fill="none" stroke="#a83a24" stroke-width="2.5"/>' for k in range(4)) + path('M30,10 Q56,30 70,20', 'none', 4, '#e8593b')
def o_beanbowl(c='#f0d490'): return o_bowl('#e8b058', c)
def o_puffed(): return o_bowl('#e8b058', '#fff1d0') + ''.join(circ(x, y, 9, '#fff8e8') for x, y in ((-28, -22), (-6, -30), (18, -24), (38, -18), (-14, -16), (8, -14)))
def o_mustard(): return o_bowl('#e8b058', '#3a2c28') + ''.join(circ(x, y, 4, '#6b4a3a') for x, y in ((-30, -20), (-8, -26), (14, -20), (34, -22), (0, -14)))
def o_rice(): return o_bowl('#e8b058', '#fff8e8') + ''.join(el(x, y, 6, 3, '#fffdf5', r) for x, y, r in ((-30, -22, 20), (-8, -28, -20), (14, -22, 40), (34, -20, 0), (0, -14, 10)))
def o_magnifier(): return circ(-10, -10, 30, '#e8f6fc') + thin(12, 12, 50, 50, INK, 12) + thin(12, 12, 50, 50, '#a9794a', 7)
def o_feather(): return path('M-50,30 Q-30,-40 40,-40 Q30,20 -50,30Z', '#bfe3f5') + thin(-54, 34, 30, -34, INK, 3)
def o_graph(): return sheet(0, 0, 90, 100, -3) + ''.join(thin(-40 + k * 10, -46, -40 + k * 10, 46, '#9bd8a8', 1.5) + thin(-42, -44 + k * 10, 42, -44 + k * 10, '#9bd8a8', 1.5) for k in range(9))
def o_bigpaper(): return sheet(0, 0, 120, 90, -3)
def o_prawn(): return path('M-50,10 Q-40,-36 10,-34 Q44,-30 40,4 Q30,-14 6,-12 Q-20,-8 -30,20Z', '#f2a07a') + ''.join(thin(-30 + k * 12, -22 + k, -26 + k * 12, 0, INK, 2) for k in range(4)) + thin(40, 4, 62, -16, INK, 3) + thin(40, 4, 60, 18, INK, 3) + dot(30, -18, 3)
def o_booklet2(): return sc(rect(-34, -42, 68, 84, '#fff', 3) + rect(-34, -42, 14, 84, '#4aa3df', 2) + thin(-12, -26, 20, -26, '#9bb8d8', 2) + thin(-12, -14, 20, -14, '#9bb8d8', 2) + thin(-12, -2, 20, -2, '#9bb8d8', 2) + circ(-27, -26, 3, GREY) + circ(-27, 22, 3, GREY), 0, 0, 1, -6)
def o_bindis(): return ''.join(circ(x, y, 14, c) for x, y, c in ((-34, -10, RED), (0, 10, RED), (34, -14, RED), (-10, 38, RED), (28, 30, RED)))
def o_stopwatch(): return circ(0, 6, 38, '#fff') + rect(-8, -50, 16, 12, GREY, 3) + thin(0, 6, 0, -22, INK, 4) + thin(0, 6, 18, 14, RED, 3) + dot(0, 6, 4)
def o_cocoa(): return o_salt('#6b3a22')
def o_bucket(): return f'<path class="o" d="M-44,-34 L44,-34 L34,42 L-34,42Z" fill="#4aa3df"/>' + path('M-44,-34 Q0,-72 44,-34', 'none', 4)
def o_dough(): return el(0, 4, 46, 34, '#f3dfb0') + path('M-24,-6 Q0,-18 24,-6', 'none', 2.5)
def o_rolling(): return sc(rect(-40, -14, 80, 28, '#d9a566', 10) + thin(-62, 0, -40, 0, '#a9794a', 9) + thin(40, 0, 62, 0, '#a9794a', 9), 0, 0, 1, -10)
def o_dullknife(): return sc(rect(-10, -8, 54, 16, '#e3e7ee', 4) + rect(-60, -9, 50, 18, '#4a9a5a', 6), 0, 0, 1, -12)
def o_chickbones(): return ''.join(sc(thin(-34, 0, 34, 0, INK, 12) + thin(-34, 0, 34, 0, '#fff6e0', 7) + circ(-36, -5, 9, '#fff6e0') + circ(-36, 6, 9, '#fff6e0') + circ(36, -5, 9, '#fff6e0') + circ(36, 6, 9, '#fff6e0'), 0, y, 1, r) for y, r in ((-18, -6), (18, 5)))
def o_vinegar(): return rect(-18, -10, 36, 50, '#fff', 6) + rect(-12, -28, 24, 20, '#7a5230', 4) + rect(-14, 6, 28, 20, '#f2e8b0', 2)
def o_arm(): return path('M-60,-14 L10,-14 Q34,-14 42,-34 L52,-30 Q46,2 10,8 L-60,10Z', '#f2c9a0') + ''.join(circ(x, y, 7, RED) for x, y in ((-44, -2), (-4, -2), (26, -8), (46, -34)))
def o_shortstring(): return path('M-40,6 Q-10,-24 10,6 T44,-6', 'none', 5, '#e8593b')
def o_cardstrips(): return sc(rect(-60, -10, 120, 20, '#c9a36a', 2), 0, -18, 1, -4) + sc(rect(-60, -10, 120, 20, '#c9a36a', 2), 0, 14, 1, 3)
def o_grainbowl(): return o_beanbowl('#e8b858')

def F(u, k, items, cols=None):
    n = len(items); cols = cols or (3 if n <= 6 else 4)
    rows = math.ceil(n / cols); cw = 800 / cols; rh = 540 / rows
    s = 1.8 if n <= 2 else 1.4 if n <= 4 else 1.15 if n <= 6 else 1.0
    if cols == 4: s = min(s, 1.1 if rows == 1 else .95)
    b = ''
    for i, (lab, fn) in enumerate(items):
        r, c = divmod(i, cols); last = n - r * cols if r == rows - 1 else cols; cx = cw * c + cw / 2 + (cols - last) * cw / 2; cy = 35 + rh * r + rh / 2 - 12
        b += sc(fn(), cx, cy, s) + T(cx, cy + 66 * s + 12, lab, 's')
    H.put(u, k, b)
F('sci.animals.animal-bodies.L4', 'flow.c1', [('Paper', o_paper), ('Pencils', o_pencil), ('Colours', o_colpencils), ('List of places', o_slip)], 4)
F('sci.animals.animal-minds.L4', 'flow.a3', [('Paper', o_paper), ('Pencil', o_pencil)])
F('sci.animals.animal-minds.L4', 'flow.c1', [('Paper', o_paper), ('Pencil', o_pencil), ('Puffed rice', o_puffed)])
F('sci.animals.birds.L4', 'flow.a1', [('Notebook page', o_notebook), ('Pencil', o_pencil), ('Window', o_window)])
F('sci.animals.birds.L4', 'flow.a2', [('Paper', o_paper), ('Pencil', o_pencil)])
F('sci.animals.birds.L4', 'flow.a3', [('Window', o_window), ('Notebook page', o_notebook), ('Pencil', o_pencil)])
F('sci.animals.birds.L4', 'flow.p1', [('Paper', o_paper), ('Colour pens', o_colpencils), ('Wool', o_wool), ('Tape', o_tape)], 4)
F('sci.animals.body-plans.L4', 'flow.a1', [('Notebook page', o_notebook), ('Pencil', o_pencil), ('Steel tumbler', o_steel_tumbler), ('Window', o_window)], 4)
F('sci.animals.body-plans.L4', 'flow.a2', [('Magnifier', o_magnifier), ('Paper', o_paper), ('Pencil', o_pencil), ('Feather', o_feather), ('Thread', o_thread)])
F('sci.animals.body-plans.L4', 'flow.a3', [('Paper strip', o_long_strip), ('Scissors', o_scissors), ('Pencil', o_pencil), ('Colours', o_colpencils)], 4)
F('sci.animals.body-plans.L4', 'flow.a4', [('Prawn', o_prawn), ('Plate', o_plate), ('Notebook page', o_notebook), ('Pencil', o_pencil)], 4)
F('sci.animals.body-plans.L4', 'flow.p1', [('Folded booklet', o_booklet2), ('Pencil', o_pencil)])
F('sci.animals.courtship-and-mates.L4', 'flow.e1', [('Plain paper', o_paper), ('Round bindis', o_bindis), ('Felt pen', o_pen), ('Pencil', o_pencil), ('Notebook page', o_notebook)])
F('sci.animals.insects.L4', 'flow.a1', [('Rice', o_rice), ('Mustard seeds', o_mustard), ('Two sheets of paper', o_paper), ('Pencil', o_pencil)], 4)
F('sci.animals.invertebrates.L4', 'flow.c2', [('Big paper', o_bigpaper), ('Colours', o_colpencils), ('Ruler', o_ruler), ('Pencil', o_pencil)], 4)
F('sci.animals.vertebrate-groups.L4', 'flow.p1', [('Window', o_window), ('Notebook', o_notebook), ('Pencil', o_pencil), ('Grains', o_grainbowl)], 4)
F('sci.body.digestion.L4', 'flow.a6', [('Paper', o_paper), ('Pencil', o_pencil), ('Phone', o_phone)])
F('sci.body.gut-and-bladder-health.L4', 'flow.e2', [('Cooking oil', o_bottle_oil), ('Cocoa', o_cocoa), ('Soap', o_soap), ('Water jug', o_jug), ('Tissues', o_tissue), ('Paper', o_paper), ('Pencil', o_pencil), ('Clock', o_clock)], 4)
F('sci.body.gut-and-bladder-health.L4', 'flow.ch1', [('Bottle', o_colored_bottle), ('Steel mug', o_steel_tumbler), ('Bucket', o_bucket), ('Soap', o_soap), ('String', o_wool), ('Cocoa', o_cocoa), ('Tissues', o_tissue), ('Jug', o_jug)], 4)
F('sci.body.heart-blood-breath.L4', 'flow.a1', [('Stopwatch', o_phone), ('Notebook', o_notebook_cols), ('Pencil', o_pencil), ('Arm: 4 pulse spots', o_arm)], 4)
F('sci.body.heart-blood-breath.L4', 'flow.a2', [('Stopwatch', o_phone), ('Notebook', o_notebook), ('Pencil', o_pencil)])
F('sci.body.heart-blood-breath.L4', 'flow.p1', [('Stopwatch', o_phone), ('Notebook', o_notebook), ('Squared paper', o_graph), ('Pencil', o_pencil)], 4)
F('sci.body.how-babies-grow.L4', 'flow.e2', [('Pen', o_pen), ('Plain paper', o_paper), ('Timer', o_stopwatch), ('Graph paper', o_graph)], 4)
F('sci.body.how-babies-grow.L4', 'flow.a1', [('Atta dough', o_dough), ('Rolling pin', o_rolling), ('Blunt knife', o_dullknife), ('Pencil', o_pencil)], 4)
F('sci.body.how-babies-grow.L4', 'flow.a2', [('Squared paper', o_graph), ('Pencil', o_pencil), ('Ruler', o_ruler), ('Health card', o_card)], 4)
F('sci.body.how-babies-grow.L4', 'flow.p1', [('Notebook', o_notebook), ('Pencil', o_pencil), ('Tape measure', o_tailor)])
F('sci.body.immune-system.L4', 'flow.c2', [('Paper', o_bigpaper), ('Colours', o_colpencils), ('Ruler', o_ruler)])
F('sci.body.inside-a-tooth.L4', 'flow.a6', [('Paper', o_paper), ('Pencil', o_pencil), ('Phone', o_phone)])
F('sci.body.inside-a-tooth.L4', 'flow.p1', [('Paper', o_paper), ('Ruler', o_ruler), ('Colours', o_colpencils), ('Pencil', o_pencil)], 4)
F('sci.body.messages-in-the-body.L4', 'flow.a2', [('Stopwatch', o_phone), ('Notebook page', o_notebook), ('Pencil', o_pencil)])
F('sci.body.skeleton.L4', 'flow.a1', [('Paper slips', o_slips), ('Tape', o_tape), ('Pencil', o_pencil)])
F('sci.body.skeleton.L4', 'flow.a2', [('Ball of string', o_wool), ('Scissors', o_scissors), ('Tape measure', o_tailor), ('Notebook page', o_notebook), ('Pencil', o_pencil)])
F('sci.body.skeleton.L4', 'flow.a4', [('Chicken bones', o_chickbones), ('Glass jars', o_cups), ('Vinegar', o_vinegar), ('Water', o_jug), ('Plates', o_lids)])
F('sci.body.skeleton.L4', 'flow.c1', [('Card strips', o_cardstrips), ('Short string', o_shortstring), ('Long string', o_wool), ('Tape', o_tape), ('Two coins', o_coin), ('Ruler', o_ruler), ('Pencil', o_pencil)], 4)

# ================= diagrams =================
BONE, BONE2, MUS, TEND = '#f3e6c4', '#e3d1a0', '#d9453b', '#ffffff'
SK = 'sci.body.skeleton.L4'
def lab(x, y, s, a='middle'): return T(x, y, s, 't', a)
def pointer(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' + dot(x2, y2, 5)
def bone_shape(x1, y1, x2, y2, w=22, knob=17, f=BONE):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1)
    b = rect(0, -w / 2, L, w, f, w / 2) + circ(0, -knob / 2 + 2, knob * .7, f) + circ(0, knob / 2 - 2, knob * .7, f) + circ(L, -knob / 2 + 2, knob * .7, f) + circ(L, knob / 2 - 2, knob * .7, f)
    # cover seams
    b += f'<rect x="3" y="{-w/2+3}" width="{L-6}" height="{w-6}" rx="{w/2-3}" fill="{f}"/>'
    return sc(b, x1, y1, 1, a)

# term.2 backbone
def spine_pts(n=24, x0=400, y0=170, y1=440):
    pts = []
    for i in range(n):
        t = i / (n - 1); y = y0 + (y1 - y0) * t
        x = x0 + 34 * math.sin(t * 2 * math.pi * 1.15 + .5) * (0.6 + .4 * t)
        pts.append((x, y))
    return pts
def vertebrae(pts, w0=34, w1=58, h=15):
    b = ''
    for i, (x, y) in enumerate(pts):
        if i == 0: continue
        x2, y2 = pts[min(i + 1, len(pts) - 1)]; xp, yp = pts[i - 1]
        a = math.degrees(math.atan2(y2 - yp, x2 - xp)) - 90
        w = w0 + (w1 - w0) * i / len(pts)
        b += sc(rect(-w / 2, -h / 2, w, h, BONE, 6), x, y, 1, a)
        b += sc(rect(-5, h / 2 - 2, 10, 5, BONE2, 2), x, y, 1, a) if False else ''
    return b
pts = spine_pts()
put(SK, 'term.2', el(400, 105, 50, 56, BONE) + el(425, 130, 30, 18, BONE2) + dot(418, 100, 5) + vertebrae(pts)
    + poly([(pts[-1][0] - 50, 436), (pts[-1][0] + 50, 436), (pts[-1][0] + 14, 520), (pts[-1][0] - 14, 520)], BONE)
    + pointer(560, 280, pts[12][0] + 22, pts[12][1]) + T(570, 285, 'backbone', 't', 'start'))

# term.4 pelvis
pelv = (path('M400,330 C330,330 250,300 225,210 C215,170 260,150 300,170 C340,190 370,260 400,300Z', BONE) + path('M400,330 C470,330 550,300 575,210 C585,170 540,150 500,170 C460,190 430,260 400,300Z', BONE)
        + path('M345,300 C340,360 370,400 400,430 C430,400 460,360 455,300 C440,330 360,330 345,300Z', BONE2) + el(400, 405, 30, 36, CREAM) 
        + path('M360,330 L400,420 L440,330 Q400,300 360,330Z', BONE))
fem = ''.join(bone_shape(x, 360, x + d, 540, 30, 28) for x, d in ((290, -20), (510, 20)))
put(SK, 'term.4', fem + el(275, 346, 26, 26, BONE) + el(525, 346, 26, 26, BONE) + pelv + arrow(400, 70, 400, 150) + T(470, 118, 'weight', 's', 'start') + pointer(640, 240, 560, 240) + T(650, 246, 'pelvis', 't', 'start'))

# term.5 leg femur
def legbones(hl):
    b = bone_shape(400, 340, 400, 460, 22, 0, '#d8d8de') if False else ''
    b = path('M310,70 C300,120 340,150 372,140 L420,140 C470,150 500,110 490,70Z', '#d8d8de')
    b += bone_shape(360, 150, 380, 330, 34, 30, '#f2a516')
    b += bone_shape(380, 340, 380, 520, 28, 24, '#d8d8de') + bone_shape(420, 345, 412, 515, 14, 14, '#d8d8de')
    b += path('M345,520 L440,520 L470,552 L330,552Z', '#d8d8de')
    return b
put(SK, 'term.5', legbones(1) + f'<line x1="300" y1="152" x2="300" y2="330" stroke="{INK}" stroke-width="4" marker-end="url(#a)" marker-start="url(#a)"/>' + pointer(560, 240, 400, 240) + T(570, 246, 'femur', 't', 'start'))

# term.8 biceps in arm
arm_out = '<path d="M120,215 C120,170 210,170 330,190 L480,205 C560,200 640,215 700,250 C720,265 700,300 650,290 C560,285 480,300 330,310 C210,320 120,320 120,280Z" fill="#f2c9a0" opacity=".35" stroke="#1f2440" stroke-width="3" stroke-dasharray="7 6"/>'
put(SK, 'term.8', arm_out + bone_shape(150, 250, 400, 255, 26, 26) + bone_shape(420, 250, 650, 265, 14, 12) + bone_shape(420, 262, 650, 272, 14, 12, BONE2)
    + el(280, 212, 120, 26, MUS, 2) + path('M170,212 Q150,222 150,232', 'none', 3) + pointer(560, 140, 300, 192) + T(570, 146, 'biceps', 't', 'start') + pointer(560, 380, 280, 255) + T(570, 386, 'bone', 't', 'start')
    + T(400, 70, 'Arm with the skin see-through', 's'))

# term.9 contract / relax
def armpair(cx, bent):
    b = bone_shape(cx, 100, cx, 290, 24, 24)
    if bent:
        ex, ey = cx + 140, 180
        b += bone_shape(cx, 290, ex, ey + 40, 16, 14) 
        sh = (cx + 16, 130); at = (cx + 28, 270)
    else:
        b += bone_shape(cx, 292, cx, 480, 16, 14)
        sh = (cx + 16, 130); at = (cx + 12, 330)
    L = math.hypot(at[0] - sh[0], at[1] - sh[1]); a = math.degrees(math.atan2(at[1] - sh[1], at[0] - sh[0]))
    ry = 34 if bent else 12
    mus = sc(el(0, 0, L / 2 + 6, ry, MUS), (sh[0] + at[0]) / 2 + (18 if bent else 6), (sh[1] + at[1]) / 2, 1, a)
    return b + mus
put(SK, 'term.9', armpair(210, True) + armpair(590, False) + T(260, 540, 'contracts', 't') + T(600, 540, 'relaxes', 't') + T(400, 50, 'Front arm muscle (biceps)', 's'))

# term.10 tendon
put(SK, 'term.10', bone_shape(90, 330, 330, 330, 44, 40) + bone_shape(330, 330, 560, 470, 36, 32)
    + el(190, 230, 150, 46, MUS, -4) + path('M320,238 C420,260 480,350 506,432', 'none', 18, INK) + '<path d="M320,238 C420,260 480,350 506,432" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
    + pointer(660, 320, 450, 306) + T(670, 326, 'tendon', 't', 'start') + T(110, 140, 'muscle', 't', 'start') + T(110, 500, 'upper arm bone', 's', 'start') + T(560, 550, 'forearm bone', 's', 'middle'))

# term.11 elbow joint
put(SK, 'term.11',
    bone_shape(300, 70, 300, 300, 50, 48) + bone_shape(272, 322, 272, 540, 26, 24, BONE2) + bone_shape(330, 318, 332, 540, 40, 36)
    + f'<ellipse cx="300" cy="312" rx="62" ry="24" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="9 6"/>'
    + f'<path d="M470,190 A150,150 0 0 1 560,330" fill="none" stroke="{INK}" stroke-width="5" marker-end="url(#a)"/>'
    + pointer(560, 120, 330, 160) + T(570, 126, 'upper arm bone', 's', 'start') + pointer(580, 480, 350, 470) + T(590, 486, 'two forearm bones', 's', 'start') + pointer(560, 250, 360, 312) + T(570, 256, 'joint', 't', 'start'))

# ---------- animals ----------
OCT, OCT2 = '#d9684a', '#f0a088'
def tentacles(x0, y0, dirs):
    b = ''
    for (dx, dy, cx_, cy_) in dirs:
        b += path(f'M{x0},{y0} Q{cx_},{cy_} {x0+dx},{y0+dy}', 'none', 26, INK) + f'<path d="M{x0},{y0} Q{cx_},{cy_} {x0+dx},{y0+dy}" fill="none" stroke="{OCT}" stroke-width="19" stroke-linecap="round"/>'
    return b
# octopus cutaway
put('sci.animals.animal-bodies.L4', 'term.8',
    tentacles(520, 330, [(150, 120, 600, 400), (190, 60, 640, 330), (60, 190, 540, 440), (170, 170, 560, 470)])
    + el(300, 250, 190, 140, OCT, -12) + el(300, 250, 150, 105, '#fbe0d4', -12)
    + ''.join(f'<path d="M{220+k*16},{200+k*6} q-6,30 -2,60 q10,-30 6,-60" fill="#f08aa0" stroke="{INK}" stroke-width="3"/>' for k in range(6))
    + ''.join(f'<path d="M{330+k*16},{235+k*4} q-6,30 -2,60 q10,-30 6,-60" fill="#f08aa0" stroke="{INK}" stroke-width="3"/>' for k in range(5))
    + el(500, 295, 78, 62, OCT, 10) + circ(520, 275, 18, '#fff') + dot(524, 275, 8)
    + path('M450,350 L420,420 Q450,440 470,400 L478,350Z', OCT2)
    + curve('M580,210 Q500,190 470,260') + curve('M470,420 Q450,480 400,500')
    + T(560, 160, 'water in', 's') + T(390, 545, 'water out', 's') + pointer(130, 130, 190, 200) + T(130, 118, 'mantle', 't') + pointer(250, 130, 290, 245) + T(280, 118, 'gills', 't', 'start')
    + pointer(210, 440, 428, 405) + T(120, 446, 'funnel', 't', 'start'))

SOIL = '#a9794a'
# two setups
def setup(cx, cover):
    b = rect(cx - 150, 400, 300, 24, '#d9a566', 4) + rect(cx - 130, 424, 20, 80, '#a9794a', 2) + rect(cx + 110, 424, 20, 80, '#a9794a', 2)
    b += o_bowl_big(cx, 396)
    if cover: b += f'<path class="o" d="M{cx-90},396 Q{cx},250 {cx+90},396Z" fill="#e8593b"/>' + ''.join(thin(cx - 50 + k * 28, 360 - 10 * (k % 2), cx - 40 + k * 28, 392, '#fff', 3) for k in range(4))
    return b
def o_bowl_big(cx, y):
    return f'<path class="o" d="M{cx-80},{y-38} L{cx+80},{y-38} Q{cx+70},{y} {cx},{y} Q{cx-70},{y} {cx-80},{y-38}Z" fill="{STEEL}"/>' + ''.join(el(cx - 50 + (k * 23) % 100, y - 44 + (k % 3) * 3, 9, 6, '#f0d490', k * 30) for k in range(5))
put('sci.animals.animal-minds.L4', 'term.8', setup(210, True) + setup(590, False) + T(210, 190, 'with cover', 't') + T(590, 190, 'without cover (control)', 't') + T(400, 560, 'Same bowl, same beans, same table', 's'))

# ---------- body ----------
SKIN, PINKD, ORGAN = '#f6d3b8', '#e87a90', '#f4a6b8'
def head_torso(x=400, y=60, s=1):
    d = 'M-70,330 L-70,150 Q-70,100 -40,86 L-40,64 C-80,54 -88,0 -60,-30 C-40,-50 -10,-52 10,-40 C40,-30 50,-6 40,16 C36,28 28,36 30,60 L30,86 Q70,100 70,150 L70,330Z'
    return sc(f'<path class="o" d="{d}" fill="{SKIN}"/>', x, y, s)
# oesophagus
put('sci.body.digestion.L4', 'term.4', head_torso(400, 110, 1.2) + rect(391, 150, 18, 210, PINKD, 8) + el(400, 128, 26, 11, '#d94a60')
    + path('M392,350 C340,370 335,450 385,470 C430,478 470,445 452,400 C442,370 415,352 396,350Z', ORGAN)
    + pointer(590, 250, 410, 250) + T(600, 256, 'oesophagus', 't', 'start') + pointer(570, 430, 456, 430) + T(580, 436, 'stomach', 't', 'start'))

GUT = 'sci.body.gut-and-bladder-health.L4'
HB = 'sci.body.how-babies-grow.L4'
IM = 'sci.body.immune-system.L4'
# atoms cluster beside a leaf
cl = [(0, 0, 46, '#4aa3df'), (74, -30, 34, '#f6c744'), (-70, -34, 34, '#f6c744'), (10, 78, 38, '#e8593b')]
clus = ''.join(thin(0, 0, x, y, INK, 10) for x, y, r, f in cl[1:]) + ''.join(circ(x, y, r, f) for x, y, r, f in cl)
leaf_big = path('M560,420 C520,300 580,180 700,130 C740,250 700,380 560,420Z', '#6fbf4a') + thin(560, 420, 690, 150, INK, 4) + ''.join(thin(x, y, x2, y2, INK, 3) for x, y, x2, y2 in ((600, 340, 650, 330), (620, 290, 670, 270), (640, 240, 690, 220), (610, 360, 580, 300)))
put(GUT, 'term.17', sc(clus, 220, 260, 1.5) + leaf_big + ''.join(sc(circ(0, 0, 9, '#f6c744') + circ(14, 8, 7, '#4aa3df') + circ(-12, 8, 7, '#e8593b'), x, y, 1) for x, y in ((600, 360), (640, 320), (660, 270), (620, 270), (690, 200), (590, 290)))
    + curve('M330,300 Q430,380 520,340') * 0 + path('M370,200 Q470,140 560,170', 'none', 4, INK, 'marker-end="url(#a)"') + T(430, 100, 'leaf: made of many', 's') + T(430, 126, 'such clusters', 's')
    + pointer(120, 460, 190, 300) + T(120, 500, 'atoms', 't', 'start'))


# embryo beside a rice grain
def embryo(x, y, s=1, rot=0):
    b = path('M0,-120 C90,-110 120,-20 80,50 C50,100 -20,110 -50,70 C-70,40 -40,20 -20,30 C0,40 20,20 10,0 C0,-20 -50,-30 -50,-70 C-50,-100 -30,-118 0,-120Z', '#f4b8a0')
    b += circ(-26, -78, 8, INK) + path('M-4,-60 Q18,-52 8,-36', 'none', 3) + circ(52, 4, 14, RED) + el(70, 52, 14, 8, '#f4b8a0', 30) + el(-38, 22, 12, 8, '#f4b8a0', -30)
    b += path('M40,92 Q10,130 -14,110', 'none', 8, INK) * 0
    return sc(b, x, y, s, rot)
def rice_grain(x, y, s=1): return sc(el(0, 0, 90, 30, '#fffdf5', -8) + path('M-60,-8 Q0,-24 60,-14', 'none', 2, '#d9c9a3'), x, y, s)
put(HB, 'term.6', embryo(270, 290, 1.5) + rice_grain(600, 300, 1.15) + T(270, 540, 'embryo', 't') + T(600, 440, 'rice grain', 't') + pointer(330, 190, 350, 215) * 0
    + T(400, 60, 'Both are about the same size', 's'))
# T cell kills infected cell
def virus(x, y, s=1): return sc(''.join(thin(0, 0, 22 * math.cos(k * math.pi / 4), 22 * math.sin(k * math.pi / 4), INK, 3) + dot(22 * math.cos(k * math.pi / 4), 22 * math.sin(k * math.pi / 4), 4, RED) for k in range(8)) + circ(0, 0, 14, '#f2a516'), x, y, s)
put(IM, 'term.6', circ(540, 300, 150, '#e8c8f0') + virus(510, 280, 1.2) + virus(580, 345, 1.1) + virus(525, 355, .9)
    + circ(295, 300, 90, '#7ab8e8') + circ(295, 300, 34, '#4a88c0') + ''.join(thin(380 + 4 * k, 280 + 20 * k, 394 + 4 * k, 276 + 20 * k, INK, 6) for k in range(-1, 2))
    + path('M640,190 L664,242 L640,262 L672,318', 'none', 5, INK) + path('M672,318 L690,330', 'none', 5, INK) + path('M690,150 Q740,200 720,260', 'none', 4, INK, 'marker-end="url(#a)"') + T(720, 130, 'breaks open', 's')
    + T(295, 440, 'killer T cell', 't') + T(540, 500, 'infected cell', 't') + T(540, 540, 'with a virus inside', 's'))

KB = 'sci.body.keeping-balance.L4'
def mol(x, y, s=1): return sc(circ(0, 0, 13, '#c9ced8') + circ(-22, 8, 10, '#e8593b') + circ(22, 8, 10, '#e8593b'), x, y, s)
# carbon dioxide: cell -> blood -> breath
put(KB, 'term.12',
    circ(130, 300, 95, '#f6d3b8') + circ(130, 300, 28, '#c8a0d8') + mol(95, 235) + mol(165, 360) + mol(190, 270) + arrow(230, 300, 262, 300)
    + path('M300,250 L500,250 Q540,300 500,350 L300,350 Q260,300 300,250Z', '#e8593b') + mol(360, 300) + mol(430, 290) + arrow(545, 300, 600, 300)
    + el(700, 300, 60, 90, '#f2c9a0') + path('M668,320 Q640,330 650,350 Q670,360 690,350', '#f2c9a0') * 0 + mol(660, 230, .9) + mol(740, 200, .9) + arrow(690, 280, 700, 240) * 0
    + T(130, 450, 'leaves a cell', 's') + T(400, 410, 'travels in the blood', 's') + T(700, 450, 'leaves in a breath', 's') + T(400, 90, 'carbon dioxide', 't'))
# glucose from food into blood
put(KB, 'term.5', rect(40, 440, 720, 40, '#d9b27c', 0) + o_bowl('#e8b058', '#fff1d0') * 0 + sc(o_rice_bowl(), 140, 380, 1.4) + sc(circ(0, 0, 50, '#e8b058') + circ(0, 0, 38, '#f0c878'), 320, 400, 1) * 0
    + path('M240,400 Q330,360 420,400', 'none', 4, INK, 'stroke-dasharray="8 7" marker-end="url(#a)"') * 0
    + el(320, 405, 70, 24, '#e8b058') + path('M250,405 Q320,380 390,405', 'none', 3) + path('M420,300 Q500,220 580,230', 'none', 4, INK, 'stroke-dasharray="9 7"') * 0
    + path('M150,320 Q180,220 300,170', 'none', 4, INK, 'stroke-dasharray="9 7" marker-end="url(#a)"') + path('M320,370 Q370,250 450,205', 'none', 4, INK, 'stroke-dasharray="9 7" marker-end="url(#a)"')
    + path('M60,120 L740,120 L740,230 L60,230Z', '#e8593b') * 0 + rect(300, 110, 460, 90, '#e8593b', 45) + ''.join(sc(rect(-13, -13, 26, 26, '#fff', 4), 360 + k * 90, 155, 1, 10 * (k % 2)) for k in range(5)) + T(555, 90, 'glucose', 't')
    + T(150, 520, 'rice', 's') + T(320, 520, 'roti', 's'))

# temperature settling around a target
gx = [(120 + k * 28, 300 + 150 * math.exp(-k / 6) * math.cos(k * .75) * (1 if k else 1)) for k in range(0, 24)]
gx = [(x, 300 - (y - 300) * .9) for x, y in gx]
tap = (rect(520, 340, 220, 36, STEEL, 8) + rect(600, 376, 60, 110, STEEL, 6) + circ(630, 300, 40, '#e8593b') + rect(612, 300, 36, 50, STEEL, 4) * 0 + thin(590, 300, 670, 300, '#fff', 6)
       + ''.join(thin(610 + k * 10, 500, 604 + k * 12, 560, '#7cc4ee', 4) for k in range(3)))
put(KB, 'expl.8', line([(110, 80), (110, 500), (470, 500)], 5) + dashed([(110, 300), (470, 300)], RED, 4) + T(480, 306, 'target', 's', 'start')
    + line(gx[:12], 6, 'stroke="#4aa3df"') + '<text class="s" transform="translate(70 290) rotate(-90)" text-anchor="middle">temperature</text>' + T(290, 540, 'time', 's')
    + sc(thin(0, 0, 0, 0), 0, 0) + rect(580, 400, 170, 34, STEEL, 8) + rect(580, 434, 40, 40, STEEL, 6) + rect(650, 360, 22, 40, STEEL, 3) + circ(661, 350, 34, '#e8593b') + thin(640, 350, 682, 350, '#fff', 6) + ''.join(thin(600, 490 + k * 22, 600, 502 + k * 22, '#7cc4ee', 5) for k in range(3)) + T(661, 280, 'tap', 't')
    + path('M620,320 Q661,285 702,320', 'none', 4, INK, 'marker-end="url(#a)"') + T(660, 570, 'turn a little, then wait', 's'))

MSG = 'sci.body.messages-in-the-body.L4'
ORG = 'sci.body.organs-inside.L4'
def kidney(x, y, s=1, rot=0): return sc(el(0, 0, 52, 72, '#b8483f') + el(-44, 0, 22, 30, CREAM) + path('M-30,-26 Q-24,0 -30,26', 'none', 4, '#7a2a24'), x, y, s, rot)
# gland under brain -> kidneys via ADH
put(MSG, 'term.13',
    path('M300,60 C230,60 190,110 200,160 C210,210 260,220 300,210 C350,230 410,210 410,150 C420,90 370,60 300,60Z', '#f4a6b8') + el(330, 235, 18, 20, '#f2a516') + thin(330, 215, 330, 225, INK, 6)
    + kidney(240, 440, .8, 10) + kidney(420, 440, .8, -10)
    + path('M330,255 L330,330', 'none', 5, INK, 'stroke-dasharray="9 7"') + path('M330,330 L260,400', 'none', 5, INK, 'stroke-dasharray="9 7" marker-end="url(#a)"') + path('M330,330 L400,400', 'none', 5, INK, 'stroke-dasharray="9 7" marker-end="url(#a)"')
    + pointer(560, 140, 345, 233) + T(570, 146, 'gland', 't', 'start') + T(470, 310, 'ADH', 't', 'start') + pointer(560, 440, 480, 440) + T(570, 446, 'kidneys', 't', 'start') + T(120, 140, 'brain', 't', 'start') * 0)
# gears
def gear(cx, cy, r, n, f):
    pts = []
    for k in range(n * 2):
        a = k * math.pi / n; rr = r if k % 2 == 0 else r * .78
        for da in (-.12, .12): pts.append((cx + rr * math.cos(a + da * (math.pi / n) * 2), cy + rr * math.sin(a + da * (math.pi / n) * 2)))
    return poly(pts, f) + circ(cx, cy, r * .3, CREAM)
body_o = path('M400,60 C340,60 320,110 340,140 C300,150 260,170 255,230 L240,420 Q240,520 300,540 L500,540 Q560,520 560,420 L545,230 C540,170 500,150 460,140 C480,110 460,60 400,60Z', SKIN)
put(ORG, 'term.7', body_o + gear(400, 260, 62, 10, '#7aa8e0') + gear(335, 355, 42, 8, '#f2a516') + gear(455, 375, 50, 9, '#7ab648') + T(400, 590, 'automatic', 't') + pointer(620, 300, 462, 270) * 0)
# adrenal glands on kidneys -> vessel -> heart
heart = path('M0,40 C-70,-10 -50,-60 -15,-50 C0,-45 0,-35 0,-30 C0,-35 0,-45 15,-50 C50,-60 70,-10 0,40Z', '#d9453b')
put(ORG, 'term.14',
    kidney(200, 440, .8, 15) + kidney(380, 440, .8, -15) + path('M175,375 Q200,350 230,370 Q215,395 190,395Z', '#f2d04a') + path('M355,375 Q380,350 410,370 Q395,395 370,395Z', '#f2d04a')
    + path('M215,370 L215,300 Q215,200 440,160', 'none', 12, INK) + '<path d="M215,370 L215,300 Q215,200 440,160" fill="none" stroke="#e8593b" stroke-width="6"/>'
    + sc(heart, 560, 130, 1.8) + ''.join(dot(215 + k * 4, 340 - k * 22, 6, '#f2a516') for k in range(4)) + ''.join(dot(260 + k * 40, 205 - k * 9, 6, '#f2a516') for k in range(4))
    + pointer(100, 330, 190, 380) + T(60, 320, 'adrenaline', 't', 'start') + pointer(640, 260, 590, 180) + T(580, 280, 'heart', 't', 'start') + pointer(560, 520, 420, 470) + T(570, 526, 'kidney', 't', 'start'))

VG = 'sci.animals.vertebrate-groups.L4'
# pond with a fish and five signals
def sig_sun(x, y): return circ(x, y, 18, '#f6c744') + ''.join(thin(x + 26 * math.cos(k * math.pi / 4), y + 26 * math.sin(k * math.pi / 4), x + 38 * math.cos(k * math.pi / 4), y + 38 * math.sin(k * math.pi / 4), INK, 4) for k in range(8))
def sig_wave(x, y): return ''.join(path(f'M{x-6+k*14},{y-26} Q{x+14+k*14},{y} {x-6+k*14},{y+26}', 'none', 4) for k in range(3))
def sig_flame(x, y): return path(f'M{x},{y-34} C{x+30},{y-6} {x+26},{y+28} {x},{y+30} C{x-26},{y+28} {x-30},{y-6} {x},{y-34}Z', '#f28c28') + path(f'M{x},{y-6} C{x+12},{y+8} {x+8},{y+24} {x},{y+24} C{x-8},{y+24} {x-12},{y+8} {x},{y-6}Z', '#f6e24a')
def sig_scent(x, y): return ''.join(el(x + dx, y + dy, 16, 12, '#fff', 0) for dx, dy in ((-16, 6), (8, -6), (22, 10), (0, 14))) + ''.join(path(f'M{x-26+k*18},{y+30} q8,-8 0,-16 q-8,-8 0,-16', 'none', 3) for k in range(3))
def sig_ripple(x, y): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.4}" fill="none" stroke="{INK}" stroke-width="4"/>' for r in (12, 24, 36))
fish = el(0, 0, 70, 34, '#f28c28') + poly([(60, 0), (100, -34), (100, 34)], '#e8593b') + circ(-40, -6, 7, '#fff') + dot(-42, -6, 3) + path('M-10,-30 Q10,-60 30,-30', '#e8593b')
put(VG, 'term.2', rect(-10, 330, 820, 290, '#7cc4ee', 0) + path('M-10,330 Q200,318 400,330 T810,330', 'none', 5, INK) + sc(fish, 360, 470, 1.2, -6) + ''.join(thin(x, 200, x, 320, INK, 3) * 0 for x in (0,))
    + sig_sun(110, 130) + sig_wave(250, 130) + sig_flame(400, 130) + sig_scent(550, 130) + sig_ripple(690, 130) + f'<ellipse cx="690" cy="330" rx="50" ry="14" fill="none" stroke="{INK}" stroke-width="4"/><ellipse cx="690" cy="330" rx="28" ry="8" fill="none" stroke="{INK}" stroke-width="4"/>'
    + T(400, 240, 'signals', 't') + T(110, 200, 'light', 's') + T(250, 200, 'sound', 's') + T(400, 200, 'heat', 's') + T(550, 200, 'smell', 's') + T(690, 200, 'ripple', 's'))
# braces
def tooth_f(x, y, w=64, h=84, rot=0): return sc(path(f'M{-w/2},{-h/2+10} Q{-w/2},{-h/2} {-w/4},{-h/2} L{w/4},{-h/2} Q{w/2},{-h/2} {w/2},{-h/2+10} L{w/2-8},{h/2-10} Q{w/2-14},{h/2} {w/2-24},{h/2} Q0,{h/2-14} {-w/2+24},{h/2} Q{-w/2+14},{h/2} {-w/2+8},{h/2-10}Z', '#fffdf5'), x, y, 1, rot)
bx = [(130 + k * 80, 320 + 40 * math.sin(k * math.pi / 7)) for k in range(8)]
put('sci.body.inside-a-tooth.L4', 'term.37', path('M60,220 Q400,140 740,220 L740,150 Q400,70 60,150Z', '#f08aa0') * 0 + rect(60, 150, 680, 90, '#e8708a', 40) * 0
    + ''.join(tooth_f(130 + k * 80, 330 - (0 if k != 3 else -14) + 0, 66, 90, 0 if k != 3 else 14) for k in range(8))
    + ''.join(rect(130 + k * 80 - 14, 318 - (0 if k != 3 else -14), 28, 26, '#c9ced8', 4) for k in range(8)) + thin(116, 331, 644, 331, INK, 6)
    + path('M390,420 L330,420', 'none', 5, RED, 'marker-end="url(#a)"') + T(400, 520, 'braces', 't'))

KID = 'sci.body.kidneys-and-waste.L4'
# sweat gland in skin
put(KID, 'term.12', rect(0, 100, 800, 70, '#f6d3b8', 0) + rect(0, 170, 800, 120, '#f2a6a0', 0) + rect(0, 290, 800, 330, '#f6e08a', 0) + thin(0, 100, 800, 100, INK, 4) + thin(0, 170, 800, 170, INK, 3) + thin(0, 290, 800, 290, INK, 3)
    + path('M400,100 L400,330 Q400,350 380,350 Q340,350 340,390 Q340,430 400,430 Q470,430 470,390 Q470,350 430,356 Q410,358 408,340', 'none', 22, INK) + '<path d="M400,100 L400,330 Q400,350 380,350 Q340,350 340,390 Q340,430 400,430 Q470,430 470,390 Q470,350 430,356 Q410,358 408,340" fill="none" stroke="#7ab8e8" stroke-width="12" stroke-linecap="round"/>'
    + el(400, 98, 20, 7, '#fff') + drop(400, 60, 1, '#7cc4ee') + pointer(620, 410, 470, 400) + T(630, 416, 'coil', 't', 'start') + pointer(620, 160, 408, 102) + T(630, 166, 'pore', 't', 'start') + T(120, 140, 'skin surface', 's', 'start') * 0)

# barn owl in granary
def sack(x, y, w=110, h=130, f='#d9c08a'): return path(f'M{x-w/2},{y} Q{x-w/2-8},{y-h/2} {x-w/4},{y-h} L{x+w/4},{y-h} Q{x+w/2+8},{y-h/2} {x+w/2},{y}Z', f) + thin(x - w / 4, y - h + 14, x + w / 4, y - h + 14, INK, 3) + path(f'M{x-w/4},{y-h} Q{x},{y-h-20} {x+w/4},{y-h}', f, 4)
owl = (el(0, 20, 52, 78, '#f4e4c4') + ''.join(path(f'M{-28+k*18},{30+k%2*14} q4,10 0,18', 'none', 3, '#c9a36a') for k in range(4)) + el(-26, -52, 36, 40, '#fffdf5') + el(26, -52, 36, 40, '#fffdf5') + path('M0,-24 C-50,-32 -66,-70 -40,-88 C-20,-96 -6,-88 0,-78 C6,-88 20,-96 40,-88 C66,-70 50,-32 0,-24Z', '#fffdf5')
       + circ(-22, -56, 11, INK) + circ(22, -56, 11, INK) + poly([(-5, -48), (5, -48), (0, -30)], '#e8a050') + el(-60, 16, 18, 62, '#e8c98a', 8) + el(60, 16, 18, 62, '#e8c98a', -8) + thin(-18, 96, -18, 108, '#e8a050', 6) + thin(18, 96, 18, 108, '#e8a050', 6))
put(VG, 'story.0', rect(0, 0, 800, 600, '#2a2f55', 0) + rect(0, 520, 800, 80, '#4a3a2a', 0) + rect(-10, 260, 820, 26, '#7a5230', 3) + sc(owl, 520, 152, 1.0)
    + ''.join(circ(160 + k * 0, 0, 0, '#fff') for k in range(1)) + sack(140, 520) + sack(260, 520) + sack(200, 400) + sack(630, 520, 120) + sack(730, 520, 110) + sack(690, 400, 110)
    + rect(330, 330, 130, 12, '#7a5230', 2) + rect(350, 342, 10, 40, '#7a5230', 1) + rect(430, 342, 10, 40, '#7a5230', 1) + el(395, 300, 32, 40, '#f6c744') + rect(375, 305, 40, 25, '#d9a73a', 4) * 0 + circ(395, 296, 14, '#fff6c0')
    + f'<circle cx="395" cy="305" r="90" fill="#f6e08a" opacity=".25"/>' + el(395, 345, 22, 8, '#c9ced8') * 0)
# girl's crayon cycle (no people)
def crayon(d, col, w=9): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>'
def egg_c(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="26" ry="32" fill="#fbe9c0" stroke="#d9a04a" stroke-width="7"/>' + crayon(f'M{x-8},{y-6} q4,-6 8,0', '#d9a04a', 4)
def fish_c(x, y, s, col): return f'<g transform="translate({x} {y}) scale({s})">' + f'<ellipse cx="0" cy="0" rx="46" ry="20" fill="{col}" stroke="#2a5a8a" stroke-width="6"/><path d="M40,0 L70,-22 L70,22Z" fill="{col}" stroke="#2a5a8a" stroke-width="6" stroke-linejoin="round"/><circle cx="-26" cy="-4" r="4" fill="#2a5a8a"/></g>'
put('sci.animals.animal-life-cycles.L4', 'story.3', rect(40, 30, 720, 540, '#fffdf5', 4) + crayon('M400,150 C560,150 640,250 640,300 C640,380 560,450 400,450 C240,450 160,380 160,300 C160,230 240,150 400,150Z', '#c9c0d8', 7) * 0
    + egg_c(400, 130) + fish_c(620, 300, .7, '#8ac8e8') + fish_c(400, 480, 1.3, '#4aa3df') + egg_c(180, 300)
    + crayon('M450,125 C520,125 570,170 595,240', '#e8593b') + crayon('M620,350 C600,420 530,470 490,478', '#e8593b') + crayon('M320,480 C240,470 190,420 180,350', '#e8593b') + crayon('M170,250 C200,180 290,130 345,128', '#e8593b')
    + crayon('M580,214 L597,244 L566,244', '#e8593b', 8) + crayon('M520,462 L488,478 L520,494', '#e8593b', 8) + crayon('M164,376 L180,348 L196,376', '#e8593b', 8) + crayon('M318,110 L346,128 L318,146', '#e8593b', 8))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
