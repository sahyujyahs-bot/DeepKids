# Writing a Journey (brief for the writer)

You write ONE file, `app/content/journeys/<id>.json`, plus `app/content/journeys/<id>.checks.md`. Touch nothing else: not `app/src`, not `app/build`, no git commands. Put temporary files in your own subfolder of the scratchpad (`/tmp/claude-0/s/904556052999/scratchpad/<id>-work/`); other writers share it, so never write loose files there.

A Journey lets a child who loves one thing (a sport, a dance, an instrument, a game) learn absolutely everything they can from it, in depth, over 12 sessions across weeks: the science, the maths, the body, the history and the people.

## Read first, in this order
1. `app/content/JOURNEYS.md`: the exact format, block types, picture and animation kinds. Follow it exactly.
2. `app/content/journeys/badminton.json`: a finished journey. Read sessions 1, 3, 4 and 9 closely as the model of SHAPE, depth, voice and pictures. Do not copy its words.
3. `app/content/WRITER_BRIEF.md` (skim) and `app/content/writer/LIVE_BRIEF.md` (the rules on living beings, patriarchy, India first, underdogs, many views, no age-gating).
4. If a lens with your key exists in `app/content/lenses.json`, read it too (moments and unit ids to go deeper than).
5. Real unit ids: `ls app/content/units/sci app/content/units/math`. Link a `know`/`math` block to a unit only if its id exists.

## The file
Top level: `id`, `name`, `for` (the onboarding interest names it belongs to: e.g. "Sports & Movement", "Music", "Dance", "Chess", "Yoga & Martial Arts", "Drama & Theatre"), `match` (words a child's own interest text might contain), `about` (two plain sentences for a parent), `sessions` (12), `book` {title, closing}.

Sessions: ids are short lowercase words, never starting with an underscore. Each has `title`, `question` (one question in a child's words), `minutes` (20 to 40), and 8 to 10 blocks in the order of kinds in JOURNEYS.md (notice, try, predict, play, know, math, people, history, open, notebook). Session 1 needs almost nothing from home. Sessions build on each other and say so. The last session ends with the child making something real. At least 3 sessions are mainly maths, at least 2 mainly history/people, at least 1 about the body, and every session has a real hands-on `try` with things from an ordinary home. Put a `play` block with a real sim (`throw`, `swing`, `wave`, `lever`, `slider`, `count`, or an `anim`) in at least 6 sessions. Ask for at most 3 `wish` animations.

## Rules that never bend
- Plain words a parent and child understand on first reading. No age-gating: never "too advanced", "when you are older". Younger means shorter words, not fewer ideas.
- True. Never teach something wrong to make it simpler; say "here is what we know so far". Open questions name real people or groups and their views.
- Every living being is a someone, never "it"; so are cells, RNA, DNA and viruses. Never deny any being a mind. Humans are animals.
- Not patriarchal: about 80% of made-up people are women or girls; women teach men; name women first and say plainly when credit was taken.
- India first, all of India (about 60% South: Tamil, Telugu, Kannada, Malayalam names and places; the rest North, East, West, Northeast), and also the wider world, by name and date. Underdogs and overlooked people credited. Vary names across communities.
- Safe: nothing that needs a flame, mains electricity, a sharp tool or deep water handled by a child alone; a grown-up does those steps and gives the child a real job.
- Do NOT invent a study, quote, record, date or number. State only what you are sure of; hedge or leave it out. Use web search if you have it. Where records or rules change (sports), say "at the time of writing" or leave the figure out.
- Pictures are SVG path data in a viewbox (see JOURNEYS.md). Labels inside pictures are drawn at a small fixed size: keep them to a few short words. Give every picture a `caption`.
- No hunting for pictures from the web; everything is drawn by code.

## Finish
Validate: the JSON parses; every `unit` id exists; none of "too advanced", "when you are older", "five senses", "just a theory"; no living being as "it". In `<id>.checks.md` list every claim you checked (with where) and every claim left open. Reply with a short summary: the 12 session titles, anything you were unsure of, the `wish` animations asked for.
