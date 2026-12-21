# Handover: write the next 20 science units (batch 20), review them, and push to live

You are the coordinator for the DeepKids founder (homeschool app, children 6 to 10, India). She is not a programmer: short, plain replies. Commit trailers as your session tells you. A stop hook asks you to commit and push when there are changes: do so (if a push is rejected: `git fetch origin claude/homeschooling-app-india-83y794`, `git merge --no-edit FETCH_HEAD`, push again). No pull requests. Push only to `claude/homeschooling-app-india-83y794` (a push to this branch is what deploys the app: see CLAUDE.md).

## Approval (do not ask again, do not wait)
On 12 Dec 2026 the founder wrote: "Check the 4 you mentioned. And then start new writing of 20 more units in our usual plan - fable sonnet haiku." Earlier: "Be prudent with tokens. Doesn't mean change models without asking me. Don't wait for me." So: write all 20, review, fact check, draw, find videos, build, push to live, with no questions, using the usual plan and EXACTLY these models, never changing them without her say-so, never Opus:
- **Fable**: deep parts (step 1) and the second fact check (step 6).
- **Sonnet**: routine parts, review plus first fact check, drawings.
- **Haiku**: videos only.
If a helper launch is refused or Fable is out of budget, do NOT switch models: stop that step, finish everything else you can, and say in your final report exactly what is waiting and why. (Before a Fable job tell the founder in one line how many helpers; she has already approved this whole job.) Fable stopped once by a safety filter on a synthetic-biology unit: the retry with a "principles and ethics only" brief worked.

## First
1. `git fetch origin claude/homeschooling-app-india-83y794`, `git merge --no-edit FETCH_HEAD`. `ln -sfn /home/user/deepkids /home/user/DeepKids` (apply_patch2.py needs it).
2. Read CLAUDE.md, `app/content/writer/pipeline/v2/FOUNDER_RULES.txt`, `E3_mistakes.md`, `LESSONS_BATCH19.txt` (all lessons, read it fully), `app/content/WRITER_BRIEF.md` (the writer rules, including teaching flow: each card builds on the one before, no random jumps, no dumping). Prompts for the steps are in `FABLE_DEEP_V2.txt` (deep parts; Sonnet does it now), `SONNET_ROUTINE_V2.txt`, `REVIEW_V2.txt`, `FACTCHECK_V2.txt`, `FACTCHECK_PASS2.txt`, `HAIKU_VIDEOS_V2.txt`, `app/content/writer/pipeline/DRAW_PROMPT.txt`.

## The 20 units (all Class 5; packets already made: `app/content/writer/pipeline/batch/batch20{A..E}_packet.md`, board file `batch20_board.json` (empty is fine))
- A (light and space): `sci.light.light-fingerprints.L5`, `sci.light.lasers.L5`, `sci.sky.moons-asteroids-comets.L5`, `sci.sky.other-worlds.L5`
- B (Earth over time, spinning): `sci.weather.climate-change.L5`, `sci.weather.ice-ages.L5`, `sci.day-night-seasons.rhythms-of-nature.L5`, `sci.motion.spinning.L5`
- C (chemistry): `sci.chemistry.bonds.L5`, `sci.chemistry.kinds-of-reactions.L5`, `sci.chemistry.reaction-speed.L5`, `sci.chemistry.electrochemistry.L5`
- D (life chemistry and genes): `sci.life-chemistry.enzymes.L5`, `sci.life-chemistry.energy-currency.L5`, `sci.genetics.dna-and-rna.L5`, `sci.genetics.mutations.L5`
- E (mind, forces, charge): `sci.mind.thinking-without-brains.L5`, `sci.mind.sense-of-self.L5`, `sci.forces.four-forces.L5`, `sci.electricity.storing-charge.L5`

