"""Seven painted story pictures put right by hand on 2 January 2027, kept in their own look: pieces are cut from the old
paintings and the rest is painted in the browser.
python3 app/build/drawings_py/rw_story_repaint_2jan_b.py <folder of old pictures as png> <out dir>
then: node app/build/drawings_py/rw_story_repaint_2jan_b.js <out dir>
Old pictures: bag (keys L5 story.4), t0 and t3 (basic-needs L1 story.0, story.3), b0, b3, b4 (body-plans L4 story.0, .3, .4)."""
import math, os, random, sys
import cv2
import numpy as np

IN, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
os.makedirs(OUT, exist_ok=True)
rd = lambda n: cv2.imread(f'{IN}{n}_orig.png')
rng = np.random.default_rng(3); random.seed(5)
def mask(sh, *polys, blur=.8):
    m = np.zeros(sh[:2], np.float32)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], 1)
    return cv2.GaussianBlur(m, (0, 0), blur)
def cut(n, im, m): cv2.imwrite(OUT + n + '.png', np.dstack([im, np.clip(m * 255, 0, 255).astype(np.uint8)]))
def grain(sh, s=3, k=7): return (cv2.GaussianBlur(rng.normal(0, 1, sh[:2]).astype(np.float32), (0, 0), s) * k * s)[..., None]
def fill(im, m, k=5):  # paint something out with the colours around it
    hole = (cv2.GaussianBlur(m, (0, 0), 1) > .05).astype(np.uint8) * 255
    f = cv2.GaussianBlur(cv2.inpaint(im, hole, 9, cv2.INPAINT_TELEA), (0, 0), 2).astype(np.float32) + grain(im.shape, 2, k)
    a = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 1.5)[..., None]
    return np.clip(im * (1 - a) + f * a, 0, 255).astype(np.uint8)
FILT = '''<filter id="p" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .2  0 0 0 0 .12  0 0 0 0 .08  1.5 0 0 0 -.55" result="c"/><feComposite in="c" in2="d" operator="in" result="e"/><feMerge><feMergeNode in="d"/><feMergeNode in="e"/></feMerge></filter><filter id="wash" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="4" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .2  .9 0 0 0 -.36" result="c"/><feComposite in="c" in2="d" operator="in" result="e"/><feMerge><feMergeNode in="d"/><feMergeNode in="e"/></feMerge></filter><filter id="b"><feGaussianBlur stdDeviation="5"/></filter>'''
def page(n, w, h, b, defs=''): open(OUT + n + '.html', 'w').write(f'<!DOCTYPE html><style>body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>{FILT}{defs}</defs>{b}</svg>')
def img(n, w, h, extra=''): return f'<image href="{n}.png" width="{w}" height="{h}" {extra}/>'
def pa(d, f='none', s='#3a221c', w=2.2, o=1): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def pol(p): return 'M' + ' L'.join(f'{x},{y}' for x, y in p) + 'Z'
def flower(x, y, s=1, f='#f3d3c8', o=.8): return f'<g transform="translate({x} {y}) rotate({random.randrange(70)}) scale({s})" opacity="{o}">' + ''.join(f'<ellipse cx="0" cy="-6" rx="3" ry="5" fill="{f}" transform="rotate({a})"/>' for a in range(0, 360, 72)) + '</g>'

