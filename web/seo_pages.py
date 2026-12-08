"""Search landing pages for how parents look for homeschooling in India: the guide /homeschooling-in-india/, one page for each
class, /homeschooling-class-<n>-india/, and one for each age, /homeschooling-age-<n>-india/.

Every class and age page is filled from the real lessons at that class (their summaries, activities and experiments), so no
two pages share their body. Called by web/build_web.py after curriculum_pages.build.
"""
import json, os
from unit_pages import SITE, esc, slug, cut, page
from curriculum_pages import load, covers, hub_path, CLASSES

GUIDE = '/homeschooling-in-india/'
ages = {c: c + 5 for c in CLASSES}            # the age a child usually is when they start the class
class_path = lambda c: f'/homeschooling-class-{c}-india/'
age_path = lambda a: f'/homeschooling-age-{a}-india/'
AGES = tuple(ages.values())
an = lambda a: 'an' if a == 8 else 'a'
short = lambda ts: '; '.join(ts[:8]) + (f' and {len(ts) - 8} more' if len(ts) > 8 else '')

GUIDE_FAQ = [
    ('Is homeschooling allowed in India?', 'Indian law does not name homeschooling. The Right to Education Act, 2009 does not mention it, and states and courts have taken different positions, so check what applies in your state and speak to local homeschooling families. Many families register their child with NIOS, the National Institute of Open Schooling, so the child has a recognised board record.'),
    ('Which board can a homeschooled child follow?', 'Families follow NCERT textbooks at home, take NIOS open schooling, or prepare for Cambridge exams through a registered exam centre. NIOS has Open Basic Education levels that match about Class 3, Class 5 and Class 8, and then Class 10 and Class 12 exams.'),
    ('At what age can we start?', 'Any age. In India children usually start Class 1 at about 6, and DeepKids Gurukul is made for ages 6 to 10, Class 1 to Class 5. A child can work a class ahead in one idea and a class behind in another.'),
    ('How many hours a day does homeschooling take?', 'Far fewer than a school day, because there is no waiting, roll call or travel. For ages 6 to 10 many families spend about two to three hours of lessons and then play, reading, cooking, sport and art. The DeepKids plan sets a short day you can stretch or shrink.'),
    ('Do we need to buy textbooks?', 'No. The DeepKids track is a full curriculum with a plan for each day and a guide for the parent. If you follow NCERT, Cambridge or NIOS, each topic shows which chapters it covers.'),
    ('How will my child get a record for later admission?', 'The app keeps a transcript of everything learned and home test scores. For a recognised certificate, many families enrol with NIOS, which issues board certificates.'),
]

def lesson_rows(by_class, c, n=6):
    us = sorted((u for t in by_class[c].values() for u in t), key=lambda u: u['id'])
    step = max(1, len(us) // n)
    return us[::step][:n]

def lesson_list(us):
    return '<ul class="pts">' + ''.join(
        f'<li><a href="/learn/{slug(u["id"])}/"><b>{esc(u["title"])}</b></a>' + (f' &mdash; {esc(cut(u["summary"]["text"], 170))}' if (u.get("summary") or {}).get("text") else '') + '</li>' for u in us) + '</ul>'

def try_this(by_class, c):
    """One activity and one experiment, with time and materials, from lessons at this class"""
    out = []
    for key, label in (('activities', 'An activity'), ('experiments', 'An experiment')):
        for u in sorted((u for t in by_class[c].values() for u in t), key=lambda u: u['id'])[::-1]:
            items = u.get(key) or []
            if items and items[0].get('materials'):
                it = items[0]
                mats = '; '.join(m['item'] for m in it['materials'][:4])
                out.append(f'<div class="card"><p class="eyebrow">{label} from <a href="/learn/{slug(u["id"])}/">{esc(u["title"])}</a></p><h3>{esc(it["title"])}</h3>'
                           f'<p class="note">About {it.get("mins", 20)} minutes. You will need: {esc(mats)}</p></div>')
                break
    return '<section><h2>Two things to try this week</h2>' + ''.join(out) + '</section>' if out else ''

def day_section(c):
    return (f'<section><h2>What a Class {c} homeschool day can look like</h2><ul class="pts">'
            '<li><b>A short lesson with you</b>: a story, a question to wonder about, then an activity or experiment.</li>'
            '<li><b>Something on paper</b>: a worksheet or a few lines in a notebook, with answers at the back for you.</li>'
            '<li><b>The rest of the day is life</b>: reading, cooking, sport, art and games all count, and the app records them.</li></ul></section>')

def faq_block(faq):
    return '<section><h2>Questions parents ask</h2>' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq) + '</section>'

