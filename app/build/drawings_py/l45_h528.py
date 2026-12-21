"""Code-drawn diagrams for the States of matter L4 units (h528): python3 app/build/drawings_py/l45_h528.py <out dir>"""
import math, os, random, sys
INK = '#1f2440'
CSS = ('.o{stroke:#1f2440;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}.n{fill:none}'
       '.t{font:700 26px sans-serif;fill:#1f2440}.s{font:600 21px sans-serif;fill:#1f2440}.t,.s{paint-order:stroke;stroke:#fff6e0;stroke-width:6px;stroke-linejoin:round}')
BLUE, WATER, RED, WHITE = '#4a90d9', '#bfe3f5', '#e0503c', '#ffffff'
_c = [0]

def wrap(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600"><defs>'
            '<marker id="a" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#1f2440"/></marker><marker id="b" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6z" fill="#1f2440"/></marker>'
            f'</defs><style>{CSS}</style><rect width="800" height="600" fill="#fff6e0"/>{body}</svg>')
def el(cx, cy, rx, ry, f, rot=0): return f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {cx} {cy})"/>'
def circ(cx, cy, r, f='#fff', w=4): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="{f}" style="stroke-width:{w}"/>'
def dot(cx, cy, r, f=INK): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def ln(pts, w=4, col=None, dash=None):
    st = f'stroke-width:{w}' + (f';stroke:{col}' if col else '') + (f';stroke-dasharray:{dash}' if dash else '')
    return f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}" style="{st}"/>'
def poly(pts, f, w=4): return f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}" style="stroke-width:{w}"/>'
def rect(x, y, w, h, f, r=0, sw=4): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" style="stroke-width:{sw}"/>'
def text(x, y, s, c='t', anchor='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'
def arrow(x1, y1, x2, y2, w=4, col=None):
    st = f' style="stroke-width:{w}' + (f';stroke:{col}' if col else '') + '"'
    return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#a)"{st}/>'
def curve(d): return f'<path class="o n" d="{d}" marker-end="url(#a)"/>'
def table(y=430): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="#e2c493"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'
def zoom(cx, cy, r, inner, bg='#eaf6ff'):
    _c[0] += 1; i = f'z{_c[0]}'
    return (f'<clipPath id="{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}"/>'
            f'<g clip-path="url(#{i})">{inner}</g><circle class="o n" cx="{cx}" cy="{cy}" r="{r}" style="stroke-width:5"/>')
def glass(cx, y, w, h, lvl=.7, wf=WATER, inner='', taper=8):
    x0, x1 = cx - w / 2, cx + w / 2; ly = y + h * (1 - lvl); k = taper * (ly - y) / h
    water = (f'<polygon points="{x0 + k},{ly} {x1 - k},{ly} {x1 - taper},{y + h} {x0 + taper},{y + h}" fill="{wf}"/>' if lvl > 0 else '')
    return water + inner + f'<path class="o n" d="M{x0},{y} L{x0 + taper},{y + h} L{x1 - taper},{y + h} L{x1},{y}"/>'
def rnd(seed, x0, y0, x1, y1, n, mind=0):
    r = random.Random(seed); pts = []; tries = 0
    while len(pts) < n and tries < 4000:
        tries += 1; p = (r.uniform(x0, x1), r.uniform(y0, y1))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= mind ** 2 for q in pts): pts.append((round(p[0]), round(p[1])))
    return pts
def dots(seed, x0, y0, x1, y1, n, r=5, f='#fff', mind=14, w=2.5):
    return ''.join(circ(x, y, r, f, w) for x, y in rnd(seed, x0, y0, x1, y1, n, mind))
def grid(x0, y0, nx, ny, d, r, f, w=3, jit=0, seed=1):
    rr = random.Random(seed); b = ''
    for j in range(ny):
        for i in range(nx):
            b += circ(round(x0 + i * d + (rr.uniform(-jit, jit) if jit else 0)), round(y0 + j * d + (rr.uniform(-jit, jit) if jit else 0)), r, f, w)
    return b
def h2o(cx, cy, s=1, lab=False):
    b = ''
    for sg in (-1, 1): b += ln([(cx, cy), (cx + sg * 67 * s, cy + 52 * s)], 6)
    b += circ(cx, cy, 44 * s, RED)
    for sg in (-1, 1): b += circ(cx + sg * 67 * s, cy + 52 * s, 24 * s, '#fff')
    return b
def thermo(x, ytop, h, frac=.5, col='#e0503c', ticks=8):
    b = f'<rect class="o" x="{x - 11}" y="{ytop}" width="22" height="{h}" rx="11" fill="#fff"/>'
    lv = ytop + h * (1 - frac)
    b += f'<rect x="{x - 6}" y="{lv}" width="12" height="{ytop + h - lv}" fill="{col}"/>'
    b += circ(x, ytop + h + 16, 22, col)
    for i in range(ticks): b += f'<line x1="{x + 11}" y1="{ytop + 14 + i * (h - 24) / (ticks - 1)}" x2="{x + 22}" y2="{ytop + 14 + i * (h - 24) / (ticks - 1)}" stroke="{INK}" stroke-width="3"/>'
    return b
def flame(x, y, s=1):
    return (f'<path class="o" d="M{x},{y} C{x - 30 * s},{y - 30 * s} {x - 10 * s},{y - 55 * s} {x},{y - 80 * s} C{x + 10 * s},{y - 55 * s} {x + 30 * s},{y - 30 * s} {x},{y}Z" fill="#f28c28"/>'
            f'<path d="M{x},{y - 2} C{x - 12 * s},{y - 14 * s} {x - 4 * s},{y - 26 * s} {x},{y - 36 * s} C{x + 4 * s},{y - 26 * s} {x + 12 * s},{y - 14 * s} {x},{y - 2}Z" fill="#ffd84a"/>')
def ice(x, y, s=1):
    return poly([(x, y), (x + 60 * s, y - 6 * s), (x + 64 * s, y - 62 * s), (x + 4 * s, y - 58 * s)], '#d8f1fb') + ln([(x + 12 * s, y - 44 * s), (x + 28 * s, y - 50 * s)], 3, '#fff')
def sun(x, y, r=40):
    b = ''.join(f'<line class="o" x1="{x + (r + 8) * math.cos(a)}" y1="{y + (r + 8) * math.sin(a)}" x2="{x + (r + 28) * math.cos(a)}" y2="{y + (r + 28) * math.sin(a)}"/>' for a in [i * math.pi / 5 for i in range(10)])
    return b + circ(x, y, r, '#ffd84a')
def bottle(cx, y, w, h, f=WATER, lvl=.8):
    x0, x1 = cx - w / 2, cx + w / 2; nk = 28
    outline = f'M{cx - nk},{y} L{cx - nk},{y + 50} Q{x0},{y + 80} {x0},{y + 130} L{x0},{y + h - 14} Q{x0},{y + h} {x0 + 14},{y + h} L{x1 - 14},{y + h} Q{x1},{y + h} {x1},{y + h - 14} L{x1},{y + 130} Q{x1},{y + 80} {cx + nk},{y + 50} L{cx + nk},{y}'
    ly = y + h * (1 - lvl)
    _c[0] += 1; i = f'b{_c[0]}'
    return (f'<clipPath id="{i}"><path d="{outline}Z"/></clipPath><g clip-path="url(#{i})"><rect x="{x0}" y="{ly}" width="{w}" height="{y + h - ly}" fill="{f}"/></g>'
            f'<path class="o n" d="{outline}"/>')

out = {}
# ---------------- dissolving ----------------
def d_term0():
    b = table(430) + glass(500, 190, 200, 240, .75, '#d6ecf8')
    b += dots(3, 420, 260, 580, 410, 26, 5, '#fff', 20)
    b += poly([(150, 430), (200, 350), (250, 430)], '#fff') + dots(5, 175, 395, 225, 425, 5, 4, '#f4f4f4', 12, 2)
    b += arrow(255, 340, 395, 250, 5) + text(215, 330, 'solute', 't') + text(500, 500, 'salt water', 't')
    return b
out['sci.states.dissolving.L4__term.0'] = d_term0()
def d_term1():
    b = table(450) + glass(220, 220, 200, 230, .75, '#bfe3f5') + glass(520, 220, 200, 230, .75, '#f6d65a')
    b += arrow(220, 170, 220, 280) + arrow(520, 170, 520, 280) + text(220, 150, 'solvent', 't') + text(520, 150, 'solvent', 't')
    b += text(220, 510, 'water', 't') + text(520, 510, 'oil', 't')
    b += ln([(660, 440), (700, 390)], 6) + el(715, 380, 26, 15, '#d9a21b', -35) + f'<path d="M700,372 Q715,360 732,372 Q716,384 700,372Z" fill="#f0b400"/>'
    b += text(715, 560, 'turmeric', 's')
    return b
out['sci.states.dissolving.L4__term.1'] = d_term1()
def d_term2():
    b = table(450)
    b += glass(210, 150, 220, 300, .75, '#d6ecf8') + dots(7, 120, 230, 300, 440, 40, 5, '#fff', 18)
    b += glass(590, 150, 220, 300, .75, '#e6f4fb') + dots(9, 500, 230, 680, 440, 8, 5, '#fff', 30)
    b += text(210, 500, 'more salt', 't') + text(210, 540, 'higher concentration', 's')
    b += text(590, 500, 'less salt', 't') + text(590, 540, 'lower concentration', 's')
    return b
out['sci.states.dissolving.L4__term.2'] = d_term2()
def d_term3():
    b = table(470)
    _c[0] += 1
    b += glass(330, 120, 230, 350, .8, '#fbe4ec')
    b += '<polygon points="228,300 432,300 421,470 239,470" fill="#f4a6c0"/><polygon points="239,400 421,400 421,470 239,470" fill="#e6648f"/>'
    b += glass(330, 120, 230, 350, 0)
    b += '<path class="o n" d="M260,230 Q300,280 340,240 Q380,200 400,290" style="stroke:#e6648f;stroke-width:6"/>'
    b += ln([(520, 110), (440, 170)], 7) + el(432, 178, 38, 20, '#fff', 35) + el(432, 178, 30, 14, '#b02a5c', 35)
    b += circ(398, 214, 7, '#b02a5c', 2) + circ(386, 240, 6, '#b02a5c', 2)
    b += text(330, 530, 'dilute', 't') + text(620, 300, 'paler at the top', 's') + arrow(560, 285, 440, 240, 3)
    return b
