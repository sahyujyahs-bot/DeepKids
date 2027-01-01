"""The pictures of sci.electricity.electrical-safety.L2. python3 app/build/drawings_py/rw_electrical_safety_l2.py <out dir> writes
<key>.svg; render with render_svg.js and add with app/build/add_drawing.py. Everywhere: red arrow = electricity going the
dangerous way, orange arrow = electricity in its proper way, blue = water."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g
from l45_h4 import rect, path, thin, tube, drop, ground
from l5_two_strands import big
O = sys.argv[1]
RED, ORG, BLUE, GRN, COP, SKIN, STEEL, WOOD = '#d7301f', '#f08a00', '#6db9ea', '#2f9e44', '#d9822b', '#a8693f', '#c9ced8', '#c99552'
def save(key, *b): open(f'{O}/{key}.svg', 'w').write(wrap(''.join(b)))
def t(x, y, s, n=28, c=INK, a='middle'): return big(x, y, s, n, c, a)
def arr(x1, y1, x2, y2, c=ORG, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6; p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); e = (x2 - h * .7 * math.cos(a), y2 - h * .7 * math.sin(a))
    return f'<line x1="{x1}" y1="{y1}" x2="{e[0]:.0f}" y2="{e[1]:.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2},{y2} {p(.5)[0]:.0f},{p(.5)[1]:.0f} {p(-.5)[0]:.0f},{p(-.5)[1]:.0f}" fill="{c}"/>'
def run(pts, c=RED, w=8): return ''.join(arr(*pts[i], *pts[i + 1], c, w) for i in range(len(pts) - 1))
def cross(x, y, r=30): return circ(x, y, r, RED) + ''.join(thin(x - r * .45, y - d * r * .45, x + r * .45, y + d * r * .45, '#fff', r * .26) for d in (1, -1))
def tick(x, y, r=30): return circ(x, y, r, GRN) + path(f'M{x-r*.45},{y} L{x-r*.1},{y+r*.4} L{x+r*.5},{y-r*.4}', w=r * .26, col='#fff')
def limb(pts, c, w=24): return tube('M' + ' L'.join(f'{x},{y}' for x, y in pts), w, c)
def person(x, y, s=1, shirt='#f08a3c', la=None, ra=None, hair='bun', big_=False, lean=0, mouth='smile', legs='#5a4a8a'):
    """feet at (x, y); la, ra: the points of each arm after the shoulder (hands last), in the person's own units; 300 high at s=1"""
    la, ra = la or [(-52, -130), (-56, -85)], ra or [(52, -130), (56, -85)]
    b = limb([(-18, -90), (-20, -8)], legs, 26) + limb([(18, -90), (20, -8)], legs, 26) + el(-24, -4, 20, 9, INK) + el(24, -4, 20, 9, INK)
    b += path('M-36,-190 Q0,-206 36,-190 L44,-80 L-44,-80Z', shirt)
    for a, k in ((la, -1), (ra, 1)):
        m = [(k * 32, -176)] + a; b += limb(m, SKIN, 18) + limb([m[0], ((m[0][0] + m[1][0]) / 2, (m[0][1] + m[1][1]) / 2)], shirt, 22) + circ(*a[-1], 13, SKIN)
    if hair == 'bun': b += circ(0, -292, 16, '#2b2230')
    if hair == 'long': b += path('M-44,-240 Q-52,-170 -36,-160 L36,-160 Q52,-170 44,-240Z', '#2b2230')
    b += circ(0, -236, 42, SKIN) + path('M-43,-240 C-44,-296 44,-296 43,-240 C20,-262 -20,-262 -43,-240Z', '#2b2230')
    b += dot(-15, -232, 5) + dot(15, -232, 5) + (path('M-13,-214 Q0,-202 13,-214', w=4) if mouth == 'smile' else el(0, -211, 9, 11, '#7a1f1f'))
    return g(b, x, y, s, lean)
def socket(x, y, s=1, holes=True, sw=False):
    b = rect(-62, -62, 124 + (70 if sw else 0), 124, '#fffdf7', 14) + circ(0, 0, 44, '#eceff4') + dot(0, -20, 12) + dot(-19, 14, 9) + dot(19, 14, 9)
    return g(b + (rect(74, -34, 40, 68, '#fff', 6) + rect(80, -28, 28, 28, '#dfe4ec', 4) if sw else ''), x, y, s)
def switch(x, y, s=1, on=True): return g(rect(-48, -62, 96, 124, '#fffdf7', 12) + rect(-24, -38, 48, 76, '#dfe4ec', 7) + rect(-18, -32 if on else 0, 36, 32, '#fff', 5), x, y, s)
def plug(x, y, s=1, rot=0, wire=True): # pins up
    return g((tube('M0,70 C0,130 40,140 30,190', 10, '#3c4250') if wire else '') + ''.join(rect(a, -b, 16, b, '#e0b04a', 4) for a, b in ((-38, 52), (22, 52), (-9, 74))) + rect(-58, 0, 116, 74, '#fffdf7', 16), x, y, s, rot)
def battery(x, y, s=1, rot=0): return g(rect(-90, -28, 172, 56, '#2f6fb5', 8) + rect(40, -28, 42, 56, COP, 8) + rect(82, -12, 14, 24, STEEL, 3) + big(-40, 11, '1.5 V', 30, '#fff') + big(61, 12, '+', 34, '#fff'), x, y, s, rot)
def glass(x, y, s=1, lv=.5, rot=0, col=STEEL, w=True): # foot at x,y
    return g((path('M-36,-100 L36,-100 L28,0 L-28,0Z', '#eef3fa') + (f'<path d="M{-28-8*lv:.0f},{-100*lv:.0f} L{28+8*lv:.0f},{-100*lv:.0f} L26,-3 L-26,-3Z" fill="{BLUE}"/>' if w else '') + path('M-36,-100 L36,-100 L28,0 L-28,0Z')), x, y, s, rot)
def steelglass(x, y, s=1, rot=0): return g(path('M-36,-100 L36,-100 L28,0 L-28,0Z', STEEL) + el(0, -100, 36, 9, '#e8ebf1'), x, y, s, rot)
def puddle(x, y, rx, ry): return path(f'M{x-rx},{y} C{x-rx},{y-ry*1.2} {x-rx*.3},{y-ry*.7} {x},{y-ry} C{x+rx*.5},{y-ry*1.3} {x+rx},{y-ry*.6} {x+rx},{y} C{x+rx},{y+ry} {x+rx*.3},{y+ry*.8} {x},{y+ry} C{x-rx*.5},{y+ry*1.2} {x-rx},{y+ry*.8} {x-rx},{y}Z', BLUE)
def board(x, y, s=1, n=4, paper=False):
    b = (rect(-150, -60, 300, 120, '#fffdf7', 4) if paper else '') + rect(-128, -38, 256, 76, '#fff' if paper else '#474e5e', 10)
    for i in range(n): cx = -96 + i * 64; b += rect(cx - 25, -25, 50, 50, '#fffdf7', 8) + dot(cx, -9, 5) + dot(cx - 9, 8, 4) + dot(cx + 9, 8, 4)
    return g(b, x, y, s)
def hand(x, y, s=1, rot=0, f=SKIN, wet=0, o=True, sleeve=None): # palm, fingers up, wrist at the bottom; a print with o=False
    fs = [(-44, -40, -52, -104), (-16, -52, -20, -130), (13, -52, 17, -128), (40, -42, 52, -100)]; b = ''
    if o:
        b += limb([(0, 30), (0, 110)], f, 52) + limb([(44, 24), (88, -26)], f, 24) + ''.join(limb([(a, c), (d, e)], f, 22) for a, c, d, e in fs)
        b += f'<path d="M-56,-46 Q0,-66 54,-46 L54,30 Q40,62 0,62 Q-46,62 -56,20Z" fill="{f}" stroke="{INK}" stroke-width="4"/>' + ''.join(f'<line x1="{a}" y1="{c+8}" x2="{(a*2+d)/3}" y2="{(c*2+e)/3}" stroke="{f}" stroke-width="21"/>' for a, c, d, e in fs) + f'<line x1="36" y1="30" x2="56" y2="10" stroke="{f}" stroke-width="22"/>' + f'<line x1="0" y1="46" x2="0" y2="76" stroke="{f}" stroke-width="50"/>'
        if sleeve: b += rect(-38, 84, 76, 44, sleeve, 8)
    else:
        b = ''.join(f'<ellipse cx="{d}" cy="{e}" rx="13" ry="19" fill="{f}"/>' for i, (_, _, d, e) in enumerate(fs + [(0, 0, 84, -24)]) if i < wet) + (f'<ellipse cx="0" cy="8" rx="44" ry="42" fill="{f}"/>' if wet == 5 else '')
    return g(b, x, y, s, rot)
