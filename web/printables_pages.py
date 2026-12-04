"""The free printables page: /printables/ lists, for each class, 20 worksheets and 10 card games as PDFs.

The PDFs and their index.json are made by app/build/make_printables.js into app/content/printables/ and copied here.
Worksheets end with an answer page; games print their cards with fronts and backs for two-sided printing.
Called by web/build_web.py.
"""
import json, os, shutil
from unit_pages import ROOT, SITE, esc, slug, page

BASE = '/printables/'
SRC = os.path.join(ROOT, 'app', 'content', 'printables')
DESC = 'Free printable worksheets and card games for classes 1 to 5, with answer pages and cut-out cards. No sign-in needed.'

def row(p):
    kind = 'Game' if p['file'].split('/')[1].startswith('game') else 'Worksheet'
    lesson = f'<a href="/learn/{slug(p["unit"])}/">from the lesson</a>'
    return f'<li><a class="pdf" href="{BASE}{p["file"]}" download>{esc(p["title"])}</a> <span class="note">{kind} · PDF · {lesson}</span></li>'

def build(pub):
    """Write web/public/printables/. Returns the page paths, for the sitemap."""
    made = json.load(open(os.path.join(SRC, 'index.json')))
    out = os.path.join(pub, BASE.strip('/'))
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(SRC, out, ignore=shutil.ignore_patterns('index.json'))
    b = ['<p class="crumbs"><a href="/">Home</a> › Printables</p>', '<h1>Free printables, class by class</h1>',
         '<p class="lead">20 worksheets and 10 card games for each of classes 1 to 5. Download, print and start. No sign-in needed.</p>',
         '<section class="card"><h2>How to print</h2><ul class="pts">'
         '<li><b>Worksheets:</b> the last page has the answers, for the grown-up. Print only the pages you need.</li>'
         '<li><b>Games:</b> print the card pages on both sides of the paper, flipping on the long edge, then cut along the dotted lines. '
         'No two-sided printing? Print the front page, put the sheet back in the printer turned over, then print the back page.</li></ul></section>',
         '<nav class="levels">' + ''.join(f'<a href="#class-{L}">Class {L}</a>' for L in made) + '</nav>']
    items = []
    for L, P in made.items():
        b.append(f'<section id="class-{L}"><h2>Class {L}</h2><h3>Card games</h3><ol class="qlist">{"".join(map(row, P["games"]))}</ol>'
                 f'<h3>Worksheets</h3><ol class="qlist">{"".join(map(row, P["worksheets"]))}</ol></section>')
        items += [p for k in ('games', 'worksheets') for p in P[k]]
    b.append('<div class="cta"><h2>Want a plan for each day?</h2><p>Every worksheet and game sits inside a full lesson with activities, experiments and a story.</p>'
             '<a class="btn" href="/">Try DeepKids free for a week</a></div>')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Free printables for classes 1 to 5', 'description': DESC, 'url': SITE + BASE, 'inLanguage': 'en-IN',
         'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'name': p['title'], 'url': SITE + BASE + p['file']} for i, p in enumerate(items)]}}]},
        ensure_ascii=False).replace('</', '<\\/')
    open(os.path.join(out, 'index.html'), 'w').write(page('Free printable worksheets and games, classes 1 to 5 · DeepKids Gurukul', DESC, BASE,
                                                         '\n'.join(b), f'<script type="application/ld+json">{ld}</script>'))
    return [BASE]
