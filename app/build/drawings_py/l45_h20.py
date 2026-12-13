"""Code-drawn diagrams for Science units: animal bodies L4, festivals L4, caring for the environment L4, air-water resistance L4.
python3 app/build/drawings_py/l45_h20.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
SAND, CAMEL, DGREEN, WATER = '#e6cf93', '#d9a65a', '#3f8f3a', '#7cc4ee'
MK = '<defs><marker id="m" markerWidth="16" markerHeight="16" refX="12" refY="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,1 L15,8 L0,15z" fill="context-stroke"/></marker></defs>'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + MK + body.replace('class="o" stroke="none"', 'class="o" style="stroke:none"'))
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def arr(x1, y1, x2, y2, col=INK, w=4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#m)"/>'
def cloud(x, y, s=1, f='#fff'): return sc(circ(-30, 6, 24, f) + circ(0, -8, 30, f) + circ(32, 6, 24, f) + rect(-30, 6, 62, 24, f, 2).replace('class="o"', 'class="o" stroke="none"'), x, y, s)
def hill(x, y, rx, ry, f=DGREEN): return f'<path class="o" d="M{x-rx},{y} Q{x},{y-ry*2} {x+rx},{y} Z" fill="{f}"/>'
def tree(x, y, s=1, f=DGREEN, trunk='#7a5230'):
    return sc(rect(-9, -60, 18, 66, trunk, 3) + circ(0, -90, 44, f) + circ(-32, -66, 28, f) + circ(32, -66, 28, f), x, y, s)
def grass(x0, x1, y, col='#4f9d3d'):
    return ''.join(f'<path d="M{x},{y} l-5,-16 M{x},{y} l2,-20 M{x},{y} l8,-14" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>' for x in range(x0, x1, 22))

# ---------- animals ----------
def camel(s=1, hump=True, col=CAMEL, legs=True):
    b = ''
    if legs:
        for x in (-70, -50, 50, 72): b += tube(f'M{x},20 L{x},118', 17, col) + el(x, 124, 14, 8, '#b98640')
    b += tube('M100,-14 Q148,-30 150,-100', 28, col) + el(-14, 0, 112, 46, col)
    if hump: b += el(-20, -56, 32, 34, col)
    b += el(172, -108, 34, 19, col, -12) + dot(163, -116, 4) + dot(190, -112, 3) + path('M146,-112 q-8,-26 -2,-30 q10,4 8,28', col)
    b += tube('M-120,-8 Q-142,20 -134,70', 8, '#b98640')
    return sc(b, 0, 0, s)
def octopus(s=1, col='#d9567a', cut=False):
    b = ''
    for k, a in enumerate((-70, -48, -26, -8, 10, 28, 50, 72)):
        x = a * 1.2
        b += tube(f'M{a*.8},40 Q{x*1.3},{110 + (k%2)*18} {x*1.2 + (-1 if k % 2 else 1) * 20},{150 + (k%3)*10}', 16, col)
    b += el(0, -20, 78, 92, col, 0) + el(0, 36, 70, 40, col)
    if not cut: b += circ(-28, 8, 15, '#fff') + circ(28, 8, 15, '#fff') + dot(-26, 10, 7) + dot(30, 10, 7)
    return sc(b, 0, 0, s)
def woodpecker(s=1, rot=0):
    b = poly([(-30, 20), (-70, 130), (-40, 134), (0, 40)], '#2b2f45')
    b += el(0, -10, 38, 76, '#2b2f45', -8) + el(8, -2, 20, 50, '#f4eee0', -8)
    b += circ(24, -86, 30, '#2b2f45') + circ(20, -104, 14, RED).replace('class="o"', 'class="o" stroke-width="3"')
    b += poly([(46, -92), (112, -84), (46, -74)], '#7a7f90') + circ(32, -90, 6, '#fff') + dot(33, -90, 3)
    b += tube('M10,40 L44,60 M-6,48 L26,76', 7, '#5a5f70')
    return sc(b, 0, 0, s, rot)
def eye_ball(cx, cy, r=60, col='#fff'): return circ(cx, cy, r, col)
def hoof_deep(): return ''
def cow(s=1):
    b = ''
    for x in (-60, -36, 44, 66): b += rect(x - 8, 20, 16, 80, '#f4eee0', 4) + rect(x - 8, 88, 16, 14, '#444', 3)
    b += el(0, 0, 100, 46, '#f4eee0') + el(-30, -8, 24, 18, '#5b3b2a') + el(40, 14, 18, 14, '#5b3b2a')
    b += tube('M86,-20 Q120,-32 130,-6', 28, '#f4eee0') + el(146, 16, 26, 36, '#f4eee0', 20) + circ(144, 40, 10, PINK) + dot(138, 6, 4)
    b += path('M130,-30 q-14,-10 -10,-20 q12,0 16,14', '#f4eee0') + tube('M130,-26 Q150,-40 160,-34', 6, '#d9d0b8')
    b += tube('M-98,-10 Q-120,20 -112,70', 7, '#5b3b2a')
    return sc(b, 0, 0, s)
def tiger(s=1):
    b = ''
    for x in (-70, -48, 48, 72): b += rect(x - 10, 14, 20, 66, '#f08a2a', 6) + el(x, 84, 16, 9, '#f08a2a')
    b += tube('M-100,-10 Q-150,-10 -140,-60 Q-134,-80 -118,-70', 12, '#f08a2a') + el(0, 0, 105, 42, '#f08a2a')
    for x in (-60, -30, 0, 30, 60): b += f'<path d="M{x},-38 q-6,30 4,72" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += circ(112, -18, 38, '#f08a2a') + el(112, 2, 22, 14, '#fff3d6') + circ(93, -52, 12, '#f08a2a') + circ(130, -52, 12, '#f08a2a') + dot(104, -26, 5) + dot(128, -24, 5) + dot(120, -6, 5, INK)
    return sc(b, 0, 0, s)
def deer(s=1):
    b = ''
    for x in (-40, -22, 28, 46): b += rect(x - 5, 16, 10, 76, '#a0693a', 3)
    b += el(0, 0, 66, 30, '#c58a4e') + tube('M52,-10 Q70,-40 76,-70', 18, '#c58a4e') + el(88, -76, 22, 14, '#c58a4e', -15) + dot(92, -80, 3)
    for x, y in ((-30, -8), (0, 6), (22, -10), (-10, -14)): b += dot(x, y, 4, '#fff3d6')
    b += tube('M80,-90 L70,-130 M72,-110 L90,-124', 5, '#7a5230')
    return sc(b, 0, 0, s)
def crow(s=1):
    b = tube('M-26,24 L-26,60 M0,24 L0,60', 5, '#444') + el(0, 0, 52, 30, '#222a3a', -8) + circ(52, -26, 20, '#222a3a')
    b += poly([(68, -30), (102, -22), (68, -16)], '#7a7f90') + circ(58, -30, 5, '#fff') + dot(59, -30, 2) + poly([(-46, 0), (-100, 22), (-50, 18)], '#222a3a')
    return sc(b, 0, 0, s)
def nest_grain(x, y):
    return ''.join(el(x + dx, y + dy, 6, 3, '#e8b84a', a) for dx, dy, a in ((0, 0, 20), (14, 6, -10), (-12, 8, 30), (6, 14, 0), (24, -2, 10)))

U1 = 'sci.animals.animal-bodies.L4'
def card(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 14)

# sand with sunk foot, cross-section: pad (wide) vs hoof (narrow)
def sand_block(x0, x1, y0, y1): return rect(x0, y0, x1 - x0, y1 - y0, SAND, 6)


put(U1, 'term.1', title('Every body has a trade') + '<path class="o" d="M390,500 L410,500 L405,250 L395,250Z" fill="#8a8a99"/>' + rect(320, 495, 160, 36, '#6b4a2a', 8) + circ(400, 240, 14, YEL)
    + path('M180,250 L620,250', 'none', 7) + thin(190, 250, 170, 330, INK, 4) + thin(190, 250, 250, 340, INK, 4) + thin(610, 250, 570, 340, INK, 4) + thin(610, 250, 630, 340, INK, 4)
    + path('M150,330 Q210,380 270,330Z', '#c9ced8') + path('M550,330 Q610,380 670,330Z', '#c9ced8')
    + card(160, 270, 100, 56, '#d8f0c8').replace('class="o"', 'class="o" style="stroke-width:3"') + T(210, 306, 'gain', 's') + card(560, 270, 100, 56, '#ffd6c8') + T(610, 306, 'cost', 's')
    + T(210, 440, 'what it helps', 's') + T(610, 440, 'what it costs', 's'))

put(U1, 'term.5', title('Underside of a camel foot') + el(400, 320, 175, 200, CAMEL, 0) + el(400, 360, 130, 140, '#e8c68a') + path('M400,170 L400,450', 'none', 5)
    + el(330, 190, 40, 48, '#b98640', -12) + el(470, 190, 40, 48, '#b98640', 12) + T(330, 120, 'toe', 's') + T(470, 120, 'toe', 's') + T(400, 535, 'one wide, soft pad', 's')
    + arr(620, 340, 560, 340, INK, 3) + T(660, 330, 'pad', 's', 'start'))


put(U1, 'term.10', title('Blue blood, red blood') + drop(240, 290, 4, '#4a8fd0') + drop(560, 290, 4, '#d8332b') + T(240, 460, 'copper', 't') + T(560, 460, 'iron', 't') + T(240, 500, 'octopus', 's') + T(560, 500, 'human', 's'))
put(U1, 'term.11', title('Colour sacs in the skin') + rect(60, 100, 680, 420, '#f0b8c8', 30)
    + ''.join(circ(x, y, 34, '#8c3a56') + circ(x, y, 12, '#e8b84a') for x, y in ((160, 200), (400, 190), (640, 210), (270, 360), (520, 370)))
    + ''.join(circ(x, y, 12, '#8c3a56') for x, y in ((160, 440), (400, 450), (640, 450), (80, 330), (720, 330), (400, 320)))
    + T(160, 275, 'open', 's') + T(520, 450, 'squeezed', 's') + T(400, 570, 'big dots = open sacs, small dots = squeezed', 's'))
put(U1, 'term.12', title('Five camel feet') + ''.join(el(100 + k * 150, 320, 34 + k * 7, 100 + k * 5, CAMEL) + el(100 + k * 150, 350, 22 + k * 5, 70 + k * 4, '#e8c68a') for k in range(5))
    + arr(90, 500, 700, 500, INK, 4) + T(400, 548, 'wider', 's'))

put(U1, 'term.16', title('Cow: grass-eater') + rect(0, 380, 800, 220, '#7ab648', 0) + grass(10, 800, 420) + grass(20, 800, 520) + sc(cow(1.7), 390, 340) + T(400, 130, 'flat teeth for grinding', 's'))
put(U1, 'term.17', title('Tiger: meat-eater') + rect(0, 420, 800, 180, '#b9c070', 0) + grass(10, 800, 460, '#7a8a30') + sc(tiger(1.4), 230, 380) + sc(deer(1.3), 610, 380) + T(230, 130, 'sharp teeth for tearing', 's'))
put(U1, 'term.18', title('Crow: eats both') + rect(0, 380, 800, 220, '#d9c69a', 0) + sc(crow(1.8), 260, 380) + nest_grain(540, 470) + nest_grain(580, 510) + el(650, 500, 18, 8, '#5b3b2a') + ''.join(thin(630 + k * 10, 500, 625 + k * 12, 520, INK, 3) for k in range(3)) + T(540, 440, 'grain', 's') + T(660, 560, 'insect', 's'))
put(U1, 'expl.0', title('Problem, part, price') + ''.join(card(40 + k * 250, 110, 220, 380) for k in range(3))
    + T(150, 160, 'problem', 't') + T(400, 160, 'part', 't') + T(650, 160, 'price', 't')
    + sc(sun(0, 0, 36), 150, 270) + sc(camel(.55), 400, 290) + sc(camel(.55, hump=True), 650, 290)
    + T(150, 380, 'desert heat', 's') + T(400, 400, 'hump of fat', 's') + T(650, 400, 'fat is heavy', 's') + T(150, 430, 'and little food', 's') + T(400, 430, 'stores energy', 's') + T(650, 430, 'to carry', 's'))
def foot(x, w, depth, top=210, ground_y=380, col=CAMEL, arrows=0):
    """sand surface at ground_y; a foot of width w sunk by depth"""
    b = f'<path d="M{x-w/2-26},{ground_y} L{x-w/2},{ground_y+depth} L{x+w/2},{ground_y+depth} L{x+w/2+26},{ground_y}Z" fill="#c8b077" stroke="{INK}" stroke-width="3"/>'
    b += rect(x - w / 2 + 4, top, w - 8, ground_y + depth - top, col, 8)
    b += el(x, ground_y + depth, w / 2 + 6, 9, '#8a6a3a')
    return b
def sandbed(x0, x1, y=380, h=170): return rect(x0, y, x1 - x0, h, SAND, 6)
def sand_pair(narrow_label, wide_label, extra=''):
    return (sandbed(30, 390) + sandbed(410, 770) + foot(210, 30, 90, col='#a0693a') + foot(590, 130, 14) + extra
            + T(210, 585, narrow_label, 's') + T(590, 585, wide_label, 's'))
put(U1, 'term.0', title('Pad stays on top, hoof sinks') + sand_pair('thin hoof: sinks deep', 'camel pad: stays on top') + T(210, 140, 'horse', 't') + T(590, 140, 'camel', 't'))
put(U1, 'term.4', title('Same weight, different foot') + sand_pair('small foot: sinks deep', 'wide foot: sinks little')
    + ''.join(rect(x - 36, 110, 72, 70, '#8a8a99', 8) + T(x, 158, 'same', 's') for x in (210, 590)))
put(U1, 'expl.4', title('Weight spread over a wide pad') + sand_pair('narrow: all pressure here', 'wide: pressure shared')
    + ''.join(arr(x, 470, x, 520, RED, 5) for x in (200, 220)) + ''.join(arr(x, 400, x, 440, RED, 3) for x in range(540, 650, 22)))
put(U1, 'expl.10', title('Wider feet, generation by generation')
    + ''.join(sandbed(30 + k * 185, 30 + k * 185 + 170, 380, 150) + foot(115 + k * 185, 30 + k * 20, 70 - k * 22, top=250, col=CAMEL) + T(115 + k * 185, 570, f'generation {k + 1}', 's') for k in range(4))
    + arr(100, 190, 700, 190, INK, 4) + T(400, 160, 'feet get slightly wider', 's') + T(115, 235, 'narrowest', 's') + T(115, 258, '', 's'))
# eyes in section: light comes from the left
def eye_section(cx, cy, human):
    b = circ(cx, cy, 105, '#fffdf5') + el(cx - 70, cy, 16, 52, '#bfe3f5') + path(f'M{cx-70},{cy-60} Q{cx-100},{cy} {cx-70},{cy+60}', 'none', 8, '#8a6a3a')
    # retina at the back (right side)
    b += f'<path d="M{cx+62},{cy-84} Q{cx+120},{cy} {cx+62},{cy+84}" fill="none" stroke="#e8593b" stroke-width="12" stroke-linecap="round"/>'
    if human:  # fibres in front of retina, gather and leave through the back
        for k in range(-3, 4): b += thin(cx + 56, cy + k * 20, cx + 98, cy + k * 6, '#f6c744', 4)
        b += tube(f'M{cx+98},{cy} L{cx+150},{cy}', 14, '#f6c744')
    else:  # fibres behind the retina
        for k in range(-3, 4): b += thin(cx + 112, cy + k * 20, cx + 122, cy + k * 6, '#f6c744', 4)
        b += tube(f'M{cx+122},{cy} L{cx+160},{cy}', 14, '#f6c744')
    return b + arr(cx - 190, cy, cx - 125, cy, '#d99a00', 5)
put(U1, 'expl.9', title('Where the nerve fibres run') + eye_section(190, 290, True) + eye_section(590, 290, False)
    + T(210, 450, 'human eye', 't') + T(210, 490, 'fibres in front of retina', 's') + T(600, 450, 'octopus eye', 't') + T(600, 490, 'fibres behind retina', 's')
    + T(70, 230, 'light', 's') + T(470, 230, 'light', 's'))
# camel cross-section
put(U1, 'expl.2', title('Fat in the hump, thin skin at the sides') + el(400, 340, 170, 150, '#f0b8a0') + el(400, 340, 160, 140, '#e89a8a') + el(400, 190, 70, 70, '#ffe08a') + T(400, 205, 'fat', 't')
    + ''.join(arr(*p, col=RED, w=5) for p in ((220, 330, 130, 330), (232, 420, 150, 480), (580, 330, 670, 330), (568, 420, 650, 480), (250, 250, 160, 200), (550, 250, 640, 200)))
    + T(90, 300, 'heat leaves', 's') + T(710, 300, 'heat leaves', 's') + T(400, 560, 'thin skin along the sides', 's'))
put(U1, 'expl.3', title('Saving water in the desert') + sc(camel(1.5), 330, 330) + sun(90, 120, 30)
    + T(600, 100, 'damp nose catches', 's', 'start') + T(600, 126, 'water from breath', 's', 'start') + thin(598, 120, 585, 190, INK, 3)
    + T(400, 580, 'body temperature goes up by day', 's')
    + ''.join(el(600 + k * 36, 330, 15, 8, '#d8332b') for k in range(3)) + T(654, 370, 'oval blood cells', 's'))


# ================= festivals L4 =================
U2 = 'sci.community.festivals.L4'
def cal(x, y, w, head, marks=None, rows=5, band='#e8593b', hfont='s'):
    """a wall-calendar page: coloured band with a heading, a grid of days; marks = {day index: (ring colour, label)}"""
    marks = marks or {}
    cw = (w - 20) / 7; ch = 34
    h = 56 + rows * ch + 14
    b = rect(x, y, w, h, '#fff', 10) + f'<path class="o" d="M{x},{y+44} L{x},{y+10} Q{x},{y} {x+10},{y} L{x+w-10},{y} Q{x+w},{y} {x+w},{y+10} L{x+w},{y+44}Z" fill="{band}"/>'
    b += T(x + w / 2, y + 32, head, hfont) + circ(x + 40, y - 4, 7, '#8a8a99') + circ(x + w - 40, y - 4, 7, '#8a8a99')
    for r in range(rows):
        for c in range(7):
            i = r * 7 + c + 1
            px, py = x + 10 + c * cw + cw / 2, y + 56 + r * ch + ch / 2
            if i in marks:
                col, lab = marks[i]
                b += circ(px, py, 15, 'none').replace('class="o"', f'class="o" style="stroke:{col};stroke-width:5"') + (T(px, py + 7, lab, 's') if lab else '')
            else: b += circ(px, py, 4, '#c9ced8').replace('class="o"', 'class="o" style="stroke-width:1"')
    return b
def moon(x, y, r, f, wax=True, lit='#fff3b0', dark='#3a4468'):
    """f = lit fraction 0..1; waxing = lit on the right"""
    rx = r * abs(1 - 2 * f)
    if f <= 0.02: p = ''
    elif f >= 0.98: p = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{lit}"/>'
    else: p = f'<path d="M{x},{y-r} A{r},{r} 0 0 1 {x},{y+r} A{rx},{r} 0 0 {0 if f < .5 else 1} {x},{y-r}Z" fill="{lit}"' + ('' if wax else f' transform="translate({2*x} 0) scale(-1 1)"') + '/>'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dark}"/>' + p + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
def earth(x, y, r=50, tilt=None, night=None, lit_to=None):
    b = circ(x, y, r, '#4aa3df') + el(x - r * .25, y - r * .25, r * .35, r * .25, '#6db35a', 20) + el(x + r * .3, y + r * .3, r * .3, r * .22, '#6db35a', -30)
    if lit_to:  # darken the side away from the light
        dx, dy = lit_to[0] - x, lit_to[1] - y; d = math.hypot(dx, dy); dx, dy = dx / d, dy / d; nx, ny = -dy, dx
        b = circ(x, y, r, '#2a3f78') + f'<path d="M{x-r*nx:.1f},{y-r*ny:.1f} A{r},{r} 0 0 1 {x+r*nx:.1f},{y+r*ny:.1f}Z" fill="#4aa3df"/>' \
            + f'<path d="M{x-r*nx:.1f},{y-r*ny:.1f} A{r},{r} 0 0 1 {x+r*nx:.1f},{y+r*ny:.1f}Z" fill="none"/>' + circ(x, y, r, 'none')
    if tilt is not None:
        a = math.radians(tilt); L = r + 26
        b += f'<line x1="{x-L*math.sin(a):.1f}" y1="{y+L*math.cos(a):.1f}" x2="{x+L*math.sin(a):.1f}" y2="{y-L*math.cos(a):.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    return b
def sky(top='#1f2a5c'): return f'<rect width="800" height="600" fill="{top}"/>'
def star(x, y, r=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6e0"/>'
STARS = ''.join(star((k * 173) % 780 + 10, (k * 97) % 330 + 80, 2 + k % 2) for k in range(34))

put(U2, 'term.1', title('Days marked on a calendar') + cal(200, 100, 400, 'Month', {3: (RED, ''), 12: (BLUE, ''), 19: (GREEN, ''), 27: (ORG, '')}, 5))
put(U2, 'term.5', title('February: a day added') + cal(200, 100, 400, 'February', {29: (RED, '29')}, 5) + T(400, 520, 'one extra day in some years', 's'))
put(U2, 'term.6', title('Sun year: a date by the Sun') + cal(200, 190, 400, 'Date', {16: (ORG, '')}, 5) + sc(sun(0, 0, 30), 495, 130) + T(400, 560, 'follows the Sun', 's'))
put(U2, 'term.7', title('Moon: a date by the Moon') + cal(200, 190, 400, 'Date', {16: (BLUE, '')}, 5) + moon(495, 130, 32, .6) + arr(540, 130, 640, 130, INK, 4).replace('x2="640"', 'x2="610"') + T(640, 138, 'back', 's', 'start') + T(400, 560, 'slides back each year', 's'))
put(U2, 'term.8', title('A thirteenth month') + ''.join(rect(60 + (k % 6) * 114, 120 + (k // 6) * 150, 100, 110, '#fff' if k < 12 else '#ffe08a', 10) + T(110 + (k % 6) * 114, 185 + (k // 6) * 150, str(k + 1), 't') for k in range(13))
    + T(450, 450, 'the extra month: 13', 's', 'start'))
put(U2, 'term.9', title('One month added in the middle') + ''.join(rect(40 + k * 90, 220, 76, 150, '#fff' if k != 4 else '#ffe08a', 10).replace('class="o"', 'class="o"' if k != 4 else 'class="o" style="stroke:#e8593b;stroke-width:7"') for k in range(8))
    + T(40 + 4 * 90 + 38, 310, '+1', 't') + T(400, 440, 'a whole extra month fits in', 's') + arr(40 + 4 * 90 + 38, 150, 40 + 4 * 90 + 38, 205, RED, 5))
put(U2, 'term.10', sky('#2a3262') + STARS.replace('330', '300') + circ(430, 250, 70, '#fff3b0') + circ(405, 230, 12, '#e6d98a').replace('class="o"', 'class="o" style="stroke-width:0"') + circ(450, 275, 9, '#e6d98a').replace('class="o"', 'class="o" style="stroke-width:0"') + f'<path class="o" d="M-10,600 L-10,420 Q250,330 480,420 Q700,360 810,420 L810,600Z" fill="#2f5a3a"/>' + T(400, 570, 'full Moon at dusk', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a5c"'))
put(U2, 'term.11', sky('#141a40') + STARS + ''.join(star((k * 211) % 780 + 10, (k * 131) % 480 + 70, 2 + k % 3) for k in range(30)) + f'<path class="o" d="M-10,600 L-10,500 Q250,460 500,500 Q700,470 810,500 L810,600Z" fill="#1c3a2a"/>' + T(400, 580, 'new Moon: no Moon at all', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#141a40"'))
put(U2, 'term.12', '<rect width="800" height="600" fill="#2a3262"/><rect y="150" width="800" height="250" fill="#f28c4e"/><rect y="250" width="800" height="150" fill="#f6c27a"/>' + '<rect width="800" height="150" fill="#3a3f7a"/>' + sc(moon(0, 0, 44, .3), 540, 300, 1, 150) + f'<path class="o" d="M-10,600 L-10,420 Q200,380 420,430 Q650,380 810,430 L810,600Z" fill="#2f4a3a"/>' + T(700, 320, 'west', 's') + T(400, 570, 'thin crescent, low after sunset', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2f4a3a"'))
put(U2, 'term.13', title('Four shapes of the Moon') + ''.join(moon(130 + k * 180, 300, 70, f) + T(130 + k * 180, 430, lab, 's') for k, (f, lab) in enumerate(((.05, 'new'), (.5, 'half'), (.75, 'bulging'), (1, 'full')))))
put(U2, 'term.3', title('From thin to full to thin') + ''.join(moon(70 + k * 110, 300, 46, f, wax) for k, (f, wax) in enumerate(((.12, True), (.5, True), (.85, True), (1, True), (.85, False), (.5, False), (.12, False)))) + arr(70, 440, 730, 440, INK, 4) + T(400, 490, 'over one month', 's'))
put(U2, 'term.2', title('The Earth turns') + sc(sun(0, 0, 70), 90, 300) + earth(470, 300, 130, lit_to=(90, 300)) + f'<path d="M410,120 A90,90 0 0 1 560,150" fill="none" stroke="{INK}" stroke-width="5" marker-end="url(#m)"/>' + T(410, 500, 'day', 's') + T(540, 500, 'night', 's'))
put(U2, 'term.4', title('Earth goes round the Sun') + sc(sun(0, 0, 50), 400, 300) + ''.join(earth(x, y, 34, lit_to=(400, 300)) for x, y in ((400, 110), (600, 300), (400, 490), (200, 300)))
    + f'<ellipse cx="400" cy="300" rx="200" ry="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' + arr(600, 250, 590, 220, INK, 4).replace('x2="590"', 'x2="598"'))
put(U2, 'term.14', title('A tilted Earth') + earth(400, 310, 130, tilt=23) + f'<line x1="400" y1="60" x2="400" y2="560" stroke="#8f8f98" stroke-width="3" stroke-dasharray="9 8"/>' + f'<path d="M400,135 A175,175 0 0 1 470,150" fill="none" stroke="{RED}" stroke-width="5"/>' + T(500, 135, 'tilt', 's', 'start'))
put(U2, 'term.15', title('Axis: the line it turns on') + earth(400, 320, 140, tilt=0) + f'<path d="M290,140 A150,150 0 0 1 510,140" fill="none" stroke="{INK}" stroke-width="5" marker-end="url(#m)"/>' + T(425, 530, 'axis', 't', 'start'))
put(U2, 'term.18', title('Day side and night side') + circ(400, 300, 170, '#1f2a5c') + f'<path d="M400,130 A170,170 0 0 0 400,470Z" fill="#ffe08a"/>' + circ(400, 300, 170, 'none') + T(300, 310, 'light', 't') + T(500, 310, 'dark', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"') + sc(sun(0, 0, 34), 90, 300))
put(U2, 'term.17', title('Sun path across the sky') + f'<path d="M80,440 Q400,-10 720,440" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="12 9"/>' + ''.join(sc(sun(0, 0, 24 if k == 2 else 20), x, y) for k, (x, y) in enumerate(((120, 380), (210, 250), (400, 150), (590, 250), (680, 380)))) + f'<path class="o" d="M-10,600 L-10,450 L810,450 L810,600Z" fill="#7ab648"/>' + T(100, 500, 'east', 's') + T(700, 500, 'west', 's'))
put(U2, 'term.19', title('A top leans and circles') + f'<ellipse cx="400" cy="450" rx="130" ry="20" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="9 8"/>' + sc(poly([(-60, -20), (60, -20), (0, 120)], '#e8593b') + rect(-14, -80, 28, 60, '#a9794a', 6) + el(0, -20, 62, 14, '#f6c744'), 400, 330, 1, 12) + arr(290, 450, 300, 462, INK, 4) + T(400, 560, 'its tip draws a slow circle', 's'))
put(U2, 'term.22', title('Grain store') + ground(470, '#c9b17a') + el(400, 400, 130, 90, '#d9a65a') + rect(270, 300, 260, 100, '#d9a65a', 4).replace('class="o"', 'class="o" stroke="none"') + thin(270, 300, 270, 470, INK, 4) + thin(530, 300, 530, 470, INK, 4)
    + f'<path class="o" d="M240,310 L400,160 L560,310Z" fill="#e8c87a"/>' + ''.join(thin(260 + k * 20, 300 - (k % 3) * 0, 300 + k * 18, 200 + (k % 2) * 0, '#b98640', 3) for k in range(0))
    + rect(370, 400, 60, 70, '#6b4a2a', 8) + ''.join(thin(300 + k * 40, 285 - (k % 2) * 0, 292 + k * 54, 205, '#b98640', 3) for k in range(5)) + ''.join(thin(330 + k * 35, 300, 330 + k * 35 - 10, 262, '#b98640', 3) for k in range(5)))
put(U2, 'term.27', title('Sun and planets') + sc(sun(0, 0, 60), 260, 300) + ''.join(f'<circle cx="260" cy="300" r="{r}" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="8 7"/>' for r in (95, 175, 255))
    + circ(355, 300, 12, '#c9b0a0') + circ(435, 300, 20, '#e8c070') + circ(515, 300, 22, '#4aa3df'))
put(U2, 'term.28', title('A big striped planet') + circ(400, 300, 150, '#e8b06a') + ''.join(f'<path d="M{400-math.sqrt(150**2-(dy)**2):.0f},{300+dy} L{400+math.sqrt(150**2-(dy)**2):.0f},{300+dy}" stroke="{c}" stroke-width="22" />' for dy, c in ((-90, '#c97a4a'), (-40, '#f4d09a'), (10, '#c97a4a'), (60, '#f4d09a'), (105, '#c97a4a'))) + circ(400, 300, 150, 'none') + circ(160, 190, 18, '#e8e0d0') + circ(640, 420, 14, '#d0c8b8') + circ(670, 170, 20, '#e8dcc0') + circ(130, 440, 12, '#d8d0c0'))
put(U2, 'term.29', title('A planet on a path round the Sun') + sc(sun(0, 0, 60), 400, 300) + f'<ellipse cx="400" cy="300" rx="260" ry="180" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + earth(660, 300, 34) + arr(660, 250, 650, 230, INK, 4).replace('x2="650"', 'x2="640"'))
put(U2, 'term.31', title('Marking 100 metres') + rect(150, 120, 380, 380, '#9bd36b', 8) + f'<line x1="130" y1="500" x2="130" y2="120" stroke="{INK}" stroke-width="5"/>' + f'<line x1="150" y1="530" x2="530" y2="530" stroke="{INK}" stroke-width="5"/>'
    + ''.join(thin(114, 500 - k * 38, 130, 500 - k * 38, INK, 3) for k in range(11)) + ''.join(thin(150 + k * 38, 530, 150 + k * 38, 546, INK, 3) for k in range(11)) + T(560, 340, '100 m', 't', 'start') + T(340, 585, '100 m', 't'))


def pot(x, y, s=1, froth=False):
    b = path('M-40,-30 Q-50,40 0,46 Q50,40 40,-30Z', '#b0653a') + rect(-46, -42, 92, 16, '#8a4a2a', 6) + tube('M-40,-6 L-58,-6 M40,-6 L58,-6', 8, '#8a4a2a')
    if froth: b += ''.join(circ(dx, -52 + dy, 14, '#fff') for dx, dy in ((-30, 4), (-8, -8), (16, -6), (36, 6))) + ''.join(f'<path d="M{dx},-70 q-10,-18 0,-34" fill="none" stroke="#8f8f98" stroke-width="4" stroke-linecap="round"/>' for dx in (-20, 10, 34))
    else: b += ''.join(f'<path d="M{dx},-56 q-8,-14 0,-28" fill="none" stroke="#8f8f98" stroke-width="4" stroke-linecap="round"/>' for dx in (-18, 4, 26))
    return sc(b, x, y, s)
def sheaf(x, y, s=1):
    b = ''.join(tube(f'M0,50 Q{k*14},0 {k*30},-60', 5, '#e8b84a') + el(k * 30, -70, 7, 16, '#f6c744', k * 20) for k in (-2, -1, 0, 1, 2)) + rect(-24, 8, 48, 12, '#b0653a', 4)
    return sc(b, x, y, s)
def blossom_tree(x, y, s=1):
    b = rect(-9, -20, 18, 76, '#7a5230', 3) + ''.join(circ(dx, dy, 24, '#f4a6b8') for dx, dy in ((0, -66), (-34, -44), (34, -44), (-14, -40), (16, -40)))
    return sc(b, x, y, s)
def house(x, y, kind, w=120, wall='#f2e2c0'):
    h = 120
    b = ''
    if kind == 'flat': b += rect(x - w / 2, y - h, w, h, wall, 4) + rect(x - 20, y - h - 40, 40, 40, '#8a8a99', 6)
    elif kind == 'tile': b += rect(x - w / 2, y - h, w, h, wall, 4) + poly([(x - w / 2 - 12, y - h), (x, y - h - 56), (x + w / 2 + 12, y - h)], '#c9533b')
    elif kind == 'dome': b += rect(x - w / 2, y - h, w, h, wall, 4) + f'<path class="o" d="M{x-w/2+8},{y-h} Q{x},{y-h-100} {x+w/2-8},{y-h}Z" fill="#f4f0e8"/>'
    elif kind == 'thatch': b += rect(x - w / 2 + 10, y - h + 30, w - 20, h - 30, '#d9b98a', 4) + poly([(x - w / 2 - 6, y - h + 34), (x, y - h - 46), (x + w / 2 + 6, y - h + 34)], '#d9b04a')
    else: b += rect(x - w / 2, y - h, w, h, wall, 4) + rect(x - w / 2 + 12, y - h - 50, w - 24, 50, '#e8c8a0', 4) + rect(x - 18, y - h - 78, 36, 28, '#f2e2c0', 4)
    b += rect(x - 14, y - 50, 28, 50, '#6b4a2a', 4)
    return b
def window(x, y): return rect(x - 13, y - 13, 26, 26, '#ffd84a', 3)

put(U2, 'roots.0', sky('#1f2a5c') + STARS + moon(400, 110, 50, 1) + ground(500, '#3a3f56')
    + house(100, 500, 'flat') + house(260, 500, 'tile') + house(420, 500, 'dome') + house(580, 500, 'thatch') + house(720, 500, 'tier', 110)
    + ''.join(window(x, y) for x, y in ((100, 440), (260, 440), (420, 440), (580, 460), (720, 440)))
    + ''.join(circ(100 - 30 + k * 20, 372, 5, '#ffb347') for k in range(4)) + sc(poly([(0, -30), (9, -9), (30, -9), (13, 4), (20, 26), (0, 13), (-20, 26), (-13, 4), (-30, -9), (-9, -9)], '#ffd84a'), 260, 360, .8)
    + ''.join(circ(380 + k * 20, 400, 6, ['#e8593b', '#f6c744', '#4aa3df', '#7ab648'][k % 4]) for k in range(4)) + wl([(540, 360), (580, 380), (620, 360)], '#e8593b', 4) + ''.join(sc(poly([(0, 0), (12, 22), (-12, 22)], c), 560 + k * 20, 366 + (k % 2) * 8) for k, c in enumerate(('#f6c744', '#e8593b', '#7ab648')))
    + ''.join(sc(poly([(0, 0), (8, 14), (-8, 14)], c), 690 + k * 20, 400) for k, c in enumerate(('#4aa3df', '#f4a6b8', '#f6c744'))) + T(400, 575, 'one Moon, many windows', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#3a3f56"'))

ix, iy = 60, 120
mk = {10: (RED, ''), 19: (BLUE, ''), 27: (GREEN, '')}
def calpos(i, x=ix, y=iy, w=400): cw = (w - 20) / 7; r, c = (i - 1) // 7, (i - 1) % 7; return (x + 10 + c * cw + cw / 2, y + 56 + r * 34 + 17)
put(U2, 'intro', title('Three festivals, three ways') + cal(ix, iy, 400, 'This year', mk, 5)
    + ''.join(thin(*calpos(i)[:2], 520, ly, c, 3) for i, ly, c in ((10, 180, RED), (19, 300, BLUE), (27, 420, GREEN)))
    + T(535, 192, 'stays put', 't', 'start') + T(535, 312, 'wobbles', 't', 'start') + T(535, 432, 'slides back', 't', 'start')
    + arr(600, 340, 700, 340, BLUE, 4) + arr(700, 340, 600, 340, BLUE, 4) + arr(700, 470, 600, 470, GREEN, 5))
put(U2, 'expl.0', title('One year, many signs') + circ(400, 330, 190, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:10 8"')
    + pot(*pol(400, 330, 190, 0), .8) + moon(*pol(400, 330, 190, 72), 38, 1) + sc(moon(0, 0, 38, .15), *pol(400, 330, 190, 144), 1, 20) + sheaf(*pol(400, 330, 190, 216), .8) + blossom_tree(*pol(400, 330, 190, 288), .8) + T(400, 330, 'the year', 't'))
put(U2, 'expl.1', title('Three clocks') + circ(110, 330, 70, '#fff') + earth(110, 330, 40) + f'<path d="M60,270 A70,70 0 0 1 150,262" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#m)"/>'
    + circ(345, 330, 110, '#fff') + ''.join(moon(*[round(v) for v in pol(345, 330, 76, k * 45)], 17, [0, .25, .5, .75, 1, .75, .5, .25][k], k < 4) for k in range(8))
    + circ(610, 330, 150, '#fff') + sc(sun(0, 0, 30), 610, 330) + '<circle cx="610" cy="330" r="110" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="8 7"/>' + earth(610, 220, 26) + f'<path d="M670,215 A110,110 0 0 1 690,290" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#m)"/>'
    + T(110, 470, 'Earth turns', 's') + T(110, 498, 'a day', 's') + T(345, 490, 'Moon shapes', 's') + T(345, 518, 'a month', 's') + T(610, 530, 'round the Sun', 's') + T(610, 558, 'a year', 's'))
put(U2, 'expl.3', title('Two festivals, two calendars') + cal(40, 100, 330, 'January', {14: (RED, '14')}, 5) + cal(430, 100, 330, 'April', {14: (ORG, '14')}, 5)
    + pot(205, 480, 1, True) + ''.join(circ(520 + k * 40, 470 + (k % 2) * 14, 17, '#ffd84a') + circ(520 + k * 40, 470 + (k % 2) * 14, 6, '#e8a317') for k in range(6)) + rect(500, 500, 250, 22, '#b98640', 6) + T(205, 575, 'rice boils over', 's') + T(620, 575, 'yellow flowers', 's'))
put(U2, 'expl.6', title('Moon and Sun: where the Moon sits') + circ(400, 330, 190, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:10 8;stroke:#8f8f98"') + sc(sun(0, 0, 40), 70, 330) + arr(130, 330, 190, 330, '#d99a00', 5)
    + earth(400, 330, 50, lit_to=(70, 330)) + moon(590, 330, 36, 1) + moon(210, 330, 36, 0) + T(590, 410, 'full: up all night', 's') + T(210, 410, 'new: dark night', 's') + T(400, 130, 'Moon goes round the Earth', 's'))
def tilt_earth(x, y, name, nx, ny):
    return earth(x, y, 44, tilt=23, lit_to=(400, 300)) + T(x + nx, y + ny, name, 's')
put(U2, 'expl.7', title('A tilted Earth round the Sun') + sc(sun(0, 0, 44), 400, 320) + f'<ellipse cx="400" cy="320" rx="260" ry="150" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="9 8"/>'
    + tilt_earth(140, 320, 'June', 0, 90) + tilt_earth(400, 470, 'September', 0, 84) + tilt_earth(660, 320, 'December', 0, 90) + tilt_earth(400, 170, 'March', 0, -62)
    + ''.join(circ(x + 8, y - 14, 5, RED) for x, y in ((140, 320), (400, 470), (660, 320), (400, 170))) + T(400, 585, 'red dot: India', 's'))


# ================= caring for the environment L4 =================
U3 = 'sci.environment.caring.L4'
LEAF, DLEAF, DRY, SOIL = '#5fae4a', '#3f8f3a', '#b9803a', '#8a5a34'
def sapling(x, y, s=1, dry=False, h=70):
    b = tube(f'M0,0 L0,{-h}', 7, '#7a5230' if not dry else '#a0805a')
    if dry: b += tube(f'M0,{-h*.5} L-18,{-h*.8} M0,{-h*.65} L16,{-h*.9}', 4, '#a0805a')
    else: b += el(-20, -h * .6, 20, 10, LEAF, -25) + el(20, -h * .75, 20, 10, LEAF, 25) + el(0, -h - 6, 12, 22, LEAF)
    return sc(b, x, y, s)
def bag(x, y, w=50, h=60): return f'<path class="o" d="M{x-w/2},{y-h} L{x+w/2},{y-h} L{x+w/2-6},{y} L{x-w/2+6},{y}Z" fill="#2b2f3a"/>'
def leaf_big(x, y, s=1, rot=0, col=LEAF):
    return sc(path('M0,60 Q-90,0 0,-90 Q90,0 0,60Z', col) + thin(0, 60, 0, -70, INK, 3) + ''.join(thin(0, 20 - k * 28, d * 36, -4 - k * 28, INK, 2) for k in range(3) for d in (-1, 1)), x, y, s, rot)
def minus_tank(): return ''
def sunray(x1, y1, x2, y2): return arr(x1, y1, x2, y2, '#f2a516', 6)
def hut_tree_row(): return ''

put(U3, 'term.4', title('A wide, shallow tank') + rect(0, 330, 800, 270, '#9a7a4a', 0) + f'<path class="o" d="M120,330 Q400,520 680,330Z" fill="{WATER}"/>' + f'<path class="o" d="M60,330 L120,330 L100,370 L40,370Z" fill="#b08a54"/>'.replace('M60,330 L120,330 L100,370 L40,370Z', 'M30,330 Q90,280 150,330Z') + rect(0, 300, 800, 36, '#9a7a4a', 0).replace('class="o"', 'class="o" stroke="none"')
    + f'<path d="M0,330 Q60,290 130,330 M670,330 Q740,290 800,330" fill="none"/>' + f'<path class="o" d="M-10,336 Q70,270 150,336 L120,336 Q400,540 680,336 L720,336 Q760,280 810,336 L810,600 L-10,600Z" fill="#a9824f"/>' + f'<path class="o" d="M150,336 Q400,520 650,336 Z" fill="{WATER}"/>'.replace('650,336 Z', '650,336Z')
    + sc(tube('M0,0 Q10,-60 -6,-130', 12, '#7a5230') + ''.join(el(dx, -136 + dy, 40, 10, DGREEN, a) for dx, dy, a in ((-30, 0, -20), (30, 0, 20), (0, -20, 0), (-10, 10, -60), (14, 10, 60))), 90, 336) + T(400, 400, 'water collects here', 's') + T(90, 400, 'raised bank', 's') + sun(680, 120, 36))
put(U3, 'term.6', title('Paddy field with a small bund') + rect(0, 250, 800, 350, '#8a5a34', 0) + ''.join(rect(40 + k * 260, 300, 220, 220, '#9bd36b', 4) for k in range(3)) + ''.join(rect(40 + k * 260, 300, 220, 220, 'none', 4).replace('stroke-width', 'stroke-width') for k in range(3))
    + ''.join(f'<path d="M{x},{y} l-4,-16 M{x},{y} l2,-18 M{x},{y} l7,-14" stroke="#2f7a2f" stroke-width="3" fill="none" stroke-linecap="round"/>' for k in range(3) for x in range(60 + k * 260, 240 + k * 260, 28) for y in (360, 420, 480)) + T(260 - 20, 290, 'bund: a low earth wall', 's', 'middle') + thin(260 - 20, 296, 260 - 20, 325, INK, 3))
put(U3, 'term.7', title('Mud settles at the bottom') + rect(100, 160, 600, 380, '#e8f4fa', 14) + f'<path class="o" d="M100,200 L700,200 L700,526 Q700,540 686,540 L114,540 Q100,540 100,526Z" fill="{WATER}"/>' + f'<path class="o" d="M100,470 L700,470 L700,526 Q700,540 686,540 L114,540 Q100,540 100,526Z" fill="#7a5230"/>'
    + T(400, 510, 'brown mud layer', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#7a5230"') + T(400, 340, 'water', 't') + ''.join(circ(150 + k * 70, 440 + (k % 3) * 8, 4, '#a9794a') for k in range(9)))
put(U3, 'term.8', title('A small thick grove by a temple') + ground(430, '#9bd36b') + ''.join(tree(x, 430, s) for x, s in ((90, 1.3), (190, 1.5), (290, 1.2), (150, 1.1))) + '<path class="o" d="M390,430 L390,360 L440,310 L490,360 L490,430Z" fill="#f2e2c0"/>' + rect(425, 380, 30, 50, '#6b4a2a', 4)
    + poly([(380, 362), (440, 300), (500, 362)], '#e8593b') + el(620, 500, 130, 40, WATER) + ''.join(thin(560 + k * 34, 500 + (k % 2) * 8, 580 + k * 34, 500 + (k % 2) * 8, '#fff', 3) for k in range(3)) + T(620, 580, 'pond', 's') + T(190, 580, 'old trees', 's'))
put(U3, 'term.11', title('A neem sapling in a bag') + ground(470, '#c9b17a') + bag(400, 470, 120, 150) + rect(340, 330, 120, 20, '#5a3a22', 4).replace('class="o"', 'class="o" stroke="none"') + sapling(400, 340, 1.5, h=140) + T(400, 560, 'knee-high: about 40 cm', 's'))
put(U3, 'term.12', title('Nursery: saplings in bags') + '<rect x="40" y="110" width="720" height="40" fill="#5a6a4a" stroke="#1f2440" stroke-width="4"/>' + ''.join(thin(40 + k * 60, 150, 40 + k * 60, 480, '#8a8a99', 4) for k in range(13)) + ground(480, '#a9794a')
    + ''.join(bag(100 + c * 100, 500 + r * 0 + 60 * r, 56, 60) + sapling(100 + c * 100, 500 + 60 * r - 52, .7, h=50) for r in range(1) for c in range(7)) + T(400, 580, 'black bags under a net roof', 's'))
put(U3, 'term.13', title('Water leaves through the leaf') + sc(leaf_big(0, 0, 1.6), 400, 330) + ''.join(arr(x, y, x + dx, y - 60, BLUE, 4) for x, y, dx in ((320, 260, -20), (400, 220, 0), (470, 270, 24), (360, 340, -10), (450, 340, 14))) + T(400, 555, 'vapour escaping', 's'))
put(U3, 'term.14', title('Wet clothes dry in the air') + '<line x1="60" y1="190" x2="740" y2="190" stroke="#1f2440" stroke-width="4"/>' + rect(40, 170, 20, 380, '#7a5230', 4) + rect(740, 170, 20, 380, '#7a5230', 4)
    + ''.join(poly([(x - 36, 190), (x + 36, 190), (x + 44, 360), (x - 44, 360)], c) + ''.join(arr(x + dx, 150, x + dx + 6, 100, '#8f8f98', 3).replace('x1="%d"' % (x + dx), 'x1="%d"' % (x + dx)) for dx in (-18, 18)) for x, c in ((200, '#e8593b'), (400, '#4aa3df'), (600, '#f6c744'))) + T(400, 440, 'water vapour rises into the air', 's') + ground(520, '#9bd36b'))
put(U3, 'term.15', title('Rain over the coconut grove') + rect(0, 0, 800, 600, '#9fb4c8', 0).replace('class="o"', '') + ''.join(cloud(x, y, 2.2, '#5a6478') for x, y in ((200, 150), (450, 120), (650, 160))) + ground(470, '#6fae4a') + ''.join(sc(tube('M0,0 Q14,-100 0,-190', 14, '#a08a60') + ''.join(el(dx, -196 + dy, 46, 10, DGREEN, a) for dx, dy, a in ((-40, 6, -30), (40, 6, 30), (0, -12, 0), (-24, 16, -60), (24, 16, 60))), x, 470, s) for x, s in ((120, .9), (300, 1.1), (500, 1), (680, .85)))
    + ''.join(thin(x, y, x - 8, y + 24, '#2b6fa8', 3) for x in range(60, 760, 55) for y in (260 + (x % 3) * 20, 340 + (x % 4) * 14)))
put(U3, 'term.16', title('Ten saplings: four alive') + ground(400, '#c9b17a') + ''.join(sapling(60 + k * 75, 400, .8, dry=k >= 4) for k in range(10)) + T(250, 480, '4 green', 't') + T(570, 480, '6 dry', 't') + thin(60, 440, 345, 440, GREEN, 6) + thin(430, 440, 710, 440, '#a0805a', 6))
put(U3, 'term.17', title('A thorn ring guards the sapling') + ground(420, '#c9b17a') + sapling(300, 420, 1.8, h=90)
    + ''.join(tube(f'M{300+60*math.cos(a):.0f},{440+14*math.sin(a):.0f} L{300+85*math.cos(a+.2):.0f},{400-30+20*math.sin(a):.0f}', 5, '#6b4a2a') for a in [k * 0.8 for k in range(8)])
    + sc(el(0, 0, 50, 26, '#f4eee0') + el(50, -16, 20, 14, '#f4eee0', -15) + ''.join(rect(x, 18, 8, 40, '#f4eee0', 3) for x in (-34, -14, 18, 34)) + dot(58, -20, 3), 610, 400, 1.2) + T(610, 540, 'goat', 's'))
put(U3, 'term.18', title('Leaf: sunlight, water, air, sugar') + sun(110, 110, 36) + leaf_big(400, 330, 1.7, 0, LEAF) + sunray(180, 160, 310, 270) + arr(150, 400, 320, 360, BLUE, 5) + arr(130, 520, 340, 440, '#8f8f98', 5)
    + arr(480, 360, 640, 420, ORG, 5) + T(130, 380, 'water', 's') + T(110, 560, 'air', 's') + T(670, 450, 'sugar', 's') + T(230, 170, 'sunlight', 's'))
put(U3, 'term.20', title('Charcoal and wood') + ground(440, '#c9b17a') + sc(rect(0, 0, 220, 60, '#8a5a34', 14) + el(110, 30, 26, 22, '#c4955a') + thin(30, 15, 190, 15, '#6b4a2a', 3), 80, 330, 1) + ''.join(poly([(x, y), (x + 36, y - 10), (x + 60, y + 24), (x + 20, y + 40), (x - 10, y + 16)], '#2a2a30') for x, y in ((470, 370), (540, 350), (500, 400), (580, 390))) + T(190, 530, 'wood', 't') + T(530, 530, 'charcoal', 't'))
put(U3, 'term.21', title('Sunlight on a leaf') + sun(120, 110, 40) + leaf_big(430, 340, 1.8) + sunray(190, 160, 340, 270) + arr(430, 250, 560, 150, '#f6c744', 7) + T(600, 130, 'energy', 's'))
put(U3, 'term.22', title('Neem, peepal, jamun') + ground(470, '#9bd36b') + ''.join(sc(rect(-12, -80, 24, 86, '#7a5230', 3), x, 470) for x in (160, 400, 640))
    + ''.join(circ(160 + dx, 330 + dy, 34, '#5fae4a') for dx, dy in ((0, 0), (-40, 24), (40, 24), (0, -40), (-20, 20), (20, 20))) + ''.join(el(400 + dx, 330 + dy, 24, 30, '#3f8f3a', a) for dx, dy, a in ((0, 0, 0), (-50, 20, 30), (50, 20, -30), (0, -50, 0), (-30, -30, -20), (30, -30, 20)))
    + ''.join(el(640 + dx, 330 + dy, 56, 36, '#2f6f3a') for dx, dy in ((0, 0), (-30, 20), (30, 20), (0, -34))) + ''.join(circ(640 + dx, 350 + dy, 6, '#5a2a6a') for dx, dy in ((-30, 10), (20, 20), (0, -10), (40, 0)))
    + T(160, 540, 'neem', 's') + T(400, 540, 'peepal', 's') + T(640, 540, 'jamun', 's'))
put(U3, 'term.24', title('A layered natural forest') + ground(500, '#6a8a3a') + ''.join(sc(rect(-14, -260, 28, 266, '#7a5230', 3) + circ(0, -280, 70, '#2f6f3a') + circ(-50, -250, 44, '#2f6f3a') + circ(50, -250, 44, '#2f6f3a'), x, 500, s) for x, s in ((120, 1), (350, 1.15), (580, .95), (730, .8)))
    + ''.join(sc(rect(-8, -80, 16, 86, '#7a5230', 3) + circ(0, -100, 40, '#5fae4a'), x, 500) for x in (230, 470, 660)) + rect(280, 470, 120, 34, '#7a5230', 12) + ''.join(el(x, 450, 22, 18, '#8dc86b', a) for x, a in ((60, -30), (90, 30), (530, -20), (700, 20))))
put(U3, 'term.25', title('Straight rows from above') + rect(60, 100, 680, 440, '#8a5a34', 6) + ''.join(circ(110 + c * 70, 150 + r * 62, 22, '#3f8f3a') for r in range(7) for c in range(9)))
put(U3, 'term.26', title('Identical trees in perfect rows') + ground(380, '#c9a96a') + ''.join(sc(rect(-5, -70 * s, 10, 70 * s, '#7a5230', 2) + el(0, -90 * s, 22 * s, 34 * s, '#3f8f3a'), 70 + c * 85, 410 + r * 80 + 0, 1).replace('scale(1)', f'scale({0.8 + r * .2})') for r, s in ((0, .9), (1, 1.1)) for c in range(9)) if False else
    title('Identical trees in perfect rows') + ground(400, '#c9a96a') + ''.join(sc(rect(-5, -90, 10, 90, '#7a5230', 2) + el(0, -110, 22, 44, '#3f8f3a'), 60 + c * 85, 440 + r * 70, .7 + r * .2) for r in range(2) for c in range(9)))
put(U3, 'term.27', title('White threads round the roots') + rect(0, 300, 800, 300, SOIL, 0) + ground(300, '#7ab648') + sc(rect(-18, -150, 36, 160, '#7a5230', 4) + circ(0, -180, 70, '#3f8f3a'), 400, 300)
    + ''.join(f'<path d="M400,310 Q{400+d*60},{340+k*30} {400+d*(150+k*40)},{370+k*40}" fill="none" stroke="#6b4a2a" stroke-width="{7-k}" stroke-linecap="round"/>' for d in (-1, 1) for k in range(3))
    + ''.join(f'<path d="M{400+d*(100+k*30)},{360+k*28} q{d*14},-16 {d*30},0 q{d*12},16 {d*28},-8 m0,0" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>' for d in (-1, 1) for k in range(3)) + T(400, 580, 'fine white threads (fungus)', 's'))
put(U3, 'term.28', title('A pinch of salt, a handful of soil') + ground(470, '#d9c69a') + f'<path class="o" d="M130,470 Q200,380 270,470Z" fill="#fff"/>' + ''.join(circ(190 + k * 14, 458 - k % 2 * 3, 4, '#e8e8f0') for k in range(0)) + f'<path class="o" d="M390,470 Q500,310 640,470Z" fill="{SOIL}"/>' + T(200, 540, 'salt', 't') + T(515, 540, 'soil', 't'))
put(U3, 'term.31', title('A pond community') + rect(60, 160, 680, 380, WATER, 30) + rect(60, 160, 680, 40, '#e8f4fa', 30).replace('class="o"', 'class="o" stroke="none"') + ''.join(tube(f'M{x},520 Q{x+10},450 {x},400', 6, '#3f8f3a') + el(x + 14, 395, 28, 8, '#5fae4a', 20) for x in (120, 200, 600, 680))
    + sc(el(0, 0, 50, 26, '#f6a644') + poly([(-48, 0), (-82, -22), (-82, 22)], '#f6a644') + dot(30, -6, 5), 400, 360) + sc(el(0, 0, 36, 20, '#f6a644') + poly([(-34, 0), (-62, -16), (-62, 16)], '#f6a644') + dot(20, -4, 4), 520, 440)
    + sc(el(0, 0, 36, 22, '#6bbf4a') + circ(34, -10, 10, '#6bbf4a') + dot(36, -14, 3), 220, 175) + sc(poly([(-30, 0), (0, -8), (30, 0), (0, 8)], '#4aa3df').replace('class="o"', 'class="o" stroke-width="3"') + thin(-12, -4, -34, -30, '#cfe8f8', 5) + thin(12, -4, 34, -30, '#cfe8f8', 5), 560, 120))
put(U3, 'term.32', title('A woodpecker at its hole') + ground(520, '#9bd36b') + rect(280, 80, 160, 450, '#7a5230', 14) + el(360, 280, 34, 46, '#2a1a10') + ''.join(thin(300 + k * 30, 100, 296 + k * 32, 500, '#5a3a22', 3) for k in range(4)) + sc(woodpecker(.9), 460, 290).replace('', '') + sc(woodpecker(0), 0, 0) )
put(U3, 'term.33', title('Mangrove roots above the mud') + rect(0, 380, 800, 220, '#7a5a3a', 0) + rect(0, 330, 800, 100, WATER, 0).replace('class="o"', 'class="o" stroke="none"') + rect(0, 430, 800, 170, '#6b4a2a', 0) + thin(0, 330, 800, 330, INK, 3)
    + ''.join(''.join(tube(f'M{x+d*10},330 Q{x+d*50},{360} {x+d*{0:70,1:60,2:80}[k]},{450}', 7, '#7a5230') for d, k in ((-1, 0), (1, 1), (-1, 2), (1, 2))) + tube(f'M{x},330 L{x},200', 18, '#7a5230') + circ(x, 160, 56, '#2f8f4a') + circ(x - 40, 190, 36, '#2f8f4a') + circ(x + 40, 190, 36, '#2f8f4a') for x in (180, 440, 650)) + T(400, 575, 'roots stand above the mud', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#6b4a2a"'))
put(U3, 'term.34', title('Shade patch under a neem') + rect(0, 420, 800, 180, '#8a8a99', 0) + thin(0, 500, 800, 500, '#fff', 6) + ground(420, '#8a8a99') + sc(rect(-12, -150, 24, 156, '#7a5230', 3) + ''.join(circ(dx, dy, 50, '#3f8f3a') for dx, dy in ((0, -190), (-60, -160), (60, -160), (0, -140))), 300, 420) + sun(660, 110, 40) + f'<ellipse cx="250" cy="468" rx="190" ry="32" fill="#1f2440" opacity=".35"/>' + T(410, 560, 'shade: cooler road', 's'))
put(U3, 'term.36', title('A crushed packet by the drain') + ground(400, '#b9b9c0') + rect(350, 400, 300, 90, '#5a5a66', 6) + ''.join(thin(380 + k * 40, 410, 380 + k * 40, 480, '#2b2f3a', 6) for k in range(7)) + poly([(180, 460), (250, 430), (290, 470), (240, 500), (190, 495)], '#e8593b') + thin(210, 460, 260, 450, '#f6c744', 5) + T(250, 545, 'packet', 's') + T(500, 545, 'drain', 's'))
put(U3, 'term.44', title('A banyan growing from a crack') + rect(40, 300, 720, 300, '#c88a5a', 0) + ''.join(thin(40, 340 + k * 70, 760, 340 + k * 70, '#a06a3a', 3) for k in range(4)) + ''.join(thin(80 + k * 120 + (r % 2) * 60, 300 + r * 70, 80 + k * 120 + (r % 2) * 60, 370 + r * 70, '#a06a3a', 3) for r in range(4) for k in range(6)) + f'<path d="M400,300 L412,420 L396,560" stroke="#1f2440" stroke-width="4" fill="none"/>'
    + tube('M404,330 Q400,250 380,200', 16, '#7a5230') + ''.join(circ(380 + dx, 160 + dy, 46, '#2f6f3a') for dx, dy in ((0, 0), (-50, 20), (50, 20), (0, -30))) + tube('M360,210 Q330,300 330,340', 5, '#7a5230') + T(400, 585, 'a seed found a crack', 's'))
put(U3, 'term.46', title('Dry leaves round the base') + ground(440, '#c9b17a') + sapling(400, 440, 2.4, h=90) + ''.join(el(400 + dx, 440 + dy, 22, 8, DRY, a) for dx, dy, a in ((-70, 6, 10), (-40, 16, -10), (-10, 20, 5), (30, 18, -5), (60, 10, 15), (80, 2, -20), (-90, -2, 5))) + T(400, 540, 'a ring of dry leaves', 's'))
put(U3, 'term.45', title('A square, 100 m each side') + rect(150, 120, 380, 380, '#9bd36b', 8) + f'<line x1="130" y1="500" x2="130" y2="120" stroke="{INK}" stroke-width="5"/>' + f'<line x1="150" y1="530" x2="530" y2="530" stroke="{INK}" stroke-width="5"/>'
    + ''.join(thin(114, 500 - k * 38, 130, 500 - k * 38, INK, 3) for k in range(11)) + ''.join(thin(150 + k * 38, 530, 150 + k * 38, 546, INK, 3) for k in range(11)) + T(560, 340, '100 m', 't', 'start') + T(340, 585, '100 m', 't'))
put(U3, 'expl.7', title('Same planting, three years apart') + ground(250, '#c9b17a') + ground(480, '#c9b17a').replace('x="-10" y="480"', 'x="-10" y="480"') + T(60, 120, 'July', 't', 'start') + ''.join(sapling(70 + k * 72, 250, .8) for k in range(10))
    + T(60, 330, 'three years later', 't', 'start') + ''.join(sapling(70 + k * 72, 480, .8, dry=k >= 4) if k >= 4 else sapling(70 + k * 72, 480, 1.1, h=90) for k in range(10)))
put(U3, 'expl.9', title('A tree builds itself from air and water') + ground(500, '#9bd36b') + sc(rect(-26, -250, 52, 256, '#7a5230', 6) + circ(0, -300, 100, '#3f8f3a') + circ(-80, -260, 64, '#3f8f3a') + circ(80, -260, 64, '#3f8f3a'), 400, 500)
    + sun(100, 110, 36) + sunray(160, 150, 290, 240) + ''.join(arr(x, y, x2, y2, '#8f8f98', 5) for x, y, x2, y2 in ((130, 330, 270, 270), (680, 330, 540, 270))) + T(130, 360, 'carbon dioxide', 's') + T(680, 360, 'carbon dioxide', 's')
    + ''.join(arr(x, 560, x, 500, BLUE, 4) for x in (340, 400, 460)) + T(400, 590, 'water up from the roots', 's') + T(400, 400, 'made mostly', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#7a5230"') + T(400, 428, 'from air and water', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#7a5230"'))
put(U3, 'expl.12', title('A web of fine threads joins the roots') + rect(0, 300, 800, 300, SOIL, 0) + ground(300, '#7ab648').replace('x="-10" y="300"', 'x="-10" y="300"') + sc(rect(-22, -150, 44, 156, '#7a5230', 4) + circ(0, -190, 70, '#3f8f3a'), 200, 300, .72) + sc(rect(-6, -40, 12, 44, '#7a5230', 3) + el(0, -54, 22, 18, '#5fae4a'), 600, 300)
    + ''.join(f'<path d="M200,310 Q{200+d*30},{370+k*30} {200+d*(70+k*20)},{420+k*30}" fill="none" stroke="#6b4a2a" stroke-width="6"/>' for d in (-1, 1) for k in range(3)) + ''.join(thin(600, 306, 600 + d * 20, 380 + k * 20, '#6b4a2a', 4) for d in (-1, 1) for k in (0, 1))
    + dashed([(200, 380), (300, 420), (400, 400), (500, 430), (600, 380)], '#fff', 4) + ''.join(wl([(200 + k * 40, 380 + 20 * math.sin(k)), (230 + k * 40, 410 + 14 * math.cos(k)), (260 + k * 40, 390)], '#fff', 3) for k in range(0, 10)) + T(400, 515, '?', 't') + T(400, 570, 'do trees share through the threads?', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#6b4a2a"'))


# ================= air and water resistance L4 =================
U4 = 'sci.forces.air-water-resistance.L4'
def glass(x, y, w, h, lvl=.7, water=WATER, contents='', top_open=True):
    wy = y + h * (1 - lvl)
    back = f'<rect x="{x+2}" y="{wy}" width="{w-4}" height="{y+h-wy-2}" fill="{water}"/>' + contents
    front = f'<path d="M{x},{y} L{x+4},{y+h-8} Q{x+6},{y+h} {x+16},{y+h} L{x+w-16},{y+h} Q{x+w-6},{y+h} {x+w-4},{y+h-8} L{x+w},{y}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    return back + front
def surf(x1, x2, y, amp=5, wlen=40): return wl(sine(x1, y, x2 - x1, amp, wlen, 0, 4), '#2b6fa8', 4)
def dots(x0, y0, x1, y1, n_x, n_y, r=6, col='#6b7a90', skip=None):
    b = ''
    for i in range(n_x):
        for j in range(n_y):
            px = x0 + (x1 - x0) * (i + .5 + .12 * ((j * 3) % 3 - 1)) / n_x; py = y0 + (y1 - y0) * (j + .5 + .1 * ((i * 5) % 3 - 1)) / n_y
            if skip and skip(px, py): continue
            b += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r}" fill="{col}"/>'
    return b
def bottle(x, y, w=90, h=230, fill='none'):
    neck = w * .3
    return f'<path class="o" d="M{x-neck/2},{y} L{x-neck/2},{y+40} Q{x-w/2},{y+60} {x-w/2},{y+90} L{x-w/2},{y+h-10} Q{x-w/2},{y+h} {x-w/2+10},{y+h} L{x+w/2-10},{y+h} Q{x+w/2},{y+h} {x+w/2},{y+h-10} L{x+w/2},{y+90} Q{x+w/2},{y+60} {x+neck/2},{y+40} L{x+neck/2},{y}Z" fill="{fill}"/>'
def dial(x, y, r, ang, lab=''):
    p = pol(x, y, r - 10, ang)
    return circ(x, y, r, '#fff') + thin(x, y, round(p[0]), round(p[1]), RED, 5) + circ(x, y, 6, INK) + (T(x, y + r + 28, lab, 's') if lab else '')
def boat(x, y, w, h, col='#a9794a', s=1): return sc(f'<path class="o" d="M{-w/2},0 L{w/2},0 L{w/2-h*.8},{h} L{-w/2+h*.8},{h}Z" fill="{col}"/>', x, y, s)

put(U4, 'term.0', title('Air: tiny dots in every part') + rect(50, 100, 700, 420, '#f4f9fd', 16) + dots(70, 120, 730, 500, 13, 8, 6) + T(400, 575, 'the room is full of air', 's'))
put(U4, 'term.1', title('A tray pushes the air dots aside') + dots(40, 130, 760, 520, 14, 8, 6, skip=lambda x, y: 340 < x < 470 and 170 < y < 460)
    + rect(380, 200, 18, 220, '#a9794a', 4) + arr(300, 310, 360, 310, INK, 6) + ''.join(arr(425, y, 480, y2, RED, 4) for y, y2 in ((230, 190), (270, 240), (350, 380), (390, 430))) + T(300, 280, 'tray moves', 's'))
put(U4, 'term.3', title('The tyre grips at one small patch') + ground(500, '#8a8a99') + circ(400, 370, 130, '#2b2f3a') + circ(400, 370, 88, '#c9ced8') + circ(400, 370, 14, '#6b7a90') + ''.join(thin(*pol(400, 370, 40, a), *pol(400, 370, 86, a), '#8f8f98', 5) for a in range(0, 360, 60))
    + ''.join(arr(x, 560, x, 508, GREEN, 4) for x in (370, 400, 430)) + ''.join(arr(x, 530, x + 50, 530, ORG, 4) for x in (470,)) + T(400, 590, 'patch where tyre touches road', 's') + T(620, 515, 'push', 's'))

put(U4, 'term.8', title('Area: squares that cover a sheet') + rect(140, 100, 520, 400, '#fff', 4) + ''.join(thin(140 + k * 65, 100, 140 + k * 65, 500, '#9bb4cc', 3) for k in range(1, 8)) + ''.join(thin(140, 100 + k * 50, 660, 100 + k * 50, '#9bb4cc', 3) for k in range(1, 8)) + T(400, 560, 'count the squares', 's'))
put(U4, 'term.9', title('Weight pulls down from the middle') + sc(path('M-100,80 Q-120,-80 -80,-100 L80,-100 Q120,-80 100,80 Q0,100 -100,80Z', '#e8593b') + path('M-70,10 L70,10 L66,60 L-66,60Z', '#c9402a') + tube('M-50,-100 Q0,-190 50,-100', 12, '#8a3a2a'), 400, 300) + circ(400, 300, 8, INK) + arr(400, 308, 400, 500, INK, 6) + T(470, 520, 'weight', 's'))
put(U4, 'term.11', title('Streamlined: air flows smoothly') + ''.join(wl([(40 + i, 300 + (dy * math.exp(-((40 + i - 400) / 190) ** 2))) for i in range(0, 721, 6)], '#8f8f98', 4) for dy in (-110, -80, 80, 110, -140, 140)) + path('M250,300 C250,240 400,200 560,300 C400,400 250,360 250,300Z', '#4aa3df'))
put(U4, 'term.12', title('A wide cloth slows the fall') + f'<path class="o" d="M230,220 Q400,60 570,220 Q500,200 400,230 Q300,200 230,220Z" fill="#e8593b"/>' + ''.join(thin(x, 222 + abs(x - 400) // 40, 400, 400, INK, 3) for x in (250, 330, 400, 470, 550)) + rect(380, 400, 40, 50, STEEL, 6) + arr(400, 480, 400, 560, INK, 6) + T(520, 540, 'falls slowly', 's') + T(400, 120, 'handkerchief', 's').replace('120', '100'))
put(U4, 'term.14', title('Water takes the shape of its container') + glass(110, 200, 150, 260, .7) + glass(380, 330, 300, 130, .75) + T(185, 520, 'tumbler', 's') + T(530, 520, 'bowl', 's') + surf(114, 256, 262) + surf(386, 674, 362))
put(U4, 'term.15', title('Steel packs the dots, a sponge does not') + rect(60, 150, 300, 300, STEEL, 12) + dots(70, 160, 350, 440, 8, 8, 9, INK) + rect(440, 150, 300, 300, '#f6c744', 12) + ''.join(circ(x, y, 26, '#fff6e0') for x, y in ((510, 220), (610, 260), (530, 340), (660, 380), (570, 410), (690, 200))) + dots(460, 170, 720, 430, 3, 3, 9, INK, skip=lambda x, y: any((x - cx) ** 2 + (y - cy) ** 2 < 900 for cx, cy in ((510, 220), (610, 260), (530, 340), (660, 380), (570, 410), (690, 200))))
    + T(210, 500, 'steel spoon', 's') + T(590, 500, 'sponge', 's') + T(210, 530, 'many dots', 's') + T(590, 530, 'few dots', 's'))
put(U4, 'term.16', title('One litre of each') + bottle(220, 130, 130, 340, '#bfe3f5') + rect(158, 270, 124, 192, WATER, 6).replace('class="o"', 'class="o" style="stroke:none"') + bottle(220, 130, 130, 340) + bottle(580, 130, 130, 340, '#f4f9fd')
    + rect(150, 330, 140, 60, '#fff', 8) + T(220, 370, '1,000 g', 's') + rect(510, 330, 140, 60, '#fff', 8) + T(580, 370, '1.2 g', 's') + T(220, 530, 'water', 't') + T(580, 530, 'air', 't'))
put(U4, 'term.18', title('Water pushes a cork up') + glass(250, 130, 300, 380, .8, contents=circ(400, 400, 34, '#d9a65a') + circ(400, 400, 10, '#b98640')) + arr(400, 350, 400, 215, GREEN, 8) + T(620, 270, 'pushes up', 's') + surf(254, 546, 202))
put(U4, 'term.19', title('A stone pushes water out') + glass(250, 150, 260, 350, 1) + circ(380, 330, 46, GREY) + arr(380, 260, 380, 300, INK, 4) + ''.join(drop(x, y, .7) for x, y in ((540, 210), (560, 270), (545, 340))) + wl([(500, 150), (528, 160), (540, 200)], WATER, 8) + T(400, 560, 'it was full to the brim', 's'))
put(U4, 'term.20', title('Pushed-out water = the bottle\'s volume') + glass(70, 160, 300, 330, 1, contents=bottle(220, 230, 90, 200, '#fff6e0').replace('class="o"', 'class="o" style="stroke-width:4"') + T(220, 400, '1 L', 's')) + wl([(370, 180), (430, 170), (470, 220)], WATER, 8) + arr(472, 230, 530, 320, BLUE, 4)
    + glass(480, 330, 130, 160, .8) + T(545, 530, '1 L', 's') + rect(460, 490, 170, 24, '#8a8a99', 8) + dial(700, 450, 50, 25, '1 kg') + thin(630, 502, 660, 502, INK, 4))
put(U4, 'term.21', title('A coconut bobs at the sea') + rect(0, 300, 800, 300, '#4aa3df', 0) + wl(sine(0, 300, 800, 8, 80, 0, 4), '#1f2440', 5) + circ(400, 296, 44, '#7a5230').replace('class="o"', 'class="o"') + rect(300, 305, 200, 300, '#4aa3df', 0).replace('class="o"', 'class="o" style="stroke:none;opacity:.55"') + ''.join(thin(300 + k * 90, 400 + (k % 2) * 40, 340 + k * 90, 400 + (k % 2) * 40, '#bfe3f5', 4) for k in range(5)) + sun(660, 120, 36))
put(U4, 'term.22', title('A nail sinks in a bucket') + glass(240, 130, 320, 380, .85, contents=thin(330, 480, 450, 470, INK, 8) + circ(326, 481, 8, GREY)) + arr(400, 230, 400, 380, INK, 6) + T(620, 310, 'sinks', 's') + surf(244, 556, 190))
put(U4, 'term.23', title('A long, narrow hull') + rect(0, 350, 800, 250, '#4aa3df', 0) + wl(sine(0, 350, 800, 6, 80, 0, 4), '#1f2440', 5) + f'<path class="o" d="M80,300 L720,300 Q740,340 700,390 L160,390 Q100,350 80,300Z" fill="#e8593b"/>' + rect(330, 300, 70, 30, '#fff6e0', 4) + T(400, 460, 'hull: the body that sits in the water', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b6fa8"'))
put(U4, 'term.24', title('A car on the weighing platform') + ground(470, '#8a8a99') + rect(160, 440, 480, 30, '#c9ced8', 8) + sc(path('M-140,0 L-140,-34 Q-120,-40 -80,-44 L-50,-84 L70,-84 L110,-44 L140,-38 L140,0Z', '#4aa3df') + circ(-80, 6, 30, '#2b2f3a') + circ(80, 6, 30, '#2b2f3a') + poly([(-40, -78), (-60, -48), (-4, -48), (-4, -78)], '#e8f4fa') + poly([(4, -78), (4, -48), 96, -48][:0] or [(4, -78), (4, -48), (96, -48), (68, -78)], '#e8f4fa'), 400, 434) + rect(300, 520, 200, 56, '#1f2440', 8) + text(400, 558, '1 tonne', 't').replace('class="t"', 'class="t" style="fill:#7cf0a0;stroke:none"'))
put(U4, 'term.25', title('The painted line on a ship') + rect(0, 380, 800, 220, '#4aa3df', 0) + f'<path class="o" d="M80,250 L720,250 L640,420 L160,420Z" fill="#4a5a7a"/>' + rect(110, 330, 580, 18, '#fff', 0).replace('class="o"', 'class="o" style="stroke:none"') + f'<path d="M110,342 L700,342" stroke="#fff" stroke-width="12"/>' + wl(sine(0, 400, 800, 6, 80, 0, 4), '#1f2440', 5) + rect(300, 170, 160, 80, '#fff6e0', 6) + T(400, 300, 'painted line', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a5a7a"') + T(180, 470, 'waterline', 's'))
def smoke(x, y0, ytop, sw=60):
    b = wl([(x, y0), (x, y0 - 120)], '#8f8f98', 6)
    pts = [(x, y0 - 120)]
    for k in range(60): a = k * .5; r = 4 + k * 1.6; pts.append((x + r * math.sin(a) * 1.4, y0 - 120 - k * 3.1 + r * .35 * math.cos(a)))
    return b + wl(pts, '#8f8f98', 5)
put(U4, 'term.27', title('Smoke: straight, then whirls') + rect(390, 440, 20, 110, '#a9794a', 4) + circ(400, 436, 8, RED) + smoke(400, 440, 100) + T(560, 480, 'smooth flow', 's') + T(560, 190, 'swirling flow', 's') + arr(540, 460, 440, 460, INK, 3) + arr(540, 205, 470, 230, INK, 3))
put(U4, 'term.28', title('Air streams past a model train') + rect(60, 200, 680, 200, '#e8f4fa', 80) + sc(rect(-140, -26, 280, 52, '#e8593b', 12) + rect(-100, -46, 70, 24, '#4aa3df', 6) + circ(-90, 30, 12, INK) + circ(90, 30, 12, INK), 400, 300) + ''.join(arr(100, y, 300, y, BLUE, 4).replace('x2="300"', 'x2="280"') for y in (240, 360)) + ''.join(arr(500, y, 700, y, BLUE, 4) for y in (240, 360)) + T(400, 480, 'air flows past in a tube', 's'))
put(U4, 'term.29', title('A fish has a gas bag inside') + sc(el(0, 0, 200, 90, '#9fb4c8') + poly([(-190, 0), (-270, -70), (-270, 70)], '#9fb4c8') + poly([(-20, -86), (40, -150), (80, -80)], '#7a8fa8') + el(-10, 18, 90, 30, '#f4f9fd') + circ(120, -18, 14, '#fff') + dot(124, -18, 6) + path('M150,20 Q170,30 190,20', 'none'), 440, 300) + T(450, 400, 'swim bladder', 's').replace('450', '430').replace('400', '470') + thin(430, 440, 430, 420, INK, 3) if False else
    title('A fish has a gas bag inside') + rect(0, 0, 800, 600, WATER, 0).replace('class="o"', 'class="o" style="stroke:none;opacity:.35"') + sc(el(0, 0, 200, 90, '#9fb4c8') + poly([(-190, 0), (-270, -70), (-270, 70)], '#9fb4c8') + poly([(-20, -86), (40, -150), (80, -80)], '#7a8fa8') + el(-10, 18, 100, 30, '#f4f9fd') + circ(120, -18, 14, '#fff') + dot(124, -18, 6), 460, 300) + T(450, 470, 'swim bladder: a bag of gas', 's') + arr(450, 450, 450, 355, INK, 3))
put(U4, 'term.30', title('A balloon floats to the ceiling') + rect(0, 70, 800, 40, '#c9ced8', 0) + ground(540, '#c9b17a') + sc(el(0, 0, 70, 90, '#e8593b') + poly([(0, 88), (-12, 108), (12, 108)], '#c9402a'), 400, 190) + wl([(400, 300), (380, 360), (420, 420), (390, 480), (410, 520)], INK, 3) + T(400, 580, 'string trails below', 's') + el(0, 0, 0, 0, 'none'))
put(U4, 'term.31', title('Ballast tanks fill with water') + rect(0, 0, 800, 600, WATER, 0).replace('class="o"', 'class="o" style="stroke:none;opacity:.4"') + sc(el(0, 0, 250, 70, '#8a8a99') + rect(-30, -110, 60, 50, '#8a8a99', 10) + tube('M0,-110 L0,-150 L30,-150', 8, '#5a5a66') + el(-140, 6, 70, 36, WATER) + el(140, 6, 70, 36, '#f4f9fd') + circ(-60, 0, 14, '#fff') + circ(10, 0, 14, '#fff') + circ(80, 0, 14, '#fff'), 400, 330) + T(260, 440, 'tank: water', 's') + T(540, 440, 'tank: air', 's') + T(400, 560, 'more water in, it sinks', 's'))
put(U4, 'term.32', title('A parachute slows the capsule') + f'<path class="o" d="M230,230 Q400,60 570,230 Q500,200 400,240 Q300,200 230,230Z" fill="#f6c744"/>' + ''.join(thin(x, 232 + abs(x - 400) // 60, 400, 370, INK, 3) for x in (250, 325, 400, 475, 550)) + sc(poly([(-30, 0), (30, 0), (46, 90), (-46, 90)], '#8a8a99') + circ(0, 40, 14, '#bfe3f5'), 400, 370) + arr(400, 480, 400, 560, INK, 6))
put(U4, 'expl.1', title('Air pushes back on a flying ball') + circ(300, 300, 36, RED) + wl(sine(264, 300, 72, 0, 1), RED, 0) + arr(350, 300, 640, 300, INK, 7) + arr(260, 300, 170, 300, ORG, 7).replace('x1="260"', 'x1="260"') + T(210, 270, 'air resistance', 's', 'middle') + T(500, 270, 'motion', 's'))
put(U4, 'expl.2', title('Same paper, different shape') + sc(poly([(-110, -10), (110, -10), (140, 20), (-80, 20)], '#fff') + thin(-110, -10, -80, 20, INK, 3), 210, 260) + ''.join(arr(120 + k * 40, 330, 120 + k * 40, 290, RED, 3) for k in range(6)) + sc(poly([(-40, -30), (0, -46), (40, -26), (46, 10), (10, 30), (-34, 20)], '#fff') + thin(-20, -20, 6, 10, INK, 2) + thin(10, -30, 30, 6, INK, 2), 590, 270) + ''.join(arr(560 + k * 30, 330, 560 + k * 30, 305, RED, 3) for k in range(2)) + T(210, 440, 'flat: many arrows', 's') + T(590, 440, 'crumpled: few arrows', 's') + arr(210, 180, 210, 205, INK, 4) + arr(590, 180, 590, 205, INK, 4))
put(U4, 'expl.8', title('Water holds the bottle up a little') + rect(40, 70, 320, 12, '#7a5230', 4) + rect(440, 70, 320, 12, '#7a5230', 4) + wl([(200, 82)] + [(200 + (14 if k % 2 else -14), 82 + k * 18) for k in range(1, 15)] + [(200, 350)], '#e8b84a', 5) + sc(rect(-26, 0, 52, 120, '#f4eee0', 10) + rect(-26, 70, 52, 50, '#e6cf93', 8), 200, 350) + wl([(600, 82)] + [(600 + (14 if k % 2 else -14), 82 + k * 18) for k in range(1, 9)] + [(600, 240)], '#e8b84a', 5) + glass(500, 250, 200, 280, .8, contents=sc(rect(-26, 0, 52, 120, '#f4eee0', 10) + rect(-26, 70, 52, 50, '#e6cf93', 8), 600, 250 + 0)) + arr(650, 380, 650, 300, GREEN, 6) + T(650, 560, 'upthrust', 's') + T(200, 540, 'in air', 's') + T(600, 590, 'in water', 's').replace('590', '600'))
put(U4, 'expl.11', title('Float or sink') + glass(60, 140, 300, 360, .8, contents=rect(150, 152, 120, 120, '#d9a65a', 10)) + arr(310, 270, 310, 200, GREEN, 6) + arr(110, 190, 110, 262, INK, 6) + T(310, 300, 'up', 's') + T(110, 300, 'down', 's')
    + glass(440, 140, 300, 360, .8, contents=circ(590, 450, 34, GREY)) + arr(680, 470, 680, 420, GREEN, 5) + arr(500, 420, 500, 520, INK, 8) + T(680, 395, 'up (short)', 's') + T(500, 405, 'down (long)', 's') + T(210, 560, 'wood: up = down', 's') + T(590, 590, 'stone: down > up', 's'))
put(U4, 'expl.12', title('Same foil, two shapes') + glass(30, 150, 230, 330, .8, contents=circ(145, 440, 28, '#c9ced8')) + glass(290, 150, 230, 330, .8, contents='') + boat(405, 200, 110, 30, '#c9ced8') + sc(poly([(-250, 0), (250, 0), (190, 90), (-190, 90)], '#4a5a7a') + rect(-180, 14, 360, 62, '#f4f9fd', 10) + rect(-250, -4, 500, 10, '#c9ced8', 3), 650, 300, .4) + T(145, 540, 'ball: sinks', 's') + T(405, 540, 'boat: floats', 's') + T(650, 400, 'thin shell,', 's') + T(650, 426, 'big air space', 's'))
put(U4, 'expl.13', title('Salt water holds a grape up') + glass(40, 150, 280, 330, .8, contents=circ(180, 454, 24, '#7a3f8a')) + glass(400, 150, 280, 330, .8, water='#cfe8f8', contents=circ(540, 222, 24, '#7a3f8a')) + path('M700,480 Q730,410 760,480Z', '#fff') + T(180, 540, 'plain water: sinks', 's') + T(540, 540, 'salt water: floats', 's'))
put(U4, 'expl.16', title('Three shapes, three jobs') + rect(0, 330, 800, 270, '#4aa3df', 0) + wl(sine(0, 330, 800, 6, 80, 0, 4), '#1f2440', 5) + boat(150, 322, 230, 26, '#e8593b') + boat(430, 312, 190, 48, '#a9794a') + f'<path class="o" d="M630,316 Q700,376 770,316Z" fill="#c9a96a"/>' + T(150, 470, 'long and narrow', 's') + T(150, 500, 'fast', 't') + T(430, 470, 'wide and deep', 's') + T(430, 500, 'carries much', 't') + T(700, 470, 'round bowl', 's') + T(700, 500, 'turns easily', 't'))
put(U4, 'expl.17', title('Incense smoke: smooth then curls') + rect(390, 440, 20, 110, '#a9794a', 4) + circ(400, 436, 8, RED) + smoke(400, 440, 100) + T(560, 470, 'straight line', 's') + T(560, 200, 'curls?', 't'))

# @@MORE@@

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
