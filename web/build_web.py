"""Build the DeepKids website (web/public) from the same app the artifact runs.

    python3 web/build_web.py

Reads app/build/template.html (the app after all UI patches) and app/build/data.json (all content),
and writes web/public/: index.html, app.js, data.json and its parts, platform.js, sw.js, manifest, icons, _headers.
web/public/config.js is written once with empty values; fill it in (see web/SETUP.md) and it is never overwritten.
"""
import hashlib, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'app/build'))
from parts import split
WEB = os.path.join(ROOT, 'web')
PUB = os.path.join(WEB, 'public')
T = open(os.path.join(ROOT, 'app/build/template.html')).read()
DATA = open(os.path.join(ROOT, 'app/build/data.json')).read()

pre, script = T[:T.index('<script>')], T[T.index('<script>') + 8:T.rindex('</script>')]
cut = pre.index('</style>') + len('</style>')
head, body = pre[:cut], pre[cut:]
assert script.count('/*DATA*/ null') == 1
script = script.replace('/*DATA*/ null', 'window.DK_DATA')

# Wording that only makes sense inside claude.ai
WORDS = [
    ('Everything is saved privately to your claude.ai account', 'Everything is saved privately to your DeepKids account'),
    ('Files can be saved when DeepKids is open in claude.ai.', 'Files couldn\u2019t be saved just now. Check your connection and try again.'),
    ('Saving files works when DeepKids is open in claude.ai.', 'Saving files needs a connection.'),
    ('Live calendars work when DeepKids is open in claude.ai.', 'Linking Google Calendar is coming soon on the website. Use the reminder file or calendar import below for now.'),
    # Claude-powered features: without Plus (or with config ai:false) they say they're part of DeepKids Plus
    ("Creating topics needs Claude, which isn't available in this view.", 'Exploring new topics is part of DeepKids Plus.'),
    ("Sorting needs Claude, which isn't available in this view. Add things one by one below.", 'Sorting lists and photos is part of DeepKids Plus. Add things one by one below.'),
    ("Sorting needs Claude, which isn't available in this view.", 'Smart sorting is part of DeepKids Plus. Use Add by hand for now.'),
]
for a, b in WORDS:
    script = script.replace(a, b)
# The claude.ai frame owned the page title and viewport; the website sets them itself
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">', '')


# the welcome screen is drawn by script, so the same words also sit in the page as plain text for crawlers that don't run script
LANDING = open(os.path.join(WEB, 'src/landing.html')).read()
head = head.replace('<title>DeepKids Gurukul</title>', '<title>Homeschooling in India: Classes 1 to 5, NCERT, Cambridge, NIOS · DeepKids Gurukul</title>')

app_hash = hashlib.sha256(script.encode()).hexdigest()[:10]
data_hash = hashlib.sha256(DATA.encode()).hexdigest()[:10]
# the sign-in layer is cached by this number too, so a change to it must change the number
plat_hash = hashlib.sha256(open(os.path.join(WEB, 'src/platform.js'), 'rb').read()).hexdigest()[:4]
build = app_hash + data_hash[:4] + plat_hash

os.makedirs(os.path.join(PUB, 'icons'), exist_ok=True)
open(os.path.join(PUB, 'app.js'), 'w').write(script)
SCENES = open(os.path.join(ROOT, 'app/build/scenes.js')).read()  # the 3D scenes, fetched when one is first opened
scenes_hash = hashlib.sha256(SCENES.encode()).hexdigest()[:10]
open(os.path.join(PUB, 'scenes.js'), 'w').write(SCENES)
# The content goes out in parts (app/build/parts.py), so the app opens after a small download: data.json is the light list of
# everything, and data-<part>.json holds what the lessons of one class, the streams or the journeys have inside. Each file is
# asked for by its own version, so an update downloads only the files that changed
for f in os.listdir(PUB):
    if re.fullmatch(r'data-[\w-]+\.json', f): os.remove(os.path.join(PUB, f))
def put_json(name, d):
    s = json.dumps(d, separators=(',', ':'), ensure_ascii=False)
    assert len(s.encode()) < 25 << 20, f'{name} is over the 25 MB the site host allows'
    open(os.path.join(PUB, name), 'w').write(s)
    return hashlib.sha256(s.encode()).hexdigest()[:10]
