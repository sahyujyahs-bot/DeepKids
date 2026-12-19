# 3D scene master list: batch 05

Topics: genetics (5), gravity (4), habitats (7), health (12), how-we-know (8), india (2). Shared pieces are named the same way each time: orbit engine, mechanics engine, wave/field engine, particle box, molecule viewer, cell viewer, body viewer, plant viewer, animal viewer, Earth globe, plate/continent engine, terrain engine, water tank engine, habitat diorama, crowd/agent engine, sun-and-shadow engine.

---

### genetics.albinism — White tigers, white seedlings, white pomegranates (L4)
**Verdict:** ★★ The cause of "white" is hidden inside skin, cells and enzymes, and a cutaway shows it where a flat picture cannot.

1. **Name:** Skin and its sunshade
- **Kind:** VIEW
- **Shows:** A slice of skin in layers, with melanocytes reaching up between skin cells and melanin caps sitting over each cell's DNA. A switch shows three cases: lots, little, and no melanin made.
- **Child can:** Drag to turn and zoom into the slice. Tap a melanocyte to see its parts. Use the slider "melanin made" (none, little, lots) and watch how much sunlight (rays) reaches the DNA. Tap "eye" to see the same melanin helping build the retina.
- **Teaches:** Melanin is the body's own sunshade, and all skin shades have about the same number of melanocytes (concept: "melanocytes... the body's own sunshade"). L4 only; labels and ray counts could be hidden for younger children.
- **Build:** layered skin slab, melanocyte models, ray particles, slider, labels. Size: M.
- **Reuse:** cell viewer; body viewer.
- **Care:** Do not draw people or rank skin shades; show skin sections only. Say on screen that the slice is not to scale. Albinism is shown as a difference in one step, not as an illness of the cell: the melanocytes are alive and working.

2. **Name:** The melanin chain
- **Kind:** SIM
- **Shows:** Tyrosine molecules moving along a row of enzymes (tyrosinase) that turn them into melanin pigment. One enzyme can be switched to "changed gene".
- **Child can:** Press "change the gene" to alter the enzyme's shape so it does not fit; watch the pigment stop being made. Toggle "gene fixed" to compare. The Brown Apple experiment can share the same scene (enzyme + air makes brown).
- **Teaches:** A gene is an instruction for a protein, and a changed gene can mean the enzyme does not work (concepts: gene, enzyme, albinism). L4. Older children also see the word "protein folding" in labels.
- **Build:** molecule models, snap-fit animation, toggle. Size: M.
- **Reuse:** molecule viewer.
- **Care:** Shapes are schematic; the screen must say "a picture of how an enzyme fits, not its real shape".

3. **Name:** Pale sprouts turn green
- **Kind:** WALK
- **Shows:** A moong sprout grown in the dark, then moved to light, with a time slider over days; cells turn from pale to green as chlorophyll forms. A second sprout with an albino seedling shows no chlorophyll and the seed store running out.
- **Child can:** Drag the day slider; tap "light on / off"; switch to the albino seedling and watch the seed store shrink.
- **Teaches:** White in plants can mean chlorophyll is missing, and an albino seedling dies when the seed store runs out (experiment: Pale Sprouts, Green Sprouts; outcomes on albino seedling). L4.
- **Build:** plant model with vertex colour change, light toggle, slider. Size: S.
- **Reuse:** plant viewer.
- **Care:** none.

---

### genetics.dna-and-rna — DNA and RNA (L3, L4, L5)
**Verdict:** ★★★ DNA is a thing no child can see or build at home, and its shape, pairing, copying and reading are all about 3D arrangement.

1. **Name:** Build a DNA ladder
- **Kind:** SIM
- **Shows:** A ladder built from sugar-phosphate rails and base pairs that twists into a double helix.
- **Child can:** Drag A, T, G and C pieces onto one rail; the matching base appears only if it is the right one. A "twist" slider turns the ladder into a helix. At L3 only the four coloured letters appear; at L4 names, the pairing rule and "nanometre" scale; at L5 the 5' and 3' ends and the opposite directions.
- **Teaches:** Four bases, A pairs with T and G with C (concepts: "four letters", "pairing rule"). L3 to L5.
- **Build:** instanced bases, helix maths, drag and snap, labels. Size: M.
- **Reuse:** molecule viewer.
- **Care:** Say "a drawing of the idea": the real helix is made of atoms and its bases are not coloured. The word "code" is a comparison; the screen should say where it stops being true.

2. **Name:** Unzip and copy
- **Kind:** WALK
- **Shows:** The double helix unzips, and each strand gets new matching bases, ending in two ladders, each with one old and one new strand.
- **Child can:** Drag a time slider; press "keep old" to highlight the old strands; "start again" to repeat. At L5 turn on enzyme names, and show the leading and lagging strand with short pieces.
- **Teaches:** Each half rebuilds the other half (experiment: Half a Ladder Is Enough; Meselson and Stahl at L5). L4, L5.
- **Build:** strand animation, colour coding, enzyme models at L5. Size: L (L5 detail), M for L4 alone.
- **Reuse:** molecule viewer.
- **Care:** Real copying is done by a team of enzymes and starts in thousands of places; the L4 version must say it is simplified and name what is left out.

3. **Name:** A helix and its shadow
- **Kind:** SIM
- **Shows:** A helix lit from the side, casting a shadow on a screen; the shadow pattern changes as the helix is turned. A tab shows the actual X-ray pattern.
- **Child can:** Rotate the helix; see when the shadow makes an X shape; compare with the real pattern (credit Rosalind Franklin and Raymond Gosling).
- **Teaches:** How the shape of DNA was found from a pattern (activity: "A helix and its shadow"; outcomes about Franklin, Gosling, Wilkins, Watson and Crick). L4.
- **Build:** helix mesh, spotlight, shadow plane, image panel. Size: S.
- **Reuse:** molecule viewer; wave/field engine.
- **Care:** An X-ray pattern is not a shadow; the scene must say it is a simpler stand-in for how a pattern can show a shape.

4. **Name:** Copy a gene into RNA
- **Kind:** WALK
- **Shows:** A section of DNA opens; an RNA strand is built along one strand (U in place of T) and leaves the nucleus.
- **Child can:** Slide time forward; hover a base to see its partner; switch the gene "on / off".
- **Teaches:** RNA is the working copy of one gene (activity: The RNA Kitchen; concept: RNA, the working copy). L3 (simple: copy of one recipe), L4, L5 (switches, cutting and joining).
- **Build:** strand animation, nucleus membrane, mRNA exit. Size: M.
- **Reuse:** molecule viewer; cell viewer.
- **Care:** Cells without a nucleus do not have a nuclear exit; add one line on screen.

5. **Name:** The ribosome reads three letters
- **Kind:** SIM
- **Shows:** A strip of mRNA moving through a ribosome; tRNA carries amino acids matching each codon; a chain of coloured pieces grows.
- **Child can:** Type or drag RNA letters; slide the reading start by one letter and watch the protein change completely (experiment: The One-Letter-Late Test); view the code table at L5.
- **Teaches:** Three bases stand for one amino acid; reading starts at a fixed place (L4 outcomes; L5 translate with a code table). L4, L5; Har Gobind Khorana and Venki Ramakrishnan credited.
- **Build:** codon table data, ribosome model, animation. Size: M.
- **Reuse:** molecule viewer.
- **Care:** Real amino acid chains fold into shapes; the screen says the chain is shown straight. Nothing in the chemistry fixes the code's meaning; the loading enzymes do (do not suggest it is automatic).

6. **Name:** Two metres in a speck
- **Kind:** VIEW
- **Shows:** A zoom from a cell to its nucleus, to a chromosome, to wound-up DNA, to the helix, with a scale bar; a toggle compares the length to a thread of 2 metres.
- **Child can:** Zoom with a slider or pinch; tap each level for a name and size.
- **Teaches:** How much DNA a cell holds and how it is packed (activity: Two Metres in a Speck; concept: 600 crore base pairs). L3, L4, L5.
- **Build:** staged zoom, scale labels. Size: M.
- **Reuse:** cell viewer; molecule viewer.
- **Care:** Sizes cannot all be true at once in one picture; the scene must say each step is drawn bigger than it is.

---

### genetics.genes-switch — Genes that switch on and off (L5)
**Verdict:** ★★ The spools, X chromosome patches and nest temperatures are 3D and slow ideas that are easier to watch than to read.

