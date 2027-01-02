"""The pictures of sci.electricity.switches.L3: cards, every step, things needed, flashcards, story and a few more.
python3 app/build/drawings_py/rw_switches_l3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. The helpers (battery, bulb, clip, hand, things needed...) are those of rw_simple_circuits_l3.py.
Everywhere: the bump of a battery is plus, grey bands are foil, blue dots are electrons, red is the live wire, black the neutral."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rw_simple_circuits_l3.py')).read().split('# ------')[0])
FO, CREAM, WHITE = '#dde3ec', '#fff6e0', '#ffffff'
T = lambda x, y, s, n=27, c=INK, a='middle': big(x, y, s, n, c, a)
L = lambda x, y, s, n=27, c=INK: big(x, y, s, n, c, 'start')
def foilw(pts, w=12): return wire(pts, FO, w)
def pin(x, y, r=13): return circ(x, y, r, STL)
def psw(x, y, closed, s=1, rot=0, body=CARD, lift=-32): return sc(rect(-70, -44, 140, 88, body, 5) + foilw([(-66, 0), (-42, 0)]) + foilw([(42, 0), (66, 0)]) + pin(-42, 0) + pin(42, 0) + clip(-42, 0, rot=0 if closed else lift), x, y, s, rot)
LX, RX, TY, BY = 110, 690, 250, 485
def ring(on, sw=(), bx=400, par=None, arrows=False, gap=None, item='', lab=False, batt_=True):
    """one loop of foil: battery below (plus on the right), bulb on top at bx, switches [(x, closed)] on top; par = (upper, lower) side by side; on None = a question mark"""
    b = foilw([(LX, TY), (LX, BY), (RX, BY), (RX, TY)]) + foilw([(LX, TY), (RX, TY)] if gap is None else [(LX, TY), (gap - 62, TY)]) + (foilw([(gap + 62, TY), (RX, TY)]) if gap else '')
    if par: b += foilw([(400, TY), (400, TY + 112), (630, TY + 112), (630, TY)]) + psw(515, TY, par[0], .92) + psw(515, TY + 112, par[1], .92, lift=-25)
    for x, c in sw: b += psw(x, TY, c)
    if arrows: b += head(RX, 350, -90) + head(560, TY, 180) + head(240, TY, 180) + head(LX, 350, 90) + head(210, BY, 0) + head(600, BY, 0)
    b += hold(400, BY) + bhold(bx, TY + 13, bool(on), 1.15) + item
    if on is None: b += q(bx + 78, 165, 64)
    if lab: b += T(400, 552, 'battery') + T(bx, 300, 'bulb')
    return b
def mini(b, x, y, s): return sc(sc(b, -400, -310), x, y, s)
def card2(key, l, r, lt, rt, title='', foot='', s=.62, y=290, bad=False): save(key, mini(l, 205, y, s) + mini(r, 595, y, s) + T(205, y + 185, lt) + T(595, y + 185, rt), title, foot, bad)
def finger(x, y, s=1, rot=0): return point(x, y, s, rot)
def wallsw(x, y, on=True, s=1): return sc(rect(-44, -62, 88, 124, WHITE, 10) + rect(-25, -40, 50, 80, '#e9edf3', 6) + (rect(-25, 0, 50, 40, '#b7c0cf', 6) if on else rect(-25, -40, 50, 40, '#b7c0cf', 6)), x, y, s)
def bell(x, y, s=1, lit=False): return sc(rect(-50, -50, 100, 100, WHITE, 14) + circ(0, 0, 28, RED if not lit else '#ff8a5c'), x, y, s)
def lamp(x, y, on, s=1): return sc(line([(0, -60), (0, -30)], 5) + sc(bulb(0, 0, on), 0, -25, .8, 180), x, y, s)
def dots2(pts, step=30, r=8, col=BLUE):
    b = ''
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x2 - x1, y2 - y1) // step))
        for k in range(n): t = (k + .5) / n; b += dot(round(x1 + (x2 - x1) * t, 1), round(y1 + (y2 - y1) * t, 1), r, col)
    return b
def card_(x, y, c, s=1, rot=0, t=''): return sc(rect(-45, -60, 90, 120, c, 8) + (T(0, 12, t, 30, WHITE) if t else ''), x, y, s, rot)
def cup(x, y, up, s=1): return sc((poly([(-34, -50), (34, -50), (24, 50), (-24, 50)], '#ffe07a') + el(0, -50, 34, 9, '#fff6c8')) if up else poly([(-24, -50), (24, -50), (34, 50), (-34, 50)], WHITE), x, y, s)
def cups(y, pat, s=1, nums=True, x0=175, dx=150): return ''.join(cup(x0 + k * dx, y, c == '1', s) + (rect(x0 + k * dx - 28, y + 62 * s, 56, 44, WHITE, 4) + T(x0 + k * dx, y + 62 * s + 33, n, 30) if nums else '') for k, (c, n) in enumerate(zip(pat, '8421')))
def page(x, y, w, h): return rect(x, y, w, h, WHITE, 8) + ''.join(line([(x + 16, y + k), (x + w - 16, y + k)], 2, 'stroke="#cdd8e6"') for k in range(46, int(h) - 8, 42))
def zoom(x, y, r, body): return f'<clipPath id="z{x}{y}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>' + circ(x, y, r, '#f7fbff') + f'<g clip-path="url(#z{x}{y})">{body}</g>' + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="6"/>'
def warn(x, y, s=1): return sc(poly([(0, -38), (40, 32), (-40, 32)], '#ffd34d') + T(0, 24, '!', 46), x, y, s)
# ------------------------------------------------------------- the opening
def torch2(x, y, on, s=1): return sc(torch(0, 0, 1, on) + rect(-56, -50, 76, 14, '#5d6a80', 5) + rect(-10 if on else -46, -62, 26, 20, RED, 5), x, y, s)
save('hook', torch2(260, 230, True, 1.25) + torch2(260, 470, False, 1.25) + T(580, 480, 'dark', 30), 'A tiny move of the switch, and the light is gone')
THX = {'bat': (batt(0, 0, .85), 'AA battery'), 'bul': (bhold(0, 34, False, .62), 'bulb in a holder'), 'foil': (foil(0, -14, .9) + foil(8, 12, .9), 'foil strips'), 'pins': (''.join(path(f'M{a-4},0 L{a-9},34 M{a+4},0 L{a+9},34', w=5, col='#8a93a5') + el(a, -4, 20, 11, STL) for a in (-30, 30)), 'split pins'), 'clips': (clip(-40, -12) + clip(-34, 20), 'paper clips'), 'card': (rect(-46, -34, 84, 62, CARD, 4) + rect(-34, -24, 84, 62, '#d8ae74', 4), 'thick card'), 'tape': (tape(-8, 0), 'sticky tape'), 'pen': (note(0, 4), 'pencil, paper')}
th = lambda *k: [THX[a] for a in k]
things('e1', th('bat', 'bul', 'foil', 'pins', 'clips', 'card', 'tape', 'pen') + [(ruler(0, 0, .8), 'ruler')])
b = rect(24, 72, 752, 506, '#f3e2c0', 18)
for i, k in enumerate(('card', 'pins', 'clips', 'foil', 'bat', 'bul')): b += sc(THX[k][0], 150 + i % 3 * 250, 210 + i // 3 * 240, 1.35) + T(150 + i % 3 * 250, 310 + i // 3 * 240, THX[k][1], 26)
save('intro.0', b, 'The things for your switch')
card2('summary', ring(False, [(570, False)]), ring(True, [(570, True)]), 'clip lifted: a gap', 'clip down: no gap')
# ------------------------------------------------------------- the cards
save('expl.0.0', loop(True, arrows=True) + T(400, 530, 'battery') + T(400, 306, 'bulb') + T(520, 520, 'plus', 24) + T(282, 520, 'minus', 24), 'A circuit: all the way round')
card2('expl.0.1', ring(False, [(570, False)]), ring(True, [(570, True)]), 'switch open: a gap', 'switch closed: no gap', 'The same loop, with a switch in it')
save('expl.0.2', sc(path('M-120,0 C-215,0 -215,-170 0,-170 S215,-170 120,0', w=24, col=INK) + path('M-120,0 C-215,0 -215,-170 0,-170 S215,-170 120,0', w=17, col='#ff8a5c') + batt(0, 0, 1.6), 400, 380, 1.1) + cross(400, 110, 1.3) + T(400, 300, 'foil, and no bulb') + T(160, 200, 'hot!', 34, RED) + T(640, 200, 'hot!', 34, RED), '', 'Never join the two ends like this', True)
def tap(x, y, s=1): return sc(rect(-120, -24, 150, 44, STL, 8) + path('M30,-24 C80,-24 84,10 84,50 L44,50 C44,24 40,20 20,20Z', STL, 5, INK) + rect(-42, -52, 20, 30, STL, 3) + rect(-78, -68, 92, 18, BLUE, 8) + rect(51, 52, 26, 140, '#8fc8ef', 4), x, y, s)
save('expl.1.0', tap(190, 220, 1.3) + T(200, 530, 'The tap is open.') + mini(ring(None, [(570, False)]), 580, 300, .62) + T(590, 530, 'The switch is open.'), 'Does open mean the same for both?')
card2('expl.1.1', ring(False, [(570, False)]), ring(True, [(570, True)]), 'there is a gap', 'there is no gap', 'An open switch, and a closed one')
def bridge(y, up): 
    car = lambda x: sc(rect(-44, -26, 88, 28, RED, 8) + rect(-24, -46, 48, 24, '#f2a08f', 6) + circ(-24, 4, 11, BLK) + circ(24, 4, 11, BLK), x, y - 18)
    return rect(300, y + 30, 200, 50, '#8fc8ef', 0) + rect(40, y, 270, 80, '#b08a5e', 2) + rect(490, y, 270, 80, '#b08a5e', 2) + (sc(rect(0, -10, 186, 18, '#7d5f3c', 3), 308, y + 4, 1, -58) + car(210) if up else rect(300, y - 4, 200, 18, '#7d5f3c', 3) + car(400))
save('expl.1.2', bridge(200, True) + bridge(450, False) + T(600, 150, 'up: nobody can cross') + T(600, 390, 'down: the gap is closed'))
def hair(x, y, r=130): return zoom(x, y, r, rect(x - r, y + 34, 2 * r, 60, STL, 0) + rect(x - r, y - 74, 2 * r, 60, '#b9c3d3', 0) + T(x, y - 34, 'paper clip', 25) + T(x, y + 74, 'pin', 25) + T(x, y + 20, 'air', 25, BLUE))
save('expl.2.0', mini(ring(False, [(570, False)]), 200, 310, .5) + line([(290, 268), (440, 200)], 3) + line([(290, 290), (440, 380)], 3) + hair(580, 290, 170) + T(200, 480, 'the bulb is dark'), 'Very close up, you see the gap', 'Between the clip and the pin there is only air')
save('expl.2.1', ring(True, gap=570, item=spoon(576, TY - 12, 1.15), arrows=False) + T(590, 305, 'a steel spoon'), 'Metal in the gap')
save('expl.2.2', rect(30, 90, 360, 460, '#e3f2dc', 16) + rect(410, 90, 360, 460, '#fbe2d8', 16) + T(210, 135, 'Conductors') + T(590, 135, 'Insulators') + spoon(210, 200, 1.3) + coin(130, 310, 1.1) + key(285, 310) + foil(210, 430, 1.4) + T(210, 246, 'spoon', 24) + T(130, 376, 'coin', 24) + T(285, 376, 'key', 24) + T(210, 490, 'foil', 24) + ruler(590, 200, 1.2) + rect(460, 290, 90, 44, '#f08ab0', 8) + stick(670, 312) + paper(590, 430, 1) + T(590, 254, 'plastic ruler', 24) + T(505, 376, 'eraser', 24) + T(670, 376, 'dry stick', 24) + T(590, 510, 'dry paper', 24))
save('expl.2.3', path('M60,240 L500,240 L500,360 L60,360Z', '#3a7bd0', 5, INK) + rect(60, 274, 640, 52, CU, 8) + T(270, 215, 'plastic outside', 30) + T(630, 232, 'copper inside', 30) + arrow(110, 300, 660, 300, 8, YEL) + T(400, 430, 'The electricity goes through the copper.', 27), 'A wire cut open, very much enlarged')
save('expl.3.0', sc(rect(-170, -100, 340, 200, CARD, 8) + foilw([(-240, 0), (-95, 0)], 26) + foilw([(95, 0), (240, 0)], 26) + pin(-95, 0, 26) + pin(95, 0, 26) + clip(-95, 0, rot=-28, s=2.3), 400, 330, 1.1) + T(215, 540, 'contact', 30) + arrow(240, 510, 288, 372, 5, INK, 16) + T(585, 540, 'contact', 30) + arrow(560, 510, 512, 372, 5, INK, 16) + T(300, 110, 'mover', 30) + arrow(330, 122, 380, 236, 5, INK, 16) + T(600, 170, 'body: the card', 30) + arrow(600, 180, 560, 236, 5, INK, 16))
card2('expl.3.1', ring(False, [(570, False)]), ring(True, item=psw(570, TY, False, body='#aeb8c8')), 'on card: dark', 'on metal: always lit', 'The clip is lifted both times')
save('expl.4.0', sc(THX['card'][0], 150, 270, 2) + sc(THX['pins'][0], 400, 270, 1.9) + clip(560, 270, s=2) + T(150, 420, 'thick card') + T(400, 420, 'two split pins') + T(640, 420, 'one plain clip'))
def front(x, y, s=1, clip_=True, d=True): return sc(rect(-170, -110, 340, 220, CARD, 8) + foilw([(-235, 0), (-66, 0)], 24) + foilw([(66, 0), (235, 0)], 24) + pin(-66, 0, 20) + pin(66, 0, 20) + (clip(-66, 0, rot=-35, s=1.6) if clip_ else '') + (line([(-66, 50), (66, 50)], 4) + line([(-66, 40), (-66, 60)], 4) + line([(66, 40), (66, 60)], 4) + T(0, 88, '2.5 cm', 28) if d else ''), x, y, s)
save('expl.4.1', front(400, 300, 1.35, False) + T(85, 255, 'foil strip', 26) + T(715, 255, 'foil strip', 26), 'The front of the card')
def back(x, y, ok, s=1):
    leg = lambda px, a: path(f'M{px},0 L{px + 62 * math.cos(math.radians(a)):.0f},{62 * math.sin(math.radians(a)):.0f}', w=15, col=INK) + path(f'M{px},0 L{px + 62 * math.cos(math.radians(a)):.0f},{62 * math.sin(math.radians(a)):.0f}', w=9, col=STL)
    an = ((-60, -90), (-60, 90), (60, -90), (60, 90)) if ok else ((-60, 180), (-60, 0), (60, 180), (60, 0))
    return sc(rect(-150, -100, 300, 200, CARD, 8) + ''.join(leg(p, a) for p, a in an) + dot(-60, 0, 9) + dot(60, 0, 9), x, y, s)
save('expl.4.2', back(210, 290, True, 1.1) + back(590, 290, False, 1.1) + tick(210, 460) + cross(590, 460) + T(210, 530, 'legs up and down') + T(590, 530, 'legs touch: always on'), 'The back of the card')
save('expl.4.3', ring(True, [(570, True)], lab=True) + T(570, 322, 'your switch'), 'Your switch in the loop')
card2('expl.5.0', ring(False, [(570, False)]), ring(False, [(230, False)]), 'between plus and bulb', 'between bulb and minus', 'An open switch in two places')
save('expl.5.1', rect(40, 190, 720, 200, '#f7d9bd', 30) + ''.join(arrow(90 + c * 105 + (r % 2) * 45, 230 + r * 60, 135 + c * 105 + (r % 2) * 45, 230 + r * 60, 4, BLUE, 12) + dot(90 + c * 105 + (r % 2) * 45, 230 + r * 60, 13, BLUE) for r in range(3) for c in range(6)) + dot(190, 462, 13, BLUE) + L(216, 472, 'an electron, and the way it moves', 27), 'Inside the wire, very much enlarged', 'All of them move along together')
def chain():
    b = circ(220, 320, 100, '#e9edf3') + circ(220, 320, 18, BLK) + circ(600, 320, 60, '#e9edf3') + circ(600, 320, 14, BLK)
    P = [(220 + 112 * math.cos(math.radians(a)), 320 + 112 * math.sin(math.radians(a))) for a in range(96, 265, 14)] + [(232 + k * 36, 209 + k * 4) for k in range(11)] + [(600 + 72 * math.cos(math.radians(a)), 320 + 72 * math.sin(math.radians(a))) for a in range(-82, 90, 22)] + [(588 - k * 36, 392 + k * 4) for k in range(11)]
    return b + ''.join(sc(rect(-16, -9, 32, 18, '#7d889c', 9), x, y, 1, math.degrees(math.atan2(P[(i + 1) % len(P)][1] - y, P[(i + 1) % len(P)][0] - x))) for i, (x, y) in enumerate(P))
save('expl.5.2', chain() + sc(finger(0, 0, .9), 410, 252) + T(560, 480, 'one link is held still', 27), 'A cycle chain')
save('expl.6.0', bell(210, 250, 1.6) + finger(215, 270, 1.1) + wallsw(590, 250, True, 1.5) + T(210, 530, 'works while you press') + T(590, 530, 'stays as you leave it'))
def tank(x, full): 
    wy = 210 if full else 400
    return rect(x - 130, 150, 260, 320, '#f4f8fc', 6) + rect(x - 127, wy, 254, 467 - wy, '#8fc8ef', 0) + line([(x, 150), (x, wy - 6)], 6) + circ(x, wy, 30, '#ffb347') + rect(x - 30, 118, 60, 36, CARD, 4)
save('expl.6.1', tank(210, False) + tank(590, True) + T(210, 104, 'switch', 24) + T(590, 104, 'switch', 24) + L(252, 380, 'float', 24) + L(632, 196, 'float', 24) + T(210, 516, 'water low:') + T(210, 550, 'the pump is on', 27, GRN) + T(590, 516, 'water high:') + T(590, 550, 'the pump is off', 27, RED))
def reed(y, near): return rect(190, y - 42, 420, 84, '#e4f2fb', 42) + (line([(100, y - 9), (330, y - 9), (440, y - 1)], 11, 'stroke="#7d889c"') + line([(700, y + 9), (470, y + 9), (372, y + 2)], 11, 'stroke="#7d889c"') if near else line([(100, y - 14), (440, y - 14)], 11, 'stroke="#7d889c"') + line([(700, y + 14), (372, y + 14)], 11, 'stroke="#7d889c"')) + (rect(300, y + 62, 100, 44, RED, 2) + rect(400, y + 62, 100, 44, BLUE, 2) + T(400, y + 138, 'magnet') if near else '')
save('expl.6.2', reed(160, False) + reed(390, True) + T(400, 250, 'two strips of iron, not touching'), 'A glass tube with a switch inside', 'With the magnet near, the strips touch')
def clock(x, y, h, s=1): a = math.radians(h * 30 - 90); return sc(circ(0, 0, 70, WHITE) + line([(0, 0), (40 * math.cos(a), 40 * math.sin(a))], 8) + line([(0, 0), (0, -54)], 5) + dot(0, 0, 6) + ''.join(dot(60 * math.cos(math.radians(k)), 60 * math.sin(math.radians(k)), 3) for k in range(0, 360, 30)), x, y, s)
save('expl.7.0', wallsw(180, 290, True, 1.7) + clock(180, 480, 4, .7) + wallsw(620, 290, True, 1.7) + clock(620, 480, 5, .7) + arrow(300, 300, 500, 300, 8, TEAL) + T(400, 270, 'one hour') + T(180, 150, 'at 4 o’clock') + T(620, 150, 'at 5 o’clock'), '', 'Nobody has touched it, so it is still the same')
def pats(x, n, y0=150, s=34): return ''.join(rect(x - n * (s + 4) / 2 + c * (s + 4), y0 + r * (s + 10), s, s, YEL if (r >> (n - 1 - c)) & 1 else WHITE, 4) for r in range(2 ** n) for c in range(n))
save('expl.7.1', pats(150, 1) + pats(390, 2) + pats(650, 3) + T(150, 126, '1 switch', 26) + T(390, 126, '2 switches', 26) + T(650, 126, '3 switches', 26) + T(150, 290, '2 patterns') + T(390, 370, '4 patterns') + T(650, 545, '8 patterns'), 'Yellow is on, white is off')
card2('expl.8.0', ring(False, [(430, True), (590, False)], bx=230), ring(True, [(430, True), (590, True)], bx=230), 'one open: dark', 'both closed: lit', 'Two switches in a row')
parr = head(RX, 380, -90) + head(655, TY, 180, s=.8) + head(630, TY + 62, 90, s=.8) + head(400, TY + 62, -90, s=.8) + head(330, TY, 180, s=.8) + head(LX, 350, 90) + head(230, BY, 0)
save('expl.8.1', ring(True, par=(False, True), bx=230, item=parr), 'Two switches side by side', 'The electricity goes through the lower path')
wm = rect(-90, -110, 180, 220, WHITE, 12) + rect(-90, -110, 180, 40, '#dfe4ec', 12) + circ(0, 22, 62, '#9fc4dd') + circ(0, 22, 44, '#cfe6f5') + circ(62, -90, 10, GRN)
save('expl.8.2', sc(wm, 150, 210) + foilw([(260, 200), (740, 200)]) + psw(370, 200, True, .95) + psw(590, 200, True, .95) + T(370, 275, 'door is shut', 25) + T(590, 275, 'start is pressed', 25) + T(480, 130, 'this AND that', 29, TEAL) + bell(150, 460, 1.2) + sc(path('M-34,24 C-26,10 -30,-34 0,-36 C30,-34 26,10 34,24Z', YEL, 5, INK) + circ(0, 32, 9, YEL), 150, 460, 1) + foilw([(260, 400), (740, 400)]) + foilw([(300, 400), (300, 500), (700, 500), (700, 400)]) + psw(500, 400, True, .8) + psw(500, 500, False, .8, lift=-20) + L(570, 385, 'front gate', 25) + L(570, 540, 'back door', 25) + T(480, 345, 'this OR that', 29, TEAL))
def tw(a, b, lab=True):
    """two see-saw switches: a at the bottom of the stairs, b at the top; 'r' or 'b'"""
    y = {'r': 180, 'b': 290}; on = a == b
    w = wire([(210, 235), (80, 235), (80, 490), (720, 490), (720, 235), (590, 235)]) + wire([(300, 180), (500, 180)], RED) + wire([(300, 290), (500, 290)], BLUE)
    w += ''.join(circ(x, yy, 12, c) for x in (300, 500) for yy, c in ((180, RED), (290, BLUE)))
    w += path(f'M210,235 L296,{y[a]}', w=20, col=INK) + path(f'M210,235 L296,{y[a]}', w=12, col=STL) + path(f'M590,235 L504,{y[b]}', w=20, col=INK) + path(f'M590,235 L504,{y[b]}', w=12, col=STL) + circ(210, 235, 13, STL) + circ(590, 235, 13, STL)
    w += rect(130, 450, 230, 80, '#f3e2c0', 10) + (T(245, 485, 'electricity', 25) + T(245, 514, 'of the house', 25) if lab else '') + bhold(540, 503, on, 1)
    return w + (T(190, 110, 'switch at the bottom', 26) + T(610, 110, 'switch at the top', 26) + T(400, 166, 'red wire', 24, RED) + T(400, 330, 'blue wire', 24, BLUE) if lab else '')
stairs = ''.join(rect(180 + k * 90, 470 - k * 60, 440 - k * 90 + 100, 62, '#d9b27c', 0) for k in range(5))
save('expl.9.0', stairs + wallsw(90, 380, True, .9) + wallsw(680, 140, True, .9) + wire([(130, 365), (330, 130), (635, 130)], RED) + wire([(130, 392), (338, 156), (635, 156)], BLUE) + T(110, 480, 'switch at', 25) + T(110, 510, 'the bottom', 25) + T(690, 60, 'switch at the top', 25) + T(430, 105, 'two wires in the wall', 26), '', 'Each switch touches the red wire or the blue one')
save('expl.9.1', mini(tw('r', 'r', False), 205, 200, .47) + mini(tw('b', 'b', False), 595, 200, .47) + mini(tw('r', 'b', False), 205, 450, .47) + rect(430, 535, 50, 26, '#f3e2c0', 5) + L(492, 557, 'electricity of the house', 24) + T(205, 90, 'both on red: on', 26) + T(595, 90, 'both on blue: on', 26) + T(205, 340, 'different wires: off', 26, RED) + L(430, 430, 'Follow the loop', 27) + L(430, 466, 'with your finger.', 27) + L(430, 502, 'Where is the gap?', 27))
save('expl.10.0', batt(120, 300, 1) + T(120, 360, '1 battery') + T(120, 394, '1.5 volts', 27, BLUE) + ''.join(sc(batt(0, 0, .225), 280 + (k % 10) * 36, 130 + (k // 10) * 24) for k in range(150)) + T(440, 520, '150 batteries in a row') + socket(700, 300, 1.1) + T(700, 410, 'socket') + T(700, 444, '230 volts', 27, RED), 'How hard do they push?', 'The socket pushes like 150 batteries in a row')
save('expl.10.1', ''.join(socket(x, 200, 1.1) + cross(x + 60, 120) for x in (150, 400, 650)) + finger(150, 235, .9) + sc(path('M0,0 L0,130', w=8, col='#8a93a5') + circ(0, 138, 15, RED), 376, 216) + finger(650, 235, .9) + ''.join(sc('<path class="o" d="M0,-18 C10,-4 13,3 13,9 A13,13 0 0 1 -13,9 C-13,3 -10,-4 0,-18Z" fill="#6bb7ea"/>', x, y) for x, y in ((610, 300), (700, 330), (616, 372), (700, 400))) + T(150, 480, 'no finger') + T(400, 480, 'no pin, no foil') + T(650, 480, 'no wet hands'), 'Never put anything into a socket')
def home(swl=None, swn=None, dead=False):
    """live wire red on top, neutral black below, lamp on the right; swl/swn = open switch on that wire"""
    R1 = RED; D = '#b9c0cc'
    b = wire([(60, 180), (620, 180), (620, 262)] if swl is None else [(60, 180), (255, 180)], R1, 10) + (wire([(385, 180), (620, 180), (620, 262)], D, 10) if swl is not None else '')
    b += wire([(60, 440), (620, 440), (620, 360)] if swn is None else [(385, 440), (620, 440), (620, 360)], BLK, 10) + (wire([(60, 440), (255, 440)], BLK, 10) if swn is not None else '')
    for v, y in ((swl, 180), (swn, 440)):
        if v is not None: b += rect(235, y - 62, 170, 100, WHITE, 12) + circ(270, y, 12, '#e0a33a') + circ(370, y, 12, '#e0a33a') + line([(270, y), (356, y - 44)], 9)
    return b + rect(590, 250, 60, 40, '#8a93a5', 6) + rect(596, 340, 48, 24, '#8a93a5', 4) + circ(620, 314, 44, '#ffef9a' if swl is None and swn is None else '#eef3f7') + path('M604,300 q8,20 16,0 q8,20 16,0', w=4, col='#ff7a1a' if swl is None and swn is None else '#8a8f9c')
LB = T(130, 150, 'live wire', 27, RED) + T(140, 486, 'neutral wire', 27)
save('expl.11.0', home() + LB + head(330, 180, 0, s=1.1) + head(330, 440, 180, BLK, 1.1) + T(360, 240, 'brings the push', 27, RED) + T(360, 400, 'the way back', 27) + T(725, 322, 'lamp'), 'The two wires of a lamp at home')
save('expl.11.1', home(swl=True) + LB + T(320, 260, 'switch open', 27) + tick(720, 220) + T(730, 300, 'no push', 25) + T(730, 330, 'here', 25), 'Switch on the live wire', 'The red part stops at the switch')
save('expl.11.2', home(swn=True) + LB + T(320, 520, 'switch open', 27) + warn(725, 215) + T(733, 290, 'still joined', 23, RED) + T(733, 318, 'to the live', 23, RED) + T(733, 346, 'wire!', 23, RED), 'Switch on the neutral wire', 'The lamp is dark, but red goes all the way to it', True)
def fuse(y, ok): return rect(180, y - 50, 440, 100, '#eaf4fb', 20) + rect(130, y - 56, 80, 112, STL, 8) + rect(590, y - 56, 80, 112, STL, 8) + (line([(210, y), (590, y)], 6, f'stroke="{CU}"') if ok else line([(210, y), (350, y)], 6, f'stroke="{CU}"') + line([(450, y), (590, y)], 6, f'stroke="{CU}"') + circ(352, y, 8, CU) + circ(448, y, 8, CU))
save('expl.12.0', fuse(190, True) + fuse(410, False) + T(400, 286, 'a thin wire goes through') + T(400, 506, 'melted: now there is a gap'), 'Inside a fuse')
save('expl.12.1', rect(110, 160, 580, 270, '#e9ecf2', 18) + ''.join(rect(145 + k * 106, 205, 86, 180, WHITE, 8) + rect(167 + k * 106, 225 if k != 3 else 305, 42, 64, BLK if k != 3 else RED, 6) for k in range(5)) + T(506, 480, 'this one has tripped', 27, RED) + arrow(506, 452, 506, 400, 6), 'Circuit breakers in a box')
def rcd(y, back_): return rect(330, y - 74, 150, 148, WHITE, 12) + T(405, y + 8, 'closed' if back_ == 10 else 'open', 28, GRN if back_ == 10 else RED) + arrow(150, y - 40, 320, y - 40, 9) + arrow(490, y - 40, 660, y - 40, 9) + arrow(660, y + 40, 490, y + 40, 9, BLK) + arrow(320, y + 40, 150, y + 40, 9, BLK) + T(575, y - 58, '10 parts go out', 25, RED) + T(612, y + 84, f'{back_} parts come back', 25)
save('expl.12.2', rcd(200, 10) + rcd(430, 9) + T(150, 530, 'Where is the one', 25) + T(150, 560, 'that is missing?', 25), 'A breaker that counts')
def man(x, y, top=BLUE, s=1, arm='', long=False): return sc(rect(-34, 96, 30, 130, '#4b5670', 8) + rect(4, 96, 30, 130, '#4b5670', 8) + face(0, 0, 1, top=top, long=long) + arm, x, y, s)
armr = lambda dx, dy: path(f'M40,70 L{dx},{dy}', w=23, col=INK) + path(f'M40,70 L{dx},{dy}', w=17, col=SKIN)
arml = lambda dx, dy: path(f'M-40,70 L{dx},{dy}', w=23, col=INK) + path(f'M-40,70 L{dx},{dy}', w=17, col=SKIN)
save('expl.13.0', wire([(20, 130), (180, 200)], RED, 10) + man(290, 230, BLUE, 1.2, arml(-95, -20)) + man(560, 290, '#e88a3a', .95, arml(-205, 30)) + path('M176,206 L246,314 L340,314 L370,318 L520,356', w=8, col=RED, extra='stroke-dasharray="12 9"') + cross(430, 220, 1.5) + T(110, 110, 'live wire', 26, RED))
phone = lambda x, y, s=1: sc(rect(-38, -66, 76, 132, BLK, 12) + rect(-31, -54, 62, 104, WHITE, 4) + T(0, 12, '112', 32, RED), x, y, s)
save('expl.13.1', wire([(20, 130), (100, 200)], RED, 10) + man(170, 255, BLUE, 1.1, arml(-64, -48)) + man(580, 330, '#e88a3a', .8, armr(95, 20), True) + phone(675, 335, 1) + sc(rect(-95, -32, 190, 62, WHITE, 24) + T(0, 10, 'Help!', 32, RED), 430, 150) + arrow(310, 420, 470, 420, 6, TEAL) + arrow(470, 420, 310, 420, 6, TEAL) + T(390, 400, 'stay back', 26, TEAL), '', 'Stay back, shout, and call 112')
save('expl.13.2', rect(280, 110, 260, 330, '#e9ecf2', 14) + T(410, 160, 'main switch') + rect(350, 190, 120, 200, WHITE, 10) + rect(375, 290, 70, 80, RED, 8) + arrow(320, 220, 320, 350, 8) + sc(finger(0, 0, 1.3), 560, 335, 1, -62) + T(600, 210, 'off', 34, RED), '', 'This is a job for a grown-up')
spark = lambda x, y, s=1: sc(poly([(0, -44), (10, -14), (40, -22), (18, 4), (40, 30), (8, 20), (0, 48), (-10, 18), (-40, 28), (-18, 2), (-38, -24), (-10, -14)], '#ffd34d'), x, y, s)
def cont(x, y, gap_, sp, s=1): return sc(rect(-210, -26, 200 - gap_ / 2, 52, CU, 8) + rect(10 + gap_ / 2, -26, 200 - gap_ / 2, 52, CU, 8) + (spark(0, 0, .8) if sp else ''), x, y, s)
save('expl.14.0', cont(400, 300, 20, True, 1.5) + T(400, 190, 'spark', 32, RED) + T(180, 400, 'contact') + T(620, 400, 'contact'), 'A very thin gap in a wall switch')
zigz = 'M-80,0 ' + ' '.join(f'L{-70 + k * 14},{-16 if k % 2 else 16}' for k in range(11)) + ' L80,0'
save('expl.14.1', cont(400, 200, 24, True, 1.1) + T(400, 130, 'moved slowly: the spark goes on burning') + cont(400, 430, 130, False, 1.1) + sc(path(zigz, w=7, col='#7d889c'), 590, 500) + L(690, 510, 'spring', 25) + T(400, 360, 'with a spring: wide apart at once'))
def rel(x, on):
    c = '#ff8a5c' if on else CU
    core = rect(x - 20, 300, 40, 130, '#8a93a5', 4) + ''.join(rect(x - 34, 310 + k * 18, 68, 13, c, 6) for k in range(6))
    strip = line([(x - 100, 250), (x + 96, 226 if not on else 282)], 12, 'stroke="#4b5670"')
    small = wire([(x - 34, 322), (x - 64, 322), (x - 64, 455), (x, 455)] if on else [(x - 34, 322), (x - 64, 322), (x - 64, 365)], CU, 5) + wire([(x, 455), (x + 54, 455), (x + 54, 410), (x + 34, 410)], CU, 5) + ('' if on else wire([(x - 64, 412), (x - 64, 455), (x, 455)], CU, 5) + line([(x - 64, 412), (x - 88, 372)], 6)) + batt(x, 455, .5) # the coil's own loop, with a gap while it is off
    return rect(x - 116, 236, 22, 60, CARD, 3) + small + core + strip + circ(x + 92, 302, 14, '#e0a33a') + (head(x + 50, 250, 90, s=.9) if on else '') + wire([(x + 92, 316), (x + 92, 440), (x + 192, 440), (x + 192, 192), (x + 160, 192)], BLK, 5) + batt(x + 192, 330, .62, False, -90) + bhold(x + 130, 200, on, .75) + wire([(x - 104, 236), (x - 104, 190), (x + 76, 190)], BLK, 5)
save('expl.15.0', rel(170, False) + rel(570, True) + T(190, 502, 'a gap: no electricity') + T(190, 532, 'in the coil') + T(580, 502, 'electricity in the coil:') + T(580, 532, 'the strip is pulled down') + T(72, 345, 'coil', 25) + T(472, 345, 'coil', 25), 'The coil of a relay moves the switch')
core = rect(380, 312, 40, 130, '#8a93a5', 4) + ''.join(rect(366, 322 + k * 18, 68, 13, '#ff8a5c', 6) for k in range(6))
save('expl.15.1', wire([(366, 330), (60, 330), (60, 480), (335, 480), (335, 424), (366, 424)], CU, 7) + batt(190, 480, .9) + bell(190, 330, .8, True) + finger(190, 318, 1, 180) + core + wire([(335, 240), (335, 170), (730, 170), (730, 480), (500, 480), (500, 320)], RED, 9) + rect(324, 236, 22, 60, CARD, 3) + line([(335, 258), (506, 292)], 12, 'stroke="#4b5670"') + head(400, 262, 90, s=.9) + circ(500, 310, 14, '#e0a33a') + batt(620, 480, 1.3) + bhold(600, 182, True, 1) + T(190, 400, 'button, pressed', 25) + T(318, 385, 'coil', 25) + L(525, 290, 'the strip', 25) + T(190, 550, 'small loop', 29, TEAL) + T(620, 550, 'big loop', 29, TEAL))
save('expl.16.0', foilw([(40, 280), (360, 280)]) + psw(200, 280, True, 1.3) + finger(215, 300, 1) + T(200, 170, 'your switch') + wire([(450, 280), (760, 280)], BLK, 9) + rect(520, 220, 170, 110, '#4b5670', 10) + T(605, 285, 'silicon', 27, WHITE) + wire([(605, 440), (605, 332)], BLUE, 7) + arrow(605, 440, 605, 350, 6, BLUE) + T(605, 474, 'small signal', 27, BLUE) + T(605, 170, 'a transistor'), '', 'A small signal does the job of your finger')
save('expl.16.1', finger(190, 210, 2.1) + rect(168, 190, 46, 34, BLK, 3) + zoom(530, 290, 190, ''.join(rect(350 + c * 40, 110 + r * 40, 28, 28, '#5a8fd0', 4) for r in range(10) for c in range(10))) + line([(214, 192), (400, 150)], 3) + line([(214, 222), (380, 405)], 3) + T(190, 150, 'phone chip') + T(530, 530, 'each square: one transistor'), 'Crores of switches on a fingertip')
save('expl.17.0', ring(True, [(430, True), (600, True)], bx=230) + T(430, 325, 'raining', 26) + T(600, 325, 'going out', 26) + T(230, 300, 'umbrella', 26), 'It is raining AND you are going out')
save('expl.17.1', ring(True, par=(True, False), bx=230) + L(590, 220, 'the bell', 26) + T(515, 430, 'a cat', 25) + T(230, 300, 'bark!', 26), 'The bell rings OR a cat walks by')
def fridge(x, shut): return rect(x - 90, 130, 180, 320, '#f4f8fc', 10) + ('' if shut else rect(x - 74, 148, 148, 284, '#fff6c8', 4) + circ(x, 190, 20, YEL) + line([(x - 74, 290), (x + 74, 290)], 4) + line([(x - 74, 360), (x + 74, 360)], 4) + circ(x + 82, 240, 9, RED) + poly([(x + 92, 130), (x + 170, 170), (x + 170, 480), (x + 92, 450)], '#dfe8f0')) + (rect(x + 50, 230, 14, 100, STL, 4) if shut else '')
save('expl.17.2', fridge(190, True) + fridge(560, False) + T(190, 500, 'switch pressed:') + T(190, 534, 'light off', 27, RED) + T(560, 520, 'switch NOT pressed:') + T(560, 554, 'light on', 27, GRN) + arrow(700, 90, 652, 228, 5) + T(690, 80, 'the switch', 25))
def swr(y, pat, x0=190, dx=140): return ''.join(wallsw(x0 + k * dx, y, c == '1', .95) + T(x0 + k * dx, y - 78, n, 34) + rect(x0 + k * dx - 42, y + 74, 84, 40, YEL if c == '1' else WHITE, 6) + T(x0 + k * dx, y + 103, 'on' if c == '1' else 'off', 25) for k, (c, n) in enumerate(zip(pat, '8421')))
save('expl.18.0', swr(260, '0101') + T(400, 470, '4 + 1 = 5', 48, TEAL), 'Each switch has its own number')
save('expl.18.1', ''.join((T(90 if r < 4 else 490, 205 + (r % 4) * 92, str(r), 38) + ''.join(rect((150 if r < 4 else 550) + c * 66, 170 + (r % 4) * 92, 52, 52, YEL if (r >> (2 - c)) & 1 else WHITE, 6) for c in range(3))) for r in range(8)) + ''.join(T(x + c * 66 + 26, 150, n, 28) for x in (150, 550) for c, n in enumerate('421')), 'The numbers from 0 to 7')
def dna(x0, x1, y, amp=34, wl_=150, gene=None):
    P = lambda ph: [(x, y + amp * math.sin(2 * math.pi * (x - x0) / wl_ + ph)) for x in range(x0, x1 + 1, 6)]
    A, C_ = P(0), P(math.pi); b = ''
    for i in range(2, len(A) - 1, 4): b += line([A[i], C_[i]], 5, f'stroke="{["#f0a020", "#3f9b52", "#d23c2a", "#2f6fb5"][i // 4 % 4]}"')
    g_ = lambda Q, c: line(Q, 9, f'stroke="{c}"')
    b += g_(A, '#6b5bb5') + g_(C_, '#6b5bb5')
    if gene: b = f'<rect x="{gene[0]}" y="{y-58}" width="{gene[1]-gene[0]}" height="116" rx="14" fill="#ffd9a0"/>' + b
    return b
prot = lambda x, y, s=1: sc(path('M-60,20 C-80,-30 -40,-60 -10,-44 C10,-72 62,-50 56,-10 C76,20 44,48 10,40 C-20,56 -52,48 -60,20Z', '#a070cc', 5, INK), x, y, s)
sugar = lambda x, y, s=1: sc(''.join(poly([(a + 24 * math.cos(math.radians(k)), 24 * math.sin(math.radians(k))) for k in range(0, 360, 60)], WHITE) for a in (-25, 25)), x, y, s)
save('expl.19.0', dna(40, 760, 330, gene=(420, 740)) + prot(310, 300, 1.25) + T(310, 190, 'protein', 28) + T(580, 250, 'the gene', 28) + T(580, 440, 'off: nobody can read it', 27, RED))
save('expl.19.1', dna(40, 760, 400, gene=(420, 740)) + prot(230, 190, 1.25) + sugar(240, 120, .9) + T(400, 125, 'milk sugar', 27) + T(110, 270, 'protein', 27) + arrow(290, 340, 262, 270, 7) + T(580, 320, 'the gene', 28) + sc(el(0, 0, 54, 36, '#7cc4a8'), 480, 400) + arrow(545, 400, 690, 400, 7, GRN) + T(580, 510, 'on: the gene is being read', 27, GRN))
save('expl.20.0', path('M150,520 L150,440 C120,300 400,420 560,150', w=26, col=INK) + path('M150,520 L150,440 C120,300 400,420 560,150', w=18, col='#c9b4ea') + ''.join(rect(x - 7, y - 17, 14, 34, '#f0a020', 4) for x, y in ((148, 440), (180, 384), (250, 364), (330, 350), (410, 310), (480, 246), (530, 190))) + circ(585, 120, 50, '#b497e0') + circ(585, 120, 18, '#6b4fa0') + L(180, 510, 'from the toe', 28) + T(690, 200, 'to the back', 27) + L(440, 420, 'the long thread', 27) + L(440, 460, 'and its small gates', 27, '#b36b00'), 'A nerve cell')
def nerve(y, k): 
    b = rect(70, y - 34, 660, 68, '#e8dcfa', 8)
    for i in range(7): 
        x = 130 + i * 90; o = i == k
        b += (rect(x - 22, y - 46, 14, 26, '#f0a020', 3) + rect(x + 8, y - 46, 14, 26, '#f0a020', 3) + arrow(x, y - 74, x, y + 10, 5, RED, 14) if o else rect(x - 15, y - 44, 30, 22, '#f0a020', 3))
    return b
save('expl.20.1', nerve(170, 1) + nerve(320, 3) + nerve(470, 5) + T(400, 560, 'The open gate runs along the thread.', 27, TEAL), 'One piece of the thread, three moments')
def trap(x, y, shut, s=1, fly=False):
    teeth = lambda sx: ''.join(line([(sx * (40 + k * 18), -70 - k * 10), (sx * (26 + k * 20), -104 - k * 10)], 5, 'stroke="#3f7f3a"') for k in range(6))
    if shut: return sc(path('M0,60 C-60,40 -74,-60 -10,-110 L10,-110 C74,-60 60,40 0,60Z', '#6fae4a', 5, INK) + line([(0, 50), (0, -100)], 5) + ''.join(line([(-10 + (k % 2) * 20, -108), (14 - (k % 2) * 28, -140 + k * 5)], 5, 'stroke="#3f7f3a"') for k in range(5)) + path('M0,60 L0,120', w=12, col='#3f7f3a'), x, y, s)
    return sc(path('M0,60 C-40,60 -150,-10 -150,-110 C-90,-90 -20,-30 0,60Z', '#e2735e', 5, INK) + path('M0,60 C40,60 150,-10 150,-110 C90,-90 20,-30 0,60Z', '#e2735e', 5, INK) + ''.join(line([(sx * a, c), (sx * (a - 16), c - 34)], 4) for sx in (-1, 1) for a, c in ((110, -60), (86, -36), (64, -8))) + path('M0,60 L0,120', w=12, col='#3f7f3a') + (sc(el(0, 0, 20, 13, '#3b3f55') + el(-8, -14, 16, 8, '#cfe6f5', -25) + el(10, -14, 16, 8, '#cfe6f5', 25), 76, -84) if fly else ''), x, y, s)
save('expl.21.0', trap(400, 340, False, 1.7, True) + L(450, 165, 'fly', 28) + T(150, 420, 'fine hairs', 28) + arrow(190, 392, 268, 282, 5), 'The leaf of a Venus flytrap')
save('expl.21.1', trap(130, 300, False, .72) + trap(400, 300, True, .8) + trap(670, 300, False, .72) + T(130, 440, 'one touch') + T(400, 440, 'two touches,') + T(400, 472, '10 seconds apart') + T(670, 440, 'two touches,') + T(670, 472, '60 seconds apart') + T(130, 530, 'stays open', 28, TEAL) + T(400, 530, 'shuts', 28, RED) + T(670, 530, 'stays open', 28, TEAL))
stair = lambda x, y, n=5, w=58, h=52: poly([(x, y)] + [p for k in range(n) for p in ((x + k * w, y - (k + 1) * h), (x + (k + 1) * w, y - (k + 1) * h))] + [(x + n * w, y)], '#d9b27c')
save('expl.22.0', stair(60, 440) + poly([(450, 440), (740, 440), (740, 180)], '#d9b27c') + circ(205, 264, 20, RED) + circ(590, 294, 20, RED) + T(205, 500, 'steps') + T(595, 500, 'smooth'))
pix = ''.join(f'<rect x="{390 + c * 48}" y="{110 + r * 48}" width="47" height="47" fill="{["#5fae4a", "#7cc35e", "#4b9440", "#8fd06f", "#68b552"][(c * 3 + r * 7 + c * r) % 5]}"/>' for r in range(8) for c in range(8))
save('expl.22.1', rect(50, 170, 230, 280, WHITE, 6) + rect(64, 184, 202, 252, '#dff0f8', 2) + path('M165,410 C60,340 100,220 165,200 C230,220 270,340 165,410Z', '#5fae4a', 5, INK) + line([(165, 410), (165, 220)], 4) + zoom(570, 300, 180, pix) + line([(200, 270), (420, 200)], 3) + line([(200, 300), (430, 410)], 3) + T(165, 500, 'a photo') + T(570, 530, 'the same photo, very close'))
save('expl.23.0', foilw([(40, 300), (250, 300)], 60) + foilw([(550, 300), (760, 300)], 60) + dots2([(50, 290), (240, 290)], 26, 8) + dots2([(60, 312), (240, 312)], 30, 8) + dots2([(560, 290), (750, 290)], 26, 8) + dots2([(570, 312), (750, 312)], 30, 8) + pin(262, 300, 30) + pin(538, 300, 30) + clip(262, 300, rot=-32, s=3.1) + T(140, 400, 'foil') + T(660, 400, 'foil') + T(400, 340, 'gap', 30, RED) + dot(290, 470, 10, BLUE) + L(310, 480, 'electrons, waiting', 27), 'The switch is open')
save('expl.23.1', circ(290, 190, 34, BLUE) + circ(510, 190, 34, BLUE) + arrow(240, 190, 120, 190, 9) + arrow(560, 190, 680, 190, 9) + T(400, 280, 'the same kind: they push each other away', 27) + circ(200, 420, 34, BLUE) + circ(600, 420, 34, RED) + arrow(250, 420, 360, 420, 9) + arrow(550, 420, 440, 420, 9) + T(400, 510, 'different kinds: they pull each other', 27))
# ------------------------------------------------------------- experiment 1
save('setup.e1.0', front(205, 290, .78) + back(600, 290, True, .95) + T(205, 440, 'front') + T(600, 440, 'back: legs up and down'))
save('setup.e1.1', ring(None, [(570, False)], lab=True), 'The switch is between plus and the bulb')
save('setup.e1.2', ring(None, [(230, False)], lab=True), 'The switch is between the bulb and minus')
save('setup.e1.3', ring(None, [(430, False), (590, False)], bx=230) + T(430, 325, 'switch 1', 25) + T(590, 325, 'switch 2', 25), 'In a row: one path')
save('setup.e1.4', ring(None, par=(False, False), bx=230) + L(590, 208, 'switch 1', 25) + T(515, 430, 'switch 2', 25), 'Side by side: two paths')
def simple(par, x, y, s): return sc(wire([(-150, 0), (-150, 130), (150, 130), (150, 0), (-150, 0)], BLK, 4) + batt(0, 130, .8) + circ(-95, 0, 24, WHITE) + line([(-112, -17), (-78, 17)], 4) + line([(-112, 17), (-78, -17)], 4) + ((rect(-36, -14, 64, 28, CREAM, 0) + rect(62, -14, 64, 28, CREAM, 0)).replace('class="o"', '') + ''.join(dot(a, 0, 7) + dot(a + 52, 0, 7) + line([(a, 0), (a + 46, -24)], 5) for a in (-30, 68)) if not par else wire([(-20, 0), (-20, 60), (110, 60), (110, 0)], BLK, 4) + ''.join(rect(14, yy - 12, 62, 24, WHITE, 0).replace('class="o"', '') + dot(18, yy, 7) + dot(72, yy, 7) + line([(18, yy), (64, yy - 24)], 5) for yy in (0, 60))), x, y, s)
note2 = rect(40, 80, 340, 440, WHITE, 8) + rect(420, 80, 340, 440, WHITE, 8)
save('setup.e1.5', note2 + simple(False, 210, 220, .9).replace(CREAM, WHITE) + simple(True, 590, 220, .9) + T(210, 130, 'in a row') + T(590, 130, 'side by side') + ''.join(line([(x, y), (x + 280, y)], 3, 'stroke="#9fb2c8"') for x in (70, 450) for y in (460, 500)) + T(210, 440, 'The bulb lights when', 24) + T(590, 440, 'The bulb lights when', 24) + ''.join(T(x, y, s, 23, TEAL) for x, y, s in ((125, 185, 'bulb'), (262, 185, 'open switches'), (210, 385, 'battery'), (505, 185, 'bulb'), (630, 185, 'open switches'), (590, 385, 'battery'))))
# ------------------------------------------------------------- experiment 2
save('setup.e2.0', ring(False, gap=570, lab=True) + T(570, 225, 'gap', 30, RED) + T(570, 300, 'two free ends', 25), 'Your tester')
IT8 = [(spoon(0, 0, 1), 'spoon'), (coin(0, 0), 'coin'), (clip(-40, 0), 'paper clip'), (ruler(0, 0, .85), 'ruler'), (rect(-42, -20, 84, 40, '#f08ab0', 8), 'eraser'), (stick(0, 0), 'stick'), (paper(0, 0, .9), 'paper'), (pencil(0, 0), 'pencil')]
save('setup.e2.1', ''.join(sc(f, 115 + i % 4 * 190, 190 + i // 4 * 200, 1.05) + T(115 + i % 4 * 190, 260 + i // 4 * 200, n, 25) for i, (f, n) in enumerate(IT8)) + q(400, 540, 90), 'Which of these will light the bulb?')
save('setup.e2.2', ring(None, gap=570, item=rect(500, TY - 24, 140, 44, '#c9b4ea', 8) + foilw([(470, TY - 24), (538, TY - 24)]) + foilw([(602, TY - 24), (672, TY - 24)]) + T(570, 170, '1 cm', 26) + line([(540, 190), (600, 190)], 4)) + T(570, 310, 'the thing you test', 25), 'Press both foil ends on the thing')
save('setup.e2.3', ''.join(f'<ellipse cx="{x}" cy="300" rx="165" ry="130" fill="#fffdf5" stroke="{TEAL}" stroke-width="6" stroke-dasharray="14 10"/>' for x in (210, 590)) + T(210, 500, 'the bulb was lit') + T(590, 500, 'the bulb was dark') + q(210, 325, 70) + q(590, 325, 70), 'Two piles')
things('e2', th('bat', 'bul', 'foil', 'tape') + [(f, 'steel ' * (n == 'spoon') + n) for f, n in IT8])
# ------------------------------------------------------------- activities
pl = lambda x, top, l: face(x, 220, 1.5, top=top, long=l)
save('setup.a1.0', wire([(200, 430), (600, 430)], RED) + wire([(200, 490), (600, 490)], BLUE) + pl(130, '#e88a3a', True) + pl(670, GRN, False) + card_(90, 460, RED, .9, -8) + card_(175, 460, BLUE, .9, 8) + card_(625, 460, RED, .9, -8) + card_(710, 460, BLUE, .9, 8) + T(130, 130, 'bottom switch') + T(670, 130, 'top switch') + T(400, 400, 'red wire', 25, RED) + T(400, 540, 'blue wire', 25, BLUE), 'You are the two switches')
save('setup.a1.1', card_(190, 300, RED, 1.5) + card_(380, 300, RED, 1.5) + path('M330,190 C360,130 440,130 470,190', w=7, col=INK) + line([(455, 168), (471, 192), (486, 166)], 7) + card_(480, 320, BLUE, 1.5, 8) + bhold(680, 360, False, 1.2) + q(680, 170, 80) + T(190, 440, 'bottom') + T(430, 460, 'top') + T(680, 440, 'the lamp'), 'One of you flips')
save('setup.a1.2', bhold(120, 330, False, 1.1) + T(120, 390, 'off') + ''.join(sc(path('M-24,10 C-20,-30 20,-30 24,6', w=7, col=TEAL) + line([(10, -4), (25, 9), (36, -9)], 7, f'stroke="{TEAL}"'), 235 + k * 72, 280) + T(235 + k * 72, 340, str(k + 1), 28) for k in range(6)) + bhold(700, 330, False, 1.1) + q(700, 160, 80) + T(400, 210, '6 flips', 32, TEAL), 'Can you say it without looking?')
save('setup.a1.3', card_(180, 300, RED, 1.6) + rect(330, 205, 145, 190, '#8a93a5', 10) + q(402, 325, 80).replace(RED, WHITE) + bhold(650, 380, False, 1.3) + q(650, 170, 80) + T(180, 450, 'your card') + T(402, 450, 'hidden') + T(650, 450, 'the lamp'))
things('a1', [(card_(-28, 0, RED, .6, -8) + card_(28, 0, RED, .6, 8), 'two red cards'), (card_(-28, 0, BLUE, .6, -8) + card_(28, 0, BLUE, .6, 8), 'two blue cards'), (note(0, 0), 'pencil and paper')])
save('setup.a2.0', torch(170, 250, .8) + bell(430, 250, 1.3) + wallsw(660, 250, True, 1.4) + T(170, 400, 'torch') + T(430, 400, 'doorbell') + T(660, 400, 'room light'), 'All of these are switches')
cols = [60, 245, 400, 590, 745]
save('setup.a2.1', rect(60, 110, 685, 410, WHITE, 6) + ''.join(line([(x, 110), (x, 520)], 3) for x in cols[1:4]) + ''.join(line([(60, y), (745, y)], 3) for y in (190, 272, 354, 436)) + T(152, 160, 'switch') + T(322, 160, 'where') + T(495, 160, 'what it does', 25) + T(667, 142, 'springs back', 22) + T(667, 170, 'or stays', 22) + T(152, 242, 'wall switch', 24) + T(322, 242, 'bedroom', 24) + T(495, 242, 'room light', 24) + q(667, 250, 44), 'Your list')
save('setup.a2.2', bell(230, 220, 1.6) + finger(235, 250, 1.3) + wallsw(570, 220, True, 1.5) + finger(572, 250, 1.3) + q(400, 260, 90), '', 'Press it and let go. What does it do?')
things('a2', [(note(0, 0), 'pencil and paper'), (face(0, -48, .9, long=True, top=GRN), 'a grown-up')])
def tcut(x, y, s=1, sw=True, b2=True, lab=False):
    b = path('M-300,-70 L150,-70 L220,-110 L270,-110 L270,110 L220,110 L150,70 L-300,70Z', '#eef1f6', 8, '#5d6a80') + batt(-170, 10, 1.3) + batt(30, 10, 1.3) + path('M-292,10 ' + ' '.join(f'L{-288 + k * 5},{-14 if k % 2 else 34}' for k in range(5)) + ' L-266,10', w=6, col='#7d889c')
    b += line([(-292, 10), (-292, -50), (-110, -50)], 7, f'stroke="{CU}"') + line([(-20, -50), (172, -50), (172, -4)], 7, f'stroke="{CU}"') + line([(-110, -50), (-34, -66)], 9, f'stroke="{CU}"') + rect(-96, -94, 66, 24, RED, 6)
    return sc(b + sc(bulb(0, 0, False), 132, 10, .78, 90), x, y, s)
save('setup.a3.0', torch2(330, 250, False, 1.5) + q(640, 290, 110), 'What is inside?')
save('setup.a3.1', poly([(520, 180), (600, 150), (700, 150), (700, 390), (600, 390), (520, 360)], '#aab6c8') + sc(bulb(0, 0, False), 560, 270, .9, 90) + batt(250, 270, 1) + batt(415, 270, 1) + rect(50, 190, 60, 160, '#aab6c8', 8) + path('M110,270 ' + ' '.join(f'L{114 + k * 7},{240 if k % 2 else 300}' for k in range(7)) + ' L160,270', w=7, col='#7d889c'), 'The parts of a torch')
save('setup.a3.2', tcut(410, 300, 1.25) + rect(262, 212, 134, 42, WHITE, 8) + q(329, 250, 46) + T(310, 165, 'switch', 26) + T(480, 165, 'metal strip', 26) + line([(490, 176), (500, 232)], 3) + T(75, 440, 'spring', 26) + line([(70, 412), (60, 335)], 3) + T(329, 470, 'What is under the switch?', 27), 'A torch cut open', 'Start at the bump next to the bulb')
save('setup.a3.3', tcut(210, 290, .62) + mini(ring(False, [(570, False)]), 600, 290, .5) + T(210, 440, 'a torch') + T(600, 440, 'a paper clip switch'), 'What is the same?')
things('a3', [(torch(0, 0, .42), 'torch with AA batteries'), (note(0, 0), 'pencil and paper')])
save('setup.a4.0', cups(250, '0000', 1.2) + q(400, 500, 80), 'All four are upside down')
save('setup.a4.1', cups(250, '0101', 1.2) + T(400, 480, '4 + 1 = 5', 46, TEAL), 'The 4 and the 1 are standing up')
save('setup.a4.2', ''.join(T(90, 165 + k * 160, n, 46) + cups(150 + k * 160, p, .8, False, 230, 140) for k, (n, p) in enumerate((('2', '0010'), ('3', '0011')))) + T(90, 485, '4', 46) + q(440, 500, 90) + ''.join(T(230 + k * 140, 88, n, 28) for k, n in enumerate('8421')), '')
save('setup.a4.3', ''.join(cup(140 + k * 110, 190, k % 2 == 1, .9) for k in range(4)) + T(660, 200, '16 patterns', 32) + ''.join(cup(140 + k * 110, 400, k % 2 == 1, .9) for k in range(5)) + q(690, 425, 90) + T(310, 290, '4 cups') + T(360, 500, '5 cups'))
things('a4', [(''.join(cup(-60 + k * 40, 0, True, .5) for k in range(4)), 'four paper cups'), (''.join(rect(-66 + k * 34, -16, 30, 32, WHITE, 3) + T(-51 + k * 34, 10, n, 25) for k, n in enumerate('8421')), 'four pieces of paper'), (note(0, 0), 'pencil and paper')])
# ------------------------------------------------------------- project, challenge, game
def peg(x, y, tab, s=1): return sc((rect(118, -20, 120, 16, CARD, 2) if tab else '') + sc(rect(-160, -32, 330, 24, '#d9b27c', 6) + line([(70, -5), (168, -5)], 7, f'stroke="#98a2b5"'), 0, 0 if tab else 8, 1, 0) + sc(rect(-160, 8, 330, 24, '#d9b27c', 6) + line([(70, 5), (168, 5)], 7, f'stroke="#98a2b5"'), 0, -22 if tab else -12) + circ(0, -12 if tab else 0, 24, 'none') + ''.join(f'<circle cx="0" cy="{-12 if tab else 0}" r="{r}" fill="none" stroke="#7d889c" stroke-width="5"/>' for r in (14, 24)), x, y, s)
jaw = lambda k: poly([(130, 210 + k * 78), (130, 210 + k * 50), (300, 210 + k * 14), (470, 210 + k * 13), (470, 210 + k * 40), (300, 210 + k * 42)], '#d9b27c')
save('setup.p1.0', jaw(-1) + jaw(1) + ''.join(f'<circle cx="300" cy="210" r="{k}" fill="none" stroke="#7d889c" stroke-width="5"/>' for k in (16, 28)) + foilw([(385, 202), (486, 202), (486, 120), (700, 120), (700, 490), (500, 490)], 7) + foilw([(385, 218), (530, 218), (530, 310), (90, 310), (90, 490), (500, 490)], 7) + rect(400, 205, 166, 10, CARD, 1) + hold(520, 490) + bhold(230, 503, False, 1) + L(574, 220, 'card tab', 26) + T(300, 115, 'clothes peg', 26) + L(510, 165, 'one foil', 25) + L(548, 285, 'the other', 25) + L(548, 312, 'foil', 25) + T(230, 548, 'bulb', 25) + T(520, 560, 'battery', 25), 'A peg with foil in its jaws')
def boxd(x, y, n=1, s=1):
    b = rect(-190, -130, 380, 260, '#d98d5f', 6)
    for k in range(n):
        dx = -95 + k * 190 if n > 1 else 0
        b += rect(dx - 62, -90, 124, 180, '#8a5233', 2) + poly([(dx + 62, -90), (dx + 118, -60), (dx + 118, 120), (dx + 62, 90)], '#e7a679')
    return sc(b, x, y, s)
save('setup.p1.1', sc(rect(-300, -190, 440, 380, '#d98d5f', 6) + rect(-270, -160, 380, 320, '#8a5233', 2) + poly([(140, -160), (290, -110), (290, 200), (140, 150)], '#e7a679'), 350, 320) + peg(300, 300, True, .8) + path('M488,290 Q540,320 590,310', w=5, col='#b05aa0') + dot(590, 310, 8) + T(290, 230, 'peg', 26, WHITE) + L(650, 300, 'thread,', 25) + L(650, 330, 'taped to', 25) + L(650, 360, 'the door', 25) + T(420, 380, 'card tab', 25, WHITE), 'The door pulls the thread')
save('setup.p1.2', boxd(260, 280, 2, 1.1) + peg(140, 280, True, .3) + peg(350, 280, True, .3) + T(150, 470, 'door 1') + T(365, 470, 'door 2') + bhold(640, 260, False, 1.1) + hold(640, 380, .9) + q(540, 200, 80) + T(400, 545, 'In a row or side by side?', 30, TEAL), 'Two doors, two pegs')
things('p1', [(peg(-10, 0, False, .36), 'two clothes pegs'), (foil(0, -16, .9) + foil(6, 10, .9), 'foil strips'), (batt(0, 0, .85), 'AA battery'), (bhold(0, 34, False, .62), 'bulb in a holder'), (sbox(0, 0), 'cardboard box'), (rect(-50, -18, 42, 64, CARD, 3) + rect(10, -18, 42, 64, CARD, 3), 'two card tabs'), (string(0, 0), 'thread'), (tape(-8, 0), 'sticky tape'), (note(0, 0), 'pencil and paper')])
elbow = lambda x, y, s=1: sc(path('M-70,-90 L0,0 L80,-80', w=42, col=INK) + path('M-70,-90 L0,0 L80,-80', w=34, col=SKIN), x, y, s)
palm = lambda x, y, s=1: sc(rect(-40, -10, 80, 70, SKIN, 20) + ''.join(rect(-40 + k * 21, -70, 18, 76, SKIN, 9) for k in range(4)) + sc(rect(0, -9, 52, 20, SKIN, 9), 34, 30, 1, -40), x, y, s)
foot = lambda x, y, s=1: sc(path('M-50,-80 L-50,10 C-50,34 -30,40 0,40 L90,40 C112,40 108,10 84,6 L0,-10 L0,-80Z', SKIN, 5, INK), x, y, s)
save('setup.ch1.0', mini(ring(False, gap=570), 400, 220, .55) + palm(150, 470, .9) + elbow(400, 490, .9) + foot(640, 470, .9) + T(150, 560, 'palm', 26) + T(400, 560, 'elbow', 26) + T(660, 560, 'foot', 26), 'Could these close the gap?')
def slab(y, c, holes=False, fo=None): return poly([(200, y), (600, y), (680, y - 70), (280, y - 70)], c) + (''.join(el(200 + 400 * u + 80 * v, y - 70 * v, 36, 8, CREAM) for u, v in ((.27, .24), (.73, .24), (.5, .5), (.27, .76), (.73, .76))) if holes else '') + (poly([(240, y - 8), (590, y - 8), (640, y - 60), (300, y - 60)], FO) if fo == 'up' else '') + (line([(204, y + 8), (600, y + 8)], 9, 'stroke="#98a2b5"') if fo == 'down' else '')
save('setup.ch1.1', slab(190, CARD, fo='down') + slab(330, '#d8ae74', True) + slab(470, CARD, fo='up') + L(30, 200, 'foil facing', 24) + L(30, 228, 'down', 24) + L(30, 330, 'holes', 24) + L(30, 460, 'foil facing', 24) + L(30, 488, 'up', 24), 'Three layers, drawn apart')
pad = lambda x, y, s=1: sc(rect(-120, -30, 240, 16, CARD, 3) + rect(-120, -14, 240, 14, '#d8ae74', 2) + rect(-120, 0, 240, 16, CARD, 3), x, y, s)
save('setup.ch1.2', foilw([(290, 402), (90, 402), (90, 510), (700, 510), (700, 402), (510, 402)]) + pad(400, 410) + hold(300, 510, .9) + sc(bhold(0, 0, False, .75), 560, 520) + q(630, 470, 56) + palm(200, 220, .85) + elbow(400, 260, .85) + foot(600, 220, .85) + arrow(400, 290, 400, 360, 7, TEAL), 'Press it gently. Then shake it.')
save('setup.ch1.3', sc(rect(-110, -8, 220, 16, CARD, 4) + poly([(0, 8), (26, 50), (-26, 50)], '#f0b429'), 140, 250, 1, -10) + T(140, 360, 'a see-saw') + peg(390, 250, True, .55) + T(410, 360, 'a tab you pull') + arrow(520, 244, 560, 244, 6, TEAL) + rect(620, 290, 130, 14, CARD, 3) + sc(rect(0, -7, 130, 12, WHITE, 3), 620, 290, 1, -35) + arrow(600, 170, 680, 220, 6, TEAL, 16) + T(680, 360, 'a flap') + T(680, 392, 'you blow on'), 'Other ideas for a switch')
save('setup.ch1.4', rect(120, 80, 560, 450, WHITE, 8) + rect(160, 120, 200, 180, '#fffdf5', 4) + T(260, 220, 'your', 27) + T(260, 252, 'drawing', 27) + L(400, 160, 'Who is it for?', 27) + L(400, 250, 'What is good?', 27) + L(160, 380, 'What is not so good yet?', 27) + L(160, 460, 'What would you test next?', 27) + ''.join(line([(x, y), (640, y)], 3, 'stroke="#9fb2c8"') for x, y in ((400, 200), (400, 290), (160, 420), (160, 500))))
things('ch1', [(batt(0, 0, .85), 'AA battery'), (bhold(0, 34, False, .62), 'bulb in a holder'), (rect(-62, -34, 64, 64, FO, 2) + rect(12, -34, 64, 64, FO, 2), 'two foil squares'), (foil(0, -16, .9) + foil(6, 10, .9), 'foil strips'), (rect(-62, -34, 64, 64, CARD, 2) + rect(12, -34, 64, 64, CARD, 2), 'two thin cards'), (rect(-36, -36, 72, 72, '#b98a50', 2), 'one thick card'), (tape(-8, 0), 'sticky tape'), (pencil(0, -14, .8, False) + ruler(0, 18, .7), 'pencil and ruler'), (scis(0, 0), 'scissors')])
save('setup.g1.0', ''.join(rect(140 + k * 4, 190 - k * 4, 190, 250, '#5b6fb5', 10) for k in range(5)) + T(250, 320, 'Lit or', 32, WHITE) + T(250, 360, 'dark?', 32, WHITE) + page(450, 150, 240, 300) + T(570, 184, 'points', 26) + pencil(600, 490, 1.2, False))
thumb = lambda x, y, up: sc(rect(-34, -20, 70, 64, SKIN, 14) + rect(-30, -74, 24, 66, SKIN, 11) + ''.join(line([(-4, -4 + k * 16), (34, -4 + k * 16)], 3) for k in range(3)), x, y, 1, 0 if up else 180)
save('setup.g1.1', face(400, 190, 1.2, top=GRN) + rect(345, 300, 110, 80, WHITE, 6) + T(400, 350, 'card', 26) + face(140, 220, 1.2, long=False, top=BLUE) + face(660, 220, 1.2) + thumb(140, 440, True) + thumb(660, 420, False) + T(140, 540, 'up: lit') + T(660, 540, 'down: dark'), 'Everybody at the same time')
save('setup.g1.2', mini(ring(False, [(430, False), (590, False)], bx=230), 205, 290, .52) + mini(ring(False, par=(False, False), bx=230), 595, 290, .52) + T(205, 455, 'in a row: one path') + T(595, 455, 'side by side: two paths', 26))
things('g1', [(''.join(rect(-50 + k * 5, -40 - k * 3, 62, 82, '#5b6fb5', 6) for k in range(4)), '12 cards'), (page(-38, -46, 76, 96), 'score sheet'), (pencil(0, 0, 1, False), 'pencil')])
# ------------------------------------------------------------- flashcards
save('term.1', loop(True, arrows=True)); save('term.7', ring(True, [(570, True)])); save('term.8', ring(False, [(570, False)])); save('term.9', hair(400, 300, 230))
def eloop():
    P = [(LX, BY), (LX, TY), (RX, TY), (RX, BY), (LX, BY)]; d = 'M' + ' L'.join(f'{x},{y}' for x, y in P) + 'Z'
    return path(d, w=36, col=INK) + path(d, w=28, col='#f7d9bd') + dots2(P, 32, 8) + hold(400, BY) + bhold(400, TY + 13, True, 1.15) + arrow(60, 400, 60, 300, 6, BLUE) + arrow(200, 205, 310, 205, 6, BLUE) + arrow(500, 205, 610, 205, 6, BLUE) + arrow(742, 300, 742, 400, 6, BLUE)
save('term.6', eloop() + dot(240, 545, 10, BLUE) + L(262, 555, 'electrons, all moving along', 27))
save('term.10', ring(True, gap=570, item=spoon(576, TY - 12, 1.15)) + T(590, 305, 'steel spoon', 26)); save('term.11', ring(False, gap=570, item=ruler(570, TY - 8, 1.15)) + T(570, 305, 'plastic ruler', 26))
pinb = lambda x, y: rect(x - 130, y - 100, 260, 200, CARD, 8)
save('term.14', pinb(210, 280) + pin(210, 280, 34) + pinb(590, 280) + ''.join(path(f'M590,280 L590,{280 + d}', w=24, col=INK) + path(f'M590,280 L590,{280 + d}', w=16, col=STL) for d in (-70, 70)) + T(210, 440, 'front: the head') + T(590, 440, 'back: the two legs'))
hs = poly([(330, 250), (530, 130), (730, 250)], RED) + rect(350, 250, 360, 270, '#f3d9a4', 2)
save('term.16', rect(60, 400, 330, 76, FO, 4) + ''.join(line([(x, 412), (x + 30, 464)], 3, f'stroke="{WHITE}"') for x in range(85, 350, 52)) + T(200, 515, 'kitchen foil') + line([(330, 420), (420, 375)], 4) + zoom(550, 240, 175, rect(370, 160, 360, 160, FO, 0) + ''.join(dot(395 + k * 66 + (j % 2) * 24, 190 + j * 50, 10, BLUE) + arrow(410 + k * 66 + (j % 2) * 24, 190 + j * 50, 436 + k * 66 + (j % 2) * 24, 190 + j * 50, 4) for j in range(3) for k in range(5))) + T(570, 462, 'electrons, all moving') + T(570, 494, 'the same way'), '', 'A bit of the foil, drawn very, very big')
save('term.18', rect(0, 520, 800, 80, '#b9d79a', 0) + rect(104, 130, 20, 400, '#8a6a4a', 3) + rect(60, 160, 108, 14, '#8a6a4a', 2) + hs + wire([(70, 160), (250, 226), (410, 300), (410, 440)], RED, 6) + wire([(410, 300), (590, 300), (590, 330)], RED, 6) + wire([(158, 160), (270, 200), (380, 270), (380, 440)], BLK, 6) + wire([(380, 270), (560, 270), (560, 330)], BLK, 6) + socket(395, 440, .7) + sc(bulb(0, 0, True), 575, 330, .6, 180) + L(30, 100, 'from the power station', 26) + T(200, 300, 'two wires', 25) + line([(200, 275), (215, 222)], 3))
save('term.20', home(swl=True) + LB, 'The switch is on the live wire'); save('term.21', home() + LB + head(330, 440, 180, BLK, 1.3) + T(360, 400, 'the way back', 27))
def seesaw(y, c): yy = y - 50 if c == 'r' else y + 50; return wire([(60, y), (300, y)]) + wire([(450, y - 50), (740, y - 50)], RED) + wire([(450, y + 50), (740, y + 50)], BLUE) + path(f'M300,{y} L446,{yy}', w=22, col=INK) + path(f'M300,{y} L446,{yy}', w=14, col=STL) + circ(300, y, 15, STL)
save('term.28', seesaw(190, 'r') + seesaw(420, 'b') + T(400, 300, 'on the red wire', 27, RED) + T(400, 535, 'on the blue wire', 27, BLUE))
save('term.33', ring(True, [(430, True), (590, True)], bx=230), 'AND: both are needed'); save('term.34', ring(True, par=(False, True), bx=230), 'OR: one is enough')
save('term.35', sc(rel(0, True), 340, 0, 1.15) + T(222, 405, 'coil'), '', 'The coil pulls the strip down, and the lamp lights')
save('term.42', sc(dna(-330, 330, 0, 60, 260), 400, 300, 1.05), 'DNA, very much enlarged')
def bact(): 
    R_ = random.Random(3); b = ''.join(path(f'M{x},{y} q{R_.randint(-12,12)},{-26 if y < 300 else 26} {R_.randint(-14,14)},{-50 if y < 300 else 50}', w=4, col='#3f7f3a') for y in (220, 380) for x in range(210, 600, 32))
    return b + rect(160, 215, 480, 170, '#b9dd9a', 85) + path('M300,300 C330,250 370,350 400,290 C430,250 470,350 510,300', w=7, col='#6b5bb5')
save('term.44', bact() + T(400, 490, 'her DNA (purple) and her fine hairs', 27), 'A bacterium, very much enlarged')
save('term.46', stair(200, 460, 5, 80, 62) + circ(400, 460 - 62 * 3 - 24, 24, RED), 'On one step or on the next')
save('term.49', wire([(20, 130), (100, 200)], RED, 10) + man(170, 255, BLUE, 1.1, arml(-64, -48)) + man(580, 330, '#e88a3a', .8, armr(95, 20), True) + phone(675, 335, 1) + sc(rect(-95, -32, 190, 62, WHITE, 24) + T(0, 10, 'Help!', 32, RED), 430, 150), '', 'Don’t touch. Shout, and call 112.')
save('term.50', sc(rect(-170, -100, 340, 200, CARD, 8) + pin(-95, 0, 22) + pin(95, 0, 22) + clip(-95, 0, rot=-40, s=2.2) + path('M60,-120 Q104,-84 100,-36', w=6, col=RED) + line([(86, -52), (100, -32), (114, -54)], 6, f'stroke="{RED}"'), 400, 320, 1.3) + T(270, 150, 'mover', 32))
def atomc(x, y): R_ = random.Random(5); return ''.join(dot(x + r * math.cos(a), y + r * math.sin(a), 4, '#5b8fd0') for r, a in ((min(150, abs(R_.gauss(70, 38))), R_.uniform(0, 6.283)) for _ in range(420))) + circ(x, y, 9, RED)
save('term.55', sc(rect(-130, -18, 260, 36, CU, 8), 130, 300, 1, -60) + line([(140, 280), (330, 170)], 3) + line([(140, 300), (330, 430)], 3) + zoom(520, 300, 200, atomc(520, 300)) + T(120, 530, 'copper wire', 25) + T(520, 540, 'centre, and a cloud of electrons', 25), 'One atom, very much enlarged')
save('term.3', batt(400, 300, 3.4) + T(215, 430, 'minus: the flat end') + T(590, 430, 'plus: the bump'), 'An AA battery')
save('term.54', wire([(LX, TY), (LX, BY), (RX, BY), (RX, TY), (LX, TY)], CU) + hold(400, BY) + bhold(230, TY + 13, True) + circ(540, TY, 78, WHITE) + path(f'M488,{TY - 8} A58,58 0 0 1 592,{TY - 8}', w=4, col=INK) + line([(540, TY + 20), (566, TY - 42)], 6) + T(540, TY + 58, 'A', 34) + T(540, 370, 'ammeter'), 'The current goes through the ammeter')
# ------------------------------------------------------------- spotted, story, roots
save('spot.3', wallsw(330, 300, True, 2.6) + T(600, 250, 'click!', 52, TEAL) + path('M480,230 q24,50 0,110 M505,210 q36,70 0,150', w=6, col=TEAL))
save('spot.5', rect(0, 470, 800, 140, '#d9b27c', 0) + socket(150, 400, .8) + socket(300, 400, .8) + face(640, 300, 1.4) + path('M560,330 L380,380', w=5, col=TEAL, extra='stroke-dasharray="12 9"') + T(430, 320, 'look from there', 26, TEAL) + T(225, 510, 'sockets', 27), 'Only look, and only from far away')
paperb = rect(190, 300, 420, 230, WHITE, 6) + line([(290, 385), (510, 385)], 7, f'stroke="{RED}"') + line([(290, 450), (510, 450)], 7, f'stroke="{BLUE}"') + dot(250, 418, 13) + dot(550, 418, 13)
save('story.2', face(400, 130, 1.45, top='#5b6fb5') + face(130, 230, 1.15, long=False, top=GRN) + face(670, 220, 1.2, top=RED) + paperb + T(130, 385, 'Rafi', 27) + T(670, 380, 'Leena', 27) + T(400, 575, 'Shaila draws the two wires', 27))
b = rect(-10, -10, 430, 620, '#ead9b8', 0) + rect(410, -10, 400, 620, '#d9c39a', 0) + rect(60, 90, 250, 430, '#8a5a34', 4) + rect(82, 112, 206, 408, '#fff3cf', 2) + ''.join(rect(330 + k * 95, 520 + k * 22, 500, 90, '#b99a70', 0) for k in range(5)) + rect(-10, 520, 350, 90, '#b99a70', 0)
b += poly([(120, 520), (132, 330), (250, 330), (262, 520)], '#c9523d') + sc(circ(0, 0, 34, SKIN) + circ(26, -24, 16, '#c9c9d2') + f'<path d="M-35,-2 A35,35 0 0 1 35,-2 C18,-20 -14,-20 -35,-2Z" fill="#c9c9d2"/>' + path('M-20,4 Q-13,10 -6,4 M6,4 Q13,10 20,4', w=3) + path('M-9,17 Q0,24 9,17', w=3), 190, 250, 1.75) + poly([(132, 335), (160, 322), (262, 500), (225, 520)], '#f0b93a')
b += line([(238, 350), (300, 370), (352, 300)], 34) + line([(238, 350), (300, 370), (352, 300)], 26, f'stroke="{SKIN}"') + wallsw(372, 250, False, .9) + line([(350, 300), (368, 268)], 15) + line([(350, 300), (367, 269)], 9, f'stroke="{SKIN}"') + lamp(620, 210, False, 1.2) + L(428, 255, 'her switch', 26) + T(620, 115, 'the stair light', 26)
save('story.3', b + T(190, 70, 'Ammini teacher', 28))
sunp = ''.join(f'<line x1="0" y1="-42" x2="0" y2="-62" stroke="#f2a516" stroke-width="7" transform="rotate({a})"/>' for a in range(0, 360, 45)) + circ(0, 0, 34, '#ffd84a')
RP = [(140, 140, batt(0, 0, .9), 'battery'), (660, 140, sc(psw(0, 0, True, .8), 0, 0), 'switch 1'), (700, 320, psw(0, 0, True, .8), 'switch 2'), (100, 320, finger(0, -65, .55), 'your hand'), (190, 500, rect(-50, -10, 100, 50, '#b9c3d3', 3) + rect(-36, -60, 22, 52, '#8f9ab0', 2) + rect(10, -60, 22, 52, '#8f9ab0', 2), 'power station'), (400, 510, path('M-80,-10 q26,-24 54,0 t54,0 t54,0 M-80,18 q26,-24 54,0 t54,0 t54,0', w=8, col='#5aa9dd'), 'river'), (610, 500, sc(sunp, 0, 0, .8), 'the Sun')]
save('roots.0', ''.join(line([(400, 250), (x + (400 - x) * .28, y + (250 - y) * .28)], 4, f'stroke="{YEL}"') for x, y, *_ in RP) + bulb(400, 330, True, 1.3) + ''.join(sc(f, x, y) + T(x, y + 70, t, 25) for x, y, f, t in RP), 'What does this light need?')