def news(x, y, w, h, name=''): return rect(x, y, w, h, '#efe9da', 3) + ''.join(thin(x + 14, a, x + w - 14, a, '#cfc7b4', 4) for a in range(int(y + 22), int(y + h - 8), 18)) + (rect(x + 10, y + 8, w - 20, 38, '#fff', 4) + t(x + w / 2, y + 36, name, 25) if name else '')
def towel(x, y, w=170, h=110): return rect(x, y, w, h, '#e96f8a', 12) + ''.join(thin(x + 8, y + h * k, x + w - 8, y + h * k, '#fff', 7) for k in (.25, .75)) + thin(x + 6, y + h * .52, x + w - 6, y + h * .52, '#b8405d', 4)
def bowl(x, y, s=1): return g(path('M-110,0 Q-90,90 0,90 Q90,90 110,0Z', STEEL) + el(0, 0, 110, 24, BLUE), x, y, s)
def pencil(x, y, rot=-20, s=1): return g(rect(-80, -10, 130, 20, '#f2b233', 2) + poly([(50, -10), (84, 0), (50, 10)], '#f6dcb0') + rect(-98, -10, 20, 20, '#e96f8a', 4), x, y, s, rot)
def crow(x, y, s=1, f='#3a3d4d'): # feet at x,y
    return g(line([(-8, -24), (-8, 0)], 5) + line([(10, -24), (10, 0)], 5) + poly([(-52, -44), (-118, -18), (-108, -38), (-46, -66)], f) + el(0, -52, 62, 32, f, -14) + circ(52, -88, 24, f) + poly([(72, -96), (112, -84), (72, -78)], '#22242e') + dot(58, -92, 4, '#fff') + path('M-40,-60 Q0,-30 30,-52', w=4), x, y, s)
def kite(x, y, s=1, c='#e8483a'): return g(poly([(0, -60), (48, 0), (0, 60), (-48, 0)], c) + thin(0, -60, 0, 60) + path('M-48,0 Q0,-34 48,0', w=3) + poly([(-12, 60), (12, 60), (0, 80)], '#f2c14e'), x, y, s, 12)
def ladder(x1, y1, x2, y2, n=7, w=44, c='#b9bfca'):
    a = math.atan2(y2 - y1, x2 - x1) + math.pi / 2; dx, dy = w / 2 * math.cos(a), w / 2 * math.sin(a); b = ''
    for i in range(1, n + 1): k = i / (n + 1); cx, cy = x1 + (x2 - x1) * k, y1 + (y2 - y1) * k; b += line([(cx - dx, cy - dy), (cx + dx, cy + dy)], 6, f'stroke="{c}"')
    return line([(x1 - dx, y1 - dy), (x2 - dx, y2 - dy)], 8, f'stroke="{c}"') + line([(x1 + dx, y1 + dy), (x2 + dx, y2 + dy)], 8, f'stroke="{c}"') + b
def fan(x, y, s=1): return g(line([(0, -60), (0, 0)], 8) + el(-90, 6, 74, 15, '#c9a06a') + el(90, 6, 74, 15, '#c9a06a') + circ(0, 4, 26, STEEL), x, y, s)
def bulb(x, y, s=1): return g(''.join(thin(math.cos(a) * 66, -40 + math.sin(a) * 66, math.cos(a) * 88, -40 + math.sin(a) * 88, '#f2a516', 7) for a in [math.pi * k / 6 for k in range(5, 14)]) + circ(0, -40, 50, '#ffe066') + rect(-22, 4, 44, 36, STEEL, 5) + path('M-16,4 L-10,-36 L0,-20 L10,-36 L16,4', w=3), x, y, s)
def phone(x, y, s=1): return g(rect(-32, -58, 64, 116, '#2b3040', 10) + rect(-25, -46, 50, 86, '#9ad0f0', 4), x, y, s)
def lamp(x, y, s=1): return g(line([(0, 0), (-20, -70), (30, -120)], 8) + poly([(10, -140), (60, -110), (40, -76), (-6, -104)], '#f2c14e') + el(0, 0, 40, 10, '#474e5e'), x, y, s)
def mixer(x, y, s=1): return g(path('M-52,-20 L52,-20 L64,60 L-64,60Z', '#e96f8a') + path('M-36,-130 L36,-130 L28,-20 L-28,-20Z', '#dbe8f2') + rect(-38, -148, 76, 18, '#474e5e') + circ(0, 22, 14, '#fff'), x, y, s)
def torch(x, y, s=1, rot=0): return g(rect(-100, -20, 120, 40, '#2f6fb5', 8) + poly([(20, -20), (54, -36), (54, 36), (20, 20)], '#2f6fb5') + rect(54, -36, 12, 72, '#ffe066', 4) + rect(-50, -28, 30, 10, RED, 4), x, y, s, rot)
def doll(x, y, s=1): return g(el(0, 10, 42, 50, '#b98552') + circ(-36, -72, 16, '#b98552') + circ(36, -72, 16, '#b98552') + circ(0, -56, 42, '#c9935f') + dot(-14, -62, 5) + dot(14, -62, 5) + el(0, -44, 10, 7, INK) + el(-44, 8, 14, 24, '#b98552', 30) + el(44, 8, 14, 24, '#b98552', -30) + el(-24, 58, 18, 16, '#b98552') + el(24, 58, 18, 16, '#b98552'), x, y, s)
def dupatta(x, y, w=300): return tube(f'M{x},{y} C{x+w*.25},{y-50} {x+w*.35},{y+50} {x+w*.55},{y} S{x+w*.85},{y-40} {x+w},{y}', 26, '#e96f8a')
def button(x, y, c, r=20): return circ(x, y, r, c) + ''.join(dot(x + a, y + b, 3.4) for a in (-6, 6) for b in (-6, 6))
def dice(x, y, s=1, rot=0): return g(rect(-34, -34, 68, 68, '#fff', 12) + ''.join(dot(a, b, 6) for a in (-16, 16) for b in (-16, 0, 16)), x, y, s, rot)
def scissors(x, y, s=1, rot=0): return g(poly([(0, 0), (110, -22), (112, -14)], STEEL) + poly([(0, 0), (110, 22), (112, 14)], STEEL) + ''.join(f'<ellipse cx="-34" cy="{k*24}" rx="28" ry="17" fill="none" stroke="{RED}" stroke-width="11"/>' for k in (-1, 1)) + dot(6, 0, 6), x, y, s, rot)
def mbox(x, y, s=1, off=False): return g(rect(-100, -60, 200, 120, STEEL, 10) + rect(-84, -40, 168, 80, '#fffdf7', 4) + rect(-76, -30, 48, 60, '#474e5e', 4) + rect(-64, 2 if off else -24, 24, 24, RED, 3) + ''.join(rect(-16 + i * 24, -24, 18, 48, '#474e5e', 3) + rect(-12 + i * 24, -18, 10, 14, '#fff', 2) for i in range(4)), x, y, s)
def door(x, y, w=120, h=250): return rect(x, y - h, w, h, WOOD, 4) + rect(x + 16, y - h + 20, w - 32, h * .35, '#b27f3f', 3) + circ(x + w - 18, y - h * .45, 7, '#f2c14e')
def soil(y): return ground(y, '#b98f5a')
def house(x, y, w, h, fl=2):
    b = rect(x, y - h, w, h, '#f6d9a8', 3) + rect(x - 10, y - h - 14, w + 20, 16, '#c4643a', 3)
    for i in range(fl):
        yy = y - h + 26 + i * h / fl
        b += ''.join(rect(x + w * k - 24, yy, 48, 54, BLUE, 3) for k in ((.25, .75) if i < fl - 1 else (.75,)))
    return b + rect(x + w * .25 - 24, y - 84, 48, 84, WOOD, 3) + thin(x, y - h / fl, x + w, y - h / fl)
