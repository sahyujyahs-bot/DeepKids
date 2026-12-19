# 3D sims master list: batch 01 (38 topics)

Topics: air (2), animal-behaviour (6), animals (12), basic-needs (4), body (14). Scene IDs are `topic#n`. Shared pieces are named the same way every time: `particle box`, `flow engine` (air, water, diffusion, smoke particles), `wave/field engine` (sound waves, magnetic field lines), `Earth globe`, `sky dome`, `mechanics engine` (levers, forces, balance, pushes), `animal viewer` (rotate, cut open, label a creature), `colony engine` (many small agents on trails), `life-cycle timeline` (stages on a time slider), `cell viewer`, `body viewer` (organ systems, fly-through), `feedback-loop engine`, `house cutaway`.

---

### air.air-around-us — Air around us
**Verdict:** ★★★ Air is invisible, so a flat picture cannot show pressing, squashing and mixing; particles and arrows in 3D can.

1. **Name:** Air Particle Box
 - **Kind:** SIM
 - **Shows:** A transparent box with a piston, full of moving particles; a second box of water particles packed close.
 - **Child can:** Push the piston (squash air, squash water); heat slider (particles speed up, box expands); add a weight on the piston; switch air / water.
 - **Teaches:** Air takes up space, can be squashed, and warm air expands, because its particles are far apart (L3 "Squash It", "Warm air expands"). L5 adds pressure as push of moving particles with a number readout.
 - **Build:** box, piston, ~300 spheres, sliders. M
 - **Reuse:** particle box
 - **Care:** Particles are drawn far too big and slow; screen says "not to scale, and real air particles move much faster".
2. **Name:** The Full Glass of Chana
 - **Kind:** SIM
 - **Shows:** A glass of grain with gaps; pour water in from the top and air bubbles escape up through the gaps.
 - **Child can:** Pour water (slider), tilt the glass, switch grain size, see grain only / air only view.
 - **Teaches:** A "full" glass still holds air in the gaps (L3 "The Full Glass", "Air takes up space").
 - **Build:** glass, instanced grains, water surface, bubbles. M
 - **Reuse:** flow engine
 - **Care:** Grain packing is simplified; label says water pushes the air out and it is not made to vanish.
3. **Name:** Card on the Glass
 - **Kind:** SIM
 - **Shows:** An upside-down glass of water with a card; arrows of air push on the card from below and on the water from above.
 - **Child can:** Tilt the glass, add a small hole to the card, lift water level; toggle arrows, toggle "pressure from every side".
 - **Teaches:** Air pushes from every direction, about 1 kg on each square cm; suction is a push from the side with more air (L4 "Card on the Glass", "Nothing sucks").
 - **Build:** glass, card, arrow sprites, small solver by rule. M
 - **Reuse:** mechanics engine; particle box
 - **Care:** The card holds because the inside has no air to push down more than outside; must not show a "vacuum pulling". The screen uses "push" language only.
4. **Name:** Bottle with Holes
 - **Kind:** SIM
 - **Shows:** A bottle with 1-3 holes at different heights; water jets and arrows of air.
 - **Child can:** Open or cap the lid, add holes, change water height; show pressure arrows by depth.
 - **Teaches:** Water stops when the lid is on and air cannot get in; pressure grows with depth (L4 "Bottle with a Hole"; L5 "Three-Hole Bottle").
 - **Build:** bottle, jets by particles, arrows. M
 - **Reuse:** flow engine
 - **Care:** Jet shape is approximated; do not claim exact speeds.
5. **Name:** Climb the Hill
 - **Kind:** WALK
 - **Shows:** A hill (Indian hill station) with a sealed bottle and a jar barometer at the base, half way and at the top; particle density thins with height.
 - **Child can:** Slide height; bottle swells, ears pop icon; barometer needle.
 - **Teaches:** Air pressure falls as you go up (L4 "Hill Station Bottle", "Jar Barometer").
 - **Build:** terrain, gauge, particle density shader. S
 - **Reuse:** particle box
 - **Care:** Density is shown by dot count, not by true count; stated on screen.
6. **Name:** The One-Fifth Test
 - **Kind:** WALK
 - **Shows:** A glass upturned over a dish of water with wet iron wool; iron rusts, water rises a fifth, then stops.
 - **Child can:** Time slider (days); toggle "air made of particles" to see oxygen particles taken out by rust.
 - **Teaches:** Air is a mixture; about one-fifth is oxygen, and what is left (mostly nitrogen) does not rust iron (L5 "One-Fifth Test").
 - **Build:** glass, water level animation, coloured particles. S
 - **Reuse:** particle box
 - **Care:** Water rises because oxygen is used up and pressure outside pushes in; do not say water is "sucked".
7. **Name:** A Hundred Jars of Air
 - **Kind:** VIEW
 - **Shows:** 100 small particles (cubes) coloured: 78 nitrogen, 21 oxygen, 1 argon, with 4 in 10,000 carbon dioxide on a zoom.
 - **Child can:** Tap a colour to light it up and read what it does for living beings; zoom to see carbon dioxide.
 - **Teaches:** Recipe of dry air (L5), who needs which gas (L3).
 - **Build:** instanced cubes, zoom, labels. S
 - **Reuse:** particle box
 - **Care:** Water vapour changes by hour; note says this is dry air.
8. **Name:** Sky Strip: Layers of the Atmosphere
 - **Kind:** WALK
 - **Shows:** A tall rocket / balloon rising through troposphere, stratosphere, ozone layer, with temperature and pressure graphs; Everest, aeroplane, Kanchenjunga markers.
 - **Child can:** Drag height; toggle scale on/off; read what is at each height.
 - **Teaches:** Layers of the atmosphere and "ocean of air"; pressure falls with height (L5 "The sky on a strip").
 - **Build:** vertical scene, graph, 5 layer bands. M
 - **Reuse:** Earth globe
 - **Care:** The atmosphere is thin compared with Earth; scale toggle shows true thickness. Where it ends is argued; screen says two views.
9. **Name:** Lungs (existing model)
 - **Kind:** VIEW
 - **Shows:** Existing Sketchfab "Your lungs".
 - **Child can:** Turn and zoom.
 - **Teaches:** Where air goes (L3 "Why we breathe").
 - **Build:** embed, credit. S
 - **Reuse:** existing model: Your lungs
 - **Care:** none

### air.fresh-air-in-the-house — Fresh air in the house
**Verdict:** ★★★ Air movement through rooms is invisible and depends on openings and heat; a smoke-and-arrows 3D house is the best way to see it.

1. **Name:** Which Way Does the Air Go?
 - **Kind:** SIM
 - **Shows:** A cutaway room with a door gap at top and bottom, a heater or a candle, and smoke particles.
 - **Child can:** Switch heat on, open top/bottom gap, add a person (breath), add cooking fire.
 - **Teaches:** Warm air rises because cooler heavier air pushes it up; ventilators sit high (L5 "Top of the Door, Bottom of the Door").
 - **Build:** room, particles with temperature rule, sliders. M
 - **Reuse:** flow engine; house cutaway
 - **Care:** The airflow is a simple rule, not full fluid physics; screen says "a simple model".
2. **Name:** Windows, Ventilators and Wind
 - **Kind:** SIM
 - **Shows:** A house plan, 3D, with windows and wind from any side; smoke trails through rooms.
 - **Child can:** Open/close windows, choose wind direction, add exhaust fan, ceiling fan.
 - **Teaches:** Wind moves air through a room only with a way in and a way out; exhaust fan pulls other air in; ceiling fan cools you, not the air (L5).
 - **Build:** house, wind field grid, fans. L
 - **Reuse:** flow engine; house cutaway
 - **Care:** Ceiling fan: show air moving over skin and sweat drying, not a temperature drop in the room.
3. **Name:** Courtyard, Jaali and Wind Catcher
 - **Kind:** VIEW
 - **Shows:** Three old cooling designs (a Rajasthan haveli courtyard and jaali, a wind catcher) with air arrows.
 - **Child can:** Toggle day/night, sun heat; swap design.
 - **Teaches:** How traditional houses kept air fresh and cool (L5 challenges).
 - **Build:** 3 simple models. M
 - **Reuse:** house cutaway; flow engine
 - **Care:** Say designs differ by climate; no one is "best".
