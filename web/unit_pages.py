"""Public preview pages for the website: /learn/ (every unit, by subject and topic) and /learn/<unit>/ (one page per unit).

A preview shows the title, summary, what the child learns, two big questions, one activity, one experiment and the
start of the story, then lists every part that is inside the app. The whole lesson stays in the app.
Called by web/build_web.py.
"""
import glob, html, json, os, re, shutil
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://app.deepkids.in'
SUBJECT = {'sci': 'Science', 'math': 'Maths'}
# every part of a unit, in the order the app shows it: (field, name in the app, what the child does, how to count it)
PARTS = [
    ('intro', 'Before we begin', 'A puzzle to wake up the brain', None),
    ('explanations', 'The core ideas', 'Going deep, with what is agreed and what is still argued about', 'ideas'),
    ('terms', 'Flashcards', 'The words needed, with pictures', 'cards'),
    ('how_we_found_out', 'How we found out', 'Who worked it out, and the wrong ideas before', None),
    ('applications', 'Real-life uses', 'Where people put the idea to work', 'uses'),
    ('big_questions', 'Big questions', 'No right answers: think, wonder and talk', 'questions'),
    ('open_questions', 'Nobody knows yet', 'What scientists are still working on', 'questions'),
    ('challenging', 'Is this true?', 'Things people say, with the evidence for and against', 'claims'),
    ('story', 'The story', 'Read aloud together', None),
    ('activities', 'Activities', 'Things to do with hands and body', 'activities'),
    ('spotted', 'Spot it around you', 'Things to look for at home and outside', None),
    ('experiments', 'Experiments', 'Predict, test fairly and measure', 'experiments'),
    ('worksheets', 'Worksheets', 'On screen or printed', 'worksheets'),
    ('quiz', 'Quiz', 'See what stuck', 'questions'),
    ('games', 'Games', 'Played together', 'games'),
    ('projects', 'Projects', 'A bigger build over a few days', 'projects'),
    ('challenges', 'Challenges', 'Engineering problems to solve', 'challenges'),
    ('maths', 'Maths time', 'Real problems that use the idea', 'problems'),
    ('roots', 'Roots', 'Who am I? What is this world? Wondering together', None),
    ('jokes', 'Jokes', 'A laugh before moving on', None),
    ('videos', 'Watch', 'Short videos that explain it another way', 'videos'),
    ('links', 'Try online and go see', 'Simulations and places to visit', None),
    ('photos', 'Real pictures', 'Photos and old drawings, with credits', None),
    ('buy', 'What to buy or find', 'Everything needed, and where it is used', None),
]
shown = {'big_questions': 'two of them are above', 'story': 'the start is above', 'activities': 'one is above', 'experiments': 'one is above'}
esc = lambda s: html.escape(str(s), quote=True)
slug = lambda uid: uid.lower().replace('.', '-')
nice = lambda s: s.replace('-', ' ').capitalize()
cut = lambda s, n: s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip('.,;: ') + '…'

def unit_picture(u):
    """The unit's own share picture as (file, width, height, alt, credit), or None when it has no credited or drawn one"""
    imgs = u.get('img') or {}
    sect = next((n for n in ('summary', 'intro') if isinstance(imgs.get(n), dict) and imgs[n].get('src') and (imgs[n].get('credit') or imgs[n].get('drawn'))), None)
    if not sect: return None
    img = imgs[sect]
    src = os.path.join(ROOT, 'app', 'content', img['src'])
    if not os.path.exists(src): return None
    # a drawn picture is described by the words it was drawn from; a credited photo has no description, so the alt says what it is for and who took it
    art = (u.get(sect) or {}).get('art') or ''
    alt = (art[0] if isinstance(art, list) else art) if img.get('drawn') else ''
    alt = alt or f'Photograph for the lesson {u["title"]}. Credit: {img.get("credit", "DeepKids")}'
    w, h = Image.open(src).size
    return src, w, h, alt, img.get('credit')

# the "How and why" questions: each leads to one unit (app/content/seo/howandwhy.json)
QUESTIONS = json.load(open(os.path.join(ROOT, 'app', 'content', 'seo', 'howandwhy.json')))
for _q in QUESTIONS: _q['slug'] = re.sub(r'[^a-z0-9]+', '-', _q['q'].lower().replace("'", '')).strip('-')