def ld_for(title, desc, path, faq, crumbs):
    return json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', 'name': title, 'description': desc, 'url': SITE + path, 'inLanguage': 'en-IN', 'isPartOf': {'@type': 'WebSite', 'name': 'DeepKids Gurukul', 'url': SITE + '/'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(crumbs)]}]},
        ensure_ascii=False).replace('</', '<\\/')

def cta():
    return '<div class="cta"><h2>Start with a plan for every day</h2><p>Try DeepKids Gurukul free for a week: lessons, worksheets and a guide for the parent.</p><a class="btn" href="/">Open the app</a></div>'

def class_age_links(current_class=None, current_age=None):
    return ('<section class="levels"><h2>Homeschooling by class and by age</h2>'
            + ''.join(f'<a href="{class_path(c)}">Homeschooling Class {c} in India</a>' for c in CLASSES if c != current_class)
            + ''.join(f'<a href="{age_path(a)}">Homeschooling {an(a)} {a} year old in India</a>' for a in AGES if a != current_age)
            + f'<a href="{GUIDE}">Homeschooling in India: the guide</a></section>')

def class_page(c, by_class, plan):
    a = ages[c]
    path = class_path(c)
    n = sum(len(us) for us in by_class[c].values())
    topics = [r['title'] for r in plan[str(c)]]
    title = f'Homeschooling Class {c} in India (Grade {c}): Curriculum, NCERT, Free Worksheets'
    desc = cut(f'Homeschooling Class {c} in India, usually age {a}: a daily plan, {n} lessons, {len(topics)} science topics matched to NCERT, Cambridge and NIOS, and free printable worksheets.', 158)
    faq = [
        (f'What age is Class {c}?', f'In India, children usually begin Class {c} at about {a}, after {c - 1} year{"s" if c > 2 else ""} of school. A homeschooled child can start where they are ready: use the age as a guide, not a rule.'),
        (f'How do we homeschool Class {c} in India?', f'Pick a board (NCERT books at home, NIOS, or Cambridge) or follow the DeepKids track, then plan short days: a lesson, an activity, some reading and writing, and free play. DeepKids Gurukul plans these days for you and keeps the record.'),
        (f'Which Class {c} chapters does the science cover?', f'Class {c} science covers {covers(plan, c)} across NCERT, Cambridge Primary and NIOS, where each board has one. Each topic lists the exact chapters.'),
        (f'Are there free Class {c} worksheets?', f'Yes. The Class {c} science worksheets and card games are free PDFs, with answer pages: see the printables page for Class {c}.'),
    ]
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{GUIDE}">Homeschooling in India</a> › Class {c}</p>',
         f'<header class="chero"><p class="eyebrow">Class {c} · Grade {c} · about age {a}</p><h1>Homeschooling Class {c} in India</h1>'
         f'<p class="lead">Class {c} is usually the year a child turns {a}. Here is what a homeschooled Class {c} child can learn, how it matches NCERT, Cambridge and NIOS, and where to start. {n} Class {c} science lessons are ready, each with a story, activities and questions to talk over.</p></header>',
         f'<section><h2>What Class {c} covers</h2><p>The science topics at Class {c}: {esc(short(topics))}. Between them they cover {covers(plan, c)}.</p>'
         f'<p><a href="{hub_path(c)}">See every Class {c} science lesson</a> · <a href="/printables/class-{c}/">Free Class {c} worksheets and games</a></p></section>',
         f'<section><h2>Lessons to start with at Class {c}</h2>{lesson_list(lesson_rows(by_class, c))}</section>',
         try_this(by_class, c), day_section(c), faq_block(faq), cta(),
         f'<section class="levels"><h2>Next to Class {c}</h2>' + (f'<a href="{class_path(c - 1)}">Homeschooling Class {c - 1} in India</a>' if c > 1 else '') + (f'<a href="{class_path(c + 1)}">Homeschooling Class {c + 1} in India</a>' if c < 5 else '') + f'<a href="{age_path(a)}">Homeschooling {an(a)} {a} year old</a></section>',
         class_age_links(current_class=c, current_age=a)]
    ld = ld_for(title, desc, path, faq, [('Home', '/'), ('Homeschooling in India', GUIDE), (f'Class {c}', path)])
    keys = f'homeschooling class {c} india, homeschool class {c}, homeschooling grade {c} india, class {c} homeschool curriculum, homeschool {a} year old india'
    return path, page(title, desc, path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='wide')