def pole(x, y, h, w=150): return rect(x - 8, y - h, 16, h, '#8d8f98', 3) + rect(x - w / 2, y - h + 14, w, 12, '#8d8f98', 3)
def sparks(x, y, r=30, c='#ffb400'): return ''.join(path(f'M{x+math.cos(a)*r:.0f},{y+math.sin(a)*r:.0f} l{math.cos(a+.5)*r*.5:.0f},{math.sin(a+.5)*r*.5:.0f} l{math.cos(a-.5)*r*.5:.0f},{math.sin(a-.5)*r*.5:.0f} l{math.cos(a+.3)*r*.4:.0f},{math.sin(a+.3)*r*.4:.0f}', w=6, col=c) for a in [k * math.pi / 3.5 for k in range(7)])
def towel_hand(x, y, s=1): return g(hand(0, 0, 1) + path('M-96,-60 Q-20,-96 0,-50 Q40,-20 100,-50 L110,60 Q0,110 -104,56Z', '#e96f8a') + thin(-90, -24, 100, -10, '#fff', 7) + thin(-94, 34, 104, 34, '#fff', 7), x, y, s)
def frock_wipe(x, y, s=1): return g(path('M-90,-130 Q0,-160 90,-130 L120,130 L-120,130Z', '#f08a3c') + hand(20, 10, .8, -70) + arr(-70, -60, -70, 50, INK, 6) + arr(-48, 50, -48, -60, INK, 6), x, y, s)

# ---- the opening and card 0
save('hook', line([(400, 90), (400, 560)], 3), t(200, 70, 'a small battery', 32), t(600, 70, 'the wall socket', 32), hand(190, 410, 1.5), battery(190, 400, 1.0), socket(600, 290, 1.9), cross(600, 490, 42), tick(60, 490, 36))
def track(cx, gap=False):
    b = ''
    for k in range(24):
        a = k * math.pi / 12
        if gap and k in (2, 3, 4): continue
        b += g(rect(-7, -30, 14, 60, WOOD, 2), cx + 145 * math.cos(a), 330 + 145 * math.sin(a), 1, math.degrees(a) + 90)
    arc = lambda r: f'<circle cx="{cx}" cy="330" r="{r}" fill="none" stroke="#6b7180" stroke-width="7"' + (f' stroke-dasharray="{r*2*math.pi*300/360:.0f} 999" transform="rotate(75 {cx} 330)"' if gap else '') + '/>'
    return b + arc(132) + arc(158)
def train(x, y, rot=0): return g(rect(-52, -46, 76, 40, RED, 6) + rect(-52, -80, 34, 36, '#2f6fb5', 4) + rect(2, -66, 14, 22, INK, 2) + circ(-34, -4, 12, '#474e5e') + circ(6, -4, 12, '#474e5e'), x, y, 1, rot)
save('expl.0', t(200, 70, 'a full way round', 32), t(600, 70, 'a piece is missing', 32), track(200), train(214, 190), arr(290, 150, 345, 215), track(600, True), train(606, 190), cross(728, 430, 30), t(200, 545, 'The train goes round.', 28), t(600, 545, 'The train has to stop.', 28))
W = [(250, 430), (130, 430), (130, 210), (350, 210)]
save('expl.0.0', line([(300, 450), (120, 450), (120, 200), (372, 200)], 9, 'stroke="#474e5e"'), line([(500, 450), (680, 450), (680, 200), (428, 200)], 9, 'stroke="#474e5e"'), bulb(400, 190, 1.05), battery(400, 450, 1.1), arr(560, 424, 655, 424), arr(652, 400, 652, 250), arr(640, 226, 500, 226), arr(300, 226, 160, 226), arr(148, 250, 148, 400), arr(150, 424, 280, 424), t(400, 535, 'battery', 30), t(540, 150, 'bulb', 30))
save('expl.0.1', socket(140, 400, 1.3), t(140, 530, 'socket', 30), fan(590, 250, 1.15), t(590, 340, 'fan', 30), tube('M165,385 C300,385 250,170 420,170 L586,170', 9, RED), tube('M165,425 C400,440 400,210 560,200 L594,200', 9, '#2f6fb5'), rect(98, 366, 92, 78, '#e8edf5', 12), t(144, 414, 'plug', 27), arr(300, 215, 370, 150, ORG), arr(430, 350, 360, 425, ORG), t(260, 140, 'electricity coming', 28), t(560, 440, 'electricity going back', 28))
def street(ppl=False):
    b = soil(430) + line([(155, 330), (155, 430)], 8) + rect(70, 200, 170, 140, '#7fa37a', 8) + ''.join(thin(92 + i * 25, 222, 92 + i * 25, 318, INK, 4) for i in range(6)) + t(155, 180, 'electricity box', 26)
    return b + tube('M240,240 C380,290 430,250 520,250', 8, RED) + tube('M200,340 L200,505', 8, '#2f9e44') + ''.join(thin(180 - i * 0 + i * 8, 505 + i * 12, 220 - i * 8, 505 + i * 12, '#1d6b2c', 6) for i in range(3))