# ---- 1 the bag is clear plastic, packed with straw gone white
im = rd('bag'); h, w = im.shape[:2]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
skin = ((hsv[..., 1] > 95) & (hsv[..., 0] < 20) & (hsv[..., 2] > 25) & (hsv[..., 2] < 190)).astype(np.uint8)
BAG = [(128, 213), (150, 208), (172, 204), (205, 195), (232, 199), (260, 200), (258, 232), (262, 268), (280, 304), (250, 314), (214, 325), (165, 321), (116, 319), (127, 290), (135, 262), (136, 238)]
hands = np.zeros((h, w), np.uint8); cv2.fillPoly(hands, [np.array([(130, 232), (150, 218), (182, 220), (184, 236), (176, 250), (138, 256), (130, 250)], np.int32), np.array([(203, 166), (250, 166), (250, 199), (203, 199)], np.int32)], 1)
skin = cv2.morphologyEx(skin & hands, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(skin); skin = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 150]).astype(np.float32)
cut('bag_hand', im, cv2.GaussianBlur(cv2.dilate(skin, np.ones((3, 3), np.uint8)), (0, 0), .7)); cv2.imwrite(OUT + 'bag0.png', im)
straw = ''
for _ in range(620):
    x, y, a, l = random.uniform(112, 282), random.uniform(212, 326), random.uniform(-.75, .75) + random.choice((0, 0, 1.4)), random.uniform(10, 30)
    straw += f'<path d="M{x:.0f},{y:.0f} l{l * math.cos(a):.0f},{l * math.sin(a):.0f}" stroke="{random.choice(("#fffdf6", "#f7f1e2", "#fbf7ec", "#e3d3a6", "#cdb47c", "#a98c55"))}" stroke-width="{random.uniform(1.2, 2.8):.1f}" stroke-linecap="round"/>'
fuzz = ''.join(f'<ellipse cx="{random.uniform(125, 270):.0f}" cy="{random.uniform(225, 318):.0f}" rx="{random.uniform(8, 20):.0f}" ry="{random.uniform(6, 13):.0f}" fill="#fffefa" opacity=".38"/>' for _ in range(26))
cross = ''.join(f'<path d="M{x - 4},{y - 4} l8,8 M{x + 4},{y - 4} l-8,8" stroke="#4d4032" stroke-width="1.5" stroke-linecap="round"/>' for x, y in ((165, 262), (200, 250), (238, 246), (150, 296), (186, 290), (224, 284), (256, 292), (212, 312)))
rim = 'M128,213 C150,206 180,200 205,195 C225,198 245,198 260,200 C250,212 240,219 222,222 C190,226 160,222 140,228Z'
b = img('bag0', w, h) + f'<g clip-path="url(#bag)"><path d="{pol(BAG)}" fill="#d9c99e"/>{straw}<g filter="url(#b)">{fuzz}</g>{cross}<path d="M116,319 L165,321 L214,325 L280,304 L270,284 C240,304 170,312 122,300Z" fill="#5b5648" opacity=".3" filter="url(#b)"/><path d="{rim}" fill="#dfe9ec" opacity=".72"/>'
b += ''.join(pa(d, s='#ffffff', w=q, o=.85) for d, q in (('M250,212 C247,240 252,270 264,298', 4), ('M240,226 C238,246 241,262 246,276', 1.8), ('M146,258 C140,276 134,292 128,308', 3.4), ('M196,232 L214,262', 2), ('M178,300 C196,306 216,304 234,298', 1.8), ('M140,222 C170,214 200,214 240,208', 2))) + ''.join(pa(d, s='#7f98a3', w=1.3, o=.8) for d in ('M140,228 C160,222 190,226 222,222 C240,219 250,212 260,200', 'M206,226 C214,240 222,250 236,262', 'M170,226 C166,240 160,250 152,262', 'M250,232 C244,244 236,252 226,258')) + '</g>'
b += pa(pol(BAG), s='#4b5a62', w=1.7) + img('bag_hand', w, h)
page('bag', w, h, b, f'<clipPath id="bag"><path d="{pol(BAG)}"/></clipPath>')

# ---- plastic chairs, the same two in both tent pictures
def chair_back(x, y, s, c, d):  # from behind: the slatted back and the legs
    return f'<g transform="translate({x} {y}) scale({s})">' + pa('M-52,70 L-58,150 M52,70 L58,150', s='#3a2a26', w=13) + pa('M-52,70 L-58,150 M52,70 L58,150', s=d, w=9) + pa('M-54,76 C-60,20 -56,-6 -40,-10 L40,-10 C56,-6 60,20 54,76Z', c) + ''.join(pa(f'M{k},8 L{k},58', s=d, w=7) for k in (-28, -10, 10, 28)) + '</g>'
