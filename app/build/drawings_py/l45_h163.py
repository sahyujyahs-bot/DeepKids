"""Code-drawn flat-lay kits (the things an experiment or activity needs) for Science units of levels 4 and 5.
python3 app/build/drawings_py/l45_h163.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, INK

WHITE, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, TAN, PURPLE = (
    '#ffffff', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#d6eef9', '#c9ced8', '#a9794a',
    '#e8d3a2', '#9b59b6')
TABLE = '#f1d9a8'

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

# ---------- objects: each is drawn about (0, 0) inside a box of about 150 x 130 ----------
def paper(): return rot(rect(-45, -55, 90, 110, WHITE, 3) + ''.join(thin(-30, y, 30, y, GREY, 3) for y in (-30, -12, 6, 24)), -5)
def squared(): return rot(rect(-50, -50, 100, 100, WHITE, 3) + ''.join(thin(-50 + k * 20, -50, -50 + k * 20, 50, BLUE, 2) + thin(-50, -50 + k * 20, 50, -50 + k * 20, BLUE, 2) for k in range(1, 5)), 4)
def pencil(): return rot(rect(-65, -9, 100, 18, YEL, 3) + poly([(35, -9), (62, 0), (35, 9)], '#f3d6a8') + poly([(53, -3), (62, 0), (53, 3)], INK) + rect(-72, -9, 12, 18, PINK, 3), -25)
def pencils(): return pencil()
def table(): return rect(-70, -25, 140, 22, BROWN, 4) + rect(-60, -3, 12, 55, BROWN, 2) + rect(48, -3, 12, 55, BROWN, 2)
def chair(): return rect(-30, -55, 14, 55, BROWN, 3) + rect(-30, -5, 60, 14, BROWN, 3) + rect(-30, 9, 10, 45, BROWN, 2) + rect(20, 9, 10, 45, BROWN, 2)
def coin(n=1):
    if n == 1: return circ(0, 0, 28, YEL) + circ(0, 0, 19, '#fbdc7a') + thin(-6, -8, -6, 8, INK, 3)
    cols = 3 if n <= 6 else 4; rows = -(-n // cols); b = ''
    for k in range(n):
        x = (k % cols - (cols - 1) / 2) * 32; y = (k // cols - (rows - 1) / 2) * 30
        b += circ(round(x), round(y), 14, YEL) + circ(round(x), round(y), 8, '#fbdc7a')
    return b
def coinrow(n):
    per = -(-n // 2); b = ''
    for k in range(n):
        x, y = (k % per - (per - 1) / 2) * 17, (k // per - .5) * 36
        b += circ(round(x), round(y), 15, YEL) + circ(round(x), round(y), 9, '#fbdc7a')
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
def kadai(): return path('M-62,-20 Q-55,48 0,48 Q55,48 62,-20Z', '#4a4f5c') + el(0, -20, 62, 12, '#6a7080') + rect(-82, -26, 22, 8, '#4a4f5c', 3) + rect(60, -26, 22, 8, '#4a4f5c', 3)
def jar(): return rect(-36, -38, 72, 92, SKY, 10) + rect(-30, -56, 60, 20, ORG, 4)
def jar_open(): return rect(-36, -50, 72, 104, SKY, 10) + thin(-34, -40, 34, -40, INK, 2)
def bottle(): return path('M-24,50 L-24,-10 Q-24,-28 -10,-32 L-10,-48 L10,-48 L10,-32 Q24,-28 24,-10 L24,50Z', SKY) + rect(-11, -58, 22, 12, RED, 3) + path('M-24,10 L24,10 L24,50 L-24,50Z', BLUE) 
def bottle_dry(): return path('M-24,50 L-24,-10 Q-24,-28 -10,-32 L-10,-48 L10,-48 L10,-32 Q24,-28 24,-10 L24,50Z', SKY) + rect(-11, -58, 22, 12, RED, 3)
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
def smallbook(): return rect(-48, -30, 96, 60, GREEN, 4) + rect(-48, -30, 12, 60, '#4d8a2c', 3) + thin(-22, -8, 30, -8, WHITE, 3)
def towel(): return rect(-60, -36, 120, 72, SKY, 8) + ''.join(thin(-60, y, 60, y, WHITE, 5) for y in (-18, 0, 18)) + ''.join(thin(x, -36, x, 36, '#ffffff', 2) for x in (-50, 50))
def cloth(): return path('M-62,-30 Q-30,-46 0,-30 T62,-30 L66,34 Q30,50 0,34 T-66,34Z', PINK) + thin(-40, 0, 40, 0, '#ffffff', 3)
def sponge(): return rect(-48, -30, 96, 60, YEL, 10) + rect(-48, -30, 96, 18, GREEN, 8) + ''.join(dot(x, y, 4, '#b58f1a') for x, y in ((-28, 8), (-6, 18), (16, 6), (34, 18), (4, 0)))
def marble(): return circ(0, 0, 22, '#4aa3df') + el(-7, -8, 7, 5, WHITE, -30)
def ball(): return circ(0, 0, 36, RED) + path('M-34,-12 Q0,6 34,-12', 'none') + el(-14, -18, 9, 6, '#ffffff', -30)
def dough(): return path('M-34,10 Q-40,-34 0,-36 Q40,-34 36,10 Q30,34 0,34 Q-30,34 -34,10Z', '#f1d9b0') + el(-10, -14, 8, 5, WHITE, -20)
def clay(): return path('M-34,10 Q-40,-34 0,-36 Q40,-34 36,10 Q30,34 0,34 Q-30,34 -34,10Z', ORG) + el(-10, -14, 8, 5, '#ffd0a0', -20)
def car(): return rect(-60, -8, 120, 34, RED, 8) + path('M-34,-8 L-22,-36 L22,-36 L36,-8Z', '#f4a6a0') + circ(-34, 30, 16, INK) + circ(34, 30, 16, INK) + circ(-34, 30, 6, STEEL) + circ(34, 30, 6, STEEL)
def phone(): return rect(-30, -56, 60, 112, '#2a2f45', 10) + rect(-24, -44, 48, 80, '#bfe3f5', 3) + circ(0, 45, 5, STEEL) + text(0, -4, '0:00', 's')
def clock():
    return circ(0, 0, 44, WHITE) + ''.join(thin(round(34 * math.sin(a * math.pi / 6)), round(-34 * math.cos(a * math.pi / 6)), round(40 * math.sin(a * math.pi / 6)), round(-40 * math.cos(a * math.pi / 6)), INK, 3) for a in range(12)) + thin(0, 0, 0, -26, INK, 5) + thin(0, 0, 18, 8, INK, 5)
def calculator(): return rect(-36, -52, 72, 104, '#444a60', 8) + rect(-28, -44, 56, 22, '#cfe8a8', 3) + ''.join(rect(-28 + i * 20, -12 + j * 20, 16, 14, '#e4e8ee', 3) for i in range(3) for j in range(3))
def die(): return rect(-30, -30, 60, 60, WHITE, 10) + ''.join(dot(x, y, 5) for x, y in ((-14, -14), (14, -14), (0, 0), (-14, 14), (14, 14)))
def dice(): return shift(die(), -34, 0, .85) + shift(rot(die(), 12), 34, 4, .85)
def balloon(): return el(0, -8, 38, 46, RED) + poly([(-6, 36), (6, 36), (0, 46)], RED) + path('M0,46 Q-10,60 0,72', 'none', 3)
def straw(): return rot(rect(-70, -6, 140, 12, YEL, 5) + thin(-60, 0, 60, 0, WHITE, 2), -15)
def peg(): return rot(rect(-9, -42, 18, 84, '#d9b27a', 4) + rect(-9, -4, 18, 8, STEEL, 2), 20)
def rubberband(): return f'<ellipse cx="0" cy="0" rx="42" ry="22" fill="none" stroke="#e8743b" stroke-width="8"/>'
def rubberbands(): return shift(rubberband(), -10, -18, .9) + shift(rubberband(), 10, 18, .9)
def rice(): return pile(WHITE, 48, 24, 1)
def chana(): return pile('#c9a064', 48, 24, 3)
def moong(): return pile('#7ab648', 48, 24, 4)
def rajma(): return pile('#a8442f', 48, 24, 5)
def seeds(): return pile('#b9854a', 46, 22, 6)
def flour(): return pile('#f5ecd8', 52, 26, 7)
def salt(): return pile(WHITE, 46, 24, 8)
def soil(): return pile('#6b4a3a', 52, 26, 9)
def sand(): return pile('#e3c98a', 52, 26, 10)
def pebbles(): return ''.join(el(x, y, r, r * .75, c) for x, y, r, c in ((-30, 8, 20, GREY), (6, 14, 24, '#a9a9b3'), (36, 6, 16, '#b6a79a'), (-8, -16, 18, '#9b9bab'), (22, -20, 14, '#c2b8ad')))
def turmeric(): return pile('#f2b81c', 46, 24, 11)
def tin(): return rect(-36, -40, 72, 84, STEEL, 6) + rect(-36, -40, 72, 14, '#9aa1ad', 5) + rect(-36, -4, 72, 26, ORG, 2)
def leaf(): return el(0, 0, 62, 34, GREEN, -25) + line([(-50, 22), (46, -22)], 3)
def leaves(): return shift(leaf(), -10, -18, .75) + shift(rot(leaf(), 70), 14, 20, .75)
def flower(): return ''.join(el(round(28 * math.cos(a * math.pi / 2.5)), round(28 * math.sin(a * math.pi / 2.5)), 22, 22, RED) for a in range(5)) + circ(0, 0, 14, YEL)
def hibiscus(): return flower() + thin(0, 0, 40, -30, YEL, 6)
def flowers3(): return shift(flower(), -40, 10, .6) + shift(''.join(el(round(28 * math.cos(a * math.pi / 3)), round(28 * math.sin(a * math.pi / 3)), 20, 20, PURPLE) for a in range(6)) + circ(0, 0, 12, YEL), 10, -20, .6) + shift(''.join(el(round(28 * math.cos(a * math.pi / 2)), round(28 * math.sin(a * math.pi / 2)), 20, 20, ORG) for a in range(4)) + circ(0, 0, 12, YEL), 44, 22, .6)
def sprig(): return thin(0, 50, 0, -20, GREEN, 6) + el(-18, -4, 20, 11, GREEN, -30) + el(18, -18, 20, 11, GREEN, 30) + el(-14, -32, 18, 10, GREEN, -40) + el(14, 18, 18, 10, GREEN, 30)
def plant(): return rect(-34, 8, 68, 54, '#c8693a', 4) + rect(-40, 0, 80, 14, '#d77a48', 3) + thin(0, 0, 0, -40, GREEN, 6) + el(-20, -26, 22, 12, GREEN, -30) + el(20, -42, 22, 12, GREEN, 30) + el(-16, -50, 18, 10, GREEN, -50)
def potato(): return el(0, 0, 46, 34, '#c9a064', -12) + dot(-14, -8, 3, '#8a6a3a') + dot(12, 8, 3, '#8a6a3a') + dot(20, -12, 3, '#8a6a3a')
def onion(): return el(0, 8, 40, 36, '#e3a06a') + path('M-6,-26 Q0,-52 6,-26', GREEN, 4) + path('M-20,-14 Q-10,24 -4,40 M16,-12 Q10,24 4,40', 'none', 2)
def lemon(): return el(0, 0, 48, 32, YEL) + poly([(48, 0), (58, -4), (58, 4)], YEL)
def banana(): return path('M-56,-20 Q0,50 56,-26 L50,-34 Q0,26 -50,-32Z', YEL)
def greenbanana(): return path('M-56,-20 Q0,50 56,-26 L50,-34 Q0,26 -50,-32Z', GREEN)
def tomato(): return circ(0, 4, 34, RED) + el(0, -26, 16, 7, GREEN) + thin(0, -30, 0, -40, GREEN, 4)
def greentomato(): return circ(0, 4, 34, '#9bc86a') + el(0, -26, 16, 7, GREEN) + thin(0, -30, 0, -40, GREEN, 4)
def guava(): return circ(0, 0, 34, '#a8d070') + dot(0, -34, 4, '#6a8a3a')
def cabbage(): return circ(0, 0, 44, PURPLE) + path('M-30,-20 Q0,-6 30,-20 M-34,6 Q0,24 34,6', 'none', 3) + path('M0,-44 Q-4,0 0,44', 'none', 3)
def greens(): return thin(-20, 50, -4, -10, GREEN, 6) + thin(20, 50, 6, -10, GREEN, 6) + el(-10, -26, 24, 20, GREEN, -10) + el(14, -30, 24, 20, '#5fae4a', 10) + el(0, -48, 20, 14, GREEN)
def celery(): return ''.join(rot(rect(-8, -50, 16, 100, '#a8d070', 6), a) for a in (-12, 0, 12)) + el(0, -56, 30, 14, GREEN)
def lotus(): return rot(rect(-60, -14, 120, 28, '#d9b27a', 12) + ''.join(dot(x, 0, 4, INK) for x in (-30, -10, 10, 30)), -8)
def magnifier(): return circ(-14, -14, 32, SKY) + rot(rect(14, 12, 54, 14, BROWN, 6), 45, 14, 12)
def torch(): return rot(rect(-40, -14, 70, 28, '#444a60', 6) + rect(30, -20, 16, 40, STEEL, 3) + path('M46,-22 L72,-36 L72,36 L46,22Z', YEL), -20)
def umbrella(): return path('M-64,0 Q-60,-52 0,-54 Q60,-52 64,0 Q42,-12 32,0 Q16,-12 0,0 Q-16,-12 -32,0 Q-42,-12 -64,0Z', RED) + thin(0, 0, 0, 52, INK, 5) + path('M0,52 Q0,66 -14,62', 'none', 5)
def foil(): return path('M-56,-30 L52,-40 L60,32 L-48,40Z', '#e6eaf0') + thin(-30, -20, -10, 24, GREY, 2) + thin(10, -26, 24, 18, GREY, 2)
def paperclip(): return '<path d="M-30,20 L-30,-30 Q-30,-46 -14,-46 Q2,-46 2,-30 L2,30 Q2,42 -10,42 Q-22,42 -22,30 L-22,-20" fill="none" stroke="#8f98a8" stroke-width="5"/>'
def paperclips(): return shift(paperclip(), -22, 0, .8) + shift(rot(paperclip(), 30), 24, 0, .8)
def protractor(): return path('M-60,30 A60,60 0 0 1 60,30Z', SKY) + ''.join(thin(round(54 * math.cos(math.pi * k / 12)), round(30 - 54 * math.sin(math.pi * k / 12)), round(60 * math.cos(math.pi * k / 12)), round(30 - 60 * math.sin(math.pi * k / 12)), INK, 2) for k in range(13))
def compass(): return thin(0, -50, -26, 44, STEEL, 7) + thin(0, -50, 26, 44, STEEL, 7) + circ(0, -52, 9, RED) + poly([(-26, 44), (-32, 56), (-20, 52)], INK) + rect(20, 38, 10, 18, YEL, 2)
def marker(): return rot(rect(-50, -11, 100, 22, BLUE, 5) + rect(-60, -8, 14, 16, INK, 3) + rect(20, -11, 30, 22, '#2f6fa0', 3), -20)
def pen(): return rot(rect(-56, -7, 112, 14, '#2a2f45', 5) + poly([(56, -7), (70, 0), (56, 7)], INK), -15)
def colorpencils():
    return ''.join(shift(rot(rect(-65, -9, 100, 18, c, 3) + poly([(35, -9), (62, 0), (35, 9)], '#f3d6a8') + poly([(53, -3), (62, 0), (53, 3)], INK), -6), 0, y) for c, y in ((RED, -30), (GREEN, 0), (BLUE, 30)))
def dropper(): return rot(rect(-8, -16, 16, 60, '#bfe3f5', 4) + el(0, -26, 12, 16, RED) + poly([(-5, 44), (5, 44), (0, 58)], '#bfe3f5'), 10) + drop_(34, 40)
def drop_(x, y): return f'<path class="o" transform="translate({x} {y})" d="M0,-16 C9,-2 12,4 12,8 A12,12 0 0 1 -12,8 C-12,4 -9,-2 0,-16Z" fill="{BLUE}"/>'
def foodcolour(): return rect(-20, -28, 40, 64, BLUE, 6) + rect(-12, -42, 24, 16, WHITE, 3) + rect(-14, -6, 28, 22, WHITE, 2)
def thermometer(): return rect(-8, -62, 16, 100, WHITE, 8) + circ(0, 46, 16, RED) + thin(0, 46, 0, -20, RED, 6) + ''.join(thin(8, y, 16, y, INK, 2) for y in (-50, -38, -26, -14, -2, 10))
def diya(): return path('M-44,10 Q-30,40 0,40 Q30,40 44,10 Q50,0 36,-4 L-36,-4 Q-50,0 -44,10Z', '#c8693a') + thin(36, 0, 52, -16, INK, 4) + path('M52,-16 Q40,-40 56,-50 Q64,-30 52,-16Z', ORG)
def matchbox(): return rect(-44, -22, 88, 44, RED, 4) + rect(-36, -14, 72, 28, YEL, 2) + thin(-30, 0, 30, 0, INK, 2)
def ice(): return rect(-40, -22, 38, 38, SKY, 6) + rect(0, -8, 38, 38, SKY, 6) + rect(-26, 16, 34, 34, SKY, 6)
def envelope(): return rect(-52, -34, 104, 68, WHITE, 4) + path('M-52,-34 L0,8 L52,-34', 'none')
def envelopes(): return shift(envelope(), -14, -10, .8) + shift(rot(envelope(), 8), 14, 14, .8)
def cards(): return rot(rect(-34, -48, 68, 96, '#fff3b8', 6) + thin(-20, -24, 20, -24, GREY, 3) + thin(-20, -8, 20, -8, GREY, 3), -10) + shift(rot(rect(-34, -48, 68, 96, '#d6eef9', 6), 12), 34, 4, .9)
def slips(): return ''.join(rot(rect(-22, -12, 44, 24, WHITE, 3) + thin(-12, 0, 12, 0, GREY, 2), a, 0, 0).replace('<g', f'<g data-o="1"', 1) for a in ()) + ''.join(shift(rot(rect(-22, -12, 44, 24, WHITE, 3) + thin(-12, 0, 12, 0, GREY, 2), a), x, y) for a, x, y in ((-12, -20, -26), (8, 18, -10), (-4, -16, 6), (14, 22, 28), (-18, -24, 34)))
def cd(): return circ(0, 0, 46, '#dfe6f0') + circ(0, 0, 14, '#fff6e0') + path('M0,-46 A46,46 0 0 1 46,0', 'none', 3)
def cellophane(): return rot(rect(-40, -34, 62, 62, RED, 4), -8) + shift(rot(rect(-40, -34, 62, 62, BLUE, 4), 10), 30, 10) + shift(rect(-40, -34, 62, 62, YEL, 4), 10, 20)
def clayslab(): return rect(-52, -20, 104, 44, '#c8693a', 10) + el(0, -20, 52, 10, '#e08a5a')
def funnel(): return poly([(-44, -40), (44, -40), (8, 14), (-8, 14)], ORG) + rect(-8, 14, 16, 36, ORG, 2)
def spraybottle(): return rect(-28, -10, 56, 60, SKY, 10) + rect(-16, -34, 32, 24, STEEL, 4) + rect(12, -42, 34, 12, STEEL, 4)
def nail(): return rot(rect(-4, -42, 8, 84, STEEL, 2) + rect(-12, -50, 24, 8, STEEL, 2), 30)
def stickynotes(): return rect(-40, -34, 80, 72, YEL, 3) + rect(-34, -28, 80, 72, '#fff3b8', 3) + thin(-20, 0, 36, 0, GREY, 2)
def saladspinner(): return el(0, 6, 54, 40, WHITE) + el(0, -8, 54, 22, '#e4e8ee') + el(0, -8, 38, 14, SKY) + rect(-6, -34, 12, 14, RED, 3) + leaf_small()
def leaf_small(): return el(-12, -10, 14, 6, GREEN, -20) + el(12, -6, 14, 6, GREEN, 15)
def bucket(): return path('M-44,-34 L-34,50 L34,50 L44,-34Z', '#4aa3df') + el(0, -34, 44, 10, SKY) + '<path d="M-44,-34 Q0,-80 44,-34" fill="none" stroke="#1f2440" stroke-width="5"/>'
def mug(): return path('M-34,-40 L-30,40 L30,40 L34,-40Z', '#e8743b') + path('M34,-26 Q60,-26 56,0 Q52,22 32,22', 'none', 6) + el(0, -40, 34, 8, '#f4a07a')
def pot(): return path('M-40,-20 L-30,44 L30,44 L40,-20Z', '#c8693a') + rect(-46, -32, 92, 16, '#d77a48', 4)
def curd(): return cup() + el(0, -40, 34, 8, WHITE)
def blindfold(): return rect(-52, -18, 104, 36, '#444a60', 10) + path('M-52,0 Q-70,-8 -76,10 M52,0 Q70,-8 76,10', 'none', 4)
def tiffin(): return rect(-36, -30, 72, 76, STEEL, 6) + rect(-36, -30, 72, 14, '#e4e8ee', 4) + thin(-36, 4, 36, 4, INK, 2) + thin(-36, 26, 36, 26, INK, 2)
def tilebox(): return rect(-54, -34, 108, 68, '#f0f4f8', 6) + thin(-54, 0, 54, 0, GREY, 3) + thin(0, -34, 0, 34, GREY, 3)
def cardboard(): return rot(rect(-56, -38, 112, 76, '#c9a064', 3) + thin(-50, -10, 50, -10, '#a9824a', 3) + thin(-50, 10, 50, 10, '#a9824a', 3), -4)
def capcoin(): return circ(0, 0, 26, RED) + circ(0, 0, 18, '#c44630')
def caps(): return shift(capcoin(), -28, -14, .8) + shift(capcoin(), 28, -14, .8) + shift(capcoin(), -28, 26, .8) + shift(capcoin(), 28, 26, .8)
def bagplastic(): return path('M-40,50 L-44,-20 Q-40,-50 0,-52 Q40,-50 44,-20 L40,50Z', '#e9f4fb') + thin(-20, -30, 20, -30, GREY, 3)
def box(): return rect(-52, -32, 104, 64, '#c9a064', 4) + rect(-52, -32, 104, 14, '#a9824a', 3)
def pouch(): return path('M-34,40 Q-44,-10 -14,-34 L14,-34 Q44,-10 34,40Z', '#b86bd1') + thin(-14, -34, 14, -34, INK, 3)
def sock(): return path('M-24,-50 L16,-50 L16,10 Q50,18 40,40 Q20,52 -24,36Z', '#e8743b') + thin(-24, -40, 16, -40, WHITE, 6)
def pen_barrel(): return rot(rect(-60, -8, 120, 16, '#4aa3df', 5) + rect(-60, -8, 14, 16, INK, 3), -10)
def bag_coins(): return path('M-34,40 Q-44,-4 -14,-26 L14,-26 Q44,-4 34,40Z', '#d9b27a') + thin(-14, -26, 14, -26, INK, 3) + circ(0, 14, 12, YEL)
def nailpolish(): return rect(-18, -10, 36, 44, RED, 6) + rect(-8, -34, 16, 26, INK, 3)
def lamp(): return path('M-26,-6 L26,-6 L16,-50 L-16,-50Z', YEL) + rect(-6, -6, 12, 56, STEEL, 3) + rect(-30, 46, 60, 10, STEEL, 3)
def whiteball(): return circ(0, 0, 34, WHITE) + el(-10, -12, 8, 5, '#eef2f6', -30)
def straight_stick(): return rot(rect(-6, -62, 12, 124, BROWN, 3), 8)
def lazysusan(): return el(0, 10, 66, 28, '#d9b27a') + el(0, 4, 66, 28, '#e8c58f') + circ(0, 4, 6, BROWN)
def washer(): return circ(0, 0, 22, STEEL) + circ(0, 0, 9, TABLE)
def fan(): return circ(0, 0, 44, WHITE) + ''.join(rot(el(0, -24, 12, 22, SKY), a) for a in (0, 120, 240)) + circ(0, 0, 8, STEEL)
def eraser(): return rot(rect(-34, -16, 68, 32, PINK, 6) + rect(-34, -16, 22, 32, BLUE, 5), -8)
def stripset(): return rot(rect(-8, -62, 16, 124, WHITE, 2), -8) + shift(rot(rect(-8, -62, 16, 124, '#fff6e0', 2), 8), 26, 4)
def paperstrip(): return stripset()
def beans(): return rajma()
def coconut(): return circ(0, 0, 36, '#7a5230') + dot(-10, -8, 4, '#3a2a18') + dot(8, -10, 4, '#3a2a18') + dot(-1, 4, 4, '#3a2a18')
def husk(): return el(0, 0, 56, 30, '#a9824a', -10) + ''.join(thin(-40 + k * 14, -10 + k * 2, -34 + k * 14, 12, '#7a5230', 2) for k in range(6))
def seedpacket(): return rect(-34, -50, 68, 100, '#fff3b8', 4) + circ(0, -10, 16, GREEN) + thin(-20, 24, 20, 24, GREY, 3) + thin(-20, 36, 20, 36, GREY, 3)
def jackfruitseeds(): return ''.join(el(x, y, 17, 12, '#f1d9b0', a) for x, y, a in ((-26, -14, 10), (4, -22, -20), (28, 0, 30), (-20, 18, -10), (10, 22, 20)))
def pumpkin(): return el(0, 4, 50, 38, ORG) + path('M-20,-30 Q-26,4 -18,40 M0,-34 Q0,4 0,42 M20,-30 Q26,4 18,40', 'none', 2) + rect(-6, -46, 12, 14, GREEN, 3)
def milk(): return jug() 
def pan(): return el(0, 10, 52, 30, '#4a4f5c') + rect(46, 4, 40, 10, '#4a4f5c', 4)
def yeast(): return rect(-24, -34, 48, 68, '#e8d9b0', 5) + rect(-18, -20, 36, 22, '#fff6e0', 2)
def sugar(): return salt()
def tally(): return rect(-46, -52, 92, 104, WHITE, 3) + ''.join(thin(-46, y, 46, y, GREY, 2) for y in range(-36, 52, 14)) + thin(-10, -52, -10, 52, GREY, 2) + ''.join(thin(x, y, x, y + 8, INK, 3) for x, y in ((6, -34), (14, -34), (22, -34), (6, -20), (14, -20)))
def crops(): return cards()
def tokens(): return ''.join(circ(x, y, 14, c) for x, y, c in ((-30, -10, GREEN), (0, 14, GREEN), (28, -8, GREEN), (-8, -34, GREEN)))
def potatostrips(): return ''.join(rect(-60 + k * 32, -34, 18, 68, '#e8d28a', 4) for k in range(4))
def slide(): return rect(-52, -20, 104, 40, '#d6eef9', 3) + rect(-12, -12, 24, 24, '#ffffff', 2)
def lantana(): return ''.join(circ(x, y, 12, c) for x, y, c in ((-22, 10, ORG), (0, 0, PINK), (22, 12, YEL), (-8, -26, ORG), (14, -22, RED))) + thin(0, 24, 0, 52, GREEN, 6)
def cottonbud(): return rot(rect(-50, -4, 100, 8, '#d9b27a', 3) + el(-52, 0, 10, 8, WHITE) + el(52, 0, 10, 8, WHITE), -20)
def cottonwool(): return circ(-16, 4, 24, WHITE) + circ(14, -6, 26, WHITE) + circ(20, 22, 20, WHITE)
def kitchenscale(): return rect(-52, -4, 104, 40, STEEL, 8) + rect(-30, -34, 60, 30, '#e4e8ee', 4) + rect(-22, 8, 44, 14, '#cfe8a8', 2)
def fridge(): return rect(-30, -56, 60, 112, '#e4e8ee', 6) + thin(-30, -10, 30, -10, INK, 3) + thin(18, -40, 18, -20, INK, 4)
def tubs(): return shift(jar(), -30, 4, .75) + shift(jar(), 30, 4, .75)
def beetroot(): return circ(0, 6, 34, '#8a2a4a') + path('M-6,-26 Q0,-56 10,-30', GREEN, 4)
def honey(): return jar() + rect(-30, -10, 60, 58, '#e3a02a', 8)
def oilbottle(): return rect(-22, -30, 44, 80, '#f2d24a', 8) + rect(-9, -52, 18, 24, YEL, 3)
def bagpaper(): return rect(-38, -48, 76, 96, '#d9b27a', 4) + path('M-38,-48 L-26,-34 L26,-34 L38,-48', 'none')
def cabbagewater(): return tumbler(True, PURPLE)
def liquids(): return shift(tumbler(True, YEL), -44, 0, .6) + shift(tumbler(True, PINK), 0, 0, .6) + shift(tumbler(True, GREEN), 44, 0, .6)
def ninecups(): return ''.join(shift(tumbler(True, c), -50 + 50 * (k % 3), -48 + 50 * (k // 3), .36) for k, c in enumerate((PURPLE, PINK, GREEN, YEL, ORG, RED, PURPLE, YEL, GREEN)))
def threecups(): return shift(tumbler(True, PURPLE), -48, 0, .65) + shift(tumbler(True, YEL), 0, 0, .65) + shift(tumbler(True, RED), 48, 0, .65)
def twocups(): return shift(tumbler(True, SKY), -34, 0, .75) + shift(tumbler(True, SKY), 34, 0, .75)
def twobags(): return shift(bagplastic(), -30, 0, .8) + shift(bagplastic(), 30, 0, .8)
def twotins(): return shift(tin(), -34, 0, .8) + shift(tin(), 34, 0, .8)
def twokatori(): return shift(katori(), -30, 0, .7) + shift(katori(), 34, 6, .7)
def threebowls(): return shift(katori(), -44, 6, .55) + shift(katori(), 0, 6, .55) + shift(katori(), 44, 6, .55)
def threekatori(): return threebowls()
def sixbottles(): return ''.join(shift(bottle(), x, y, .5) for x, y in ((-48, -22), (0, -22), (48, -22), (-48, 34), (0, 34), (48, 34)))
def fourtubs(): return ''.join(shift(jar(), x, y, .5) for x, y in ((-34, -28), (34, -28), (-34, 30), (34, 30)))
def fourjars(): return fourtubs()
def twojars(): return tubs()
def threejars(): return shift(jar(), -50, 0, .6) + shift(jar(), 0, 0, .6) + shift(jar(), 50, 0, .6)
def twoplants(): return shift(plant(), -34, 0, .7) + shift(plant(), 34, 0, .7)
def sixtomatoes(): return ''.join(shift(greentomato(), x, y, .5) for x, y in ((-42, -26), (0, -26), (42, -26), (-42, 26), (0, 26), (42, 26)))
def threefruits(): return shift(banana(), -36, 14, .6) + shift(guava(), 30, -10, .7) + shift(tomato(), 30, 36, .5)
def fourleaves(): return ''.join(shift(rot(leaf(), a), x, y, .5) for a, x, y in ((-20, -36, -26), (20, 36, -26), (-20, -36, 30), (20, 36, 30)))
def sixstrips(): return ''.join(shift(rot(rect(-34, -7, 68, 14, '#fff3b8', 2), a), x, y) for a, x, y in ((-5, 0, -42), (4, 0, -26), (-3, 0, -10), (5, 0, 6), (-4, 0, 22), (3, 0, 38)))
def fivesheets(): return shift(rot(paper(), -8), -22, 0, .8) + shift(rot(paper(), 6), 22, 0, .8)
def notebook(): return rect(-44, -54, 88, 108, '#4aa3df', 6) + rect(-44, -54, 12, 108, '#2f6fa0', 4) + rect(-20, -34, 56, 30, WHITE, 3)
def columnsheet(): return rect(-50, -54, 100, 108, WHITE, 3) + thin(0, -54, 0, 54, INK, 3) + thin(-50, -34, 50, -34, INK, 3)
def newspaper(): return rect(-52, -52, 104, 104, '#ececec', 3) + thin(-40, -36, 40, -36, INK, 6) + ''.join(thin(-40, y, 40, y, GREY, 3) for y in (-14, 0, 14, 28))
def thread(): return string()
def label(): return rect(-30, -14, 60, 28, WHITE, 3) + thin(-18, 0, 18, 0, GREY, 3)
def pins(): return thin(-20, 30, -20, -20, STEEL, 5) + circ(-20, -26, 8, RED) + thin(20, 30, 20, -20, STEEL, 5) + circ(20, -26, 8, BLUE)
def biscuits(): return circ(-20, -10, 24, '#e0b070') + circ(22, 14, 24, '#e0b070') + ''.join(dot(x, y, 2.5, '#8a6a3a') for x, y in ((-26, -16), (-14, -6), (16, 8), (28, 18), (22, 22)))
def knife(): return rot(rect(-60, -8, 74, 16, '#e4e8ee', 4) + rect(14, -9, 44, 18, BROWN, 5), -10)
def paintbrush(): return rot(rect(-60, -5, 80, 10, BROWN, 3) + rect(20, -7, 16, 14, STEEL, 2) + path('M36,-7 L62,0 L36,7Z', RED), -15)

# ---------- kit lists: unit id -> {slot key: 'object object*count object=Label ...'} ----------
KITS = {
 'sci.motion.describing-motion.L4': {'e1': 'tumbler=Water towel string cloth paper pencil', 'a1': 'coin tapemeasure paper pencil', 'a2': 'chair maskingtape tapemeasure', 'p1': 'maskingtape tapemeasure book squared ruler', 'ch1': 'car cup=Cargo book sponge maskingtape spoon tray paper'},
 'sci.motion.momentum.L4': {'e1': 'coinrow*15 ruler tape paper pencil', 'a1': 'twotins rice book', 'a3': 'marble book smallbook ruler tilebox', 'a4': 'ball dough plate ruler', 'a5': 'car book books clay rubberband ruler', 'p1': 'car paper tape scissors ruler', 'ch1': 'car balloon coin rubberband ruler paper pencil'},
 'sci.motion.newtons-laws.L4': {'c1': 'cardboard caps rubberband bottle phone'},
 'sci.motion.speed.L4': {'e1': 'car book books tapemeasure maskingtape phone', 'e2': 'tapemeasure maskingtape phone paper pencil', 'p1': 'bowl moong cloth tumbler stripset'},
 'sci.motion.spinning.L4': {'e1': 'pen_barrel string bag_coins pouch coin*2 phone', 'a1': 'string sock coin*10', 'a2': 'kadai marble', 'a3': 'bucket mug phone', 'a4': 'saladspinner umbrella newspaper', 'p1': 'pen_barrel coin*4 maskingtape phone'},
 'sci.motion.swings-and-pendulums.L4': {'c1': 'ruler coin pencil tape phone calculator'},
 'sci.order-chaos.cause-and-effect.L4': {'e2': 'balloon string straw chair*1 tape tapemeasure peg', 'a1': 'paper pencil', 'a2': 'sixstrips pencil columnsheet', 'a3': 'paper pencil', 'p1': 'notebook pencil fivesheets', 'ch1': 'rubberbands ruler tape rice=Rice nail pencil'},
 'sci.order-chaos.chance.L4': {'e2': 'dice steelcup towel tally pencil squared', 'a2': 'slips katori tally pencil', 'a3': 'rice squared tray pencil calculator plate', 'p1': 'phone tally pencil calculator'},
 'sci.order-chaos.entropy.L4': {'e1': 'coin*6 slips die coin*12 squared pencil', 'e2': 'twocups=cool_/_warm foodcolour dropper jug', 'a1': 'rubberband clock', 'a2': 'coin*4 paper pencil', 'a3': 'slips katori paper pencil', 'p1': 'salt jug tray spoon magnifier paper pencil', 'ch1': 'rice sieve tray paper clock threebowls paper pencil'},
 'sci.order-chaos.order-and-chaos.L4': {'e1': 'marble kadai bowl newspaper towel paper pencil', 'e2': 'jar_open rice rajma towel clock', 'a1': 'squared pencil ruler', 'a2': 'twocups foodcolour spoon clock paper', 'a3': 'pencil paper thread ruler', 'p1': 'salt jar_open plate magnifier paper pencil', 'ch1': 'marble cardboard cup tape books funnel tally pencil'},
 'sci.order-chaos.zero-sum.L4': {'e1': 'chana twokatori paper pencil', 'a1': 'sixstrips pencil columnsheet', 'a3': 'paper pencil', 'p1': 'notebook pencil fivesheets'},
 'sci.patterns-symmetry.fractals-and-spirals.L4': {'c1': 'squared pencil ruler colorpencils eraser calculator'},
 'sci.patterns-symmetry.symmetry-in-nature.L4': {'c1': 'paper katori compass pencil eraser colorpencils ruler protractor'},
 'sci.planet-earth.landforms.L4': {'e1': 'newspaper tape ruler paper scissors string pencil pen', 'a1': 'ruler paper pencil table', 'a3': 'tray book jug soil sand spoon', 'a4': 'paper pencil', 'ch1': 'cardboard bagplastic bowl soil bottle_dry leaves'},
 'sci.planet-earth.maps-and-directions.L4': {'e2': 'paper ruler pencil compass coin slips eraser', 'a2': 'notebook pencil squared colorpencils compass', 'a3': 'clayslab box jug marker ruler paper pencil', 'a7': 'tapemeasure ruler paper cardboard scissors tape pencil notebook'},
 'sci.planet-earth.rocks.L4': {'e1': 'flour plate leaf spoon cup', 'a3': 'bottle_dry soil sand pebbles jug funnel', 'a4': 'paper pencil', 'a5': 'cloth*4 books table', 'a6': 'sponge tilebox tray cup spoon', 'p1': 'string ruler label', 'ch1': 'soil sieve jug spoon paper pencil'},
 'sci.planet-earth.soil-and-crops.L4': {'a7': 'jar soil cup jug pen', 'c1': 'plant bottle string bucket pencil plate ruler notebook', 'c2': 'cards paper pencil eraser tokens notebook'},
 'sci.planet-earth.structure-of-earth.L4': {'e1': 'flour jug bowl spoon tray coin clock', 'e2': 'fourtubs tape label rice sand', 'a2': 'bottle honey oilbottle spoon paper pencil', 'a3': 'paperstrip ruler colorpencils pencil', 'p1': 'pen ruler magnifier notebook pencil', 'ch1': 'cardboard bottle string pen scissors paper'},
 'sci.planet-earth.volcanoes-and-earthquakes.L4': {'e1': 'box rubberband string cloth tapemeasure paper pencil', 'e2': 'steelcup flour straw plate spoon jug', 'a1': 'paper ruler pencil', 'a2': 'plate curd biscuits bowl_water', 'a4': 'paper pencil', 'c1': 'newspaper tape lemon tray ruler smallbook pencils'},
 'sci.plants.colours-of-fruit-and-flowers.L4': {'e1': 'cabbage turmeric beetroot lemon sugar ninecups paper', 'e2': 'sixtomatoes banana bagpaper plate label colorpencils', 'e3': 'greens stripset jar_open bottle cup', 'a2': 'cabbage plate paper lemon cottonbud', 'a4': 'flowers3 paper pencil magnifier', 'a5': 'paper colorpencils scissors tape', 'a6': 'lantana paper pencil', 'p1': 'greenbanana guava plate colorpencils notebook foodcolour', 'p2': 'turmeric stripset paintbrush foil paperclips', 'ch1': 'cabbagewater liquids colorpencils', 'ch2': 'threefruits paper pencil kitchenscale ruler'},
 'sci.plants.inside-plants.L4': {'e1': 'fourleaves tape string pencil label', 'a1': 'potatostrips twocups salt spoon label', 'a2': 'balloon tape paper pencil', 'a3': 'celery foodcolour twocups magnifier paper pencil', 'a4': 'onion paper cottonwool magnifier plate pencil', 'p1': 'plant twobags string pencil paper', 'ch1': 'sixstrips bagplastic tape pencil bowl_water kitchenscale'},
 'sci.plants.photosynthesis.L4': {'e1': 'fourjars cabbage sieve spoon straw plant lemon', 'e2': 'threejars jug cloth', 'e3': 'jug threecups bowl ice thermometer magnifier', 'a1': 'leaf nailpolish tape slide magnifier', 'a2': 'plant squared magnifier colorpencils', 'a3': 'diya matchbox spoon bowl_water paper', 'a4': 'clock notebook pencil', 'a5': 'squared pencil', 'p1': 'jar_open pebbles soil twoplants spoon ruler', 'c1': 'paper pencil beans cards'},
 'sci.plants.plant-senses.L4': {'e1': 'moong threekatori cottonwool box cellophane scissors', 'a2': 'paperstrip tape ruler pencil scissors', 'a3': 'notebook pencil plant', 'p1': 'twoplants cloth string tray pencil ruler', 'ch1': 'ruler pencil eraser straw string paper tape'},
 'sci.plants.plant-variety.L4': {'e1': 'potato knife turmeric tubs', 'e3': 'threecups nail soil seeds spoon plate ruler', 'a2': 'notebook pencil phone', 'a5': 'sprig newspaper books paper tape', 'c1': 'plant bottle string nail mug pot', 'c2': 'paper pencil cards'},
 'sci.plants.water-transport.L4': {'c1': 'twocups plate soil salt jug seeds'},
 'sci.plants.what-plants-need.L4': {'e1': 'threecups jug soil sand spoon notebook', 'e2': 'threejars rajma cards foodcolour jug ruler', 'e3': 'twojars sprig jug oilbottle spoon', 'a1': 'jar soil jug ruler marker', 'a2': 'plate soil leaves notebook pencil', 'a4': 'notebook magnifier paper', 'a5': 'bottle scissors jug label ruler', 'a6': 'lotus bowl_water knife magnifier notebook', 'p1': 'bottle leaves soil spraybottle notebook', 'c1': 'bottle soil jug plate books', 'c2': 'paper pencil slips beans cards'},
 'sci.seeds-and-life-cycles.plant-life-cycle.L4': {'c2': 'greens jar banana label'},
 'sci.seeds-and-life-cycles.pollination.L4': {'a1': 'paper pencil flowers3', 'a2': 'hibiscus paper pencil', 'ch1': 'capcoin nail turmeric paper cottonbud pencil'},
 'sci.seeds-and-life-cycles.seed-dispersal.L4': {'e2': 'stripset paperclips scissors phone pencil paper', 'a2': 'stripset bowl_water cottonbud plate pencil paper', 'a3': 'bowl_water husk rajma coconut paper pencil clock', 'p1': 'moong cup tray soil ruler', 'ch1': 'paperclips paper sock bowl_water phone scissors'},
 'sci.seeds-and-life-cycles.seeds-and-germination.L4': {'a1': 'chana foodcolour cup potato cabbage plate cloth', 'a2': 'paper pencil calculator seedpacket', 'a3': 'jackfruitseeds chana kitchenscale pot plate', 'p1': 'pumpkin sieve newspaper envelopes pen ruler', 'c1': 'tiffin cup chana salt kitchenscale', 'c2': 'ninecups sand towel moong spoon ruler'},
 'sci.senses.five-senses.L4': {'e2': 'sixbottles jug cloth tape pencil towel', 'a1': 'katori lemon clock paper pencil', 'c1': 'pencil paper clock blindfold table'},
 'sci.senses.more-senses.L4': {'e2': 'newspaper slips chair phone', 'e3': 'ice cloth bowl phone paper', 'a1': 'umbrella chair', 'a4': 'phone chair paper pencil', 'a5': 'twocups cloth jug thermometer fan phone', 'a6': 'threecups jug towel blindfold paper pencil', 'c1': 'paper pencil torch cloth cardboard tape chair', 'c2': 'threecups jug foil tape scissors paper pencil'},
 'sci.senses.perception.L4': {'e1': 'paper ruler pen phone pencil chair', 'e2': 'tray box cardboard chair paper pencil', 'a3': 'paper pen katori ruler pencil', 'c1': 'paper scissors cloth phone'},
 'sci.sky.birth-of-solar-system.L4': {'e1': 'flour plate rice ruler bowl_water paper pencil', 'a1': 'string tapemeasure stickynotes pencil', 'a2': 'sixstrips bowl tray squared pencil', 'a3': 'tray flour turmeric marble ruler newspaper', 'ch1': 'biscuits jar cottonwool rubberband bagplastic tapemeasure'},
 'sci.sky.exploring-space.L4': {'c1': 'cup plate straw rubberband string cottonwool bagplastic coin tape scissors', 'c2': 'paper pencil colorpencils'},
 'sci.sky.history-of-astronomy.L4': {'e2': 'lamp whiteball chair string maskingtape paper pencil', 'e3': 'cardboard protractor straw thread washer tape scissors', 'a1': 'cardboard paper pins thread pencil ruler', 'a2': 'cardboard protractor pencil clay books phone ruler', 'a4': 'paper pencil calculator', 'p1': 'lazysusan books ruler string maskingtape', 'c1': 'straight_stick paper maskingtape phone', 'c2': 'paper pencil'},
 'sci.sky.life-beyond-earth.L4': {'e1': 'fourjars balloon yeast sugar jug bowl_water pan', 'e2': 'twokatori milk curd tiffin fridge thermometer', 'a2': 'squared ruler pencil colorpencils', 'a3': 'paper pencil calculator', 'a4': 'cd torch cellophane paper', 'a5': 'paper pencil cards', 'p1': 'newspaper colorpencils paper pencil', 'c1': 'spraybottle paper tape tray clock', 'c2': 'paper pencil coin*10 cards'},
 'sci.sky.moon-phases.L4': {'c1': 'paper pencil ball torch'},
 'sci.sky.other-worlds.L4': {'e1': 'ruler pencil coin*7 tape thread paper', 'e2': 'squared katori ruler pencil paper', 'a1': 'paperstrip ruler pen tape', 'a2': 'paper pencil ruler colorpencils', 'a3': 'paper pencil slips', 'p1': 'paper squared colorpencils ruler'},
 'sci.sky.solar-system.L4': {'c1': 'cup*6 paper string tapemeasure tomato newspaper'},
 'sci.sky.stargazing.L4': {'c1': 'book ruler tapemeasure string'},
 'sci.sky.stars-and-galaxies.L4': {'e1': 'torch phone tapemeasure maskingtape', 'e2': 'box pencil torch paper', 'a2': 'paper colorpencils', 'a3': 'rice ruler paper', 'a4': 'paperstrip pencil ruler', 'p1': 'notebook pencil colorpencils', 'ch1': 'cup phone pins cellophane paper ruler'},
 'sci.sky.sun-moon-stars.L4': {'e2': 'torch ball paper pencil', 'a1': 'paper pencil label', 'p1': 'paperstrip colorpencils ruler paper', 'ch1': 'paper pencil calculator squared'},
 'sci.sky.the-sun.L4': {'c1': 'cardboard pencil clay protractor book'},
 'sci.sound.doppler-and-shock.L4': {'e1': 'phone sock pouch string', 'a1': 'paper pencil colorpencils', 'a3': 'paper pencil', 'p1': 'paper pencil phone', 'ch1': 'torch phone string tin*2 spoon towel maskingtape'},
}

# ---------- layout ----------
GRID = {1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (2, 2), 5: (3, 2), 6: (3, 2), 7: (4, 2), 8: (4, 2), 9: (3, 3)}

def thing(spec):
    name, _, lab = spec.partition('=')
    name, _, n = name.partition('*')
    fn = globals()[name]
    if not n: body = fn()
    elif name in ('coin', 'coinrow'): body = fn(int(n))
    else:
        c = 2 if int(n) <= 4 else 3
        body = ''.join(shift(fn(), (k % c - (c - 1) / 2) * 44, (k // c - .5) * 40, .55) for k in range(int(n)))
    return body, lab.replace('_', ' ')

def kit(specs):
    items = [thing(x) for x in specs.split()][:9]
    cols, rows = GRID[len(items)]
    cw, ch = 700 / cols, 500 / rows
    sc = min(cw / 155, ch / 135, 1.45)
    b = rect(40, 50, 720, 510, TABLE, 30)
    for k, (body, lab) in enumerate(items):
        x, y = 50 + cw * (k % cols + .5) + 0, 60 + ch * (k // cols + .5)
        b += shift(body, round(x), round(y - (14 if lab else 0)), round(sc, 2))
        if lab: b += text(round(x), round(y + 62 * sc), lab, 's')
    return b

def build():
    return {f'{u}__flow.{k}': wrap(kit(v)) for u, d in KITS.items() for k, v in d.items()}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in build().items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
