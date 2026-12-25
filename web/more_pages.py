"""The public pages behind the app's Share buttons that no other file writes:
/learn/streams/ (every stream), /learn/streams/<stream>/ and /learn/streams/<stream>/<thing to make>/,
/learn/research/ and /learn/research/<paper>/, /learn/trivia/ and /learn/trivia/<pack>/.

Each is a free taste (the first steps, the first cards, three questions) with a button that opens the whole of it in the
app: /?open=<key>, kept by web/src/platform.js and read by app/src/js/12-share.js, which also builds these addresses.
Called by web/build_web.py after howandwhy_pages.build, whose subject picture the hubs use.
"""
import json, os, re
from PIL import Image
from unit_pages import ROOT, SITE, esc, slug, cut, page
from lens_pages import DATA, ld, crumb_ld, SHARE

MEDIA = os.path.join(ROOT, 'app', 'content')

def streams():
    """The name and the line about each stream, from the app's own list (STREAMS in 12-stream.js), in its order"""
    js = open(os.path.join(ROOT, 'app/src/js/12-stream.js')).read()
    block = js[js.index('const STREAMS = ['):]
    found = re.findall(r'\{\s*k: "(\w+)",\s*name: "([^"]*)",\s*about:\s*"([^"]*)",?\s*\}', block[:block.index('\n];')])
    assert {k for k, _, _ in found} == set(DATA['stream']), 'STREAMS in 12-stream.js could not be read'
    return found

def media(src, alt):
    """(absolute url, width, height, alt) of a picture in app/content"""
    w, h = Image.open(os.path.join(MEDIA, src)).size
    return f'{SITE}/{src}', w, h, alt

def cover(b):
    return media(f'media/stream/{b["id"]}.jpg', f'Drawing: {b["name"]}')

def figure(pic, credit=''):
    url, w, h, alt = pic
    return (f'<figure class="fig"><img class="hero" src="{url[len(SITE):]}" alt="{esc(alt)}" width="{w}" height="{h}" fetchpriority="high">'
            + (f'<figcaption class="note">Picture: {esc(credit)}</figcaption>' if credit else '') + '</figure>')

def head(crumbs, eyebrow, h1, lead):
    trail = ' › '.join(f'<a href="{u}">{esc(n)}</a>' for n, u in crumbs[:-1])
    return (f'<p class="crumbs">{trail} › {esc(crumbs[-1][0])}</p>'
            f'<header class="chero"><p class="eyebrow">{esc(eyebrow)}</p><h1>{esc(h1)}</h1><p class="lead">{esc(lead)}</p></header>')

def cta(title, text, key, button):
    return f'<div class="cta"><h2>{esc(title)}</h2><p>{esc(text)}</p><a class="btn" href="/?open={key}">{esc(button)}</a></div>'

def links(title, rows):
    return f'<section class="levels"><h2>{esc(title)}</h2>' + ''.join(f'<a href="{u}">{esc(n)}</a>' for n, u in rows) + '</section>'