_core, _parts = split(json.loads(DATA))
core_hash = put_json('data.json', _core)
part_hash = {n: put_json(f'data-{n}.json', d) for n, d in _parts.items()}
shutil.copy(os.path.join(WEB, 'src/platform.js'), os.path.join(PUB, 'platform.js'))
shutil.copy(os.path.join(ROOT, 'app/content/welcome.json'), os.path.join(PUB, 'welcome.json'))  # the sign-in page's slides: the same list the app uses
os.makedirs(os.path.join(PUB, 'show'), exist_ok=True)
shutil.copy(os.path.join(WEB, 'src/show.html'), os.path.join(PUB, 'show/index.html'))  # a showcase: photos a parent chose, opened by a private link (app/src/js/15-showcase.js)
os.makedirs(os.path.join(PUB, 'dashboard'), exist_ok=True)
shutil.copy(os.path.join(WEB, 'src/dashboard.html'), os.path.join(PUB, 'dashboard/index.html'))  # the founder's numbers (supabase/dashboard.sql decides who may see them)
shutil.copy(os.path.join(WEB, 'src/about.html'), os.path.join(PUB, 'about.html'))  # a public page that says what the app is, for search engines and people
shutil.copy(os.path.join(WEB, 'src/faq.html'), os.path.join(PUB, 'faq.html'))  # the questions parents ask, answered in plain text
shutil.copy(os.path.join(WEB, 'src/404.html'), os.path.join(PUB, '404.html'))  # a real 'not found' page: without one the host answers every unknown address with the app's home page
shutil.copy(os.path.join(WEB, 'src/llms.txt'), os.path.join(PUB, 'llms.txt'))  # a plain summary of the site for AI tools
shutil.copy(os.path.join(WEB, 'src/consent.js'), os.path.join(PUB, 'consent.js'))  # the cookie choice, loaded before the Google tag
shutil.copy(os.path.join(WEB, 'src/privacy.html'), os.path.join(PUB, 'privacy.html'))  # linked from Google sign-in's consent screen
shutil.copy(os.path.join(WEB, 'src/terms.html'), os.path.join(PUB, 'terms.html'))  # the rules for using the app, linked beside the privacy page
# lesson media (explainer videos) are served as files next to the app
MED = os.path.join(os.path.dirname(WEB), 'app', 'content', 'media')
# The site host allows 20,000 files, and the unit pictures are over 21,000. So the pictures (media/img/<unit>/<name>) are
# not copied one by one: each unit's pictures are joined into one pack file (media/pack/<unit>.bin) with a small
# index (media/pack/<unit>.json, name -> [start, length]). The service worker (src/sw.js) answers a request for
# media/img/<unit>/<name> by reading that picture's bytes out of the pack, so the app's picture links do not change.
shutil.rmtree(os.path.join(PUB, 'media', 'img'), ignore_errors=True)
if os.path.isdir(MED): shutil.copytree(MED, os.path.join(PUB, 'media'), dirs_exist_ok=True, ignore=shutil.ignore_patterns('img'))
PACK = os.path.join(PUB, 'media', 'pack')
shutil.rmtree(PACK, ignore_errors=True)
os.makedirs(PACK)
for unit in sorted(os.listdir(os.path.join(MED, 'img'))):
    src = os.path.join(MED, 'img', unit)
    if not os.path.isdir(src): continue
    index, pos = {}, 0
    with open(os.path.join(PACK, unit + '.bin'), 'wb') as out:
        for name in sorted(os.listdir(src)):
            data = open(os.path.join(src, name), 'rb').read()
            index[name] = [pos, len(data)]
            out.write(data)
            pos += len(data)
    open(os.path.join(PACK, unit + '.json'), 'w').write(json.dumps(index, separators=(',', ':')))
# subtopic units load one file each when opened
UNITS = os.path.join(os.path.dirname(WEB), 'app', 'units')
shutil.rmtree(os.path.join(PUB, 'units'), ignore_errors=True)
if os.path.isdir(UNITS): shutil.copytree(UNITS, os.path.join(PUB, 'units'))
open(os.path.join(PUB, 'sw.js'), 'w').write(open(os.path.join(WEB, 'src/sw.js')).read().replace('__BUILD__', build))

cfg = os.path.join(PUB, 'config.js')
if not os.path.exists(cfg):
    open(cfg, 'w').write('''/* Fill these in from Supabase: Project Settings -> API (see web/SETUP.md). The anon key is meant to be public. */
window.DK_CONFIG = {
  supabaseUrl: "",       // e.g. https://abcdefghijkl.supabase.co
  supabaseAnonKey: "",   // the "anon" / "publishable" key
  googleClientId: "",    // Google Cloud OAuth client id: sign-in then says "DeepKids", not the Supabase address
  functionsUrl: "",      // leave empty to use <supabaseUrl>/functions/v1/claude
  ai: "plus"             // false = Claude off; "plus" = only families with DeepKids Plus; true = everyone
};
''')

