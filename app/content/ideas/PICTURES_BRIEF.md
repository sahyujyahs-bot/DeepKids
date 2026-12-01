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

## Progress log (28 Nov to 1 Dec 2026, first chat)
- **Counter:** `python3 app/build/art_slots.py [--top N] [--unit <id>] [-v]` lists empty slots (cover, intro, roots, terms, explanations, stories). 10,398 empty of 17,218 on 1 Dec (started at 10,599).
- **Done with code-drawn diagrams (about 230 pictures):** insects L3, plants photosynthesis L4, light what-is-light L4, plants what-plants-need L4, motion speed L4, forces everyday-forces L4, materials testing-materials L4, senses more-senses L4. The scripts are in `app/build/drawings_py/` (`insects_l3.py` has the shared helpers; `render_svg.js` turns the SVGs into PNGs; each unit has its own script). Way of working that was cheap: read the unit's empty briefs with `art_slots.py --unit`, pick the ones that are diagrams, objects or graphs, write one script per unit, render, look at ONE contact sheet, fix, then `add_drawing.py <unit> <key> <png> --replace`, validate, `combined/build.py`, `build_app.py`, commit, push.
- **Free photos:** iNaturalist works (`free_images.py search inat "<name>" 3 sheet.jpg`, then `slot`), but only about 2 of 8 searches gave a good match; snakes and insects in particular come out small or wrong. Not worth more than a quick try for named animals or plants.
- **Canva:** the connector's image quota ran out after 3 images (it does not match her monthly allowance), `generate-image` only returns a 199 px preview, and `create-design` re-imagines the picture instead of keeping it. Do not use it. Scenes with people and the weak snake/fish slots are still empty.
- **Left:** the rest are mostly children, farmers, classrooms and other scenes (cannot be drawn well in code). Diagram-heavy units not yet done: how-we-know.fair-tests L4, planet-earth.soil-and-crops L4, materials.using-materials L4, and the Class 5 units (check with `art_slots.py --top 60`). Several units still have a few diagram slots left (check with `--unit`). The Class 1 and 2 units have simple object slots that a code-drawn flat picture can do, too.
- Her wishes: short plain replies, very few tokens, no helpers/subagents without her yes, push only to `claude/homeschooling-app-india-83y794`, no pull requests.
