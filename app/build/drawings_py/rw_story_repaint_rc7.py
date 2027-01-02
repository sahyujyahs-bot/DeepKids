# more edits to painted pictures, kept in their own look: python3 rw_story_repaint_rc7.py <out folder>, then add_drawing.py with each credit
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rw_story_repaint_rc3.py")).read().split("\n# 1 Ponni")[0])

def lift(n, p, yes, sure=(), no=(), f=.5):  # cut somebody out of a picture: yes is a loose line round them, sure is certainly them, no is certainly not
    im = rd(p); g = np.zeros(im.shape[:2], np.uint8); fill = lambda q, v: cv2.fillPoly(g, [(np.array(q) * f).astype(np.int32)], v)
    fill(yes, cv2.GC_PR_FGD); [fill(q, cv2.GC_FGD) for q in sure]; [fill(q, cv2.GC_BGD) for q in no]
    cv2.grabCut(im.astype(np.uint8), g, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    a = np.isin(g, (1, 3)).astype(np.uint8); k, lb, st, _ = cv2.connectedComponentsWithStats(a); a = (lb == 1 + np.argmax(st[1:, 4])).astype(np.float32)
    return im, cv2.GaussianBlur(a, (0, 0), .7)
def bands(im, m, rows, ok):  # fill m with the colours round it, each strip (wall, sea, sand) from its own colours
    y = np.arange(im.shape[0])[:, None]; out = im
    for a, b in rows: r = (y >= a) & (y < b); out = mix(out, smooth(im, m, ok & r, 14), np.clip(m * 1.2, 0, 1) * r)
    return out

# 1 Thangam stands on the upturned basket, and little Mari buries two feet in the sand
im = src = rd("sci.animals.invertebrates.L5/story.2"); h, s, v = hsv(im)
m = mask(im, [(380, 40), (428, 36), (438, 84), (442, 112), (452, 196), (470, 262), (474, 308), (420, 322), (352, 314), (334, 300), (344, 274), (356, 232), (384, 232), (380, 180), (384, 146), (374, 148), (386, 100), (382, 76)], 1)
im = bands(im, m, [(0, 137), (137, 174), (174, 391)], (gray(im) > 150) & ((np.arange(391)[:, None] < 174) | (im[..., 2] - im[..., 0] > 32)) & ~((np.arange(521)[None] < 372) & (np.arange(391)[:, None] > 150) & (np.arange(391)[:, None] < 330)))
t, a = lift("th", "sci.animals.invertebrates.L5/story.0", [(710, 90), (760, 85), (810, 140), (840, 200), (840, 390), (900, 460), (930, 600), (840, 630), (640, 620), (610, 590), (640, 480), (700, 400), (695, 330), (665, 320), (660, 290), (715, 200)]); cut("th", t, a)
t, a = lift("mari", "sci.animals.invertebrates.L5/story.2", [(44, 222), (128, 222), (134, 300), (100, 318), (44, 300)]); cut("mari", t, a)
SKIN = '#6a3a22'; DK = '#3a1d10'
def line(d, w): return P(d, 'none', w + 2, DK) + P(d, 'none', w, SKIN)
mari = '<ellipse cx="-16" cy="21" rx="62" ry="8" fill="#5b4a44" opacity=".4" filter="url(#b)"/>' + paint(
    line('M-26,10 L-58,15', 9), P('M-88,24 C-84,8 -72,2 -62,5 C-52,6 -46,14 -42,24Z', '#dcb78c', 1, '#9a7450'), J(f'<circle cx="{random.uniform(-82, -48):.0f}" cy="{random.uniform(12, 22):.0f}" r=".9" fill="#a37b52"/>' for k in range(22)),
    P('M-12,0 L16,-2 C24,10 20,21 4,22 L-34,19 C-40,12 -36,4 -28,2Z', '#3c5468', 1.1, '#1f2f3c'), P('M-10,8 C-20,8 -28,10 -33,13 M6,6 C4,12 0,16 -6,18', 'none', .8, '#2c475c'),
    line('M2,-38 C14,-26 2,-10 -16,-4', 7), P('M-15,-42 C-6,-48 10,-48 15,-38 C21,-22 21,-8 17,3 L-13,4 C-17,-8 -19,-28 -15,-42Z', '#70763a', 1.1, '#33401a'), P('M-8,-30 C-10,-18 -8,-8 -9,2 M12,-20 C10,-12 12,-4 9,2', 'none', .8, '#5f6f2c'),
    line('M2,-34 C-4,-20 -16,-12 -28,-8 C-38,-4 -46,2 -54,5', 7), P('M-8,-42 C2,-46 12,-40 10,-30 C6,-22 -2,-18 -8,-20 C-12,-28 -12,-36 -8,-42Z', '#7d8442', 1.1, '#33401a'))
mari = f'<g transform="translate(468 354) scale(.98)">{mari}<g transform="translate(40 -200) scale(-1.06 1.06)">{{}}</g></g>'.replace('{}', img("mari", t, s='clip-path="url(#mh)"'))
page("inv", im, '<ellipse cx="450" cy="312" rx="66" ry="9" fill="#5b4a44" opacity=".35" filter="url(#b)"/>' + img("th", t, 'translate(33 7)') + '<clipPath id="mh"><path d="M14,104 H72 V152 L52,160 L40,158 L24,150 L14,140Z"/></clipPath>' + mari)

# 2 Need and want: Amma, Meenakshi, Arjun on the floor, Paati in her chair
im = rd("sci.basic-needs.basic-needs.L3/story.2")
yy, xx = np.arange(391)[:, None], np.arange(521)[None]
m = np.maximum(mask(im, [(0, 180), (40, 120), (56, 84), (110, 78), (136, 100), (138, 140), (186, 240), (226, 236), (226, 272), (190, 284), (190, 318), (120, 346), (0, 342)], 1.5), mask(im, [(120, 296), (370, 296), (366, 364), (120, 364)], 2) * ~((xx > 336) & (yy < 342)))
im = bands(im, m, [(0, 220), (220, 246), (246, 391)], (gray(im) > 130) & ~((xx > 236) & (yy > 130) & (yy < 300)))
p, a = lift("paati", "sci.animal-behaviour.born-knowing.L2/story.2", [(595, 100), (770, 85), (880, 200), (930, 290), (960, 420), (960, 560), (1010, 640), (1000, 670), (905, 690), (890, 764), (500, 764), (500, 560), (580, 520), (565, 430), (620, 320), (590, 230)],
    [[(628, 205), (640, 150), (668, 125), (720, 108), (785, 130), (815, 200), (790, 270), (700, 305), (650, 285), (628, 245)], [(603, 210), (632, 206), (632, 244), (608, 240)], [(725, 522), (765, 517), (766, 563), (730, 566)]], f=694 / 1042); cut("paati", p, a)
q, a = lift("girl", "sci.body.heart-blood-breath.L4/story.2", [(150, 210), (200, 180), (290, 180), (335, 250), (330, 330), (380, 430), (390, 540), (330, 590), (160, 632), (10, 605), (15, 580), (70, 560), (75, 420), (130, 350), (105, 310)]); h, s, v = hsv(q)
yel = cv2.GaussianBlur(((h > 15) & (h < 34) & (s > 75) & (v > 90)).astype(np.float32), (0, 0), 1) * mask(q, [(38, 285), (38, 200), (70, 160), (120, 158), (170, 200), (160, 225), (125, 240), (100, 282)], 1); cut("girl", tint(q, yel, '#6e2418', '#e6785c', 70, 205), a)
W1, W2 = '#8a5a34', '#3c2212'
chair = '<ellipse cx="86" cy="298" rx="92" ry="9" fill="#4a3324" opacity=".4" filter="url(#b)"/>' + paint(P('M6,132 L14,130 L20,300 L12,300Z', W1, 1.2, W2), P('M8,136 L64,134 L66,150 L8,152Z', '#9c6a3e', 1.2, W2), P('M10,176 L68,174 L68,186 L11,188Z M11,212 L70,210 L70,222 L12,224Z', '#9c6a3e', 1.2, W2), P('M14,252 L150,250 L154,264 L14,266Z', '#a87446', 1.2, W2), P('M14,266 L24,266 L24,308 L15,308Z M136,264 L146,264 L146,306 L137,306Z', W1, 1.2, W2))
rows = J(P(f'M{x},{y} l{random.uniform(20, 32):.0f},0', 'none', 1.1, '#4a4440', 'stroke-dasharray="7 2 4 2"') for x, y in [(236, 327), (233, 336), (231, 345), (284, 327), (285, 336), (286, 345)])
paper = P('M232,304 L322,304 L342,358 L214,358Z', '#fbf7ec', 1, '#6b5a48') + P('M277,305 L278,357', 'none', 1.6, '#3a302c') + f'<g font-family="Patrick Hand, Comic Neue, cursive, sans-serif" font-weight="bold" font-size="12.5" fill="#2a2420" text-anchor="middle"><text x="253" y="319">NEED</text><text x="301" y="319">WANT</text></g>' + rows + P('M308,352 L330,338', 'none', 3.4, '#c9922e') + P('M308,352 l3,-2', 'none', 2, '#2a1a12')
page("need", im, chair + img("paati", p, 'translate(316 74) scale(-.43 .43)') + '<ellipse cx="150" cy="340" rx="86" ry="9" fill="#4a3324" opacity=".4" filter="url(#b)"/>' + f'<g filter="url(#r)">{paper}</g>' + img("girl", q, 'translate(60 95) scale(.8)'))

# 3 Arjun's breath leaves a grey mist on the cold plate: no steam, no water
im = src = rd("sci.basic-needs.basic-needs.L3/story.3")
m = np.maximum(mask(im, [(187, 246), (181, 216), (194, 196), (191, 160), (212, 105), (262, 104), (284, 150), (295, 195), (292, 219), (272, 221), (258, 224), (247, 234), (243, 246), (225, 247), (205, 248)], 1.2), mask(im, [(163, 239), (172, 237), (192, 245), (182, 256), (176, 256), (167, 247)], .6))
im = smooth(im, m, gray(im) > 208, 12)
im = tint(im, mask(im, [(247, 240), (252, 231), (262, 225), (276, 224), (282, 232), (272, 240), (260, 252), (250, 250)], 1.5) * (gray(im) > 60), '#4a2012', '#a8582f', 40, 175); im = mix(im, smooth(im, mask(im, [(236, 215), (275, 215), (275, 221), (262, 223), (252, 229), (246, 238), (246, 246), (230, 246)], .5), gray(im) > 208, 8), mask(im, [(236, 215), (275, 215), (275, 221), (262, 223), (252, 229), (246, 238), (246, 246), (230, 246)], .5))
well = 'M141,294 C144,276 184,265 226,265 C272,265 310,275 312,290 C312,308 272,321 226,321 C180,321 139,312 141,294Z'
steel = '<linearGradient id="g1" x1="0" x2="1" y1="0" y2=".25"><stop offset="0" stop-color="#6d6b6a"/><stop offset=".3" stop-color="#7f7d7b"/><stop offset=".6" stop-color="#9b9893"/><stop offset=".82" stop-color="#d6d0c6"/><stop offset="1" stop-color="#a7a29b"/></linearGradient><linearGradient id="g2" x1="0" x2="1"><stop offset="0" stop-color="#a5a29e" stop-opacity="0"/><stop offset=".13" stop-color="#9a9793"/><stop offset=".25" stop-color="#6f6d6c"/><stop offset=".5" stop-color="#bdb9b2"/><stop offset=".75" stop-color="#716f6e"/><stop offset="1" stop-color="#a09d98"/></linearGradient><radialGradient id="g3"><stop offset="0" stop-color="#f1f1ee" stop-opacity=".95"/><stop offset=".62" stop-color="#e6e7e6" stop-opacity=".85"/><stop offset="1" stop-color="#dfe0e0" stop-opacity="0"/></radialGradient>'
wall = 'M152,260 C186,250 222,248 262,250 L272,270 C240,264 200,264 150,275Z'
dew = J(f'<circle cx="{187 + 36 * r * math.cos(t):.1f}" cy="{287 + 12 * r * math.sin(t):.1f}" r="{random.uniform(.5, 1):.1f}" fill="#fff" stroke="#8b8d90" stroke-width=".25"/>' for r, t in [(random.random() ** .5, random.uniform(0, 6.3)) for k in range(60)])
over = lambda i, d: f'<clipPath id="{i}"><path d="{d}"/></clipPath>' + img("mist_src", src, s=f'clip-path="url(#{i})"')
im = tint(im, mask(im, [(256, 250), (260, 240), (270, 237), (276, 242), (268, 253), (258, 255)], 1) * (gray(im) > 75), '#4a2012', '#b8683c', 50, 190); cv2.imwrite(O + "mist_src.png", im)
page("mist", im, f'<defs>{steel}</defs>' + f'<g filter="url(#b1)">{P(wall, "url(#g2)", 0)}</g>' + P('M158,257.5 C186,249.5 222,247 262,249.5', 'none', 1.8, '#f4f2ec') + P('M158,255 C186,247 222,245 260,247', 'none', 1.2, '#4a4644') + paint(P(well, 'url(#g1)', 1.1, '#57534f')) + P('M150,302 C170,314 210,318 240,317', 'none', 1.3, '#dedbd4', 'opacity=".7"') + P('M240,276 C262,277 284,281 296,287', 'none', 1.4, '#efebe2', 'opacity=".7"') +
    f'<ellipse cx="187" cy="287" rx="45" ry="16" fill="url(#g3)"/>' + dew + over("h1", 'M300,302 L308,297 L322,292 L345,288 L345,312 L316,307 L304,305Z') + P('M247,246 C246,238 250,231 259,226 C263,224 267,223.4 272,223.4', 'none', 1.5, '#3a1a0e') + over("h2", 'M258,254 C256,246 262,240 272,238 L290,236 L290,250 L272,252 L266,256Z') + over("h3", 'M150,322 L164,317 L180,315 L185,320 L180,326 L150,330Z'))

# 4 The crow drinks: her beak is in the water
im = rd("sci.basic-needs.basic-needs.L3/story.4")
water = '<linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="#5f7480"/><stop offset=".5" stop-color="#7d939d"/><stop offset="1" stop-color="#a9bcc2"/></linearGradient>'
page("crow", im, f'<defs>{water}</defs>' + paint(P('M244,268 C246,257 274,252 305,252 C338,252 366,258 367,269 C366,280 338,287 305,287 C272,287 244,280 244,268Z', '#8e4022', .6, '#5a2412'), P('M248,270 C250,261 276,256 305,256 C336,256 362,262 363,271 C362,280 336,285.5 305,285.5 C274,285.5 249,280 248,270Z', 'url(#w)', .9, '#3c4c55')) +
    P('M298,266 C296,272 292,277 286,281 L300,281 C302,276 303,271 302,266Z', '#2e3a42', 0, K, 'opacity=".55" filter="url(#b1)"') + J(P(f'M{300 - r},{268} a{r},{r * .3:.1f} 0 1,0 {2 * r},0 a{r},{r * .3:.1f} 0 1,0 {-2 * r},0', 'none', 1, '#e8f1f3', f'opacity="{o}"') for r, o in ((9, .85), (17, .6), (27, .4))) + P('M330,263 q14,1 22,6', 'none', 1.4, '#f2f7f7') +
    paint(P('M262,222 L281,212 C291,226 299,244 302,262 C302,267 300,269 298,268 C289,256 276,240 262,222Z', '#1c1b1d', .8, '#0d0c0e')) + P('M270,226 C282,238 292,251 299,265', 'none', .9, '#4b4a50') + P('M282,219 C289,230 294,240 297,250', 'none', 1.3, '#5d5d66', 'opacity=".8"'))

# 5 The bird behind Aadhi is the young myna of the first page, with a very short tail and a yellow patch by the eye
im = rd("sci.animals.pets-and-birds.L2/story.2")
m = mask(im, [(464, 336), (486, 322), (520, 322), (556, 352), (606, 344), (608, 356), (566, 382), (548, 394), (600, 400), (600, 424), (470, 424), (470, 398), (500, 394), (484, 376), (482, 352), (464, 350)], 1.5)
im = bands(im, m, [(0, 384), (384, 521)], gray(im) > 175)
t, a = lift("myna", "sci.animals.pets-and-birds.L2/story.0", [(85, 430), (160, 430), (280, 480), (330, 470), (420, 470), (425, 560), (440, 590), (420, 660), (370, 700), (375, 770), (210, 770), (190, 720), (60, 710), (60, 660), (150, 620), (80, 500)], [[(336, 498), (360, 498), (360, 524), (336, 524)]], [[(190, 682), (400, 682), (400, 780), (190, 780)]])
a = a * (1 - mask(t, [(0, 320), (62, 312), (66, 338), (60, 391), (0, 391)], 1)); cut("myna", t, a)
page("mynakid", im, '<ellipse cx="540" cy="409" rx="62" ry="6" fill="#6b5236" opacity=".4" filter="url(#b)"/><g transform="translate(630 128) scale(-.75 .75)">' + img("myna", t) + paint(P('M164,256 C160,260 161,266 167,267 C171,267 174,265 176,263 C170,263 166,260 164,256Z', '#f2b91c', .5, '#8f5f10') + P('M112,338 L122,360 L126,374 M126,374 L112,373 M126,374 L142,372 M126,374 L137,379 M134,336 L150,356 L154,370 M154,370 L142,369 M154,370 L170,367 M154,370 L165,375', 'none', 4.2, '#4a3208') + P('M112,338 L122,360 L126,374 M126,374 L112,373 M126,374 L142,372 M126,374 L137,379 M134,336 L150,356 L154,370 M154,370 L142,369 M154,370 L170,367 M154,370 L165,375', 'none', 2.4, '#c9942e')) + '</g>')

open(O + "shot.js", "w").write("""const { chromium } = require('playwright');const fs=require('fs');(async()=>{const d=process.argv[2],b=await chromium.launch();for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){const p=await b.newPage({viewport:{width:900,height:800},deviceScaleFactor:2});await p.goto('file://'+d+f);await p.waitForTimeout(200);await (await p.$('svg')).screenshot({path:d+f.replace('.html','_done.png')});await p.close()}await b.close()})()""")
subprocess.run(["node", O + "shot.js", O], check=True)