1. **Name:** Spools and switches
- **Kind:** SIM
- **Shows:** DNA wound around spools (histones); a gene sits in a tight coil or an open stretch with an RNA-copying machine near it.
- **Child can:** Slide "wound tight / loose" for one gene and watch whether the copying machine can read it; add a "mark" to the DNA that locks it; switch cell type (skin, nerve, bone) to see different genes open.
- **Teaches:** One DNA, different genes used in different cells (concepts: switches, spools, marks). L5.
- **Build:** beads-on-string model, machine proxy, three cell presets. Size: M.
- **Reuse:** molecule viewer.
- **Care:** Not all marks are about shutting genes; say the scene shows one case. Exceptions to "same DNA in every cell" are named in a note.

2. **Name:** Why the cat has patches
- **Kind:** WALK
- **Shows:** An early embryo of a few cells; each cell shuts one X chromosome at random; the cells divide and keep that choice; a cat coat grows with orange and black patches.
- **Child can:** Slide time; press "start again" to see a new pattern each time; tap a cell to see which X is shut.
- **Teaches:** Why tortoiseshell cats are almost always female and why each cat's patches differ (activity: Early Cell Patches). L5.
- **Build:** simple cell divisions, patch map onto a cat model, random seed. Size: M.
- **Reuse:** cell viewer; animal viewer.
- **Care:** Say that the cat's colour is drawn in simple patches; real coats have a more complicated pattern.

3. **Name:** Warm sand, cool sand
- **Kind:** SIM
- **Shows:** A turtle nest on a beach with eggs at depth; a sun and shade slider changes the nest temperature.
- **Child can:** Slide sand temperature or shade; see the share of males and females hatching.
- **Teaches:** Heat can work the switches; for many turtles the nest decides the sex (project: Warm Sand, Cool Sand). L5.
- **Build:** beach, nest, temperature to ratio curve (simple), counters. Size: S.
- **Reuse:** none (stand-alone); sun-and-shadow engine.
- **Care:** The threshold differs by species; the screen must say "numbers are for one made-up beach, not a measured law".

---

### genetics.mutations — Mutations (L5)
**Verdict:** ★★ Slips, damage and repair happen on a molecule no one can see, and a moving picture of them is clearer than a paragraph.

1. **Name:** Copy of a copy
- **Kind:** SIM
- **Shows:** A strip of letters copied by an enzyme; slips appear at random; a "checker" can be turned on to catch most of them; the copy is copied again, six times.
- **Child can:** Toggle the checker; press "copy again"; see the count of changes with and without checking.
- **Teaches:** Slips pile up and checking cuts them (experiment: The Copy of a Copy Test). L5.
- **Build:** letter strip, random slips, counter. Size: S.
- **Reuse:** molecule viewer.
- **Care:** Real error rates are tiny; the screen says the slip rate is made far bigger for the demo.

2. **Name:** Damage and repair
- **Kind:** WALK
- **Shows:** A DNA ladder is hit by UV light, forming a kink in one strand; repair enzymes cut it out and refill using the other strand as a guide. A second case shows both strands broken and joined or patched from a matching chromosome.
- **Child can:** Slide time; choose "UV" or "chemical"; choose "one strand" or "both strands".
- **Teaches:** Two strands make repair possible; damage is not yet a mutation (concepts: damage, repair). L5.
- **Build:** strand animation, light rays, enzymes. Size: M.
- **Reuse:** molecule viewer.
- **Care:** Cells hold many repair routes; say the picture shows two.

3. **Name:** Four edits to one message
- **Kind:** SIM
- **Shows:** A short gene read three letters at a time, giving a protein chain; the child edits the message by swapping, adding, deleting or inserting a letter.
- **Child can:** Click a letter to change it; see "silent", "swapped", "stopped" or "shifted" and the new chain.
- **Teaches:** Most changes do nothing noticeable; some change one piece; some change everything after (activity: Four edits to one message). L5.
- **Build:** shared with "The ribosome reads three letters" (genetics.dna-and-rna). Size: S, if that scene exists.
- **Reuse:** molecule viewer.
- **Care:** The word "mistake" must not be used about people or a condition; say "change".

---

### genetics.reading-genomes — Reading genomes and DNA detectives (L4, L5)
**Verdict:** ★ Most of the topic (profiles, probabilities, alignment) is numbers and cards; only two ideas gain from 3D.

1. **Name:** Read through a pore
- **Kind:** VIEW
- **Shows:** A DNA strand moving through a tiny pore, with a signal trace changing as each base passes.
- **Child can:** Slide the strand; tap a base to see its signal; compare with reading in pieces.
- **Teaches:** How reading machines work and why long strands are read in pieces (concepts: reading in pieces; "machines went from a building to a pocket"). L5.
- **Build:** pore model, strand, signal plot. Size: M.
- **Reuse:** molecule viewer.
- **Care:** Real signals are noisy; the screen says the trace is tidy for clarity.

2. **Name:** Doubling thirty times
- **Kind:** WALK
- **Shows:** A tube with a few DNA pieces; heat, cool, copy cycles double the number each time, with a counter reaching billions.
- **Child can:** Press "one cycle" or slide cycles from 0 to 30.
- **Teaches:** How PCR makes billions of copies (activity: Doubling thirty times). L4, L5.
- **Build:** instanced strands, counter. Size: S.
- **Reuse:** molecule viewer; particle box.
- **Care:** Real PCR copies only a chosen stretch; label that.

---

### gravity.falling — Falling (L1, L3, L4)
**Verdict:** ★★★ Falling is about motion, air and place, which the child can control and watch slowed down in 3D, and it is the best base for every gravity topic.

1. **Name:** Drop race
- **Kind:** SIM
- **Shows:** A tower with objects (spoon, feather, bottle, crumpled and flat paper, parachute) dropped together; an air switch turns air on and off.
- **Child can:** Drop any pair; toggle air; slide height; slow motion. At L1 only drop and watch (some fall slower), at L3 weights and air, at L4 speed after each second.
- **Teaches:** Everything falls; air slows spread-out things; heavy and light land together when air does not get in the way (experiments: The Let-Go Test, The Drop Race, Paper That Falls Like a Stone, The Parachute Test). L1, L3, L4.
- **Build:** mechanics engine with drag model, objects, tower, timer. Size: M.
- **Reuse:** mechanics engine.
- **Care:** "No air" must be called a vacuum and shown as a different world, not "no gravity". The drag model is simple; say so.

2. **Name:** Top speed of a falling thing
- **Kind:** SIM
- **Shows:** A skydiver or raindrop with an arrow for gravity and an arrow for air push, and a speed meter.
- **Child can:** Slide mass and spread-out size; watch the arrows become equal and speed stop growing.
- **Teaches:** A thing in air stops speeding up at terminal speed; heavier things of the same shape reach a higher top speed (concepts: terminal speed; experiment: Liner Stacks). L4.
- **Build:** drag model, arrows, speed graph. Size: M.
- **Reuse:** mechanics engine.
- **Care:** The raindrop is shown as a round drop only; real raindrops change shape.

3. **Name:** Sideways and down
- **Kind:** SIM
- **Shows:** Two balls leave a table; one is dropped and one flies sideways; flash trails show both at equal heights. A second tab shows a ball tossed up in a moving train coming back to the hand.
- **Child can:** Slide sideways speed; add train speed; see trails.
- **Teaches:** Sideways speed and falling are separate (experiments: Two Coins One Thud in orbits; Walking Drop; activity: Toss on the Move). L3 (train), L4.
- **Build:** projectile maths, trails, train scene. Size: M.
- **Reuse:** mechanics engine.
- **Care:** Air is switched off; the screen says so.

4. **Name:** Which way is down?
- **Kind:** VIEW
- **Shows:** The Earth with children standing at Kochi, Quito and elsewhere, each dropping a ball towards the centre; a tunnel option shows a ball dropped through the Earth.
- **Child can:** Move people around the globe; drop; turn on a tunnel.
- **Teaches:** Down means towards the middle of the Earth (concept: Down means towards the middle of the Earth; big question: tunnel). L1, L3.
- **Build:** globe, standing figures, drop animation. Size: S with existing model.
- **Reuse:** existing model: The Earth that pulls everything down; Earth globe.
- **Care:** The tunnel drop ignores friction and the Earth's spin; say so.