4. **Name:** Stuffy Room Meter
 - **Kind:** SIM
 - **Shows:** A closed room with people; a carbon dioxide meter (parts per million) rises and falls.
 - **Child can:** Add people, change windows, time slider.
 - **Teaches:** Stuffy is not "no oxygen"; carbon dioxide rises much more than oxygen falls (L5).
 - **Build:** room, gauge, simple model. S
 - **Reuse:** flow engine
 - **Care:** Numbers are typical, not exact for any room.

### animal-behaviour.animal-communication — How animals talk
**Verdict:** ★★ Sound, scent and echo spread through space; seeing them move helps, but many ideas work as sound and games.

1. **Name:** Four Channels in the Forest
 - **Kind:** SIM
 - **Shows:** A forest where one animal sends a signal by smell, colour, sound or touch; waves, plume, and line of sight drawn in 3D.
 - **Child can:** Pick channel, wind, distance, leaves in the way; listener lights up when it receives.
 - **Teaches:** Each channel gains and costs: smell lasts, sound goes round corners, colour needs light (L4).
 - **Build:** forest, plume particles, wave rings, line-of-sight rays. L
 - **Reuse:** wave/field engine; flow engine
 - **Care:** Simple spreading rules; screen says so.
2. **Name:** Bat Echo
 - **Kind:** SIM
 - **Shows:** A bat in a dark cave sending clicks; echoes return from walls and a moth.
 - **Child can:** Click to send a call; move the moth; slow motion.
 - **Teaches:** Echolocation: find things with echoes (L4 "Echo Plate Test").
 - **Build:** cave, ripples, delay by distance. M
 - **Reuse:** wave/field engine
 - **Care:** Sound speed slowed; screen says so.
3. **Name:** Waggle Dance Reader
 - **Kind:** SIM
 - **Shows:** A honeycomb with a dancing bee; the angle of the run to straight up and the length of the run.
 - **Child can:** Turn the Sun, change the flower position, watch the dance change, follow a bee that read it.
 - **Teaches:** A dance is a message of direction and distance (L4; L5 and L3 of other topics).
 - **Build:** comb, bee animation, sun, outdoor map. M
 - **Reuse:** colony engine; sky dome
 - **Care:** Dance angle is relative to the Sun, not to the hive wall; the sim shows it.
4. **Name:** Silk Moth Scent Plume
 - **Kind:** SIM
 - **Shows:** Female moth releasing scent; the wind carries a plume; a male flies up the plume.
 - **Child can:** Change wind, change time since release.
 - **Teaches:** Pheromones last and travel on wind (L4 "Smell Mark Test").
 - **Build:** particles, flight by gradient rule. S
 - **Reuse:** flow engine
 - **Care:** Simplified path; real males zigzag.
5. **Name:** Playback Test
 - **Kind:** SIM
 - **Shows:** Two tits in a tree with hidden speakers; play call A, call B, A+B, B+A.
 - **Child can:** Choose the order; watch listening birds look, come or ignore.
 - **Teaches:** Order of calls matters; how scientists test what a call means (L5 "Two-Call Code Test").
 - **Build:** trees, bird animations, rule table. M
 - **Reuse:** animal viewer
 - **Care:** Show real result; do not say "grammar like human language"; the screen says this is debated.

### animal-behaviour.animal-learning — How animals learn
**Verdict:** ★ Mostly behaviour tests and games; one or two scenes help.

1. **Name:** Crow's Tube
 - **Kind:** SIM
 - **Shows:** A crow, a tube of water with a floating worm, stones, and other objects.
 - **Child can:** Choose stones, sand, foam; drop; watch water rise.
 - **Teaches:** A problem can be solved by working it out (L5 "Crow's Tube"; L3 "Thirsty Crow").
 - **Build:** tube, water level by volume, crow existing model: A crow, the clever bird. S
 - **Reuse:** mechanics engine; existing model: A crow, the clever bird
 - **Care:** Volume rises by displacement; say stones sink and foam does not.
2. **Name:** Bee School
 - **Kind:** SIM
 - **Shows:** A bee choosing between blue and yellow flowers; one pays nectar.
 - **Child can:** Set which flower pays, swap midway; watch her choices change.
 - **Teaches:** Association and learning in a small brain (L4 "Bee School").
 - **Build:** flowers, simple learner. S
 - **Reuse:** colony engine
 - **Care:** A bee's learning is richer than a simple count; say model is simple.

### animal-behaviour.animal-societies — Animal societies
**Verdict:** ★★ Inside a nest, a hive and a mound can only be seen by cutting them open; the rest is behaviour and games.

1. **Name:** Ant Road
 - **Kind:** SIM
 - **Shows:** An ant nest in section with a queen and workers, and two sugar drops of weak and strong sugar outside.
 - **Child can:** Place drops, change strength; watch trails thicken with scent.
 - **Teaches:** A colony decides with no leader (L3 "Weak Sugar or Strong Sugar").
 - **Build:** nest cutaway, trail field. L
 - **Reuse:** colony engine
 - **Care:** No ant knows the plan; say an ant follows scent only.
2. **Name:** Inside the Hive
 - **Kind:** VIEW
 - **Shows:** Honeycomb with queen, brood, nurses, foragers, guards; jobs by age (40 days).
 - **Child can:** Age slider; tap a bee; cut hive.
 - **Teaches:** Division of labour changes with age (L4 "A Bee's Forty Days").
 - **Build:** hex comb, bee animations. M
 - **Reuse:** colony engine; animal viewer
 - **Care:** Jobs overlap; say "roughly".
3. **Name:** Termite Mound Cutaway
 - **Kind:** VIEW
 - **Shows:** A mound with chimneys, tunnels, fungus garden and air arrows.
 - **Child can:** Day/night slider; open vents.
 - **Teaches:** Societies build things that control heat (L4; also animals-around-us L3).
 - **Build:** model, arrows. M
 - **Reuse:** flow engine; animal viewer
 - **Care:** How the air really moves in mounds is still studied; say two views.
4. **Name:** Swarm Chooses a Home
 - **Kind:** SIM
 - **Shows:** A swarm cluster, scout bees dancing for tree holes of different quality.
 - **Child can:** Change hole quality, count scouts; quorum bar.
 - **Teaches:** A swarm picks a home with no ruler (L4).
 - **Build:** cluster, trees, counters. M
 - **Reuse:** colony engine
 - **Care:** none

### animal-behaviour.born-knowing — Born knowing and learning
**Verdict:** ★ Most tests use the child's own body; one scene on imprinting helps.

1. **Name:** Duckling Follows
 - **Kind:** SIM
 - **Shows:** A duckling and a moving object (a wooden box, a person, a mother duck).
 - **Child can:** Choose what moves first and when; see who the duckling follows after.
 - **Teaches:** Imprinting in a sensitive period (L4 "When Does the Window Close?").
 - **Build:** duckling, path rules. S
 - **Reuse:** animal viewer
 - **Care:** Say not every bird imprints the same way; no cruelty shown.
2. **Name:** Baby Turtle Finds the Sea
 - **Kind:** SIM
 - **Shows:** A beach at night, hatchlings, the bright sea horizon and city lights.
 - **Child can:** Move lights; watch hatchlings turn.
 - **Teaches:** An inborn cue (light) can be misled (L2 "Turtle Run"; L5 challenge).
 - **Build:** beach, hatchlings. M
 - **Reuse:** animal viewer; sky dome
 - **Care:** Olive ridley is an Indian example; reasons are a mix of cues.

### animal-behaviour.foraging-and-survival — Finding food and staying alive
**Verdict:** ★ Mostly paper games and counting; camouflage and patch leaving have simple scenes.

1. **Name:** Hide the Caterpillar
 - **Kind:** SIM
 - **Shows:** A leafy scene with caterpillars of different colours; a bird searches.
 - **Child can:** Paint a caterpillar colour; still or moving; see which gets found.
 - **Teaches:** Camouflage matches body and place (L3).
 - **Build:** scene, bird search rule. S
 - **Reuse:** animal viewer
 - **Care:** none
2. **Name:** Leave the Patch
 - **Kind:** SIM
 - **Shows:** A bird or bee on flower patches; a graph of food per minute.
 - **Child can:** Choose when to leave; change travel time.
 - **Teaches:** Leave while food is left; the longer the journey, the longer to stay (L5).
 - **Build:** patches, graph. M
 - **Reuse:** none
 - **Care:** Say real animals only roughly follow it.

