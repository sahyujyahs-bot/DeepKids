"""The free printables: /printables/ (hub), /printables/class-N/ (one class) and /printables/class-N/<name>/ (one worksheet or game).

Each page shows pictures of the printed pages, so a parent can look before downloading, and a download button for the PDF.
The PDFs, their previews and index.json are made by app/build/make_printables.js and printable_previews.py into
app/content/printables/ and copied here. Called by web/build_web.py.
"""
import json, os, re, shutil
from PIL import Image
from unit_pages import ROOT, SITE, SUBJECT, esc, slug, nice, cut, page as base_page

BASE = '/printables/'
page = lambda *a, **k: base_page(*a, body_class='pr', **k)
HUB_KEYS = 'science worksheets for kids, free printable worksheets classes 1 to 5, printable science games, card games to print, worksheets with answers, homeschool worksheets India, class wise worksheets PDF'
SRC = os.path.join(ROOT, 'app', 'content', 'printables')
HUB_DESC = 'Free printable science and maths worksheets and card games for classes 1 to 5, with answer pages that say why. Preview, then download the PDF. No sign-in.'
QTYPE = {'mcq': 'pick the answer', 'odd': 'odd one out', 'truefalse': 'true or false', 'fill': 'fill in the blank', 'count': 'counting',
         'sort': 'sort and cut out', 'match': 'matching', 'order': 'put in order', 'label': 'labelling', 'draw': 'drawing',
         'write': 'write your own', 'table': 'fill a table', 'perspective': 'weigh different views', 'forces': 'forces on a diagram'}
HEAD = '<link rel="stylesheet" href="/printables/printables.css"><script defer src="/printables/printables.js"></script>'
KIND = {'games': ('Card games', '🃏', 'Cut out, shuffle and play together', 'Game', 'k-game'),
        'worksheets': ('Worksheets', '📝', 'Print, write, then check with the answer page', 'Worksheet', 'k-ws')}
SHOT = {'worksheets': ['Page 1: the worksheet', 'Last page: the answers, with the reason for each, for the grown-up'],
        'games': ['The front of the cards', 'The back of the cards (print on the other side of the paper)', 'The rules']}
