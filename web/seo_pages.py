"""Search landing pages for how parents look for homeschooling in India: the guide /homeschooling-in-india/, one page for each
class, /homeschooling-class-<n>-india/, one for each age, /homeschooling-age-<n>-india/, and the unschooling pages (/unschooling-in-india/ and four beside it).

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
UN_VS = '/unschooling-vs-homeschooling/'
UN_IDEAS = '/unschooling-ideas/'
UN_CURR = '/unschooling-curriculum/'
DESCHOOL = '/deschooling/'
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

def interest_topics():
    """Interest name -> the science topics it means, as the app reads them"""
    return {k: v['t'] for k, v in json.load(open(os.path.join(ROOT, 'app', 'content', 'interests.json'))).items()}

def unschool_more(current):
    """Links between the unschooling pages, without the page being read"""
    pages = [(UNSCHOOL, 'Unschooling in India: what it is and how to start'), (UN_VS, 'Unschooling vs homeschooling'), (DESCHOOL, 'Deschooling: the time after leaving school'),
             (UN_IDEAS, 'Unschooling ideas and activities'), (UN_CURR, 'Unschooling curriculum: do you need one?')]
    return '<section class="levels"><h2>More on unschooling</h2>' + ''.join(f'<a href="{p}">{esc(t)}</a>' for p, t in pages if p != current) + '</section>'

def unschool_cta():
    return '<div class="cta"><h2>Follow your child\'s curiosity</h2><p>Try DeepKids Gurukul free for a week. Choose Unschooling, pick a few interests, and see what the app brings.</p><a class="btn" href="/">Open the app</a></div>'

def unschool_doc(title, desc, path, crumb, body, faq, keys):
    """One unschooling page: breadcrumbs, the body, questions, the call to try the app, and links to the other pages"""
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{UNSCHOOL}">Unschooling in India</a> › {crumb}</p>'] + body + [faq_block(faq), unschool_cta(), unschool_more(path), class_age_links()]
    ld = ld_for(title, desc, path, faq, [('Home', '/'), ('Unschooling in India', UNSCHOOL), (crumb, path)])
    return path, page(title, desc, path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

def interest_cards(by_class):
    """For each interest, three lessons on it (one from each of three classes) and one activity with what to gather"""
    topics = interest_topics()
    out = []
    for name, ask in UNSCHOOL_INTERESTS:
        us = [u for c in (1, 3, 5) for t in topics[name] for u in sorted(by_class[c].get(t, []), key=lambda u: u['id'])[:1]][:3]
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
         f'<p>Many families sit between these and move over the years. See <a href="{UN_VS}">unschooling vs homeschooling, side by side</a> and <a href="{DESCHOOL}">what deschooling is and how long it takes</a>. If you want a plan for each day, see <a href="{GUIDE}">Homeschooling in India: start here</a>.</p></section>',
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
         + interest_cards(by_class) + f'<p><a href="{UN_IDEAS}">More unschooling ideas and activities</a> · <a href="/learn/">See every lesson</a> · <a href="/learn/howandwhy/">How and why: questions children ask</a> · <a href="/printables/">Free printables</a></p></section>',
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
         faq_block(UNSCHOOL_FAQ), unschool_cta(), unschool_more(UNSCHOOL), class_age_links()]
    ld = ld_for(title, desc, UNSCHOOL, UNSCHOOL_FAQ, [('Home', '/'), ('Homeschooling in India', GUIDE), ('Unschooling', UNSCHOOL)])
    keys = 'unschooling, unschooling in india, unschooling india, what is unschooling, unschooling meaning, unschooling vs homeschooling, is unschooling legal in india, how to start unschooling, unschooling curriculum, unschooling ideas, unschooling activities, deschooling, radical unschooling, child led learning, interest led learning, self directed learning india, unschooling NIOS'
    return page(title, desc, UNSCHOOL, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

VS_ROWS = [
    ('Who decides what to learn', 'The parent, a board or a bought curriculum', 'The child\'s questions and interests'),
    ('The plan', 'Set ahead: a year, a week, a day', 'None set ahead. The day grows from what comes up'),
    ('Books', 'Textbooks or a curriculum, in order', 'Any book, when it is wanted'),
    ('A usual day', 'A lesson, an activity, some practice, then free time', 'Play, projects, outings, reading and talk, in no fixed order'),
    ('Tests', 'Often: chapter tests, worksheets, board exams later', 'Rarely. The parent watches what the child can do'),
    ('The record', 'Chapters finished, marks', 'A diary, photos, things made'),
    ('The parent\'s work', 'Plan, teach, check', 'Notice, offer, answer, find people and places'),
    ('The hard part', 'Keeping it from turning into school at home', 'Trusting it on slow weeks, and answering worried relatives'),
]
VS_FAQ = [
    ('Is unschooling a kind of homeschooling?', 'Yes. Homeschooling means learning at home and not at school. Unschooling is one way to do it, with no set curriculum. Some unschooling families prefer not to use the word homeschooling at all, because they are not trying to bring school home.'),
    ('Which is better, unschooling or homeschooling?', 'Neither is better for every child. A child who likes to know what comes next may be happier with a plan. A child who fights every lesson but reads about trains for hours may do well with freedom. The parent matters too: some of us are calmer with a plan, and a calm parent helps more than a perfect method.'),
    ('Can we move from one to the other?', 'Yes, at any time. Many families begin with a plan because it feels safe and loosen it as they gain trust. Others begin free and add a little structure for reading or maths. In DeepKids Gurukul you can change your track whenever you like, and nothing learned is lost.'),
    ('Can an unschooled child still follow NCERT or NIOS?', 'Yes. Some families unschool through the early years and take up NCERT or NIOS books when an exam comes near. Others keep one subject structured, often maths, and leave the rest free.'),
    ('What is relaxed or eclectic homeschooling?', 'These are names for the middle ground: some planned lessons, some days that follow the child, and books taken from many places. Most homeschooling families in India are somewhere in this middle.'),
]

def vs_page():
    title = 'Unschooling vs Homeschooling: The Differences, Side by Side'
    desc = cut('Unschooling vs homeschooling, in plain words for Indian families: who decides what to learn, the plan, books, tests and records, set side by side, and how to tell which suits your child.', 158)
    table = ('<table class="cmp"><thead><tr><th></th><th>Structured homeschooling</th><th>Unschooling</th></tr></thead><tbody>'
             + ''.join(f'<tr><th>{esc(a)}</th><td>{esc(h)}</td><td>{esc(u)}</td></tr>' for a, h, u in VS_ROWS) + '</tbody></table>')
    body = ['<header class="chero"><p class="eyebrow">Unschooling vs homeschooling</p><h1>Unschooling vs homeschooling: the differences, side by side</h1>'
            '<p class="lead">Both mean learning at home and not at school. The difference is who holds the plan. In structured homeschooling the parent or a board decides what comes next. In unschooling the child\'s own questions do. Most families land somewhere between.</p></header>',
            '<section><h2>The short answer</h2><p>Unschooling is a kind of homeschooling. When people set the two against each other, they usually mean <b>structured homeschooling</b>, with lessons in a set order, against <b>unschooling</b>, with no set order at all.</p>' + table + '</section>',
            '<section><h2>What the two share</h2><ul class="pts">'
            '<li>The child learns at home and out in the world, not in a classroom.</li>'
            '<li>The parent is close by and knows what the child is doing and thinking.</li>'
            '<li>The pace is the child\'s. Nobody waits for a class or is hurried by one.</li>'
            '<li>In India both stand in the same place in law, and both can lead to NIOS or Cambridge exams later.</li></ul></section>',
            '<section><h2>Questions to help you choose</h2><ul class="pts">'
            '<li><b>Does your child like to know what comes next?</b> Some children relax with a plan, and some push against one.</li>'
            '<li><b>How do you feel on a day with nothing ticked off?</b> If it leaves you anxious, keep some structure. Your calm matters to your child.</li>'
            '<li><b>Is an exam near?</b> A board exam in a year or two is a good reason for a plan, at least in those subjects.</li>'
            '<li><b>Has your child just left school?</b> Then start loose. A child who is tired of lessons needs time before any plan will work. Read about <a href="' + DESCHOOL + '">deschooling</a>.</li>'
            '<li><b>How much time does the adult at home have?</b> Unschooling asks for a parent who can stop and follow a question. A plan can be easier on a busy day.</li></ul></section>',
            '<section><h2>The middle ground</h2><p>You do not have to pick a side. Families mix the two in many ways:</p><ul class="pts">'
            '<li>Maths and reading practice in the morning, and the rest of the day free.</li>'
            '<li>A plan on four days and one day for whatever the child chooses.</li>'
            '<li>Unschooling through the early years, and books when an exam comes near.</li>'
            '<li>A plan built from the child\'s interests, so the order is yours but the topics are theirs.</li></ul>'
            '<p>People who unschool fully say that any required lesson tells the child their own interests count for less. People who keep some structure say a few skills need steady practice that children seldom choose. Both have children who are doing well.</p></section>',
            '<section><h2>How DeepKids Gurukul does both</h2><ul class="pts">'
            '<li><b>A structured track</b>: follow NCERT, Cambridge or NIOS chapter by chapter, or the DeepKids track, with every day planned.</li>'
            '<li><b>An unschooling track</b>: no timetable. You name your child\'s interests and the app brings units, projects and reading to match.</li>'
            '<li><b>Change any time</b>: move between them whenever you like. What your child has done stays in the record.</li></ul>'
            f'<p>Read more: <a href="{UNSCHOOL}">Unschooling in India</a> · <a href="{GUIDE}">Homeschooling in India: start here</a></p></section>']
    keys = 'unschooling vs homeschooling, difference between unschooling and homeschooling, homeschooling vs unschooling, unschooling or homeschooling, structured homeschooling, relaxed homeschooling, eclectic homeschooling, unschooling vs homeschooling india'
    return unschool_doc(title, desc, UN_VS, 'Unschooling vs homeschooling', body, VS_FAQ, keys)

DESCHOOL_FAQ = [
    ('What is deschooling?', 'Deschooling is the settling time after a child leaves school and before learning at home finds a rhythm. The child rests and plays, and the habits of school, such as waiting to be told what to do, slowly fade. Parents go through it too.'),
    ('How long does deschooling take?', 'There is no fixed time. A common rule among homeschooling families is one month for each year the child spent in school. Nobody has tested that rule, so use it as a rough guide and watch your child. A child who left school unhappy may need longer.'),
    ('What should we do during deschooling?', 'Very little that looks like school. Sleep, play, cook, go out, read aloud, visit people. Answer questions when they come. Keep a quiet note of what your child is drawn to, because that list is where learning at home will begin.'),
    ('Is deschooling the same as unschooling?', 'No. Deschooling is a stage that ends. Unschooling is a way of learning that a family can choose for years. A family that plans to follow NCERT at home can still deschool first.'),
    ('My child only wants screens. Is that normal?', 'It is very common in the first weeks. Families take different views. Some set no limits and find the pull fades as other things become interesting. Others keep limits from the first day. Either way, sit with your child sometimes and see what they are watching or playing: it tells you what they care about.'),
    ('Do children who never went to school need to deschool?', 'No. There is nothing to settle from. Their parents may still need to, since most of us went to school and carry its ideas of what learning looks like.'),
]

def deschool_page():
    title = 'Deschooling: What It Is and How Long It Takes'
    desc = cut('Deschooling, in plain words: the settling time after a child leaves school. What it looks like, how long it takes, what parents can do, and how to tell when your child is ready for more.', 158)
    body = ['<header class="chero"><p class="eyebrow">Deschooling</p><h1>Deschooling: what it is and how long it takes</h1>'
            '<p class="lead">Deschooling is the settling time after a child leaves school. For some weeks or months the child rests, plays and gets bored, and their own interests come back. It is the first step for most families who move to homeschooling or unschooling from a school.</p></header>',
            '<section><h2>Where the word comes from</h2><p>Ivan Illich, a thinker who worked in Mexico, used it in his 1971 book <i>Deschooling Society</i>. He meant something bigger: that whole societies had come to mix up schooling with learning. Homeschooling families later borrowed the word for something smaller and closer to home, which is the time a child and a parent need to let go of school habits.</p></section>',
            '<section><h2>Why a child needs it</h2><p>School teaches more than subjects. It teaches a child to wait to be told what to do, to work for marks, to stop when the bell rings, and often to think of learning as something done to them. A child who has just left may say &ldquo;I hate reading&rdquo; or &ldquo;I am bad at maths&rdquo;. Those feelings do not go away in a weekend. If lessons start at home on Monday morning, many children simply carry the struggle to a new room.</p></section>',
            '<section><h2>What deschooling looks like</h2><ul class="pts">'
            '<li><b>A lot of sleep and a lot of play.</b> Especially in the first weeks.</li>'
            '<li><b>Boredom.</b> &ldquo;I have nothing to do&rdquo; is a good sign. A child who has always been given a timetable is learning to find their own way through a day.</li>'
            '<li><b>Old interests coming back.</b> Drawing, building, insects, cricket scores: things the child loved before school filled the day.</li>'
            '<li><b>Questions.</b> They often come back in a rush, at bedtime or in the car.</li>'
            '<li><b>Some hard days.</b> Anger, clinging, or testing whether you really mean it.</li></ul></section>',
            '<section><h2>How long does it take?</h2><p>Many homeschooling families pass on one rule: a month for each year the child was in school. So a child leaving after Class 3 might need three or four months. Nobody has tested this rule, and children differ, so treat it as a rough guide. Watch your child and not the calendar.</p></section>',
            '<section><h2>What parents can do</h2><ol class="pts">'
            '<li><b>Stop lessons for now.</b> No worksheets, no &ldquo;just twenty minutes of maths&rdquo;. This is the hardest part for most parents.</li>'
            '<li><b>Keep the rhythm of home.</b> Meals, sleep, chores and outings still happen. Deschooling is not a day with no shape.</li>'
            '<li><b>Go out.</b> Parks, markets, a relative\'s workshop, a train ride, the library.</li>'
            '<li><b>Read aloud, with no questions afterwards.</b></li>'
            '<li><b>Leave things around.</b> Paper and colours, a magnifying glass, old machines to open, seeds, a map.</li>'
            '<li><b>Write down what you see.</b> What does your child ask, play, make, return to? This becomes your starting point.</li>'
            '<li><b>Prepare an answer for relatives.</b> Something short and calm, such as &ldquo;We are taking a term to settle. We will see where we are in the monsoon.&rdquo;</li></ol></section>',
            '<section><h2>Parents deschool too</h2><p>Most of us went to school, and we carry its measures: pages finished, marks, being ahead or behind. On a day when your child built a fort and asked forty questions, a voice may still say nothing was done. It helps to read about how children learn, to meet families a few years ahead of you, and to keep your notes: after a month they show how much happened.</p></section>',
            '<section><h2>How to tell it is ending</h2><ul class="pts">'
            '<li>Your child starts projects without being asked, and stays with them.</li>'
            '<li>Questions come often, and your child wants real answers.</li>'
            '<li>&ldquo;I am bored&rdquo; turns into &ldquo;Can we...?&rdquo;</li>'
            '<li>Reading, numbers or writing show up in play, with no fear around them.</li></ul>'
            f'<p>This is the time to offer more. If you want every day planned, see <a href="{GUIDE}">Homeschooling in India: start here</a>. If you want to keep following your child, see <a href="{UNSCHOOL}">Unschooling in India</a> and these <a href="{UN_IDEAS}">ideas and activities by interest</a>.</p></section>',
            '<section><h2>A gentle way back in</h2><p>When your child is ready, DeepKids Gurukul can start small. On the unschooling track there is no timetable: you name a few interests and the app brings a unit, a project or something to read. Your child can say &ldquo;Not for me&rdquo; to anything, and it does not come back. The first week is free.</p></section>']
    keys = 'deschooling, what is deschooling, deschooling meaning, how long does deschooling take, deschooling process, deschooling activities, deschooling vs unschooling, deschooling india, leaving school to homeschool'
    return unschool_doc(title, desc, DESCHOOL, 'Deschooling', body, DESCHOOL_FAQ, keys)

IDEA_INTERESTS = ['Animals', 'Plants', 'Space', 'Cooking', 'Body', 'Light & Shadows', 'How Things Work', 'Forces, Motion & Speed', 'Earth Science', 'Music', 'Chemistry', 'Sustainability']
IDEAS_FAQ = [
    ('What do unschoolers do all day?', 'What interests them: play, building, drawing, reading, cooking, sport, helping at home, going out, long talks. Learning is inside all of it. The parent\'s part is to notice what the child is drawn to and put more of it within reach.'),
    ('How do I find what my child is interested in?', 'Watch for a week and write down what your child asks about, plays, makes and returns to. Notice what they do when nobody is directing them. Small things count: a child who lines up bottle caps by size is doing maths.'),
    ('What if my child is not interested in anything I offer?', 'That is normal, and it does not mean the idea was poor. Leave it within reach and try something else. Interests come and go. A thing refused in March is sometimes loved in July.'),
    ('Do these activities need special materials?', 'Most do not. Each one lists what you need, and most of it is already in an Indian home: paper, a torch, a steel glass, seeds from the kitchen, water. A few of the longer experiments ask for more, such as a thermometer, so read the list first.'),
    ('Are these activities only for ages 6 to 10?', 'They were written with ages 6 to 10 in mind, but nothing is locked by age. A younger child can join with help and an older one can take an idea further.'),
]

def idea_cards(by_class):
    """(the cards, how many ideas): for each interest two activities and an experiment, each from a different lesson, with time and things to gather"""
    topics, used, out, n = interest_topics(), set(), [], 0
    for name in IDEA_INTERESTS:
        us = [u for c in CLASSES for t in topics[name] for u in sorted(by_class[c].get(t, []), key=lambda u: u['id'])]
        rows = []
        for key, start in (('activities', 0), ('activities', len(us) * 2 // 5), ('experiments', len(us) * 3 // 4)):
            pick = next((u for u in us[start:] + us[:start] if u['id'] not in used and (u.get(key) or [{}])[0].get('materials')), None)
            if not pick: continue
            used.add(pick['id'])
            it = pick[key][0]
            rows.append(f'<li><b>{esc(it["title"])}</b>, about {it.get("mins", 20)} minutes. You will need: {esc("; ".join(m["item"] for m in it["materials"][:4]))}. '
                        f'<span class="note">From <a href="/learn/{slug(pick["id"])}/">{esc(pick["title"].split(":")[0])}</a></span></li>')
        n += len(rows)
        out.append(f'<div class="card"><h3>{esc(name)}</h3><ul class="pts">{"".join(rows)}</ul></div>')
    return ''.join(out), n

def ideas_page(by_class):
    cards, n = idea_cards(by_class)
    title = f'Unschooling Ideas and Activities: {n} Things to Try at Home'
    desc = cut(f'{n} unschooling ideas and activities, sorted by what your child loves: animals, space, cooking, music and more. Each with the time it takes and what to gather from around the house.', 158)
    body = ['<header class="chero"><p class="eyebrow">Unschooling ideas</p><h1>Unschooling ideas and activities, by what your child loves</h1>'
            f'<p class="lead">Unschooling does not need a list. Still, every parent has days when a child says &ldquo;I have nothing to do&rdquo; and no idea comes. Here are {n} activities and experiments from DeepKids Gurukul lessons, sorted by interest, each with the time it takes and what to gather. Offer one and see what happens.</p></header>',
            '<section><h2>How to offer an idea</h2><ul class="pts">'
            '<li><b>Start from what your child already loves.</b> Pick from that interest first.</li>'
            '<li><b>Offer, and let it go.</b> &ldquo;I found something about shadows, want to try?&rdquo; A no is fine.</li>'
            '<li><b>Do it with them.</b> Children join in what the adults around them find interesting.</li>'
            '<li><b>Follow the questions.</b> If the activity turns into something else, that is the learning. You do not have to finish.</li></ul></section>',
            '<section><h2>Ideas by interest</h2>' + cards + '<p><a href="/learn/">See every lesson</a> · <a href="/printables/">Free printable worksheets and games</a></p></section>',
            '<section><h2>Ideas that need nothing at all</h2><ul class="pts">'
            '<li><b>In the kitchen</b>: measure dal and rice for dinner, halve a recipe, watch what heat does to an egg, dough or sugar.</li>'
            '<li><b>At the market</b>: give your child a small sum to spend, compare prices by weight, ask the vegetable seller where the produce came from.</li>'
            '<li><b>On a walk</b>: count kinds of birds, follow a line of ants, collect five different leaves and sort them.</li>'
            '<li><b>On a journey</b>: read the map, work out when you will arrive, keep a list of number plates by state.</li>'
            '<li><b>With grandparents</b>: ask what school, food and games were like when they were small. Record it.</li>'
            '<li><b>At night</b>: find the Moon each evening for a month and draw its shape.</li>'
            '<li><b>With things that are broken</b>: open an old clock, torch or toy with a screwdriver and see what is inside.</li>'
            '<li><b>With money</b>: let your child keep the accounts for one week of pocket money or one family outing.</li></ul></section>',
            '<section><h2>More like these, picked for your child</h2><p>In DeepKids Gurukul you name your child\'s interests and the app brings units, projects, experiments and reading to match, with a new idea now and then. '
            f'There is no timetable on the unschooling track. The first week is free. Read more in <a href="{UNSCHOOL}">Unschooling in India</a>.</p></section>']
    keys = 'unschooling ideas, unschooling activities, unschooling activities at home, what do unschoolers do all day, unschooling ideas for 6 year olds, unschooling ideas for 8 year olds, interest led learning activities, child led learning activities, strewing ideas, unschooling india'
    return unschool_doc(title, desc, UN_IDEAS, 'Ideas and activities', body, IDEAS_FAQ, keys)

CURR_FAQ = [
    ('Is there an unschooling curriculum?', 'Not a fixed one. Unschooling means the child\'s interests decide what is learned and when, so nothing is set out by year. What families do use is a store of good things to offer: books, kits, lessons, experiments, videos and people.'),
    ('What is the best curriculum for unschooling?', 'One you can open anywhere and close without guilt. Look for material sorted by topic and not by week, written so a child can start at any point, honest about what is known and what is argued over, and with things to do by hand.'),
    ('Do unschoolers use textbooks?', 'Some do, when the child wants one. A child who loves numbers may enjoy working through a maths book. The difference is that the child picked it up and can put it down.'),
    ('How do I know my child is learning enough?', 'Keep a short daily note of what your child did, asked and made. After a month, read it back: most parents are surprised. If you want a check against school, look now and then at what a class covers. DeepKids Gurukul keeps this record for you and can show it beside the school classes.'),
    ('Will my child be ready for Class 10 exams?', 'Many unschooled children take up books in the years before an exam and prepare for NIOS or Cambridge. A child who reads well, is at ease with numbers and knows how to find things out can usually cover an exam syllabus in much less time than school takes. It still takes steady work in those years.'),
    ('Is DeepKids Gurukul free?', 'The first week is free, and after that the app is a membership. Every lesson has a free preview on this site, and the printable worksheets and games are free.'),
]

def curriculum_page(by_class):
    n = sum(len(us) for c in CLASSES for us in by_class[c].values())
    nt = len({t for c in CLASSES for t in by_class[c]})
    title = 'Unschooling Curriculum: Do You Need One? What to Use'
    desc = cut(f'An unschooling curriculum is a menu, not a timetable. What to look for, how school subjects show up in daily life, and {n} science lessons you can open by interest, in any order.', 158)
    subjects = ''.join(f'<li><b>{esc(a)}</b>: {esc(t)}</li>' for a, t in [
        ('Maths', 'money at the shop, cooking measures, cricket scores and averages, board and card games, building to a size, train timetables.'),
        ('Language', 'stories read aloud, comics, letters and messages to relatives, signboards in two scripts, making up plays, keeping a diary.'),
        ('Science', 'the kitchen, the garden, the night sky, insects on the balcony, a torch and a mirror, anything taken apart.'),
        ('History and society', 'grandparents\' stories, old buildings in your town, festivals, coins and stamps, how the panchayat or the housing society makes rules.'),
        ('Art, music and the body', 'drawing, clay, stitching, singing, an instrument, dance, swimming, cycling, yoga.')])
    body = ['<header class="chero"><p class="eyebrow">Unschooling curriculum</p><h1>Unschooling curriculum: do you need one?</h1>'
            '<p class="lead">Strictly, unschooling has no curriculum: the child\'s interests decide what is learned. But a parent still needs good things to offer. What works is a menu to choose from, with no timetable attached. This page explains what to look for and what to use.</p></header>',
            '<section><h2>A menu, not a timetable</h2><p>A school curriculum says what to learn, in what order, by what date. An unschooling family turns that around. The child\'s question comes first, and the parent looks for something good to meet it. So the test of any material is simple: can you open it at the page your child is asking about, today, with nothing to finish first?</p>'
            '<p>Unschooling families have a word for leaving good things where a child will come across them: <b>strewing</b>. A book on the table, seeds on the windowsill, a map by the bed. A good store of lessons and activities is what you strew from.</p></section>',
            '<section><h2>What to look for</h2><ul class="pts">'
            '<li><b>Sorted by topic or interest</b>, not by week or term.</li>'
            '<li><b>Open at any point.</b> Each piece stands alone, so nothing has to be done first.</li>'
            '<li><b>Not locked by age.</b> A six year old who asks about black holes should get a true answer.</li>'
            '<li><b>Honest.</b> It says what is known, what is not, and where people see things differently.</li>'
            '<li><b>Things to do by hand</b>, with materials you already have.</li>'
            '<li><b>No marks.</b> Questions to talk over, not tests to pass.</li>'
            '<li><b>Easy to refuse.</b> Your child can say no, and nothing breaks.</li></ul></section>',
            '<section><h2>Where school subjects hide</h2><p>Parents often ask how the subjects get covered with no lessons. They are already in the day:</p><ul class="pts">' + subjects + '</ul>'
            '<p>Some families find that reading and maths need a little regular practice on top of this, and add ten or fifteen minutes a day. Others wait until the child asks. Both are common among unschooling families.</p></section>',
            '<section><h2>What DeepKids Gurukul offers unschooling families</h2><ul class="pts">'
            f'<li><b>{n} science lessons across {nt} topics</b>, each one whole: a story, big questions, an experiment or activity, and the different ways people have seen the idea.</li>'
            '<li><b>Picked by interest.</b> You name what your child loves, and the app brings matching units, a project and something to read. No timetable.</li>'
            '<li><b>Ideas told at up to five levels</b>, so a child can go as deep as they want. Nothing is held back for being too advanced.</li>'
            '<li><b>A new idea now and then</b>, offered gently, from outside the list.</li>'
            '<li><b>A record that keeps itself</b>, with units, cooking, sport, art and games all counted. If you want, you can see it beside what school classes cover.</li>'
            '<li><b>Works without AI</b>, on your phone.</li></ul>'
            '<p>Science is the most complete subject today, and more subjects are being added.</p>'
            f'<p><a href="/homeschool-science-curriculum-india/">See the science curriculum by topic</a> · <a href="{UN_IDEAS}">Ideas and activities by interest</a> · <a href="/learn/">Every lesson</a></p></section>',
            '<section><h2>If an exam is ahead</h2><p>Unschooling in the early years does not close the door to exams. Many families in India take up NIOS or Cambridge books when the child is older, and each DeepKids topic shows which NCERT, Cambridge and NIOS chapters it covers, so you can see what has already been met. '
            f'Our <a href="{GUIDE_PAGE}">guide to homeschooling in India</a> explains the boards.</p></section>']
    keys = 'unschooling curriculum, unschooling curriculum india, best curriculum for unschooling, unschooling resources, unschooling science curriculum, interest led curriculum, child led curriculum, strewing, unschooling without curriculum, unschooling app'
    return unschool_doc(title, desc, UN_CURR, 'Curriculum', body, CURR_FAQ, keys)

def build(pub):
    """Write the guide, the unschooling page and the class and age pages. Returns the page paths, for the sitemap."""
    by_class, plan, _ = load()
    docs = [(GUIDE, start_page()), (GUIDE_PAGE, guide_page(by_class, plan)), (UNSCHOOL, unschool_page(by_class)), (DEEP, deep_page())]
    docs += [vs_page(), deschool_page(), ideas_page(by_class), curriculum_page(by_class)]
    docs += [class_page(c, by_class, plan) for c in CLASSES]
    docs += [age_page(a, by_class, plan) for a in AGES]
    for path, doc in docs:
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
    return [p for p, _ in docs]
