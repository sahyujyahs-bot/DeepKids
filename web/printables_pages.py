"""The free printables: /printables/ (hub), /printables/class-N/ (one class) and /printables/class-N/<name>/ (one worksheet or game).

Each page shows pictures of the printed pages, so a parent can look before downloading, and a download button for the PDF.
The PDFs, their previews and index.json are made by app/build/make_printables.js and printable_previews.py into
app/content/printables/ and copied here. Called by web/build_web.py.
"""
import json, os, re, shutil
from PIL import Image
from unit_pages import ROOT, SITE, SUBJECT, esc, slug, nice, cut, page

BASE = '/printables/'
SRC = os.path.join(ROOT, 'app', 'content', 'printables')
HUB_DESC = 'Free printable science and maths worksheets and card games for classes 1 to 5, with answer pages that say why. Preview, then download the PDF. No sign-in.'
QTYPE = {'mcq': 'pick the answer', 'odd': 'odd one out', 'truefalse': 'true or false', 'fill': 'fill in the blank', 'count': 'counting',
         'sort': 'sort and cut out', 'match': 'matching', 'order': 'put in order', 'label': 'labelling', 'draw': 'drawing',
         'write': 'write your own', 'table': 'fill a table', 'perspective': 'weigh different views', 'forces': 'forces on a diagram'}
SHOT = {'worksheets': ['Page 1: the worksheet', 'Last page: the answers, with the reason for each, for the grown-up'],
        'games': ['The front of the cards', 'The back of the cards (print on the other side of the paper)', 'The rules']}
WHY = [
    ('Every answer says why', 'The answer page gives the reason, not only the letter. Your child learns the idea, and you can explain it without looking it up.'),
    ('The practice part of a full lesson', 'Each sheet or game belongs to a lesson written for children learning at home, with activities, experiments and a story around it. It is not a loose page from a pile.'),
    ('Real card games, not quizzes in disguise', 'Games come with rules, what you need, and cards that print on both sides, so a card has a question on the front and the answer on the back. Many carry real photographs, with the photographer named.'),
    ('Honest about what is not settled', 'Where experts or traditions see something differently, the questions show the different views side by side instead of one tidy answer.'),
    ('Examples from home', 'Dosa, chapati, groundnuts, neem and coconut, not made-up foreign scenes.'),
    ('Free, with no sign-in and no ads', 'Open, preview, print. A class is only a place to start: use any class that suits your child.'),
]
FAQ = [
    ('Are these worksheets free?', 'Yes. Every worksheet and game on this page is free to download and print, with no sign-in.'),
    ('Do the worksheets have answers?', 'Yes. The last page of every worksheet is an answer page for the grown-up, and each answer comes with its reason.'),
    ('How do I print the card games?', 'Print the card pages on both sides of the paper, flipping on the long edge, then cut along the dotted lines. No two-sided printing? Print the front page, put the sheet back turned over, then print the back page.'),
    ('Which class should I choose?', 'Start with your child\'s class, and move up or down freely. Each page shows a preview, so you can see whether it suits your child before you download.'),
]


def facts(p, L):
    """what the preview pages say about one printable, from its unit file"""
    kind = 'games' if p['file'].split('/')[1].startswith('game') else 'worksheets'
    u = json.load(open(os.path.join(ROOT, 'app', 'units', p['unit'] + '.json')))
    subj, topic = p['unit'].split('.')[:2]
    f = {'kind': kind, 'unit': u, 'subj': SUBJECT.get(subj, subj.capitalize()), 'topic': nice(topic), 'class': L, 'title': p['title']}
    if kind == 'worksheets':
        w = next(x for x in u['worksheets'] if x['id'] == p['id'])
        f['n'], f['mins'] = len(w['items']), w.get('mins') or 20
        f['types'] = [QTYPE[t] for t in dict.fromkeys(i['t'] for i in w['items']) if t in QTYPE]
        f['noun'] = 'worksheet'
    else:
        g = next(x for x in u['games'] if x['id'] == p['id'])
        pl = g.get('players')
        f['players'] = ', '.join(pl) if isinstance(pl, list) else (pl if 'player' in str(pl) else pl and f'{pl} players')
        f['mins'], f['need'], f['context'] = g.get('mins'), g.get('need') or [], g.get('context') or ''
        f['rules'], f['photos'] = len(g.get('rules') or []), p['pictured']
        f['noun'] = 'card game'
    return f