def chair_front(x, y, s, c, d):  # the seat towards us; the back of the chair is under the sheet
    return f'<g transform="translate({x} {y}) scale({s})">' + pa('M-44,6 L-46,74 M44,6 L46,74', s='#3a2a26', w=10) + pa('M-44,6 L-46,74 M44,6 L46,74', s=d, w=6) + pa('M-50,-58 L50,-58 L56,-6 L-56,-6Z', d) + ''.join(pa(f'M{k},-56 L{k * 1.05},-10', s='#3f6a80', w=4) for k in (-28, -9, 9, 28)) + pa('M-56,-8 L56,-8 L76,20 L-76,20Z', c) + pa('M-76,20 L76,20 L74,31 L-74,31Z', d) + pa('M-68,31 L-72,100 M68,31 L72,100', s='#3a2a26', w=14) + pa('M-68,31 L-72,100 M68,31 L72,100', s=c, w=10) + '</g>'
def chair_side(x, y, s, c, d, flip=1):  # the back at x, the seat to the left; feet on y
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">' + ''.join(pa(p, s='#1d1a20', w=14) + pa(p, s=q, w=10) for p, q in (('M-14,-132 L2,0', d), ('M-92,-130 L-100,0', c))) + pa('M-104,-142 L-6,-136 L-4,-120 L-104,-126Z', c) + pa('M-12,-136 C-4,-190 2,-230 8,-276 L22,-274 C18,-226 10,-180 4,-132Z', c) + pa('M-96,-138 L-92,-186 L-4,-190', s='#1d1a20', w=12) + pa('M-96,-138 L-92,-186 L-4,-190', s=c, w=8) + '</g>'

