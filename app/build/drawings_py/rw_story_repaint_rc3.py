# edits to painted pictures, kept in their own look: python3 rw_story_repaint_rc3.py <out folder>, then add_drawing.py with each credit
# 1 pixel work here (things taken out, things cut out); 2 the new parts are laid over in the browser, with a watercolour filter
# It starts from the pictures as they were before the edit: the "before" folder is made on the first run.
import cv2, numpy as np, math, random, subprocess, os, sys, shutil
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content/media/img/"); O = os.path.abspath(sys.argv[1]) + "/"; B = O + "before/"; os.makedirs(B, exist_ok=True)
rng = np.random.default_rng(3); random.seed(4); J = ''.join
def rd(p):
    f = B + p.replace("/", "_") + ".webp"
    if not os.path.exists(f): shutil.copy(M + p + ".webp", f)
    return cv2.imread(f).astype(np.float32)
def mask(im, pts, blur=.8, grow=0):
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    if grow: m = cv2.dilate(m, np.ones((2 * grow + 1,) * 2, np.uint8))
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), blur) if blur else m.astype(np.float32)
gray = lambda im: cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
hsv = lambda im: cv2.split(cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV))
mix = lambda a, b, m: a * (1 - m[..., None]) + b * m[..., None]
bgr = lambda h: np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], np.float32)
tex = lambda im, s=2, a=5: (cv2.GaussianBlur(rng.normal(0, 1, im.shape[:2]).astype(np.float32), (0, 0), s) * a * s)[..., None]
def smooth(im, m, ok, s=18):  # fill m with the soft colour of the good pixels round it
    v = ((m < .02) & ok).astype(np.float32); f = n = 0
    for k, e in ((1, 1), (2.5, .02), (7, .0004)):  # where nothing good is near, look further away
        f = f + e * cv2.GaussianBlur(im * v[..., None], (0, 0), s * k); n = n + e * cv2.GaussianBlur(v, (0, 0), s * k)[..., None]
    return mix(im, f / (n + 1e-9) + tex(im), m)
def telea(im, m, r=6): return mix(im, cv2.inpaint(np.clip(im, 0, 255).astype(np.uint8), (m > .02).astype(np.uint8), r, cv2.INPAINT_TELEA).astype(np.float32), m)
def tint(im, m, lo, hi, a, b, L=None):  # new colour, same light and shade
    t = np.clip(((gray(im) if L is None else L) - a) / (b - a), 0, 1)[..., None]; return mix(im, bgr(lo) * (1 - t) + bgr(hi) * t, m)
def cut(n, im, a): cv2.imwrite(O + n + ".png", np.dstack([np.clip(im, 0, 255), a * 255]).astype(np.uint8))
def page(n, im, over):  # the overlay uses the picture's own pixel units
    h, w = im.shape[:2]; cv2.imwrite(O + n + "_0.png", np.clip(im, 0, 255))
    open(O + n + ".html", "w").write(f'''<!DOCTYPE html><style>body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>
<filter id="p" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.8" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .1  0 0 0 0 .09  0 0 0 0 .12  1 0 0 0 -.36" result="c"/><feComposite in="c" in2="d" operator="in" result="e"/><feMerge><feMergeNode in="d"/><feMergeNode in="e"/></feMerge></filter>
<filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".15" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter><filter id="b"><feGaussianBlur stdDeviation="2.2"/></filter><filter id="b1"><feGaussianBlur stdDeviation=".8"/></filter></defs><image href="{n}_0.png" width="{w}" height="{h}"/>{over}</svg>''')
def img(n, im, t='', s=''): return f'<image href="{n}.png" width="{im.shape[1]}" height="{im.shape[0]}" transform="{t}" {s}/>'
K = '#2a1a12'
P = lambda d, f='none', w=1.1, c=K, x='': f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
paint = lambda *b: '<g filter="url(#p)">' + J(b) + '</g>'