FIRSTWELCOME = json.load(open(os.path.join(ROOT, 'app/content/welcome.json')))[0][0]  # the first welcome picture is fetched while the page loads
index = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FFF6EC">
<meta name="description" content="Homeschooling in India, Classes 1 to 5: a daily plan, lessons and free printable worksheets for children aged 6 to 10. NCERT, Cambridge and NIOS. Free for the first week.">
<link rel="canonical" href="https://app.deepkids.in/">
<link rel="preload" as="image" href="/media/ui/{FIRSTWELCOME}.jpg">
<link rel="preload" as="fetch" href="/welcome.json" crossorigin>
<meta property="og:type" content="website">
<meta property="og:site_name" content="DeepKids Gurukul">
<meta property="og:title" content="DeepKids Gurukul: the homeschooling app for Indian families">
<meta property="og:description" content="A planner and lesson guide for children aged 6 to 10: NCERT, Cambridge and NIOS, and the DeepKids track.">
<meta property="og:url" content="https://app.deepkids.in/">
<meta property="og:image" content="https://app.deepkids.in/icons/icon-512.png">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"DeepKids Gurukul","alternateName":["Deep Kids Gurukul","Deepkids Gurukul","Deep Kids"],"url":"https://app.deepkids.in/","description":"A homeschooling app for Indian families with children aged 6 to 10: a daily plan, lessons and activities for NCERT, Cambridge and NIOS, and the DeepKids topic track.","applicationCategory":"EducationalApplication","operatingSystem":"Any (web browser)","inLanguage":"en-IN","publisher":{{"@type":"Organization","name":"DeepKids","url":"https://www.deepkids.in/"}}}}</script>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" href="/icons/favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="/icons/favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="/icons/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/icons/icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="DeepKids Gurukul">
<script src="/consent.js"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","G-GYJLZ0FVJE",{{allow_google_signals:false,allow_ad_personalization_signals:false}})</script>
{head}
<style>html,body{{margin:0;background:var(--bg,#FFF6EC)}}#dkLoading{{position:fixed;inset:0;height:100dvh;z-index:100000;display:grid;place-items:center;font:600 18px system-ui,sans-serif;color:#1F2440;background:#FCFCF8}}#dkLoading .dkwait{{text-align:center;width:max-content;max-width:90vw}}#dkLoading .dkwait i{{display:block;box-sizing:border-box;width:56px;height:56px;margin:0 auto 18px;padding:0;border-radius:50%;background:radial-gradient(circle at 35% 35%,#FFD27A,#E5503A);animation:dkpulse 1.2s ease-in-out infinite}}#dkLoading .dkwait p{{margin:0;padding:0;font:600 18px/1.4 system-ui,sans-serif;color:#1F2440;animation:dkfade 1.2s ease-in-out infinite alternate}}@keyframes dkpulse{{0%,100%{{transform:scale(.82);opacity:.7}}50%{{transform:scale(1.08);opacity:1}}}}@keyframes dkfade{{from{{opacity:.55}}to{{opacity:1}}}}@media(prefers-reduced-motion:reduce){{#dkLoading .dkwait i,#dkLoading .dkwait p{{animation:none}}}}</style>
</head>
<body>
<div id="dkLoading"><div class="dkwait"><i></i><p>DeepKids Gurukul is opening…</p></div></div>
{LANDING}
{body}
<script>window.DK_BUILD="{build}";window.DK_APPV="{app_hash}";window.DK_DATAV="{core_hash}";window.DK_PARTS={json.dumps(part_hash, separators=(",", ":"))};window.DK_SCENES="/scenes.js?v={scenes_hash}"</script>
<script src="/config.js?v={build}"></script>
<script src="/vendor/supabase-2.118.0.js"></script>
<script src="/platform.js?v={build}"></script>
</body>
</html>
'''
open(os.path.join(PUB, 'index.html'), 'w').write(index)

manifest = {
    "name": "DeepKids Gurukul", "short_name": "DK Gurukul",
    "description": "THE homeschooling app for Indian families, ages 6 to 10.",
    "start_url": "/", "scope": "/", "display": "standalone", "orientation": "portrait",
    "background_color": "#FFF6EC", "theme_color": "#FFF6EC",
    "icons": [
        {"src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "/icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
open(os.path.join(PUB, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: https://app.deepkids.in/sitemap.xml\n')
# a public preview page for every unit (web/unit_pages.py) and a hub at /learn/, then the 50 how-and-why question pages (web/howandwhy_pages.py) and the interest lens pages (web/lens_pages.py), then the streams, research papers and trivia (web/more_pages.py); all of them go in the sitemap
sys.path.insert(0, WEB)
import unit_pages, howandwhy_pages, lens_pages, printables_pages, curriculum_pages, seo_pages, books_pages, more_pages
SITEMAP = ['/', '/about', '/faq', '/privacy', '/terms'] + unit_pages.build(PUB) + curriculum_pages.build(PUB) + seo_pages.build(PUB) + books_pages.build(PUB) + howandwhy_pages.build(PUB) + lens_pages.build(PUB) + more_pages.build(PUB) + printables_pages.build(PUB)
open(os.path.join(PUB, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>https://app.deepkids.in{u}</loc></url>' for u in SITEMAP) + '</urlset>\n')
open(os.path.join(PUB, 'manifest.webmanifest'), 'w').write(json.dumps(manifest, indent=1))

# Icons: every icon, the tab icon included, shows all of IAm (iam.webp, seated with the book), centred with room
# round it so the phone's rounded mask never cuts him
from PIL import Image
_full = Image.open(os.path.join(ROOT, 'app', 'content', 'media', 'ui', 'iam.webp')).convert('RGBA')
def _tile(size, fit, background):
    t = Image.new('RGBA', (size, size), background)
    k = fit * size / max(_full.size)
    f = _full.resize((round(_full.width * k), round(_full.height * k)), Image.LANCZOS)
    t.alpha_composite(f, ((size - f.width) // 2, (size - f.height) // 2))
    return t
for size, name in ((192, 'icon-192.png'), (512, 'icon-512.png')):
    _tile(size, 0.86, (255, 255, 255, 0)).save(os.path.join(PUB, 'icons', name))
_tile(512, 0.68, (255, 246, 236, 255)).save(os.path.join(PUB, 'icons', 'maskable-512.png'))
for size in (32, 48):
    _tile(size, 1.0, (255, 255, 255, 0)).save(os.path.join(PUB, 'icons', f'favicon-{size}.png'))

open(os.path.join(PUB, '_redirects'), 'w').write(''.join(f'/{w}{end} /{w}-in-india/ 301\n' for w in ('homeschooling', 'unschooling') for end in ('', '/')))  # the short address people try
open(os.path.join(PUB, '_headers'), 'w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(self), microphone=(self), geolocation=()
  X-Frame-Options: DENY
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://checkout.razorpay.com https://accounts.google.com https://www.googletagmanager.com https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline' https://accounts.google.com; font-src 'self' data:; img-src 'self' data: blob: https:; media-src 'self' data: blob: https:; connect-src 'self' https://wtvsnnlpksicwhcrmkkd.supabase.co wss://wtvsnnlpksicwhcrmkkd.supabase.co https://api.razorpay.com https://lumberjack.razorpay.com https://accounts.google.com https://cdn.jsdelivr.net https://openlibrary.org https://formsubmit.co https://www.googletagmanager.com https://*.google-analytics.com https://*.analytics.google.com https://analytics.google.com https://stats.g.doubleclick.net https://www.google.com https://cloudflareinsights.com; frame-src https://www.youtube-nocookie.com https://www.youtube.com https://sketchfab.com https://api.razorpay.com https://checkout.razorpay.com https://accounts.google.com; worker-src 'self' blob:; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self' https://formsubmit.co; frame-ancestors 'none'

/show/*
  X-Robots-Tag: noindex, nofollow
  Referrer-Policy: no-referrer
  Cache-Control: no-cache

/dashboard/*
  X-Robots-Tag: noindex, nofollow
  Cache-Control: no-cache

/index.html
  Cache-Control: no-cache
/
  Cache-Control: no-cache
/sw.js
  Cache-Control: no-cache
/config.js
  Cache-Control: no-cache
/media/ui/*
  Cache-Control: public, max-age=86400
/media/fonts/*
  Cache-Control: public, max-age=31536000
/welcome.json
  Cache-Control: public, max-age=3600
/app.js
  Cache-Control: public, max-age=31536000, immutable
/scenes.js
  Cache-Control: public, max-age=31536000, immutable
/data*.json
  Cache-Control: public, max-age=31536000, immutable
/platform.js
  Cache-Control: public, max-age=31536000, immutable
/vendor/*
  Cache-Control: public, max-age=31536000, immutable
''')
print('built web/public', build, f'app.js {len(script)//1024} KB, data.json {len(DATA)//1024} KB')