# ---- 2 the wind under the sheet: over two plastic chairs, back to back
im = rd('t0'); h, w = im.shape[:2]
SHEET = [(42, 156), (60, 153), (108, 160), (125, 148), (160, 133), (200, 127), (250, 133), (300, 127), (350, 95), (400, 72), (450, 65), (500, 76), (545, 88), (572, 96), (596, 114), (614, 144), (627, 190), (640, 250), (660, 290), (674, 308), (672, 322), (664, 325), (655, 315), (640, 312), (610, 326), (560, 342), (520, 368), (490, 388), (465, 403), (455, 400), (448, 380), (435, 355), (400, 332), (370, 305), (340, 270), (312, 241), (290, 243), (245, 250), (225, 235), (205, 210), (185, 187), (150, 183), (120, 187), (88, 196), (76, 192), (60, 165)]
KIRAN = [(228, 335), (236, 327), (246, 327), (252, 338), (262, 344), (290, 354), (305, 354), (311, 350), (293, 344), (290, 333), (289, 318), (295, 312), (292, 303), (310, 298), (330, 300), (345, 311), (346, 325), (343, 338), (338, 348), (347, 352), (360, 370), (372, 388), (376, 402), (372, 414), (388, 421), (399, 434), (394, 440), (370, 438), (350, 434), (330, 439), (318, 438), (314, 432), (300, 432), (295, 422), (297, 413), (316, 404), (318, 392), (311, 370), (290, 370), (268, 363), (252, 352), (240, 347), (230, 343)]
cut('t0_sheet', im, mask(im.shape, SHEET)); cut('t0_kiran', im, mask(im.shape, KIRAN))
cv2.imwrite(OUT + 't00.png', fill(im, mask(im.shape, [(540, 84), (606, 40), (640, 40), (650, 125), (640, 205), (600, 200), (560, 110)], SHEET[11:22] + [(560, 200)], [(614, 200), (648, 200), (676, 300), (680, 330), (640, 340)])))
pink, dk = '#b9636a', '#8d444c'
b = img('t00', w, h) + '<g mask="url(#soft)"><g filter="url(#wash)">' + f'<path d="M130,277 L420,277 L420,350 L130,356Z" fill="#e0ddcd"/>' + ''.join(pa(f'M{x},{y} l{l},-1', s='#e6ecdf', w=2.4, o=.8) for x, y, l in ((180, 290, 40), (232, 300, 36), (190, 314, 50), (262, 290, 30), (246, 326, 44), (184, 332, 30)))
b += '<path d="M130,360 L250,343 L420,338 L700,352 L700,366 L420,350 L250,354 L130,374Z" fill="#8c755b"/><path d="M130,373 L250,354 L420,349 L700,364 L700,414 L420,400 L250,406 L130,428Z" fill="#9a8167"/>' + pa('M130,360 L250,343 L420,338 L700,352', s='#5b4a3a', w=1.6) + '<path d="M130,428 L250,406 L420,400 L700,414 L700,500 L130,500Z" fill="#ddc3a5"/></g></g>'
b += '<ellipse cx="480" cy="462" rx="190" ry="30" fill="#6f6357" opacity=".5" filter="url(#b)"/><path d="M640,410 L695,420 L695,500 L560,500Z" fill="#8d8a86" opacity=".35" filter="url(#b)"/>'
b += '<g filter="url(#p)">' + pa('M286,236 L460,250 L640,300 C652,340 650,390 640,432 C600,446 560,440 520,446 C470,436 430,430 404,420 C370,416 330,414 300,416 C296,360 292,300 286,236Z', dk, w=2.4) + ''.join(pa(d, s='#6b2f38', w=2.2, o=.7) for d in ('M420,300 C410,350 412,390 420,424', 'M610,310 C600,360 604,400 614,438', 'M572,330 C566,370 570,410 566,440', 'M300,300 C306,350 304,390 312,414')) + ''.join(flower(x, y, .9, o=.45) for x, y in ((592, 352), (628, 372), (588, 400), (626, 412), (398, 300), (404, 370))) + chair_back(345, 272, .98, '#9cc3d4', '#6f9db3') + '</g>'
b += '<ellipse cx="345" cy="436" rx="62" ry="8" fill="#4a3a33" opacity=".5" filter="url(#b)"/>' + img('t0_kiran', w, h) + '<g filter="url(#p)">' + chair_front(498, 392, .98, '#9cc3d4', '#6f9db3') + '</g>' + img('t0_sheet', w, h)
b += '<g filter="url(#p)">' + pa('M540,87 C585,90 606,120 618,155 C630,195 634,245 660,290', s='#6b2f38', w=3) + '</g>'
page('t0', w, h, b, '<filter id="edge" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter><mask id="soft" maskUnits="userSpaceOnUse" x="0" y="0" width="694" height="521"><path d="M182,262 L440,262 L440,330 L650,330 L650,400 L676,400 L676,450 L640,496 L440,500 L160,490 L150,400 L182,390Z" fill="#fff" filter="url(#edge)"/></mask>')