out['sci.states.dissolving.L4__term.3'] = d_term3()
def d_term5():
    b = table(450); mud = '#c9a273'
    for i, cx in enumerate((150, 400, 650)):
        if i == 0: inner = dots(11, cx - 80, 200, cx + 80, 430, 36, 5, '#8a5a2b', 20)
        elif i == 1: inner = dots(12, cx - 80, 200, cx + 80, 430, 20, 5, '#8a5a2b', 20) + dots(13, cx - 80, 330, cx + 80, 430, 22, 5, '#8a5a2b', 16)
        else: inner = dots(14, cx - 76, 405, cx + 76, 435, 14, 5, '#8a5a2b', 11)
        b += glass(cx, 160, 170, 290, .8, '#e9d8bd' if i < 2 else '#d6ecf8', inner)
    b += arrow(245, 300, 305, 300) + arrow(495, 300, 555, 300)
    b += text(150, 500, 'spread out', 's') + text(400, 500, 'settling', 's') + text(650, 500, 'clear on top', 's') + text(400, 560, 'suspension', 't')
    return b
out['sci.states.dissolving.L4__term.5'] = d_term5()
def d_term6():
    b = table(450) + glass(500, 160, 240, 290, .85, '#fffdf5')
    b += rect(70, 250, 110, 56, '#6a7b8c', 10) + rect(176, 240, 34, 76, '#f28c28', 6)
    b += '<polygon points="214,262 380,300 380,300 214,296" fill="#fff3a8" opacity=".85"/>'
    b += '<line x1="378" y1="298" x2="610" y2="298" stroke="#ffe36a" stroke-width="16" stroke-linecap="round" opacity=".85"/><line x1="378" y1="298" x2="610" y2="298" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    b += glass(500, 160, 240, 290, 0) + text(500, 500, 'colloid', 't') + text(125, 340, 'torch', 's')
    b += text(500, 135, 'a beam shows inside milk', 's')
    return b
out['sci.states.dissolving.L4__term.6'] = d_term6()
def d_term7():
    inner = ''.join(circ(x, y, 7, '#7ab6ea', 2) for x, y in rnd(21, 120, 150, 400, 420, 45, 21))
    inner += ''.join(circ(x, y, 21, '#f6d65a', 3) for x, y in rnd(22, 150, 170, 380, 400, 9, 62))
    b = zoom(250, 290, 190, inner, '#cfe6f7') + glass(640, 250, 110, 150, .8, '#fffdf5')
    b += arrow(450, 300, 560, 330, 4) + text(250, 520, 'emulsion', 't') + text(250, 90, 'yellow fat drops among water', 's') + text(640, 450, 'milk', 's')
    return b
out['sci.states.dissolving.L4__term.7'] = d_term7()
def d_term8():
    b = h2o(400, 230, 2.2) + text(400, 100, 'water molecule', 't')
    b += text(400, 480, 'one oxygen (red), two hydrogens (white)', 's')
    return b
out['sci.states.dissolving.L4__term.8'] = d_term8()
def d_term9():
    b = bottle(190, 120, 190, 400, '#d6ecf8', .85)
    b += dots(31, 120, 290, 260, 500, 18, 5, '#7c8a99', 26) + f'<rect class="o" x="162" y="96" width="56" height="26" rx="6" fill="#e0503c"/>'
    inner = ''.join(h2o(x, y, .5) for x, y in ((520, 190), (660, 200), (560, 300), (690, 330), (520, 420), (640, 440)))
    inner += ''.join(circ(x, y, 9, '#7c8a99', 2) for x, y in ((600, 240), (560, 380), (700, 260), (600, 330), (640, 400)))
    b += ln([(190, 220), (330, 250)], 3, None, '8 6') + zoom(560, 310, 190, inner, '#e6f4fb')
    b += text(560, 540, 'dissolved gas (grey dots)', 's') + text(190, 570, 'no bubbles', 's')
    return b
out['sci.states.dissolving.L4__term.9'] = d_term9()
def d_term10():
    b = bottle(330, 90, 300, 440, '#e6f4fb', 0) + '<rect class="o" x="298" y="66" width="64" height="26" rx="6" fill="#e0503c"/>'
    for ang in (0, 45, 135, 180, 225, 315):
        a = math.radians(ang); b += arrow(330 + 20 * math.cos(a), 330 + 20 * math.sin(a), 330 + 125 * math.cos(a), 330 + 150 * math.sin(a), 5, '#e0503c')
    b += arrow(330, 300, 330, 112, 5, '#e0503c') + arrow(330, 360, 330, 515, 5, '#e0503c')
    b += arrow(610, 330, 535, 330, 5, BLUE) + text(670, 300, 'outside air', 's') + text(670, 336, 'pushes less', 's') + text(130, 330, 'inside push', 's')
    b += text(130, 366, 'on every wall', 's') + text(400, 580, 'pressure', 't')
    return b
out['sci.states.dissolving.L4__term.10'] = d_term10()
def d_term12():
    b = thermo(150, 90, 330, .55) + text(150, 70, '0', 't') + '<line x1="120" y1="200" x2="182" y2="200" class="o"/>'
    b += table(520) + ice(220, 520) + text(260, 570, 'fresh water freezes at 0', 's')
    b += thermo(520, 90, 330, .5) + '<line x1="490" y1="225" x2="552" y2="225" class="o"/>'
    b += text(520, 70, 'about -2', 't') + glass(660, 380, 150, 140, .7, '#a9d3ea') + text(620, 570, 'sea water: a little colder', 's')
    return b
out['sci.states.dissolving.L4__term.12'] = d_term12()
# ---------------- evaporation and condensation ----------------
EV = 'sci.states.evaporation-and-condensation.L4__'
def wavy(x, y, n=2, col=BLUE):
    d = f'M{x},{y}'
    for i in range(n): d += ' q 14,-22 0,-44 q -14,-22 0,-44'
    return f'<path class="o n" d="{d}" marker-end="url(#b)" style="stroke:{col};stroke-width:3.5"/>'
def plate(cx, y, rx=300):
    return (f'<ellipse class="o" cx="{cx}" cy="{y + 22}" rx="{rx}" ry="64" fill="#8d97a3"/><ellipse class="o" cx="{cx}" cy="{y}" rx="{rx}" ry="64" fill="#cfd6dd"/>')
def e0():
    b = plate(400, 440) + el(300, 440, 110, 26, '#8fc6ea') + el(560, 445, 52, 13, '#e3eef5')
    b += f'<ellipse cx="560" cy="445" rx="52" ry="13" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>'
    for x in (240, 300, 360): b += wavy(x, 410, 2)
    b += wavy(560, 420, 1, '#8fa3b3') + text(300, 560, 'wet streak', 's') + text(560, 560, 'older, smaller', 's') + text(400, 70, 'evaporation', 't')
    return b
out[EV + 'term.0'] = e0()
def e1():
    b = rect(200, 270, 400, 210, '#fdf0d0', 10) + f'<path d="M202,420 H598 V470 Q598,478 590,478 H210 Q202,478 202,470Z" fill="#e8b84a"/>'
    b += rect(200, 270, 400, 210, 'none', 10) + poly([(180, 270), (620, 270), (590, 238), (210, 238)], '#aab4be') + rect(380, 208, 40, 30, '#6a7b8c', 6)
    for x in (260, 330, 400, 470, 540): b += f'<path class="o" d="M{x},276 q-9,22 0,28 q9,-6 0,-28z" fill="#8fc6ea" style="stroke-width:3"/>'
    for x in (270, 400, 530): b += wavy(x, 410, 1)
    b += text(400, 530, 'dal', 's') + text(400, 580, 'condensation', 't') + text(630, 350, 'drops form', 's', 'start') + text(630, 380, 'on the cool lid', 's', 'start')
    return b
out[EV + 'term.1'] = e1()
def e3():
    b = plate(400, 470, 330)
    for cx, n in ((230, 4), (570, 1)):
        b += f'<path class="o" d="M{cx - 55},458 Q{cx},360 {cx + 55},458Z" fill="#8fc6ea"/>'
        for i in range(n): b += wavy(cx - 45 + i * 30 if n > 1 else cx, 360, 2 if n > 1 else 1)
    b += text(230, 130, 'warm: fast', 't') + text(570, 130, 'cool: slow', 't') + sun(110, 230, 26)
    return b
out[EV + 'term.3'] = e3()
def e4(full=False):
    lvl = 1 if full else .7; y, h = 120, 380
    top = y + h * (1 - lvl)
    b = ''
    if not full: b += f'<rect x="270" y="{top}" width="160" height="{y + h - top}" fill="#e6f4fb"/>'
    b += dots(41 + full, 276, top + 14, 424, y + h - 10, 52 if full else 36, 6, '#5aa0e0', 22, 2.5) + glass(350, y, 170, h, 0)
    if full:
        for dx in (-70, -20, 35, 75): b += f'<ellipse cx="{350 + dx}" cy="{y - 8}" rx="34" ry="14" fill="#fff" opacity=".8"/>'
        b += f'<line x1="250" y1="{y}" x2="470" y2="{y}" stroke="{INK}" stroke-width="3"/>' + text(560, y + 8, '100', 't') + text(560, 300, 'saturated air', 't') + text(560, 340, 'holds no more vapour', 's')
    else:
        b += f'<line x1="250" y1="{top}" x2="470" y2="{top}" stroke="{INK}" stroke-width="3"/>' + text(530, top + 8, '70', 't')
        b += f'<line x1="260" y1="{y}" x2="450" y2="{y}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' + text(530, y + 8, '100: most it can hold', 's', 'start')
        b += text(640, 400, '70 per cent', 't') + text(640, 436, 'humidity', 't')
    return b
out[EV + 'term.4'] = e4()
out[EV + 'term.5'] = e4(True)
def e6():
    b = thermo(110, 100, 340, .5) + f'<line x1="80" y1="276" x2="142" y2="276" class="o"/>' + text(110, 80, '24', 't') + table(500)
    # cold glass with drops
    b += glass(400, 280, 150, 220, .7, '#bfe3f5')
    for x, y in ((345, 340), (360, 400), (350, 450), (452, 360), (440, 430), (455, 470), (380, 360)): b += f'<path class="o" d="M{x},{y} q-6,12 0,16 q6,-4 0,-16z" fill="#fff" style="stroke-width:2.5"/>'
    b += glass(650, 280, 150, 220, .7, '#f6d98a') + text(400, 550, '20: mist', 't') + text(650, 550, '28: dry', 't') + text(400, 240, 'cold glass', 's') + text(650, 240, 'warm glass', 's')
    return b
out[EV + 'term.6'] = e6()
def pan(cx, y, bub=True):
    b = poly([(cx - 90, y), (cx + 90, y), (cx + 76, y + 80), (cx - 76, y + 80)], '#9aa6b2') + f'<polygon points="{cx - 84},{y + 20} {cx + 84},{y + 20} {cx + 76},{y + 80} {cx - 76},{y + 80}" fill="#9fd1f0"/>' + ln([(cx - 90, y + 8), (cx - 160, y + 8)], 9)
    return b + poly([(cx - 90, y), (cx + 90, y), (cx + 76, y + 80), (cx - 76, y + 80)], 'none')
