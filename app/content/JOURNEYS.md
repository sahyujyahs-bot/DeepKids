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
- `{ "k":"batter" }`: batter on a tawa in cross-section; a slider for how much soda (0 to 10). Soda grains and acid drops meet, a bubble grows and rises, some pop at the top and leave holes; the batter gets taller. None stays flat, too much turns it yellow and labels it "soapy".
- `{ "k":"gluten" }`: dough strands under three sliders: pushes and folds, rest (minutes) and gas. Short curly strands in a tangle become long straight ones side by side; rest makes them slightly wavy; gas bubbles are held (strands bend round them) only once the strands are lined up, otherwise they leak (red rings).
- `{ "k":"cake" }`: a slab of cake batter heated from the top and bottom, sliders for minutes (0 to 150) and thickness (2 to 8 cm). The heat is worked out by a real conduction sum (batter thermal diffusivity about 0.0723 cm² a minute, surface held at 100 °C while wet, then rising to 180 °C once dry, middle held at 100 °C while water remains). Colours show raw, warming and set (80 °C), thin lines mark the set front, and the crust browns and then darkens.
- `{ "k":"plate", "h":100 }`: tap 12 foods onto a plate (grain top left, protein and fat bottom left, vegetables and fruit the right half); four bars (energy, protein, vitamins and minerals, fibre) fill from rough marks of 0 to 3 per food, and the words name the empty part of the plate and the short bars.
- `{ "k":"aquifer" }`: a slice through the ground, sliders for pumps (0 to 10), a rain pit (0 or 1) and years (0 to 20). Rain drops run off the road, soak slowly down through soil, or go down the pit faster; the pump's drops rise fast. The water table sinks or rises by (pumps taken out minus rain put back); the shallow well goes dry first. The units are made up and the words say so.
- `{ "k":"climate", "h":94, "show":[{"at":[180,220],"say":"..."}] }`: Sun, yellow rays, red heat rays from the ground, dots of carbon dioxide (one for each 10 ppm) that catch more heat rays as the slider rises (180 to 450 ppm) and send about half of it back down; a ground thermometer rises slowly (3 °C for each doubling) and a scale marks 1750, 1958 and 2025. `show` is the sentence for each stretch of the slider, as in `slider`.
- `{ "k":"slots", "h":48 }`: 17 slots under a running 8-beat tala; sliders for sounds in the pattern (1 to 6), gap and start slot. The pattern is said three times with equal gaps, the syllables are shown, and a chime rings when the last sound lands on slot 17.
- `{ "k":"drone", "h":92 }`: Sa drawn with 2 waves and an upper note with a slider for its waves (1.2 to 9.2, in steps of 0.2 so that 2, 3, 4 … are exact) and one for its loudness; a third line shows the two added. The words name the ratio and note (3 to 2: Pa); a "Hear it" button hums both for ten seconds and follows the sliders, and between whole numbers the waves slip and the sound wobbles.
- `{ "k":"bow" }`: a bowed string from above: two straight pieces and a corner running round a lens, with "sticks" and "slips back" shown as the corner passes the bow. Sliders for bow pressure and for the bow's distance from the bridge; the band where bowing works (the Schelleng band: minimum force about 1 over the distance, maximum about 1 over its square) moves and narrows. Too light skates, too heavy scratches.
- `{ "k":"mela", "h":118 }`: the Carnatic parent scales. Tap one Ri, Ga, Ma, Dha and Ni on the rungs (Ri below Ga, Dha below Ni, set right for the child); the 12 rungs light, the scale's number and name show and are played, and a grid of 72 squares fills as each is found. Buttons: Play it, Next scale, Start again.
- `{ "k":"dnacopy", "seq":"ATGCCGTAGCTA" }`: a ladder of letters (`seq` is one strand; the other is its partners, A with T, G with C). Buttons Copy one rung, Copy all, Wrong letter (a letter that does not fit is refused); the red dot is the copying enzyme and the ladder ends as two identical ladders.
- `{ "k":"codon", "rna":"AUGGCUGAAUAA" }`: a strip of RNA letters (a multiple of three) the child taps to change (A, U, G, C in turn); Read moves a frame one word along, lights that word in a 64-box code table and adds a bead to the chain until STOP; the words say whether the chain matches the first strip.
- `{ "k":"cross" }`: a pea cross. Buttons pick each parent (TT, Tt, tt) and grow 10 or 100 seeds, each from one random copy of each parent; the last 20 plants, a tall/short bar and the expected share (black line) are drawn.
- `{ "k":"select" }`: 40 beetles in two colours on a coloured ground. Buttons: Bird comes (takes half, the more visible colour more often), Next generation (survivors leave two each), Pickier bird / Less picky (1, 2, 4 or 8 times as often), Violet ground / Yellow ground; bars give the share each generation.
- `{ "k":"skeletons", "label":"Time", "min":0, "max":50, "start":50, "unit":"million years ago", "stages":[{ "name", "at", "say", "body", "bones", "legs", "ear":[x,y], "nose":[x,y] }] }`: side-view outlines, newest last (`at` falls), that fade into one another as the slider moves; the ear bone, nostril and hind leg are picked out in colour. `say` is shown when that stage is nearest.
- `{ "k":"roots", "plants":[1,5,2] }`: soil with 1 to 5 plants, each with three pulsing root lumps; blue, violet and yellow dots for nitrogen in, usable nitrogen out and sugar in.
- `{ "k":"soap" }`: four patches of oily dirt on skin; buttons Rub (soap goes round one more patch, tails in, and lifts it) and Rinse (water carries away the patches soap reached).
- `{ "k":"heartloop", "bpm":[40,180,75] }`: a heart with four rooms and valves, dark red and bright red blood on two loops; sliders for beats a minute (beat at that rate, blood faster) and the step (1 to 6) that is lit.
- `{ "k":"lung", "inn":[2,8,4], "out":[2,10,6], "pull":[0,10,0] }`: a bottle with a rubber sheet and two balloons, a chest with ribs and diaphragm, and a breathing ring; sliders for how far the diaphragm is pulled down and the in and out seconds.
- `{ "k":"trial" }`: a medicine trial. Buttons pick the group size (10, 100, 1,000) and how much the medicine helps (nothing, a little, a lot); Run once or Run 20 times; a coin sorts 2n people, groups are drawn side by side and each run adds a dot for how far ahead the medicine was.
- `{ "k":"sense" }`: a plant about 10 cm tall with five leaves; tap a leaf to bite it and a signal glows along the veins and stem at a millimetre a second to each other leaf, which turns violet on arrival, with the plant's seconds counted (the picture plays ten times faster).
- `{ "k":"tank" }`: a slope with three bund sites; tap a site to cycle none, plain bund, bund with a stone weir; buttons Light rain and Big storm fill the tanks in turn, spill over weirs, break plain bunds in a storm, and count caught, soaked in and ran off.
- `{ "k":"reaction" }` (button): wait a random 2 to 6 seconds, tap the circle when it lights; the last five times are bars with an average; tapping early says "Too early". Screen time includes the device's own delay.
- `{ "k":"stroop" }` (button): eight words whose ink matches and eight whose ink clashes, answered with colour buttons; the two averages are bars; "Change words" picks another script from the family's languages.
- `{ "k":"night", "h":84 }` (slider): a night of sleep as a hypnogram, with sliders for the time and the minutes cut at the start and the end; counts the deep and dream minutes lost.
- `{ "k":"phi" }` (slider `gap`): two lamps that glow in turn; the dark gap between them changes; with reduced motion both lamps are lit. Carries a warning for people who feel unwell with flickering light.
- `{ "k":"tiles" }` (button): the 15-puzzle; "swap" starts with 14 and 15 swapped, "fair" starts scrambled by legal slides; tiles in their home place are gold.
- `{ "k":"ladder", "setup":"ladder"|"backrow", "h":86 }` (button): tap a rook, then its square; Black's king answers on his own; Take back; says mate, stalemate or what went wrong.
- `{ "k":"tour", "n":5|6|8 }` (button): a knight's tour; visited squares are numbered, the next hops show how many onward hops they have; Undo.
- `{ "k":"tester" }` (button): a loop with a bulb, a switch and a gap; put each of twelve things (and water, salt water) in the gap and see if the bulb glows; keeps a tally.
- `{ "k":"circuit" }` (button): bulbs in series along a road and roads in parallel (up to 3 by 3); tap a bulb to remove it; brightness and the flow of dots follow the numbers.
- `{ "k":"chain" }` (button): kho-kho in one lane; the child is the chaser, runs left or right, taps a sitter to give a kho; the runner is a simple dodger.
- `{ "k":"trisect" }` (slider `a` 45 to 85 degrees, `step` 0 to 4): Abe's fold on the lower part of a sheet; the corner folds onto the lower crease while the end of the upper crease lands on the slanted line; opened again, three equal wedges.
- `{ "k":"stages", "label":"…", "h":88, "stages":[{ "items":[[ink,"svg path"]], "flow":[{ "path":"…", "n":3, "dur":1.4, "ink":"cdgoal" }], "text":[[x,y,width]], "say":"…" }] }` (slider): one drawing per step chosen by a slider; ink is a CODE_INK name or a class; `flow` makes dots run along a path (not with reduced motion).
- `{ "k":"lockstitch", "h":100 }` (button): a sewing machine's lock stitch side-on; Play / pause runs the needle, the hook and the take-up lever in step, Next stage goes through four stages, Slower and Faster change the speed; a simple picture of the mechanism.
- `{ "k":"pad" }` (button): an 8 by 8 cloth; choose 1 mirror, 2 mirrors, 4 mirrors, Half turn or Quarter turn and tap squares to stitch; the copies appear at once; tapping any stitch of a set takes the whole set away; counts your stitches and the pattern's.
- `{ "k":"raindrop", "h":118 }`: a ray of Sun entering a raindrop (side view). Sliders: where the ray enters (0 to 95 %) and the Sun's height (0 to 60°). Five colours bend by their true amounts (Snell's law, one reflection inside); a curve shows the angle out, and the top of the bow is Sun height removed from about 42°.
- `{ "k":"lightmix" }`: three torches (red, green, blue, 0 to 10 each) on a dark wall add light; beside it cyan, magenta and yellow paints on white take light away. Sentence names the colours that appear where they overlap.
- `{ "k":"spoonmix", "label":"…", "total":10, "a":["blue",[r,g,b]], "b":["yellow",[r,g,b]], "show":[…] }`: spoons of two paints mixed, `total` spoons in all. A slider chooses how many of `a`; the big swatch and a strip of every recipe show the mix. Colour is a simple weighted mix of what each paint reflects (an ideal paint model).
- `{ "k":"eclipseline", "h":100 }`: two panels. Top: the Moon's orbit seen from above (not to scale) with the shadow cone. Bottom: Earth as the Sun sees it, to scale, with the Moon's shadow spot. Sliders: Moon's place in its orbit (new Moon in the middle, finer near it) and the tilt of its orbit (0 to 5°). Two true bars: 1 light-second and Earth to Moon. Says whether the shadow hits Earth and how far it misses.
- `{ "k":"pixelsensor", "label":"…", "min":4, "max":400, "start":32, "show":[…] }`: a photo of a small scene made of `n` × `n` squares, with a close-up of a 6 × 6 patch of the red/green/blue filter pattern. Slider sets `n` (light counted per square). Tap a square to see its filter and count (uses `ACT.pxtap`).
- `{ "k":"twogaps", "label":"…", "n":[1,5000], "show":[…], "detSay":"…", "oneSay":"…" }`: electrons landing on a screen one dot at a time. A dial sets how many (log scale up to 5000), a switch for a detector at the gaps (two heaps, no stripes) and a switch to shut one gap (one heap). Dots are drawn from the true pattern (cos² stripes inside a one-gap envelope); the detector heaps are a cartoon.
- `{ "k":"steelatoms", "label":"…", "min":0, "max":400, "start":20, "show":[…] }`: two layers of iron atoms with carbon atoms in the gaps; slider is carbon (hundredths of a percent by weight) and a second slider is heat. More carbon locks the layers so the top layer slides less; heat loosens them. At most 13 carbon atoms are drawn; the count is the true atomic ratio, and the sentence says it is a simple picture.
- `{ "k":"rubberchains", "label":"…", "min":0, "max":500, "start":0, "show":[…] }`: six chains in a band, curled and tangled, straightening as the stretch slider rises. Second slider: cross-links (0 to 10). The pull needed rises by the inverse-Langevin rule in made-up units; with no links the chains slide and nothing springs back.
- `{ "k":"sugarglass", "show":[{"at":[a,b],"say":"…"}] }`: two glasses, 300 g sugar and 50 g salt put in 100 g water. Slider: water temperature 0 to 100 °C. Dots speed up (exaggerated and said so); heaps at the bottom show what has not dissolved, from tabled solubility (sugar 179 to 487 g, salt 35.7 to 39.2 g per 100 g water).
- `{ "k":"waterswarm" }`: 24 water molecules in a flat picture, temperature slider −10 to 110 °C: ice honeycomb, jostling liquid, steam. Hydrogen bonds are dotted lines drawn when a hydrogen is close to an oxygen of another molecule. Two dimensions only, and the sentence says so.
- `{ "k":"ballshade", "do":"…" }` (button kind): a lamp lights a ball on a table; buttons Lower, Higher, Bigger lamp, Smaller lamp; tap the table to measure. Shadow length = 2r ÷ sin(angle); the soft edge grows with a bigger lamp.
- `{ "k":"hladder", "h":96 }` (button kind): hydrogen's energy rungs 1 to 6; tap a rung and the electron is lifted then drops to rung 2 (rung 2 to rung 1 gives ultraviolet, invisible). The photon's colour and nm come from the Rydberg rule; a strip keeps every colour seen.
- `{ "k":"barrier" }` (button kind): a wave meets a wall made of layers. Buttons Thinner, Thicker, Lower, Taller, Fire 1,000. Each layer lets through 10^(−√(height ÷ 5)); the picture shows the wave shrinking in the wall, and Fire counts particles before and beyond. The wall is made up, said in the sentence.
- `{ "k":"runplot", "speed":[1,12,4,0.5] }`: a runner on a 100 m track and the distance-time line its speed draws beside it (25 s on the graph, played about 4 times faster); the words give km/h, the distance in 10 s and the time for 100 m. "Keep this path" leaves a line to compare.
- `{ "k":"bump" }`: two hard trolleys (A yellow, B blue) on a track; sliders for each one's mass and speed, and a Go button. The words give mass × speed before, and each speed and the total after.
- `{ "k":"fall", "speed":[0,12,5,0.1], "mountain":true, "height":[400,36000,400,100] }`: a ball fired sideways from 400 km up (Newton's cannon with `mountain`), drawn from gravity alone: it lands, goes right round past the cannon (the words give the time of one round) or leaves for good. `height` adds a slider for the launch height. "Keep this path" leaves a dotted trail.
- `{ "k":"gears", "ends":[12,6], "middle":[6,16,8] }`: three gears in a row with teeth that really mesh and turn; a slider for the teeth of the middle gear; the words give how many turns each makes while the first turns once.
- `{ "k":"crank" }`: a real crank: wheel, pin, swinging rod and piston; a slider for its speed (0 stops it) and one to turn the wheel by hand.
- `{ "k":"plates" }`: a simple map of India's journey north from beside Madagascar and Antarctica to meet Asia about 50 million years ago, the Himalaya rising after; a slider for the million years ago (100 to 0).
- `{ "k":"monsoon" }`: India and the seas through the months (slider 1 to 12): the winds turn from north-east to south-west and back, the rain belt travels north and back.
- `{ "k":"football" }`: a truncated icosahedron to turn with two sliders; buttons Panels / Edges / Corners / Clear; tapping colours a panel (pentagons and hexagons counted apart) or lights an edge or a corner, with a running count.
- `{ "k":"bowlswing" }`: a cricket ball seen from above with air streaming past; sliders for speed, the seam's angle and how rough the other half is; the air lets go earlier or later on each side, the wake leans, and the ball is pushed to the opposite side (a simple picture, with rough model numbers).
- `{ "k":"field" }`: a field seen from above with the batter at the centre; tapping draws a hit, the words give its angle and region, each region's name carries its tally; buttons for a right-handed or left-handed batter (the names flip) and Clear.
- `{ "k":"coin" }`: a coin machine (button picture): Toss once, Toss 100; a row of circles (heads) and squares (tails) with the longest run boxed, and a bar for the share of heads settling toward half.
- `{ "k":"circle", "t":[1,12,3], "n":[10,60,12] }`: a times table on a circle. Two sliders, the table (`t`) and the points on the circle (`n`); a line hops from 0 by the table number until it closes. The words give the hops, the points touched, `hops × table = laps × points`, and the other tables that draw the same picture.
- `{ "k":"sieve", "w":120, "h":96 }`: the numbers 1 to 100 in ten columns. Buttons 2s, 3s, 5s, 7s cross out the multiples hop by hop; Primes makes the numbers left standing glow, rings the twin primes and counts them. Everything is calculated, nothing is typed in.
- `{ "k":"hotel", "w":124, "h":62 }`: Hilbert's hotel, rooms 1 to 7 and "…". Buttons One new guest, An endless bus (they can be pressed in any order, up to six moves in all) and Follow room 50; tap a guest to follow that guest. The words say where the followed guest went and who now holds that room.
- `{ "k":"scales", "coins":3, "right":9, "h":84 }`: two-pan scales; the left pan holds a closed bag and `coins` coins, the right pan `right` coins, so the bag holds `right − coins`. Buttons take 1 off or add 1 to both sides, take 1 off one side only (the beam tips), and Open the bag.
- `{ "k":"plot", "label":"Metres walked in every 10 seconds", "min":0, "max":20, "start":10, "unit":"m", "h":96, "show":[…] }`: a distance–time graph of a steady walk (`m` metres in 10 seconds): the line, a dot every 2 seconds, and the table of seconds and metres under the dots. `show` is as in `slider`.
- `{ "k":"floortile", "tile":[[0,0],[0,1],[0,2],[1,2]], "floor":[6,4] }`: a tile (a list of squares) the child slides by tapping the floor, turns (quarter turns), flips and places; it goes dark where it would overlap. The words count squares covered and left empty, and say when there are no gaps.
- `{ "k":"vote", "options":["Hill","Museum","Lake"], "ballots":[[5,[0,2,1]],[4,[1,2,0]],[2,[2,1,0]]], "rules":["first","knock","points","face"], "h":94 }`: each ballot is `[how many slips, the options from first choice to last]`, drawn as slips with coloured squares. A button per rule (`first` most first choices, `knock` knock-out, `points`, `face` face to face) and Next step: slips slide into piles, coins drop into jars, the winner lights up; the words keep the winners so far. Works for three options.
- `{ "k":"house", "label":"'Yes' votes", "start":250 }`: the Lok Sabha as 543 seats. Sliders for yes votes and members present and voting (55 to 543). Lines for what an ordinary bill needs (more than half of those voting) and a change to the Constitution (two-thirds of those voting, and never fewer than 272).
- `{ "k":"spread", "fwd":[1,5,5], "h":84 }`: a story forwarded in rounds. A slider for how many each person forwards to; tap a person in the second or third row to make them pause and check, and their branch goes grey; the words count the people spared by round 8 (`rounds` can change that).
- `{ "k":"follow", "label":"How hot the day is", "t":[28,39,30], "days":[[temp, ice-creams, swimmers, day number], …], "h":84 }`: a sun and two bars that both follow a hidden third thing, read from a table of days (days between two table days are joined by a straight line, and the words say so).
- `{ "k":"drift", "label":"Millions of years on" }`: the continents as rough outlines sliding from the joined land of about 200 million years ago to today (each at one steady speed, and the words say it is a simple picture). The outlines and movements are `SIMLAND` in the file.
- `{ "k":"cloth", "base":[[ink,path],…] (the figure), "sets":[{"name":"Nivi sari","len":5.46,"wide":1,"steps":[{"say":"…","m":0.7,"items":[[ink,path],…]}]}] }`: one plain rectangle of cloth becomes a garment. Garment buttons, Next and Back; a bar shows how much of the length is used; the newest fold slides in. Lengths of the veshti, turban and shawl are round "about" figures; the sari is 0.70 + 1.40 + 3.36 = 5.46 m.
- `{ "k":"rings", "sun":365, "moon":354, "month":30, "years":40, "seasons":["Summer","Autumn","Winter","Spring"] }`: a Sun ring and a Moon ring turn year by year; the Moon ring slips behind by the days it is short. Next year, Back a year, and "13th month", which adds a month whenever it is 30 days behind and shows the mixed ring staying near the Sun ring.
- `{ "k":"lamps", "box":[w,e,n,s], "land":["asia","lanka",…], "lamps":[[name,language,lon,lat,"one fact"],…] }`: a simple drawn coast map; Next lamp lights the next place a telling is told, with one fact about it. The coasts are rough outlines, not borders.
- `{ "k":"mouth", "places":[[place,[four sounds],unicode base,"nasal letter"],…], "scripts":[[script name,offset],…] }`: a side view of the mouth; five place buttons move the tongue to lips, teeth, ridge, curled and back; Throat buzz and Puff of air change the sound; the four sounds are shown in each script (Next script). Tamil shows one letter for all four. A simple drawing, not a scan.
- `{ "k":"family", "fams":[{"name":"…","old":"far-back line","groups":[{"name":"…","langs":[[language,two,three],…]}],"note":"…"}] }`: language families. Older, Newer and All families change how far back to look; tapping a family opens its branches with the words for two and three; dotted lines show borrowing between families. No dates are shown.
- `{ "k":"hail", "start":27, "max":100 }`: the hailstone rule (odd: 3 × it + 1; even: halve). Step, Run, Number − and +, Pick one; a graph of the numbers and the highest and the count of odd steps and halvings, worked out in code.
- `{ "k":"trade", "box":[…], "month":[1,12,6], "route":[[lon,lat],…], "grid":[…], "labels":[[lon,lat,name],…], "show":[…] }`: a month slider; the monsoon winds turn and a ship moves along the route. The voyage is stretched over the months so it can be watched; the sentence says a real crossing took about forty days. Wind strengths per month are schematic.
- `{ "k":"realms", "box":[…], "land":[…], "min":-600, "max":1700, "realms":[[name,lon,lat,width,height,from,to],…], "show":[…], "notes":[{"at":[from,to],"say":"…"}] }`: a year slider; soft numbered patches light up while a realm lasts. The patches are soft because nobody can draw exact borders, and the sentence says so. A realm whose place is unsettled has no patch.
- `{ "k":"river", "min":1300, "max":2600, "unit":"BCE", "show":[…] }`: a year slider (left is later); the river thins and dries, the river towns fade, villages appear to the east. A schematic, not a map.
- `{ "k":"shells", "label":"…", "max":100, "show":[…] }`: shells of stars round the Earth; shell k has k × k dots, each k × k times fainter, so every shell adds the same light and the sky brightens as shells are added. Only the first twelve shells are drawn.
- `{ "k":"dance", "deg":[0,180,40], "dist":[200,2000,600] }`: a bee's waggle dance on the dark comb beside the flight it tells of, seen from above; sliders for the angle from the Sun and the distance. The bee on the comb moves along the figure of eight.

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
