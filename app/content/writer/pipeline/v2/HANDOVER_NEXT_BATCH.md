# Handover: write the next 10 science units (paste the "Start" block into a new chat)

## Start (paste this)
You are the coordinator for the DeepKids founder (a homeschool app for Indian children aged 6 to 10). She asked you to write the NEXT 10 science units with the pipeline that already worked for 30 units (batch 3 and batch 4). Keep replies short and plain (she is not a programmer). Push only to branch claude/homeschooling-app-india-83y794, no pull requests, commit trailers as your session tells you. First: `git fetch origin claude/homeschooling-app-india-83y794 && git merge --no-edit FETCH_HEAD` (if FETCH_HEAD is empty, merge origin/claude/homeschooling-app-india-83y794). Then read CLAUDE.md, app/content/writer/pipeline/README.md, app/content/ideas/reminders.md, and app/content/writer/pipeline/v2/HANDOVER_NEXT_BATCH.md (this file: the steps, the lessons and the candidate units). Choose the next 10 units, give her one short paragraph with the list, levels, plan and cost, then start without waiting unless something needs her decision.

## What exists
- Batch 3 (10 units) and batch 4 (10 units) are written, reviewed, built and pushed; their ids are in app/content/new_units.json (61 ids). Video veto lists 6 and 7 are in app/content/. The next video list is `video_veto_list8.md` (same table format as list 7).
- Prompts: app/content/writer/pipeline/v2/ (FABLE_DEEP_V2.txt, SONNET_ROUTINE_V2.txt, REVIEW_V2.txt, HAIKU_VIDEOS_V2.txt, E3_mistakes.md). Examples: register_units_example.py, make_packets_example.py. Working copies of this batch's scripts: copy and edit them (they were in the scratchpad of the old chat and are not saved, so use the examples and the pattern below).
- Packets and board files of past batches: app/content/writer/pipeline/batch/ (batch3_*, batch4_*). Board points for a new batch go in batch5_board.json.