def e7():
    b = '<polygon points="0,600 0,330 220,300 440,420 800,300 800,600" fill="#7fc15a" class="o"/>'
    b = '<rect x="0" y="470" width="800" height="130" fill="#6db4e0"/>' + '<polygon points="430,470 560,250 760,470" fill="#7fc15a" class="o"/>' + '<rect x="0" y="470" width="430" height="130" fill="#6db4e0"/><line class="o" x1="0" y1="470" x2="430" y2="470"/>'
    b += rect(60, 460, 280, 20, '#e2c493', 4)
    b += pan(210, 380) + thermo(260, 250, 150, .85, ticks=5) + text(260, 232, '100', 't') + text(200, 560, 'sea level', 't')
    for x in (180, 210, 235): b += circ(x, 405, 8, '#fff', 2.5)
    b += pan(600, 190) + thermo(650, 80, 130, .78, ticks=5) + text(650, 62, '92', 't') + text(600, 530, 'Ooty', 't') + text(520, 140, 'thin air up high', 's')
    for x in (570, 610, 640): b += circ(x, 215, 8, '#fff', 2.5)
    return b
out[EV + 'term.7'] = e7()
def e9():
    b = rect(180, 520, 340, 40, '#6a7b8c', 8) + pan(330, 380) + flame(330, 520, 1.0)
    b += thermo(620, 160, 300, .75, ticks=8) + text(620, 140, '100', 't')
    for x in (280, 330, 380): b += circ(x, 405, 9, '#fff', 2.5)
    for x in (270, 330, 390): b += wavy(x, 360, 1, '#8fa3b3')
    b += text(350, 592, 'heat goes in, temperature stays', 's')
    return b
out[EV + 'term.9'] = e9()
def e12():
    b = table(430) + el(400, 440, 190, 32, '#fff') + el(400, 428, 190, 28, '#fdfaf0')
    b += el(330, 410, 50, 22, '#f0f0f0') + el(330, 400, 50, 20, '#fff') + el(500, 415, 26, 11, '#fbfbfb')
    b += f'<ellipse cx="500" cy="415" rx="26" ry="11" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 5"/>'
    for x in (300, 330, 360): b += wavy(x, 372, 2, '#8fa3b3')
    b += text(330, 520, 'camphor today', 's') + text(500, 520, 'smaller later', 's') + text(400, 580, 'sublimation: solid to gas, no puddle', 's') + text(400, 70, 'sublimation', 't')
    return b
out[EV + 'term.12'] = e12()
def cloud(x, y, w=1):
    return f'<g transform="translate({x} {y}) scale({w})"><path class="o" d="M-80,0 Q-100,-36 -55,-40 Q-45,-80 0,-70 Q40,-90 62,-50 Q105,-50 95,0Z" fill="#fff"/></g>'
def e15():
    b = '<rect width="800" height="600" fill="#bfe3f5"/>' + '<rect y="440" width="800" height="160" fill="#7fc15a"/><line class="o" x1="0" y1="440" x2="800" y2="440"/>'
    for x, w in ((110, 1.0), (300, 1.3), (500, 1.0), (680, .9)): b += cloud(x, 250, w)
    b += f'<line x1="0" y1="252" x2="800" y2="252" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' + text(400, 310, 'cloud base', 't')
    b += ln([(640, 450), (650, 380), (635, 330)], 9, '#7a5a3a').join(f'<path class="o" d="M638,330 Q{638 + dx},{300 + dy} {638 + dx * 2},{320 + dy * 2}" style="stroke:#3f8f3a;stroke-width:8" fill="none"/>' for dx, dy in ((-40, -8), (-30, 20), (40, -8), (30, 20), (0, -30)))
    return b
out[EV + 'term.15'] = e15()
# ---------------- shared pieces ----------------
def football(cx, cy, r, seed=5, n=14, arrows=True):
    b = circ(cx, cy, r, '#f4f1e6', 6) + circ(cx, cy, r - 12, '#fff', 2)
    b += poly([(cx - r * .18, cy - r * .55), (cx + r * .18, cy - r * .55), (cx + r * .3, cy - r * .3), (cx, cy - r * .12), (cx - r * .3, cy - r * .3)], '#cfd6dd', 3)
    b += ''.join(f'<line x1="{cx + r * math.cos(a) * .6}" y1="{cy + r * math.sin(a) * .6}" x2="{cx + r * math.cos(a) * .9}" y2="{cy + r * math.sin(a) * .9}" stroke="{INK}" stroke-width="3"/>' for a in (math.pi * .1, math.pi * .85, math.pi * 1.3, math.pi * 1.7))
    pts = [p for p in rnd(seed, cx - r * .5, cy - r * .5, cx + r * .5, cy + r * .5, n * 2, 30) if (p[0] - cx) ** 2 + (p[1] - cy) ** 2 < (r * .5) ** 2][:n]
    for x, y in pts:
        d = math.hypot(x - cx, y - cy) or 1; ux, uy = (x - cx) / d, (y - cy) / d
        if arrows: b += arrow(x + ux * 8, y + uy * 8, cx + ux * (r - 16), cy + uy * (r - 16), 3, '#e0503c')
        b += circ(x, y, 8, '#7ab6ea', 2.5)
    return b
def tube_thermo(x, ytop, h, frac, scale, lab_side=1):
    return thermo(x, ytop, h, frac, ticks=scale)
def spoon(x, y, ang=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})"><path class="o" d="M-190,-8 L-30,-12 L-30,12 L-190,8Z" fill="#b9c2cc"/>'
            f'<ellipse class="o" cx="30" cy="0" rx="62" ry="38" fill="#cdd4db"/><ellipse cx="30" cy="0" rx="42" ry="24" fill="#aeb8c2" stroke="{INK}" stroke-width="3"/></g>')
def atom(cx, cy, r=100, ne=3, gap=None, s=1):
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>'
    for i in range(ne + (1 if gap is not None else 0)):
        a = i * 2 * math.pi / (ne + (1 if gap is not None else 0)) - math.pi / 2
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        if gap is not None and i == gap: b += f'<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 4"/>'
        else: b += circ(round(x), round(y), 12, '#3c7be0') + text(round(x), round(y) + 7, '-', 's')
    return b + circ(cx, cy, 24 * s, '#e0503c') + text(cx, cy + 9, '+', 't')
EX = 'sci.states.expanding-when-hot.L4__'
def rail(x, y, w, f='#6b7886'):
    b = ''.join(rect(x + 20 + i * 50, y + 14, 22, 30, '#8a5a2b', 3, 3) for i in range(int((w - 40) / 50) + 1))
    return b + rect(x, y, w, 16, f, 4)
def x0():
    b = text(400, 60, 'cold', 't') + rail(110, 100, 480) + arrow(110, 170, 590, 170, 4)
    b += text(400, 330, 'hot', 't') + sun(700, 340, 30) + rail(110, 370, 480) + rect(590, 370, 28, 16, '#c0504a', 4) + arrow(110, 440, 618, 440, 4)
    b += f'<line x1="590" y1="150" x2="590" y2="520" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>' + text(604, 500, 'extra length', 's', 'start')
    return b