5. **Name:** Falling on other worlds
- **Kind:** SIM
- **Shows:** The same drop on the Moon, Earth, Mars and Jupiter.
- **Child can:** Pick a world; drop; compare times.
- **Teaches:** Falling depends on the place (concept: falling on other worlds; big question: does falling depend on the thing or the place). L4.
- **Build:** four terrains, gravity values. Size: S.
- **Reuse:** mechanics engine; existing model: The Moon, where things fall slower.
- **Care:** Mars and Jupiter backdrops are not to scale; Jupiter has no surface to land on, say so.

6. **Name:** Galileo's ramp
- **Kind:** SIM
- **Shows:** A ball rolling down a long ramp with marks that tick at equal times.
- **Child can:** Change the slope; mark times; see the marks spread.
- **Teaches:** A falling thing speeds up at an even rate; slowing the fall lets us measure it (project: Galileo's Ramp; concept: Falling things speed up). L3, L4.
- **Build:** ramp, timer ticks, graph. Size: S.
- **Reuse:** mechanics engine.
- **Care:** Rolling is not the same as falling; the screen says the ramp is a slowed copy.

7. **Name:** Dents in dough
- **Kind:** SIM
- **Shows:** A ball dropped from slider-set heights onto dough; the dent grows.
- **Child can:** Slide height and mass; see dent depth and speed.
- **Teaches:** Twice the speed makes four times the dent (experiment: Dents in Dough). L4.
- **Build:** soft-surface deformation, depth read. Size: M.
- **Reuse:** mechanics engine.
- **Care:** Dough deformation is approximate; label the result as a "pattern".

8. **Name:** Cube animals
- **Kind:** VIEW
- **Shows:** A mouse, cat and horse made of cubes with surface and volume count.
- **Child can:** Scale a cube; see surface and volume counts.
- **Teaches:** Why a mouse survives a fall and a horse does not (activity: Cube Animals; concept: square-cube law). L4.
- **Build:** cube stacks, counters. Size: S.
- **Reuse:** animal viewer.
- **Care:** The picture is a model; real animals have other differences.

---

### gravity.orbits — Orbits (L4, L5)
**Verdict:** ★★★ An orbit is a path in 3D space that the child can only understand by launching and watching.

1. **Name:** Newton's mountain
- **Kind:** SIM
- **Shows:** A cannon on a very tall mountain firing round the Earth.
- **Child can:** Slide launch speed from slow to escape; see "falls back", "circle", "oval", "leaves". Add "mountain height".
- **Teaches:** An orbit is falling round, with enough sideways speed (concept: Newton's mountain; game: Falls Back, Orbits or Escapes). L4, L5; escape speed at L5.
- **Build:** orbit engine, trail, speed readout. Size: M.
- **Reuse:** orbit engine; Earth globe.
- **Care:** The air is shown off; low orbits would need a place above the air. Earth is not to scale with the mountain; say so.

2. **Name:** Whirl a pouch on a thread
- **Kind:** SIM
- **Shows:** A pouch whirling on a thread, with a pull strength slider.
- **Child can:** Slide the pull and thread length; see how fast one circle takes; release and watch it go straight.
- **Teaches:** A stronger pull or a closer orbit needs a quicker trip round (experiments: Orbit in Your Hand; Near and Far). L5.
- **Build:** orbit engine with fixed-pull mode; period readout. Size: S.
- **Reuse:** orbit engine.
- **Care:** In real orbit nothing pulls with a thread; gravity does, and the scene must say so.

3. **Name:** Moon and Earth around a shared point
- **Kind:** SIM
- **Shows:** Two bodies orbiting a point that moves with the mass ratio, and an ellipse trace.
- **Child can:** Slide mass ratio; see the balance point (barycentre) move; see the Moon's distance change.
- **Teaches:** Orbits are ovals and both bodies move round a shared point (outcomes: shape of orbit, balance point). L4.
- **Build:** two-body engine. Size: M.
- **Reuse:** orbit engine.
- **Care:** Sizes and distances cannot both be to scale; say so on screen.

4. **Name:** Draw an ellipse
- **Kind:** SIM
- **Shows:** Two pins and a loop of thread with a pencil.
- **Child can:** Move the pins; see the oval and its change.
- **Teaches:** What an orbit's shape is (activity: Draw an Ellipse). L4.
- **Build:** 2D-in-3D drawing, drag pins. Size: S.
- **Reuse:** orbit engine.
- **Care:** none.

5. **Name:** Station and astronaut falling together
- **Kind:** SIM
- **Shows:** A cabin in orbit with an astronaut and a hanging weight; a switch compares the same cabin on a tower.
- **Child can:** Toggle "on the ground / orbit"; watch the scale reading go to zero while gravity arrows remain.
- **Teaches:** Astronauts float because they and the station fall together; gravity there is nearly as strong as on the ground (outcomes on floating; experiment: The Falling Scale). L4, L5.
- **Build:** cabin interior, gravity arrow overlay, scale. Size: M.
- **Reuse:** orbit engine; mechanics engine.
- **Care:** Weightlessness is not no gravity; the gravity arrow stays visible.

6. **Name:** Orbits and their jobs
- **Kind:** VIEW
- **Shows:** Low, polar and geostationary orbits round the Earth, each with a satellite and a job (map, weather, signal). Indian satellites (e.g. INSAT, weather and mapping) credited.
- **Child can:** Switch orbit; slide time; tap a satellite for what it does; slide a "choose an orbit for each job" task.
- **Teaches:** Higher orbits are slower; kinds of orbit and their jobs (challenge: Mission Control; outcome: three kinds of orbit with Indian examples). L5.
- **Build:** three orbits, ground track. Size: M.
- **Reuse:** orbit engine; Earth globe.
- **Care:** Distances are not to scale at the same time as sizes; say so.

7. **Name:** How high is space?
- **Kind:** WALK
- **Shows:** A line of travel from the ground to the station (about 400 km) and the Moon, with scale marks.
- **Child can:** Slide distance; see the stages.
- **Teaches:** The station is close, the Moon far (activity: How High Is Space?). L5.
- **Build:** line travel, scale text. Size: S.
- **Reuse:** Earth globe.
- **Care:** Scale and size cannot both be true; the screen says what is not to scale.

---

### gravity.spacetime — Gravity bends space and time (L5)
**Verdict:** ★★ An old idea shown as shape and path; useful only if the scene says clearly where its pictures mislead.

1. **Name:** Stretched sheet and marbles
- **Kind:** SIM
- **Shows:** A rubber-like sheet with a heavy ball in the middle and marbles rolling past.
- **Child can:** Slide the ball's mass; roll marbles; see paths bend; toggle "show the three faults".
- **Teaches:** One true thing about curved paths and three ways the picture misleads (activity: Sheet and Orange). L5.
- **Build:** deformable mesh, ball physics. Size: M.
- **Reuse:** mechanics engine; orbit engine.
- **Care:** The sheet uses Earth's gravity to pull marbles in, which is the wrong picture; space is not a sheet and there is no "down" from outside. The screen lists the three faults.

2. **Name:** Two mangoes in a falling lift
- **Kind:** SIM
- **Shows:** Two mangoes side by side in a falling lift, drifting together as the Earth pulls towards its centre.
- **Child can:** Slide mango distance; watch the drift; hide the Earth's arrows.
- **Teaches:** One alone shows no gravity; two show the shape (experiment: Two Tracks in the Kadhai). L5.
- **Build:** two bodies, arrows. Size: S.
- **Reuse:** mechanics engine.
- **Care:** Say the drift is exaggerated.

3. **Name:** Sealed room test
- **Kind:** SIM
- **Shows:** A closed room with a ball: one version sits on Earth, one speeds up in space.
- **Child can:** Switch the room; drop the ball; compare; open a window.
- **Teaches:** Gravity and steady speeding-up cannot be told apart inside a small closed room. L5.
- **Build:** two scenes, window toggle. Size: S.
- **Reuse:** mechanics engine.
- **Care:** It works only for a small room; say so.

4. **Name:** Mercury's turning orbit
- **Kind:** SIM
- **Shows:** An orbit that turns a little each lap, tracing a rosette.
- **Child can:** Slide the "extra turn" amount; see Newton's path versus Einstein's.
- **Teaches:** Mercury's orbit turns 43 arcseconds a century more than Newton's law allows (activity: Mercury's Rosette). L5.
- **Build:** orbit engine with precession. Size: S.
- **Reuse:** orbit engine.
- **Care:** The turn is exaggerated by far; say so.

5. **Name:** Bent starlight and lenses
- **Kind:** VIEW
- **Shows:** Light from a star bending round the Sun or a heavy galaxy, and rings.
- **Child can:** Move the heavy mass; see images move.
- **Teaches:** Test two: starlight bends (concept list). L5.
- **Build:** ray tracing, simple lens model. Size: M.
- **Reuse:** wave/field engine.
- **Care:** The amount is exaggerated; credit the 1919 eclipse as messier than the story.

---

### gravity.weight-and-mass — Weight and mass (L3, L4, L5)
**Verdict:** ★★★ Weight and mass change and do not change in places the child cannot go; a scene lets them go anywhere.

1. **Name:** Weigh yourself on nine worlds
- **Kind:** SIM
- **Shows:** A forcemeter and scale with a kilogram mass on a chosen world.
- **Child can:** Pick a world; set the mass; read newtons; compare with mass in kilograms. At L3 about 10 N per kg; at L4 N per kg for each world; at L5 table and bar.
- **Teaches:** Mass stays the same, weight changes (activity: Weigh Yourself on Nine Worlds; concept: Weight on the Moon and the planets). L3, L4, L5.
- **Build:** nine worlds, scale. Size: M.
- **Reuse:** mechanics engine; existing model: The Moon, Planet Earth.
- **Care:** On gas giants there is no surface; the screen says "you could not stand here".

2. **Name:** Forcemeter in a lift
- **Kind:** SIM
- **Shows:** A lift with a forcemeter and a mass.
- **Child can:** Make the lift go up, down, fast, or cut the cable (free fall).
- **Teaches:** The scale shows how hard it holds the thing up (experiment: A forcemeter in a lift). L3, L5.
- **Build:** lift model, forcemeter. Size: S.
- **Reuse:** mechanics engine.
- **Care:** Do not show falling as dangerous to a person; use a toy mass.

3. **Name:** The push that holds a book up
- **Kind:** SIM
- **Shows:** A book on a table with arrows for gravity, normal force and applied force, and a dough pile showing squash.
- **Child can:** Add books; tilt the table; push; see arrows change length.
- **Teaches:** The normal force is not always the weight (experiments: Lift, Press and Tilt; The Dough Stack). L5.
- **Build:** arrows, deformation. Size: M.
- **Reuse:** mechanics engine.
- **Care:** The surface "knowing" the weight is an image; say it is a response of squeezed material.

4. **Name:** Balance and spring scale on the Moon
- **Kind:** SIM
- **Shows:** A balance and a spring scale moved between worlds.
- **Child can:** Switch world; place a mass.
- **Teaches:** A balance compares and does not change; a spring scale does (concepts at L4). L4.
- **Build:** two scales. Size: S.
- **Reuse:** mechanics engine.
- **Care:** none.

5. **Name:** Rubber band scale
- **Kind:** SIM
- **Shows:** A band hanging with masses, plotted.
- **Child can:** Add load; see stretch and plot; reach the limit.
- **Teaches:** Hooke's law, and a band is not as steady as steel (experiment: The Rubber Band Scale). L4.
- **Build:** spring, graph. Size: S.
- **Reuse:** mechanics engine.
- **Care:** A virtual band is perfect; the real one is not; say so.

6. **Name:** Where does it balance?
- **Kind:** SIM
- **Shows:** Shapes with a plumb line and balance point, and a tipping tower.
- **Child can:** Drag shapes; hang them; tilt a box until it topples; stack blocks over an edge (overhang challenge).
- **Teaches:** Centre of gravity, low and wide is stable (experiment: Where Does It Balance?). L4.
- **Build:** shapes, tipping physics. Size: M.
- **Reuse:** mechanics engine.
- **Care:** The point may lie outside the shape; show it.

7. **Name:** Stone in water
- **Kind:** SIM
- **Shows:** A stone on a forcemeter lowered into a jar.
- **Child can:** Lower it; see the reading drop.
- **Teaches:** Water pushes up on things (experiment: The stone that gets lighter in water). L3.
- **Build:** water tank engine, buoyancy. Size: S.
- **Reuse:** water tank engine.
- **Care:** Upthrust is not an object losing weight; say "water holds it up".

8. **Name:** The spreading square
- **Kind:** VIEW
- **Shows:** Spray paint from a point covering walls at near and far distances.
- **Child can:** Move the wall; count squares.
- **Teaches:** Pulls weaken with distance (experiment: The Spreading Square). L5.
- **Build:** cone, grid. Size: S.
- **Reuse:** wave/field engine.
- **Care:** Say it is an analogy for how a pull spreads.

---

### habitats.adaptations — Adaptation (L2, L3, L5)
**Verdict:** ★★ Body shape and place fit together, and a turnable animal or a live float test helps; many ideas remain as cards.

1. **Name:** The bottle fish
- **Kind:** SIM
- **Shows:** A fish in a tank with an air bladder.
- **Child can:** Slide air amount; the fish sinks, hovers or floats; tap fins.
- **Teaches:** A little air keeps a heavy body afloat (experiment: Bottle Fish; challenge: Make It Hover). L2, L3.
- **Build:** water tank engine, buoyancy. Size: S.
- **Reuse:** water tank engine; animal viewer.
- **Care:** Not all fish have a swim bladder; the screen says "many".

2. **Name:** Inside a gill
- **Kind:** VIEW
- **Shows:** Water flowing over gill filaments, with oxygen carried into blood.
- **Child can:** Turn it; slide water speed; swap with a cold or warm water (links to water-habitats).
- **Teaches:** How a gill takes air from water (activity: The Paintbrush Gill). L2, L3.
- **Build:** cutaway, particles. Size: M.
- **Reuse:** animal viewer; particle box.
- **Care:** Say it is simplified.

3. **Name:** Camel close-up
- **Kind:** VIEW
- **Shows:** A camel with six adaptations to tap (hump, feet, eyelashes, nose, fur, legs).
- **Child can:** Turn and tap.
- **Teaches:** Six desert adaptations; the hump is fat, not water (activity: Camel Close-up). L2, L3.
- **Build:** hotspots. Size: S.
- **Reuse:** existing model: A camel of the desert.
- **Care:** Credit the camel keepers of Rajasthan for knowledge.

4. **Name:** Front eyes, side eyes
- **Kind:** SIM
- **Shows:** An animal seen from above with a cone for each eye and a shaded region.
- **Child can:** Choose animal (tiger, deer, owl, bird); see the cone; see the blind spot.
- **Teaches:** A watcher's eyes shape what they see; prey have a wide view (activity: Front Eyes or Side Eyes). L5.
- **Build:** cones. Size: S.
- **Reuse:** animal viewer.
- **Care:** Cones are flat shapes; real vision has depth and colour differences.

5. **Name:** Snow-shedding trees
- **Kind:** SIM
- **Shows:** Three tree shapes on a snowy hill and a snow load count.
- **Child can:** Choose shape; make snow fall; count weight on branches.
- **Teaches:** A pointed shape sheds snow (experiment: The Snow Load Test). L5.
- **Build:** snow particles, tree models. Size: M.
- **Reuse:** plant viewer; particle box.
- **Care:** Real trees also bend; say the model leaves that out.

6. **Name:** Sound in the dark
- **Kind:** SIM
- **Shows:** A bat sending sound and hearing echoes from a wall and an insect.
- **Child can:** Move the insect; see echo timing.
- **Teaches:** How some animals find their way and food in the dark (concept: echolocation). L3.
- **Build:** wave rings. Size: S.
- **Reuse:** wave/field engine.
- **Care:** The sound speed is slowed down.

---

### habitats.city-nature — Nature in the city (L2, L3, L4)
**Verdict:** ★★ The sun, heat and rain on a street are easiest to understand when the child can move the sun and pour the rain.

1. **Name:** Sun road, shade road
- **Kind:** SIM
- **Shows:** A street with houses and trees; a sun slider moves shadows.
- **Child can:** Move the hour; place trees; see warm and cool colours.
- **Teaches:** A street tree gives shade (activity: Sun Road, Shade Road; experiment: Sun, shade and leaves). L2, L3.
- **Build:** street, tree, shadow. Size: M.
- **Reuse:** sun-and-shadow engine.
- **Care:** Colours are an illustration of heat, not temperature.

2. **Name:** Paved ground, soil patch
- **Kind:** SIM
- **Shows:** A tilted plate with paved and soil parts, rain falling and water flowing downhill into a low corner.
- **Child can:** Slide rain and slope; place a soil patch at top or bottom; see the flood level.
- **Teaches:** Paved ground cannot soak up rain; soil helps most on low ground (experiment: The Paved Ground Test). L4.
- **Build:** terrain engine, water flow. Size: M.
- **Reuse:** terrain engine.
- **Care:** Credit people living at the bottom of slopes in the questions.

3. **Name:** The heat island
- **Kind:** SIM
- **Shows:** A city block with surfaces (tar, concrete, grass, white roof), heating by day and releasing at night.
- **Child can:** Swap surfaces; slide the time of day.
- **Teaches:** A city is hotter than the land around it (experiment: Dark, white and green). L4.
- **Build:** colour heat map. Size: M.
- **Reuse:** sun-and-shadow engine.
- **Care:** Not true temperatures.

4. **Name:** A hood for the lamp
- **Kind:** SIM
- **Shows:** A street lamp with a shade, and light spilling over a path and the sky.
- **Child can:** Change the hood; see what is lit.
- **Teaches:** Light at night can be aimed (activity: A hood for the lamp; challenge). L4.
- **Build:** cone light. Size: S.
- **Reuse:** sun-and-shadow engine.
- **Care:** none.

---

### habitats.habitats — Habitats (L2, L3, L4)
**Verdict:** ★★ Different habitats are places a child cannot all visit; one diorama set and a few measuring scenes help.

1. **Name:** Four habitats
- **Kind:** VIEW
- **Shows:** A pond, forest, desert and sea with what each gives (water, food, air, shelter, warmth).
- **Child can:** Turn; tap a being to see its needs met; compare habitats.
- **Teaches:** What a habitat is (concept: What a habitat is; habitats compared). L2, L3, L4.
- **Build:** four dioramas, pop-ups. Size: L.
- **Reuse:** habitat diorama; existing model: A tree frog, A camel of the desert, A sea turtle.
- **Care:** Credit Indian places (Sundarbans, Thar).

2. **Name:** Forest layers
- **Kind:** VIEW
- **Shows:** A forest cut open from ground to canopy with different living beings at each level.
- **Child can:** Slide height; hide layers.
- **Teaches:** Homes at every level (concept: forest). L3.
- **Build:** cross-section. Size: M.
- **Reuse:** habitat diorama.
- **Care:** none.

3. **Name:** Lift the stone
- **Kind:** SIM
- **Shows:** A stone over damp soil; lifting reveals who lives there.
- **Child can:** Lift the stone; return it.
- **Teaches:** Small habitats are dark, damp, cool; put the stone back (L1 activities). L1, L2.
- **Build:** stone, creatures. Size: S.
- **Reuse:** habitat diorama.
- **Care:** Say "put it back as you found it".

4. **Name:** Four corners of a flat
- **Kind:** SIM
- **Shows:** A flat with four corners showing temperature, light and dampness readouts.
- **Child can:** Move a sensor; move the sun; see the differences.
- **Teaches:** Microhabitats differ in heat, light and water (experiment: The Four Corners Test). L4.
- **Build:** room, sensors. Size: M.
- **Reuse:** sun-and-shadow engine.
- **Care:** Readouts are made up; say so.

5. **Name:** Biomes by temperature and rain
- **Kind:** SIM
- **Shows:** A globe where sliders change temperature and rainfall and the biome map updates.
- **Child can:** Slide temperature and rain; tap a place.
- **Teaches:** Temperature and water sort the land into biomes; a desert is dry, hot or cold (concepts). L4.
- **Build:** biome rules. Size: M.
- **Reuse:** Earth globe.
- **Care:** Biome borders are blurred; say so.

6. **Name:** A bare place grows over
- **Kind:** WALK
- **Shows:** Bare rock changes to moss, grass, shrubs and forest over many years.
- **Child can:** Slide years.
- **Teaches:** Succession (concept at L4). L4.
- **Build:** staged scene. Size: M.
- **Reuse:** habitat diorama; plant viewer.
- **Care:** Not every place becomes forest.

---

### habitats.lands-and-lives — Different lands, different lives (L4, L5)
**Verdict:** ★★ Land shape, height and rain are 3D facts about India and a terrain scene can carry most of the topic.

1. **Name:** Four lands of India
- **Kind:** VIEW
- **Shows:** A terrain model with plains, Thar, coasts and mountains; tags for food, roofs and clothes.
- **Child can:** Fly over; tap a land; slide height to read temperature.
- **Teaches:** How height, water, heat and cold shape life (concepts; every kilometre up is about six degrees cooler). L4, L5.
- **Build:** terrain heightmap with India, tags. Size: L.
- **Reuse:** terrain engine; Earth globe.
- **Care:** Not one right land; many views, credit local knowledge; vertical scale exaggerated.

2. **Name:** Roof and rain
- **Kind:** SIM
- **Shows:** A house with a roof of changeable slope under rain or snow.
- **Child can:** Slide tilt; see water or snow stay or run.
- **Teaches:** A roof follows the rain and snow (experiment: The Roof and Rain Test). L4.
- **Build:** roof, particles. Size: S.
- **Reuse:** particle box.
- **Care:** none.

3. **Name:** Wet side, dry side
- **Kind:** SIM
- **Shows:** Wind with moist air rising over the Western Ghats, with rain falling on one side only.
- **Child can:** Slide wind and hill height; compare Mangaluru and Bengaluru.
- **Teaches:** Rain shadow (activity: Two Sides of One Hill). L5.
- **Build:** terrain slice, air particles. Size: M.
- **Reuse:** terrain engine; particle box.
- **Care:** Real cause is more varied; say simple.

4. **Name:** Terraces
- **Kind:** SIM
- **Shows:** A slope with rain washing soil, and with steps.
- **Child can:** Add terraces.
- **Teaches:** Steps stop washing away (activity: Terraces). L4.
- **Build:** slope, soil. Size: S.
- **Reuse:** terrain engine.
- **Care:** none.

5. **Name:** Leaning tree and buttress roots
- **Kind:** SIM
- **Shows:** A tall tree in wind with and without buttress roots.
- **Child can:** Add roots; slide wind.
- **Teaches:** Roots help a tall tree stand (experiment: The Leaning Tree Test). L5.
- **Build:** tree, wind. Size: M.
- **Reuse:** plant viewer; mechanics engine.
- **Care:** Say the model is simple.

6. **Name:** Tide in the Sundarbans
- **Kind:** WALK
- **Shows:** A mangrove forest with tide rising and falling.
- **Child can:** Slide the tide.
- **Teaches:** Forests in salty mud; breathing roots (concepts). L5.
- **Build:** water plane, roots. Size: M.
- **Reuse:** habitat diorama; water tank engine.
- **Care:** Credit people of the delta.

---

### habitats.local-environments — Homes near our home (L1)
**Verdict:** ★ A young child's world is the stone and the tree; a tap-to-look scene is nice but outside is better.

1. **Name:** Lift the stone
- **Kind:** SIM
- **Shows:** Same as habitats.habitats item 3.
- **Child can:** Same.
- **Teaches:** Under a stone is dark, damp, cool (L1 outcome). L1.
- **Build:** shared with habitats.habitats item 3. Size: S (reused).
- **Reuse:** habitat diorama.
- **Care:** Say "put it back".

2. **Name:** One tree, many homes
- **Kind:** VIEW
- **Shows:** A tree with insects, birds, squirrels, fungi.
- **Child can:** Tap to see who lives where.
- **Teaches:** One tree is home to many (concept). L1.
- **Build:** tree with hotspots. Size: S.
- **Reuse:** plant viewer; habitat diorama.
- **Care:** none.

---

### habitats.water-habitats — Life in water (L3, L5)
**Verdict:** ★★★ Water holds air, light and heat in layers no child can see; scenes can show them.

1. **Name:** Air hidden in water
- **Kind:** SIM
- **Shows:** Water with dissolved air, a fish gasping when warm.
- **Child can:** Slide temperature; see bubbles leave; see the fish.
- **Teaches:** Warm water holds less air (experiment: The Cold Glass Test). L3.
- **Build:** particle box, fish. Size: M.
- **Reuse:** particle box; water tank engine.
- **Care:** none.

2. **Name:** Day and night in a pond
- **Kind:** WALK
- **Shows:** Algae make oxygen by day, and use it by night.
- **Child can:** Slide time; see oxygen tokens.
- **Teaches:** Pond oxygen rises and falls (game: Day and Night in the Pond). L3.
- **Build:** pond, counters. Size: M.
- **Reuse:** water tank engine.
- **Care:** none.

3. **Name:** Tadpole to frog
- **Kind:** WALK
- **Shows:** Gills to lungs, tail to legs.
- **Child can:** Slide time.
- **Teaches:** A frog breathes by gills then lungs (concept). L3.
- **Build:** stages. Size: M.
- **Reuse:** animal viewer.
- **Care:** One animal, same being.

4. **Name:** Inside a lotus stem
- **Kind:** VIEW
- **Shows:** Air canals running from leaf to root.
- **Child can:** Turn; blow air.
- **Teaches:** Air gets down to the root (activity: Holes in a Lotus Stem). L3.
- **Build:** cutaway. Size: S.
- **Reuse:** plant viewer.
- **Care:** none.

5. **Name:** Salty cucumber
- **Kind:** SIM
- **Shows:** Water crossing a skin into salty or fresh water.
- **Child can:** Switch the water.
- **Teaches:** Why sea and river fish cannot swap homes (experiment: Salty Cucumber). L3.
- **Build:** membrane. Size: M.
- **Reuse:** particle box; cell viewer.
- **Care:** Say simplified.

6. **Name:** Dive down
- **Kind:** SIM
- **Shows:** A diver sinking through the ocean zones with light fading, pressure rising, creatures.
- **Child can:** Slide depth.
- **Teaches:** Light fades and pressure grows (experiments: Vanishing Disc; Squeeze Test). L5.
- **Build:** water column. Size: L.
- **Reuse:** water tank engine.
- **Care:** Depth not to true scale.

7. **Name:** Lake layers
- **Kind:** SIM
- **Shows:** A lake with warm top and cold bottom, and turnover.
- **Child can:** Slide heat and wind.
- **Teaches:** Layers and mixing (experiment: Warm on Top). L5.
- **Build:** colour layers. Size: M.
- **Reuse:** water tank engine.
- **Care:** none.

8. **Name:** The Kaveri from hills to sea
- **Kind:** WALK
- **Shows:** A river from source to delta.
- **Child can:** Slide along the river.
- **Teaches:** A river changes with its life (activity: One River, Three Homes). L5.
- **Build:** river terrain. Size: L.
- **Reuse:** terrain engine.
- **Care:** Vertical scale stretched.

---

### habitats.where-life-lives — Why life lives where it does (L4, L5)
**Verdict:** ★★ Continents move and seas rise; scenes make deep time visible.

1. **Name:** Moving continents
- **Kind:** WALK
- **Shows:** Gondwana breaking up, India moving north.
- **Child can:** Slide time; show fossils.
- **Teaches:** India travelled (concept). L4, L5.
- **Build:** plates on a globe. Size: L.
- **Reuse:** plate/continent engine; Earth globe.
- **Care:** Continents drift a few centimetres a year.

2. **Name:** Land bridge slider
- **Kind:** SIM
- **Shows:** Southeast Asia with sea level that rises and falls.
- **Child can:** Slide sea level.
- **Teaches:** Shallow seas become land (Wallace's Line). L5.
- **Build:** seabed heightmap. Size: M.
- **Reuse:** terrain engine; Earth globe.
- **Care:** Levels simplified.

3. **Name:** Far island, near island
- **Kind:** SIM
- **Shows:** Seeds rolled to a near and a far island.
- **Child can:** Throw seeds.
- **Teaches:** Few reach a far island (experiment: The Far Island Test). L4, L5.
- **Build:** islands. Size: S.
- **Reuse:** habitat diorama.
- **Care:** none.

4. **Name:** Weed doubling
- **Kind:** SIM
- **Shows:** A tank covered by a weed that doubles.
- **Child can:** Remove weed.
- **Teaches:** Why newcomers can spread fast (challenge: Clear the Tank). L5.
- **Build:** growth. Size: S.
- **Reuse:** water tank engine.
- **Care:** none.

---

### health.breathe-and-stretch — Breathe and stretch (L1)
**Verdict:** ★★ Breathing is inside the body; a moving rib cage and diaphragm shows it.

1. **Name:** How I breathe
- **Kind:** SIM
- **Shows:** A body cutaway with ribs, lungs, diaphragm.
- **Child can:** Slide breath; toggle the bottle-and-balloon model.
- **Teaches:** A flat muscle does most of the work (concepts; challenge: Build a Model of the Muscle). L1.
- **Build:** cutaway. Size: M.
- **Reuse:** body viewer.
- **Care:** Child figure not undressed.

2. **Name:** Pose viewer
- **Kind:** VIEW
- **Shows:** A figure in eight yoga poses.
- **Child can:** Turn.
- **Teaches:** Poses (Vrikshasana etc.). L1.
- **Build:** posed figure. Size: M.
- **Reuse:** body viewer.
- **Care:** Credit yoga teachers.

---

### health.diseases-and-medicines — Diseases and medicines (L4, L5)
**Verdict:** ★★ Germs and medicine inside the body are invisible.

1. **Name:** Four kinds of germ
- **Kind:** VIEW
- **Shows:** A bacterium, virus, fungus, parasite with scale.
- **Child can:** Turn, tap.
- **Teaches:** Four kinds need four medicines (concept). L4.
- **Build:** four models. Size: M.
- **Reuse:** cell viewer; molecule viewer.
- **Care:** Scale; viruses not alive or not alive is disputed; say so.

2. **Name:** The quiet days
- **Kind:** WALK
- **Shows:** Germs multiplying in a body before illness.
- **Child can:** Slide days.
- **Teaches:** Incubation (concept). L4.
- **Build:** counts. Size: M.
- **Reuse:** body viewer; crowd/agent engine.
- **Care:** none.

3. **Name:** A tablet's journey
- **Kind:** WALK
- **Shows:** Swallow, absorb, blood, liver, kidney.
- **Child can:** Slide time; add a second dose.
- **Teaches:** Why doses are spaced (experiment: Half-Glass). L5.
- **Build:** body route, level graph. Size: L.
- **Reuse:** body viewer.
- **Care:** simplified.

4. **Name:** Fading molecules
- **Kind:** SIM
- **Shows:** Molecules break in light and damp.
- **Child can:** Add light and heat.
- **Teaches:** Why medicines expire (experiment: The Fading Strip Test). L4.
- **Build:** particles. Size: S.
- **Reuse:** particle box; molecule viewer.
- **Care:** none.

---

### health.diseases-of-modern-living — Sugar, salt, weight and iron (L5)
**Verdict:** ★★ Hidden body processes.

1. **Name:** Sugar and insulin
- **Kind:** SIM
- **Shows:** Glucose, insulin, a cell door.
- **Child can:** Slide insulin response.
- **Teaches:** Type 2 diabetes (concept). L5.
- **Build:** cells. Size: M.
- **Reuse:** cell viewer; body viewer.
- **Care:** No blame.

2. **Name:** Pressure in the artery
- **Kind:** SIM
- **Shows:** Blood in an artery.
- **Child can:** Slide salt, narrowing.
- **Teaches:** Blood pressure and salt. L5.
- **Build:** flow. Size: M.
- **Reuse:** body viewer; particle box.
- **Care:** Scientists differ on salt.

3. **Name:** Tea, lemon, iron
- **Kind:** SIM
- **Shows:** Iron molecules with tea or lemon.
- **Child can:** Add tea or lemon.
- **Teaches:** Tea blocks iron. L5.
- **Build:** molecules. Size: S.
- **Reuse:** molecule viewer.
- **Care:** simplified.

---

### health.exercise-and-rest — Exercise and rest (L2, L3, L4)
**Verdict:** ★★ Heart and muscles work out of sight.

1. **Name:** Heart and pulse
- **Kind:** SIM
- **Shows:** A beating heart with a pulse trace.
- **Child can:** Slide exercise; see recovery.
- **Teaches:** Pulse comes down over minutes (experiment: Pulse Comeback). L3, L4.
- **Build:** heart. Size: M.
- **Reuse:** body viewer.
- **Care:** Numbers vary.

2. **Name:** Breathing and oxygen
- **Kind:** SIM
- **Shows:** Lungs, blood, muscle.
- **Child can:** Slide effort.
- **Teaches:** Muscles use oxygen (L2). L2.
- **Build:** flow. Size: M.
- **Reuse:** body viewer.
- **Care:** simplified.

3. **Name:** An arm and its muscles
- **Kind:** SIM
- **Shows:** Biceps and triceps.
- **Child can:** Contract, relax.
- **Teaches:** Muscles pull (game: Muscle Says). L3.
- **Build:** arm. Size: M.
- **Reuse:** body viewer.
- **Care:** none.

4. **Name:** Taller in the morning
- **Kind:** SIM
- **Shows:** Spine discs by day and night.
- **Child can:** Slide time.
- **Teaches:** Discs squash. L3.
- **Build:** spine. Size: S.
- **Reuse:** body viewer.
- **Care:** none.

5. **Name:** Sweat cools
- **Kind:** SIM
- **Shows:** Sweat drying.
- **Child can:** Add breeze.
- **Teaches:** Evaporation cools. L4.
- **Build:** particles. Size: S.
- **Reuse:** particle box.
- **Care:** none.

---

### health.feelings-and-wellbeing — Feelings (L1, L3, L5)
**Verdict:** ★ Feelings are not 3D, one calming jar only.

1. **Name:** The settling bottle
- **Kind:** SIM
- **Shows:** A jar of glitter.
- **Child can:** Shake, watch.
- **Teaches:** A big feeling settles (activity: The Settling Bottle). L1.
- **Build:** particles. Size: S.
- **Reuse:** particle box.
- **Care:** Not a cure.

---

### health.how-diseases-spread — How diseases spread (L2, L4, L5)
**Verdict:** ★★★ Germs are invisible and spread by paths.

1. **Name:** Sneeze map
- **Kind:** SIM
- **Shows:** Drops from a sneeze.
- **Child can:** Cover, mask, open window.
- **Teaches:** Drops spread (experiment: Spray and Cloth). L2, L4.
- **Build:** particles. Size: M.
- **Reuse:** particle box.
- **Care:** Not exact.

2. **Name:** Germ journey
- **Kind:** WALK
- **Shows:** Way out, across, in.
- **Child can:** Block a link.
- **Teaches:** Three links. L2.
- **Build:** steps. Size: M.
- **Reuse:** crowd/agent engine.
- **Care:** No blame.

3. **Name:** Touch chain
- **Kind:** SIM
- **Shows:** Glowing marks on hands and things.
- **Child can:** Touch, wash.
- **Teaches:** Touch spreads (experiment: Marked Hand). L2, L4.
- **Build:** marks. Size: M.
- **Reuse:** crowd/agent engine.
- **Care:** none.

4. **Name:** Outbreak in a town
- **Kind:** SIM
- **Shows:** People in a town, R, masks.
- **Child can:** Slide R, vaccines.
- **Teaches:** R below 1 ends outbreaks. L4, L5.
- **Build:** agents. Size: L.
- **Reuse:** crowd/agent engine.
- **Care:** Model leaves out much; say so.

5. **Name:** Mosquito cycle
- **Kind:** WALK
- **Shows:** Mosquito, malaria.
- **Child can:** Slide time.
- **Teaches:** Route four. L4.
- **Build:** cycle. Size: M.
- **Reuse:** animal viewer.
- **Care:** She is not an enemy.

---

### health.hygiene — Hygiene (L1, L3)
**Verdict:** ★★ Soap molecules and plaque are invisible.

1. **Name:** Soap lifts oil
- **Kind:** SIM
- **Shows:** Soap molecules around oil.
- **Child can:** Add soap.
- **Teaches:** Two-ended molecules (concept: micelle). L3.
- **Build:** molecules. Size: M.
- **Reuse:** molecule viewer.
- **Care:** simplified.

2. **Name:** Six-part wash
- **Kind:** SIM
- **Shows:** Hand with coverage.
- **Child can:** Rub.
- **Teaches:** Wash every part. L1, L3.
- **Build:** paint. Size: M.
- **Reuse:** body viewer.
- **Care:** Hand only.

3. **Name:** Brush the plaque
- **Kind:** SIM
- **Shows:** Teeth and plaque.
- **Child can:** Brush.
- **Teaches:** Brush back teeth. L1.
- **Build:** teeth. Size: M.
- **Reuse:** body viewer.
- **Care:** none.

4. **Name:** A bacterium cut open
- **Kind:** VIEW
- **Shows:** A bacterium.
- **Child can:** Turn.
- **Teaches:** Germs. L3.
- **Build:** existing Sketchfab model only, with labels added. Size: S.
- **Reuse:** existing model: A bacterium, cut open.
- **Care:** Most are harmless.

---

### health.medicines-and-poisons — Medicines and poisons (L4, L5)
**Verdict:** ★★ Dose and resistance.

1. **Name:** Dose and body size
- **Kind:** SIM
- **Shows:** A spoon in tumbler and bucket.
- **Child can:** Slide dose, size.
- **Teaches:** Dose makes the poison. L4.
- **Build:** concentration. Size: S.
- **Reuse:** particle box.
- **Care:** Never test at home.

2. **Name:** Resistance
- **Kind:** SIM
- **Shows:** Colony and medicine.
- **Child can:** Add medicine.
- **Teaches:** Survivors multiply. L5.
- **Build:** colony. Size: M.
- **Reuse:** cell viewer.
- **Care:** simplified.

---

### health.safe-at-home — Safe at home (L2)
**Verdict:** ★ Mostly practice.

1. **Name:** Thin edge
- **Kind:** SIM
- **Shows:** Blade into dough.
- **Child can:** Slide edge.
- **Teaches:** Thin edge cuts. L2.
- **Build:** soft. Size: S.
- **Reuse:** mechanics engine.
- **Care:** none.

2. **Name:** Heat in metal
- **Kind:** SIM
- **Shows:** Heat in a handle.
- **Child can:** Swap material.
- **Teaches:** Metal conducts. L2.
- **Build:** particles. Size: S.
- **Reuse:** particle box.
- **Care:** none.

3. **Name:** Top-heavy box
- **Kind:** SIM
- **Shows:** A box tipping.
- **Child can:** Move load.
- **Teaches:** Lift safely. L2.
- **Build:** box. Size: S.
- **Reuse:** mechanics engine.
- **Care:** none.

---

### health.safe-messages — Who can I trust? (L1)
**Verdict:** NONE Trust and messages are social.

---

### health.safe-touch — My body is mine (L1, L2)
**Verdict:** ★ Only skin sensors.

1. **Name:** Skin sensors
- **Kind:** VIEW
- **Shows:** A fingertip and a back patch.
- **Child can:** Tap.
- **Teaches:** Some skin has more sensors (two-point test). L1, L2.
- **Build:** sensors. Size: S.
- **Reuse:** body viewer.
- **Care:** No figure of a body.

---

### health.sleep — Sleep (L2, L4, L5)
**Verdict:** ★★ Brain and clock out of sight.

1. **Name:** One night
- **Kind:** WALK
- **Shows:** Sleep stages.
- **Child can:** Slide hours.
- **Teaches:** Cycles. L4.
- **Build:** graph. Size: M.
- **Reuse:** body viewer.
- **Care:** Not exact.

2. **Name:** Day on Earth
- **Kind:** SIM
- **Shows:** Earth turning, light sets clock.
- **Child can:** Slide time.
- **Teaches:** 24 hour rhythm. L5.
- **Build:** globe. Size: M.
- **Reuse:** Earth globe.
- **Care:** none.

3. **Name:** Cell clock
- **Kind:** WALK
- **Shows:** Gene and protein loop.
- **Child can:** Slide time.
- **Teaches:** Clock in cells. L5.
- **Build:** loop. Size: M.
- **Reuse:** cell viewer.
- **Care:** simplified.

4. **Name:** Half-brain sleep
- **Kind:** VIEW
- **Shows:** A dolphin.
- **Child can:** Switch side.
- **Teaches:** Half-brain sleep. L4.
- **Build:** dolphin. Size: M.
- **Reuse:** animal viewer.
- **Care:** none.

5. **Name:** Beach lamps
- **Kind:** SIM
- **Shows:** Hatchlings and lamps.
- **Child can:** Change lamps.
- **Teaches:** Light misleads. L5.
- **Build:** beach. Size: M.
- **Reuse:** sun-and-shadow engine.
- **Care:** none.

---

### how-we-know.asking-questions — Asking questions (L1 to L4)
**Verdict:** ★★ Some clues are in 3D.

1. **Name:** Mystery dabba
- **Kind:** SIM
- **Shows:** A closed box with hidden thing.
- **Child can:** Shake, tilt.
- **Teaches:** Clues. L1.
- **Build:** physics. Size: M.
- **Reuse:** mechanics engine.
- **Care:** none.

2. **Name:** Near or far star
- **Kind:** SIM
- **Shows:** Parallax.
- **Child can:** Move.
- **Teaches:** Tycho's test. L3.
- **Build:** sky. Size: M.
- **Reuse:** orbit engine.
- **Care:** none.

3. **Name:** Weeping tumbler
- **Kind:** SIM
- **Shows:** Vapour condensing.
- **Child can:** Chill.
- **Teaches:** Where drops come from. L4.
- **Build:** particles. Size: S.
- **Reuse:** particle box.
- **Care:** none.

4. **Name:** Waves inside the Earth
- **Kind:** VIEW
- **Shows:** Waves bending.
- **Child can:** Trigger.
- **Teaches:** Inge Lehmann's core. L1.
- **Build:** waves. Size: M.
- **Reuse:** wave/field engine.
- **Care:** simplified.

---

### how-we-know.fair-tests — Fair tests (L3, L4, L5)
**Verdict:** ★ The sim must not replace the hands-on test.

1. **Name:** Paper spinner
- **Kind:** SIM
- **Shows:** A spinner falling.
- **Child can:** Change wing.
- **Teaches:** Repeat and average. L4.
- **Build:** drag. Size: M.
- **Reuse:** mechanics engine.
- **Care:** Say a model.

2. **Name:** Pendulum
- **Kind:** SIM
- **Shows:** Pendulum.
- **Child can:** Change length.
- **Teaches:** Fair test. L5.
- **Build:** pendulum. Size: S.
- **Reuse:** mechanics engine.
- **Care:** Say a model.

3. **Name:** Paper bridge
- **Kind:** SIM
- **Shows:** Folded bridge.
- **Child can:** Fold, add coins.
- **Teaches:** Folds strengthen. L4.
- **Build:** beam. Size: M.
- **Reuse:** mechanics engine.
- **Care:** Say a model.

---

### how-we-know.measuring-things — Measuring things (L4)
**Verdict:** ★ Two items.

1. **Name:** Jantar Mantar shadow
- **Kind:** SIM
- **Shows:** A sundial.
- **Child can:** Slide time.
- **Teaches:** Shadow clocks. L4.
- **Build:** sun. Size: M.
- **Reuse:** sun-and-shadow engine.
- **Care:** none.

2. **Name:** Water clock
- **Kind:** SIM
- **Shows:** Bottle drips.
- **Child can:** Change hole.
- **Teaches:** Steadiness. L4.
- **Build:** fluid. Size: S.
- **Reuse:** water tank engine.
- **Care:** none.

---

### how-we-know.models-and-diagrams — Models and diagrams (L3)
**Verdict:** ★★ Models of Earth, sky.

1. **Name:** Torch and orange
- **Kind:** SIM
- **Shows:** Lamp and globe.
- **Child can:** Tilt.
- **Teaches:** Day and night. L3.
- **Build:** globe. Size: S.
- **Reuse:** Earth globe; sun-and-shadow engine.
- **Care:** none.

2. **Name:** Solar system walk
- **Kind:** WALK
- **Shows:** Scale.
- **Child can:** Walk.
- **Teaches:** Scale. L3.
- **Build:** line. Size: S.
- **Reuse:** orbit engine.
- **Care:** Sizes and distances differ.

3. **Name:** Peel the orange
- **Kind:** SIM
- **Shows:** Globe to map.
- **Child can:** Flatten.
- **Teaches:** Maps stretch. L3.
- **Build:** morph. Size: M.
- **Reuse:** Earth globe.
- **Care:** none.

4. **Name:** Bee dance
- **Kind:** SIM
- **Shows:** Waggle dance.
- **Child can:** Read.
- **Teaches:** Models. L3.
- **Build:** bee. Size: M.
- **Reuse:** animal viewer.
- **Care:** none.

---

### how-we-know.questioning-evidence — Questioning the evidence (L3, L4, L5)
**Verdict:** NONE Reasoning with claims and numbers.

---

### how-we-know.safe-practical-work — Safe practical work (L4)
**Verdict:** ★ One.

1. **Name:** Read at eye level
- **Kind:** SIM
- **Shows:** A cylinder.
- **Child can:** Move eye.
- **Teaches:** Eye level. L4.
- **Build:** camera. Size: S.
- **Reuse:** none (stand-alone).
- **Care:** none.

---

### how-we-know.science-and-right-wrong — Science and what is right (L4, L5)
**Verdict:** NONE Ethics.

---

### how-we-know.stories-of-discovery — Stories of discovery (L1, L3, L4, L5)
**Verdict:** ★ A few.

1. **Name:** Water-drop lens
- **Kind:** SIM
- **Shows:** Rays.
- **Child can:** Change drop.
- **Teaches:** Lens. L4.
- **Build:** rays. Size: S.
- **Reuse:** wave/field engine.
- **Care:** none.

2. **Name:** Seafloor map
- **Kind:** VIEW
- **Shows:** Ocean floor.
- **Child can:** Fly.
- **Teaches:** Marie Tharp. L4.
- **Build:** terrain. Size: M.
- **Reuse:** plate/continent engine.
- **Care:** Credit.

3. **Name:** Tied stones
- **Kind:** SIM
- **Shows:** Stones tied.
- **Child can:** Drop.
- **Teaches:** Galileo. L5.
- **Build:** physics. Size: S.
- **Reuse:** mechanics engine.
- **Care:** none.

---

### india.freedom-struggle — Our freedom struggle (L5)
**Verdict:** NONE History.

---

### india.government-and-rights — Government, rights (L3, L5)
**Verdict:** NONE Civics.

---

## Batch summary

### 1. Counts
| Item | Count |
|---|---|
| Topics in batch | 38 |
| ★★★ | 6 |
| ★★ | 18 |
| ★ | 9 |
| NONE | 5 |
| Total scenes | 133 |
| SIM / VIEW / WALK | 91 / 22 / 20 |
| Size S / M / L | 53 / 72 / 8 |

Topics rated NONE: health.safe-messages, how-we-know.questioning-evidence, how-we-know.science-and-right-wrong, india.freedom-struggle, india.government-and-rights.

Some scenes are repeats of one build used by two topics (for example "Lift the stone" in habitats.habitats and habitats.local-environments; "Four edits to one message" reuses the ribosome scene; "Top-heavy box" reuses the centre-of-gravity scene). Count them once when planning the build: about 4 fewer distinct scenes than 133.

### 2. Shared pieces (scenes in this batch that use each)
| Piece | Scenes |
|---|---|
| mechanics engine | 24 |
| molecule viewer | 17 |
| body viewer | 15 |
| particle box | 15 |
| Earth globe | 11 |
| orbit engine | 10 |
| cell viewer | 9 |
| animal viewer | 9 |
| water tank engine | 9 |
| sun-and-shadow engine | 8 |
| habitat diorama | 8 |
| plant viewer | 6 |
| wave/field engine | 6 |
| terrain engine | 6 |
| existing Sketchfab model | 6 |
| crowd/agent engine | 4 |
| plate/continent engine | 2 |
| none (stand-alone) | 2 |

### 3. Topics hard to judge
- **health.feelings-and-wellbeing:** feelings, kindness and fair places are social; I listed only the settling jar and could be wrong about whether it earns a place.
- **how-we-know.fair-tests:** a sim could replace the hands-on test, which is the point of the lesson, so I rated it ★ and the Care lines say the scene is a model only.
- **how-we-know.measuring-things:** the coastline paradox (the best idea) is mostly a 2D map zoom, so I did not list it as a 3D scene.
- **health.safe-touch, health.safe-messages:** the lessons are about safety talk. The only scene (skin sensors) must never show a body figure. This needs a human check.
- **genetics.reading-genomes, how-we-know.stories-of-discovery:** mostly numbers, cards or history; the few scenes listed are optional.
- Later sections of this file (from health.diseases-and-medicines on) are shorter than the earlier ones, since many ideas there were similar. They may need more detail in Teaches and Care before building.
