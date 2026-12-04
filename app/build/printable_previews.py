"""Small pictures of each printable's pages, for the preview on /printables. Needs pdftoppm (poppler).

    python3 app/build/printable_previews.py
Worksheets: the first page and the answer page (the last). Games: the front cards, the back cards and the rules page.
Writes app/content/printables/previews/<class>/<file name>-<n>.webp and records the page numbers used in index.json.
"""
import json, os, subprocess, tempfile, shutil
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIR = os.path.join(ROOT, 'app/content/printables')
made = json.load(open(os.path.join(DIR, 'index.json')))
shutil.rmtree(os.path.join(DIR, 'previews'), ignore_errors=True)
for L, P in made.items():
    for kind in ('worksheets', 'games'):
        for p in P[kind]:
            pdf = os.path.join(DIR, p['file'])
            pages = int(next(l for l in subprocess.check_output(['pdfinfo', pdf], text=True).splitlines() if l.startswith('Pages:')).split()[1])
            rules = pages
            if kind == 'games':  # the rules page is the first page headed "Rules"; a long photo-credit list can spill onto a last page of its own
                for n in range(1, pages + 1):
                    if '\nRules\n' in subprocess.check_output(['pdftotext', '-f', str(n), '-l', str(n), pdf, '-'], text=True):
                        rules = n; break
            want = [1, pages] if kind == 'worksheets' else [1, 2, rules]
            want = sorted(set(w for w in want if w <= pages))
            out = os.path.join(DIR, 'previews', os.path.dirname(p['file']).split('/')[-1])
            os.makedirs(out, exist_ok=True)
            stem = os.path.basename(p['file'])[:-4]
            for n in want:
                with tempfile.TemporaryDirectory() as t:
                    subprocess.check_call(['pdftoppm', '-r', '80', '-f', str(n), '-l', str(n), '-png', pdf, os.path.join(t, 'p')])
                    im = Image.open(os.path.join(t, os.listdir(t)[0])).convert('RGB')
                    im.save(os.path.join(out, f'{stem}-{n}.webp'), quality=72, method=6)
            p['pages'], p['previews'] = pages, want
    print('class', L)
json.dump(made, open(os.path.join(DIR, 'index.json'), 'w'), indent=1, ensure_ascii=False)