def shots(p, dirurl, f, pub):
    """the figure of preview pictures"""
    out = []
    for cap, n in zip(SHOT[f['kind']], p['previews']):
        stem = os.path.basename(p['file'])[:-4]
        w, h = Image.open(os.path.join(pub, 'printables', 'previews', f['class_dir'], f'{stem}-{n}.webp')).size
        out.append(f'<figure><img src="{BASE}previews/{f["class_dir"]}/{stem}-{n}.webp" alt="{esc(f["title"] + ", " + cap.lower())}" width="{w}" height="{h}" loading="lazy"><figcaption>{esc(cap)}</figcaption></figure>')
    return '<div class="shots">' + ''.join(out) + '</div>'


def card(p, f, path):
    stem = os.path.basename(p['file'])[:-4]
    tags = [f['subj'], f'Class {f["class"]}', f['topic'], f['noun'].capitalize()]
    return (f'<a class="pcard" href="{path}"><img src="{BASE}previews/{f["class_dir"]}/{stem}-1.webp" alt="" width="240" loading="lazy">'
            f'<b>{esc(p["title"])}</b><span class="tags">{"".join(f"<span>{esc(t)}</span>" for t in tags)}</span></a>')


def why_block(short=False):
    items = WHY[:3] if short else WHY
    return '<section class="card"><h2>Why these are different</h2><ul class="pts">' + ''.join(f'<li><b>{esc(a)}.</b> {esc(b)}</li>' for a, b in items) + '</ul></section>'