# ---- 3 dinner in the tent at night: the sheet hangs over the same two chairs
im = rd('t3'); h, w = im.shape[:2]
AMMA = [(226, 212), (232, 204), (246, 200), (250, 186), (268, 175), (290, 174), (308, 185), (316, 200), (313, 212), (312, 229), (306, 238), (294, 249), (290, 253), (307, 262), (304, 285), (307, 300), (322, 306), (330, 314), (337, 322), (341, 345), (343, 362), (343, 420), (160, 420), (164, 365), (169, 345), (180, 320), (189, 300), (195, 275), (204, 251), (222, 241), (236, 234), (227, 223)]
GIRL = [(376, 236), (383, 219), (400, 209), (420, 209), (436, 221), (440, 240), (448, 255), (448, 268), (438, 276), (432, 274), (450, 284), (458, 300), (461, 320), (456, 335), (470, 400), (340, 400), (343, 352), (356, 318), (366, 300), (374, 282), (388, 277), (380, 262), (378, 250)]
BOY = [(470, 242), (480, 230), (498, 224), (520, 225), (538, 235), (543, 250), (540, 268), (531, 284), (550, 295), (560, 318), (566, 345), (569, 372), (565, 420), (436, 420), (433, 350), (462, 344), (460, 330), (470, 322), (487, 325), (498, 306), (494, 295), (484, 288), (477, 275)]
LAMP = [(168, 150), (188, 150), (199, 168), (196, 180), (200, 205), (198, 222), (200, 235), (160, 235), (160, 222), (156, 205), (159, 180), (157, 168)]
LOW = [(96, 356), (150, 352), (330, 340), (560, 345), (606, 392), (640, 378), (694, 384), (694, 521), (0, 521), (0, 440), (70, 426)]
BIN = [(98, 332), (110, 325), (140, 325), (152, 330), (149, 360), (146, 380), (100, 380)]
cut('t3_keep', im, mask(im.shape, AMMA, GIRL, BOY, LAMP, LOW, BIN)); cv2.imwrite(OUT + 't30.png', im)
CITY = lambda x, y, q: f'<rect x="{x}" y="{y}" width="{q}" height="{200 - y}" fill="#222c3e"/>'
b = img('t30', w, h) + '<g filter="url(#wash)"><path d="M84,0 L560,0 L694,60 L694,44 L640,70 L640,200 L84,200Z" fill="url(#sky)"/>' + ''.join(CITY(*c) for c in ((96, 120, 40), (150, 96, 34), (196, 116, 60), (270, 84, 36), (318, 110, 52), (388, 92, 30), (430, 118, 54), (500, 90, 40), (552, 112, 60), (604, 78, 32)))
b += '<path d="M0,206 L110,190 L110,352 L0,362Z" fill="#4d4a4a"/><path d="M0,203 L110,188 L110,194 L0,210Z" fill="#8f8c8a"/><path d="M570,186 L694,190 L694,390 L570,352Z" fill="#4d4a4a"/><path d="M570,184 L694,189 L694,195 L570,190Z" fill="#8f8c8a"/><path d="M0,358 L120,348 L120,430 L0,444Z" fill="#6e6d72"/><path d="M570,350 L694,372 L694,400 L570,400Z" fill="#62616a"/></g>'
b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd27a"/><circle cx="{x}" cy="{y}" r="{r * 2.4}" fill="#ffb84a" opacity=".25"/>' for x, y, r in ((110, 128, 2), (164, 112, 2.4), (214, 126, 2), (284, 100, 2.4), (342, 122, 2), (400, 108, 2), (452, 128, 2.4), (516, 104, 2), (574, 124, 2), (618, 96, 2))) + ''.join(f'<circle cx="{random.randrange(30, 680)}" cy="{random.randrange(8, 78)}" r="{random.uniform(.7, 1.5):.1f}" fill="#f6efdb"/>' for _ in range(34))
wall = 'M104,140 C250,166 440,166 594,140 C590,220 584,300 580,372 C420,356 260,352 112,366 C112,290 108,210 104,140Z'
b += f'<g filter="url(#p)"><path d="{wall}" fill="url(#wall)"/>' + ''.join(pa(d, s='#5f2a30', w=2, o=.5) for d in ('M150,160 C146,230 150,300 156,360', 'M226,166 C232,230 226,290 230,350', 'M346,168 C340,230 350,290 346,350', 'M458,166 C466,230 456,290 462,352', 'M540,156 C534,230 546,290 540,360')) + ''.join(flower(x, y, 1, '#f6cdb2', .5) for x, y in ((130, 200), (128, 270), (214, 186), (222, 250), (330, 196), (350, 250), (352, 300), (372, 190), (452, 200), (462, 250), (500, 190), (556, 200), (564, 262), (572, 326), (140, 316), (590, 360))) + '</g>'
b += '<circle cx="178" cy="196" r="95" fill="url(#glow)"/>'
b += '<g filter="url(#p)">' + chair_side(604, 416, .96, '#86a7ba', '#5d7c90', -1) + '</g>' + img('t3_keep', w, h) + '<g filter="url(#p)">' + chair_side(94, 416, .96, '#86a7ba', '#5d7c90') + '</g>'
roof = 'M100,140 C96,132 104,126 116,126 C260,146 440,146 584,126 C598,126 604,132 600,140 C598,160 592,172 590,180 C560,176 540,190 500,184 C450,178 430,192 380,188 C330,182 300,194 250,188 C210,180 180,186 150,182 C130,176 120,182 108,178Z'
side = lambda f: f'<g transform="{f}">' + pa('M114,126 C90,126 82,140 76,166 C68,206 50,246 28,274 C40,288 52,276 64,286 C76,278 88,288 108,280 C114,230 112,180 116,140Z', '#a3545b', w=2.6) + ''.join(pa(d, s='#5f2a30', w=2, o=.65) for d in ('M100,140 C94,190 82,240 66,284', 'M90,146 C80,196 62,244 46,278', 'M108,160 C106,210 100,250 92,282')) + ''.join(flower(x, y, 1, '#f3d3c8', .55) for x, y in ((92, 176), (78, 216), (100, 232), (62, 254), (88, 262))) + '</g>'
b += '<g filter="url(#p)">' + side('') + side('translate(698 0) scale(-1 1)') + pa(roof, '#b9636a', w=2.6) + ''.join(pa(d, s='#e0a08c', w=3, o=.6) for d in ('M130,136 C260,154 440,154 570,136',)) + ''.join(flower(x, y, .9, '#f6d8cc', .75) for x, y in ((140, 158), (232, 168), (290, 164), (350, 170), (410, 166), (470, 168), (560, 156))) + '</g>'
page('t3', w, h, b, '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4863"/><stop offset="1" stop-color="#566680"/></linearGradient><linearGradient id="wall"><stop offset="0" stop-color="#a95f4e"/><stop offset=".25" stop-color="#b56a52"/><stop offset=".6" stop-color="#7d444a"/><stop offset="1" stop-color="#5c333e"/></linearGradient><radialGradient id="glow"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".95"/><stop offset=".4" stop-color="#ffc05a" stop-opacity=".55"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>')

