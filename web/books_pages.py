"""The book shelf: /best-books-for-kids-in-india/ (every book, filtered by age and kind) and a page for each book at
/books/<id>/. The books live in app/content/books.json: add a book there and it appears here. Called by web/build_web.py.

Links are Amazon.in searches for the title and author, so they never go dead when a listing changes."""
import json, os
from unit_pages import ROOT, SITE, esc, cut, page
from seo_pages import BOOKS, GUIDE, faq_block, ld_for, cta, class_age_links

AMAZON_TAG = ''   # an Amazon Associates tag, if the founder joins the programme: it is added to every link and a disclosure is shown
KINDS = ['Picture books', 'Poems and rhymes', 'Chapter books', 'Stories from India', 'Science', 'Maths', 'History']
BANDS = [('3-5', 'Ages 3 to 5', 3, 5), ('6-7', 'Ages 6 to 7', 6, 7), ('8-10', 'Ages 8 to 10', 8, 10)]
book_path = lambda b: f'/books/{b["id"]}/'
age_text = lambda b: f'{b["ages"][0]} to {b["ages"][1]}'

BOOKS_FAQ = [
    ('Which books are best for Indian children?', 'Books that mirror their own world are a good place to start: Ruskin Bond, R. K. Narayan, Sudha Murty, Tulika and Pratham Books, and Amar Chitra Katha. Mix them with well-loved books from elsewhere, so your child sees both their own country and the wider world.'),
    ('How many books should a child read in a week?', 'There is no right number. Read aloud together every day, even for a child who reads alone, and let your child choose some of the books. Enthusiasm matters more than counting.'),
    ('Are these Amazon links safe?', 'Each link searches Amazon.in for the book, so you can compare editions and prices before you buy. Many of these books are also in public libraries, and Pratham Books\' StoryWeaver has thousands of free children\'s stories in many Indian languages.'),
    ('At what age should a child start reading chapter books?', 'Many children are ready around 6 to 8, but it varies. Keep reading aloud to them well past that age, because they can understand stories far above what they can read themselves.'),
]

def load_books():
    return json.load(open(os.path.join(ROOT, 'app', 'content', 'books.json')))

def amazon(b):
    q = (b['title'] + ' ' + b['author'].split(',')[0].split(' and ')[0]).replace(' ', '+').replace("'", '%27')
    return f'https://www.amazon.in/s?k={q}' + (f'&tag={AMAZON_TAG}' if AMAZON_TAG else '')

def buy_link(b, label):
    return f'<a class="btn sm" href="{esc(amazon(b))}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'

def card(b):
    ind = ' data-in="1"' if b['india'] else ''
    return (f'<li class="bk" data-lo="{b["ages"][0]}" data-hi="{b["ages"][1]}" data-kind="{esc(b["kind"])}"{ind}>'
            f'<a class="bkt" href="{book_path(b)}">{esc(b["title"])}</a><span class="note">{esc(b["author"])}</span>'
            f'<span class="bkm">Ages {age_text(b)} · {esc(b["kind"])}{" · From India" if b["india"] else ""}</span>'
            f'<span class="bkw">{esc(b["why"])}</span></li>')

FILTER_JS = """<script>(function(){var f={age:"",kind:"",india:""},items=[].slice.call(document.querySelectorAll(".bk")),n=document.getElementById("bkn");
function run(){var c=0;items.forEach(function(e){var lo=+e.dataset.lo,hi=+e.dataset.hi,ok=(!f.age||(lo<=+f.age&&hi>=+f.age))&&(!f.kind||e.dataset.kind===f.kind)&&(!f.india||e.dataset.in);e.hidden=!ok;if(ok)c++});n.textContent=c+" books"}
document.querySelector(".bkf").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var k=b.dataset.k,v=b.dataset.v;
f[k]=(f[k]===v)?"":v;[].forEach.call(document.querySelectorAll('.bkf [data-k="'+k+'"]'),function(x){x.setAttribute("aria-pressed",f[k]===x.dataset.v)});run()});run()})();</script>"""

def chips(k, items):
    return ''.join(f'<button type="button" aria-pressed="false" data-k="{k}" data-v="{v}">{esc(t)}</button>' for v, t in items)

