"""The "Learn through" pages: /learn/through/ (every interest lens) and /learn/through/<interest>/ (one page each).

A lens is a list of things a child notices in something they love, such as badminton or cooking, each with the lesson
that explains it. Those of app/content/lenses.json also say why it happens and give something to try; the rest are made
from the journeys, one question from each session. Called by web/build_web.py
after howandwhy_pages.build, whose subject picture the share image uses.
"""
import json, os
from unit_pages import ROOT, SITE, esc, slug, cut, page

BASE = '/learn/through/'
DATA = json.load(open(os.path.join(ROOT, 'app', 'build', 'data.json')))
LENSES = DATA['lenses']
HUB_TITLE = 'Learn through what your child loves'
HUB_DESC = 'Badminton, cricket, stitching, cooking, music, pets: what a child notices in each, why it happens, something to try, and the science or maths lesson behind it.'
SHARE = (SITE + '/learn/howandwhy/subj-sci.jpg', 640, 640, 'Two children look closely at a seedling and a ladybird through a magnifying glass. A drawing made for DeepKids.')

def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>'

def crumb_ld(crumbs):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(crumbs)]}

def lesson(prefix, titles):
    """The middle level of the lessons a moment leads to: (unit id, title)"""
    ids = sorted(i for i in titles if i.startswith(prefix + '.L'))
    return ids[len(ids) // 2], titles[ids[len(ids) // 2]]

def lens_page(L, titles):
    path = f'{BASE}{L["k"]}/'
    low = L['name'].lower()
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="{BASE}">Learn through</a> › {esc(L["name"])}</p>',
         f'<header class="chero"><p class="eyebrow">Learn through an interest</p><h1>Science and maths through {esc(low)}</h1><p class="lead">{esc(L["about"])}</p></header>']
    for m in L['moments']:
        uid, title = lesson(m['unit'], titles)
        b.append(f'<section><h2>{esc(m["t"])}</h2><p>{esc((m["see"] + " " + m["why"]).strip())}</p>' + (f'<p><b>Try:</b> {esc(m["try"])}</p>' if m['try'] else '') +
                 f'<p class="note">The lesson that explains it: <a href="/learn/{slug(uid)}/">{esc(title)}</a></p></section>')
    b.append(f'<div class="cta"><h2>Does your child love {esc(low)}?</h2><p>Add it as an interest in DeepKids Gurukul. Each of these lessons then opens with the thing your child already knows from {esc(low)}.</p>'
             f'<a class="btn" href="/?open=lens:{L["k"]}">Try the app free for a week</a></div>')
    b.append('<section class="levels"><h2>Learn through something else</h2>' + ''.join(f'<a href="{BASE}{o["k"]}/">{esc(o["name"])}</a>' for o in LENSES if o is not L) + '</section>')
    crumbs = [('Home', '/'), ('Learn', '/learn/'), ('Learn through', BASE), (L['name'], path)]
    graph = [{'@type': 'Article', 'headline': f'Science and maths through {low}', 'description': L['about'], 'url': SITE + path, 'inLanguage': 'en-IN', 'image': SHARE[0],
              'author': {'@type': 'Organization', 'name': 'DeepKids'}, 'isPartOf': {'@type': 'CollectionPage', 'name': HUB_TITLE, 'url': SITE + BASE}}, crumb_ld(crumbs)]
    return path, page(f'Science and maths through {low} · DeepKids', cut(L['about'], 150), path, '\n'.join(b), ld(graph), f'/?open=lens:{L["k"]}', SHARE, body_class='mid')

def build(pub):
    """Write web/public/learn/through/. Returns the page paths, for the sitemap."""
    titles = {i: u['title'] for i, u in DATA['units'].items()}
    paths = [BASE]
    for L in LENSES:
        path, doc = lens_page(L, titles)
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
        paths.append(path)
    b = ['<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Learn through</p>',
         f'<header class="chero"><p class="eyebrow">Learn through an interest</p><h1>{HUB_TITLE}</h1>',
         '<p class="lead">A child who loves badminton already knows a lot of physics. They have seen a shuttle slow down in the air, and they have felt strings push back. Each page here starts from what a child notices, says why it happens, gives something to try, and leads to the lesson that goes deeper.</p></header>',
         '<ol class="qlist">' + ''.join(f'<li><a href="{BASE}{L["k"]}/">{esc(L["name"])}</a>: {esc(L["moments"][0]["t"])}; {esc(L["moments"][1]["t"])}; and {len(L["moments"]) - 2} more</li>' for L in LENSES) + '</ol>']
    graph = [{'@type': 'CollectionPage', 'name': HUB_TITLE, 'description': HUB_DESC, 'url': SITE + BASE, 'inLanguage': 'en-IN',
              'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'},
              'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(LENSES), 'itemListElement': [
                  {'@type': 'ListItem', 'position': i + 1, 'name': L['name'], 'url': f'{SITE}{BASE}{L["k"]}/'} for i, L in enumerate(LENSES)]}},
             crumb_ld([('Home', '/'), ('Learn', '/learn/'), ('Learn through', BASE)])]
    out = os.path.join(pub, BASE.strip('/'))
    open(os.path.join(out, 'index.html'), 'w').write(page(HUB_TITLE + ' · DeepKids Gurukul', HUB_DESC, BASE, '\n'.join(b), ld(graph), '/?open=stream:lens', SHARE, body_class='mid'))
    return paths
