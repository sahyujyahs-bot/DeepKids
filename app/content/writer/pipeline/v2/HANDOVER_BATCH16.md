# Handover: write the next 20 science units (batch 16) with the v2 pipeline

You are the coordinator for the DeepKids founder (homeschool app, children 6 to 10, India). She is not a programmer: short, plain replies. Push only to `claude/homeschooling-app-india-83y794`, no pull requests. Commit trailers as your session tells you. A stop hook asks you to commit and push when there are changes: do so (work-in-progress commits are fine; if a push is rejected, fetch the branch, merge, push again).

## Approval (do not ask again)
The founder asked on 11 Dec 2026, in the coordinator chat that wrote batches 14 and 15: "start another chat and get them to start writing the next 20 units". She has approved the pipeline, the models and the cost: Fable for the deep parts and the second fact check, Sonnet for routine parts, review plus first fact check, and drawings, Haiku for videos, never Opus; about 10M tokens for 20 units, plus about 2M for the second fact check. She asked to be prudent with tokens. Start with one short paragraph to her (the 20 units, plan, cost), then begin: do not wait for a "go" unless you want to change units, models or cost.

## First
1. `git fetch origin claude/homeschooling-app-india-83y794`, then `git merge --no-edit origin/claude/homeschooling-app-india-83y794`. Make a link if missing: `ln -s /home/user/deepkids /home/user/DeepKids`.
2. Read CLAUDE.md. Prompts are in `app/content/writer/pipeline/v2/`: FABLE_DEEP_V2.txt, SONNET_ROUTINE_V2.txt, REVIEW_V2.txt, FACTCHECK_V2.txt, FACTCHECK_PASS2.txt, HAIKU_VIDEOS_V2.txt, E3_mistakes.md, FOUNDER_RULES.txt (her rules, restated 9 Dec: give this file to EVERY helper), and `app/content/writer/pipeline/DRAW_PROMPT.txt`.

## Never overwrite a written unit
Other chats also write units. Before each unit check there is no `app/content/units/sci/<id>.json`, and check `git log origin/claude/homeschooling-app-india-83y794 --oneline | grep -i <topic>` and `ls app/content/writer/pipeline/batch | tail` for work in progress.

## The 20 units (registered, no file yet on 11 Dec; check each, swap if not)
This finishes Class 4 (16 units) and adds 4 Class 5 units.
- A: `sci.forces.how-toys-work.L4`, `sci.light.lasers.L4`, `sci.chemistry.reaction-energy.L4`, `sci.community.transport-and-communication.L4`
- B: `sci.sky.sun-moon-stars.L4`, `sci.sky.other-worlds.L4`, `sci.space-time.dimensions.L4`, `sci.space-time.relativity.L4`
- C: `sci.health.exercise-and-rest.L4`, `sci.me-and-others.human-nature.L4`, `sci.genetics.reading-genomes.L4`, `sci.frontiers.medicine-of-tomorrow.L4`
- D: `sci.how-we-know.science-and-right-wrong.L4`, `sci.order-chaos.cause-and-effect.L4`, `sci.order-chaos.zero-sum.L4`, `sci.community.festivals.L4`
- E: `sci.states.particles.L5`, `sci.energy.heat-moves.L5`, `sci.states.expanding-when-hot.L5`, `sci.energy.transfers.L5`
Notes: the founder dropped the Class 1 "Festivals around me"; `sci.community.festivals.L4` (festivals of the sky and the seasons) is a different unit, but tell her it is in the set so she can drop it. Group E sits above units written in batches 14 and 15 (`sci.energy.heat.L5`, `sci.states.expanding-when-hot.L4`, `sci.energy.engines-and-fridges.L4`): point to them in one line, never repeat. `sci.light.lasers.L4`: no laser pointer in any child's hand. About 140 units remain after this set, all Class 5 (compare `subtopic_levels` in `app/content/curriculum/sci.json` with the files in `app/content/units/sci/`).

