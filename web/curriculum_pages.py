"""The curriculum page /homeschool-science-curriculum-india/ and one hub per class, /class-<n>-science/.

The hubs list every written science lesson at that class, each tagged with the NCERT, Cambridge and NIOS chapters it
covers, and show how many chapters each board has at that class and how many our lessons cover (from the combined plan
in app/build/data.json). Called by web/build_web.py after unit_pages.build.
"""
import glob, json, os
from unit_pages import ROOT, SITE, esc, slug, nice, cut, page

CURRICULUM = '/homeschool-science-curriculum-india/'
BOARDS = {'ncert': 'NCERT', 'cambridge': 'Cambridge Primary', 'nios': 'NIOS'}
CLASSES = (1, 2, 3, 4, 5)
hub_path = lambda c: f'/class-{c}-science/'

def load():
    """(units written for science, by class and topic id; the combined plan's topics by class)"""
    by_class = {c: {} for c in CLASSES}
    for f in sorted(glob.glob(os.path.join(ROOT, 'app', 'units', 'sci.*.json'))):
        u = json.load(open(f))
        by_class[u['level']].setdefault(u['id'].split('.')[1], []).append(u)
    data = json.load(open(os.path.join(ROOT, 'app', 'build', 'data.json')))
    written = {u['id'] for us in by_class.values() for t in us.values() for u in t}
    soon = {c: {} for c in CLASSES}   # the ladder's planned lessons that have no unit file yet: topic name -> titles
    for t in data['ladder']['sci']:
        for c, us in t['levels']:
            for uid, title, _ in us:
                if uid not in written: soon[c].setdefault(t['name'], []).append(title)
    return by_class, data['combined']['sci'], soon

def lesson_tags(plan, c):
    """Lesson id -> {board: [chapter refs]}: the chapters of the class's topics that list this lesson"""
    tags = {}
    for r in plan[str(c)]:
        for u in r.get('units', []):
            for x in r['boards']:
                refs = tags.setdefault(u['id'], {}).setdefault(x['b'], [])
                if x['ref'] not in refs: refs.append(x['ref'])
    return tags

def tag_chips(tags):
    return ''.join(f'<span class="{b}">{BOARDS[b]}: {esc(", ".join(refs))}</span>' for b, refs in ((b, tags[b]) for b in BOARDS if b in tags))

def coverage(plan, c, written):
    """Per board with chapters at this class: (name, chapters, chapters with at least one written lesson)"""
    out = []
    for b, name in BOARDS.items():
        chapters = {}
        for r in plan[str(c)]:
            for x in r['boards']:
                if x['b'] == b: chapters[x['ref']] = chapters.get(x['ref'], False) or any(u['id'] in written for u in r.get('units', []))
        if chapters: out.append((name, len(chapters), sum(chapters.values())))
    return out

def coverage_widget(rows, c):
    return (f'<section><h2>Chapters covered at Class {c}</h2><p class="note">How many chapters each board has for Class {c} science, and how many our lessons cover.</p><div class="cover">'
            + ''.join(f'<div class="row {name.split()[0].lower()}"><b class="big">{done}/{n}</b><span>{name} chapters covered</span><div class="bar"><i style="width:{100 * done // n}%"></i></div></div>' for name, n, done in rows)
            + '</div></section>')

def chapter_count(plan, c, board):
    return len({(x['ref'], x['title']) for r in plan[str(c)] for x in r['boards'] if x['b'] == board})

def covers(plan, c):
    """'10 NCERT, 28 Cambridge Primary and 0 NIOS chapters' without the boards that have none at this class"""
    parts = [f'{n} {BOARDS[b]}' for b in BOARDS if (n := chapter_count(plan, c, b))]
    return ', '.join(parts[:-1]) + (' and ' if len(parts) > 1 else '') + parts[-1] + ' chapters'

def class_pills(current):
    return '<nav class="classnav" aria-label="Classes">' + ''.join(
        f'<a href="{hub_path(c)}"' + (' aria-current="page"' if c == current else '') + f'>Class {c}</a>' for c in CLASSES) + '</nav>'

def class_nav(current=None):
    return '<section class="levels"><h2>Other classes</h2>' + ''.join(
        f'<a href="{hub_path(c)}">Class {c} science</a>' for c in CLASSES if c != current) + f'<a href="{CURRICULUM}">The whole curriculum</a></section>'