WHY = [
    ('💡', 'Every answer says why', 'The answer page gives the reason, not only the letter. Your child learns the idea, and you can explain it without looking it up.'),
    ('📚', 'The practice part of a full lesson', 'Each sheet or game belongs to a lesson written for children learning at home, with activities, experiments and a story around it. It is not a loose page from a pile.'),
    ('🃏', 'Real card games, not quizzes in disguise', 'Games come with rules, what you need, and cards that print on both sides, so a card has a question on the front and the answer on the back. Many carry real photographs, with the photographer named.'),
    ('🔭', 'Honest about what is not settled', 'Where experts or traditions see something differently, the questions show the different views side by side instead of one tidy answer.'),
    ('🥥', 'Examples from home', 'Dosa, chapati, groundnuts, neem and coconut, not made-up foreign scenes.'),
    ('🎁', 'Free, with no sign-in and no ads', 'Open, preview, print. A class is only a place to start: use any class that suits your child.'),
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



def meta(p, f):
    if f['kind'] == 'worksheets': return f'{f["n"]} questions · {f["mins"]} min'
    return f'{p["pieces"]} cards' + (f' · {f["mins"]} min' if f['mins'] else '')


def card(p, f, path):
    stem = os.path.basename(p['file'])[:-4]
    _, _, _, kind, kc = KIND[f['kind']]
    return (f'<a class="pcard {kc}" href="{path}" title="{esc("Class " + f["class"] + " " + f["subj"].lower() + " " + f["noun"] + ": " + p["title"])}" data-topic="{esc(f["topic"])}"><span class="kind">{kind}</span>'
            f'<div class="paper"><img src="{BASE}previews/{f["class_dir"]}/{stem}-1.webp" alt="{esc(f["subj"] + " class " + f["class"] + " " + f["noun"] + ": " + p["title"] + ", first page preview")}" width="240" height="340" loading="lazy"></div>'
            f'<div class="info"><b>{esc(p["title"])}</b><span class="meta">{esc(meta(p, f))}</span><span class="topic-tag">{esc(f["topic"])}</span></div></a>')


def hero(crumbs, h1, lead, stats='', tiles=''):
    return (f'<div class="hero-band"><p class="crumbs">{crumbs}</p><h1>{h1}</h1><p class="lead">{lead}</p>'
            + (f'<div class="stats">{"".join(f"<span>{esc(x)}</span>" for x in stats)}</div>' if stats else '') + tiles + '</div>')


def why_block(short=False):
    items = WHY[:3] if short else WHY
    return '<h2>Why these are different</h2><div class="why">' + ''.join(f'<div><span class="ico">{i}</span><b>{esc(a)}</b><p>{esc(b)}</p></div>' for i, a, b in items) + '</div>'


def how_to_print():
    return ('<h2>How to print</h2><div class="steps"><div class="tint k-ws"><b>📝 Worksheets</b><p>Print only the pages you need. The last page is the answer page, with the reason for each answer, for the grown-up.</p></div>'
            '<div class="tint k-game"><b>🃏 Card games</b><p>Print the card pages on both sides of the paper, flipping on the long edge, then cut along the dotted lines. No two-sided printing? Print the front page, put the sheet back turned over, then print the back page.</p></div></div>')


def cta(text):
    return f'<div class="cta"><h2>Want a plan for each day?</h2><p>{esc(text)}</p><a class="btn" href="/">Try DeepKids free for a week</a></div>'


def item_page(p, f, near, path, pub):
    L, u = f['class'], f['unit']
    stem = os.path.basename(p['file'])[:-4]
    label, ico, _, kind, kc = KIND[f['kind']]
    sm = cut(((u.get('summary') or {}).get('text') or '').strip(), 260)
    what = f'A free printable class {L} {f["subj"].lower()} {f["noun"]} on {f["topic"].lower()}'
    if f['kind'] == 'worksheets':
        lead = f'{what}: {f["n"]} questions, about {f["mins"]} minutes, with an answer page that says why.'
        inside = [f'{f["n"]} questions: ' + ', '.join(f['types']), 'An answer page for the grown-up, with the reason for each answer', 'Prints on A4']
        title = f'Class {L} {f["subj"]} Worksheet: {p["title"]} (free printable PDF)'
        facts_ = [('📝', f'{f["n"]} questions'), ('⏱️', f'About {f["mins"]} minutes'), ('✅', 'Answer page, with reasons')]
    else:
        mins = f', about {f["mins"]} minutes' if f['mins'] else ''
        pl = f['players'] if f['players'] and len(f['players']) <= 30 else 'play together'
        lead = f'{what}: {pl}{mins}, with cut-out cards printed on both sides.'
        inside = ['Rules, and what you need: ' + (', '.join(f['need']) or 'just the cards'), 'Cards with the question on the front and the answer on the back']
        if f['photos']: inside.append(f'{f["photos"]} cards with real photographs, the photographer named on the sheet')
        title = f'Class {L} {f["subj"]} Card Game: {p["title"]} (free printable PDF)'
        facts_ = [('🃏', f'{p["pieces"]} cards'), ('👥', pl[0].upper() + pl[1:])] + ([('⏱️', f'About {f["mins"]} minutes')] if f['mins'] else []) + [('✂️', 'Two-sided, cut-out cards')]
    facts_.append(('📄', f'PDF, {p["pages"]} pages, A4'))
    tags = [f['subj'], f'Class {L}', f['topic'], f['noun'].capitalize(), 'Free PDF', 'With answers' if f['kind'] == 'worksheets' else 'Cut-out cards']
    gal = ''.join(f'<figure><img src="{BASE}previews/{f["class_dir"]}/{stem}-{n}.webp" alt="{esc("Class " + L + " " + f["subj"].lower() + " " + f["noun"] + " " + p["title"] + ": " + cap.lower())}" width="{wh[0]}" height="{wh[1]}" loading="lazy"><figcaption>{esc(cap)}</figcaption></figure>'
                  for cap, n, wh in [(c, n, Image.open(os.path.join(pub, 'printables', 'previews', f['class_dir'], f'{stem}-{n}.webp')).size) for c, n in zip(SHOT[f['kind']], p['previews'])])
    dl = f'<a class="btn dl" href="{BASE}{p["file"]}" download title="{esc("Download " + p["title"] + " as a PDF")}">⬇ Download the PDF</a>'
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Printables</a> › <a href="{BASE}class-{L}/">Class {L}</a> › {esc(p["title"])}</p>',
         f'<div class="itemgrid"><div><h2>Look before you download</h2><div class="gal">{gal}</div><p class="note swipe">Swipe to see every page.</p></div>'
         f'<aside class="panel {kc} c{L}"><span class="badge">{kind} · Class {L}</span><h1>{esc(p["title"])}</h1><p class="lead">{esc(lead)}</p>'
         + '<ul class="facts">' + ''.join(f'<li><i>{i}</i>{esc(t)}</li>' for i, t in facts_) + f'</ul>{dl}'
         + '<div class="tags">' + ''.join(f'<span>{esc(t)}</span>' for t in tags) + '</div></aside></div>',
         '<section><h2>What is inside</h2><ul class="pts">' + ''.join(f'<li>{esc(x)}</li>' for x in inside) + '</ul></section>']
    if f['kind'] == 'games' and f['context']: b.append(f'<section><h2>About this game</h2><p>{esc(cut(f["context"], 420))}</p></section>')
    elif sm: b.append(f'<section><h2>About the lesson</h2><p>{esc(sm)}</p></section>')
    b.append('<section>' + why_block(True) + f'<p class="more"><a href="{BASE}">All the reasons, and every printable</a></p></section>')
    b.append(f'<div class="cta"><h2>Want the whole lesson?</h2><p>“{esc(u["title"])}” has activities, experiments and a story, with a plan for each day.</p>'
             f'<a class="btn" href="/?unit={u["id"]}">Try it free for a week</a><p class="more"><a href="/learn/{slug(u["id"])}/">Read the lesson preview first</a></p></div>')
    b.append(f'<section class="near"><h2>More for class {L}</h2><div class="pgrid">' + ''.join(card(q, ff, pp) for q, ff, pp in near[:4]) + f'</div><p class="more"><a href="{BASE}class-{L}/">All class {L} printables</a></p></section>')
    b.append(f'<div class="dlbar">{dl}</div>')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'LearningResource', 'name': p['title'], 'description': lead, 'url': SITE + path, 'inLanguage': 'en-IN', 'isAccessibleForFree': True,
         'learningResourceType': 'Worksheet' if f['kind'] == 'worksheets' else 'Game', 'educationalLevel': f'Class {L}', 'teaches': f['topic'],
         'about': f['subj'], 'image': f'{SITE}{BASE}previews/{f["class_dir"]}/{stem}-1.webp', 'isPartOf': {'@type': 'CollectionPage', 'name': f'Class {L} printables', 'url': f'{SITE}{BASE}class-{L}/'},
         'encoding': {'@type': 'MediaObject', 'contentUrl': SITE + BASE + p['file'], 'encodingFormat': 'application/pdf'}, 'provider': {'@type': 'Organization', 'name': 'DeepKids', 'url': 'https://www.deepkids.in/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + h} for i, (n, h) in enumerate(
            [('Home', '/'), ('Printables', BASE), (f'Class {L}', f'{BASE}class-{L}/'), (p['title'], path)])]}]}, ensure_ascii=False).replace('</', '<\\/')
    share = (f'{SITE}{BASE}previews/{f["class_dir"]}/{stem}-1.webp', *Image.open(os.path.join(pub, 'printables', 'previews', f['class_dir'], f'{stem}-1.webp')).size, f'{p["title"]}: first page')
    keys = ', '.join([f'class {L} {f["subj"].lower()} {f["noun"]}', f'class {L} {f["topic"].lower()} {f["noun"]}', f'{p["title"]}', f'free printable {f["noun"]} PDF',
                      f'{f["subj"].lower()} worksheets for class {L}', f'{f["topic"].lower()} for kids', 'homeschool printables India'])
    return page(title, cut(lead + ' Preview it, then download.', 158), path, '\n'.join(b), keywords=keys, extra_ld=HEAD + f'<script type="application/ld+json">{ld}</script>', app=f'/?unit={u["id"]}', image=share)


