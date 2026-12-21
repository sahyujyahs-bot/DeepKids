"""Code-drawn flat-lay kits (the things an experiment or activity needs) for Science units of levels 4 and 5, batch 164.
python3 app/build/drawings_py/l45_h164.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, INK

WHITE, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, TAN = (
    '#ffffff', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#d6eef9', '#c9ced8', '#a9794a',
    '#e8d3a2')
TABLE = '#f1d9a8'

# ---------- objects: each is drawn about (0, 0) inside a box of about 150 x 130 ----------
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def rot(body, a, x=0, y=0): return f'<g transform="rotate({a} {x} {y})">{body}</g>'
def shift(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pile(col, w=46, h=24, seed=1):
    b = f'<path class="o" d="M{-w},{h} Q{-w * .6},{-h * 1.4} 0,{-h * 1.5} Q{w * .6},{-h * 1.4} {w},{h}Z" fill="{col}"/>'
    mark = '#00000040' if col in (WHITE, TAN, '#f5ecd8', '#e3c98a', '#f2b81c', '#e8b84a') else '#ffffff66'
    for r, cnt in enumerate((5, 4, 2)):
        for k in range(cnt):
            x = (k - (cnt - 1) / 2) * w * (0.36 - r * .08) + (seed % 3 - 1) * 3
            b += dot(round(x), round(h * (.62 - r * .55)), 3.2, mark)
    return b
def paper(): return rot(rect(-45, -55, 90, 110, WHITE, 3) + ''.join(thin(-30, y, 30, y, GREY, 3) for y in (-30, -12, 6, 24)), -5)
def squared(): return rot(rect(-50, -50, 100, 100, WHITE, 3) + ''.join(thin(-50 + k * 20, -50, -50 + k * 20, 50, BLUE, 2) + thin(-50, -50 + k * 20, 50, -50 + k * 20, BLUE, 2) for k in range(1, 5)), 4)
def pencil(): return rot(rect(-65, -9, 100, 18, YEL, 3) + poly([(35, -9), (62, 0), (35, 9)], '#f3d6a8') + poly([(53, -3), (62, 0), (53, 3)], INK) + rect(-72, -9, 12, 18, PINK, 3), -25)
def pencils(): return pencil()
def chair(): return rect(-30, -55, 14, 55, BROWN, 3) + rect(-30, -5, 60, 14, BROWN, 3) + rect(-30, 9, 10, 45, BROWN, 2) + rect(20, 9, 10, 45, BROWN, 2)
def coin(n=1):
    if n == 1: return circ(0, 0, 28, YEL) + circ(0, 0, 19, '#fbdc7a') + thin(-6, -8, -6, 8, INK, 3)
    cols = 3 if n <= 6 else 4; rows = -(-n // cols); b = ''
    for k in range(n):
        x = (k % cols - (cols - 1) / 2) * 32; y = (k // cols - (rows - 1) / 2) * 30
        b += circ(round(x), round(y), 14, YEL) + circ(round(x), round(y), 8, '#fbdc7a')
    return b
def tumbler(water=True, col=BLUE):
    b = ''
    if water: b += f'<path d="M-30,-14 L-26,50 L26,50 L30,-14Z" fill="{col}" opacity=".55"/>'
    return b + f'<path class="o" d="M-34,-50 L-27,54 L27,54 L34,-50Z" fill="{SKY if not water else "none"}" fill-opacity=".35"/>' + thin(-32, -14, 32, -14, INK, 2)
def cup(): return path('M-34,-40 L-26,46 L26,46 L34,-40Z', WHITE) + thin(-34, -26, 34, -26, ORG, 8)
def steelcup(): return path('M-34,-45 L-28,48 L28,48 L34,-45Z', STEEL) + thin(-25, -35, -22, 36, WHITE, 4)
def katori(): return path('M-45,-12 Q-40,40 0,40 Q40,40 45,-12Z', STEEL) + el(0, -12, 45, 10, '#e4e8ee')
def bowl(): return path('M-65,-20 Q-55,52 0,52 Q55,52 65,-20Z', STEEL) + el(0, -20, 65, 14, '#e4e8ee')
def bowl_water(): return bowl() + el(0, -12, 54, 9, BLUE)
def plate(): return el(0, 10, 70, 28, STEEL) + el(0, 8, 50, 16, '#e4e8ee')
def tray(): return path('M-70,-12 L-60,38 L60,38 L70,-12Z', STEEL) + rect(-52, -4, 104, 34, '#e4e8ee', 4)
def jar(): return rect(-36, -38, 72, 92, SKY, 10) + rect(-30, -56, 60, 20, ORG, 4)
def jar_open(): return rect(-36, -50, 72, 104, SKY, 10) + thin(-34, -40, 34, -40, INK, 2)
def bottle(): return path('M-24,50 L-24,-10 Q-24,-28 -10,-32 L-10,-48 L10,-48 L10,-32 Q24,-28 24,-10 L24,50Z', SKY) + rect(-11, -58, 22, 12, RED, 3) + path('M-24,10 L24,10 L24,50 L-24,50Z', BLUE) 
def jug(): return path('M-34,-45 L-28,50 L28,50 L34,-45Z', SKY) + path('M34,-30 Q62,-30 58,0 Q54,24 30,24', 'none', 6) + path('M-34,-45 L-46,-55 L-34,-55', 'none') + path('M-31,0 L31,0 L28,50 L-28,50Z', BLUE)
def sieve(): return el(0, 4, 50, 38, STEEL) + el(0, -6, 50, 12, '#e4e8ee') + ''.join(dot(x, y, 3.5) for x, y in ((-20, 12), (0, 20), (20, 12), (-30, 0), (30, 0), (0, 4))) + rect(48, -6, 40, 10, STEEL, 4)
def spoon(): return rot(el(0, -34, 16, 22, STEEL) + rect(-4, -14, 8, 70, STEEL, 3), 30)
def ruler(): return rot(rect(-72, -13, 144, 26, YEL, 3) + ''.join(thin(-62 + k * 12, -13, -62 + k * 12, -5 if k % 5 else 0, INK, 2) for k in range(11)), -8)
def tapemeasure(): return circ(0, 0, 40, YEL) + circ(0, 0, 16, '#fff6e0') + rect(30, 22, 52, 14, YEL, 2) + ''.join(thin(40 + k * 10, 22, 40 + k * 10, 28, INK, 2) for k in range(4))
def string(): return ''.join(f'<ellipse cx="0" cy="0" rx="{44 - k * 7}" ry="{34 - k * 6}" fill="none" stroke="#c98a4b" stroke-width="5"/>' for k in range(4)) + path('M20,30 Q50,50 75,38', 'none', 4)
def tape(): return circ(0, 0, 38, ORG) + circ(0, 0, 16, '#fff6e0') + path('M38,4 L72,16 L72,34 L40,28', '#ffd9a0')
def maskingtape(): return circ(0, 0, 38, '#e8d9b0') + circ(0, 0, 16, '#fff6e0') + path('M38,4 L72,16 L72,34 L40,28', '#f4ead0')
def scissors(): return rot(line([(0, 0), (-30, -50)], 8) + line([(0, 0), (30, -50)], 8) + circ(-18, 42, 15, 'none') + circ(18, 42, 15, 'none') + line([(0, 0), (-18, 30)], 6) + line([(0, 0), (18, 30)], 6), 0) + '' + circ(-18, 44, 14, RED) + circ(18, 44, 14, RED) + poly([(-6, -4), (-34, -54), (-26, -54), (2, -4)], STEEL) + poly([(6, -4), (34, -54), (26, -54), (-2, -4)], '#e4e8ee')
def book(): return rect(-60, -38, 120, 76, BLUE, 4) + rect(-52, -30, 108, 60, '#fff6e0', 2) + rect(-60, -38, 14, 76, '#2f6fa0', 3) + thin(-30, -10, 30, -10, GREY, 3) + thin(-30, 6, 30, 6, GREY, 3)
def books(): return rect(-70, 8, 140, 28, RED, 3) + rect(-62, -20, 124, 28, GREEN, 3) + rect(-54, -46, 108, 26, BLUE, 3)
def towel(): return rect(-60, -36, 120, 72, SKY, 8) + ''.join(thin(-60, y, 60, y, WHITE, 5) for y in (-18, 0, 18)) + ''.join(thin(x, -36, x, 36, '#ffffff', 2) for x in (-50, 50))
def cloth(): return path('M-62,-30 Q-30,-46 0,-30 T62,-30 L66,34 Q30,50 0,34 T-66,34Z', PINK) + thin(-40, 0, 40, 0, '#ffffff', 3)
def sponge(): return rect(-48, -30, 96, 60, YEL, 10) + rect(-48, -30, 96, 18, GREEN, 8) + ''.join(dot(x, y, 4, '#b58f1a') for x, y in ((-28, 8), (-6, 18), (16, 6), (34, 18), (4, 0)))
def marble(): return circ(0, 0, 22, '#4aa3df') + el(-7, -8, 7, 5, WHITE, -30)
def ball(): return circ(0, 0, 36, RED) + path('M-34,-12 Q0,6 34,-12', 'none') + el(-14, -18, 9, 6, '#ffffff', -30)
def dough(): return path('M-34,10 Q-40,-34 0,-36 Q40,-34 36,10 Q30,34 0,34 Q-30,34 -34,10Z', '#f1d9b0') + el(-10, -14, 8, 5, WHITE, -20)
def clay(): return path('M-34,10 Q-40,-34 0,-36 Q40,-34 36,10 Q30,34 0,34 Q-30,34 -34,10Z', ORG) + el(-10, -14, 8, 5, '#ffd0a0', -20)
def phone(): return rect(-30, -56, 60, 112, '#2a2f45', 10) + rect(-24, -44, 48, 80, '#bfe3f5', 3) + circ(0, 45, 5, STEEL) + text(0, -4, '0:00', 's')
def clock():
    return circ(0, 0, 44, WHITE) + ''.join(thin(round(34 * math.sin(a * math.pi / 6)), round(-34 * math.cos(a * math.pi / 6)), round(40 * math.sin(a * math.pi / 6)), round(-40 * math.cos(a * math.pi / 6)), INK, 3) for a in range(12)) + thin(0, 0, 0, -26, INK, 5) + thin(0, 0, 18, 8, INK, 5)
def calculator(): return rect(-36, -52, 72, 104, '#444a60', 8) + rect(-28, -44, 56, 22, '#cfe8a8', 3) + ''.join(rect(-28 + i * 20, -12 + j * 20, 16, 14, '#e4e8ee', 3) for i in range(3) for j in range(3))
def die(): return rect(-30, -30, 60, 60, WHITE, 10) + ''.join(dot(x, y, 5) for x, y in ((-14, -14), (14, -14), (0, 0), (-14, 14), (14, 14)))
def dice(): return shift(die(), -34, 0, .85) + shift(rot(die(), 12), 34, 4, .85)
def balloon(): return el(0, -8, 38, 46, RED) + poly([(-6, 36), (6, 36), (0, 46)], RED) + path('M0,46 Q-10,60 0,72', 'none', 3)
def straw(): return rot(rect(-70, -6, 140, 12, YEL, 5) + thin(-60, 0, 60, 0, WHITE, 2), -15)
def rubberband(): return f'<ellipse cx="0" cy="0" rx="42" ry="22" fill="none" stroke="#e8743b" stroke-width="8"/>'
def rubberbands(): return shift(rubberband(), -10, -18, .9) + shift(rubberband(), 10, 18, .9)
def rice(): return pile(WHITE, 48, 24, 1)
def chana(): return pile('#c9a064', 48, 24, 3)
def moong(): return pile('#7ab648', 48, 24, 4)
def seeds(): return pile('#b9854a', 46, 22, 6)
def flour(): return pile('#f5ecd8', 52, 26, 7)
def salt(): return pile(WHITE, 46, 24, 8)
def sand(): return pile('#e3c98a', 52, 26, 10)
def tin(): return rect(-36, -40, 72, 84, STEEL, 6) + rect(-36, -40, 72, 14, '#9aa1ad', 5) + rect(-36, -4, 72, 26, ORG, 2)
def leaf(): return el(0, 0, 62, 34, GREEN, -25) + line([(-50, 22), (46, -22)], 3)
def plant(): return rect(-34, 8, 68, 54, '#c8693a', 4) + rect(-40, 0, 80, 14, '#d77a48', 3) + thin(0, 0, 0, -40, GREEN, 6) + el(-20, -26, 22, 12, GREEN, -30) + el(20, -42, 22, 12, GREEN, 30) + el(-16, -50, 18, 10, GREEN, -50)
def potato(): return el(0, 0, 46, 34, '#c9a064', -12) + dot(-14, -8, 3, '#8a6a3a') + dot(12, 8, 3, '#8a6a3a') + dot(20, -12, 3, '#8a6a3a')
def magnifier(): return circ(-14, -14, 32, SKY) + rot(rect(14, 12, 54, 14, BROWN, 6), 45, 14, 12)
def torch(): return rot(rect(-40, -14, 70, 28, '#444a60', 6) + rect(30, -20, 16, 40, STEEL, 3) + path('M46,-22 L72,-36 L72,36 L46,22Z', YEL), -20)
def foil(): return path('M-56,-30 L52,-40 L60,32 L-48,40Z', '#e6eaf0') + thin(-30, -20, -10, 24, GREY, 2) + thin(10, -26, 24, 18, GREY, 2)
def paperclip(): return '<path d="M-30,20 L-30,-30 Q-30,-46 -14,-46 Q2,-46 2,-30 L2,30 Q2,42 -10,42 Q-22,42 -22,30 L-22,-20" fill="none" stroke="#8f98a8" stroke-width="5"/>'
def marker(): return rot(rect(-50, -11, 100, 22, BLUE, 5) + rect(-60, -8, 14, 16, INK, 3) + rect(20, -11, 30, 22, '#2f6fa0', 3), -20)
def pen(): return rot(rect(-56, -7, 112, 14, '#2a2f45', 5) + poly([(56, -7), (70, 0), (56, 7)], INK), -15)
def colorpencils():
    return ''.join(shift(rot(rect(-65, -9, 100, 18, c, 3) + poly([(35, -9), (62, 0), (35, 9)], '#f3d6a8') + poly([(53, -3), (62, 0), (53, 3)], INK), -6), 0, y) for c, y in ((RED, -30), (GREEN, 0), (BLUE, 30)))
def dropper(): return rot(rect(-8, -16, 16, 60, '#bfe3f5', 4) + el(0, -26, 12, 16, RED) + poly([(-5, 44), (5, 44), (0, 58)], '#bfe3f5'), 10) + drop_(34, 40)
def drop_(x, y): return f'<path class="o" transform="translate({x} {y})" d="M0,-16 C9,-2 12,4 12,8 A12,12 0 0 1 -12,8 C-12,4 -9,-2 0,-16Z" fill="{BLUE}"/>'
def thermometer(): return rect(-8, -62, 16, 100, WHITE, 8) + circ(0, 46, 16, RED) + thin(0, 46, 0, -20, RED, 6) + ''.join(thin(8, y, 16, y, INK, 2) for y in (-50, -38, -26, -14, -2, 10))
def diya(): return path('M-44,10 Q-30,40 0,40 Q30,40 44,10 Q50,0 36,-4 L-36,-4 Q-50,0 -44,10Z', '#c8693a') + thin(36, 0, 52, -16, INK, 4) + path('M52,-16 Q40,-40 56,-50 Q64,-30 52,-16Z', ORG)
def ice(): return rect(-40, -22, 38, 38, SKY, 6) + rect(0, -8, 38, 38, SKY, 6) + rect(-26, 16, 34, 34, SKY, 6)
def cards(): return rot(rect(-34, -48, 68, 96, '#fff3b8', 6) + thin(-20, -24, 20, -24, GREY, 3) + thin(-20, -8, 20, -8, GREY, 3), -10) + shift(rot(rect(-34, -48, 68, 96, '#d6eef9', 6), 12), 34, 4, .9)
def slips(): return ''.join(rot(rect(-22, -12, 44, 24, WHITE, 3) + thin(-12, 0, 12, 0, GREY, 2), a, 0, 0).replace('<g', f'<g data-o="1"', 1) for a in ()) + ''.join(shift(rot(rect(-22, -12, 44, 24, WHITE, 3) + thin(-12, 0, 12, 0, GREY, 2), a), x, y) for a, x, y in ((-12, -20, -26), (8, 18, -10), (-4, -16, 6), (14, 22, 28), (-18, -24, 34)))
def cd(): return circ(0, 0, 46, '#dfe6f0') + circ(0, 0, 14, '#fff6e0') + path('M0,-46 A46,46 0 0 1 46,0', 'none', 3)
def spraybottle(): return rect(-28, -10, 56, 60, SKY, 10) + rect(-16, -34, 32, 24, STEEL, 4) + rect(12, -42, 34, 12, STEEL, 4)
def nail(): return rot(rect(-4, -42, 8, 84, STEEL, 2) + rect(-12, -50, 24, 8, STEEL, 2), 30)
def stickynotes(): return rect(-40, -34, 80, 72, YEL, 3) + rect(-34, -28, 80, 72, '#fff3b8', 3) + thin(-20, 0, 36, 0, GREY, 2)
def bucket(): return path('M-44,-34 L-34,50 L34,50 L44,-34Z', '#4aa3df') + el(0, -34, 44, 10, SKY) + '<path d="M-44,-34 Q0,-80 44,-34" fill="none" stroke="#1f2440" stroke-width="5"/>'
def mug(): return path('M-34,-40 L-30,40 L30,40 L34,-40Z', '#e8743b') + path('M34,-26 Q60,-26 56,0 Q52,22 32,22', 'none', 6) + el(0, -40, 34, 8, '#f4a07a')
def pot(): return path('M-40,-20 L-30,44 L30,44 L40,-20Z', '#c8693a') + rect(-46, -32, 92, 16, '#d77a48', 4)
def cardboard(): return rot(rect(-56, -38, 112, 76, '#c9a064', 3) + thin(-50, -10, 50, -10, '#a9824a', 3) + thin(-50, 10, 50, 10, '#a9824a', 3), -4)
def bagplastic(): return path('M-40,50 L-44,-20 Q-40,-50 0,-52 Q40,-50 44,-20 L40,50Z', '#e9f4fb') + thin(-20, -30, 20, -30, GREY, 3)
def box(): return rect(-52, -32, 104, 64, '#c9a064', 4) + rect(-52, -32, 104, 14, '#a9824a', 3)
def pouch(): return path('M-34,40 Q-44,-10 -14,-34 L14,-34 Q44,-10 34,40Z', '#b86bd1') + thin(-14, -34, 14, -34, INK, 3)
def sock(): return path('M-24,-50 L16,-50 L16,10 Q50,18 40,40 Q20,52 -24,36Z', '#e8743b') + thin(-24, -40, 16, -40, WHITE, 6)
def straight_stick(): return rot(rect(-6, -62, 12, 124, BROWN, 3), 8)
def washer(): return circ(0, 0, 22, STEEL) + circ(0, 0, 9, TABLE)
def fan(): return circ(0, 0, 44, WHITE) + ''.join(rot(el(0, -24, 12, 22, SKY), a) for a in (0, 120, 240)) + circ(0, 0, 8, STEEL)
def stripset(): return rot(rect(-8, -62, 16, 124, WHITE, 2), -8) + shift(rot(rect(-8, -62, 16, 124, '#fff6e0', 2), 8), 26, 4)
def paperstrip(): return stripset()
def milk(): return jug() 
def sugar(): return salt()
def tally(): return rect(-46, -52, 92, 104, WHITE, 3) + ''.join(thin(-46, y, 46, y, GREY, 2) for y in range(-36, 52, 14)) + thin(-10, -52, -10, 52, GREY, 2) + ''.join(thin(x, y, x, y + 8, INK, 3) for x, y in ((6, -34), (14, -34), (22, -34), (6, -20), (14, -20)))
def tokens(): return ''.join(circ(x, y, 14, c) for x, y, c in ((-30, -10, GREEN), (0, 14, GREEN), (28, -8, GREEN), (-8, -34, GREEN)))
def cottonbud(): return rot(rect(-50, -4, 100, 8, '#d9b27a', 3) + el(-52, 0, 10, 8, WHITE) + el(52, 0, 10, 8, WHITE), -20)
def cottonwool(): return circ(-16, 4, 24, WHITE) + circ(14, -6, 26, WHITE) + circ(20, 22, 20, WHITE)
def fridge(): return rect(-30, -56, 60, 112, '#e4e8ee', 6) + thin(-30, -10, 30, -10, INK, 3) + thin(18, -40, 18, -20, INK, 4)
def tubs(): return shift(jar(), -30, 4, .75) + shift(jar(), 30, 4, .75)
def beetroot(): return circ(0, 6, 34, '#8a2a4a') + path('M-6,-26 Q0,-56 10,-30', GREEN, 4)
def honey(): return jar() + rect(-30, -10, 60, 58, '#e3a02a', 8)
def oilbottle(): return rect(-22, -30, 44, 80, '#f2d24a', 8) + rect(-9, -52, 18, 24, YEL, 3)
def twocups(): return shift(tumbler(True, SKY), -34, 0, .75) + shift(tumbler(True, SKY), 34, 0, .75)
def twokatori(): return shift(katori(), -30, 0, .7) + shift(katori(), 34, 6, .7)
def threebowls(): return shift(katori(), -44, 6, .55) + shift(katori(), 0, 6, .55) + shift(katori(), 44, 6, .55)
def fivesheets(): return shift(rot(paper(), -8), -22, 0, .8) + shift(rot(paper(), 6), 22, 0, .8)
def notebook(): return rect(-44, -54, 88, 108, '#4aa3df', 6) + rect(-44, -54, 12, 108, '#2f6fa0', 4) + rect(-20, -34, 56, 30, WHITE, 3)
def newspaper(): return rect(-52, -52, 104, 104, '#ececec', 3) + thin(-40, -36, 40, -36, INK, 6) + ''.join(thin(-40, y, 40, y, GREY, 3) for y in (-14, 0, 14, 28))
def label(): return rect(-30, -14, 60, 28, WHITE, 3) + thin(-18, 0, 18, 0, GREY, 3)
def pins(): return thin(-20, 30, -20, -20, STEEL, 5) + circ(-20, -26, 8, RED) + thin(20, 30, 20, -20, STEEL, 5) + circ(20, -26, 8, BLUE)
def knife(): return rot(rect(-60, -8, 74, 16, '#e4e8ee', 4) + rect(14, -9, 44, 18, BROWN, 5), -10)
def speaker(): return rect(-40, -52, 80, 104, '#444a60', 10) + circ(0, 18, 24, '#2a2f45') + circ(0, 18, 9, GREY) + circ(0, -26, 11, '#2a2f45')
def earmuffs(): return path('M-44,10 Q-44,-52 0,-52 Q44,-52 44,10', 'none', 9) + rect(-58, -4, 26, 42, ORG, 10) + rect(32, -4, 26, 42, ORG, 10)
def mat(): return rot(rect(-64, -34, 128, 68, '#5aa6a0', 10) + thin(-50, -10, 50, -10, WHITE, 3) + thin(-50, 10, 50, 10, WHITE, 3), -4)
def tube(): return rot(rect(-66, -20, 132, 40, '#c9a064', 6) + el(66, 0, 8, 20, '#8a6a3a') + thin(-30, -20, -30, 20, '#a9824a', 3), -10)
def magnet(): return path('M-34,40 L-34,-4 Q-34,-40 0,-40 Q34,-40 34,-4 L34,40 L14,40 L14,-4 Q14,-20 0,-20 Q-14,-20 -14,-4 L-14,40Z', RED) + rect(-34, 26, 20, 14, WHITE, 2) + rect(14, 26, 20, 14, WHITE, 2)
def comb(): return rect(-60, -16, 120, 30, '#2a2f45', 6) + ''.join(thin(-54 + k * 9, 14, -54 + k * 9, 38, '#2a2f45', 4) for k in range(13))
def plunger(): return rect(-5, -60, 10, 70, BROWN, 3) + path('M-38,10 Q0,-18 38,10 L34,26 L-34,26Z', RED)
def chappal(): return el(0, 4, 52, 24, '#3a7fc4', -8) + thin(-14, -12, 8, 8, WHITE, 6) + thin(14, -14, 8, 8, WHITE, 6)
def rava(): return pile('#f0d9a0', 48, 24, 12)
def cone(): return poly([(-44, -34), (44, -34), (0, 50)], '#ececec') + thin(-30, -20, 30, -20, GREY, 3)
def pump(): return rect(-8, -56, 16, 84, STEEL, 4) + rect(-30, -62, 60, 10, BROWN, 4) + rect(-26, 24, 52, 20, '#444a60', 6) + path('M8,36 Q50,40 52,10', 'none', 4)
def soap(): return rect(-20, -16, 40, 62, '#b9e4c9', 8) + rect(-9, -40, 18, 24, WHITE, 3) + thin(-9, -40, 22, -44, WHITE, 5)
def toothpicks(): return ''.join(rot(thin(-40, 0, 40, 0, '#a9794a', 7), a) for a in (-30, 0, 30))
def pepper(): return pile('#3a3a3a', 40, 20, 13)
def fork(): return rect(-5, -6, 10, 62, STEEL, 3) + rect(-26, -34, 52, 30, STEEL, 5) + ''.join(thin(x, -34, x, -60, STEEL, 5) for x in (-22, -8, 8, 22))
def remote(): return rect(-20, -56, 40, 112, '#2a2f45', 8) + circ(0, -34, 8, RED) + ''.join(circ(x, y, 6, GREY) for x, y in ((-8, -8), (8, -8), (-8, 12), (8, 12), (-8, 32), (8, 32)))
def steelwool(): return el(0, 0, 44, 30, '#a0a4ae') + ''.join(thin(-30 + k * 10, -14 + (k % 3) * 12, -16 + k * 10, 14 - (k % 2) * 10, GREY, 2) for k in range(6))

def bigcloth(): return cloth()
def glass_water(): return tumbler(True)
def stonesmall(): return el(0, 0, 24, 18, GREY, -20)
def sheet(): return paper()
def boxshoe(): return box()
def paperball(): return poly([(-10, -32), (14, -26), (32, -8), (30, 16), (12, 32), (-14, 30), (-32, 12), (-30, -14)], '#ececec') + path('M-18,-14 L0,-4 L-8,14 M10,-18 L6,2 L24,8 M-4,20 L12,10', 'none', 3)
def dal(): return pile('#e8b84a', 48, 24, 2)
def kadai(): return path('M-62,-20 Q-55,48 0,48 Q55,48 62,-20Z', '#4a4f5c') + el(0, -20, 62, 12, '#6a7080') + rect(-82, -26, 22, 8, '#4a4f5c', 3) + rect(60, -26, 22, 8, '#4a4f5c', 3)
def stopwatch(): return circ(0, 6, 40, STEEL) + circ(0, 6, 30, WHITE) + rect(-7, -46, 14, 10, STEEL, 2) + thin(0, 6, 0, -14, INK, 3) + thin(0, 6, 12, 12, RED, 3)

KITS = {
 'sci.sound.hearing.L4': {'e1': 'chair katori spoon cloth earmuffs slips pencil paper', 'e2': 'chair bucket paper pencil', 'e3': 'phone=Sound_meter tapemeasure maskingtape slips pencil paper',
   'a2': 'paper ruler pencil scissors tape colorpencils', 'a3': 'balloon speaker earmuffs', 'a4': 'stopwatch mat pencil paper', 'a5': 'phone pencil paper',
   'p1': 'cardboard tape phone cloth pencil paper', 'c1': 'torch string phone tape scissors earmuffs'},
 'sci.sound.music.L4': {'e1': 'ruler rubberband pencil*3 tape', 'e2': 'steelcup=Steel_tumbler kadai=Deep_pot bucket jug', 'a3': 'phone', 'p1': 'katori*8 jug spoon tape marker', 'c1': 'boxshoe rubberbands pencils tape ruler'},
 'sci.sound.sound-moves.L4': {'e1': 'cup*2 string pins cloth', 'e2': 'katori=Steel cardboard=Wood mug=Plastic diya=Clay pencil stopwatch', 'a2': 'bucket spoon*2 towel',
   'a3': 'bottle*4 rice jug pencil cloth', 'a5': 'boxshoe phone foil tape', 'ch1': 'cup*2 string newspaper tape'},
 'sci.sound.sources-of-sound.L4': {'a2': 'cardboard slips paper pencil', 'a3': 'bowl=Big_pot katori=Small_vessel paper pencil ruler', 'c1': 'tube tape clay scissors pencil paperstrip'},
 'sci.sound.waves.L4': {'e1': 'string washer*3 maskingtape tapemeasure phone pencil paper', 'e2': 'tray jug phone=Metronome ruler torch paper towel', 'a1': 'phone pencil paper chair',
   'a2': 'squared pencil dal ruler', 'a3': 'cd torch tumbler paper', 'a4': 'slips pen paperstrip calculator', 'a5': 'bowl_water marble ruler cloth torch',
   'a6': 'washer string chair stopwatch ruler phone', 'p1': 'tray phone calculator squared jug', 'c1': 'string washer tape tapemeasure phone'},
 'sci.space-time.dimensions.L4': {'e1': 'dough straight_stick ruler scissors paper pencil', 'e2': 'pencil*2 chair paper', 'a1': 'slips paper pencil', 'a2': 'torch steelcup paper pencil',
   'a3': 'bowl ball ruler towel paper pencil', 'p1': 'squared scissors tape dice colorpencils', 'ch1': 'straight_stick*12 dough string ruler'},
 'sci.space-time.relativity.L4': {'e1': 'paper ruler pencil*2 paperstrip colorpencils', 'e2': 'ball paper pencil', 'a1': 'squared ruler colorpencils', 'a2': 'paper pencil ruler colorpencils',
   'a3': 'paper pencil ruler calculator', 'p1': 'chappal*3 string squared paper paperstrip'},
 'sci.space-time.space.L4': {'e1': 'ball string marker stickynotes ruler paper', 'a1': 'plate paper scissors tape string ruler pencil', 'a2': 'tapemeasure chappal*2 paper pencil',
   'a3': 'ball maskingtape', 'p1': 'paper string washer tape tapemeasure notebook pencil ruler', 'ch1': 'ball stickynotes maskingtape ruler pencil scissors paper'},
 'sci.space-time.time.L4': {'e1': 'squared ruler pencil paperstrip calculator', 'e2': 'phone dal katori*2 paper pencil', 'a1': 'paper pencil ruler', 'a2': 'squared ruler paperstrip pencil',
   'a3': 'paper pencil', 'ch1': 'tumbler*2 pins ruler phone tray marker'},
 'sci.states.dissolving.L4': {'c1': 'bowl=Mixed magnet sieve glass_water twokatori plate'},
 'sci.states.evaporation-and-condensation.L4': {'c1': 'salt tubs rice box'},
 'sci.states.floating-and-sinking.L4': {'c1': 'foil bowl_water coin*5 ruler pencil paper'},
 'sci.states.liquids-up-close.L4': {'c1': 'bottle nail bucket tapemeasure newspaper jug'},
 'sci.states.melting-and-solidifying.L4': {'e1': 'ice threebowls salt=Salt sugar=Sugar spoon tumbler clock', 'e2': 'thermometer tumbler ice jug salt spoon',
   'a1': 'honey=Ghee oilbottle=Coconut_oil katori*2 bowl ice jug', 'a2': 'tumbler*2 jug oilbottle marker rubberbands', 'a3': 'bottle*3 fridge bowl ice clock',
   'a4': 'ice salt tumbler bowl milk spoon', 'p1': 'dough oilbottle plate katori bowl_water', 'c1': 'ice*3 salt tumbler bowl plate clock coin'},
 'sci.states.particles.L4': {'c1': 'bowl_water tumbler bagplastic balloon ruler'},
 'sci.states.solids-liquids-gases.L4': {'e1': 'rice=Rice sugar=Sugar rava=Rava flour=Atta cup plate tumbler*5', 'a1': 'jar_open rice marble towel cup stonesmall',
   'a2': 'rice jug spoon katori slips pencil fivesheets', 'a3': 'flour spoon cup katori*4 plate ruler', 'a4': 'cup*2 pins rava jug phone tape bowl',
   'p1': 'flour jug plate*3 ruler notebook pencil clock', 'ch1': 'tray rava spoon cup stonesmall straight_stick'},
 'sci.story-of-universe.big-bang.L4': {'e1': 'rubberband ruler marker clock paper pencil', 'e2': 'tumbler torch cards=Card_and_cross milk spoon', 'a1': 'slips colorpencils paper pencil',
   'a2': 'slips pencil paper', 'a3': 'pump clock paper pencil', 'p1': 'tapemeasure maskingtape pencil calculator notebook',
   'ch1': 'cone=Paper_cone rava tumbler*2 ruler clock pencil notebook'},
 'sci.the-very-small.inside-the-atom.L4': {'e1': 'tray books box=Hidden_object marble*6 paper ruler pencil', 'e2': 'comb slips tape balloon paper pencil', 'a1': 'tapemeasure ruler paper pencil phone',
   'a3': 'cards paper colorpencils pencil', 'p1': 'paper colorpencils notebook magnet pencil', 'ch1': 'torch newspaper ruler tape paper pencil'},
 'sci.the-very-small.molecules.L4': {'e1': 'coin dropper twocups soap tray towel', 'e2': 'clay*3 toothpicks plate', 'a1': 'plate pepper soap toothpicks', 'a2': 'paperclip bowl_water fork slips soap',
   'a3': 'tumbler jug ruler marker fridge', 'a4': 'magnifier salt=Salt sugar=Sugar plate', 'p1': 'clay*3 toothpicks cards pen', 'c1': 'tumbler cloth rubberbands bowl soap'},
 'sci.the-very-small.nucleus.L4': {'e2': 'slips boxshoe tray', 'a1': 'clay plate paper pencil', 'a2': 'sheet=13_sheets marker', 'a3': 'slips boxshoe paper pencil',
   'p1': 'paper pencil notebook', 'c1': 'slips boxshoe paper pencil'},
 'sci.waste.reduce-reuse-recycle.L4': {'e1': 'paper bowl_water cloth*2 plate scissors ruler', 'a1': 'paper pencil', 'a3': 'newspaper scissors straight_stick string pencil',
   'a4': 'paper pencil', 'p1': 'box notebook paper pencil', 'ch1': 'newspaper cloth string rice scissors'},
 'sci.weather.climate-change.L4': {'e1': 'squared torch cardboard tape books ruler pencil', 'a1': 'tumbler*4 spoon jug tray marker label', 'a2': 'spraybottle tray books newspaper bagplastic',
   'a3': 'paper pencil', 'a4': 'paper pencil', 'p1': 'notebook thermometer ruler colorpencils phone', 'ch1': 'tray book jug cup foil clay'},
 'sci.weather.clouds-and-rain.L4': {'e1': 'tumbler*3 ice cloth phone maskingtape pen paper pencil', 'e2': 'paper paperball phone pencil', 'a2': 'tray bowl_water spoon cottonbud book',
   'a3': 'paperstrip ruler pencil colorpencils maskingtape', 'p1': 'tumbler ice cloth phone notebook pencil thermometer', 'ch1': 'steelcup paper cloth plate phone'},
 'sci.weather.monsoon-and-oceans.L4': {'e1': 'twokatori sand=Dry_sand glass_water cup clock', 'e2': 'plate*2 spoon glass_water cardboard clock pencil',
   'a1': 'sheet=7_sheets twokatori sponge tray towel books marker', 'p1': 'bottle scissors ruler tape pot phone notebook pencil', 'ch1': 'tray cup*3 dough jug towel paper pencil'},
 'sci.weather.weather.L4': {'e1': 'cloth spoon cup plate*3 bowl clock', 'e2': 'tumbler*3 ice jug paper spoon clock', 'a1': 'tin chana spoon', 'a2': 'tumbler cards=Card straw bowl_water',
   'a3': 'phone paper pencil calculator', 'p1': 'cloth spoon string phone salt plate paper pencil'},
 'sci.what-is-life.cells-divide.L4': {'c1': 'moong plate*2 paper tin spraybottle ruler string'},
 'sci.what-is-life.cells.L4': {'c1': 'bottle sieve glass_water rice jug rubberband'},
 'sci.what-is-life.inside-a-cell.L4': {'c1': 'tokens paper colorpencils cards'},
 'sci.what-is-life.signs-of-life.L4': {'e1': 'beetroot knife tumbler*4 jug paper', 'e2': 'thermometer steelcup bottle sock jug clock', 'e3': 'seeds plate*4 paper cup marker magnifier pencil',
   'a1': 'paper pencil', 'a2': 'paper', 'a3': 'pencil paper', 'p1': 'plant leaf potato tumbler*2 tin knife magnifier', 'c1': 'paper colorpencils cardboard'},
 'sci.what-is-real.consciousness.L4': {'e1': 'threebowls ice jug towel clock paper pencil', 'a1': 'slips pencil ruler', 'a2': 'pouch leaf cottonwool stonesmall spoon paper pencil',
   'p1': 'threebowls clock ice jug notebook pencil ruler', 'ch1': 'plate string ruler threebowls paper pencil'},
 'sci.what-is-real.other-minds.L4': {'e2': 'plant marker paper pencil', 'a1': 'chair paper pencil', 'a3': 'cards book sheet pencil'},
 'sci.what-is-real.perception-and-reality.L4': {'e1': 'torch bigcloth cup spoon book paper pencil', 'e2': 'katori coin clay glass_water spoon jug', 'a2': 'remote phone',
   'a3': 'pouch cup spoon book leaf paper pencil', 'p1': 'boxshoe paper pins torch cloth', 'ch1': 'torch bigcloth paper cup spoon tally pencil'},
 'sci.air.air-around-us.L5': {'e1': 'steelwool tumbler*2 plate*2 bottle=Vinegar rubberbands jug ruler', 'e2': 'bottle maskingtape nail bucket tapemeasure newspaper',
   'a1': 'squared colorpencils pencil', 'a2': 'steelcup jug ice cloth clock', 'a3': 'tumbler cards=Card jug bowl_water', 'a4': 'paperstrip ruler colorpencils',
   'p1': 'steelcup ice clock cards maskingtape magnifier notebook pencil', 'ch1': 'plunger book cloth paper pencil'},
 'sci.air.fresh-air-in-the-house.L5': {'e1': 'stripset=Tissue_strips book thermometer paper pencil', 'e2': 'fan thermometer cloth bowl_water notebook pencil', 'a1': 'stripset fan paper pencil',
   'a2': 'steelcup thermometer notebook pencil', 'a3': 'torch cloth stripset', 'p1': 'notebook steelcup stripset thermometer', 'ch1': 'boxshoe cardboard stripset fan paper pencil',
   'ch2': 'boxshoe cardboard straw scissors torch fan stripset'},
}

# ---------- step pictures (setup.<experiment>.<step>) ----------
def scene(body): return wrap(rect(40, 50, 720, 510, TABLE, 30) + body)
def lab(x, y, s): return text(x, y, s, 's')
def cube(x, y, k=1): return rect(x, y, 34 * k, 34 * k, '#cfeefc', 6)
def ruler_strip(x0, cm, px=50, y=420):
    b = rect(x0 - 10, y, cm * px + 20, 56, YEL, 4)
    for k in range(cm + 1):
        b += thin(x0 + k * px, y, x0 + k * px, y + 22, INK, 3)
        if k % 2 == 0: b += lab(x0 + k * px, y + 50, str(k))
    return b
def water_in_tumbler(x, y, col, level, s=2.0):
    """A clear tumbler (68 wide, 104 tall at s=1) filled with col to level 0..1."""
    top = 54 - 104 * level
    return shift(f'<path d="M-{34 - 7 * (1 - level):.1f},{top:.1f} L-27,54 L27,54 L{34 - 7 * (1 - level):.1f},{top:.1f}Z" fill="{col}" opacity=".75"/>'
                 '<path class="o" d="M-34,-50 L-27,54 L27,54 L34,-50Z" fill="none"/>', x, y, s)
def stick(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BROWN}" stroke-width="7" stroke-linecap="round"/>'
def molecule(atoms, bonds):
    return ''.join(stick(*atoms[i][:2], *atoms[j][:2]) for i, j in bonds) + ''.join(circ(x, y, r, c) for x, y, c, r in atoms)
def cube_corners(x, y, a, off):
    front = [(x, y), (x + a, y), (x + a, y + a), (x, y + a)]
    return front + [(px + off, py - off) for px, py in front]
def cube_frame(x, y, a, off, col, r):
    p = cube_corners(x, y, a, off)
    edges = [(i, (i + 1) % 4) for i in range(4)] + [(i + 4, (i + 1) % 4 + 4) for i in range(4)] + [(i, i + 4) for i in range(4)]
    return ''.join(stick(*p[i], *p[j]) for i, j in edges) + ''.join(circ(px, py, r, col) for px, py in p)
def grid_lines(x, y, w, h, rows, cols):
    return ''.join(thin(x, y + r * h / rows, x + w, y + r * h / rows, INK, 3) for r in range(rows + 1)) + ''.join(thin(x + c * w / cols, y, x + c * w / cols, y + h, INK, 3) for c in range(cols + 1))
def seed_row(x, y, n, step_, rx, ry, col='#7ab648'): return ''.join(el(x + k * step_, y, rx, ry, col) for k in range(n))

STEPS = {}
def step(u, k, body): STEPS[f'sci.{u}__setup.{k}'] = scene(body)

step('sound.music.L4', 'e1.0',
     rect(110, 380, 580, 56, YEL, 4) + ''.join(thin(130 + k * 22, 380, 130 + k * 22, 396 if k % 5 else 406, INK, 2) for k in range(25))
     + f'<polyline class="o" fill="none" points="150,326 400,300 650,326" style="stroke:{RED}"/>'
     + circ(150, 346, 20, YEL) + circ(650, 346, 20, YEL) + circ(400, 346, 20, YEL) + dot(150, 346, 6, PINK) + dot(650, 346, 6, PINK) + dot(400, 346, 6, PINK))
cup_side = path('M-60,-44 L60,-44 L44,44 L-44,44Z', WHITE) + thin(-60, -30, 60, -30, ORG, 8)
step('sound.sound-moves.L4', 'e1.0',
     shift(rot(cup_side, -90), 200, 300, 1.5) + shift(rot(cup_side, 90), 600, 300, 1.5)
     + '<path d="M250,300 Q325,345 400,300 T550,300" fill="none" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>' + dot(256, 300, 11, '#c98a4b') + dot(544, 300, 11, '#c98a4b'))
step('sound.sound-moves.L4', 'e1.3',
     ''.join(f'<path d="M110,{y} q40,-30 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' + lab(400, y + 56, n)
             for y, c, w, n in ((170, '#fff1c9', 10, 'Cotton'), (310, '#d6594a', 16, 'Wool'), (450, '#9ec9e8', 5, 'Nylon'))))
step('states.expanding-when-hot.L4', 'e2.0', seed_row(160, 330, 10, 46, 21, 13) + ruler_strip(130, 10, 46, 380))
step('states.expanding-when-hot.L4', 'e2.1',
     shift(bowl() + el(0, -12, 54, 9, BLUE) + seed_row(-30, 6, 3, 30, 11, 7, '#9bd070'), 170, 330, 1.6) + lab(170, 460, 'A') + shift(bowl() + seed_row(-30, 4, 3, 30, 11, 7), 400, 330, 1.6) + lab(400, 460, 'B')
     + shift(bowl() + seed_row(-30, 4, 3, 30, 11, 7), 630, 340, 1.6) + shift(path('M-62,0 Q0,-48 62,0Z', STEEL), 630, 290, 1.2) + lab(630, 460, 'C'))
step('states.expanding-when-hot.L4', 'e2.3',
     ruler_strip(150, 12, 44, 90) + lab(95, 230, 'A') + seed_row(160, 230, 10, 40, 18, 12) + lab(95, 330, 'B') + seed_row(160, 330, 10, 52, 24, 16, '#9bd070') + lab(95, 430, 'C') + seed_row(160, 430, 10, 40, 18, 12))
step('states.melting-and-solidifying.L4', 'e1.0',
     ''.join(shift(katori(), x, 330, 2.2) + ''.join(cube(x + dx, 250 + dy, .8) for dx, dy in ((-38, 0), (4, 0), (-20, -34), (22, -34)))
             + rect(x - 55, 440, 110, 50, WHITE, 4) + lab(x, 477, n) for x, n in ((170, 'Plain'), (400, 'Sugar'), (630, 'Salt'))))
step('states.melting-and-solidifying.L4', 'e2.0',
     water_in_tumbler(230, 300, SKY, .5, 2.6) + ''.join(cube(x, y) for x, y in ((196, 300), (234, 304), (214, 262), (252, 262), (200, 340), (240, 344))) + lab(230, 480, 'A')
     + water_in_tumbler(570, 300, SKY, .5, 2.6) + lab(570, 480, 'B'))
step('states.plasma.L4', 'e2.0',
     shift(plate(), 400, 400, 3) + ''.join(rot(rect(x - 11, y - 11, 22, 22, WHITE, 2), a, x, y) for x, y, a in ((300, 400, 10), (350, 420, 30), (400, 390, 0), (450, 420, 20), (500, 400, 5), (330, 370, 15),
                                                                                                         (380, 360, 40), (440, 365, 25), (480, 385, 10), (410, 430, 35)))
     + shift(comb(), 400, 220, 2.2))
step('states.plasma.L4', 'e2.2',
     shift(plate(), 400, 440, 3) + shift(comb(), 400, 250, 2.2) + ''.join(rot(rect(x - 11, y - 11, 22, 22, WHITE, 2), a, x, y) for x, y, a in ((330, 336, 10), (385, 340, 30), (440, 336, 0), (480, 342, 20))))
step('states.solids-liquids-gases.L4', 'e2.0',
     rect(70, 450, 660, 80, '#ececec', 6) + shift(bowl(), 260, 330, 2.2) + shift(pile(WHITE, 40, 20, 3), 260, 340, 1.3) + shift(tumbler(True, SKY), 520, 340, 1.8) + shift(spoon(), 650, 340, 1.5))
for k, marks, n in (('e1.0', (0, 2, 4, 6), 6), ('e1.2', (0, 4, 8, 12), 12)):
    step('story-of-universe.big-bang.L4', k, ruler_strip(100, 12, 50, 400) + rect(100, 300, n * 50, 36, BLUE, 8)
         + ''.join(thin(100 + m * 50, 300, 100 + m * 50, 420, INK, 3) + dot(100 + m * 50, 318, 8) for m in marks))
step('story-of-universe.big-bang.L4', 'e2.0', shift(rect(-50, -50, 100, 100, WHITE, 3) + thin(-24, -24, 24, 24, INK, 10) + thin(24, -24, -24, 24, INK, 10), 560, 290, 2.2)
     + water_in_tumbler(250, 320, SKY, .8, 2.6))
step('story-of-universe.big-bang.L4', 'e2.2',
     ''.join(water_in_tumbler(x, 330, c, .8, 2) + shift(rect(-26, -26, 52, 52, WHITE, 3) + thin(-12, -12, 12, 12, INK, o) + thin(12, -12, -12, 12, INK, o), x + 70, 440, 1)
             for x, c, o in ((170, '#dfeff7', 8), (400, '#e9eef0', 5), (630, '#f6f3ec', 2)))
     + shift(spoon(), 400, 140, 1.2))
step('the-very-small.molecules.L4', 'e1.0',
     shift(tray(), 330, 380, 3.2) + shift(coin(), 330, 380, 1.6) + shift(dropper(), 330, 200, 1.8) + drop_(330, 300) + shift(tumbler(True, SKY), 640, 350, 1.8))
step('the-very-small.molecules.L4', 'e1.1',
     rect(150, 420, 500, 26, STEEL, 8) + rect(250, 392, 300, 28, YEL, 6) + path('M250,392 Q400,190 550,392Z', SKY))
step('the-very-small.molecules.L4', 'e1.2',
     shift(tumbler(True, SKY), 220, 330, 2.2) + shift(soap(), 420, 340, 2) + shift(coin(), 610, 360, 2.2))
step('the-very-small.molecules.L4', 'e2.0',
     shift(plate(), 400, 330, 3.8) + ''.join(circ(x, 315, 24, '#2a2f45') for x in (310, 370)) + ''.join(circ(x, 375, 18, WHITE) for x in (290, 340, 390, 440, 490, 540))
     + circ(490, 315, 24, RED) + ''.join(shift(rot(rect(-30, -4, 60, 8, BROWN, 3), a), x, 270, 1.1) for x, a in ((330, 10), (400, -20), (460, 5), (520, 15), (580, -10))))
step('the-very-small.molecules.L4', 'e2.1',
     molecule([(400, 250, RED, 42), (290, 370, WHITE, 30), (510, 370, WHITE, 30)], [(0, 1), (0, 2)]))
W, K, R = WHITE, '#2a2f45', RED
step('the-very-small.molecules.L4', 'e2.2',
     molecule([(100, 360, K, 26), (210, 360, K, 26), (320, 360, R, 26), (50, 280, W, 17), (100, 250, W, 17), (150, 280, W, 17), (180, 270, W, 17), (240, 270, W, 17), (370, 400, W, 17)],
              [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (2, 8)])
     + shift(molecule([(470, 360, K, 26), (580, 360, R, 26), (690, 360, K, 26), (420, 300, W, 17), (460, 270, W, 17), (510, 295, W, 17), (640, 295, W, 17), (700, 270, W, 17), (740, 305, W, 17)],
                [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (2, 6), (2, 7), (2, 8)]), -30, 0))
step('the-very-small.nucleus.L4', 'e1.0',
     ''.join(rect(90 + c * 40, 130 + r * 40, 34, 34, WHITE, 3) + thin(98 + c * 40, 138 + r * 40, 114 + c * 40, 154 + r * 40, INK, 3) + thin(114 + c * 40, 138 + r * 40, 98 + c * 40, 154 + r * 40, INK, 3)
             for r in range(8) for c in range(8)) + shift(tray(), 600, 360, 2.2))
step('the-very-small.nucleus.L4', 'e1.2',
     grid_lines(90, 110, 160, 360, 6, 1) + ''.join(text(170, 154 + k * 60, str(n), 't') for k, n in enumerate((64, 31, 17, 8, 4, 2)))
     + thin(330, 470, 720, 470, INK, 4) + thin(330, 470, 330, 110, INK, 4)
     + path('M360,130 Q410,330 500,390 T710,455') + ''.join(dot(x, y, 8, RED) for x, y in ((360, 130), (440, 290), (500, 372), (570, 415), (640, 438), (710, 455))))
step('weather.clouds-and-rain.L4', 'e1.0',
     ''.join(shift(tumbler(False), x, 310, 2.2) + lab(x, 460, n) for x, n in ((130, 'A'), (290, 'B'), (450, 'C'))) + shift(phone(), 600, 310, 1.8) + shift(cloth(), 690, 470, 0.8))
step('weather.clouds-and-rain.L4', 'e1.1',
     water_in_tumbler(170, 300, SKY, .75, 2.6) + lab(170, 460, 'A') + water_in_tumbler(400, 300, '#a9d4ea', .75, 2.6) + lab(400, 460, 'B')
     + water_in_tumbler(630, 300, '#8ec4e0', .75, 2.6) + ''.join(cube(x, y, .8) for x, y in ((600, 250), (630, 248), (612, 276), (645, 274), (622, 302))) + lab(630, 460, 'C'))
step('weather.clouds-and-rain.L4', 'e2.0', shift(rot(paper(), -6), 240, 300, 2.6) + shift(paperball(), 560, 330, 2.6))
step('weather.monsoon-and-oceans.L4', 'e1.0',
     rect(60, 440, 680, 40, BROWN, 6) + shift(katori(), 230, 350, 3.2) + shift(pile('#e3c98a', 46, 22, 2), 230, 315, 2.2) + shift(katori(), 570, 350, 3.2) + el(570, 322, 126, 24, BLUE))
step('weather.natural-events.L4', 'e1.0', shift(books(), 230, 400, 1.5) + shift(rot(plate(), 14), 400, 290, 3) + shift(bowl(), 600, 440, 1.6))
step('weather.natural-events.L4', 'e1.3', shift(jug(), 330, 310, 4) + thin(220, 332, 440, 332, RED, 5) + text(590, 342, '150 mL', 't', 'start'))
step('weather.natural-events.L4', 'e2.0',
     rect(110, 190, 580, 320, '#ececec', 6) + ''.join(thin(150, y, 650, y, GREY, 4) for y in (240, 290, 440)) + shift(tray(), 400, 360, 4.6) + shift(pile('#6b4a3a', 80, 42, 9), 250, 360, 1.5))
step('weather.weather.L4', 'e2.0',
     ''.join(rect(x - 80, 430, 160, 50, WHITE, 4) + water_in_tumbler(x, 300, c, .8, 2.4) + lab(x, 520, n)
             for x, c, n in ((170, SKY, 'room'), (400, '#a9d4ea', 'fridge-cold'), (630, '#8ec4e0', 'ice-cold'))))
step('what-is-real.consciousness.L4', 'e1.0',
     shift(katori(), 150, 340, 2.5) + ''.join(cube(x, y, .8) for x, y in ((115, 290), (155, 290), (135, 256))) + lab(150, 460, 'cold')
     + shift(katori(), 400, 340, 2.5) + el(400, 311, 80, 14, BLUE) + lab(400, 460, 'plain')
     + shift(katori(), 650, 340, 2.5) + el(650, 311, 80, 14, '#f4a0a0') + ''.join(f'<path d="M{650 + d},270 q-14,-22 0,-44 q14,-22 0,-44" fill="none" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' for d in (-30, 10)) + lab(650, 460, 'hot'))
spoon_line = lambda pts: f'<polyline fill="none" stroke="{STEEL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" points="{pts}"/>'
step('what-is-real.perception-and-reality.L4', 'e2.0',
     water_in_tumbler(400, 350, '#cfe9f5', .6, 3) + spoon_line('490,110 440,325') + spoon_line('416,327 392,430'))
def straight_bottle(x, filled): return rect(x, 130, 200, 400, SKY, 30) + (rect(x + 6, 160, 188, 364, BLUE, 26) if filled else '') + rect(x + 70, 100, 60, 32, RED, 6)
def mouth_down(x, y, s=2.6): return shift(rot(tumbler(False), 180), x, y, s)
def dish(x, water=True): return rect(x - 130, 400, 260, 80, WHITE, 8) + (rect(x - 122, 412, 244, 62, BLUE, 6) if water else '')
step('air.air-around-us.L5', 'e1.1', shift(tumbler(False), 260, 320, 2.8) + shift(steelwool(), 260, 440, 1.3) + shift(tumbler(False), 560, 320, 2.8))
step('air.air-around-us.L5', 'e1.2',
     mouth_down(230, 290) + shift(steelwool(), 230, 190, 1.3) + dish(230) + thin(150, 400, 310, 400, ORG, 7) + mouth_down(570, 290) + dish(570) + thin(490, 400, 650, 400, ORG, 7))
step('air.air-around-us.L5', 'e1.3',
     dish(330) + mouth_down(330, 290) + f'<rect x="248" y="362" width="164" height="48" fill="{BLUE}" opacity=".6"/>' + rect(560, 150, 40, 340, YEL, 4) + ''.join(thin(560, 150 + k * 34, 584 if k % 5 else 590, 150 + k * 34, INK, 3) for k in range(10)))
step('air.air-around-us.L5', 'e2.0',
     straight_bottle(300, False) + ''.join(rect(470, y - 14, 60, 28, WHITE, 3) for y in (470, 350, 230)) + rect(640, 130, 40, 400, YEL, 4)
     + ''.join(thin(640, 530 - k * 20, 664 if k % 5 else 670, 530 - k * 20, INK, 3) for k in range(21)) + lab(590, 478, '3') + lab(590, 358, '9') + lab(590, 238, '15'))
step('air.air-around-us.L5', 'e2.2',
     straight_bottle(100, True) + rect(40, 530, 720, 24, '#ececec', 4)
     + ''.join(f'<path d="M300,{y} Q{(300 + x) / 2},{y - 40} {x},530" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>' for y, x in ((470, 730), (350, 590), (230, 450))))
step('space-time.dimensions.L4', 'e1.0',
     circ(150, 320, 28, '#f1d9b0') + stick(300, 320, 440, 320) + circ(300, 320, 28, '#f1d9b0') + circ(440, 320, 28, '#f1d9b0')
     + ''.join(stick(*a, *b) for a, b in (((540, 250), (700, 250)), ((700, 250), (700, 410)), ((700, 410), (540, 410)), ((540, 410), (540, 250))))
     + ''.join(circ(x, y, 28, '#f1d9b0') for x, y in ((540, 250), (700, 250), (700, 410), (540, 410))))
step('space-time.dimensions.L4', 'e1.1', cube_frame(250, 250, 230, 110, '#f1d9b0', 26))
def cube_in_cube():
    big, small = cube_corners(160, 250, 300, 120), cube_corners(286, 304, 120, 48)
    return cube_frame(160, 250, 300, 120, '#f1d9b0', 20) + ''.join(stick(*big[i], *small[i]) for i in range(8)) + cube_frame(286, 304, 120, 48, '#f4a6b8', 14)
step('space-time.dimensions.L4', 'e1.2', cube_in_cube())
step('space-time.space.L4', 'e2.0',
     ''.join(rect(140, y, cm * 20, 50, WHITE, 4) + lab(140 + cm * 20 + 60, y + 34, f'{cm} cm') for y, cm in ((120, 6), (210, 12), (300, 18), (390, 24))))

GRID = {1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (2, 2), 5: (3, 2), 6: (3, 2), 7: (4, 2), 8: (4, 2), 9: (3, 3)}

def thing(spec):
    name, _, lab = spec.partition('=')
    name, _, n = name.partition('*')
    fn = globals()[name]
    if not n: body = fn()
    else: body = ''.join(shift(fn(), (k % 3 - 1) * 26, (k // 3 - .5) * 26, .6) for k in range(int(n)))
    return body, lab.replace('_', ' ')

def kit(specs):
    items = [thing(x) for x in specs.split()][:9]
    cols, rows = GRID[len(items)]
    cw, ch = 700 / cols, 500 / rows
    sc = min(cw / 135, ch / 125, 1.7)
    b = rect(40, 50, 720, 510, TABLE, 30)
    for k, (body, lab) in enumerate(items):
        x, y = 50 + cw * (k % cols + .5), 60 + ch * (k // cols + .5)
        b += shift(body, round(x), round(y - (14 if lab else 0)), round(sc, 2))
        if lab: b += text(round(x), round(y + 62 * sc), lab, 's')
    return b

def build():
    flows = {f'{u}__flow.{k}': wrap(kit(v)) for u, d in KITS.items() for k, v in d.items()}
    return {**flows, **STEPS}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in build().items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