def page(title, desc, path, body, extra_ld='', app='/', image=None, body_class='', keywords=''):
    """image: (absolute url, width, height, alt) for the share picture; the site icon when a page has none"""
    url = f'{SITE}{path}'
    img, iw, ih, ialt = image or (f'{SITE}/icons/icon-512.png', 512, 512, 'DeepKids Gurukul: the homeschooling app for Indian families')
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="DeepKids">{('<meta name="keywords" content="' + esc(keywords) + '">' + '<link rel="alternate" hreflang="en-IN" href="' + url + '">') if keywords else ''}
<meta name="theme-color" content="#fcfcf8">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DeepKids Gurukul">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="{iw}">
<meta property="og:image:height" content="{ih}">
<meta property="og:image:alt" content="{esc(ialt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{esc(ialt)}">
<link rel="icon" href="/icons/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/icons/icon-192.png">
<link rel="stylesheet" href="/media/fonts/fonts.css">
<link rel="stylesheet" href="/learn/learn.css">
{extra_ld}
</head>
<body{(" class=" + chr(34) + body_class + chr(34)) if body_class else ""}>
<div class="top"><a class="brand" href="/learn/"><img src="/icons/icon-192.png" alt="" width="30" height="30">DeepKids Gurukul</a><a class="btn sm" href="{app}">Open the app</a></div>
<main>
{body}
<p class="foot"><a href="/homeschooling-in-india/">Homeschooling in India</a> · <a href="/homeschooling-guide/">Homeschooling guide</a> · <a href="/unschooling-in-india/">Unschooling in India</a> · <a href="/learn/">Lessons</a> · <a href="/homeschool-science-curriculum-india/">Homeschool curriculum India</a> · <a href="/class-1-science/">Class 1</a> · <a href="/class-2-science/">Class 2</a> · <a href="/class-3-science/">Class 3</a> · <a href="/class-4-science/">Class 4</a> · <a href="/class-5-science/">Class 5</a> · <a href="/learn/howandwhy/">How and why</a> · <a href="/about">About</a> · <a href="/faq">Common questions</a> · <a href="/privacy">Privacy</a> · <a href="/terms">Terms</a> · <a href="https://www.deepkids.in/">DeepKids shop</a></p>
<p class="foot note">DeepKids Gurukul, also written Deep Kids, Deepkids or Deep Kids Gurukul: a homeschooling app for Indian families.</p>
</main>
</body>
</html>
'''

def count(u, key, unit):
    v = u.get(key)
    if key == 'roots': return ''
    if isinstance(v, list) and unit and len(v) > 1: return f'{len(v)} {unit}'
    if isinstance(v, list) and unit == 'videos': return f'{len(v)} video'
    if isinstance(v, list) and unit and len(v) == 1: return f'1 {unit[:-1] if unit.endswith("s") else unit}'
    return ''

# a big question that leans on something done in the lesson ("In the Dough Test, you squashed…") means nothing to a reader who has not done it
DONE_IN = re.compile(r"\b(?:[Ii]n|[Aa]fter|[Ff]rom|[Dd]uring) (?:the|our|your|this|that) [^,.?]*\b(?:[Tt]est|[Ee]xperiment|[Gg]ame|[Aa]ctivity|[Mm]odel|[Ss]tory|[Ll]esson|[Cc]hallenge|[Pp]roject)\b"
                     r"|\b(?:[Tt]he|[Yy]our|[Tt]his|[Oo]ur) (?:[\w'-]+ ){0,4}(?:Test|Experiment|Game|Model|Challenge|Race|Lab)\b|\b(?:this|the) (?:lesson|experiment|activity|story|game|test)\b"
                     r"|\byou (?:made|built|tested|measured|counted|timed|squashed|rolled|taped|folded|dropped|stripped|poured)\b|\b(?:your|the) results?\b")
# softer signs of the same: something the reader is told they saw, held or did. Such a question is shown only when a lesson has none better
SEEN = re.compile(r"^(?:With|When|After|Before) (?:your|you|we|the) |\b[Ii]n (?:the|your|our) [^.?]*\?? (?:test|drop|outbreak|box)\b|\b(?:you|we) (?:saw|found|felt|heard|put|used|turned|kept|drew|let|cut|mixed|watched|blew|heated|tried)\b"
                  r"|^(?:The|Your|Our) (?:[\w'-]+ ){1,9}(?:were|was|did|had|stood|stopped|looked|cooled|showed|fell|went|turned|stayed|came|left|joins|stays|has)\b|\bthe (?:bottle|tumbler|jar|strip|cup|box|beans)\b")
def stands_alone(q, u):
    names = [x.get('title', '').split(':')[0] for k in ('experiments', 'activities', 'projects', 'challenges', 'games') for x in u.get(k) or []]
    return not DONE_IN.search(q) and not any(len(n) > 5 and re.search(r'\b' + re.escape(n.removeprefix('The ')) + r'\b', q) for n in names)

def unit_page(u, siblings):
    uid = u['id']; subj, topic, sub = uid.split('.')[:3]
    topic_name, sub_name, subj_name = nice(topic), nice(sub), SUBJECT.get(subj, subj.capitalize())
    title = u['title']; sm = (u.get('summary') or {}).get('text') or ''
    path = f'/learn/{slug(uid)}/'
    hero = ''
    out, share = [], None
    pic = unit_picture(u)
    if pic:
        src, w, h, alt, credit = pic
        out.append((src, 'hero.webp'))
        share = (f'{SITE}{path}hero.webp', w, h, alt)
        hero = (f'<figure class="fig"><img class="hero" src="{path}hero.webp" alt="{esc(alt)}" width="{w}" height="{h}" fetchpriority="high">'
                + (f'<figcaption class="note">Picture: {esc(credit)}</figcaption>' if credit else '') + '</figure>')
    where = f'<a href="/class-{u["level"]}-science/">Class {u["level"]} science</a>' if subj == 'sci' else esc(subj_name)
    b = [f'<p class="crumbs"><a href="/learn/">Lessons</a> › {where} › {esc(topic_name)}</p>',
         f'<header class="chero"><p class="eyebrow">{esc(subj_name)} · Class {u["level"]} · {esc(sub_name)}</p><h1>{esc(title)}</h1><p class="lead">{esc(sm)}</p></header>', hero]
    outs = [o[0].upper() + o[1:] for o in u.get('outcomes') or [] if o]
    if outs:
        b.append('<section><h2>What you will learn</h2><ul class="pts">' + ''.join(f'<li>{esc(o)}</li>' for o in outs[:3]) + '</ul>')
        if len(outs) > 3: b.append(f'<p class="more">+ {len(outs) - 3} more learning points in the app</p>')
        b.append('</section>')
    allq = [q['q'] for q in u.get('big_questions') or [] if q.get('q')]
    qs = sorted((q for q in allq if stands_alone(q, u)), key=lambda q: bool(SEEN.search(q)))[:2]
    if qs:
        b.append('<section><h2>Big questions to wonder about</h2>' + ''.join(f'<div class="card"><p>{esc(q)}</p></div>' for q in qs))
        if len(allq) > len(qs): b.append(f'<p class="more">{len(allq) - len(qs)} more big questions, with hints, in the app</p>')
        b.append('</section>')
    st = u.get('story') or {}
    paras = st.get('text') or []
    if paras:
        b.append(f'<section><h2>A story to start: {esc(st.get("title", ""))}</h2><div class="fade"><div class="story">' + ''.join(f'<p>{esc(p)}</p>' for p in paras[:2]) + '</div></div>')
        b.append('<p class="more">The story goes on in the app, to read aloud together.</p>' + (f'<p class="note">{esc(cut(st["note"], 700))}</p>' if st.get('note') else '') + '</section>')
    ac = (u.get('activities') or [None])[0]
    if ac:
        what = ((ac.get('schedule') or [{}])[0]).get('what') or ''
        mats = [m['item'] for m in ac.get('materials') or []][:4]
        b.append(f'<section><h2>One activity to try</h2><div class="card"><h3>{esc(ac["title"])}</h3><p class="eyebrow">About {ac.get("mins", 15)} minutes</p><p>{esc(what)}</p>'
                 + (f'<p class="note">You will need: {esc("; ".join(mats))}</p>' if mats else '') + '</div></section>')
    ex = (u.get('experiments') or [None])[0]
    if ex:
        b.append(f'<section><h2>One experiment to try</h2><div class="card"><h3>{esc(ex["title"])}</h3><p class="eyebrow">About {ex.get("mins", 30)} minutes</p><p><b>The question:</b> {esc(ex.get("question", ""))}</p>'
                 + (f'<p><b>Guess first:</b> {esc(ex["predict"].removeprefix("Guess first. "))}</p>' if ex.get('predict') else '') + '</div></section>')
    rows = []
    for key, name, what, unit in PARTS:
        if not u.get(key): continue
        n = count(u, key, unit)
        if key in shown: n = (n + ' · ' if n else '') + shown[key]
        rows.append(f'<li{" class=shown" if key in shown else ""}><span><b>{esc(name)}</b><br><span class="note">{esc(what)}</span></span><span class="n">{esc(n) if n else ""}</span></li>')
    b.append(f'<section><h2>Everything inside the lesson</h2><p class="note">A preview is above. The full lesson is in the app: every part below, planned into days for you.</p><ul class="inside">{"".join(rows)}</ul></section>')
    b.append(f'<div class="cta"><h2>Do the whole lesson in DeepKids Gurukul</h2><p>A plan for every day, a guide for the parent, and progress you can see. Try it without signing in.</p><a class="btn" href="/?unit={uid}">Continue this lesson in the app</a></div>')
    qs_here = [q for q in QUESTIONS if q['unit'] == uid]
    if qs_here:
        b.append('<section class="levels"><h2>How and why: questions this lesson answers</h2>' + ''.join(f'<a href="/learn/howandwhy/{q["slug"]}/">{esc(q["q"])}</a>' for q in qs_here) + '</section>')
    others = [s for s in siblings if s['id'] != uid]
    if others:
        b.append('<section class="levels"><h2>More on this topic</h2>' + ''.join(f'<a href="/learn/{slug(s["id"])}/">{esc(s["title"])} (Class {s["level"]})</a>' for s in others[:12]) + '</section>')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'LearningResource', 'name': title, 'description': sm, 'url': SITE + path, 'inLanguage': 'en-IN', 'learningResourceType': 'lesson',
         'teaches': outs[:3], 'educationalLevel': f'Class {u["level"]}', 'isAccessibleForFree': True, 'about': topic_name, 'keywords': f'{subj_name}, {topic_name}, {sub_name}, homeschooling, India',
         **({'image': share[0]} if share else {}), 'isPartOf': {'@type': 'CollectionPage', 'name': 'Lessons', 'url': SITE + '/learn/'},
         'provider': {'@type': 'Organization', 'name': 'DeepKids', 'url': 'https://www.deepkids.in/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Lessons', 'item': SITE + '/learn/'},
            {'@type': 'ListItem', 'position': 2, 'name': title, 'item': SITE + path}]}]}, ensure_ascii=False).replace('</', '<\\/')
    desc = cut(sm, 150)
    # the title Google shows is about 60 characters: the brand goes on only when it fits
    full = f'{title} (Class {u["level"]} {subj_name})'
    full += ' · DeepKids' if len(full) <= 49 else ''
    return path, page(full, desc, path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', f'/?unit={uid}', share, body_class='mid'), out

def build(pub):
    """Write web/public/learn/. Returns the list of page paths, for the sitemap."""
    out = os.path.join(pub, 'learn')
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    shutil.copy(os.path.join(ROOT, 'web', 'src', 'learn.css'), os.path.join(out, 'learn.css'))
    units = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(ROOT, 'app', 'units', '*.json')))]
    by_topic = {}
    for u in units: by_topic.setdefault('.'.join(u['id'].split('.')[:3]), []).append(u)
    paths = ['/learn/']
    for u in units:
        sibs = sorted(by_topic['.'.join(u['id'].split('.')[:3])], key=lambda s: s['level'])
        path, doc, files = unit_page(u, sibs)
        d = os.path.join(pub, path.strip('/')); os.makedirs(d)
        open(os.path.join(d, 'index.html'), 'w').write(doc)
        for src, name in files: shutil.copy(src, os.path.join(d, name))
        paths.append(path)
    # the hub: every lesson, by subject and topic
    nsci = sum(1 for u in units if u['id'].startswith('sci.'))
    b = ['<p class="crumbs"><a href="/">DeepKids Gurukul</a> › Lessons</p>',
         f'<header class="chero"><p class="eyebrow">Science and maths · Ages 6 to 10</p><h1>Lessons for curious children</h1>'
         '<p class="lead">Previews of the lessons inside DeepKids Gurukul, the homeschooling app for Indian families. Each page shows a taste of the lesson and everything the app holds for it.</p>'
         f'<div class="cstats"><div><b>{len(units)}</b><small>lessons</small></div><div><b>{nsci}</b><small>science</small></div><div><b>{len(units) - nsci}</b><small>maths</small></div><div><b>{len(QUESTIONS)}</b><small>how and why</small></div></div></header>']
    b.append('<div class="cgrid2"><a class="classcard" href="/homeschool-science-curriculum-india/"><span class="num">1-5</span><span><b>Homeschool science curriculum, Classes 1 to 5</b><br><span class="note">Topics by class, matched to NCERT, Cambridge Primary and NIOS</span></span></a>'
             '<a class="classcard" href="/learn/howandwhy/"><span class="num">?</span><span><b>How and why: the questions children ask</b><br><span class="note">%d questions, answered plainly, with the different views side by side</span></span></a>'
             '<a class="classcard" href="/learn/through/"><span class="num">♥</span><span><b>Learn through what your child loves</b><br><span class="note">Badminton, cricket, stitching, cooking, music, pets: the science and maths in each</span></span></a>'
             '<a class="classcard" href="/learn/streams/"><span class="num">✂</span><span><b>Streams: things to make and do by hand</b><br><span class="note">Origami, kitchen science, codes, clay, maps and more, at five levels</span></span></a>'
             '<a class="classcard" href="/learn/research/"><span class="num">✎</span><span><b>Research papers for children</b><br><span class="note">Real papers in plain words: the question, who found out, how, and what they found</span></span></a>'
             '<a class="classcard" href="/learn/trivia/"><span class="num">10</span><span><b>Trivia</b><br><span class="note">Quick questions on animals, space, atoms and more, each with why</span></span></a></div>' % len(QUESTIONS))
    b.append('<nav class="classnav" aria-label="Science by class">' + ''.join(f'<a href="/class-{c}-science/">Class {c} science</a>' for c in range(1, 6)) + '</nav>')
    for subj in sorted({u['id'].split('.')[0] for u in units}, key=lambda s: s != 'sci'):
        b.append(f'<section><h2>{esc(SUBJECT.get(subj, subj.capitalize()))}</h2><div class="tgrid">')
        topics = {}
        for u in units:
            if u['id'].startswith(subj + '.'): topics.setdefault(u['id'].split('.')[1], []).append(u)
        for t, us in topics.items():
            b.append(f'<div class="tcard"><h3>{esc(nice(t))}</h3><ul class="lessons">' + ''.join(f'<li><a href="/learn/{slug(u["id"])}/">{esc(u["title"])}</a> <span class="note">Class {u["level"]}</span></li>' for u in sorted(us, key=lambda x: (x['id'].split('.')[2], x['level']))) + '</ul></div>')
        b.append('</div></section>')
    hub_desc = 'Previews of the science and maths lessons inside DeepKids Gurukul, a homeschooling app for Indian families: big questions, activities, experiments and stories.'
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Lessons for curious children', 'description': hub_desc, 'url': SITE + '/learn/', 'inLanguage': 'en-IN',
         'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(units), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'name': u['title'], 'url': f'{SITE}/learn/{slug(u["id"])}/'} for i, u in enumerate(units)]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'DeepKids Gurukul', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Lessons', 'item': SITE + '/learn/'}]}]}, ensure_ascii=False).replace('</', '<\\/')
    open(os.path.join(out, 'index.html'), 'w').write(page('Lessons: science and maths for curious children · DeepKids Gurukul', hub_desc, '/learn/', '\n'.join(b),
        f'<script type="application/ld+json">{ld}</script>', body_class='wide'))
    return paths
