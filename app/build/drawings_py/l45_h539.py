"""Code-drawn flat-lays and diagrams for Science units (water, weather, what-is-life, animals, chemistry, community).
python3 app/build/drawings_py/l45_h539.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WATER, MUD, WOOD, PAPER = '#8fd0f0', '#b07a4a', '#f1dcae', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd54a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def cloud(x, y, s=1, f='#fff'):
    return g(f'<path class="o" d="M-70,25 A30,30 0 0 1 -55,-25 A40,40 0 0 1 20,-40 A35,35 0 0 1 65,-5 A28,28 0 0 1 60,25Z" fill="{f}"/>', x, y, s)
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def tree(x, y, s=1):
    return g(rect(-10, -10, 20, 70, BROWN, 4) + circ(0, -40, 50, '#5fae4a') + circ(-30, -15, 34, '#6fbf4a') + circ(30, -15, 34, '#6fbf4a'), x, y, s)

# ================= objects: each drawn in about a 120x110 box centred on 0,0 =================
def sheet(w=84, h=104, lines=3, word=None):
    b = rect(-w/2, -h/2, w, h, PAPER, 4)
    if word: b += T(0, 8, word, 's')
    else:
        for i in range(lines): b += thin(-w/2+12, -h/2+22+i*20, w/2-12, -h/2+22+i*20, '#9aa', 3)
    return b
def O_tumbler(water=None, ice=False):
    b = path('M-30,-45 L30,-45 L24,48 L-24,48Z', STEEL)
    if water: b += path('M-28,-14 L28,-14 L24,48 L-24,48Z', water)
    if ice: b += rect(-20, -25, 18, 18, '#e8f6ff', 3) + rect(2, -18, 18, 18, '#e8f6ff', 3)
    return b + thin(-18, -38, -15, 30, '#fff', 4)
O = {}
O['tumbler'] = O_tumbler
O['tumbler_water'] = lambda: O_tumbler(WATER)
O['tumbler_ice'] = lambda: O_tumbler(WATER, True)
O['tumbler_clear'] = lambda: path('M-30,-45 L30,-45 L24,48 L-24,48Z', '#e8f6ff') + path('M-28,-10 L28,-10 L24,48 L-24,48Z', WATER)
O['tumbler_warm'] = lambda: path('M-30,-45 L30,-45 L24,48 L-24,48Z', '#e8f6ff') + path('M-28,-10 L28,-10 L24,48 L-24,48Z', '#f3b27a')
O['glass_muddy'] = lambda: path('M-30,-45 L30,-45 L24,48 L-24,48Z', '#e8f6ff') + path('M-28,-10 L28,-10 L24,48 L-24,48Z', MUD)
O['glass_empty'] = lambda: path('M-30,-45 L30,-45 L24,48 L-24,48Z', '#e8f6ff') + thin(-20, -36, -17, 30, '#fff', 4)
O['bowl'] = lambda: path('M-55,-10 L55,-10 Q50,45 0,45 Q-50,45 -55,-10Z', STEEL) + el(0, -10, 55, 10, '#e6e9ef')
O['bowl_salt'] = lambda: path('M-45,0 L45,0 Q40,40 0,40 Q-40,40 -45,0Z', '#fff') + el(0, 0, 45, 9, '#f3f3f3') + path('M-30,0 Q0,-24 30,0Z', '#fff')
O['bowl_clay'] = lambda: path('M-55,-5 L55,-5 Q50,32 0,32 Q-50,32 -55,-5Z', '#c9744a') + el(0, -5, 55, 10, '#e2a57e') + el(0, -5, 42, 6, WATER)
O['bowl_rice'] = lambda: path('M-45,-5 L45,-5 Q40,38 0,38 Q-40,38 -45,-5Z', STEEL) + path('M-40,-5 Q0,-38 40,-5Z', '#fffbe8') + ''.join(el(x, y, 5, 2.5, '#e8dfc0', 20) for x, y in ((-15, -12), (5, -18), (18, -10), (-3, -6)))
O['plate'] = lambda: el(0, 0, 58, 40, STEEL) + el(0, 0, 38, 25, '#e6e9ef')
O['plate_clean'] = lambda: el(0, 0, 58, 40, '#fff') + el(0, 0, 38, 25, '#f0f0f0')
O['bottle'] = lambda: path('M-14,-52 L14,-52 L14,-34 Q32,-22 32,0 L32,48 L-32,48 L-32,0 Q-14,-22 -14,-34Z', '#d7f0fb') + rect(-12, -60, 24, 12, RED, 3) + thin(-22, 0, -22, 38, '#fff', 4)
O['bottle_half'] = lambda: path('M-14,-30 L14,-30 L14,-14 Q32,-4 32,12 L32,48 L-32,48 L-32,12 Q-14,-4 -14,-14Z', '#d7f0fb') + rect(-12, -38, 24, 12, RED, 3)
O['bottle_big'] = lambda: path('M-14,-52 L14,-52 L14,-30 Q36,-20 36,0 L36,48 L-36,48 L-36,0 Q-14,-20 -14,-30Z', '#d7f0fb') + path('M-36,0 L36,0 L36,48 L-36,48Z', WATER) + rect(-12, -60, 24, 12, RED, 3)
O['bottle_cut'] = lambda: path('M-40,-30 L40,-30 L32,48 L-32,48Z', '#d7f0fb') + thin(-26, -22, -22, 38, '#fff', 4)
O['bottle_pin'] = lambda: O['bottle']() + circ(0, -57, 2.5, INK)
O['bottle_cap_straw'] = lambda: el(0, 30, 30, 10, RED) + thin(0, 30, 8, -45, '#e8a317', 7)
O['bucket'] = lambda: path('M-45,-30 L45,-30 L36,50 L-36,50Z', BLUE) + el(0, -30, 45, 9, '#7cc2ee') + path('M-45,-30 Q0,-80 45,-30', 'none', 4)
O['jug'] = lambda: path('M-30,-40 L30,-40 L36,48 L-36,48Z', '#e8f6ff') + path('M-34,-5 L34,-5 L36,48 L-36,48Z', WATER) + path('M30,-30 Q58,-30 55,0 Q52,22 34,24', 'none', 5)
O['jug_mud'] = lambda: path('M-30,-40 L30,-40 L36,48 L-36,48Z', '#e8f6ff') + path('M-34,-10 L34,-10 L36,48 L-36,48Z', '#b9633f') + path('M30,-30 Q58,-30 55,0 Q52,22 34,24', 'none', 5)
O['ruler'] = lambda: g(rect(-58, -14, 116, 28, '#f6c744', 3) + ''.join(thin(-50 + i * 10, -14, -50 + i * 10, -6 if i % 5 else 0, INK, 2) for i in range(11)), 0, 0, 1, -8)
O['pencil'] = lambda: g(rect(-55, -8, 85, 16, YEL, 2) + poly([(30, -8), (55, 0), (30, 8)], '#f1dcae') + poly([(48, -3), (55, 0), (48, 3)], INK) + rect(-62, -8, 10, 16, PINK, 2), 0, 0, 1, -20)
O['paper'] = lambda: sheet()
O['paper_pencil'] = lambda: g(sheet(), -10, 0, 1) + g(O['pencil'](), 30, 20, .8, 10)
O['paper_table'] = lambda: rect(-55, -48, 110, 96, PAPER, 4) + ''.join(thin(-55, -48 + i * 24, 55, -48 + i * 24, INK, 2) for i in range(1, 4)) + ''.join(thin(-55 + i * 36.6, -48, -55 + i * 36.6, 48, INK, 2) for i in range(1, 3))
O['cloth'] = lambda: poly([(-50, -35), (45, -42), (55, 30), (-45, 40)], '#f8f3e4') + thin(-40, -20, 40, -26, '#e3dcc4', 3) + thin(-38, 0, 44, -4, '#e3dcc4', 3) + thin(-36, 22, 46, 18, '#e3dcc4', 3)
O['cloth_wet'] = lambda: poly([(-50, -35), (45, -42), (55, 30), (-45, 40)], '#cfe3ee') + drop(0, 5, .6)
O['cup'] = lambda: path('M-28,-30 L28,-30 L22,36 L-22,36Z', '#ffffff') + path('M28,-20 Q50,-20 46,0 Q42,12 24,12', 'none', 5)
O['cup_ml'] = lambda: O['cup']() + ''.join(thin(-14, -14 + i * 12, -4, -14 + i * 12, INK, 2) for i in range(4)) + path('M-24,0 L26,0 L22,36 L-22,36Z', WATER)
O['spoon'] = lambda: g(el(40, 0, 20, 13, STEEL) + rect(-55, -4, 85, 9, STEEL, 4), 0, 0, 1, -25)
O['ice'] = lambda: rect(-45, -25, 34, 34, '#e8f6ff', 5) + rect(-5, -15, 34, 34, '#e8f6ff', 5) + rect(-25, 14, 34, 30, '#e8f6ff', 5) + thin(-38, -18, -30, -18, '#fff', 3)
O['phone'] = lambda: rect(-30, -52, 60, 104, '#2b3050', 10) + rect(-24, -44, 48, 80, '#bfe3f5', 4) + circ(0, 44, 4, '#fff')
O['phone_timer'] = lambda: rect(-30, -52, 60, 104, '#2b3050', 10) + rect(-24, -44, 48, 80, '#bfe3f5', 4) + circ(0, -8, 17, '#fff') + thin(0, -8, 0, -20, INK, 3) + thin(0, -8, 8, -4, INK, 3) + circ(0, 44, 4, '#fff')
O['phone_cam'] = lambda: rect(-30, -52, 60, 104, '#2b3050', 10) + circ(-8, -34, 10, '#555') + circ(-8, -34, 5, '#9ad') + circ(8, -34, 4, '#aaa')
O['pot_plant'] = lambda: path('M-30,5 L30,5 L22,50 L-22,50Z', '#c9744a') + ''.join(g(el(0, -28, 9, 22, '#5fae4a'), 0, 5, 1, a) for a in (-55, -25, 0, 25, 55)) + thin(0, 5, 0, -20, '#3b7a2e', 4)
O['bag'] = lambda: path('M-40,-30 Q-50,0 -42,40 L42,40 Q50,0 40,-30Z', 'rgba(220,240,250,.7)') + path('M-30,-30 Q0,-45 30,-30', 'none', 3)
O['band'] = lambda: f'<ellipse cx="0" cy="0" rx="34" ry="22" fill="none" stroke="{RED}" stroke-width="9"/><ellipse cx="0" cy="0" rx="34" ry="22" fill="none" stroke="{INK}" stroke-width="2"/>'
O['clock'] = lambda: circ(0, 0, 46, '#fff') + thin(0, 0, 0, -30, INK, 5) + thin(0, 0, 22, 10, INK, 5) + ''.join(thin(*pol(0, 0, 36, a), *pol(0, 0, 42, a), INK, 3) for a in range(0, 360, 90))
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
O['calc'] = lambda: rect(-35, -50, 70, 100, '#555a70', 8) + rect(-28, -42, 56, 22, '#cfe9d0', 3) + ''.join(circ(-18 + c * 18, -4 + r * 18, 6, '#e8e8e8') for r in range(3) for c in range(3))
O['tray'] = lambda: path('M-58,-30 L58,-30 L50,35 L-50,35Z', STEEL) + path('M-48,-22 L48,-22 L42,27 L-42,27Z', '#e6e9ef')
O['magnifier'] = lambda: circ(-12, -12, 30, 'rgba(200,235,250,.8)') + g(rect(0, -6, 48, 12, BROWN, 5), 12, 12, 1, 45)
O['coin'] = lambda: circ(0, 0, 28, '#d9d9df') + circ(0, 0, 19, '#c4c4cc') + T(0, 8, '1', 's')
O['leaf'] = lambda: g(el(0, 0, 50, 26, '#5fae4a') + thin(-45, 0, 45, 0, '#2f7a2a', 3), 0, 0, 1, -25)
O['dryleaf'] = lambda: g(el(0, 0, 50, 26, '#b7863a') + thin(-45, 0, 45, 0, '#6b4a1a', 3), 0, 0, 1, -25)
O['seed'] = lambda: el(-12, 6, 15, 10, '#7aa83a', 20) + el(18, -8, 15, 10, '#7aa83a', -15)
O['sprouts'] = lambda: el(-22, 20, 14, 9, '#7aa83a', 10) + path('M-22,12 Q-15,-12 -26,-26', 'none', 4) + el(24, 16, 14, 9, '#7aa83a', -10) + path('M24,8 Q34,-14 20,-30', 'none', 4)
O['candle'] = lambda: rect(-14, -20, 28, 62, '#fff2c8', 3) + path('M0,-52 Q12,-34 0,-24 Q-12,-34 0,-52Z', '#f6a31a') + thin(0, -24, 0, -20, INK, 3)
O['candle_plate'] = lambda: el(0, 38, 50, 14, STEEL) + rect(-12, -22, 24, 56, '#fff2c8', 3) + path('M0,-52 Q11,-36 0,-26 Q-11,-36 0,-52Z', '#f6a31a')
O['matches'] = lambda: rect(-35, -22, 70, 44, '#e8593b', 4) + rect(-28, -14, 56, 28, '#fff', 3) + T(0, 8, 'M', 's')
O['torch'] = lambda: g(rect(-35, -14, 55, 28, '#4a68c0', 4) + poly([(20, -14), (46, -26), (46, 26), (20, 14)], '#999') + poly([(46, -22), (80, -40), (80, 40), (46, 22)], 'rgba(255,230,120,.7)'), -10, 0, .85, -20)
O['tape'] = lambda: circ(0, 0, 38, '#f6c744') + circ(0, 0, 18, CREAM) + poly([(30, 20), (62, 34), (56, 46), (24, 32)], '#f6c744')
O['card'] = lambda: rect(-50, -34, 100, 68, '#f4a6b8', 4) + thin(-34, -10, 34, -10, INK, 3) + thin(-34, 8, 20, 8, INK, 3)
O['marble'] = lambda: circ(0, 0, 24, '#7bc0e8') + path('M-14,-6 Q-6,-18 8,-14', 'none', 3, '#fff')
O['string'] = lambda: circ(0, 0, 30, '#e9c46a') + circ(0, 0, 22, '#d9a93a') + path('M0,0 m-10,-14 q24,-10 20,12 q-4,14 -24,4', 'none', 3) + path('M28,10 Q50,24 60,50', 'none', 3)
O['tapemeasure'] = lambda: circ(0, 0, 38, '#f6c744') + circ(0, 0, 10, CREAM) + rect(30, 12, 30, 10, '#fff', 2) + thin(36, 12, 36, 18, INK, 2) + thin(44, 12, 44, 18, INK, 2) + thin(52, 12, 52, 18, INK, 2)
O['pebbles'] = lambda: el(-22, 10, 22, 15, '#9a9aa0', 10) + el(20, 0, 20, 14, '#b4b0a6', -15) + el(5, 30, 17, 12, '#85858c', 5)
O['pebble'] = lambda: el(0, 5, 26, 18, '#9a9aa0', 10)
O['balloon'] = lambda: path('M0,-50 Q40,-50 36,-10 Q30,28 0,30 Q-30,28 -36,-10 Q-40,-50 0,-50Z', RED) + poly([(-6, 30), (6, 30), (0, 40)], RED) + path('M0,40 Q-10,50 0,60', 'none', 3)
O['ball'] = lambda: circ(0, 0, 42, '#fff') + poly([(0, -14), (13, -4), (8, 12), (-8, 12), (-13, -4)], INK) + thin(0, -14, 0, -42, INK, 3) + thin(13, -4, 40, -12, INK, 3) + thin(-13, -4, -40, -12, INK, 3)
O['pump'] = lambda: rect(-12, -50, 24, 56, '#4a68c0', 3) + thin(0, -50, 0, -58, INK, 5) + rect(-30, -62, 60, 10, '#333', 4) + rect(-40, 6, 80, 12, '#4a68c0', 4) + thin(0, 18, 0, 46, INK, 4)
O['scale'] = lambda: path('M-55,20 L55,20 L50,45 L-50,45Z', '#c0c6d6') + rect(-30, -10, 60, 28, '#bfe3f5', 3) + T(0, 12, '250 g', 's') 
O['soap'] = lambda: rect(-42, -24, 84, 48, '#f4a6b8', 14) + T(0, 8, 'SOAP', 's')
O['crayons'] = lambda: ''.join(g(rect(-40, -7, 80, 14, c, 2) + poly([(40, -7), (52, 0), (40, 7)], c), 0, -36 + i * 24, 1, 0) for i, c in enumerate((RED, YEL, BLUE, GREEN)))
O['box'] = lambda: poly([(-50, -20), (0, -40), (50, -20), (0, 0)], '#d9a96a') + poly([(-50, -20), (0, 0), (0, 48), (-50, 28)], '#c0904e') + poly([(0, 0), (50, -20), (50, 28), (0, 48)], '#b07f3e')
O['box_door'] = lambda: O['box']() + poly([(8, 8), (30, -2), (30, 30), (8, 38)], '#6b4a2a')
O['books'] = lambda: rect(-48, 10, 96, 24, BLUE, 3) + rect(-44, -14, 88, 24, RED, 3) + rect(-48, -38, 92, 24, GREEN, 3)
O['book'] = lambda: rect(-45, -30, 90, 60, '#4aa3df', 4) + rect(-45, -30, 12, 60, '#2d7bb0', 3) + thin(-20, -8, 30, -8, '#fff', 3)
O['notebook'] = lambda: rect(-42, -50, 84, 100, '#f28c28', 5) + rect(-34, -42, 68, 84, '#fff', 3) + ''.join(thin(-28, -26 + i * 18, 28, -26 + i * 18, '#9aa', 2) for i in range(4))
O['dropper'] = lambda: g(rect(-6, -40, 12, 60, '#d7f0fb', 3) + path('M-12,-40 Q0,-70 12,-40Z', RED) + poly([(-6, 20), (6, 20), (0, 36)], '#d7f0fb'), 0, 0, 1, 25)
O['straw'] = lambda: g(rect(-55, -5, 110, 10, '#e8593b', 3), 0, 0, 1, -20)
O['foil'] = lambda: poly([(-50, -30), (50, -38), (56, 30), (-44, 38)], '#dfe3ea') + thin(-30, -10, 20, -14, '#fff', 3) + thin(-20, 14, 36, 10, '#fff', 3)
O['moongs'] = lambda: ''.join(el(x, y, 11, 7, '#6b9a2a', a) for x, y, a in ((-20, -10, 20), (4, -16, -30), (22, 0, 10), (-8, 8, 40), (10, 20, -20), (-26, 20, 0), (30, 24, 30)))
O['jar'] = lambda: rect(-32, -40, 64, 86, '#e8f6ff', 10) + rect(-28, -54, 56, 16, '#8f8f98', 4)
O['soil'] = lambda: path('M-45,25 Q-45,-20 0,-20 Q45,-20 45,25Z', '#7a4e2a') + el(0, 25, 45, 7, '#5a3818')
O['soil_cup'] = lambda: path('M-30,-25 L30,-25 L24,40 L-24,40Z', '#f5f0e0') + path('M-28,-12 L28,-12 L24,40 L-24,40Z', '#7a4e2a')
O['neem'] = lambda: ''.join(g(el(0, -20, 8, 24, '#8a9a3a'), 0, 20, 1, a) for a in (-60, -30, 0, 30, 60)) + thin(0, 20, 0, 40, '#6b4a1a', 4)
O['feather'] = lambda: g(el(0, 0, 55, 14, '#e8e0d0') + thin(-55, 0, 55, 0, INK, 3), 0, 0, 1, -30)
O['car'] = lambda: path('M-50,10 L-40,-14 L-10,-24 L20,-24 L40,-10 L52,10 L52,24 L-50,24Z', RED) + poly([(-34, -10), (-10, -18), (-10, 4), (-36, 4)], '#bfe3f5') + circ(-28, 26, 13, '#333') + circ(34, 26, 13, '#333')
O['lorry'] = lambda: rect(-50, -18, 70, 40, '#4aa3df', 4) + rect(20, -4, 30, 26, RED, 4) + circ(-30, 26, 11, '#333') + circ(34, 26, 11, '#333') + rect(-36, -34, 36, 18, '#fff', 3) + T(-18, -20, 'DAL', 's')
O['robot'] = lambda: rect(-26, -30, 52, 70, STEEL, 6) + rect(-20, -54, 40, 28, STEEL, 6) + circ(-8, -42, 5, '#fff') + circ(8, -42, 5, '#fff') + thin(0, -54, 0, -66, INK, 3) + circ(0, -68, 4, RED) + rect(-46, -20, 18, 8, STEEL, 3) + rect(28, -20, 18, 8, STEEL, 3) + rect(-18, 40, 14, 14, STEEL, 2) + rect(4, 40, 14, 14, STEEL, 2)
O['blocks'] = lambda: rect(-45, 14, 36, 30, RED, 3) + rect(-6, 14, 36, 30, YEL, 3) + rect(-26, -16, 36, 30, BLUE, 3) + rect(14, -16, 36, 30, GREEN, 3) + rect(-6, -46, 36, 30, ORG, 3)
O['scissors'] = lambda: g(el(0, 0, 50, 8, STEEL, 25) + el(0, 0, 50, 8, STEEL, -25) + circ(-40, 22, 12, 'none') + circ(-40, -22, 12, 'none'), 0, 0, 1, 0)
O['glue'] = lambda: rect(-18, -28, 36, 70, '#fff', 8) + rect(-10, -48, 20, 22, ORG, 3) + rect(-18, -6, 36, 22, BLUE, 2) + T(0, 12, 'GLUE', 's')
O['thread'] = lambda: circ(0, 0, 26, '#c04a4a') + rect(-18, -26, 36, 52, '#c04a4a', 6) + thin(-18, -10, 18, -10, '#8a2a2a', 2) + thin(-18, 10, 18, 10, '#8a2a2a', 2)
O['dish_clay'] = lambda: path('M-58,-5 L58,-5 Q52,34 0,34 Q-52,34 -58,-5Z', '#c9744a') + el(0, -5, 58, 11, '#e2a57e')
O['brick'] = lambda: rect(-50, -22, 100, 44, '#c0583a', 4) + ''.join(el(x, 0, 6, 4, '#a04830') for x in (-30, 0, 30))
O['spray'] = lambda: rect(-22, -20, 44, 66, '#bfe3f5', 8) + rect(-12, -40, 34, 20, '#4a68c0', 4) + rect(-22, -44, -10, 8, '#4a68c0', 2)
O['marker'] = lambda: g(rect(-45, -9, 70, 18, '#333', 4) + rect(25, -7, 22, 14, RED, 2), 0, 0, 1, -15)
O['bread'] = lambda: path('M-45,10 Q-45,-30 0,-30 Q45,-30 45,10 L45,30 L-45,30Z', '#e8b86a')
O['tulsi'] = O['pot_plant']
O['cushion'] = lambda: rect(-50, -38, 100, 76, PINK, 22) + circ(0, 0, 5, '#c05878')
O['plastic'] = lambda: poly([(-50, -25), (48, -32), (52, 28), (-46, 34)], 'rgba(200,235,250,.7)') 
O['plate_small'] = lambda: el(0, 0, 48, 30, '#fff') + el(0, 0, 30, 18, '#f0f0f0')
O['foilroof'] = O['foil']
O['bag_school'] = lambda: rect(-38, -36, 76, 80, '#e8593b', 14) + rect(-26, -4, 52, 30, '#c24a30', 6) + path('M-16,-36 Q0,-60 16,-36', 'none', 5)
O['door'] = lambda: rect(-30, -52, 60, 104, '#b07a4a', 4) + circ(18, 6, 5, YEL) + rect(-20, -42, 40, 30, '#9a6a3a', 2) + rect(-20, -4, 40, 40, '#9a6a3a', 2)
O['bottle_screw'] = lambda: path('M-16,-50 L16,-50 L16,-34 Q30,-22 30,0 L30,48 L-30,48 L-30,0 Q-16,-22 -16,-34Z', '#d7f0fb') + rect(-16, -62, 32, 14, ORG, 3)
O['colours'] = O['crayons']
O['wheelchair'] = lambda: circ(0, 18, 34, 'none') + circ(0, 18, 4, INK) + thin(-20, -40, -20, 0, INK, 6) + thin(-20, 0, 40, 0, INK, 6) + thin(-20, -40, -34, -40, INK, 6) + thin(40, 0, 50, 36, INK, 5)
O['stick'] = lambda: g(rect(-56, -5, 112, 10, '#a9794a', 4), 0, 0, 1, -15)
O['steps'] = lambda: poly([(-50, 40), (-50, 14), (-16, 14), (-16, -10), (18, -10), (18, -34), (50, -34), (50, 40)], '#c9ced8')
O['bag_shop'] = lambda: path('M-36,-20 L36,-20 L42,46 L-42,46Z', '#f6c744') + path('M-18,-20 Q-18,-50 0,-50 Q18,-50 18,-20', 'none', 5)
O['gram'] = O['moongs']
O['glue_card'] = lambda: rect(-55, -40, 110, 80, '#f1dcae', 4) + ''.join(circ(-28 + c * 28, -18 + r * 22, 7, '#7aa83a') for r in range(3) for c in range(2))
O['card_big_word'] = lambda: rect(-55, -40, 110, 80, '#f1dcae', 4) + T(0, 10, 'MAP', 't') + ''.join(circ(-36 + i * 16, 28, 4, '#fff') for i in range(5))
O['toy'] = lambda: circ(0, 8, 32, '#f4a6b8') + circ(-12, -34, 14, '#f4a6b8') + circ(14, -34, 14, '#f4a6b8') + dot(-8, 4, 3) + dot(8, 4, 3)

def lbl(s): return s
def flatlay(items, rows=None, bg='#f3dfb5', tsize=None):
    n = len(items)
    cols = min(n, 3) if n <= 3 else (4 if n <= 12 else 5)
    nrows = math.ceil(n / cols)
    cw, ch = 800 / cols, 600 / nrows
    s = min(cw / 130, ch / 170, 1.4)
    b = f'<rect width="800" height="600" fill="{bg}"/>'
    for i, it in enumerate(items):
        name, label = it[0], it[1]
        r, c = divmod(i, cols)
        cnt = min(cols, n - r * cols)
        cx = 400 + (c - (cnt - 1) / 2) * cw
        cy = ch * (r + .5) - 14 * s
        b += sc(O[name](), cx, cy, s) + (T(cx, cy + 78 * s + 8, label, 's') if label else '')
    return b
def FL(uid, key, items, **kw): put(uid, key, flatlay(items, **kw), '#f3dfb5')

O['thermo'] = lambda: rect(-8, -50, 16, 84, '#fff', 8) + circ(0, 40, 16, RED) + rect(-3, -10, 6, 48, RED, 2)
O['tub'] = lambda: path('M-45,-30 L45,-30 L40,40 L-40,40Z', '#e8f6ff') + path('M-43,0 L43,0 L40,40 L-40,40Z', WATER)
O['purifier'] = lambda: rect(-40, -50, 80, 70, '#e8f0f6', 8) + rect(-28, -40, 56, 20, '#4a68c0', 3) + rect(-6, 20, 12, 22, STEEL, 2) + rect(-14, 38, 28, 8, STEEL, 2) + path('M30,18 L30,50', 'none', 5)
O['crystal'] = lambda: poly([(-30, 20), (-18, -22), (10, -30), (34, -6), (26, 24)], '#f1f5f8') + thin(-18, -22, 0, 4, INK, 2) + thin(10, -30, 0, 4, INK, 2) + thin(0, 4, 26, 24, INK, 2)
O['turmeric'] = lambda: path('M-30,0 Q0,-30 30,0Z', '#f2b01a') + el(0, 4, 30, 6, '#d99a10')
O['word'] = lambda: sheet(word='WORD')
O['towel'] = lambda: rect(-48, -34, 96, 68, '#fff', 6) + thin(-48, -20, 48, -20, '#cfe3ee', 4) + thin(-48, 20, 48, 20, '#cfe3ee', 4)
O['window'] = lambda: rect(-48, -52, 96, 104, '#bfe3f5', 4) + thin(0, -52, 0, 52, INK, 4) + thin(-48, 0, 48, 0, INK, 4) + cloud(-22, -26, .25) + cloud(22, 26, .25)
O['sheet_lines'] = lambda: sheet()
O['sign'] = lambda: rect(-48, -26, 96, 52, '#fff', 4)
O['moongs_dry'] = lambda: ''.join(el(x, y, 11, 7, '#6b9a2a', a) for x, y, a in ((-20, -10, 20), (4, -16, -30), (22, 0, 10), (-8, 8, 40), (10, 20, -20)))
O['tissue'] = lambda: path('M-55,0 C-30,-30 -10,30 15,0 S45,-25 60,0', 'none', 8, '#f4a6b8')
O['newspaper'] = lambda: rect(-50, -44, 100, 88, '#eee8d8', 3) + rect(-42, -36, 84, 14, '#999', 2) + ''.join(thin(-42, -12 + i * 12, 42, -12 + i * 12, '#888', 2) for i in range(5))
O['fan'] = lambda: g(path('M0,40 L-46,-30 A58,58 0 0 1 46,-30Z', '#f6c744'), 0, 0) + thin(0, 40, -22, -36, INK, 2) + thin(0, 40, 22, -36, INK, 2) + thin(0, 40, 0, -42, INK, 2)
O['tray_pebble'] = lambda: O['tray']()
O['basket'] = lambda: path('M-48,-10 L48,-10 L38,38 L-38,38Z', '#c89a4a') + path('M-48,-10 Q0,-62 48,-10', 'none', 5) + ''.join(thin(-40 + i * 16, -6, -34 + i * 14, 34, '#8a6a2a', 2) for i in range(6))
O['lid'] = lambda: rect(-48, -16, 96, 38, '#d9a96a', 4) + rect(-40, -8, 80, 22, '#c0904e', 3)
O['salt_spoon'] = lambda: g(O['spoon'](), 0, 8) + path('M-8,-8 Q10,-30 28,-8Z', '#fff')
O['twig'] = lambda: thin(-50, 30, 40, -30, '#7a5a3a', 6) + ''.join(g(el(0, 0, 14, 7, '#b7863a'), x, y, 1, a) for x, y, a in ((-20, 16, 30), (0, 2, -40), (18, -10, 30), (30, -22, -30)))
O['wall_door'] = lambda: rect(-48, -56, 96, 112, '#e9dcc0', 3) + rect(-14, -40, 38, 96, '#b07a4a', 2) + thin(-36, -6, -22, -6, RED, 4)
O['ruler30'] = lambda: g(rect(-58, -14, 116, 28, '#f6c744', 3) + ''.join(thin(-50 + i * 10, -14, -50 + i * 10, -6 if i % 5 else 0, INK, 2) for i in range(11)) + T(0, 8, '30 cm', 's'), 0, 0, 1, -8)
O['jar_lid'] = lambda: rect(-34, -34, 68, 82, '#e8f6ff', 10) + rect(-30, -50, 60, 16, '#8f8f98', 4) + path('M-32,28 L32,28 L32,48 L-32,48Z', '#7a4e2a')
O['foam_toy'] = O['toy']
O['moss'] = lambda: path('M-44,22 Q-48,-12 -20,-14 Q-10,-34 14,-18 Q46,-16 44,22Z', '#5a7a2a') + thin(-20, 22, -20, 6, '#3a5a1a', 3) + thin(0, 22, 0, 2, '#3a5a1a', 3)
O['saucer'] = lambda: el(0, 4, 54, 24, '#fff') + el(0, 4, 38, 14, WATER)
O['plate_dark'] = lambda: el(0, 0, 58, 40, '#444a60') + el(0, 0, 38, 25, '#2b3050')
O['lens'] = O['magnifier']
O['mustard'] = lambda: circ(0, 0, 5, '#c8962a') 
O['paperstrip'] = lambda: rect(-58, -10, 116, 20, '#fff', 2) + ''.join(thin(-52 + i * 11.5, -10, -52 + i * 11.5, -2 if i % 5 else 2, INK, 2) for i in range(10))
O['cups'] = lambda: path('M-40,-30 L-14,-30 L-18,10 L-36,10Z', STEEL) + path('M10,-10 L36,-10 L32,30 L14,30Z', STEEL) + path('M-20,20 L6,20 L2,50 L-16,50Z', STEEL)
O['bodysheet'] = lambda: rect(-45, -52, 90, 104, '#fff', 4) + circ(0, -28, 12, 'none') + thin(0, -16, 0, 16, INK, 3) + thin(-20, -6, 20, -6, INK, 3) + thin(0, 16, -14, 40, INK, 3) + thin(0, 16, 14, 40, INK, 3)
O['plastic_clear'] = lambda: poly([(-50, -25), (48, -32), (52, 28), (-46, 34)], 'rgba(200,235,250,.8)') + thin(-36, -14, 8, -18, '#fff', 3)
O['bag_cells'] = O['bag']
O['soft_toy'] = O['toy']
O['tape_scissors'] = lambda: O['tape']()
O['cards'] = lambda: ''.join(rect(-50 + i * 24, -30 + (i % 2) * 14, 38, 56, '#fff', 3) for i in range(4))
O['signs'] = lambda: rect(-50, -40, 100, 30, '#fff', 3) + rect(-50, 0, 100, 30, '#fff', 3)
O['dupatta'] = lambda: path('M-58,0 C-30,-20 -10,20 20,0 S45,-12 60,0', 'none', 7, '#e8593b')
O['kidscene_door'] = lambda: rect(-45, -50, 90, 100, '#fff', 4) + rect(-8, -38, 34, 76, '#b07a4a', 2) + rect(-38, 24, 22, 20, '#e8593b', 4)
O['kidscene_wc'] = lambda: rect(-45, -50, 90, 100, '#fff', 4) + sc(O['steps'](), 14, 14, .55) + sc(O['wheelchair'](), -18, 18, .5)
O['kidscene_stick'] = lambda: rect(-45, -50, 90, 100, '#fff', 4) + sc(O['stick'](), 0, 20, .6)
O['tray_items'] = lambda: path('M-58,-30 L58,-30 L50,35 L-50,35Z', STEEL) + path('M-48,-22 L48,-22 L42,27 L-42,27Z', '#e6e9ef') + circ(-28, -2, 9, '#9a9aa0') + el(0, -2, 10, 6, '#6b9a2a') + rect(14, -10, 8, 18, '#fff2c8', 2) + el(38, 0, 8, 5, '#5fae4a')
O['label_alive'] = lambda: rect(-48, -20, 96, 40, '#cfe9c8', 4)
O['safe'] = lambda: rect(-48, -20, 96, 40, '#fff', 4)

def FLs(uid, key, items, **kw): FL(uid, key, items, **kw)

# ---------- water ----------
W = 'sci.water.saving-water.L3'
FL(W, 'flow.a3', [('purifier', 'PURIFIER TAP'), ('bucket', 'BUCKET'), ('bottle', '1 LITRE'), ('ruler', 'RULER')])
FL(W, 'flow.c1', [('jug_mud', 'MUDDY WATER'), ('crystal', 'PHITKARI'), ('bottle_half', 'CUT BOTTLE'), ('cloth', 'COTTON CLOTH'), ('glass_empty', 'GLASS'), ('glass_empty', 'GLASS'), ('word', 'WORD PAPER')])
FL(W, 'flow.c2', [('bottle_cut', 'TOP CUT OFF'), ('jug', 'JUG'), ('tray', 'TRAY'), ('bottle_cap_straw', 'CAP + STRAW')])

# ---------- weather ----------
C = 'sci.weather.clouds-and-rain.L3'
FL(C, 'flow.e1', [('bowl', 'BOWL'), ('bowl', 'BOWL'), ('plate', 'PLATE'), ('plate', 'PLATE'), ('tumbler_warm', 'WARM WATER'), ('bowl_salt', 'SALT'), ('turmeric', 'TURMERIC'), ('spoon', 'SPOON'), ('ice', 'ICE'), ('plate_clean', 'CLEAN PLATE'), ('towel', 'PAPER TOWEL'), ('phone_timer', 'TIMER')])
FL(C, 'flow.a1', [('cloth', 'CLOTH'), ('cloth', 'CLOTH'), ('cloth', 'CLOTH'), ('bowl_clay', 'TAP WATER'), ('window', 'SUNNY SILL'), ('lid', 'SHADED SHELF'), ('paper_pencil', 'PAPER, PENCIL')])
FL(C, 'flow.a2', [('tray', 'FLAT TRAY'), ('ruler', 'RULER (mm)'), ('cup_ml', 'CUP (ml)'), ('calc', 'CALCULATOR'), ('paper_pencil', 'PAPER, PENCIL')])
FL(C, 'flow.a3', [('window', 'WINDOW + SKY'), ('paper', 'PAPER'), ('crayons', 'CRAYONS')])
FL(C, 'flow.p1', [('pot_plant', 'TULSI'), ('bag', 'BAG'), ('bag', 'BAG'), ('band', 'RUBBER BAND'), ('band', 'RUBBER BAND'), ('tumbler_ice', 'ICE WATER'), ('plate', 'PLATE'), ('ruler', 'RULER'), ('spoon', 'TABLESPOON'), ('clock', 'CLOCK'), ('paper_pencil', 'PAPER, PENCIL')])
FL(C, 'flow.ch1', [('bottle_pin', 'PINHOLE CAP'), ('foil', 'FOIL ROOF'), ('tape', 'TAPE'), ('books', 'BOOKS'), ('cup', 'CUP'), ('cup_ml', 'MEASURING CUP'), ('tray', 'TRAY'), ('paper_pencil', 'PAPER, PENCIL')])
A = 'sci.weather.wind-and-air.L3'
FL(A, 'flow.a1', [('tissue', 'TISSUE STRIP'), ('newspaper', 'NEWSPAPER'), ('fan', 'HAND FAN')])
FL(A, 'flow.a2', [('ball', 'FOOTBALL'), ('pump', 'BALL PUMP'), ('scale', 'KITCHEN SCALE'), ('bowl', 'STEEL BOWL'), ('paper_pencil', 'PAPER, PENCIL')])

# ---------- what is life ----------
L = 'sci.what-is-life.cells.L3'
FL(L, 'flow.a1', [('magnifier', 'MAGNIFIER'), ('phone_cam', 'PHONE CAMERA'), ('paper', 'PAPER'), ('pencil', 'PENCIL'), ('leaf', 'LEAF'), ('coin', 'COIN')])
FL(L, 'flow.a2', [('plastic_clear', 'CLEAR PLASTIC'), ('cup', 'CUP OF WATER'), ('dropper', 'DROPPER'), ('straw', 'STRAW'), ('newspaper', 'NEWSPAPER'), ('phone_cam', 'PHONE CAMERA')])
FL(L, 'flow.a3', [('paperstrip', '1 METRE STRIP'), ('seed', 'MUSTARD SEED'), ('pencil', 'PENCILS'), ('crayons', 'CRAYONS')])
FL(L, 'flow.a4', [('bodysheet', 'BODY OUTLINE'), ('bodysheet', 'BODY OUTLINE'), ('crayons', 'CRAYONS')])
FL(L, 'flow.c1', [('plastic_clear', 'CLEAR PLASTIC'), ('dropper', 'DROPPER'), ('marble', 'GLASS MARBLE'), ('phone_cam', 'PHONE CAMERA'), ('torch', 'TORCH'), ('tape', 'TAPE'), ('card', 'CARD'), ('pencil', 'PENCIL')])
FL(L, 'flow.c2', [('cups', 'STEEL CUPS'), ('string', 'STRING'), ('tapemeasure', 'TAPE MEASURE'), ('pebbles', 'PEBBLES')])
E = 'sci.what-is-life.edge-of-life.L3'
FL(E, 'flow.a1', [('tray_items', 'TRAY OF THINGS'), ('sign', 'ALIVE'), ('sign', 'NOT ALIVE'), ('sign', 'ONCE ALIVE'), ('car', 'TOY CAR'), ('feather', 'FEATHER')])
FL(E, 'flow.a2', [('candle_plate', 'CANDLE'), ('matches', 'MATCHBOX'), ('glass_empty', 'GLASS'), ('spoon', 'SPOON'), ('candle', 'SECOND CANDLE'), ('card', 'SIGNS CARD')])
FL(E, 'flow.a3', [('moss', 'DRY MOSS'), ('saucer', 'WATER'), ('plate_dark', 'DARK PLATE'), ('dropper', 'DROPPER'), ('magnifier', 'HAND LENS')])
FL(E, 'flow.a4', [('box_door', 'BOX WITH DOOR'), ('blocks', 'BLOCKS'), ('paper', 'MAKE MORE'), ('bowl', 'BOWL')])
FL(E, 'flow.a5', [('robot', 'TOY ROBOT'), ('pot_plant', 'TULSI'), ('paper_pencil', 'PAPER, PENCIL')])
FL(E, 'flow.a6', [('dupatta', 'STRING'), ('sign', 'SURELY ALIVE'), ('sign', 'SURELY NOT ALIVE'), ('cards', '12 CARDS')])
FL(E, 'flow.c1', [('paper_pencil', 'PAPER, PENCILS'), ('box', 'SHOEBOX ROBOT'), ('soil_cup', 'SOIL'), ('soil_cup', 'HEATED SOIL'), ('bottle', 'BOTTLE'), ('bottle', 'BOTTLE'), ('balloon', 'BALLOON'), ('balloon', 'BALLOON'), ('bowl_salt', 'SUGAR'), ('jug', 'WARM WATER')])
FL(E, 'flow.c2', [('bowl', 'MOONG SEEDS'), ('jar', 'JARS + LIDS'), ('cloth', 'COTTON CLOTH'), ('newspaper', 'NEWSPAPER'), ('neem', 'DRIED NEEM')])
S = 'sci.what-is-life.signs-of-life.L3'
FL(S, 'flow.a1', [('paper_pencil', 'BIG SHEET'), ('moongs_dry', 'DRY MOONG'), ('sprouts', 'SPROUTED'), ('car', 'TOY CAR'), ('window', 'SKY WINDOW')])
FL(S, 'flow.a2', [('basket', 'BASKET'), ('lid', 'LID'), ('lid', 'LID'), ('lid', 'LID'), ('sign', 'ALIVE'), ('sign', 'ONCE ALIVE'), ('sign', 'NEVER ALIVE'), ('pencil', 'PENCIL'), ('magnifier', 'MAGNIFIER')])
FL(S, 'flow.a4', [('bag', 'PLASTIC BAG'), ('bag', 'PLASTIC BAG'), ('band', 'BAND'), ('band', 'BAND'), ('pot_plant', 'LEAFY PLANT'), ('twig', 'DRY TWIG')])
FL(S, 'flow.a5', [('ruler30', '30 CM RULER'), ('pencil', 'PENCIL'), ('wall_door', 'WALL + DOOR')])
FL(S, 'flow.c2', [('jar_lid', 'JAR + LID'), ('pebbles', 'STONES'), ('soil', 'SOIL'), ('pot_plant', 'SMALL PLANT'), ('spoon', 'SPOON'), ('cup', 'WATER')])

# ---------- animals ----------
AA = 'sci.animals.animals-around-us.L2'
FL(AA, 'flow.a7', [('plate_small', 'PAPER PLATE'), ('crayons', 'CRAYONS'), ('paper', 'PAPER SCRAPS'), ('glue', 'GLUE'), ('scissors', 'SCISSORS'), ('string', 'STRING')])
P = 'sci.animals.pets-and-birds.L2'
FL(P, 'flow.e1', [('tumbler', 'TUMBLER'), ('tumbler', 'TUMBLER'), ('cloth', 'COTTON CLOTH'), ('cloth', 'COTTON CLOTH'), ('band', 'BAND'), ('band', 'BAND'), ('jug', 'WARM WATER'), ('fan', 'FAN'), ('clock', 'TIMER'), ('thermo', 'THERMOMETER')])
FL(P, 'flow.e2', [('tub', 'TUB'), ('tub', 'TUB'), ('ruler', 'RULER (mm)'), ('marker', 'MARKER'), ('jug', 'TAP WATER')])
FL(P, 'flow.a1', [('paper', 'PAPER'), ('crayons', 'CRAYONS')])
FL(P, 'flow.a2', [('cushion', 'CUSHION'), ('paper_pencil', 'PAPER, PENCIL')])
FL(P, 'flow.a3', [('cards', '12 FOOD SLIPS'), ('pencil', 'PENCIL'), ('bowl', 'BOWL'), ('bowl', 'BOWL'), ('bowl', 'BOWL'), ('bowl', 'BOWL'), ('bowl', 'BOWL')])
FL(P, 'flow.a4', [('clock', '15 MINUTES'), ('notebook', 'PAD'), ('pencil', 'PENCIL'), ('soap', 'SOAP')])
FL(P, 'flow.a5', [('paper_table', 'FOR | AGAINST'), ('pencil', 'PENCIL'), ('bowl_rice', 'RICE'), ('bowl', 'STEEL BOWL')])
FL(P, 'flow.a6', [('dish_clay', 'CLAY DISH'), ('brick', 'FLAT STONE'), ('jug', 'WATER'), ('paper_pencil', 'PAPER, PEN')])
FL(P, 'flow.a7', [('card', 'CARD'), ('marker', 'PEN'), ('crayons', 'CRAYONS')])
FL(P, 'flow.p1', [('dish_clay', 'CLAY DISH'), ('brick', 'FLAT STONE'), ('notebook', 'NOTEBOOK'), ('pencil', 'PENCIL'), ('ruler', 'RULER'), ('marker', 'MARKER')])
FL(P, 'flow.p2', [('paper', 'SHEET'), ('paper', 'SHEET'), ('ruler', 'RULER'), ('pencil', 'PENCIL'), ('clock', 'CLOCK')])
FL(P, 'flow.ch1', [('dish_clay', 'WIDE SAUCER'), ('brick', 'BRICK + STONES'), ('cloth', 'OLD CLOTH'), ('band', 'RUBBER BAND'), ('jug', 'JUG OF WATER'), ('tray', 'TRAY')])
FL(P, 'flow.ch2', [('box', 'CARDBOARD BOX'), ('cloth', 'OLD CLOTH'), ('tape', 'TAPE'), ('plastic_clear', 'PLASTIC SHEET'), ('spray', 'SPRAY BOTTLE'), ('fan', 'FAN'), ('paperstrip', 'PAPER STRIP')])
FL('sci.body.growing.L2', 'flow.c1', [('toy', 'SOFT TOY'), ('book', 'BOOK'), ('book', 'BOOK'), ('tapemeasure', 'TAILOR TAPE')])
FL('sci.body.skeleton.L2', 'flow.c1', [('paperstrip', 'CARD STRIP'), ('thread', 'THREAD'), ('tape', 'TAPE'), ('scissors', 'SCISSORS'), ('paper', 'SMALL SHEET')])
FL('sci.classification.sorting-living-things.L2', 'flow.c1', [('plate_small', 'PLATE'), ('plate_small', 'PLATE'), ('plate_small', 'PLATE'), ('cards', 'PAPER SLIPS'), ('pencil', 'PENCIL')])

# ---------- community ----------
K = 'sci.community.caring-for-others.L2'
FL(K, 'flow.e1', [('lorry', 'LORRY + DAL'), ('band', 'RUBBER BAND'), ('books', '10 cm STACK'), ('stick', 'LONG BOARD'), ('book', 'THICK BOOK'), ('ruler30', '30 cm RULER')])
FL(K, 'flow.e2', [('tray', 'SMOOTH TRAY'), ('towel', 'ROUGH MAT'), ('cup', 'CUP OF WATER'), ('cloth', 'DRY CLOTH'), ('ruler30', '30 cm RULER'), ('towel', 'OLD TOWEL')])
FL(K, 'flow.a1', [('tapemeasure', 'TAPE'), ('ruler', 'RULER'), ('string', 'STRING'), ('pencil', 'PENCIL'), ('paper_table', 'DOOR, STEPS, RAMP')])
FL(K, 'flow.a2', [('glue_card', 'CARD + GRAINS'), ('glue', 'GLUE'), ('pencil', 'PENCIL'), ('ruler', 'RULER'), ('bowl', 'LOOSE GRAINS')])
FL(K, 'flow.a4', [('bag_school', 'BAG'), ('tumbler_water', 'TUMBLER'), ('door', 'DOOR'), ('bottle_screw', 'SCREW CAP'), ('paper', 'PAPER'), ('crayons', 'COLOURS')])
FL(K, 'flow.a6', [('paper', 'PAPER'), ('crayons', 'COLOURS'), ('soap', 'SOAP'), ('clock', 'SECONDS CLOCK')])
FL(K, 'flow.p1', [('dish_clay', 'CLAY DISH'), ('pebbles', 'SMALL STONES'), ('notebook', 'NOTEBOOK'), ('pencil', 'PENCIL')])
FL(K, 'flow.c1', [('books', '10 cm STACK'), ('paperstrip', 'CARD STRIPS'), ('tape', 'TAPE'), ('ruler30', '30 cm RULER'), ('lorry', 'LORRY + DAL'), ('band', 'RUBBER BAND')])
FL(K, 'flow.c2', [('card_big_word', 'BIG WORD'), ('glue', 'GLUE'), ('marker', 'BLACK MARKER'), ('string', 'STRING'), ('tape', 'TAPE')])

# ================= diagrams =================
def title(s): return T(400, 50, s, 't')
def sky(f='#cfeaf8'): return f'<rect width="800" height="600" fill="{f}"/>'
def dotted(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round" marker-end="url(#a)"/>'
def puff(x, y, s=1): return cloud(x, y, s, '#fff')

# ---- water: filter, layers, plant, grey water, litre vs bucket ----
put(W, 'term.6',
    title('FILTER')
    + rect(250, 330, 110, 150, STEEL, 10)                       # tumbler
    + rect(262, 400, 86, 80, WATER, 6)
    + path('M215,305 Q305,345 395,305 L395,325 Q305,365 215,325Z', '#f8f3e4')   # cloth over mouth
    + ''.join(el(250 + i * 30, 322 + (i % 2) * 5, 6, 4, MUD) for i in range(4))
    + path('M390,120 L490,120 L478,215 L402,215Z', '#e8f6ff') + path('M394,155 L486,155 L478,215 L402,215Z', MUD)
    + path('M402,210 Q330,240 300,318', 'none', 7, MUD)
    + ''.join(drop(300, 360 + i * 22, .35, WATER) for i in range(2))
    + el(610, 420, 62, 16, '#c9ced8') + path('M548,420 Q610,520 672,420', '#c9ced8') + thin(548, 420, 500, 395, INK, 6) + ''.join(thin(580 + i * 15, 435, 590 + i * 13, 490, INK, 2) for i in range(5))
    + T(610, 540, 'TEA STRAINER', 's') + T(200, 300, 'CLOTH', 's', 'end') + T(440, 100, 'MUDDY', 's'))

def glass_layers():
    return (path('M240,90 L560,90 L548,520 L252,520Z', '#e8f6ff')
            + path('M250,170 L550,170 L548,520 L252,520Z', '#d9c9a8')
            + path('M251,330 L549,330 L548,520 L252,520Z', '#c9a06a')
            + path('M252,420 L548,420 L548,520 L252,520Z', '#8f8f98'))
put(W, 'expl.0',
    glass_layers()
    + ''.join(el(272 + (i * 53) % 250, 470 + (i * 17) % 30, 18, 11, '#6e6e76', i * 20) for i in range(5))
    + ''.join(circ(290 + (i * 61) % 240, 360 + (i * 13) % 40, 6, '#a98355') for i in range(8))
    + ''.join(circ(270 + (i * 43) % 270, 190 + (i * 29) % 130, 3, '#8a6a3a') for i in range(14))
    + T(610, 110, 'BIG', 's') + T(610, 136, 'FAST', 's') + arrow(610, 160, 610, 440)
    + T(720, 110, 'TINY', 's') + T(720, 136, 'SLOW', 's') + arrow(720, 160, 720, 215)
    + T(120, 205, 'CLAY', 's') + arrow(160, 205, 262, 232)
    + T(120, 275, 'SILT', 's') + arrow(160, 272, 255, 262)
    + T(120, 395, 'SAND', 's') + arrow(160, 392, 255, 392)
    + T(110, 480, 'PEBBLES', 's') + arrow(170, 478, 255, 478), '#fff6e0')

put(W, 'expl.4',
    '<rect width="800" height="600" fill="#e8f5fb"/>'
    + path('M0,300 Q60,270 120,300 T240,300 L240,370 L0,370Z', '#4aa3df') + T(120, 410, 'RIVER', 's')
    + rect(250, 240, 100, 110, '#e7d7f0', 10) + rect(293, 190, 14, 50, STEEL, 3) + T(300, 390, 'ALUM', 's')
    + rect(380, 250, 120, 100, '#d6bf93', 10) + rect(382, 326, 116, 22, '#a9794a', 4) + T(440, 390, 'SETTLE', 's')
    + rect(530, 250, 100, 100, '#f2dba0', 10) + rect(534, 310, 92, 22, '#e0c070', 2) + rect(534, 332, 92, 14, '#9a9aa0', 2) + T(580, 390, 'SAND', 's')
    + rect(530, 440, 100, 80, '#cfe9d0', 10) + T(580, 560, 'CHLORINE', 's')
    + thin(240, 330, 250, 330, INK, 7) + thin(350, 330, 380, 330, INK, 7) + thin(500, 330, 530, 330, INK, 7)
    + thin(580, 350, 580, 440, INK, 7)
    + path('M630,480 L700,480 L700,400', 'none', 8)
    + ''.join(rect(660 + c * 38, 250 + r * 36, 30, 30, '#e8593b' if (r + c) % 2 else '#f4a6b8', 3) for r in range(4) for c in range(3))
    + T(715, 225, 'FLATS', 's'))

put(W, 'expl.9',
    '<rect width="800" height="600" fill="#fff6e0"/>'
    + rect(40, 150, 150, 70, '#e6e9ef', 8) + rect(100, 120, 14, 32, STEEL, 3) + path('M100,122 L140,122', 'none', 7) + T(115, 255, 'SINK', 's')
    + sc(O['bucket'](), 115, 400, 1.0) + T(115, 480, 'BUCKET', 's')
    + sc(O['pot_plant'](), 470, 135, 1.2) + T(470, 235, 'PLANT', 's')
    + thin(470, 300, 470, 390, BROWN, 7) + path('M440,390 L500,390 L505,420 L435,420Z', '#d9d0c0') + T(470, 455, 'MOP', 's')
    + rect(440, 490, 60, 40, '#fff', 8) + rect(436, 476, 68, 14, '#e6e9ef', 4) + T(470, 565, 'TOILET', 's')
    + arrow(195, 190, 380, 150) + arrow(195, 205, 370, 350) + arrow(170, 380, 370, 175) + arrow(175, 400, 365, 400) + arrow(170, 440, 360, 520)
    + rect(580, 280, 140, 60, '#c9744a', 12) + rect(580, 270, 140, 14, '#7a4a2a', 6) + T(650, 380, 'OILY KADAI', 's')
    + arrow(570, 310, 510, 310) + thin(535, 285, 555, 335, RED, 10) + thin(555, 285, 535, 335, RED, 10)
    + T(650, 130, 'GREY WATER', 't'))

put('sci.water.water-sources-and-uses.L3', 'term.23',
    title('SIZE')
    + sc(O['bottle'](), 190, 380, 2.2) + T(190, 560, '1 LITRE', 't')
    + sc(O['bucket'](), 570, 370, 2.6) + T(570, 560, '15 LITRES', 't')
    + arrow(260, 360, 440, 360))

# ---- clouds and rain ----
def cooker(x=140, y=330):
    b = rect(x, y, 300, 130, '#c9ced8', 12) + rect(x - 10, y - 22, 320, 28, STEEL, 10)
    b += rect(x + 130, y - 52, 40, 32, '#8f8f98', 6) + rect(x + 140, y - 82, 20, 32, '#8f8f98', 3)   # vent / spout
    b += rect(x - 40, y + 30, 40, 16, '#555a70', 6) + rect(x + 300, y + 30, 40, 16, '#555a70', 6)   # handles
    b += rect(x - 30, y + 130, 360, 26, '#555a70', 8)
    b += ''.join(path(f'M{x + 40 + i * 45},{y + 156} Q{x + 52 + i * 45},{y + 180} {x + 40 + i * 45},{y + 196} Q{x + 28 + i * 45},{y + 178} {x + 40 + i * 45},{y + 156}Z', '#4aa3df') for i in range(6))
    return b
SPX, SPY = 300, 248                      # top of the spout
def cooker_scene(gap_lbl, puff_lbl):
    return (sky('#fff6e0') + cooker()
            + puff(SPX + 10, 105, 1.1)
            + thin(500, 190, 410, 130, INK, 3) + T(510, 190, puff_lbl[0], 's', 'start') + (T(510, 216, puff_lbl[1], 's', 'start') if len(puff_lbl) > 1 else '')
            + thin(500, 300, 330, 215, INK, 3) + T(510, 300, gap_lbl[0], 's', 'start') + (T(510, 326, gap_lbl[1], 's', 'start') if len(gap_lbl) > 1 else ''))
put(C, 'term.4', cooker_scene(['GAP: STEAM'], ['WHITE PUFF']))
put(C, 'expl.1', cooker_scene(['GAP:', 'INVISIBLE VAPOUR'], ['PUFF: TINY DROPS,', 'VISIBLE']))

put(C, 'term.2',
    sky('#fff6e0')
    + rect(90, 100, 620, 400, '#f6ead0', 6) + rect(90, 440, 620, 60, '#c9a06a', 4)
    + rect(130, 170, 130, 150, '#bfe3f5', 4) + thin(195, 170, 195, 320, INK, 4) + thin(130, 245, 260, 245, INK, 4)
    + rect(480, 400, 190, 50, '#e8593b', 8) + rect(480, 370, 60, 36, '#fff', 8) + thin(480, 450, 480, 480, INK, 6) + thin(670, 450, 670, 480, INK, 6)
    + thin(400, 100, 400, 150, INK, 6) + circ(400, 155, 12, GREY) + g(el(0, 0, 60, 10, GREY), 400, 155, 1, 15) + g(el(0, 0, 60, 10, GREY), 400, 155, 1, -15)
    + dotted(320, 330, 360, 280) + dotted(460, 300, 520, 250) + dotted(560, 330, 620, 280) + dotted(300, 240, 330, 190)
    + T(400, 560, 'INVISIBLE', 't') + T(580, 200, 'VAPOUR', 's') + thin(560, 190, 545, 250, INK, 3))

def fog_road(label, tea, density):
    b = '<rect width="800" height="600" fill="#cfd8dc"/>'
    b += path('M0,330 Q200,250 400,300 T800,280 L800,600 L0,600Z', '#8cae6a' if tea else '#9aa89a')
    if tea:
        for r in range(4):
            for c in range(7):
                b += el(30 + c * 50 + r * 12, 360 + r * 42, 28, 12, '#4f8a3a') if c < 3 else ''
                b += el(560 + (c - 3) * 50 + r * 12, 360 + r * 42, 28, 12, '#4f8a3a') if c > 3 else ''
    b += poly([(330, 600), (470, 600), (420, 300), (380, 300)], '#5a5f6e')
    b += thin(400, 590, 400, 540, '#fff6e0', 6) + thin(400, 500, 400, 470, '#fff6e0', 5) + thin(400, 440, 400, 420, '#fff6e0', 4)
    b += rect(358, 300, 84, 64, '#e8593b', 10) + rect(366, 308, 68, 26, '#bfe3f5', 4) + circ(372, 350, 8, '#fff7b0') + circ(428, 350, 8, '#fff7b0')
    b += f'<circle cx="372" cy="350" r="22" fill="#fff7b0" opacity=".45"/><circle cx="428" cy="350" r="22" fill="#fff7b0" opacity=".45"/>'
    b += f'<rect width="800" height="600" fill="#f2f4f5" opacity="{density}"/>'
    b += rect(250, 20, 300, 48, '#fff', 12) + T(400, 53, label, 't')
    return b
put(C, 'term.5', fog_road('MIST', True, .35))
put(C, 'term.17', fog_road('FOG', False, .55))

put(C, 'term.14',
    sky('#d8efc8') + g(el(0, 0, 230, 120, '#5fae4a') + thin(-230, 0, 230, 0, '#2f7a2a', 5) + ''.join(thin(-150 + i * 60, 0, -120 + i * 60, -60, '#2f7a2a', 3) + thin(-150 + i * 60, 0, -120 + i * 60, 60, '#2f7a2a', 3) for i in range(5)), 400, 400, 1, -8)
    + ''.join(g(rect(-9, -4, 18, 8, '#f28c28', 4), x, y, 1, a) for x, y, a in ((300, 370, 20), (370, 410, -10), (450, 385, 30), (520, 420, 0), (330, 440, 40)))
    + ''.join(g(rect(-9, -4, 18, 8, '#f28c28', 4), x, y, 1, a) for x, y, a in ((340, 260, 10), (440, 200, 40), (520, 140, -20)))
    + arrow(330, 340, 340, 285) + arrow(430, 345, 440, 225) + arrow(510, 350, 520, 165)
    + path('M90,300 Q170,270 230,300', 'none', 5) + path('M80,360 Q160,330 230,360', 'none', 5) + T(120, 250, 'WIND', 's')
    + T(400, 560, 'BACTERIA', 's'))
def house(x, y, f='#e8c9a0', s=1): return g(rect(-30, -5, 60, 45, f, 3) + poly([(-38, -5), (0, -38), (38, -5)], '#b5483a') + rect(-8, 14, 16, 26, '#6b4a2a', 2), x, y, s)
def hills(f1='#9ccf7a', f2='#7ab648'):
    return path('M-10,330 Q150,200 320,300 T620,260 T820,320 L820,610 L-10,610Z', f1) 

put(C, 'term.28',
    sky('#e3eaf0') + ground(500, '#8cae6a')
    + rect(70, 250, 120, 250, '#9a8a80', 4) + rect(95, 190, 28, 70, '#8a4a3a', 3) + rect(140, 170, 28, 90, '#8a4a3a', 3)
    + g(el(0, 0, 34, 24, '#6b6b72'), 110, 150) + g(el(0, 0, 46, 30, '#6b6b72'), 180, 105) + g(el(0, 0, 58, 36, '#6b6b72'), 270, 75)
    + arrow(210, 100, 380, 80) + T(260, 160, 'SMOKE', 's')
    + cloud(540, 110, 1.5, '#b8b8c0')
    + ''.join(thin(430 + i * 36, 190 + (i % 3) * 18, 424 + i * 36, 222 + (i % 3) * 18, '#4a78a8', 5) for i in range(9))
    + house(450, 460) + house(560, 460, '#f2dba0') + house(680, 460, '#e8c9a0') + ''.join(tree(x, 480, .5) for x in (390, 620, 750))
    + T(400, 560, 'ACID RAIN', 't'))

put(C, 'term.41',
    sky('#cfeaf8') + sun(700, 90, 34)
    + path('M-10,260 Q250,240 420,330 L820,420 L820,610 L-10,610Z', '#9ccf7a')
    + path('M170,285 Q300,290 380,330 Q320,360 260,355 Q190,345 170,285Z', '#4aa3df')
    + path('M360,310 Q420,330 440,375 L420,385 Q380,340 345,325Z', '#a9794a')
    + path('M345,325 Q400,300 440,345 L440,375 Q400,335 345,325Z', '#8a5f35')
    + path('M430,380 L820,440 L820,500 L430,440Z', '#e8d27a') + ''.join(thin(460 + i * 40, 410 + i * 6, 470 + i * 40, 395 + i * 6, '#5fae4a', 5) for i in range(8))
    + path('M440,440 L820,500 L820,560 L430,500Z', '#7ab648') + ''.join(thin(460 + i * 40, 470 + i * 6, 470 + i * 40, 455 + i * 6, '#2f7a2a', 5) for i in range(8))
    + T(250, 400, 'WATER', 's') + T(420, 250, 'EARTH BANK', 's') + arrow(420, 262, 405, 312) + T(620, 380, 'PADDY FIELDS', 's') + title('ERI'))

put(C, 'term.45',
    sky('#cfeaf8')
    + path('M-10,250 L150,130 L300,260 L420,180 L560,300 L820,220 L820,610 L-10,610Z', '#9a9aa0')
    + path('M-10,330 L400,330 L400,610 L-10,610Z', '#4aa3df') + path('M-10,320 L400,320 L400,340 L-10,340Z', '#7cc2ee')
    + poly([(395, 280), (455, 280), (470, 520), (395, 520)], '#c9ced8') + ''.join(thin(395, 300 + i * 40, 462, 300 + i * 40, INK, 2) for i in range(6))
    + path('M470,520 L820,520 L820,610 L470,610Z', '#8cae6a') + path('M470,540 Q620,520 820,560 L820,575 Q620,545 470,560Z', '#4aa3df')
    + T(190, 400, 'LAKE', 's') + T(430, 250, 'DAM WALL', 's') + T(650, 500, 'THIN STREAM', 's') + title('DAM'))

nodes = {'SEA': (150, 420, '#4aa3df'), 'CLOUD': (400, 120, '#dfe6ee'), 'RIVER': (400, 440, '#7cc2ee'), 'GROUND': (400, 300, '#a9794a'), 'ICE': (650, 140, '#e8f6ff'), 'PLANT': (650, 330, '#7ab648'), 'ANIMAL': (650, 500, '#f2b38a')}
def web():
    pairs = [('SEA', 'CLOUD'), ('CLOUD', 'GROUND'), ('CLOUD', 'ICE'), ('CLOUD', 'RIVER'), ('ICE', 'RIVER'), ('RIVER', 'SEA'), ('GROUND', 'RIVER'), ('GROUND', 'PLANT'), ('PLANT', 'CLOUD'), ('GROUND', 'SEA'), ('RIVER', 'ANIMAL'), ('ANIMAL', 'CLOUD'), ('ANIMAL', 'GROUND'), ('PLANT', 'ANIMAL'), ('ICE', 'GROUND')]
    b = ''
    for a, c in pairs:
        (x1, y1, _), (x2, y2, _) = nodes[a], nodes[c]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        b += arrow(x1 + ux * 52, y1 + uy * 52, x2 - ux * 58, y2 - uy * 58)
    for k, (x, y, f) in nodes.items(): b += circ(x, y, 46, f) + T(x, y + 7, k, 's')
    return b
put(C, 'term.46', title('WATER CYCLE') + web())

put(C, 'term.47',
    '<rect width="800" height="600" fill="#1d2b53"/>' + stars(50)
    + path('M180,60 Q330,200 470,380', 'none', 8, '#f28c28') + path('M260,110 Q360,230 470,380', 'none', 4, '#f6c744')
    + ground(470, '#b99a6a') + path('M360,470 Q470,540 580,470Z', '#8a6a3a')
    + el(470, 480, 40, 24, '#2b2f3a') + el(470, 478, 32, 14, '#1a1d26')
    + thin(60, 520, 140, 520, '#8a6a3a', 4) + T(400, 570, 'METEORITE', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2b53"'))

put(C, 'expl.4',
    sky('#cfeaf8') + ground(460, '#a9794a')
    + rect(190, 270, 50, 200, BROWN, 6) + circ(215, 220, 90, '#5fae4a') + circ(150, 270, 60, '#6fbf4a') + circ(280, 260, 60, '#6fbf4a')
    + path('M215,600 Q160,540 120,520', 'none', 6, '#8a5f35') + path('M215,600 Q260,540 300,520', 'none', 6, '#8a5f35') + path('M215,470 L215,600', 'none', 6, '#8a5f35')
    + arrow(215, 560, 215, 330) + arrow(150, 540, 150, 480) + arrow(280, 540, 280, 480)
    + ''.join(arrow(x, y, x + 20, y - 60) for x, y in ((130, 160), (210, 120), (280, 170)))
    + T(215, 590, 'ROOTS', 's')
    + T(100, 90, 'LEAF', 's') + thin(130, 100, 160, 170, INK, 3)
    + circ(580, 270, 160, '#fff')
    + path('M470,270 Q580,190 690,270 Q580,350 470,270Z', '#8fd18a')
    + ''.join(g(el(-8, 0, 12, 18, '#2f7a2a') + el(8, 0, 12, 18, '#2f7a2a'), x, 270, 1) for x in (530, 630))
    + ''.join(arrow(x, 285, x, 215) for x in (530, 630)) + T(580, 400, 'STOMATA', 's') + T(580, 90, 'LEAF SKIN', 's')
    + thin(345, 190, 440, 215, INK, 3))

def mountain(): return path('M300,520 L560,120 L820,520Z', '#8a8a92') + poly([(520, 180), (560, 120), (600, 180), (575, 165), (555, 185), (535, 165)], '#fff')
put(C, 'expl.5',
    sky('#cfeaf8') + ground(520, '#7ab648') + mountain()
    + sc(O['thermo'](), 470, 440, .9) + sc(O['thermo'](), 600, 250, .9)
    + T(470, 570, 'WARMER', 't') + T(600, 80, 'COLDER', 't')
    + circ(110, 470, 32, '#f4a6b8') + thin(110, 502, 110, 520, INK, 3)
    + circ(150, 200, 85, '#bfe3f5') + thin(150, 285, 150, 335, INK, 3)
    + arrow(120, 430, 140, 300))

def cum(x, y, s=1): return g(path('M-60,30 L60,30 Q80,30 78,10 Q75,-8 58,-8 Q55,-45 20,-42 Q0,-70 -28,-45 Q-62,-48 -62,-12 Q-82,-6 -78,12 Q-76,30 -60,30Z', '#fff'), x, y, s)
put(C, 'expl.6',
    sky('#cfeaf8')
    + ''.join(cum(120 + i * 140, 150 + (i % 2) * 0, 1) for i in range(5)) + f'<line x1="20" y1="182" x2="780" y2="182" stroke="{INK}" stroke-width="2" stroke-dasharray="6 8"/>'
    + T(400, 245, 'FLAT BOTTOMS', 's')
    + rect(0, 470, 800, 140, '#c9a06a', 0)
    + sc(O_tumbler(), 300, 440, 2.0)
    + ''.join(drop(262 + (i * 23) % 80, 360 + (i * 41) % 130, .3) for i in range(9))
    + T(520, 430, 'DROPS', 's') + thin(480, 424, 345, 410, INK, 3))

put(C, 'expl.10',
    sky('#cfeaf8') + ground(540, '#7ab648')
    + ''.join(f'<line x1="90" y1="{y}" x2="780" y2="{y}" stroke="#8aa" stroke-width="1.5" stroke-dasharray="4 8"/>' for y in (460, 360, 260, 160))
    + arrow(60, 540, 60, 80) + T(60, 575, 'GROUND', 's') + T(60, 66, 'HIGH', 's')
    + rect(100, 450, 260, 34, '#cfd8dc', 17) + T(230, 438, 'STRATUS', 's')
    + cum(170, 340, 1.0) + cum(300, 335, .9) + T(235, 285, 'CUMULUS', 's')
    + path('M520,540 L520,250 Q500,225 530,205 Q540,170 580,175 Q600,160 625,175 L625,540Z', '#f3f3f7')
    + path('M500,170 Q560,130 680,150 Q780,165 720,200 Q640,185 520,205 Q480,195 500,170Z', '#f3f3f7')
    + T(575, 570, 'CUMULONIMBUS', 's')
    + ''.join(path(f'M{250 + i * 90},{85 + (i % 2) * 18} q30,-18 70,0', 'none', 5, '#fff') for i in range(3)) + T(340, 135, 'CIRRUS', 's'))

put(C, 'expl.15',
    sky('#cfeaf8') + path('M-10,520 L400,520 L400,610 L-10,610Z', '#4aa3df') + T(90, 570, 'ARABIAN SEA', 's')
    + path('M400,520 L520,200 L560,215 L620,230 L820,240 L820,610 L400,610Z', '#7ab648') + path('M480,300 L520,200 L560,215 L600,300Z', '#5a8a3a')
    + cloud(300, 180, 1.2, '#cfd8dc') + cloud(470, 130, 1.0, '#b8b8c0')
    + ''.join(thin(430 + i * 20, 200 + (i % 2) * 20, 424 + i * 20, 240 + (i % 2) * 20, '#2d6ca8', 5) for i in range(4)) + T(470, 150, 'RAIN', 's')
    + path('M60,450 Q200,420 330,360 Q420,330 470,290', 'none', 6, '#3b8fcf') + arrow(440, 300, 480, 270)
    + T(680, 200, 'DRY PLATEAU', 's') + T(690, 430, 'RAIN SHADOW', 's') + thin(690, 400, 690, 270, INK, 3))

def eri_tank(x, y, w): return path(f'M{x},{y} Q{x + w / 2},{y + 40} {x + w},{y} L{x + w},{y - 12} L{x},{y - 12}Z', '#4aa3df')
put(C, 'expl.20',
    sky('#cfeaf8') + ground(470, '#a9794a') + path('M-10,200 L420,330 L420,610 L-10,610Z', '#9ccf7a')
    + path('M0,200 L420,330', 'none', 6, '#7a5a2a')
    + ''.join(path(f'M{x},{y} Q{x + 50},{y + 35} {x + 100},{y + 10} L{x + 100},{y - 5} L{x},{y - 18}Z', '#4aa3df') for x, y in ((40, 232), (150, 262), (260, 292)))
    + T(110, 190, 'ERI', 's') + T(320, 250, 'ERI', 's')
    + rect(20, 480, 380, 50, '#e8d27a', 4) + rect(20, 540, 380, 50, '#7ab648', 4) + T(210, 510, 'PADDY', 's')
    + poly([(450, 330), (570, 270), (690, 330)], '#b5483a') + rect(470, 330, 200, 120, '#e8c9a0', 3) + rect(550, 380, 40, 70, '#6b4a2a', 2)
    + thin(690, 330, 690, 400, INK, 8) + thin(690, 400, 700, 470, INK, 8) + ''.join(drop(470 + i * 60, 235 - (i % 2) * 20, .4) for i in range(4))
    + path('M700,470 L760,470 L760,560 L700,560Z', '#6b4a2a') + path('M703,520 L757,520 L757,560 L703,560Z', '#4aa3df') + T(640, 585, 'ROOF PIT', 's'))

def mango_flower(x, y):
    return g(''.join(g(el(0, -20, 11, 20, '#f6efb0').replace('class="o"', 'class="o" style="stroke-width:2"'), 0, 0, 1, k * 72) for k in range(5)) + circ(0, 0, 8, '#f2b01a') + ''.join(dot(11 * math.cos(k), 11 * math.sin(k), 3, '#f2b01a') for k in range(0, 6)), x, y, 1.5)
put(C, 'term.15',
    sky('#f3ecd2') + path('M60,560 Q300,450 480,330 T760,150', 'none', 12, '#6b4a2a')
    + ''.join(mango_flower(x, y) for x, y in ((250, 470), (380, 395), (470, 330), (600, 290)))
    + ''.join(circ(x, y, 4, '#f2b01a') for x, y in ((300, 400), (330, 350), (420, 280), (470, 230), (540, 210), (610, 190), (680, 220), (520, 270)))
    + ''.join(arrow(x, y, x + 28, y - 36) for x, y in ((310, 330), (420, 250), (540, 245)))
    + T(400, 570, 'POLLEN', 't'))

put(C, 'expl.7',
    sky('#cfeaf8')
    + circ(400, 300, 150, '#d6ecf9') + circ(400, 300, 105, '#8fd0f0') + path('M350,310 Q360,260 410,265 Q450,270 445,315 Q430,345 385,340Z', '#7a6a5a')
    + T(400, 130, 'DUST', 's') + thin(400, 140, 400, 190, INK, 3)
    + circ(110, 120, 80, '#fff') + path('M50,150 Q80,110 110,150 T170,150', 'none', 6, '#4aa3df') + ''.join(circ(80 + i * 18, 100 - (i % 2) * 15, 4, '#4aa3df') for i in range(5)) + T(110, 235, 'SALT', 's')
    + circ(690, 120, 80, '#fff') + ''.join(circ(660 + i * 25, 125 - (i % 2) * 20, 14 + (i % 3) * 3, '#8a8a92') for i in range(4)) + T(690, 235, 'SMOKE', 's')
    + circ(110, 470, 80, '#fff') + g(el(0, 0, 55, 30, '#5fae4a') + thin(-50, 0, 50, 0, '#2f7a2a', 3), 110, 470, 1, -15) + ''.join(g(rect(-7, -3, 14, 6, '#f28c28', 3), x, y, 1, a) for x, y, a in ((90, 460, 20), (120, 475, -20), (140, 455, 30))) + T(110, 585, 'BACTERIA', 's')
    + thin(180, 150, 285, 230, INK, 2) + thin(620, 150, 520, 230, INK, 2) + thin(165, 440, 290, 370, INK, 2))

def planet(x, y, r, f, extra=''): return circ(x, y, r, f) + extra
put('sci.water.water-sources-and-uses.L3', 'expl.17',
    '<rect width="800" height="600" fill="#1d2b53"/>' + stars(60)
    + planet(160, 300, 110, '#c9c9d0', ''.join(circ(x, y, r, '#a9a9b2') for x, y, r in ((120, 260, 22), (200, 330, 18), (140, 350, 14), (190, 250, 12))) + path('M110,206 Q160,190 210,208 Q190,236 160,238 Q130,236 110,206Z', '#bfe3f5'))
    + planet(430, 300, 100, '#c4553a', path('M380,212 Q430,196 480,212 Q455,234 430,236 Q405,234 380,212Z', '#fff') + path('M385,388 Q430,404 475,388 Q455,372 430,370 Q405,372 385,388Z', '#fff'))
    + planet(660, 340, 60, '#eef4f8', circ(640, 330, 8, '#cfd8dc') + circ(680, 360, 6, '#cfd8dc') + ''.join(path(f'M{650 + i * 12},282 Q{650 + i * 16},230 {640 + i * 22},{190 - (i % 2) * 20}', 'none', 5, '#bfe3f5') for i in range(3)))
    + ''.join(circ(640 + i * 14, 175 - (i % 3) * 14, 4, '#bfe3f5') for i in range(3))
    + ''.join(T(x, 520, s, 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2b53"') for x, s in ((160, 'MOON'), (430, 'MARS'), (660, 'ENCELADUS'))))

def atom(cx, cy, rings, label_pos=True):
    b = ''
    for r, n in rings:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 7"/>'
    b += circ(cx, cy, 24, RED) + circ(cx + 6, cy - 6, 8, '#f28c28')
    for r, n in rings:
        for k in range(n): b += circ(cx + r * math.cos(2 * math.pi * k / n + .5), cy + r * math.sin(2 * math.pi * k / n + .5), 11, BLUE)
    return b
put('sci.chemistry.elements.L2', 'term.8',
    sky('#fff6e0') + atom(400, 310, [(90, 2), (160, 4)]) + T(400, 80, 'MIDDLE', 's') + arrow(400, 90, 400, 280) + T(640, 190, 'ELECTRON', 's')
    + arrow(600, 200, 520, 235))
put('sci.chemistry.elements.L2', 'term.9',
    sky('#fff6e0') + atom(400, 310, [(90, 2), (160, 6)]) + T(640, 140, 'SHELL 1', 's') + arrow(630, 150, 480, 270) + T(660, 520, 'SHELL 2', 's') + arrow(640, 505, 540, 430))
put('sci.chemistry.elements.L2', 'term.10',
    sky('#fff6e0') + thin(400, 270, 270, 410, INK, 10) + thin(400, 270, 530, 410, INK, 10)
    + circ(400, 270, 80, RED) + circ(270, 410, 46, '#bfe3f5') + circ(530, 410, 46, '#bfe3f5')
    + T(400, 285, 'O', 't') + T(270, 424, 'H', 't') + T(530, 424, 'H', 't')
    + T(400, 140, 'OXYGEN', 's') + T(150, 500, 'HYDROGEN', 's') + T(650, 500, 'HYDROGEN', 's') + T(400, 560, 'WATER', 't'))
put('sci.chemistry.elements.L2', 'term.11',
    sky('#fff6e0') + circ(250, 300, 80, RED) + T(250, 325, '+', 't').replace('class="t"', 'class="t" style="font-size:80px;fill:#fff;stroke:#1f2440"')
    + circ(550, 300, 80, BLUE) + T(550, 325, '-', 't').replace('class="t"', 'class="t" style="font-size:80px;fill:#fff;stroke:#1f2440"')
    + arrow(345, 300, 385, 300) + arrow(455, 300, 415, 300)
    + T(250, 440, 'PLUS ION', 's') + T(550, 440, 'MINUS ION', 's'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
