# Journeys and "Behind it": the format for deep, many-session learning

Two things use this file.
1. **A Journey** (`app/content/journeys/<id>.json`): everything a child can learn from one thing they love (badminton, cooking…), over about 12 sessions across weeks. App only. The public lens pages (`lenses.json`) stay as they are.
2. **A stream project's "Behind it"** (added to each project in `app/content/stream/<id>.json`): the science, maths and history inside a hand-made project, and a day-by-day plan when the craft takes days.

Voice and rules: `WRITER_BRIEF.md` and `writer/LIVE_BRIEF.md` apply to everything (no age-gating, true, many views, living beings are never "it", not patriarchal, India first ~60% South, underdogs credited, plain words). Facts must be checkable; name real people with dates. Never invent a study, quote or number.

## A Journey file

```json
{
  "id": "badminton",
  "name": "Badminton",
  "for": ["Sports & Movement"],
  "match": ["badminton", "shuttle"],
  "about": "two plain sentences a parent reads before starting",
  "sessions": [ SESSION, ... 12 of them ],
  "book": { "title": "My Badminton Book", "closing": "what the child has made by the end, one paragraph" }
}
```

### A session (one sitting, 20 to 40 minutes, one clear question)
```json
{
  "id": "flip", "n": 2, "title": "Why the shuttle always flips cork first",
  "question": "the one question the session answers, in a child's words",
  "minutes": 30,
  "blocks": [ BLOCK, ... 6 to 9 blocks, in this order of kinds: notice, try, predict, play, know, (math), people, open, notebook ]
}
```
Sessions build on each other: session 5 may use what session 2 found. Say so ("Remember your drop test?"). The last session ties it together and ends in the child making something real. At least 3 of the 12 sessions are mainly maths (measuring, angles, geometry, counting, chance, graphs). At least 2 are history or people. At least 1 is the body. The first is the easiest to start (no equipment but what is at home).