def write(pub, path, title, desc, body, crumbs, kind, key, pic):
    """One page: kind is its schema.org type, key what "Open the app" opens"""
    desc = cut(desc, 150)
    graph = [{'@type': kind, 'name': crumbs[-1][0], 'description': desc, 'url': SITE + path, 'inLanguage': 'en-IN', 'image': pic[0],
              'provider': {'@type': 'Organization', 'name': 'DeepKids', 'url': 'https://www.deepkids.in/'}}, crumb_ld(crumbs)]
    d = os.path.join(pub, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    title += ' · DeepKids' if len(title) <= 49 else ''
    open(os.path.join(d, 'index.html'), 'w').write(page(title, desc, path, '\n'.join(body), ld(graph), f'/?open={key}' if key else '/', pic, body_class='mid'))
    return path

LEARN = [('Home', '/'), ('Learn', '/learn/')]

def stream_pages(pub):
    base, S = '/learn/streams/', streams()
    hub = LEARN + [('Streams', base)]
    lead = 'Things to make and do by hand, apart from lessons: fold, build, cook, draw, map, code on paper. Each has five levels, and most need only what is already at home.'
    yield write(pub, base, 'Streams: things to make and do by hand', lead,
                [head(hub, 'Streams', 'Things to make and do by hand', lead),
                 '<ol class="qlist">' + ''.join(f'<li><a href="{base}{k}/">{esc(n)}</a>: {esc(about)}</li>' for k, n, about in S) + '</ol>'],
                hub, 'CollectionPage', '', cover(DATA['stream'][S[0][0]][0]))
    for k, name, about in S:
        path, builds = f'{base}{k}/', DATA['stream'][k]
        crumbs = hub + [(name, path)]
        rows = ''.join(f'<li><a href="{path}{b["id"]}/">{esc(b["name"])}</a> <span class="note">Level {b["level"]}</span></li>' for b in sorted(builds, key=lambda b: b['level']))
        yield write(pub, path, f'{name}: {len(builds)} things to make and do', about,
                    [head(crumbs, 'Stream', name, about), figure(cover(builds[0])), f'<section><h2>What is in it</h2><ul class="pts">{rows}</ul></section>',
                     cta(f'Do {name} in DeepKids Gurukul', 'Every step has its own picture. Free for the first week.', f'stream:{k}', 'Open this stream in the app'),
                     links('More streams', [(n, f'{base}{o}/') for o, n, _ in S if o != k])],
                    crumbs, 'CollectionPage', f'stream:{k}', cover(builds[0]))
        for b in builds:
            yield build_page(pub, path, crumbs, name, b, builds)

def build_page(pub, base, crumbs, stream, b, builds):
    path, n = f'{base}{b["id"]}/', len(b['steps'])
    crumbs = crumbs + [(b['name'], path)]
    first = min(2, n - 1)  # the taste: never every step
    body = [head(crumbs, f'{stream} · Level {b["level"]}', b['name'], b['about']), figure(cover(b)),
            f'<section><h2>What you need</h2><p>{esc(b["need"])}</p></section>' if b.get('need') else '',
            f'<section><h2>The idea</h2><p>{esc(b["idea"])}</p></section>' if b.get('idea') else '',
            '<section><h2>How it starts</h2><ol class="pts">' + ''.join(f'<li>{esc(s["t"])}</li>' for s in b['steps'][:first]) + '</ol>'
            f'<p class="more">{n - first} more step{"" if n - first == 1 else "s"}, each with its picture, in the app</p></section>']
    behind = [x.get('t') or x['who'] for x in b.get('behind') or []]
    if behind: body.append('<section><h2>What is behind it</h2><ul class="pts">' + ''.join(f'<li>{esc(t)}</li>' for t in behind) + '</ul><p class="more">Each is explained in the app</p></section>')
    body += [cta('Do the whole thing in DeepKids Gurukul', 'Every step has its own picture. Free for the first week.', f'make:{b["id"]}', 'Open it in the app'),
             links(f'More from {stream}', [(o['name'], f'{base}{o["id"]}/') for o in builds if o is not b])]
    title = f'{b["name"]} ({stream})'
    return write(pub, path, title if len(title) <= 80 else b['name'], b['about'], body, crumbs, 'LearningResource', f'make:{b["id"]}', cover(b))

def paper_pages(pub):
    base, P = '/learn/research/', DATA['research']
    hub = LEARN + [('Research papers', base)]
    lead = 'Real research papers, retold in plain words: the question, who found out, how, and what they found.'
    yield write(pub, base, 'Research papers for children', lead,
                [head(hub, 'Research papers made easy', 'What scientists found out', lead),
                 '<ol class="qlist">' + ''.join(f'<li><a href="{base}{p["id"]}/">{esc(p["title"])}</a></li>' for p in P) + '</ol>'],
                hub, 'CollectionPage', '', media(P[0]['cover']['src'], P[0]['cover'].get('alt') or P[0]['title']))
    for i, p in enumerate(P):
        path, src = f'{base}{p["id"]}/', p['source']
        crumbs = hub + [(p['title'], path)]
        pic = media(p['cover']['src'], p['cover'].get('alt') or p['title'])
        cards = [c for c in p['cards'] if c.get('b')][:2]
        lic = f' ({src["license"]})' if src.get('license') else ''
        by = f', by {src["authors"]}' if src.get('authors') else ''
        orig = p.get('original')
        body = [head(crumbs, f'{src["name"]} · {p.get("year") or src["year"]}', p['title'], p['blurb']), figure(pic, p['cover']['credit'])]
        body += [f'<section><h2>{esc(c["t"])}</h2><p>{esc(c["b"])}</p></section>' for c in cards]
        body += [f'<p class="more">{len(p["cards"]) - len(cards)} more cards in the app: how they found out, and what they found</p>',
                 f'<p class="note">Retold by DeepKids from <a href="{esc(src["url"])}" rel="noopener">{esc(src.get("title") or src["name"])}</a>{esc(by)}, {esc(src["name"])}{esc(lic)}.'
                 + (f' The scientists’ own paper: <a href="{esc(orig["url"])}" rel="noopener">{esc(orig["title"])}</a>.' if orig else '') + '</p>',
                 cta('Read the whole paper together', f'About {p.get("mins", 6)} minutes. Free for the first week.', f'paper:{p["id"]}', 'Open it in the app'),
                 links('More papers', [(P[(i + j) % len(P)]['title'], f'{base}{P[(i + j) % len(P)]["id"]}/') for j in (1, 2, 3)] + [('All the papers', base)])]
        yield write(pub, path, p['title'], p['blurb'], body, crumbs, 'LearningResource', f'paper:{p["id"]}', pic)

def trivia_pages(pub):
    base, T = '/learn/trivia/', DATA['trivia']
    hub = LEARN + [('Trivia', base)]
    lead = 'Ten quick questions on animals, plants, space, atoms and more. Each answer says why, and leads to its lesson.'
    yield write(pub, base, 'Science and maths trivia for children', lead,
                [head(hub, 'Trivia', 'Trivia for curious children', lead),
                 '<ol class="qlist">' + ''.join(f'<li><a href="{base}{P["k"]}/">{esc(P["name"])}</a>: {esc(P["about"])}</li>' for P in T) + '</ol>'],
                hub, 'CollectionPage', 'stream:trivia', SHARE)
    for P in T:
        path = f'{base}{P["k"]}/'
        crumbs = hub + [(P['name'], path)]
        body = [head(crumbs, 'Trivia', P['name'], P['about']), '<section><h2>Three to try</h2>']
        for uid, q, opts, a, why in [L[0] for L in P['levels'].values()][:3]:
            body.append(f'<div class="card"><h3>{esc(q)}</h3><ul class="pts">' + ''.join(f'<li>{esc(o)}</li>' for o in opts) + '</ul>'
                        f'<details><summary>See the answer</summary><p><b>{esc(opts[a])}</b>. {esc(why)}</p><p class="note">From the lesson <a href="/learn/{slug(uid)}/">{esc(DATA["units"][uid]["title"])}</a></p></details></div>')
        total = sum(len(L) for L in P['levels'].values())
        body += ['</section>', cta(f'Play {P["name"].lower()}', f'{total} questions over five levels, ten a round. Free for the first week.', f'triv:{P["k"]}', 'Play it in the app'),
                 links('More trivia', [(o['name'], f'{base}{o["k"]}/') for o in T if o is not P])]
        yield write(pub, path, f'{P["name"]} for children', f'{P["about"]} {total} questions for children aged 6 to 10, each with its answer and why.', body, crumbs, 'LearningResource', f'triv:{P["k"]}', SHARE)

def build(pub):
    """Write all of these. Returns the page paths, for the sitemap."""
    return [*stream_pages(pub), *paper_pages(pub), *trivia_pages(pub)]
