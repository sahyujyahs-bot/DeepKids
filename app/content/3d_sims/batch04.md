# 3D simulation master list: batch 04

Topics: evolution (6), family (2), food (10), forces (15), frontiers (5). Shared pieces are named the same way each time in **Reuse** (see the Batch summary). Scene sizes: S an hour or two, M a day, L several days.

---

### evolution.fossils-and-extinction — Fossils and extinction
**Verdict:** ★★ Layers, slow burial and drifting land are hard to see in a flat picture, and the extinction games are population sims.

1. **Name:** Dig Down Through the Layers
   **Kind:** SIM
   **Shows:** A cut-away block of rock layers with a trowel. Each layer holds shells, bones, a footprint slab or a leaf.
   **Child can:** Drag a slider to dig down layer by layer; tap a find to see its name and "lived about" label; tilt or fold the block to see that the order still holds.
   **Teaches:** Deeper layers are usually older (L2 Newspaper Pile; L4 Layer Jar). L2: five big layers, picture labels. L4: index fossils and a button that adds the atom-clock dates. L5: the boundary layer with the iridium line.
   **Build:** Stacked slabs, textured meshes, clip plane, tap picking, slider. Size: M.
   **Reuse:** strata stack
   **Care:** Layers can be folded, tilted or turned over, so the rule is "usually". Include one tilted-block example and say so on screen.

2. **Name:** Bone to Stone
   **Kind:** WALK
   **Shows:** A buried bone in cross-section as years pass. Water seeps into the holes, minerals settle, and the bone turns to stone. A second tab shows mould, cast, amber and ice.
   **Child can:** Slide time forward; toggle "inside the bone" (pores and crystals); switch between the four ways to become a fossil.
   **Teaches:** How a bone becomes stone and why almost nothing becomes a fossil (L4 Salt Sponge Test, concepts). L2 shows only "print / no print" for hard and soft things (Print Test).
   **Build:** Bone mesh, instanced crystal growth, cut plane, time slider, amber block. Size: M.
   **Reuse:** strata stack, particle box
   **Care:** Fossilising takes thousands to millions of years: the slider must show a changing years label. Show a "most bones do not become fossils" counter.

3. **Name:** The Land That Moved
   **Kind:** WALK
   **Shows:** A globe with continents sliding together and apart over 250 million years. Dots mark the same fossil kinds on far-apart lands and Indian sites (Balasinor, Sattanur, Jhamarkotra).
   **Child can:** Drag a time slider; tap a fossil dot; spin the globe.
   **Teaches:** Same fossils on far-apart lands show the continents were once joined (L4 concept). L4 and L5.
   **Build:** Textured globe, plate paths as keyframes, markers. Size: M.
   **Reuse:** Earth globe
   **Care:** Plates move a few centimetres a year, so show the years. Land shapes are rough; say so.

4. **Name:** Empty Board After the Asteroid
   **Kind:** SIM
   **Shows:** A tiled "world" board with many coloured kinds. A button wipes most out; survivors refill the board by chance rolls.
   **Child can:** Choose how much dies (background or mass extinction); roll to refill; run many refills; mark survivors by size, diet or burrowing.
   **Teaches:** Mass extinction versus background extinction; recovery takes millions of years (L5 Empty Board Test, Three Rules for Survival). L4: a simple "who lived through it".
   **Build:** Tile grid, random events, animated fill, counters. Size: M.
   **Reuse:** population engine
   **Care:** A board is a model, and real recovery took millions of years. Survivors were not "better". Add a Deccan-volcano toggle so the asteroid is not shown as the whole story.

5. **Name:** The Last Fossil
   **Kind:** SIM
   **Shows:** A cliff face with five species that die on the same day. Fossil rolls place bones in the rock.
   **Child can:** Set how many fossil rolls to make; see where each species' last fossil lands against the true extinction day.
   **Teaches:** The last fossil found is not the last animal; a sudden ending can look slow (L5 Last Fossil Test, Thirty-Roll Search).
   **Build:** Cliff block, random placement, "true day" line. Size: S.
   **Reuse:** strata stack, population engine
   **Care:** The numbers are made up for the model; say so. Mention Lazarus species as a caution.

6. **Name:** Bird and Dinosaur, Same Bones
   **Kind:** VIEW
   **Shows:** Skeletons of a small feathered dinosaur and a crow side by side, with matched bones coloured.
   **Child can:** Rotate; tap a bone to match it across; fade feathers on and off; step through the four shared features.
   **Teaches:** A bird is a living dinosaur (L4 "A living dinosaur at your window"). L2: "same legs, same feet".
   **Build:** Two skeleton meshes (free sources or built from simple parts), pair highlight. Size: M.
   **Reuse:** none (new)
   **Care:** Feather colour is mostly unknown from fossils; show colours as a guess and label them so.

---

### evolution.human-origins — Human origins
**Verdict:** ★★ A map over time and a skull gallery help, but the main ideas (a bush, evidence, what is guessed) are not 3D.

1. **Name:** The Long Walk
   **Kind:** WALK
   **Shows:** A globe with routes out of Africa over time. Dots show early finds; Attirampakkam near Chennai stands out.
   **Child can:** Slide time from 2 million years to 10,000 years; tap a route for "about when, who, what evidence"; toggle ice-age sea level.
   **Teaches:** Several kinds of humans left Africa at different times; people spread to every continent (L4 project Our Long Walk). L4: routes and dates. L5: Neanderthal and Denisovan regions.
   **Build:** Globe, animated paths, sea-level toggle with land bridges, markers. Size: M.
   **Reuse:** Earth globe
   **Care:** Routes and dates are best guesses and keep changing. Mark each as "likely, not certain". Do not draw one arrow as if one group marched.

2. **Name:** Skull Gallery
   **Kind:** VIEW
   **Shows:** Skulls of several kinds of humans and a chimpanzee, next to a modern skull.
   **Child can:** Rotate and compare two at a time; slide to overlay outlines; tap "four clues" (brow, chin, braincase, teeth).
   **Teaches:** What a skull can and cannot tell (L5 Four Clues on Your Own Skull). L4: the opening at the base of the skull shows upright walking.
   **Build:** Skull meshes from free sources (Wikimedia, Sketchfab CC), overlay shader. Size: M.
   **Reuse:** body viewer
   **Care:** Show them side by side, not as a ladder. Say it is a bush.

3. **Name:** Shrinking Pieces
   **Kind:** SIM
   **Shows:** A long chromosome strip with a red Neanderthal piece. Each generation the strips shuffle, and the red pieces break and shrink.
   **Child can:** Run generations; pick a person to inspect; see how many carry a bit of red.
   **Teaches:** Why each person carries only small, different Neanderthal pieces (L5 Shrinking Pieces Test).
   **Build:** Instanced strips, cut and recombine rules, random seed. Size: M.
   **Reuse:** DNA viewer, population engine
   **Care:** The model has no selection and a fixed crossing rate. Say so.

4. **Name:** Make a Handaxe
   **Kind:** VIEW
   **Shows:** A stone block that can be chipped at its edges until a handaxe shape forms, beside a real Attirampakkam handaxe.
   **Child can:** Tap edges to remove flakes; rotate; compare with the real one.
   **Teaches:** One planned shape, made for over a million years; shaping by taking away (L4 Handaxe from soap).
   **Build:** Staged meshes or boolean-style removal, strike animation. Size: M.
   **Reuse:** none (new)
   **Care:** Do not make it easy. Real knapping fails often; allow a "cracks the wrong way" result.

5. **Name:** The Handful Test
   **Kind:** SIM
   **Shows:** A bag of mixed coloured beans. A small handful "travels" to a new place and starts again.
   **Child can:** Choose group size; repeat many trips; see variety drop.
   **Teaches:** A group that moves carries only part of the variety (L4 Handful Test).
   **Build:** Instanced beans, random draws, counter. Size: S.
   **Reuse:** population engine
   **Care:** It models a founder effect, not any people being "less varied". Say all people alive are close cousins.

---

### evolution.inheritance — Inheritance
**Verdict:** ★★ Chance, copies and pieces of DNA are things a child can try again and again in a scene.

1. **Name:** Coin Babies
   **Kind:** SIM
   **Shows:** Two parent creatures (Gumbis) with features such as ears, tail and colour. A coin flip gives the baby one from each parent.
   **Child can:** Flip for each feature; make many babies; swap features between parents.
   **Teaches:** Children get features from both parents and siblings differ (L1 Coin Babies, Design Three Babies). L2: add "learned" skills that do not pass on (Born, Learned or Both).
   **Build:** Modular creature, random pick, turn-around. Size: S.
   **Reuse:** none (new)
   **Care:** Real features are not one coin each; say it is a game. Call the made-up creatures "who", not "it".