### animal-behaviour.migration — Migration
**Verdict:** ★★★ The routes are global, Sun and stars move, and the magnetic field is invisible; a globe and a sky dome beat any flat map.

1. **Name:** Record Travellers on the Globe
 - **Kind:** WALK
 - **Shows:** Earth globe with routes of Arctic tern, bar-headed goose, monarch, olive ridley, Amur falcon, flamingo.
 - **Child can:** Spin; pick animal; month slider; show stopovers; show India.
 - **Teaches:** What migration is, why, and how far (L3, L4).
 - **Build:** textured globe, tracks. M
 - **Reuse:** Earth globe
 - **Care:** Routes are averaged; many routes vary.
2. **Name:** Midnight Sun Spin
 - **Kind:** SIM
 - **Shows:** Tilted Earth turning, with day length at the equator, India and the far north.
 - **Child can:** Pick date and place; see day length.
 - **Teaches:** Far north is a summer nursery (L4 "Midnight Sun Spin").
 - **Build:** globe, terminator, hours readout. M
 - **Reuse:** Earth globe; sky dome
 - **Care:** Seasons come from tilt, not distance from the Sun; the scene shows tilt.
3. **Name:** Fuel Stop Chain
 - **Kind:** SIM
 - **Shows:** A flyway with wetlands as stepping stones; bird fat gauge.
 - **Child can:** Drain a wetland; watch flock numbers.
 - **Teaches:** A flyway is a chain; fat is fuel (L4).
 - **Build:** map, gauge. M
 - **Reuse:** Earth globe
 - **Care:** none
4. **Name:** Over the Himalaya
 - **Kind:** WALK
 - **Shows:** Bar-headed goose flying over a mountain profile; thin air and oxygen graph.
 - **Child can:** Height slider.
 - **Teaches:** Thin air and strong winds (L4).
 - **Build:** terrain, graph. S
 - **Reuse:** particle box
 - **Care:** none
5. **Name:** Sun Compass and Mirrors
 - **Kind:** SIM
 - **Shows:** A starling aviary with windows; Sun path.
 - **Child can:** Move the Sun with mirrors; time of day; clock shift.
 - **Teaches:** A Sun compass needs a clock (L5).
 - **Build:** aviary, Sun path. M
 - **Reuse:** sky dome
 - **Care:** Sun moves about 15 degrees an hour.
6. **Name:** Night Sky Compass
 - **Kind:** SIM
 - **Shows:** A planetarium dome; stars turn around the Pole Star.
 - **Child can:** Rotate the sky, change latitude; blindfold clues.
 - **Teaches:** Stars give direction; the Pole Star height tells latitude (L5).
 - **Build:** star points, rotation. M
 - **Reuse:** sky dome
 - **Care:** Dhruva is near but not exactly at the pole.
7. **Name:** Earth's Magnet
 - **Kind:** SIM
 - **Shows:** Earth with field lines; a needle and a bird.
 - **Child can:** Move to latitudes; place a steel bar; show dip angle.
 - **Teaches:** Earth is a magnet; steel fools a compass (L5 "Distance Test").
 - **Build:** field lines, needle. M
 - **Reuse:** wave/field engine; Earth globe
 - **Care:** The north pole of a needle points to magnetic north; field lines are idealised.

### animals.animal-babies — Animal babies
**Verdict:** NONE Young children measuring and feeding games; the growth of life cycles is covered in animals.animal-life-cycles.

### animals.animal-bodies — How animals move, and how their mouths fit their food
**Verdict:** ★★★ Bones and muscles in motion and cutaways of lungs, gills, heads can only be seen by turning and cutting.

1. **Name:** Legs, Wings and Fins in Motion
 - **Kind:** WALK
 - **Shows:** Skeleton of a horse, frog, bird, fish and snake moving.
 - **Child can:** Pick animal, speed slider, joints highlight.
 - **Teaches:** How legs, wings, fins push on ground, air, water (L2).
 - **Build:** rigged models. L
 - **Reuse:** animal viewer
 - **Care:** none
2. **Name:** Same Bones, Different Limbs
 - **Kind:** VIEW
 - **Shows:** Human arm, bat wing, whale flipper, horse leg bones in same colours.
 - **Child can:** Tap a bone; line them up.
 - **Teaches:** One bone plan in many limbs (L2).
 - **Build:** four bone sets. M
 - **Reuse:** animal viewer
 - **Care:** none
3. **Name:** Teeth and Beaks Fit the Food
 - **Kind:** VIEW
 - **Shows:** Jaws of cow, dog, human; beaks.
 - **Child can:** Chew food; see cut, tear, grind.
 - **Teaches:** Teeth fit food (L2 "Press or Grind").
 - **Build:** jaws. M
 - **Reuse:** animal viewer
 - **Care:** none
4. **Name:** Lungs, Gills, Skin
 - **Kind:** VIEW
 - **Shows:** Lungs and gills cutaways; water over gill; frog skin.
 - **Child can:** Toggle air/water; show oxygen particles crossing.
 - **Teaches:** Every breathing part is thin and wet and big (L3).
 - **Build:** existing models: Our lungs; A fish that breathes with gills. S
 - **Reuse:** existing model: Our lungs; existing model: A fish that breathes with gills; particle box
 - **Care:** Fish die in air because gills collapse; avoid "fish cannot use air oxygen".
5. **Name:** Woodpecker Hit
 - **Kind:** SIM
 - **Shows:** Woodpecker skull cutaway, tongue wrapping around the skull.
 - **Child can:** Slow motion; speed.
 - **Teaches:** How the head survives hits (L4).
 - **Build:** model. M
 - **Reuse:** animal viewer
 - **Care:** The "shock absorber" idea is argued; show two views.
6. **Name:** Octopus Squeeze
 - **Kind:** SIM
 - **Shows:** Octopus with no bones, squeezing through holes; jet.
 - **Child can:** Hole size; the beak is the limit.
 - **Teaches:** No bones means passing small holes (L4 "Squeeze Test").
 - **Build:** soft-body octopus. L
 - **Reuse:** animal viewer
 - **Care:** The beak is hard.
7. **Name:** Wide Feet on Soft Ground
 - **Kind:** SIM
 - **Shows:** A camel foot and a narrow hoof on sand.
 - **Child can:** Load slider.
 - **Teaches:** Pressure is weight over area (L4).
 - **Build:** sinking sand rule. S
 - **Reuse:** mechanics engine
 - **Care:** none

### animals.animal-life-cycles — Animal life cycles
**Verdict:** ★★★ Rebuilding bodies over weeks and years needs a time slider on 3D bodies.

1. **Name:** Inside an Egg
 - **Kind:** WALK
 - **Shows:** A hen's egg cutaway, embryo growing over 21 days.
 - **Child can:** Day slider; show air space; pores.
 - **Teaches:** An egg breathes; what yolk is (L3).
 - **Build:** egg, embryo stages. M
 - **Reuse:** life-cycle timeline
 - **Care:** none
2. **Name:** Frog Cycle
 - **Kind:** WALK
 - **Shows:** Frogspawn, tadpole, froglet, frog; tail shrinks.
 - **Child can:** Time slider; rotate.
 - **Teaches:** Metamorphosis in frogs (L3).
 - **Build:** morphs; existing model: A grown-up frog. M
 - **Reuse:** life-cycle timeline; existing model: A grown-up frog
 - **Care:** Tail is reabsorbed, not "falls off".
3. **Name:** Butterfly Cycle
 - **Kind:** WALK
 - **Shows:** Lime butterfly: egg, caterpillar, chrysalis cutaway, butterfly.
 - **Child can:** Slider; open chrysalis.
 - **Teaches:** A body rebuilds itself (L3 "Rebuild the Body").
 - **Build:** morphs; existing model: A butterfly. M
 - **Reuse:** life-cycle timeline; existing model: A butterfly
 - **Care:** Chrysalis is not a "soup" with nothing; some body parts are kept.
4. **Name:** Cicada Clock
 - **Kind:** WALK
 - **Shows:** 17 years underground, then a swarm; predators.
 - **Child can:** Year slider; pick 12, 13, 16, 17; predator cycles.
 - **Teaches:** Safety in a crowd; why prime numbers (L5).
 - **Build:** timeline. S
 - **Reuse:** life-cycle timeline
 - **Care:** The prime-number explanation is a proposal.