# ---- 4 Paati hauls the trap, kneeling in the boat, and Ponni sits behind her (Ponni and the boat are from the first picture)
b0 = rd('b0'); bh, bw = b0.shape[:2]; cv2.imwrite(OUT + 'b00.png', b0)
am = im.copy(); hs = cv2.cvtColor(am, cv2.COLOR_BGR2HSV).astype(np.float32); gr = ((hs[..., 0] > 20) & (hs[..., 0] < 95) & (hs[..., 1] > 45)).astype(np.float32); gr = cv2.GaussianBlur(gr, (0, 0), 1)[..., None]
V = hs[..., 2:3]; sari = np.clip(np.array([.62, .74, .96], np.float32) * (V * 1.45 + 22), 0, 255)   # BGR: the fawn of her sari on the shore
am = np.clip(am * (1 - gr) + sari * gr, 0, 255).astype(np.uint8)
PA = [p for p in AMMA if p not in ((343, 420), (160, 420), (343, 362))]; i = PA.index((341, 345)); PA[i + 1:i + 1] = [(343, 362), (334, 382), (332, 394), (300, 402), (262, 404), (240, 412), (205, 408), (180, 398), (167, 382)]
plate = np.zeros(am.shape[:2], np.uint8); cv2.fillPoly(plate, [np.array([(248, 322), (262, 316), (284, 322), (290, 312), (336, 318), (339, 330), (326, 344), (290, 349), (260, 342)], np.int32)], 1)
lap = am.copy(); lap[300:352, 244:342] = cv2.GaussianBlur(am[345:397, 200:298], (0, 0), .6); a = cv2.GaussianBlur(plate.astype(np.float32), (0, 0), 1)[..., None]; am = np.clip(am * (1 - a) + lap * a, 0, 255).astype(np.uint8)
cut('paati', am, mask(am.shape, PA))
s = .70; tx, ty = 415, -92   # she faces left now
WT = lambda x, y: (tx - x * s, ty + y * s)
trap = '<g transform="translate(62 200) rotate(-6)">' + pa('M-40,-46 C-46,0 -40,40 -26,58 L26,58 C40,40 46,0 40,-46Z', '#b98d4e', w=2.4) + ''.join(pa(f'M{k},-46 C{k * 1.15},0 {k},40 {k * .65},58', s='#6b4a22', w=1.8) for k in (-26, -13, 0, 13, 26)) + ''.join(pa(f'M{-43 + abs(y) * .05},{y} Q0,{y + 9} {43 - abs(y) * .05},{y}', s='#e0bd7c', w=3) for y in (-26, -4, 18, 38)) + pa('M-40,-46 Q0,-60 40,-46 Q0,-34 -40,-46Z', '#4a3418', w=2.4) + ''.join(pa(d, s='#4f7a3a', w=4) for d in ('M-36,30 q-14,16 -8,40', 'M20,54 q6,18 -2,34', 'M-8,58 q-8,14 0,26')) + pa('M-38,-48 Q-20,-84 2,-92 M38,-48 Q22,-84 2,-92', s='#d9c296', w=3) + '</g>'
(ax, ay), (ex, ey) = WT(324, 313), WT(280, 313)
rope = lambda c, q: pa(f'M56,106 Q120,116 {ax:.0f},{ay:.0f} L{ex:.0f},{ey:.0f} C{ex + 14:.0f},{ey + 6:.0f} {ex + 16:.0f},{ey + 24:.0f} {ex - 4:.0f},{ey + 30:.0f} C{ex - 20:.0f},{ey + 36:.0f} {ex - 16:.0f},{ey + 46:.0f} {ex + 6:.0f},{ey + 44:.0f}', s=c, w=q)
b = img('b00', bw, bh) + '<ellipse cx="226" cy="186" rx="62" ry="12" fill="#3a2612" opacity=".5" filter="url(#b)"/><ellipse cx="68" cy="262" rx="52" ry="11" fill="#1f2c26" opacity=".7" filter="url(#b)"/><g filter="url(#p)">' + trap + '</g>'
b += f'<g transform="translate({tx} {ty}) scale({-s} {s})">' + img('paati', w, h) + '</g><g filter="url(#p)">' + rope('#5a4226', 5) + rope('#d9c296', 3) + '</g>'
b += f'<g transform="translate({tx} {ty}) scale({-s} {s})">' + img('paati', w, h, 'clip-path="url(#hand)"') + '</g>' + ''.join(pa(d, s='#eef5f4', w=2.4, o=.85) for d in ('M14,268 Q66,294 120,266', 'M30,286 Q70,300 110,284'))
page('b2', bw, bh, b, '<clipPath id="hand"><path d="M262,300 L288,300 L290,311 L264,311Z M312,302 L330,306 L331,312 L313,311Z"/></clipPath>')