def age_page(a, by_class, plan):
    c = a - 5
    path = age_path(a)
    n = sum(len(us) for us in by_class[c].values())
    topics = [r['title'] for r in plan[str(c)]]
    title = f'Homeschooling {an(a)} {a} Year Old in India: What to Teach, Plan and Free Printables'
    desc = cut(f'Homeschooling {an(a)} {a} year old in India: usually Class {c}. What to teach, a simple day, {n} ready lessons with activities and experiments, and free printable worksheets.', 158)
    faq = [
        (f'Which class is {an(a)} {a} year old in?', f'In India {an(a)} {a} year old is usually in Class {c}. A homeschooled child can work above or below that in any subject, so treat it as a starting point.'),
        (f'What should {an(a)} {a} year old learn?', f'Reading and writing for pleasure and for use, number sense and everyday maths, and wide curiosity about the living world, materials, the sky and how people lived. At Class {c} our science topics include {"; ".join(topics[:4])}.'),
        (f'How long should lessons be for {an(a)} {a} year old?', f'Short, and finished while the child is still interested. Many families do one focused lesson of 20 to 40 minutes, then hands-on time. The DeepKids day plan keeps each part small.'),
        (f'Is my {a} year old ahead or behind?', f'Children learn in bursts, and homeschooling lets each one go at their own pace. If an idea feels too easy, look at Class {c + 1}; if it feels hard, look at Class {c - 1}. Nothing is held back for being too advanced.' if 1 < c < 5 else
                                                 (f'Children learn in bursts, and homeschooling lets each one go at their own pace. If an idea feels too easy, look at Class {c + 1}. Nothing is held back for being too advanced.' if c == 1 else f'Children learn in bursts, and homeschooling lets each one go at their own pace. If an idea feels hard, look at Class {c - 1}. Nothing is held back for being too advanced.')),
    ]
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{GUIDE}">Homeschooling in India</a> › Age {a}</p>',
         f'<header class="chero"><p class="eyebrow">Age {a} · usually Class {c}</p><h1>Homeschooling {an(a)} {a} year old in India</h1>'
         f'<p class="lead">{an(a).capitalize()} {a} year old in India is usually in Class {c}. Here is what a child this age can explore, a day that is short and hands-on, and ready lessons to start with.</p></header>',
         f'<section><h2>What {an(a)} {a} year old can explore</h2><p>At Class {c}, our science topics include {esc(short(topics))}. Each lesson is told truthfully, with different views side by side where people see something differently, and hands-on work {an(a)} {a} year old can do.</p>'
         f'<p><a href="{class_path(c)}">Homeschooling Class {c} in India</a> · <a href="{hub_path(c)}">All Class {c} science lessons</a> · <a href="/printables/class-{c}/">Free worksheets</a></p></section>',
         f'<section><h2>Lessons for {an(a)} {a} year old</h2>{lesson_list(lesson_rows(by_class, c, 5))}</section>',
         try_this(by_class, c), day_section(c), faq_block(faq), cta(),
         class_age_links(current_class=c, current_age=a)]
    ld = ld_for(title, desc, path, faq, [('Home', '/'), ('Homeschooling in India', GUIDE), (f'Age {a}', path)])
    keys = f'homeschooling {a} year old india, homeschool {a} year old, homeschooling age {a}, what to teach {an(a)} {a} year old, class {c} homeschool'
    return path, page(title, desc, path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='wide')