def class_page(L, rows, made):
    P = made[L]
    topics = sorted({f['topic'] for _, f, _ in rows})
    cp = f'{BASE}class-{L}/'
    sub = ' and '.join(sorted({f['subj'] for _, f, _ in rows}))
    title = f'Class {L} {sub} Worksheets and Games: free printable PDFs'
    desc = f'{len(P["worksheets"])} free printable class {L} worksheets with answers and {len(P["games"])} card games to cut out. Topics: {", ".join(t.lower() for t in topics[:8])}. Preview, then download.'
    nav = ('<nav class="cnav" aria-label="Classes and kinds">' + ''.join(f'<a href="{BASE}class-{x}/"' + (' aria-current="page"' if x == L else '') + f'>Class {x}</a>' for x in made)
           + '<span class="sep"></span>' + ''.join(f'<a class="jump {KIND[k][4]}" href="#{k}">{KIND[k][1]} {KIND[k][0]} {len(P[k])}</a>' for k in ('games', 'worksheets')) + '</nav>')
    chips = ('<div class="fchips" hidden aria-label="Filter by topic"><button data-topic="" aria-pressed="true">All topics</button>'
             + ''.join(f'<button data-topic="{esc(t)}" aria-pressed="false">{esc(t)}</button>' for t in topics) + '</div>')
    secs = ''
    for k in ('games', 'worksheets'):
        name, ico, blurb, _, kc = KIND[k]
        secs += (f'<section id="{k}"><div class="sechd {kc}"><span class="ico tint">{ico}</span><div><h2>{name}</h2><p>{blurb}</p></div><span class="cnt" data-count="#{k}">{len(P[k])}</span></div>'
                 f'<div class="pgrid">' + ''.join(card(p, f, path) for p, f, path in rows if f['kind'] == k) + '</div></section>')
    b = [nav, hero(f'<a href="/">Home</a> › <a href="{BASE}">Printables</a> › Class {L}', f'Class {L} {sub.lower()} worksheets and games',
                   f'{len(P["worksheets"])} printable worksheets with answer pages and {len(P["games"])} card games to cut out. Look at any of them first, then download the PDF.',
                   ['Free', 'No sign-in', f'{len(rows)} printables']), chips, secs, why_block(True), cta('Each of these sits inside a full lesson with activities, experiments and a story.')]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': SITE + cp, 'inLanguage': 'en-IN', 'educationalLevel': f'Class {L}',
         'isPartOf': {'@type': 'CollectionPage', 'name': 'Free printables', 'url': SITE + BASE},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(rows), 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p['title'], 'url': SITE + path} for i, (p, f, path) in enumerate(rows)]}}]}, ensure_ascii=False).replace('</', '<\\/')
    keys = ', '.join([f'class {L} {sub.lower()} worksheets', f'class {L} worksheets PDF', f'free printable worksheets class {L}', f'class {L} {sub.lower()} games', f'class {L} card games to print'] + [f'class {L} {t.lower()} worksheet' for t in topics[:10]])
    return cp, page(title, desc, cp, '\n'.join(b), keywords=keys, extra_ld=HEAD + f'<script type="application/ld+json">{ld}</script>')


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
        cp, doc = class_page(L, rows, made)
        open(os.path.join(out, f'class-{L}', 'index.html'), 'w').write(doc)
        paths.append(cp)
    # the hub
    n = sum(len(P['worksheets']) + len(P['games']) for P in made.values())
    tiles = '<nav class="ctiles" aria-label="Classes">' + ''.join(f'<a class="ctile" href="{BASE}class-{L}/"><small>Class</small><b>{L}</b></a>' for L in made) + '</nav>'
    ccards = ''
    for L, rows in classes.items():
        topics = sorted({f['topic'] for _, f, _ in rows})
        ccards += (f'<a class="ccard c{L}" href="{BASE}class-{L}/"><span class="num">{L}</span><h3>Class {L}</h3>'
                   f'<span class="counts">{len(made[L]["worksheets"])} worksheets · {len(made[L]["games"])} games</span>'
                   f'<span class="tp">{esc(", ".join(topics[:6]))}{" and " + str(len(topics) - 6) + " more" if len(topics) > 6 else ""}</span><span class="more-link">See all of class {L} →</span></a>')
    b = [hero('<a href="/">Home</a> › Printables', 'Free printable science worksheets and games', f'Worksheets with answer pages that say why, and card games with cut-out cards, for classes 1 to 5. Choose a class, look at the pages, then download the PDF.',
              ['Free', 'No sign-in', f'{n} printables'], tiles),
         '<h2>Choose your class</h2><div class="cgrid">' + ccards + '</div>', '<section>' + why_block() + '</section>', '<section>' + how_to_print() + '</section>',
         '<section><h2>Questions parents ask</h2>' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ) + '</section>',
         cta('Every worksheet and game sits inside a full lesson with activities, experiments and a story.')]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Free printable science worksheets and games, classes 1 to 5', 'description': HUB_DESC, 'url': SITE + BASE, 'inLanguage': 'en-IN',
         'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}, ensure_ascii=False).replace('</', '<\\/')
    open(os.path.join(out, 'index.html'), 'w').write(page('Free Printable Science Worksheets and Games, Classes 1 to 5 · DeepKids Gurukul', HUB_DESC, BASE, '\n'.join(b), keywords=HUB_KEYS, extra_ld=HEAD + f'<script type="application/ld+json">{ld}</script>'))
    shutil.copy(os.path.join(ROOT, 'web', 'src', 'printables.css'), os.path.join(out, 'printables.css'))
    shutil.copy(os.path.join(ROOT, 'web', 'printables.js'), os.path.join(out, 'printables.js'))
    return paths
