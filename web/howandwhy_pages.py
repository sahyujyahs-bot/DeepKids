"""The "How and why" pages: /learn/howandwhy/ (50 questions) and /learn/howandwhy/<question>/ (one page each).

Each answer is the unit's own written explanation (app/content/seo/howandwhy.json says which one), kept in its words.
Where the explanation has different views, they are shown side by side. Called by web/build_web.py after unit_pages.build.
"""
import glob, json, os, shutil
from PIL import Image
from unit_pages import ROOT, SITE, QUESTIONS, esc, slug, cut, page, unit_picture

BASE = '/learn/howandwhy/'
SUBJECT_PICTURE = {'sci': 'subj-sci.jpg', 'math': 'subj-math.jpg'}
HUB_DESC = 'The questions children ask, answered plainly: why we breathe, how the Moon was made, whether zero is a number. Different views shown side by side.'
NOT_YET = {'debated': 'Scientists have not agreed on this yet, so the views are shown side by side.',
           'idea': 'This is an idea that fits the evidence so far. It is not settled.'}

def sentences_head(text, limit=230):
    """The first whole sentences of a text, up to about `limit` characters (at least one)"""
    out = ''
    for s in text.replace('? ', '?|').replace('. ', '.|').split('|'):
        if out and len(out) + len(s) > limit: break
        out += (' ' if out else '') + s
    return out

def picture(q, unit, path):
    """(figure html, share image tuple) from the unit's own picture, else the subject picture"""
    pic = unit_picture(unit)
    if pic:
        _, w, h, alt, credit = pic
        url = f'/learn/{slug(unit["id"])}/hero.webp'
    else:
        name = SUBJECT_PICTURE[unit['id'].split('.')[0]]
        w, h, alt, credit = 640, 640, 'Two children look closely at a seedling and a ladybird through a magnifying glass. A drawing made for DeepKids.', 'drawn for DeepKids'
        url = '/learn/howandwhy/' + name
    fig = (f'<figure class="fig"><img class="hero" src="{url}" alt="{esc(alt)}" width="{w}" height="{h}" fetchpriority="high">'
           f'<figcaption class="note">Picture: {esc(credit)}</figcaption></figure>' if credit else '')
    return fig, (SITE + url, w, h, alt)

def neighbours(q):
    """2 to 3 other questions: same lesson first, then the same topic, then the ones either side in the list"""
    topic = lambda r: '.'.join(r['unit'].split('.')[:3])
    others = [r for r in QUESTIONS if r is not q]
    near = [r for r in others if r['unit'] == q['unit']] + [r for r in others if topic(r) == topic(q) and r['unit'] != q['unit']]
    i = QUESTIONS.index(q)
    for j in (i + 1, i - 1, i - 2, i + 2):
        if 0 <= j < len(QUESTIONS): near.append(QUESTIONS[j])
    seen, out = set(), []
    for r in near:
        if r['n'] not in seen: seen.add(r['n']); out.append(r)
    return out[:3]

def card_pictures(e, i, unit, path):
    """The pictures inside the explanation as (paragraph they follow, figure html, source file, name on the page)"""
    last, out = len(e.get('more') or []), []
    for j, pc in enumerate(e.get('pics') or []):
        img = (unit.get('img') or {}).get(f'expl.{i}.{j}')
        src = os.path.join(ROOT, 'app', 'content', img['src']) if img else ''
        if not os.path.isfile(src): continue
        w, h = Image.open(src).size
        name = f'{j + 1}' + os.path.splitext(src)[1]
        credit = f' Picture: {esc(img["credit"])}' if img.get('credit') else ''
        out.append((min(pc.get('at', last), last), f'<figure class="fig"><img class="hero" src="{path}{name}" alt="{esc(pc.get("art") or pc["caption"])}" width="{w}" height="{h}" loading="lazy">'
                    f'<figcaption class="note">{esc(pc["caption"])}{credit}</figcaption></figure>', src, name))
    return out