def hub_page(books):
    title = 'Best Books for Kids in India: By Age, With Indian and International Picks'
    desc = cut('Best books for Indian kids, by age (3 to 10): picture books, chapter books, science, maths, history and stories from India and around the world. Pick by age and kind.', 158)
    b = ['<p class="crumbs"><a href="/">Home</a> › Best books for kids in India</p>',
         '<header class="chero"><p class="eyebrow">The DeepKids bookshelf</p><h1>Best books for kids in India</h1>'
         '<p class="lead">Picture books, chapter books, science, maths, history and stories, for children 3 to 10, picked for homeschooling families. We lean on writers and publishers from India, and add good books from around the world. Choose an age or a kind to narrow the shelf.</p></header>',
         '<div class="bkf"><div class="bkrow"><span class="note">Age</span>' + chips('age', [(str(a), str(a)) for a in range(3, 11)]) + '</div>'
         '<div class="bkrow"><span class="note">Kind</span>' + chips('kind', [(k, k) for k in KINDS]) + chips('india', [('1', 'From India')]) + '</div>'
         '<p class="note" id="bkn"></p></div>',
         '<ul class="bklist">' + ''.join(card(x) for x in books) + '</ul>',
         '<section><h2>Free reading for Indian children</h2><p>Pratham Books\' StoryWeaver has thousands of free illustrated stories in many Indian languages, and many public libraries lend children\'s books. Reading in your own language is as valuable as reading in English.</p></section>',
         '<section><h2>How to choose a book for your child</h2><ul class="pts"><li>Let your child choose some of the books, even ones you would not.</li><li>Read aloud every day, past the age they can read alone.</li><li>Try a book above their reading level to read together, and one below it for easy pleasure.</li><li>Keep a mix: stories, facts, poems and puzzles.</li></ul></section>',
         faq_block(BOOKS_FAQ), disclosure(), cta(), class_age_links(), FILTER_JS]
    ld = ld_for(title, desc, BOOKS, BOOKS_FAQ, [('Home', '/'), ('Best books for kids in India', BOOKS)])
    keys = "best books for kids in india, books for indian kids, children's books india, books for kids by age, best books for 8 year old india, best books for 6 year old, chapter books for kids india, science books for kids india, maths books for kids, history books for kids india, Ruskin Bond, Sudha Murty, books for homeschooling"
    return BOOKS, page(title, desc, BOOKS, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

def disclosure():
    return '<p class="note">' + ('Links are Amazon.in searches, and DeepKids may earn a small commission on purchases, at no extra cost to you. ' if AMAZON_TAG else 'Links are Amazon.in searches for each title. ') + 'Availability and prices change, so please check before you buy.</p>'

def book_page(bk, books):
    title = f'{bk["title"]} by {bk["author"]}: a book for ages {age_text(bk)}'
    desc = cut(f'{bk["title"]} by {bk["author"]}, for ages {age_text(bk)}. {bk["why"]} A pick from the DeepKids bookshelf for homeschooling families in India.', 158)
    more = [x for x in books if x['id'] != bk['id'] and x['kind'] == bk['kind']][:6]
    path = book_path(bk)
    b = [f'<p class="crumbs"><a href="/">Home</a> › <a href="{BOOKS}">Best books for kids in India</a> › {esc(bk["title"])}</p>',
         f'<header class="chero"><p class="eyebrow">{esc(bk["kind"])} · Ages {age_text(bk)}{" · From India" if bk["india"] else ""}</p><h1>{esc(bk["title"])}</h1>'
         f'<p class="lead">by {esc(bk["author"])}</p></header>',
         f'<section><h2>Why we picked it</h2><p>{esc(bk["why"])}</p><p>{buy_link(bk, "Find it on Amazon.in")}</p>{disclosure()}</section>',
         '<section><h2>More ' + esc(bk['kind']).lower() + '</h2><ul class="bklist">' + ''.join(card(x) for x in more) + '</ul>'
         f'<p><a href="{BOOKS}">See the whole bookshelf</a></p></section>',
         cta(), class_age_links()]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'Book', 'name': bk['title'], 'author': {'@type': 'Person', 'name': bk['author']}, 'url': SITE + path, 'audience': {'@type': 'PeopleAudience', 'suggestedMinAge': bk['ages'][0], 'suggestedMaxAge': bk['ages'][1]}, 'genre': bk['kind'], 'description': bk['why'], 'inLanguage': 'en'},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate([('Home', '/'), ('Best books for kids in India', BOOKS), (bk['title'], path)])]}]},
        ensure_ascii=False).replace('</', '<\\/')
    keys = f'{bk["title"]}, {bk["title"]} {bk["author"]}, books for {bk["ages"][0]} year olds, books for kids in india, {bk["kind"].lower()} for kids'
    return path, page(title, desc, path, '\n'.join(b), f'<script type="application/ld+json">{ld}</script>', keywords=keys, body_class='mid')

def build(pub):
    """Write the shelf and a page for each book. Returns the page paths, for the sitemap."""
    books = load_books()
    docs = [hub_page(books)] + [book_page(x, books) for x in books]
    for path, doc in docs:
        os.makedirs(os.path.join(pub, path.strip('/')), exist_ok=True)
        open(os.path.join(pub, path.strip('/'), 'index.html'), 'w').write(doc)
    return [p for p, _ in docs]