# 1 Ponni draws four people: Paati, Amma, Ponni, Selvan
def hatch(d, col, box, step=3.2):
    x, y, w, h = box; i = f'c{random.randrange(10**7)}'; l = ''; k = -h
    while k < w + h: l += f'<line x1="{x+k+random.uniform(-1,1):.1f}" y1="{y+h}" x2="{x+k+h*.6+random.uniform(-2,2):.1f}" y2="{y}" stroke="{col}" stroke-width="{random.uniform(1.6,3):.1f}" opacity="{random.uniform(.55,.95):.2f}"/>'; k += step
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{col}" opacity=".45"/><g clip-path="url(#{i})">{l}</g><path d="{d}" fill="none" stroke="{col}" stroke-width="1.8"/>'
SK = '#c98a5c'
def figure(x, y, s, dress, hair, kind):  # feet at x, y; 150 tall at s=1
    o = ''
    if kind == 'boy': o += hatch('M-14,-48 L14,-48 L15,-8 L3,-8 L0,-36 L-3,-8 L-15,-8Z', '#3f8ab8', (-16, -50, 32, 44)) + hatch('M-15,-92 L15,-92 L17,-46 L-17,-46Z', dress, (-18, -94, 36, 50))
    else:
        o += f'<path d="M-7,-28 L-8,-3 M8,-28 L8,-3" stroke="{SK}" stroke-width="6"/>' + hatch('M-13,-93 L13,-93 L16,-62 L30,-20 L-30,-20 L-16,-62Z', dress, (-32, -95, 64, 77))
        if kind == 'paati': o += hatch('M-14,-93 L-4,-93 L28,-40 L24,-22 L14,-22Z', '#d8a021', (-16, -95, 46, 75))
    o += f'<path d="M-14,-88 L-33,-56 M14,-88 L33,-56" stroke="{SK}" stroke-width="5.5" stroke-linecap="round"/><path d="M-13,-2 L-4,-2 M5,-2 L14,-2" stroke="#8a4a2a" stroke-width="5" stroke-linecap="round"/>'
    if kind == 'paati': o += hatch('M-11,-134 a11,10 0 1,1 22,0 a11,10 0 1,1 -22,0Z', hair, (-12, -146, 24, 24), 2.2)
    elif kind != 'boy': o += hatch('M-20,-120 C-26,-100 -24,-88 -18,-86 L18,-86 C24,-88 26,-100 20,-120Z', hair, (-26, -122, 52, 38), 2.2)
    o += f'<circle cx="0" cy="-112" r="19" fill="#dfa877" stroke="{K}" stroke-width="1.5"/>' + hatch('M-20,-112 C-22,-140 22,-140 20,-112 C12,-124 -8,-126 -20,-112Z', hair, (-22, -136, 44, 26), 2)
    o += f'<circle cx="-7" cy="-111" r="2" fill="{K}"/><circle cx="7" cy="-111" r="2" fill="{K}"/><path d="M-7,-103 Q0,-97 7,-103" fill="none" stroke="{K}" stroke-width="1.8"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
im = rd("sci.animals.animals-around-us.L1/story.0")
m = mask(im, [(18, 424), (64, 396), (98, 379), (130, 372), (160, 392), (178, 410), (205, 410), (236, 430), (230, 444), (165, 487), (146, 499), (128, 496), (100, 484), (20, 436)], 2)
im = mix(im, np.array([212, 230, 242], np.float32) + tex(im, 2, 3), m)
gs = J(f'<path d="M{-25+k*14},{4+random.uniform(-4,8):.0f} l{random.uniform(40,80):.0f},-2" stroke="#8fb548" stroke-width="3" opacity=".6"/>' for k in range(24))
page("aa0", im, f'<g filter="url(#r)" transform="matrix(.37 .17 -.2 .36 42 441)">{gs}{figure(20,2,1.1,"#b8465a","#9c9a9c","paati")}{figure(104,2,1.2,"#5aa83c",K,"amma")}{figure(184,2,.88,"#8a4fb0",K,"girl")}{figure(256,2,.68,"#ef8a2c",K,"boy")}</g>')

# 2 The dry tank: mud where the water was
im = rd("sci.animals.animal-bodies.L3/story.0")
w = mask(im, [(0, 187), (50, 180), (130, 177), (250, 174), (330, 174), (400, 176), (460, 184), (499, 191), (499, 217), (440, 222), (385, 227), (372, 219), (345, 212), (340, 205), (330, 190), (310, 186), (292, 192), (283, 206), (285, 226), (282, 234), (236, 231), (192, 232), (188, 234), (182, 226), (196, 208), (196, 196), (176, 184), (160, 184), (148, 198), (146, 206), (132, 208), (127, 218), (116, 227), (70, 216), (40, 209), (0, 206)], .7)
L = cv2.GaussianBlur(gray(im), (0, 0), 1); w[:, 499:] = 0
mud = bgr('#8f6a48') * .75 + bgr('#d8a97c') * .25 * (L / 200)[..., None] + tex(im, 2.5, 4)
im = mix(im, mud, w)
cr = J(P(d, 'none', .9, '#5a3a24', 'opacity=".8"') for d in ('M4,192 l22,4 l14,-6 M26,196 l10,8 M58,186 l20,8 l24,-4 M78,194 l6,12 M102,190 l18,10 M206,182 l16,6 l26,-4 M222,188 l-6,14 l20,8 M248,184 l14,12 l-10,14 M236,210 l16,2 M262,196 l16,-2 M352,184 l20,6 l26,-5 M372,190 l4,14 M398,185 l14,12 l30,-4 M412,197 l-6,14 M442,193 l20,8 l30,-3 M462,201 l-4,10', 'M120,184 l20,4 M214,222 l14,-8 M420,212 l20,-4'))
page("ab0", im, '<g filter="url(#r)">' + cr + '</g>')

# 3 The officer of 1791, a fish as long as a hand in the bark, a kite and a crow
im = src = rd("sci.animals.animal-bodies.L3/story.2"); L = gray(im); sky = (L > 175)
bd = (L < 105).astype(np.float32)
kl = mask(im, [(216, 26), (240, 30), (268, 48), (300, 50), (300, 66), (285, 76), (262, 81), (238, 86), (236, 75), (244, 62)], 0) * bd
kr = mask(im, [(322, 44), (385, 10), (418, 12), (418, 30), (404, 68), (404, 80), (362, 78), (345, 72), (322, 62)], 0) * bd
ki = tint(im, np.ones(L.shape, np.float32), '#2c1a10', '#8f6038', 22, 75)
cut("kite", ki, cv2.GaussianBlur(cv2.dilate(kl, np.ones((2, 2))), (0, 0), .5)); cut("crow", im, cv2.GaussianBlur(cv2.dilate(kr, np.ones((2, 2))), (0, 0), .5))
fp = [(192, 166), (198, 183), (191, 204), (194, 222), (182, 226), (180, 243), (166, 243), (160, 262), (160, 292), (136, 284), (147, 262), (141, 240), (120, 232), (139, 210), (150, 190), (172, 173)]
cut("fish", im, mask(im, fp, .6)); cut("book", im, mask(im, [(243, 180), (262, 175), (270, 182), (294, 182), (301, 190), (309, 196), (309, 209), (303, 214), (287, 220), (272, 220), (255, 214)], .6))
m = mask(im, [(167, 132), (200, 101), (236, 88), (212, 26), (272, 44), (303, 50), (318, 44), (385, 8), (422, 10), (420, 66), (476, 62), (476, 132), (425, 166), (405, 142), (345, 128), (345, 96), (285, 96), (260, 108), (212, 136), (180, 150), (167, 158)], 1, 1)
m = np.maximum(m, mask(im, [(152, 168), (196, 160), (222, 205), (216, 250), (190, 262), (200, 282), (186, 284), (168, 292), (158, 296)], 1))
m = np.maximum(m, mask(im, [(318, 60), (420, 60), (420, 96), (318, 96)], 1)); sky = cv2.erode(sky.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
im = smooth(im, m, sky, 14); im = smooth(im, mask(im, [(268, 222), (290, 222), (290, 262), (268, 262)], 1), sky, 8); im = smooth(im, mask(im, [(334, 222), (352, 222), (352, 262), (334, 262)], 1), sky, 8); im = smooth(im, mask(im, [(284, 122), (294, 98), (318, 98), (341, 114), (336, 126), (318, 122)], 1), sky, 8)
yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(np.float32); u = (yy - 160) % 108; u = np.where(u > 54, 108 - u, u)
bark = cv2.remap(src, 78 + (xx - 95) * 1.1, 292 + u, cv2.INTER_LINEAR)
im = mix(im, bark, mask(im, [(97, 206), (112, 205), (126, 186), (142, 172), (157, 158), (160, 200), (163, 250), (166, 298), (145, 302), (122, 286), (112, 274), (100, 235)], .8))
edge = P('M157,156 L158,172 L162,178 L159,192 L162,198 L160,214 L164,220 L161,236 L165,242 L163,258 L167,264 L165,280 L168,298 L163,298 L158,250 L154,170Z', '#2a201b', 1, '#241a16') + J(P(f'M{104+k%2*8},{200+k*15} q20,6 48,-2', 'none', .9, '#2c211c', 'opacity=".7"') for k in range(6))
CO, CL, CR = '#3b4c6b', '#5a7096', '#eadfc6'
man = (P('M286,232 L338,232 L338,300 L317,302 L312,262 L304,302 L283,300Z', CR) + P('M284,299 L303,300 L301,353 L286,352Z', '#f4efe4') + P('M317,300 L340,299 L339,358 L323,358Z', '#f4efe4') + P('M307,264 L312,262 L318,301 L304,301Z', '#d9cca9', 0) + P('M288,305 q8,3 14,0 M321,305 q9,3 17,0', 'none', 1)
  + P('M292,162 L314,156 L310,190 L309,238 L288,238 L288,190Z', CR) + P('M279,178 Q282,165 293,160 L291,190 L290,232 L286,268 L282,304 L271,300 Q278,262 284,226Z', CO)
  + P('M308,160 L323,150 L343,160 Q353,168 355,190 L354,220 L340,226 Q346,262 355,304 Q338,311 319,308 L311,250 L307,200Z', CO) + P('M314,196 Q312,240 325,300 M336,226 Q338,262 343,300', 'none', 1, '#1d2a40') + P('M309,162 L304,186 L309,200 L317,178Z', CL)
  + J(f'<circle cx="{311+i*.8:.1f}" cy="{214+i*13}" r="1.6" fill="#d9b25a" stroke="{K}" stroke-width=".6"/>' for i in range(4))
  + P('M297,154 L317,149 L319,158 L309,166 L300,164Z', '#fbf8ee') + P('M303,163 L301,178 L307,180 L309,164Z', '#fbf8ee')
  + P('M333,166 Q349,162 354,180 L358,208 Q357,226 342,224 L309,214 L311,199 L337,204 L333,186Z', CO) + P('M337,204 q6,2 9,-2', 'none', 1, '#1d2a40') + P('M308,197 L322,200 L320,218 L305,213Z', CL) + P('M304,198 L309,197 L306,214 L302,212Z', '#fbf8ee', .8))
head = (P('M294,118 L320,118 L320,126 L312,127 L306,124 L296,124Z', '#dd9a76', 0) + P('M318,120 L331,122 Q333,134 328,144 L322,148 L320,134Z', '#4a2c1c') + P('M325,142 Q334,150 332,166 Q327,168 325,162 Q326,152 320,146Z', '#4a2c1c') + P('M322,143 l10,3 l-2,5 l-9,-3Z', '#17161a', .6)
  + P('M295.5,136 L306,133 L314,128 L318,140 L316,148 L309,153 L300,153 L296,148 L295,142Z', '#dd9a76', 0) + P('M295,142 L296,148 Q300,154 309,153 L317,146', 'none', 1.2) + P('M295.5,143 q4,1.5 7,0', 'none', 1.1, '#7a3a28')
  + P('M279,118 Q284,106 297,106 Q303,92 318,95 Q331,97 331,110 Q343,113 345,122 Q332,119 322,121 Q305,116 290,123 Q282,124 279,118Z', '#26242b') + P('M281,118 Q292,109 306,111 Q322,110 343,121', 'none', 1.3, '#8d8a93') )
buck = J(f'<rect x="{x}" y="{y}" width="5" height="4" fill="#d6d2c4" stroke="{K}" stroke-width=".7"/>' for x, y in ((284, 356), (326, 362)))
kite = f'<g transform="translate(268 68) scale(1.3) translate(-275 -60)">{img("kite", im)}' + P('M256,72 Q246,76 234,80 L239,84 L232,91 Q246,87 262,79Z', '#4a2d1a', .8) + P('M252,77 L239,82 M254,80 L240,87', 'none', .6, '#20120a') + P('M296,58 q6,0 6,5 q-4,-2 -7,-1Z', '#2a2420', .5) + P('M262,79 l-2,5 M268,79 l0,5', 'none', 1.4, '#c9a23a') + '</g>'
fish = P('M141,206 Q150,196 148,176 Q158,186 155,204 Q150,214 141,206Z', '#1c1310', 1) + img("fish", im, 'translate(151 190) rotate(8) scale(.25) translate(-165 -230)')
page("ab2", im, '<g filter="url(#r)">' + edge + '</g>' + fish + kite + img("crow", im) + paint(man) + img("book", im) + paint(P('M244,182 L261,177 L271,184 L293,183 L289,178 L272,178 L261,173 L246,177Z', '#f3ecdb', 1), head, buck))

# 4 The officer by the pot, the same coat and hat; a small fish at the top of the pot
im = src = rd("sci.animals.animal-bodies.L3/story.3")
cut("fish3", im, mask(im, [(303, 150), (305, 136), (325, 115), (343, 103), (348, 118), (354, 122), (345, 131), (341, 150)], .5))
ok = gray(im) > 205
im = smooth(im, mask(im, [(226, 50), (240, 44), (302, 70), (314, 86), (298, 125), (282, 116), (252, 92), (230, 72)], 1), ok, 12)
im = smooth(im, mask(im, [(292, 134), (296, 126), (322, 110), (343, 98), (345, 82), (366, 82), (368, 108), (356, 128), (346, 134)], 1), ok, 12)
H, S, V = hsv(src); L = gray(src)
def flat(pts, v):  # belt, shoulder strap: painted to the shade of the cloth round them
    global L; q = mask(src, pts, 1); L = L * (1 - q) + v * q
flat([(117, 167), (130, 176), (150, 197), (177, 210), (177, 221), (150, 214), (128, 200), (111, 183)], 105); flat([(168, 120), (192, 108), (207, 119), (205, 131), (182, 142)], 125); L = L + tex(src, 1.5, 4)[..., 0]
skin = (H < 12) & (S > 60) & (L > 105)
coat = mask(src, [(83, 229), (110, 178), (116, 160), (148, 118), (178, 102), (214, 92), (217, 118), (224, 142), (236, 140), (262, 133), (278, 137), (274, 150), (258, 153), (242, 170), (247, 188), (215, 211), (196, 220), (224, 241), (198, 251), (188, 238), (183, 249), (127, 252), (112, 242), (113, 212), (99, 239)], 0) * ((S > 45) | (L < 130)) * ((L < 110) | ~skin | (mask(src, [(164, 197), (205, 180), (236, 168), (249, 188), (215, 213), (186, 224)], 0) > 0))
tr = mask(src, [(98, 238), (112, 241), (127, 250), (183, 247), (190, 252), (222, 240), (250, 285), (247, 304), (214, 306), (213, 315), (180, 318), (110, 300), (110, 270)], 0) * ((S > 45) | (L < 130)) * (1 - coat)
close = lambda a: cv2.GaussianBlur(cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_CLOSE, np.ones((3, 3))), (0, 0), .5)
im = tint(im, close(tr), '#3a2c1e', '#f6ecd4', 30, 165, L); im = tint(im, close(coat), '#141a28', '#64799f', 28, 185, L)
over = (P('M251,128 L264,124 L266,131 L262,136 L252,135Z M276,112 L292,111 L288,118 L278,118Z', '#dd9a76', 0) + P('M250,84 L292,104 L290,112 L276,113 L268,106 L254,98Z', '#dd9a76', 0) + P('M229,110 Q236,106 241,112 L246,124 L254,130 L263,131 L262,137 Q258,144 246,146 L236,137 L228,126Z', '#dd9a76', 0) + P('M228,126 L236,137 L246,146 Q258,144 262,136', 'none', 1.3) + P('M254,137 q5,0 8,-3', 'none', 1.2, '#7a3a28')
  + P('M222,92 Q212,100 207,120 Q203,126 200,122 Q202,104 214,92Z', '#4a2c1c') + P('M214,92 l9,6 l-4,6 l-9,-6Z', '#17161a', .6)
  + '<g transform="translate(262 88) rotate(24)">' + P('M-40,6 Q-36,-10 -20,-12 Q-14,-30 4,-30 Q22,-30 24,-12 Q38,-8 42,8 Q26,0 12,4 Q-8,-2 -24,8 Q-36,12 -40,6Z', '#26242b') + P('M-38,5 Q-22,-8 0,-7 Q24,-8 40,7', 'none', 1.4, '#8d8a93') + '</g>'
  + P('M233,174 L243,169 L250,187 L238,195Z', CL) + P('M241,169 L246,166 L253,184 L249,188Z', '#fbf8ee', .8) + P('M208,142 L222,136 L226,144 L216,152Z', '#fbf8ee', .9)
  + J(f'<circle cx="{x}" cy="{y}" r="1.7" fill="#d9b25a" stroke="{K}" stroke-width=".6"/>' for x, y in ((214, 160), (210, 172))))
pot = P('M279,144 A45,9 0 0 1 361,144', 'none', 7.5, '#4a1c10') + P('M279,144 A45,9 0 0 1 361,144', 'none', 5.5, '#b25a34') + '<ellipse cx="321" cy="145" rx="36" ry="5.4" fill="#24100a"/>'
page("ab3", im, paint(pot) + f'<clipPath id="c"><rect x="280" y="100" width="90" height="49.5"/></clipPath><g clip-path="url(#c)">{img("fish3", im, "translate(324 151) scale(.42) translate(-322 -150)")}</g>' + paint(over))

# 5 The fish goes back: as long as the girl's hand
im = rd("sci.animals.animal-bodies.L3/story.4")
fp = [(178, 273), (193, 282), (200, 264), (213, 250), (222, 243), (228, 245), (231, 254), (232, 268), (226, 280), (236, 290), (224, 291), (216, 300), (188, 299)]
cut("fish4", im, cv2.GaussianBlur(cv2.erode(mask(im, fp, 0), np.ones((3, 3))), (0, 0), .5)); f = mask(im, fp, 1, 3); f = np.maximum(f, mask(im, [(222, 225), (236, 225), (236, 239), (222, 239)], 1))
im = smooth(im, f * (np.arange(391)[:, None] < 289), (gray(im) > 120) & (gray(im) < 225), 9); im = telea(im, f * (np.arange(391)[:, None] >= 287), 4)
page("ab4", im, P('M184,301 q24,7 48,0', 'none', 2, '#eef4f4') + img("fish4", im, 'translate(208 301) scale(.45) translate(-208 -300)') + P('M194,300 q14,5 29,0', 'none', 1.4, '#eef4f4'))

# 6 The muga silkworms walk down head first; Aita without dark glasses
im = rd("sci.animals.insects.L3/story.2")
c1 = [(296, 86), (306, 83), (318, 85), (326, 100), (331, 125), (336, 150), (339, 172), (344, 200), (350, 218), (357, 235), (368, 252), (369, 262), (364, 275), (354, 278), (340, 268), (324, 256), (313, 240), (303, 222), (295, 205), (290, 185), (289, 165), (290, 140), (292, 112)]
c2 = [(313, 272), (330, 270), (343, 281), (361, 295), (379, 313), (394, 331), (395, 343), (385, 348), (368, 340), (349, 327), (334, 312), (323, 296), (311, 284)]
cut("cat1", im, mask(im, c1, .6)); cut("cat2", im, mask(im, c2, .6))
m = np.maximum(mask(im, c1, 0, 5), mask(im, c2, 0, 5)); m = np.maximum(m, np.roll(m, 9, 1)); m = np.maximum(m, mask(im, [(290, 68), (330, 66), (332, 92), (288, 92)], 0)); m = np.maximum(m, mask(im, [(278, 100), (296, 98), (296, 124), (280, 118)], 0))
ins = np.roll(im, -56, 1); ys, xs = np.where(m > 0); c = (int((xs.min() + xs.max()) // 2), int((ys.min() + ys.max()) // 2))
im = cv2.seamlessClone(ins.astype(np.uint8), im.astype(np.uint8), (m * 255).astype(np.uint8), c, cv2.NORMAL_CLONE).astype(np.float32)
im = smooth(im, mask(im, [(119, 236), (122, 231), (129, 232), (130, 250), (122, 260), (109, 262), (112, 254), (116, 247)], .6), gray(im) < 70, 6)
def worm(n, x, y, pts, hx, hy):
    sh = ' '.join(f'{2*x-a+6},{2*y-b+3}' for a, b in pts)
    return f'<polygon points="{sh}" fill="#120c08" opacity=".6" filter="url(#b)"/>' + paint(f'<circle cx="{hx}" cy="{hy}" r="8.5" fill="#9a6a34" stroke="{K}" stroke-width="1"/>' + P(f'M{hx-3},{hy+6} l-2,4 M{hx+3},{hy+6} l2,4', 'none', 1.2) + f'<circle cx="{hx-3}" cy="{hy+2}" r="1" fill="{K}"/><circle cx="{hx+3}" cy="{hy+2}" r="1" fill="{K}"/>') + img(n, im, f'rotate(180 {x} {y})')
SKN = '#86482b'
face = '<g filter="url(#b1)">' + P('M67,233 L80,237 Q92,233 104,237 L119,234 L118,242 Q116,250 111,256 L106,251 Q100,258 90,257 Q80,254 78,244 L67,238Z', SKN, 1, SKN) + P('M82,250 Q91,258 102,252', 'none', 2, '#693620', 'opacity=".6"') + P('M84,238 Q92,236 100,240', 'none', 2.5, '#a8643f', 'opacity=".7"') + P('M106,238 L106,252', 'none', 2, '#a8643f', 'opacity=".8"') + '</g><g filter="url(#r)">' + P('M81,236.5 Q90,232 100,237 M110,236.5 Q114,233 118,235', 'none', 1.5, '#a39a92') + P('M84,245.5 Q92,249.5 100,246.5 M111,246 Q114,248 117,245.5', 'none', 1.3, '#25120a') + P('M86,242.5 Q92,240.5 99,243.5', 'none', .7, '#5a2c18') + P('M108,240 Q110,250 110.5,257 Q109,262 104,261', 'none', .9, '#4a2414') + '</g>'
page("in_s2", im, worm("cat1", 330, 180, c1, 356, 277) + worm("cat2", 354, 309, c2, 394, 339) + face)

# 7 The cicada climbs out of the split along the back of the old shell
im = src = rd("sci.animals.insects.L3/expl.1")
body = [(290, 66), (300, 58), (318, 56), (336, 60), (341, 68), (336, 78), (350, 84), (360, 96), (366, 112), (370, 132), (372, 142), (362, 152), (343, 158), (325, 146), (308, 132), (296, 118), (291, 98), (286, 86)]
cut("cic", im, mask(im, body, .6))
m = mask(im, [(243, 56), (262, 56), (274, 100), (260, 114), (252, 108), (250, 90)], 1); m = np.maximum(m, mask(im, [(252, 60), (268, 62), (276, 48), (330, 28), (346, 56), (372, 92), (404, 130), (452, 226), (440, 236), (396, 208), (404, 254), (388, 264), (372, 256), (338, 224), (320, 190), (314, 238), (300, 250), (292, 236), (298, 198), (290, 170), (282, 172), (272, 140), (262, 128), (258, 112), (266, 90), (246, 66)], 1))
right = xx[:391, :521] > 303 + (yy[:391, :521] - 52) * .39
pale = cv2.erode(((gray(im) > 195) & right).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; m = np.maximum(m, mask(im, [(330, 60), (360, 60), (460, 220), (452, 240), (404, 262), (388, 262)], 1) * right)
im = np.where((right & (m > .01))[..., None], smooth(im, m, pale, 16), im)
bark = np.roll(src, (22, 150), (0, 1))  # the bark of the other side of the trunk
im = mix(im, bark * .93, cv2.GaussianBlur((m > .3).astype(np.float32), (0, 0), 1.5) * ~right)
dx, dy = -98, 2
crack = P('M208,132 Q222,150 246,176 Q256,186 258,178 Q262,150 262,112 Q236,90 212,104Z', '#1a0d08', 1.6) + P('M207,130 Q224,156 247,178', 'none', 3.4, '#c98a4a') + P('M263,112 Q266,150 259,180', 'none', 3.4, '#c98a4a') + P('M252,180 l4,14 l-2,8', 'none', 1.8, '#1a0d08')
PG = '#c3d3a0'
legs = J(P(d, 'none', 4.2, K) + P(d, 'none', 2.6, '#a9b98a') for d in ('M200,92 L184,82 L176,64', 'M206,112 L186,112 L172,100', 'M262,98 L278,86 L282,68', 'M268,116 L288,112 L300,98'))
wing = P('M212,124 Q202,132 208,146 Q216,158 226,156 Q232,146 224,132Z', '#dfe6c4') + P('M212,128 Q212,144 224,152 M218,128 Q218,142 228,150', 'none', .8, '#7d9160') + P('M262,112 Q276,116 276,132 Q274,146 264,146 Q258,132 260,120Z', '#dfe6c4') + P('M265,116 Q270,130 266,142', 'none', .8, '#7d9160')
edgeT = P('M302,50 L320,98 L340,150 L362,206 L386,262', 'none', 3, '#33251f')
page("in_e1", im, '<g filter="url(#r)">' + edgeT + '</g>' + paint(crack) + paint(legs) + f'<g transform="translate({dx} {dy})">{img("cic", im)}</g>' + paint(wing))

# 8 A thin line of small ants at the foot of the wall
im = rd("sci.animals.insects.L3/setup.e1.0"); L = gray(im)
fl = mask(im, [(0, 272), (60, 246), (104, 226), (145, 208), (200, 186), (215, 180), (240, 174), (270, 180), (318, 205), (314, 235), (322, 262), (352, 282), (400, 310), (521, 345), (521, 378), (0, 378)], 0)
dk = ((L < cv2.GaussianBlur(L, (0, 0), 14) - 22) | (L < 60)) & (fl > 0)
nn, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(dk.astype(np.uint8), np.ones((3, 3), np.uint8)))
a = np.isin(lb, [i for i in range(1, nn) if st[i, 4] > 45 and st[i, 2] < 75]).astype(np.uint8); a = cv2.dilate(a, np.ones((7, 7), np.uint8)) * fl
a = np.maximum(a, np.maximum(mask(im, [(139, 212), (152, 206), (172, 204), (174, 226), (160, 233), (143, 230)], 0), mask(im, [(203, 188), (220, 183), (236, 198), (230, 206), (206, 201)], 0)))
im = telea(im, cv2.GaussianBlur(a.astype(np.float32), (0, 0), .8), 5); im = mix(im, im + tex(im, 1, 4), cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1))
def tiny(x, y, r, s): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.0f}) scale({s:.2f})"><path d="M-1,0 l-2,-3 M0,0 l0,-3.2 M1,0 l2,-3 M-1,0 l-2,3 M0,0 l0,3.2 M1,0 l2,3 M4,-1 l2.4,-2 M4,0 l2.6,1" stroke="#17100c" stroke-width=".7" fill="none"/><ellipse cx="-3" rx="2.6" ry="1.7" fill="#17100c"/><ellipse rx="1.5" ry="1.1" fill="#17100c"/><circle cx="3.2" r="1.5" fill="#17100c"/></g>'
ants = J(tiny(10 + i * 13.5 + random.uniform(-3, 3), 281 - i * 13.5 * .372 + random.uniform(-1.6, 1.6), -20 + random.uniform(-8, 8), 1 - i * .018) for i in range(20))
page("in_e10", im, ants)

