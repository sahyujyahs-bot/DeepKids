"""Code-drawn set-up and diagram pictures, batch h540 (Science L2 units: neighbourhood, phones, seasons, vehicles,
forces, habitats, health...). python3 app/build/drawings_py/l45_h540.py <out dir>  writes <unit id>__<slot key>.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WOOD = ('#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744',
    '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#e0b878')
def put(uid, key, body, bg='#f1e2c0'):
    out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, extra=''):
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sc(b, x, y, s=1, rot=0): return g(b, x, y, s, rot)
def lab(x, y, s): return T(x, y, s, 's')
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'

# ---------- objects, drawn centred on (0,0) ----------
def paper(w=160, h=200, lines=0, col='#9bb7d4', f='#fffdf5'):
    b = rect(-w/2, -h/2, w, h, f, 4)
    for k in range(lines): b += thin(-w/2 + 14, -h/2 + 30 + k * 26, w/2 - 14, -h/2 + 30 + k * 26, col, 2)
    return b
def pencil(L=150, col=YEL):
    return (f'<path class="o" d="M{-L/2},-9 L{L/2-26},-9 L{L/2},0 L{L/2-26},9 L{-L/2},9Z" fill="{col}"/>'
            f'<path d="M{L/2-26},-9 L{L/2},0 L{L/2-26},9Z" fill="#f3d3a0" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M{L/2-8},-3 L{L/2},0 L{L/2-8},3Z" fill="{INK}"/>'
            f'<rect class="o" x="{-L/2-14}" y="-9" width="16" height="18" fill="{PINK}"/>')
def crayons(n=5, cols=(RED, BLUE, GREEN, YEL, ORG, '#8a5fb5')):
    return ''.join(rect(-20, -60 + k * 22, 110, 15, cols[k % len(cols)], 6) for k in range(n))
def clock(r=48, ang=40):
    x, y = pol(0, 0, r - 12, ang)
    b = circ(0, 0, r, '#fff')
    for k in range(12): a = k * 30; x1, y1 = pol(0, 0, r - 4, a); x2, y2 = pol(0, 0, r - 11, a); b += thin(round(x1), round(y1), round(x2), round(y2), INK, 2)
    return b + thin(0, 0, 0, -r + 22, INK, 4) + thin(0, 0, round(x), round(y), RED, 3) + dot(0, 0, 4)
def coin(r=20): return circ(0, 0, r, '#e4b94a') + circ(0, 0, r - 7, '#f0cf6a')
def tumbler(h=90, w=60, water=None):
    b = f'<path class="o" d="M{-w/2},{-h/2} L{w/2},{-h/2} L{w/2-8},{h/2} L{-w/2+8},{h/2}Z" fill="{STEEL}"/>'
    if water: b = f'<path class="o" d="M{-w/2},{-h/2} L{w/2},{-h/2} L{w/2-8},{h/2} L{-w/2+8},{h/2}Z" fill="#e9f4fa"/><path d="M{-w/2+3},{-h/2+h*.3} L{w/2-3},{-h/2+h*.3} L{w/2-8},{h/2-2} L{-w/2+8},{h/2-2}Z" fill="{water}"/>'
    return b + thin(-w/2 + 8, -h/2 + 14, -w/2 + 12, h/2 - 14, '#fff', 4)
def katori(r=46, fill=None):
    b = f'<path class="o" d="M{-r},-8 Q{-r},{r*.7} 0,{r*.7} Q{r},{r*.7} {r},-8Z" fill="{STEEL}"/><ellipse class="o" cx="0" cy="-8" rx="{r}" ry="{r*.28}" fill="{fill or "#e4e8ee"}"/>'
    return b
def phone(w=70, h=130, f='#444b66', sc_='#bfe3f5', face=None):
    b = rect(-w/2, -h/2, w, h, f, 12) + rect(-w/2 + 7, -h/2 + 14, w - 14, h - 32, sc_, 4)
    return b + circ(0, h/2 - 9, 4, '#ccc')
def ruler(L=240, col='#f2d27a'):
    b = rect(-L/2, -16, L, 32, col, 3)
    for k in range(0, int(L) - 10, 12): b += thin(-L/2 + 8 + k, -16, -L/2 + 8 + k, -16 + (14 if k % 60 == 0 else 8), INK, 2)
    return b
def scissors(s=1):
    return sc(f'<path class="o" d="M-6,0 L50,-34 L56,-26 L2,6Z M-6,0 L50,34 L56,26 L2,-6Z" fill="{STEEL}"/>'
              + circ(-34, -20, 15, RED).replace('class="o"', 'class="o"') + circ(-34, 20, 15, RED)
              + f'<circle cx="-34" cy="-20" r="7" fill="#f1e2c0"/><circle cx="-34" cy="20" r="7" fill="#f1e2c0"/>', 0, 0, s)
def tape(r=34): return circ(0, 0, r, '#f6e08f') + circ(0, 0, r - 14, '#f1e2c0')
def slip(w=70, h=36, f='#fffdf5', t=''):
    return rect(-w/2, -h/2, w, h, f, 4) + (T(0, 7, t, 's') if t else thin(-w/2 + 10, 0, w/2 - 10, 0, '#9bb7d4', 3))
def ball(r=30, f=RED): return circ(0, 0, r, f) + f'<path d="M{-r*.7},{-r*.4} Q0,{-r*.1} {r*.7},{-r*.4}" fill="none" stroke="#fff" stroke-width="3"/>'
def bottle(h=170, w=60, f='#e9f4fa', water=None, cap=True):
    b = f'<path class="o" d="M{-w/2},{-h/2+34} Q{-w/2},{-h/2+16} {-12},{-h/2+10} L{-12},{-h/2} L12,{-h/2} L12,{-h/2+10} Q{w/2},{-h/2+16} {w/2},{-h/2+34} L{w/2},{h/2-8} Q{w/2},{h/2} {w/2-8},{h/2} L{-w/2+8},{h/2} Q{-w/2},{h/2} {-w/2},{h/2-8}Z" fill="{f}"/>'
    if water: b += f'<path d="M{-w/2+3},{-h/2+h*.4} L{w/2-3},{-h/2+h*.4} L{w/2-3},{h/2-6} L{-w/2+3},{h/2-6}Z" fill="{water}"/>'
    return b + (rect(-14, -h/2 - 12, 28, 14, BLUE, 3) if cap else '')
def bowl(r=60, f='#e8dcc8', fill=None):
    return f'<path class="o" d="M{-r},-10 Q{-r},{r*.8} 0,{r*.8} Q{r},{r*.8} {r},-10Z" fill="{f}"/><ellipse class="o" cx="0" cy="-10" rx="{r}" ry="{r*.3}" fill="{fill or "#f5ecd8"}"/>'
def spoon(L=130, col=STEEL):
    return f'<ellipse class="o" cx="{-L/2+16}" cy="0" rx="18" ry="12" fill="{col}"/><rect class="o" x="{-L/2+30}" y="-5" width="{L-30}" height="10" rx="5" fill="{col}"/>'
def soap(): return rect(-40, -22, 80, 44, '#f6b8d0', 14) + T(0, 7, 'soap', 's')
def sack(f='#d8b36a'): return rect(-34, -30, 68, 60, f, 14)
def sheet_table(w, h, cols, rows, head=True):
    """grid table on paper: cols = list of header strings, rows = n"""
    cw = w / len(cols); rh = h / (rows + 1); b = rect(-w/2, -h/2, w, h, '#fffdf5', 3)
    for i in range(1, len(cols)): b += thin(-w/2 + i * cw, -h/2, -w/2 + i * cw, h/2, '#6b7fa0', 2)
    for j in range(1, rows + 1): b += thin(-w/2, -h/2 + j * rh, w/2, -h/2 + j * rh, '#6b7fa0', 2)
    for i, c in enumerate(cols): b += T(-w/2 + (i + .5) * cw, -h/2 + rh * .7, c, 's')
    return b
def tick(x, y, s=1): return f'<path d="M{x-10*s},{y} L{x-2*s},{y+9*s} L{x+12*s},{y-10*s}" fill="none" stroke="#2f9a46" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
def qmark(x, y, s=1): return g(f'<text class="t" x="0" y="0" text-anchor="middle" style="font-size:46px">?</text>', x, y, s)
def sunrays(x, y, r=30):
    return ''.join(thin(x + math.cos(a) * (r + 6), y + math.sin(a) * (r + 6), x + math.cos(a) * (r + 20), y + math.sin(a) * (r + 20), '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)]) + circ(x, y, r, YEL)
def temple(s=1, f='#e9b88a'):
    return sc(rect(-30, -10, 60, 40, f, 2) + poly([(-24, -10), (0, -44), (24, -10)], '#d98a5a') + rect(-8, 8, 16, 22, '#6b4a3a', 2) + thin(0, -44, 0, -58, INK, 3), 0, 0, s)
def shop(s=1):
    return sc(rect(-34, -20, 68, 50, '#f6e0a0', 2) + poly([(-40, -20), (40, -20), (34, -38), (-34, -38)], RED) + rect(-12, 4, 24, 26, '#7a5a3a', 2) + rect(-28, -6, 14, 12, '#bfe3f5', 1), 0, 0, s)
def plate(r=70, f='#dde2ea'): return circ(0, 0, r, f) + circ(0, 0, r - 12, '#eef1f5')
def dal(n=12, f='#e8b923'):
    return ''.join(el(((k * 37) % 70) - 35, ((k * 53) % 40) - 20, 7, 5, f, k * 30) for k in range(n))
def caption(x, y, s): return T(x, y, s, 's')
def title(s): return T(400, 50, s, 't')
def bean(x, y, f, r=10): return circ(x, y, r, f)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def icon_name_tag(): return rect(-24, -16, 48, 32, '#fff', 4) + thin(-14, -4, 14, -4, INK, 3) + thin(-14, 6, 6, 6, INK, 3) + circ(0, -22, 4, STEEL)
def icon_pin(): return f'<path class="o" d="M0,26 C-22,0 -20,-26 0,-26 C20,-26 22,0 0,26Z" fill="{RED}"/>' + circ(0, -8, 7, '#fff')
def icon_cross(): return rect(-22, -22, 44, 44, '#fff', 6) + rect(-5, -16, 10, 32, RED, 1) + rect(-16, -5, 32, 10, RED, 1)

# ================= sci.community.neighbourhood-and-help.L2 =================
U = 'sci.community.neighbourhood-and-help.L2'
def room_sketch():
    b = paper(250, 190)
    b += rect(-100, -70, 200, 140, '#fff', 2, 'style="stroke-width:3"')
    b += rect(-90, -60, 38, 26, '#e0b878', 2) + rect(-30, -20, 50, 36, '#e0b878', 2) + rect(55, -62, 38, 50, '#bfa070', 2) + rect(55, 20, 34, 40, '#dfe8ee', 2)
    b += lab(-71, -42, 'chair')[:0]
    return b + f'<path d="M-62,38 l16,16 M-46,38 l-16,16" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
put(U, 'flow.e1', title('Hide the spoon, mark it on the map') + sc(room_sketch(), 400, 300) + sc(spoon(140), 170, 300, 1, -20) + sc(pencil(150), 640, 440, 1, -25)
    + lab(170, 360, 'spoon') + lab(400, 435, 'room seen from above'))
put(U, 'flow.e2', sc(clock(70, 50), 160, 190) + sc(sheet_table(300, 190, ['', 'beats'], 3), 470, 190)
    + lab(395, 170, 'calm') + lab(395, 218, 'star jumps') + lab(395, 266, 'slow breaths')
    + sc(pencil(150), 680, 330, 1, -30) + sc(rect(-130, -26, 260, 52, '#8ab8d8', 8) + T(0, 8, 'folded mat', 's'), 230, 460)
    + sc(rect(-26, -30, 52, 60, '#d9a65a', 4) + rect(-26, -70, 52, 38, '#d9a65a', 4), 560, 450) + lab(560, 530, 'chair'))
def goods(uid, key, items, ttl=None):
    """items: list of (x, y, svg, caption or None)"""
    b = title(ttl) if ttl else ''
    for x, y, s, c in items:
        b += sc(s, x, y) if not isinstance(s, tuple) else sc(s[0], x, y, *s[1:])
        if c: b += lab(x, y + (s[2] if isinstance(s, tuple) and len(s) > 2 else 0) + 0, c)[:0]
    put(uid, key, b)
def lay(uid, key, items, ttl=None):
    """items: (x, y, svg, scale, rot, caption, capdy)"""
    b = title(ttl) if ttl else ''
    for it in items:
        x, y, s = it[:3]; k = it[3] if len(it) > 3 else 1; r = it[4] if len(it) > 4 else 0
        b += sc(s, x, y, k, r)
        if len(it) > 5 and it[5]: b += lab(x, y + (it[6] if len(it) > 6 else 80), it[5])
    put(uid, key, b)
def mapbox():
    return paper(260, 190) + ''.join(rect(-100 + (k % 4) * 52, -60 + (k // 4) * 60, 40, 40, c, 4) for k, c in enumerate([RED, BLUE, GREEN, YEL, ORG, PINK, SKY, '#b79bd6']))
lay(U, 'flow.a1', [(300, 290, mapbox(), 1.5, 0, 'big sheet: eight places', 160), (630, 200, crayons(5), 1.2, 0, 'crayons', 90), (640, 420, pencil(170), 1, -20, 'pencils', 40)], 'Our neighbourhood map')
def five_lines():
    b = rect(-120, -150, 240, 300, '#fffdf5', 6)
    for k, t in enumerate(['door no.', 'street', 'area', 'city', 'PIN code']):
        b += rect(-100, -130 + k * 52, 200, 38, '#fff', 4, 'style="stroke-width:3"') + T(0, -104 + k * 52, t, 's')
    return b
lay(U, 'flow.a2', [(260, 300, five_lines(), 1, 0), (560, 170, temple(2), 1, 0, 'temple', 80), (560, 380, shop(2), 1, 0, 'shop', 80), (680, 500, pencil(150), 1, -15)], 'My address, line by line')
def slips16():
    return ''.join(sc(slip(78, 38, '#fffdf5'), 0, 0)[:0] + g(slip(78, 38), -150 + (k % 4) * 100, -120 + (k // 4) * 54, 1, ((k * 7) % 9) - 4) for k in range(16))
lay(U, 'flow.a3', [(380, 310, slips16(), 1.5), (690, 440, pencil(150), 1, -25)], 'Eight places, eight workers: 16 slips')
def paperphone():
    return rect(-40, -75, 80, 150, '#e9d5a4', 8) + rect(-30, -62, 60, 60, '#fff', 3) + ''.join(circ(-18 + c * 18, 14 + r * 20, 6, '#fff') for r in range(3) for c in range(3)) + T(0, 105, 'paper phone', 's')
lay(U, 'flow.a4', [(150, 280, phone(90, 170, RED, '#fff'), 1, -8, 'toy phone', 120), (300, 280, paperphone(), 1, 6),
    (590, 270, rect(-130, -70, 260, 140, '#fffdf5', 8), 1), (500, 270, icon_name_tag(), 1.4), (590, 270, icon_pin(), 1.3), (680, 270, icon_cross(), 1.3)], 'Play phone calls')
lay(U, 'flow.a7', [(400, 200, '<path class="o" d="M-60,-6 Q-30,-30 0,-12 Q30,6 60,-14 L56,20 Q30,40 0,22 Q-30,6 -56,24Z" fill="#fff"/>', 1.2, -6, 'tissue in the air', 80),
    (230, 480, '<path class="o" d="M-50,0 L0,-14 L50,0 L0,14Z" fill="#fff"/><path class="o" d="M-50,0 L0,14 L0,26 L-50,12Z" fill="#eef1f5"/>', 1.4, 0, 'folded tissue', 50)], '')
out[f'{U}__flow.a7'] = out[f'{U}__flow.a7'].replace('</svg>', f'<path class="o n" d="M610,300 Q520,300 470,225" marker-end="url(#a)" stroke-dasharray="9 8"/>{lab(610, 335, "slow outbreath")}</svg>')
def hbox(item, cap, y=0): return item
lay(U, 'flow.a8', [(300, 300, paper(380, 420, 0), 1, 0)], 'Neighbours help')
out[f'{U}__flow.a8'] = out[f'{U}__flow.a8'].replace('</svg>', ''.join(
    sc(s, 230, 160 + k * 90) + thin(290, 168 + k * 90, 470, 168 + k * 90, '#6b7fa0', 3) + lab(380, 156 + k * 90, c) for k, (s, c) in enumerate([
        (rect(-20, -18, 40, 40, BLUE, 6) + path('M-20,-18 Q0,-40 20,-18', 'none', 4), 'bucket'), (rect(-8, -22, 16, 44, '#d9a65a', 4) + circ(0, -26, 12, '#d9a65a'), 'key'),
        (bowl(26, '#e8dcc8', '#f2a450'), 'bowl of food'), (rect(-24, -12, 48, 24, '#fff', 4) + ''.join(circ(-12 + j * 12, 0, 4, RED) for j in range(3)), 'medicine strip')]))
    + sc(pencil(150), 650, 500, 1, -30) + sc(f'<path class="o" d="M0,-30 L9,-9 L32,-9 L14,5 L21,28 L0,14 L-21,28 L-14,5 L-32,-9 L-9,-9Z" fill="{YEL}"/>', 530, 340) + '</svg>')
lay(U, 'flow.a9', [(300, 300, rect(-170, -105, 340, 210, '#fffdf5', 6) + ''.join(thin(-150, -20 + k * 28, 20, -20 + k * 28, '#6b7fa0', 3) for k in range(3))
    + ''.join(rect(-150 + k * 38, 62, 32, 30, '#fff', 3) for k in range(6)) + rect(90, -90, 60, 60, '#f6d27a', 3) + T(120, -50, 'stamp', 's'), 1),
    (640, 190, rect(-90, -40, 180, 80, '#fff', 4) + poly([(-90, -40), (0, 10), (90, -40)], '#eef1f5'), 1, 0, 'envelope', 70),
    (640, 440, rect(-34, -50, 68, 100, RED, 10) + rect(-26, -38, 52, 10, INK, 3), 1, 0, 'letterbox', 80), (180, 500, pencil(150), 1, -10)], 'Address a postcard')
card = lambda w, h: rect(-w/2, -h/2, w, h, '#fffdf5', 6)
lay(U, 'flow.p2', [(300, 300, card(260, 380) + T(0, -120, 'MEET HERE', 't') + thin(-100, -80, 100, -80, '#6b7fa0', 3) + ''.join(thin(-100, -30 + k * 36, 100, -30 + k * 36, '#6b7fa0', 3) for k in range(5)), 1),
    (600, 200, scissors(1.5), 1), (610, 420, pencil(170), 1, -20, 'pen', 40)], 'Lost-child plan: pocket card')
lay(U, 'flow.ch1', [(280, 300, paper(300, 350) + shop(1.1)[:0] + dashed([(-90, 100), (-90, 0), (30, 0), (30, -90)], RED, 5), 1),
    (280, 250, temple(1.2), 1), (560, 190, '<path class="o" d="M-40,0 L-34,-18 Q0,-30 34,-18 L40,0Z" fill="#6bb4e8"/>' + rect(-40, 0, 80, 14, '#4a86b8', 3) + circ(-22, 18, 9, INK) + circ(22, 18, 9, INK), 1.2, 0, 'toy car', 55),
    (590, 400, pencil(150), 1, -20, 'pens', 40)], 'A map with landmarks')
lay(U, 'flow.ch2', [(250, 300, card(260, 360) + T(0, -140, 'IF LOST', 't') + ''.join(thin(-100, -90 + k * 36, 100, -90 + k * 36, '#6b7fa0', 3) for k in range(6)), 1),
    (560, 200, clock(60, 70), 1, 0, 'timer', 90), (600, 420, pencil(160), 1, -15, 'pen', 40)], 'What must the card say?')

# ================= phones and internet =================
P = 'sci.community.phones-and-internet.L2'
lay(P, 'flow.e1', [(240, 250, ''.join(g(slip(70, 36), (k % 3) * 80 - 80, (k // 3) * 50 - 25, 1, (k * 5) % 7 - 3) for k in range(6)), 1.3, 0, '6 small chits', 100),
    (560, 230, ''.join(g(paper(90, 110, 3), k * 40 - 40, k * 10, 1, k * 6 - 6) for k in range(3)), 1.2, 0, '3 sheets', 100),
    (200, 470, rect(-60, -80, 120, 160, '#a97c50', 6) + circ(40, 6, 6, '#e4b94a'), 0.9, 0, 'door or curtain', 100), (600, 470, pencil(150), 1, -15, 'pencil', 50)], 'The message without a face')
lay(P, 'flow.e2', [(210, 230, f'<path class="o" d="M-50,-40 L50,-40 L38,50 L-38,50Z" fill="#fff"/>' + el(0, -40, 50, 12, '#f5ecd8') + circ(0, 50, 5, INK), 1.3, 0, 'paper cup', 100),
    (590, 230, f'<path class="o" d="M-50,-40 L50,-40 L38,50 L-38,50Z" fill="#fff"/>' + el(0, -40, 50, 12, '#f5ecd8') + circ(0, 50, 5, INK), 1.3, 0, 'paper cup', 100),
    (400, 460, ruler(480) + T(0, 6, '4 m', 's'), 1, 0, 'tape measure 4 m', 60),
    (690, 530, pencil(120), 1, -10)], 'Paper cup telephone')
out[f'{P}__flow.e2'] = out[f'{P}__flow.e2'].replace('</svg>', f'<path d="M262,278 Q400,330 538,278" fill="none" stroke="#6b4a3a" stroke-width="4"/>{circ(262,278,10,RED)}{circ(538,278,10,RED)}{lab(400,345,"string, a button at each end")}</svg>')
lay(P, 'flow.a1', [(300, 290, paper(300, 220) + ''.join(rect(-120 + k % 4 * 66, -70 + k // 4 * 66, 56, 56, [RED, BLUE, GREEN, YEL, ORG, PINK, SKY, '#b79bd6'][k], 3) for k in range(8)), 1.1, 0, 'a drawing to cut in packets', 150), (610, 200, crayons(5), 1.2, 0, 'colour pencils', 90), (600, 440, scissors(1.6), 1)], 'Send a drawing in packets')
lay(P, 'flow.a2', [(150, 190, paper(170, 150) + T(0, 8, 'Anyone', 't'), 1), (400, 190, paper(170, 150) + T(0, 8, 'Some people', 's'), 1), (650, 190, paper(170, 150) + T(0, 8, 'Only me', 't'), 1),
    (330, 450, ''.join(g(slip(70, 36), (k % 4) * 78 - 117, (k // 4) * 48 - 48, 1, (k * 5) % 7 - 3) for k in range(12)), 1.3, 0, '12 slips', 130), (660, 460, pencil(150), 1, -20)], 'Who may see it?')
lay(P, 'flow.a3', [(110 + k * 160, 200, slip(130, 70), 1, 0) for k in range(4)] + [(330, 440, rect(-70, -40, 140, 80, '#d8b36a', 6) + T(0, 8, 'Keep it', 's'), 1),
    (110, 330, rect(-24, -24, 48, 48, RED, 10) + T(0, 7, 'STOP', 's')[:0] + thin(-12, -12, 12, 12, '#fff', 5) + thin(12, -12, -12, 12, '#fff', 5), 1), (270, 330, phone(34, 62, '#444b66') + thin(-30, -34, 30, 34, RED, 6), 1.1),
    (430, 330, rect(-24, -20, 48, 40, '#d8b36a', 4), 1), (590, 330, '<path class="o" d="M-18,30 L-18,-6 L-12,-6 L-12,-28 L-4,-28 L-4,-8 L4,-8 L4,-32 L12,-32 L12,-8 L18,-8 L18,30Z" fill="#f4c9a0"/>', 1), (600, 470, pencil(150), 1, -15)], 'Keep it, or tell a grown-up?')
lay(P, 'flow.a4', [(110 + (k % 3) * 120, 150 + (k // 3) * 80, slip(100, 54), 1, (k * 4) % 7 - 3) for k in range(6)] + [(580, 170, paper(250, 150) + T(0, 8, 'Believe', 't'), 1), (580, 400, paper(250, 150) + T(0, 8, 'Check first', 't'), 1),
    (260, 470, qmark(0, 0, 1.4) + qmark(70, 20, 1.1), 1), (110, 460, pencil(130), 1, -20)], 'Believe, or check first?')
lay(P, 'flow.p1', [(230, 260, card(240, 300) + T(0, -110, 'OUR RULES', 't') + ''.join(thin(-90, -50 + k * 36, 90, -50 + k * 36, '#6b7fa0', 3) for k in range(5)), 1), (560, 190, clock(62, 90), 1, 0, 'kitchen timer', 90),
    (610, 420, crayons(5), 1.2, 0, 'colour pens', 90), (440, 470, rect(-50, -40, 100, 80, '#bfe3f5', 3) + thin(0, -40, 0, 40, INK, 3) + thin(-50, 0, 50, 0, INK, 3), 0.8, 0, 'window with a far view', 70)], 'Family phone and screen rules')
lay(P, 'flow.ch1', [(300, 280, paper(300, 350) + T(0, -20, 'CODE WORD', 't') + thin(-90, 10, 90, 10, '#6b7fa0', 3), 1), (600, 200, crayons(5), 1.2, 0, 'colour pens', 90), (600, 440, pencil(160), 1, -20, 'pencil', 40)], 'A family code word')
def facechit(mood):
    mouth = {'smile': 'M-14,10 Q0,26 14,10', 'flat': 'M-14,14 L14,14', 'frown': 'M-14,20 Q0,4 14,20'}[mood]
    return rect(-130, -50, 260, 100, '#fffdf5', 6) + T(-70, 10, 'Fine', 't') + circ(60, 0, 34, '#fbe08a') + dot(50, -8, 3) + dot(70, -8, 3) + f'<path d="{mouth}" transform="translate(60 0)" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
lay(P, 'flow.ch2', [(270, 130 + k * 130, facechit(m), 1, 0) for k, m in enumerate(['smile', 'flat', 'frown'])] + [(620, 200, crayons(5), 1.2, 0, 'colour pencils', 90), (620, 440, pencil(150), 1, -20, 'pencil', 40)], 'Same word, three meanings')

# ================= seasons / sun =================
S1 = 'sci.day-night-seasons.seasons.L2'
lay(S1, 'flow.a2', [(240, 280, phone(150, 270, '#444b66', '#bfe3f5') + sc(sunrays(0, -20, 26), 0, 0), 1), (560, 250, paper(220, 280, 5), 1), (600, 470, pencil(150), 1, -20)], 'Phone a faraway family: what season?')
lay(S1, 'flow.c1', [(180, 170, '<path class="o" d="M-60,0 A60,60 0 0 1 0,-60 L-6,-20 L-2,0 L-8,20 Z" fill="#f0d89a"/><path class="o" d="M60,0 A60,60 0 0 1 10,-56 L4,-22 L8,2 L2,24Z" fill="#e9cc84"/>', 1, 0, 'papad, broken', 90),
    (420, 190, rect(-70, -50, 140, 100, STEEL, 12) + rect(-80, -70, 160, 28, '#b3bbca', 8) + thin(-30, -56, 30, -56, INK, 4), 1, 0, 'steel dabba + lid', 90),
    (640, 190, f'<path class="o" d="M-40,-30 L40,-30 L32,40 L-32,40Z" fill="#fff"/>' + el(0, -26, 40, 10, '#ffb7a0'), 1, 0, 'cup of hot water', 90),
    (180, 430, '<path class="o" d="M-40,-40 L40,-40 L50,40 L-50,40Z" fill="#e9f4fa" fill-opacity=".8"/>', 1, 0, 'plastic bag', 80), (420, 430, '<ellipse class="o n" cx="0" cy="0" rx="36" ry="14" stroke="#c94a3b"/>' + '<ellipse class="o n" cx="0" cy="10" rx="36" ry="14" stroke="#c94a3b"/>', 1.2, 0, 'rubber band', 70), (640, 430, bowl(60, '#e8dcc8', '#f5ecd8') + ''.join(el(-24 + k * 12, -12, 5, 3, '#fff') for k in range(5)), 1, 0, 'rice', 70)])
S2 = 'sci.day-night-seasons.sun-appears-to-move.L2'
lay(S2, 'flow.a4', [(280, 290, paper(260, 340, 6), 1, 0, 'paper for the family', 190), (600, 230, pencil(170), 1, -20, 'pencil', 40)], 'Who follows the sun at home?')
box_card = rect(-60, -40, 120, 80, '#d8b36a', 6)
lay(S2, 'flow.c1', [(160, 400, ball(30, '#6bb4e8') + sc(rect(-8, -50, 16, 24, '#6bb4e8'), 0, 0), 1, 0, 'small toy', 70), (380, 420, rect(-50, -40, 100, 80, '#d8b36a', 4), 1, 0, 'card from a box', 90),
    (620, 440, ''.join(g(rect(-8, -30, 16, 60, WOOD, 6), k * 24 - 36, 0, 1, k * 8 - 12) for k in range(4)), 1, 0, 'ice-cream sticks', 70), (110, 150, tape(40), 1, 0, 'cellotape', 70)], '')
out[f'{S2}__flow.c1'] = out[f'{S2}__flow.c1'].replace('</svg>', f'{sc(rect(-18,-10,36,20,"#555",3),560,190,1,-20)}{lab(560,235,"torch")}{sc(sunrays(0,0,18),360,110)}'
    f'<path d="M260,230 Q360,40 480,230" class="o n" stroke-dasharray="9 8" marker-end="url(#a)"/>{lab(280,262,"low left")}{lab(360,60,"high above")}{lab(480,262,"low right")}</svg>')

# more objects
def balloon(r=34, f=RED): return el(0, 0, r, r * 1.25, f) + poly([(-6, r * 1.2), (6, r * 1.2), (0, r * 1.4)], f)
def straw(L=120, f='#e8593b'): return rect(-L/2, -5, L, 10, f, 4)
def book(w=120, h=24, f=BLUE): return rect(-w/2, -h/2, w, h, f, 3) + thin(-w/2 + 6, h/2 - 8, w/2 - 6, h/2 - 8, '#fff', 2)
def car(f='#6bb4e8', s=1): return sc('<path class="o" d="M-44,0 L-36,-20 Q0,-32 36,-20 L44,0Z" fill="' + f + '"/>' + rect(-44, 0, 88, 16, '#4a86b8', 3) + circ(-26, 20, 10, INK) + circ(26, 20, 10, INK), 0, 0, s)
def sky(y=380, f='#bfe3f5'): return f'<rect x="0" y="0" width="800" height="{y}" fill="{f}"/>'
def palm(x, y, s=1):
    return sc(f'<path class="o" d="M-6,60 Q-2,0 -8,-60 L6,-60 Q2,0 8,60Z" fill="#a9794a"/>' + ''.join(el(math.cos(math.radians(a)) * 34, -62 + math.sin(math.radians(a)) * 20, 38, 8, '#4f9a3a', a) for a in (-30, 20, 160, 210, -90)), x, y, s)
def house(x, y, s=1, wall='#f6e0a0'): return sc(rect(-34, -4, 68, 44, wall, 2) + poly([(-42, -4), (0, -36), (42, -4)], '#c76b45') + rect(-9, 14, 18, 26, '#7a5a3a', 2), x, y, s)
def sun_(x, y, r=26): return sunrays(x, y, r)
U = 'sci.energy.vehicles-and-fuels.L2'
put(U, 'term.52', sky(340) + sun_(660, 90) + f'<path d="M0,300 Q200,270 400,300 T800,300 L800,340 L0,340Z" fill="#7bb05a"/>' + ground(340, '#8fc269')[:0]
    + f'<rect x="0" y="340" width="800" height="260" fill="#7ab648"/>' + f'<path class="o" d="M-10,600 L330,340 L470,340 L810,600Z" fill="#d8b98a"/>' + f'<path d="M330,340 L470,340" stroke="{INK}" stroke-width="3"/>'
    + ''.join(thin(x, 360 + (x % 7), x + 20, 340, '#4f9a3a', 3) for x in range(10, 300, 18)) + ''.join(thin(x, 360, x + 14, 345, '#4f9a3a', 3) for x in range(500, 790, 18))
    + palm(70, 270, 1.1) + palm(740, 275, 1.1) + palm(150, 285, .8) + house(190, 330, .8) + house(620, 332, .8, '#f4c9a0') + house(700, 345, .7)
    + sc(rect(-26, -8, 52, 20, WOOD, 3) + circ(-14, 14, 8, INK) + circ(14, 14, 8, INK) + el(40, 0, 14, 10, '#f4efe4'), 400, 352, .55) + title('A village road')[:0])
put(U, 'expl.6', ''.join(rect(15 + k * 262, 70, 255, 400, c, 10) for k, c in enumerate(['#9fd3ee', '#b08a5e', '#7a5a3f']))
    + ''.join(circ(60 + (j % 3) * 70 + k * 0, 150 + (j // 3) * 60, 10, '#3fa87a') + dot(60 + (j % 3) * 70, 150 + (j // 3) * 60, 3) for j, k in [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)])
    + ''.join(circ(300 + (j % 3) * 70, 400 + (j // 3) * 20, 10, '#3fa87a') for j in range(6))[:0]
    + ''.join(el(290 + (j % 4) * 60, 400 - (j // 4) * 14, 14, 8, '#3fa87a') for j in range(8))
    + rect(262 + 15, 70, 255, 130, '#a9794a', 0) + ''.join(thin(290 + k * 40, 100 + (k % 2) * 40, 330 + k * 40, 100 + (k % 2) * 40, '#6e4e30', 3) for k in range(5))
    + rect(542, 70, 255, 160, '#8a8f98', 0) + rect(640, 230, 60, 150, '#3a3f4a', 3) + el(670, 420, 70, 28, '#22262e') + rect(652, 120, 36, 110, STEEL, 6) + poly([(640, 120), (700, 120), (670, 80)], RED)
    + T(142, 520, 'long ago', 't') + T(400, 520, 'buried', 't') + T(670, 520, 'today', 't') + arrow(280, 300, 300, 300)[:0], bg='#f1e2c0')

lay(U, 'flow.e2', [(300, 200, '<path d="M-250,0 L250,0" stroke="#6b4a3a" stroke-width="4"/>' + g(straw(90), -100, -4) + g(balloon(34), -60, -4, 1, 90) + rect(-130, -10, 60, 16, '#f6e08f', 2)[:0], 1, 0, 'string, straw and balloon taped', 70),
    (140, 420, g(coin(), 0, 0) + g(coin(), 50, 0) + g(coin(), 100, 0) + g(coin(), 150, 0), 1, 0, 'four 1-rupee coins', 50), (500, 420, ruler(260) + T(0, 6, '30 cm', 's'), 1, 0, 'ruler', 50),
    (640, 190, ''.join(g(rect(-24, -24, 48, 48, c, 3), (k - 1) * 34, k * 6, 1, k * 8 - 8) for k, c in enumerate(['#f6e08f', '#f8b3c8', '#bfe3f5'])), 1, 0, 'sticky notes', 80), (660, 330, g(balloon(24, BLUE), 0, 0, 1, 20) + g(balloon(24, GREEN), 60, 10, 1, -20), 1, 0, 'spare balloons', 60)], 'Balloon rocket on a string')
lay(U, '_drop1', [(330, 300, poly([(-180, 60), (180, 60), (180, 20)], '#d8b36a'), 1, 0),
    (200, 280, book(150, 30, BLUE), 1, -18), (300, 300, book(150, 26, RED), 1, -18), (500, 210, car('#6bb4e8', 1.5), 1, 0, 'toy car', 60), (600, 440, katori(36), 1, 0, 'katori', 50),
    (700, 470, '<path class="o" d="M-24,0 Q-26,-14 0,-12 Q26,-14 24,0 Q22,10 0,10 Q-22,10 -24,0Z" fill="#7a5a3a"/>', 1, 0, 'chappal', 40)], 'Which makes the car travel farther?')
out[f'{U}___drop1'] = out[f'{U}___drop1'].replace('</svg>', f'<path d="M120,390 L520,390" stroke="{INK}" stroke-width="3"/>{thin(120,375,120,405)}{thin(520,375,520,405)}{lab(320,430,"2 metres")}</svg>')
lay(U, 'flow.a2', [(230, 290, rect(-150, -190, 300, 380, '#c9a96e', 8) + paper(250, 340) + ''.join(T(-90 + k * 60, -130, t, 's') for k, t in enumerate(['scooter', 'bus', 'cycle', 'auto']))[:0]
    + ''.join(thin(-100 + k * 66, -150, -100 + k * 66, 150, '#6b7fa0', 2) for k in range(4)), 1, 0, 'tally: scooter, bus, cycle, auto', 215),
    (560, 220, phone(90, 170, '#444b66') + T(0, 6, '5:00', 't')[:0], 1.2, 0, '5 minute timer', 120), (630, 440, rect(-60, -50, 120, 100, '#bfe3f5', 3) + thin(0, -50, 0, 50, INK, 3) + thin(-60, 0, 60, 0, INK, 3), 1, 0, 'window onto the road', 75), (480, 560, pencil(150), 1, 0)], 'Count the vehicles for 5 minutes')
lay(U, 'flow.a3', [(300, 250, rect(-210, -30, 420, 60, STEEL, 10) + rect(-196, -22, 392, 34, '#7cc4ee', 6) + g('<path class="o" d="M-40,0 L40,0 L28,-18 L-28,-18Z" fill="#fff"/>' + thin(0, -18, 0, -60, '#a9794a', 4) + rect(0, -58, 34, 30, '#f2a450', 2), 0, -22), 1, 0, 'tray with 3 cm of water, paper boat', 70),
    (160, 460, rect(-30, -30, 60, 60, '#f2a450', 2), 1, 0, 'paper squares', 60), (290, 460, rect(-20, -20, 40, 40, '#6bb4e8', 2), 1, 0), (430, 470, straw(110), 1, -15, 'straw', 40), (600, 460, rect(-60, -35, 120, 70, '#f4efe4', 10), 1, 0, 'towel', 60)], 'Sail a paper boat')
lay(U, 'flow.a4', [(300, 250, ''.join(circ(-110 + (k % 10) * 24, -20 + (k // 10) * 24, 7, '#e8b923') for k in range(60)), 1.2, 0, 'about 60 grains of dal', 150), (600, 200, ''.join(g(slip(130, 40, '#fffdf5'), 0, k * 52 - 78) for k in range(4)), 1, 0, 'four strips or plates', 140),
    (200, 480, paper(150, 110, 3), 1, 0, 'paper', 80), (440, 490, pencil(150), 1, -10, 'pencil', 40)], 'Fill the bus: fuel for each person')
lay(U, '_drop5', [(220, 230, sc(rect(-130, 40, 260, 14, '#7a5a3a', 2) + rect(-130, 0, 14, 60, '#d9d9d9', 2) + rect(-70, 20, 140, 10, RED, 2), 0, 0) + g(car('#e8b923', .8), -80, 10) + g(book(70, 20), 70, 20), 1, 0, 'railway gate closed across a road', 130),
    (580, 270, paper(300, 260) + T(-70, -90, 'Engine on', 's') + T(70, -90, 'Engine off', 's') + thin(0, -110, 0, 120, '#6b7fa0', 2) + thin(-140, -70, 140, -70, '#6b7fa0', 2), 1), (260, 480, pencil(150), 1, -10), (520, 500, clock(40, 120), 1, 0, 'watch, in minutes', 70)], 'Waiting at the railway gate')
lay(U, 'flow.p1', [(330, 290, sheet_table(420, 330, ['day', 'trips', 'fuel'], 6), 1), (640, 210, pencil(170), 1, -20, 'pencil', 40), (640, 420, phone(80, 140, '#444b66', '#cfeacb'), 1, 0, 'map app', 95)], 'Our family fuel diary')
lay(U, 'flow.ch1', [(160, 160, rect(-60, -34, 120, 68, '#d8b36a', 6), 1, 0, 'small carton', 60), (330, 160, ''.join(circ(k * 44 - 66, 0, 18, STEEL) + circ(k * 44 - 66, 0, 8, '#b3bbca') for k in range(4)), 1, 0, '4 bottle caps', 50),
    (560, 160, straw(130) , 1, 0, '2 straws', 40), (560, 215, pencil(130), 1, 0, '2 pencils', 40), (160, 330, tape(36), 1, 0, 'sticky tape', 60), (360, 340, ''.join(g(coin(), (k % 5) * 44 - 88, (k // 5) * 44 - 22) for k in range(10)), 1, 0, '10 one-rupee coins', 70),
    (620, 430, ruler(240), 1, 0, 'ruler or tape', 50)], 'A cart for 10 coins, 1 metre')
lay(U, 'flow.ch2', [(300, 290, paper(380, 380) + dashed([(-130, 120), (-60, 60), (-90, -20), (0, -60), (80, -20), (120, -100)], '#6b7fa0', 4) + ''.join(rect(x - 11, y - 11, 22, 22, c, 3) for (x, y), c in zip([(-130, 120), (-60, 60), (-90, -20), (0, -60), (80, -20)], [RED, BLUE, GREEN, YEL, ORG])) + T(-130, 160, 'home', 's'), 1),
    (620, 200, ruler(220) + T(0, 6, '30 cm', 's'), 1, 90, '', 0), (660, 450, pencil(150), 1, -20, 'pencil', 40)], 'A trip with five stops')
put(U, 'story.3', rect(130, 50, 540, 500, '#fffdf5', 6) + ''.join(thin(150, 130 + k * 40, 650, 130 + k * 40, '#9bb7d4', 2) for k in range(11)) + thin(185, 50, 185, 550, '#e8593b', 2)
    + T(250, 175, 'today', 't') + T(260, 285, 'this year', 't') + T(260, 395, 'long ago', 't') + sc(rect(-35, -22, 70, 44, '#2f5fa8', 3) + thin(-20, -22, -20, 22, '#fff', 2) + thin(0, -22, 0, 22, '#fff', 2) + thin(20, -22, 20, 22, '#fff', 2), 520, 160)
    + sc(el(0, 0, 50, 24, '#f4efe4') + el(40, -14, 16, 14, '#f4efe4') + thin(-30, 24, -30, 46) + thin(30, 24, 30, 46) + poly([(40, -26), (60, -44), (48, -22)], '#bba'), 520, 280)
    + sc(rect(-18, -18, 60, 30, GREEN, 4) + rect(-30, -36, 24, 28, GREEN, 3) + circ(-18, 22, 20, INK) + circ(34, 24, 14, INK), 510, 385) + sc(pencil(160), 700, 560, 1, -45))

# ================= forces =================
F = 'sci.forces.changing-motion.L2'
def sheet_flat(): return '<path class="o" d="M-50,0 L50,-6 L54,6 L-46,12Z" fill="#fff"/>'
def crumple(): return circ(0, 0, 26, '#f4efe4') + ''.join(thin(a, b, a + 14, b + 8, '#aaa', 2) for a, b in ((-12, -10), (0, 4), (-8, 12), (6, -16)))
put(F, 'term.8', T(200, 55, 'flat', 't') + T(600, 55, 'crumpled', 't') + sc(sheet_flat(), 200, 150, 1.6) + sc(crumple(), 600, 140, 1.6)
    + ''.join(arrow(150 + k * 50, 240, 150 + k * 50, 190) for k in range(3)) + ''.join(thin(x, 90, x, 105, '#999', 3) for x in (200,))[:0]
    + T(200, 280, 'air pushes up on the big flat face', 's') + T(600, 280, 'less air pushes on the small ball', 's')
    + f'<rect x="60" y="500" width="680" height="30" fill="#c9b17a" stroke="{INK}" stroke-width="4"/>' + T(400, 585, 'both let go from the same height', 's')
    + thin(400, 70, 400, 480, '#999', 2) + sc(thin(0, 0, 0, 0), 0, 0))
# carrom
def carrom():
    b = rect(-250, -250, 500, 500, '#e0b878', 14) + rect(-220, -220, 440, 440, '#f0d9a0', 6)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): b += circ(sx * 205, sy * 205, 22, '#333')
    b += circ(0, 0, 14, RED) + circ(0, 0, 60, 'none')[:0] + circ(-60, 150, 14, '#222') + circ(185, 130, 14, '#222')
    return b
put(F, 'story.3', T(400, 40, 'Carrom: a bounce off the frame', 't') + sc(carrom(), 400, 310, 1) + circ(150, 460, 18, YEL)
    + f'<path d="M168,448 L270,330 L215,150 L300,55" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 7"/>'[:0]
    + f'<path d="M165,445 L600,545" fill="none"/>'[:0]
    + circ(240, 500, 20, YEL) + '<path class="o n" d="M258,490 L560,420" stroke-dasharray="9 7"/>' + '<path class="o n" d="M560,420 L610,330" stroke-dasharray="9 7"/><path class="o n" d="M610,330 L650,160" marker-end="url(#a)"/>'
    + circ(660, 150, 16, '#222') + circ(400, 310, 14, RED) + T(240, 560, 'striker', 's') + T(640, 235, 'black coin', 's') + T(400, 345, 'queen', 's'))
lay(F, 'flow.e1', [(220, 250, plate(90, '#dde2ea') + circ(0, 0, 14, '#4aa3df'), 1, 0, 'steel plate with a rim + marble', 110), (560, 250, ''.join(g(rect(-8, -60, 16, 120, '#cfd3da', 3), 0, 0)) + '<path class="o n" d="M-120,40 Q0,-60 120,40" style="stroke-width:10"/>', 1, 0, 'curved card wall', 80),
    (330, 460, tumbler(80, 56) + g(tumbler(80, 56), 80, 0), 1, 0, 'steel tumblers hold it', 80), (620, 460, tape(32), 1, 0, 'cellotape', 55), (180, 470, scissors(1.2), 1)], 'Roll a marble round a bend')
lay(F, 'flow.a1', [(130, 230, circ(0, 0, 40, '#cfd3da') + ''.join(thin(a, b, a + 20, b + 14, '#9aa0aa', 3) for a, b in ((-20, -16), (-4, 4), (-26, 10))), 1, 0, 'squashed foil ball', 80),
    (330, 230, '<path class="o" d="M-70,0 L0,-30 L70,0 L0,30Z" fill="#cfd3da"/><path d="M0,-30 L0,30" stroke="#8a919c" stroke-width="3"/>', 1, 0, 'foil bent in half', 70),
    (140, 440, '<ellipse class="o n" cx="0" cy="0" rx="60" ry="22" stroke="#c94a3b" style="stroke-width:6"/>', 1, 0, 'rubber band, stretched', 70), (600, 330, paper(300, 300) + thin(0, -140, 0, 140, '#6b7fa0', 2) + T(-75, -110, 'STAYS', 's') + T(75, -110, 'SPRINGS BACK', 's')[:0] + T(85, -110, 'SPRINGS', 's') + T(85, -88, 'BACK', 's'), 1)], 'Does it stay, or spring back?')
lay(F, 'flow.a2', [(240, 280, bottle(200, 70, '#e9f4fa', None, False), 1, 0, 'open, cap off', 140), (300, 160, rect(-14, -8, 28, 16, BLUE, 3), 0.001, 0), (560, 280, bottle(180, 70, '#e9f4fa', None, True), 1, 0, 'capped: press it', 140)], 'Two empty bottles')
out[f'{F}__flow.a2'] = out[f'{F}__flow.a2'].replace('</svg>', f'{sc(rect(-16,-9,32,18,BLUE,3),150,420)}{arrow(450,280,500,280)}{arrow(670,280,620,280)}</svg>')
lay(F, 'flow.a3', [(400, 130, rect(-300, -14, 600, 28, '#8a8f98', 3), 1, 0, 'wall', 40), (230, 470, circ(0, 0, 18, RED)), ], 'Bounce off the wall')
out[f'{F}__flow.a3'] = out[f'{F}__flow.a3'].replace('</svg>', f'<path d="M180,470 L330,170" class="o n" marker-end="url(#a)"/><path d="M330,170 L480,470" class="o n" stroke-dasharray="9 7" marker-end="url(#a)"/>'
    f'{circ(180,490,18,RED)}{lab(180,545,"rubber ball")}{lab(330,225,"bounce")}{sc(tumbler(60,44),560,470,1,90)}{lab(560,540,"tumbler target")}{sc(slip(50,30),240,320,1,-30)}{sc(slip(50,30),420,320,1,30)}</svg>')
lay(F, 'flow.a4', [(260, 290, sheet_table(400, 300, ['SHAPE', 'SPEED', 'DIRECTION'], 4), 1, 0, 'tally marks in each', 190), (640, 250, rect(-70, -60, 140, 120, '#bfe3f5', 3) + thin(0, -60, 0, 60, INK, 3) + thin(-70, 0, 70, 0, INK, 3), 1, 0, 'kitchen window', 100), (680, 500, pencil(150), 1, -10)], 'Watch what changes motion')
lay(F, 'flow.p1', [(200, 250, rect(-100, -70, 200, 140, '#fffdf5', 4) + thin(0, -70, 0, 70, INK, 3) + T(-50, 10, 'Shape', 's') + T(50, 10, 'Speed', 's'), 1, 0, 'little book: Shape, Speed, Direction', 100),
    (560, 180, crayons(5), 1.1, 0, 'crayons', 80), (160, 450, ball(34), 1, 0, 'ball', 60), (330, 450, circ(0, 0, 30, '#cfd3da'), 1, 0, 'crumple of foil', 60), (520, 450, rect(-70, -9, 140, 18, '#d9d4c0', 8), 1, -15, 'rolled newspaper', 60)], 'My book of changing motion')
lay(F, 'flow.p1x', [(250, 250, rect(-80, 20, 160, 36, WOOD, 4) + g(spoon(150, '#e8e8f0'), 10, 0, 1, -18) + rect(-70, 10, 12, 50, '#e8593b', 2) + circ(75, -48, 14, '#f4efe4'), 1, 0, 'spoon catapult', 100),
    (590, 250, ruler(280) + T(0, 6, 'measuring tape', 's')[:0], 1, 0, 'measuring tape', 50), (570, 420, paper(220, 150, 3), 1, 0, 'chart paper', 100), (300, 470, pencil(150), 1, -10, 'pencil', 40)], 'Spoon catapult')
lay(F, '_drop_c1', [(260, 150, tumbler(60, 40), 1, 90, 'tumbler', 55), (560, 440, ball(26, '#4aa3df'), 1, 0, 'ball', 50), (500, 300, rect(-50, -8, 100, 100, '#e0b878', 2)[:0] + book(100, 100, '#e8593b'), 1, 20, 'book standing up', 80)], 'Round the bend')
out[f'{F}___drop_c1'] = out[f'{F}___drop_c1'].replace('</svg>', f'<path d="M520,420 L330,200" class="o n" stroke-dasharray="9 7"/>{sc(book(130,18,PINK),360,380,1,-60)}{sc(book(46,12,YEL),300,500,1,0)}{sc(book(46,12,GREEN),340,230,1,0)}</svg>')

# ================= push and pull =================
PP = 'sci.forces.push-and-pull.L2'
put(PP, 'story.3', f'<rect x="0" y="470" width="800" height="130" fill="#d8b98a"/>' + thin(400, 150, 400, 470, INK, 8) + rect(310, 440, 180, 36, '#a9794a', 4)
    + thin(190, 180, 610, 180, INK, 6) + thin(400, 150, 400, 180, INK, 6) + thin(190, 180, 170, 300, INK, 3) + thin(190, 180, 230, 300, INK, 3) + thin(610, 180, 570, 300, INK, 3) + thin(610, 180, 650, 300, INK, 3)
    + '<path class="o" d="M120,300 L280,300 L260,330 L140,330Z" fill="#d8b36a"/>' + rect(168, 278, 70, 22, '#b0b6c0', 4) + T(203, 296, 'weight', 's')[:0]
    + '<path class="o" d="M520,350 L680,350 L660,310 L540,310Z" fill="#c9a96e"/>' + '<path class="o" d="M580,330 L620,330 L620,290 L580,290Z" fill="#7a5a3a"/>'[:0]
    + g('<path class="o" d="M0,0 C-30,-5 -40,40 0,45 C40,40 30,-5 0,0Z" fill="#e8d44a"/>', 600, 235, 1.0) + T(190, 360, 'weight', 's') + T(600, 390, 'jute bag and lemon', 's') + T(400, 560, 'two-pan balance', 't')
    + circ(700, 520, 18, RED) + circ(740, 505, 18, RED) + circ(718, 500, 18, '#cf3d27'))
lay(PP, 'flow.c1', [(300, 240, '<path class="o n" d="M0,-80 L0,-110 A12,12 0 1 1 12,-98" style="stroke-width:5"/><path class="o n" d="M-140,10 L0,-80 L140,10Z" style="stroke-width:7"/>', 1, 0, 'plastic hanger', 120),
    (200, 440, rect(-34, -4, 68, 60, '#e8593b', 8) + path('M-18,-4 Q0,-36 18,-4', 'none', 4), 1, 0, 'carry bag', 80), (400, 440, rect(-34, -4, 68, 60, '#4aa3df', 8) + path('M-18,-4 Q0,-36 18,-4', 'none', 4) + rect(-10, 14, 20, 20, '#fff', 3), 1, 0, 'bag + small packet', 90), (620, 400, paper(150, 200, 5), 1, 0, 'mark the two ends', 140), (700, 490, pencil(130), 1, -20)], 'Does the hanger tilt?')

# ================= health: shared pieces =================
SKIN, SKIN2 = '#f2c29b', '#e3a77c'
def fingertip(cx=400, cy=330, s=1):
    b = f'<path class="o" d="M-110,260 L-110,-20 Q-110,-190 0,-190 Q110,-190 110,-20 L110,260Z" fill="{SKIN}"/>'
    for k in range(5): b += f'<path d="M{-70+k*4},{-30-k*14} Q0,{-130-k*10} {70-k*4},{-30-k*14}" fill="none" stroke="{SKIN2}" stroke-width="3"/>'
    return sc(b, cx, cy, s)
def germ(x, y, r=11, f='#7bbf4e'):
    return circ(x, y, r, f) + dot(x - 3, y - 3, 2.2) + dot(x + 4, y + 2, 2.2) + ''.join(thin(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 7), y + math.sin(a) * (r + 7), '#3b7a2c', 2.5) for a in [k * math.pi / 3 for k in range(6)])
def rodgerm(x, y, rot=0, f='#c47ad6'):
    return g(f'<rect class="o" x="-16" y="-7" width="32" height="14" rx="7" fill="{f}" style="stroke-width:3"/>', x, y, 1, rot)
def spikegerm(x, y, r=14): return ''.join(thin(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 9), y + math.sin(a) * (r + 9), '#b22', 3) + circ(x + math.cos(a) * (r + 9), y + math.sin(a) * (r + 9), 3, '#b22') for a in [k * math.pi / 4 for k in range(8)]) + circ(x, y, r, '#e8593b')
def magnifier(x, y, r, body, rot=-45):
    return circ(x, y, r, '#fdfbf2') + body + g(rect(-6, r, 12, 50, '#7a5a3a', 5), x, y, 1, 0)[:0]

H = 'sci.health.safe-at-home.L2'
put(H, 'term.9', fingertip() + f'<path d="M285,230 Q400,205 515,235" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' + ''.join(drop(300 + k * 45, 238 + (k % 2) * 8, .35, RED) for k in range(5)) + T(400, 565, 'cut', 't'), '#f6ecd2')
put(H, 'term.10', fingertip(300, 340, .85) + circ(560, 240, 150, '#fdfbf2') + ''.join(germ(500 + (k % 4) * 38, 190 + (k // 4) * 40 + (k % 3) * 8) for k in range(10)) + f'<path d="M395,235 L430,230" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + T(560, 420, 'germs', 't') + T(560, 468, 'drawn very large', 's'), '#f6ecd2')
put(H, 'term.18', circ(560, 280, 170, '#fdfbf2') + ''.join(germ(480 + k * 40, 240 + (k % 2) * 50, 12, '#7bbf4e') for k in range(4)) + ''.join(rodgerm(500 + k * 55, 330 + (k % 2) * 30, k * 25 - 20) for k in range(4)) + T(560, 500, 'bacteria', 't') + T(560, 540, 'drawn very large', 's')
    + el(150, 300, 70, 40, '#7a5a3a') + ''.join(circ(110 + k * 18, 290 + (k % 3) * 12, 5, '#a9794a') for k in range(7)) + T(150, 380, 'a pinch of soil', 's') + dashed([(210, 290), (390, 270)], INK, 3), '#f6ecd2')
put(H, 'term.31', fingertip() + circ(400, 190, 62, '#f7a9a0') + circ(400, 190, 44, '#e8f4fb') + circ(385, 175, 10, '#fff') + T(400, 575, 'blister', 't'), '#f6ecd2')
def bars(x, y, lab_, v, f):
    return T(x + 100, y - 14, lab_, 's') + rect(x, y, 200, 26, '#fff', 4) + rect(x, y, 200 * v, 26, f, 4)
put(H, 'term.41', T(210, 90, 'a small paper cut', 't') + T(590, 90, 'a pot of boiling water', 't') + bars(110, 220, 'how likely', .65, YEL) + bars(110, 330, 'how bad', .15, GREEN) + bars(490, 220, 'how likely', .35, YEL) + bars(490, 330, 'how bad', .95, RED)
    + thin(400, 70, 400, 400, '#6b7fa0', 3) + T(400, 480, 'Think about both: how likely, and how bad', 's'))
def tomato(): return circ(0, 0, 46, '#e8593b') + poly([(-14, -44), (0, -56), (14, -44), (0, -38)], '#4f9a3a')
def knife(thick=1): return poly([(-10, 0), (130, -10), (130, 8 if thick == 1 else 2), (-10, 22 if thick == 1 else 6)], STEEL) + rect(-70, -4, 64, 22, '#7a5a3a', 6)
put(H, 'expl.3', rect(30, 380, 340, 40, '#a9794a', 4) + rect(430, 380, 340, 40, '#a9794a', 4) + T(200, 70, 'blunt', 't') + T(600, 70, 'sharp', 't')
    + sc(tomato(), 200, 334, 1.2, 0)[:0] + sc(f'<path class="o" d="M-46,0 A46,40 0 1 1 46,0Z" fill="#e8593b"/>', 200, 380) + sc(f'<path class="o" d="M-60,-120 L60,-120 L60,0 L-60,0Z" fill="{STEEL}"/>', 200, 280)[:0]
    + sc(rect(-70, -100, 14, 80, '#7a5a3a', 6) + poly([(-56, -100), (60, -100), (60, 0), (-56, -20)], STEEL) + poly([(60, -100), (66, -100), (66, 0), (60, 0)], '#8a919c'), 200, 330, .8)[:0]
    + g(f'<path class="o" d="M-80,-60 L80,-60 L80,-20 L-80,-20Z" fill="{STEEL}"/>', 200, 300)[:0]
    + g(rect(-100, -30, 70, 20, '#7a5a3a', 6) + poly([(-30, -34), (110, -34), (110, 0), (-30, -4)], STEEL), 200, 285, 1, 8) + thin(110, 330, 70, 340, INK, 3)[:0]
    + f'<path class="o n" d="M110,260 Q60,230 30,265" marker-end="url(#a)"/>' + T(200, 460, 'thick edge: squashes', 's')
    + g(tomato(), 600, 340, 1.3)[:0] + sc(f'<path class="o" d="M-60,0 A60,52 0 1 1 60,0Z" fill="#e8593b"/>', 600, 380)
    + g(rect(-6, -140, 12, 130, '#7a5a3a', 6) + poly([(-6, -140), (-6, -10), (6, -10), (6, -140)], STEEL)[:0], 600, 300)[:0]
    + g(rect(-12, -130, 24, 70, '#7a5a3a', 6) + poly([(-10, -60), (10, -60), (3, 18), (-3, 18)], STEEL), 600, 305) + T(600, 460, 'thin edge: cuts cleanly', 's'))

def nose(cut=True):
    return (f'<path class="o" d="M200,540 Q150,420 250,300 Q330,200 430,170 Q560,130 650,230 Q700,300 640,380 Q600,430 640,540Z" fill="#f6cfa8"/>'
            f'<path class="o" d="M330,520 Q300,430 370,350 Q440,280 520,300 Q580,320 560,400 Q540,470 560,520Z" fill="#f3a9a0"/>')
put(H, 'expl.7', ''.join(rect(15 + k * 195, 80, 185, 340, '#fdf0dc', 10) for k in range(4)) + ''.join(T(107 + k * 195, 470 + 0, t, 's') for k, t in enumerate(['cut: blood', 'platelets plug', 'net of threads', 'scab, new skin']))
    + rect(40, 300, 135, 90, SKIN, 4) + path('M40,300 L175,300 L175,310 L110,330 L40,310Z', RED) + ''.join(drop(70 + k * 30, 270 + (k % 2) * 8, .4, RED) for k in range(4))
    + rect(235, 300, 135, 90, SKIN, 4) + path('M235,300 L370,300 L370,330 L235,330Z', '#f3a9a0') + ''.join(circ(260 + k * 24, 300 + (k % 2) * 12, 11, '#f7d6a0') for k in range(5))
    + rect(430, 300, 135, 90, SKIN, 4) + path('M430,300 L565,300 L565,330 L430,330Z', '#f3a9a0') + ''.join(thin(440 + k * 20, 296, 560 - k * 12, 332, '#6a6a7a', 2) for k in range(7)) + ''.join(thin(560 - k * 20, 296, 440 + k * 12, 332, '#6a6a7a', 2) for k in range(7))
    + rect(625, 300, 135, 90, SKIN, 4) + path('M625,300 L760,300 L760,325 L625,325Z', '#f3a9a0') + el(692, 296, 60, 14, '#8a5a3a') + T(400, 560, 'the body mends itself', 's'))
put(H, 'expl.9', rect(0, 300, 800, 300, '#8a6a4a', 0) + ''.join(circ(30 + (k * 71) % 380, 330 + (k * 43) % 240, 6, '#6a4a30') for k in range(30)) + sc(rect(-8, -80, 16, 160, '#8a8f98', 3) + circ(0, -86, 18, '#8a8f98'), 160, 300, 1, 70)
    + circ(580, 220, 140, '#fdfbf2') + ''.join(rodgerm(520 + (k % 3) * 55, 180 + (k // 3) * 45, k * 30 - 20) for k in range(6)) + dashed([(230, 320), (470, 240)]) + T(160, 520, 'soil', 't') + T(580, 400, 'bacteria live in soil', 's')[:0]
    + T(580, 400, 'bacteria in the soil', 's') + rect(560, 460, 220, 100, '#cfd3da', 6) + sc(f'<path class="o" d="M-40,0 A20,14 0 1 1 -40,0Z" fill="#b5651d"/>', 0, 0)[:0] + rect(590, 495, 130, 22, '#b5651d', 8) + T(670, 548, 'rusty spoon, no bacteria', 's')[:0] + T(670, 590, 'rust only', 's'))
def cupboard(tilt=True):
    return rect(-80, -190, 160, 380, '#b98a56', 6) + ''.join(rect(-70, -170 + k * 90, 140, 80, '#d9a65a', 4) + circ(0, -130 + k * 90, 6, INK) for k in range(4))
put(H, 'expl.18', ground(500, '#c9b17a') + sc(rect(-80, -190, 160, 380, '#b98a56', 6) + rect(-70, -170, 140, 70, '#d9a65a', 4) + rect(-70, -90, 140, 70, '#d9a65a', 4) + rect(-70, -10, 140, 70, '#d9a65a', 4) + rect(-70, 70, 140, 70, '#d9a65a', 4)
    + g(rect(-60, 0, 140, 60, '#e8c07a', 4), 80, 100, 1, 0) + g(rect(-60, 0, 140, 60, '#e8c07a', 4), 90, 20, 1, 0), 200, 300, .9, 8)
    + f'<path class="o n" d="M320,160 Q380,230 350,330" marker-end="url(#a)"/>' + T(220, 570, 'drawers out: the weight is high and forward', 's')
    + sc(f'<path class="o" d="M0,40 Q-60,30 -62,-30 Q-60,-80 0,-80 Q60,-80 62,-30 Q60,30 0,40Z" fill="#e8593b"/>' + circ(0, -105, 28, '#e8c07a') + circ(0, 22, 6, INK), 600, 440, 1.2, -12)
    + f'<path class="o n" d="M690,380 Q720,430 690,470" marker-end="url(#a)"/>' + T(600, 570, 'round doll: low balance, back upright', 's'))
put(H, 'story.3', '<rect width="800" height="600" fill="#f4e6c8"/>' + sc(el(0, 20, 90, 60, '#9aa0aa') + circ(70, -30, 40, '#9aa0aa') + poly([(48, -62), (58, -92), (74, -66)], '#9aa0aa') + poly([(78, -62), (96, -88), (100, -56)], '#9aa0aa'), 300, 330)[:0])
out.pop(f'{H}__story.3'); out.pop(f'{H}__expl.3'); out.pop(f'{PP}__flow.c1'); out.pop(f'{PP}__story.3')
out.pop(f'{H}__expl.9'); out.pop(f'{H}__expl.18')  # redrawn below with simpler composition

# ================= safe touch =================
ST = 'sci.health.safe-touch.L2'
def skin_section(x, y, w, dots, spacing):
    b = rect(x, y, w, 120, '#f2c29b', 6) + rect(x, y + 120, w, 130, '#f6d9c0', 0) + rect(x, y + 120, w, 130, '#f6d9c0', 6)
    for k in range(dots): b += circ(x + 30 + k * spacing, y + 150, 9, '#6bb4e8') + thin(x + 30 + k * spacing, y + 159, x + 30 + k * spacing, y + 230, '#8a6a9a', 3)
    return b
put(ST, 'term.1', skin_section(130, 220, 540, 6, 96) + sc(f'<path class="o" d="M-45,0 L-45,-90 Q-45,-130 0,-130 Q45,-130 45,-90 L45,0Z" fill="{SKIN}"/>', 400, 200, 1) + T(400, 60, 'skin and its sensors', 't') + T(220, 330, 'skin', 's')[:0]
    + T(130, 215, 'skin', 's', 'start')[:0] + T(700, 285, 'skin', 's', 'start') + T(700, 365, 'sensors', 's', 'start') + arrow(690, 360, 600, 372)[:0] + T(400, 560, 'each sensor sends a thread down', 's'))
put(ST, 'term.2', sc(f'<path class="o" d="M-40,0 L-40,-80 Q-40,-120 0,-120 Q40,-120 40,-80 L40,0Z" fill="{SKIN}"/>', 130, 400, 1) + sc(f'<path class="o" d="M0,0 C-8,-40 14,-70 6,-110 C20,-70 26,-30 0,0Z" fill="#fff"/><path d="M0,0 Q6,-60 6,-110" stroke="#c9c2d8" stroke-width="3" fill="none"/>', 130, 296, 1)
    + f'<path d="M130,420 Q200,520 360,470 Q520,420 560,280" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M130,420 Q200,520 360,470 Q520,420 560,280" fill="none" stroke="#ffd24a" stroke-width="7" stroke-linecap="round"/>'
    + arrow(330, 480, 400, 460) + arrow(520, 400, 545, 340)
    + sc(el(0, 0, 100, 70, '#f4b6c6') + ''.join(f'<path d="{d}" fill="none" stroke="#c46f8a" stroke-width="4" stroke-linecap="round"/>' for d in ('M-70,-20 Q-30,-50 0,-20 Q30,-50 60,-20', 'M-80,20 Q-40,0 -10,25 Q30,0 70,25')), 590, 190, 1)
    + T(130, 520, 'fingertip', 's') + T(300, 560, 'nerve', 's') + T(590, 295, 'brain', 's') + T(400, 55, 'a signal travels up the nerve', 't'))
put(ST, 'term.5', sc(f'<path class="o" d="M-70,-120 Q-90,0 -60,100 Q-20,170 40,150 Q100,130 100,60 Q100,-20 60,-60 Q30,-130 -70,-120Z" fill="{SKIN}"/>' + ''.join(el(-62 + k * 34, -128 + abs(k - 2) * 6 + (0 if k else 10), 15, 20, SKIN) for k in range(0)), 400, 380, 1.1)
    + sc(f'<path class="o" d="M0,0 C60,-30 110,-60 130,-20 C100,-10 60,10 0,10 C-40,12 -80,6 -110,-30 C-90,-50 -40,-20 0,0Z" fill="#fff"/><path d="M-110,-30 L110,-20" stroke="#cfc8da" stroke-width="3"/>', 400, 250, 1.4, -10)
    + ''.join(f'<path d="M{480+k*30},{260+k*5} q10,-14 20,0 t20,0" fill="none" stroke="#e8593b" stroke-width="4"/>' for k in range(0)) + ''.join(wl2 for wl2 in [f'<path d="M{300+k*24},300 q8,-14 16,0 t16,0" fill="none" stroke="{ORG}" stroke-width="5" stroke-linecap="round"/>' for k in range(3)]) + T(400, 60, 'a feather touches the sole', 't'))
put(ST, 'term.22', sc(circ(-34, 22, 40, RED) + circ(34, 22, 40, BLUE) + circ(0, -40, 40, YEL) + thin(-20, 5, -8, -12, INK, 8) + thin(20, 5, 8, -12, INK, 8) + thin(-4, 22, 4, 22, INK, 8), 260, 330, 1.5)[:0]
    + circ(260, 300, 190, '#fdfbf2') + ''.join(thin(260, 300, x, y, INK, 8) for x, y in ((200, 340), (320, 340), (260, 230))) + circ(200, 340, 40, RED) + circ(320, 340, 40, BLUE) + circ(260, 230, 40, YEL) + T(260, 530, 'molecule', 't')
    + dashed([(440, 190), (470, 140)])[:0] + el(620, 400, 14, 10, '#d9b36a') + T(620, 440, 'one grain of sand', 's') + T(620, 470, '(much bigger)', 's') + T(260, 80, 'three balls joined', 's')[:0])
def tiny_hand(): return ''
put(ST, 'expl.0', T(200, 70, 'fingertip', 't') + T(600, 70, 'back', 't') + rect(60, 120, 280, 360, '#f2c29b', 14) + rect(460, 120, 280, 360, '#f2c29b', 14)
    + ''.join(circ(95 + (k % 5) * 52, 160 + (k // 5) * 52, 9, '#6bb4e8') for k in range(30)) + ''.join(circ(500 + (k % 2) * 160, 170 + (k // 2) * 150, 9, '#6bb4e8') for k in range(6))
    + T(200, 535, 'sensors close together', 's') + T(600, 535, 'sensors far apart', 's'))
put(ST, 'flow.e1', ''.join(g(pencil(190), 0, 0)[:0] for _ in range(1)) + sc(pencil(220), 280, 330, 1, 90) + sc(pencil(220), 360, 330, 1, 90) + thin(280, 130, 360, 130, INK, 3)[:0]
    + f'<path d="M280,115 L360,115" stroke="{INK}" stroke-width="3"/>' + T(320, 95, '1 cm', 's') + sc(sheet_table(240, 200, ['one', 'two'], 3), 600, 200) + sc(pencil(200), 600, 430, 1, -10) + sc(ruler(240), 320, 500, 1, 0) + T(320, 555, 'ruler', 's') + T(600, 330, 'results table', 's')[:0] + T(400, 40, 'Two points or one?', 't'))
put(ST, 'flow.e2', sc(f'<path class="o" d="M0,0 C60,-30 130,-60 160,-20 C120,-10 70,10 0,10 C-60,12 -110,6 -150,-30 C-120,-50 -50,-20 0,0Z" fill="#fff"/><path d="M-150,-30 L160,-20" stroke="#cfc8da" stroke-width="3"/>', 220, 220, 1, -8)
    + T(220, 300, 'feather', 's') + sc(rect(-170, -150, 340, 260, '#fffdf5', 4) + thin(0, -150, 0, 110, '#6b7fa0', 2) + thin(-170, -60, 170, -60, '#6b7fa0', 2) + T(-85, -95, 'My touch', 's') + T(85, -95, 'Your touch', 's')
    + ''.join(rect(-130 + k * 56, -40, 40, 40, '#fff', 3) + T(-110 + k * 56, -12, str(k + 1), 's') for k in range(5))[:0], 540, 330) + ''.join(rect(425 + k * 40, 330, 34, 34, '#fff', 3) + T(442 + k * 40, 355, str(k + 1), 's') for k in range(5)) + sc(pencil(180), 220, 450, 1, -12))
put(ST, 'flow.a4', rect(120, 70, 320, 150, '#fffdf5', 8) + T(280, 120, '112', 't')[:0] + T(210, 140, '112', 't') + T(360, 140, '1098', 't') + thin(150, 175, 410, 175, '#6b7fa0', 3) + T(280, 200, 'street, well-known place', 's')
    + sc(phone(80, 150, '#444b66'), 600, 300, 1, 8) + sc(pencil(160), 300, 380, 1, -10) + T(280, 50, 'Help card', 't'))

# ================= how diseases spread =================
D = 'sci.health.how-diseases-spread.L2'
def mushroom(): return f'<path class="o" d="M-50,0 Q-50,-60 0,-60 Q50,-60 50,0Z" fill="#b5651d"/>' + ''.join(thin(-40 + k * 13, 2, -40 + k * 13, 14, '#fff', 3) for k in range(7)) + rect(-14, 10, 28, 50, '#f4efe4', 6)
put(D, 'term.4', rect(40, 440, 720, 30, '#a9794a', 4) + sc(mushroom(), 160, 360, 1.6) + sc(rect(-70, -45, 140, 90, '#f0d29a', 14) + ''.join(circ(-40 + k * 26, -10 + (k % 2) * 22, 12 + (k % 3) * 3, '#7f9a6a') for k in range(5)), 400, 390, 1)
    + sc(bowl(80, '#e8dcc8', '#f5ecd8')[:0] + f'<path class="o" d="M-80,0 Q-80,70 0,70 Q80,70 80,0Z" fill="#e8dcc8"/>' + el(0, -26, 76, 36, '#fbf1da') + ''.join(circ(-40 + k * 26, -40 + (k % 2) * 14, 8, '#fff') for k in range(4)), 640, 400, 1)
    + T(160, 510, 'mushroom', 't') + T(400, 510, 'mould', 't') + T(640, 510, 'yeast', 't') + T(400, 70, 'three kinds of fungi', 't'))
def nose_side(): return f'<path class="o" d="M130,520 Q90,300 210,230 Q330,130 470,190 Q640,250 700,420 Q720,500 680,540 L130,540Z" fill="#f6cfa8"/>' + f'<path class="o" d="M230,500 Q210,380 300,310 Q400,250 520,300 Q600,340 600,420 Q600,480 570,500Z" fill="#f3a9a0"/>'
put(D, 'term.6', nose_side() + ''.join(germ(280 + (k % 2) * 30, 475 - (k // 2) * 2, 8) for k in range(3)) + ''.join(germ(300 + (k % 5) * 50, 400 - (k // 5) * 42, 8) for k in range(10)) + ''.join(germ(340 + (k % 6) * 38, 320 + (k // 6) * 0 + (k % 2) * 20, 8) for k in range(6))
    + arrow(250, 470, 250, 400)[:0] + f'<path class="o n" d="M650,470 L650,260" marker-end="url(#a)"/>' + T(130, 90, 'germs', 't', 'start') + T(130, 130, 'more and more germs as they grow', 's', 'start') + T(650, 510, 'start', 's')[:0] + T(400, 585, 'inside the nose', 's'))
put(D, 'term.7', nose_side() + f'<path class="o" d="M130,430 Q70,430 70,470 Q70,500 130,500Z" fill="#e8f4fb"/>'[:0] + ''.join(germ(180 + k * 34, 470 + (k % 2) * 16, 9) for k in range(5)) + el(160, 480, 100, 38, '#e8f4fb', 0, 'fill-opacity=".75"')
    + f'<path class="o" d="M130,540 L130,500 Q180,505 220,520 L220,540Z" fill="#e8f4fb"/>' + drop(110, 560, .8, '#e8f4fb') + T(600, 150, 'mucus', 't') + T(600, 190, 'sticky: germs get stuck and washed out', 's') + arrow(300, 500, 160, 520) + T(400, 585, 'inside the nose', 's')[:0])
def cell_with_strand():
    return circ(0, 0, 150, '#e8f4d8') + f'<path d="M-70,-20 q15,-40 30,0 t30,0 t30,0 t30,0 t30,0" fill="none" stroke="{INK}" stroke-width="6"/>' + ''.join(circ(-55 + k * 30, -16 + (k % 2) * 8, 8, c) for k, c in enumerate([RED, BLUE, YEL, GREEN, ORG, PINK]))[:0]
put(D, 'term.29', sc(circ(0, 0, 160, '#e8f4d8'), 280, 320) + f'<path d="M180,300 q20,-50 40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke="{INK}" stroke-width="7"/>' + circ(200, 285, 11, RED) + circ(260, 285, 11, BLUE) + circ(320, 285, 11, GREEN)
    + T(200, 250, 'gene', 's') + T(260, 250, 'gene', 's') + T(320, 250, 'gene', 's') + sc(circ(0, 0, 50, '#e7b8c8') + ''.join(spikegerm(0, 0, 0) for _ in range(0)) + ''.join(thin(math.cos(a) * 50, math.sin(a) * 50, math.cos(a) * 64, math.sin(a) * 64, '#b22', 3) + circ(math.cos(a) * 64, math.sin(a) * 64, 4, '#b22') for a in [k * math.pi / 5 for k in range(10)])
    + f'<path d="M-24,0 q8,-20 16,0 t16,0 t16,0" fill="none" stroke="{INK}" stroke-width="5"/>', 640, 330) + T(280, 540, 'a tiny cell', 't') + T(640, 440, 'a virus', 't') + T(640, 475, 'with its own short coil', 's'))
put(D, 'term.23', circ(300, 300, 190, '#c9e0f8') + circ(300, 300, 190, 'none')[:0] + circ(300, 300, 60, '#7a5fb5') + circ(270, 290, 22, '#c9b6ee')[:0] + f'<path class="o" d="M470,230 Q420,300 470,370 Q500,300 470,230Z" fill="#fdfbf2"/>' + spikegerm(440, 300, 15)
    + T(300, 530, 'memory cell', 't') + sc(clock(60, 120), 660, 200) + T(660, 290, 'years', 's') + T(660, 70, 'remembers a germ', 's')[:0])
put(D, 'flow.a2', ''.join(rect(30 + k * 125, 80, 115, 150, '#fffdf5', 4) + T(87 + k * 125, 125, str(k + 1), 't') for k in range(6)) + sc(crayons(5), 180, 380, 1.2) + sc(soap(), 380, 380, 1.2) + sc(clock(55, 90), 560, 380) + sc(phone(60, 110, '#444b66'), 690, 380)
    + T(180, 480, 'crayons', 's') + T(380, 480, 'soap', 's') + T(560, 480, 'clock', 's') + T(690, 480, 'phone timer', 's') + T(400, 280, 'six boxes: one step in each', 's'))
put(D, 'flow.a3', ''.join(sc(f'<ellipse class="o n" cx="0" cy="0" rx="40" ry="22" stroke="{c}" style="stroke-width:12"/>', 90 + k * 75, 140 + 10 * math.sin(k)) for k, c in enumerate([RED, BLUE, GREEN, YEL, ORG, PINK, '#8a5fb5', SKY]))
    + sc(scissors(1.5), 200, 360) + sc(tape(40), 420, 360) + sc(pencil(150), 600, 340, 1, -10) + ''.join(sc(rect(-30, -8, 60, 16, c, 3), 500 + k * 70, 470, 1, 10 * k) for k, c in enumerate([RED, BLUE, GREEN]))
    + T(200, 430, 'scissors', 's') + T(420, 430, 'paper tape', 's') + T(600, 400, 'pen', 's') + T(580, 520, 'extra strips', 's') + T(400, 50, 'a paper chain', 't'))
put(D, 'flow.a4', sc(tumbler(150, 100, '#cfe9f6'), 220, 280, 1.1) + sc(tumbler(150, 100, '#e8e4d8'), 440, 280, 1.1) + ''.join(el(420 + (k % 3) * 14, 260 + (k // 3) * 20, 8, 6, '#fff', 0) for k in range(5))
    + T(220, 400, 'clean water', 's') + T(440, 400, 'water with flour', 's') + rect(560, 220, 40, 150, STEEL, 8) + circ(580, 380, 36, STEEL) + sc(circ(0, 0, 60, '#e4e8ee') + circ(0, 0, 40, '#f4f6f9'), 650, 480)[:0] + T(580, 460, 'ladle', 's') + sc(plate(60), 200, 500, 1) + T(200, 590, 'saucer cover', 's'))
put(D, 'flow.a6', sc(rect(-130, -90, 260, 180, '#f6a9c0', 10) + thin(0, -90, 0, 90, '#d7648a', 3) + ''.join(el(-35 + math.cos(a) * 22, -10 + math.sin(a) * 22, 16, 11, '#fff', a * 57) for a in [k * math.pi / 3 for k in range(6)]) + circ(-35, -10, 10, YEL) + path('M45,10 C45,-10 80,-10 80,10 C80,30 62,40 62,50 C62,40 45,30 45,10Z', RED), 250, 260)
    + sc(crayons(5), 560, 200, 1.4, 0) + ''.join(sc(paper(120, 80, 2), 480 + k * 60, 430 + k * 8, 1, k * 12 - 12) for k in range(3)) + T(250, 400, 'get-well card', 's') + T(560, 330, 'crayons', 's') + T(540, 530, 'sheets of paper', 's'))
put(D, 'flow.p1', sc(sheet_table(500, 300, ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5'], 4), 330, 260) + ''.join(tick(160 + k * 33, 200 + 0, .8) for k in range(2)) + sc(pencil(170), 640, 430, 1, -20) + sc(crayons(4), 640, 200, 1.1)
    + sc(soap(), 200, 520, .9) + sc(f'<path class="o n" d="M0,0 L0,-40 Q0,-60 30,-60 L50,-60" style="stroke-width:10"/>' + rect(0, -50, 14, 14, STEEL, 2) + drop(34, -30, .5), 420, 560, 1.1) + T(330, 60, 'key moments across five days', 's')[:0])

# ---- more flat-lays: health ----
def flour_pile(): return f'<path class="o" d="M-40,10 Q-30,-30 0,-34 Q30,-30 40,10Z" fill="#fbf6e8"/>'
lay(D, 'flow.e1', [(180, 190, flour_pile(), 1.3, 0, '2 tablespoons of flour', 70), (400, 190, tumbler(90, 60) + g(tumbler(90, 60), 80, 0), 1, 0, '2 steel tumblers', 80), (620, 190, rect(-80, -55, 160, 110, '#2a2d3a', 4), 1, 0, 'dark paper', 90),
    (180, 430, rect(-60, -34, 120, 68, '#e8d8e8', 10), 1, 0, 'damp cloth + dry cloth', 70), (400, 440, rect(-90, -40, 180, 80, '#f4efe4', 4), 1, 0, 'tray or newspaper', 70), (610, 440, soap(), 1, 0, 'soap and a tap', 60)], 'The powder chain test')
lay(D, 'flow.e2', [(190, 190, plate(55) + g(flour_pile(), 0, 0, 0.8), 1, 0, 'flour on a saucer', 80), (390, 190, ''.join(drop(k * 22 - 33, 0, .6, '#f0d060') for k in range(4)), 1, 0, '4 drops of oil', 50), (600, 190, '<path class="o n" d="M-50,0 L0,0 L0,30" style="stroke-width:12"/>' + rect(-70, 30, 160, 40, STEEL, 8)[:0], 1, 0, 'sink with a tap', 100),
    (190, 440, ''.join(g(rect(-60, -40, 120, 80, '#2a2d3a', 4), k * 20, k * 10) for k in range(2)), 1, 0, '2 sheets of dark paper', 90), (400, 440, clock(50, 80), 1, 0, 'clock with seconds', 75), (610, 440, soap() + g(paper(70, 90, 2), 100, 10), 1, 0, 'soap, paper, pencil', 80)], 'Water or soap?')
lay(D, 'flow.ch1', [(130, 190, rect(-34, -60, 68, 120, '#e9f4fa', 8) + rect(-28, -10, 56, 64, '#b6dcf0', 4) + T(0, 0, '1L', 's'), 1, 0, 'measuring jug', 90), (290, 190, rect(-34, -34, 68, 68, '#e07a5f', 10), 1, 0, 'mug', 60), (450, 190, bottle(130, 50, '#e9f4fa', '#b6dcf0') + circ(0, -66, 4, INK), 1, 0, 'bottle, hole in cap', 100), (630, 190, bowl(50), 1, 0, 'bowl', 60),
    (150, 440, soap() + thin(0, -22, 0, -70, '#8a6a4a', 3), 1, 0, 'soap on a string', 60), (320, 440, rect(-60, -30, 120, 60, '#f4efe4', 10), 1, 0, 'clean towel', 55), (500, 450, tape(30), 1, 0, 'string, paper tape', 55), (680, 450, pencil(130), 1, -15, 'pencil', 45)], 'A hand-washing station')
# ---- safe at home flows ----
def tool_knife(): return poly([(-50, -6), (40, -14), (60, 0), (-50, 10)], STEEL) + rect(-100, -8, 56, 18, '#7a5a3a', 6)
def tool_peeler(): return rect(-60, -8, 70, 16, '#e9a23b', 6) + poly([(10, -18), (40, -14), (40, 14), (10, 18)], STEEL)
def tool_ladle(): return rect(-70, -4, 80, 8, STEEL, 4) + path('M10,0 Q10,36 50,36 Q86,36 86,0Z', STEEL)
def tool_spatula(): return rect(-70, -4, 70, 8, '#7a5a3a', 4) + rect(0, -22, 60, 44, STEEL, 6)
def tool_pin(): return rect(-40, -16, 80, 32, WOOD, 14) + rect(-80, -4, 40, 8, '#a9794a', 4) + rect(40, -4, 40, 8, '#a9794a', 4)
lay(H, 'flow.a1', [(130 + (k % 3) * 270, 160 + (k // 3) * 200, sc(t, 0, 0, 1.2), 1, 0, n, 70) for k, (t, n) in enumerate([(tool_knife(), 'knife'), (tool_peeler(), 'peeler'), (tool_ladle(), 'ladle'), (tool_spatula(), 'spatula'), (tool_pin(), 'rolling pin'), (scissors(1.3), 'scissors')])]
    + [(660, 540, pencil(140), 1, 0)], 'The working part, the holding part')
lay(H, 'flow.a2', [(170, 200, spoon(190, '#c79a5a'), 1, -8, 'wooden spoon', 50), (170, 300, ruler(220), 1, 0, 'ruler', 50), (500, 200, scissors(1.6), 1, 0, 'round-tip scissors', 70), (700, 200, paper(120, 150, 2), 1, 0, 'paper to cut', 100),
    (400, 450, plate(80) + g('<path class="o" d="M-50,0 Q0,-30 55,-6 Q60,10 -46,14Z" fill="#f6e06a"/>', 0, 0), 1, 0, 'banana on a plate', 100)], 'Pretend knives, a real cutting practice')
lay(H, 'flow.a3', [(210, 220, el(0, 30, 60, 70, '#c98a5a') + circ(0, -60, 44, '#c98a5a') + circ(-32, -96, 18, '#c98a5a') + circ(32, -96, 18, '#c98a5a') + circ(-50, 20, 12, RED) + circ(62, 98, 12, ORG), 1, 0, 'soft toy bear, two dot stickers', 130), (540, 150, rect(-60, -30, 120, 60, '#f4efe4', 10), 1, 0, 'clean cloth', 55),
    (680, 150, rect(-40, -10, 80, 20, '#f2c29b', 6), 1, 0, 'plaster strip', 40), (560, 310, tumbler(80, 60, '#b6dcf0'), 1, 0, 'mug of water', 70), (400, 470, bowl(55), 1, 0, 'bowl', 60), (640, 470, clock(50, 100), 1, 0, 'clock', 75)], 'Look after the toy bear: first aid')
lay(H, 'flow.a4', [(190, 270, bottle(200, 70, '#e9f4fa', '#b6dcf0'), 1, 0, '1-litre bottle', 130), (430, 300, sack('#e9c88a') + T(0, 8, '1 kg', 's'), 1.8, 0, '1 kg bag of rice', 100), (670, 270, clock(60, 80), 1, 0, 'seconds clock', 100)], 'Close or far?')
lay(H, '_drop_a5', [(220, 280, rect(-70, -140, 140, 280, '#e0b878', 4) + thin(0, -140, 0, 140, '#c49a58', 3) + T(0, -100, 'CEREAL', 's'), 1, 0, 'tall box', 170), (480, 380, sack('#e9c88a'), 1.3, 0, 'small bag of rice', 70), (620, 150, tape(32), 1, 0, 'tape', 50),
    (560, 300, paper(170, 150) + thin(0, -75, 0, 75, '#6b7fa0', 2), 1, 0, 'bottom, middle, top', 105)], 'Where to put the weight?')
out[f'{H}___drop_a5'] = out[f'{H}___drop_a5'].replace('</svg>', f'<path d="M345,440 L345,430" stroke="none"/>{arrow(450,340,320,420)}{arrow(450,330,320,290)}{arrow(450,320,320,160)}</svg>')
lay(H, 'flow.a6', [(330, 290, paper(380, 420) + ''.join(rect(-150, -150 + k * 62, 30, 30, '#fff', 3) + T(-90, -128 + k * 62, t, 's', 'start') for k, t in enumerate(['the stove', 'the knife rack', 'the cupboard shelf', 'the floor', 'the kettle'])) + tick(-135, -135) + tick(-135, -73) + tick(-135, 51), 1),
    (660, 190, rect(-50, -40, 100, 80, '#555', 6) + circ(-20, -10, 16, '#333') + circ(20, -10, 16, '#333') + T(0, 60, 'cold stove', 's'), 1), (640, 440, pencil(150), 1, -20)], 'A kitchen safety check')
lay(H, 'flow.c1', [(180, 180, '<path class="o" d="M-70,10 L50,-12 L80,0 L50,12 L-70,20Z" fill="#d9d4c0"/>', 1.2, 0, 'stiff card blade', 70), (400, 180, rect(-70, -9, 140, 18, '#a9794a', 8), 1, 0, 'wooden spoon handle', 50), (620, 190, '<path class="o" d="M-60,-30 L60,-30 L60,30 L-60,30Z" fill="#e8dcc0"/>' + thin(-60, -10, 60, -10, INK, 3), 1, 0, 'card folded as a cover', 70),
    (260, 430, tape(36), 1, 0, 'tape', 60), (520, 430, scissors(1.4), 1)], 'A blade with a cover')
lay(H, 'flow.c2', [(260, 270, rect(-60, -140, 120, 280, '#e0b878', 4) + sc(sack('#e9c88a'), 0, 100, 1.2), 1, 0, 'tall box, heavy bag low', 170), (520, 160, sack('#f4efe4'), 1, 0, 'light bag', 55), (610, 160, sack('#f4efe4'), 1, 0), (560, 330, rect(-110, -12, 220, 24, '#c9a96e', 3), 1, 0, 'wider card base', 40), (700, 470, tape(30), 1, 0, 'tape', 50), (440, 470, book(150, 40, '#2f5fa8'), 1, 0, 'big book', 50)], 'A tall box that will not tip')
lay(H, 'flow.c3', [(180, 190, sack('#e9c88a') + T(0, 8, '2 kg', 's'), 1.7, 0, 'bag of rice, 2 kg', 90), (440, 200, rect(-60, -70, 120, 130, '#3a6fc4', 12) + thin(-30, -70, -30, -100, INK, 5) + thin(30, -70, 30, -100, INK, 5), 1, 0, 'school bag with two straps', 100), (680, 200, rect(-70, -30, 140, 60, '#f08ab0', 4), 1, 0, 'dupatta, folded flat', 60),
    (260, 440, rect(-120, -5, 240, 10, '#a9794a', 5), 1, 0, 'broom handle', 40), (560, 440, ''.join(circ(k * 50 - 50, 0, 14, '#f6c744') for k in range(3)), 1, 0, '3 round pencils', 45)], 'Carry the same load three ways')
lay(H, 'flow.e1', [(170, 200, bowl(70, '#e8dcc8', '#f0d9a0'), 1, 0, 'soft atta dough, flattened', 90), (410, 200, ruler(200), 1, 0, 'steel ruler', 45), (630, 200, spoon(140), 1, 0, 'steel spoon', 45), (170, 440, '<path d="M-90,0 Q0,30 90,0" fill="none" stroke="#e8dcc8" stroke-width="5"/>' + g(pencil(70), -100, 0) + g(pencil(70), 100, 0), 1, 0, 'thread + 2 pencils', 50),
    (410, 440, katori(46, '#f0d9a0'), 1, 0, 'cup of atta', 55), (610, 440, sheet_table(160, 130, ['', ''], 3), 1, 0, 'results table', 90)], 'Which cuts the dough best?')

# ---- safe touch flat-lays ----
def hand_sheet(txt):
    return paper(300, 360) + T(0, -150, txt, 's')
def five_fingers(): return ''.join(f'<path class="o" d="M{-80+k*40},40 L{-80+k*40},{-30-abs(k-2)*-10-20} Q{-80+k*40},{-60-(2-abs(k-2))*12} {-70+k*40},{-60-(2-abs(k-2))*12} Q{-60+k*40},{-60-(2-abs(k-2))*12} {-60+k*40},-30 L{-60+k*40},40Z" fill="none" stroke="#6b7fa0" stroke-dasharray="6 5" style="stroke-width:3"/>' for k in range(5))
lay(ST, 'flow.a2', [(280, 290, paper(320, 400) + ''.join(thin(-110, -120 + k * 60, 110, -120 + k * 60, '#6b7fa0', 2) for k in range(5)) + T(0, -150, 'My trusted hand', 's')[:0] + T(0, -160, 'grown-ups I can tell', 's'), 1), (620, 190, crayons(5), 1.2, 0, 'crayons', 90), (640, 440, pencil(160), 1, -20, 'pencil', 40)], 'My trusted hand')
lay(ST, '_drop_a3', [(300, 300, ball(60, '#f4efe4') + ''.join(thin(a, b, a + 28, b + 16, '#aaa', 3) for a, b in ((-30, -20), (-10, 10), (-35, 20), (5, -35))), 1.6, 0, 'a paper ball to roll', 130), (640, 250, rect(-80, -60, 160, 120, '#fff', 6)[:0], 1)], 'No, Go, Tell')
out[f'{ST}___drop_a3'] = out[f'{ST}___drop_a3'].replace('</svg>', f'<path class="o n" d="M390,330 Q520,300 640,350" stroke-dasharray="9 8" marker-end="url(#a)"/>{T(130,480,"No")}{T(250,520,"Go")}{T(370,480,"Tell")}{T(560,330,"roll it across the room")}</svg>')
lay(ST, 'flow.a5', [(300, 300, paper(440, 380, 0) + rect(-190, -40, 80, 60, '#e8593b', 2) + poly([(-200, -40), (-100, -40), (-110, -70), (-190, -70)], '#c33') + rect(-80, -30, 70, 50, '#e8c07a', 2) + rect(20, -20, 60, 40, '#2f5fa8', 2)[:0]
    + rect(10, -70, 90, 90, '#f6e0a0', 2) + T(55, -20, 'SHOP', 's') + rect(120, -30, 80, 50, '#8a9fc4', 2) + T(160, -2, 'BUS', 's') + circ(-60, 70, 36, 'none')[:0] + T(0, 130, 'counter  ·  police booth', 's')
    + f'<circle cx="55" cy="40" r="42" fill="none" stroke="{RED}" stroke-width="5"/><circle cx="-150" cy="-5" r="42" fill="none" stroke="{RED}" stroke-width="5"/>', 1), (650, 220, crayons(5), 1.3, 0, 'crayons', 90), (660, 440, pencil(120), 1, -10)], 'A market map: who can I ask?')
lay(ST, 'flow.p1', [(300, 280, paper(430, 400) + T(0, -150, 'MY BODY SAFETY', 't') + ''.join(rect(-190 + k * 130, -100, 120, 200, '#fff', 4, 'style="stroke-width:3"') + T(-130 + k * 130, 5, f'Day {k+1}', 's') for k in range(3)), 1), (650, 190, crayons(5), 1.2, 0, 'crayons', 90), (650, 420, rect(-60, -40, 120, 80, '#f4efe4', 6) + T(0, 8, 'help card', 's'), 1, 0, 'my help card', 65)], 'My body safety poster')
lay(ST, 'flow.c1', [(240, 270, paper(260, 300) + g(thin(0, 0, 0, 0), 0, 0) + path('M-30,60 L-30,-20 Q-30,-40 -15,-40 L-15,-10 L-12,-60 L2,-60 L2,-10 L6,-70 L20,-70 L20,-10 L26,-50 L40,-50 L36,60Z', '#f4c9a0'), 1, 0, 'sketch of a hand signal', 170),
    (560, 190, rect(-90, -60, 180, 120, RED, 8) + T(0, 12, 'STOP', 't')[:0] + T(0, 14, 'STOP', 't'), 1, 0, 'STOP card', 90), (560, 400, crayons(5), 1.1, 0, 'crayons', 80), (700, 480, pencil(130), 1, -10)], 'A signal to say stop')
# ---- habitats / adaptations / misc ----
HB = 'sci.habitats.habitats.L2'
put(HB, 'term.4', ground(430, '#c9b17a') + sc(f'<path class="o" d="M-150,0 Q-160,-110 -40,-140 Q80,-170 150,-60 Q175,0 150,0Z" fill="#8a8f98"/><path d="M-60,-100 Q-20,-120 20,-100" fill="none" stroke="#aeb3bb" stroke-width="6" stroke-linecap="round"/>', 330, 440, 1.3)
    + ''.join(el(600 + k * 32, 440 + (k % 2) * 16, 14, 10, '#9a9fa8') for k in range(3)) + T(330, 330, 'boulder', 't') + T(630, 520, 'pebbles', 't') + sc(circ(0, 0, 70, '#fdfbf2') + el(0, 0, 40, 30, '#a0a5ae') + el(-10, -4, 12, 6, '#c3c7ce'), 640, 280, 1)[:0])
put(HB, 'term.8', rect(0, 480, 800, 120, '#a9794a', 0) + sc(f'<path class="o" d="M-70,-130 L70,-130 L56,110 L-56,110Z" fill="#d6ecf7"/><path d="M-66,-60 L66,-60 L55,106 L-55,106Z" fill="#9fd4f0"/>' + ''.join(drop((-64 if k % 2 else 64) + (4 if k % 2 else -4) * 0, -90 + k * 28, .3, '#e8f6ff') for k in range(7)), 400, 360, 1.5)
    + ''.join(arrow(120 + k * 0, 150 + k * 60, 275, 200 + k * 50)[:0] for k in range(3)) + ''.join(arrow(110, 160 + k * 70, 235, 200 + k * 70) + arrow(690, 160 + k * 70, 565, 200 + k * 70) for k in range(3)) + T(400, 80, 'condensation', 't') + T(400, 115, 'water from the air collects on the cold glass', 's') + T(400, 585, 'a cold glass', 's')[:0], '#f6ecd2')
lay(HB, 'flow.a2', [(200, 250, el(0, 0, 70, 46, '#c4673a') + ''.join(circ(-30 + k * 20, -4 + (k % 2) * 8, 4, '#a24f2a') for k in range(4)), 1.2, 0, 'two pieces of brick', 90), (560, 250, rect(-100, -80, 200, 160, '#2a2d3a', 4) + path('M-80,0 Q0,-24 80,0', 'none', 6).replace('stroke:', 'x:')[:0] + f'<path d="M-80,0 L80,0" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>', 1, 0, 'black paper, red line of dust', 110), (380, 470, el(0, 0, 46, 24, '#4a3526') + ''.join(circ(-24 + k * 14, -6 + (k % 2) * 8, 4, '#5e4532') for k in range(4)), 1.3, 0, 'pinch of dark soil', 55)], 'Rub brick, watch the dust')
lay(HB, 'flow.p1', [(260, 290, rect(-170, -130, 170, 260, '#fffdf5', 4) + rect(0, -130, 170, 260, '#fffdf5', 4) + el(85, 40, 70, 34, '#7cc4ee') + el(60, 36, 14, 10, '#4f9a3a') + T(85, -90, 'pond', 's') + T(-85, -90, 'sea', 's')[:0], 1, 0, 'my habitat book: pond page', 160), (600, 180, crayons(5), 1.2, 0, 'crayons', 90), (640, 410, rect(-30, -50, 60, 100, '#e8c07a', 6) + T(0, 8, 'glue', 's'), 1, 0, 'glue stick', 75)], 'My habitat book')
AD = 'sci.habitats.adaptations.L2'
put(AD, 'term.6', f'<rect width="800" height="330" fill="#f8d6a0"/>' + sc(sunrays(0, 0, 36), 600, 130) + f'<path class="o" d="M-10,330 Q100,230 250,300 Q380,200 520,280 Q650,230 810,300 L810,600 L-10,600Z" fill="#e6b36a"/><path class="o" d="M-10,450 Q150,360 330,430 Q500,370 650,440 Q760,400 810,430 L810,600 L-10,600Z" fill="#d9a05a"/>'
    + ''.join(sc(f'<path d="M0,0 L-10,-34 M0,0 L8,-40 M0,0 L-24,-22 M0,0 L22,-26" stroke="#5e7a3a" stroke-width="4" stroke-linecap="round" fill="none"/>', 120 + k * 260, 480 + (k % 2) * 40, 1.4) for k in range(3)) + ''.join(g(f'<path d="M0,0 l4,-6 l4,6 M4,-6 l0,-10" stroke="{INK}" stroke-width="2" fill="none"/>', 330 + k * 14, 520 + (k % 2) * 8) for k in range(5)) + T(400, 50, 'Thar Desert dunes at sunset', 't'))
lay(AD, 'flow.c1', [(160, 200, g(bottle(110, 56, '#e9f4fa', '#bfe3f5', True), 0, 0) , 1, 0, 'bottle fish', 90), (400, 220, sc(tumbler(110, 120, '#9fd4f0'), 0, 0) + T(0, 8, 'water', 's')[:0], 1.4, 0, 'bucket of water', 110), (640, 200, spoon(120), 1, 0, 'teaspoon', 50), (180, 440, ''.join(g(coin(14), k * 30, (k % 2) * 8) for k in range(4)), 1, 0, 'extra coins or small stones', 50),
    (440, 450, '<path class="o" d="M-40,-20 L40,-20 L30,40 L-30,40Z" fill="#e9f4fa" fill-opacity=".8"/>', 1, 0, 'small bag', 70), (650, 450, '<ellipse class="o n" cx="0" cy="0" rx="34" ry="14" stroke="#c94a3b"/>', 1, 0, 'rubber band', 50)], 'Make the bottle fish hover')

EX = 'sci.health.exercise-and-rest.L2'
def cloud(s): return el(0, 0, 80 * s, 50 * s, '#fff') + el(-50 * s, 14 * s, 44 * s, 30 * s, '#fff') + el(50 * s, 14 * s, 44 * s, 30 * s, '#fff')
put(EX, 'expl.1', ''.join(sc(cloud(1.2 - k * .22), 150 + k * 175, 270) + T(150 + k * 175, 430, f'{k+1} minute' + ('s' if k else ''), 't') for k in range(4)) + sc(clock(55, 0)[:0] + circ(0, 0, 40, '#fff') + thin(0, 0, 0, -28, INK, 4) + thin(0, -48, 0, -44, INK, 3) + rect(-6, -56, 12, 8, STEEL, 2), 60, 120)[:0]
    + sc(circ(0, 0, 40, '#fff') + thin(0, 0, 0, -26, INK, 4) + thin(0, 0, 18, 6, RED, 3) + rect(-8, -58, 16, 14, STEEL, 3), 90, 120) + T(400, 85, 'the breath cloud gets smaller as we rest', 't')[:0] + T(400, 520, 'breath clouds as we rest', 's'))
FD = 'sci.food.healthy-food.L2'
put(FD, 'term.8', sc(plate(210, '#dde2ea') + circ(0, 0, 160, '#eef1f5'), 400, 310) + circ(300, 270, 38, '#f0a030') + circ(300, 270, 38, 'none')[:0] + sc(poly([(-50, -26), (50, -26), (50, 26), (-50, 26)], '#8a5a2a')[:0] + rect(-52, -28, 104, 56, '#b5742d', 6) + thin(-52, 0, 52, 0, '#8a5a2a', 3), 440, 260, 1, -8)
    + ''.join(el(330 + k * 40, 390 + (k % 2) * 14, 22, 12, '#f0d060', k * 20) for k in range(3)) + sc(rect(-70, -26, 140, 52, '#fff', 4) + T(0, 8, 'Treat', 't'), 400, 545) + T(400, 60, 'a treat on the plate', 't')[:0])
HT = 'sci.energy.heat.L2'
put(HT, 'story.4', rect(0, 380, 800, 220, '#d9b98a', 0) + f'<rect x="0" y="0" width="800" height="380" fill="#f6ecd2"/>' + sc(rect(-190, -40, 380, 200, STEEL, 16) + rect(-170, -20, 340, 150, '#fff8e6', 8) + ''.join(poly([(-120 + k * 90, 90), (-80 + k * 90, 20), (-40 + k * 90, 90)], '#e8b94a') for k in range(3)) + rect(-200, -64, 400, 26, '#b3bbca', 8)[:0] + path('M-190,-30 Q-195,-100 -130,-120 L-110,-60Z', '#f7f2e4'), 400, 400, 1)
    + ''.join(f'<path d="M{330+k*70},300 q-12,-24 0,-48 t0,-48" fill="none" stroke="#b9c2cc" stroke-width="6" stroke-linecap="round"/>' for k in range(3)) + T(400, 80, 'folded dosas under a cotton cloth', 't') + T(400, 590, 'steel box, cloth folded over the side', 's'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    out = {k: v for k, v in out.items() if not k.split('__')[1].startswith('_drop')}
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