5. **Name:** Salmon Home Run
 - **Kind:** WALK
 - **Shows:** Salmon (or Indian hilsa) route from river to sea and back.
 - **Child can:** Stage slider; smell strength.
 - **Teaches:** Finding home; salt switch (L5).
 - **Build:** river map. M
 - **Reuse:** Earth globe; life-cycle timeline
 - **Care:** Say hilsa is the Indian case.

### animals.animal-minds — Animal minds
**Verdict:** ★ Mostly tests and stories; two scenes help.

1. **Name:** Waggle Dance Reader
 - **Kind:** SIM
 - **Shows:** (as in animal-communication #3)
 - **Child can:** Same controls; add India dialect speeds.
 - **Teaches:** A dance stands for a place (L5).
 - **Build:** reuse. S
 - **Reuse:** colony engine; sky dome
 - **Care:** Dialects differ between honeybee species.
2. **Name:** Crow and Brain (existing)
 - **Kind:** VIEW
 - **Shows:** Existing models: A crow; A brain.
 - **Child can:** Turn; compare size.
 - **Teaches:** Bigger is not always cleverer (L3 "Brain Line-up").
 - **Build:** embed. S
 - **Reuse:** existing model: A crow; existing model: A brain
 - **Care:** Models not to the same scale; say so.
3. **Name:** Elephant Rumble Through the Ground
 - **Kind:** SIM
 - **Shows:** Elephants on savannah; sound waves in air and ground.
 - **Child can:** Distance; frequency.
 - **Teaches:** Sounds we cannot hear travel far (L5).
 - **Build:** rings. S
 - **Reuse:** wave/field engine
 - **Care:** none

### animals.animals-around-us — Animals around us
**Verdict:** ★ Young levels are about looking and sorting; one cutaway helps.

1. **Name:** Burrow versus Open Ground
 - **Kind:** SIM
 - **Shows:** A burrow cutaway and open ground on a hot day, with temperature.
 - **Child can:** Time of day slider.
 - **Teaches:** Homes control heat (L3 "Cool Home Test").
 - **Build:** cutaway. S
 - **Reuse:** house cutaway
 - **Care:** none

### animals.birds — Birds
**Verdict:** ★★ Beak levers, tendon grips and skeletons help; the rest is watching.

1. **Name:** Beak Lever
 - **Kind:** SIM
 - **Shows:** Beaks of finch, sunbird, heron, kite as levers.
 - **Child can:** Squeeze at tip vs base; measure force.
 - **Teaches:** A short beak bites hard, a long one reaches far (L4).
 - **Build:** 4 beaks. M
 - **Reuse:** mechanics engine; animal viewer
 - **Care:** none
2. **Name:** Sleeping Grip
 - **Kind:** SIM
 - **Shows:** Leg of a perching bird bending; toes close by tendon.
 - **Child can:** Bend the leg.
 - **Teaches:** Tendons lock a sleeping grip (L4).
 - **Build:** rig. S
 - **Reuse:** animal viewer
 - **Care:** none
3. **Name:** Bird and Dinosaur Skeletons
 - **Kind:** VIEW
 - **Shows:** Existing model: A pigeon's skeleton alongside a theropod.
 - **Child can:** Turn; overlay.
 - **Teaches:** Birds are living dinosaurs (L4).
 - **Build:** embed + one model. M
 - **Reuse:** existing model: A pigeon's skeleton; animal viewer
 - **Care:** Say the dinosaur is a drawing.

### animals.body-plans — Animal body plans
**Verdict:** ★★★ Symmetry and layers are about shape; turning and cutting bodies is the best way.

1. **Name:** Cut the Body
 - **Kind:** VIEW
 - **Shows:** Starfish, jellyfish, worm, snail, fish; cut planes.
 - **Child can:** Slice any plane; see matching halves.
 - **Teaches:** Radial vs bilateral symmetry (L4).
 - **Build:** 5 models. L
 - **Reuse:** animal viewer
 - **Care:** none
2. **Name:** Starfish Grows Up
 - **Kind:** WALK
 - **Shows:** Two-sided larva turns into five-armed adult.
 - **Child can:** Time slider.
 - **Teaches:** Starfish start with two sides (L4).
 - **Build:** morph. M
 - **Reuse:** life-cycle timeline
 - **Care:** none
3. **Name:** Spiral Shell Builder
 - **Kind:** SIM
 - **Shows:** A shell built as a cone or a coil.
 - **Child can:** Turn rate and growth.
 - **Teaches:** Coil is easier to carry (L4).
 - **Build:** parametric. S
 - **Reuse:** animal viewer
 - **Care:** none
4. **Name:** Layers and Openings
 - **Kind:** WALK
 - **Shows:** Embryo with two or three layers; the gut opening becoming mouth or anus.
 - **Child can:** Stage slider; trace the opening.
 - **Teaches:** Body plans are set in the embryo (L5).
 - **Build:** blobs. M
 - **Reuse:** life-cycle timeline; cell viewer
 - **Care:** Say the "mouth-first, anus-first" is a main split but later work adds nuance.
5. **Name:** Four Chordate Features
 - **Kind:** VIEW
 - **Shows:** Embryo with notochord, nerve cord, gill slits, tail.
 - **Child can:** Toggle each.
 - **Teaches:** Chordates share features before birth (L5).
 - **Build:** model. S
 - **Reuse:** animal viewer
 - **Care:** none

### animals.courtship-and-mates — How animals choose partners
**Verdict:** ★ Displays are fun to see but not 3D-critical; one scene.

1. **Name:** Long Tail Flight
 - **Kind:** SIM
 - **Shows:** A bird in flight with a tail you lengthen.
 - **Child can:** Tail length; speed.
 - **Teaches:** A display has a cost (L4 "Long Tail Test").
 - **Build:** simple flight. S
 - **Reuse:** mechanics engine
 - **Care:** Model approximate.

### animals.insects — Insects
**Verdict:** ★★★ Insect parts are tiny; cutting and enlarging is essential.

1. **Name:** Insect or Not
 - **Kind:** VIEW
 - **Shows:** An ant, a spider, a worm, a centipede; legs and parts counted.
 - **Child can:** Turn, tap parts, count.
 - **Teaches:** Six legs, three parts (L2, L3).
 - **Build:** 4 models. M
 - **Reuse:** animal viewer
 - **Care:** none
2. **Name:** Insect Inside
 - **Kind:** VIEW
 - **Shows:** Cutaway: air tubes, spiracles, heart, gut, outside skeleton.
 - **Child can:** Toggle layers.
 - **Teaches:** Insects breathe by tubes, wear skeleton outside (L3).
 - **Build:** model. M
 - **Reuse:** animal viewer
 - **Care:** none
3. **Name:** Tripod Walk
 - **Kind:** SIM
 - **Shows:** Insect walking, two groups of three legs.
 - **Child can:** Speed slider; lift one leg to see the walk fail.
 - **Teaches:** Never tips (L3 "Wobble Test").
 - **Build:** rig. M
 - **Reuse:** mechanics engine; animal viewer
 - **Care:** none
4. **Name:** Fly's Eye View
 - **Kind:** SIM
 - **Shows:** A scene seen with a compound eye of few or many facets.
 - **Child can:** Facet slider.
 - **Teaches:** Compound eyes (L3).
 - **Build:** pixelation shader. S
 - **Reuse:** none
 - **Care:** Say it is a rough idea of insect vision.
5. **Name:** Pollen Carrier
 - **Kind:** SIM
 - **Shows:** Bee on a flower; hairs carry pollen to stigma.
 - **Child can:** Hairy or smooth carrier; count flowers pollinated.
 - **Teaches:** Pollination (L4).
 - **Build:** flower, bees. M
 - **Reuse:** colony engine
 - **Care:** none
6. **Name:** Colony Begins
 - **Kind:** WALK
 - **Shows:** One queen starts an ant colony over a year.
 - **Child can:** Time slider.
 - **Teaches:** How a colony begins and grows (L4).
 - **Build:** nest. M
 - **Reuse:** colony engine; life-cycle timeline
 - **Care:** none

### animals.invertebrates — Animals without backbones
**Verdict:** ★★★ Shapes of soft bodies and why small bodies breathe by skin are best shown as 3D and diffusion.

1. **Name:** Water Skeleton
 - **Kind:** SIM
 - **Shows:** Worm segments as water balloons; muscles squeeze.
 - **Child can:** Squeeze and relax.
 - **Teaches:** Water keeps worms firm (L3).
 - **Build:** soft body. M
 - **Reuse:** mechanics engine
 - **Care:** none
2. **Name:** Inside and Outside: Why Small
 - **Kind:** SIM
 - **Shows:** Cubes of different sizes; oxygen drifting in.
 - **Child can:** Side length; time.
 - **Teaches:** Bigger bodies have less outside per inside (L4).
 - **Build:** cubes. M
 - **Reuse:** flow engine
 - **Care:** none
3. **Name:** Five Ways to Breathe
 - **Kind:** VIEW
 - **Shows:** Skin, gills, air tubes, book lungs, lung sacs.
 - **Child can:** Choose animal; show flow.
 - **Teaches:** No lungs needed (L4).
 - **Build:** cutaways. L
 - **Reuse:** animal viewer; flow engine
 - **Care:** none
4. **Name:** Sponge Pump
 - **Kind:** VIEW
 - **Shows:** Sponge cutaway, water in through pores, out the osculum.
 - **Child can:** Add dye.
 - **Teaches:** A body with no nerves or mouth (L5).
 - **Build:** model. M
 - **Reuse:** animal viewer; flow engine
 - **Care:** none
5. **Name:** Shell and Armour
 - **Kind:** VIEW
 - **Shows:** Existing models: A snail's shell; A crab's armour.
 - **Child can:** Turn.
 - **Teaches:** Armour outside (L3, L5).
 - **Build:** embed. S
 - **Reuse:** existing model: A snail's shell; existing model: A crab's armour
 - **Care:** none
6. **Name:** Octopus Hearts and Arms
 - **Kind:** VIEW
 - **Shows:** Octopus with three hearts, brain, arm nerve cords.
 - **Child can:** Toggle layers; poke an arm.
 - **Teaches:** Arms hold most nerve cells (L5).
 - **Build:** model. L
 - **Reuse:** animal viewer
 - **Care:** none
7. **Name:** Starfish Feet
 - **Kind:** VIEW
 - **Shows:** Tube feet, water vascular system.
 - **Child can:** Squeeze; step.
 - **Teaches:** Water-powered feet (L3, L5).
 - **Build:** model. M
 - **Reuse:** animal viewer
 - **Care:** none

### animals.pets-and-birds — Looking after pets, street animals and visiting birds
**Verdict:** NONE Care and kindness; 2D cards and tests are enough.

### animals.vertebrate-groups — Animals with a backbone
**Verdict:** ★★ Bones, heat and senses benefit; much is sorting.

1. **Name:** Backbone Bend
 - **Kind:** SIM
 - **Shows:** A chain of vertebrae.
 - **Child can:** Number of pieces; bend.
 - **Teaches:** More pieces, more bend (L2).
 - **Build:** chain. S
 - **Reuse:** mechanics engine
 - **Care:** none
2. **Name:** Heat Camera
 - **Kind:** SIM
 - **Shows:** Lizard, bird, dog in thermal view in sun, shade, cold.
 - **Child can:** Weather slider.
 - **Teaches:** Two ways to keep warm (L3).
 - **Build:** heat colouring. M
 - **Reuse:** animal viewer
 - **Care:** Avoid "cold-blooded"; say "takes heat from outside".
3. **Name:** What Each Group Senses
 - **Kind:** SIM
 - **Shows:** One pond; switch view: fish lateral line, frog eye, snake heat pit, bird colour, bat echo.
 - **Child can:** Swap group.
 - **Teaches:** Senses differ (L4).
 - **Build:** shaders. L
 - **Reuse:** animal viewer; wave/field engine
 - **Care:** The views are guesses at what it is like to be that animal; say so.
4. **Name:** Field of View
 - **Kind:** SIM
 - **Shows:** Top view of eyes on rabbit vs owl.
 - **Child can:** Move eyes.
 - **Teaches:** Wide vs deep view (L4).
 - **Build:** cones. S
 - **Reuse:** animal viewer
 - **Care:** none
5. **Name:** Fin to Limb
 - **Kind:** VIEW
 - **Shows:** Fish fin, Tiktaalik, frog limb; Existing models: A pigeon's skeleton; A lizard's skeleton.
 - **Child can:** Overlay bones.
 - **Teaches:** Limbs from fins (L5).
 - **Build:** 2 models + embeds. M
 - **Reuse:** existing model: A pigeon's skeleton; existing model: A lizard's skeleton; animal viewer
 - **Care:** Tiktaalik is a model from fossils.

### basic-needs.basic-needs — What we need to live
**Verdict:** NONE Ages 6 to 8 and hands-on; a Wind Box test is the main activity.

### basic-needs.clothes — Clothes
**Verdict:** NONE Fibre origin and sweater test are better with real cloth.

### basic-needs.my-house — My house
**Verdict:** ★★ Light and air travel through a house; a small cutaway helps young children.

1. **Name:** Two Windows
 - **Kind:** SIM
 - **Shows:** A box house with one or two holes; smoke.
 - **Child can:** Open/close holes.
 - **Teaches:** Air comes in only if it can go out (L1).
 - **Build:** box, smoke. S
 - **Reuse:** flow engine; house cutaway
 - **Care:** none
2. **Name:** The Sun Patch
 - **Kind:** SIM
 - **Shows:** Sunbeam through a window onto floor; day.
 - **Child can:** Time slider.
 - **Teaches:** Light travels straight (L1).
 - **Build:** sun, window. S
 - **Reuse:** sky dome
 - **Care:** none
3. **Name:** Houses of the World
 - **Kind:** VIEW
 - **Shows:** Mud house, bamboo stilt house, houseboat, igloo.
 - **Child can:** Turn; weather slider.
 - **Teaches:** Houses fit place (L1).
 - **Build:** 4 models. M
 - **Reuse:** house cutaway
 - **Care:** Mud vs cement: say each has uses.

### basic-needs.staying-safe — Staying safe
**Verdict:** NONE Safety habits are better by talk and role play.

### body.body-parts — Body parts
**Verdict:** ★★ A hand with bones, the layers of skin and the small guards of the face are hidden or tiny; L1 is mostly doing things with the body.

1. **Name:** Hand and Its Bones (existing)
 - **Kind:** VIEW
 - **Shows:** Existing Sketchfab "A hand and the bones inside it", with the thumb in a different colour.
 - **Child can:** Turn, zoom, fade the skin, bend fingers, tap the thumb and see it meet each fingertip.
 - **Teaches:** The thumb meets the fingers; joints are where the body bends (L1 "Thumb Taped", "Straight-Arm Snack"). L3 adds fingertip ridges and hand washing.
 - **Build:** embed with credit, thumb highlight. S
 - **Reuse:** existing model: A hand and the bones inside it
 - **Care:** Model is of one person's hand; screen says bodies are alike and each is different.
2. **Name:** Skin Layers Zoom
 - **Kind:** VIEW
 - **Shows:** A block of skin: outer dead layer, living layer, hair root, pore, sweat gland, new cells rising.
 - **Child can:** Zoom through three scales; time slider to see cells move up and flake off.
 - **Teaches:** Skin is the biggest organ and renews itself; hair and nails are dead yet growing (L3 "Sticky Tape Skin", "Nail Tracker").
 - **Build:** layered block, zoom, labels. M
 - **Reuse:** body viewer; cell viewer
 - **Care:** Cell sizes are not to scale; screen says so.
3. **Name:** The Face's Little Guards
 - **Kind:** VIEW
 - **Shows:** Cutaways of the eye with lashes and tear duct, the ear canal with wax, the nose with hairs and mucus.
 - **Child can:** Tap each guard to see dust or germs caught; blink and sneeze buttons; wax slowly moving out.
 - **Teaches:** Wax, tears and nose hairs are guards, not dirt (L3 "Wax Escalator", "Blink Counter").
 - **Build:** three small cutaways. M
 - **Reuse:** body viewer
 - **Care:** Tell the child never to push anything into the ear; say wax moves out by itself.

### body.bones-and-joints — Bones, joints and strong bones
**Verdict:** ★★★ What a bone is inside, how it is rebuilt, and how joints move are hidden and need cutting and moving in 3D.

1. **Name:** Inside a Bone
 - **Kind:** VIEW
 - **Shows:** A thigh bone cut open: hard outer tube, spongy struts at the ends, marrow; zoom to builders, dissolvers and sensors, and to mineral and protein.
 - **Child can:** Cut, zoom three levels, toggle "soak in vinegar" (mineral removed, bone bends) and "bake" (protein removed, brittle).
 - **Teaches:** A bone is living tissue made of two materials, and a tube is strong (L5 "Hollow Tube Test", "Bone in vinegar").
 - **Build:** bone model, cut plane, zoom, three cell types. M
 - **Reuse:** body viewer; cell viewer
 - **Care:** Cells are drawn large and few; the screen says so.
2. **Name:** Load Builds Bone
 - **Kind:** SIM
 - **Shows:** A bone slice with load arrows (a jumping child, a child in bed); thickness and spongy struts change over weeks.
 - **Child can:** Load slider, week slider, add food (calcium) and sunshine toggles.
 - **Teaches:** Bone grows thicker where loaded and is rebuilt all life (L5 "My bone-friendly week").
 - **Build:** simple rule on a grid of struts. M
 - **Reuse:** mechanics engine
 - **Care:** Real remodelling is more complex; the screen says it is a model.
3. **Name:** Three Joints
 - **Kind:** SIM
 - **Shows:** Hinge (elbow), ball and socket (hip), pivot (neck) with cartilage and fluid; a skeleton arm and leg.
 - **Child can:** Drag a joint, see the range, lock a joint, show ligament.
 - **Teaches:** Joint types and what each allows (L5 "Which Joint?"); elbow bends (L1).
 - **Build:** rigged limb, three joint demos. M
 - **Reuse:** mechanics engine; body viewer
 - **Care:** none
4. **Name:** A Broken Bone Mends
 - **Kind:** WALK
 - **Shows:** A fracture in four stages (blood clot, soft callus, hard callus, reshaping) with an X-ray view.
 - **Child can:** Time slider, splint on/off, X-ray toggle.
 - **Teaches:** Bone mends itself and a splint keeps it still (L5 "Splint it").
 - **Build:** four stage models. S
 - **Reuse:** life-cycle timeline
 - **Care:** none
5. **Name:** Whole Skeleton (existing)
 - **Kind:** VIEW
 - **Shows:** Existing Sketchfab "A human skeleton".
 - **Child can:** Turn, tap bones, count; baby vs adult toggle if a baby set is added later.
 - **Teaches:** Number of bones depends on age and counting (L5); elder skeleton (growing-old L5).
 - **Build:** embed with labels. S
 - **Reuse:** existing model: A human skeleton
 - **Care:** none

### body.digestion — Digestion
**Verdict:** ★★★ An eight-metre hidden tube with different jobs at each station; a fly-through at true length and with a slider is the best way.

1. **Name:** Food Journey
 - **Kind:** WALK
 - **Shows:** A bite travelling mouth, food pipe, stomach, small intestine, large intestine, exit; a length ruler and a clock.
 - **Child can:** Time slider, pause at each station for what is added (saliva, acid, bile, juices), scale toggle (tube drawn straight, 8 m).
 - **Teaches:** The whole path, its length and time (L4 "Food Tube on the Floor", "Sweetcorn Clock"); L5 adds each juice and its job.
 - **Build:** spline tube, particle bite, labels. L
 - **Reuse:** body viewer
 - **Care:** The gut is longer in a living person than in a dead one; the screen gives a range. Do not show the stomach as the main place of digestion.
2. **Name:** Squeeze Along
 - **Kind:** SIM
 - **Shows:** A food pipe with a bolus and rings of muscle; a person upside down.
 - **Child can:** Tilt the body, speed of the wave, thick or thin food.
 - **Teaches:** Food is pushed, not dropped (L4 "Head-Down Swallow").
 - **Build:** tube with travelling constriction. S
 - **Reuse:** body viewer
 - **Care:** none
3. **Name:** Folds and Villi
 - **Kind:** SIM
 - **Shows:** A slice of small intestine from smooth to folded to villi; food particles soaking in.
 - **Child can:** Fold level slider, count surface area, sugar particles absorbed per minute.
 - **Teaches:** A folded lining soaks up more (L4 "Pleated Cloth Test"); absorption (L5).
 - **Build:** procedural surface. M
 - **Reuse:** body viewer; flow engine
 - **Care:** none
4. **Name:** Lock and Key Enzymes
 - **Kind:** SIM
 - **Shows:** A starch chain, a fat droplet, a protein and three enzymes of different shapes; pH and temperature dial.
 - **Child can:** Drag an enzyme to a food; change acid; chew (crush) to open more surface.
 - **Teaches:** One enzyme, one job, and each station keeps the right conditions (L5 "Run Test", "Whole or Crushed"); bile breaks fat into drops (L4).
 - **Build:** simple shapes, snap rules. M
 - **Reuse:** cell viewer
 - **Care:** Shapes are idealised.
5. **Name:** Gut Ladder
 - **Kind:** VIEW
 - **Shows:** Digestive tubes of a cat, a person, a rabbit and a cow with chambers.
 - **Child can:** Turn, scale to body, tap the cow's chambers.
 - **Teaches:** Same tube, different lengths and chambers for different diets (L5 "Gut Ladder").
 - **Build:** four tube models. M
 - **Reuse:** animal viewer; body viewer
 - **Care:** Indian cow and rabbit; do not call one diet better.

### body.energy-from-food — Metabolism
**Verdict:** ★★ The cell's chemistry is invisible and a 3D cell helps at L5; most work here is numbers and tests.

1. **Name:** Inside the Cell: Break Down, Build Up
 - **Kind:** SIM
 - **Shows:** A cell with mitochondria; glucose and oxygen go in, carbon dioxide and heat come out, ATP tokens move to builders.
 - **Child can:** Add glucose, oxygen, switch to no oxygen (fermentation as in the yeast test), build a protein.
 - **Teaches:** Breaking down gives energy, building costs it, ATP carries it, heat is given off (L5 "Yeast Fuel Test").
 - **Build:** cell, particle agents, counters. L
 - **Reuse:** cell viewer
 - **Care:** Many steps are left out; the screen says "about ten steps are hidden". Not a power plant that "burns" food.
2. **Name:** One Idli's Journey
 - **Kind:** WALK
 - **Shows:** The atoms of one idli travelling into breath, heat, new tissue and waste.
 - **Child can:** Time slider; tap an atom type.
 - **Teaches:** Where the atoms of food go; turnover (L5).
 - **Build:** coloured atoms, timeline. M
 - **Reuse:** cell viewer; life-cycle timeline
 - **Care:** The body is rebuilt gradually; ranges not exact.

### body.growing-old — Growing old
**Verdict:** ★ Mostly interviews, measuring and talking; two scenes help.

1. **Name:** Why Reading Moves Away
 - **Kind:** SIM
 - **Shows:** An eye, lens and a page; the lens gets stiffer.
 - **Child can:** Age slider, move the page, see the focus point.
 - **Teaches:** Older eyes hold books far away (L3 "How Close Can You Read?").
 - **Build:** simple ray diagram in 3D. M
 - **Reuse:** body viewer
 - **Care:** Many elders see well; say ageing differs.
2. **Name:** Damage and Repair
 - **Kind:** SIM
 - **Shows:** A cell with DNA hit by damage; repair proteins mend most of it.
 - **Child can:** Damage rate, repair strength, years slider; see misses pile up.
 - **Teaches:** Ageing is mending more slowly (L5 "Damage and repair with beans").
 - **Build:** cell, counters. M
 - **Reuse:** cell viewer
 - **Care:** One of several ideas; the screen says scientists still argue.
3. **Name:** Skeleton across Ages (existing)
 - **Kind:** VIEW
 - **Shows:** Existing "A human skeleton" with notes on bone, joints, height (L5).
 - **Child can:** Turn.
 - **Teaches:** What ageing does to bones and joints.
 - **Build:** reuse of the bones scene. S
 - **Reuse:** existing model: A human skeleton
 - **Care:** none

### body.growing — Growing up
**Verdict:** NONE The lesson is measuring height and arm span with a tape; a 3D scene adds nothing.

### body.gut-and-bladder-health — A healthy gut and bladder
**Verdict:** ★★ The large intestine, kidney and bladder are hidden; short cutaways help.

1. **Name:** The Large Intestine Takes Water Back
 - **Kind:** SIM
 - **Shows:** The large intestine with waste moving through; water drawn back through the wall.
 - **Child can:** Fibre amount slider, drink slider, time; stool soft or hard.
 - **Teaches:** Fibre holds water; the large intestine decides softness (L4 "Soak Test").
 - **Build:** tube, water particles. M
 - **Reuse:** body viewer; flow engine
 - **Care:** Keep plain; no embarrassment, no stool images that are not clean diagrams.
2. **Name:** Two Paths: Kidney to Bladder
 - **Kind:** SIM
 - **Shows:** Kidneys, tubes, bladder with a ring muscle.
 - **Child can:** Drink slider, fill bladder, urge and let go.
 - **Teaches:** Solid and liquid waste leave by two separate paths; the bladder stretches (L4 "balloon bladder").
 - **Build:** model with fill. M
 - **Reuse:** body viewer
 - **Care:** Say bodies differ; stay respectful.

### body.heart-blood-breath — Heart, blood and breath
**Verdict:** ★★★ A beating pump, two loops and a thin lung wall are moving, hidden and three-dimensional.

1. **Name:** The Beating Heart (existing)
 - **Kind:** VIEW
 - **Shows:** Existing "A real-looking human heart" and "A heart cut open", with chambers and valves labelled.
 - **Child can:** Turn, cut, beat at a chosen rate, tap a chamber.
 - **Teaches:** The heart is a pump with chambers and valves; the pulse and lub-dub (L3, L5).
 - **Build:** embed, animation, labels. S
 - **Reuse:** existing model: A real-looking human heart; existing model: A heart cut open
 - **Care:** Heart is not where feelings live; show nerves and brain link.
2. **Name:** Two Loops
 - **Kind:** SIM
 - **Shows:** Blood going from heart to lungs and back, then to body and back, with red cells carrying oxygen.
 - **Child can:** Run slider (heart and breath speed up), pick organ, see where the blood goes, cold fingers.
 - **Teaches:** Double circulation; why the pace changes (L3, L4 "Pulse Detective").
 - **Build:** vessel tree, cell particles. L
 - **Reuse:** body viewer; flow engine
 - **Care:** Blood is always red; veins look blue through skin (say so).
3. **Name:** The Great Swap in the Lungs
 - **Kind:** SIM
 - **Shows:** Air sacs and capillaries; oxygen in, carbon dioxide out.
 - **Child can:** Zoom, thin or thick wall, wide or narrow surface, altitude (thin air).
 - **Teaches:** Gas exchange; why lungs are thin and wide (L4 "Big Surface, Fast Swap").
 - **Build:** alveoli cluster, particles. L
 - **Reuse:** body viewer; particle box
 - **Care:** Particle numbers are for show.
4. **Name:** Gills and Counter-flow
 - **Kind:** SIM
 - **Shows:** A gill filament with blood and water flowing the same way or the opposite way.
 - **Child can:** Flip the blood direction and see oxygen taken up.
 - **Teaches:** Direction matters in exchange (L5 "Bean Gill").
 - **Build:** two channels, oxygen gradient. M
 - **Reuse:** flow engine
 - **Care:** none
5. **Name:** Three Heart Plans
 - **Kind:** VIEW
 - **Shows:** Fish (one loop), frog (three chambers), human (two loops); a bird lung with one-way air.
 - **Child can:** Follow a blood drop; swap animal.
 - **Teaches:** Heart plans differ; bird lungs are one-way (L5 "Three Hearts on Paper").
 - **Build:** three heart models. L
 - **Reuse:** animal viewer; body viewer
 - **Care:** none
6. **Name:** Your Lungs (existing)
 - **Kind:** VIEW
 - **Shows:** Existing "Your two lungs".
 - **Child can:** Turn, fade, label.
 - **Teaches:** Path of air; lungs never empty (L5 "Half-Breath Test").
 - **Build:** embed. S
 - **Reuse:** existing model: Your two lungs
 - **Care:** none

### body.how-babies-grow — How a baby grows
**Verdict:** ★★★ Growth over time and a hidden womb need a slider on 3D bodies.

1. **Name:** Forty Weeks
 - **Kind:** WALK
 - **Shows:** One cell, a ball of cells, an embryo, a foetus to birth in the womb; size compared with a fruit.
 - **Child can:** Week slider, fruit line toggle, cut the womb, hear (the water).
 - **Teaches:** Nine months of growing and what a baby can do (L3 "How Big Was I?"); L4 adds growth speed graph.
 - **Build:** morph models; existing model: A baby at four weeks. L
 - **Reuse:** life-cycle timeline; existing model: A baby at four weeks
 - **Care:** Timing varies; say a due date is a guess (L5 survey). Gender-neutral wording.
2. **Name:** Placenta and Cord
 - **Kind:** VIEW
 - **Shows:** Womb, placenta where two bloodstreams meet without mixing, cord, water around the baby.
 - **Child can:** Cut, follow oxygen, toggle first breath switch.
 - **Teaches:** Food and air come by the cord; the first breath switches the body (L3, L4).
 - **Build:** model, flow arrows. M
 - **Reuse:** body viewer; flow engine
 - **Care:** none
3. **Name:** Colour Map of Cells
 - **Kind:** SIM
 - **Shows:** A sheet of cells with a signal that fades with distance; cells change colour by level.
 - **Child can:** Move the signal source, sharpen, cut the sheet.
 - **Teaches:** Cells can know where they are (L4 "Colour Map").
 - **Build:** grid with diffusion. S
 - **Reuse:** cell viewer
 - **Care:** none
4. **Name:** Hand Made by Taking Away
 - **Kind:** WALK
 - **Shows:** A paddle hand where cells between fingers die on purpose.
 - **Child can:** Time slider, stop the death signal (webbed fingers).
 - **Teaches:** Building by taking away (L4).
 - **Build:** morph. S
 - **Reuse:** life-cycle timeline
 - **Care:** none
5. **Name:** How a New Person Begins
 - **Kind:** WALK
 - **Shows:** Sperm cells swimming to an egg cell, fertilisation, first week to the womb wall; existing "Inside one cell".
 - **Child can:** Time slider, many or few sperm cells (Two Gates Test), zoom.
 - **Teaches:** Two cells with half the chromosomes each (L5).
 - **Build:** agents, morph. L
 - **Reuse:** cell viewer; life-cycle timeline; existing model: Inside one cell
 - **Care:** Must not suggest a race won by the strongest; say sperm cells are helped by the body. Families come in many kinds (L5), IVF shown without judgement.

### body.how-bodies-build-themselves — From one cell to a whole body
**Verdict:** ★★★ Flat sheets folding into tubes is a 3D idea that pictures cannot show.

1. **Name:** Fold an Embryo
 - **Kind:** WALK
 - **Shows:** A ball of cells forming three layers, then a sheet rolling into a neural tube and a gut tube.
 - **Child can:** Slider, colour layers, tap a layer for what it makes.
 - **Teaches:** Gastrulation, germ layers, folding (L5 "Fold a Body from Three Sheets").
 - **Build:** morph with vertex animation. L
 - **Reuse:** life-cycle timeline; cell viewer
 - **Care:** Simplified; real folding is messier.
2. **Name:** Hox Address Switches
 - **Kind:** SIM
 - **Shows:** A fly body in segments with switches; a legs-where-antennae mutant.
 - **Child can:** Flip Hox switches, see parts change.
 - **Teaches:** Master switch genes set the place (L5 "Address Game").
 - **Build:** segmented fly. M
 - **Reuse:** animal viewer
 - **Care:** Say switches work with many others.
3. **Name:** Regrow an Arm
 - **Kind:** WALK
 - **Shows:** An axolotl leg cut at different places and regrowing.
 - **Child can:** Cut point, time slider, compare human.
 - **Teaches:** Cells know where they are, regrowing (L5).
 - **Build:** morph. M
 - **Reuse:** life-cycle timeline
 - **Care:** Why humans cannot is still a question.

### body.how-we-breathe — How we breathe
**Verdict:** ★★★ The ribs and diaphragm, and the branching airway, cannot be seen from outside.

1. **Name:** Chest Bellows
 - **Kind:** SIM
 - **Shows:** Ribs, diaphragm, lungs, bottle-and-balloon model side by side.
 - **Child can:** Pull or relax the diaphragm, lift ribs, hold breath.
 - **Teaches:** Lungs cannot move themselves; more room makes air push in (L3 "Bottle Chest").
 - **Build:** rigged chest. M
 - **Reuse:** body viewer; mechanics engine
 - **Care:** Say outside air pressure pushes air in, not that the lungs "suck".
2. **Name:** Follow One Breath
 - **Kind:** WALK
 - **Shows:** Air through nose, voice box, windpipe, branching tubes to air sacs; surfactant film.
 - **Child can:** Slider, zoom, tap nose cleaning, cough or sneeze.
 - **Teaches:** The path, the filter, the tree turned upside down (L3).
 - **Build:** branching tree (L-system), particles. L
 - **Reuse:** body viewer; flow engine
 - **Care:** none
3. **Name:** Voice Box
 - **Kind:** SIM
 - **Shows:** Vocal cords seen from above, vibrating.
 - **Child can:** Pitch and loudness sliders.
 - **Teaches:** Voice is breath going out (L3).
 - **Build:** model. M
 - **Reuse:** body viewer; wave/field engine
 - **Care:** none

### body.immune-system — The immune system
**Verdict:** ★★★ The cells, walls and fitting shapes are too small and too many to picture without a moving 3D world.

1. **Name:** Past the Walls
 - **Kind:** SIM
 - **Shows:** A cut in skin; germs enter; phagocytes (existing "A white blood cell") eat them; redness, heat and pus.
 - **Child can:** Cut, add germs, call help, time slider; inflammation view.
 - **Teaches:** Walls, white cells, inflammation (L3 "Be a Phagocyte").
 - **Build:** agents; existing models: A white blood cell; A bacterium. M
 - **Reuse:** cell viewer; existing model: A white blood cell; existing model: A bacterium, a germ up close
 - **Care:** Not all microbes are bad; some live as friends and some are part of the defence.
2. **Name:** Key Shop
 - **Kind:** SIM
 - **Shows:** Thousands of random cells with different shapes and one key that fits a germ's shape.
 - **Child can:** Number of cell types, wait; fitting cell multiplies.
 - **Teaches:** The body picks a defender and copies it (L4 "Key Shop").
 - **Build:** shapes, clone rule. M
 - **Reuse:** cell viewer
 - **Care:** Say the body does not copy the germ.
3. **Name:** First Time, Second Time
 - **Kind:** WALK
 - **Shows:** A germ meets the body twice; memory cells; a vaccine.
 - **Child can:** Dose, booster, changing germ.
 - **Teaches:** Memory and how a vaccine teaches (L4).
 - **Build:** agents and graph. M
 - **Reuse:** cell viewer
 - **Care:** Say vaccines carry harmless parts; say herd protection helps those who cannot be vaccinated.
4. **Name:** Antibody and Allergy
 - **Kind:** VIEW
 - **Shows:** A Y-shaped antibody gripping a germ; mast cell and histamine in an allergy.
 - **Child can:** Turn, block/clump/flag modes.
 - **Teaches:** What antibodies do; allergy is a full alarm for a harmless thing (L5).
 - **Build:** models. M
 - **Reuse:** cell viewer
 - **Care:** Virus (HIV) shown with respect; no fear, no age-gating; clear that HIV does not spread by hugs.

### body.inside-a-tooth — Inside a tooth
**Verdict:** ★★★ The hidden layers and the root in the jaw need cutting in 3D.

1. **Name:** Tooth Cutaway
 - **Kind:** VIEW
 - **Shows:** A molar cut open: enamel, dentine tubes, pulp, root, fibres holding it like a hammock, gum.
 - **Child can:** Cut, zoom into dentine tubes, toggle layers.
 - **Teaches:** Crown and root; enamel is the hardest, no living cells; teeth are not bones (L4).
 - **Build:** model. M
 - **Reuse:** body viewer
 - **Care:** none
2. **Name:** Sugar and Acid Day
 - **Kind:** SIM
 - **Shows:** Plaque on a tooth; bacteria turn sugar to acid; enamel dissolves, saliva repairs.
 - **Child can:** Add sweets at times, brush, fluoride toggle, neem stick.
 - **Teaches:** How often you eat sweet things matters (L4 "Eggshell Test", "My sweet-time diary").
 - **Build:** tooth, rule-based minerals. M
 - **Reuse:** cell viewer
 - **Care:** Say fluoride has benefits and an excess marks teeth; keep plain.
3. **Name:** Two Sets of Teeth
 - **Kind:** WALK
 - **Shows:** A jaw from baby to adult, 20 milk teeth then up to 32.
 - **Child can:** Age slider, tap a tooth.
 - **Teaches:** Four shapes, two sets (L4 "Teeth map").
 - **Build:** jaw. M
 - **Reuse:** life-cycle timeline; animal viewer
 - **Care:** none

### body.keeping-balance — Homeostasis
**Verdict:** ★★ A feedback loop is best seen as a running diagram; the body scenes help, but machines and tests carry much of it.

1. **Name:** The Body's Thermostat
 - **Kind:** SIM
 - **Shows:** A body, sensors in skin, the brain control, and sweat, shiver, goosebumps, blood flow; a temperature graph.
 - **Child can:** Hot/cold slider, humidity slider (sticky monsoon day), run.
 - **Teaches:** Notice, decide, act; sweat cools when it dries (L3 "Sweaty Tumbler").
 - **Build:** body, graph, loop. M
 - **Reuse:** feedback-loop engine; body viewer
 - **Care:** Body does not "want"; say it is a loop. Not exactly 37 degrees everywhere.
2. **Name:** Two Pushes Make a Steady Level
 - **Kind:** SIM
 - **Shows:** A tank with an inflow and an outflow, linked to blood sugar with insulin and glucagon.
 - **Child can:** Meals, add a delay, break the loop (diabetes).
 - **Teaches:** Negative feedback, delay and overshoot (L4 "Level Bottle", "Sugar See-Saw").
 - **Build:** tank sim and graph. M
 - **Reuse:** feedback-loop engine
 - **Care:** Diabetes shown with care; not a fault of the person.
3. **Name:** Loop Workshop
 - **Kind:** SIM
 - **Shows:** A float valve, a bending-strip iron, a governor and a blood pressure loop on standing up.
 - **Child can:** Change set point, add delay, on-off vs how-much control.
 - **Teaches:** Every loop has sensor, control, effector; delay needs a fast loop (L5 "Stick Test", "Iron Light Test").
 - **Build:** four mini machines. L
 - **Reuse:** feedback-loop engine; mechanics engine
 - **Care:** A loop does not want; say "no goal in the machine".
4. **Name:** Brain (existing)
 - **Kind:** VIEW
 - **Shows:** Existing "A human brain" with the hypothalamus marked.
 - **Child can:** Turn.
 - **Teaches:** Control centre (L3, L5).
 - **Build:** embed, marker. S
 - **Reuse:** existing model: A human brain
 - **Care:** Control is spread through the body; the brain is one part.

## Batch summary

### 1. Counts
| Item | Count |
|---|---|
| Topics in batch | 38 |
| ★★★ | 16 |
| ★★ | 9 |
| ★ | 7 |
| NONE | 6 |
| Total scenes | 129 |
| SIM / VIEW / WALK | 69 / 35 / 25 |
| Size S / M / L | 38 / 72 / 19 |

### 2. Shared pieces and how many scenes in this batch use each
- animal viewer: 32
- existing model (Sketchfab): 24
- body viewer: 20
- flow engine: 19
- life-cycle timeline: 16
- cell viewer: 15
- mechanics engine: 12
- colony engine: 8
- particle box: 8 (includes one marked "first use")
- sky dome: 7
- Earth globe: 6
- house cutaway: 6
- wave/field engine: 6
- feedback-loop engine: 3

### 3. Topics not judged well
- animals.animal-minds, animal-behaviour.animal-learning, animal-behaviour.foraging-and-survival: the digests are mostly experiments with people and paper games; I kept scenes few and cannot tell how much the child would gain from 3D beyond those.
- body.how-babies-grow and body.immune-system L5 touch sensitive subjects (conception, HIV); the scenes are listed but the Care notes need the founder's review before building.
- Several scenes marked "Care: none" are simple; a reviewer should check for hidden misconceptions (for example the camel hump, woodpecker shock-absorption and "cold-blooded" scenes carry old myths).
- Quality note: scenes in the animals.* and animal-behaviour.* topics are briefer than those in body.* because I wrote them first; a second pass could add more per-level detail.