# ---- 5 the drifting branch comes down the channel
im = rd('b3'); h, w = im.shape[:2]; hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
lf = np.zeros((h, w), np.float32); lf[:76, 176:446] = ((hs[:76, 176:446, 1] > 50) | (hs[:76, 176:446, 2] < 130)).astype(np.float32); lf[30:76, 352:446] = 0; lf[22:, 385:] = 0
lf = cv2.dilate(lf, np.ones((5, 5), np.uint8)); im2 = fill(im, lf)
edge = np.zeros((h, w), np.float32); edge[:, 474:] = 1; edge = cv2.GaussianBlur(edge, (0, 0), 1)[..., None]
paper = np.median(im[200:340, 480:500].reshape(-1, 3), 0).astype(np.float32) + grain(im.shape, 2, 1)
cv2.imwrite(OUT + 'b30.png', np.clip(im2 * (1 - edge) + paper * edge, 0, 255))
def spray(x, y, a, n=5, s=1):  # a wet twig with its leaves
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + pa('M0,0 L44,0', s='#3b2a1c', w=2.6) + ''.join(pa(f'M{8 + k * 9},0 q6,{-13 * d} 17,{-13 * d} q-3,{12 * d} -17,{13 * d}Z', random.choice(('#5f7a34', '#6f8a3c', '#4c6630')), '#2c3a1c', 1) for k in range(n - 1) for d in (1, -1)) + '</g>'
br = 'M126,74 C170,64 210,66 250,52 C290,42 330,44 372,26'
b = img('b30', w, h) + '<path d="M120,82 C180,74 250,64 372,38" stroke="#33453f" stroke-width="9" opacity=".45" fill="none" filter="url(#b)"/><g filter="url(#p)">' + ''.join(pa(d, s='#2e2017', w=q) for d, q in ((br, 15), ('M206,64 C214,44 232,30 250,20', 8), ('M262,50 C280,62 300,64 316,62', 7), ('M170,66 C166,50 156,42 150,36', 7), ('M312,44 C322,30 330,22 340,16', 6))) + ''.join(pa(d, s='#6b4d33', w=q) for d, q in ((br, 10), ('M206,64 C214,44 232,30 250,20', 5), ('M262,50 C280,62 300,64 316,62', 4), ('M170,66 C166,50 156,42 150,36', 4), ('M312,44 C322,30 330,22 340,16', 3))) + pa('M134,70 C174,61 210,62 250,49 C290,39 330,41 366,26', s='#a07c55', w=2, o=.8)
b += ''.join(spray(*q) for q in ((250, 20, -20, 5, .9), (236, 30, -80, 4, .7), (316, 62, 6, 5, .85), (296, 60, 40, 4, .6), (150, 36, -130, 5, .8), (162, 50, -170, 4, .7), (340, 16, -30, 4, .8), (372, 26, -12, 5, .95), (354, 34, 40, 4, .7), (222, 42, 200, 4, .6))) + '</g>'
b += ''.join(pa(d, s='#f4f8f6', w=q, o=.9) for d, q in (('M112,80 C130,88 160,84 190,78', 4), ('M206,76 C232,74 250,66 268,62', 3.4), ('M322,72 C340,64 360,54 384,44', 3.6), ('M120,66 q-10,6 -14,14', 3), ('M276,72 q20,2 40,-2', 2.6)))
page('b3', w, h, b)