# 9 A Common Mormon butterfly, whose caterpillars eat curry leaves
im = src = rd("sci.animals.insects.L3/expl.20"); L = gray(im)
bp = [(430, 288), (438, 283), (452, 288), (464, 298), (474, 306), (484, 322), (500, 344), (520, 366), (517, 374), (505, 370), (490, 356), (478, 343), (462, 338), (450, 318), (432, 306)]
dark = tint(im, np.ones(L.shape, np.float32), '#120f12', '#8b8378', 20, 190); cut("bod", dark, mask(im, bp, .7))
m = mask(im, [(450, 300), (452, 250), (472, 180), (500, 140), (515, 132), (530, 145), (536, 183), (580, 152), (622, 138), (648, 155), (646, 205), (628, 255), (616, 274), (630, 300), (630, 328), (620, 358), (600, 384), (564, 386), (530, 368), (518, 378), (500, 372), (482, 346), (462, 338)], 1)
im = smooth(im, m, L > 190, 22)
BK, WH = '#1f1c22', '#f4efdc'
fw = 'M466,302 C488,232 556,160 634,142 C650,164 640,214 612,262 C570,270 512,288 480,306Z'
hw = 'M476,306 C520,274 580,258 612,264 Q632,284 626,304 Q638,318 625,332 Q632,350 615,356 Q620,374 627,390 Q618,402 609,390 Q604,374 596,366 Q580,378 566,368 Q520,350 476,310Z'
spots = J(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({r} {x} {y})" fill="{WH}"/>' for x, y, a, b, r in ((588, 276, 11, 6, 20), (585, 292, 13, 6.5, 12), (579, 308, 13, 6.5, 22), (570, 323, 12, 6, 32), (558, 336, 10, 5.5, 44), (545, 343, 7, 4.5, 50)))
marg = J(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{WH}"/>' for x, y in ((633, 164), (634, 180), (630, 197), (624, 214), (616, 231), (608, 246)))
veins = P('M480,300 C530,240 590,180 634,160 M482,302 C540,250 600,210 632,196 M484,304 C540,270 590,245 618,232', 'none', 1.1, '#6d6470') + P('M480,308 C530,290 580,284 626,304 M480,309 C530,305 580,312 625,332 M480,310 C520,320 570,338 615,356 M482,311 C515,330 545,350 566,366', 'none', 1.1, '#6d6470')
page("in_e20", im, paint(P('M460,300 C456,240 476,170 512,138 C530,150 536,190 528,215 L476,300Z', '#37323a', 1.6), P(fw, BK, 1.6), P(hw, BK, 1.6), veins, spots, marg) + img("bod", im))

# 10 The sprayer's nose, mouth, neck and hands are covered
im = rd("sci.animals.insects.L3/term.40"); H, S, V = hsv(im)
g = mask(im, [(206, 236), (234, 222), (252, 224), (257, 262), (238, 285), (230, 312), (224, 356), (210, 356), (205, 330), (200, 306), (186, 298), (200, 288), (207, 265)], 0) * (((H < 17) | (H > 170)) & (S > 88) | (gray(im) < 50) * (S > 60))
im = tint(im, close(g), '#12303f', '#58a9c9', 30, 120)
cloth = P('M56,160 Q84,150 118,160 Q126,176 134,188 L138,208 Q128,204 116,196 Q84,182 42,176 Q48,164 56,160Z', '#b8442f', 1.4) + P('M58,166 Q90,160 122,174 M50,172 Q90,168 130,190 M74,156 l-6,22 M90,155 l-4,26 M106,157 l0,32', 'none', 1, '#f0cf9a', 'opacity=".8"')
maskp = P('M152,134 Q158,130 163,136 Q170,146 167,153 Q164,164 158,176 Q154,187 138,188 Q124,186 119,172 Q120,156 132,146 Q142,137 152,134Z', '#e9f1f2', 1.5) + P('M128,158 Q146,154 165,156 M124,167 Q142,166 161,167 M126,177 Q142,178 155,178', 'none', 1, '#8fa6ad') + P('M132,147 Q124,140 118,130 M120,170 Q112,156 113,146', 'none', 1.8, '#dfe8ea')
page("in_t40", im, paint(cloth, maskp))

# 11 The whole beetle: her cut-off left half is her right half in a mirror
im = rd("sci.animals.insects.L3/term.7"); h, w = im.shape[:2]; A = 20
xr = np.arange(w, dtype=np.float32)[None].repeat(h, 0); yr = np.arange(h, dtype=np.float32)[:, None].repeat(w, 1)
sh = cv2.remap(im, xr - (yr - 146) * 5 / 95 * np.clip((125 - xr) / 30, 0, 1), yr, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); sh = np.where((xr < 126)[..., None], sh, im)
pad = sh[:, A:A + 108][:, ::-1]; page("in_t7", np.concatenate([pad, sh[:, A:]], 1), '')

# 12 The thorax of the housefly marked on the photograph
im = rd("sci.animals.insects.L3/term.1")[262:786, :698]
T = 'M322,158 Q326,122 366,106 Q420,92 456,110 Q472,140 484,178 Q492,214 470,232 Q440,250 414,244 Q404,218 366,200 Q322,186 322,158Z'
page("in_t1", im, f'<path d="{T}" fill="#ffb020" fill-opacity=".2" stroke="#fff" stroke-width="7"/><path d="{T}" fill="none" stroke="#e07a00" stroke-width="3.5"/><path d="M400,62 L400,128" stroke="#fff" stroke-width="7"/><path d="M400,62 L400,128" stroke="#1f2440" stroke-width="3"/><circle cx="400" cy="130" r="6" fill="#1f2440" stroke="#fff" stroke-width="2"/><rect x="318" y="14" width="164" height="50" rx="10" fill="#fffdf5" stroke="#1f2440" stroke-width="3"/><text x="400" y="50" text-anchor="middle" font-family="Nunito, Arial, sans-serif" font-weight="700" font-size="34" fill="#1f2440">thorax</text>')

open(O + "shot.js", "w").write('''const { chromium } = require('/opt/node-tools/node_modules/playwright');const fs=require('fs');(async()=>{const d=process.argv[2],b=await chromium.launch();for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){const p=await b.newPage({viewport:{width:900,height:800},deviceScaleFactor:2});await p.goto('file://'+d+f);await p.waitForTimeout(200);await (await p.$('svg')).screenshot({path:d+f.replace('.html','_done.png')});await p.close()}await b.close()})()''')
subprocess.run(["node", O + "shot.js", O], check=True)
