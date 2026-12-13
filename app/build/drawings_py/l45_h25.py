"""Code-drawn diagrams for Science units: skeleton L4, electrical safety L4, inheritance L4, flight L4.
python3 app/build/drawings_py/l45_h25.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
BONE, SKIN, WOOD = '#fffdf2', '#f3c9a8', '#d9a35f'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def seg(x1, y1, x2, y2, w, col): return tube(f'M{x1},{y1} L{x2},{y2}', w, col)
def sc(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def lab(x, y, s, tx, ty, a='middle'):
    """label text at tx,ty with a pointer line to x,y"""
    return thin(tx, ty - 8 if ty > y else ty + 6, x, y, INK, 2.5) + T(tx, ty, s, 's', a)
def bone(x1, y1, x2, y2, w=16, f=BONE):
    r = w * .75
    ang = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(ang), math.cos(ang)
    b = seg(x1, y1, x2, y2, w, f)
    for (x, y) in ((x1, y1), (x2, y2)):
        for s in (-1, 1): b += circ(x + nx * s * w * .35, y + ny * s * w * .35, r * .6, f)
    return b
def bone_plain(x1, y1, x2, y2, w=16, f=BONE): return seg(x1, y1, x2, y2, w, f) + circ(x1, y1, w * .7, f) + circ(x2, y2, w * .7, f)
def arrow_c(d, col=INK): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" marker-end="url(#a)"/>'
def carrow(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - math.cos(a) * 24, y2 - math.sin(a) * 24
    return thin(x1, y1, hx, hy, col, w) + poly([(x2, y2), (hx - math.sin(a) * 15, hy + math.cos(a) * 15), (hx + math.sin(a) * 15, hy - math.cos(a) * 15)], col)

U1 = 'sci.body.skeleton.L4'
# ---------- skeleton ----------
def skull_side(brain=False):
    b = path('M110,20 C110,-80 20,-130 -50,-110 C-120,-90 -140,-30 -135,20 L-140,60 Q-140,78 -120,78 L-100,78 L-95,100 L60,100 L70,50 C100,50 110,40 110,20Z', BONE)
    b += path('M-95,100 L-95,120 Q-90,138 -60,138 L40,138 Q85,130 95,60 L70,50 L60,100Z', BONE)
    if brain:
        b = b.replace('', '')
    return b
def brain_blob(op=.55):
    d = 'M-80,-20 C-90,-90 -20,-100 20,-90 C80,-90 100,-40 85,0 C80,30 40,40 0,35 C-40,38 -78,20 -80,-20Z'
    return f'<g opacity="{op}">' + path(d, PINK) + path('M-50,-50 Q-20,-70 0,-45 Q20,-70 50,-50 M-60,-10 Q-30,-30 0,-5 Q30,-30 70,-10 M-20,15 Q0,0 25,15', 'none', 3) + '</g>'
def skull_front_teeth(): return ''
def skull_full(brain=True):
    b = skull_side()
    b += path('M-125,30 Q-105,10 -85,30 Q-105,52 -125,30Z', '#fff') .replace('fill="#fff"', 'fill="#fff"')
    b += circ(-60, 5, 20, INK) + circ(-60, 5, 8, '#fff')
    b += path('M-125,70 L-110,52 L-100,70Z', INK)
    b += ''.join(thin(x, 80, x, 98, INK, 3) for x in (-85, -65, -45, -25, -5, 15, 35))
    if brain: b += sc(brain_blob(), -8, -42, .72)
    return b
put(U1, 'term.1', title('The skull guards the brain') + sc(skull_full(True), 400, 290, 1.5)
    + lab(400, 215, 'brain', 640, 130, 'middle') + lab(560, 370, 'skull', 690, 460) )
def vert(x, y, rot, w, h): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, BONE, 6) + '</g>'
def spine_pts(n=24):
    pts = []
    for i in range(n):
        t = i / (n - 1)
        y = 150 + t * 340
        x = 400 + 50 * math.sin(t * 2 * math.pi * 1.0 + .4) * (.9)
        pts.append((x, y))
    return pts
def backbone(parts=True):
    pts = spine_pts(); b = ''
    for i, (x, y) in enumerate(pts):
        nx, ny = pts[min(i + 1, len(pts) - 1)]; px, py = pts[max(i - 1, 0)]
        rot = math.degrees(math.atan2(nx - px, ny - py)) * -1 + 0
        t = i / (len(pts) - 1)
        w = 36 + 40 * (t if t > .5 else .5 - t) * .6
        b += vert(x, y, -rot, w, 20)
    return b
def rib_pair(y, k):
    w = 60 + 80 * math.sin(min(k, 6) / 6 * 1.3 + .3)
    d = f'M392,{y} C330,{y-18} {400-w-30},{y+10} {400-w},{y+80}'
    d2 = f'M408,{y} C470,{y-18} {400+w+30},{y+10} {400+w},{y+80}'
    return tube(d, 14, BONE) + tube(d2, 14, BONE)
def ribcage(inner=True):
    b = ''
    if inner:
        b += '<g opacity=".7">' + path('M385,170 C310,170 270,230 285,330 C290,370 350,370 385,330Z', PINK) + path('M415,170 C490,170 530,230 515,330 C510,370 450,370 415,330Z', PINK) + path('M385,240 C420,225 440,260 420,300 C405,330 385,310 380,280Z', RED) + '</g>'
    b += tube('M400,140 L400,375', 30, BONE)
    for k in range(8): b += rib_pair(160 + k * 28, k)
    return b
def pelvis(x, y, s=1):
    wing = 'M-5,-70 C-60,-110 -170,-100 -190,-30 C-200,20 -160,60 -110,85 L-70,95 C-45,60 -10,45 -5,5Z'
    b = path(wing, BONE) + f'<g transform="scale(-1 1)">{path(wing, BONE)}</g>'
    b += path('M-32,-70 L32,-70 L22,40 L0,75 L-22,40Z', '#efe6c8')
    b += path('M-70,95 C-80,140 -55,170 -30,175 L-20,140 Z M70,95 C80,140 55,170 30,175 L20,140Z', BONE)
    b += circ(-100, 85, 22, '#fff') + circ(100, 85, 22, '#fff')
    return sc(b, x, y, s)
def leg(col, y0=90):
    b = bone_plain(345, y0 + 215, 345, y0 + 390, 22, BONE) + bone_plain(398, y0 + 215, 398, y0 + 390, 12, BONE)
    b += path(f'M310,{y0+405} L430,{y0+405} L470,{y0+450} L300,{y0+450}Z', BONE)
    b += seg(375, y0 + 40, 345, y0 + 205, 30, col) + circ(375, y0 + 38, 26, col) + circ(345, y0 + 210, 22, col)
    return b
def thinp(d, f, w=2): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def marrow_bone(x, y, s=1, rot=0):
    """long bone cut open lengthwise, drawn horizontally"""
    outline = 'M-300,-50 C-300,-100 -235,-105 -225,-60 L225,-60 C235,-105 300,-100 300,-50 L300,50 C300,100 235,105 225,60 L-225,60 C-235,105 -300,100 -300,50Z'
    b = path(outline, '#d9a35f')
    b += thinp('M-285,-45 C-285,-86 -243,-90 -235,-52 L-205,-46 L-205,46 L-235,52 C-243,90 -285,86 -285,45Z', '#fbe7b8')
    b += thinp('M285,-45 C285,-86 243,-90 235,-52 L205,-46 L205,46 L235,52 C243,90 285,86 285,45Z', '#fbe7b8')
    for sx in (-1, 1):
        for gx, gy in ((250, -30), (270, 0), (250, 30), (225, -10), (225, 18), (268, -52), (268, 50)):
            b += f'<circle cx="{sx*gx}" cy="{gy}" r="6" fill="#d9a35f"/>'
    b += thinp('M-205,-46 L205,-46 L205,46 L-205,46Z', '#e8593b')
    return sc(b, x, y, s, rot)
put(U1, 'term.6', title('Inside a long bone') + marrow_bone(400, 300, 1.15)
    + lab(380, 242, 'hard wall', 250, 140) + lab(400, 300, 'soft red marrow', 400, 470) + lab(215, 300, 'spongy bone', 150, 440))
def fibre(x, y, w, col, ph=0):
    pts = ' '.join(f'{x + i * 8},{y + 7 * math.sin(i * .8 + ph)}' for i in range(int(w / 8) + 1))
    return f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
def fibres_zoom(cx, cy, r):
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" class="o"/>'
    for k in range(-3, 4):
        yy = cy + k * 40
        half = math.sqrt(max(r * r - (k * 40) ** 2, 0)) - 24
        if half <= 10: continue
        x0 = cx - half
        b += fibre(x0, yy, half * 2, '#f0d9b0', k)
        for j in range(int(half * 2 / 34)):
            xx = x0 + 12 + j * 34
            b += f'<polygon points="{xx},{yy-20} {xx+9},{yy-12} {xx+9},{yy-2} {xx},{yy+6} {xx-9},{yy-2} {xx-9},{yy-12}" fill="#6fb7e9" stroke="{INK}" stroke-width="2"/>'
    return b
put(U1, 'term.7', title('Bone up close') + fibres_zoom(400, 310, 230)
    + lab(300, 270, 'rope-like fibres', 130, 540, 'middle').replace('', '') + lab(459, 270, 'hard crystals', 670, 540))
def finger(x, y, h=130): return path(f'M{x-26},{y-h} L{x-26},{y-20} Q{x-26},{y} {x},{y} Q{x+26},{y} {x+26},{y-20} L{x+26},{y-h}', SKIN)
def coins(x, y, n=6, w=44):
    b = ''
    for k in range(n): b += f'<ellipse class="o" cx="{x}" cy="{y-8-k*14}" rx="{w}" ry="11" fill="#f6c744"/><rect x="{x-w}" y="{y-8-k*14}" width="{w*2}" height="13" fill="#f6c744" stroke="none"/><path d="M{x-w},{y-8-k*14} v13 a{w},11 0 0 0 {w*2},0 v-13" fill="none" class="o"/>'
    return b + f'<ellipse class="o" cx="{x}" cy="{y-8-(n-1)*14}" rx="{w}" ry="11" fill="#f9d96c"/>'
def ruler(x, y, w, h=34, ticks=True):
    b = rect(x, y, w, h, '#f2d58a', 3)
    if ticks:
        for k in range(0, int(w / 12)):
            b += thin(x + 6 + k * 12, y, x + 6 + k * 12, y + (14 if k % 5 == 0 else 8), INK, 2)
    return b
put(U1, 'intro', title('A ruler as a model arm') + ground(402) + ruler(150, 368, 500) + finger(172, 368) + lab(172, 280, 'finger presses', 120, 190)
    + rect(560, 340, 70, 28, 'rgba(160,160,170,.6)', 3) + coins(595, 340) + lab(640, 270, 'coins', 700, 230)
    + rect(290, 130, 18, 272, STEEL, 4) + rect(250, 130, 58, 18, STEEL, 4)
    + f'<path d="M262,148 L262,358 M284,148 L284,358" stroke="{INK}" stroke-width="5" fill="none"/><ellipse cx="273" cy="366" rx="14" ry="5" fill="none" stroke="{INK}" stroke-width="5"/>'.replace('M262,148 L262,358 M284,148 L284,358', 'M258,148 L262,358 M288,148 L284,358')
    + lab(270, 250, 'rubber band', 420, 240, 'start').replace('', ''))
put(U1, 'term.12', title('A lever turns about one end') + ground(420) + ruler(120, 300, 560, 36) + f'<polygon class="o" points="120,336 90,420 150,420" fill="{STEEL}"/>'
    + carrow(210, 292, 210, 190, RED, 8) + T(210, 160, 'pull', 't') + carrow(640, 340, 640, 460, BLUE, 8).replace('', '')
    + rect(615, 340, 50, 46, STEEL, 4) + T(640, 372, 'W', 't') + T(640, 508, 'weight', 's')
    + lab(120, 330, 'pivot', 60, 480).replace('', ''))
def threads_row(y, tl, tr, ln, label):
    b = ''
    for k in range(3):
        yy = y + k * 26 - 26
        b += thin(300, yy, 500, yy, '#e8593b', 12)
    for k in range(3):
        yy = y + k * 26 - 13 + 0
        b += thin(tl, yy, tl + ln, yy, '#4aa3df', 5) + thin(tr - ln, yy + 0, tr, yy, '#4aa3df', 5)
    b += thin(tl, y - 50, tl, y + 50, INK, 5) + thin(tr, y - 50, tr, y + 50, INK, 5)
    return b
put(U1, 'expl.5', title('Threads slide: the muscle gets shorter')
    + T(60, 100, 'relaxed: long', 's', 'start') + threads_row(220, 90, 710, 260, '')
    + T(60, 350, 'pulling: short', 's', 'start') + threads_row(430, 160, 640, 240, '')
    + lab(430, 194, 'thick threads', 600, 118) + lab(130, 207, 'thin threads', 130, 290)
    + T(400, 560, 'the threads slide past each other; they do not shrink', 's'))
def dim(x1, x2, y, s, col=INK):
    return thin(x1, y, x2, y, col, 3) + thin(x1, y - 8, x1, y + 8, col, 3) + thin(x2, y - 8, x2, y + 8, col, 3) + T((x1 + x2) / 2, y - 12, s, 's')
put(U1, 'expl.6', title('The muscle pulls near the elbow')
    + seg(200, 130, 200, 330, 56, SKIN) + seg(200, 330, 600, 330, 52, SKIN) + circ(200, 330, 28, SKIN)
    + f'<path d="M600,305 Q660,300 660,330 Q660,360 600,355Z" fill="{SKIN}" class="o"/>'
    + thin(640, 358, 640, 408, INK, 3) + path('M610,408 L670,408 L680,470 L600,470Z', '#6bb26b') + T(640, 448, 'bag', 's')
    + carrow(246, 316, 246, 200, RED, 7) + lab(250, 250, 'muscle pulls up', 420, 215) + dashed([(246, 345), (246, 520)], GREY, 2) + dashed([(200, 345), (200, 575)], GREY, 2) + dashed([(600, 365), (600, 575)], GREY, 2)
    + dim(200, 246, 520, '4 cm') + dim(200, 600, 575, '32 cm')
    )
def fish_icon():
    b = path('M-90,0 C-60,-50 40,-55 90,-5 L130,-40 L130,40 L90,5 C40,55 -60,50 -90,0Z', '#9ec9e6')
    b += thin(-70, 0, 100, 0, INK, 5) + ''.join(thin(x, -22, x, 22, INK, 3) for x in range(-50, 80, 18)) + circ(-62, -8, 5, INK)
    return b
def crab_ring():
    return circ(0, 0, 72, '#c9573a') + circ(0, 0, 52, '#e8593b').replace('class="o"', 'class="o" style="stroke-width:2"') + circ(0, 0, 40, '#f08a6b').replace('class="o"', 'style="stroke:none"') + circ(0, -5, 14, '#fff6e0')
def worm_icon():
    b = ''
    for k in range(7):
        x = -90 + k * 27
        b += f'<rect class="o" x="{x}" y="-30" width="27" height="60" rx="10" fill="#bfe3f5" style="stroke-width:3"/>'
    return b
panels = ''
for cx, nm, cap1, cap2, icon in ((145, 'fish', 'bones', 'inside', sc(fish_icon(), 0, 0, 1)), (400, 'crab', 'hard coat', 'outside', sc(crab_ring(), 0, 0, 1)), (655, 'earthworm', 'rings full', 'of liquid', sc(worm_icon(), 0, 0, 1))):
    panels += rect(cx - 120, 95, 240, 420, '#fff', 16) + T(cx, 140, nm, 't') + sc(icon, cx, 300, .8 if nm == 'fish' else 1) + T(cx, 450, cap1, 's') + T(cx, 478, cap2, 's')
put(U1, 'expl.7', title('Three ways to hold a body up').replace('', '') + panels)
def leg3(pts, w=12, col='#c9573a'):
    b = ''
    for k in range(len(pts) - 1): b += seg(*pts[k], *pts[k + 1], w, col)
    for p in pts[1:-1]: b += circ(p[0], p[1], w * .62, '#a9432a')
    return b
def crab_top():
    b = ''
    for sgn in (-1, 1):
        for k, (y0, ang) in enumerate(((310, 10), (340, 35), (365, 60), (385, 80))):
            x0 = 400 + sgn * 110
            pts = [(x0, y0), (x0 + sgn * 70, y0 - 30 + k * 5), (x0 + sgn * 130, y0 + 20 + k * 12), (x0 + sgn * 150, y0 + 80 + k * 12)]
            b += leg3(pts)
        # claw arm
        b += leg3([(400 + sgn * 100, 260), (400 + sgn * 170, 215), (400 + sgn * 205, 160)], 18)
        cx, cy = 400 + sgn * 215, 120
        b += path(f'M{cx-sgn*30},{cy+40} Q{cx-sgn*50},{cy-30} {cx},{cy-60} Q{cx+sgn*8},{cy-20} {cx+sgn*6},{cy+10} Q{cx+sgn*50},{cy-10} {cx+sgn*55},{cy+30} Q{cx+sgn*40},{cy+60} {cx-sgn*30},{cy+40}Z', '#e8593b')
        b += seg(400 + sgn * 40, 240, 400 + sgn * 52, 205, 6, INK) + circ(400 + sgn * 52, 200, 11, '#fff') + dot(400 + sgn * 52, 198, 4)
    b += el(400, 330, 140, 100, '#e8593b') + el(400, 320, 100, 70, '#f08a6b').replace('class="o"', 'class="o" style="stroke-width:2"')
    return b
put(U1, 'term.14', title('A crab: hard shell outside') + crab_top() + lab(400, 330, 'hard shell', 400, 540) + lab(540, 400, 'jointed legs', 640, 480) + lab(615, 120, 'claw', 700, 80))
# ---------- electrical safety ----------
U2 = 'sci.electricity.electrical-safety.L4'
COPPER, PLASTIC = '#d9733a', '#e8593b'
def bird(x, y, s=1, col='#6b4a3a', flip=False):
    """mynah-like bird standing with feet at (x, y), facing left"""
    b = thin(-8, -14, -8, 0, INK, 4) + thin(8, -14, 8, 0, INK, 4)
    b += poly([(22, -40), (80, -22), (70, -50), (30, -62)], '#4a3328')
    b += el(0, -42, 34, 26, col, -10) + circ(-30, -68, 15, '#2b2b33') + poly([(-44, -72), (-70, -64), (-44, -62)], '#f6c744') + circ(-34, -72, 4, '#fff') + dot(-35, -72, 2)
    return g(b, x, y, s * (-1 if flip else 1))
def arrows_along(pts, gap=44, col=INK, sz=10):
    b = ''
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1)
        n = max(int(L // gap), 1)
        for k in range(n):
            t = (k + .5) / n; x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            b += poly([(x + math.cos(a) * sz, y + math.sin(a) * sz), (x - math.cos(a) * sz - math.sin(a) * sz * .8, y - math.sin(a) * sz + math.cos(a) * sz * .8), (x - math.cos(a) * sz + math.sin(a) * sz * .8, y - math.sin(a) * sz - math.cos(a) * sz * .8)], col)
    return b
def wirepath(pts, col=COPPER, w=8): return tube('M' + ' L'.join(f'{x},{y}' for x, y in pts), w, col)
def fan(x, y, s=1):
    b = seg(0, -50, 0, -10, 8, GREY) + rect(-28, -10, 56, 30, '#9aa0ab', 8)
    b += el(-95, 4, 85, 11, '#d9a35f', -4) + el(95, 4, 85, 11, '#d9a35f', 4)
    return sc(b, x, y, s)
put(U2, 'term.0', title('Current runs along the wire in the wall') + ground(560, '#e4d4b5') + rect(120, 100, 560, 460, '#f2e8d0', 6)
    + thin(120, 100, 680, 100, INK, 6) + fan(400, 135, 1)
    + wirepath([(200, 420), (200, 100)], COPPER, 8).replace('M200,420 L200,100', 'M200,420 L200,112') + '' + wirepath([(200, 112), (400, 112), (400, 125)], COPPER, 8)
    + arrows_along([(200, 410), (200, 112), (400, 112), (400, 125)], 52, '#fff6e0', 9)
    + rect(165, 420, 70, 90, '#fff', 8) + rect(185, 445, 30, 40, STEEL, 4) + lab(200, 470, 'switch', 110, 560).replace('', '') + lab(300, 112, 'wire inside the wall', 560, 300))
def magnify(cx, cy, r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" class="o"/>'
def electron_dots(x0, x1, ys, n, seed=0):
    b = ''
    for r, y in enumerate(ys):
        for k in range(n):
            x = x0 + (x1 - x0) * (k + .5 * (r % 2)) / n
            b += circ(x, y, 7, '#4aa3df')
    return b
put(U2, 'term.2', title('Inside a copper wire') + rect(40, 150, 720, 260, '#e9a06a', 30)
    + ''.join(circ(110 + 90 * i + 45 * (r % 2), 190 + r * 55, 24, '#d9733a') for r in range(5) for i in range(7) if 90 < 110 + 90 * i + 45 * (r % 2) < 720)
    + ''.join(circ(150 + 90 * i + 25 * (r % 2), 217 + r * 55, 8, '#4aa3df') for r in range(4) for i in range(7) if 150 + 90 * i + 25 * (r % 2) < 730)
    + carrow(560, 470, 700, 470, BLUE, 8) + T(300, 475, 'tiny dots (electrons) drift one way', 's') + T(400, 120, 'copper wire, magnified', 's').replace('', ''))
def spoon(x, y, s=1, rot=0):
    return g(path('M0,-120 C-34,-120 -40,-70 -22,-40 C-12,-24 -8,-14 -8,10 L-10,130 Q0,142 10,130 L8,10 C8,-14 12,-24 22,-40 C40,-70 34,-120 0,-120Z', '#d8dde6') + el(-4, -85, 8, 20, '#fff', 0).replace('class="o"', 'style="opacity:.8"'), x, y, s, rot)
def tick(x, y, s=1): return f'<path d="M{x-20*s},{y} L{x-5*s},{y+16*s} L{x+22*s},{y-22*s}" fill="none" stroke="#2e9a4b" stroke-width="{9*s}" stroke-linecap="round" stroke-linejoin="round"/>'
def glass(x, y, w=110, h=150, fill='#cfe9f7'):
    return path(f'M{x-w/2},{y-h/2} L{x+w/2},{y-h/2} L{x+w/2-12},{y+h/2} L{x-w/2+12},{y+h/2}Z', '#f4fbff') + path(f'M{x-w/2+3},{y-h/2+35} L{x+w/2-3},{y-h/2+35} L{x+w/2-13},{y+h/2-3} L{x-w/2+13},{y+h/2-3}Z', fill, 2)
def coil(x, y, n=7, w=130):
    pts = ''
    d = f'M{x-w/2},{y}'
    for k in range(n): d += f' c10,-40 {w/n-10},-40 {w/n},0 c-4,22 -{w/n-8},22 0,0'.replace(' c-4,22 -%s,22 0,0' % (w/n-8), '')
    return tube(f'M{x-w/2},{y+30} ' + ' '.join(f'Q{x-w/2+(k+.5)*w/n},{y-85} {x-w/2+(k+1)*w/n},{y+30}' for k in range(n)), 9, COPPER)
put(U2, 'term.3', title('Current can pass through these')
    + spoon(150, 300, 1.15, 30) + coil(400, 310, 6, 190) + glass(650, 300) + ''.join(circ(640 + 20 * math.cos(k * 1.3) * (k % 3), 330 + 12 * k % 40, 3, '#fff') for k in range(5))
    + tick(150, 470, 1.4) + tick(400, 470, 1.4) + tick(650, 470, 1.4) + T(150, 540, 'steel spoon', 's') + T(400, 540, 'copper wire', 's') + T(650, 540, 'salty water', 's'))
def cable_cross(x, y, r=110):
    b = circ(x, y, r, PLASTIC) + circ(x, y, r - 24, '#fff6e0').replace('class="o"', 'class="o" style="stroke-width:3"')
    for k in range(7):
        a = k * 2 * math.pi / 6
        px, py = (x + math.cos(a) * (r - 62) * (1 if k else 0), y + math.sin(a) * (r - 62) * (1 if k else 0))
        b += circ(px, py, 20, '#f08a4a') + circ(px - 5, py - 5, 6, '#fbd0a0').replace('class="o"', 'style="stroke:none"')
    return b
def cable_side(x, y, L=300, hgt=70, col=PLASTIC):
    b = rect(x, y - hgt / 2, L, hgt, col, hgt / 2)
    for k in range(7): b += f'<line x1="{x+L-10}" y1="{y-24+k*8}" x2="{x+L+130}" y2="{y-50+k*16.5}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><line x1="{x+L-10}" y1="{y-24+k*8}" x2="{x+L+130}" y2="{y-50+k*16.5}" stroke="#f08a4a" stroke-width="5" stroke-linecap="round"/>'
    return b
put(U2, 'term.4', title('Inside a cable') + cable_side(40, 240, 330) + cable_cross(570, 380, 105) + lab(200, 240, 'plastic coat', 160, 140) + lab(460, 240, 'shiny copper strands', 560, 170))
def cell_h(x, y, w=110, h=60, col='#f6c744'):
    """pencil cell lying flat, + end on the right"""
    return rect(x, y - h / 2, w, h, col, 8) + rect(x + w, y - 12, 14, 24, STEEL, 3) + rect(x, y - h / 2, 26, h, GREY, 8)
def pm(x, y, plus=True): return circ(x, y, 17, '#fff') + T(x, y + 9, '+' if plus else '–', 't')
put(U2, 'term.5', title('The torch: a loop for the current')
    + rect(90, 205, 620, 140, '#aab4c6', 40) + rect(110, 222, 460, 106, '#eef2f8', 30) + poly([(595, 222), (700, 175), (700, 375), (595, 328)], '#ffe9a0')
    + wirepath([(262, 275), (300, 275), (300, 240), (500, 240), (500, 262)], COPPER, 6) + wirepath([(540, 305), (540, 318), (130, 318), (130, 275), (150, 275)], COPPER, 6)
    + cell_h(150, 275, 110, 60) + circ(540, 275, 32, '#ffe066') + thin(520, 268, 560, 268, INK, 3)
    + dot(400, 240, 8, INK).replace('cx="400"', 'cx="350"') + dot(450, 240, 8, INK) + thin(350, 240, 440, 215, INK, 6)
    + arrows_along([(300, 240), (500, 240), (500, 262)], 60, RED, 11) + arrows_along([(540, 305), (540, 318), (130, 318), (130, 275)], 60, RED, 11)
    + T(205, 190, 'cell', 's') + T(400, 190, 'switch', 's') + T(540, 190, 'bulb', 's') + T(400, 440, 'the current goes round and round the loop', 's') + T(400, 478, 'if the loop is broken, it stops', 's'))
put(U2, 'term.6', title('Two cells in a torch: plus and minus') + rect(90, 215, 620, 150, '#aab4c6', 40) + rect(110, 232, 580, 116, '#eef2f8', 30)
    + cell_h(130, 290, 220, 80) + cell_h(380, 290, 220, 80) + pm(154, 290, False) + pm(322, 290, True) + pm(404, 290, False) + pm(572, 290, True)
    + T(240, 430, 'cell 1', 's') + T(490, 430, 'cell 2', 's') + T(400, 520, 'the plus end of one cell touches the minus end of the next', 's'))
def led(x, y, s=1):
    b = f'<path d="M-50,0 L-50,-70 A50,50 0 0 1 50,-70 L50,0Z" fill="#e8593b" class="o"/><rect class="o" x="-62" y="0" width="124" height="14" fill="#c9423a" rx="4"/>'
    b += seg(-24, 14, -24, 170, 7, STEEL) + seg(24, 14, 24, 100, 7, STEEL)
    return sc(b, x, y, s)
put(U2, 'term.7', title('An LED has a long and a short leg') + led(400, 270, 1.4) + pm(367, 535, True) + T(340, 545, 'long leg: +', 's', 'end') + pm(433, 435, False) + T(462, 445, 'short leg: –', 's', 'start'))
def pole(x, y0, y1, w=22): return rect(x - w / 2, y0, w, y1 - y0, '#8b5a2b', 4)
def house(x, y, w=300, h=220):
    return path(f'M{x-20},{y} L{x+w/2},{y-110} L{x+w+20},{y}Z', '#c9573a') + rect(x, y, w, h, '#fff', 4)
put(U2, 'term.9', title('Mains power: from pole to socket') + ground(560, '#cfe6a8') + pole(120, 130, 560) + rect(60, 150, 120, 14, '#8b5a2b', 3)
    + '<path d="M180,157 Q300,250 440,288" fill="none" stroke="#1f2440" stroke-width="5"/>' + house(430, 270, 300, 290)
    + f'<path d="M470,224 L470,430" stroke="{INK}" stroke-width="5" fill="none" stroke-dasharray="8 7"/>'.replace('470,224', '470,300').replace('L470,430', 'L470,525 L560,525')
    + rect(560, 500, 56, 52, '#fff', 8) + rect(574, 512, 10, 14, INK, 2) + rect(594, 512, 10, 14, INK, 2) + rect(584, 532, 10, 12, INK, 2).replace('', '')
    + arrows_along([(470, 300), (470, 525), (560, 525)], 50, RED, 9) + T(120, 120, 'pole', 's') + lab(330, 218, 'cable to the house', 330, 120) + lab(588, 525, 'wall socket', 640, 440))
def warn_sign(x, y, s=1):
    return sc(poly([(0, -50), (50, 36), (-50, 36)], '#f6c744') + poly([(6, -20), (-12, 8), (0, 8), (-6, 28), (14, -4), (2, -4)], INK), x, y, s)
put(U2, 'term.10', title('A bare wire high above the street') + ground(540, '#cfe6a8') + pole(560, 120, 540, 26) + rect(480, 140, 170, 14, '#8b5a2b', 3)
    + thin(40, 160, 760, 175, INK, 6).replace('', '') + bird(300, 168, 1.25) + warn_sign(560, 300, 1.3) + lab(380, 160, 'bird sits on one wire', 280, 280) + lab(615, 300, 'danger sign', 680, 420).replace('', ''))
put(U2, 'term.12', title('The earth rod') + rect(0, 380, 800, 220, '#8a6a47', 0) + rect(0, 380, 800, 20, '#b99660', 0).replace('class="o"', 'style="stroke:none"') + thin(0, 380, 800, 380, INK, 5) + pole(200, 110, 380, 24) + rect(140, 160, 120, 90, '#9aa0ab', 10)
    + seg(210, 250, 210, 330, 6, COPPER) + wirepath([(210, 250), (320, 250), (320, 330), (500, 330)], COPPER, 6) + seg(500, 330, 500, 540, 16, STEEL) + rect(485, 320, 30, 26, COPPER, 4)
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="9" fill="#5fa8d3" stroke="{INK}" stroke-width="2"/>' for x, y in ((420, 450), (580, 480), (610, 430), (400, 520), (650, 540))) + lab(500, 480, 'metal rod in damp soil', 640, 330 - 90).replace('', '') + lab(210, 200, 'transformer', 400, 150))
def socket(x, y, s=1, glow=False):
    b = rect(-90, -90, 180, 180, '#fff', 18) + circ(0, -38, 13, '#2b2b33') + circ(-34, 28, 10, '#2b2b33') + circ(34, 28, 10, '#2b2b33')
    return sc(b, x, y, s)
def aa_cell(x, y, s=1):
    return sc(rect(-32, -110, 64, 220, '#f6c744', 8) + rect(-14, -126, 28, 18, STEEL, 3) + rect(-32, 80, 64, 30, GREY, 8) + T(0, -40, '+', 't') + T(0, 70, '–', 't'), x, y, s)
put(U2, 'term.13', title('A cell and the mains') + ground(520, '#e4d4b5') + rect(190, 460, 120, 60, '#f6c744', 4) + T(250, 440, '1.5 V', 's') + T(250, 560, 'a pencil cell', 's')
    + rect(490, 100, 120, 420, '#e8593b', 4) + f'<path d="M475,270 L505,262 L475,300 L505,292 L505,284" fill="none" stroke="{INK}" stroke-width="0"/>' + rect(470, 270, 160, 30, CREAM, 0).replace('class="o"', 'style="stroke:none"') + thin(470, 272, 500, 262, INK, 5) + thin(470, 298, 500, 288, INK, 5)
    + thin(600, 272, 630, 262, INK, 5) + thin(600, 298, 630, 288, INK, 5) + T(550, 80, 'about 230 V', 's') + T(550, 560, 'the mains', 's').replace('', '') + T(400, 330, 'about 150 times taller', 's', 'middle').replace('', ''))
put(U2, 'term.14', title('Cell and socket') + aa_cell(220, 320, 1.2) + T(220, 530, 'pencil cell', 's') + T(220, 130, '1.5 volts', 't') + socket(580, 320, 1.4) + T(580, 530, 'wall socket', 's') + T(580, 130, 'about 230 volts', 't'))
def pipe(x, y, w, h, col='#8f8f98'): return rect(x, y - h / 2, w, h, col, 10)
put(U2, 'term.15', title('Narrow pipe, wide pipe')
    + pipe(60, 190, 680, 40) + rect(75, 180, 650, 20, '#bfe3f5', 4).replace('class="o"', 'style="stroke:none"') + carrow(90, 190, 200, 190, BLUE, 4).replace('', '') + T(400, 255, 'narrow pipe: only a trickle', 's')
    + pipe(60, 400, 680, 120) + rect(75, 360, 650, 80, '#bfe3f5', 4).replace('class="o"', 'style="stroke:none"') + ''.join(carrow(100 + k * 190, 400, 190 + k * 190, 400, BLUE, 10) for k in range(3)) + T(400, 505, 'wide pipe: a strong flow', 's'))
def ladder_row(y, col, label): return rect(130, y, 540, 60, '#fff', 12) + circ(190, y + 30, 20, col) + T(250, y + 38, label, 's', 'start')
put(U2, 'term.16', title('How hard is it for current to pass?') + ladder_row(110, '#f08a4a', 'dry rubber') + ladder_row(200, '#f3c9a8', 'dry skin') + ladder_row(290, '#bfe3f5', 'salty water') + ladder_row(380, COPPER, 'copper wire')
    + carrow(90, 470, 90, 110, RED, 9) + T(90, 520, 'easy', 's') + T(90, 560, 'to pass', 's').replace('', '') + T(60, 95, 'hard', 's').replace('', '') + T(400, 570, 'a scale of resistance, in ohms', 's'))
put(U2, 'term.17', title('A heavy-duty socket') + rect(200, 100, 400, 400, '#fff', 30) + circ(400, 220, 34, '#2b2b33') + circ(310, 370, 28, '#2b2b33') + circ(490, 370, 28, '#2b2b33') + T(250, 175, '16 A', 't', 'middle').replace('', '') + T(400, 560, 'the number printed on it is the largest current it is built for', 's'))
def ruler_h(x, y, w, h=70):
    b = rect(x, y, w, h, '#f2d58a', 4)
    n = 20
    for k in range(n + 1): b += thin(x + k * w / n, y, x + k * w / n, y + (34 if k % 5 == 0 else 20), INK, 3)
    return b
put(U2, 'term.18', title('An ampere is big; a milliampere is tiny') + ruler_h(60, 180, 680) + thin(60, 270, 740, 270, RED, 5) + thin(60, 255, 60, 285, RED, 5) + thin(740, 255, 740, 285, RED, 5) + T(400, 315, '1 ampere (1 A) = a whole metre', 's')
    + rect(60, 400, 680, 70, '#f2d58a', 4) + ''.join(thin(60 + k * 48, 400, 60 + k * 48, 400 + (44 if k % 5 == 0 else 28), INK, 3) for k in range(1, 14)) + rect(204, 400, 48, 70, '#e8593b', 0)
    + T(228, 505, '1 mm', 's') + T(400, 560, '1 milliampere (1 mA) = one tiny millimetre mark', 's') + T(560, 385, 'looking very close up', 's'))
put(U2, 'term.20', title('A charger cable, cut open') + cable_side(40, 300, 300, 40, '#f4f4f4') + cable_cross(560, 300, 100) + lab(180, 300, 'plastic', 180, 440) + lab(540, 280, 'copper strands', 560, 460).replace('', '') + lab(330, 300, 'cut end', 330, 150).replace('', ''))
def spark(x, y, s=1):
    pts = []
    for k in range(16):
        r = (46 if k % 2 == 0 else 20) * s; a = k * math.pi / 8
        pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
    return poly(pts, '#ffe066')
put(U2, 'term.21', title('Bare wires touch: a spark')
    + f'<circle cx="400" cy="320" r="150" fill="#e8593b" opacity=".25"/><circle cx="400" cy="320" r="100" fill="#e8593b" opacity=".35"/>'
    + seg(60, 160, 360, 300, 26, '#4aa3df') + seg(60, 480, 360, 340, 26, '#2e9a4b') + seg(360, 300, 405, 322, 9, COPPER) + seg(360, 340, 405, 322, 9, COPPER) + spark(400, 322, 1.4)
    + seg(740, 160, 440, 300, 26, '#4aa3df').replace('', '') + seg(740, 480, 440, 340, 26, '#2e9a4b') + seg(440, 300, 400, 322, 9, COPPER) + seg(440, 340, 400, 322, 9, COPPER) + spark(400, 322, 1.2)
    + lab(400, 400, 'bright spark', 600, 560).replace('', '') + lab(330, 420, 'red-hot, glowing', 150, 560))
def plug_block(x, y, col='#e8e8ee'): return rect(x - 28, y - 35, 56, 70, col, 8) + thin(x - 10, y + 35, x - 10, y + 52, INK, 6) + thin(x + 10, y + 35, x + 10, y + 52, INK, 6)
put(U2, 'term.22', title('Too many plugs on one board') + ground(520, '#e4d4b5') + rect(560, 330, 150, 150, '#fff', 14) + circ(635, 405, 20, '#2b2b33')
    + f'<circle cx="590" cy="405" r="110" fill="#f28c28" opacity=".28"/><circle cx="590" cy="405" r="70" fill="#e8593b" opacity=".3"/>'
    + rect(90, 440, 440, 60, '#7aa0d6', 10) + ''.join(plug_block(x, 410) + seg(x, 375, x + (x - 250) * .4, 240, 8, INK) for x in (150, 250, 350, 450)).replace('', '')
    + seg(530, 470, 590, 405, 10, INK) + rect(570, 385, 50, 40, '#e8e8ee', 6)
    + lab(590, 405, 'plug at the wall gets hot', 560, 570) + T(300, 190, 'many things plugged in', 's'))
def fuse(x, y, ok=True):
    b = rect(x - 130, y - 36, 260, 72, '#e8f4fa', 14) + rect(x - 150, y - 28, 40, 56, '#c9a14a', 6) + rect(x + 110, y - 28, 40, 56, '#c9a14a', 6)
    if ok: b += thin(x - 120, y, x + 120, y, '#7a7a85', 4)
    else:
        b += thin(x - 120, y, x - 40, y, '#7a7a85', 4) + thin(x + 40, y, x + 120, y, '#7a7a85', 4) + circ(x - 36, y - 6, 4, '#7a7a85') + circ(x + 36, y + 6, 4, '#7a7a85') + f'<path d="M{x-30},{y-14} q10,-14 20,0 M{x+10},{y+16} q10,12 20,0" stroke="#8f8f98" stroke-width="3" fill="none"/>'
    return b
put(U2, 'term.23', title('A fuse: whole, and melted') + fuse(400, 200) + T(400, 290, 'whole wire: current flows', 's') + fuse(400, 430, False) + T(400, 520, 'wire melted: a gap, current stops', 's'))
put(U2, 'term.24', title('Switches in the fuse box') + rect(100, 160, 600, 280, '#aab4c6', 14) + ''.join(rect(140 + k * 90, 210, 64, 130, '#eef2f8', 6) + rect(158 + k * 90, 255 if k != 3 else 235, 28, 60 if k != 3 else 70, '#2b2b33' if k != 3 else '#e8593b', 4).replace('y="255"', 'y="214"' if k != 3 else 'y="288"') for k in range(6))
    + T(400, 500, 'one lever has dropped down: that line is switched off', 's') + lab(407, 330, 'lever down', 560, 130).replace('', ''))
put(U2, 'term.25', title('A fridge with an earth wire') + rect(0, 470, 800, 140, '#8a6a47', 0) + thin(0, 470, 800, 470, INK, 5) + rect(240, 120, 220, 350, '#e8f4fa', 14) + thin(240, 260, 460, 260, INK, 4) + rect(260, 170, 12, 50, GREY, 3) + rect(260, 290, 12, 80, GREY, 3)
    + tube('M460,380 C520,380 540,470 560,520', 8, '#2e9a4b') + rect(520, 520, 110, 22, COPPER, 4) + lab(540, 440, 'green wire goes into the soil', 640, 330).replace('', '') + T(350, 570, 'metal plate in soil', 's').replace('', ''))
def plug3(x, y, s=1):
    b = circ(0, 0, 110, '#aab4c6') + rect(-9, -92, 18, 76, '#2e9a4b', 3) + rect(-62, 12, 18, 56, '#555', 3) + rect(44, 12, 18, 56, '#555', 3)
    return sc(b, x, y, s)
put(U2, 'term.26', title('The long top pin is the earth pin') + plug3(400, 320, 1.7) + lab(400, 215, 'earth pin (green)', 620, 150))
put(U2, 'term.27', title('Does all the current come back?')
    + f'<polygon class="o" points="400,250 345,520 455,520" fill="{STEEL}"/>' + seg(160, 275, 640, 245, 14, '#7a7a85')
    + path('M130,330 Q160,372 220,330Z', '#e8f4fa') + thin(160, 285, 130, 330, INK, 3) + thin(160, 285, 220, 330, INK, 3).replace('', '')
    + path('M580,300 Q610,342 670,300Z', '#e8f4fa') + thin(610, 255, 580, 300, INK, 3) + thin(610, 255, 670, 300, INK, 3)
    + T(175, 440, 'current out', 's') + T(625, 400, 'current back', 's') + T(400, 570, 'a small difference tips it: the switch cuts the power', 's'))
put(U2, 'term.28', title('The main switch') + rect(220, 100, 360, 420, '#aab4c6', 16) + rect(250, 130, 300, 360, '#eef2f8', 10) + rect(340, 190, 120, 240, '#2b2b33', 12) + rect(352, 205, 96, 100, '#e8593b', 8)
    + carrow(680, 330, 480, 250, RED, 8) + T(640, 372, 'one big lever', 's') + T(640, 400, 'cuts everything', 's'))
def wave(x0, x1, y, amp, n, col):
    d = f'M{x0},{y}'
    for k in range(n): d += f' q{(x1-x0)/n/4},{-amp} {(x1-x0)/n/2},0 q{(x1-x0)/n/4},{amp} {(x1-x0)/n/2},0'
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
put(U2, 'term.29', title('A cell and the mains: two kinds of push')
    + rect(80, 110, 640, 190, '#fff', 14) + thin(110, 205, 690, 205, GREY, 2) + thin(110, 150, 690, 150, BLUE, 8) + T(400, 280, 'cell: a steady push, always one way', 's')
    + rect(80, 330, 640, 220, '#fff', 14) + thin(110, 440, 690, 440, GREY, 2) + wave(110, 690, 440, 55, 3, RED).replace('stroke-width="7"', 'stroke-width="8"') + T(400, 530, 'mains: the push goes back and forth, 50 times a second', 's'))
def cloud(x, y, s=1, col='#8b94a6'):
    return sc(circ(-60, 10, 44, col) + circ(0, -20, 58, col) + circ(60, 6, 46, col) + circ(110, 20, 36, col) + rect(-100, 10, 240, 46, col, 20).replace('class="o"', 'style="stroke:none;fill:' + col + '"'), x, y, s)
def bolt(pts, w=10): return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round"/><polyline points="%s" fill="none" stroke="#ffe066" stroke-width="%d" stroke-linejoin="round"/>' % (' '.join(f'{x},{y}' for x, y in pts), INK, w + 6, ' '.join(f'{x},{y}' for x, y in pts), w)
def palm(x, y, s=1):
    b = tube('M0,0 C10,-80 -10,-160 0,-240', 24, '#a9794a')
    for a, L in ((-160, 120), (-120, 110), (-70, 100), (-20, 110), (20, 120), (-195, 100), (60, 90)):
        r = math.radians(a); ex, ey = math.cos(r) * L, -240 + math.sin(r) * L * .6
        b += f'<path d="M0,-240 Q{ex*.5},{-240-60+math.sin(r)*20} {ex},{ey}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M0,-240 Q{ex*.5},{-240-60+math.sin(r)*20} {ex},{ey}" fill="none" stroke="#4fa34a" stroke-width="13" stroke-linecap="round"/>'
    return sc(b, x, y, s)
put(U2, 'term.30', title('Lightning') + ground(560, '#7ab648') + cloud(250, 150, 1.2, '#6c7488') + bolt([(240, 200), (285, 250), (262, 262), (340, 295), (322, 306), (420, 300), (402, 312), (535, 308)])
    + bolt([(322, 306), (300, 400), (315, 410), (285, 520)], 6) + palm(570, 560, 1.1))
put(U2, 'term.31', title('A lightning rod on a roof') + ground(540, '#8a6a47') + rect(220, 260, 360, 280, '#f0e2c0', 6) + poly([(200, 260), (400, 190), (600, 260)], '#c9573a') + seg(400, 190, 400, 110, 8, STEEL) + poly([(392, 110), (408, 110), (400, 70)], STEEL)
    + thin(300, 230, 300, 230, INK, 1).replace('', '') + seg(580, 262, 580, 580, 12, COPPER) + rect(540, 560, 90, 26, COPPER, 4) + lab(400, 100, 'pointed metal rod', 600, 90).replace('', '') + lab(580, 420, 'thick strip to the soil', 660, 340).replace('', ''))
put(U2, 'term.35', title('Current spreads out in the ground').replace('', '')
    + ground(0, '#a9c97a') .replace('y="0"', 'y="90"') + ''.join(f'<ellipse cx="400" cy="400" rx="{rx}" ry="{ry}" fill="{c}" class="o" style="stroke-width:2"/>' for rx, ry, c in ((330, 160, '#fff3b0'), (260, 125, '#ffe066'), (190, 90, '#f6a23c'), (120, 56, '#e8593b'), (60, 28, '#c9372c')))
    + tube('M400,400 C470,330 360,230 440,150', 10, INK).replace('', '') + T(400, 570, 'red: strongest, near the wire; pale: weaker, far away', 's') + lab(400, 400, 'fallen wire touches here', 160, 150).replace('', ''))
put(U2, 'term.36', title('In an emergency, call') + rect(280, 100, 240, 420, '#2b2b33', 36) + rect(298, 150, 204, 320, '#eef2f8', 8) + T(400, 360, '112', 't').replace('class="t"', 'class="t" style="font-size:90px"') + circ(400, 495, 12, '#555').replace('', ''))
put(U2, 'term.37', title('Tap water has salt in it') + glass(250, 320, 190, 250, '#cfe9f7')
    + ''.join(circ(190 + (k * 37) % 120, 250 + (k * 53) % 190, 4, '#fff').replace('class="o"', 'style="stroke:#1f2440;stroke-width:2"') for k in range(14))
    + path('M520,470 Q600,360 680,470Z', '#fffdf5') + ''.join(f'<rect x="{x}" y="{y}" width="9" height="9" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' for x, y in ((590, 440), (610, 452), (570, 455), (630, 440), (600, 425), (650, 458))) + T(250, 540, 'tap water: tiny dots of salt dissolved', 's') + T(600, 520, 'a pinch of salt', 's'))
def skin_slice(x, y, wet):
    b = rect(x, y, 300, 130, '#f6e2cf', 6).replace('class="o"', 'class="o" style="stroke-width:3"')
    b += ''.join(thin(x + 10 + k * 40, y + 12 + (k % 2) * 16, x + 40 + k * 40, y + 12 + (k % 2) * 16, '#d9b99a', 3) for k in range(7)) if not wet else ''
    if wet: b += ''.join(f'<path d="M{x+30+k*60},{y+14} q-14,26 0,42 q14,-16 0,-42Z" fill="#4aa3df" stroke="{INK}" stroke-width="2"/><path d="M{x+30+k*60},{y+60} v50" stroke="#4aa3df" stroke-width="8" stroke-linecap="round" opacity=".8"/>' for k in range(5))
    b += rect(x, y + 130, 300, 70, '#e89a8c', 6).replace('class="o"', 'class="o" style="stroke-width:3"')
    return b
put(U2, 'expl.4', title('Skin: dry and wet') + skin_slice(60, 170, False) + skin_slice(440, 170, True)
    + T(210, 130, 'dry skin', 't') + T(590, 130, 'wet skin', 't') + T(210, 400, 'thick pale outer layer', 's') + T(210, 450, 'about 1,00,000 ohms', 't') + T(590, 400, 'water fills the outer layer', 's') + T(590, 450, 'about 1,000 ohms', 't'))
def frac(x, y, top, bot, col=INK):
    return T(x, y - 14, top, 't') + thin(x - 90, y, x + 90, y, INK, 5) + T(x, y + 42, bot, 't')
put(U2, 'expl.5', title('The same push, two very different currents')
    + rect(40, 100, 350, 430, '#fff', 16) + T(215, 150, 'dry hand', 't') + frac(215, 270, '230 volts', '1,00,000 ohms') + T(215, 380, '=  about 2 mA', 't') + T(215, 440, 'a faint tingle', 's')
    + rect(410, 100, 350, 430, '#fff', 16) + T(585, 150, 'wet hand', 't') + frac(585, 270, '230 volts', '1,000 ohms') + T(585, 380, '=  about 230 mA', 't') + T(585, 440, '100 times more: dangerous', 's'))
def plug_end(x, y):
    return rect(x, y - 45, 90, 90, '#aab4c6', 14) + rect(x + 90, y - 28, 30, 12, '#555', 2) + rect(x + 90, y + 16, 30, 12, '#555', 2)
put(U2, 'expl.9', title('A cable: good and damaged') + cable_cross(190, 270, 95) + T(190, 410, 'good: copper', 's') + T(190, 440, 'wrapped in plastic', 's')
    + seg(430, 300, 600, 300, 38, PLASTIC) + plug_end(600, 300) + rect(536, 276, 36, 48, '#f6e2a8', 3).replace('class="o"', 'style="stroke:none"')
    + ''.join(thin(536, 284 + k * 8, 572, 284 + k * 8, COPPER, 5) for k in range(4)) + thin(528, 268, 546, 296, INK, 4) + thin(574, 280, 560, 330, INK, 4)
    + poly([(500, 190), (540, 250), (460, 250)], '#e8593b') + T(500, 235, '!', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + T(515, 410, 'damaged: a crack near', 's') + T(515, 440, 'the plug shows bare copper', 's'))
def loop_rect(x, y, w, h, col=COPPER): return wirepath([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], col, 7)
def lamp_b(x, y, lit=True): return circ(x, y, 34, '#ffe066' if lit else '#e9e4cf') + thin(x - 14, y + 2, x + 14, y + 2, INK, 3)
put(U2, 'expl.10', title('Lamp circuit: normal, and a short circuit')
    + loop_rect(80, 190, 260, 240) + rect(150, 175, 120, 30, CREAM, 0).replace('class="o"', 'style="stroke:none"') + lamp_b(210, 190) + rect(170, 415, 80, 30, '#f6c744', 4) + arrows_along([(80, 190), (80, 430), (340, 430), (340, 190), (250, 190)], 70, RED, 10).replace('', '')
    + T(210, 500, 'current goes through the lamp', 's') + T(210, 540, 'lamp glows', 's')
    + loop_rect(460, 190, 260, 240) + rect(530, 175, 120, 30, CREAM, 0).replace('class="o"', 'style="stroke:none"') + lamp_b(590, 190, False) + rect(550, 415, 80, 30, '#f6c744', 4)
    + wirepath([(460, 300), (720, 300)], COPPER, 7) + circ(590, 300, 16, '#e8593b') + spark(590, 300, .7) + f'<circle cx="590" cy="300" r="70" fill="#e8593b" opacity=".3"/>'
    + arrows_along([(460, 430), (720, 430), (720, 300), (460, 300)], 70, RED, 10).replace('', '') + T(590, 500, 'a shortcut: lamp stays dark', 's') + T(590, 540, 'wires glow red-hot', 's'))
put(U2, 'expl.11', title('Add up the current') + ground(520, '#e4d4b5') + rect(90, 420, 420, 56, '#7aa0d6', 10)
    + ''.join(plug_block(x, 395) + T(x, 310, a.split()[0], 's') + T(x, 338, a.split()[1] + ' A', 's') for x, a in ((150, 'iron 4'), (250, 'heater 4'), (350, 'fan 1'), (450, 'TV 1')))
    + seg(510, 450, 600, 410, 10, INK) + rect(600, 330, 140, 160, '#fff', 12) + circ(670, 410, 18, '#2b2b33') + f'<circle cx="670" cy="410" r="95" fill="#f28c28" opacity=".28"/>'
    + T(670, 310, 'wall socket: 6 A', 's') + T(300, 200, '4 + 4 + 1 + 1 = 10 A', 't') + T(300, 245, 'more than the 6 A it can safely carry', 's') + T(300, 570, 'the wire gets hot', 's'))
def mcb(x, y):
    return rect(x - 45, y - 80, 90, 160, '#eef2f8', 8) + rect(x - 18, y - 55, 36, 70, '#2b2b33', 5) + rect(x - 14, y - 12, 28, 24, '#e8593b', 3) + T(x, y + 55, '16', 's')
put(U2, 'expl.12', title('Fuse and switch: the safety guards') + fuse(210, 190) + T(210, 260, 'fuse: wire whole', 's') + fuse(210, 400, False) + T(210, 470, 'wire melted: power off', 's') + mcb(620, 300) + T(620, 420, 'MCB switch', 's') + T(620, 460, 'lever down: power off', 's'))
put(U2, 'expl.13', title('Earth wire: a safe way out')
    + rect(0, 520, 800, 90, '#8a6a47', 0) + thin(0, 520, 800, 520, INK, 5) + path('M40,420 L40,330 Q40,280 110,280 L310,280 Q360,280 360,330 L400,420Z', '#c9ced8') + path('M40,420 L400,420 L380,450 L60,450Z', '#8f8f98') + rect(120, 245, 140, 30, '#9aa0ab', 10)
    + tube('M200,420 L230,340 L180,340 L240,300 L200,300', 7, RED) + thin(200, 300, 200, 282, RED, 5) + dot(200, 282, 7, RED) + T(130, 395, 'loose red wire', 's').replace('', '')
    + tube('M300,300 L460,300 L560,300 L640,300 L700,300 L700,520', 8, '#2e9a4b') + rect(620, 520, 150, 24, COPPER, 4)
    + arrows_along([(300, 300), (700, 300), (700, 510)], 60, '#2e9a4b', 14).replace('fill="#2e9a4b"', 'fill="#fff6e0"') + lab(200, 330, 'red wire touches the metal body', 200, 180) + lab(500, 300, 'green wire', 520, 230) + lab(695, 540, 'plate in soil', 560, 580))
# ---------- inheritance ----------
U3 = 'sci.evolution.inheritance.L4'
def dog(x, y, s=1, col='#f3ead2', ear=1, legh=80, bodyrx=80, bush=False, snout=40, flip=False):
    """a dog standing on the ground at (x, y), facing right"""
    by = -legh - 28
    b = ''
    for lx in (-bodyrx * .62, -bodyrx * .38, bodyrx * .4, bodyrx * .64):
        b += rect(lx - 6, by + 10, 12, legh + 18, col, 5)
    b += (path(f'M{-bodyrx+8},{by-8} C{-bodyrx-40},{by-40} {-bodyrx-50},{by-70} {-bodyrx-20},{by-90} C{-bodyrx-45},{by-60} {-bodyrx-25},{by-35} {-bodyrx+14},{by+4}Z', col) if bush
          else tube(f'M{-bodyrx+6},{by-6} C{-bodyrx-30},{by+10} {-bodyrx-36},{by+50} {-bodyrx-26},{by+70}', 9, col))
    b += el(0, by, bodyrx, 30, col) + path(f'M{bodyrx*.55},{by-14} L{bodyrx*.9},{by-60} L{bodyrx*1.15},{by-62} L{bodyrx*.95},{by+10}Z', col)
    hx, hy = bodyrx * 1.05 + 14, by - 70
    b += el(hx, hy, 30, 24, col, 10) + path(f'M{hx+16},{hy-8} L{hx+16+snout},{hy+4} Q{hx+16+snout+6},{hy+16} {hx+16+snout-8},{hy+18} L{hx+14},{hy+16}Z', col) + circ(hx + 16 + snout, hy + 6, 5, INK) + circ(hx + 8, hy - 6, 4, INK)
    if ear >= .5: b += path(f'M{hx-8},{hy-14} Q{hx-30},{hy+8} {hx-14},{hy+30} Q{hx+4},{hy+10} {hx+4},{hy-10}Z', '#d9c9a0' if col == '#f3ead2' else GREY)
    else: b += poly([(hx - 14, hy - 16), (hx - 8, hy - 52), (hx + 8, hy - 18)], col)
    return g(b, x, y, s * (-1 if flip else 1))
def pom(x, y, s=1, flip=False):
    c = '#f0a04a'
    b = ''.join(circ(math.cos(k * .52) * 48, -62 + math.sin(k * .52) * 38, 14, c) for k in range(12)) + el(0, -62, 46, 36, c)
    b += circ(-46, -92, 24, c) + circ(-40, -76, 18, c) + ''.join(rect(lx, -30, 11, 30, c, 5) for lx in (-30, -12, 14, 30))
    b += circ(56, -86, 24, c) + poly([(46, -105), (50, -132), (62, -108)], c) + poly([(60, -108), (72, -126), (74, -100)], c) + poly([(66, -80), (92, -72), (68, -68)], '#f6c58b') + circ(92, -72, 4, INK) + circ(58, -92, 3.5, INK)
    return g(b, x, y, s * (-1 if flip else 1))
def rajma(x, y, L, rot=0, col='#b5473a'):
    return g(el(0, 0, L / 2, L / 4.2, col) + circ(L * .12, L * .02, L / 16, '#fff6e0') .replace('class="o"', 'style="stroke:none"'), x, y, 1, rot)
put(U3, 'term.1', title('30 beans, no two the same length')
    + ''.join(rajma(75 + (k % 10) * 72, 150 + (k // 10) * 130, 44 + ((k * 7) % 5) * 5 + (k % 3) * 3, ((k * 13) % 30) - 15) for k in range(30))
    + T(400, 540, 'every one is a rajma bean, yet they differ a little', 's'))
put(U3, 'term.3', title('The average length') + ''.join(rajma(x, 270, L * 7, 0) + T(x, 340, f'{L} mm', 't') for x, L in ((160, 14), (400, 15), (640, 16)))
    + T(400, 450, '(14 + 15 + 16) ÷ 3 = 15', 't') + T(400, 500, 'the average is 15 millimetres', 's'))
put(U3, 'term.4', title('Tally: one mark for each bean') + ''.join(rect(60 + k * 230, 160, 200, 300, '#fff', 14) + T(160 + k * 230, 210, f'{14 + k} mm', 't') for k in range(3))
    + ''.join(rajma(160, 300 + (k % 2) * 0, 100, -20) for k in [0]).replace('', '') + rajma(390, 270, 105, 0) + rajma(620, 270, 112, 10)
    + ''.join(thin(300 + 230 * 0 + 120 * 0 + 0, 0, 300, 0).replace('', '') for _ in [0]) + ''.join(thin(335 + k * 24, 340, 335 + k * 24, 420, INK, 6) for k in range(4)) + thin(322, 412, 435, 348, INK, 6) + T(400, 520, 'one mark in the 15 mm box for each 15 mm bean', 's'))
BASE = {'A': '#e8593b', 'T': '#4aa3df', 'C': '#7ab648', 'G': '#f6c744'}
def dna_row(x, y, letters, sz=36, hl=(), dim=False):
    b = ''
    for k, ch in enumerate(letters):
        c = BASE[ch]
        b += f'<rect x="{x+k*sz}" y="{y}" width="{sz-3}" height="{sz-3}" rx="6" fill="{c}" stroke="{INK}" stroke-width="{4 if k in hl else 2.5}" opacity="{.55 if dim else 1}"/>' + f'<text x="{x+k*sz+(sz-3)/2}" y="{y+sz*.68}" text-anchor="middle" style="font:700 {int(sz*.55)}px sans-serif;fill:{INK}">{ch}</text>'
    return b
def hospital_cross(x, y, s=1): return sc(rect(-40, -40, 80, 80, '#fff', 8) + rect(-8, -26, 16, 52, RED, 2) + rect(-26, -8, 52, 16, RED, 2), x, y, s)
def blood_bag(x, y, grp, s=1):
    return sc(path('M-60,-80 L60,-80 Q70,-80 70,-70 L70,70 Q70,90 50,90 L-50,90 Q-70,90 -70,70 L-70,-70 Q-70,-80 -60,-80Z', '#e8593b') + rect(-22, -100, 44, 24, STEEL, 4) + circ(0, 10, 38, '#fff') + T(0, 28, grp, 't').replace('class="t"', 'class="t" style="font-size:44px"') + tube('M0,90 Q0,150 60,170', 8, '#e8593b'), x, y, s)
put(U3, 'term.5', title('A hospital checks your blood group') + hospital_cross(160, 220, 1.6) + T(160, 330, 'hospital', 's') + blood_bag(430, 280, 'B', 1.4) + tick(640, 270, 2) + T(640, 360, 'matches?', 's') + T(400, 560, 'the groups must match before blood is given', 's'))
def bean_plant(x, y, s=1):
    b = tube('M0,0 C-6,-60 6,-110 0,-170', 10, '#4f9d3a')
    for lx, ly, a in ((-30, -60, -30), (32, -90, 30), (-34, -125, -40), (30, -150, 40)): b += leaf(lx, ly, 34, 20, a)
    b += el(10, -5, 20, 9, '#7ab648', 70).replace('', '')
    return sc(b, x, y, s)
put(U3, 'term.6', title('A seed grows into a plant like its parents') + ground(480, '#a9794a') + rajma(150, 400, 80, -20) + T(150, 530, 'rajma seed', 's') + carrow(250, 400, 400, 400, INK, 8) + T(325, 375, 'grows', 's')
    + bean_plant(570, 480, 1.6) + T(570, 530, 'rajma plant', 's') + T(400, 570, 'what is passed on is called inheritance', 's').replace('', ''))
def cells_grid(cx, cy, r):
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" class="o"/>'
    for gy in range(-4, 5):
        for gx in range(-4, 5):
            x, y = cx + gx * 40, cy + gy * 40
            if math.hypot(gx * 40, gy * 40) < r - 30: b += rect(x - 17, y - 17, 34, 34, '#bfe3a8', 8).replace('class="o"', 'class="o" style="stroke-width:2.5"') + circ(x, y, 7, '#4f7d3a').replace('class="o"', 'style="stroke:none"')
    return b
put(U3, 'term.8', title('A seedling is made of cells') + bean_plant(170, 520, 1.7) + cells_grid(560, 300, 200) + dashed([(200, 330), (360, 260)], GREY, 3) + T(560, 540, 'millions of cells, too small to see', 's') + T(170, 560, 'bean seedling', 's').replace('', ''))
put(U3, 'term.9', title('A yolk starts as one cell') + el(400, 310, 170, 220, '#fffdf5') + circ(400, 330, 90, '#f6b93b') + lab(400, 330, 'yolk: one egg cell', 640, 170).replace('', '') + lab(280, 190, 'egg white', 130, 130) + T(400, 580, "a hen's egg", 's'))
def sperm(x, y, s=1, rot=0):
    return g(el(0, 0, 22, 14, '#fff') + tube('M-20,0 C-60,-20 -90,20 -130,0 C-150,-10 -170,-6 -180,6', 5, '#e9e4cf'), x, y, s, rot)
put(U3, 'term.10', title('A sperm cell is far smaller than an egg cell') + circ(280, 310, 170, '#fff2c4') + circ(280, 310, 50, '#f6b93b') + T(280, 530, 'egg cell', 's') + sperm(640, 300, 1.1) + T(600, 380, 'sperm cell', 's'))
def hair_strand(x, y): return tube(f'M{x},{y} C{x+30},{y-70} {x-30},{y-140} {x+10},{y-210}', 6, '#2b2b33')
put(U3, 'term.13', title('One gene: the instruction for keratin') + dna_row(60, 150, 'ATGCCGATTAGCGTA', 36) + f'<path d="M222,200 L222,215 L402,215 L402,200" fill="none" stroke="{INK}" stroke-width="4"/>' + T(312, 250, 'one gene', 's') + carrow(312, 268, 312, 340, INK, 6)
    + T(312, 380, 'keratin', 't') + T(312, 412, 'the material of hair and nails', 's') + hair_strand(130, 540) + rect(540, 470, 90, 70, '#f3c9a8', 30) + rect(560, 480, 50, 50, '#fbe2d0', 16) + T(585, 575, 'nail', 's').replace('', '') + T(130, 575, 'hair', 's'))
put(U3, 'term.14', title('3 billion DNA letters in one cell') + circ(400, 335, 205, '#e9f4d8') + circ(400, 310, 120, '#bfe3f5') + dna_row(325, 200, 'ATGCCGAT', 18).replace('', '') + dna_row(300, 250, 'GGCATTAGC', 22).replace('', '') + dna_row(330, 305, 'CTAGGCTA', 22) + dna_row(310, 360, 'TTACGGAT', 22) + T(400, 570, 'in the nucleus of a human cell', 's') + T(400, 88, 'about 3,000,000,000 letters: A, T, C, G', 's'))
def chrom(x, y, col, mark=None, h=130):
    b = rect(x - 16, y, 32, h, col, 14)
    if mark: b += mark
    return b
def pea(x, y, wrinkled=False, r=34):
    if not wrinkled: return circ(x, y, r, '#8ed16f') + circ(x - r * .3, y - r * .3, r * .22, '#d8f2c4').replace('class="o"', 'style="stroke:none"')
    pts = ' '.join(f'{x+math.cos(a/10*2*math.pi)*(r+(4 if a%2 else -5))},{y+math.sin(a/10*2*math.pi)*(r+(4 if a%2 else -5))}' for a in range(10))
    return poly([tuple(map(float, p.split(','))) for p in pts.split()], '#6fae52') + f'<path d="M{x-14},{y-6} q10,10 20,-2 M{x-8},{y+12} q10,8 20,0" stroke="{INK}" stroke-width="2" fill="none"/>'
def gene_bar(x, y, col, tag): return rect(x - 18, y, 36, 150, col, 16) + T(x, y + 90, tag, 't')
put(U3, 'term.15', title('One gene, three versions') + rect(120, 140, 560, 60, '#e9e4cf', 30) + T(400, 125, 'the gene for blood group, on a chromosome', 's')
    + ''.join(rect(180 + k * 190, 260, 130, 140, c, 18) + T(245 + k * 190, 350, v, 't').replace('class="t"', 'class="t" style="font-size:60px"') + thin(245 + k * 190, 200, 245 + k * 190, 260, INK, 4) for k, (v, c) in enumerate((('A', '#e8593b'), ('B', '#4aa3df'), ('O', '#f6c744'))))
    + T(400, 470, 'a person carries two of these versions', 's').replace('', '') + T(400, 520, 'version A, version B or version O', 's'))
put(U3, 'term.16', title('Round hides wrinkled') + rect(90, 150, 36, 140, '#8ed16f', 16) + T(108, 330, 'round', 's') + rect(170, 150, 36, 140, '#d9a35f', 16) + T(188, 330, 'wrinkled', 's') + T(148, 120, 'two copies of the gene', 's')
    + carrow(250, 220, 420, 220, INK, 8) + pea(560, 220, False, 70) + T(560, 340, 'the pea is round', 't') + T(560, 380, 'even with a wrinkled copy', 's'))
put(U3, 'term.17', title('Wrinkled needs two wrinkled copies') + rect(90, 150, 36, 140, '#d9a35f', 16) + rect(170, 150, 36, 140, '#d9a35f', 16) + T(148, 120, 'two copies of the gene', 's') + T(148, 330, 'wrinkled + wrinkled', 's')
    + carrow(250, 220, 420, 220, INK, 8) + pea(560, 220, True, 70) + T(560, 340, 'the pea is wrinkled', 't'))
put(U3, 'term.18', title('Lactase cuts milk sugar') + el(200, 300, 90, 70, '#7aa0d6') + path('M270,300 L330,270 L330,330Z', CREAM).replace('class="o"', 'class="o" style="stroke:none"') + T(180, 305, 'lactase', 't')
    + circ(380, 300, 28, '#fffdf5') + circ(436, 300, 28, '#fffdf5') + T(408, 350, 'milk sugar', 's') + carrow(500, 300, 580, 300, INK, 6) + circ(630, 260, 26, '#fffdf5') + circ(700, 340, 26, '#fffdf5') + T(665, 410, 'two small sugars', 's') + T(400, 520, 'lactase is a protein: it cuts the sugar in milk', 's'))
def molecule(x, y, s=1, kind='water'):
    if kind == 'water': return sc(thin(0, 0, -40, 34, INK, 6) + thin(0, 0, 40, 34, INK, 6) + circ(0, 0, 32, '#e8593b') + circ(-44, 38, 20, '#fff') + circ(44, 38, 20, '#fff'), x, y, s)
    if kind == 'dna':
        b = ''
        for k in range(8): b += thin(-26 * math.sin(k * .8), -80 + k * 22, 26 * math.sin(k * .8), -80 + k * 22, '#8f8f98', 4)
        b += f'<path d="M' + ' L'.join(f'{-26*math.sin(k*.4):.1f},{-90+k*5:.1f}' for k in range(0, 36)) + f'" fill="none" stroke="#e8593b" stroke-width="7"/>' + f'<path d="M' + ' L'.join(f'{26*math.sin(k*.4):.1f},{-90+k*5:.1f}' for k in range(0, 36)) + f'" fill="none" stroke="#4aa3df" stroke-width="7"/>'
        return sc(b, x, y, s)
    return sc(path('M-60,0 C-70,-50 -20,-80 20,-50 C60,-80 90,-30 60,0 C80,40 20,70 0,40 C-30,70 -80,50 -60,0Z', '#7ab648'), x, y, s)
put(U3, 'term.19', title('Everything alive is made of molecules') + molecule(150, 290, 1.7, 'water') + T(150, 440, 'water', 's') + molecule(400, 300, 1.6, 'dna') + T(400, 440, 'DNA', 's') + molecule(650, 300, 1.7, 'prot') + T(650, 440, 'protein', 's') + T(400, 540, 'water, DNA and proteins are all molecules', 's'))
def milk_glass(x, y): return glass(x, y, 130, 190, '#fffdf5')
put(U3, 'term.21', title('Many adults still make lactase') + milk_glass(200, 310) + T(200, 450, 'a glass of milk', 's') + el(520, 300, 110, 80, '#7aa0d6') + T(520, 308, 'lactase', 't') + tick(700, 300, 1.6) + T(520, 420, 'still made in the gut', 's').replace('', '') + T(400, 530, 'they drink milk with no stomach ache', 's'))
def money_plant(x, y, big, dim=False):
    pot = path('M-60,0 L60,0 L48,90 L-48,90Z', '#c9573a')
    lc = '#2e7d32' if dim else '#5fae4a'
    b = pot + tube('M0,0 C-20,-60 20,-100 0,-160', 7, '#4f9d3a') + tube('M0,0 C40,-40 60,-60 70,-110', 7, '#4f9d3a')
    sz = 1 if big else .45
    for lx, ly in ((-10, -60), (24, -50), (-24, -110), (44, -100), (6, -150), (72, -118)):
        b += el(lx, ly, 30 * sz, 24 * sz, lc, 20 if lx > 0 else -20)
    return sc(b, x, y, 1)
put(U3, 'term.23', title('Same plant, different light') + rect(80, 90, 220, 150, '#cfe9f7', 10) + thin(190, 90, 190, 240, INK, 4) + thin(80, 165, 300, 165, INK, 4) + '<polygon points="90,250 290,250 250,520 130,520" fill="#ffe066" opacity=".35"/>' + money_plant(190, 410, True) + T(190, 565, 'bright window: big leaves', 's')
    + rect(480, 270, 240, 250, '#8a8a95', 4) + money_plant(600, 410, False, True) + T(600, 565, 'dim corner: small leaves', 's'))
def rbc(x, y, r=40): return circ(x, y, r, '#e8593b') + circ(x, y, r * .45, '#c9372c').replace('class="o"', 'style="stroke:none"')
def hb(x, y, s=1): return sc(''.join(circ(dx, dy, 22, '#c9372c') for dx, dy in ((-18, -18), (18, -18), (-18, 18), (18, 18))) + circ(0, 0, 10, '#8f8f98'), x, y, s)
put(U3, 'term.25', title('Haemoglobin makes blood red') + ''.join(rbc(x, y) for x, y in ((120, 190), (220, 300), (110, 400), (230, 150), (120, 520))) + circ(560, 320, 200, '#fff') + hb(500, 260, 1.4) + hb(640, 350, 1.4) + hb(520, 400, 1.2)
    + dashed([(260, 300), (360, 300)], GREY, 3) + lab(500, 262, 'haemoglobin', 640, 150).replace('', '') + lab(520, 400, 'a speck of iron holds oxygen', 560, 570).replace('', ''))
def rod(x, y, rot=0, col='#9fd6a0'): return g(rect(-22, -9, 44, 18, col, 9), x, y, 1, rot)
put(U3, 'term.32', title('Bacteria turn milk into curd') + milk_glass(150, 320) + T(150, 450, 'milk', 's') + ''.join(rod(300 + k * 28, 260 + (k * 37) % 120, (k * 50) % 90) for k in range(6)).replace('', '') + carrow(240, 320, 430, 320, INK, 6)
    + path('M510,300 L710,300 Q700,430 610,440 Q520,430 510,300Z', '#fff9e3') + path('M510,300 Q610,280 710,300', '#fffdf2') + T(610, 500, 'curd', 's') + ''.join(rod(560 + (k * 41) % 100, 340 + (k * 29) % 70, (k * 70) % 120) for k in range(5)) + T(400, 230, 'tiny bacteria do the work', 's').replace('', ''))
def squiggle(x, y, L, col='#7b5ea7', n=8):
    d = f'M{x},{y} ' + ' '.join(f'q{L/n/4},-22 {L/n/2},0 q{L/n/4},22 {L/n/2},0' for _ in range(n))
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
put(U3, 'term.35', title('Some genes make RNA, not protein') + dna_row(120, 140, 'ATGCGTACGGTA', 38, hl=range(3, 9)) + f'<path d="M234,192 L234,205 L462,205 L462,192" fill="none" stroke="{INK}" stroke-width="4"/>' + T(348, 240, 'a gene', 's')
    + carrow(348, 258, 348, 340, INK, 6) + squiggle(220, 400, 260) + T(350, 460, 'RNA', 't') + T(350, 500, 'does its job as RNA', 's') + rect(600, 360, 130, 70, '#e9e4cf', 12) + T(665, 405, 'protein', 's') + thin(595, 355, 735, 435, RED, 8) + thin(735, 355, 595, 435, RED, 8) + T(665, 470, 'never made', 's'))
def scissors(x, y, s=1, rot=0):
    b = seg(-5, 0, 60, -26, 8, STEEL) + seg(-5, 0, 60, 26, 8, STEEL) + circ(-40, -24, 22, '#e8593b').replace('class="o"', 'class="o" style="fill:none"') + circ(-40, 24, 22, '#e8593b').replace('class="o"', 'class="o" style="fill:none"') + seg(-20, -14, -5, 0, 8, '#e8593b') + seg(-20, 14, -5, 0, 8, '#e8593b')
    return sc(b, x, y, s, rot)
put(U3, 'term.37', title('CRISPR: a tool for editing genes') + dna_row(70, 260, 'ATGCCG', 40) + dna_row(450, 260, 'TAGGCT', 40) + scissors(405, 280, 1.4, 90).replace('', '') + T(400, 410, 'cut here', 's') + T(400, 120, 'scientists use it to change a gene', 's') + T(400, 480, 'cut the DNA at one chosen place, then change the letters', 's'))
def chromo(x, y, col): return f'<path d="M{x},{y-22} L{x},{y+22}" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M{x},{y-22} L{x},{y+22}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
put(U3, 'term.39', title('A human cell holds 46 chromosomes') + circ(400, 320, 240, '#e9f4d8') + circ(400, 320, 175, '#bfe3f5')
    + ''.join(chromo(262 + (k % 12) * 25.5, 180 + (k // 12) * 70 + (35 if (k % 2) else 0) * 0 + (k % 2) * 0, ['#e8593b', '#4aa3df'][k % 2]) for k in range(46) if True).replace('', '') + T(400, 590, '23 pairs: 23 from one parent, 23 from the other', 's'))
def bean_stack(cx, base, n): return ''.join(rajma(cx, base - 18 - k * 30, 64, 0) for k in range(n))
put(U3, 'expl.2', title('Bean lengths make a hill') + thin(40, 540, 760, 540, INK, 5) + ''.join(bean_stack(95 + k * 100, 540, n) + T(95 + k * 100, 575, f'{12 + k}', 's') for k, n in enumerate((1, 3, 6, 9, 6, 3, 2))) + T(400, 100, 'each bean is one mark; most beans are about 15', 's') + T(740, 575, 'mm', 's', 'start').replace('', ''))
put(U3, 'expl.3', title('Smooth range, or separate boxes') + ''.join(rajma(70 + k * 52, 260, 30 + k * 5, 0) for k in range(7)) + T(230, 340, 'bean length:', 's') + T(230, 372, 'every size in between', 's')
    + ''.join(rect(440 + (k % 2) * 160, 160 + (k // 2) * 170, 140, 140, '#fff', 12) + f'<path d="M{510+(k%2)*160},{190+(k//2)*170} q22,32 0,50 q-22,-18 0,-50Z" fill="#e8593b" stroke="{INK}" stroke-width="3"/>' + T(510 + (k % 2) * 160, 285 + (k // 2) * 170, g_, 't') for k, g_ in enumerate(('A', 'B', 'AB', 'O')))
    + T(600, 520, 'blood group: four separate boxes', 's') + T(600, 552, 'nothing in between', 's'))
put(U3, 'expl.4', title('Every living being begins as one cell') + circ(190, 250, 100, '#fff2c4') + circ(190, 250, 28, '#f6b93b') + T(190, 390, 'egg cell', 's') + sperm(312, 250, .6, 180) + circ(580, 250, 40, '#fff2c4') + carrow(440, 250, 520, 250, INK, 8) + T(580, 330, 'one new cell', 's') + bean_plant(745, 360, .85) + T(735, 410, 'bean seedling', 's') + carrow(622, 250, 680, 250, INK, 6) + T(400, 530, 'it divides again and again to make a whole body', 's'))
put(U3, 'expl.5', title("Mendel's pea plants") + T(130, 120, 'parents', 's') + pea(130, 190) + pea(230, 190, True) + T(180, 250, 'one round, one wrinkled', 's').replace('', '') + carrow(180, 270, 180, 320, INK, 5).replace('', '')
    + T(130, 340, 'children', 's') + ''.join(pea(90 + k * 76, 410) for k in range(4)) + T(200, 480, 'all round', 's')
    + T(570, 120, 'grandchildren', 's') + ''.join(pea(450 + k * 80, 220, k == 3) for k in range(4)) + T(570, 300, '5,474 round', 't') + T(570, 340, '1,850 wrinkled', 't') + T(570, 390, 'about 3 round to 1 wrinkled', 's'))
def bead_chain(pts, cols=('#e8593b', '#4aa3df', '#7ab648', '#f6c744')):
    return ''.join(circ(x, y, 15, cols[k % 4]) for k, (x, y) in enumerate(pts))
put(U3, 'expl.8', title('From DNA letters to a protein') + dna_row(30, 150, 'ATGCGTACGGTA', 36) + carrow(250, 215, 250, 280, INK, 6) + rect(110, 290, 280, 130, '#aab4c6', 20) + T(250, 345, 'a cell machine', 's') + T(250, 375, 'reads the letters', 's')
    + carrow(400, 355, 470, 355, INK, 6) + bead_chain([(500 + k * 24, 355 + 20 * math.sin(k * 1.1)) for k in range(9)]) + carrow(560, 410, 600, 470, INK, 6).replace('', '')
    + path('M600,480 C560,430 640,420 680,450 C740,440 760,500 710,530 C700,580 620,570 610,530 C570,520 570,500 600,480Z', '#7ab648') + T(675, 500, 'protein', 's') + T(400, 590, 'the chain folds into its shape', 's').replace('', ''))
put(U3, 'expl.12', title('One letter different') + dna_row(70, 190, 'ATGCCGATTAGCGTACC', 38) + dna_row(70, 330, 'ATGCCGATCAGCGTACC', 38, hl=(8,)) + circ(70 + 8 * 38 + 17, 330 + 17, 30, 'none').replace('fill="none"', 'fill="none" style="stroke:#e8593b;stroke-width:6"')
    + T(400, 150, 'one person', 's') + T(400, 300, 'another person', 's') + lab(70 + 8 * 38 + 17, 380, 'one changed letter', 560, 470) + T(400, 560, 'the rest of the letters match', 's'))
def mito(x, y, rot=0): return g(el(0, 0, 18, 9, '#e8993b') + '<path d="M-10,0 q4,-6 8,0 q4,6 8,0" fill="none" stroke="#1f2440" stroke-width="2"/>', x, y, 1, rot)
put(U3, 'expl.15', title('An egg cell and a sperm cell') + circ(330, 320, 230, '#fff2c4') + ''.join(mito(150 + (k * 71) % 240, 160 + (k * 53) % 330, (k * 40) % 180) for k in range(14)).replace('', '')
    + circ(330, 320, 70, '#bfe3f5') + tube('M300,300 C320,330 340,310 360,340', 8, '#e8593b') + tube('M300,350 C320,320 340,350 360,300', 8, '#4aa3df') + sperm(578, 320, .7, 180) + lab(150, 225, 'mitochondria', 120, 120).replace('', '') + lab(360, 340, 'DNA from the sperm', 600, 480) + lab(305, 305, 'DNA from the egg', 150, 540))
put(U3, 'expl.16', title('Bacteria share DNA; old viruses are in our DNA') + rect(70, 120, 180, 70, '#9fd6a0', 35) + rect(550, 120, 180, 70, '#9fd6a0', 35) + rect(250, 145, 300, 20, '#d9f0d6', 8) + circ(400, 155, 20, 'none').replace('fill="none"', 'fill="none" style="stroke:#e8593b;stroke-width:8"') + T(400, 105, 'DNA ring passes across', 's') + T(160, 225, 'bacterium', 's') + T(640, 225, 'bacterium', 's')
    + T(400, 330, 'human DNA', 's') + rect(60, 350, 680, 60, '#e9e4cf', 12) + ''.join(rect(x, 350, w, 60, '#c58bd9', 6) for x, w in ((140, 70), (300, 40), (470, 90), (620, 50))) + T(400, 460, 'purple stretches: left-over pieces of old viruses', 's'))
put(U3, 'expl.18', title('Genes overlap and do many jobs') + rect(60, 200, 680, 36, '#e9e4cf', 10) + rect(90, 250, 300, 34, '#7ab648', 8) + rect(280, 300, 280, 34, '#7b5ea7', 8) + rect(470, 350, 240, 34, '#f6c744', 8) + rect(180, 400, 380, 34, '#7ab648', 8)
    + T(400, 185, 'a long strip of DNA', 's') + T(560, 272, 'protein', 's', 'start').replace('x="560"', 'x="400"') + T(570, 322, 'RNA', 's', 'start') + T(300, 372, 'switch', 's', 'start').replace('', '') + T(220, 422, 'protein', 's', 'start').replace('', '') + T(400, 520, 'stretches overlap, and scientists still argue', 's') + T(400, 552, 'about how many genes there are', 's'))
# ---------- flight ----------
U4 = 'sci.forces.flight.L4'
SKYBG = '#dff1fb'
def drop_shape(x, y, s=1, col='#4aa3df'): return sc(path('M0,-60 C20,-25 36,0 36,22 C36,48 18,62 0,62 C-18,62 -36,48 -36,22 C-36,0 -20,-25 0,-60Z', col), x, y, s)
put(U4, 'term.1', title('Flat sheet and paper ball') + dashed([(60, 130), (740, 130)], GREY, 2) + T(120, 115, 'both let go here', 's', 'start')
    + g(rect(-60, -5, 120, 10, '#fff', 3), 230, 290, 1, -12) + dashed([(230, 140), (230, 275)], GREY, 3) + carrow(330, 180, 330, 300, BLUE, 6).replace('', '') + T(230, 360, 'flat sheet:', 's') + T(230, 390, 'falls slowly', 's')
    + circ(580, 480, 40, '#fff') + path('M550,470 q12,-10 20,0 M575,495 q12,-10 24,0 M565,450 q14,8 24,-4', 'none', 2) + dashed([(580, 140), (580, 435)], GREY, 3) + carrow(680, 180, 680, 470, BLUE, 6) + T(580, 560, 'paper ball: falls fast', 's').replace('', ''))
def body_h(x, x0=210, x1=590, k=230):
    if x <= x0 or x >= x1: return 0
    t = (x - x0) / (x1 - x0); return k * math.sqrt(t) * (1 - t) ** 1.5
def stream_lines(cy, ds, x0=30, x1=770, **kw):
    b = ''
    for d in ds:
        sg = 1 if d > 0 else -1
        pts = []
        for x in range(x0, x1 + 1, 8):
            hs = sum(body_h(x + o, **kw) for o in range(-60, 61, 10)) / 13
            pts.append((x, cy + sg * (abs(d) + hs * max(.15, 1 - abs(d) / 260))))
        b += f'<polyline points="{" ".join(f"{x},{y:.1f}" for x, y in pts)}" fill="none" stroke="#4aa3df" stroke-width="5" stroke-linecap="round"/>'
    return b
def teardrop_poly(cy, x0=210, x1=590, k=230):
    top = [(x, cy - body_h(x, x0, x1, k)) for x in range(x0, x1 + 1, 6)]; bot = [(x, cy + body_h(x, x0, x1, k)) for x in range(x1, x0 - 1, -6)]
    return poly(top + bot, '#f08a4a')
put(U4, 'term.2', title('A streamlined shape') + stream_lines(310, (-150, -105, -62, -34, 34, 62, 105, 150)) + teardrop_poly(310) + T(400, 530, 'air flows smoothly round it and closes neatly behind', 's'))
put(U4, 'term.3', title('A boat makes a V of waves') + rect(0, 80, 800, 520, '#9ad0e8', 0) + poly([(400, 130), (428, 190), (428, 250), (372, 250), (372, 190)], '#f6c744')
    + ''.join(f'<path d="M{400-d},{250+d*1.4} q-{10},-{14} -{26},-{20}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M{400+d},{250+d*1.4} q{10},-{14} {26},-{20}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for d in (30, 80, 130, 180, 230))
    + thin(372, 255, 160, 560, '#fff', 5) + thin(428, 255, 640, 560, '#fff', 5) + carrow(520, 240, 520, 130, INK, 6) + T(540, 280, 'boat moves this way', 's', 'middle'))
put(U4, 'term.4', title('Weight down, drag up: equal') + drop_shape(400, 300, 1.6) + carrow(400, 410, 400, 540, RED, 10) + T(520, 500, 'weight', 's') + carrow(400, 190, 400, 60, BLUE, 10).replace('', '') + T(520, 130, 'drag', 's').replace('', '') + T(400, 585, 'same length: the drop falls at a steady speed', 's'))
def dotbox(x, y, n, label, seedv=1):
    b = rect(x, y, 300, 320, '#fff', 14)
    for k in range(n): b += circ(x + 26 + (k * 97 * seedv) % 250, y + 30 + (k * 61 * seedv) % 260, 6, '#4aa3df')
    return b + T(x + 150, y + 370, label, 's')
put(U4, 'term.16', title('Thick air and thin air') + dotbox(60, 120, 60, 'sea level: many dots of air') + dotbox(440, 120, 12, 'mountain top: few dots of air', 3))
def anemometer(x, y, s=1):
    b = rect(-8, 0, 16, 190, '#8f8f98', 3)
    for a in (-90, 30, 150):
        r = math.radians(a); ex, ey = math.cos(r) * 110, math.sin(r) * 110
        b += seg(0, 0, ex, ey, 7, STEEL) + g(path('M0,-30 A30,30 0 0 1 0,30Z', '#e8593b'), ex, ey, 1, a + 90)
    b += circ(0, 0, 16, STEEL) + f'<path d="M-150,-60 A160,160 0 0 0 -60,-148" fill="none" stroke="{INK}" stroke-width="5" marker-end="url(#a)"/>'
    return sc(b, x, y, s)
put(U4, 'term.17', title('Cups catch the wind and spin') + anemometer(400, 330, 1.1) + T(400, 580, 'a weather-station pole with three spinning cups', 's').replace('', ''))
put(U4, 'expl.1', title('Faster means much more drag') + thin(120, 510, 700, 510, INK, 5) + thin(120, 510, 120, 110, INK, 5) + ''.join(rect(180 + k * 170, 510 - 36 * h, 110, 36 * h, c, 6) + T(235 + k * 170, 545, f'{sp}', 's') + T(235 + k * 170, 500 - 36 * h, f'{h}', 't') for k, (sp, h, c) in enumerate(((10, 1, '#7ab648'), (20, 4, '#f6c744'), (30, 9, '#e8593b'))))
    + T(410, 585, 'speed (kilometres an hour)', 's') + T(66, 300, 'drag', 's') + T(190, 160, 'double the speed:', 's', 'start') + T(190, 190, '4 times the drag', 's', 'start'))
put(U4, 'expl.2', title('A falling raindrop speeds up, then steadies') + ''.join(drop_shape(150 + k * 250, 290, .75) + carrow(150 + k * 250, 340, 150 + k * 250, 340 + 70, RED, 8) + carrow(150 + k * 250, 255, 150 + k * 250, 255 - L, BLUE, 8) + T(150 + k * 250, 510, cap, 's') for k, (L, cap) in enumerate(((25, 'just let go'), (50, 'speeding up'), (70, 'steady speed'))))
    + T(400, 120, 'red: weight (same every time)', 's') + T(400, 150, 'blue: drag (grows as it speeds up)', 's'))
def swirls(x, y, n=4):
    return ''.join(f'<circle cx="{x+k*46}" cy="{y+(-1)**k*34}" r="{20+k*3}" fill="none" stroke="#4aa3df" stroke-width="5" stroke-dasharray="40 14"/>' for k in range(n))
put(U4, 'expl.3', title('Flat plate and teardrop in air') + ''.join(thin(30, 150 + k * 60, 140, 150 + k * 60, '#4aa3df', 5) for k in range(5)).replace('', '') + rect(150, 150, 24, 240, '#8f8f98', 4) + swirls(185, 270) + T(300, 440, 'big swirling wake', 's')
    + ''.join(thin(430, 180 + k * 55, 520, 180 + k * 55, '#4aa3df', 5) for k in range(5)) + sc(teardrop_poly(0, 0, 220, 190), 520, 270, 1) + ''.join(thin(745, 262 + k * 12, 790, 262 + k * 12, '#4aa3df', 4) for k in range(3)).replace('', '') + T(640, 440, 'thin wake', 's'))
AL, AL2 = '#e8e8ee', '#aab4c6'
def plane_side(x, y, s=1, rot=0):
    b = poly([(-92, -12), (-128, -80), (-98, -80), (-58, -12)], RED) + el(-110, -6, 40, 6, AL2) + el(0, 0, 130, 25, AL) + el(0, 16, 60, 7, AL2) + el(78, -9, 26, 10, '#bfe3f5')
    return sc(b, x, y, s, rot)
def plane_front(x, y, s=1, left=0, right=0):
    b = rect(-8, -92, 16, 70, RED, 4) + rect(-62, -10, 124, 10, AL2, 4)
    b += g(rect(-190, -6, 130, 14, AL2, 6), 0, 0, 1, 0) if False else ''
    if left or right:
        b += poly([(-24, 4), (-120, 4), (-120, 4 - left * 2), (-24, 4)], AL2) if False else ''
    b += rect(-120, 2, 110, 14, AL2, 6) + rect(10, 2, 110, 14, AL2, 6) + circ(0, 8, 28, AL) + circ(0, -4, 11, '#bfe3f5')
    return sc(b, x, y, s)
def plane_top(x, y, s=1, rot=0):
    wing = 'M-14,-20 L-170,44 L-170,70 L-14,52Z'
    b = f'<g>{path(wing, AL2)}</g><g transform="scale(-1 1)">{path(wing, AL2)}</g>'
    tail = 'M-12,92 L-66,122 L-66,136 L-12,126Z'
    b += path(tail, AL2) + f'<g transform="scale(-1 1)">{path(tail, AL2)}</g>' + el(0, 0, 24, 140, AL) + el(0, -62, 9, 18, '#bfe3f5')
    return sc(b, x, y, s, rot)
def arc_arrow(cx, cy, r, a0, a1, col=INK, w=6):
    pt = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = pt(a0), pt(a1)
    sweep = 1 if a1 > a0 else 0
    d = 1 if a1 > a0 else -1
    tx, ty = -math.sin(math.radians(a1)) * d, math.cos(math.radians(a1)) * d
    hx, hy = x1 - tx * 22, y1 - ty * 22
    head = poly([(x1 + tx * 6, y1 + ty * 6), (hx - ty * 15, hy + tx * 15), (hx + ty * 15, hy - tx * 15)], col)
    return f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {sweep} {hx:.1f},{hy:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + head
put(U4, 'term.8', title('Pitch: the nose tips up or down') + plane_side(400, 340, 1.5) + arc_arrow(400, 340, 240, -8, -36, RED, 5) + arc_arrow(400, 340, 240, 218, 188, RED, 5) + T(400, 530, 'seen from the side', 's'))
put(U4, 'term.9', title('Roll: the wings tilt') + plane_front(400, 330, 1.6) + carrow(160, 345, 160, 240, RED, 8) + carrow(640, 345, 640, 450, RED, 8) + T(400, 540, 'seen from the front: one wing goes up, the other down', 's'))
put(U4, 'term.10', title('Yaw: the nose swings sideways') + plane_top(400, 350, 1.2) + arc_arrow(400, 350, 215, -90, -50, RED, 5) + T(400, 590, 'seen from above', 's'))
def tail_side(x, y, s=1, elev=0):
    b = poly([(-20, -20), (-150, -80), (-190, -80), (-110, -4)], RED) + el(-30, 0, 100, 34, AL) + rect(-200, 5, 0, 0, AL, 0)
    # tailplane: fixed part and elevator
    b += poly([(-80, 0), (-140, 4), (-140, 14), (-80, 14)], AL2) + g(poly([(0, 0), (-70, 0), (-70, 10), (0, 10)], '#f6c744'), -140, 4, 1, elev)
    return sc(b, x, y, s)
put(U4, 'term.11', title('The elevator moves the tail') + tail_side(420, 300, 1.6, 22) + carrow(166, 330, 166, 430, RED, 9) + T(166, 470, 'tail pushed down', 's') + T(400, 540, 'flap up: air pushes the tail down, so the nose tips up', 's').replace('', ''))
def plane_rear(x, y, s=1, lu=-1, rd=1):
    b = rect(-8, -92, 16, 70, RED, 4) + rect(-60, -8, 120, 10, AL2, 4)
    b += rect(-130, 2, 106, 14, AL2, 6) + rect(24, 2, 106, 14, AL2, 6)
    b += poly([(-210, 2), (-130, 2), (-130, 16), (-214, -26)], '#f6c744') + poly([(130, 2), (210, 2), (214, 40), (130, 16)], '#f6c744')
    b += circ(0, 8, 28, AL)
    return sc(b, x, y, s)
put(U4, 'term.12', title('Ailerons make the plane roll') + plane_rear(400, 320, 1.6) + T(400, 520, 'one aileron up, the other down', 's') + T(400, 560, 'seen from behind', 's'))
def fin_top(x, y, s=1, rud=-26):
    b = f'<path d="M0,-130 C40,-120 40,-40 20,40 L0,40 L-20,40 C-40,-40 -40,-120 0,-130Z" fill="{RED}" class="o"/>' if False else ''
    b = path('M0,-130 C32,-110 34,-40 18,30 L-18,30 C-34,-40 -32,-110 0,-130Z', RED)
    rudder = g(path('M0,0 C8,30 8,60 4,100 L-4,100 C-8,60 -8,30 0,0Z', '#f6c744'), 0, 30, 1, rud)
    return sc(b + rudder, x, y, s)
put(U4, 'term.13', title('The rudder swings the nose') + fin_top(400, 300, 1.7, -28) + ''.join(carrow(250 + k * 300, 90, 250 + k * 300, 170, BLUE, 5) for k in range(2)) + T(400, 560, 'seen from above: air hits the turned rudder', 's').replace('', '') + T(560, 330, 'rudder turned', 's', 'start') + T(560, 360, 'to one side', 's', 'start'))
def paper_plane(x, y, s=1, rot=0):
    b = poly([(-130, -8), (130, 6), (-130, 40)], '#fff') + poly([(-130, -8), (130, 6), (-60, -30)], '#e9e4cf') + thin(-130, -8, 130, 6, INK, 3) + thin(-130, 40, 0, 20, INK, 3)
    return sc(b, x, y, s, rot)
put(U4, 'term.6', title('Balance point of a paper plane') + rect(365, 360, 70, 230, SKIN, 30) + paper_plane(400, 300, 1.4).replace('', '') + circ(400, 344, 10, RED) + lab(400, 344, 'balance point', 620, 430).replace('', ''))
put(U4, 'term.7', title('A wobble corrects itself') + paper_plane(210, 300, 1.0, -22) + paper_plane(590, 340, 1.0, 0) + arc_arrow(400, 430, 250, -135, -55, RED, 5) + T(210, 450, 'nose too high', 's') + T(590, 450, 'back to level', 's') + T(400, 540, 'the nose dips back by itself', 's'))
put(U4, 'expl.5', title('Nose up? The plane sets itself right') + paper_plane(400, 320, 1.5, -18) + carrow(222, 470, 222, 400, BLUE, 6) + T(222, 505, 'air pushes the tail up', 's') + arc_arrow(400, 330, 250, -35, 10, RED, 6) + T(640, 420, 'nose comes down', 's'))
put(U4, 'expl.6', title('Three ways a plane can turn') + plane_side(170, 290, .6, -14) + arc_arrow(170, 290, 130, -10, -40, RED, 4) + T(170, 400, 'pitch: nose up or down', 's')
    + plane_front(400, 280, .9) + carrow(305, 295, 305, 240, RED, 6) + carrow(495, 295, 495, 350, RED, 6) + T(400, 400, 'roll: wings tilt', 's')
    + plane_top(640, 300, .6, 18) + arc_arrow(640, 300, 120, -90, -60, RED, 4) + T(640, 440, 'yaw: nose swings sideways', 's'))
def bird_top(x, y, s=1, col='#6c7488'):
    b = path('M0,-30 L-120,10 L-110,34 L0,10Z', col) + path('M0,-30 L120,10 L110,34 L0,10Z', col) + el(0, 0, 14, 40, '#4a4f5e') + circ(0, -42, 11, '#4a4f5e') + poly([(-4, -52), (4, -52), (0, -66)], '#f6c744')
    return sc(b, x, y, s)
def up_arrow(x, y, h=50): return carrow(x, y, x, y - h, BLUE, 5)
put(U4, 'expl.7', title('Geese fly in a V') + ''.join(bird_top(400 + sg * k * 95, 150 + k * 90, .62) + up_arrow(400 + sg * k * 95 + sg * 84, 180 + k * 90, 56) for k in range(0, 4) for sg in ((1,) if k == 0 else (-1, 1))).replace('', '')
    + T(400, 560, 'air rises just outside each wing tip, so the birds behind ride on it', 's'))
put(U4, 'term.15', title('Flying in the lift of the bird ahead') + bird_top(400, 200, .9) + bird_top(340, 400, .9) + up_arrow(560, 250, 70) + up_arrow(240, 250, 70) + up_arrow(500, 440, 60).replace('', '') + T(400, 560, "air rises beside the front bird's wing tip", 's'))
def capsule(x, y, s=1, rot=0):
    b = f'<circle cx="0" cy="100" r="110" fill="#ff9a3c" opacity=".45"/><circle cx="0" cy="90" r="75" fill="#ffd36b" opacity=".8"/>' + poly([(-45, -70), (45, -70), (80, 60), (-80, 60)], '#c9ced8') + path('M-84,60 Q0,110 84,60 Q60,80 0,86 Q-60,80 -84,60Z', '#8a5a2b') + rect(-22, -95, 44, 28, STEEL, 6) + circ(0, -10, 16, '#bfe3f5')
    return sc(b, x, y, s, rot)
put(U4, 'expl.9', title('Returning from space') + '<rect width="800" height="600" fill="#1f2440"/>' + ''.join(circ(x, y, 2.5, '#fff6e0').replace('class="o"', 'style="stroke:none"') for x, y in ((60, 120), (140, 300), (700, 150), (740, 340), (90, 480), (650, 520), (300, 90))) + title('Returning from space').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + f'<path d="M400,70 L330,70 L400,240 L470,70Z" fill="#ff9a3c" opacity=".6"/>' + capsule(400, 250, 1.2) + thin(640, 150, 700, 190, '#fff6e0', 5) + thin(610, 170, 640, 150, '#fff6e0', 3)
    + T(400, 520, 'the heat shield glows as the air in front is squeezed hot', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(630, 235, 'a shooting star', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 560, 'it falls through thicker and thicker air', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
import random
def dots_col(x0, x1, y0, y1, n, k=1):
    b = ''
    rnd = random.Random(k)
    for i in range(n):
        b += circ(rnd.uniform(x0 + 14, x1 - 14), rnd.uniform(y0 + 14, y1 - 14), 5, '#4aa3df').replace('class="o"', 'style="stroke:#1f2440;stroke-width:2"')
    return b
put(U4, 'expl.4', title('Air gets thinner with height') + rect(220, 100, 360, 440, '#dff1fb', 4) + dots_col(220, 580, 400, 540, 60, 1) + dots_col(220, 580, 260, 400, 22, 3) + dots_col(220, 580, 100, 260, 7, 5) + rect(0, 540, 800, 60, '#8a6a47', 0)
    + plane_side(400, 175, .3) + T(610, 170, 'jet up here:', 's', 'start') + T(610, 198, 'few dots', 's', 'start') + T(610, 330, 'higher: fewer', 's', 'start') + T(610, 470, 'near the ground:', 's', 'start') + T(610, 498, 'many dots', 's', 'start'))
def cutting_bottle(x, y, big):
    b = glass(x, y + 60, 110, 170, '#cfe9f7') + tube(f'M{x},{y+50} C{x-6},{y-20} {x+6},{y-60} {x},{y-110}', 7, '#4f9d3a')
    sz = 1 if big else .5
    for lx, ly, a in ((-34, -20, -30), (32, -50, 30), (-30, -80, -40), (30, -110, 40)): b += leaf(x + lx * sz, y + ly * sz - (0 if big else -30), 36 * sz, 22 * sz, a, '#5fae4a' if big else '#2e7d32')
    return b
put(U3, 'expl.11', title('Same genes, different light') + rect(60, 90, 240, 150, '#cfe9f7', 10) + circ(130, 150, 36, '#ffe066') + ''.join(thin(130 + math.cos(a) * 50, 150 + math.sin(a) * 50, 130 + math.cos(a) * 68, 150 + math.sin(a) * 68, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)])
    + cutting_bottle(180, 380, True) + T(180, 560, 'sunny window: large bright leaves', 's').replace('', '') + rect(500, 90, 240, 150, '#8a8a95', 10) + cutting_bottle(620, 380, False) + T(620, 560, 'dim corner: small dark leaves', 's')
    + T(400, 330, 'same genes', 't') + thin(300, 360, 500, 360, INK, 5))
def paddy(x, y, sel=False):
    b = tube(f'M{x},{y} C{x},{y-80} {x+10},{y-150} {x+40},{y-190}', 6, '#7ab648')
    for k in range(7): b += el(x + 40 + k * 3, y - 190 + k * 12, 6, 12, '#e6c35a', 20)
    b += leaf(x + 20, y - 60, 40, 7, -20, '#7ab648')
    return b + (circ(x + 38, y - 150, 70, 'none').replace('fill="none"', 'fill="none" style="stroke:#e8593b;stroke-width:6"') if sel else '')
put(U3, 'term.36', title('Farmers saved seed from the best plants') + ground(560, '#a9794a') + ''.join(paddy(80 + k * 100, 540, k == 2) for k in range(5)) + lab(318, 335, 'the best plant', 318, 230)
    + path('M590,520 L720,520 L735,430 Q655,400 575,430Z', '#e8d3a0') + T(655, 490, 'seed', 't') + carrow(520, 330, 590, 410, INK, 6) + T(655, 570, 'saved for next season', 's'))
put(U1, 'expl.2', title('A long bone, cut open') + marrow_bone(280, 430, .78) + fibres_zoom(600, 215, 135) + dashed([(470, 390), (555, 335)], GREY, 3)
    + lab(200, 380, 'hard outer wall', 130, 270) + lab(300, 430, 'soft marrow', 300, 540) + lab(100, 430, 'spongy bone', 90, 540) + T(600, 380, 'fibres and crystals', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
