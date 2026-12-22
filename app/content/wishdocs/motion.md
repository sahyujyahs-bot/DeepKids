# Picture kinds added by the `motion` group (app/src/js/12-sims-motion.js)

Slider kinds may now give a fourth number in a slider `[min, max, start, step]` (12-motion.js), and may list buttons under the picture (`btns`, handled by `ACT.mopress`).

- `{ "k":"runplot", "speed":[1,12,4,0.5] }`: a runner on a 100 m track and the distance-time line its speed draws beside it (25 s on the graph, played about 4 times faster); the words give km/h, the distance in 10 s and the time for 100 m. "Keep this path" leaves a line to compare.
- `{ "k":"bump" }`: two hard trolleys (A yellow, B blue) on a track; sliders for each one's mass and speed, and a Go button. The words give mass × speed before, and each speed and the total after.
- `{ "k":"fall", "speed":[0,12,5,0.1], "mountain":true, "height":[400,36000,400,100] }`: a ball fired sideways from 400 km up (Newton's cannon with `mountain`), drawn from gravity alone: it lands, goes right round past the cannon (the words give the time of one round) or leaves for good. `height` adds a slider for the launch height. "Keep this path" leaves a dotted trail.
- `{ "k":"gears", "ends":[12,6], "middle":[6,16,8] }`: three gears in a row with teeth that really mesh and turn; a slider for the teeth of the middle gear; the words give how many turns each makes while the first turns once.
- `{ "k":"crank" }`: a real crank: wheel, pin, swinging rod and piston; a slider for its speed (0 stops it) and one to turn the wheel by hand.
- `{ "k":"plates" }`: a simple map of India's journey north from beside Madagascar and Antarctica to meet Asia about 50 million years ago, the Himalaya rising after; a slider for the million years ago (100 to 0).
- `{ "k":"monsoon" }`: India and the seas through the months (slider 1 to 12): the winds turn from north-east to south-west and back, the rain belt travels north and back.
- `{ "k":"football" }`: a truncated icosahedron to turn with two sliders; buttons Panels / Edges / Corners / Clear; tapping colours a panel (pentagons and hexagons counted apart) or lights an edge or a corner, with a running count.
- `{ "k":"swing" }`: a cricket ball seen from above with air streaming past; sliders for speed, the seam's angle and how rough the other half is; the air lets go earlier or later on each side, the wake leans, and the ball is pushed to the opposite side (a simple picture, with rough model numbers).
- `{ "k":"field" }`: a field seen from above with the batter at the centre; tapping draws a hit, the words give its angle and region, each region's name carries its tally; buttons for a right-handed or left-handed batter (the names flip) and Clear.
- `{ "k":"coin" }`: a coin machine (button picture): Toss once, Toss 100; a row of circles (heads) and squares (tails) with the longest run boxed, and a bar for the share of heads settling toward half.