save('expl.0.2', street(), house(520, 430, 220, 220), arr(330, 232, 430, 232), t(375, 215, 'to the home', 25), run([(620, 480), (430, 490), (245, 490)], ORG), t(470, 550, 'back through the ground', 27), t(345, 390, 'this wire goes into', 23), t(345, 417, 'the ground', 23))
# ---- card 1
tower = ''.join(rect(160, 520 - (i + 1) * 2.9, 15, 2.9, '#2f6fb5' if i % 2 else COP, 0, 'style="stroke-width:.5"') for i in range(150))
save('expl.1.1', soil(520), tower, house(330, 520, 260, 376), arr(95, 300, 95, 88, INK, 4), arr(95, 300, 95, 516, INK, 4), t(200, 62, '150 small batteries', 27), t(44, 270, '7 and', 24), t(44, 300, 'a half', 24), t(44, 330, 'metres', 24), person(700, 520, .28), t(700, 420, 'you', 26), t(460, 570, 'a house with two floors', 27, '#fff'))
save('expl.1.2', circ(210, 260, 72, STEEL), circ(210, 260, 58, '#e8ebf1'), t(210, 273, '+', 46), t(210, 385, 'a button battery', 28), t(210, 418, '(drawn big)', 25), circ(590, 250, 130, SKIN), dot(545, 220, 10), dot(635, 220, 10), el(590, 300, 36, 28, '#7a1f1f'), path('M460,240 C456,90 724,90 720,240 C670,180 510,180 460,240Z', '#2b2230'), arr(300, 290, 530, 302, INK, 8), cross(410, 296, 40), t(590, 440, 'never in the mouth', 30), t(400, 530, 'If it is swallowed: to the hospital at once', 31, RED))
# ---- card 2
def spoon(x, y): return g(el(0, -50, 24, 36, STEEL) + rect(-6, -18, 12, 110, STEEL, 5), x, y)
def nail(x, y): return g(rect(-22, -60, 44, 12, '#8d939f', 3) + poly([(-8, -48), (8, -48), (2, 70), (-2, 70)], '#8d939f'), x, y)
save('expl.2.1', line([(400, 90), (400, 570)], 3), t(200, 50, 'electricity goes', 29), t(200, 84, 'through easily', 29, GRN), t(600, 50, "electricity can't go", 29), t(600, 84, 'through easily', 29, RED), *[tube(f'M50,{180+i*14} C90,{150+i*14} 120,{220+i*14} 165,{180+i*14}', 5, COP) for i in range(3)], t(110, 290, 'copper wire', 25), spoon(290, 180), t(290, 310, 'steel spoon', 25), nail(110, 410), t(110, 530, 'iron nail', 25), glass(290, 480, 1.1), t(290, 530, 'salty water', 25), rect(430, 170, 150, 44, '#9ad0f0', 4), *[thin(442 + i * 18, 170, 442 + i * 18, 186, INK, 3) for i in range(8)], t(505, 290, 'plastic ruler', 25), circ(700, 190, 48, '#e8483a'), t(700, 290, 'rubber ball', 25), glass(505, 480, 1.1, w=False), t(505, 530, 'glass', 25), g(rect(-70, -12, 140, 24, WOOD, 6) + thin(-50, 0, 40, -2, '#8a5f2c'), 700, 430, 1, -40), t(700, 530, 'dry wood', 25))
save('expl.2.2', tube('M-20,330 L330,330', 46, '#3f7fd0'), tube('M470,330 L820,330', 46, '#3f7fd0'), *[thin(320, 314 + i * 10, 480, 314 + i * 10, COP, 8) for i in range(4)], path('M352,304 l-14,16 l14,14 l-12,24', w=4), path('M448,304 l14,16 l-14,14 l12,24', w=4), t(400, 240, 'the copper shows here', 30), arr(400, 254, 400, 300, INK, 6), t(160, 420, 'plastic', 28), t(650, 420, 'plastic', 28), g(hand(0, 0, .9), 400, 520, .9), cross(540, 490, 34))
# ---- card 3
def shock(): return soil(520) + socket(140, 290, 1.1) + person(430, 520, 1.15, la=[(-110, -160), (-188, -198)], mouth='o') + sparks(212, 292, 26) + run([(236, 272), (330, 312), (424, 330), (424, 470), (424, 575)], RED, 9) + path('M444,352 c-14,-22 -40,-4 -22,18 l22,22 l22,-22 c18,-22 -8,-40 -22,-18Z', '#ff8fa3')
save('expl.3.1', shock(), t(140, 190, 'in at the hand', 28), t(610, 360, 'past the heart', 28), line([(520, 352), (478, 360)], 4), t(600, 560, 'out at the feet', 28, '#fff'), t(630, 200, 'red: electricity', 26, RED), cross(700, 90, 36))
# ---- card 4
def skincut(x, wet):
    f = '#d9a074'; b = f'<path d="M{x},300 ' + ' '.join(f'q15,{-14 if i%2 else 14} 30,0' for i in range(10)) + f' V520 H{x}Z" fill="{f}" stroke="{INK}" stroke-width="4"/>'
    if wet: b += ''.join(drop(x + 40 + i * 55, 286, .95) for i in range(5)) + ''.join(arr(x + 45 + i * 70, 170, x + 45 + i * 70, 440, RED, 11) for i in range(4))
    else: b += ''.join(arr(x + 45 + i * 70, 170, x + 45 + i * 70, 288, RED, 11) for i in range(3)) + arr(x + 255, 170, x + 255, 380, RED, 5)
    return b
save('expl.4.0', t(200, 70, 'dry skin', 34), t(600, 70, 'wet skin', 34), skincut(50, 0), skincut(450, 1), t(200, 490, 'inside the body', 27), t(600, 490, 'inside the body', 27), t(200, 150, 'electricity', 26, RED), t(600, 150, 'electricity', 26, RED), t(200, 560, 'only a little gets in', 28), t(600, 560, 'much more gets in', 28))
save('expl.4.1', rect(-10, 380, 820, 240, '#e6d2ae', 0), puddle(400, 470, 250, 52), glass(250, 470, 1.35, rot=-82, w=False), board(570, 430, 1.25), phone(690, 250, .8), tube('M690,300 C690,350 640,330 610,412', 7, '#fff'), arr(360, 470, 470, 462, '#1f5fa8', 9), t(160, 330, 'spilled water', 28), t(520, 340, 'extension board', 28), cross(400, 130, 48))
save('expl.4.2', t(200, 70, '1. the towel', 32), t(600, 70, '2. the switch', 32), towel_hand(200, 320, 1.4), line([(400, 100), (400, 560)], 3), switch(560, 270, 1.6), limb([(780, 470), (690, 380), (600, 285)], SKIN, 26), tick(690, 520, 36), tick(330, 520, 36))
# ---- card 5
def wirepole(y=190): return pole(40, 520, 400, 110) + line([(-10, y), (810, y)], 6)
save('expl.5.1', soil(520), line([(-10, 190), (810, 190)], 7), crow(190, 188, 1.0), run([(20, 214), (120, 214), (240, 214), (350, 214)], ORG, 7), t(190, 270, 'The electricity', 27), t(190, 302, 'stays in the wire.', 27), ladder(560, 300, 650, 520), person(600, 440, .8, '#3f7fd0', la=[(-60, -210), (-50, -302)], hair='', mouth='o', lean=0), run([(562, 196), (566, 300), (590, 380), (610, 430), (645, 560)], RED, 9), t(330, 430, 'Here it has a way', 27), t(330, 462, 'to the ground.', 27), arr(450, 440, 545, 420, INK, 5), cross(730, 110, 34), tick(50, 110, 34))
save('setup.a1.2', soil(520), line([(-10, 190), (810, 190)], 7), crow(190, 188, 1.0), ladder(560, 300, 650, 520), person(600, 440, .8, '#3f7fd0', la=[(-60, -210), (-50, -302)], hair=''), cross(730, 110, 34), tick(50, 110, 34), circ(390, 340, 46, '#ffd84a'), t(390, 360, '?', 58))
save('expl.5.2', soil(520), line([(-10, 130), (810, 130)], 7), kite(280, 160, 1.15), path('M290,240 C340,340 300,420 350,505', w=4), t(430, 330, 'string', 26), person(610, 520, .95, '#35a79c', hair='', la=[(-56, -130), (-70, -95)]), arr(690, 420, 770, 420, INK, 7), t(600, 190, 'walk away', 29), t(210, 400, 'let go', 29), t(620, 90, 'electric wire', 26))
save('expl.5.3', line([(-10, 150), (810, 150)], 7), line([(-10, 470), (810, 470)], 7), t(110, 125, 'wire 1', 27), t(110, 515, 'wire 2', 27), path('M400,290 C350,250 330,190 360,148 C420,180 470,220 470,290Z', '#8a5a34'), path('M400,320 C350,360 330,430 360,472 C430,440 470,380 470,320Z', '#8a5a34'), el(420, 305, 110, 34, '#9b6a40'), circ(540, 295, 32, '#f3ead8'), poly([(566, 284), (606, 300), (566, 310)], '#e8b23c'), dot(548, 288, 5), poly([(320, 292), (236, 272), (236, 338), (320, 318)], '#7a4d2c'), run([(366, 150), (400, 250), (400, 360), (366, 468)], RED, 9), t(640, 400, 'from one wire', 26, RED), t(640, 432, 'to the other', 26, RED), cross(700, 70, 34))
# ---- card 6
def panel(i, s): return rect(20 + i * 258, 90, 244, 400, '#fffaf0', 14) + circ(50 + i * 258, 70, 30, '#ffd84a') + t(50 + i * 258, 81, str(i + 1), 32) + t(142 + i * 258, 550, s, 28)
save('expl.6.0', panel(0, "don't touch"), panel(1, 'move away'), panel(2, 'call a grown-up'), tube('M40,400 C90,370 110,430 160,400', 12, '#3c4250'), sparks(172, 394, 16), hand(180, 240, .75, 25), cross(70, 190, 28), person(412, 470, .95, '#35a79c', hair=''), arr(350, 200, 292, 200, INK, 8), person(620, 470, .95, '#f08a3c', la=[(-46, -190), (-20, -216)], ra=[(46, -190), (20, -216)], mouth='o'), path('M690,130 h84 v56 h-58 l-22,26 v-26 h-4Z', '#fff'), t(732, 168, 'Help!', 27))
save('expl.6.1', soil(430), rect(-10, 430, 820, 200, '#8d9099', 0), g(pole(0, 0, 300, 110), 90, 440, 1, -14), tube('M30,160 C140,260 90,380 150,470 S200,500 240,500', 7, INK), puddle(200, 500, 110, 26), sparks(246, 496, 16), person(610, 470, .62, '#f08a3c'), person(700, 470, .85, '#8a5bb5', hair='long'), arr(430, 540, 320, 540, INK, 7), arr(430, 540, 570, 540, INK, 7), t(450, 580, 'as long as a bus', 28, '#fff'), rect(330, 300, 220, 84, '#e8483a', 10), *[rect(344 + i * 50, 314, 38, 28, '#dff1fb', 4) for i in range(4)], circ(376, 386, 17, '#474e5e'), circ(506, 386, 17, '#474e5e'), t(440, 280, 'a bus', 25))
def washer(x, y, s=1): return g(rect(-70, -180, 140, 180, '#eef1f6', 8) + circ(0, -80, 44, '#9ad0f0') + circ(0, -80, 32, '#c9e6f7') + rect(-58, -168, 116, 24, STEEL, 4), x, y, s)
save('expl.6.2', soil(500), washer(100, 500), person(250, 500, .95, '#3f7fd0', hair='', la=[(-60, -165), (-106, -170)], mouth='o'), sparks(140, 336, 18), person(455, 500, .75, '#f08a3c', la=[(-40, -190), (-18, -214)], ra=[(40, -190), (18, -214)], mouth='o'), path('M470,190 h150 v60 h-110 l-26,28 v-28 h-14Z', '#fff'), t(545, 230, 'Switch off!', 26), person(660, 500, .95, '#8a5bb5', hair='long', ra=[(56, -210), (40, -284)]), mbox(700, 150, .8, True), t(700, 90, 'main switch', 26), t(370, 560, 'nobody holds him', 28, '#fff'))
# ---- card 7
save('expl.7.0', rect(330, 120, 40, 360, '#fffdf7', 4), t(290, 90, 'plastic', 29), arr(300, 104, 345, 140, INK, 5), path('M330,230 L262,250 L262,360 L330,370Z', '#fffdf7'), limb([(40, 340), (150, 320), (246, 306)], SKIN, 34), t(130, 400, 'finger', 29), rect(430, 200, 130, 20, COP, 4), rect(430, 370, 130, 20, COP, 4), g(rect(0, -8, 150, 16, COP, 4), 440, 380, 1, -74), line([(370, 300), (462, 300)], 10, 'stroke="#c9ced8"'), tube('M560,210 L810,210', 10, RED), tube('M560,380 L810,380', 10, RED), t(620, 300, 'metal inside', 29), t(620, 334, 'the wall', 29), rect(385, 120, 10, 360, '#c9b17a', 0), t(400, 550, 'a switch, cut open and seen from the side', 28))
def cutsock(x, open_):
    b = rect(x, 120, 30, 90, '#fffdf7', 2) + rect(x, 260, 30, 90, '#fffdf7', 2) + rect(x, 400, 30, 60, '#fffdf7', 2) + rect(x + 110, 200, 70, 70, COP, 4) + rect(x + 110, 340, 70, 70, COP, 4)
    return b + (rect(x + 40, 140, 18, 60, GRN, 3) + rect(x + 40, 280, 18, 50, GRN, 3) if open_ else rect(x + 40, 200, 18, 70, GRN, 3) + rect(x + 40, 340, 18, 70, GRN, 3))
