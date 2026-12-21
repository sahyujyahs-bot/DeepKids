"""Cut one picture that holds a grid of separate cards into single pictures and save each into its slot:
python3 app/build/split_sheet.py <sheet.png> <rows>x<cols> <unit id>:<slot key> ... [--credit "..."]
A slot can also be a printed card front: card:<unit id>:<game id>/<printable no>/<item no>[;<game id>/<printable no>/<item no>...]
(a picture saved with card_drawing.py on each place the same front is used). Slots are read left to right, top to bottom; use "-" for a cell that is not wanted. Each cell is trimmed by 6% on every side
so a neighbour's edge never shows, then saved with add_drawing.py. A slot that already has a picture is left alone."""
import os, subprocess, sys, tempfile
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if a != '--credit']
credit = sys.argv[sys.argv.index('--credit') + 1] if '--credit' in sys.argv else 'AI-made picture (Seedream 5.5 via OpenArt), for DeepKids'
if '--credit' in sys.argv: args.remove(credit)
sheet, grid, slots = args[0], args[1], args[2:]
rows, cols = map(int, grid.split('x'))
im = Image.open(sheet).convert('RGB')
cw, ch = im.width / cols, im.height / rows
with tempfile.TemporaryDirectory() as tmp:
    for i, s in enumerate(slots):
        if s == '-': continue
        r, c = divmod(i, cols)
        box = (c * cw + cw * .06, r * ch + ch * .06, (c + 1) * cw - cw * .06, (r + 1) * ch - ch * .06)
        png = os.path.join(tmp, f'{i}.png'); im.crop(tuple(int(v) for v in box)).save(png)
        if s.startswith('card:'):
            uid, places = s[5:].split(':', 1)
            for pl in places.split(';'):
                gid, pn, it = pl.split('/')
                subprocess.run([sys.executable, os.path.join(HERE, 'card_drawing.py'), uid, gid, pn, it, png, '--credit', credit])
            continue
        uid, key = s.split(':', 1)
        subprocess.run([sys.executable, os.path.join(HERE, 'add_drawing.py'), uid, key, png, '--credit', credit])