def class_page(c, topics, plan, soon, written_all):
    path = hub_path(c)
    lessons = sum(len(us) for us in topics.values())
    title = f'Class {c} Science (EVS) Homeschool India: NCERT Lessons, Free Worksheets'
    desc = cut(f'Class {c} science homeschool curriculum for India: {lessons} lessons in {len(topics)} topics, matched to NCERT, Cambridge Primary and NIOS chapters. Preview any lesson.', 158)
    nsoon = sum(len(v) for v in soon[c].values())
    cov = coverage(plan, c, {u['id'] for us in written_all.values() for t in us.values() for u in t})
    b = [f'<p class="crumbs"><a href="/learn/">Lessons</a> › <a href="{CURRICULUM}">Curriculum</a> › Class {c} science</p>', class_pills(c),
         f'<header class="chero"><p class="eyebrow">Science · Class {c}</p><h1>Class {c} science (EVS) homeschool curriculum for India</h1>'
         f'<p class="lead">Each lesson has a story, activities, experiments and big questions to talk over, planned into days in the app. '
         f'The topics cover {covers(plan, c)}, so your child is ready for any board, with or without a textbook.</p>'
         f'<div class="cstats"><div><b>{lessons}</b><small>lessons ready</small></div>' + (f'<div><b>{nsoon}</b><small>coming soon</small></div>' if nsoon else '')
         + f'<div><b>{len(cov)}</b><small>{"board" if len(cov) == 1 else "boards"} matched</small></div></div></header>']
    tags = lesson_tags(plan, c)
    b.append(coverage_widget(cov, c))
    b.append(f'<section><h2>Every Class {c} science lesson, with the textbook chapters it covers</h2><p class="note">Open any lesson for a free preview. The coloured tags show the NCERT, Cambridge or NIOS chapters the lesson covers.</p>')
    b.append('<div class="tgrid">')
    for t, us in sorted(topics.items()):
        b.append(f'<div class="tcard"><h3>{esc(nice(t))}</h3><ul class="lessons">' + ''.join(
            f'<li><a href="/learn/{slug(u["id"])}/">{esc(u["title"])}</a><div class="chips">{tag_chips(tags.get(u["id"], {}))}</div></li>' for u in sorted(us, key=lambda u: u['id'])) + '</ul></div>')
    b.append('</div></section>')
    if soon[c]:
        b.append(f'<details class="soon"><summary>Coming soon: {nsoon} more Class {c} lessons are being written</summary>')
        for t, titles in sorted(soon[c].items()):
            b.append(f'<h3>{esc(t)}</h3><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in titles) + '</ul>')
        b.append('</details>')
    b.append(f'<section><h2>Free printables</h2><p><a href="/printables/class-{c}/">Class {c} worksheets and card games</a>, with answers, as free PDFs.</p></section>')
    b.append(f'<div class="cta"><h2>Teach your child Class {c} science, with a plan for every day</h2><p>Try the full lessons free for a week.</p><a class="btn" href="/">Open DeepKids Gurukul</a></div>')
    b.append(class_nav(c))
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': SITE + path, 'inLanguage': 'en-IN', 'educationalLevel': f'Class {c}', 'about': 'Science',
         'isPartOf': {'@type': 'CollectionPage', 'name': 'Homeschool science curriculum for India', 'url': SITE + CURRICULUM},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': lessons, 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'name': u['title'], 'url': f'{SITE}/learn/{slug(u["id"])}/'} for i, u in enumerate(u for us in topics.values() for u in us)]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Lessons', 'item': SITE + '/learn/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Curriculum', 'item': SITE + CURRICULUM},
            {'@type': 'ListItem', 'position': 3, 'name': f'Class {c} science', 'item': SITE + path}]}]}, ensure_ascii=False).replace('</', '<\\/')
    keys = f'class {c} science, class {c} science homeschool, class {c} science NCERT, class {c} science Cambridge, class {c} science NIOS, homeschool science India'
    return path, page(title, desc, path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='wide')

FAQ = [
    ('Which classes does the science curriculum cover?', 'Class 1 to Class 5, for children aged about 6 to 10. Each class has its own page with every lesson and the board chapters it covers.'),
    ('Does it follow NCERT?', 'Each topic lists the NCERT, Cambridge Primary and NIOS chapters it covers, where that board has one. You can follow a board chapter by chapter in the app, or use the DeepKids track, which needs no textbook.'),
    ('Do we need a textbook?', 'No. The DeepKids track is a full syllabus on its own, with a plan for each day and a guide for the parent.'),
    ('Is any of it free?', 'Every lesson has a free preview here, and the printable worksheets and games are free PDFs. The full lessons and day plans are in the app, free for the first week.'),
]

