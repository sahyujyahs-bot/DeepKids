# Handover (2026-11-26)

Branch: `claude/homeschooling-app-india-83y794`. Latest push: e74c5638. Working tree clean. No helpers or tests are running.

## Done and live (pushed)
- Search bar on Today; no-match shows "write me a mini lesson" (Sonnet, `12-live.js`) with a writing animation; the mini lesson goes into plan, history, refresher and started lists; free "request full lesson" button; ready lesson replaces the mini one (`replaceLive`).
- IAm chat step-by-step with all philosophies; chats stored (`iam_chats`); searches with no unit stored (`topic_gaps`); founder email on request via `unit-request` function.
- Khan videos on 329 units; 39 high-confidence non-Khan videos on 31 units ("More to watch", `app/content/explainers/`). 66 medium matches are NOT added.
- Six new Fable units (validated, in build): conductors-insulators L4, gravity-orbits L5, seasons L5, melting-solidifying L4, energy-transfers L4, volcanoes-earthquakes L4. Not home-tested; facts to check are in each unit's `playtest` note; art is text briefs only.
- Perspectives video (animated, voiced, 70 s): /tmp/sh/persp/video-two-v1.mp4 (container only, may be gone).

## Not done
- Final full browser test (`sh app/tests/run.sh`) on the last build was not completed (earlier run: 0 FAIL up to the last few checks). Run it first.
- Founder must add `FOUNDER_EMAIL` secret in Supabase (Edge Functions, Secrets). Until then request emails are not sent.
- Founder reviews three video veto lists (106 earlier; 109 in veto_list2.md; veto_list3.md = 39 live + 66 not added). Files were in the old session's scratchpad.
- Doc audit answer: writers read WRITER_BRIEF + EXAMPLES + SPEC_UNIT + one part card + validator; reviewers/rewriters do not read PLAYTEST.md / REWRITE_UNIT.md / BRIEF_UNIT.md; in-app generators use short built-in rules (`IAM_VOICE`, `livePrompt`), not the md files.
- 351 units still to write (285 planned-unwritten L4-5, 46 new science, 20 new social). Fable used ~1% of weekly limit per unit (~280K tokens each; the unit output is the main cost).

## Plan awaiting founder's yes (cheaper Fable writing)
1. One combined rules file (~8K tokens): WRITER_BRIEF + PHILOSOPHY + BRIEF_UNIT + playtest checks + part cards; all writers/reviewers/rewriters read only it + validator.
2. Fable writes only deep parts (roots with deep_truth, explanations, perspectives, open questions, 2-session spine); Sonnet writes routine parts (quiz, worksheets, warmup, games, buy list, activity steps); Haiku finds and verifies videos.
3. Batches of 3 units, measure, then scale. Ask founder (model, helper count, rough cost) before any helper job.

## Rules to keep
See CLAUDE.md. Founder pays per token: short plain replies, never Opus for helpers, no helper without her yes. Costs for families in INR only. Push only to the branch above, no PRs, commit trailers as before. End replies with the veto-list reminder.

## Latest (28 Nov): where things stand
- **Speed perspectives reel (vertical 1080x1920):** latest cut is v6 (3:16, founder's own voice, original music). Source, scripts and tools: `app/content/video/speed/` (README, `film_vertical.html`, `render.js`, audio scripts, recording script). File is in the chat only (not in the repo). Still open: Bhaskara caption wording ("planet" vs her "Earth"), length (3:16 is long), music unheard by me, ladder labels sometimes hidden by the climbing block.
- **GrowKaz Stickman plugin** (founder sent it; third-party, no licence file; read only, nothing installed). She has not chosen: try on one series video / borrow stick-figure rig / nothing.
- **NEXT TASK, approved by the founder: Whiteboard "Draw it out" player.** Not videos. A small player in the app reads a list of steps `{say, draw}` and draws them live (lines, arrows, circles, number line, handwritten words/sums) while the phone's own voice (`18-read-aloud.js`) speaks each `say`. Step 1: build the player once (own screen, notebook/night-sky look, IAm beside it, files per CLAUDE.md: feature file + `ACT` handlers + CSS in styles.css + wiring in `22-startup.js`). Step 2: make steps for units from existing explanations and diagrams by plain code, no AI; demo on the Speed unit (`sci.motion.speed.L4`). Step 3 later: AI writes the steps for a child's own question or homework photo (`SAMPLE.json`, `quick` tier first, Plus only, 80 calls/day), with the philosophy rules in the prompt. Do not copy ahaboard's look or words. No helpers without her yes.
- **Founder cost note:** this long chat made every message expensive (about 1% for two short messages). Start fresh sessions; keep replies short; do not re-read big files.
- Personal Instagram carousel post about "AI slop" was drafted (11 slides, in her voice); she may want slides designed (1080x1350, typographic).

## Whiteboard "Draw it out" (28 Nov): step 1 and step 2 built
- Player: `app/src/js/12-whiteboard.js` (steps `{say, draw, clear?}`, ops words/line/arrow/circle, voice from `18-read-aloud.js`, IAm beside the spoken line), CSS `.wb*` at the end of `styles.css`, test `app/tests/whiteboard.js` (in `run.sh`).
- Steps by plain code: `wbRateSteps(x)` makes them from an explanation that divides a distance by a time. The "Draw it out" button shows on those explanation cards only (Speed L4 has one: "Speed is the distance covered…"). More units need more step makers (same file), not more AI.
- Not done: step 3 (AI writes steps for a child's own question or photo). Founder has not yet seen it on a phone with a real voice; the test uses a pretend voice.
