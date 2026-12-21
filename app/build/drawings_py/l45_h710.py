"""Code-drawn flat-lay kit pictures (flow.* slots) for ten L4/L5 science units.
python3 app/build/drawings_py/l45_h710.py <out dir>   writes <unit id>__<slot>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

PAPER, STEEL, STEEL2, WATERC, GLASS = '#fffdf5', '#b9c0cc', '#8f98a8', '#8fd3f4', '#e9f6fb'
def rect(x, y, w, h, f, r=5, rot=0, st=None):
    return (f'<rect class="o" x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{r}" fill="{f}" '
            f'transform="rotate({rot} {x} {y})"' + (f' style="stroke-width:{st}"' if st else '') + '/>')
def el(x, y, rx, ry, f, rot=0): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})"/>'
def circ(x, y, r, f): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def dot(x, y, r, f=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def pth(d, f='none', w=None, c=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}' + (f';stroke:{c}' if c else '') + '"' if w or c else '') + '/>'
def ln(x1, y1, x2, y2, w=3, c=None): return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke-width:{w}' + (f';stroke:{c}' if c else '') + '"/>'
def poly(pts, f): return f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}"/>'
def G(b, x=0, y=0, rot=0, s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'

# ---------- objects (drawn in about a 110 x 110 box around 0,0) ----------
def sheet(w=78, h=96, lines=3, f=PAPER, rot=0):
    b = rect(0, 0, w, h, f, 3)
    for i in range(lines): b += ln(-w / 2 + 12, -h / 2 + 22 + i * 16, w / 2 - 12, -h / 2 + 22 + i * 16, 2.5, '#9aa3b5')
    return G(b, rot=rot)
def slips(): return G(rect(0, 0, 60, 36, '#fff', 3), -8, -22, -8) + G(rect(0, 0, 60, 36, '#ffe9a8', 3), 10, 0, 6) + G(rect(0, 0, 60, 36, '#cfeefc', 3), -6, 24, -3)
def strips(n=3): return ''.join(G(rect(0, 0, 100, 18, c, 2), 0, -30 + i * 30, (-4, 3, -2)[i]) for i, c in enumerate(('#fff', '#ffe9a8', '#cfeefc')[:n]))
def strip(): return G(rect(0, 0, 100, 22, '#fff', 2), rot=-8) + ''.join(ln(-40 + i * 20, -8 - i * 0, -40 + i * 20, 8, 2, '#9aa3b5') for i in range(0))
def pencil(c='#f6c744', rot=-35, s=1):
    b = rect(-8, 0, 70, 16, c, 2) + poly([(27, -8), (50, 0), (27, 8)], '#f0d3a0') + poly([(42, -3), (50, 0), (42, 3)], INK) + rect(-46, 0, 10, 16, '#e8593b', 2)
    return G(b, rot=rot, s=s)
def pencils(): return G(pencil('#e8593b', -30, .75), -6, -22) + G(pencil('#4aa3df', -30, .75), 0, 0) + G(pencil('#7ab648', -30, .75), 6, 22)
def pen(c='#2f6fc4'): return G(rect(-6, 0, 74, 13, c, 6) + poly([(31, -6), (48, 0), (31, 6)], '#e8ecf2') + rect(-40, 0, 6, 13, INK, 2), rot=-35)
def marker(): return G(rect(-4, 0, 70, 22, '#7ab648', 5) + rect(40, 0, 20, 18, INK, 3), rot=-35)
def crayon(): return G(rect(0, 0, 72, 20, '#e8593b', 3) + rect(0, 0, 36, 20, '#fff', 0).replace('fill="#fff"', 'fill="#fff" opacity=".0"') + poly([(36, -10), (56, 0), (36, 10)], '#e8593b'), rot=-35)
def eraser(): return G(rect(0, 0, 62, 34, '#f4a6b7', 5) + rect(10, 0, 40, 34, '#4aa3df', 0), rot=-10)
def ruler(w=110):
    b = rect(0, 0, w, 30, '#ffd966', 3)
    for i in range(-int(w / 2) + 10, int(w / 2) - 5, 10): b += ln(i, -15, i, -15 + (13 if (i // 10) % 2 == 0 else 8), 2)
    return G(b, rot=-12)
def notebook(c='#4aa3df'):
    return rect(0, 0, 80, 100, c, 5) + rect(8, 0, 56, 82, PAPER, 3) + ''.join(circ(-34, -36 + i * 24, 5, '#fff') for i in range(4)) + ''.join(ln(-6, -20 + i * 14, 30, -20 + i * 14, 2.5, '#9aa3b5') for i in range(4))
def squared():
    b = rect(0, 0, 80, 100, '#fff', 3)
    for i in range(-30, 31, 15): b += ln(i, -44, i, 44, 1.5, '#9bd0ea') + ln(-35, i * 1.4, 35, i * 1.4, 1.5, '#9bd0ea')
    return b
def phone(screen='#4aa3df', t=''):
    return rect(0, 0, 58, 100, '#2b3350', 10) + rect(0, -2, 48, 78, screen, 3) + (f'<text class="s" x="0" y="8" text-anchor="middle" style="font-size:19px">{t}</text>' if t else '') + circ(0, 42, 4, '#9aa3b5')
def clock():
    return circ(0, 0, 46, '#fff') + ''.join(ln(math.sin(a * .5236) * 38, -math.cos(a * .5236) * 38, math.sin(a * .5236) * 43, -math.cos(a * .5236) * 43, 2.5) for a in range(12)) + ln(0, 0, 0, -30, 4) + ln(0, 0, 22, 8, 4) + dot(0, 0, 4)
def stopwatch(): return rect(0, -50, 14, 12, STEEL2, 2) + circ(0, 2, 44, '#fff') + ln(0, 2, 0, -26, 4) + ln(0, 2, 18, 14, 4) + dot(0, 2, 4)
def thermo():
    return G(rect(0, 0, 18, 100, '#fff', 8) + rect(0, 22, 8, 54, '#e8593b', 3) + circ(0, 44, 15, '#e8593b') + ''.join(ln(-9, -38 + i * 14, -3, -38 + i * 14, 2) for i in range(5)), rot=10)
def glass(level=.62, w='#bfe3f2', steel=False, wide=1.0):
    t = 46 * wide
    body = poly([(-t, -50), (t, -50), (t * .8, 50), (-t * .8, 50)], STEEL if steel else GLASS)
    if not steel and level:
        y = 50 - 100 * level; xw = t * .8 + (t - t * .8) * (level)
        body += poly([(-xw, y), (xw, y), (t * .8, 50), (-t * .8, 50)], w)
    return body + (ln(-t * .8, -30, t * .8 * 1, -30, 3, '#fff') if steel else '') + (pth(f'M{-t + 8},-40 L{-t * .8 + 6},30', 'none', 3).replace('class="o"', 'class="o" stroke="#fff" ').replace('stroke="#fff"', 'style="stroke:#fff"') if False else '')
def tumblers3(): return G(glass(.6, '#a9dcf5', wide=.55), -34, 4, 0, .8) + G(glass(.6, '#bfe3f2', wide=.55), 0, 0, 0, .8) + G(glass(.6, '#f7b878', wide=.55), 34, 4, 0, .8)
def bowl(f='#fff', fill=None, steel=False, w=52):
    b = pth(f'M{-w},-8 Q{-w + 4},{w * .8} 0,{w * .8} Q{w - 4},{w * .8} {w},-8Z', STEEL if steel else '#f4efe6')
    if fill: b = pth(f'M{-w},-8 Q{-w + 4},{w * .8} 0,{w * .8} Q{w - 4},{w * .8} {w},-8Z', STEEL if steel else '#f4efe6') + el(0, -8, w, 13, fill)
    return b if fill else b + el(0, -8, w, 13, '#e3dccb' if not steel else STEEL2)
def bowl_of(fill, grains=None, steel=True, w=52):
    fill = '#fffdf5' if fill == '#fff' and grains else fill
    b = bowl(fill=None, steel=steel, w=w) if False else pth(f'M{-w},-4 Q{-w + 4},{w * .8} 0,{w * .8} Q{w - 4},{w * .8} {w},-4Z', STEEL if steel else '#f4efe6')
    b = el(0, -4, w, 14, STEEL2 if steel else '#e3dccb') + pth(f'M{-w},-4 Q{-w + 4},{w * .8} 0,{w * .8} Q{w - 4},{w * .8} {w},-4Z', STEEL if steel else '#f4efe6')
    b += pth(f'M{-w + 4},-8 Q0,-36 {w - 4},-8 Q0,6 {-w + 4},-8Z', fill, 3)
    for i in range(7): b += dot(-26 + i * 9, -14 + (i % 3) * 4, 2.2, grains or '#fff')
    return b
def bowl_water(steel=True):
    w = 52
    return el(0, -6, w, 14, STEEL2 if steel else '#e3dccb') + pth(f'M{-w},-6 Q{-w + 4},{w * .8} 0,{w * .8} Q{w - 4},{w * .8} {w},-6Z', STEEL if steel else '#f4efe6') + el(0, -6, w - 8, 9, WATERC)
def bowl_empty(w=52): return el(0, -6, w, 14, STEEL2) + pth(f'M{-w},-6 Q{-w + 4},{w * .8} 0,{w * .8} Q{w - 4},{w * .8} {w},-6Z', STEEL) + el(0, -6, w - 7, 9, '#dfe3ea')
def bowls2(): return G(bowl_empty(), -20, 14, 0, .65) + G(bowl_empty(), 24, -8, 0, .65)
def plate(steel=False, food=None):
    b = el(0, 0, 54, 36, STEEL if steel else '#fff') + el(0, 0, 38, 24, '#dfe3ea' if steel else '#f1ece0')
    if food == 'meal': b += el(-10, -2, 14, 9, '#f6e7b4') + el(14, 4, 12, 8, '#7ab648') + el(8, -8, 8, 6, '#e8743b')
    return b
def katori(): return G(bowl_water(), 0, 6, 0, .6)
def saucer(): return el(0, 6, 40, 24, '#fff') + el(0, 4, 26, 14, '#f1ece0')
def spoon(steel=True, big=1.0):
    return G(el(34, 0, 22, 14, STEEL) + rect(-14, 0, 64, 8, STEEL, 4), rot=-30, s=big)
def spoons(): return G(spoon(), -14, 12, 0, .85) + G(spoon(), 10, -8, 8, .85)
def knife(): return G(poly([(-6, -9), (44, -9), (50, 0), (-6, 9)], STEEL) + rect(-36, 0, 56, 17, '#8a5a34', 6), rot=-30)
def apple(c='#e8593b'): return el(-12, 4, 28, 30, c) + el(12, 4, 28, 30, c) + ln(0, -22, 4, -42, 4) + el(18, -36, 14, 8, '#5fae4a', -25)
def lemon(c='#f6d533'): return el(0, 0, 42, 30, c, -15) + circ(-40, -12, 5, c) + circ(40, 12, 5, c)
def lemon_half(): return circ(0, 0, 38, '#f6d533') + circ(0, 0, 30, '#fff3a8') + ''.join(ln(0, 0, math.cos(a * 1.0472) * 30, math.sin(a * 1.0472) * 30, 2.5, '#e8c32c') for a in range(6)) + dot(0, 0, 3)
def lime(): return circ(0, 0, 32, '#8bc34a') + el(-10, -12, 8, 5, '#c5e39a', -30) + circ(0, -32, 3, '#5a9a3a')
def lemons2(): return G(lemon(), -14, 14, 0, .8) + G(lemon(), 14, -14, 20, .8)
def mango(): return el(0, 0, 40, 32, '#f2a33c', -25) + el(18, -22, 10, 6, '#5fae4a', -25)
def brinjal(): return pth('M-44,24 Q-50,-14 -4,-18 Q46,-22 36,22 Q14,50 -44,24Z', '#6a3d8f') + poly([(28, -6), (50, -26), (54, -14), (42, 4)], '#5fae4a')
def tamarind(): return bowl_of('#8a5a34', '#5a3a1a', steel=True, w=44)
def shaker(): return rect(0, 6, 44, 70, '#fff', 8) + pth('M-22,-28 Q0,-52 22,-28Z', STEEL, 4) + ''.join(dot(-8 + i * 8, -34, 2) for i in range(3)) + rect(0, 10, 44, 26, '#e8ecf2', 0)
def salt(): return bowl_of('#fff', '#d6dbe4', steel=False, w=44)
def sugar(): return bowl_of('#fff', '#cfd6e2', steel=False, w=44)
def bottle(c='#f6c744', h=104, cap='#e8593b', w=36, lab=True):
    b = rect(0, 8, w, h - 24, c, 10) + rect(0, -h / 2 + 4, 16, 22, c, 4) + rect(0, -h / 2 - 4, 20, 10, cap, 3)
    if lab: b += rect(0, 16, w, 28, '#fff', 0).replace('class="o"', 'class="o" style="stroke-width:2.5"')
    return b
def oil(): return bottle('#f6c744')
def dishliq(): return bottle('#5fcf8a', cap='#2f6fc4')
def glyc(): return bottle('#e9f6fb', 76, '#8f98a8', 30)
def waterbottle(): return bottle('#bfe3f2', 108, '#2f6fc4', 36, False)
def mjug(): return jug() + ''.join(ln(-33, -30 + i * 14, -22, -30 + i * 14, 2.5) for i in range(5))
def flask(): return rect(0, 6, 46, 90, '#c9743a', 12) + rect(0, -46, 36, 14, '#4aa3df', 4) + ln(-23, -6, 23, -6, 3, '#fff6e0')
def jug(c=WATERC):
    return pth('M-30,-44 L30,-44 L36,46 L-36,46Z', GLASS) + pth('M-33,-14 L33,-14 L36,46 L-36,46Z', c) + pth('M30,-30 Q56,-30 52,-4 Q50,14 33,14', 'none', 5)
def milkjug(): return jug('#fff')
def jar(c='#f2b01e', lid='#e8593b', h=84, w=60):
    return rect(0, 8, w, h - 14, GLASS, 12) + rect(0, 14, w - 6, h - 30, c, 8) + rect(0, -h / 2 + 2, w - 6, 16, lid, 4)
def honey(): return jar('#f2a81e')
def pickle(): return jar('#7a8f2a', '#e8593b')
def curdjar(): return jar('#fff', '#2f6fc4')
def nails(c='#8f98a8', n=3):
    b = ''
    for i in range(n): b += G(rect(0, 0, 76, 8, c, 3) + rect(-39, 0, 8, 22, c, 2) + poly([(38, -4), (54, 0), (38, 4)], c), 0, -26 + i * 26, -8 + i * 5)
    return b
def nail1(): return G(rect(0, 0, 90, 8, '#8f98a8', 3) + rect(-46, 0, 8, 22, '#8f98a8', 2) + poly([(45, -4), (62, 0), (45, 4)], '#8f98a8'), rot=-20)
def foil():
    return pth('M-44,-30 L40,-38 L48,26 L-36,40Z', '#e6e9f0') + ln(-30, -20, 30, 22, 2.5, '#fff') + ln(-10, -30, 10, 30, 2, '#9aa3b5') + ln(10, -32, 36, 10, 2, '#fff')
def foilstrip(): return G(rect(0, 0, 100, 22, '#e6e9f0', 2) + ln(-30, -8, 20, 8, 2.5, '#fff'), rot=-12)
def sandpaper(): return rect(0, 0, 86, 60, '#d9b27a', 3) + ''.join(dot(-30 + (i * 17) % 62, -18 + (i * 11) % 38, 2, '#8a5a34') for i in range(12))
def tape(c='#f2d58a'): return circ(0, 0, 40, c) + circ(0, 0, 18, '#fffdf5') + ln(40, 4, 62, 24, 12, c)
def clingroll(): return pth('M-50,-18 L40,-18 L40,30 L-50,30Z', '#e9f6fb') + el(-50, 6, 12, 24, '#fff') + el(40, 6, 12, 24, '#cfeefc') + ln(-44, -4, 30, -4, 2, '#fff')
def dabba(): return rect(0, 10, 90, 54, STEEL, 8) + rect(0, -22, 98, 16, '#cdd3de', 6) + ln(-34, 0, 34, 0, 3, '#fff') + circ(0, -32, 7, STEEL2)
def icepack(): return rect(0, 0, 88, 56, '#4aa3df', 14) + ''.join(ln(-30 + i * 20, -14, -30 + i * 20, 14, 3, '#fff') for i in range(4))
def icecubes(): return G(rect(0, 0, 46, 46, '#d8f1fb', 9) + ln(-14, -12, 6, -12, 4, '#fff'), -16, 12, -8) + G(rect(0, 0, 44, 44, '#cfeefc', 9) + ln(-12, -10, 6, -10, 4, '#fff'), 22, -10, 10) + G(rect(0, 0, 40, 40, '#d8f1fb', 8), 26, 28, -4)
def icebowl(): return bowl_water() + G(rect(0, 0, 26, 26, '#d8f1fb', 6), -14, -16, -10) + G(rect(0, 0, 24, 24, '#cfeefc', 6), 14, -18, 12)
def cloth(c='#e8743b', stripe='#fff'):
    return pth('M-48,-34 Q-24,-42 0,-34 T48,-34 L48,34 Q24,42 0,34 T-48,34Z', c) + ''.join(pth(f'M-48,{y} Q-24,{y - 8} 0,{y} T48,{y}', 'none', 2.5).replace('class="o"', f'class="o" style="stroke:{stripe}"') for y in (-12, 8, 24) if False) + ''.join(ln(-40, y, 40, y, 3, stripe) for y in (-12, 8))
def cottoncloth(): return cloth('#fff3f0', '#f4a6b7')
def blanket(): return rect(0, 0, 90, 66, '#e8593b', 8) + rect(0, -14, 90, 12, '#f6c744', 0) + rect(0, 12, 90, 12, '#f6c744', 0) + rect(0, 0, 90, 66, 'none', 8)
def mat(): return rect(0, 0, 100, 60, '#7ab648', 6) + ''.join(ln(-40 + i * 16, -24, -40 + i * 16, 24, 2.5, '#5a9a3a') for i in range(6))
def stringball(): return circ(0, 0, 36, '#e8c32c') + ''.join(pth(f'M{-30 + i * 4},{-14 + i * 11} Q0,{-30 + i * 14} {30 - i * 4},{-10 + i * 12}', 'none', 2.5) for i in range(4)) + pth('M30,10 Q56,30 40,40', 'none', 3)
def spool(): return rect(0, 0, 40, 66, '#e8593b', 4) + rect(0, -32, 56, 8, '#c9a46a', 3) + rect(0, 32, 56, 8, '#c9a46a', 3) + ''.join(ln(-20, -22 + i * 10, 20, -22 + i * 10, 2, '#fff') for i in range(5)) + pth('M-8,32 Q-30,50 -50,44 T-60,50', 'none', 2.5)
def needle(): return G(rect(0, 0, 90, 5, STEEL, 2) + el(-42, 0, 6, 3, '#fffdf5'), rot=-30) + pth('M-30,34 Q-4,10 16,28 T44,18', 'none', 3, '#e8593b')
def threadneedle(): return G(spool(), -20, 0, 0, .8) + G(needle(), 26, -4, 0, .7)
def rband(c='#e8593b', w=44):
    return f'<ellipse class="o n" cx="0" cy="0" rx="{w}" ry="{w * .62}" style="stroke:#1f2440;stroke-width:12"/><ellipse cx="0" cy="0" rx="{w}" ry="{w * .62}" fill="none" stroke="{c}" stroke-width="7"/>'
def rbands(): return G(rband('#e8593b', 40), -8, -16) + G(rband('#f6c744', 40), 8, 8, 20) + G(rband('#4aa3df', 36), -4, 28, -10)
def thickband(): return f'<ellipse class="o n" cx="0" cy="0" rx="40" ry="26" style="stroke:#1f2440;stroke-width:20"/><ellipse cx="0" cy="0" rx="40" ry="26" fill="none" stroke="#a9794a" stroke-width="14"/>'
def balloon(c='#e8593b'): return el(0, -10, 34, 42, c) + poly([(-6, 32), (6, 32), (0, 40)], c) + pth('M0,40 Q-10,56 4,72', 'none', 2.5)
def balloonstrip(): return G(rect(0, 0, 90, 24, '#e8593b', 6), rot=-10) + ln(-40, 14, 36, -6, 2, '#fff')
def balloons2(): return G(balloon('#e8593b'), -24, 6, 0, .8) + G(balloon('#4aa3df'), 26, 0, 0, .8)
def coins(): return circ(-16, 8, 26, '#f2c744') + circ(18, -10, 26, '#e8b030') + ln(-16, -6, -16, 20, 3) + ln(18, -26, 18, 0, 3)
def marbles(): return circ(-18, 6, 22, '#4aa3df') + circ(20, -8, 22, '#e8743b') + circ(10, 28, 18, '#7ab648') + dot(-24, -2, 5, '#fff') + dot(14, -14, 5, '#fff')
def dice(): return rect(0, 0, 62, 62, '#e8593b', 10, -8) + ''.join(dot(x, y, 5, '#fff') for x, y in ((-16, -16), (0, 0), (16, 16), (-16, 16), (16, -16)))
def dice2(): return G(dice(), -14, -10, 0, .7) + G(rect(0, 0, 62, 62, '#4aa3df', 10) + ''.join(dot(x, y, 5, '#fff') for x, y in ((-14, -14), (14, 14))), 22, 18, 12, .7) + G(rect(0, 0, 62, 62, '#f6c744', 10) + ''.join(dot(x, y, 5) for x, y in ((-14, -14), (0, 0), (14, 14))), 24, -26, 4, .6)
def cubes_paper(): return G(rect(0, 0, 44, 44, '#fff', 3), -16, 14, -6) + G(rect(0, 0, 44, 44, '#ffe9a8', 3), 18, -8, 8) + G(rect(0, 0, 44, 44, '#cfeefc', 3), 24, 30, -2)
def toycar(c='#e8593b'): return pth('M-50,14 L-50,-4 L-24,-6 L-10,-28 L26,-28 L38,-6 L52,0 L52,14Z', c) + poly([(-8, -22), (-16, -6), (6, -6), (6, -22)], '#bfe3f2') + poly([(14, -22), (14, -6), (32, -6), (24, -22)], '#bfe3f2') + circ(-28, 16, 12, INK) + circ(30, 16, 12, INK)
def cars2(): return G(toycar('#e8593b'), -4, -22, 0, .72) + G(toycar('#4aa3df'), 4, 28, 0, .72)
def clay(): return el(-6, 8, 34, 26, '#c97b4a') + el(26, -4, 22, 20, '#7ab648') + el(-2, -14, 18, 14, '#f6c744')
def clayball(): return circ(0, 0, 32, '#c97b4a') + el(-10, -10, 8, 5, '#e0a075')
def straw(): return G(rect(0, 0, 100, 10, '#fff', 4) + ''.join(ln(-40 + i * 20, -5, -30 + i * 20, 5, 3, '#e8593b') for i in range(5)), rot=-25)
def peg(): return G(rect(-16, 0, 40, 14, '#c9a46a', 3) + rect(16, 0, 40, 14, '#c9a46a', 3) + circ(0, 0, 7, STEEL2), rot=-35)
def tissue(): return pth('M-36,-30 Q-10,-46 14,-30 T40,-26 Q48,0 38,28 Q10,40 -14,30 T-40,24 Q-48,-4 -36,-30Z', '#fff') + pth('M-20,-10 Q0,-16 22,-8', 'none', 2, '#c9ced8')
def tissuebits(): return G(poly([(-10, -8), (12, -14), (20, 4), (-2, 12)], '#fff'), -20, -10, -10) + G(poly([(-10, -6), (10, -10), (14, 8), (-8, 8)], '#fff'), 22, 8, 20) + G(poly([(-8, -8), (8, -6), (6, 8), (-10, 6)], '#fff'), -6, 28, 5)
def magnet(): return pth('M-34,40 L-34,-4 A34,34 0 0 1 34,-4 L34,40 L14,40 L14,-4 A14,14 0 0 0 -14,-4 L-14,40Z', '#e8593b') + rect(-24, 34, 20, 16, '#e6e9f0', 0) + rect(24, 34, 20, 16, '#e6e9f0', 0)
def key(): return circ(-28, 0, 20, '#f2c744') + circ(-28, 0, 8, '#fff6e0') + rect(14, 0, 62, 10, '#f2c744', 3) + rect(36, 11, 8, 14, '#f2c744', 1) + rect(52, 11, 8, 10, '#f2c744', 1)
def bangle(): return f'<circle class="o n" cx="0" cy="0" r="36" style="stroke:#1f2440;stroke-width:20"/><circle cx="0" cy="0" r="36" fill="none" stroke="#e0b030" stroke-width="13"/>'
def lamp(): return pth('M-34,6 Q-34,34 0,34 Q34,34 34,6Z', '#e0b030') + pth('M30,8 Q52,6 56,-8 Q40,-6 32,2', '#e0b030') + el(0, 4, 36, 10, '#c99a20') + poly([(-4, -2), (4, -2), (0, -22)], '#f28c28')
def magnifier(): return G(f'<circle class="o" cx="-12" cy="-12" r="32" fill="#e9f6fb"/>' + rect(36, 36, 14, 40, '#8a5a34', 6, -45), 0, 0)
def wire(): return pth('M-50,20 Q-30,-30 -10,10 T30,-10 T52,24', 'none', 11) + pth('M-50,20 Q-30,-30 -10,10 T30,-10 T52,24', 'none', 5, '#d9772e')
def led(): return pth('M-18,10 L-18,-14 A18,18 0 0 1 18,-14 L18,10Z', '#e8593b') + rect(0, 12, 46, 6, '#e8593b', 1) + ln(-8, 18, -8, 50, 3) + ln(8, 18, 8, 42, 3)
def clipwires(): return pth('M-44,-16 Q-10,20 20,-12 T48,16', 'none', 10) + pth('M-44,-16 Q-10,20 20,-12 T48,16', 'none', 4, '#e8593b') + rect(-48, -16, 22, 14, STEEL2, 3, -20) + rect(52, 16, 22, 14, STEEL2, 3, -20)
def galv(): return nails('#aeb9d0', 3)
def spring(): return pth('M-52,0 L-40,0 L-30,-20 L-14,20 L2,-20 L18,20 L34,-20 L42,0 L52,0', 'none', 5)
def cup(): return poly([(-32, -42), (32, -42), (24, 44), (-24, 44)], '#f4a6b7') + ln(-32, -42, 32, -42, 6)
def claypot(): return pth('M-34,-34 Q-56,10 -26,38 Q0,48 26,38 Q56,10 34,-34Z', '#c9743a') + rect(0, -38, 50, 12, '#c9743a', 4) + ln(-38, 0, 38, 0, 2.5, '#9a5420')
def tray(): return poly([(-52, -20), (52, -20), (60, 30), (-60, 30)], '#d9dee8') + poly([(-40, -10), (40, -10), (46, 20), (-46, 20)], '#eef1f6')
def sand(): return pth('M-54,30 Q-30,30 -16,-10 Q0,-34 16,-10 Q30,30 54,30Z', '#f0d58c') + ''.join(dot(-30 + i * 14, 20 + (i % 2) * 4, 2, '#c9a45a') for i in range(5))
def fan(): return pth('M0,44 L-46,-14 A72,72 0 0 1 46,-14Z', '#f6c744') + ''.join(ln(0, 44, math.sin(a) * 66, 44 - math.cos(a) * 66, 2) for a in (-.5, -.25, 0, .25, .5)) + rect(0, 52, 10, 22, '#8a5a34', 3)
def newspaper(): return rect(0, 0, 86, 100, '#e8e5da', 2) + rect(0, -30, 62, 16, '#9aa3b5', 0) + ''.join(ln(-34, -6 + i * 12, 34, -6 + i * 12, 2.5, '#9aa3b5') for i in range(6))
def grain(c, steel=False): return bowl_of(c, {'#fff': '#cfd6e2', '#f2c744': '#b8901c', '#6b8a3a': '#3a5a1a', '#7ab648': '#3f7a22', '#d9a85a': '#9a6a22'}.get(c, '#999'), steel=steel, w=42)
def packet(c, shape=0): return pth('M-34,-48 L34,-48 L38,-40 L38,40 L34,48 L-34,48 L-38,40 L-38,-40Z', c) + ''.join(ln(-34, y, 34, y, 2.5) for y in (-40, 40)) + rect(0, 0, 50, 38, '#fff', 6)
def washpowder(): return packet('#2f6fc4')
def cheese(): return packet('#f6c744')
def breadpk(): return packet('#c9743a')
def milkpk(): return packet('#6bb7e8')
def tenderiser(): return packet('#e8593b')
def bread(): return el(0, 4, 50, 34, '#d99a4a') + pth('M-30,-8 Q-10,-24 10,-8', 'none', 3) + pth('M-6,-12 Q14,-28 34,-12', 'none', 3)
def idlibatter(): return bowl_of('#fff', '#e8e5da', steel=True, w=46)
def foodpacket(): return packet('#f28c28')
def alum(): return poly([(-30, 22), (-18, -22), (10, -30), (34, -4), (24, 26)], '#f4f1ea') + ln(-18, -22, 4, 4, 2.5) + ln(34, -4, 4, 4, 2.5) + ln(4, 4, -30, 22, 2.5)
def coffeefilter(): return pth('M-40,-14 L40,-14 L8,40 L-8,40Z', '#f3ead0') + el(0, -14, 40, 8, '#fff') 
def coffeefilters(): return G(coffeefilter(), 0, 0)
def teastrainer(): return G(circ(0, 0, 32, '#e6e9f0') + ''.join(ln(-22, y, 22, y, 1.5, '#9aa3b5') for y in (-12, 0, 12)) + rect(54, 0, 42, 9, STEEL, 4), -10, 0, -25)
def funnel(): return poly([(-40, -40), (40, -40), (8, 8), (-8, 8)], '#e8593b') + rect(0, 26, 16, 36, '#e8593b', 3)
def torch(): return G(rect(0, 4, 44, 26, '#2b3350', 4) + poly([(22, -9), (22, 17), (46, 28), (46, -20)], '#f6c744'), rot=-20)
def soil(): return pth('M-52,30 Q-30,26 -18,-6 Q0,-30 18,-6 Q30,26 52,30Z', '#7a4a2a') + ''.join(dot(-26 + i * 12, 16 + (i % 2) * 6, 3, '#4a2a14') for i in range(5))
def cottonwool(): return el(-18, 6, 26, 20, '#fff') + el(16, 8, 28, 20, '#fff') + el(0, -12, 28, 22, '#fff')
def chalk(): return G(rect(0, 0, 70, 16, '#fff', 4), -4, -14, -15) + G(rect(0, 0, 70, 16, '#fff6c8', 4), 6, 14, 10)
def chalkdust(): return pth('M-44,30 Q-24,24 -12,-4 Q0,-22 12,-4 Q24,24 44,30Z', '#fff') + ''.join(dot(-24 + i * 12, 20 + (i % 2) * 4, 2.5, '#e3dccb') for i in range(5))
def soda(): return bowl_of('#fff', '#e3dccb', steel=False, w=44)
def feltpens(): return G(rect(0, 0, 76, 16, '#111827', 6) + rect(-34, 0, 14, 16, '#444', 2) + poly([(38, -6), (50, 0), (38, 6)], '#111827'), -4, -14, -12) + G(rect(0, 0, 76, 16, '#8a5a34', 6) + rect(-34, 0, 14, 16, '#444', 2) + poly([(38, -6), (50, 0), (38, 6)], '#8a5a34'), 4, 14, 8)
def dropper(): return G(poly([(-6, -8), (6, -8), (2, 36), (-2, 36)], '#e9f6fb') + el(0, -26, 12, 18, '#2f6fc4') + rect(0, -12, 20, 6, '#2b3350', 2), rot=20)
def camphor(): return circ(0, 0, 30, '#fff') + circ(0, 0, 18, '#f1ece0')
def toothpick(): return G(rect(0, 0, 96, 5, '#e0b878', 2) + poly([(48, -2.5), (58, 0), (48, 2.5)], '#e0b878'), rot=-25)
def book(c='#2f6fc4'): return rect(0, 0, 90, 64, c, 4) + rect(4, 0, 80, 52, '#fffdf5', 2) + ln(-40, -26, -40, 26, 3)
def books(): return rect(0, 16, 96, 26, '#e8593b', 4) + rect(4, -10, 90, 26, '#2f6fc4', 4) + rect(-2, -36, 84, 22, '#7ab648', 4) + ln(-40, -36, -40, -14, 2.5)
def waxpaper(): return G(rect(0, 0, 84, 62, '#f3efe0', 2) + ln(-30, 0, 30, 0, 2.5, '#fff'), rot=-6)
def waxleaf(): return el(0, 0, 50, 30, '#4f9d3f', -20) + ln(-40, 12, 40, -12, 3, '#2d6a2a')
def candle(): return rect(0, 14, 34, 54, '#fff6c8', 5) + ln(0, -14, 0, -2, 3) + pth('M0,-44 Q12,-24 0,-14 Q-12,-24 0,-44Z', '#f28c28') + el(0, 56, 22, 6, '#e3dccb')
def flour(): return bowl_of('#fff', '#fff', steel=True, w=44)
def calc(): return rect(0, 0, 64, 90, '#2b3350', 8) + rect(0, -26, 50, 20, '#bfe3f2', 3) + ''.join(rect(-16 + c * 16, 4 + r * 18, 12, 12, '#e8ecf2', 3) for c in range(3) for r in range(3))
def glowstickers(): return ''.join(G(poly([(math.sin(i * 1.2566) * 20, -math.cos(i * 1.2566) * 20) if k % 2 == 0 else (math.sin(i * 1.2566 + .6283) * 9, -math.cos(i * 1.2566 + .6283) * 9) for i in range(5) for k in (0, 1)], '#c8f26b'), x, y, r, s) for x, y, r, s in ((-24, -12, 0, 1.0), (22, -22, 20, .8), (10, 24, -10, 1.1)))
def box(): return poly([(-44, -20), (0, -36), (44, -20), (0, -4)], '#d9b27a') + poly([(-44, -20), (0, -4), (0, 44), (-44, 26)], '#c99a5a') + poly([(0, -4), (44, -20), (44, 26), (0, 44)], '#b9854a')
def cardboard(): return G(rect(0, 0, 90, 60, '#c99a5a', 3) + ln(-36, -8, 36, -8, 2, '#a9794a') + ln(-36, 8, 36, 8, 2, '#a9794a'), rot=-5)
def tub(): return poly([(-50, -24), (50, -24), (40, 40), (-40, 40)], '#cfeefc') + poly([(-47, -6), (47, -6), (40, 40), (-40, 40)], WATERC) + ln(-50, -24, 50, -24, 6)
def paddle(): return rect(0, 0, 52, 66, '#e8c32c', 4) + rect(0, 56, 10, 34, '#c9a46a', 3)
def tapemeasure(): return circ(0, 0, 36, '#f6c744') + circ(0, 0, 14, '#fff6e0') + rect(46, 14, 40, 10, '#fff', 2)
def glowticks(): return glowstickers()
def codecards(): 
    b = ''
    for i, (x, y) in enumerate(((-26, -26), (26, -26), (-26, 26), (26, 26))): b += rect(x, y, 44, 44, '#fff', 5)
    return b + circ(-26, -26, 12, '#e8593b') + rect(26, -26, 22, 22, '#4aa3df', 2) + poly([(-26, 14), (-14, 36), (-38, 36)], '#7ab648') + poly([(math.sin(a * 1.2566 + (0 if a % 2 == 0 else 0)) * (14 if True else 0) + 26, -math.cos(a * 1.2566) * 14 + 26) for a in range(5)], '#f6c744')
def codetable(): return rect(0, 0, 84, 100, '#fff', 3) + ''.join(rect(-24 + c * 24, -30 + r * 24, 18, 18, col, 2) for c, col in enumerate(('#e8593b', '#4aa3df', '#7ab648')) for r in range(3)) 
def papersquares(): return G(rect(0, 0, 36, 36, '#e8593b', 2), -26, -20, -8) + G(rect(0, 0, 36, 36, '#4aa3df', 2), 14, -22, 10) + G(rect(0, 0, 36, 36, '#7ab648', 2), -12, 22, 4) + G(rect(0, 0, 36, 36, '#f6c744', 2), 30, 20, -12)
def letters(): return G(rect(0, 0, 104, 34, '#fff', 3) + ''.join(f'<text class="s" x="{-40 + i * 16}" y="7" text-anchor="middle" style="font-size:20px">{c}</text>' for i, c in enumerate('CATCAT')), rot=-4)
def scissors(): return G(f'<ellipse class="o" cx="-30" cy="-12" rx="14" ry="10" fill="#e8593b"/><ellipse class="o" cx="-30" cy="12" rx="14" ry="10" fill="#e8593b"/>' + poly([(-18, -8), (50, 6), (50, 12), (-18, -2)], STEEL) + poly([(-18, 8), (50, -6), (50, -12), (-18, 2)], STEEL), rot=-20)
def gluestick(): return rect(0, 14, 34, 54, '#4aa3df', 6) + rect(0, -22, 30, 34, '#f4efe6', 6)
def paperbag(): return poly([(-36, -40), (36, -40), (44, 44), (-44, 44)], '#c99a5a') + pth('M-36,-40 L0,-26 L36,-40', 'none', 3)
def paperroll(): return rect(0, 0, 100, 60, '#fff', 6) + el(-50, 0, 12, 30, '#e3dccb') + el(50, 0, 12, 30, '#e3dccb')
def plasticbag(): return pth('M-34,-34 Q-20,-52 -8,-34 M8,-34 Q20,-52 34,-34', 'none', 3) + pth('M-36,-34 L36,-34 L44,44 L-44,44Z', '#e9f6fb')
def clips(): return pth('M-30,-28 L-30,26 Q-30,40 -14,40 Q2,40 2,26 L2,-14 Q2,-20 -4,-20 Q-10,-20 -10,-14 L-10,24', 'none', 4) + pth('M12,-24 L12,30 Q12,44 28,44 Q44,44 44,30 L44,-10', 'none', 4)
def coloured(): return pencils()
def wcloth(): return cloth('#c9743a', '#f6c744')
def shawl(): return cloth('#8a5a9a', '#f4a6b7')
def socks(): return pth('M-22,-44 L10,-44 L10,0 L40,20 Q48,38 28,40 L-16,26 Q-24,20 -22,0Z', '#f4a6b7') + rect(-6, -40, 32, 12, '#fff', 3)
def sawdust(): return pth('M-50,30 Q-30,24 -18,-4 Q0,-26 18,-4 Q30,24 50,30Z', '#e0b878') + ''.join(dot(-24 + i * 12, 18 + (i % 2) * 5, 2, '#a9794a') for i in range(5))
def steelbox(): return dabba()
def coveredpot(): return pth('M-40,0 L40,0 L36,44 L-36,44Z', STEEL) + pth('M-44,0 Q0,-44 44,0Z', '#cdd3de') + circ(0, -28, 6, STEEL2)
def steelglasses(): return G(glass(0, steel=True, wide=.55), -26, 8, 0, .75) + G(glass(0, steel=True, wide=.55), 26, 0, 0, .75)
def tubs(): return G(tub(), -18, 18, 0, .6) + G(tub(), 22, -16, 0, .6)
def moongd(): return grain('#6aaa4a')
def hairelastic(): return f'<circle class="o n" cx="0" cy="0" r="30" style="stroke:#1f2440;stroke-width:14"/><circle cx="0" cy="0" r="30" fill="none" stroke="#e8593b" stroke-width="8"/>'
def clickpen(): return G(rect(0, 0, 90, 16, '#2f6fc4', 7) + rect(-44, 0, 8, 12, STEEL2, 2) + poly([(45, -7), (60, 0), (45, 7)], '#e8ecf2'), rot=-30)
def sponge(): return rect(0, 0, 80, 54, '#f6d533', 12) + ''.join(circ(-24 + (i * 22) % 56, -14 + (i * 13) % 30, 4, '#c9a52c') for i in range(6)) 
def plasticruler(): return G(rect(0, 0, 110, 24, '#cfeefc', 3) + ''.join(ln(-48 + i * 12, -12, -48 + i * 12, -4, 2) for i in range(9)), rot=-12)
def spring_small(): return spring()
def tablespoon(): return spoon(big=1.15)
def teaspoon(): return spoon(big=.8)
def eno(): return packet('#4aa3df')
def emptyglasses(): return G(glass(.55, '#bfe3f2', wide=.6), -24, 6, 0, .85) + G(glass(.55, '#bfe3f2', wide=.6), 26, -6, 0, .85)
def cookbook(): return rect(0, 0, 82, 100, '#e8743b', 5) + rect(-33, 0, 8, 100, '#c9582a', 2) + circ(4, -8, 22, '#fff') + circ(4, -8, 13, '#f6c744') + ln(-10, 34, 18, 34, 3, '#fff')
def indiamap():
    pts = [(-8, -50), (8, -44), (16, -36), (30, -26), (46, -20), (36, -10), (18, -8), (10, 8), (2, 46), (-6, 30), (-14, 10), (-32, -4), (-44, -10), (-30, -22), (-20, -30), (-18, -42)]
    return rect(0, 0, 100, 100, '#bfe3f2', 4) + poly([(x * .85, y * .85) for x, y in pts], '#9bd05a')
def drink_cup(): return cup()
def jarwater(): return jar(WATERC, '#8f98a8')
def rice_plate(): return plate(food='meal')
def plate_food(): return plate(food='meal')
def paperbitsstrip(): return strip()
def watercup(): return cup()
def stick(): return G(rect(0, 0, 100, 8, '#c9a46a', 3), rot=-25)
def cotton_sheet(): return cloth('#fff', '#9bd0ea')
def pot_watercan(): return jug()
def tea(): return grain('#6b8a3a', steel=False)
def dal(): return grain('#f2c744', steel=False)
def rice(): return grain('#fff', steel=False)
def wheat(): return grain('#d9a85a', steel=False)
def moong(): return grain('#7ab648', steel=False)
def smallbowls(): return G(bowl_of('#fff', '#f1ece0', steel=False, w=40), -20, 10, 0, .7) + G(bowl_of('#fff', '#f1ece0', steel=False, w=40), 24, -10, 0, .7)
def smallplates(): return G(plate(), -16, 12, 0, .7) + G(plate(), 20, -10, 0, .7)
def darkplates(): return G(plate(steel=True), -14, 12, 0, .7).replace('#b9c0cc', '#6b7488') + G(plate(steel=True), 20, -10, 0, .7).replace('#b9c0cc', '#6b7488')
def lemoncut(): return lemon_half()
def clipsset(): return clips()
def qtip(): return stick()

ITEMS = {}
def reg(key, label, fn): ITEMS[key] = (label, fn)
for k, l, f in [
 ('eno', 'Eno fruit salt', eno), ('paper', 'Paper', lambda: sheet()), ('sheets', 'Paper sheets', lambda: G(sheet(), -10, -6, -6) + G(sheet(f='#fff6e0'), 12, 6, 6)),
 ('slips', 'Paper slips', slips), ('strips', 'Paper strips', strips), ('strip', 'Paper strip', strip), ('pencil', 'Pencil', lambda: pencil(rot=-35, s=1.0)),
 ('pen', 'Pen', pen), ('marker', 'Marker', marker), ('crayon', 'Wax crayon', crayon), ('eraser', 'Eraser', eraser), ('pencils', 'Coloured pencils', pencils),
 ('ruler', 'Ruler', ruler), ('notebook', 'Notebook', notebook), ('squared', 'Squared paper', squared), ('phone', 'Phone', lambda: phone()),
 ('stopwatch', 'Stopwatch', stopwatch), ('clock', 'Clock', clock), ('thermo', 'Thermometer', thermo),
 ('tumbler', 'Clear tumbler', lambda: glass(.6, wide=.6)), ('tumbler3', 'Cold, room, warm', tumblers3), ('tumblers', 'Tumblers', emptyglasses),
 ('steelglasses', 'Steel tumblers', steelglasses), ('bowl_water', 'Bowl of water', lambda: bowl_water(False)), ('steelbowls', 'Steel bowls', bowls2),
 ('steelbowl', 'Steel bowl', bowl_empty), ('mjug', 'Measuring jug', mjug), ('flask', 'Flask of hot water', flask),
 ('plate', 'Plate', plate), ('plates', 'Plates', smallplates), ('steelplate', 'Steel plate', lambda: plate(steel=True)), ('darkplates', 'Dark plates', darkplates),
 ('katori', 'Katori of water', katori), ('saucer', 'Saucer', saucer), ('spoon', 'Spoon', spoon), ('spoons', 'Steel spoons', spoons),
 ('teaspoon', 'Teaspoon', teaspoon), ('tablespoon', 'Tablespoon', tablespoon), ('knife', 'Knife', knife), ('apple', 'Apple', apple),
 ('lemon', 'Lemon', lemon), ('lemonhalf', 'Lemon half', lemon_half), ('lemons', 'Lemons', lemons2), ('lime', 'Lime', lime), ('mango', 'Raw mango', lambda: G(mango(), 0, 0)),
 ('brinjal', 'Brinjal', brinjal), ('tamarind', 'Tamarind pulp', tamarind), ('salt', 'Salt', salt), ('sugar', 'Sugar', sugar), ('oil', 'Cooking oil', oil),
 ('dishliq', 'Dish-wash liquid', dishliq), ('glyc', 'Glycerine', glyc), ('jug', 'Jug of water', jug), ('milkjug', 'Jug of milk', milkjug),
 ('jar', 'Jar', jarwater), ('honey', 'Honey', honey), ('pickle', 'Pickle', pickle), ('curd', 'Curd', curdjar), ('jars', 'Jars', lambda: G(jar(), -24, 8, 0, .8) + G(jar(WATERC, '#8f98a8'), 24, -4, 0, .8)),
 ('nails', 'Iron nails', nails), ('nail', 'Iron nail', nail1), ('galv', 'Galvanised nails', galv), ('foil', 'Kitchen foil', foil), ('foilstrip', 'Foil strip', foilstrip),
 ('sandpaper', 'Sandpaper', sandpaper), ('tape', 'Tape', tape), ('papertape', 'Paper tape', lambda: tape('#f3e3b5')), ('cling', 'Cling film', clingroll),
 ('dabba', 'Steel dabba', dabba), ('icepack', 'Ice pack', icepack), ('ice', 'Ice cubes', icecubes), ('icebowl', 'Bowl of ice', icebowl),
 ('cloth', 'Cloth', lambda: cloth()), ('cottoncloths', 'Cotton cloths', lambda: G(cottoncloth(), -8, -6, -5, .9) + G(cloth('#bfe3f2', '#fff'), 10, 10, 6, .9)),
 ('cottoncloth', 'Cotton cloth', cottoncloth), ('oldcloth', 'Old cloth', wcloth), ('blanket', 'Folded blanket', blanket), ('mat', 'Mat', mat),
 ('string', 'String', stringball), ('thread', 'Thread', spool), ('threadneedle', 'Thread, needle', threadneedle), ('rband', 'Rubber band', lambda: rband()),
 ('rbands', 'Rubber bands', rbands), ('thickband', 'Thick band', thickband), ('balloon', 'Balloon', balloon), ('balloons', 'Balloons', balloons2), ('balloonstrip', 'Balloon strip', balloonstrip),
 ('coins', 'Coins', coins), ('marbles', 'Marbles', marbles), ('dice', 'Dice', dice2), ('cubes', 'Paper cubes', cubes_paper), ('toycars', 'Toy cars', cars2),
 ('clay', 'Clay', clay), ('clayball', 'Clay ball', clayball), ('straw', 'Straw', straw), ('peg', 'Clothes peg', peg), ('tissue', 'Tissue', tissue),
 ('tissuebits', 'Torn tissue', tissuebits), ('magnet', 'Fridge magnet', magnet), ('key', 'House key', key), ('bangle', 'Brass bangle', bangle), ('lamp', 'Brass lamp', lamp),
 ('magnifier', 'Magnifier', magnifier), ('wire', 'Copper wire', wire), ('led', 'Red LED', led), ('clipwires', 'Clip wires', clipwires),
 ('spring', 'Spring', spring), ('cup', 'Plastic cup', cup), ('bottle', 'Water bottle', waterbottle), ('claypot', 'Clay pot', claypot), ('tray', 'Tray', tray),
 ('sand', 'Sand', sand), ('fan', 'Paper fan', fan), ('newspaper', 'Newspaper', newspaper), ('rice', 'Rice', rice), ('dal', 'Dal', dal), ('tea', 'Dry tea leaves', tea),
 ('moong', 'Whole moong', moong), ('wheat', 'Wheat grains', wheat), ('washpowder', 'Washing powder', washpowder), ('cheese', 'Cheese', cheese), ('breadpk', 'Bread', breadpk),
 ('milkpk', 'Lactose-free milk', milkpk), ('tenderiser', 'Meat tenderiser', tenderiser), ('bread', 'Loaf of bread', bread), ('batter', 'Idli batter', idlibatter),
 ('foodpacket', 'Food packet', foodpacket), ('alum', 'Alum', alum), ('coffeefilter', 'Coffee filter', coffeefilter), ('strainer', 'Tea strainer', teastrainer),
 ('funnel', 'Funnel', funnel), ('torch', 'Torch', torch), ('soil', 'Soil', soil), ('cottonwool', 'Cotton wool', cottonwool), ('chalk', 'Chalk dust', chalkdust),
 ('soda', 'Baking soda', soda), ('feltpens', 'Felt-tip pens', feltpens), ('dropper', 'Dropper', dropper), ('camphor', 'Camphor tablet', camphor),
 ('toothpick', 'Toothpick', toothpick), ('book', 'Book', book), ('books', 'Thick books', books), ('waxpaper', 'Waxed paper', waxpaper), ('waxleaf', 'Waxy leaf', waxleaf),
 ('candle', 'Candle stub', candle), ('flour', 'Flour', flour), ('calc', 'Calculator', calc), ('glow', 'Glow stickers', glowstickers), ('box', 'Closed box', box),
 ('cardboard', 'Cardboard', cardboard), ('tub', 'Tub of water', tub), ('tubs', 'Clear tubs', tubs), ('paddle', 'Card paddle', paddle), ('tapemeasure', 'Tape measure', tapemeasure),
 ('codecards', 'Shape cards', codecards), ('codetable', 'Code table', codetable), ('squares', 'Paper squares', papersquares), ('letters', 'Row of letters', letters),
 ('scissors', 'Blunt scissors', scissors), ('gluestick', 'Glue stick', gluestick), ('paperbag', 'Paper bag', paperbag), ('paperroll', 'Roll of paper', paperroll),
 ('plasticbag', 'Plastic bag', plasticbag), ('clips', 'Clips', clips), ('shawl', 'Woollen shawl', shawl), ('socks', 'Socks', socks), ('sawdust', 'Sawdust', sawdust),
 ('coveredpot', 'Covered pot', coveredpot), ('hairelastic', 'Hair elastic', hairelastic), ('clickpen', 'Click pen', clickpen), ('sponge', 'Sponge', sponge),
 ('plasticruler', 'Thin ruler', plasticruler), ('cookbook', 'Cookbook', cookbook), ('indiamap', 'Map of India', indiamap), ('stick', 'Stick', stick),
 ('mealplate', 'Plate of food', plate_food), ('smallbowls', 'Small bowls', smallbowls), ('cottonsheet', 'Cotton sheet', cotton_sheet), ('blank_ruler2', 'Second ruler', lambda: ruler(100)),
 ('bowlrice', 'Bowl of rice', lambda: bowl_of('#fff', '#fff', steel=True, w=44)), ('kitchenpaper', 'Kitchen paper', paperroll), ('tissuebox', 'Kitchen tissue', paperroll),
 ('smallbox', 'Small box', box), ('toycar', 'Toy cars', cars2), ('washtub', 'Tub', tub),
]: reg(k, l, f)

SLOTS = {
'sci.changes.chemical-reactions.L5': {
 'e1': 'apple knife plate bowl_water lemonhalf strips pencil spoon cling phone'.split(),
 'e2': 'eno teaspoon saucer tumbler3 stopwatch paper pencil'.split(),
 'a1': 'steelplate spoons icebowl paper pencil'.split(),
 'a2': 'slips pencil string sheets'.split(),
 'a3': 'mat blanket paper pencil'.split(),
 'p1': 'nails steelbowls salt oil cloth paper pencil phone'.split(),
 'ch1': 'apple lemon salt cup spoon cling foil dabba icepack slips pencil'.split()},
'sci.chemistry.electrochemistry.L5': {
 'e1': 'nails tumblers jug salt oil foilstrip sandpaper pen tissue pencil'.split(),
 'a1': 'lemons galv wire led clipwires paper pencil'.split(),
 'a2': 'magnet spoon key bangle lamp magnifier paper pencil'.split(),
 'p1': 'nail galv tumblers salt sandpaper pen tissue jug'.split(),
 'ch1': 'nails tumblers salt oil crayon candle foil tape pen'.split()},
'sci.energy.engines-and-fridges.L4': {
 'e1': 'rbands thickband balloonstrip clock paper pencil'.split(),
 'e2': 'steelglasses cottoncloths jug thermo rbands tray fan newspaper'.split(),
 'a1': 'notebook pencil thermo'.split(),
 'a2': 'codecards pencil'.split(),
 'a3': 'slips pencil'.split(),
 'p1': 'thermo notebook squared pencil cottonsheet oldcloth clock'.split(),
 'ch1': 'bottle cottoncloths claypot tray sand bowl_water thermo fan'.split()},
'sci.food.where-food-comes-from.L4': {
 'e1': 'tablespoon teaspoon ruler rice plate notebook pencil'.split(),
 'e2': 'moong wheat rice smallbowls plates tissuebox pen strips ruler'.split(),
 'a1': 'rice dal tissuebits tea newspaper steelplate fan'.split(),
 'a2': 'paper pencils mealplate pen'.split(),
 'a3': 'paper pencil pencils indiamap foodpacket'.split(),
 'a4': 'paper pencil cookbook bowlrice'.split(),
 'p1': 'strip paperroll pencils paperbag notebook phone'.split(),
 'ch1': 'rice newspaper cloth plasticbag threadneedle tape rbands clips teaspoon tray pencil'.split()},
'sci.forces.stretching-springs.L5': {
 'e1': 'rband cup thread mjug strip papertape ruler pencil blanket lime squared spring'.split(),
 'e2': 'rbands stick cup mjug ruler strip blanket'.split(),
 'a1': 'clickpen hairelastic sponge plasticruler rband spoon'.split(),
 'a2': 'plasticruler books cup mjug thread tape blank_ruler2'.split(),
 'a3': 'paper pencil'.split(),
 'p1': 'rband cup strip mjug ruler pencil clock smallbox'.split(),
 'ch1': 'rbands cup plasticruler stick thread papertape mjug strips'.split()},
'sci.genetics.dna-and-rna.L5': {
 'e1': 'strip pencil ruler pencils squares codetable'.split(),
 'a1': 'strip pencil eraser pencils'.split(),
 'a2': 'letters strips pencil stopwatch tape gluestick'.split(),
 'a3': 'strip scissors tape gluestick pencils pencil'.split(),
 'p1': 'paper ruler pencil pencils codecards'.split(),
 'ch1': 'paper pencil pencils ruler'.split()},
'sci.life-chemistry.enzymes.L5': {
 'e1': 'apple brinjal steelplate steelbowls lemonhalf steelglasses flask spoon knife slips pencil phone'.split(),
 'a1': 'paper spoon steelplate katori clock'.split(),
 'a2': 'washpowder cheese breadpk milkpk tenderiser paper pencil'.split(),
 'a3': 'paper pencil batter curd bread pickle'.split(),
 'p1': 'steelglasses milkjug curd spoon cloth plate dabba slips pencil'.split(),
 'ch1': 'apple salt tamarind mango tablet katori cling bowl_water slips pencil'.split()},
'sci.motion.newtons-laws.L5': {
 'e1': 'balloons string straw papertape peg tissue coins ruler tapemeasure'.split(),
 'e2': 'toycars clayball rbands papertape ruler'.split(),
 'a1': 'paper pencil book cup'.split(),
 'a2': 'tub tray paddle spoon cloth'.split(),
 'a3': 'paper pencil calc'.split(),
 'a4': 'marbles tray book'.split(),
 'p1': 'notebook pencil'.split(),
 'ch1': 'balloons straw papertape string coins tapemeasure'.split()},
'sci.states.dissolving.L5': {
 'e1': 'sand salt tumblers coffeefilter funnel strainer darkplates spoon jug paper pencil'.split(),
 'e2': 'tumblers salt soil milkjug torch coffeefilter cloth spoon'.split(),
 'a1': 'tumblers jug chalk soda salt sugar teaspoon pencil'.split(),
 'a2': 'coffeefilter feltpens tumbler pencil'.split(),
 'p1': 'steelplate katori tumbler salt jug tablespoon ruler pencil papertape paper'.split(),
 'ch1': 'jug soil tumblers alum coffeefilter tissue cloth strainer cottonwool slips pencil'.split()},
'sci.states.liquids-up-close.L5': {
 'e1': 'dropper steelbowls jug oil dishliq spoon tray kitchenpaper pen'.split(),
 'e2': 'steelplate jug camphor toothpick dishliq kitchenpaper'.split(),
 'a1': 'steelbowl jug dishliq straw paper pencil ruler magnifier'.split(),
 'a2': 'honey steelbowl tray book teaspoon bowl_water stopwatch ruler pencil'.split(),
 'a3': 'dropper steelplate waxpaper plasticbag waxleaf paper dishliq toothpick pencil'.split(),
 'p1': 'jars jug dishliq sugar glyc straw plate stopwatch paper pencil'.split(),
 'ch1': 'cardboard plasticbag crayon candle flour dropper books ruler pencil'.split()},
'sci.the-very-small.light-as-particles.L5': {
 'e1': 'glow phone box stopwatch book paper pencil'.split(),
 'a1': 'coins paper pencil cloth'.split(),
 'a2': 'marbles ruler tapemeasure chalk papertape paper pencil'.split(),
 'a3': 'slips pencils crayon pencil'.split(),
 'p1': 'dice cubes paper pencil tray cloth calc'.split(),
 'ch1': 'glow phone torch foil cardboard tape stopwatch paper pencil'.split()},
'sci.weather.climate-change.L5': {
 'e1': 'ice steelbowls tray cottoncloths rbands spoon stopwatch thermo paper pencil'.split(),
 'e2': 'tubs steelglasses ice jug ruler pen tape stopwatch'.split(),
 'a1': 'paper pencil calc'.split(),
 'a2': 'ice steelplate stopwatch spoon'.split(),
 'a3': 'paper pencil'.split(),
 'p1': 'cottoncloth peg stopwatch thermo paper pencil'.split(),
 'ch1': 'ice steelbox coveredpot cottoncloth newspaper shawl socks sawdust rbands spoon'.split()},
}
# a few keys named in SLOTS that are aliases of a different drawing
ALIAS = {'tumblers': 'tumblers', 'steelbox': 'dabba', 'tablet': 'camphor', 'chalk': 'chalk'}
LABELS = {'tablet': 'Vitamin C tablet', 'steelbox': 'Steel box', 'steelbowl': 'Steel bowl', 'pencils': 'Coloured pencils', 'kitchenpaper': 'Kitchen paper', 'smallbox': 'Small box',
          'cloth': 'Cloth', 'plates': 'Small plates', 'tumblers': 'Clear tumblers', 'jug': 'Water', 'rice': 'Rice', 'cottonsheet': 'Cotton sheet', 'squares': 'Paper squares',
          'steelglasses': 'Steel tumblers', 'oldcloth': 'Old cloth', 'sheets': 'Paper sheets', 'tumbler3': 'Cold, room, warm', 'tumbler': 'Tumbler', 'bowlrice': 'Bowl of rice',
          'sugar': 'Sugar', 'soil': 'Soil', 'tissue': 'Tissue', 'mealplate': 'Plate of food', 'phone': 'Phone', 'rbands': 'Rubber bands', 'toycars': 'Toy cars'}
def item(key):
    k = {'steelbox': 'dabba', 'tablet': 'camphor'}.get(key, key)
    lab, fn = ITEMS[k]
    return LABELS.get(key, lab), fn

def layout(keys):
    n = len(keys)
    cols, rows = {1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (2, 2)}.get(n) or ((3, 2) if n <= 6 else (4, 2) if n <= 8 else (4, 3))
    cw, ch = 800 / cols, 600 / rows
    s = min(cw / 135, (ch - 55) / 130, 1.5)
    body = ''
    for i, key in enumerate(keys):
        r, c = divmod(i, cols)
        if r == rows - 1 and n % cols and rows > 1:  # centre a short last row
            c += (cols - n % cols) / 2
        cx, cy = cw * (c + .5), ch * (r + .5) - 14
        lab, fn = item(key)
        body += G(fn(), round(cx), round(cy), 0, round(s, 2))
        ly = round(cy + 62 * s + 22)
        if len(lab) * 11 > cw - 30:
            parts = lab.split(' ')
            m = max(1, len(parts) // 2)
            body += text(round(cx), ly - 10, ' '.join(parts[:m]), 's') + text(round(cx), ly + 14, ' '.join(parts[m:]), 's')
        else:
            body += text(round(cx), ly, lab, 's')
    return body

if __name__ == '__main__':
    dst = sys.argv[1]; os.makedirs(dst, exist_ok=True)
    for uid, slots in SLOTS.items():
        for sk, keys in slots.items():
            seen = []
            [seen.append(k) for k in keys if k not in seen]
            open(os.path.join(dst, f'{uid}__flow.{sk}.svg'), 'w').write(wrap(layout(seen)))
    print(len(os.listdir(dst)), 'svgs')
