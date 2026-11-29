# python3 layers.py : cut characters (and the tree) out of the Gemini pictures with GrabCut and repair the background behind them.
# Output: art/layers/<pic>_plate.jpg (picture without the cut-outs), art/layers/<pic>_<name>.png (RGBA cut-out), art/layers/layers.json (bounding boxes)
import cv2, numpy as np, json, os
S = 0.5
SPEC = {
  '04': {'mom': (50, 880, 560, 1560), 'girl': (990, 1400, 520, 980)},
  '05': {'mom': (50, 880, 560, 1560), 'girl': (990, 1400, 520, 1040)},
  '06': {'mom': (100, 880, 540, 1560), 'girl': (1000, 1400, 500, 990)},
  '08': {'tree': (620, 0, 916, 1060), 'mom': (760, 870, 720, 1220), 'girl': (340, 1060, 440, 640)},
}
out = {}
for pic, parts in SPEC.items():
    img = cv2.imread(f'art/{pic}.jpg'); H, W = img.shape[:2]; sm = cv2.resize(img, (int(W * S), int(H * S)))
    allm = np.zeros((H, W), np.uint8); out[pic] = {}
    for name, rect in parts.items():
        x, y, w, h = [int(v * S) for v in rect]
        mask = np.zeros(sm.shape[:2], np.uint8); bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
        cv2.grabCut(sm, mask, (x, y, w, h), bg, fg, 6, cv2.GC_INIT_WITH_RECT)
        m = ((mask == 1) | (mask == 3)).astype(np.uint8) * 255
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        if n > 1: m = ((lab == 1 + np.argmax(st[1:, 4])) * 255).astype(np.uint8)
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
        m = cv2.GaussianBlur(m, (0, 0), 2.2)
        ys, xs = np.where(m > 8); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        rgba = np.dstack([img[y0:y1, x0:x1], m[y0:y1, x0:x1]]); cv2.imwrite(f'art/layers/{pic}_{name}.png', rgba)
        out[pic][name] = [int(x0), int(y0), int(x1 - x0), int(y1 - y0)]
        allm = np.maximum(allm, m)
    hole = cv2.dilate((allm > 8).astype(np.uint8) * 255, np.ones((25, 25), np.uint8))
    small = cv2.resize(img, (W // 2, H // 2)); hm = cv2.resize(hole, (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
    plate = cv2.inpaint(small, hm, 12, cv2.INPAINT_TELEA); plate = cv2.resize(plate, (W, H), interpolation=cv2.INTER_CUBIC)
    plate = cv2.GaussianBlur(plate, (0, 0), 1.0); cv2.imwrite(f'art/layers/{pic}_plate.jpg', plate, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(pic, out[pic])
json.dump(out, open('art/layers/layers.json', 'w'))
