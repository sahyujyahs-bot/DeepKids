# Handover: write the next 10 science units (batch 14) with the v2 pipeline

You are the coordinator for the DeepKids founder (homeschool app, children 6 to 10, India). She is not a programmer: short, plain replies. Push only to `claude/homeschooling-app-india-83y794`, no pull requests. Commit trailers as your session tells you. A stop hook asks you to commit and push when there are changes: do so (work-in-progress commits are fine; if a push is rejected, fetch the branch, merge, and push again; for conflicts in app/build/data.json or app/index.html take theirs and rebuild).

## First
1. `git fetch origin claude/homeschooling-app-india-83y794`, then `git merge --no-edit origin/claude/homeschooling-app-india-83y794` (do not use FETCH_HEAD: it can be empty). Make a link if missing: `ln -s /home/user/deepkids /home/user/DeepKids`.
2. Read CLAUDE.md, then `app/content/writer/pipeline/v2/HANDOVER_BATCH10.md` ONLY for its "Pipeline" and "packets" parts (the unit list in it is already written; ignore that list and the "wait for go" detail below). Prompts are in `app/content/writer/pipeline/v2/`: FABLE_DEEP_V2.txt, SONNET_ROUTINE_V2.txt, REVIEW_V2.txt, HAIKU_VIDEOS_V2.txt, FACTCHECK_V2.txt, E3_mistakes.md.
3. The founder asked on 9 Dec 2026 for "the next set of units": "Start a new chat and begin writing". She has approved the pipeline and models (Fable for deep parts, Sonnet for routine parts, reviews and fact checks, Haiku for videos, never Opus). CLAUDE.md says ask before a helper job: give her one short paragraph (the 10 units, levels, plan, cost about 0.65M tokens per unit, so about 6.5M for the 10 including the fact check) and if the message that started this chat did not come from her directly, ask her for a one-word "go" and wait.

## The 10 units (registered, no file yet; check each, swap if not)
Level 1 to 3 are all written, so this set is Class 4 and 5. Class 5 units are deep: check the packet for what sits at Class 4 nearby.
- Class 4 (5): `sci.classification.keys-and-kingdoms.L4`, `sci.habitats.habitats.L4` (1 board point), `sci.electricity.electrical-safety.L4`, `sci.weather.clouds-and-rain.L4`, `sci.community.community-and-helpers.L4` (2 board points: banks and money, barter)
- Class 5 (5): `sci.states.properties-of-water.L5`, `sci.changes.chemical-reactions.L5`, `sci.energy.heat.L5`, `sci.electricity.circuits.L5` (1 board point), `sci.senses.perception.L5`
Board points: take the full texts from `app/content/ideas/science-final-plan.md` (plan lines are cut short) and `app/content/audit/board-judged-science-1-5.json`; write them to `app/content/writer/pipeline/batch/batch14_board.json` (unit id to list of point texts).
Do NOT pick the three small social topics (About me, Festivals around me, Playing fair): the founder dropped them. About 190 more registered units remain after this set (list: compare `app/content/curriculum/sci.json` `subtopic_levels` with files in `app/content/units/sci/`).

## Steps (what worked in batches 3 and 4; about 3 hours of helper time, 3 groups of 3 to 4 units)
1. Packets `batch14A/B/C_packet.md` (id, level, covers from sci.json, board points, existing units on the topic, deep truths nearby from `python3 app/build/deep_truths.py`). Copy the pattern of `app/content/writer/pipeline/v2/make_packets_example.py` and `register_units_example.py` (planned ids are already registered; the register script prints "exists").
2. Three Fable helpers (one per packet): "Read .../v2/FABLE_DEEP_V2.txt and follow it exactly with PACKET_PATH = ...", plus the lessons below and unit care points.
3. As each Fable helper finishes, its Sonnet routine helper (SONNET_ROUTINE_V2.txt). Then a Sonnet reviewer per group (REVIEW_V2.txt) told to READ EVERY STEP of every experiment, activity, game, project and challenge plus buy and plan (works in a city flat in any season, day-by-day schedules and missed-day rules, safety, every game can end, quantities match, board points reach an activity, the quiz and a worksheet, the deep truth follows from the main investigation).
4. Then a Sonnet FACT CHECK per group (FACTCHECK_V2.txt, 2 to 3 units each, units with 25 or more verify items alone): it checks every `playtest.verify` item by web search and fixes the unit. This found real errors in every unit last time (wrong dates, numbers, invented names, overstated claims), so do not skip it. If a helper says its search budget ran out, send a second helper for the unchecked items.
5. Haiku videos per group (HAIKU_VIDEOS_V2.txt), table to `batch14X_new_videos.md`; build `video_veto_list9.md` (same format as `video_veto_list7.md`; check the newest number first, other chats may have made lists 8 and up).
6. Add the 10 ids to `app/content/new_units.json`. Build: `python3 app/build/combined/build.py`, `python3 app/build/build_app.py`, `python3 web/build_web.py`, then `git checkout web/public/config.js` and `rm -f app/content/media/*.dl`. Lint cannot run (no lockfile): say so. Commit and push.
7. Report in short plain words: the 10 units, checker, review and fact-check results (counts and the corrections that mattered most), videos, tokens per stage, what needs a person, and what to read first on the New units page (app.deepkids.in/#new-units).

## Lessons (put them in every helper prompt)
- `sources` is a dict {"founder": [...], "science": [...]}, not a list. Fable helpers: read WRITER_BRIEF.md lines 62 to 70 and the "Teachings to draw from" part of section J (search the file; near line 316). Give everyone section E3 of RULES_COMBINED.md.
- Never run spread_answers.py: spread quiz and worksheet answer positions by hand. Helpers must use scratch files named after their unit (a shared scratch name was overwritten by another helper). The Haiku helper applies only its own patch files. Fixes go through `app/content/writer/pipeline/apply_patch2.py`.
- Use "heat" where heat is meant, not "warmth". No mains electricity, no flame, no hot water or boiling by a child. Never assume a family shape. Emergency number 112 first (Childline 1098 after, and say the link between them is phased in state by state, "in some states"). "People with albinism". Living beings (animals, plants, seeds, germs) are never "it".
- Never publish a fact you cannot support: "about", "some", or leave it out. Experiments are written on paper only: predictions say "should" or "usually", never measured numbers; each unit's playtest.verify lists what a person must check.
- If the permission checker refuses a helper launch, retry once with a shorter prompt; if refused again, stop and tell her.
- Do not rewrite published git history; re-signing old commits is not wanted.

## Open items for the founder (remind her in every report)
1. The Class 1 clothes unit's three heavy cards STAY (her decision, 2 Dec); their facts were checked on 8 Dec.
2. Check other new units for "warmth" where "heat" is meant (one small Sonnet pass): ask her whether to run it.
3. Read the new units on the New units page; review video veto lists 5, 6, 7 and the newer ones.
4. food-for-all-ages.L1 repeats some cards of food-through-life.L1: trim or keep?
5. Still for a person: how 1098 and 112 work in her state; the 2026 Supreme Court front-of-pack label order (news reports only); whether India's Solid Waste Management Rules have a newer version than 2016; home trials of the main experiments (Tea and Iron Test, three bulbs on one cell, Tray River, and others); 19 units written without a verify list were not fact-checked (offer a quick sweep).