def item_page(p, f, near, path, pub):
    L, u = f['class'], f['unit']
    sm = cut(((u.get('summary') or {}).get('text') or '').strip(), 260)
    what = f'A free printable class {L} {f["subj"].lower()} {f["noun"]} on {f["topic"].lower()}'
    if f['kind'] == 'worksheets':
        lead = f'{what}: {f["n"]} questions, about {f["mins"]} minutes, with an answer page that says why.'
        inside = [f'{f["n"]} questions: ' + ', '.join(f['types']), 'An answer page for the grown-up, with the reason for each answer', 'Prints on A4']
        title = f'Class {L} {f["subj"]} Worksheet: {p["title"]} (free printable PDF)'
    else:
        mins = f', about {f["mins"]} minutes' if f['mins'] else ''
        pl = f['players'] if f['players'] and len(f['players']) <= 30 else 'play together'
        lead = f'{what}: {pl}{mins}, with cut-out cards printed on both sides.'
        inside = ['Rules, and what you need: ' + (', '.join(f['need']) or 'just the cards'), 'Cards with the question on the front and the answer on the back']
        if f['photos']: inside.append(f'{f["photos"]} cards with real photographs, the photographer named on the sheet')
        title = f'Class {L} {f["subj"]} Card Game: {p["title"]} (free printable PDF)'
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Printables</a> › <a href="{BASE}class-{L}/">Class {L}</a> › {esc(p["title"])}</p>',
         f'<h1>{esc(p["title"])}</h1>', f'<p class="lead">{esc(lead)}</p>',
         '<div class="tags">' + ''.join(f'<span>{esc(t)}</span>' for t in [f['subj'], f'Class {L}', f['topic'], f['noun'].capitalize(), 'Free PDF', 'With answers' if f['kind'] == 'worksheets' else 'Cut-out cards']) + '</div>',
         f'<p><a class="btn" href="{BASE}{p["file"]}" download>Download the PDF</a></p>',
         '<h2>Look before you download</h2>', shots(p, path, f, pub),
         '<section class="card"><h2>What is inside</h2><ul class="pts">' + ''.join(f'<li>{esc(x)}</li>' for x in inside) + '</ul></section>']
    if f['kind'] == 'games' and f['context']: b.append(f'<section><h2>About this game</h2><p>{esc(cut(f["context"], 420))}</p></section>')
    elif sm: b.append(f'<section><h2>About the lesson</h2><p>{esc(sm)}</p></section>')
    b.append(why_block(True) + f'<p class="more"><a href="{BASE}">All the reasons, and every printable</a></p>')
    b.append(f'<div class="cta"><h2>Want the whole lesson?</h2><p>“{esc(u["title"])}” has activities, experiments and a story, with a plan for each day.</p>'
             f'<a class="btn" href="/?unit={u["id"]}">Try it free for a week</a><p class="more"><a href="/learn/{slug(u["id"])}/">Read the lesson preview first</a></p></div>')
    b.append('<section class="levels"><h2>More for class ' + str(L) + '</h2>' + ''.join(f'<a href="{pp}">{esc(q["title"])}</a>' for q, ff, pp in near) + f'<a href="{BASE}class-{L}/">All class {L} printables</a></section>')
    stem = os.path.basename(p['file'])[:-4]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'LearningResource', 'name': p['title'], 'description': lead, 'url': SITE + path, 'inLanguage': 'en-IN', 'isAccessibleForFree': True,
         'learningResourceType': 'Worksheet' if f['kind'] == 'worksheets' else 'Game', 'educationalLevel': f'Class {L}', 'teaches': f['topic'],
         'about': f['subj'], 'image': f'{SITE}{BASE}previews/{f["class_dir"]}/{stem}-1.webp', 'isPartOf': {'@type': 'CollectionPage', 'name': f'Class {L} printables', 'url': f'{SITE}{BASE}class-{L}/'},
         'encoding': {'@type': 'MediaObject', 'contentUrl': SITE + BASE + p['file'], 'encodingFormat': 'application/pdf'}, 'provider': {'@type': 'Organization', 'name': 'DeepKids', 'url': 'https://www.deepkids.in/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + h} for i, (n, h) in enumerate(
            [('Home', '/'), ('Printables', BASE), (f'Class {L}', f'{BASE}class-{L}/'), (p['title'], path)])]}]}, ensure_ascii=False).replace('</', '<\\/')
    share = (f'{SITE}{BASE}previews/{f["class_dir"]}/{stem}-1.webp', *Image.open(os.path.join(pub, 'printables', 'previews', f['class_dir'], f'{stem}-1.webp')).size, f'{p["title"]}: first page')
    return page(title, cut(lead + ' Preview it, then download.', 158), path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', f'/?unit={u["id"]}', share)


def build(pub):
    """Write web/public/printables/. Returns the page paths, for the sitemap."""
    made = json.load(open(os.path.join(SRC, 'index.json')))
    out = os.path.join(pub, BASE.strip('/'))
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(SRC, out, ignore=shutil.ignore_patterns('index.json', '*.md'))
    paths, classes = [BASE], {}
    for L, P in made.items():
        used, rows = set(), []
        for kind in ('games', 'worksheets'):
            for p in P[kind]:
                f = facts(p, L); f['class_dir'] = f'class-{L}'
                name = f'{"game" if kind == "games" else "worksheet"}-{re.sub(r"[^a-z0-9]+", "-", p["title"].lower()).strip("-")[:50].strip("-")}'
                if name in used: name += '-' + os.path.basename(p['file']).split('-')[1]
                used.add(name)
                rows.append((p, f, f'{BASE}class-{L}/{name}/'))
        classes[L] = rows
        for i, (p, f, path) in enumerate(rows):
            near = [r for r in rows if r[1]['topic'] == f['topic'] and r[2] != path] + [r for r in rows[i + 1:] + rows[:i] if r[1]['topic'] != f['topic']]
            os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
            open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(item_page(p, f, near[:4], path, pub))
            paths.append(path)
        # the class page
        cp = f'{BASE}class-{L}/'
        topics = sorted({f['topic'] for _, f, _ in rows})
        sciences = sorted({f['subj'] for _, f, _ in rows})
        title = f'Class {L} {" and ".join(sciences)} Worksheets and Games: free printable PDFs'
        desc = f'{len(P["worksheets"])} free printable class {L} worksheets with answers and {len(P["games"])} card games to cut out. Topics: {", ".join(t.lower() for t in topics[:8])}. Preview, then download.'
        b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Printables</a> › Class {L}</p>', f'<h1>Class {L} {" and ".join(sciences).lower()} worksheets and games</h1>',
             f'<p class="lead">{len(P["worksheets"])} printable worksheets with answer pages and {len(P["games"])} card games to cut out, for class {L}. Look at any of them first, then download the PDF. Free, with no sign-in.</p>',
             '<div class="tags">' + ''.join(f'<span>{esc(t)}</span>' for t in topics) + '</div>',
             '<nav class="levels">' + ''.join(f'<a href="{BASE}class-{x}/">{"Class " + x}</a>' for x in made if x != L) + '</nav>',
             '<h2>Card games</h2><div class="pgrid">' + ''.join(card(p, f, path) for p, f, path in rows if f['kind'] == 'games') + '</div>',
             '<h2>Worksheets</h2><div class="pgrid">' + ''.join(card(p, f, path) for p, f, path in rows if f['kind'] == 'worksheets') + '</div>', why_block(True),
             '<div class="cta"><h2>Want a plan for each day?</h2><p>Each of these sits inside a full lesson with activities, experiments and a story.</p><a class="btn" href="/">Try DeepKids free for a week</a></div>']
        ld = json.dumps({'@context': 'https://schema.org', '@graph': [
            {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': SITE + cp, 'inLanguage': 'en-IN', 'educationalLevel': f'Class {L}',
             'isPartOf': {'@type': 'CollectionPage', 'name': 'Free printables', 'url': SITE + BASE},
             'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(rows), 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p['title'], 'url': SITE + path} for i, (p, f, path) in enumerate(rows)]}}]}, ensure_ascii=False).replace('</', '<\\/')
        open(os.path.join(out, f'class-{L}', 'index.html'), 'w').write(page(title, desc, cp, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>'))
        paths.append(cp)
    # the hub
    n = sum(len(P['worksheets']) + len(P['games']) for P in made.values())
    b = ['<p class="crumbs"><a href="/">Home</a> › Printables</p>', '<h1>Free printable science worksheets and games, classes 1 to 5</h1>',
         f'<p class="lead">{n} printables: worksheets with answer pages that say why, and card games with cut-out cards. Choose a class, look at the pages, then download the PDF. No sign-in.</p>',
         '<nav class="levels">' + ''.join(f'<a class="btn sm" href="{BASE}class-{L}/">Class {L}</a>' for L in made) + '</nav>', why_block(),
         '<section class="card"><h2>How to print</h2><ul class="pts"><li><b>Worksheets:</b> the last page has the answers, for the grown-up. Print only the pages you need.</li>'
         '<li><b>Games:</b> print the card pages on both sides of the paper, flipping on the long edge, then cut along the dotted lines.</li></ul></section>']
    for L, rows in classes.items():
        topics = sorted({f['topic'] for _, f, _ in rows})
        b.append(f'<section><h2><a href="{BASE}class-{L}/">Class {L}</a></h2><p>{len(rows)} printables. Topics: {esc(", ".join(t.lower() for t in topics))}.</p><div class="pgrid">'
                 + ''.join(card(p, f, path) for p, f, path in rows[:4]) + f'</div><p class="more"><a href="{BASE}class-{L}/">See all of class {L}</a></p></section>')
    b.append('<section><h2>Questions parents ask</h2>' + ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in FAQ) + '</section>')
    b.append('<div class="cta"><h2>Want a plan for each day?</h2><p>Every worksheet and game sits inside a full lesson with activities, experiments and a story.</p><a class="btn" href="/">Try DeepKids free for a week</a></div>')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Free printable science worksheets and games, classes 1 to 5', 'description': HUB_DESC, 'url': SITE + BASE, 'inLanguage': 'en-IN',
         'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}, ensure_ascii=False).replace('</', '<\\/')
    open(os.path.join(out, 'index.html'), 'w').write(page('Free Printable Science Worksheets and Games, Classes 1 to 5 · DeepKids Gurukul', HUB_DESC, BASE, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>'))
    return paths