def question_page(q, unit):
    i, e = next((i, x) for i, x in enumerate(unit['explanations']) if x['concept'] == q['concept'])
    path = f'{BASE}{q["slug"]}/'
    subj, topic = q['unit'].split('.')[:2]
    uid, title = unit['id'], unit['title']
    desc_text = e['description'].strip()
    lead = (e.get('definition') or '').strip() or sentences_head(desc_text)
    paras = [desc_text if e.get('definition') else desc_text[len(lead):].strip()] + [m if isinstance(m, str) else '' for m in e.get('more') or []]
    pics = card_pictures(e, i, unit, path)
    body = ''.join((f'<p>{esc(p)}</p>' if p else '') + ''.join(fig for at, fig, _, _ in pics if at == k) for k, p in enumerate(paras))
    fig, share = picture(q, unit, path)
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="{BASE}">How and why</a> › {esc(q["q"])}</p>',
         f'<header class="chero"><p class="eyebrow">How and why</p><h1>{esc(q["q"])}</h1><p class="lead">{esc(lead)}</p></header>', fig]
    if body: b.append(f'<section><h2>The longer answer</h2>{body}</section>')
    exs = [x for x in e.get('examples') or [] if x]
    if exs: b.append('<section><h2>Look at it this way</h2><ul class="pts">' + ''.join(f'<li>{esc(x)}</li>' for x in exs[:3]) + '</ul></section>')
    views = e.get('perspectives') or []
    if views:
        b.append('<section><h2>Different views, side by side</h2><div class="views">' + ''.join(
            f'<div class="card"><h3>{esc(v["who"])}</h3><p>{esc(v["explanation"])}</p></div>' for v in views) + '</div></section>')
    if e['status'] != 'defined':
        why = next((o['why_open'] for o in unit.get('open_questions') or [] if o['q'] == q.get('open')), '')
        b.append(f'<section class="open"><h2>What is not yet known</h2><p>{esc(why or NOT_YET[e["status"]])}</p></section>')
    b.append(f'<p class="note">This answer is from the explanation “{esc(e["concept"])}” in the lesson <a href="/learn/{slug(uid)}/">{esc(title)}</a>.</p>')
    b.append(f'<div class="cta"><h2>Want to go deeper?</h2><p>The whole lesson has activities, experiments, a story and a plan for each day.</p>'
             f'<a class="btn" href="/?unit={uid}">Try the full unit free for a week</a>'
             f'<p class="more"><a href="/learn/{slug(uid)}/">Read the lesson preview first</a></p></div>')
    near = neighbours(q)
    b.append('<section class="levels"><h2>More questions children ask</h2>' + ''.join(f'<a href="{BASE}{r["slug"]}/">{esc(r["q"])}</a>' for r in near) + f'<a href="{BASE}">All the questions</a></section>')
    crumbs = [('Home', SITE + '/'), ('Learn', SITE + '/learn/'), ('How and why', SITE + BASE), (q['q'], SITE + path)]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'FAQPage', 'name': q['q'], 'url': SITE + path, 'inLanguage': 'en-IN', 'image': share[0],
         'isPartOf': {'@type': 'CollectionPage', 'name': 'How and why', 'url': SITE + BASE},
         'mainEntity': {'@type': 'Question', 'name': q['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': ' '.join(p for p in [lead] + paras if p), 'url': SITE + path}}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]}]},
        ensure_ascii=False).replace('</', '<\\/')
    cls = f'{q["q"]} (Class {unit["level"]} {"Maths" if subj == "math" else "Science"})'
    return path, page(cls + (' · DeepKids' if len(cls) <= 49 else ''), cut(lead, 150), path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', f'/?open=why:{q["n"]}', share, body_class='mid'), pics

def build(pub):
    """Write web/public/learn/howandwhy/. Returns the page paths, for the sitemap."""
    out = os.path.join(pub, BASE.strip('/'))
    os.makedirs(out, exist_ok=True)
    for name in set(SUBJECT_PICTURE.values()): shutil.copy(os.path.join(ROOT, 'app', 'content', 'media', 'ui', name), os.path.join(out, name))
    units = {}
    for f in glob.glob(os.path.join(ROOT, 'app', 'units', '*.json')):
        uid = os.path.basename(f)[:-5]
        if any(q['unit'] == uid for q in QUESTIONS): units[uid] = json.load(open(f))
    paths = [BASE]
    for q in QUESTIONS:
        path, doc, pics = question_page(q, units[q['unit']])
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
        for _, _, src, name in pics: shutil.copy(src, os.path.join(pub, path.strip('/'), name))
        paths.append(path)
    b = ['<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › How and why</p>', '<header class="chero"><p class="eyebrow">How and why</p><h1>How and why: the questions children ask</h1>',
         '<p class="lead">Children ask big questions. Here are %d of them, answered plainly. Where scientists or traditions see it differently, you will see the different views side by side, and what nobody knows yet. Each answer leads to the lesson in DeepKids Gurukul that goes deeper.</p></header>' % len(QUESTIONS),
         '<ol class="qlist">' + ''.join(f'<li><a href="{BASE}{q["slug"]}/">{esc(q["q"])}</a></li>' for q in QUESTIONS) + '</ol>']
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'How and why: the questions children ask', 'description': HUB_DESC, 'url': SITE + BASE, 'inLanguage': 'en-IN',
         'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(QUESTIONS), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'name': q['q'], 'url': f'{SITE}{BASE}{q["slug"]}/'} for i, q in enumerate(QUESTIONS)]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Learn', 'item': SITE + '/learn/'},
            {'@type': 'ListItem', 'position': 3, 'name': 'How and why', 'item': SITE + BASE}]}]}, ensure_ascii=False).replace('</', '<\\/')
    share = (SITE + BASE + SUBJECT_PICTURE['sci'], 640, 640, 'Two children look closely at a seedling and a ladybird through a magnifying glass. A drawing made for DeepKids.')
    open(os.path.join(out, 'index.html'), 'w').write(page('How and why: the questions children ask · DeepKids Gurukul', HUB_DESC, BASE, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', '/?open=stream:why', share, body_class='mid'))
    return paths
