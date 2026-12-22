# Pictures for the making group (`app/src/js/12-sims-making.js`)

Button pictures (MOBTN, the child taps) and slider pictures (MOSIM).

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