2. **Name:** Hidden Copy
   **Kind:** SIM
   **Shows:** Two parent plants, each with two cards for one feature (flower colour). Cards go into egg and pollen and make four possible young.
   **Child can:** Set each parent's two cards; pick egg and pollen; count the results over many young.
   **Teaches:** A feature can hide in a parent and show up in a child; one version can hide another (L4 Hidden Copy, Mendel's pea count).
   **Build:** Cards, flower mesh, random draws, tally. Size: S.
   **Reuse:** plant viewer
   **Care:** Most features are not one-gene. State that tongue rolling is not one gene.

3. **Name:** The Bean Hill
   **Kind:** SIM
   **Shows:** A tall pegboard where balls fall and pile into a hump, beside thirty measured beans.
   **Child can:** Change the rows of pegs; drop many balls; compare with their own bean tally.
   **Teaches:** Many small chances make a hump; features crowd near the middle (L4 Thirty Beans Test, One coin, two coins, four coins).
   **Build:** Physics balls, pegs, histogram. Size: M.
   **Reuse:** mechanics engine, particle box
   **Care:** The pegboard is an analogy for many small gene effects; say so.

4. **Name:** Read a Gene
   **Kind:** SIM
   **Shows:** A DNA strand of four coloured letters. Three letters at a time are read and a bead (amino acid) is added to a chain that folds.
   **Child can:** Slide the reader; change one letter; see the chain change.
   **Teaches:** A gene is an instruction to build a protein (L4 Read a gene; L5 One Changed Letter, Protein Chain). L4: letters to beads. L5: codons and a table.
   **Build:** Letter strip, codon table, bead chain, fold animation. Size: M.
   **Reuse:** DNA viewer, molecule viewer
   **Care:** The three-letter code is real; the folding is simplified. Say that cells use helpers.

5. **Name:** Sibling Shuffle
   **Kind:** SIM
   **Shows:** Two parents each with 23 pairs of chromosomes (12 in the paper version). Eggs and sperm are made by random picks and crossing over, then joined.
   **Child can:** Make children; compare how much two siblings share; flip X or Y.
   **Teaches:** Why siblings differ and share different amounts (L5 Sibling Share Test; X or Y coin babies).
   **Build:** Chromosome strips, random pick, crossing, comparison bars. Size: M.
   **Reuse:** DNA viewer, population engine
   **Care:** Show crossing over, not only whole-chromosome picks. Say real sex determination has exceptions.

6. **Name:** One Letter, One Protein
   **Kind:** VIEW
   **Shows:** Haemoglobin as a 3D protein with the changed position marked, and red cells that bend into a sickle.
   **Child can:** Rotate; swap one letter; see the cell shape change.
   **Teaches:** One changed DNA letter can change a protein (L5 haemoglobin gene; L4 sickle cell and malaria).
   **Build:** Protein mesh (public-domain structure), cell shapes. Size: M.
   **Reuse:** molecule viewer, cell viewer
   **Care:** One copy protects against malaria; do not label the change "bad".

---

### evolution.natural-selection — Natural selection
**Verdict:** ★★ The moth, beak and bean tests are best as sims where the child plays the hunter.

1. **Name:** Be the Bird
   **Kind:** SIM
   **Shows:** A tree trunk with pale and dark paper moths. The child taps moths to eat them. A slider changes soot on the bark.
   **Child can:** Tap to hunt; slide bark from pale to sooty; run generations where survivors breed.
   **Teaches:** The group changes though no moth changes (L4 Two Barks Test; L5 Bean Generations Test). L4: moths. L5: beans on two cloths and numbers.
   **Build:** Bark texture, instanced moths, tap picking, generation step, bar chart. Size: M.
   **Reuse:** population engine
   **Care:** The dark colour came from a chance change before the soot; moths did not change because they needed to. Include the note on doubts about the test.

2. **Name:** One Pair, Six Young
   **Kind:** SIM
   **Shows:** A lane that fills as every pair has six young and all live, generation by generation.
   **Child can:** Set young per pair; step generations; switch on "only some live".
   **Teaches:** Far more young are born than can live (L4 One pair, six young).
   **Build:** Instanced dots, growth chart. Size: S.
   **Reuse:** population engine
   **Care:** Unlimited growth is a model. Say real groups are limited.

3. **Name:** Two Beaks, One Drought
   **Kind:** SIM
   **Shows:** Finches with different beaks eating seeds that change between wet and dry years.
   **Child can:** Pick beak shape; choose the weather year; see who gets enough food and how many young.
   **Teaches:** The best beak depends on the place and the year (L5 Drought Year Test, Two-Year Beak).
   **Build:** Beak models, seed piles, simple feeding rule. Size: M.
   **Reuse:** population engine
   **Care:** Do not say "better beak"; say "fits this year".

4. **Name:** One Bird Becomes Two
   **Kind:** WALK
   **Shows:** A ridge (like the Palghat Gap) splits a forest. Two groups drift apart in song, colour and size over many years.
   **Child can:** Slide time; add or remove the barrier; see groups meet again.
   **Teaches:** How one species becomes two (L5 One Bird Becomes Two).
   **Build:** Terrain, bird groups, drift timeline. Size: M.
   **Reuse:** population engine, Earth globe
   **Care:** Splits are slow and fuzzy; the screen must say there is no first day.

5. **Name:** The Cell Inside a Cell
   **Kind:** WALK
   **Shows:** A free bacterium is swallowed by a larger cell and settles in as a mitochondrion, with a time slider.
   **Child can:** Slide time; tap parts; compare mitochondrial DNA with a bacterium's.
   **Teaches:** Lynn Margulis's evidence that mitochondria were once free bacteria (L5).
   **Build:** Cell membranes, engulf animation, labels. Size: M.
   **Reuse:** cell viewer
   **Care:** The idea has strong evidence, but say what is still argued. Never "it" for the cells.

---

### evolution.population-change — Population change
**Verdict:** ★★ Chance in small groups is something a child needs to run many times to believe.

1. **Name:** The Lucky Tumbler
   **Kind:** SIM
   **Shows:** A drum of half red and half blue beans. A random handful makes the next generation.
   **Child can:** Set population size; run generations; run many times and compare.
   **Teaches:** Chance changes small groups fast and large ones slowly (L5 Lucky Tumbler Test).
   **Build:** Instanced beans in a spinning drum, draw rule, line chart of many runs. Size: M.
   **Reuse:** population engine
   **Care:** A neutral model. Say real change mixes chance and selection.

2. **Name:** The Narrow Neck
   **Kind:** SIM
   **Shows:** A flask of mixed beans with a narrow neck. Only a few pass through and a new group grows.
   **Child can:** Change neck width; shake; repeat; see variety lost.
   **Teaches:** Bottleneck and founder effect (L5 Narrow Neck, Founders' Boat).
   **Build:** Particle flask, counters. Size: S.
   **Reuse:** particle box, population engine
   **Care:** Real bottlenecks are about shares of gene versions, not only colours. Say so.

3. **Name:** The Bridge Test
   **Kind:** SIM
   **Shows:** Two islands with their own bean shares and a bridge. A slider sets how many cross each round.
   **Child can:** Set travellers; run rounds; see whether the islands stay alike.
   **Teaches:** A few travellers keep populations alike; roads can cut this (L5 Bridge Test, Wide Crossing).
   **Build:** Two island meshes, bean sets, bridge. Size: M.
   **Reuse:** population engine
   **Care:** Show that very few crossings are enough.

4. **Name:** Three Grasses in One Chapati
   **Kind:** WALK
   **Shows:** Chromosomes in two plant parents. A copying mistake doubles them and the hybrid can now breed.
   **Child can:** Step through; count chromosomes before and after.
   **Teaches:** A new species in one step by doubling (L5 concept; wheat).
   **Build:** Chromosome meshes, step animation. Size: S.
   **Reuse:** DNA viewer, plant viewer
   **Care:** Wheat's history took more than one step; do not say it was designed.

5. **Name:** When the Sea Became Land
   **Kind:** WALK
   **Shows:** A sea between two continents narrows into land, splitting shrimp populations into two.
   **Child can:** Slide time; watch the sea close.
   **Teaches:** Barriers can make two species (L5 snapping shrimps of Panama).
   **Build:** Terrain morph, groups. Size: S.
   **Reuse:** Earth globe
   **Care:** The sea closed over millions of years; use a time label.

---

### evolution.story-of-life — The story of life
**Verdict:** ★★★ Time and size are far beyond a flat picture; a rope or a calendar in 3D is the best way to feel them.

1. **Name:** The Time Rope
   **Kind:** WALK
   **Shows:** A 4.5-metre rope (or a one-year calendar) winding through the scene. Each life invention sits at its place on it.
   **Child can:** Drag along the rope; switch between rope, calendar and arm-span; tap an event for a picture.
   **Teaches:** Most of life's story is tiny cells and humans are a sliver (L2 Year of Life; L3 Time String; L4 time rope; L5 Deep time on your arms). L2: months of the year. L3: rope. L5: arm span and numbers.
   **Build:** Spline rope, event markers, camera follow. Size: M.
   **Reuse:** deep-time rope
   **Care:** Dates have margins; show them. Do not draw a ladder.

2. **Name:** The Rusting Sea
   **Kind:** WALK
   **Shows:** An early sea with dissolved iron. Stromatolite microbes make oxygen and the iron turns to red layers on the sea floor.
   **Child can:** Slide time; add or remove microbes; see layers form.
   **Teaches:** The first oxygen rusted the sea (L3 Rusting Nails; banded iron).
   **Build:** Sea tank, particle iron, layering. Size: M.
   **Reuse:** particle box, strata stack
   **Care:** Oxygen was a loss for older cells as well as a gain; do not call it simply "good".

3. **Name:** Copy the Chain
   **Kind:** SIM
   **Shows:** A strand of RNA letters. Matching pieces float in and join into a partner chain, sometimes with a wrong one.
   **Child can:** Drag matching pieces; set the mistake rate; copy again and again.
   **Teaches:** How a chain is copied and mistakes make new kinds (L3 Copy the Chain, Copy Mistakes; L5 Copy or Crash).
   **Build:** Letter models, snap rules, mistake chance. Size: M.
   **Reuse:** molecule viewer, DNA viewer
   **Care:** The RNA idea is not settled. Say it on screen.

4. **Name:** Hot Vent in a Jar
   **Kind:** SIM
   **Shows:** A hot vent on a sea floor, black smoker and alkaline kind, with warm water rising through cold.
   **Child can:** Set vent temperature; switch type; add the turmeric acid test.
   **Teaches:** Vents give energy without sunlight (L5 Hot Vent in a Jar, Acid Sea Alkaline Vent).
   **Build:** Particle fluid with heat colour, chimney mesh. Size: M.
   **Reuse:** particle box, fluid engine
   **Care:** The vent idea and the pool idea are both argued. Show both.

5. **Name:** Soap Skin Forms
   **Kind:** SIM
   **Shows:** Fatty molecules in water form skins and tiny bubbles; salt makes it harder.
   **Child can:** Add fatty acids; add salt; shake.
   **Teaches:** Skins can form by themselves, and salt makes it harder (L5 Salt Water Skin Test).
   **Build:** Particles with heads and tails, self-assembly rule. Size: M.
   **Reuse:** particle box, molecule viewer
   **Care:** A soap skin is not a cell. Say it.

6. **Name:** A Bush, Not a Ladder
   **Kind:** VIEW
   **Shows:** A 3D branching tree of life that can be rotated.
   **Child can:** Rotate; tap a branch; slide to see time.
   **Teaches:** The story of life is a bush (L4 A bush, not a ladder; L5 LUCA).
   **Build:** Tree layout from a simple list. Size: M.
   **Reuse:** none (new)
   **Care:** Bacteria are not "left behind". Put every living branch at the same distance from now.

7. **Name:** How Small Was the First Life
   **Kind:** VIEW
   **Shows:** A zoom from a hair to a dot to a cell.
   **Child can:** Zoom in steps; tap size labels.
   **Teaches:** First cells were tiny (L2 How Small Was the First Life).
   **Build:** Zoom camera. Size: S.
   **Reuse:** scale zoom
   **Care:** none

---

### family.family — Family (L1, L3)
**Verdict:** NONE People, kinship words, home work and animal families are about relationships and counting, and no 3D scene improves them.

---

### family.my-family — My family (L1)
**Verdict:** NONE Care, words and belonging are best told through stories and drawings.

---

### food.balanced-diet — A balanced diet
**Verdict:** ★★ The journey of food into the body and its cells is hidden and tiny, so a viewer helps.

1. **Name:** Where Your Food Goes Inside You
   **Kind:** VIEW
   **Shows:** The digestive tract in 3D, mouth to end.
   **Child can:** Rotate; tap parts.
   **Teaches:** Digestion and where food goes (L3 concepts).
   **Build:** Use the existing model; add labels. Size: S.
   **Reuse:** existing model: Where your food goes inside you
   **Care:** Check labels, and that the text does not call a person or gut microbes "it".

2. **Name:** The Paper-Clip Journey
   **Kind:** WALK
   **Shows:** A chapati broken into building blocks, carried by blood, and entering a cell where it meets oxygen and gives energy.
   **Child can:** Slide along the journey; zoom into a cell; toggle sugar or protein.
   **Teaches:** Food becomes tiny blocks and goes to 30 trillion cells (L3 Paper-Clip Journey, Cell Delivery).
   **Build:** Gut, blood vessel, cell, mitochondria, particles. Size: L.
   **Reuse:** body viewer, cell viewer
   **Care:** Real digestion has many steps; say this is a simple path. Include gut microbes as helpers.

---

### food.caring-for-food — Caring for food (L1)
**Verdict:** NONE Respect, sharing and waste are about choices and stories, not 3D scenes.

---

### food.food-for-all-ages — Food for all ages (L1)
**Verdict:** ★★ The mouth, teeth and the two pipes in the throat are inside the body and easy to get wrong in a flat picture.

1. **Name:** Down the Wrong Pipe
   **Kind:** WALK
   **Shows:** A cut-away of a throat with a food pipe and a windpipe. A flap closes while swallowing.
   **Child can:** Slide through a swallow; try a big dry bite; see how a straw or dough ball can block.
   **Teaches:** Two pipes share one throat and food can go the wrong way (L1 outcomes; Straw and dough ball).
   **Build:** Throat mesh, flap animation. Size: M.
   **Reuse:** body viewer
   **Care:** Do not teach first-aid in the scene; tell the child to call a grown-up.

2. **Name:** My Mouth Map
   **Kind:** VIEW
   **Shows:** A baby mouth, a child mouth with milk teeth, and an older mouth.
   **Child can:** Rotate; tap teeth; chew a soft or hard food.
   **Teaches:** Teeth cut and grind (L1 Chew Count Test, mouth map).
   **Build:** Three mouth meshes. Size: M.
   **Reuse:** body viewer
   **Care:** Softer food for some older people is because of mouth and throat, not the birthday. Say so.

---

### food.food-safety — Food safety
**Verdict:** ★★ Microbes double fast and heat and salt act unseen, so a model helps.

1. **Name:** Doubling in the Dabba
   **Kind:** SIM
   **Shows:** A food container with a few microbes that split on a clock.
   **Child can:** Set temperature (fridge, room, hot, boiled); set time; cover or uncover.
   **Teaches:** A few microbes double into millions; the danger zone (L3 doubling; L4 Yeast in Four Places; L5 Three Clocks).
   **Build:** Instanced microbes, doubling rule, graph. Size: M.
   **Reuse:** population engine
   **Care:** Real growth has a lag and a limit; show a note. Say some microbes are helpful (curd).

2. **Name:** The Big Hot Pot
   **Kind:** SIM
   **Shows:** A cut-away of hot rice in a deep pot and in a wide tray with a heat colour map.
   **Child can:** Change depth, lid and stirring; watch the middle.
   **Teaches:** Why a big pot cools slowly (L5 Deep or Shallow; Cool the Feast Pot).
   **Build:** Heat grid colours, cut plane. Size: M.
   **Reuse:** heat-flow grid
   **Care:** A simple model; real cooling includes steam and currents.

3. **Name:** Salt Pulls Water Out
   **Kind:** SIM
   **Shows:** A cucumber cell and a microbe with salt around, and water leaving through the skin.
   **Child can:** Add salt or sugar; watch cells shrink.
   **Teaches:** How salt, sugar and drying keep food safe (L4 Salt Pulls Water Out).
   **Build:** Membrane particle model. Size: M.
   **Reuse:** particle box, cell viewer
   **Care:** Some spores and toxins survive; say that salt does not make food sterile.

---

### food.food-through-life — Food through life (L1)
**Verdict:** ★ One body-size picture helps; the rest is food, family and care.

1. **Name:** A Newborn's Stomach
   **Kind:** VIEW
   **Shows:** Stomach size from newborn (marble) to child to adult, next to spoons of milk.
   **Child can:** Slide age; add spoons; see it fill.
   **Teaches:** A newborn's stomach is tiny so feeds are small and often (L1 A teaspoon of milk).
   **Build:** Three stomach meshes, volume cups. Size: S.
   **Reuse:** body viewer
   **Care:** Sizes vary; show ranges. Reuse "My Mouth Map" for the mirror-teeth activity.

---

### food.healthy-food — Healthy food (L1, L2)
**Verdict:** ★ One sim shows spit cutting starch; the rest is tasting and sorting.

1. **Name:** Spit Cuts Starch
   **Kind:** SIM
   **Shows:** A long starch chain and enzymes in spit that cut it into sugar pieces.
   **Child can:** Add spit or water; wait; see short pieces.
   **Teaches:** Spit cuts starch into sugar (L2 Spit Test).
   **Build:** Chain of beads, cutting rule. Size: S.
   **Reuse:** molecule viewer
   **Care:** Enzymes are molecules, not tools; avoid saying scissors on screen.

---

### food.is-my-food-pure — Is my food pure? (L5)
**Verdict:** NONE The tests are kitchen tests on powders and milk; a 3D scene would add nothing.

---

### food.junk-food — Junk food (L5)
**Verdict:** NONE Labels, sugar heaps and adverts are about reading and choosing.

---

### food.nutrients — Nutrients
**Verdict:** ★★ Burning food, splitting milk and the molecules inside food are small and unseen.

1. **Name:** Burn a Groundnut
   **Kind:** SIM
   **Shows:** A burning nut under a tumbler of water with a thermometer.
   **Child can:** Pick the food; weigh it; watch heat go to water and air.
   **Teaches:** Food holds energy and fat holds more (L4 Burning Nuts).
   **Build:** Flame, water, heat gain and loss. Size: M.
   **Reuse:** heat-flow grid
   **Care:** Most heat is lost to the air; show the lost share.

2. **Name:** Splitting Milk
   **Kind:** SIM
   **Shows:** Milk with fat drops and protein particles. Acid makes the protein clump.
   **Child can:** Add lemon, vinegar or salt; heat; watch curds and whey.
   **Teaches:** Milk has parts that acid separates (L3 Splitting Milk).
   **Build:** Particle box with clumping. Size: M.
   **Reuse:** particle box
   **Care:** The model shows protein only; whey also holds sugar and minerals.

3. **Name:** Sugar, Oil, Paneer
   **Kind:** VIEW
   **Shows:** Molecules of sugar, fat and protein, built from carbon, hydrogen, oxygen and nitrogen atoms.
   **Child can:** Rotate; tap an atom; compare.
   **Teaches:** Very different foods are made of the same few kinds of atoms (L3 big question).
   **Build:** Ball-and-stick models. Size: M.
   **Reuse:** molecule viewer
   **Care:** Real protein is huge; show a piece and say so.

---

### food.where-food-comes-from — Where food comes from
**Verdict:** ★★ Plants, seeds and a grain's journey are growing things, so a time slider and a plant viewer help.

1. **Name:** A Cow, Where Milk Comes From
   **Kind:** VIEW
   **Shows:** A cow.
   **Child can:** Rotate.
   **Teaches:** Where milk comes from (L1, L3).
   **Build:** Use the existing model; add what she eats. Size: S.
   **Reuse:** existing model: A cow, where milk comes from
   **Care:** Credit the model's maker; say "she".

2. **Name:** Which Part Do We Eat?
   **Kind:** VIEW
   **Shows:** A whole plant with root, stem, leaf, flower, fruit and seed highlighted. A tomato plant is included.
   **Child can:** Pick a plant (carrot, spinach, cauliflower, brinjal, rice); tap the part we eat.
   **Teaches:** Which plant part is food (L3 Plant-Part Thali).
   **Build:** A few plant models; use the tomato plant. Size: M.
   **Reuse:** plant viewer, existing model: A tomato plant
   **Care:** A tomato is a fruit in botany and a vegetable in the kitchen; show both.

3. **Name:** Inside a Seed
   **Kind:** WALK
   **Shows:** A seed cut open, with the baby plant and its food, then waking when wet.
   **Child can:** Slide time; add water; remove water.
   **Teaches:** A grain is a seed and needs water to wake (L3 Sprouting Moong; L4 grain).
   **Build:** Seed model, growth animation. Size: S.
   **Reuse:** plant viewer
   **Care:** The seed is a living being: say "she" or "who", not "it".

4. **Name:** Field to Plate
   **Kind:** WALK
   **Shows:** A rice field through nursery, planting, growing, harvest, mill, lorry, shop and kitchen.
   **Child can:** Slide time; tap people and helpers; toggle wheat.
   **Teaches:** The journey of one grain and the people along it (L4 Long Road, grain journey strip).
   **Build:** Field diorama, small figures, animation. Size: L.
   **Reuse:** plant viewer
   **Care:** Show workers fairly, including women, and note low pay.

5. **Name:** Winnowing at the Table
   **Kind:** SIM
   **Shows:** Grain and husk falling while air blows.
   **Child can:** Set the air; see husk fly further.
   **Teaches:** Air sorts light from heavy (L4 Winnowing).
   **Build:** Particles with drag. Size: S.
   **Reuse:** fluid engine
   **Care:** none

6. **Name:** Nectar to Honey
   **Kind:** SIM
   **Shows:** Nectar drops in comb cells, bees fan their wings and water leaves.
   **Child can:** Set fanning; watch it thicken.
   **Teaches:** How bees make honey (L1 Nectar to Honey).
   **Build:** Comb mesh, particles. Size: S.
   **Reuse:** particle box
   **Care:** Bees make honey for themselves; add a line.

---

### forces.air-water-resistance — Air resistance, water resistance and upthrust
**Verdict:** ★★★ Pressure in water, flow round shapes and float or sink all depend on things you cannot see in a flat picture.

1. **Name:** Float, Sink or Hang
   **Kind:** SIM
   **Shows:** A tank of water with objects (foil ball, foil boat, clay, a steel katori) and arrows for weight and upthrust. A bar shows the water pushed aside.
   **Child can:** Drop things; change shape of the foil; change salt; add load until it sinks; toggle arrows and numbers.
   **Teaches:** Upthrust equals the weight of water pushed aside (L4 Hanging Bottle; L5 Three Bottles, Bag of Water; salt ladder). L4: arrows and compare. L5: newtons and a line for "hang".
   **Build:** Tank, rigid bodies with buoyancy, displaced volume marker, sliders. Size: M.
   **Reuse:** fluid engine, force-arrow board
   **Care:** Show that a cargo ship floats by its shape (steel and air together). Show the load line.

2. **Name:** Why Water Pushes Up
   **Kind:** VIEW
   **Shows:** A cube in water with arrows of pressure on each side; the lower side has longer arrows.
   **Child can:** Move the cube deeper; turn it; see the net push.
   **Teaches:** Deeper water presses harder, so the push on the underside is bigger (L4 concept; L5 Under Pressure).
   **Build:** Cube, pressure arrows, depth slider. Size: S.
   **Reuse:** fluid engine, force-arrow board
   **Care:** Arrows show pressure, not just "weight of the water above". Note that the cube is idealised.

3. **Name:** Parachute Drop
   **Kind:** SIM
   **Shows:** A bag parachute, with canopy width and a vent hole, falling while an arrow shows air resistance growing to match weight.
   **Child can:** Set canopy size, vent, load, and planet (Earth, Mars, Moon); drop and see the speed graph.
   **Teaches:** Air resistance grows with area and speed, and a falling thing reaches a steady speed (L4 Plastic Bag Parachute; L5 Hole in the Parachute, Parachute or Rocket).
   **Build:** Canopy mesh, drag formula with speed squared, graph. Size: M.
   **Reuse:** mechanics engine, fluid engine, force-arrow board
   **Care:** Real canopies swing and flutter; the scene is steady and says so. A vent hole stabilises the fall.

4. **Name:** Streamlined or Not
   **Kind:** VIEW
   **Shows:** A flow of tiny dots past a sphere, a flat plate, a drop and a fish shape, with the wake behind each.
   **Child can:** Set speed; swap shape; see drag meter.
   **Teaches:** A rounded front and long narrow back slips through (L4 Same clay, three shapes; L5 Sinking Race). Mackerel, dolphin and penguin share outlines.
   **Build:** Particle flow around meshes (simple potential-flow-style paths), wake colour, drag meter. Size: L.
   **Reuse:** fluid engine
   **Care:** Real flow swirls and cannot be exactly worked out. Say that this picture is a simple guide, and the meter is rough.

---

### forces.balanced-forces — Balanced forces
**Verdict:** ★★★ Arrows on real things, and balance that looks still, are much clearer when the child can pull and see them.

1. **Name:** Who Really Wins the Tug of War
   **Kind:** SIM
   **Shows:** Two teams on a mat, a rope with a force meter, and arrows for the rope's pull and the ground's push on each team.
   **Child can:** Set team weights, shoe grip (rubber, towel); add pullers; watch who moves.
   **Teaches:** The rope pulls both teams equally; the winner is the team the ground pushes harder (L4 Sitting Tug of War).
   **Build:** Two bodies, rope, friction, arrows. Size: M.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** Do not show the ground as passive. Say the pair of rope forces is equal and opposite, on two different things.

2. **Name:** Net Force Cart
   **Kind:** SIM
   **Shows:** A cart with arrows for each force. A bullock pulls, friction pulls back.
   **Child can:** Add pulls with sliders; see the sum; release; see start, speed up, steady, slow.
   **Teaches:** Forces add; balanced forces mean steady speed, not "still" (L4 Balance It; L5 resultant).
   **Build:** Cart, arrows, speed readout. Size: M.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** Moving steadily is balanced too. Show a case that is steady and moving.

3. **Name:** Stable, Unstable, Centre of Gravity
   **Kind:** SIM
   **Shows:** A marble on a hill, a bowl and a flat; a pencil on a point; a cardboard shape hanging with a plumb line.
   **Child can:** Nudge the thing; draw the plumb line; see where the shape balances; tilt a table with three or four legs.
   **Teaches:** Stable and unstable balance; the centre of gravity (L4 Stable and unstable; L5 Where does a shape balance, Three legs or four).
   **Build:** Surfaces, rigid bodies, plumb line drawing. Size: M.
   **Reuse:** mechanics engine
   **Care:** A four-leg table has no single share answer; say it.

4. **Name:** Two Supports Share a Load
   **Kind:** SIM
   **Shows:** A ruler on two rubber bands with a bag that slides along it, and two force readouts.
   **Child can:** Slide the bag; see each band stretch and the share change.
   **Teaches:** How supports share a load depends on where the load sits (L5 Sharing Bands).
   **Build:** Beam, springs, load. Size: S.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** None.

5. **Name:** Inside a Still Thing
   **Kind:** VIEW
   **Shows:** A hanging chain, an arch and a stick-and-string tensegrity, coloured for tension and compression.
   **Child can:** Drag a load; change arch shape; see colours move.
   **Teaches:** Still things have forces inside (L5 concepts, Hold the load bridge).
   **Build:** Link chain, arch, stress colour. Size: L.
   **Reuse:** mechanics engine
   **Care:** Colours are a model of force; say so.

---

### forces.changing-motion — Changing motion
**Verdict:** ★★★ Younger children cannot see forces; a ball they can tap and a bend they can feel teach it quickly.

1. **Name:** Tap the Ball
   **Kind:** SIM
   **Shows:** A ball on a smooth floor with a tapping hand from behind, front or side, and a speed meter.
   **Child can:** Tap from behind, front or side; choose a small or large tap; turn floor friction on or off.
   **Teaches:** A push starts, stops, speeds up, slows, turns (L1 Tap Test, Flick Test; L2 direction). L1 only taps.
   **Build:** Ball, tap input, friction slider. Size: S.
   **Reuse:** mechanics engine
   **Care:** Show that with no floor friction the ball keeps going. Say that a rolling ball stops because of friction and air.

2. **Name:** Ramp Race
   **Kind:** SIM
   **Shows:** Several ramps with different steepness and a ball.
   **Child can:** Set steepness; release; see time and distance.
   **Teaches:** A steeper ramp makes a faster ball (L2 Ramp Race).
   **Build:** Ramp, ball physics, timers. Size: S.
   **Reuse:** mechanics engine
   **Care:** Real balls roll, so they do not slide; show that.

3. **Name:** The Bend Wall
   **Kind:** SIM
   **Shows:** A marble going round a curved wall, and shooting straight when the wall ends. A push arrow points inward.
   **Child can:** Move where the wall ends; speed of marble; trace the path.
   **Teaches:** Going round a bend needs a push all the way round (L2 Bend Wall; L3 Going round needs a pull inwards).
   **Build:** Wall, ball, arrow. Size: S.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** The wall pushes inward; do not say "outward force".

4. **Name:** Inside a Bend
   **Kind:** VIEW
   **Shows:** A cut ruler or foam block bent, with the top squashed and the underside stretched. Folded sheets and tubes are compared.
   **Child can:** Bend by dragging; add a fold or roll it into a tube; see colours of squash and stretch.
   **Teaches:** A bend is a squash on one side and a stretch on the other (L3 concept; Paper Bridge).
   **Build:** Deformable mesh with stress colour, simple. Size: L.
   **Reuse:** mechanics engine
   **Care:** The stress colours are a model. Say that.

5. **Name:** Squash, Spring Back or Break
   **Kind:** SIM
   **Shows:** Clay, a sponge, a biscuit, foil and a rubber band under a press.
   **Child can:** Press harder; release; see which keep the shape, spring back or break.
   **Teaches:** Three outcomes after a force (L3 Squash, Spring Back or Break; L2 Foil Shapes).
   **Build:** Several material rules, deformation. Size: M.
   **Reuse:** mechanics engine
   **Care:** The same thing can do any, depending on how hard. Say it.

6. **Name:** A Bounce in Slow Motion
   **Kind:** WALK
   **Shows:** A ball falling, squashing against the floor, springing back.
   **Child can:** Slow time; change ball material.
   **Teaches:** A bounce is a squash and a spring back (L3; L1 How toys work).
   **Build:** Squash animation. Size: S.
   **Reuse:** mechanics engine
   **Care:** Show the bounce is lower each time and where the movement goes: heat and sound.

7. **Name:** Make Mountains
   **Kind:** SIM
   **Shows:** Layers of coloured clay between two plates that push together.
   **Child can:** Push plates; watch layers fold and rise.
   **Teaches:** Forces shape the Earth (L3 Make Mountains; Himalayas).
   **Build:** Layered mesh deformation. Size: M.
   **Reuse:** strata stack
   **Care:** Real mountains take millions of years and are still rising.

---

### forces.direction-and-size — Direction and size of forces
**Verdict:** ★★★ Adding arrows at an angle is not obvious from a still page; a child who drags the angle sees the rule.

1. **Name:** Two Ropes, One Box
   **Kind:** SIM
   **Shows:** A box with two ropes held by two children. Arrows show each pull and the single resultant.
   **Child can:** Set the sizes; drag the angle between ropes; add a third rope; see the box move, creep or stay.
   **Teaches:** Two equal pulls can double, cancel or anything between (L4 Turning Pull test; L5 Three Bands and a Ring).
   **Build:** Box, ropes, arrows, rule for sum. Size: M.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** Show friction. Show that the resultant is not a force someone gives.

2. **Name:** Tip to Tail
   **Kind:** SIM
   **Shows:** Two arrows that can be dragged tip to tail, with a sum arrow, a grid and a scale, and components along east and north.
   **Child can:** Change size and angle; change scale; switch to split one arrow.
   **Teaches:** The tip-to-tail rule; splitting a slanting push (L4; L5 Shadow of a push).
   **Build:** Draggable arrows, grid, numbers. Size: S.
   **Reuse:** force-arrow board
   **Care:** An arrow is a model, not the force. L4 hides the formula, L5 shows the square rule.

3. **Name:** Cross the River
   **Kind:** SIM
   **Shows:** A boat crossing a river with a current. The boat's pointing and speed arrows add to the real path.
   **Child can:** Point the boat; set speed and current; see landing point.
   **Teaches:** Arrows add; where the boat points is not where it goes (L5 Cross the river on paper).
   **Build:** River, boat, vectors. Size: S.
   **Reuse:** force-arrow board
   **Care:** Uses velocity, say so; the same rule as forces.

4. **Name:** The Sagging Line
   **Kind:** SIM
   **Shows:** A line with a hanging weight and force meters at each end. The line flattens as the ends pull apart.
   **Child can:** Set sag; weight; see the pull at the ends.
   **Teaches:** A flatter line pulls harder; no line is pulled perfectly straight (L4 Hanging Bag, Sagging Line; washing line).
   **Build:** Line, weight, vector calc. Size: S.
   **Reuse:** force-arrow board, mechanics engine
   **Care:** A true straight line would need infinite pull; say so.

5. **Name:** Walk the Arrows
   **Kind:** WALK
   **Shows:** A map walk with several legs and a straight arrow from start to end.
   **Child can:** Draw legs; see the displacement arrow; compare distance and displacement.
   **Teaches:** Distance and displacement (L5 activity).
   **Build:** Map, path, arrow. Size: S.
   **Reuse:** force-arrow board
   **Care:** None.

---

### forces.everyday-forces — Everyday forces
**Verdict:** ★★ A force-diagram builder and a falling-around-the-Earth view are clearer than pictures.

1. **Name:** Force Diagram Builder
   **Kind:** SIM
   **Shows:** A book on a table, a bucket, a kite, a falling cone. Pick a thing and draw its forces.
   **Child can:** Ask the two questions (what touches it; what pulls from afar); drag labelled arrows; check against hidden answer.
   **Teaches:** Reading the forces on a still thing (L4 Two questions on six things at home).
   **Build:** Set of scenes, drag arrows, answer check. Size: M.
   **Reuse:** force-arrow board, mechanics engine
   **Care:** Do not draw a "force of motion". Draw one thing alone.

2. **Name:** Newton's Cannon
   **Kind:** SIM
   **Shows:** A tall mountain with a cannon, and the Earth; faster shots go further and then circle.
   **Child can:** Set speed; fire; see fall, orbit and escape; sit in an astronaut view.
   **Teaches:** Astronauts float because they are falling; gravity still pulls (L4; L2 Moon big question).
   **Build:** Sphere Earth, ball, gravity law. Size: M.
   **Reuse:** orbit engine, Earth globe
   **Care:** Earth is not drawn to scale with the mountain; say so. At orbit height gravity is still strong.

3. **Name:** Comb and Paper
   **Kind:** SIM
   **Shows:** Paper scraps and a charged comb; positive and negative charges shown on the paper.
   **Child can:** Rub the comb; bring it close; see scraps jump.
   **Teaches:** A small electric pull can beat gravity (L4 rubbed balloon).
   **Build:** Charge dots, force by distance. Size: M.
   **Reuse:** particle box, wave/field engine
   **Care:** Show that humidity matters. Move electrons, not "magic".

---

### forces.fields — Fields
**Verdict:** ★★★ A field fills space; only 3D can show it from all sides.

1. **Name:** A Magnet's Field
   **Kind:** SIM
   **Shows:** A bar magnet in space with arrows or iron filings; a compass and a paper clip to place.
   **Child can:** Move a compass; place a clip; see pull strength and direction; toggle field lines.
   **Teaches:** A field is a map of the pull at each point (L4 Clip on a Leash; L5 field strength). L4: arrows only. L5: units (microtesla).
   **Build:** Dipole field law, arrow grid, draggable probes. Size: M.
   **Reuse:** wave/field engine
   **Care:** Field lines are a drawing; say it. Pull weakens fast with distance.

2. **Name:** The Earth's Magnetic Field
   **Kind:** VIEW
   **Shows:** The Earth with field arrows dipping at different latitudes, and the dip level over southern India.
   **Child can:** Move a probe on the globe; read dip angle and strength; see the compass lean.
   **Teaches:** The Earth has a magnetic field; arrows tilt with place (L4; L5 Dip Arrows Round the Earth, Compass Walk).
   **Build:** Globe, field model, probe. Size: M.
   **Reuse:** Earth globe, wave/field engine
   **Care:** Magnetic north is not at the geographic pole and it slowly moves. Show both.

3. **Name:** Which Way Is Down?
   **Kind:** VIEW
   **Shows:** The Earth with plumb lines and gravity arrows pointing to the centre, longer at poles than the equator.
   **Child can:** Place a plumb line anywhere; compare the strength.
   **Teaches:** Gravity pulls toward the centre and strength changes a little by place (L4 Plumb Line Map).
   **Build:** Globe, arrows. Size: S.
   **Reuse:** Earth globe, orbit engine
   **Care:** Differences are tiny; exaggerate and say so.

4. **Name:** Three Numbers of an Arrow
   **Kind:** SIM
   **Shows:** A 3D arrow in axes and a turning phone. Three numbers change when the phone turns; the length does not.
   **Child can:** Rotate the phone or axes; read three numbers and the total.
   **Teaches:** Which numbers belong to the place, which to the watcher (L5 Turning Phone Test).
   **Build:** Axes, arrow, readout. Size: S.
   **Reuse:** force-arrow board
   **Care:** None.

5. **Name:** The Late News
   **Kind:** WALK
   **Shows:** A row of charges; one is moved and a ripple travels outward.
   **Child can:** Shake a charge; see the delay grow with distance.
   **Teaches:** Changes in a field take time to travel (L4 The Late News).
   **Build:** Wave propagation. Size: S.
   **Reuse:** wave/field engine
   **Care:** Real fields change at light's speed; the model slows it down. Say so.

6. **Name:** Charges and a Metal Shell
   **Kind:** SIM
   **Shows:** Electric charges with field arrows, and a metal box around some.
   **Child can:** Add and move charges; add the shell; see the outside field vanish.
   **Teaches:** Fields add as arrows; a metal shell shields (L5 Foil Wrap Test).
   **Build:** Charge field, shell rule. Size: M.
   **Reuse:** wave/field engine
   **Care:** The shield needs a closed shell; holes let a field in.

---

### forces.flight — Flight
**Verdict:** ★★★ Air is invisible, and how a wing pushes it down needs a 3D flow and a plane that the child can tilt.

1. **Name:** A Wing in the Air
   **Kind:** SIM
   **Shows:** A wing with tilt, air streaks, and arrows for lift, drag and weight.
   **Child can:** Tilt; set speed; set wing area; switch flat or curved; watch stall.
   **Teaches:** A wing pushes air down, and air pushes the wing up; stall (L3 Hand Wing; L5 lift in numbers). L3: tilt only. L5: speed squared, numbers.
   **Build:** Wing, flow streamlines (simple), lift formula. Size: L.
   **Reuse:** fluid engine, force-arrow board
   **Care:** Do not say faster air on top is "why" with equal-transit-time. Say there are different explanations that agree on numbers.

2. **Name:** Paper Plane Lab
   **Kind:** SIM
   **Shows:** A paper plane with a clip on the nose, flaps, and a hand launcher.
   **Child can:** Add clips; move balance point; bend flaps; launch; see the path.
   **Teaches:** Balance point and weight change how far it flies (L3 Paper Clip Pilot; L4 Steer a Paper Plane; L5 Heavy Plane).
   **Build:** Plane physics (glide model), flap controls. Size: M.
   **Reuse:** mechanics engine, fluid engine
   **Care:** A simple model; real planes are harder. Say heavier flies faster, not further.

3. **Name:** Pitch, Roll, Yaw
   **Kind:** SIM
   **Shows:** A plane with three axes and a bird view.
   **Child can:** Move elevator, ailerons, rudder; see the turn.
   **Teaches:** How a flyer turns (L4 Pilot Says).
   **Build:** Axes, control surfaces. Size: M.
   **Reuse:** mechanics engine
   **Care:** Real turns use roll and lift; show the bank.

4. **Name:** Soar on a Thermal
   **Kind:** SIM
   **Shows:** A hill with rising warm air, and a kite (cheel) circling inside it. A glide ratio meter.
   **Child can:** Place a thermal; bank; see height gained.
   **Teaches:** Soaring birds use rising air; glide ratio (L3 Bird Watch; L5 Kite watch, glide ratio).
   **Build:** Air column, glider, gain. Size: M.
   **Reuse:** fluid engine, mechanics engine
   **Care:** Thermals are not always found; say that.

5. **Name:** Seed Spinners
   **Kind:** SIM
   **Shows:** A winged seed twirling down, with sliders for wing length.
   **Child can:** Set wing length; drop; see fall time.
   **Teaches:** Long wings fall more slowly (L3 Seed Spinners).
   **Build:** Spinner, drag. Size: S.
   **Reuse:** mechanics engine, fluid engine
   **Care:** Real spin is a self-sustaining autorotation; the model is simpler.

6. **Name:** The V of Geese
   **Kind:** WALK
   **Shows:** Birds in a V with swirls trailing each wing and lifting the next.
   **Child can:** Move a bird around; see energy use.
   **Teaches:** Flying in lines saves energy (L4 Flock Watch).
   **Build:** Swirl field, birds. Size: M.
   **Reuse:** fluid engine
   **Care:** Taking turns at the front is real; say that the matter of sharing is argued.

7. **Name:** A Paper Plane
   **Kind:** VIEW
   **Shows:** A paper plane.
   **Child can:** Rotate.
   **Teaches:** Shape of the folded plane (L3).
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A paper plane
   **Care:** None.

8. **Name:** A Soaring Eagle
   **Kind:** VIEW
   **Shows:** An eagle with wings spread.
   **Child can:** Rotate.
   **Teaches:** Wing shape and soaring (L3, L5).
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A soaring eagle
   **Care:** Credit the model's maker.

---

### forces.four-forces — The four forces of nature
**Verdict:** ★★ The sizes inside an atom are far from daily sense, so a zoom and a distance slider help.

1. **Name:** The Atom to Scale
   **Kind:** VIEW
   **Shows:** A zoom from a hand to a cell to an atom to a nucleus.
   **Child can:** Zoom in steps; see size labels.
   **Teaches:** How small the nucleus is (L4 Atom to scale).
   **Build:** Stepped camera. Size: S.
   **Reuse:** scale zoom
   **Care:** An electron is not a ball on an orbit. Say it.

2. **Name:** Comb Against the Earth
   **Kind:** SIM
   **Shows:** A charged comb and a paper scrap with arrows for the comb's pull and Earth's pull.
   **Child can:** Move the comb; see which wins at each distance.
   **Teaches:** A small electric pull can beat gravity (L4 Comb Against the Earth; L5 magnet).
   **Build:** Distance laws, arrows. Size: S.
   **Reuse:** force-arrow board, wave/field engine
   **Care:** Log-style scale; say it.

3. **Name:** How Light Thins Out
   **Kind:** SIM
   **Shows:** A point source and a wall patch: double the distance, a patch gets four times the area.
   **Child can:** Move the wall; see brightness and patch size.
   **Teaches:** The inverse-square rule (L5 How light thins out).
   **Build:** Rays, grid. Size: S.
   **Reuse:** wave/field engine
   **Care:** Holds for spreading from a point only.

4. **Name:** Inside the Nucleus
   **Kind:** SIM
   **Shows:** Protons in a nucleus with arrows of repel and a short-reach strong pull.
   **Child can:** Move protons apart; see the strong pull vanish at a few widths.
   **Teaches:** A force can be strong and short-reach (L4; L5 Reach).
   **Build:** Particles, two force laws. Size: M.
   **Reuse:** particle box, force-arrow board
   **Care:** This is a picture of a quantum thing; say it.

---

### forces.friction — Friction
**Verdict:** ★★★ Why surfaces grip happens at tiny spots and in atoms, and what friction does to walking is easily misdrawn.

1. **Name:** Friction Rig
   **Kind:** SIM
   **Shows:** A block on a board with a sole or a surface, a pulling hand with force meter, and a tilt.
   **Child can:** Choose surface; add load; pull; tilt until it slips; see starting and sliding friction.
   **Teaches:** What decides friction; starting is harder than moving; stick-slip (L3 Slope Test; L4 Press Harder).
   **Build:** Block with static and kinetic friction, graph. Size: M.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** Friction does not depend much on area; show a wide and a narrow face.

2. **Name:** Where Surfaces Really Touch
   **Kind:** VIEW
   **Shows:** Two rough surfaces zoomed in; bumps touch at tiny spots, which grow when pressed.
   **Child can:** Zoom; press; watch contact spots.
   **Teaches:** Real contact is a few tiny spots (L4 concept).
   **Build:** Bumpy meshes, contact highlight. Size: M.
   **Reuse:** scale zoom
   **Care:** Show that atoms bind at the spots; say not all grip is mechanical.

3. **Name:** Wrap the Thread
   **Kind:** SIM
   **Shows:** A rope round a post with turns, and hanging load.
   **Child can:** Add turns; see the hold needed.
   **Teaches:** Each turn multiplies the grip (L4 Wrap the Thread).
   **Build:** Rope, exponential rule. Size: M.
   **Reuse:** mechanics engine
   **Care:** Shown for a rough rope; slick rope changes it.

4. **Name:** Which Way Does Friction Push?
   **Kind:** VIEW
   **Shows:** A walking leg and a foot; arrows for friction pushing forward; a train wheel on wet rail.
   **Child can:** Step through a walk; toggle ice.
   **Teaches:** Friction pushes you forward when you walk (L5 Finger Walk).
   **Build:** Foot animation, arrows. Size: S.
   **Reuse:** force-arrow board, body viewer
   **Care:** Do not say friction only "slows".

5. **Name:** Atoms Jiggle
   **Kind:** SIM
   **Shows:** Two rubbing blocks zoomed to atoms; they speed up and jiggle more.
   **Child can:** Rub faster or harder; watch heat colour.
   **Teaches:** Movement turns to heat (L5 Warm Coin Test).
   **Build:** Atom grid, speed to colour. Size: M.
   **Reuse:** particle box
   **Care:** Atoms are not tiny balls. Say it.

6. **Name:** Rolling and Ball Bearings
   **Kind:** VIEW
   **Shows:** A box sliding versus rolling on balls.
   **Child can:** Add rollers.
   **Teaches:** Rolling lowers friction (L4 Rollers and Marbles).
   **Build:** Box and balls. Size: S.
   **Reuse:** mechanics engine
   **Care:** None.

7. **Name:** The Moon's Slow Goodbye
   **Kind:** WALK
   **Shows:** The Earth with tidal bulges and the Moon moving away slowly.
   **Child can:** Slide millions of years.
   **Teaches:** Tidal friction slows the Earth (L3).
   **Build:** Orbit, bulge. Size: M.
   **Reuse:** orbit engine, Earth globe
   **Care:** The Moon moves a few centimetres a year; show it and not the lengths.

8. **Name:** A Boot Made for Grip
   **Kind:** VIEW
   **Shows:** A grip boot.
   **Child can:** Rotate.
   **Teaches:** Tread (L3 Ghat Shoe).
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A boot made for grip
   **Care:** None.

9. **Name:** A Car Wheel and Its Brake
   **Kind:** VIEW
   **Shows:** A wheel and brake.
   **Child can:** Rotate.
   **Teaches:** Useful friction (L5).
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A car wheel and its brake
   **Care:** None.

---

### forces.how-toys-work — How toys work
**Verdict:** ★★ Spin and rolling are things to feel; the bottle race and the diver toy hide what is inside.

1. **Name:** Round Things Roll
   **Kind:** SIM
   **Shows:** A bottle, a cup, a ball and a book on a slope.
   **Child can:** Release; see which roll straight, curve or slide.
   **Teaches:** Shape steers a rolling thing (L1 slope test).
   **Build:** Several shapes with cone rolling. Size: S.
   **Reuse:** mechanics engine
   **Care:** None.

2. **Name:** The Spinning Top
   **Kind:** SIM
   **Shows:** A top with a spin slider that stands only while it spins; a gyroscope tab.
   **Child can:** Spin; watch it wobble and fall.
   **Teaches:** A top stands only while it spins (L1; L4 spinning keeps pointing).
   **Build:** Rigid body with spin. Size: M.
   **Reuse:** mechanics engine
   **Care:** Show friction slowing it.

3. **Name:** The Bottle Race
   **Kind:** SIM
   **Shows:** A sand bottle, a water bottle and an empty one rolling down a slope.
   **Child can:** Release; change fill.
   **Teaches:** What is inside decides how it rolls (L4 Bottle Race).
   **Build:** Moment of inertia options. Size: M.
   **Reuse:** mechanics engine
   **Care:** Water slosh is simplified.

4. **Name:** The Doll That Stands Back Up
   **Kind:** SIM
   **Shows:** A rounded doll with a movable weight.
   **Child can:** Move weight; tilt it.
   **Teaches:** Low centre of gravity (L4 Balance Point Hunt).
   **Build:** Rocker. Size: S.
   **Reuse:** mechanics engine
   **Care:** None.

5. **Name:** The Diver Toy
   **Kind:** SIM
   **Shows:** A bottle with a small diver; squeezing makes it sink.
   **Child can:** Squeeze; watch the air bubble shrink.
   **Teaches:** Sink and float depend on density (L4).
   **Build:** Bottle, bubble. Size: S.
   **Reuse:** fluid engine
   **Care:** None.

6. **Name:** Wind-Up and Let Go
   **Kind:** SIM
   **Shows:** A button spinner, yo-yo and pull-back car storing a twist.
   **Child can:** Wind more; release.
   **Teaches:** Stored push comes back as movement (L1, L4).
   **Build:** Spring model. Size: S.
   **Reuse:** mechanics engine
   **Care:** Stored energy runs down by friction.

---

### forces.measuring-forces — Measuring forces
**Verdict:** ★★ A forcemeter, a bending scale and the weight on other worlds benefit from a 3D view.

1. **Name:** Read It Right
   **Kind:** SIM
   **Shows:** A forcemeter with a hanging weight, viewed from different heights.
   **Child can:** Move the eye; read the scale; check zero; pull steadily.
   **Teaches:** Eye-level reading and zero error (L3 Read It Right).
   **Build:** Spring scale, camera parallax. Size: S.
   **Reuse:** mechanics engine
   **Care:** None.

2. **Name:** Your Tiffin on the Moon
   **Kind:** SIM
   **Shows:** A tiffin on a spring scale and a two-pan balance on Earth, Moon and Mars.
   **Child can:** Choose world; see readings.
   **Teaches:** Weight changes, mass does not (L3).
   **Build:** Scale and balance. Size: S.
   **Reuse:** orbit engine
   **Care:** Say masses are equal.

3. **Name:** Inside a Digital Scale
   **Kind:** VIEW
   **Shows:** A bending metal beam with sensors.
   **Child can:** Add weight; see bending.
   **Teaches:** Bending becomes a number (L4).
   **Build:** Beam. Size: S.
   **Reuse:** mechanics engine
   **Care:** Bend exaggerated; say it.

4. **Name:** The Earth and the Moon
   **Kind:** VIEW
   **Shows:** Models of the Earth and the Moon.
   **Child can:** Rotate.
   **Teaches:** Context for weight on other worlds.
   **Build:** Use existing models. Size: S.
   **Reuse:** existing model: The Earth, existing model: The Moon
   **Care:** Show size and distance cannot both fit one picture.

---

### forces.normal-force — The normal force
**Verdict:** ★★ The dip of a hard table and equal pairs are invisible things.

1. **Name:** The Table Dips
   **Kind:** SIM
   **Shows:** A book on a table with an exaggerated dip and atom springs.
   **Child can:** Add books; see dip and push grow; add until it breaks.
   **Teaches:** A table pushes because it bends (L4 Bending Card).
   **Build:** Plate bending, atom view. Size: M.
   **Reuse:** mechanics engine, particle box
   **Care:** Real dip is tiny.

2. **Name:** Pairs of Pushes
   **Kind:** SIM
   **Shows:** Child on a towel pushing a wall; jump; swimmer; balloon rocket.
   **Child can:** Push; see equal arrows on different things.
   **Teaches:** Every push comes with a push back; they never cancel (L4 Sliding Seat).
   **Build:** Scenes with two bodies. Size: M.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** The table's push and Earth's pull are not a pair.

3. **Name:** The Tilting Scale
   **Kind:** SIM
   **Shows:** A packet on a tilting tray with a scale.
   **Child can:** Tilt; see normal force shrink.
   **Teaches:** On a slope the normal force is smaller (L5).
   **Build:** Tray, scale. Size: S.
   **Reuse:** mechanics engine, force-arrow board
   **Care:** None.

4. **Name:** The Scale in a Lift
   **Kind:** SIM
   **Shows:** A person on a scale in a lift speeding up and down.
   **Child can:** Move the lift; see reading.
   **Teaches:** The normal force can be larger or smaller than weight (L4, L5).
   **Build:** Lift. Size: S.
   **Reuse:** mechanics engine
   **Care:** Scale reads normal force, not weight.

---

### forces.push-and-pull — Pushes and pulls
**Verdict:** ★★ Forces cannot be seen; but most of this is hands-on.

1. **Name:** Push the Box
   **Kind:** SIM
   **Shows:** A box and a toy train.
   **Child can:** Push a little or a lot; add load; add wagons.
   **Teaches:** A bigger push goes further; heavy needs more (L1).
   **Build:** Box, train. Size: S.
   **Reuse:** mechanics engine
   **Care:** Say that it stops by friction.

2. **Name:** Balloon Rocket and Space Push
   **Kind:** SIM
   **Shows:** A balloon rocket on a string and an astronaut who throws a bag.
   **Child can:** Release air; throw a bag.
   **Teaches:** Push gets a push back (L3).
   **Build:** Thrust, recoil. Size: M.
   **Reuse:** mechanics engine
   **Care:** Rockets push on their own gas.

3. **Name:** A Magnet's Invisible Pull
   **Kind:** VIEW
   **Shows:** A magnet pulling.
   **Child can:** Rotate.
   **Teaches:** Forces at a distance (L3).
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A magnet and its invisible pull
   **Care:** None.

---

### forces.simple-machines — Simple machines
**Verdict:** ★★★ Levers, pulleys and gears are best learned by moving them.

1. **Name:** Lever Balance
   **Kind:** SIM
   **Shows:** A ruler see-saw with coins, a movable fulcrum, and three classes.
   **Child can:** Drag coins and fulcrum; switch class; see weight times distance.
   **Teaches:** The lever rule (L3 Ruler Seesaw; L5).
   **Build:** Beam, numbers. Size: M.
   **Reuse:** mechanics engine
   **Care:** The class depends on arrangement.

2. **Name:** Ramp, Wedge and Screw
   **Kind:** SIM
   **Shows:** A ramp with a heavy load, a wedge splitting a log, a screw unwinding.
   **Child can:** Change length; see push and distance; unwrap a screw.
   **Teaches:** A longer slope needs a smaller push (L3, L4).
   **Build:** Several meshes. Size: M.
   **Reuse:** mechanics engine
   **Care:** Friction.

3. **Name:** Count the Ropes
   **Kind:** SIM
   **Shows:** Pulley systems.
   **Child can:** Add pulleys; see pull and distance.
   **Teaches:** Force traded for distance (L4).
   **Build:** Ropes. Size: M.
   **Reuse:** mechanics engine
   **Care:** Friction.

4. **Name:** Gears and Bicycle Gears
   **Kind:** SIM
   **Shows:** Meshing gears and a bicycle.
   **Child can:** Pick teeth; turn pedals.
   **Teaches:** Gear ratio (L4).
   **Build:** Gears. Size: M.
   **Reuse:** mechanics engine
   **Care:** None.

5. **Name:** The Well Winch
   **Kind:** SIM
   **Shows:** A well, a bucket and a winch.
   **Child can:** Change crank length.
   **Teaches:** Wheel and axle (L3 Well Winch).
   **Build:** Winch. Size: S.
   **Reuse:** mechanics engine
   **Care:** None.

6. **Name:** Levers in Your Body
   **Kind:** VIEW
   **Shows:** An arm and a leg with bones, muscles and fulcrum.
   **Child can:** Bend; see lever class.
   **Teaches:** Body levers (L3, L5).
   **Build:** Arm model. Size: M.
   **Reuse:** body viewer
   **Care:** Muscle pulls only.

7. **Name:** Earth and Moon on a See-saw
   **Kind:** WALK
   **Shows:** The Earth and the Moon turning about a shared point.
   **Child can:** Change masses.
   **Teaches:** Shared balance point (L3).
   **Build:** Two bodies. Size: S.
   **Reuse:** orbit engine
   **Care:** The point is inside the Earth.

8. **Name:** A See-Saw Is a Lever
   **Kind:** VIEW
   **Shows:** A see-saw.
   **Child can:** Rotate.
   **Teaches:** A see-saw as lever.
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A see-saw is a lever
   **Care:** None.

---

### forces.stretching-springs — Stretching and springs
**Verdict:** ★★★ Pull and stretch and atom springs are better seen in motion.

1. **Name:** Coin by Coin
   **Kind:** SIM
   **Shows:** A spring or band and coins.
   **Child can:** Add coins; see graph; pass limit; swap band.
   **Teaches:** Hooke's law (L3, L5).
   **Build:** Spring, graph. Size: M.
   **Reuse:** mechanics engine
   **Care:** Rubber does not follow it.

2. **Name:** In a Row, Side by Side
   **Kind:** SIM
   **Shows:** Two springs in series and parallel.
   **Child can:** Switch; load.
   **Teaches:** Stiffness (L4, L5).
   **Build:** Springs. Size: S.
   **Reuse:** mechanics engine
   **Care:** None.

3. **Name:** The Favourite Beat
   **Kind:** SIM
   **Shows:** A spring with a mass shaken by a hand.
   **Child can:** Change load, shake rate.
   **Teaches:** Bounce time; resonance (L4).
   **Build:** Driven oscillator. Size: M.
   **Reuse:** mechanics engine, wave/field engine
   **Care:** Damping.

4. **Name:** Atoms on Springs
   **Kind:** SIM
   **Shows:** A solid zoomed to atoms joined by springs.
   **Child can:** Pull; zoom.
   **Teaches:** A solid is springs (L3).
   **Build:** Lattice. Size: M.
   **Reuse:** particle box
   **Care:** Bonds are not springs.

5. **Name:** A Coil Spring
   **Kind:** VIEW
   **Shows:** A coil spring.
   **Child can:** Rotate.
   **Teaches:** Shape.
   **Build:** Use existing model. Size: S.
   **Reuse:** existing model: A coil spring
   **Care:** None.

---

### frontiers.gene-editing — Gene editing
**Verdict:** ★★ Searching a very long DNA strand for one place and cut-and-repair are things a child can watch step by step.

1. **Name:** The Guide Race
   **Kind:** SIM
   **Shows:** A long strand of DNA letters with a Cas9 tool carrying a short guide. The tool slides along and sticks where its guide matches.
   **Child can:** Set the guide length (4, 8, 12, 20 letters); press search; see how many places match.
   **Teaches:** A guide of about 20 letters finds one exact place among billions (L4 Guide Length Test; challenge The shortest unique guide).
   **Build:** Strand strip, random letters, match counter, sliding tool. Size: M.
   **Reuse:** DNA viewer
   **Care:** A short guide matches many places, so say "off-target" on screen. Real tools sometimes cut the wrong place too.

2. **Name:** Cut and Repair
   **Kind:** WALK
   **Shows:** DNA is cut at a chosen place. The cell's own repair team joins the ends, sometimes with a small mistake or with a supplied template.
   **Child can:** Step through; pick "leave to the cell" or "give a template"; see the three sizes of edit.
   **Teaches:** The editor cuts; the cell's repair writes the change (L5 outcomes).
   **Build:** DNA strand animation, repair choices. Size: M.
   **Reuse:** DNA viewer, molecule viewer
   **Care:** Do not say the tool "writes" the DNA. Show the repair, and say a one-letter edit can look like a chance change.

3. **Name:** The Wilt Field
   **Kind:** SIM
   **Shows:** An 8 by 8 banana field planted with one kind or six kinds. A wilt spreads each season.
   **Child can:** Plant one kind or six; run seasons; see how many survive.
   **Teaches:** A field of clones is at risk together (L5 Wilt Field, banana challenge). Also L4 variety and risk.
   **Build:** Grid, spread rule. Size: S.
   **Reuse:** population engine
   **Care:** Spread rule is made up; say so.

4. **Name:** Making a Clone
   **Kind:** WALK
   **Shows:** A nucleus is moved from a body cell into an egg cell with its own nucleus removed, then an embryo grows.
   **Child can:** Step through; compare the clone with the original.
   **Teaches:** A clone has the same DNA but is not an exact copy (L5 Dolly, Two clones, two coats).
   **Build:** Cell steps, animals. Size: M.
   **Reuse:** cell viewer
   **Care:** The egg also carries mitochondrial DNA. Success rate is low; say so.

5. **Name:** Changes Pile Up
   **Kind:** SIM
   **Shows:** A drawing copied again and again, each copy with small random changes.
   **Child can:** Copy many times; set mistake rate.
   **Teaches:** Changes happen by themselves in every generation (L4 Copying Chain).
   **Build:** Pixel strip with random changes. Size: S.
   **Reuse:** population engine
   **Care:** Most changes do nothing; show that.

---

### frontiers.human-enhancement — Human enhancement
**Verdict:** ★ The question of fixing and boosting is about people and choice; one body scene helps.

1. **Name:** A Pacemaker Keeps Time
   **Kind:** SIM
   **Shows:** A heart cut open with the natural pacemaker patch, and a small device that sends a pulse if the beat slows.
   **Child can:** Slow the natural beat; switch the device on; see the beat steady.
   **Teaches:** How a pacemaker keeps a heart in time (L5 outcome).
   **Build:** Heart mesh, pulse animation. Size: M.
   **Reuse:** body viewer
   **Care:** Real heart electrics are more complex; say it is a simple picture. Many people who use helpers are the experts; add a line from the person's view.

---

### frontiers.life-as-a-system — Life as a system
**Verdict:** ★★ Loops with delay, networks with hubs and folding chains are things to try and see.

1. **Name:** The Late News
   **Kind:** SIM
   **Shows:** A tank or a body-sugar meter with a rule that corrects itself, with the correction arriving late.
   **Child can:** Set the delay; set the strength; watch it settle or swing.
   **Teaches:** A delay in a balancing loop causes swings (L5 Late News Test).
   **Build:** Simple loop, graph, 3D tank. Size: S.
   **Reuse:** mechanics engine
   **Care:** The body's real loops have many parts.

2. **Name:** Take Away a Dot
   **Kind:** SIM
   **Shows:** A 3D network of dots and lines with a few big hubs.
   **Child can:** Remove random dots or the biggest hub; see the network break.
   **Teaches:** A network with hubs survives random loss and is hurt by the loss of a hub (L5).
   **Build:** Graph layout, connection test. Size: M.
   **Reuse:** none (new)
   **Care:** Not all living networks have hubs of this kind; say it is one view.

3. **Name:** Fold the Chain
   **Kind:** SIM
   **Shows:** A protein chain of beads that folds by pulls and pushes.
   **Child can:** Drag the chain; turn on attractions; see it settle.
   **Teaches:** A protein folds unaided into a working shape (L5 Fold the chain).
   **Build:** Bead chain, spring rules. Size: M.
   **Reuse:** molecule viewer
   **Care:** Real folding uses helpers and some proteins stay loose; say it.

---

### frontiers.medicine-of-tomorrow — Medicine of tomorrow
**Verdict:** ★★ The body's defence and treatments act inside cells, and a time slider helps.

1. **Name:** The Pass-the-Germ Village
   **Kind:** SIM
   **Shows:** A village of houses linked by paths; an illness spreads and some houses are protected.
   **Child can:** Set the share vaccinated; start an outbreak; see where it stops.
   **Teaches:** A vaccinated group shields others (L4 Pass-the-Germ Village).
   **Build:** Graph, spread. Size: M.
   **Reuse:** population engine
   **Care:** A model; say real illness spreads differently.

2. **Name:** The Body Remembers
   **Kind:** WALK
   **Shows:** A vaccine shows a germ piece, defence cells make memory cells, and the real germ is stopped fast.
   **Child can:** Slide time; give a vaccine or not.
   **Teaches:** A vaccine gives memory without the illness (L4).
   **Build:** Cells, animation. Size: M.
   **Reuse:** cell viewer
   **Care:** Cells are beings; no "it".

3. **Name:** A Virus Carries a Gene
   **Kind:** WALK
   **Shows:** An emptied virus carries a working gene into a cell and the cell reads it.
   **Child can:** Step.
   **Teaches:** Gene therapy (L5).
   **Build:** Virus mesh, cell. Size: M.
   **Reuse:** cell viewer, DNA viewer
   **Care:** Show that the first twenty years included setbacks.

4. **Name:** CAR-T Cells
   **Kind:** WALK
   **Shows:** T cells taken out, given a new gene, returned, and finding cancer cells.
   **Child can:** Step.
   **Teaches:** A person's own cells as a medicine (L5).
   **Build:** Cell animation. Size: M.
   **Reuse:** cell viewer
   **Care:** Costs and risk; say it.

5. **Name:** One Cell Stops Listening
   **Kind:** SIM
   **Shows:** A row of cells passing a stop signal; one stops listening and divides.
   **Child can:** Break one link; see growth.
   **Teaches:** Cancer is cells dividing without a signal (L5 Signal Line).
   **Build:** Cells, rule. Size: S.
   **Reuse:** cell viewer, population engine
   **Care:** Cancer cells are also the body's cells.

---

### frontiers.synthetic-life — Synthetic life
**Verdict:** ★★ DNA built from strips and a minimal cell are invisible and benefit from a model.

1. **Name:** Ten Strips, One Page
   **Kind:** SIM
   **Shows:** Short DNA strips with matching ends that join into a long genome.
   **Child can:** Drag strips; snap by overlap.
   **Teaches:** A genome from short pieces (L5 Ten Strips).
   **Build:** Strips and snap. Size: S.
   **Reuse:** DNA viewer
   **Care:** None.

2. **Name:** Move a Gene
   **Kind:** WALK
   **Shows:** A human insulin gene is put in a ring of DNA in a bacterium, which makes insulin.
   **Child can:** Step.
   **Teaches:** Job one, moving a gene (L5).
   **Build:** Ring, cell. Size: M.
   **Reuse:** cell viewer, DNA viewer
   **Care:** The bacterium is a being.

3. **Name:** Fewest Genes
   **Kind:** SIM
   **Shows:** A cell with 473 genes; remove genes and see if it lives.
   **Child can:** Remove genes.
   **Teaches:** The cut-down cell (L5).
   **Build:** Gene list, rule. Size: S.
   **Reuse:** cell viewer
   **Care:** Many genes' jobs are unknown.

4. **Name:** The Living Factory
   **Kind:** VIEW
   **Shows:** A fermenter tank with yeast making a medicine.
   **Child can:** Rotate; zoom.
   **Teaches:** Living factories (L5).
   **Build:** Tank cutaway. Size: M.
   **Reuse:** cell viewer
   **Care:** Say the yeast are living beings.

---

## Batch summary

### 1. Counts

| Item | Count |
|---|---|
| Topics in batch | 38 |
| Rated ★★★ | 10 |
| Rated ★★ | 20 |
| Rated ★ | 3 |
| Rated NONE | 5 |
| Total scenes (includes 11 that reuse an existing Sketchfab model) | 151 |
| By kind: SIM / VIEW / WALK | 93 / 33 / 25 |
| By size: S / M / L | 62 / 83 / 6 |

### 2. Shared pieces named in Reuse (number of scenes in this batch that use each)

| Shared piece | Scenes |
|---|---|
| mechanics engine | 45 |
| force-arrow board | 21 |
| population engine | 17 |
| particle box | 14 |
| fluid engine | 12 |
| cell viewer | 12 |
| DNA viewer | 10 |
| wave/field engine | 8 |
| molecule viewer | 8 |
| body viewer | 8 |
| Earth globe | 8 |
| orbit engine | 5 |
| plant viewer | 5 |
| strata stack | 5 |
| scale zoom | 3 |
| heat-flow grid | 2 |
| deep-time rope | 1 |
| existing Sketchfab model (11 scenes: digestion, cow, tomato plant, paper plane, eagle, boot, wheel and brake, Earth, Moon, magnet, see-saw, coil spring;) | 11 |
| none (new, one-off) | 5 |

Notes: the mechanics engine is the biggest shared piece, so build it first (forces, toys, machines, springs, friction). The deep-time rope is counted here once, but the same rope serves the earth-history topics in other batches. Pieces used by only one or two scenes here (heat-flow grid, deep-time rope, scale zoom) may be shared with other batches.

### 3. Topics hard to judge

- **frontiers.human-enhancement:** its questions are about fairness, choice and who is the expert on a helper. Only one body scene (pacemaker) fits, and it is rated ★ at best.
- **food.is-my-food-pure, food.junk-food:** judged NONE. The tests are kitchen tests on powders and milk, and a sugar heap could be a small 3D pile, but a flat bar chart does the same. Open to review.
- **frontiers.synthetic-life, frontiers.medicine-of-tomorrow:** the digests give only the first part of each concept list, so a few later concepts (for example DNA storage, biosensors, trial design) could have been missed.
- **forces.four-forces, forces.fields (L5):** very abstract. The scenes are pictures of models (arrows, shells, inside a nucleus), and the screen must say so; their value for ages 9 and 10 should be tested before building.
- **forces.flight:** how a wing makes lift has competing explanations. The wing scene must follow what is agreed and not the equal-transit-time story. Check the build against an aerodynamics source.
- Several digests are cut at the end of the concept list, so extra scenes may exist in the full lessons.
