"""Search landing pages for how parents look for homeschooling in India: the guide /homeschooling-in-india/, one page for each
class, /homeschooling-class-<n>-india/, one for each age, /homeschooling-age-<n>-india/, and /unschooling-in-india/.

Every class and age page is filled from the real lessons at that class (their summaries, activities and experiments), so no
two pages share their body. Called by web/build_web.py after curriculum_pages.build.
"""
import json, os
from unit_pages import ROOT, SITE, esc, slug, cut, page
from curriculum_pages import load, covers, hub_path, CLASSES

GUIDE = '/homeschooling-in-india/'          # the start page: a welcome, then the app's set-up
GUIDE_PAGE = '/homeschooling-guide/'        # the long read: law, boards, a day
DEEP = '/deep-learning-for-kids/'
UNSCHOOL = '/unschooling-in-india/'
BOOKS = '/best-books-for-kids-in-india/'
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
            + f'<a href="{GUIDE}">Homeschooling in India: start here</a><a href="{GUIDE_PAGE}">How to homeschool in India: the guide</a><a href="{UNSCHOOL}">Unschooling in India</a><a href="{DEEP}">Deep learning for kids: tips for parents</a><a href="{BOOKS}">Best books for kids in India</a></section>')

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

START_FAQ = [
    ('How do I start homeschooling my child in India?', 'Decide how you want to learn (a board, DeepKids\' structured units, or unschooling), choose your child\'s class or age, and plan a first week of short days. In DeepKids Gurukul you answer a few questions and the first week is planned for you, free for the first week.'),
    ('Can I homeschool and still follow NCERT, CBSE, Cambridge or NIOS?', 'Yes. Many families follow NCERT textbooks at home, take NIOS open schooling for a recognised certificate, or prepare for Cambridge exams through a registered centre. DeepKids Gurukul can sit alongside any of them, with deeper questions and activities for each chapter.'),
    ('What is the difference between structured homeschooling and unschooling?', 'Structured homeschooling follows a plan: a lesson, an activity and some practice each day, in a set order. Unschooling follows the child\'s own interests and questions, with the parent offering things to try. Many families mix the two, and DeepKids Gurukul supports both.'),
    ('What if I do not know which board to choose yet?', 'You can start with no board and add one later. The first few weeks are for finding a rhythm that suits your child, and nothing you do at the start locks you in.'),
    ('How much time should I plan for in the first week?', 'Aim for about two hours of learning a day for ages 6 to 10, spread across the day, and leave room for play, reading and the outdoors. A short, happy first week matters more than a full one.'),
    ('Do I need to be a teacher to homeschool?', 'No. You need curiosity, patience and a plan for each day. DeepKids Gurukul gives a guide for the parent with what to say, what to ask and what to try, so you can learn alongside your child.'),
]