save('expl.7.1', line([(400, 90), (400, 560)], 3), t(200, 60, 'one pin: closed', 30), t(600, 60, 'a whole plug: open', 30), cutsock(190, 0), line([(50, 236), (226, 236)], 9, 'stroke="#8d939f"'), circ(44, 236, 13, '#e96f8a'), t(90, 200, 'pin', 27), t(250, 520, 'green: the door', 27, GRN), t(300, 175, 'metal', 25), cutsock(590, 1), rect(430, 200, 84, 210, '#fffdf7', 16), rect(514, 224, 180, 24, '#e0b04a', 4), rect(514, 364, 180, 24, '#e0b04a', 4), t(472, 180, 'plug', 27), t(600, 520, 'the doors have moved up', 26, GRN))
save('expl.7.2', soil(510), door(60, 510, 140, 330), t(130, 160, 'front door', 27), mbox(540, 170, 1.15, True), t(540, 80, 'main switch', 30), person(370, 510, 1.05, '#8a5bb5', hair='long', ra=[(66, -230), (82, -318)]), person(660, 510, .7, '#f08a3c'), t(660, 560, 'the child only looks', 26, '#fff'))
def leak(x, ok):
    b = mbox(x + 72, 200, .6, not ok) + fan(x + 318, 190, .46)
    b += ''.join(arr(x + 135, 130 + i * 16, x + 225, 130 + i * 16, ORG, 5) for i in range(5)) + ''.join(arr(x + 225, 250 + i * 16, x + 135, 250 + i * 16, '#2f6fb5', 5) for i in range(5 if ok else 4))
    return b + t(x + 180, 112, '5 go out', 26) + t(x + 130, 355, f'{5 if ok else 4} come back', 26)
save('expl.7.3', line([(400, 30), (400, 590)], 3), t(200, 60, 'all is well', 30), t(600, 60, 'something is wrong', 30), leak(0, 1), leak(400, 0), t(200, 470, 'It stays on.', 32, GRN), person(718, 500, .8, '#f08a3c', la=[(-40, -190), (-20, -290)], mouth='o'), run([(706, 210), (706, 400), (706, 510)], RED, 7), t(520, 430, '1 goes through', 25, RED), t(520, 460, 'a person', 25, RED), rect(401, 504, 400, 20, '#b98f5a', 0), t(600, 568, 'It turns off.', 32, RED))
def helmet(x, y, s): return g(path('M-48,0 C-48,-60 48,-60 48,0Z', '#f2c14e') + rect(-58, -4, 116, 12, '#f2c14e', 5), x, y, s)
save('expl.8.0', soil(540), pole(520, 540, 480, 260), line([(-10, 76), (810, 76)], 7), person(440, 430, 1, '#2f6fb5', hair='long', la=[(-60, -210), (-76, -270)], ra=[(50, -140), (70, -120)]), helmet(440, 160, .98), circ(364, 158, 20, '#e8483a'), circ(510, 310, 20, '#e8483a'), line([(364, 158), (300, 84)], 9, 'stroke="#f2b233"'), rect(322, 104, 30, 22, '#9ad0f0', 4, 'transform="rotate(48 336 115)"'), rect(400, 424, 130, 12, '#8d8f98'), t(180, 180, 'tester', 28), arr(226, 172, 300, 130, INK, 5), t(180, 300, 'rubber gloves', 28), arr(270, 280, 340, 180, INK, 5), t(190, 420, 'rubber boots', 28), arr(284, 420, 404, 424, INK, 5), t(620, 200, 'helmet', 28), arr(570, 190, 498, 150, INK, 5))
# ---- the Dry Hands Test
def table(y=250): return rect(-10, y, 820, 400, '#f3d9a4', 0)
def qm(x, y): return circ(x, y, 24, '#ffd84a') + t(x, y + 11, '?', 32)
DRY = ['not dried', 'shaken', 'clothes', 'towel']
def drops(x, y): return ''.join(drop(x + a, y + b, .7) for a, b in ((-80, -60), (-96, 10), (100, 10), (104, -80), (-70, 70)))
def four(x, k, s=.62): return [hand(x, 300, s) + drop(x - 40, 210, .8) + drop(x + 30, 200, .8) + drop(x, 250, .8), hand(x, 300, s) + g(drops(0, 0), x, 290, .8), frock_wipe(x, 300, .62), towel_hand(x, 300, .72)][k]
save('setup.e1.0', table(), bowl(180, 250, 1.1), t(180, 210, 'water', 28), towel(530, 210, 210, 120), t(635, 190, 'dry towel', 28), *[news(70 + i * 168, 400, 156, 160, s) for i, s in enumerate(DRY)], pencil(420, 320, -12))
save('setup.e1.1', *[rect(14 + i * 196, 100, 184, 400, '#fffaf0', 12) + four(106 + i * 196, i) + t(106 + i * 196, 545, s, 29) + qm(106 + i * 196, 450) for i, s in enumerate(DRY)])
save('setup.e1.2', line([(400, 90), (400, 560)], 3), t(200, 60, 'in the water: 1, 2, 3', 28), t(600, 60, 'on the paper: 1, 2, 3', 28), limb([(200, 125), (200, 200)], SKIN, 52), hand(200, 260, 1, 180), rect(162, 92, 76, 56, '#f08a3c', 8), bowl(200, 400, 1.3), path('M90,410 Q200,440 310,410', w=4, col='#fff'), news(450, 130, 300, 400, 'not dried'), hand(600, 390, 1.15, sleeve='#f08a3c'))
save('setup.e1.3', hand(400, 340, 1.7, 8, sleeve='#f08a3c'), drops(400, 300), *[drop(a, b, 1.1) for a, b in ((230, 190), (200, 330), (590, 200), (610, 380), (560, 110), (270, 110))], path('M250,420 q-34,-60 0,-120', w=6), path('M560,440 q34,-60 0,-120', w=6), t(400, 62, 'shake five times', 32))
save('setup.e1.4', frock_wipe(400, 320, 1.55), t(400, 62, 'front and back, and count to 10', 32))
save('setup.e1.5', towel_hand(400, 290, 1.7), t(400, 575, 'between the fingers too, and count to 10', 30))
save('setup.e1.6', *[news(20 + i * 194, 130, 180, 250, s) + qm(110 + i * 194, 290) for i, s in enumerate(DRY)], table(470), person(400, 640, .85), t(400, 70, 'How many wet fingerprints on each?', 32))
# ---- the Spill Test
def tiles(): return rect(0, 0, 800, 600, '#e3eaf0', 0) + ''.join(thin(a, 0, a, 600, '#c8d3dc', 3) for a in range(100, 800, 140)) + ''.join(thin(0, a, 800, a, '#c8d3dc', 3) for a in range(90, 600, 140))
save('setup.e2.1', tiles(), glass(200, 420, 2.2), t(200, 490, 'half full', 30), arr(300, 390, 640, 390, INK, 7), t(470, 360, 'how far?', 32), qm(700, 390))
def span(x, y, w=170): # a hand spread wide from above: the thumb's tip at x, the little finger's tip at x + w
    f = SKIN; c = x + w / 2; tips = [(x + 10, y), (x + w * .3, y - 74), (x + w * .5, y - 90), (x + w * .7, y - 74), (x + w - 10, y)]
    b = limb([(c, y + 60), (c, y + 130)], f, 44) + ''.join(limb([(c + (a - c) * .25, y + 34), (a, e)], f, 18) for a, e in tips) + f'<circle cx="{c}" cy="{y+40}" r="38" fill="{f}"/>'
    return b + ''.join(thin(a, y - 14, a, y + 14, RED, 5) for a in (x, x + w))