## Steps (what worked in batches 14 and 15; about 4 hours)
1. Packets: copy `v2/make_packets_batch15.py` (change the groups and the 15 to 16; it also builds `batch16_board.json` from the board audit). Commit and push.
2. Five Fable helpers in parallel, one per packet: "Read .../v2/FABLE_DEEP_V2.txt and follow it exactly with PACKET_PATH = ..., also read E3_mistakes.md and FOUNDER_RULES.txt", plus the lessons below. Each takes about 25 minutes and 0.27M tokens.
3. As each finishes, its Sonnet routine helper (SONNET_ROUTINE_V2.txt, batch board file, FOUNDER_RULES.txt; name the main investigations from the Fable report and pass on every risk it flagged). About 30 minutes, 0.5M each.
4. Then ONE Sonnet helper per group that does the review (REVIEW_V2.txt) and then the first fact check (FACTCHECK_V2.txt, specific claims first). Tell it to READ EVERY STEP of every experiment, activity, game, project, challenge, buy and plan, to check all maths and every answer key by hand and by program, and to simulate the games. About 0.6M each.
5. Then drawings (Sonnet, DRAW_PROMPT.txt, at most 3 diagrams per unit, 8 units per helper, own SVG helper code; `art_slots.py -v --unit <id>` and `add_drawing.py` are in `app/build/`; no faces on non-human beings or things; skip the anidoodle skill) and videos (one Haiku helper for all units, HAIKU_VIDEOS_V2.txt, table to the next free `app/content/video_veto_listNN.md`: lists up to 17 exist).
6. Second fact check: Fable helpers, 8 to 10 units each, FACTCHECK_PASS2.txt. Each helper has only about 200 web searches: the prompt tells it to read reference pages directly (WebFetch, PubMed) first.
7. Add the ids to `app/content/new_units.json`. Build: `python3 app/build/make_data.py` (only if `app/build/data.json` is missing), `python3 app/build/combined/build.py`, `python3 app/build/build_app.py`, `python3 web/build_web.py`, then `git checkout web/public/config.js` and `rm -f app/content/media/*.dl`. Commit `app` and `web` (the built `app/units/*.json` and `web/public` are tracked; `app/index.html` and `app/build/data.json` are not). Lint cannot run (no lockfile): say so. Push.
8. Report in short plain words: the units, what review and fact checks corrected (the ones that mattered), images, videos, tokens, what needs a person, what to read first on app.deepkids.in/#new-units.

## Lessons (put them in every helper prompt)
- `sources` is a dict {"founder": [...], "science": [...]}. Never run spread_answers.py. Scratch files named after the unit. Fixes go through `app/content/writer/pipeline/apply_patch2.py` with a new patch file name each pass.
- "Heat", not "warmth". No mains electricity, no flame, no hot water or boiling by a child, never look at the Sun. Never assume a family shape. 112 first. Living beings, cells, DNA, enzymes are never "it". Humans are animals: "non-human animals", never "humans and animals". No anthropomorphism, also in jokes. Women lead. Clean teaching flow: each card builds on the one before.
- Never publish a fact you cannot support. Experiments are written on paper only: "should", "usually"; `playtest.verify` lists what a person must check.
- What reviews caught in batches 14 and 15, so tell reviewers to look for it: experiments that cannot work (a test compared with the wrong thing; a set-up too big for a table; the guesser able to see the answer), about 30 wrong answer keys in two units, quantities that do not match, a wrong safety line, card descriptions leaning on "the card before".
- If the permission checker refuses a helper launch, retry once with a shorter prompt; if refused again, stop and tell her.
- Do not rewrite published git history.

## Open items for the founder (remind her in every report)
1. Video veto lists 15, 16 and 17 (and older ones) need her eye: nobody has watched the videos.
2. Home trials of the main experiments in batches 14 and 15 (Katori Test, Starch Hunt, Rubber Band Heat Pump, CD Rainbow Test, Paved Ground Test, Straw Hydrometer, One-Fifth Test, and others).
3. Scripture and ancient-text wordings that need a reader of the text (Brihadaranyaka, Tirukkural, Tolkappiyam, Rig Veda lines): units paraphrase them.
4. Diagram slots that show people or animals are still empty in the new units.
5. Older: the "warmth" versus "heat" sweep; 19 older units written without a verify list; the Class 1 clothes unit's three heavy cards stay (her decision).
6. When Maths or History opens: ask her how the Unschooling Today board should work with several subjects.
