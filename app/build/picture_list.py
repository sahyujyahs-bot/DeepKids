"""The list of pictures still missing, for a person to find and upload.
python3 app/build/picture_list.py <out folder>   (run from the repo root)
Writes one file per kind into <out>, most useful first: 1_covers.csv, 2_flashcards.csv, 3_explanation_cards.csv, then the rest.
Each row says what to find and the exact file name to save it as: <unit id>__<slot>.jpg (png and webp work too).
Put the found pictures in one folder, with an optional credits.csv (columns: file, credit), and run
python3 app/build/import_pictures.py <that folder>   to add them to the units."""
import csv, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count_pending as cp

KIND = {'intro': ('1 cover', 'Cover picture'), 'term': ('2 flashcard', 'Flashcard'), 'expl': ('3 explanation card', 'Explanation card'),
        'roots': ('4 roots', 'Roots picture'), 'summary': ('5 summary', 'Summary picture'), 'story': ('6 story', 'Story picture'),
        'flow': ('7 kit', 'Experiment or activity opening picture')}
KINDS = {k: v for k, v in KIND.items()}


def rows():
    out = []
    for f in sorted(glob.glob('app/content/units/sci/*.json')):
        if f.endswith(('.art.json', 'steps.json', 'models.json', 'photos.json')): continue
        u = json.load(open(f))
        if not isinstance(u, dict) or 'id' not in u: continue
        art = json.load(open(f[:-5] + '.art.json')) if os.path.exists(f[:-5] + '.art.json') else {}
        lvl = u['id'].rsplit('.L', 1)[-1][:1]
        for k, b in cp.unit_pictures(u):
            if cp.has(art, k): continue
            kind = KINDS.get(k.split('.')[0], ('9 other', 'Picture'))
            title = (u.get('title') or '').split(':')[0]
            if k.split('.')[0] == 'intro': what = f'Cover for "{u.get("title", "")}". Old idea: {b}' if b else f'Cover for "{u.get("title", "")}"'
            elif k.startswith('term.'): what = f'Flashcard for "{u["terms"][int(k[5:])].get("term") or u["terms"][int(k[5:])].get("t", "")}". {b}'
            else: what = b
            out.append((kind[0], lvl, u['id'], title, f'{u["id"]}__{k}.jpg', kind[1], cp.bucket(b), what.strip()))
    return sorted(out, key=lambda r: (r[0], r[2], r[4]))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    R = rows(); groups = {}
    for r in R: groups.setdefault(r[0], []).append(r)
    for g, rs in groups.items():
        path = os.path.join(sys.argv[1], g.replace(' ', '_').replace('1_cover', '1_covers').replace('2_flashcard', '2_flashcards').replace('3_explanation_card', '3_explanation_cards') + '.csv')
        with open(path, 'w', newline='', encoding='utf-8-sig') as fh:
            w = csv.writer(fh)
            w.writerow(['priority', 'level', 'unit id', 'unit', 'save the file as', 'kind', 'shows (people/animals/maps/other)', 'what to find'])
            for r in rs: w.writerow(r)
        print(len(rs), 'in', path)