save('setup.e2.0', tiles(), steelglass(120, 380, 1.3), board(660, 350, .8, paper=True), span(180, 330), span(350, 330), t(350, 180, 'two hand spans', 30), t(660, 280, 'paper board', 28), t(120, 430, 'glass', 28))
save('setup.e2.2', tiles(), puddle(330, 345, 70, 36), steelglass(150, 345, 1.3, 86), tube('M10,110 L70,240 L120,318', 50, INK), tube('M10,110 L70,240 L120,318', 42, '#f08a3c'), arr(410, 345, 490, 345, INK, 7), qm(520, 300), board(665, 345, .8, paper=True), t(150, 150, 'your elbow', 28), t(330, 440, 'the water runs', 28), t(665, 440, 'flat paper', 28))
save('setup.e2.3', tiles(), puddle(430, 300, 270, 70), steelglass(90, 300, 1.2, -84), span(160, 300), span(330, 300), span(500, 300), *[t(245 + i * 170, 190, str(i + 1), 40) for i in range(3)], t(420, 90, 'one span after the other', 30))
save('setup.e2.4', tiles(), towel(30, 250, 350, 230), puddle(230, 375, 70, 36), steelglass(70, 375, 1.3, 86), board(672, 375, .8, paper=True), t(205, 225, 'towel', 30), t(672, 290, 'paper board', 28), arr(300, 530, 70, 530, INK, 6), arr(300, 530, 555, 530, INK, 6), t(310, 575, 'two hand spans', 28))
save('setup.e2.5', rect(-10, 500, 820, 110, '#e6d2ae', 0), *[rect(x, 330, 240, 18, WOOD, 3) + rect(x + 16, 348, 16, 160, WOOD, 2) + rect(x + 208, 348, 16, 160, WOOD, 2) for x in (40, 520)], glass(160, 330, 1, .6), phone(640, 272, .9), tube('M640,326 C690,300 700,380 764,300', 7, '#474e5e'), socket(764, 240, .5), t(160, 190, 'your drink', 29), t(600, 180, 'the charger', 29), arr(400, 420, 290, 420, INK, 7), arr(400, 420, 510, 420, INK, 7), t(400, 470, 'far apart', 30), tick(400, 100, 38))
# ---- birds, helpers, act-out
save('setup.a1.1', rect(0, 0, 400, 600, '#bfe3f5', 0), line([(-10, 420), (400, 420)], 12), path('M120,420 C120,300 130,260 150,230', w=12, col='#3a3d4d'), path('M250,420 C250,300 240,260 230,230', w=12, col='#3a3d4d'), el(190, 190, 160, 80, '#3a3d4d'), *[path(f'M{x-26},432 Q{x-22},404 {x-4},406 M{x+4},406 Q{x+24},404 {x+26},432 M{x},406 L{x},436', w=9, col='#3a3d4d') for x in (120, 250)], t(200, 500, 'Look at the feet.', 29), rect(440, 90, 320, 420, '#fffdf7', 6), t(600, 140, 'birds I saw', 28), *[thin(500 + i * 32, 180, 500 + i * 32, 250, INK, 6) for i in range(4)], thin(486, 244, 612, 186, INK, 6), line([(460, 420), (740, 420)], 5), crow(600, 418, .8), pencil(690, 540, -30, .8))
def zoom(x, y): return circ(x, y, 105, '#fffdf7') + circ(x - 36, y, 30, '#474e5e') + circ(x + 36, y, 30, '#474e5e') + rect(x - 58, y - 14, 44, 28, '#f6f6f2', 3) + rect(x + 14, y - 14, 44, 28, '#f6f6f2', 3)
save('setup.a2.1', rect(0, 520, 800, 90, '#e6d2ae', 0), socket(600, 180, 1.1), person(240, 520, 1.05, '#8a5bb5', hair='long', ra=[(70, -165), (110, -190)]), torch(366, 314, .6, -24), poly([(400, 292), (540, 130), (560, 250)], '#ffe98a'), person(90, 520, .7, '#f08a3c', la=[(-46, -110), (-14, -96)], ra=[(46, -110), (14, -96)]), zoom(620, 400), line([(612, 212), (612, 296)], 4), t(500, 550, 'plastic doors behind the holes', 27))
save('setup.a2.2', rect(0, 520, 800, 90, '#e6d2ae', 0), door(60, 520, 150, 370), rect(480, 90, 230, 170, STEEL, 10), rect(494, 104, 202, 142, '#dfe4ec', 6), circ(676, 176, 9, '#474e5e'), t(595, 185, 'closed', 28), t(595, 66, 'main switch box', 30), person(330, 520, 1.25, '#2f6fb5', hair='bun', ra=[(66, -170), (92, -214)]), t(500, 566, 'Look from where you stand. It stays closed.', 27))
save('setup.a2.3', rect(60, 60, 680, 480, '#fffdf7', 6), plug(180, 220, 1.05, wire=False), tube('M180,300 C180,380 220,380 210,420', 10, '#3c4250'), socket(400, 260, 1.15), mbox(620, 260, .9), *[thin(a, b, a + 130, b, '#b9bfca', 5) for a in (115, 335, 555) for b in (460, 490)], pencil(700, 540, -40, .9))
save('setup.a3.1', rect(0, 480, 800, 130, '#e6d2ae', 0), socket(560, 260, 1.7), sparks(560, 260, 62), *[path(f'M{x},140 q-22,-26 0,-50 q22,-26 0,-50', w=9, col='#9aa1ad') for x in (510, 560, 610)], person(200, 540, 1.1, '#f08a3c', la=[(-60, -190), (-70, -250)], ra=[(60, -190), (70, -250)], mouth='o'))
save('setup.a3.2', soil(510), washer(560, 510, 1.3), person(300, 510, 1.15, '#3f7fd0', hair='', ra=[(90, -160), (150, -190)], mouth='o'), sparks(480, 290, 24))
save('setup.a3.3', soil(520), line([(-10, 120), (810, 120)], 7), pole(740, 520, 410, 110), kite(480, 150, 1.1), path('M490,230 C460,310 370,330 300,345', w=4), person(220, 520, 1.05, '#35a79c', hair='', ra=[(56, -150), (76, -168)], mouth='o'))
save('setup.a3.4', rect(0, 480, 800, 130, '#e6d2ae', 0), socket(660, 350, 1.0), g(el(-70, 0, 74, 46, '#ffd84a', -10) + circ(50, -60, 52, SKIN) + path('M4,-76 C20,-126 90,-120 100,-76 C70,-96 30,-96 4,-76Z', '#2b2230') + dot(64, -60, 6) + dot(88, -60, 5) + path('M68,-38 Q80,-30 90,-40', w=4) + limb([(-10, 20), (20, 80)], SKIN, 24) + limb([(10, 4), (76, 62)], SKIN, 24) + limb([(-110, 20), (-60, 82), (-120, 86)], SKIN, 26), 270, 420, 1.15), arr(430, 450, 560, 450, INK, 7))
# ---- games
LAD, SNA = {3: 11, 7: 14, 10: 16, 15: 21, 18: 23, 22: 24}, {5: 1, 9: 4, 13: 6, 17: 8, 19: 14, 20: 12}
def sq(n): return 180 + ((n - 1) % 5) * 110, 530 - ((n - 1) // 5) * 110
def snake(a, b):
    (x1, y1), (x2, y2) = sq(a), sq(b); dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L * 24, dx / L * 24; p = lambda k, m: f'{x1+dx*k+nx*m:.0f},{y1+dy*k+ny*m:.0f}'
    return tube(f'M{x1},{y1} C{p(.2,1.6)} {p(.3,1.6)} {p(.5,0)} S{p(.8,-1.6)} {x2},{y2}', 11, '#4caf50') + circ(x1, y1, 15, '#4caf50') + dot(x1 - 5, y1 - 4, 3.5) + dot(x1 + 5, y1 - 4, 3.5)
save('setup.g1.0', *[rect(sq(n)[0] - 55, sq(n)[1] - 55, 110, 110, '#fff3c4' if n in LAD else '#ffd9d2' if n in SNA else '#fff', 2) for n in range(1, 26)], *[ladder(*sq(a), *sq(b), 6, 22, '#c98a45') for a, b in LAD.items()], *[snake(a, b) for a, b in SNA.items()], *[dot(sq(n)[0] - 32, sq(n)[1] - 34, 21, '#fff') + t(sq(n)[0] - 32, sq(n)[1] - 25, str(n), 26) for n in range(1, 26)])
save('setup.g1.1', rect(0, 400, 800, 210, '#c99552', 0), person(130, 560, 1, '#f08a3c', ra=[(70, -130), (116, -118)]), person(670, 560, 1, '#8a5bb5', hair='long', la=[(-70, -130), (-116, -118)]), *[rect(300 + (i % 5) * 40, 350 + (i // 5) * 40, 40, 40, '#fff3c4' if (i * 7) % 5 == 1 else '#fff', 1) for i in range(25)], ladder(320, 530, 360, 410, 4, 18, '#a8692c'), button(360, 410, '#e8483a', 15), button(480, 530, '#2f6fb5', 15), dice(270, 300, .7, 15), path('M230,110 h340 v90 h-250 l-36,34 v-34 h-54Z', '#fff'), t(400, 166, "It's safe, because…", 30))
def cell(i, s, b): x, y = 14 + (i % 3) * 262, 20 + (i // 3) * 290; return rect(x, y, 248, 270, '#ffe9e4', 12) + g(b, x, y) + t(x + 124, y + 252, s, 24)
save('setup.g1.2', cell(0, 'a hairpin', socket(160, 110, 1) + path('M30,100 h104 q12,8 0,16 h-96', w=6)), cell(1, 'pulling the wire', g(plug(0, 0, .8, wire=False), 170, 110, 1, 90) + tube('M120,110 L50,110', 9, '#3c4250') + hand(44, 150, .5, 40)), cell(2, 'after the bath', switch(90, 100, .9) + hand(186, 150, .6, -30) + drop(150, 50, .8) + drop(210, 50, .8)), cell(3, 'phone near the bath', phone(90, 100, 1) + tube('M90,158 C90,200 180,200 190,130', 6, '#fff') + socket(190, 90, .5) + drop(40, 60, .8) + drop(140, 40, .8)), cell(4, 'pulling a friend', person(80, 222, .62, '#3f7fd0', hair='', mouth='o') + person(176, 222, .62, '#f08a3c', la=[(-50, -140), (-104, -120)])), cell(5, 'wire on a wet road', puddle(124, 150, 100, 36) + tube('M20,70 C80,90 60,140 130,146', 8, '#3c4250') + sparks(138, 146, 15)))
# ---- the book, the homework table
def book(words): 
    b = path('M60,120 L400,140 L740,120 L740,500 L400,520 L60,500Z', '#fffdf7') + line([(400, 140), (400, 520)], 4) + towel_hand(220, 270, .9) + tick(340, 180, 26) + socket(590, 270, 1) + line([(450, 250), (560, 262)], 7, 'stroke="#8d939f"') + circ(444, 250, 11, '#e96f8a') + cross(690, 180, 26)
    return b + (t(225, 450, 'First the towel.', 30) + t(570, 450, 'Never poke!', 30) if words else '')
save('setup.p1.0', rect(230, 70, 340, 460, '#3f7fd0', 6), t(400, 170, 'Safe with', 44, '#fff'), t(400, 222, 'electricity', 44, '#fff'), socket(400, 370, 1.1), thin(246, 150, 246, 190, '#fff', 7), thin(246, 410, 246, 450, '#fff', 7), t(104, 300, 'staples on', 26), t(104, 330, 'the fold', 26), arr(150, 268, 232, 186, INK, 5))
save('setup.p1.1', book(0)); save('setup.p1.2', book(1), pencil(560, 540, -30))
def lab(x, y, w, b, s): return rect(x - w / 2, y - 62, w, 124, '#fffdf7', 4) + b + t(x, y + 52, s, 23)
TH = {'lamp': lambda x, y: lab(x, y, 124, lamp(x, y + 18, .5), 'lamp'), 'charger': lambda x, y: lab(x, y, 124, phone(x, y - 14, .55), 'charger'), 'bottle': lambda x, y: lab(x, y, 124, g(rect(-16, -46, 32, 72, BLUE, 8) + rect(-9, -58, 18, 12, '#2f6fb5', 2), x, y, .95), 'bottle'), 'cup': lambda x, y: lab(x, y, 150, glass(x, y + 26, .7, .7), 'paint water'), 'ext': lambda x, y: lab(x, y, 200, board(x, y - 14, .62), 'extension board')}
save('setup.c1.0', rect(40, 130, 440, 360, '#e2bd85', 8), t(260, 320, 'the table from above', 27), TH['lamp'](580, 110), TH['charger'](720, 110), TH['bottle'](566, 260), TH['cup'](712, 260), TH['ext'](640, 410), t(640, 550, 'five things to move', 27))
save('setup.c1.1', rect(40, 130, 440, 300, '#e2bd85', 8), TH['lamp'](110, 210), TH['bottle'](250, 210), TH['cup'](250, 350), TH['charger'](400, 350), TH['ext'](260, 505), t(400, 512, 'on the floor,', 26, a='start'), t(400, 544, 'under the table', 26, a='start'), t(260, 100, 'a muddle', 30), t(640, 270, 'Where should', 28), t(640, 306, 'each one go?', 28))
save('setup.c1.2', rect(100, 120, 600, 380, '#e2bd85', 8), *[arr(400 + a * 60, 310 + b * 50, 400 + a * 200, 310 + b * 130, '#1f5fa8', 10) for a, b in ((-1, 0), (1, 0), (0, 1), (0, -1))], g(rect(-22, -66, 44, 104, BLUE, 10) + rect(-12, -84, 24, 18, '#2f6fb5', 3), 400, 310, .8, 90), *[t(x, y, '?', 44, '#1f5fa8') for x, y in ((160, 325), (640, 325), (460, 190), (460, 460))], t(400, 70, 'Which way would the water run?', 32))
# ---- what is needed
def lay(key, *b): save(key, *b)
lay('flow.e1', *[news(40 + i * 30, 60 + i * 24, 220, 200) for i in range(4)], bowl(570, 130, 1.3), towel(430, 340, 270, 170), pencil(200, 470, -14, 1.3), t(200, 400, 'newspaper', 27), t(570, 290, 'bowl of water', 27), t(565, 560, 'towel', 27), t(200, 550, 'pencil', 27))
lay('flow.e2', steelglass(120, 240, 1.5), t(120, 290, 'steel glass', 27), glass(330, 240, 1.5), t(330, 290, 'water', 27), towel(480, 110, 250, 130), t(605, 290, 'old towel', 27), board(180, 420, .95, paper=True), t(180, 530, 'paper board', 27), pencil(430, 430, -20), t(430, 530, 'pencil', 27), path('M560,390 C600,360 720,370 740,410 C760,460 700,480 640,470 C580,480 540,440 560,390Z', '#b9c9a0'), t(650, 530, 'cloth for wiping', 27))
lay('flow.a1', rect(70, 90, 380, 360, '#bfe3f5', 6), line([(70, 220), (450, 260)], 5), crow(210, 234, .6), crow(330, 246, .6), line([(260, 90), (260, 450)], 12), line([(70, 450), (450, 450)], 16), t(260, 510, 'a window with a view of wires', 27), rect(530, 130, 200, 260, '#fffdf7', 4), pencil(640, 440, -10, 1.1), t(630, 510, 'paper and a pencil', 27))
lay('flow.a2', mixer(190, 250, 1.5), tube('M285,310 C370,300 330,200 390,180', 8, '#3c4250'), g(plug(0, 0, .7, wire=False), 420, 160, 1, 30), t(230, 410, 'a mixer, not plugged in', 27), torch(620, 180, 1.2), t(620, 270, 'a torch', 27), rect(440, 340, 160, 190, '#fffdf7', 4), *[g(rect(-9, -50, 18, 80, c, 4) + poly([(-9, -50), (9, -50), (0, -70)], c), 640 + i * 34, 450) for i, c in enumerate(['#e8483a', '#2f6fb5', '#2f9e44', '#f2c14e'])], t(600, 565, 'paper and crayons', 27))
lay('flow.a3', dupatta(70, 160, 320), t(230, 260, 'a dupatta', 27), *[rect(480 + (i % 3) * 84 + (i // 3) * 40, 70 + (i // 3) * 92, 70, 78, '#fffdf7', 3) for i in range(5)], t(600, 290, 'five small papers', 27), pencil(210, 430, -16, 1.3), t(210, 530, 'pencil', 27), doll(600, 430, 1), t(600, 545, 'a doll or a soft toy', 27))
lay('flow.g1', *[rect(60 + (i % 5) * 62, 90 + (i // 5) * 62, 56, 56, '#fff3c4' if i % 4 == 2 else '#ffd9d2' if i % 7 == 4 else '#fff', 3) for i in range(25)], t(212, 450, '25 squares', 27), dice(570, 170, 1.4, 10), t(570, 270, 'a dice', 27), button(510, 380, '#e8483a', 34), button(600, 380, '#2f6fb5', 34), button(690, 380, '#f2c14e', 34), t(600, 460, 'a button for each player', 27), scissors(200, 520, .8, -8))
lay('flow.p1', rect(70, 90, 230, 170, '#fffdf7', 3), rect(90, 110, 230, 170, '#fffdf7', 3), t(200, 330, 'two sheets of paper', 27), *[g(rect(-9, -50, 18, 80, c, 4) + poly([(-9, -50), (9, -50), (0, -70)], c), 500 + i * 44, 200) for i, c in enumerate(['#e8483a', '#2f6fb5', '#2f9e44', '#f2c14e', '#8a5bb5'])], t(590, 330, 'crayons', 27), path('M300,450 L500,430 L510,460 L300,480Z', '#474e5e'), path('M300,490 L520,490 L520,508 L300,508Z', '#474e5e'), circ(310, 478, 12, STEEL), t(405, 560, 'a stapler (a grown-up uses it)', 27))
lay('flow.c1', rect(60, 80, 230, 170, '#fffdf7', 3), pencil(190, 300, -12), t(180, 370, 'paper and a pencil', 27), scissors(150, 460, 1.1), t(180, 545, 'scissors', 27), TH['lamp'](440, 150), TH['charger'](590, 150), TH['bottle'](440, 300), TH['cup'](590, 300), TH['ext'](520, 450), t(520, 560, 'five small papers', 27))
# ---- flashcards, seen around you
save('term.7', tube('M-20,300 L560,300', 90, '#3f7fd0'), *[line([(600, 272 + i * 14), (790, 262 + i * 19)], 9, f'stroke="{COP}"') for i in range(5)], t(280, 190, 'plastic: an insulator', 34), arr(280, 205, 280, 245, INK, 6), t(650, 400, 'copper', 30))
save('term.8', shock(), t(620, 300, 'electric shock', 32, RED), cross(700, 90, 40))
save('spot.1', rect(170, 60, 460, 480, '#7fa37a', 10), *[thin(200 + i * 40, 90, 200 + i * 40, 160, INK, 5) for i in range(11)], rect(250, 190, 300, 300, '#fffdf7', 6), t(400, 240, 'DANGER', 44, RED), circ(400, 330, 50, '#fffdf7'), rect(376, 366, 48, 34, '#fffdf7', 6), dot(382, 326, 13), dot(418, 326, 13), poly([(400, 340), (393, 354), (407, 354)], INK), line([(340, 440), (460, 400)], 12), line([(340, 400), (460, 440)], 12), path('M500,290 l-22,50 h22 l-18,54', w=8, col=RED), t(400, 480, '11,000 V', 32))
save('spot.4', rect(0, 520, 800, 90, '#e6d2ae', 0), door(130, 520, 200, 410), t(230, 90, 'bathroom', 29), socket(0, 0, 0), rect(480, 200, 190, 130, '#fffdf7', 12), *[rect(505 + i * 54, 230, 36, 66, '#dfe4ec', 6) + rect(510 + i * 54, 235, 26, 26, '#fff', 4) for i in range(3)], dot(635, 312, 6, RED), t(575, 170, 'switches outside', 29), towel(500, 380, 150, 100))
save('roots.0', rect(0, 0, 268, 600, '#5a6a8c', 0), *[circ(x, y, r, '#8d9bb8') for x, y, r in ((60, 110, 46), (130, 90, 60), (205, 115, 46))], poly([(140, 150), (90, 290), (135, 290), (100, 430), (200, 250), (150, 250), (180, 150)], '#ffe066'), t(134, 540, 'lightning', 30, '#fff'), rect(268, 0, 264, 600, '#ffe9c2', 0), line([(400, 0), (400, 200)], 6), bulb(400, 300, 1.3).replace('rotate(0)', 'rotate(180)'), t(400, 540, 'the lamp', 30), person(666, 490, 1.25, '#35a79c'), path('M666,170 C690,210 700,250 706,280 C730,300 736,340 736,378', w=7, col=ORG), dot(666, 166, 10, ORG), dot(736, 384, 8, ORG), t(666, 540, 'a message in you', 28), t(666, 60, 'very, very weak', 26), t(400, 480, 'strong', 26), t(134, 490, 'much stronger', 26, '#fff'))
