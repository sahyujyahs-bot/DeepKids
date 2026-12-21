"""Flat-lay set-up pictures (objects only, flat style) for the flow.* slots of twelve science units.
python3 app/build/drawings_py/l45_h712.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#ffffff'
PAPER, CREAM, DKB, TAN = '#fffdf5', '#fff1c9', '#6b4a3a', '#e8cf9a'

def R(x, y, w, h, f, r=6, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def P(d, f='none', w=None, st=''):
    s = (f'stroke-width:{w};' if w else '') + st
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{s}"' if s else '') + '/>'
def L(pts, col=INK, w=4): return line(pts, w, f'stroke="{col}"')
def rot(b, a, cx=0, cy=0): return f'<g transform="rotate({a} {cx} {cy})">{b}</g>'

# ---- objects: each drawn around (0,0), about 140 wide and 120 tall at most ----
def paper(lines=3, w=100, h=120, f=PAPER):
    b = R(-w / 2, -h / 2, w, h, f, 3)
    for i in range(lines): b += L([(-w / 2 + 14, -h / 2 + 24 + i * 20), (w / 2 - 14, -h / 2 + 24 + i * 20)], '#b9b2a0', 3)
    return b
def paperline(): return paper(0) + L([(-50, 0), (50, 0)], RED, 5)
def squared(w=110, h=110):
    b = R(-w / 2, -h / 2, w, h, '#f4fbff', 3)
    for i in range(1, 5):
        b += L([(-w / 2, -h / 2 + i * h / 5), (w / 2, -h / 2 + i * h / 5)], '#9fc7e0', 2) + L([(-w / 2 + i * w / 5, -h / 2), (-w / 2 + i * w / 5, h / 2)], '#9fc7e0', 2)
    return b
def pencil_h(col=YEL, ln=130):
    h = ln / 2
    return (R(-h + 14, -9, ln - 38, 18, col, 2) + poly([(h - 24, -9), (h, 0), (h - 24, 9)], '#f2d6a0') + poly([(h - 10, -3), (h, 0), (h - 10, 3)], INK)
            + R(-h, -9, 16, 18, PINK, 3) + R(-h + 14, -9, 5, 18, '#b9b9c2', 0))
def pencil(): return rot(pencil_h(), -28)
def pencils(): return rot(pencil_h(YEL), -34) + rot(pencil_h(BLUE), -18)
def colpencils(): return rot(pencil_h(RED), -38, 0, 0) + rot(pencil_h(GREEN), -22) + rot(pencil_h(BLUE), -6)
def pen(): return rot(R(-60, -8, 100, 16, BLUE, 4) + poly([(40, -8), (62, 0), (40, 8)], '#dfe9f2') + R(-60, -8, 14, 16, '#2b6fa8', 3) + L([(-30, -14), (-30, 14)], BLUE, 5), -25)
def marker(): return rot(R(-58, -11, 100, 22, INK, 4) + R(42, -9, 18, 18, '#555a70', 3) + R(-58, -11, 36, 22, '#3a3f5c', 3), -22)
def ruler(w=140):
    b = R(-w / 2, -16, w, 32, '#ffe9a8', 3)
    for i in range(1, 14): b += L([(-w / 2 + i * w / 14, -16), (-w / 2 + i * w / 14, -16 + (13 if i % 5 == 0 else 8))], INK, 2)
    return rot(b, -10)
def measuretape(): return circ(0, 0, 44, YEL) + circ(0, 0, 16, CREAM) + L([(28, 34), (62, 48), (66, 22)], YEL, 12) + L([(28, 34), (62, 48)], INK, 3)
def notebook(col=BLUE): return R(-52, -62, 104, 124, col, 6) + R(-44, -40, 70, 30, CREAM, 3) + ''.join(circ(-52, -48 + i * 24, 5, WHITE) for i in range(5))
def phone(light=False):
    b = R(-30, -58, 60, 116, '#3a3f5c', 10) + R(-23, -46, 46, 84, '#cfe9f7', 3) + circ(0, 48, 5, GREY)
    if light: b += poly([(-23, -46), (23, -46), (10, -10), (-10, -10)], '#fff3b0') + circ(0, -24, 8, YEL)
    return b
def phonetimer(): return phone() + circ(0, -4, 20, WHITE) + L([(0, -4), (0, -18)], INK, 3) + L([(0, -4), (10, 2)], RED, 3)
def clock(sec=True):
    b = circ(0, 0, 54, WHITE) + ''.join(L([(math.sin(a * math.pi / 6) * 42, -math.cos(a * math.pi / 6) * 42), (math.sin(a * math.pi / 6) * 49, -math.cos(a * math.pi / 6) * 49)], INK, 3) for a in range(12))
    b += L([(0, 0), (0, -28)], INK, 5) + L([(0, 0), (22, 8)], INK, 5)
    if sec: b += L([(0, 0), (-22, -30)], RED, 3)
    return b + dot(0, 0, 5)
def stopwatch(): return R(-8, -66, 16, 14, GREY, 3) + circ(0, 0, 48, '#dfe3ec') + circ(0, 0, 38, WHITE) + L([(0, 0), (0, -28)], INK, 4) + L([(0, 0), (16, 10)], RED, 3) + dot(0, 0, 4)
def coin(r=30): return circ(0, 0, r, '#e7c24a') + f'<circle cx="0" cy="0" r="{r * .68}" fill="none" stroke="#b8932a" stroke-width="3"/>'
def coins(n=10):
    pts = [(-52, -30), (-22, -34), (10, -30), (42, -34), (-40, 4), (-8, 8), (26, 4), (56, 8), (-24, 42), (14, 42)][:n]
    return ''.join(g(coin(17), x, y) for x, y in pts)
def coins_sized(): return g(coin(36), -30, 10) + g(coin(24), 36, -20) + g(coin(16), 40, 34)
def rupee(): return g(coin(22), -26, 0) + g(coin(22), 26, 14) + g(coin(22), 0, -28)
def tray(w=150, h=100): return R(-w / 2, -h / 2, w, h, STEEL, 12) + R(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24, '#e4e8ef', 6)
def tray_water(): return tray() + R(-60, -36, 120, 72, SKY, 6)
def tray_soil(): return tray() + R(-60, -36, 120, 72, '#8a5a3a', 6)
def tray_boat(): return tray_water() + g(paperboat(), 0, -2, 0.55)
def bowl(f=STEEL, inner='#e4e8ef', r=50): return circ(0, 0, r, f) + circ(0, 0, r - 10, inner)
def bowl_water(): return bowl(inner=SKY)
def bowls(): return g(bowl(r=38), -34, 10) + g(bowl(r=38), 38, -14)
def katori(): return bowl(r=34)
def plate(): return circ(0, 0, 56, STEEL) + circ(0, 0, 40, '#e4e8ef')
def darkplate(): return circ(0, 0, 56, '#3a3f5c') + circ(0, 0, 40, '#4b5170')
def glass_water(): return R(-26, -48, 52, 96, '#eaf6fd', 6) + R(-22, -10, 44, 54, SKY, 4)
def glass_empty(): return R(-26, -48, 52, 96, '#eaf6fd', 6) + L([(-14, -36), (-14, 20)], WHITE, 5)
def glass_tall(): return R(-26, -62, 52, 124, '#eaf6fd', 6) + R(-22, -56, 44, 14, '#fbf2d5', 3)
def glass_layers(): return R(-26, -62, 52, 124, '#eaf6fd', 6) + R(-22, 20, 44, 38, '#e0932a', 4) + R(-22, -12, 44, 32, '#e8c64a', 4) + R(-22, -44, 44, 32, '#f6e9a8', 4)
def glasses3(): return g(glass_water(), -50, 0, .8) + g(glass_water(), 0, 0, .8) + g(glass_water(), 50, 0, .8)
def cups_small(): return g(bowl(WHITE, '#f4e9d2', 30), -32, 10) + g(bowl(WHITE, '#f4e9d2', 30), 32, -10)
def cup_water(): return bowl(WHITE, SKY, 42) + R(40, -8, 22, 16, WHITE, 8)
def mug(): return R(-36, -42, 72, 84, '#e8754a', 8) + P('M36,-22 C70,-22 70,18 36,18', 'none', 9) + R(-30, -36, 60, 12, '#fbe7c9', 5)
def jug(): return R(-34, -50, 68, 100, '#eaf6fd', 8) + R(-30, -6, 60, 52, SKY, 4) + P('M34,-34 C66,-34 66,12 34,12', 'none', 8)
def measjug(): return jug() + ''.join(L([(-34, y), (-18, y)], INK, 3) for y in (-30, -14, 2, 18, 34))
def tumbler(water=True): return R(-30, -46, 60, 92, STEEL, 6) + (R(-26, -40, 52, 14, '#e4e8ef', 3) if not water else R(-26, -40, 52, 14, SKY, 3))
def meascup(): return R(-34, -44, 68, 88, '#eaf6fd', 6) + P('M34,-26 C62,-26 62,10 34,10', 'none', 8) + ''.join(L([(-34, y), (-18, y)], INK, 3) for y in (-24, -6, 12, 30))
def bucket(): return poly([(-48, -40), (48, -40), (36, 48), (-36, 48)], STEEL) + P('M-48,-40 C-30,-90 30,-90 48,-40', 'none', 5) + R(-48, -46, 96, 12, '#e4e8ef', 4)
def bucket_water(): return bucket() + R(-44, -40, 88, 10, SKY, 3)
def spoon(f=STEEL): return rot(el(52, 0, 24, 16, f) + R(-66, -5, 94, 10, f, 4), -20)
def spoons_plastic(): return rot(el(52, 0, 22, 14, WHITE) + R(-60, -5, 88, 10, WHITE, 4), -26) + rot(el(52, 0, 22, 14, '#e8754a') + R(-60, -5, 88, 10, '#e8754a', 4), -6) + rot(el(52, 0, 22, 14, BLUE) + R(-60, -5, 88, 10, BLUE, 4), 14)
def tablespoon(): return spoon('#d9dde6')
def soap(): return R(-52, -32, 104, 64, PINK, 18) + el(-14, -10, 20, 9, '#fde3ea') + circ(34, 36, 9, '#eaf7ff') + circ(48, 24, 6, '#eaf7ff')
def lemon(): return el(0, 0, 50, 38, YEL, -15) + poly([(-52, -14), (-62, -20), (-48, -6)], '#e0b01e') + leaf2()
def leaf2(): return el(34, -40, 22, 10, GREEN, -30)
def turmeric(): return bowl(inner='#e8a417', r=50) + el(0, 4, 26, 18, '#f1b92a')
def cottonstrips(): return rot(R(-60, -14, 120, 28, WHITE, 3), -12, 0, 0) + rot(R(-60, -14, 120, 28, '#f6f1e4', 3), 8, 0, 36) + rot(R(-60, -14, 120, 28, WHITE, 3), -3, 0, -40)
def yellowstrips(): return rot(R(-60, -14, 120, 28, '#f1c43a', 3), -12) + rot(R(-60, -14, 120, 28, '#f6d567', 3), 8, 0, 36) + rot(R(-60, -14, 120, 28, '#f1c43a', 3), -3, 0, -40)
def cottonbuds(): return rot(R(-60, -4, 120, 8, '#e9d5a8', 3) + circ(-60, 0, 10, WHITE) + circ(60, 0, 10, WHITE), -20) + rot(R(-60, -4, 120, 8, '#e9d5a8', 3) + circ(-60, 0, 10, WHITE) + circ(60, 0, 10, WHITE), 6, 0, 30)
def newspaper(): return R(-56, -60, 112, 120, '#e8e4d8', 3) + R(-46, -50, 92, 20, INK, 2) + ''.join(L([(-46, y), (-4, y)], '#8a8678', 3) + L([(4, y), (46, y)], '#8a8678', 3) for y in (-18, -2, 14, 30, 46))
def card(f=TAN, w=110, h=76): return R(-w / 2, -h / 2, w, h, f, 3)
def postcard(): return card('#f6e3b4') + R(8, -30, 30, 26, '#f4a6b8', 2) + L([(-44, 6), (0, 6)], '#b9a98a', 3) + L([(-44, 20), (0, 20)], '#b9a98a', 3)
def tape(f='#efe0c0'): return circ(0, 0, 44, f) + circ(0, 0, 18, '#fff6e0') + L([(38, 24), (66, 40)], f, 14)
def tape_clear(): return circ(0, 0, 44, '#dff2fb') + circ(0, 0, 18, '#fff6e0') + L([(38, 24), (66, 40)], '#dff2fb', 14)
def chalk(): return rot(R(-52, -12, 104, 24, WHITE, 6), -20)
def eggshell(): return P('M-44,0 C-44,-50 44,-50 44,0 L30,-10 L18,6 L4,-8 L-10,8 L-24,-8 Z', '#fdf3e3') + P('M-40,4 C-30,40 30,40 40,4', 'none', 3)
def seashell(): return P('M0,40 L-52,-6 C-52,-52 52,-52 52,-6 Z', '#f6c9b0') + ''.join(L([(0, 40), (x, -24)], '#d99c82', 3) for x in (-34, -16, 0, 16, 34))
def pebble(): return P('M-40,8 C-44,-24 -6,-34 22,-28 C52,-22 50,22 18,30 C-8,36 -36,32 -40,8Z', '#a8a39a') + el(-6, -6, 10, 5, '#c9c5bc', -20)
def stone(): return P('M-44,10 C-48,-30 0,-44 30,-34 C60,-24 56,26 20,36 C-10,44 -40,38 -44,10Z', '#8f8f98') + el(-8, -14, 14, 6, '#b9b9c2', -20)
def bottle(f='#f6e3b4', label='#fffdf5', cap=RED): return R(-24, -26, 48, 78, f, 10) + R(-12, -54, 24, 30, f, 4) + R(-14, -62, 28, 12, cap, 3) + R(-24, -6, 48, 30, label, 2)
def vinegar(): return bottle('#f0dcb4', PAPER, '#7a5a3a')
def oilbottle(): return bottle('#f0d44a', PAPER, '#e8a417')
def diya(): return P('M-52,-6 C-52,34 52,34 52,-6 Z', '#c9693a') + P('M-52,-6 L-64,-14 L-40,-12 Z', '#c9693a') + el(0, -6, 52, 10, '#a84e28')
def clay(): return P('M-48,14 C-56,-24 -8,-40 24,-30 C58,-20 58,26 22,34 C-8,42 -44,38 -48,14Z', '#b66a4a') + el(-8, -10, 12, 6, '#cf8666', -20)
def brokenpot(): return P('M-50,30 C-56,-10 -20,-40 20,-36 L10,-8 L38,4 L24,30 Z', '#c9693a') + L([(10, -8), (38, 4)], '#8a4a2a', 3)
def salt(): return P('M-52,34 C-30,-30 30,-30 52,34 Z', WHITE) + ''.join(dot(x, y, 3, '#b9b9c2') for x, y in ((-20, 20), (0, 0), (18, 22), (-4, 24), (30, 28)))
def sand(): return P('M-52,34 C-30,-30 30,-30 52,34 Z', '#e3c88a') + ''.join(dot(x, y, 3, '#b8985a') for x, y in ((-20, 20), (0, 0), (18, 22), (-4, 24), (30, 28)))
def sugar(): return salt()
def yeast(): return R(-36, -42, 72, 84, '#e8b44a', 4) + R(-28, -22, 56, 30, PAPER, 2) + L([(-36, -42), (36, -42)], INK, 5)
def confetti(): return ''.join(g(R(-9, -5, 18, 10, c, 1), x, y, 1, a) for x, y, a, c in ((-40, -30, 20, RED), (-6, -40, -30, BLUE), (30, -26, 50, YEL), (-30, 4, 70, GREEN), (10, 8, 10, PINK), (44, 14, -40, ORG), (-12, 40, 30, BLUE), (28, 40, -20, RED)))
def paperclip(): return P('M-40,10 L-40,-30 C-40,-48 -12,-48 -12,-30 L-12,28 C-12,46 22,46 22,28 L22,-20', 'none', 5, 'stroke:#8f8f98;') + P('M-40,10 L-40,-30 C-40,-48 -12,-48 -12,-30 L-12,28 C-12,46 22,46 22,28 L22,-20', 'none', 2, 'stroke:#dfe3ec;')
def paperclips(): return g(paperclip(), -30, 0, .9, -20) + g(paperclip(), 20, 6, .9, 25)
def magnet(): return P('M-40,-50 L-40,10 C-40,60 40,60 40,10 L40,-50 L18,-50 L18,10 C18,28 -18,28 -18,10 L-18,-50 Z', RED) + R(-40, -50, 22, 18, '#dfe3ec', 1) + R(18, -50, 22, 18, '#dfe3ec', 1)
def filt(): return circ(0, 0, 50, '#faf6ee') + ''.join(L([(0, 0), (math.cos(a * math.pi / 5) * 48, math.sin(a * math.pi / 5) * 48)], '#cfc7b3', 2) for a in range(10))
def capacitor(): return R(-28, -48, 56, 76, BLUE, 8) + R(-28, -48, 14, 76, '#2b6fa8', 6) + L([(-12, 28), (-12, 60)], INK, 4) + L([(14, 28), (14, 60)], INK, 4) + L([(22, -36), (22, -4)], WHITE, 5)
def capacitors(): return g(capacitor(), -40, 4, .7) + g(capacitor(), 6, 4, .7) + g(capacitor(), 50, 4, .7)
def led(): return P('M-24,24 L-24,-14 C-24,-54 24,-54 24,-14 L24,24 Z', '#ff6a5a') + L([(-30, 24), (30, 24)], INK, 5) + L([(-10, 26), (-10, 62)], INK, 4) + L([(10, 26), (10, 52)], INK, 4) + el(-8, -22, 5, 12, '#ffd4cc', 10)
def resistor(): return L([(-66, 0), (-40, 0)], INK, 4) + L([(40, 0), (66, 0)], INK, 4) + R(-42, -16, 84, 32, '#e8cf9a', 14) + ''.join(R(x, -16, 8, 32, c, 0) for x, c in ((-24, RED), (-8, INK), (8, ORG), (26, '#c9a227')))
def cellholder(): return R(-60, -30, 120, 60, '#3a3f5c', 6) + R(-52, -22, 48, 44, '#dfe3ec', 20) + R(4, -22, 48, 44, '#dfe3ec', 20) + L([(-60, -14), (-76, -30)], RED, 5) + L([(60, 14), (74, 30)], INK, 5)
def crocwires(): return P('M-60,-30 C-20,-60 20,10 58,-20', 'none', 5, 'stroke:#e8593b;') + P('M-60,30 C-20,60 20,0 58,26', 'none', 5, 'stroke:#2b2340;') + ''.join(poly([(x - 8, y - 10), (x + 8, y - 10), (x + 8, y + 10), (x - 8, y + 10)], c) for x, y, c in ((-62, -30, RED), (60, -20, RED), (-62, 30, GREY), (60, 26, GREY)))
def rubberband(): return f'<ellipse cx="0" cy="0" rx="52" ry="26" fill="none" stroke="{INK}" stroke-width="13"/><ellipse cx="0" cy="0" rx="52" ry="26" fill="none" stroke="#e8754a" stroke-width="7"/>'
def rubberloop(): return rubberband()
def books(n=2, cols=(RED, BLUE, GREEN, YEL)):
    b = ''; y = 40
    for i in range(n):
        w = 110 - i * 10; b += R(-w / 2, y - 26, w, 26, cols[i], 3) + R(-w / 2 + 6, y - 20, w - 12, 14, CREAM, 2); y -= 28
    return b
def bookstack(): return books(3)
def book_hard(): return R(-50, -62, 100, 124, '#2b6fa8', 6) + R(-38, -44, 76, 28, CREAM, 3)
def fieldguide(): return R(-50, -62, 100, 124, GREEN, 6) + R(-38, -44, 76, 28, CREAM, 3) + dot(0, 30, 14, '#3d8a3a')
def booksbags(): return books(2) + R(-64, -38, 128, 90, 'none', 12, 'style="opacity:.0"') + P('M-62,-30 L62,-30 L66,50 L-66,50 Z', 'rgba(220,240,250,.55)', 3)
def paperball(): return circ(0, 0, 38, '#f4f0e4') + ''.join(L(p, '#b9b2a0', 3) for p in (((-24, -10), (-4, -14), (10, -30)), ((-30, 14), (-8, 8), (14, 14)), ((8, -4), (24, 8), (30, 24))))
def glove(): return P('M-30,50 L-30,-4 L-40,-30 C-34,-40 -26,-30 -22,-20 L-22,-52 C-14,-58 -10,-52 -8,-42 L-6,-56 C2,-62 6,-54 6,-44 L10,-52 C18,-56 22,-48 20,-38 L24,-30 C34,-34 40,-26 34,-14 L30,0 L30,50 Z', ORG) + R(-32, 36, 64, 20, '#c97a1a', 4)
def foil(): return P('M-56,-30 L-20,-48 L20,-34 L56,-46 L48,0 L58,36 L10,48 L-24,34 L-58,44 L-48,0 Z', '#dfe3ec') + L([(-20, -48), (-10, 34)], '#b9bfcc', 2) + L([(20, -34), (14, 40)], '#b9bfcc', 2)
def foilpin(): return foil() + circ(0, 0, 4, INK) + L([(20, 30), (46, 6)], INK, 3) + dot(46, 6, 5, RED)
def cucumber(): return circ(0, 0, 46, '#4f9a3a') + circ(0, 0, 38, '#d9efb6') + ''.join(el(math.cos(a) * 18, math.sin(a) * 18, 4, 7, '#f3f7d2', a * 57) for a in (0, 1.2, 2.4, 3.6, 4.8, 6))
def beads(): return ''.join(circ(x, y, 9, c) for x, y, c in ((-40, -20, RED), (-20, -34, BLUE), (4, -22, YEL), (28, -34, GREEN), (46, -12, PINK), (-34, 10, GREEN), (-10, 8, ORG), (16, 14, RED), (40, 18, BLUE), (-22, 38, YEL), (6, 40, PINK), (30, 42, GREEN)))
def ricepacket(): return R(-40, -56, 80, 112, '#f4e6c0', 6) + R(-30, -30, 60, 40, RED, 4) + L([(-20, 30), (20, 30)], '#b9a98a', 4) + ''.join(el(x, -10, 3, 6, WHITE, 20) for x in (-14, -4, 6, 16))
def calculator(): return R(-36, -56, 72, 112, '#3a3f5c', 8) + R(-28, -48, 56, 20, '#cfe9d4', 3) + ''.join(R(-28 + c * 20, -20 + r * 22, 16, 16, '#dfe3ec', 3) for r in range(4) for c in range(3))
def moong(): return ''.join(el(x, y, 8, 5, c, a) for x, y, a, c in ((-30, 20, 20, '#5fae4a'), (-10, 8, -30, '#4f9a3a'), (14, 20, 40, '#5fae4a'), (32, 8, 0, '#4f9a3a'), (-20, -8, 60, '#4f9a3a'), (4, -6, 10, '#5fae4a'), (24, -10, -50, '#5fae4a'), (-40, 0, -10, '#4f9a3a'), (-4, 32, 30, '#4f9a3a'), (22, 34, -20, '#5fae4a'), (-14, -26, 20, '#5fae4a'), (10, -28, -20, '#4f9a3a')))
def tissue(): return P('M-50,-30 L-20,-40 L8,-30 L40,-42 L52,-10 L40,14 L50,40 L10,30 L-22,44 L-52,28 L-42,0 Z', '#fff7f0') + L([(-30, -10), (20, -4)], '#e8dcd0', 2)
def fan(): return P('M0,40 L-64,-30 C-30,-60 30,-60 64,-30 Z', '#e8593b') + ''.join(L([(0, 40), (x, -42 + abs(x) * .3)], '#b03d3a', 3) for x in (-42, -20, 0, 20, 42)) + R(-6, 36, 12, 24, '#c9a227', 3)
def spool(): return R(-30, -40, 60, 14, '#c9a227', 3) + R(-30, 26, 60, 14, '#c9a227', 3) + R(-24, -26, 48, 52, '#4aa3df', 0) + ''.join(L([(-24, y), (24, y)], '#2b6fa8', 2) for y in (-14, -2, 10, 22))
def waterwheel(): return circ(0, 0, 14, '#c9a227') + ''.join(L([(0, 0), (math.cos(a * math.pi / 4) * 46, math.sin(a * math.pi / 4) * 46)], INK, 4) for a in range(8)) + ''.join(g(el(0, 0, 14, 9, WHITE), math.cos(a * math.pi / 4) * 52, math.sin(a * math.pi / 4) * 52, 1, a * 45) for a in range(8))
def caps(): return ''.join(circ(x, y, 20, c) + circ(x, y, 12, '#ffffff55') for x, y, c in ((-34, 8, RED), (14, -16, BLUE), (30, 28, GREEN)))
def pbottle(label=''):
    return R(-26, -34, 52, 90, '#e4f3fb', 12) + R(-12, -58, 24, 26, '#e4f3fb', 4) + R(-14, -66, 28, 12, BLUE, 3) + R(-26, -4, 52, 28, WHITE, 2) + (text(0, 20, label, 't') if label else '')
def pbottle_hole(): return pbottle() + circ(-26, 36, 5, INK)
def twobottles(): return g(pbottle(), -42, 4, .85) + g(pbottle_hole(), 42, 4, .85)
def threebottles(): return g(pbottle('A'), -56, 6, .75) + g(pbottle('B'), 0, 6, .75) + g(pbottle('C'), 56, 6, .75)
def balloon(): return el(0, -10, 38, 46, RED) + poly([(-6, 34), (6, 34), (0, 42)], RED) + P('M0,42 C-14,56 14,66 0,74', 'none', 3)
def glue(): return R(-22, -14, 44, 68, WHITE, 8) + poly([(-14, -14), (14, -14), (8, -44), (-8, -44)], ORG) + R(-22, 10, 44, 24, BLUE, 3)
def scissors(): return L([(-4, 4), (46, -50)], GREY, 8) + L([(4, 4), (-46, -50)], GREY, 8) + circ(-24, 30, 18, RED) + circ(24, 30, 18, RED) + circ(-24, 30, 9, CREAM) + circ(24, 30, 9, CREAM) + dot(0, 4, 5)
def cerealbox(): return R(-44, -62, 88, 124, '#f6c744', 4) + el(0, -8, 28, 24, ORG) + R(-36, 28, 72, 20, RED, 3)
def cardboardbox(): return R(-56, -22, 112, 72, '#c9a06a', 4) + R(-62, -48, 124, 30, '#b88a52', 4) + R(-26, -6, 52, 12, '#a07640', 3)
def drawer(): return R(-60, -42, 120, 84, '#6b4a3a', 4) + R(-50, -32, 100, 64, '#7d5a47', 3) + R(-16, -6, 32, 12, '#c9a227', 5)
def straw(): return rot(R(-66, -6, 132, 12, '#ff9ab0', 3) + ''.join(L([(x, -6), (x + 8, 6)], WHITE, 3) for x in range(-56, 60, 22)), -18)
def paperplane(): return poly([(-60, 8), (60, -30), (-14, 30)], WHITE) + poly([(-60, 8), (60, -30), (-10, -8)], '#e4eef6') + L([(-10, -8), (-14, 30)], INK, 3)
def kitchenscale(): return R(-56, 10, 112, 42, '#dfe3ec', 8) + R(-34, -24, 68, 12, STEEL, 4) + circ(0, 31, 14, WHITE) + L([(0, 31), (8, 24)], RED, 3) + R(-6, -12, 12, 22, GREY, 2)
def peg(): return R(-20, -52, 16, 104, '#c9a06a', 4) + R(4, -52, 16, 104, '#c9a06a', 4) + circ(0, 0, 7, GREY)
def chair(): return P('M-34,-56 L-34,20 L34,20', 'none', 7) + R(-40, 12, 80, 14, BROWN, 4) + R(-38, -56, 10, 70, BROWN, 3) + L([(-30, 26), (-34, 62)], INK, 6) + L([(30, 26), (34, 62)], INK, 6)
def table(): return R(-66, -8, 132, 18, BROWN, 4) + L([(-54, 10), (-54, 56)], INK, 7) + L([(54, 10), (54, 56)], INK, 7)
def stool(): return el(0, -20, 46, 16, '#e8cf9a') + R(-46, -20, 92, 14, '#e8cf9a', 4) + L([(-30, -6), (-38, 56)], INK, 6) + L([(30, -6), (38, 56)], INK, 6) + L([(0, -4), (0, 56)], INK, 6)
def toycar(c=RED): return R(-56, -6, 112, 34, c, 10) + poly([(-30, -6), (-18, -34), (22, -34), (36, -6)], c) + poly([(-22, -8), (-14, -28), (0, -28), (0, -8)], SKY) + poly([(6, -8), (6, -28), (18, -28), (28, -8)], SKY) + circ(-34, 30, 16, INK) + circ(34, 30, 16, INK) + dot(-34, 30, 6, GREY) + dot(34, 30, 6, GREY)
def twocars(): return g(toycar(RED), -36, -22, .6) + g(toycar(BLUE), 36, 26, .6)
def protractor(): return P('M-60,34 L60,34 C60,-50 -60,-50 -60,34 Z', 'rgba(191,227,245,.8)') + ''.join(L([(math.cos(a * math.pi / 12) * 58, 34 - math.sin(a * math.pi / 12) * 80), (math.cos(a * math.pi / 12) * 48, 34 - math.sin(a * math.pi / 12) * 66)], INK, 2) for a in range(13))
def striker(): return circ(0, 0, 36, '#e8d3a0') + circ(0, 0, 26, '#c9693a') + circ(0, 0, 8, '#e8d3a0')
def tennisball(): return circ(0, 0, 40, '#cfe04a') + P('M-34,-18 C-10,-4 -10,4 -34,20', 'none', 3, 'stroke:#fff;') + P('M34,-18 C10,-4 10,4 34,20', 'none', 3, 'stroke:#fff;')
def rubberball(): return circ(0, 0, 36, '#e8593b') + P('M-34,8 C-10,-8 10,-8 34,8', 'none', 4, 'stroke:#fff;')
def clayball(): return circ(0, 0, 32, '#b66a4a') + el(-8, -10, 8, 5, '#cf8666', -20)
def tracing(): return R(-56, -46, 112, 92, 'rgba(234,247,255,.7)', 3, 'stroke-dasharray="8 6"') + L([(-30, -10), (30, 10)], '#9fc7e0', 3)
def pin(): return L([(-30, 30), (24, -24)], '#8f8f98', 4) + circ(28, -28, 11, RED)
def lens(): return circ(-10, -10, 38, '#e4f6ff') + f'<circle cx="-10" cy="-10" r="38" fill="none" stroke="#8f8f98" stroke-width="9"/>' + L([(18, 18), (56, 54)], BROWN, 11) + P('M-34,-20 C-28,-34 -18,-38 -8,-38', 'none', 4, 'stroke:#fff;')
def alum(): return poly([(0, -52), (46, 0), (0, 52), (-46, 0)], '#e4f3fb') + L([(0, -52), (0, 52)], '#9fc7e0', 3) + L([(-46, 0), (46, 0)], '#9fc7e0', 3)
def torch(): return R(-60, -16, 82, 32, '#3a3f5c', 6) + poly([(22, -26), (46, -26), (46, 26), (22, 26)], STEEL) + el(46, 0, 10, 26, '#fff3b0') + R(-30, -10, 22, 20, RED, 4)
def cloth(f='#c9d9ee'):
    b = R(-54, -44, 108, 88, f, 3)
    for i in range(1, 9): b += L([(-54 + i * 12, -44), (-54 + i * 12, 44)], '#9fb2d0', 1.5) + L([(-54, -44 + i * 10), (54, -44 + i * 10)], '#9fb2d0', 1.5)
    return b
def hanky(): return cloth('#f7e3ee')
def bagcloth(): return cloth('#c9e8b4')
def apple(): return circ(-12, 6, 40, RED) + circ(18, 6, 40, RED) + L([(2, -30), (6, -52)], BROWN, 6) + el(24, -44, 18, 8, GREEN, -25)
def applecut(): return circ(0, 0, 46, '#fff8d8') + f'<circle cx="0" cy="0" r="46" fill="none" stroke="{RED}" stroke-width="7"/>' + el(0, 0, 8, 16, '#8a5a3a') + ''.join(dot(x, 0, 3, INK) for x in (-5, 5))
def knife(): return rot(poly([(-64, -8), (14, -12), (14, 8), (-64, 8)], '#dfe3ec') + R(14, -12, 50, 20, '#6b4a3a', 5), -14)
def board(): return R(-64, -42, 128, 84, '#d9b27a', 8) + circ(46, 0, 7, '#b88a52')
def saucer(): return circ(0, 0, 42, WHITE) + circ(0, 0, 28, '#f0ecdf')
def saucers(): return g(saucer(), -34, 8, .8) + g(saucer(), 34, -8, .8)
def cling(): return R(-60, -26, 120, 52, '#9ad1ee', 6) + R(-60, -26, 120, 12, '#e4f3fb', 6) + L([(-60, 8), (60, 8)], '#fff', 3)
def die(): return R(-38, -38, 76, 76, WHITE, 12) + ''.join(dot(x, y, 7) for x, y in ((-18, -18), (18, -18), (0, 0), (-18, 18), (18, 18)))
def rope(): return P('M-64,10 C-40,-30 -16,50 8,6 C28,-26 46,30 64,-8', 'none', 12, 'stroke:#2b2340;') + P('M-64,10 C-40,-30 -16,50 8,6 C28,-26 46,30 64,-8', 'none', 7, 'stroke:#e8cf9a;')
def ribbon(): return P('M-64,-6 C-40,-40 -16,30 8,-6 C28,-34 46,20 64,-10', 'none', 16, 'stroke:#2b2340;') + P('M-64,-6 C-40,-40 -16,30 8,-6 C28,-34 46,20 64,-10', 'none', 11, 'stroke:#ff5f8f;')
def slinky(): return ''.join(f'<ellipse cx="{x}" cy="0" rx="12" ry="40" fill="none" stroke="{INK}" stroke-width="9"/><ellipse cx="{x}" cy="0" rx="12" ry="40" fill="none" stroke="#c9ced8" stroke-width="4"/>' for x in range(-54, 60, 14))
def marble(c='#4aa3df'): return circ(0, 0, 26, c) + P('M-14,-4 C-8,-18 6,-18 12,-8', 'none', 3, 'stroke:#fff;') + dot(-9, -12, 4, WHITE)
def marbles(): return g(marble(BLUE), -26, 10, .9) + g(marble(RED), 22, -14, .9) + g(marble(GREEN), 30, 28, .9)
def paperboat(): return poly([(-56, 6), (56, 6), (36, 36), (-36, 36)], WHITE) + poly([(-6, 6), (-6, -50), (40, 6)], '#e8e4d8') + L([(-6, 6), (-6, -50)], INK, 3)
def sponge(): return R(-52, -26, 104, 52, YEL, 8) + R(-52, 8, 104, 18, GREEN, 6) + ''.join(circ(x, y, 4, '#d9a21e') for x, y in ((-30, -10), (-4, -14), (22, -8), (40, -16), (-14, 0), (10, 2)))
def sponges(): return g(sponge(), -4, -28, .7) + g(sponge(), 6, 28, .7)
def lamp(): return poly([(-38, -50), (38, -50), (56, -14), (-56, -14)], '#e8593b') + R(-6, -14, 12, 54, GREY, 2) + el(0, 46, 36, 10, '#3a3f5c') + el(0, -12, 28, 6, '#fff3b0')
def honey(): return R(-40, -34, 80, 78, '#e0932a', 14) + R(-32, -26, 20, 56, '#f3b95a', 8) + R(-38, -50, 76, 20, '#8a5a3a', 4) + R(-30, -8, 60, 26, CREAM, 2)
def soil(): return P('M-56,34 C-40,-26 40,-26 56,34 Z', '#6e4a2e') + ''.join(dot(x, y, 4, '#8a5a3a') for x, y in ((-20, 22), (4, 6), (24, 24), (-4, 26)))
def grass(): return ''.join(L([(x, 40), (x + d, -20)], '#c9a24a', 4) for x, d in ((-30, -14), (-16, 4), (0, -8), (14, 12), (30, 6)))
def toyphone(): return R(-40, -56, 80, 112, '#ff7a9a', 14) + R(-30, -44, 60, 28, '#cfe9f7', 4) + ''.join(circ(-20 + c * 20, -2 + r * 24, 8, c2) for r in range(3) for c, c2 in ((0, YEL), (1, GREEN), (2, BLUE)))
def wood(): return R(-50, -34, 100, 68, '#d9b27a', 4) + L([(-40, -10), (30, -10)], '#b88a52', 2) + L([(-30, 10), (40, 10)], '#b88a52', 2)
def firstaid(): return R(-56, -42, 112, 84, WHITE, 8) + R(-14, -30, 28, 60, RED, 2) + R(-30, -14, 60, 28, RED, 2) + R(-14, -30, 28, 60, RED, 2)
def comb(): return R(-56, -20, 112, 24, '#4aa3df', 4) + ''.join(R(-52 + i * 10, 4, 6, 28, '#4aa3df', 1) for i in range(11))
def teddy(): return circ(-24, -30, 12, '#c98a52') + circ(24, -30, 12, '#c98a52') + circ(0, -18, 28, '#c98a52') + circ(0, 40, 30, '#c98a52') + circ(-30, 14, 12, '#c98a52') + circ(30, 14, 12, '#c98a52') + circ(0, -8, 11, '#f0d4a0') + dot(-9, -24, 3) + dot(9, -24, 3) + dot(0, -12, 3)
def plasticbox(): return R(-60, -40, 120, 80, 'rgba(220,240,250,.6)', 10) + R(-64, -50, 128, 22, '#9ad1ee', 6)
def map_(): return P('M-60,-46 L-20,-36 L20,-46 L60,-36 L60,46 L20,36 L-20,46 L-60,36 Z', '#f4efd0', 3) + L([(-20, -36), (-20, 46)], '#b9b080', 2) + L([(20, -46), (20, 36)], '#b9b080', 2) + P('M-44,20 C-20,-20 10,30 46,-20', 'none', 4, 'stroke:#e8593b;stroke-dasharray:8 6;')
def sachet(): return R(-30, -44, 60, 88, RED, 4) + L([(-30, -34), (30, -34)], '#b03d3a', 3) + L([(-30, 34), (30, 34)], '#b03d3a', 3) + R(-18, -10, 36, 26, CREAM, 2)
def pinholecard(): return card('#3a3f5c', 100, 76) + circ(0, 0, 5, '#fff3b0')
def slotcard(): return card(TAN, 100, 76) + R(-30, -4, 60, 8, '#3a3f5c', 3)
def pinwheel(): return L([(0, 0), (0, 56)], BROWN, 6) + ''.join(poly([(0, 0), (math.cos(a * math.pi / 2) * 42, math.sin(a * math.pi / 2) * 42), (math.cos(a * math.pi / 2 + .9) * 42, math.sin(a * math.pi / 2 + .9) * 42)], c) for a, c in ((0, RED), (1, YEL), (2, BLUE), (3, GREEN))) + dot(0, 0, 5, GREY)
def dal(): return ''.join(el(x, y, 7, 5, ORG, a) for x, y, a in ((-30, 20, 20), (-10, 8, -30), (14, 20, 40), (32, 8, 0), (-20, -8, 60), (4, -6, 10), (24, -10, -50), (-4, 32, 30), (22, 34, -20)))
def dalbowl(): return bowl(inner='#e8a417', r=50) + g(dal(), 0, 0, .6)
def slips(): return ''.join(g(R(-16, -10, 32, 20, c, 2), x, y, 1, a) for x, y, a, c in ((-32, -18, 10, PAPER), (4, -22, -15, '#ffe9a8'), (34, -8, 20, '#d9efb6'), (-24, 18, -10, '#fbd5e0'), (14, 22, 5, PAPER), (42, 30, -20, '#ffe9a8')))
def strip_cols(): return rot(R(-66, -16, 132, 32, PAPER, 2) + ''.join(L([(x, -16), (x, 16)], '#8f8f98', 2) for x in range(-44, 66, 22)), -4)
def cardstrips(): return rot(R(-60, -9, 120, 18, '#c9a06a', 2), -12) + rot(R(-60, -9, 120, 18, '#b88a52', 2), 8, 0, 34) + rot(R(-60, -9, 120, 18, '#c9a06a', 2), -2, 0, -34)
def stapled(): return g(paper(2, 90, 110), 10, 8) + g(paper(2, 90, 110), 0, 0) + R(-40, -52, 24, 8, GREY, 2)
def tissueroll(): return R(-40, -34, 80, 68, WHITE, 6) + el(-40, 0, 14, 34, '#f0ecdf') + el(-40, 0, 6, 18, '#cfc7b3')
def doorhandle(): return R(-24, -58, 48, 116, '#e4e8ef', 8) + R(-24, -14, 90, 28, STEEL, 12) + circ(0, -40, 7, GREY)
def lanemap(): return P('M-60,-46 L60,-46 L60,46 L-60,46 Z', '#f4efd0', 3) + L([(-60, 0), (60, 0)], '#e8593b', 8) + L([(-20, -46), (-20, 46)], '#8f8f98', 6) + L([(30, -46), (30, 46)], '#8f8f98', 6) + R(-8, -22, 24, 22, BLUE, 3)
def bagfood(): return R(-34, -50, 68, 100, '#e8b44a', 6) + R(-24, -16, 48, 34, PAPER, 2) + L([(-34, -42), (34, -42)], INK, 4)
def waterbottle(): return R(-24, -34, 48, 90, '#4aa3df', 14) + R(-12, -58, 24, 26, '#4aa3df', 4) + R(-14, -66, 28, 12, INK, 3) + R(-24, -4, 48, 28, WHITE, 2)
def graph(): return squared(120, 100) + L([(-50, 36), (-50, -40)], INK, 3) + L([(-50, 36), (50, 36)], INK, 3) + L([(-30, 20), (-8, 6), (14, -8), (38, -26)], RED, 4)

HELPERS = {'wrap', 'el', 'circ', 'dot', 'line', 'poly', 'text', 'g', 'R', 'P', 'L', 'rot', 'thin', 'leaf2', 'pencil_h', 'L_', 'flatlay', 'slot', 'build'}
OBJ = {k: v for k, v in globals().items() if callable(v) and k not in HELPERS and not k.startswith('_')}

def L_(spec):
    k, _, lab = spec.partition(':')
    return k, lab

def flatlay(items):
    n = len(items)
    cols = 3 if n <= 6 else 4 if n <= 12 else 5
    if n == 4: cols = 2
    rows = math.ceil(n / cols)
    cw = 800 / cols; ch = min(540 / rows, 250)
    top = 30 + (540 - ch * rows) / 2
    s = min(cw / 175, (ch / 2 - 30) / 66, 1.25)
    b = ''
    for i, spec in enumerate(items):
        k, lab = L_(spec)
        r, c = divmod(i, cols)
        inrow = min(cols, n - r * cols)
        x0 = (800 - inrow * cw) / 2 + cw * (c + .5)
        y0 = top + ch * (r + .5) - 14
        b += g(OBJ[k](), x0, y0, s) + text(x0, y0 + 66 * s + 24, lab, 's')
    return wrap(b)

U = {}
def slot(unit, key, *items): U[f'{unit}__{key}'] = items

u = 'sci.changes.reversible-and-irreversible.L5'
slot(u, 'flow.e1', 'cottonstrips:cotton strips', 'turmeric:turmeric', 'spoon:spoon', 'soap:soap', 'lemon:lemon', 'cottonbuds:cotton buds', 'cup_water:cup of water', 'newspaper:newspaper', 'pencil:pencil', 'paper:paper')
slot(u, 'flow.e2', 'yellowstrips:turmeric strips', 'drawer:dark drawer', 'card:card', 'tape:paper tape', 'soap:soap', 'lemon:lemon', 'cottonbuds:cotton buds', 'pencil:pencil', 'paper:paper')
slot(u, 'flow.a1', 'coins:ten coins', 'tray:tray', 'paper:paper', 'pencil:pencil', 'ruler:ruler')
slot(u, 'flow.a2', 'chalk:chalk', 'eggshell:eggshell', 'seashell:seashell', 'pebble:pebble', 'vinegar:vinegar', 'glasses3:3 glasses', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.p1', 'clay:clay lump', 'diya:clay diya', 'brokenpot:broken pot', 'bowls:steel bowls', 'cup_water:water', 'plate:plate', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.ch1', 'salt:salt', 'sand:fine sand', 'confetti:confetti', 'paperclips:paper clips', 'magnet:magnet', 'bowl:bowl', 'plate:plate', 'filt:coffee filter', 'spoon:spoon', 'cup_water:water')

u = 'sci.electricity.storing-charge.L5'
slot(u, 'flow.e1', 'capacitor:capacitor', 'led:red LED', 'resistor:resistor', 'cellholder:cells', 'crocwires:clip wires', 'stopwatch:stopwatch', 'pencil:pencil', 'paper:paper')
slot(u, 'flow.a1', 'rubberband:rubber band', 'books:two books', 'paperball:paper ball', 'ruler:ruler', 'measuretape:tape measure')
slot(u, 'flow.a2', 'phone:phone', 'pencil:pencil', 'pen:plastic pen', 'spoon:steel spoon', 'cloth:dry cloth', 'glove:glove', 'foil:foil', 'cucumber:cucumber', 'notebook:notebook')
slot(u, 'flow.a3', 'beads:beads', 'plate:plate', 'plate:plate', 'paperline:paper with line', 'pencil:pencil')
slot(u, 'flow.p1', 'capacitors:capacitors', 'led:red LED', 'resistor:resistor', 'cellholder:cells', 'crocwires:clip wires', 'graph:graph paper', 'ruler:ruler', 'pencil:pencil', 'stopwatch:stopwatch')
slot(u, 'flow.ch1', 'capacitors:capacitors', 'led:red LED', 'resistor:resistors', 'cellholder:cells', 'crocwires:clip wires', 'stopwatch:stopwatch')

u = 'sci.energy.sources-and-saving.L4'
slot(u, 'flow.e1', 'spoons_plastic:plastic spoons', 'clay:clay', 'pencil:pencil', 'booksbags:books in bags', 'spool:thread', 'paperclips:paper clips', 'tape:masking tape', 'mug:mug', 'bucket_water:bucket', 'jug:jug', 'ruler:ruler')
slot(u, 'flow.e2', 'ricepacket:packet of rice', 'measuretape:tape measure', 'ruler:ruler', 'phone:phone', 'notebook:notebook', 'pencil:pencil', 'calculator:calculator')
slot(u, 'flow.a1', 'cardstrips:paper strips', 'pencil:pencil', 'glue:glue', 'tape:tape')
slot(u, 'flow.a2', 'notebook:notebook', 'pencil:pencil', 'calculator:calculator')
slot(u, 'flow.a3', 'moong:whole moong', 'tissue:tissue paper', 'tray:flat tray', 'fan:paper fan', 'newspaper:newspaper')
slot(u, 'flow.p1', 'notebook:notebook', 'squared:squared paper', 'pencil:pencil', 'ruler:ruler', 'phone:phone')
slot(u, 'flow.ch1', 'waterwheel:water wheel', 'spoons_plastic:plastic spoons', 'caps:bottle caps', 'cups_small:small cups', 'clay:clay', 'tape:tape', 'spool:thread', 'paperclips:paper clips', 'bucket_water:bucket', 'mug:mug')

u = 'sci.forces.flight.L5'
slot(u, 'flow.e1', 'paper:A4 paper', 'paperclips:paper clips', 'tape:paper tape', 'measuretape:tape measure', 'spool:string', 'pencil:pencil')
slot(u, 'flow.e2', 'cardstrips:paper strips', 'pencil:pencil', 'ruler:ruler', 'paper:paper')
slot(u, 'flow.a1', 'postcard:postcard', 'card:stiff card')
slot(u, 'flow.a2', 'card:stiff card', 'cerealbox:cereal box', 'straw:straw', 'scissors:scissors', 'tape:paper tape', 'paperclip:paper clip', 'measuretape:tape measure')
slot(u, 'flow.a3', 'paperplane:paper plane', 'ruler:ruler', 'paper:paper', 'pencil:pencil', 'kitchenscale:kitchen scale')
slot(u, 'flow.p1', 'notebook:notebook', 'pencil:pencil', 'phonetimer:phone timer')
slot(u, 'flow.ch1', 'paper:A4 paper', 'paperclips:paper clips', 'tape:paper tape', 'measuretape:tape measure', 'scissors:scissors')

u = 'sci.genetics.albinism.L4'
slot(u, 'flow.e1', 'moong:green moong', 'bowl:steel bowl', 'cup_water:water', 'cups_small:small cups', 'tissueroll:kitchen tissue', 'cardboardbox:box with lid', 'ruler:ruler', 'tape:paper tape', 'pencil:pencil', 'colpencils:coloured pencils')
slot(u, 'flow.e2', 'paper:white paper', 'oilbottle:cooking oil', 'bowl:small bowl', 'cup_water:water', 'cottonbuds:cotton buds', 'pencil:pencil', 'salt:salt', 'darkplate:dark plate', 'lens:magnifier')
slot(u, 'flow.e3', 'apple:apple', 'knife:knife', 'board:board', 'saucers:saucers', 'lemon:lemon', 'bowl_water:bowl of water', 'cling:cling film', 'clock:clock', 'pencil:pencil')
slot(u, 'flow.a1', 'coins_sized:coins', 'tray:tray with rim', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a2', 'lens:magnifier', 'lamp:lamp', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a3', 'paper:plain paper', 'marker:black marker', 'tracing:butter paper', 'measuretape:tape measure', 'ruler:ruler', 'tape:paper tape')
slot(u, 'flow.a4', 'slips:paper cards', 'pencil:pencil')
slot(u, 'flow.p1', 'notebook:notebook', 'pencil:pencil', 'colpencils:coloured pencils', 'lens:magnifier', 'fieldguide:field guide')
slot(u, 'flow.ch2', 'paper:paper', 'marker:black marker', 'colpencils:coloured pens', 'tape:tape', 'measuretape:tape measure')

u = 'sci.life-chemistry.energy-currency.L5'
slot(u, 'flow.e1', 'peg:clothes peg', 'clock:clock', 'paper:paper', 'pencil:pencil', 'chair:chair', 'table:table')
slot(u, 'flow.e2', 'clock:clock', 'phonetimer:phone timer', 'chair:chair', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a1', 'threebottles:bottles A B C', 'balloon:balloons', 'yeast:dry yeast', 'sugar:sugar', 'cup_water:water', 'spool:string', 'ruler:ruler', 'tape:masking tape', 'clock:clock')
slot(u, 'flow.a2', 'bowls:steel bowls', 'dal:dal grains', 'stool:stool', 'slotcard:card with slot', 'pinwheel:paper wheel', 'slips:paper slips', 'paperclips:paper clips')
slot(u, 'flow.a3', 'paper:paper', 'colpencils:coloured pencils', 'ruler:ruler')
slot(u, 'flow.p1', 'clock:clock', 'paper:paper', 'pencil:pencil', 'ruler:ruler')
slot(u, 'flow.ch1', 'twobottles:two bottles', 'katori:steel katori', 'bucket:bucket', 'straw:straw', 'tape:tape', 'clock:clock')

u = 'sci.motion.momentum.L5'
slot(u, 'flow.e1', 'twocars:two toy cars', 'rubberloop:rubber band', 'tape:masking tape', 'ruler:ruler', 'coins:coins', 'clay:clay', 'kitchenscale:kitchen scale', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.e2', 'coin:coin', 'coin:coin', 'paper:chart paper', 'protractor:protractor', 'ruler:ruler', 'pencil:pencil', 'striker:carrom striker')
slot(u, 'flow.a1', 'tennisball:tennis ball', 'rubberball:rubber ball', 'clayball:clay ball', 'measuretape:tape measure', 'phone:phone', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a2', 'stool:stool', 'pbottle:water bottles', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a3', 'squared:squared paper', 'pencil:pencil', 'colpencils:coloured pencil', 'tracing:tracing paper', 'pin:pin')
slot(u, 'flow.p1', 'twocars:two toy cars', 'rubberloop:rubber band', 'tape:masking tape', 'ruler:ruler', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.ch1', 'toycar:toy car', 'book_hard:hardback book', 'bookstack:books', 'cardstrips:card strips', 'tape:masking tape', 'clay:clay', 'rubberband:rubber bands', 'sponge:sponge')

u = 'sci.states.crystals.L5'
slot(u, 'flow.e1', 'salt:rock salt', 'alum:sugar candy', 'paperball:boiled sweet', 'paper:paper', 'cloth:cotton cloth', 'spoon:steel spoon', 'lens:hand lens', 'darkplate:dark plate', 'pencil:pencil')
slot(u, 'flow.e2', 'torch:LED torch', 'pinholecard:pinhole card', 'cloth:fine cloth', 'hanky:handkerchief', 'bagcloth:bag cloth', 'bookstack:books', 'pencil:pencil', 'paper:paper')
slot(u, 'flow.a1', 'paper:paper', 'pencil:pencil', 'colpencils:coloured pencils', 'card:thin card', 'scissors:scissors')
slot(u, 'flow.a2', 'map_:printed map', 'spool:string', 'ruler:ruler', 'calculator:calculator', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.p1', 'notebook:notebook', 'lens:hand lens', 'pencil:pencil', 'alum:alum crystal')
slot(u, 'flow.ch1', 'cardstrips:cereal-box card', 'tape_clear:clear tape', 'ruler:ruler', 'paperclips:paper clips', 'paper:paper', 'pencil:pencil')

u = 'sci.states.floating-and-sinking.L5'
slot(u, 'flow.e1', 'straw:drinking straw', 'clayball:clay ball', 'tape:masking tape', 'pencil:pencil', 'glass_water:clear tumbler', 'salt:salt', 'ruler:ruler')
slot(u, 'flow.e2', 'clay:modelling clay', 'bowl_water:bowl of water', 'rupee:1-rupee coins', 'hanky:towel', 'paper:paper', 'kitchenscale:kitchen scale')
slot(u, 'flow.a1', 'katori:katori', 'plate:wide plate', 'stone:smooth stone', 'spoon:steel spoon', 'spool:thread', 'meascup:measuring cup', 'kitchenscale:kitchen scale')
slot(u, 'flow.a2', 'honey:honey', 'cup_water:turmeric water', 'oilbottle:cooking oil', 'glass_tall:tall glass', 'spoon:spoon')
slot(u, 'flow.p1', 'foil:foil squares', 'bowl_water:bowl of water', 'spoon:spoon', 'rupee:1-rupee coins', 'cardstrips:card strip', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.ch1', 'pbottle:bottle with cap', 'sachet:sauce sachet', 'clayball:clay ball', 'glass_water:glass of water', 'paper:paper')

u = 'sci.the-very-small.balls-and-ripples.L3'
slot(u, 'flow.e1', 'marbles:marbles', 'rope:cotton rope', 'ribbon:ribbon', 'tray:steel tray', 'jug:jug of water', 'slips:paper scraps', 'hanky:towel', 'torch:torch', 'pencil:pencil', 'paper:paper')
slot(u, 'flow.a1', 'tray:steel tray', 'jug:jug of water', 'torch:torch', 'slips:paper scraps', 'hanky:towel', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a2', 'card:stiff card', 'scissors:scissors', 'tray:tray', 'dal:rice', 'books:books', 'ruler:ruler', 'pencil:pencil')
slot(u, 'flow.a3', 'marble:marble', 'bowl:steel bowl', 'spoon:spoon', 'tape:masking tape', 'chalk:chalk')
slot(u, 'flow.a4', 'slips:paper slips', 'katori:steel katori', 'strip_cols:strip with columns', 'pencil:pencil', 'ruler:ruler')
slot(u, 'flow.p1', 'notebook:notebook', 'pencil:pencil', 'marble:marble', 'torch:torch', 'bowl_water:bowl of water')
slot(u, 'flow.ch1', 'tray_boat:tray and boat', 'books:books', 'katori:steel katoris', 'hanky:folded cloth', 'sponge:sponge', 'torch:torch', 'hanky:towel', 'paper:paper', 'pencil:pencil')

u = 'sci.the-very-small.waves-of-matter.L5'
slot(u, 'flow.e1', 'pencils:pencils', 'phone:phone torch', 'foilpin:foil with pin', 'tape_clear:sticky tape', 'rubberband:rubber bands', 'cardstrips:paper strips', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a1', 'die:die', 'coin:coin', 'strip_cols:strip with columns', 'pencil:pencil', 'ruler:ruler')
slot(u, 'flow.a2', 'rope:cotton rope', 'doorhandle:door handle', 'slinky:slinky', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a3', 'paper:paper', 'pencil:pencil', 'calculator:phone calculator')
slot(u, 'flow.p1', 'notebook:notebook', 'stapled:stapled sheets', 'pencil:pencil')
slot(u, 'flow.ch1', 'phone:phone torch', 'foilpin:foil pinhole', 'pencils:pencils', 'cardstrips:card strips', 'rubberband:rubber bands', 'tape:tape', 'paperclips:paper clips', 'cardboardbox:cardboard', 'ruler:ruler', 'paper:paper')

u = 'sci.weather.natural-events.L4'
slot(u, 'flow.e1', 'plate:steel plates', 'bowls:bowls', 'sponges:dry sponges', 'hanky:folded towel', 'tumbler:steel tumbler', 'measjug:measuring jug', 'books:books', 'phonetimer:phone timer', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.e2', 'tray_soil:tray with soil', 'tablespoon:tablespoon', 'glass_water:tumbler of water', 'grass:dry grass', 'spool:string', 'newspaper:newspaper', 'phonetimer:phone timer')
slot(u, 'flow.a1', 'plasticbox:plastic box', 'waterbottle:water bottle', 'bagfood:dry food', 'torch:torch', 'firstaid:first-aid box', 'teddy:toy', 'comb:comb', 'book_hard:heavy book', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a2', 'toyphone:toy phone', 'wood:block of wood', 'paper:paper', 'pencil:pencil')
slot(u, 'flow.a3', 'tray:steel tray', 'measjug:measuring jug', 'ruler:ruler', 'tumbler:steel tumbler')
slot(u, 'flow.p1', 'lanemap:lane map', 'plasticbox:plastic box', 'phone:phone', 'pencil:pencil')
slot(u, 'flow.ch1', 'plate:steel plate', 'bowl:bowl', 'books:books', 'sponges:sponges', 'hanky:folded cloth', 'cardstrips:cardboard', 'cups_small:small cups', 'caps:bottle caps', 'spool:thread', 'measjug:measuring jug', 'glass_water:tumbler of water')

# not drawn: a toy figure is person-shaped
SKIP = {'sci.genetics.albinism.L4__flow.ch1'}

def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    for name, items in U.items():
        if name in SKIP: continue
        open(os.path.join(outdir, name + '.svg'), 'w').write(flatlay(list(items)))
    print(len(U) - len(SKIP), 'svgs')

if __name__ == '__main__': build(sys.argv[1])