### Blocks (every block has `"type"`)
- `notice`: `{ "type":"notice", "text":"what to look at (2 to 4 sentences)", "pic": PIC }`
- `try`: `{ "type":"try", "title", "need":"things from an ordinary home", "steps":[{"t":"one action","pic":PIC?}], "record":[{"k":"drop1","label":"Seconds before it flipped","unit":"s"}], "safety":"only if needed" }`. `record` lines are numbers or short words the child types; later blocks may refer to them as `{drop1}`.
- `predict`: `{ "type":"predict", "q":"question", "options":["..","..",".."], "answer":1, "why":"shown after they choose, kind to a wrong guess", "pic":PIC? }`
- `play`: `{ "type":"play", "pic": ANIMATION, "do":"what to change or press", "see":"what to notice, and what it means" }`
- `know`: `{ "type":"know", "title", "text":"2 to 5 short paragraphs separated by \n\n", "pic":PIC?, "unit":"sci.forces.flight" }`. `unit` (optional) links to the existing DeepKids unit with that id prefix (the app picks the child's level). Only use ids that exist: check `ls app/content/units/sci app/content/units/math`.
- `math`: `{ "type":"math", "title", "text", "worked":[{"t":"a step","eq":"12 × 3 = 36"}], "pic":PIC?, "ask":[{"q":"a question for the child","a":"the answer","hint":"..."}] }`
- `people`: `{ "type":"people", "who":"real name(s)", "when":"dates", "where":"place", "text":"what they did and what it taught us", "credit":"who was overlooked or whose work was used, if so" }`
- `history`: `{ "type":"history", "title", "text", "when":"..." }`
- `open`: `{ "type":"open", "q":"something not settled", "views":[{"who":"real group or person","view":"..."}] }`
- `notebook`: `{ "type":"notebook", "prompt":"what the child writes or draws for their book", "kind":"write"|"draw"|"measure" }`

### Pictures (PIC) and animations (ANIMATION)
All drawn by code in a viewbox, never uploaded images. Use these (the app is being built to draw exactly these; if you need one that is not here, write it in a `"wish"` field on the block, describing what should move, and use the closest kind meanwhile).

**Still** (same as streams): `{ "k":"draw", "w":120, "h":80, "items":[["paper","M..."],["fill","M..."],["dark","M..."],["soft","M..."],["cut","M..."],["fold","M..."],["red","M..."],["thin","M..."]], "text":[[x,y,"word"]] }`. Use `draw` for diagrams, courts, labelled parts, arrows. Keep each picture simple and readable at phone width.

**Moving, free-form**: `{ "k":"anim", "w":120, "h":80, "items":[...same as draw...], "moves":[{"item":2,"path":"M10 70 Q60 5 110 70","dur":3,"loop":true}], "spins":[{"item":1,"deg":360,"dur":4}] (turns about its own centre), "pulses":[{"item":0,"dur":1.5}], "caption":"what you are watching" }`. `item` is the index in `items`. `path` is a motion path the item follows; the item is drawn at its starting point and moved by the path.

**Moving, with a control the child changes** (`play` blocks):
- `{ "k":"throw", "angle":[10,80,45], "speed":[5,40,20], "drag":true }`: a thrown thing in the air; sliders for [min,max,start]; `drag:true` adds a slider for air drag; shows the path, how far, how high; the child can keep a dotted trail from each throw to compare.
- `{ "k":"swing", "length":[0.2,2,1] }`: a pendulum with a length slider and a swing counter.
- `{ "k":"wave", "freq":[1,10,3], "amp":[1,10,5] }`: a wave on a string, with sliders.
- `{ "k":"lever", "load":[1,10,5], "pivot":[0.1,0.9,0.5] }`: a lever and how hard to push.
- `{ "k":"slider", "label":"what the slider changes", "min":0, "max":100, "start":50, "unit":"cm", "show":[{"at":[0,30],"say":"words shown while the slider is in this range"}] }`: for anything else; the child slides and the words and a bar change.
- `{ "k":"wheel", "a":[3,16,8], "b":[3,16,10], "beat":0.4 }`: rhythm wheels. One ring of beats with a hand going round; give `b` for a second, inner ring, and the words say when both are on beat one together. Use it for any tala, bar or cycle.
- `{ "k":"spin", "reach":[0,10,10] }`: a dancer or skater seen from above; a slider for how far the arms reach, and the turn speeds up when they come in.
- `{ "k":"balance", "lean":[-30,30,0] }`: standing on one foot; the lean slider moves the line from the middle of the weight, which turns red when it falls outside the foot.
- `{ "k":"joint", "label":"Elbow", "deg":[0,180,90] }`: a joint opening and closing, the angle shown as a wedge and in degrees.
- `{ "k":"pacer", "inn":[2,8,4], "out":[2,10,6] }`: a ring that grows while the child breathes in and shrinks while breathing out; never a hold.
- `{ "k":"triangle", "sides":[[1,20,3],[1,20,4],[1,20,5]], "unit":"cm" }`: three side sliders; says if they make a square corner (3-4-5), or the biggest angle, or that they cannot meet.
- `{ "k":"bits", "n":4 }`: lamps worth 8, 4, 2, 1 (as many as `n`) that the child switches on; the words give the sum and the ones and zeros.
- `{ "k":"tree", "branch":2, "depth":[1,6,3], "what":"Choices in a row" }`: a tree of choices; the slider adds a choice and the words count the endings.
- `{ "k":"grow", "what":"Folds", "steps":[0,20,0], "start":1, "factor":2, "step":"folds", "unit":"layers" }`: bars for doubling (`factor` 2), halving (0.5) or any repeat.
- `{ "k":"shadow", "tall":10, "screen":50, "dist":[10,100,40] }`: a lamp, a puppet `tall` cm tall and a screen `screen` cm behind it; the slider moves the lamp and the shadow's height follows.
- `{ "k":"lens", "f":5, "dist":[6,40,20] }`: a thin lens of focal length `f` cm; the slider moves the thing in front and the words say where its upside-down picture forms.
- `{ "k":"robot", "size":5, "goal":[4,4], "from":[0,0], "walls":[[1,1]] }`: a robot on a grid with arrow buttons; the route taken is written out.
- `{ "k":"hanoi", "n":3 }`: three pegs and discs; buttons step through the shortest solution, add or remove discs, and the words give the least number of moves.
- `{ "k":"scoop", "share":0.3, "sizes":[5,20,50] }`: a bowl of 100 dots with `share` coloured; scoops of different sizes land on a line beside the true share.
- `{ "k":"float", "dens":[0.2,2,0.9], "salt":[0,250,0], "what":"How heavy it is for its size" }`: a block in a glass of water; floats or sinks by its heaviness for its size, with an optional salt slider that makes the water heavier.
- `{ "k":"standing", "length":[20,100,50], "humps":[1,5,1], "v":340 }`: a standing wave on a string or in a tube (`v` is how fast the wave moves, m/s); the words give the note in Hz.
- `{ "k":"beat", "bpm":[40,200,80], "lights":8 }`: lights that go on in turn at a tempo (`lights` 1 gives a single pulsing heart).
- `{ "k":"curve", "speed":[10,40,25], "spin":[0,10,0] }`: a kicked or bowled ball seen from above; spin bends it, speed straightens it (a simple picture, say so).
- `{ "k":"board" }`: a chess piece on an empty board; piece buttons and arrows; the dots are every square it could go to.
- `{ "k":"paint", "size":[10,10], "brushes":[["Rice","cdf"],["Dal","cdgoal"]], "mirror":false, "cell":4, "unit":"m²" }`: a grid the child taps to paint with a chosen brush (second tap clears); undo button; the words give each brush's squares and area (`cell` is the area of one square). `mirror:true` also paints the mirror square, for symmetry. Brush ink names are CSS classes: `cdf`, `cdgoal`, `cdx`.
- `{ "k":"count", "items":"🏸", "total":20, "pick":"the thing to count" }`: `total` small pictures the child taps to cross off as they count, with a running total.

Write each picture's `aria` text in `caption`/`text`; it is read aloud to children who cannot see it.

## A stream project's "Behind it"

Each project keeps all its existing fields (`id, name, level, idea, need, about, cover, steps…`: read `app/content/stream/kolam.json` and `solarpunk.json` for the feel). Add:

```json
"plan": [ { "day":1, "t":"Shape the pot", "text":"...", "wait":"let it dry in the shade" }, ... ],
"behind": [
  { "kind":"science", "t":"Why clay hardens", "text":"...", "pic":PIC?, "unit":"sci.materials.properties" },
  { "kind":"maths",   "t":"...", "text":"...", "worked":[...], "ask":[...] },
  { "kind":"history", "t":"...", "text":"...", "when":"..." },
  { "kind":"people",  "who":"...", "text":"...", "credit":"..." }
],
"try_next": "one way to take the project further, a changed variable or a new question"
```
`plan` only where the craft really takes more than one sitting (drying, setting, growing, practice, a game played over rounds). Otherwise omit. Every project has at least 2 `behind` items, covering at least two of science, maths, history/people, and at least one of them has a `pic`. Ten projects per stream: two at each of the five levels (1 simplest to 5 deepest).

## Checks before you finish
- The file parses as JSON (`python3 -c "import json;json.load(open(path))"`).
- Every `unit` id exists in `app/content/units/`.
- No "too advanced", "when you are older", "five senses", "just a theory"; no living being or RNA/DNA/virus as "it".
- Dates, places, names and numbers are ones you are sure of. If unsure, hedge or leave out. Add a short list of what you checked, and what is open, in `app/content/journeys/<id>.checks.md` (or `stream/<id>.checks.md`).