def start_page():
    title = 'Homeschooling in India: Start Here (Any Board, Any Method)'
    desc = cut("Congratulations on choosing to homeschool. Start homeschooling in India with any board (NCERT, CBSE, Cambridge, NIOS) and any method, structured or unschooling. Free for the first week.", 158)
    boards = ''.join(f'<li><b>{esc(n)}</b>: {esc(t)}</li>' for n, t in [
        ('NCERT / CBSE', 'the national textbooks, used in most Indian schools. Families follow them at home chapter by chapter.'),
        ('NIOS', 'the National Institute of Open Schooling, with its own books, exams and certificates. A common route for recognised certification.'),
        ('Cambridge', 'Cambridge Primary and later stages, with exams taken through a registered centre.'),
        ('No board yet', 'start with what your child is curious about, and add a board when you are ready.')])
    b = ['<p class="crumbs"><a href="/">Home</a> › Homeschooling in India</p>',
         '<div class="start"><header class="chero"><p class="eyebrow">Homeschooling in India</p>'
         '<h1>Congratulations on deciding to homeschool your child</h1>'
         '<p class="lead">It will be a fulfilling journey for your family. DeepKids Gurukul has the tools and content you need for any board of your choice and for any method of learning, structured or unschooling. Let us hold your hand through the process.</p>'
         '<p><a class="btn" href="/">Start your free week</a></p></header>',
         '<section><h2>How we help you start</h2><ol class="pts">'
         '<li><b>Tell us about your child.</b> Name, age and class, and what they love.</li>'
         '<li><b>Choose your way.</b> Follow a board chapter by chapter, learn with DeepKids\' deep, structured units, or unschool and follow your child\'s curiosity with gentle suggestions.</li>'
         '<li><b>Get your first week planned.</b> A lesson, an activity and a worksheet ready for each day, and you are in the app.</li></ol>'
         '<p><a class="btn" href="/">Build my plan</a></p></section>',
         '<section><h2>Homeschooling in India: what to know before you begin</h2>'
         '<p>More and more Indian families are choosing to teach at home. Some want a slower pace, some want deeper understanding than rote learning gives, some move cities often, and some simply want more time with their children. All of these are good reasons. There is no single right way, and you can change your mind as you learn what works for your child.</p>'
         '<p>Indian law does not name homeschooling, and states and courts have taken different positions, so read what applies where you live and talk to other families nearby. Our <a href="' + GUIDE_PAGE + '">guide to homeschooling in India</a> explains the law, the boards and a typical day in more detail.</p></section>',
         '<section><h2>Any board of your choice</h2><p>You do not have to choose forever, and you do not have to choose today.</p><ul class="pts">' + boards + '</ul>'
         '<p>Whichever you pick, each topic in DeepKids Gurukul shows how it connects to the chapter you are reading, and adds deeper questions, hands-on activities and worksheets.</p></section>',
         '<section><h2>Any method of learning</h2>'
         '<h3>Structured homeschooling</h3><p>A plan for each day: a lesson, an activity and some practice, in an order that builds. Good for families who like a rhythm, want to follow a board, or want to see progress week by week.</p>'
         '<h3>Unschooling, guided</h3><p>Learning that follows your child\'s own questions. You pick a few interests, and we suggest what to try next: a unit, an experiment, a paper to read. There are no fixed lessons, and the parent is never left guessing what to offer. Read more in <a href="' + UNSCHOOL + '">Unschooling in India</a>.</p>'
         '<h3>A mix of both</h3><p>Plenty of families do structured mornings and curiosity-led afternoons, or follow a plan on weekdays and explore on weekends. DeepKids Gurukul lets you change your way any time.</p></section>',
         '<section><h2>Your first week at home</h2><ul class="pts">'
         '<li><b>Keep days short.</b> About two hours of focused learning is plenty for ages 6 to 10.</li>'
         '<li><b>Start with questions.</b> Ask what your child wonders about, and begin there.</li>'
         '<li><b>Do something with your hands every day.</b> An experiment, a drawing, a recipe, a walk.</li>'
         '<li><b>Read together.</b> A little each day, aloud, builds language and a love of books.</li>'
         '<li><b>Be patient with the first weeks.</b> Children and parents both need time to settle in.</li></ul>'
         f'<p>Looking for something to read together? See our <a href="{BOOKS}">best books for kids in India</a>, by age.</p></section>',
         faq_block(START_FAQ),
         '<section class="levels"><h2>Find your child\'s class or age</h2>' + ''.join(f'<a href="{class_path(c)}">Homeschooling Class {c} in India</a>' for c in CLASSES) + ''.join(f'<a href="{age_path(a)}">Homeschooling {an(a)} {a} year old in India</a>' for a in AGES) + '</section>',
         cta(),
         f'<p class="note startmore">Want to read first? <a href="{GUIDE_PAGE}">How to homeschool in India: the guide</a> · <a href="{UNSCHOOL}">Unschooling in India</a> · <a href="{DEEP}">Deep learning for kids: tips for parents</a> · <a href="{BOOKS}">Best books for kids in India</a></p></div>']
    ld = ld_for(title, desc, GUIDE, START_FAQ, [('Home', '/'), ('Homeschooling in India', GUIDE)])
    keys = 'homeschooling in india, homeschooling india, how to start homeschooling in india, start homeschooling india, homeschooling india for beginners, homeschool india NCERT, homeschool india CBSE, homeschool india NIOS, homeschool india cambridge, unschooling india, structured homeschooling india, homeschooling ages 6 to 10, DeepKids Gurukul'
    return page(title, desc, GUIDE, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

def guide_page(by_class, plan):
    title = 'How to Homeschool in India: The Guide (Law, NCERT, NIOS, Cambridge)'
    desc = cut('Homeschooling in India: is it allowed, which board to follow (NCERT, NIOS, Cambridge), how to plan a day, and where to start by age (6 to 10) or class (1 to 5). Free for a week.', 158)
    n = sum(len(us) for c in CLASSES for us in by_class[c].values())
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{GUIDE}">Homeschooling in India</a> › Guide</p>',
         '<header class="chero"><p class="eyebrow">A guide for Indian families</p><h1>How to homeschool in India</h1>'
         f'<p class="lead">Homeschooling is a growing choice for Indian families. This guide covers the questions parents ask first: what the law says, which board to follow, how a day looks, and where to start for your child\'s age or class. DeepKids Gurukul has {n} ready science lessons for Classes 1 to 5.</p></header>',
         '<section><h2>1. Know where you stand</h2><p>Indian law does not name homeschooling, and states and courts have taken different positions. Read what applies in your state and join a local homeschooling group. Many families also enrol the child with NIOS, so there is a board record.</p></section>',
         '<section><h2>2. Choose how you will follow a board, or not</h2><ul class="pts"><li><b>NCERT at home</b>: use the textbooks and follow the chapters in order.</li><li><b>NIOS</b>: open schooling with its own books and exams, accepted for admissions and jobs.</li><li><b>Cambridge</b>: prepare at home and sit exams through a registered exam centre.</li><li><b>DeepKids track</b>: a curriculum led by topics and big questions, with a plan for every day. Each topic lists the NCERT, Cambridge and NIOS chapters it covers.</li></ul></section>',
         '<section><h2>3. Keep the day short and hands-on</h2><p>One focused lesson, an activity or experiment, some reading and writing, then life: cooking, sport, art and play. The app plans the year, month, week and day, and records everything that counts.</p></section>',
         '<section><h2>Start by class</h2><div class="cgrid2">' + ''.join(
             f'<a class="classcard" href="{class_path(c)}"><span class="num">{c}</span><span><b>Homeschooling Class {c}</b><br><span class="note">About age {ages[c]} · {sum(len(us) for us in by_class[c].values())} lessons ready</span></span></a>' for c in CLASSES) + '</div></section>',
         '<section><h2>Or start by age</h2><div class="levels">' + ''.join(f'<a href="{age_path(a)}">Homeschooling {an(a)} {a} year old</a>' for a in AGES) + '</div></section>',
         faq_block(GUIDE_FAQ), cta(),
         f'<section class="levels"><h2>More to read</h2><a href="/homeschool-science-curriculum-india/">Homeschool science curriculum for India</a><a href="/printables/">Free printable worksheets</a><a href="/learn/howandwhy/">How and why: questions children ask</a><a href="{UNSCHOOL}">Unschooling in India</a><a href="{DEEP}">Deep learning for kids: tips for parents</a><a href="/faq">Common questions</a></section>']
    ld = ld_for(title, desc, GUIDE_PAGE, GUIDE_FAQ, [('Home', '/'), ('Homeschooling in India', GUIDE), ('Guide', GUIDE_PAGE)])
    keys = 'homeschooling in india, how to homeschool in india, homeschooling india curriculum, homeschool india NCERT, homeschool india NIOS, homeschooling india cambridge, is homeschooling legal in india, homeschooling for beginners india'
    return page(title, desc, GUIDE_PAGE, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='wide')

