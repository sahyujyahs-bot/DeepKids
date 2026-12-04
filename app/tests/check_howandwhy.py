"""Checks the 50 How and why pages and the hub in web/public: tags, JSON-LD, sitemap and that every internal link resolves.
    python3 app/tests/check_howandwhy.py"""
import json, os, re, sys
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'web', 'public')
HW = os.path.join(PUB, 'learn', 'howandwhy')
sitemap = open(os.path.join(PUB, 'sitemap.xml')).read()
bad = []
dirs = [d for d in sorted(os.listdir(HW)) if os.path.isdir(os.path.join(HW, d))]
if len(dirs) != 50: bad.append(f'{len(dirs)} question pages, expected 50')
def resolves(href):
    p = href.split('#')[0].split('?')[0]
    if not p or p.startswith(('http', 'mailto')): return True
    f = os.path.join(PUB, p.lstrip('/'))
    return os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))
for d in [''] + dirs:
    path = f'/learn/howandwhy/{d}/' if d else '/learn/howandwhy/'
    h = open(os.path.join(HW, d, 'index.html')).read()
    def need(ok, what):
        if not ok: bad.append(f'{path}: {what}')
    t = re.search(r'<title>(.+?)</title>', h)
    need(t, 'title'); need(re.search(r'<meta name="description" content="[^"]{60,170}"', h), 'description (60-170 chars)')
    need(f'<link rel="canonical" href="https://app.deepkids.in{path}">' in h, 'canonical')
    need('<html lang="en-IN">' in h, 'lang')
    for tag in ('og:title', 'og:description', 'og:url', 'og:image', 'twitter:title', 'twitter:description', 'twitter:image', 'twitter:card'):
        need(re.search(rf'<meta (property|name)="{tag}" content="[^"]+"', h), tag)
    need(h.count('<h1>') == 1, 'one h1')
    need(f'<loc>https://app.deepkids.in{path}</loc>' in sitemap, 'in sitemap')
    lds = re.findall(r'<script type="application/ld\+json">(.+?)</script>', h, re.S)
    need(len(lds) == 1, 'one JSON-LD')
    types = []
    for l in lds:
        try: types += [x['@type'] for x in json.loads(l)['@graph']]
        except Exception as e: bad.append(f'{path}: JSON-LD invalid {e}')
    need('BreadcrumbList' in types and ('FAQPage' in types or 'CollectionPage' in types), f'JSON-LD types {types}')
    if d:
        need(re.search(r'href="/\?unit=[^"]+">Try the full unit free for a week', h), 'app button')
        need(re.search(r'href="/learn/[a-z0-9-]+/">Read the lesson preview', h), 'link to unit preview')
        need(len(re.findall(r'href="/learn/howandwhy/[a-z0-9-]+/">', h)) >= 2, '2-3 neighbours')
    for href in re.findall(r'(?:href|src)="([^"]+)"', h):
        need(resolves(href), f'broken link {href}')
    if t and d: need(len(t.group(1)) < 85, 'title too long')
print('\n'.join(bad) or f'OK: hub + {len(dirs)} question pages')
sys.exit(1 if bad else 0)