def curriculum_page(by_class, plan, soon):
    n_lessons = sum(len(us) for t in by_class.values() for us in t.values())
    n_soon = sum(len(v) for c in soon.values() for v in c.values())
    title = 'Homeschool Science Curriculum for India, Classes 1 to 5'
    desc = cut(f'A homeschool science curriculum for India, Class 1 to 5: {n_lessons} lessons by class, matched to NCERT, Cambridge Primary and NIOS, with sample lessons and free printables.', 158)
    b = [f'<p class="crumbs"><a href="/learn/">Lessons</a> › Curriculum</p>', '<header class="chero"><p class="eyebrow">Science · Classes 1 to 5 · Ages 6 to 10</p><h1>Homeschool science curriculum for India, Classes 1 to 5</h1>',
         f'<p class="lead">{n_lessons} science lessons are ready now, organised by class, and {n_soon} more are planned. Each topic lists the NCERT, Cambridge Primary and NIOS chapters it covers, so you can homeschool without a textbook and still be ready for any board.</p>' + f'<div class="cstats"><div><b>{n_lessons}</b><small>lessons ready</small></div><div><b>{n_soon}</b><small>coming soon</small></div><div><b>3</b><small>boards matched</small></div></div></header>',
         '<section><h2>Choose a class</h2><div class="cgrid2">']
    for c in CLASSES:
        tops = [r['title'] for r in plan[str(c)]]
        lessons = sum(len(us) for us in by_class[c].values())
        b.append(f'<a class="classcard" href="{hub_path(c)}"><span class="num">{c}</span><span><b>Class {c} science</b><br><span class="note">{lessons} lessons ready{f", {n} planned" if (n := sum(len(v) for v in soon[c].values())) else ""} · {len(tops)} topics, including {esc("; ".join(tops[:3]))}</span>'
                 f'<br><span class="note">Covers {covers(plan, c)}</span></span></a>')
    b.append('</div></section>')
    b.append('<section><h2>How it works</h2><ul class="pts">'
             '<li><b>Topics by class.</b> Each topic climbs from Class 1 to Class 5, so the same idea is met again, deeper, as your child grows.</li>'
             '<li><b>Matched to the boards.</b> Each topic lists the NCERT, Cambridge Primary and NIOS chapters it covers. In the app you can also follow a board chapter by chapter.</li>'
             '<li><b>Every idea told truthfully.</b> No idea is held back for being too advanced, and where people see something differently, the lesson shows the views side by side.</li>'
             '<li><b>Hands-on.</b> Each lesson has a story, activities, experiments and questions to talk over.</li></ul></section>')
    samples = [us[0] for c in CLASSES for us in [sorted((u for t in by_class[c].values() for u in t), key=lambda u: u['id'])[:1]] if us]
    b.append('<section class="levels"><h2>Sample lessons</h2>' + ''.join(f'<a href="/learn/{slug(u["id"])}/">{esc(u["title"])} (Class {u["level"]})</a>' for u in samples) + f'<a href="/learn/">All lessons</a></section>')
    b.append('<section><h2>Free printables</h2><p>Worksheets with answer pages and card games to cut out, for every class: <a href="/printables/">free printable science worksheets and games</a>.</p></section>')
    b.append('<section><h2>Questions parents ask</h2>' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ) + '</section>')
    b.append('<div class="cta"><h2>Start with a plan for every day</h2><p>Try DeepKids Gurukul free for a week.</p><a class="btn" href="/">Open the app</a></div>')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': SITE + CURRICULUM, 'inLanguage': 'en-IN', 'about': 'Science',
         'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(CLASSES), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'name': f'Class {c} science', 'url': SITE + hub_path(c)} for i, c in enumerate(CLASSES)]}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Lessons', 'item': SITE + '/learn/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Curriculum', 'item': SITE + CURRICULUM}]}]}, ensure_ascii=False).replace('</', '<\\/')
    keys = 'homeschool science curriculum India, homeschool science curriculum class 1 to 5, NCERT science homeschool, Cambridge primary science homeschool, NIOS science homeschool'
    return page(title + ' · DeepKids Gurukul', desc, CURRICULUM, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='wide')

def build(pub):
    """Write the curriculum page and the class hubs under web/public/learn/. Returns the page paths, for the sitemap."""
    by_class, plan, soon = load()
    paths = [CURRICULUM]
    os.makedirs(os.path.join(pub, CURRICULUM.strip('/')), exist_ok=True)
    open(os.path.join(pub, CURRICULUM.strip('/'), 'index.html'), 'w').write(curriculum_page(by_class, plan, soon))
    for c in CLASSES:
        path, doc = class_page(c, by_class[c], plan, soon, by_class)
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
        paths.append(path)
    return paths
