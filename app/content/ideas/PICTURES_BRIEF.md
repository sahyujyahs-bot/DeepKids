# Fill the empty pictures in our units: brief for the new chat (read first)

Founder: she/her, not a programmer, pays per token. Short plain replies. **No helper/subagent without her yes** (ask model, count, rough cost first; Haiku for lookups, Sonnet for drawing; never Opus). Read `CLAUDE.md` first (images rules: public domain, CC0, CC BY or Unsplash only, free, with credit shown where the picture is shown; non-commercial or share-alike books are reference only).

## Goal
Fill as many empty picture slots as possible in the units, **free pictures first, then drawings**. Count on 27 Nov (see `app/content/ideas/open-list.md`): of 16,084 slots with a brief (cover, opening, roots, cards, flashcards, story), **9,960 have no picture** (Class 1: 491 of 908 missing; Class 2: 705/1,649; Class 3: 1,591/5,673; Class 4: 4,236/4,616; Class 5: 2,937/3,238). 28 Class 4/5 units have no pictures at all (20 more were done: the 20 new units). Work the units with the most empties first, in batches of about 10 units so she can stop it.

## Tools already in the repo (read their `--help`/header before use)
- `app/build/picture.py` (slot records), `app/build/free_images.py` (free photo search with credit), `app/build/book_images.py` (figures from the CC BY open books listed in `app/content/books/free_books.json`; caption regex matches FIG/FIGURE), `app/build/add_drawing.py <unit> <key> <png> --replace --credit "..."` (puts a drawing in a slot), `app/build/add_art.py`, `app/build/pictures_to_redo.py`, `app/build/drawings/`.
- Units: `app/content/units/sci/<id>.json`, picture records `<id>.art.json` (ignored lock files in `.gitignore`), media in `app/content/media/img/<id>/`. Slot keys: `intro, summary, roots.0, expl.N, term.N, story/story.N, flow.*, setup.*`.
- Not in the repo (lived in an old scratchpad; rebuild if you need them): `art_slots.py` (counts empty slots per unit), `auto_pics.py`. Write a small counter first from the `.art.json` records.

## What the earlier work learned (do not repeat the mistakes)
- **Free photos fill under 8% of slots** (low yield; automatic choosing by a cheap model mismatched pictures, so a person or Sonnet must look at the picture beside its brief). Remove mismatches rather than keep them. Use the **Unsplash connector** (photos and illustrations) if connected, the **Wikimedia Commons API** (reachable from the container; always read the licence from `extmetadata`, only PD/CC0/CC BY, keep the author in the credit), iNaturalist/NASA (credit required). Openverse needs a key she cannot easily get ("do what you can").
- **Diagrams, anatomy, physics and flashcards: code-drawn SVG/PNG diagrams work well** and are accurate. Look at a contact sheet before adding; typical flaws seen: crowded labels, wrong leader lines, unlabeled numbers.
- **Scenes and people:** the Canva path worked (generate-image, then create-design with the image as a reference, export as pdf, `pdftoppm`, crop, `add_drawing`) but takes about 6 tool calls per picture and uses **her Canva allowance (count unknown: ask her before starting)**. **OpenArt has only about 45 credits; do not use it** unless she says so (and ask which project/folder first).
- Philosophies apply to every picture: India first, women and underdogs shown, many views, living beings are never "it", no human-centred or patriarchal framing, no age-gating, no false simplifying. Indian children and families should look specific and warm, not stock.
- Always add the credit line, always check the picture matches its slot's brief, never put a picture with unclear licence in.
- Commit only validated units (`python3 app/build/validate_unit.py <file>`), rebuild with `python3 app/build/combined/build.py` and `python3 app/build/build_app.py`, `cd app && npm run lint` must stay at 0 problems. Push only to branch `claude/homeschooling-app-india-83y794`, no pull requests. Never change built files by hand.

## Plan (small steps, ask before each spend)
1. One short paragraph to her: what you will do first and the rough count you expect.
2. Rebuild the slot counter and give her the table (class, unit, empties). Pick the first batch of about 10 units.
3. **Free first:** find and fill free pictures for that batch (Unsplash, Wikimedia, iNaturalist, NASA, open books), then look at a contact sheet of what you added.
4. **Then drawings** for what is left: code-drawn diagrams yourself; scenes only after she gives the Canva go-ahead and number. Ask her model/helper/cost before any helper job.
5. Send her a before/after count and a contact sheet; commit and push; repeat the next batch only with her yes.