Before each unit check there is no `app/content/units/sci/<id>.json` (other chats also write units). If one exists, swap it for another missing Class 5 subtopic (compare `subtopic_levels` in `app/content/curriculum/sci.json` with the files). Class 5 units sit above older lower-class units: point in one line, never repeat. Group risks to tell every helper: lasers: no laser pointer use, never at eyes or animals, only safe light sources (torch, phone torch kept off eyes), never look at the Sun; light-fingerprints: no flame tests or burning chemicals at home, use a CD/torch spectrum only; chemistry C: no strong acids or bases, no mixing household cleaners (bleach etc.), no flame, no boiling, batteries only (no mains electricity), electrochemistry with a lemon/potato battery or a nail-and-salt-water rust trial only; climate and ice ages: honest, hopeful, never scary, many views and India first (monsoon, glaciers, coastlines, farmers' knowledge), no age-gating, no blaming families; genetics and DNA: cells and DNA are he/she/they never "it"; no eugenics or ranking of people; family shapes never assumed (adoption, donors, step-families); no DNA extraction with unsafe chemicals; sense-of-self and thinking-without-brains: consciousness is not only human, plants/fungi/slime moulds/cells treated with care, no diagnosing a child, kind about hard feelings (112 only for emergencies; a trusted grown-up); four-forces: no false simplifying; mutations: not scary, not "defects", disability not framed as mistake.

## Steps (what worked in batches 17 and 18)
1. **Deep parts**: five FABLE helpers (model "fable") in parallel, one per packet: "Read .../v2/FABLE_DEEP_V2.txt and follow it exactly with PACKET_PATH = ...batch20X_packet.md. Also read E3_mistakes.md, FOUNDER_RULES.txt, LESSONS_BATCH19.txt, CLAUDE.md, WRITER_BRIEF.md. Depth, clarity, a clean teaching flow: this matters more than speed. Extra for this group: ... (safety lines for the topic). Report files written, main investigation per unit, every risk flagged." Each writes 4 deep-only files (they can print "(0 min)" from validate_unit.py; that is normal). Stories should be about 700 words; two units came out short or long before.
2. **Routine parts**: as each deep helper finishes, one Sonnet helper per group: "Read SONNET_ROUTINE_V2.txt and follow it for the four units ... Board file batch20_board.json. Also FOUNDER_RULES, E3, LESSONS_BATCH19, CLAUDE.md. Read each file once. First lengthen or trim stories to about 700 words. Main investigations (named steps kept; recompute all numbers by program): ... Risks: ..." Pass on every risk the deep helper reported. Tell them to run `validate_unit.py` until OK and to fix deep-field complaints too. `apply_patch2.py` restores a file when the checker is not OK, so write routine parts first, then patch.
3. **Review + first fact check**: one Sonnet helper per group (same four units): "Review and first-fact-check ... do v2/REVIEW_V2.txt then v2/FACTCHECK_V2.txt, specific claims first (WebFetch/PubMed/reference pages first; web search is limited). READ EVERY STEP of every experiment, activity, game, project, challenge, buy and plan; check ALL answer keys by hand AND by program; recompute every number; simulate all games; challenge materials as {item,qty,buy} dicts; SAFETY AUDIT first; fix remaining deep-part complaints; founder's rules ..." with the group's special risks.
4. **Drawings**: Sonnet helpers, at most 3 diagrams per unit, up to 8 units per helper (`app/build/art_slots.py -v --unit <id>`, `app/build/add_drawing.py`; `setup.<exp>.<step>` keys for experiment set-up cards; own SVG code; no faces on non-human beings or things; leave slots empty that need people or animals; check numbers against the unit's CURRENT text).
5. **Videos**: ONE Haiku helper for all 20 (`HAIKU_VIDEOS_V2.txt`), table to `app/content/video_veto_list23.md` (lists up to 22 exist). Grep lists 18 to 22 so no video repeats. Judge by title and description; blanks are better than poor matches.
6. **Second fact check**: FABLE (model "fable"), `FACTCHECK_PASS2.txt`, three helpers of 6 to 8 units, about 100 searches each; read reference pages first; note that `apply_patch2.py` needs the `/home/user/DeepKids` link.
7. **Register and build**: add the 20 ids to `app/content/new_units.json` (sorted list under "ids") (do NOT add them to "not_fable": Fable wrote these) (Check no `materials` lists are mixed (all {item,qty,buy} dicts) and `python3 app/build/validate_unit.py` prints OK for all 20. Build: `python3 app/build/combined/build.py`, `python3 app/build/build_app.py`, `python3 web/build_web.py`, then `git checkout web/public/config.js` and `rm -f app/content/media/*.dl`. Commit `app` and `web` (the built `app/units/*.json` and `web/public` are tracked; `app/index.html` and `app/build/data.json` are not). Lint cannot run (no lockfile): say so. Push (this is the live deploy; the founder has approved it).
8. **Final report** to the founder in short plain words: the units, what review and fact checks corrected (the ones that mattered), images, videos, what needs a person, what to read first on app.deepkids.in/#new-units, tokens (no figure unless you have one).

## Working rules
- Commit and push after each step (the stop hook asks); other chats merge into the same branch, so fetch and merge before pushing.
- Other chats' builds can pick up your in-progress units; finish routine parts quickly after the deep parts.
- Helpers must not git commit or push; you do.
- Do not rewrite git history. Never overwrite a written unit.
- If a helper reports a safety-critical problem (a step a child could be hurt by, a false claim about medicine or safety), fix it before building.

## Open items for the founder (remind her in the final report)
1. Video veto lists 15 to 21 (and older ones): nobody has watched the videos.
2. Home trials of the main experiments in batches 17 to 19.
3. Scripture and old-text wordings that need a reader of the text.
4. Diagram slots that show people or animals are still empty.
5. Older: the "warmth" versus "heat" sweep; 19 older units without a verify list; some Class 5 cards in batch 18 partly repeat Class 4.
6. When Maths or History opens: ask her how the Unschooling Today board should work with several subjects.
7. About 70 Class 5 units remain after this batch (`subtopic_levels` in `app/content/curriculum/sci.json` against `app/content/units/sci/`).