# ---- 6 every fish has the nose to the flow, which comes from the left
im = rd('b4'); h, w = im.shape[:2]
im2 = fill(im, mask(im.shape, [(0, 236), (20, 234), (46, 231), (51, 238), (40, 256), (26, 262), (4, 270), (0, 270)], [(0, 292), (28, 280), (56, 271), (79, 272), (76, 288), (62, 306), (40, 312), (14, 318), (0, 326)], [(88, 255), (100, 255), (112, 276), (104, 277)]), 4)
def fish(dst, src, sc, at):
    x0, y0, x1, y1 = src; p = cv2.resize(im[y0:y1, x0:x1], None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); m = np.zeros(p.shape[:2], np.uint8); cv2.fillPoly(m, [np.array([(1, 1), (p.shape[1] - 2, 1), (p.shape[1] - 2, p.shape[0] - 2), (1, p.shape[0] - 2)], np.int32)], 255)
    return cv2.seamlessClone(p, dst, m, (at[0] + p.shape[1] // 2, at[1] + p.shape[0] // 2), cv2.NORMAL_CLONE)
im2 = fish(im2, (119, 271, 232, 344), .92, (8, 270)); im2 = fish(im2, (364, 264, 462, 314), .8, (14, 226))
cv2.imwrite(OUT + 'b40.png', im2); page('b4', w, h, img('b40', w, h))