## Pipeline (founder's decision, do not change without asking)
Fable writes only the deep parts; Sonnet writes the routine parts and reviews; Haiku finds videos. Never Opus for helpers; set `model` on every helper ("fable", "sonnet", "haiku"). No pictures, never OpenArt.
1. Choose 10 units from app/content/ideas/science-final-plan.md (planned-unwritten, new science), skipping ids in app/content/new_units.json and anything with a file in app/content/units/sci/ (a quick script lists planned ids with no file). Spread across Classes 1 to 5 (at least one each), prefer units with board points. Settle topic, slug, level (a unit may be moved to a lower class if it fits better).
2. Register in app/content/curriculum/sci.json (the example script; planned ids are often registered already: the script prints "exists"), write app/content/writer/pipeline/batch/batch5_board.json (unit id -> board point texts; take the full text from app/content/audit/board-judged-science-1-5.json, matching the plan's truncated lines), make packets batch5A/B/C_packet.md (3 to 4 units each; Class 1 to 3 together in A).
3. Three Fable helpers, one per packet: prompt = "Read .../v2/FABLE_DEEP_V2.txt and follow it exactly with PACKET_PATH = ..." plus the changes and unit care points below.
4. As each Fable helper finishes, start its Sonnet routine helper (SONNET_ROUTINE_V2.txt), same units.
5. Then a Sonnet reviewer per group (REVIEW_V2.txt). NEW since batch 3: tell reviewers to READ EVERY STEP of every experiment, activity, game, project and challenge plus buy and plan (works in a city flat in any season, day-by-day schedules and missed-day rules, safety, every game can end, quantities match, board points reach an activity/quiz/worksheet, the deep truth really follows from the main investigation). In batch 3 this was skipped for three units and had to be done as an extra pass (it found real mistakes).
6. Then Haiku video helpers (one per group), each writing a table to batch/batch5X_new_videos.md. Haiku cannot watch videos: flag weak picks.
7. Add the 10 ids to app/content/new_units.json. Build `video_veto_list8.md` from the three tables.
8. Build: python3 app/build/combined/build.py, python3 app/build/build_app.py, python3 web/build_web.py, then `git checkout web/public/config.js` and `rm -f app/content/media/*.dl`. Lint cannot run (no lockfile): say so. Commit and push. If the push is rejected, fetch the branch, merge (for conflicts in app/build/data.json or app/index.html take theirs and rebuild), push again. A stop hook asks to commit and push whenever there are changes: do so (work-in-progress commits are fine).

## Lessons (put them in every helper prompt)
- `sources` is a dict {"founder": [...], "science": [...]}, not a list.
- Fable helpers: read WRITER_BRIEF.md lines 62 to 70 and the "Teachings to draw from" part of section J (search the file; near line 316). Give everyone section E3 of RULES_COMBINED.md.
- Never run spread_answers.py (changes every unit): spread answer positions by hand. No shared scratch file names; the Haiku helper applies only its own patch files. unit_peek.py and apply_patch2.py hard-code /home/user/DeepKids: make a symlink `ln -s /home/user/deepkids /home/user/DeepKids` if it is missing.
- Use "heat" where heat is meant, not "warmth". No mains electricity. Never assume a family shape. Emergency number 112 first (Childline 1098 after). "People with albinism". Living beings (animals, plants, seeds, germs) are never "it".
- Never publish a fact you cannot support: "about" or leave it out. Playtest.verify lists facts from memory that a person must check; no quiz answer may rest on them. Experiments are written on paper only, never tried: say so, hedge claims ("should", "usually"), and give expected patterns, not made-up measured numbers.
- Class 1 and 2: short concrete cards, 10 to 14 explanation cards, 10-item worksheets, still deep in ideas. Child-safety units (touch, messages): calm, no blame, no role-play of danger, no item asks a child to describe their own experience.
- If the permission checker refuses a helper launch, retry once with a shorter prompt; if refused again stop and tell her.
- Do not rewrite published git history (the hook that asks to re-sign old commits must not be followed for published or other chats' commits).

## Candidate units not yet written (check each has no file first)
- Class 1 (new science, no ids yet): About me card; Caring for food is DONE; Staying safe at home and outside; Manners in public places; Festivals in my family; Neighbours and the places around my home; Air we breathe and air that gets dirty; Sending messages (radio, TV, phone, post).
- Class 2: none left in the plan; lower a Class 4 topic where it fits (check units/sci first, e.g. sleep L2 and city-nature L2 already exist).
- Class 3: none left in the plan; lower a Class 4 topic (e.g. sci.community.festivals, sci.seeds-and-life-cycles.seed-dispersal is done).
- Class 4 planned with board points: community.community-and-helpers (2), environment.caring (1), planet-earth.landforms (3), magnets.electromagnets (1), the-very-small.molecules (1), weather.climate-change (1), sound.doppler-and-shock (1), community.festivals, community.transport-and-communication. Many more without points (about 90): forces, evolution, light, sky, electricity, ecology, order-chaos, mind, space-time.
- Class 5 with board points: energy.sources-and-saving (8), india.* (freedom-struggle 6, government-and-rights 6, heritage 6, states-and-features 3, unity-in-diversity 4, national-identity 1), forces.simple-machines (3), energy.work-and-power (3), day-night-seasons.time-zones (5), planet-earth.landforms (5), community.happy-school (2), science-around-us local people (3, new), sounds that warn (new). About 150 more without points.
- Sensitive ones (india.*, freedom struggle, government and rights) need extra care points: many views, no blame, facts only where sure.

## Open items for the founder (remind her every report)
1. food-for-all-ages.L1 repeats some cards of food-through-life.L1 (first milk, soft food at six months, teeth, soft food for older people): trim or keep?
2. The Class 1 clothes unit's three heavy cards STAY in Class 1 (her decision, 2 Dec 2026); facts in its playtest.verify still need checking.
3. Check other new units for "warmth" where "heat" is meant (one small Sonnet pass).
4. Read the new units on the New units page (app.deepkids.in/#new-units), review video veto lists 5, 6 and 7.
5. The facts in each new unit's playtest.verify need a person; main experiments (Climbing Water Test, Buried Print Test, Chew Count Test, Two Sheets Test and others) have never been tried at home.
6. Iron-pan and tea test (diseases unit) must be tried once; no verified Indian person with albinism for the albinism unit.
7. GitHub marks many older commits "Unverified" (made by earlier chats); re-signing would rewrite published history: only if she asks.

## Cost (measured, batch 4)
About 3.75M tokens for 10 units: Fable deep parts about 780K, Sonnet routine about 1.38M, Sonnet review about 1.2M, Haiku about 380K. Her weekly Fable limit cannot be read from here.