def guide_page(by_class, plan):
    title = 'Homeschooling in India: How to Start, NCERT, NIOS, Cambridge, Classes 1 to 5'
    desc = cut('Homeschooling in India: is it allowed, which board to follow (NCERT, NIOS, Cambridge), how to plan a day, and where to start by age (6 to 10) or class (1 to 5). Free for a week.', 158)
    n = sum(len(us) for c in CLASSES for us in by_class[c].values())
    b = [f'<p class="crumbs"><a href="/">Home</a> › Homeschooling in India</p>',
         '<header class="chero"><p class="eyebrow">A guide for Indian families</p><h1>Homeschooling in India: how to start</h1>'
         f'<p class="lead">Homeschooling is a growing choice for Indian families. This guide covers the questions parents ask first: what the law says, which board to follow, how a day looks, and where to start for your child\'s age or class. DeepKids Gurukul has {n} ready science lessons for Classes 1 to 5.</p></header>',
         '<section><h2>1. Know where you stand</h2><p>Indian law does not name homeschooling, and states and courts have taken different positions. Read what applies in your state and join a local homeschooling group. Many families also enrol the child with NIOS, so there is a board record.</p></section>',
         '<section><h2>2. Choose how you will follow a board, or not</h2><ul class="pts"><li><b>NCERT at home</b>: use the textbooks and follow the chapters in order.</li><li><b>NIOS</b>: open schooling with its own books and exams, accepted for admissions and jobs.</li><li><b>Cambridge</b>: prepare at home and sit exams through a registered exam centre.</li><li><b>DeepKids track</b>: a curriculum led by topics and big questions, with a plan for every day. Each topic lists the NCERT, Cambridge and NIOS chapters it covers.</li></ul></section>',
         '<section><h2>3. Keep the day short and hands-on</h2><p>One focused lesson, an activity or experiment, some reading and writing, then life: cooking, sport, art and play. The app plans the year, month, week and day, and records everything that counts.</p></section>',
         '<section><h2>Start by class</h2><div class="cgrid2">' + ''.join(
             f'<a class="classcard" href="{class_path(c)}"><span class="num">{c}</span><span><b>Homeschooling Class {c}</b><br><span class="note">About age {ages[c]} · {sum(len(us) for us in by_class[c].values())} lessons ready</span></span></a>' for c in CLASSES) + '</div></section>',
         '<section><h2>Or start by age</h2><div class="levels">' + ''.join(f'<a href="{age_path(a)}">Homeschooling {an(a)} {a} year old</a>' for a in AGES) + '</div></section>',
         faq_block(GUIDE_FAQ), cta(),
         f'<section class="levels"><h2>More to read</h2><a href="/homeschool-science-curriculum-india/">Homeschool science curriculum for India</a><a href="/printables/">Free printable worksheets</a><a href="/learn/howandwhy/">How and why: questions children ask</a><a href="/faq">Common questions</a></section>']
    ld = ld_for(title, desc, GUIDE, GUIDE_FAQ, [('Home', '/'), ('Homeschooling in India', GUIDE)])
    keys = 'homeschooling in india, how to homeschool in india, homeschooling india curriculum, homeschool india NCERT, homeschool india NIOS, homeschooling india cambridge, is homeschooling legal in india, homeschooling for beginners india'
    return page(title, desc, GUIDE, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='wide')

def build(pub):
    """Write the guide and the class and age pages. Returns the page paths, for the sitemap."""
    by_class, plan, _ = load()
    docs = [(GUIDE, guide_page(by_class, plan))]
    docs += [class_page(c, by_class, plan) for c in CLASSES]
    docs += [age_page(a, by_class, plan) for a in AGES]
    for path, doc in docs:
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
    return [p for p, _ in docs]