DEEP_FAQ = [
    ('What does deep learning mean for kids?', 'Learning something so that a child understands why it is so, can explain it in their own words, and can use it in a new place. It is the opposite of memorising for a test and forgetting. It has nothing to do with the computer idea called deep learning.'),
    ('Is this the same as deep learning in AI?', 'No. Deep learning in AI is a way of training computers. Here it means deep understanding in a child.'),
    ('What age can children learn deeply?', 'Any age. A three year old wondering why the moon follows the car is learning deeply. These tips work from preschool up, and the examples below are lessons for ages 6 to 10.'),
    ('How long should a deep learning session be?', 'Short. Twenty to forty minutes of real attention beats two hours of drifting. Stop while the child still wants more, and come back to it tomorrow.'),
    ('Do we need special materials?', 'No. Most of the experiments use things already at home: paper, foil, water, torches, paints.'),
]

def unit(uid):
    return json.load(open(os.path.join(ROOT, 'app', 'units', uid + '.json')))

def deep_page():
    air, col1, col4, day, float4 = (unit(x) for x in ('sci.air.air-around-us.L1', 'sci.light.colour.L1', 'sci.light.colour.L4', 'sci.day-night-seasons.day-and-night.L3', 'sci.states.floating-and-sinking.L4'))
    link = lambda u: f'<a href="/learn/{slug(u["id"])}/">{esc(u["title"].split(":")[0])} (Class {u["level"]})</a>'
    q = lambda u, i=0: esc(u['big_questions'][i]['q'])
    tips = [
        ('Start with a question, not an answer', f'A child who is handed an answer has nothing left to think about. A child who is handed a good question has a reason to look. In our lesson {link(air)}, the first question is: &ldquo;{q(air)}&rdquo; Nothing needs explaining yet. The child just starts wondering.'),
        ('Let their hands try it before you explain', f'Do first, then talk. In {link(col1)}, children mix three paints and see green appear from yellow and blue: &ldquo;{esc(col1["experiments"][0]["title"])}&rdquo;. The explanation lands because the child has already seen it happen.'),
        ('Ask for a guess before the test', f'A guess makes the child care about the result, and a wrong guess teaches the most. In {link(day)}, the experiment &ldquo;{esc(day["experiments"][0]["title"])}&rdquo; starts with: &ldquo;Before you start, guess. Which sticker will come into the light first when you turn the ball, Dong in the east or Bhuj in the west? Why do you think so?&rdquo;'),
        ('Let a question stay open for a while', f'You do not have to settle everything at once. {link(float4)} asks: &ldquo;{q(float4)}&rdquo; Letting a child sit with a puzzle for a day, and come back to it, builds patience and real thinking.'),
        ('Show more than one way of seeing it', f'People have explained the same world in different ways. In {link(air)}, air is met through the science of today and through ideas from Vedic and Indian traditions and from the Vaisheshika school of India. In {link(col1)}, painters and Isaac Newton each have their say. Seeing several views helps a child understand each one better, and ask which fits the evidence.'),
        ('Come back to the same idea, a little deeper', f'Understanding grows by returning. Colour is met at Class 1 as {link(col1)} and again at Class 4 as {link(col4)}, where a child asks: &ldquo;{q(col4)}&rdquo; The same idea, now with more behind it. This is how our curriculum is built: every topic climbs from Class 1 to Class 5.'),
        ('Ask them to teach it back', 'After a lesson, ask your child to explain it to someone: a grandparent, a younger child, a toy. Gaps show up quickly and kindly, and the child sees what they do not know yet. Listen without correcting the first time.'),
        ('Keep it short, and stop while they want more', 'Twenty to forty minutes of full attention is plenty. End on a question you will come back to tomorrow. A child who leaves a session curious will start the next one curious.'),
    ]
    title = 'Deep Learning for Kids: 8 Tips for Parents (Ages 3 to 10)'
    desc = cut('Deep learning for kids, in plain words: 8 tips that help a child understand, not just memorise. Questions, hands-on tries, many views, and coming back to ideas. With real lessons as examples.', 158)
    b = ['<p class="crumbs"><a href="/">Home</a> › Deep learning for kids</p>',
         '<header class="chero"><p class="eyebrow">Tips for parents</p><h1>Deep learning for kids: 8 tips for parents</h1>'
         '<p class="lead">Deep learning here means a child understanding something so well they can explain it in their own words and use it somewhere new. It is not the computer kind. These eight tips work at home, with no special materials, and each comes with a real lesson from DeepKids Gurukul as an example.</p></header>',
         '<section><ol class="tips">' + ''.join(f'<li><h2>{esc(h)}</h2><p>{t}</p></li>' for h, t in tips) + '</ol></section>',
         '<section><h2>Why we built DeepKids Gurukul this way</h2><p>Every lesson in DeepKids Gurukul has a story, big questions, hands-on experiments and activities, and different views side by side. Nothing is held back for being too hard: ideas are told truthfully at every age, and met again, deeper, as your child grows.</p>'
         f'<p>Start here: <a href="{GUIDE}">Homeschooling in India: start here</a> · <a href="{GUIDE_PAGE}">the guide</a> · <a href="/learn/howandwhy/">How and why: questions children ask</a> · <a href="/printables/">free printable worksheets</a></p></section>',
         faq_block(DEEP_FAQ), cta(), class_age_links()]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': title, 'description': desc, 'url': SITE + DEEP, 'inLanguage': 'en-IN', 'author': {'@type': 'Organization', 'name': 'DeepKids'}, 'publisher': {'@type': 'Organization', 'name': 'DeepKids', 'url': 'https://www.deepkids.in/'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q_, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q_, a in DEEP_FAQ]},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Deep learning for kids', 'item': SITE + DEEP}]}]},
        ensure_ascii=False).replace('</', '<\\/')
    keys = 'deep learning for kids, deep learning tips for parents, deep learning tips for kids, deep learning tips for toddlers, deep learning tips for preschoolers, deep learning tips for elementary students, how to help a child learn deeply'
    return page(title, desc, DEEP, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

UNSCHOOL_FAQ = [
    ('What is unschooling?', 'Unschooling is learning with no fixed curriculum, timetable or tests. The child\'s own questions and interests lead, and the parent\'s work is to notice them, bring books, tools, people and places, and answer honestly. It is one way of homeschooling, not the opposite of learning.'),
    ('Is unschooling legal in India?', 'Indian law does not name unschooling or homeschooling. The Right to Education Act, 2009 does not mention either, and states and courts have taken different positions, so check what applies in your state and speak to unschooling families near you. Many families register their child with NIOS when a board record is needed.'),
    ('What is the difference between unschooling and homeschooling?', 'Homeschooling means learning at home and not at school. Many homeschooling families follow a plan or a board, with a lesson each day. Unschooling is homeschooling with no set plan: what is learned, and when, follows the child. Many families do some of each.'),
    ('How do unschooled children learn to read and do maths?', 'Through things they care about: stories read aloud, recipes, shop bills, cricket scores, board games, maps, building things. Some children read early and some late, and the same is true of numbers. Families who worry often add a little regular practice, and that is still their choice to make.'),
    ('Can an unschooled child get a certificate or go to college?', 'Yes. Many families in India use NIOS, the National Institute of Open Schooling, which holds Class 10 and Class 12 exams for learners who are not in a school. Some sit Cambridge exams as private candidates through a registered centre. Check what the college or course asks for.'),
    ('What is deschooling?', 'Deschooling is the settling time after a child leaves school, before a new rhythm forms. The child rests, plays and gets bored, and their own interests come back. Parents use the time to watch and listen, and to let go of the habit of measuring each day by lessons finished.'),
    ('Do unschoolers use a curriculum?', 'Not a fixed one. Many keep a shelf of things to offer: books, kits, experiments, videos, and lessons on what the child is asking about. DeepKids Gurukul works this way for unschooling families: you name the interests and the app brings units, projects and reading to match.'),
    ('At what age can we start unschooling?', 'Any age. A small child is already learning this way. DeepKids Gurukul is made for ages 6 to 10, and no idea is held back for being too advanced.'),
]

# the interests shown on the unschooling page, as the app names them (app/content/interests.json), each with a question a child might ask
UNSCHOOL_INTERESTS = [('Animals', 'Why does a dog sniff everything?'), ('Space', 'Why does the Moon follow our car?'), ('Cooking', 'Why does a roti puff up?'),
                      ('Body', 'Why does my heart beat fast when I run?'), ('Plants', 'How does a seed know which way is up?'), ('Light & Shadows', 'Why is my shadow long in the evening?')]

def interest_cards(by_class):
    """For each interest, three lessons on it (one from each of three classes) and one activity with what to gather"""
    topics = json.load(open(os.path.join(ROOT, 'app', 'content', 'interests.json')))
    out = []
    for name, ask in UNSCHOOL_INTERESTS:
        us = [u for c in (1, 3, 5) for t in topics[name]['t'] for u in sorted(by_class[c].get(t, []), key=lambda u: u['id'])[:1]][:3]
        act = next(((u, a) for u in us for a in u.get('activities') or [] if a.get('materials')), None)
        out.append(f'<div class="card"><p class="eyebrow">Interest: {esc(name)}</p><h3>&ldquo;{esc(ask)}&rdquo;</h3>'
                   '<p>' + ' · '.join(f'<a href="/learn/{slug(u["id"])}/">{esc(u["title"].split(":")[0])}</a>' for u in us) + '</p>'
                   + (f'<p class="note">To try: {esc(act[1]["title"])}, about {act[1].get("mins", 20)} minutes. You will need: {esc("; ".join(m["item"] for m in act[1]["materials"][:4]))}</p>' if act else '') + '</div>')
    return ''.join(out)

def unschool_page(by_class):
    title = 'Unschooling in India: What It Is, How to Start, and a Day at Home'
    desc = cut('Unschooling in India, in plain words: what unschooling is, how it differs from homeschooling, the law and NIOS, how to start, and things to try for what your child loves.', 158)
    b = ['<p class="crumbs"><a href="/">Home</a> › <a href="' + GUIDE + '">Homeschooling in India</a> › Unschooling</p>',
         '<header class="chero"><p class="eyebrow">Unschooling in India</p><h1>Unschooling in India: what it is and how to start</h1>'
         '<p class="lead">Unschooling is learning that follows the child. There is no fixed curriculum, no timetable and no tests. The child\'s questions lead, and the parent brings books, tools, people and places to meet them. This page explains what unschooling is, how it differs from homeschooling, where the law stands in India, and how to begin.</p>'
         '<p><a class="btn" href="/">Start your free week</a></p></header>',
         '<section><h2>What is unschooling?</h2>'
         '<p>The word came from John Holt, a teacher in the United States, in the 1970s. He had watched children in classrooms learn to fear being wrong, and he wrote that children learn best when they are trusted to follow what interests them.</p>'
         '<p>The idea is much older than the word, and India has its own roots for it. Rabindranath Tagore disliked his own schooling and began a school under the trees at Santiniketan, where children learned through nature, music and making things. Mahatma Gandhi\'s Nai Talim put work with the hands at the centre of learning. Jiddu Krishnamurti asked for learning without fear or comparison. None of them used the word unschooling, and each of them did keep a school, but many Indian unschooling families draw on them. Today, groups such as Shikshantar in Udaipur and Swashikshan, an association of Indian homeschoolers, connect families who learn outside school.</p>'
         '<p>Unschooling does not mean leaving a child alone. An unschooling parent listens closely, answers honestly, says &ldquo;let us find out&rdquo;, and keeps interesting things within reach.</p></section>',
         '<section><h2>Unschooling, homeschooling and deschooling</h2><ul class="pts">'
         '<li><b>Homeschooling</b>: learning at home and not at school. It can follow a board, a bought curriculum, or no plan at all.</li>'
         '<li><b>Structured homeschooling</b>: a plan for each day, in an order that builds, often following NCERT, NIOS or Cambridge.</li>'
         '<li><b>Unschooling</b>: homeschooling with no set plan. What is learned, and when, follows the child.</li>'
         '<li><b>Radical unschooling</b>: the same trust carried into all of family life, such as food, sleep and screens. Families disagree about how far to take this.</li>'
         '<li><b>Deschooling</b>: the settling time after leaving school, before a new rhythm forms.</li></ul>'
         f'<p>Many families sit between these and move over the years. If you want a plan for each day, see <a href="{GUIDE}">Homeschooling in India: start here</a>.</p></section>',
         '<section><h2>Is unschooling allowed in India?</h2><p>Indian law does not name unschooling or homeschooling. The Right to Education Act, 2009 does not mention either, and states and courts have taken different positions, so read what applies where you live and talk to families nearby. For a recognised record, many families enrol with NIOS, the National Institute of Open Schooling, which holds exams for learners who are not in a school. '
         f'Our <a href="{GUIDE_PAGE}">guide to homeschooling in India</a> has more on the law and the boards.</p></section>',
         '<section><h2>How to start unschooling</h2><ol class="pts">'
         '<li><b>Give it time.</b> If your child is leaving school, allow some weeks of rest and play first. Boredom is part of it: interests come back after it.</li>'
         '<li><b>Watch and write down.</b> For a week, note what your child asks, plays, builds and returns to. That list is your starting point.</li>'
         '<li><b>Keep good things within reach.</b> Books, paper, tools, seeds, a magnifying glass, kitchen scales, a map on the wall.</li>'
         '<li><b>Say yes to questions.</b> When you do not know, say so, and find out together.</li>'
         '<li><b>Offer, do not push.</b> Put a new idea in front of your child now and then. If they take to it, go deeper. If not, leave it and try again another month.</li>'
         '<li><b>Go out and meet people.</b> Markets, farms, workshops, museums, grandparents, the carpenter down the road. Find other unschooling families in your city.</li>'
         '<li><b>Keep a light record.</b> A few lines or photos a day. It shows you how much is being learned, and it helps if your child joins a school or sits an exam later.</li></ol></section>',
         '<section><h2>Things to try, by what your child loves</h2><p>Real lessons from DeepKids Gurukul, picked by interest. Each one has a story, an experiment or activity, and questions to talk over. Start anywhere: nothing is locked by age or class.</p>'
         + interest_cards(by_class) + '<p><a href="/learn/">See every lesson</a> · <a href="/learn/howandwhy/">How and why: questions children ask</a> · <a href="/printables/">Free printables</a></p></section>',
         '<section><h2>What an unschooling day can look like</h2><p>No two days match, and that is the point. One day might go like this: a slow breakfast and a question about why the milk boiled over. An hour building a bridge from newspaper. A trip to the market with ten rupees to spend. A story read aloud after lunch. Cricket in the evening, with the score kept on paper. Reading, measuring, money, materials and heat were all in that day, and nobody called any of it a lesson.</p></section>',
         '<section><h2>What people worry about, and what we know</h2><ul class="pts">'
         '<li><b>&ldquo;Will there be gaps?&rdquo;</b> Every way of learning leaves gaps, school included. Unschooled children often know a few things very deeply and have not met some things their school friends have. Most gaps can be filled when the child needs them, and a need is a strong reason to learn.</li>'
         '<li><b>&ldquo;What about reading and maths?&rdquo;</b> Some unschooled children read at four and some at ten. Critics say late readers lose years of books, and that maths needs steady practice that few children choose. Supporters say a child who learns when ready learns fast and keeps a love for it. Many families settle on a little regular practice next to free days.</li>'
         '<li><b>&ldquo;Is there proof it works?&rdquo;</b> The research is thin. Most of it is surveys of families who chose to answer, so it cannot tell us how unschooled children do on the whole. What we can say is that many grown unschoolers study further and work in every kind of job, and that it asks a great deal of a parent\'s time and attention.</li>'
         '<li><b>&ldquo;Can every family do this?&rdquo;</b> Unschooling needs an adult at home with time to give, and not every family has that. It is a choice, not a test of how much you love your child.</li></ul></section>',
         '<section><h2>How DeepKids Gurukul helps unschooling families</h2><ul class="pts">'
         '<li><b>You name the interests.</b> Animals, space, cooking, how things work, or anything you type in. Add and drop them any time.</li>'
         '<li><b>No timetable.</b> Each day the app brings a few things that match: units on what your child is curious about, a project, something to read.</li>'
         '<li><b>One new idea, gently.</b> Now and then the app offers something outside the list. If your child takes to it, it goes deeper. If not, mark it &ldquo;Not for me&rdquo; and it does not come back.</li>'
         '<li><b>Nothing held back.</b> Every idea is told truthfully, with the different ways people see it, at whatever level your child wants.</li>'
         '<li><b>A record that keeps itself.</b> Units, cooking, sport, art and games all count, so you can see what has been learned without testing it.</li>'
         '<li><b>Works without AI.</b> Every feature runs on your phone for every family. The first week is free.</li></ul></section>',
         faq_block(UNSCHOOL_FAQ),
         '<div class="cta"><h2>Follow your child\'s curiosity</h2><p>Try DeepKids Gurukul free for a week. Choose Unschooling, pick a few interests, and see what the app brings.</p><a class="btn" href="/">Open the app</a></div>',
         class_age_links()]
    ld = ld_for(title, desc, UNSCHOOL, UNSCHOOL_FAQ, [('Home', '/'), ('Homeschooling in India', GUIDE), ('Unschooling', UNSCHOOL)])
    keys = 'unschooling, unschooling in india, unschooling india, what is unschooling, unschooling meaning, unschooling vs homeschooling, is unschooling legal in india, how to start unschooling, unschooling curriculum, unschooling ideas, unschooling activities, deschooling, radical unschooling, child led learning, interest led learning, self directed learning india, unschooling NIOS'
    return page(title, desc, UNSCHOOL, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

def build(pub):
    """Write the guide, the unschooling page and the class and age pages. Returns the page paths, for the sitemap."""
    by_class, plan, _ = load()
    docs = [(GUIDE, start_page()), (GUIDE_PAGE, guide_page(by_class, plan)), (UNSCHOOL, unschool_page(by_class)), (DEEP, deep_page())]
    docs += [class_page(c, by_class, plan) for c in CLASSES]
    docs += [age_page(a, by_class, plan) for a in AGES]
    for path, doc in docs:
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
    return [p for p, _ in docs]