out[EX + 'term.0'] = x0()
def x1():
    b = '<rect width="800" height="600" fill="#1d2a52"/>'
    for x, y in rnd(3, 20, 20, 780, 280, 22, 40): b += dot(x, y, 3, '#fff6e0')
    b += circ(680, 110, 46, '#fff6c0') + circ(704, 98, 40, '#1d2a52', 0).replace('class="o"', '')
    b += rect(0, 470, 800, 130, '#2a3a5c', 0, 3)
    b += f'<g>{rail(40, 400, 300, "#8e9aa8")}{rail(440, 400, 340, "#8e9aa8")}</g>'
    b += arrow(340, 372, 440, 372, 4, '#fff6e0').replace('class="o"', 'class="o" stroke="#fff6e0"')
    b += text(390, 340, 'gap opens', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2a52"') + text(400, 560, 'contract in the cold night', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2a52"')
    return b
out[EX + 'term.1'] = x1()
def x2(lab):
    b = thermo(250, 120, 340, .25) + thermo(500, 120, 340, .8) + flame(500, 590, 1.0) + arrow(280, 300, 470, 300, 5)
    b += text(250, 590, 'before', 's') + text(500, 100, 'after', 's').replace('y="100"', 'y="95"')
    return b + text(400, 40, lab, 't')
out[EX + 'term.2'] = x2('thermal expansion')
out[EX + 'term.20'] = x2('thermometer').replace('>before<', '>cool<').replace('>after<', '>warm<')
def x3():
    b = table(480) + thermo(400, 120, 330, .5) + '<ellipse class="o" cx="150" cy="500" rx="110" ry="30" fill="#a9d3ea"/>'
    b += ''.join(ice(x, y, .7) for x, y in ((100, 480), (150, 470), (190, 482))) + '<ellipse class="o" cx="650" cy="500" rx="110" ry="30" fill="#f6b08a"/>'
    b += ''.join(wavy(x, 460, 1, '#e0503c') for x in (610, 650, 690)) + arrow(260, 470, 370, 400, 4) + arrow(540, 470, 430, 400, 4)
    b += text(150, 570, 'cold', 't') + text(650, 570, 'warm', 't') + text(400, 70, 'temperature', 't')
    return b
out[EX + 'term.3'] = x3()
def x4():
    b = thermo(400, 90, 400, .3, ticks=10) + text(400, 70, 'degrees Celsius', 't')
    b += text(340, 125, '100', 't', 'end') + text(340, 391, '25', 't', 'end') + text(340, 484, '0', 't', 'end')
    b += pan(640, 100).replace('class="o"', 'class="o"').join(wavy(x, 85, 1, '#8fa3b3') for x in (610, 650)) 
    b += ice(120, 495, 1.1) + text(120, 540, 'ice', 's') + text(640, 240, 'boiling', 's')
    b += poly([(580, 290), (640, 240), (700, 290)], '#e0503c').replace('fill="#e0503c"', 'fill="none"') if False else ''
    b += poly([(110, 280), (170, 240), (230, 280), (230, 340), (110, 340)], '#f6d98a') + rect(160, 290, 24, 50, '#8a5a2b', 3) + text(170, 375, 'room', 's')
    return b
out[EX + 'term.4'] = x4()
def x7():
    inner = grid(210, 195, 5, 5, 38, 14, '#8fa3b3', 3)
    return table(500) + spoon(330, 450, -3, 1.5) + zoom(230, 190, 140, grid(130, 100, 6, 6, 40, 15, '#6b7886', 3), '#eef2f5') + ln([(190, 328), (170, 440)], 3, None, '7 6') + text(600, 180, 'particles in rows', 't') + text(400, 570, 'steel spoon', 's')
out[EX + 'term.7'] = x7()
def x8():
    b = text(400, 60, 'cool', 't') + text(400, 330, 'hot', 't')
    for j, (y, a) in enumerate(((160, 14), (440, 38))):
        for i in range(7):
            x = 100 + i * 100; b += circ(x, y, 22, '#7ab6ea') + f'<line class="o" x1="{x}" y1="{y + 50}" x2="{x - a}" y2="{y + 50}" marker-end="url(#b)" style="stroke-width:3"/><line class="o" x1="{x}" y1="{y + 50}" x2="{x + a}" y2="{y + 50}" marker-end="url(#b)" style="stroke-width:3"/>'
    b += text(400, 560, 'hotter: bigger to-and-fro', 's')
    return b
out[EX + 'term.8'] = x8()
def x14():
    b = rect(60, 300, 300, 24, '#8e9aa8', 0) + rect(60, 324, 300, 24, '#d9843b', 0) + text(210, 260, 'cool', 't') + text(210, 400, 'straight', 's')
    b += '<path class="o" d="M450,420 Q620,360 740,200 L760,222 Q640,390 460,448Z" fill="#d9843b"/><path class="o" d="M450,420 Q620,360 740,200 L722,184 Q604,340 440,396Z" fill="#8e9aa8"/>' + flame(500, 560, 1.1) + text(640, 120, 'hot', 't') + text(600, 590, 'copper grows more: outer side', 's') + text(380, 318, 'steel', 's', 'start') + text(380, 346, 'copper', 's', 'start')
    return b
out[EX + 'term.14'] = x14()
def x23():
    b = thermo(400, 80, 420, .04, col='#4a90d9', ticks=8) + text(400, 575, '-273', 't') + '<line x1="360" y1="472" x2="440" y2="472" class="o"/>'
    b += arrow(250, 440, 355, 472, 4) + text(250, 420, 'absolute zero', 't', 'end') + text(250, 455, 'the coldest possible', 's', 'end')
    b += f'<g stroke="{INK}" stroke-width="5" stroke-linecap="round" transform="translate(620 440)">'.join(f'<line x1="0" y1="0" x2="{50 * math.cos(a)}" y2="{50 * math.sin(a)}"/>' for a in [i * math.pi / 3 for i in range(6)]) + '</g>'
    return b
out[EX + 'term.23'] = x23()
def x24():
    b = thermo(240, 100, 340, .45, ticks=8) + thermo(560, 100, 340, .45, ticks=8) + text(240, 80, '27', 't') + text(560, 80, '300', 't')
    b += arrow(300, 280, 500, 280, 5) + text(400, 250, 'add 273', 's') + text(240, 530, 'Celsius', 't') + text(560, 530, 'kelvin', 't')
    return b
out[EX + 'term.24'] = x24()
def x26():
    b = f'<path class="o" d="M120,330 Q80,420 120,470 Q170,510 220,470 Q260,420 220,330 Q170,230 120,330Z" fill="#8fc6ea" transform="translate(0 -30)"/>'
    b += ln([(230, 300), (330, 260)], 3, None, '7 6') + zoom(560, 290, 190, h2o(560, 260, 1.7), '#e6f4fb') + text(560, 540, 'water molecule', 't') + text(160, 520, 'a drop', 's')
    return b
out[EX + 'term.26'] = x26()
def x37():
    b = poly([(400, 400), (340, 480), (460, 480)], '#8a5a2b') + '<polygon points="90,400 700,300 700,330 90,430" class="o" fill="#c9a273" transform="rotate(8 400 365)" style="display:none"/>'
    b = poly([(400, 380), (340, 470), (460, 470)], '#8a5a2b') + f'<g transform="rotate(-12 400 365)">{rect(250, 350, 130, 28, "#c9a273", 4)}{rect(380, 350, 360, 28, "#c9a273", 4)}</g>'
    b += arrow(300, 140, 300, 250, 6, '#e0503c') + text(300, 110, 'small push', 's') + text(620, 110, 'big swing', 's') + arrow(620, 250, 620, 160, 6, '#3c7be0')
    b += text(400, 540, 'lever', 't') + text(400, 500, 'pivot', 's') + el(400, 365, 12, 12, INK)
    return b
out[EX + 'term.37'] = x37()
def x38():
    b = '<path class="o n" d="M150,430 V230 Q150,120 250,120 Q350,120 350,230 V430" style="stroke-width:56;stroke:#1f2440"/><path class="o n" d="M150,430 V230 Q150,120 250,120 Q350,120 350,230 V430" style="stroke-width:44;stroke:#e0503c"/>'
    b += rect(122, 420, 56, 56, '#cfd6dd', 3) + rect(322, 420, 56, 56, '#cfd6dd', 3)
    b += rect(430, 432, 120, 22, '#5a6572', 8) + ln([(445, 410), (475, 430)], 3, None) 
    b += ''.join(f'<path class="o n" d="M{x},{y} q15,-14 30,0" style="stroke-width:3"/>' for x, y in ((385, 436), (385, 452), (385, 468)))
    b = b.replace(ln([(445, 410), (475, 430)], 3, None), '')
    b += text(250, 540, 'magnet', 's') + text(490, 500, 'steel pin', 's') + text(400, 70, 'magnetism', 't')
    return b
out[EX + 'term.38'] = x38()
def x39():
    b = table(520) + f'<path d="M120,500 Q300,100 480,300 T700,500" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>'
    b = table(520) + f'<path d="M110,500 Q260,90 420,220 Q560,320 640,500" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>'
    b += circ(640, 486, 22, '#c0302a') + arrow(560, 150, 560, 260, 6, '#e0503c') + text(560, 125, 'gravity', 't') + text(300, 580, 'thrown up, pulled back down', 's')
    return b
out[EX + 'term.39'] = x39()
def x19():
    b = rect(250, 80, 300, 440, '#b9b9b9', 6, 5)
    for x in (300, 360, 440, 500): b += f'<line class="o" x1="{x}" y1="80" x2="{x}" y2="520" style="stroke:#3a3f4a;stroke-width:9"/>'
    b += rect(250, 80, 300, 440, 'none', 6, 5) + text(400, 570, 'reinforced concrete', 't') + text(660, 300, 'steel rods', 's') + arrow(620, 310, 505, 340, 3) + text(130, 300, 'concrete', 's')
    return b
out[EX + 'term.19'] = x19()
def x16():
    b = table(500) + f'<path class="o" d="M250,150 L250,470 Q250,490 270,490 L530,490 Q550,490 550,470 L550,150" fill="#e6f4fb"/>'
    b += f'<polygon points="262,300 538,300 538,470 530,478 270,478 262,470" fill="#cfe6f4"/>' + f'<path class="o n" d="M250,150 L250,470 Q250,490 270,490 L530,490 Q550,490 550,470 L550,150 M250,150 L225,135"/>'
    b += ''.join(f'<line x1="250" y1="{y}" x2="285" y2="{y}" stroke="{INK}" stroke-width="3"/>' for y in (330, 380, 430)).join(wavy(x, 260, 1, '#8fa3b3') for x in (350, 400, 450))
    b += ln([(500, 120), (450, 400)], 10, '#fff') + circ(446, 410, 12, '#e0503c')
    b += text(400, 570, 'borosilicate glass', 't') + text(650, 200, 'lab beaker', 's')
    return b
out[EX + 'term.16'] = x16()
# ---------------- floating and sinking ----------------
FL = 'sci.states.floating-and-sinking.L4__'
def potato(cx, cy): return el(cx, cy, 34, 22, '#c9a15a', -15) + dot(cx - 8, cy - 4, 2.5) + dot(cx + 10, cy + 5, 2.5)
def f_roots():
    b = table(470) + glass(190, 190, 220, 280, .8, '#bfe3f5') + potato(190, 450)
    b += glass(610, 190, 220, 280, .8, '#d6ecf8') + potato(610, 270) + dots(51, 520, 440, 700, 462, 14, 4, '#fff', 12, 2)
    b += curve('M300,170 Q400,90 500,170') + text(190, 530, 'plain water: sinks', 's') + text(610, 530, 'salty water: floats', 's') + text(400, 70, 'same potato', 's')
    return b
out[FL + 'roots.0'] = f_roots()
def f3():
    b = table(500) + '<path class="o" d="M250,150 L250,480 Q250,500 270,500 L470,500 Q490,500 490,480 L490,150 L250,150" fill="#fff" fill-opacity=".6"/>'
    b += f'<polygon points="252,255 488,255 488,480 482,494 258,494 252,480" fill="#8fc6ea"/>' + '<path class="o n" d="M490,190 Q570,190 570,280 Q570,370 490,370"/><path class="o n" d="M250,150 L250,480 Q250,500 270,500 L470,500 Q490,500 490,480 L490,150"/>'
    for y, l in ((205, '300'), (255, '250'), (305, '200'), (355, '150'), (405, '100'), (455, '50')):
        b += f'<line x1="250" y1="{y}" x2="{285 if l != "250" else 310}" y2="{y}" stroke="{INK}" stroke-width="3"/>' + text(325 if l != '250' else 350, y + 7, l, 's', 'start')
    b += text(640, 255, 'volume', 't') + arrow(630, 265, 500, 258, 4) + text(400, 570, 'water up to 250 mL', 's')
    return b
out[FL + 'term.3'] = f3()
def f7():
    b = '<polygon points="100,330 700,330 630,430 170,430" class="o" fill="#2f5d8c"/><polygon points="130,340 670,340 612,418 188,418" fill="#e6f4fb" stroke="#1f2440" stroke-width="3"/>'
    cols = ['#e0503c', '#f6b73c', '#3c9be0', '#5fae4a']
    for r in range(2):
        for c in range(5): b += rect(190 + c * 86, 270 - r * 56, 80, 54, cols[(r + c) % 4], 3)
    b += f'<polygon points="0,380 800,380 800,600 0,600" fill="#4a90d9" opacity=".7"/><line x1="0" y1="380" x2="800" y2="380" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>'
    b += text(400, 400, 'air', 't').replace('y="400"', 'y="372"') + text(400, 500, 'waterline', 's') + text(400, 560, 'hollow hull: full of air', 't') + text(110, 150, 'containers', 's', 'start') + arrow(170, 165, 230, 235, 3)
    return b
out[FL + 'term.7'] = f7()
def f10():
    b = '<rect width="800" height="600" fill="#6db4e0"/>'
    b += '<rect x="360" y="140" width="80" height="80" rx="14" class="o" fill="#7b8794"/><rect x="396" y="100" width="8" height="45" fill="#1f2440"/>'
    b += '<ellipse class="o" cx="400" cy="330" rx="300" ry="100" fill="#8793a0"/><ellipse cx="400" cy="330" rx="262" ry="72" fill="#fff6e0" stroke="#1f2440" stroke-width="3"/>'
    b += '<path d="M138,330 Q140,280 200,270 L250,270 L250,390 L200,390 Q140,380 138,330Z" fill="#4a90d9" stroke="#1f2440" stroke-width="3"/><path d="M662,330 Q660,280 600,270 L550,270 L550,390 L600,390 Q660,380 662,330Z" fill="#4a90d9" stroke="#1f2440" stroke-width="3"/>'
    b += arrow(170, 480, 190, 405, 4, '#fff6e0') + arrow(630, 480, 610, 405, 4, '#fff6e0') + text(160, 560, 'ballast tank', 't') + text(640, 560, 'ballast tank', 't').replace('640', '640')
    b += text(400, 340, 'dry', 't')
    return b
out[FL + 'term.10'] = f10()
def f12():
    b = '<rect x="0" y="420" width="800" height="180" fill="#4a90d9"/>' + '<path class="o" d="M60,120 L740,120 L740,330 Q700,520 560,520 L240,520 Q100,520 60,330Z" fill="#2f5d8c"/>'
    b += '<rect x="0" y="285" width="800" height="315" fill="#4a90d9" opacity=".75"/><path class="o n" d="M0,285 q40,-18 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" style="stroke-width:3"/>'
    b += circ(400, 280, 44, '#fff6e0', 5) + f'<line class="o" x1="340" y1="280" x2="460" y2="280" style="stroke-width:6"/>'
    for y in (240, 255, 305, 320): b += f'<line class="o" x1="{478}" y1="{y}" x2="{520}" y2="{y}" style="stroke-width:5;stroke:#fff6e0"/>'
    b += text(400, 200, 'load line', 't').replace('class="t"', 'class="t" ').replace('y="200"', 'y="190"') + text(400, 580, 'water just touches the top line', 's')
    return b
out[FL + 'term.12'] = f12()
def f13():
    b = table(500) + glass(340, 150, 200, 350, .85, '#fffdf5') + rect(325, 120, 30, 330, '#fff', 8)
    b += f'<rect x="325" y="190" width="30" height="260" fill="#fff"/><rect class="o" x="326" y="110" width="28" height="360" rx="12" fill="#e6f4fb"/><rect x="326" y="400" width="28" height="68" rx="12" fill="#5a6572"/>'
    for i, y in enumerate(range(150, 330, 30)): b += f'<line x1="326" y1="{y}" x2="{346 if i % 2 else 354}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    b += f'<line x1="240" y1="225" x2="440" y2="225" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>' + text(470, 218, 'liquid level', 's', 'start')
    b += text(340, 100, 'hydrometer', 't') + glass(660, 330, 70, 170, .6, '#fffdf5') + el(660, 330, 24, 8, '#fffdf5') + text(660, 540, 'milk', 's') + text(340, 570, 'reads where it floats', 's')
    return b
out[FL + 'term.13'] = f13()
def foil(cx, cy, w, h, shape):
    if shape == 'long': pts = [(cx - w, cy - h), (cx + w, cy - h), (cx + w * .8, cy), (cx - w * .8, cy)]
    elif shape == 'flat': pts = [(cx - w, cy - h * .5), (cx + w, cy - h * .5), (cx + w * .9, cy), (cx - w * .9, cy)]
    else: return f'<path class="o" d="M{cx - w},{cy - h} Q{cx - w},{cy + h * .3} {cx},{cy + h * .3} Q{cx + w},{cy + h * .3} {cx + w},{cy - h}Z" fill="#cfd6dd"/>'
    return poly(pts, '#cfd6dd')
def f14():
    b = '<rect x="0" y="360" width="800" height="240" fill="#8fc6ea"/><line class="o" x1="0" y1="360" x2="800" y2="360"/>'
    for cx, sh in ((150, 'long'), (400, 'flat'), (650, 'round')): b += foil(cx, 360, 80 if sh != 'round' else 50, 70, sh)
    b += text(150, 460, 'long, narrow', 's') + text(400, 460, 'wide, flat', 's') + text(650, 460, 'round', 's') + text(400, 130, 'change only the shape', 't') + text(400, 170, 'everything else the same', 's')
    return b
out[FL + 'term.14'] = f14()
def f15():
    b = '<polygon points="140,300 660,300 620,520 180,520" class="o" fill="#e6f4fb"/><polygon points="145,330 655,330 618,516 182,516" fill="#8fc6ea"/><line class="o" x1="140" y1="330" x2="660" y2="330" style="stroke-width:3"/>'
    b += rect(200, 308, 120, 26, '#c9a273', 12) + el(250, 322, 28, 12, '#a87c4f') + rect(390, 296, 70, 40, '#d9a463', 5) + rect(500, 318, 120, 14, '#e6c24a', 3) + poly([(620, 318), (640, 325), (620, 332)], '#e8a98a', 3)
    b += text(260, 280, 'spoon', 's') + text(425, 270, 'block', 's') + text(560, 290, 'pencil', 's') + text(400, 570, 'wood floats: a pattern', 't')
    return b
out[FL + 'term.15'] = f15()
# ---------------- liquids up close ----------------
LQ = 'sci.states.liquids-up-close.L4__'
def jumble(cx, cy, r, d=34, pr=16, seed=2):
    return ''.join(circ(round(x), round(y), pr, '#7ab6ea', 3) for x, y in rnd(seed, cx - r, cy - r, cx + r, cy + r, 80, d))
def l0():
    b = table(450) + glass(150, 260, 150, 190, .8, WATER) + '<path class="o" d="M390,320 L400,450 Q400,456 408,456 L592,456 Q600,456 600,450 L610,320" fill="#bfe3f5" style="display:none"/>'
    b += f'<path d="M400,372 H600 L592,448 Q592,452 586,452 H414 Q408,452 408,448Z" fill="{WATER}"/>' + '<path class="o n" d="M385,330 L405,440 Q408,452 422,452 L578,452 Q592,452 595,440 L615,330"/>'
    b += zoom(270, 140, 100, jumble(270, 140, 100, 30, 14), '#cfe6f7').replace('class="o n"', 'class="o n"') + ln([(190, 240), (225, 220)], 3, None, '6 5')
    b += text(150, 500, 'tumbler', 's') + text(500, 500, 'bowl', 's') + text(500, 280, 'same water, new shape', 't') + text(500, 100, 'particles touch and slide', 's').replace('500', '560')
    return b
out[LQ + 'term.0'] = l0()
def l6():
    spout = '480,430 622,235 655,235 655,250 634,250 492,456'
    b = '<path class="o" d="M220,240 L220,470 Q220,490 240,490 L460,490 Q480,490 480,470 L480,240 L220,240" fill="#e8edf1"/>'
    b += '<clipPath id="lv"><rect x="0" y="290" width="800" height="300"/></clipPath><g clip-path="url(#lv)"><rect x="232" y="290" width="236" height="188" fill="#8fc6ea"/><polygon points="486,436 624,246 650,246 650,256 630,256 492,450" fill="#8fc6ea"/></g>'
    b += f'<polygon class="o" points="{spout}" fill="none"/><path class="o" d="M220,240 H480" style="stroke-width:7"/>' + rect(310, 214, 80, 26, '#6a7b8c', 8)
    b += f'<line x1="150" y1="290" x2="720" y2="290" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>'
    b += text(400, 560, 'same level', 't') + text(400, 80, 'water finds its own level', 's') + text(700, 270, 'spout', 's')
    return b
out[LQ + 'term.6'] = l6()
out[LQ + 'term.6'] = l6()
def l9():
    b = table(480) + rect(220, 340, 300, 100, '#eef3f7', 12) + rect(260, 352, 190, 76, '#9fd1f0', 4) + rect(520, 380, 70, 22, '#cfd6dd', 6)
    b += rect(80, 372, 40, 76, '#e0503c', 8) + rect(120, 400, 140, 20, '#8e9aa8', 6) + rect(250, 338, 12, 104, '#5a6572', 3)
    b += text(262, 305, 'piston', 't') + arrow(262, 315, 262, 335, 3) + text(160, 480, 'slides in and out', 's', 'start').replace('y="480"', 'y="520"') + text(390, 570, 'syringe', 's')
    return b
out[LQ + 'term.9'] = l9()
out[LQ + 'term.9'] = l9()
def l12():
    b = table(480) + f'<rect x="418" y="150" width="14" height="310" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="421" y="250" width="8" height="208" fill="#f6a33c"/>'
    b = table(480) + glass(400, 250, 200, 230, .75, '#f6a33c') + f'<rect x="418" y="150" width="14" height="320" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="421" y="240" width="8" height="228" fill="#f6a33c"/>'
    for x in (300, 350, 480, 530): b += arrow(x, 90, x, 165, 4, '#3c7be0')
    b += text(400, 60, 'air pushes down on the juice', 's') + text(640, 300, 'juice rises', 's') + text(640, 330, 'in the straw', 's') + text(400, 570, 'air pressure', 't')
    return b
out[LQ + 'term.12'] = l12()
out[LQ + 'term.12'] = l12()
def l10():
    b = '<rect width="800" height="600" fill="#bfe3f5"/><polygon points="0,600 0,300 180,360 300,420 620,420 800,320 800,600" fill="#7fc15a" class="o"/>'
    b += '<polygon points="60,360 340,300 340,520 60,520" fill="#4a90d9" style="display:none"/>' + '<polygon points="0,380 380,300 380,500 0,540" fill="#4a90d9" class="o"/>'
    b += '<polygon points="380,200 480,200 500,520 360,520" class="o" fill="#b9b9b9"/>' + '<path class="o n" d="M500,520 Q600,500 640,560 T800,590" style="stroke:#4a90d9;stroke-width:14"/>'
    b += '<polygon points="380,300 380,200 480,200 484,300" fill="#4a90d9" style="display:none"/>' + arrow(300, 380, 365, 380, 6, '#1f2440') + text(190, 440, 'lake: water held back', 't') + text(430, 160, 'dam', 't') + text(650, 520, 'thin stream below', 's')
    return b
out[LQ + 'term.10'] = l10()
def l7():
    b = table(540) + rect(150, 160, 400, 380, '#e6cf9a', 6).join(rect(180 + c * 90, 190 + r * 85, 60, 55, '#8fc6ea', 4) for r in range(4) for c in range(4))
    b += rect(260, 60, 180, 70, '#2b2f38', 14) + text(350, 105, 'tank', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
    b += ln([(540, 140), (580, 140), (580, 470)], 10, '#6a7b8c').join(arrow(580, y, 580, y + 40, 5, '#3c7be0') for y in (200, 310)).join(ln([(580, y), (610, y)], 8, '#6a7b8c') for y in (270, 370, 470))
    b += text(350, 40, 'overhead tank', 't').replace('y="40"', 'y="42"') + text(680, 300, 'water runs down', 's') + text(680, 335, 'the pipe', 's')
    return b
out[LQ + 'term.7'] = l7()
# ---------------- melting and solidifying ----------------
ML = 'sci.states.melting-and-solidifying.L4__'
def jar_icon(cx, cy, f='#fffdf5'): return rect(cx - 36, cy - 44, 72, 78, f, 8) + rect(cx - 40, cy - 56, 80, 14, '#e0503c', 4)
def m3():
    b = f'<line x1="60" y1="420" x2="740" y2="420" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    for x, lab in ((130, '0'), (320, '24'), (510, '60'), (680, '1,064')):
        b += f'<line x1="{x}" y1="408" x2="{x}" y2="432" stroke="{INK}" stroke-width="5"/>' + text(x, 475, lab + ' °C', 't')
    b += ice(98, 330, 1.0) + jar_icon(320, 310) + rect(492, 250, 36, 80, '#fff1c9', 4) + f'<line x1="510" y1="250" x2="510" y2="236" stroke="{INK}" stroke-width="4"/>' + flame(510, 238, .4)
    b += circ(680, 300, 40, '#f4c430', 7) + circ(680, 300, 24, '#fff6e0', 4)
    b += text(130, 365, 'ice', 's') + text(320, 370, 'coconut oil', 's') + text(510, 370, 'candle wax', 's').replace('y="370"', 'y="380"') + text(680, 365, 'gold', 's')
    b += text(400, 80, 'melting point of each', 't') + text(400, 560, 'in order, from low to high', 's')
    return b
out[ML + 'term.3'] = m3()
def m4():
    b = thermo(400, 90, 340, .5) + f'<line x1="360" y1="260" x2="440" y2="260" stroke="{INK}" stroke-width="4"/>' + text(340, 270, '0', 't', 'end')
    b += arrow(180, 400, 180, 150, 6, '#e0503c') + text(180, 450, 'melting', 't') + text(180, 485, 'ice to water', 's')
    b += arrow(620, 150, 620, 400, 6, '#3c7be0') + text(620, 450, 'freezing', 't') + text(620, 485, 'water to ice', 's')
    b += table(530) + ice(340, 540, .7) + f'<path class="o" d="M470,545 q-10,18 0,26 q10,-8 0,-26z" fill="#8fc6ea" style="stroke-width:3"/>'
    return b
out[ML + 'term.4'] = m4()
def m5():
    b = rect(180, 480, 340, 40, '#6a7b8c', 8) + pan(330, 380) + flame(330, 480, 1.0) + thermo(620, 150, 300, .75) + text(620, 125, '100', 't')
    for x in (280, 330, 380): b += circ(x, 405, 9, '#fff', 2.5)
    b += ''.join(f'<ellipse cx="{330 + dx}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="3"/>' for dx, y, rx, ry in ((-40, 300, 44, 26), (20, 270, 56, 32), (70, 305, 40, 24), (-5, 230, 40, 24)))
    b += text(330, 570, 'boiling point', 't')
    return b
out[ML + 'term.5'] = m5()
def m6():
    b = table(430) + el(250, 450, 160, 34, '#fff') + ice(210, 430, 1.4) + zoom(560, 250, 170, grid(450, 150, 5, 5, 44, 16, '#7ab6ea', 3), '#eaf6ff') + ln([(300, 360), (470, 330)], 3, None, '7 6')
    b += text(560, 470, 'particles', 't') + text(560, 505, 'in neat rows', 's') + text(250, 540, 'ice cube', 's')
    return b
out[ML + 'term.6'] = m6()
def m7():
    b = zoom(250, 280, 190, grid(110, 160, 8, 7, 46, 18, '#3c7be0', 3), '#eaf6ff') + table(520) + glass(640, 330, 150, 190, .8, '#bfe3f5')
    b += arrow(450, 300, 560, 330, 4) + text(250, 520, 'pure substance', 't') + text(250, 555, 'one kind of particle', 's') + text(640, 570, 'pure water', 's')
    return b
out[ML + 'term.7'] = m7()
def m8():
    cols = ((9, '#e0503c'), (14, '#f6b73c'), (19, '#5fae4a'))
    pts = rnd(77, 100, 160, 400, 420, 36, 34); inner = ''
    for i, (x, y) in enumerate(pts):
        r, c = cols[i % 3]; inner += circ(x, y, r, c, 3)
    b = zoom(250, 290, 180, inner, '#fdf6e6') + table(520)
    b += f'<path class="o" d="M520,420 H740 Q735,500 630,510 Q525,500 520,420Z" fill="#cfd6dd"/><path d="M530,432 H730 Q724,490 630,498 Q536,490 530,432Z" fill="#fff1c9"/>' + dots(78, 545, 440, 715, 485, 16, 4, '#e8c97a', 22, 2)
    b += arrow(430, 300, 520, 400, 4) + text(250, 520, 'mixture', 't') + text(250, 555, 'different particles together', 's') + text(630, 570, 'half-set ghee', 's')
    return b
out[ML + 'term.8'] = m8()
def m9():
    b = table(400) + f'<path class="o" d="M60,300 H300 Q295,390 180,400 Q65,390 60,300Z" fill="#cfd6dd"/><path d="M72,312 H288 Q284,376 180,386 Q76,376 72,312Z" fill="#f2e6a8"/>'
    b += f'<path class="o" d="M500,300 H740 Q735,390 620,400 Q505,390 500,300Z" fill="#cfd6dd"/><path d="M512,312 H728 Q724,376 620,386 Q516,376 512,312Z" fill="#fffdf5"/>'
    b += curve('M300,250 Q400,170 490,250') + curve('M500,460 Q400,540 310,460').replace('marker-end', 'marker-end')
    b += text(400, 150, 'cool', 't') + text(400, 570, 'warm', 't') + text(180, 440, 'liquid oil', 's') + text(620, 440, 'set oil', 's') + text(400, 100, 'the same oil in both', 's')
    return b
out[ML + 'term.9'] = m9()
def hexcluster(cx, cy, d, r, f):
    pts = [(cx, cy)] + [(cx + d * math.cos(math.radians(60 * k)), cy + d * math.sin(math.radians(60 * k))) for k in range(6)]
    return ''.join(circ(round(x), round(y), r, f, 3) for x, y in pts)
def m12():
    sc = [(x, y) for x, y in rnd(88, 90, 130, 410, 450, 40, 44) if math.hypot(x - 250, y - 290) > 85]
    inner = ''.join(circ(x, y, 14, '#7ab6ea', 3) for x, y in sc) + hexcluster(250, 290, 30, 14, '#cfeaff')
    b = zoom(250, 290, 180, inner, '#dcecf8') + arrow(500, 200, 290, 270, 5) + text(600, 190, 'seed of ice', 't') + text(600, 225, 'a small group lines up', 's') + text(250, 520, 'water particles', 's')
    return b
out[ML + 'term.12'] = m12()
def m14():
    inner_c = grid(60, 150, 5, 5, 44, 17, '#7ab6ea', 3)
    b = zoom(200, 250, 150, grid(100, 150, 5, 5, 44, 17, '#7ab6ea', 3), '#eaf6ff') + zoom(600, 250, 150, grid(500, 150, 5, 5, 44, 17, '#7ab6ea', 3, 11, 4), '#eaf6ff')
    b += text(200, 450, 'crystal: rows', 't') + text(600, 450, 'glass: jumbled', 't') + circ(600, 520, 36, '#bfe3f5', 6).replace('r="36"', 'r="36"') + circ(600, 520, 24, '#fff6e0', 4)
    return b
out[ML + 'term.14'] = m14()
# ---------------- particles ----------------
PT = 'sci.states.particles.L4__'
def p1():
    b = table(450); cs = (110, 290, 510, 690)
    for cx in (130, 310, 490, 670): b += rect(cx - 70, 250, 140, 200, '#f0f7fb', 14) + rect(cx - 76, 225, 152, 28, '#e0503c', 6)
    b += f'<rect x="64" y="340" width="132" height="104" fill="#8fc6ea"/>' + ''.join(circ(310 + dx, 440 - dy, 6, '#fff', 2) for dx, dy in ((-50, 0), (-30, 8), (-10, 0), (10, 7), (30, 0), (50, 8), (-40, 18), (-20, 22), (0, 16), (20, 22), (40, 18)))
    b += poly([(250, 444), (310, 340), (370, 444)], '#fff')
    for i, (x, y) in enumerate(((470, 435), (490, 440), (510, 432), (530, 438), (480, 420), (505, 418), (520, 424))): b += rect(x - 9, y - 9, 18, 18, '#fff', 2, 2)
    for x, y, a in ((630, 430, -20), (660, 420, 15), (690, 432, -8), (715, 418, 25)): b += f'<rect class="o" x="{x - 28}" y="{y - 5}" width="56" height="10" rx="3" fill="#8e9aa8" transform="rotate({a} {x} {y})" style="stroke-width:3"/>'
    b += ''.join(text(cx, 505, l, 't') for cx, l in ((130, 'water'), (310, 'salt'), (490, 'sugar'), (670, 'iron')))
    return b
out[PT + 'term.1'] = p1()
def p4():
    b = ''
    for x, r, f, lab in ((130, 18, '#fff', 'hydrogen'), (330, 30, '#e0503c', 'oxygen'), (530, 28, '#3a3f4a', 'carbon'), (700, 38, '#9aa6b2', 'iron')):
        b += circ(x, 280, r, f) + text(x, 400, lab, 's')
    b += text(400, 100, 'each kind of atom is different', 't') + text(400, 530, 'small, medium and large', 's')
    return b
out[PT + 'term.4'] = p4()
def p5():
    b = h2o(400, 230, 2.6) + text(400, 220, 'oxygen', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"') + text(240, 490, 'hydrogen', 's') + text(560, 490, 'hydrogen', 's') + text(400, 80, 'water molecule', 't')
    return b
out[PT + 'term.5'] = p5()
out[PT + 'term.7'] = x7().replace('#e2c493', '#ffffff').replace('steel spoon', 'steel spoon on a white cloth')
def p8():
    return l0().replace('tumbler', 'water in a tumbler').replace("'same water, new shape'", '').replace('same water, new shape', 'same water, wide bowl')
out[PT + 'term.8'] = p8()
def moving(pts, rr=12, seed=3, f='#7ab6ea', ln_=34):
    r = random.Random(seed); b = ''
    for x, y in pts:
        a = r.uniform(0, 6.28); b += circ(x, y, rr, f, 3) + arrow(x, y, round(x + ln_ * math.cos(a)), round(y + ln_ * math.sin(a)), 3).replace('url(#a)', 'url(#b)')
    return b
def p9():
    b = '<path class="o" d="M200,70 C290,70 330,150 310,230 C295,290 250,320 200,320 C150,320 105,290 90,230 C70,150 110,70 200,70Z" fill="#e0503c"/><path d="M160,90 C130,100 110,130 105,170" fill="none" stroke="#fff" stroke-width="9" opacity=".5" stroke-linecap="round"/>'
    b += poly([(185, 320), (215, 320), (205, 342), (195, 342)], '#c0302a') + ln([(200, 342), (180, 420), (210, 470)], 3)
    b += ln([(290, 200), (400, 250)], 3, None, '7 6') + zoom(580, 270, 190, moving([(500, 170), (650, 190), (560, 330), (680, 340), (520, 260)], 12, 4), '#fde8e4')
    b += text(580, 500, 'gas: few particles, far apart', 's') + text(580, 535, 'lots of empty space', 's') + text(200, 520, 'gas', 't')
    return b
out[PT + 'term.9'] = p9()
out[PT + 'term.11'] = football(400, 290, 200, 6, 14) + text(400, 540, 'gas pressure', 't') + text(400, 40, 'air particles hit the wall', 's')
def p12():
    b = rect(40, 90, 720, 420, '#fffaf0', 6) + rect(70, 440, 80, 70, '#a87c4f', 4) + ln([(110, 440), (110, 300)], 6, '#8a5a2b') + dot(110, 296, 6, '#e0503c')
    b += ''.join(f'<path class="o n" d="M{110 + o},290 q18,-30 0,-60 q-18,-30 0,-60" style="stroke:#8fa3b3;stroke-width:3.5" marker-end="url(#b)"/>' for o in (0,))
    for i, x0 in enumerate(range(130, 720, 55)):
        for y in rnd(i + 20, 120, 130, 120 + 1, 500, max(1, 6 - i // 2), 40): pass
    for x, y in rnd(61, 130, 130, 720, 430, 45, 28):
        if random.Random(x * y).random() < max(.15, 1.05 - (x - 100) / 640): b += circ(x, y, 6, '#8fa3b3', 2)
    b += text(400, 50, 'diffusion', 't') + text(400, 560, 'smell spreads without stirring', 's') + text(110, 540, 'agarbatti', 's').replace('y="540"', 'y="535"')
    return b
out[PT + 'term.12'] = p12()
def dbl(x1, y1, x2, y2):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return arrow(mx, my, x1, y1, 3) + arrow(mx, my, x2, y2, 3)
def p14():
    inner = ''.join(circ(x, y, 26, '#7ab6ea', 3) for x, y in ((140, 190), (300, 170), (390, 290), (170, 340), (310, 390)))
    inner += dbl(172, 186, 268, 174) + dbl(176, 316, 288, 372)
    b = zoom(260, 280, 220, inner, '#eaf6ff') + text(640, 330, 'gap', 't') + text(640, 365, 'nothing at all in it', 's') + arrow(560, 340, 250, 345, 4)
    return b + text(400, 575, 'empty space between particles', 's')
out[PT + 'term.14'] = p14()
def p15():
    b = table(470) + rect(40, 300, 300, 110, '#cfd6dd', 10, 5)
    for j in range(4):
        for i in range(9): b += el(70 + i * 29, 330 + j * 24, 12, 7, '#fffdf5', 0).replace('stroke-width:4', '')
    b += rect(470, 270, 280, 160, '#eaf6ff', 8) + grid(505, 305, 6, 3, 44, 15, '#7ab6ea', 3)
    b += f'<line class="o" x1="350" y1="350" x2="460" y2="350" marker-end="url(#a)" marker-start="url(#a)"/>'.replace('marker-start="url(#a)"', '') + arrow(460, 350, 350, 350)
    b += text(190, 270, 'rice grains', 's') + text(610, 250, 'drawing of particles', 's') + text(405, 320, 'model', 't') + text(400, 540, 'the drawing matches the grains', 's')
    return b
out[PT + 'term.15'] = p15()
# ---------------- plasma ----------------
PL = 'sci.states.plasma.L4__'
def jar(cx, y, w, h, inner):
    return rect(cx - w / 2, y, w, h, '#f0f7fb', 18) + inner + rect(cx - w / 2 - 6, y - 24, w + 12, 26, '#e0503c', 6)
def pl0():
    b = table(480) + jar(140, 190, 200, 290, grid(70, 330, 5, 3, 40, 15, '#7ab6ea', 3))
    b = table(480) + jar(140, 180, 200, 300, grid(70, 360, 5, 3, 40, 15, '#7ab6ea', 3, 0))
    b += jar(400, 180, 200, 300, ''.join(circ(x, y, 15, '#7ab6ea', 3) for x, y in rnd(9, 320, 380, 480, 465, 14, 36)) + '<path d="M312,380 H488" stroke="none"/>')
    b += jar(660, 180, 200, 300, moving(rnd(10, 590, 220, 730, 450, 5, 80), 14, 6))
    b += ''.join(text(x, 540, l, 't') for x, l in ((140, 'solid'), (400, 'liquid'), (660, 'gas')))
    b += text(140, 150, 'locked in rows', 's') + text(400, 150, 'sliding past', 's') + text(660, 150, 'flying far apart', 's')
    return b
out[PL + 'term.0'] = pl0()
def pl1():
    b = f'<circle cx="400" cy="300" r="200" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(400, 300, 12, '#3a3f4a')
    for a in (30, 150, 270): b += circ(round(400 + 200 * math.cos(math.radians(a))), round(300 + 200 * math.sin(math.radians(a))), 8, '#3c7be0')
    b += arrow(250, 100, 392, 288, 4) + text(250, 80, 'tiny heavy centre', 't', 'middle') + text(400, 560, 'tiny dots far from the centre', 's') 
    return b
out[PL + 'term.1'] = pl1()
def pl2():
    b = h2o(330, 230, 2.2) + text(330, 235, 'oxygen', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#1f2440"') + text(180, 470, 'hydrogen', 's') + text(480, 470, 'hydrogen', 's')
    b += arrow(530, 300, 600, 300, 4) + f'<path class="o" d="M670,230 Q620,330 640,390 Q670,440 710,390 Q730,330 670,230Z" fill="#8fc6ea"/>' + text(670, 480, 'a drop of water', 's')
    return b + text(330, 70, 'water molecule', 't')
out[PL + 'term.2'] = pl2()
def pl4():
    b = circ(400, 300, 70, '#e0503c') + text(400, 320, '+', 't').replace('class="t"', 'class="t" style="font-size:60px"') + f'<circle cx="400" cy="300" r="200" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' 
    b += circ(580, 160, 22, '#3c7be0') + text(580, 175, '-', 't').replace('class="t"', 'class="t" style="font-size:40px"') + '<path class="o n" d="M540,120 Q440,90 330,130" marker-end="url(#a)" style="display:none"/>'
    b += f'<path class="o n" d="M620,230 Q640,120 540,95" marker-end="url(#b)" style="stroke-width:4"/>' + text(700, 150, 'electron', 't', 'start').replace('x="700"', 'x="620"').replace('y="150"', 'y="70"') + text(400, 400, 'nucleus', 't') 
    return b
out[PL + 'term.4'] = pl4()
def pl6():
    def ch(x, y, sg, f): return circ(x, y, 34, f) + text(x, y + 13, sg, 't').replace('class="t"', 'class="t" style="font-size:40px"')
    b = ch(190, 170, '+', '#e0503c') + ch(610, 170, '-', '#3c7be0') + arrow(240, 170, 340, 170, 5) + arrow(560, 170, 460, 170, 5) + text(400, 110, 'opposite: pull', 't')
    b += ch(240, 400, '+', '#e0503c') + ch(560, 400, '+', '#e0503c') + arrow(300, 400, 380, 400, 5).replace('x1="300" y1="400" x2="380" y2="400"', 'x1="390" y1="400" x2="320" y2="400"') + arrow(410, 400, 480, 400, 5)
    b = b.replace('x1="390" y1="400" x2="320" y2="400"', 'x1="200" y1="400" x2="120" y2="400"').replace('x1="410" y1="400" x2="480" y2="400"', 'x1="600" y1="400" x2="680" y2="400"')
    b += text(400, 330, 'same: push apart', 't').replace('y="330"', 'y="500"') 
    return b
out[PL + 'term.6'] = pl6()
def pl8():
    b = atom(400, 330, 130, 3, 0) + text(400, 100, '+', 't').replace('class="t"', 'class="t" style="font-size:80px"') + text(400, 570, 'ion: one electron lost', 't') + text(620, 170, 'net charge', 's') + text(620, 200, 'positive', 's')
    return b
out[PL + 'term.8'] = pl8()
SPEC = ('#8b3fd1', '#3c5be0', '#3caa5a', '#f2d13c', '#f28c28', '#e0302c')
def pl15():
    b = ''.join(f'<rect x="{150 + i * 100}" y="260" width="100" height="120" fill="{c}"/>' for i, c in enumerate(SPEC))
    b += rect(150, 260, 600, 120, 'none', 4) + rect(30, 290, 90, 60, '#6a7b8c', 10) + rect(116, 300, 24, 40, '#f28c28', 4) + '<polygon points="140,305 150,262 150,378 140,335" fill="#fff3a8"/>'
    b += text(75, 380, 'torch', 's') + text(450, 460, 'spectrum', 't') + text(200, 240, 'violet', 's') + text(700, 240, 'red', 's') + text(450, 530, 'white light split into its colours', 's')
    return b
out[PL + 'term.15'] = pl15()
def pl20():
    b = sun(70, 320, 34) + f'<rect x="190" y="260" width="140" height="120" fill="#efe6ff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>'
    b += ''.join(f'<rect x="{330 + i * 70}" y="260" width="70" height="120" fill="{c}"/>' for i, c in enumerate(SPEC)) + rect(330, 260, 420, 120, 'none', 4)
    b += text(260, 235, 'ultraviolet', 's') + text(260, 420, 'we cannot see this', 's') + text(540, 235, 'colours we can see', 's') + text(400, 530, 'light', 't').replace('light', 'beyond violet')
    return b
out[PL + 'term.20'] = pl20()
def pl24():
    nu = lambda x, y, r: circ(x, y, r, '#e0503c') + text(x, y + 10, '+', 't')
    b = nu(130, 230, 34) + nu(130, 370, 34) + arrow(180, 235, 300, 285, 5) + arrow(180, 365, 300, 315, 5)
    star = poly([(400 + (60 if k % 2 == 0 else 28) * math.cos(math.pi * k / 6), 300 + (60 if k % 2 == 0 else 28) * math.sin(math.pi * k / 6)) for k in range(12)], '#ffd84a')
    b += star + nu(640, 300, 70).replace('+</text>', '+</text>') + arrow(500, 300, 555, 300, 5) + text(400, 460, 'fusion', 't') + text(400, 500, 'two nuclei join, light and heat come out', 's') + text(640, 400, 'one larger nucleus', 's')
    return b
out[PL + 'term.24'] = pl24()
def pl27():
    b = '<rect width="800" height="600" fill="#1d2a52"/>' + circ(110, 300, 80, '#ffd84a')
    for y in (220, 260, 300, 340, 380): b += f'<line x1="200" y1="{y}" x2="470" y2="{y}" stroke="#ffe9a0" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>'
    b += circ(640, 300, 46, '#4a90d9') + circ(626, 288, 14, '#5fae4a')
    for r, a in ((95, 1), (130, 1.1), (165, 1.2)): b += f'<path d="M{640 - r},{300 - r * 1.1} A{r * 1.5},{r * 1.5} 0 0 0 {640 - r},{300 + r * 1.1}" fill="none" stroke="#8fd0ff" stroke-width="3" stroke-dasharray="7 6"/>'
    for y in (220, 380): b += f'<path d="M470,{y} Q540,{y} 560,{y - 100 if y < 300 else y + 100}" fill="none" stroke="#ffe9a0" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round" marker-end="url(#a)" style="display:none"/>'
    b += text(110, 420, 'Sun', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2a52"') + text(640, 400, 'Earth', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2a52"')
    b += text(400, 530, 'solar wind: streams of tiny charged particles', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1d2a52"') + text(560, 150, 'magnetic field turns them aside', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1d2a52"')
    return b
out[PL + 'term.27'] = pl27()
def pl29():
    b = '<rect width="800" height="600" fill="#1d2a52"/>' + '<circle cx="400" cy="1100" r="620" fill="#4a90d9" class="o"/>' + '<circle cx="400" cy="1100" r="900" fill="none" stroke="#ffd84a" stroke-width="40" opacity=".5"/>'
    b += f'<path d="M180,500 L400,330 L620,500" fill="none" stroke="#fff6e0" stroke-width="5" stroke-dasharray="10 8" marker-end="url(#a)"/>'
    b += ln([(180, 480), (180, 410)], 8, '#fff6e0') + poly([(160, 480), (180, 400), (200, 480)], 'none', 3).replace('stroke:#1f2440', 'stroke:#fff6e0') + circ(620, 495, 7, '#ffd84a', 3)
    st = ' style="fill:#fff6e0;stroke:#1d2a52"'
    b += text(400, 130, 'ionosphere', 't').replace('class="t"', 'class="t"' + st) + text(400, 170, 'a layer of charged particles, high up', 's').replace('class="s"', 'class="s"' + st) + text(180, 540, 'radio tower', 's').replace('class="s"', 'class="s"' + st) + text(620, 540, 'far away', 's').replace('class="s"', 'class="s"' + st)
    return b
out[PL + 'term.29'] = pl29()
def pl31():
    b = f'<circle cx="400" cy="300" r="170" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(400, 300, 22, '#e0503c') + text(400, 311, '+', 't') + circ(570, 300, 14, '#3c7be0') + text(570, 308, '-', 's')
    b += text(400, 560, 'hydrogen: one electron, one proton', 't') + text(400, 80, 'the simplest atom', 's')
    return b
out[PL + 'term.31'] = pl31()
def pl34():
    b = circ(400, 290, 200, '#fde8e4', 6)
    for x, y, c in ((340, 240, '#e0503c'), (460, 240, '#e0503c'), (400, 350, '#3c7be0')): b += circ(x, y, 34, c)
    b += text(400, 530, 'proton', 't') + text(400, 565, 'three quarks inside', 's') + text(660, 220, 'quark', 's') + arrow(630, 230, 495, 245, 3)
    return b
out[PL + 'term.34'] = pl34()
def pl42():
    b = rect(100, 400, 600, 24, '#b9d4e6', 6) + f'<line x1="400" y1="400" x2="400" y2="120" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>'
    b += arrow(160, 130, 392, 392, 4, '#d98a00').replace('url(#a)', 'url(#b)') + arrow(408, 392, 640, 130, 4, '#d98a00').replace('url(#a)', 'url(#b)')
    b += rect(70, 70, 70, 36, '#6a7b8c', 8).replace('<rect', '<rect transform="rotate(42 105 88)"') + text(400, 100, 'normal', 's') + text(250, 330, 'in', 's') + text(550, 330, 'out', 's') + text(400, 500, 'mirror', 't') + text(400, 560, 'the two angles are equal', 's')
    return b
out[PL + 'term.42'] = pl42()
def pl43():
    b = table(520) + poly([(400, 520), (370, 520), (400, 300), (430, 520)], '#8a5a2b', 4) + ln([(150, 270), (650, 330)], 8, '#6a7b8c')
    b = table(520) + poly([(370, 520), (430, 520), (415, 300), (385, 300)], '#8a5a2b') + ln([(160, 330), (640, 270)], 8, '#6a7b8c')
    b += ln([(160, 330), (120, 400), (200, 400), (160, 330)], 3) + ln([(640, 270), (600, 340), (680, 340), (640, 270)], 3)
    b += rect(105, 400, 110, 14, '#cfd6dd', 6) + rect(585, 340, 110, 14, '#cfd6dd', 6) + rect(120, 340, 80, 60, '#8e9aa8', 4) + rect(600, 280, 80, 60, '#f6b73c', 4)
    b = b.replace(rect(105, 400, 110, 14, '#cfd6dd', 6), '')
    b += text(160, 450, 'steel', 't') + text(640, 390, 'plastic', 't') + text(400, 570, 'same size, but steel is heavier', 's')
    return b
out[PL + 'term.43'] = pl43()
out[PL + 'term.44'] = football(400, 290, 200, 8, 16) + text(400, 540, 'pressure', 't')
def pl45():
    b = '<rect width="800" height="600" fill="#0e1430"/>'
    for x, y in rnd(15, 10, 10, 790, 590, 40, 40): b += dot(x, y, 2.5, '#fff6e0')
    b += rect(250, 150, 300, 330, 'rgba(180,210,235,.25)', 22).replace('fill="rgba(180,210,235,.25)"', 'fill="#1a2447"').replace('stroke:#1f2440', 'stroke:#cfd6dd') + rect(240, 120, 320, 34, '#8e9aa8', 8)
    b += ''.join(circ(x, y, 7, '#ffd84a', 2) for x, y in ((310, 230), (480, 330), (370, 410), (450, 200)))
    b += text(400, 540, 'nearly a vacuum: very few particles', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#0e1430"') + text(400, 80, 'nearly a vacuum', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#0e1430"')
    return b
out[PL + 'term.45'] = pl45()
def pl47():
    b = '<rect y="470" width="800" height="130" fill="#d9c8a8"/>' + ''.join(f'<line x1="{x}" y1="470" x2="{x - 40}" y2="600" stroke="{INK}" stroke-width="3"/>' for x in range(100, 800, 140)) + '<line class="o" x1="0" y1="470" x2="800" y2="470"/>'
    b += spoon(300, 230, 90, .9) + f'<line x1="300" y1="340" x2="300" y2="450" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>' + arrow(500, 160, 500, 400, 6, '#e0503c')
    b += text(600, 280, 'gravity', 't') + text(400, 560, 'the Earth pulls everything down', 's')
    return b
out[PL + 'term.47'] = pl47()
def pl21():
    b = '<rect width="800" height="600" fill="#9fb0c4"/>' + '<ellipse cx="400" cy="120" rx="330" ry="90" fill="#4a5568" class="o"/><ellipse cx="270" cy="90" rx="160" ry="60" fill="#5b6679"/><ellipse cx="520" cy="100" rx="170" ry="60" fill="#556070"/>'
    b += '<rect y="480" width="800" height="120" fill="#5fae4a"/><line class="o" x1="0" y1="480" x2="800" y2="480"/>' + poly([(430, 190), (400, 290), (440, 290), (390, 400), (460, 320), (420, 320), (470, 190)], '#fff6a8') + poly([(430, 400), (405, 480), (470, 480), (452, 400)], 'none', 0)
    for x, y in rnd(31, 30, 200, 770, 470, 36, 60): b += f'<line x1="{x}" y1="{y}" x2="{x - 10}" y2="{y + 28}" stroke="#e6f4fb" stroke-width="3.5" stroke-linecap="round"/>'
    for x in (120, 650, 720): b += ln([(x, 520), (x, 450)], 8, '#7a5a3a') + circ(x, 430, 36, '#2f7a3a')
    b += text(400, 580, 'lightning', 't')
    return b
out[PL + 'term.21'] = pl21()
def pl14():
    b = rect(250, 260, 150, 80, '#e0503c', 4) + rect(400, 260, 150, 80, '#3c7be0', 4) + text(325, 312, 'N', 't') + text(475, 312, 'S', 't')
    for k in (50, 100, 150):
        for sg in (-1, 1):
            b += f'<path d="M250,300 C{250 - k * .6},{300 + sg * k * 1.7} {550 + k * .6},{300 + sg * k * 1.7} 550,300" fill="none" stroke="{INK}" stroke-width="3" marker-end="url(#b)"/>'
    b += text(400, 60, 'magnetic field lines', 't') + text(400, 580, 'iron filings line up along the field', 's')
    return b
out[PL + 'term.14'] = pl14()
def pl_summary():
    b = ''
    b += ice(70, 300, 1.4) + text(100, 430, 'solid', 't')
    b += glass(300, 220, 120, 160, .8, '#bfe3f5') + text(300, 430, 'liquid', 't')
    b += rect(470, 270, 70, 60, '#9aa6b2', 6) + ''.join(wavy(x, 260, 1, '#8fa3b3') for x in (485, 505, 525)) + text(505, 430, 'gas', 't')
    b += rect(600, 330, 140, 22, '#ffd0f0', 11) + poly([(690, 130), (660, 210), (690, 210), (650, 280), (710, 190), (680, 190), (720, 130)], '#ffd84a', 3) + sun(630, 170, 24) + text(670, 430, 'plasma', 't')
    b += ''.join(arrow(a, 305, a + 40, 305, 4) for a in (190, 400, 565)) 
    return b
out[PL + 'summary'] = pl_summary()

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(wrap(v))
