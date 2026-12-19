# Batch 08: 3D scenes needed (31 topics)

Shared pieces (named the same way every time): orbit engine, Earth globe, sky dome, scale-walk engine, particle box, wave/field engine, cell viewer, plant viewer, molecule viewer, body viewer, mechanics engine, cutaway viewer, plate engine, light-and-shadow rig, time-slider engine.

Where the same scene is needed by two topics, it is listed in both, marked "same build as ..." so it is built once.

---

### planet-earth.structure-of-earth — Inside the Earth (L4, L5)
**Verdict:** ★★★ The inside of the Earth cannot be visited, so a cut-open, touchable model plus earthquake waves crossing it is the only honest way to show how we know.

1. **Name:** Cut-open Earth
 - **Kind:** VIEW
 - **Shows:** A globe with a wedge removed: crust (thin, two kinds), mantle, liquid outer core, solid inner core, at true thickness.
 - **Child can:** Drag to turn; tap a layer to see its name, thickness, state and temperature; slider "dig down" moves a drill to 12 km and stops, with the rest of the way still to go; toggle "to scale" strip of the thin crust.
 - **Teaches:** Layers and thickness (L4 outcome "name the layers and say how thick each is"; why nobody can drill to the centre). L4 and L5; L5 adds the plate shell (lithosphere) over flowing mantle.
 - **Build:** Layered spheres with a cut wedge, labels, drill marker. **Size: S**
 - **Reuse:** cutaway viewer
 - **Care:** The crust must look as thin as it is (about 1% of the radius). Colours are labels, not what the layers look like. The screen says "nobody has seen this; it is worked out from waves".

2. **Name:** Earthquake waves through the Earth
 - **Kind:** SIM
 - **Shows:** A cut-open Earth. An earthquake at the surface sends P waves (push) and S waves (wiggle) as moving rings and bent rays through the layers to seismographs placed round the globe.
 - **Child can:** Tap anywhere on the surface to set off a quake; switch P / S / both; drag seismograph stations; watch which stations get an S wave and which get none (the shadow zone), and the P wave bending at the core; toggle Lehmann's solid inner core to see the extra bend.
 - **Teaches:** "S waves vanish on the far side, so the outer core is liquid"; Inge Lehmann's inner core (L4 outcomes, L5 "what Inge Lehmann found in 1936"). L4 shows the simple picture with two wave colours; L5 adds travel-time graph and a three-layer-plus-inner-core quiz.
 - **Build:** Cutaway sphere, ray tracing through shells with refraction, station markers, simple seismogram strip. **Size: L**
 - **Reuse:** cutaway viewer, wave/field engine
 - **Care:** Waves curve because speed changes with depth; draw smooth bending, not straight lines and sharp reflections only. Say on screen that rays are simplified.

3. **Name:** The sea floor makes a magnetic tape
 - **Kind:** WALK
 - **Shows:** A mid-ocean ridge where hot rock rises, makes new sea floor and records the field direction in stripes on both sides; the floor slides away and sinks at a trench.
 - **Child can:** Time slider (millions of years); toggle magnetic stripes and rock ages by colour; tap a stripe for its age; play a field flip.
 - **Teaches:** Sea-floor spreading with two proofs (young floor, magnetic stripes) (L5 outcomes); plates move at fingernail speed, so millions of years add up (L5 activity "India's journey on a strip").
 - **Build:** Two-sided ridge model with scrolling striped strip, subduction curve, time slider. **Size: M**
 - **Reuse:** plate engine, time-slider engine
 - **Care:** Stripes record the Earth's field flipping, not "north and south painted on the floor". Time-lapse must be labelled as sped up about a billion times.

4. **Name:** Squeeze and stretch the plates
 - **Kind:** SIM
 - **Shows:** A block of layered crust on soft mantle. The child pulls or pushes the ends.
 - **Child can:** Drag the plates apart (rift, new floor), together (ocean-continent: sinks; continent-continent: crumples up like the Himalaya), or past each other (transform fault); speed slider in cm per year.
 - **Teaches:** The three ways plates meet; the Squeeze and Stretch dough test (L5); mantle that is solid and still flows (L4). Both levels.
 - **Build:** Soft-body or layered mesh deformation, three modes, speed slider. **Size: M**
 - **Reuse:** plate engine, mechanics engine
 - **Care:** Plates ride the whole outer shell; do not show them floating on liquid. Say that real motion is about 5 cm a year, far slower than the lesson speed.

---

### planet-earth.volcanoes-and-earthquakes — Volcanoes and earthquakes (L4, L5)
**Verdict:** ★★★ Stick-slip, shaking buildings and rising magma happen too deep, too fast or too slowly to see; 3D with cause and effect teaches them.

1. **Name:** The sticking fault
 - **Kind:** SIM
 - **Shows:** Two blocks of ground on a fault, pulled by a slow drive (the rubber band). The fault sticks, strain builds as bending, then it slips and sends waves out.
 - **Child can:** Set pulling speed and how rough (sticky) the fault is; watch a strain meter; tap "slip" counts; see focus (underground) and epicentre (above), and rings spreading.
 - **Teaches:** "Stick, stretch and slip" and the Sticking Box (L4); you can know it will jump, not when; many small, few large (L5 pattern). Focus vs epicentre named in 3D.
 - **Build:** Two-block friction model with spring, strain colour, wave rings, random jump timing, counter. **Size: M**
 - **Reuse:** mechanics engine, plate engine, wave/field engine
 - **Care:** The jumps must be irregular (not a timer), so the scene itself shows that prediction fails. Say "a model, real faults are far more complicated".

2. **Name:** Runny or sticky: why some volcanoes explode
 - **Kind:** SIM
 - **Shows:** A cut-open volcano with a magma chamber, vent and dissolved gas bubbles rising.
 - **Child can:** Slider for how sticky the magma is (runny to sticky) and gas amount; watch bubbles escape gently or get trapped, pressure build and burst.
 - **Teaches:** Runny vs sticky experiment (L4); gentle lava (Deccan Traps) vs explosions; L5 "waking volcano" signs (swelling ground, tiny quakes).
 - **Build:** Cross-section volcano, particle bubbles with viscosity, pressure gauge, optional ground tilt. **Size: M**
 - **Reuse:** cutaway viewer, particle box
 - **Care:** Stickiness depends on silica and temperature; do not call lava "liquid fire". Pressure model is simplified, and the screen says so.

3. **Name:** Ride the Indian plate
 - **Kind:** WALK
 - **Shows:** A globe with the Indian plate leaving Gondwana, racing north, flood of Deccan lava on the way, and meeting Asia as the Himalaya rise.
 - **Child can:** Time slider from about 14 crore years ago to today; tap events (Deccan Traps, Himalaya, Bhuj 2001, 2004 tsunami, Barren Island); toggle "where I live".
 - **Teaches:** India's own story (L4 outcome, game "Ride the Indian Plate"); plates move cm per year, yet far. L4 and L5.
 - **Build:** Globe with textured continents moved on a tabulated path, time slider, event pins. **Size: M**
 - **Reuse:** Earth globe, plate engine, time-slider engine
 - **Care:** Continent outlines for older times are reconstructions; mark "best estimate". India's speed was far faster then than today's 5 cm a year; say so.

4. **Name:** Dots that make lines
 - **Kind:** VIEW
 - **Shows:** A globe with real earthquake and volcano points (a stored list, not live) forming lines along plate edges, with exceptions such as Hawaii and the Deccan.
 - **Child can:** Toggle quakes / volcanoes / plate edges; filter by magnitude; tap a dot; spin to find places that break the rule.
 - **Teaches:** Most earthquakes and volcanoes lie in lines (L4 activity); India has many earthquakes and almost no volcanoes (L5); a "month of earthquakes".
 - **Build:** Globe, point cloud from a bundled data file, edge lines. **Size: M**
 - **Reuse:** Earth globe, plate engine
 - **Care:** Data is a fixed sample; the screen links to live maps instead of pretending to be live.

5. **Name:** Shake table: tall and short buildings
 - **Kind:** SIM
 - **Shows:** A row of towers of different heights on a shaking base; each sways at its own beat.
 - **Child can:** Set the shaking rhythm (slow to fast) and strength; pick building height; add a stiff wall or soft ground; watch the tower that matches the beat sway most.
 - **Teaches:** Resonance; "every building has its own beat", The Swaying Strings (L5); buildings, not shaking, cause most harm; building codes.
 - **Build:** Spring-mass towers, base shaker, amplitude colour. **Size: M**
 - **Reuse:** mechanics engine
 - **Care:** Real buildings are not simple springs; say it. Do not suggest short buildings are always safe.

6. **Name:** Liquid sand
 - **Kind:** SIM
 - **Shows:** A cut-away of wet sand with a small house on top; grains and water between them.
 - **Child can:** Shake the base; set how wet the sand is; watch grains lose contact, the house sink and water rise; drain and see it hold again.
 - **Teaches:** Liquefaction, The Sinking House (L5); soft ground shakes harder than rock; "solid is something sand does".
 - **Build:** Grain particles with contact force that drops with water pressure, house body. **Size: M**
 - **Reuse:** particle box, cutaway viewer
 - **Care:** Only loose, wet sand does this; dry sand and rock do not. Show a rock block for comparison.

7. **Name:** A tsunami crosses the sea
 - **Kind:** SIM
 - **Shows:** Sea floor lifting suddenly; a long low wave racing across the ocean, slowing and rising near the coast.
 - **Child can:** Set how much the floor lifts and its depth; watch wave speed vs depth; tap a coast to see arrival time; toggle "drop, cover, hold on" for shaking vs "go uphill" for long waves.
 - **Teaches:** A tsunami is made by the sea floor moving, not wind; 2004 Indian Ocean; INCOIS warning; NDMA steps (L4, L5).
 - **Build:** Height-field water grid with depth-dependent speed, coastline mesh. **Size: M**
 - **Reuse:** wave/field engine
 - **Care:** Wave height far out at sea is tiny; exaggerate vertical scale and label "stretched". The first sign may be the sea pulling back.

---

### plants.colours-of-fruit-and-flowers — Colours of fruit and flowers (L4)
**Verdict:** ★★ Seeing a flower the way a bee or bird does is hard to teach flat, but the pigment chemistry is better done with the real kitchen tests.

1. **Name:** Through a bee's eyes
 - **Kind:** SIM
 - **Shows:** A flower (sunflower, hibiscus, a red flower) seen four ways: person, bee (ultraviolet, no red), bird, moth at night.
 - **Child can:** Switch the viewer; turn the flower; show UV nectar-guide stripes.
 - **Teaches:** "A bee's flower is not our flower" (L4); flower colour advertises to a visitor; Bee, Bird, Moth or Wind game.
 - **Build:** Flower mesh with an extra UV texture, post-process colour filters. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** The animal filters are best guesses, not photographs of what the animal experiences. The screen says "an approximation".

2. **Name:** A mango turns yellow
 - **Kind:** WALK
 - **Shows:** A mango or banana ripening over days with green fading, yellow and orange showing, starch turning to sugar.
 - **Child can:** Time slider; toggle "hidden pigments" to see the yellow was there under the green; ethylene bag on/off.
 - **Teaches:** Chlorophyll hides carotenoids and breaks down as fruit ripens (L4 outcome on ripening).
 - **Build:** Fruit mesh with colour curves, small pigment inset. **Size: S**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Red and purple fruit are made new (anthocyanin), not uncovered; add a second fruit to show.

---

### plants.flower-parts-and-sexes — Flower parts and sexes (L5)
**Verdict:** ★★★ A flower's parts nest in rings and a pollen tube grows inside a hidden carpel; taking it apart in 3D teaches what a flat picture cannot.

1. **Name:** Take a flower apart
 - **Kind:** VIEW
 - **Shows:** A hibiscus-like flower that explodes into its four rings.
 - **Child can:** Drag the "explode" slider; turn; tap parts for names and jobs; cut a lengthwise section.
 - **Teaches:** Sepals, petals, stamens, carpel (L5 outcome 1); stigma, style, ovary, ovule.
 - **Build:** Use the existing model, add labels and section plane. **Size: S**
 - **Reuse:** existing model: Inside a flower
 - **Care:** Check the existing model shows a bisexual flower; the next scene covers one-sex flowers.

2. **Name:** Both parts or one?
 - **Kind:** VIEW
 - **Shows:** Hibiscus (both), pumpkin male and female flowers, papaya, coconut.
 - **Child can:** Switch flower; see which rings are present; tap "who has the ovary?".
 - **Teaches:** Bisexual vs unisexual flowers; why a pumpkin vine may open twenty flowers and no pumpkin (L5).
 - **Build:** Four flower variants from one parametric flower. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** Papaya has some plants with male flowers only; not "male plants and female plants" as people; use plain terms for plants.

3. **Name:** One pollen grain, one seed
 - **Kind:** WALK
 - **Shows:** Pollen lands on the stigma, grows a tube down the style to an ovule, a male cell joins the egg; the ovule becomes a seed and the ovary a fruit.
 - **Child can:** Time slider; "send more grains" to fill more ovules; toggle true scale (tube as 5 m of thread).
 - **Teaches:** Fertilisation, "one seed needs one grain" (L5 outcome 5; activity "A pollen tube to scale").
 - **Build:** Cut-away carpel, tube spline growing, ovule fill states. **Size: M**
 - **Reuse:** plant viewer, cell viewer, time-slider engine
 - **Care:** Say the tube grows toward chemical signals; do not draw it as a straight chute.

---

### plants.inside-plants — Inside a plant: cells, pores and pipes (L4, L5)
**Verdict:** ★★★ Cells, pores and pipes are far too small to see and water moves inside them; a zoomable 3D model with a water slider shows what a flat picture cannot.

1. **Name:** Inside a plant cell: firm or floppy
 - **Kind:** SIM
 - **Shows:** A cut-open plant cell with its stiff wall, thin membrane, big water-filled vacuole, nucleus and chloroplasts, beside an animal cell with no wall.
 - **Child can:** Water slider (full to dry): the vacuole swells and presses on the wall, or shrinks and the cell goes soft; tap any part for its name and job; switch to the animal cell; zoom out to a row of cells that makes a stem stand or droop.
 - **Teaches:** Cell parts, why a wall lets a plant stand without bones, and firm vs wilted (L4 outcomes; "Firm or floppy" potato strips). L4 only; labels are plain words, not Latin.
 - **Build:** Cut-away cell mesh, vacuole that scales, wall that bows, a row-of-cells view, labels. **Size: M**
 - **Reuse:** cell viewer
 - **Care:** Cut-away cells look empty; draw the jelly crowded. Chloroplasts as once-free bacteria is the accepted account, say "from evidence". Colour is a label, not real colour.

2. **Name:** The doors in a leaf's skin
 - **Kind:** SIM
 - **Shows:** Zoom from a leaf to its skin: jigsaw-shaped cells under a waxy coat, with stomata, each held by two guard cells.
 - **Child can:** Sliders for light and dryness; guard cells swell and bend open or go slack and close; vapour drifts out and carbon dioxide drifts in; a "grease the leaf" tool blocks the pores on one side.
 - **Teaches:** "A leaf cannot take in air without losing water" and where the pores are (L4; Four Leaves Test; "guard cell from a balloon"). Same scene is reused for water-transport L4 guard cells.
 - **Build:** Zoom camera path, guard cell pair that bends with pressure, vapour and gas particles. **Size: M**
 - **Reuse:** cell viewer, plant viewer, particle box
 - **Care:** Guard cells open by water pressure and wall shape, not muscle. Keep pores at true size against cells.

3. **Name:** Two sets of pipes
 - **Kind:** SIM
 - **Shows:** A cut stem showing xylem (dead, wide, water up) and phloem (living, narrow, sugar either way) in a ring (sunflower, carrot) or scattered (maize, bamboo).
 - **Child can:** Toggle each pipe; add red dye and watch it climb xylem; choose source (leaf) and sink (fruit or root) to see phloem flow turn; pick ring or scatter; pick root, stem or leaf stalk cross-section.
 - **Teaches:** Xylem vs phloem: what, which way, alive or not; source to sink; where pipes sit (L4 outcome 6, L5 outcomes 2-4; "Pipe Maps", "Colour in the pipes"). L4 shows two arrows; L5 adds sieve tubes, companion cells and the dye test.
 - **Build:** Stem tube meshes, flowing particles at two speeds, cross-section plane. **Size: M**
 - **Reuse:** plant viewer, particle box
 - **Care:** Phloem is much slower than xylem; show different speeds. What drives phloem is a leading explanation; say it.

4. **Name:** A trunk grows wider
 - **Kind:** WALK
 - **Shows:** A trunk slice with bark, phloem, cambium, wood and heartwood; one ring is added each growing season.
 - **Child can:** Year slider; rain-per-year slider so dry years make thin rings; cut a ring of bark all round and watch the tree starve; switch to a palm (no rings).
 - **Teaches:** Cambium, growth rings, girdling, reading rings (L5 outcomes 5-6; "Read a Tree's Diary"; L4 big question on dead wood). L5 only.
 - **Build:** Radial ring mesh grown by year, rain parameter, bark cut tool. **Size: M**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Tropical trees often have unclear rings; say rings can mislead, as the outcome requires.

---

### plants.new-plants-without-seeds — New plants without seeds (L5)
**Verdict:** ★★ Showing why a bud makes a piece grow and what grafting joins helps; most of this topic is a real windowsill test.

1. **Name:** Which piece grows?
 - **Kind:** SIM
 - **Shows:** A tray of pieces: stem with a node, stem without, potato with eyes, ginger, onion, carrot top, a Bryophyllum leaf, a bare mint piece.
 - **Child can:** Drag a piece into a jar of water or soil; time slider; see roots and shoots appear, or nothing; cut open to see the hidden bud.
 - **Teaches:** A piece needs a bud to become a plant; carrot top gives leaves only (L5 outcomes 2-3; "With a Bud, Without a Bud").
 - **Build:** Library of piece meshes and short growth animations. **Size: M**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** A cut can fail in real life too; add a "may rot" chance so it is not magic.

2. **Name:** Graft a tree
 - **Kind:** SIM
 - **Shows:** A rootstock and a scion with cut faces and a thin green cambium line.
 - **Child can:** Cut at an angle, line up cambium, tie; try a bad match or an unrelated plant and see it fail; time slider to join.
 - **Teaches:** Grafting puts a chosen branch on another's roots (L5 outcome 5), and why mango growers use grafts not stones.
 - **Build:** Two meshes with cut planes and an alignment test. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** Only related plants graft. A graft's fruit is a clone of the scion, the roots keep the other plant's genes.

3. **Name:** Kitchen pieces that wake
 - **Kind:** VIEW
 - **Shows:** Potato, ginger, onion, garlic and sweet potato cut open to show buds, eyes and storage.
 - **Child can:** Turn, cut, tap buds, time slider to sprouting.
 - **Teaches:** Underground stems and roots that store food and carry buds (L5 concepts).
 - **Build:** Cut-open meshes with sprout stages. **Size: S**
 - **Reuse:** plant viewer
 - **Care:** Potato is a stem, sweet potato a root; label each.

---

### plants.photosynthesis — Photosynthesis (L3, L4, L5)
**Verdict:** ★★★ Atoms moving in and out of a leaf, and a tree built mostly from air, cannot be seen; a leaf with controls shows cause and effect.

1. **Name:** Leaf kitchen
 - **Kind:** SIM
 - **Shows:** A leaf cut open: carbon dioxide and water enter as molecules, light falls on chloroplasts, sugar and oxygen leave.
 - **Child can:** Sliders for light, carbon dioxide, water and temperature; a live rate meter and a "what is holding it back" arrow; night switch.
 - **Teaches:** What goes in and out (L3 outcome 1; game "Leaf Kitchen"); limiting factors (L4 outcome 5); L5 adds photon packets and chlorophyll's job.
 - **Build:** Leaf cutaway, molecule sprites, rate model, limiting-factor graph. **Size: M**
 - **Reuse:** plant viewer, molecule viewer, particle box
 - **Care:** Oxygen comes from the water, sugar's carbon from CO2; do not show it as one swap. Say the rate model is simplified.

2. **Name:** A tree built of air
 - **Kind:** WALK
 - **Shows:** Van Helmont's willow in a pot on a scale: the tree gets heavy, the soil hardly lighter; carbon atoms stream in from the air.
 - **Child can:** Years slider; toggle weights and atom stream; toggle water.
 - **Teaches:** "A tree is built mostly out of air" (L3 outcome 4; "Where Did the Giant Come From?").
 - **Build:** Growing tree mesh, balance, atom stream. **Size: M**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Water adds mass too; do not say "only air". Show both.

3. **Name:** Inside a chloroplast
 - **Kind:** VIEW
 - **Shows:** A chloroplast and a whole cell full of them.
 - **Child can:** Turn, zoom, label.
 - **Teaches:** Where photosynthesis happens (L3-L5).
 - **Build:** Existing models, add labels. **Size: S**
 - **Reuse:** existing model: Inside a chloroplast; existing model: A plant cell with its chloroplasts
 - **Care:** Check both existing models for accuracy and credit before use.

4. **Name:** The pond's day
 - **Kind:** SIM
 - **Shows:** A pond with plants, algae and fish, and an oxygen graph through 24 hours.
 - **Child can:** Time of day, cloud, water temperature, add plants or algae; see oxygen dip just before dawn and fish gasp; run six days as in "Dawn Patrol".
 - **Teaches:** Plants respire as well as photosynthesise; compensation point; warm water holds less gas (L4 outcomes 1, 3).
 - **Build:** Pond cutaway, oxygen model and graph, fish states. **Size: M**
 - **Reuse:** plant viewer, particle box, time-slider engine
 - **Care:** The dip is not plants failing. Numbers are illustrative.

5. **Name:** Starch by day and night
 - **Kind:** WALK
 - **Shows:** A leaf building starch grains in sun and spending them at night, with an iodine-test view and a variegated leaf.
 - **Child can:** Clock slider; iodine toggle; cover part of the leaf; swap to variegated leaf.
 - **Teaches:** Dawn and dusk leaf test, white patch, "starch made only where there is chlorophyll" (L5 experiments).
 - **Build:** Leaf and chloroplast with starch counters. **Size: S**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Say which steps of the real test (boil, alcohol, rinse, iodine) the scene skips.

6. **Name:** Doors open at night
 - **Kind:** WALK
 - **Shows:** Rice, sugarcane and pineapple or cactus leaves with stomata open or shut across 24 hours.
 - **Child can:** Switch plant; time slider; heat slider.
 - **Teaches:** C4 pump and CAM night opening (L4 outcome 6).
 - **Build:** Three leaf variants with stomata states. **Size: S**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Simplified; say there are other ways.

7. **Name:** A carbon atom's trip
 - **Kind:** WALK
 - **Shows:** One carbon atom through air, leaf, mango, a person, a breath, soil, an old forest, coal.
 - **Child can:** Step along; choose a branch (eaten, burnt, buried).
 - **Teaches:** Carbon cycle; coal and oil as old sunlight (L4 concepts; L3 "breath a tree eats").
 - **Build:** Path animation with molecule models. **Size: M**
 - **Reuse:** molecule viewer, time-slider engine
 - **Care:** Atoms are reused, not "owned"; the screen says atoms are not marked.

---

### plants.plant-parts — Plant parts (L1, L2, L3)
**Verdict:** ★★ Turning a whole plant and cutting open vegetables helps young children, but real kitchen plants do most of the work.

1. **Name:** Meet a whole plant
 - **Kind:** VIEW
 - **Shows:** A whole plant with roots, stem, leaves, flower, fruit and seed.
 - **Child can:** Tap each part for its one job; turn; peel soil away.
 - **Teaches:** Six parts, one job each (L1 outcomes 1-2; "Six Parts, One Plant").
 - **Build:** Existing model with tap labels; add a root system if missing. **Size: S**
 - **Reuse:** existing model: A tomato plant
 - **Care:** Roots are half the plant but hidden; show them.

2. **Name:** Root or stem? Vegetable detectives
 - **Kind:** VIEW
 - **Shows:** Potato, ginger, carrot, onion, radish cut open.
 - **Child can:** Cut, tap eyes, rings and buds; drop into a "root" or "stem" bin and get a clue.
 - **Teaches:** Tell roots from stems underground (L3 outcome 3; L2 "which part do we eat").
 - **Build:** Cut-open meshes, sort bins. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** Potato is a stem; sweet potato a root.

3. **Name:** Cactus, lotus, banyan
 - **Kind:** VIEW
 - **Shows:** Three plants with cutaways: stored water and spines; air channels in lotus stem; prop roots holding a branch.
 - **Child can:** Switch plant; cut; tap parts; see the roots.
 - **Teaches:** Same parts, different homes (L2 outcomes 4-5, L3 hard places).
 - **Build:** Three meshes with cutaways. **Size: M**
 - **Reuse:** plant viewer, cutaway viewer
 - **Care:** Lotus air runs through the stem; show the holes.

4. **Name:** Tendril twist
 - **Kind:** SIM
 - **Shows:** A tendril reaching for a stick and coiling with a double twist.
 - **Child can:** Move the stick; time slider; touch the tendril.
 - **Teaches:** How climbers climb; "tendril's double twist" (L3 concepts, "Tickle a Tendril").
 - **Build:** Spline coil, contact detection. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** Coiling is slow growth; speed is stretched.

5. **Name:** Leaves and light from above
 - **Kind:** SIM
 - **Shows:** Leaves around a stem seen from above, spirals and jigsaw patterns.
 - **Child can:** Add leaves, choose pattern, move the sun; see shade.
 - **Teaches:** Leaves arranged to share light (L3 "Look Down on a Plant"; challenge Leaf Tower).
 - **Build:** Leaf arrangement generator, shadow rig. **Size: S**
 - **Reuse:** plant viewer, light-and-shadow rig
 - **Care:** none

---

### plants.plant-senses — How plants sense and respond (L2, L4, L5)
**Verdict:** ★★★ Plants sense with slow growth and unseen signals; sped up and zoomed in, children can see how.

1. **Name:** The shoot turns to the window
 - **Kind:** SIM
 - **Shows:** Moong shoots by a window; growth hormone dots drift to the shady side, which grows faster.
 - **Child can:** Move the light; turn the cup; change light colour; cover the tip; hide or show the dots.
 - **Teaches:** Phototropism: the tip senses, the lower part bends; blue light matters (L2 Window Test; L4 outcome 3).
 - **Build:** Shoot with unequal side growth, auxin dot overlay, light source. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** The shoot does not see; speed is stretched about a thousand times, say so.

2. **Name:** Roots down, shoots up
 - **Kind:** SIM
 - **Shows:** Seedlings in a pot you can tip or spin on a wheel; zoom into root cap cells with falling starch grains.
 - **Child can:** Rotate the pot; spin the wheel; zoom to a cell.
 - **Teaches:** Gravity sensing (L2 Root Box; L4 outcome 4).
 - **Build:** Seedling with rotation frame, cell zoom. **Size: M**
 - **Reuse:** plant viewer, cell viewer
 - **Care:** How falling grains start the signal is still being studied; say so.

3. **Name:** Touch-me-not folds
 - **Kind:** SIM
 - **Shows:** A leaf: a touch starts an electric signal along the stalk; water leaves joint cells; leaflets fold.
 - **Child can:** Touch; touch again and again (habituation); slow motion; toggle zoom to joint cells.
 - **Teaches:** Fast movement, signal and water (L2, L4; L5 Drop Test).
 - **Build:** Leaf with joints, signal pulse, cell zoom. **Size: M**
 - **Reuse:** plant viewer, cell viewer
 - **Care:** Whether plants feel is open; do not say they feel pain.

4. **Name:** Flytrap counts
 - **Kind:** SIM
 - **Shows:** A trap with trigger hairs; two touches close it.
 - **Child can:** Touch hairs; vary the gap between touches.
 - **Teaches:** A flytrap acts on the second touch (L4 outcome 5).
 - **Build:** Two-lobed trap animation. **Size: S**
 - **Reuse:** plant viewer
 - **Care:** "Counting" is a figure of speech; the scene says what is known.

5. **Name:** News through plants, air, soil and fungus
 - **Kind:** SIM
 - **Shows:** A caterpillar bites a maize leaf; a signal wave crosses the plant; smell reaches a neighbour and a wasp; fungus threads join tree roots.
 - **Child can:** Bite a leaf; blow wind; toggle fungus; switch the path.
 - **Teaches:** Three signal paths, mycorrhiza (L5 outcomes 2-3; "Under the Forest").
 - **Build:** Plants, smell plume, thread network. **Size: M**
 - **Reuse:** plant viewer, particle box
 - **Care:** Tree-to-tree food or warnings through fungus is debated; label it so.

6. **Name:** Bose's magnifier
 - **Kind:** SIM
 - **Shows:** A growing shoot with a lever that magnifies tiny growth into a visible pen trace.
 - **Child can:** Magnification slider; add warm, cold, touch; read the trace.
 - **Teaches:** J. C. Bose measured plant growth (L4 outcome 7; "Growth Magnifier").
 - **Build:** Shoot plus lever and graph. **Size: S**
 - **Reuse:** plant viewer, mechanics engine
 - **Care:** Credit Bose and the makers of his instruments.

---

### plants.plant-variety — Kinds of plants (L3, L4, L5)
**Verdict:** ★★ Sorting and spore-versus-seed tests gain from 3D, but much of this topic is a walk and a notebook.

1. **Name:** Five kinds of plant
 - **Kind:** VIEW
 - **Shows:** Tree, shrub, herb, climber and creeper side by side with stems cut open.
 - **Child can:** Tap the stem to feel "woody" or "soft"; cut open; sort a banana or bamboo.
 - **Teaches:** Sort plants by their stem; those that do not fit (L3 outcomes 1-2; "Five Kinds Bingo").
 - **Build:** Five meshes with section planes. **Size: M**
 - **Reuse:** plant viewer, existing model: A tree: one thick trunk
 - **Care:** A banana is a giant herb. Do not make five kinds look like final science.

2. **Name:** Shade under a tree
 - **Kind:** SIM
 - **Shows:** A street tree, sun path and ground colour showing temperature.
 - **Child can:** Time slider; remove leaves; add a wall.
 - **Teaches:** Shade cools; trees help (L3 Shade Detective, challenge Cool the Hot Wall).
 - **Build:** Tree mesh, sun path, heat colouring. **Size: S**
 - **Reuse:** light-and-shadow rig, plant viewer
 - **Care:** Temperatures are illustrative; the real test uses a thermometer.

3. **Name:** Spores or seeds: which fly farther?
 - **Kind:** SIM
 - **Shows:** A fan blowing dust-like spores, parachute seeds and winged seeds across a table.
 - **Child can:** Fan speed; choose type; count landing spots.
 - **Teaches:** A spore is one cell, a seed holds a baby plant and food (L5 Fan Test).
 - **Build:** Drag model for three particle types. **Size: M**
 - **Reuse:** mechanics engine, particle box
 - **Care:** Distance depends on setup; say the scene is a model, and the real fan test is the proof.

4. **Name:** Four plant groups up close
 - **Kind:** VIEW
 - **Shows:** A flowering plant, a pine cone, a fern with spore dots, and a moss with rhizoids.
 - **Child can:** Switch group; zoom to spores or seeds; open a cone.
 - **Teaches:** How each group makes new plants; why moss stays small (L5 outcomes 1, 4).
 - **Build:** Four models with close-ups. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** "Lower plants" is a debated phrase; avoid ranking.

5. **Name:** Glossopteris on Gondwana
 - **Kind:** VIEW
 - **Shows:** A globe with Glossopteris fossil sites; continents slide together.
 - **Child can:** Slide continents; tap fossil sites incl. India's coal.
 - **Teaches:** Coal from an old forest; continents moved (L5 "Coal from a Lost Forest").
 - **Build:** Globe overlay. **Size: S**
 - **Reuse:** Earth globe, plate engine
 - **Care:** Reconstruction is approximate; same time-line as India's journey scene.

---

### plants.plants-near-me — Plants near me (L1)
**Verdict:** ★ Young children learn best from real plants and real drops; one scene helps with the lotus leaf.

1. **Name:** Drops on leaves
 - **Kind:** SIM
 - **Shows:** Drops on a cabbage leaf, lotus leaf and cloth, with a close view of wax bumps.
 - **Child can:** Tilt each leaf; add dust and watch the drop wash it off; zoom to bumps.
 - **Teaches:** Waxy leaves push water off (L1 Rolling Drop Test; challenge "self-cleaning panel").
 - **Build:** Droplet physics with contact angle. **Size: S**
 - **Reuse:** particle box
 - **Care:** Name the lotus effect only after the child sees it.

2. **Name:** One banyan, many trunks
 - **Kind:** VIEW
 - **Shows:** A banyan with prop roots becoming trunks.
 - **Child can:** Turn; time slider.
 - **Teaches:** Banyan's many trunks (L1 concepts; big question one tree or many).
 - **Build:** Branching mesh with growth. **Size: S**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Leave the question open.

---

### plants.water-transport — How water climbs a plant (L3, L4)
**Verdict:** ★★★ Water climbing a tree, pulled by dry air, and osmosis cannot be seen; a zoomed model shows each step.

1. **Name:** The drop's journey
 - **Kind:** WALK
 - **Shows:** A water drop enters a root hair, climbs xylem, reaches a leaf and leaves as vapour.
 - **Child can:** Follow; pause; zoom into xylem to see molecules holding hands.
 - **Teaches:** Path of water and cohesion (L3 outcomes 1, 3; game "Drop's Journey").
 - **Build:** Camera path, molecule chain. **Size: M**
 - **Reuse:** plant viewer, molecule viewer, time-slider engine
 - **Care:** The pull theory is the best explanation; show the old push or pump idea as history.

2. **Name:** Sun, shade and fan
 - **Kind:** SIM
 - **Shows:** Two branches in coloured water, leafy and bare.
 - **Child can:** Sun, wind, humidity; remove leaves.
 - **Teaches:** Transpiration pulls water; leafy stems drink more (L3 Leafy or Bare, Sweating Branch; L4 Fan, Still Air or Bag).
 - **Build:** Rate model with colour front. **Size: M**
 - **Reuse:** plant viewer, particle box
 - **Care:** Rates are illustrative.

3. **Name:** Salty soil: wet but thirsty
 - **Kind:** SIM
 - **Shows:** A root hair cell in soil water with a thin skin and water particles.
 - **Child can:** Salt slider; compare soil and cell; mangrove switch.
 - **Teaches:** Water moves toward the tighter grip; salty soil dries a plant (L4 outcomes 1-3).
 - **Build:** Particle model across a membrane. **Size: M**
 - **Reuse:** particle box, cell viewer
 - **Care:** Say "tighter grip", not "wants".

4. **Name:** Roots up close
 - **Kind:** VIEW
 - **Shows:** Roots of a corn plant and a money plant in a pot.
 - **Child can:** Turn, zoom.
 - **Teaches:** Where water enters (L3-L4).
 - **Build:** Existing models, labels. **Size: S**
 - **Reuse:** existing model: Roots of a corn plant; existing model: A money plant in a pot
 - **Care:** none

---

### plants.what-plants-need — What plants need (L1, L2, L3, L4)
**Verdict:** ★★ Real sprouts are the best teacher; 3D adds fast-forward and the hidden soil.

1. **Name:** Grow lab
 - **Kind:** SIM
 - **Shows:** Pots of methi or moong with a time slider.
 - **Child can:** Sliders for light, water, warmth, air, soil; watch leggy and pale, wilted, yellow or healthy.
 - **Teaches:** Needs, just-right range, "more is not always better" (L1 Three Plates; L3 Light, Water, Warmth tests). L1 uses two toggles; L3 adds numbers.
 - **Build:** Growth model with looks. **Size: M**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** A model; the real test is the kitchen test.

2. **Name:** Turning cup and maze box
 - **Kind:** SIM
 - **Shows:** Sprouts bend to a window; a shoot finds the way through a maze.
 - **Child can:** Turn the cup; move the light.
 - **Teaches:** Phototropism (L2).
 - **Build:** Bending shoots in a box. **Size: S**
 - **Reuse:** plant viewer
 - **Care:** Same build as plant-senses #1.

3. **Name:** Soil air
 - **Kind:** SIM
 - **Shows:** A soil cutaway with grains, air gaps and roots.
 - **Child can:** Water level; pack the soil; boiled water.
 - **Teaches:** Roots need air; waterlogging (L4 Soil Breath).
 - **Build:** Grain packing, roots. **Size: M**
 - **Reuse:** cutaway viewer, particle box
 - **Care:** none

4. **Name:** Root nodules and fungus
 - **Kind:** SIM
 - **Shows:** A bean root with nodules, bacteria and a fungus thread.
 - **Child can:** Switch beans and rice; fungus on or off.
 - **Teaches:** Nitrogen trade and crop rotation (L4).
 - **Build:** Root cutaway. **Size: M**
 - **Reuse:** plant viewer, cell viewer
 - **Care:** The "trade" framing simplifies; each partner also pays a cost.

5. **Name:** Liebig's barrel
 - **Kind:** SIM
 - **Shows:** A barrel with staves of different heights.
 - **Child can:** Raise one stave.
 - **Teaches:** The shortest plank sets the level (L3, L4).
 - **Build:** Barrel and water. **Size: S**
 - **Reuse:** particle box
 - **Care:** none

---

### seeds-and-life-cycles.plant-life-cycle — A plant's life cycle (L3, L4, L5)
**Verdict:** ★★★ Life cycles unfold over weeks to centuries; a time slider shows what a diary cannot.

1. **Name:** Seed to seed
 - **Kind:** WALK
 - **Shows:** Moong from seed to new seeds with named stages.
 - **Child can:** Slider; stage labels; switch annual, biennial, perennial.
 - **Teaches:** Stages in order (L3 outcome 1; L5 seven stages and lengths; "Stage Lengths").
 - **Build:** Growth stages. **Size: M**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Seven stages are a teaching frame; mark it.

2. **Name:** Flower to fruit
 - **Kind:** WALK
 - **Shows:** A flower, pollination, fruit swelling, leftover parts on the fruit.
 - **Child can:** Slider; cut open.
 - **Teaches:** A fruit grows from a flower (L3 outcome 2; "Inside the Fruit").
 - **Build:** Morph between meshes. **Size: M**
 - **Reuse:** plant viewer, existing model: Inside a flower
 - **Care:** none

3. **Name:** Ripe in a bag
 - **Kind:** SIM
 - **Shows:** A bag with a raw mango and a ripe banana; ethylene drifts.
 - **Child can:** Bag on or off; fridge; add banana.
 - **Teaches:** Ethylene (L4 outcome 1, "Ripe in a Bag").
 - **Build:** Gas plume, ripening colours. **Size: M**
 - **Reuse:** particle box, plant viewer
 - **Care:** Ethylene is also a plant hormone; do not suggest harm.

4. **Name:** A fern's two bodies
 - **Kind:** WALK
 - **Shows:** Spore, heart-shaped prothallus, young fern.
 - **Child can:** Slider; zoom.
 - **Teaches:** Fern cycle (L4 outcome 6).
 - **Build:** Stages. **Size: M**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** Which is the "real fern" is left open.

5. **Name:** The Bad Year Test
 - **Kind:** SIM
 - **Shows:** A field year after year; a die decides bad years.
 - **Child can:** Roll; choose annual or perennial; run 20 years.
 - **Teaches:** Trade-off in life styles (L5).
 - **Build:** Dice and seed counts. **Size: S**
 - **Reuse:** plant viewer
 - **Care:** A chance model; say it follows a rule on average.

---

### seeds-and-life-cycles.pollination — Pollination (L4, L5)
**Verdict:** ★★★ A flower fits its visitor and a pollen grain's journey is hidden; interactive 3D shows both.

1. **Name:** Read the flower
 - **Kind:** SIM
 - **Shows:** Flowers (hibiscus, brinjal, mahua, maize, fig) and visitors approaching.
 - **Child can:** Pick a visitor and see which flowers suit; guess the carrier from shape, colour, scent, time.
 - **Teaches:** Flower signs and carriers (L4 outcome 3; L5 "Wind or Visitor?").
 - **Build:** Library of flower and carrier meshes. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** Syndromes are not perfect; add exceptions.

2. **Name:** Buzz pollination
 - **Kind:** SIM
 - **Shows:** A brinjal flower with pores; a bee buzzes and pollen jumps out.
 - **Child can:** Buzz frequency slider; try a honeybee.
 - **Teaches:** Buzz pollination (L4 outcome 5; "salt-shaker flower").
 - **Build:** Flower and pollen particles. **Size: M**
 - **Reuse:** particle box, plant viewer
 - **Care:** Name the Indian bees.

3. **Name:** Be the bee
 - **Kind:** SIM
 - **Shows:** A hairy bee collecting pollen and carrying a load.
 - **Child can:** Fly bee; groom; touch stigma; compare a smooth body.
 - **Teaches:** How much pollen reaches another flower (L4 Tidy Bee Test; L5 "Be the bee").
 - **Build:** Bee mesh, sticking particles. **Size: M**
 - **Reuse:** particle box, plant viewer
 - **Care:** The bee works for itself; do not say it "helps".

4. **Name:** Fig and wasp
 - **Kind:** WALK
 - **Shows:** A cut fig with a wasp entering, laying eggs and leaving with pollen.
 - **Child can:** Slider.
 - **Teaches:** The fig and the fig wasp (L4 outcome 6).
 - **Build:** Cutaway fig. **Size: M**
 - **Reuse:** cutaway viewer, time-slider engine
 - **Care:** The question "one being or two" is left open.

5. **Name:** One grain per seed
 - **Kind:** SIM
 - **Shows:** A pod's ovules; pollen grains and tubes.
 - **Child can:** Grains slider; count seeds and empty places.
 - **Teaches:** Each seed needs a pollen grain (L5 Empty Places Test).
 - **Build:** Pod with ovules, tubes. **Size: M**
 - **Reuse:** plant viewer, cell viewer
 - **Care:** none

6. **Name:** Wind pollen catcher
 - **Kind:** SIM
 - **Shows:** Pollen blown across stigmas of different size.
 - **Child can:** Wind, stigma size and shape.
 - **Teaches:** Wind flowers (L5 Pollen Rain Test).
 - **Build:** Particles. **Size: S**
 - **Reuse:** particle box
 - **Care:** none

---

### seeds-and-life-cycles.seed-dispersal — Seed dispersal (L3, L4, L5)
**Verdict:** ★★★ Seeds fall, spin, float and hitchhike; flight and drag are what 3D physics shows.

1. **Name:** Wind seeds
 - **Kind:** SIM
 - **Shows:** Winged, spinning, parachute and ball seeds dropped in wind.
 - **Child can:** Shape, wind, drop height.
 - **Teaches:** Air resistance and flight time (L5 Fan Lane Test; L3 Slow Fallers).
 - **Build:** Drag model per shape. **Size: M**
 - **Reuse:** mechanics engine, particle box
 - **Care:** Drag is simplified.

2. **Name:** Seed shadow map
 - **Kind:** SIM
 - **Shows:** A top-down tree with seeds landing, then a seed-eater removing the thick patch.
 - **Child can:** Drop count, carriers on or off.
 - **Teaches:** Most land near, few go far, survivors far (L4, L5 Seed Shadow Test).
 - **Build:** Random scatter and survival. **Size: M**
 - **Reuse:** particle box
 - **Care:** Far is not always best; show a plant that keeps seeds close.

3. **Name:** Sea travel
 - **Kind:** SIM
 - **Shows:** Coconuts floating on ocean currents.
 - **Child can:** Release; salt water; float or sink.
 - **Teaches:** Water carriers (L3 Sink or Float; L5 Darwin's Jar).
 - **Build:** Ocean currents. **Size: M**
 - **Reuse:** Earth globe, particle box
 - **Care:** Humans also carried coconuts.

4. **Name:** Animals carry
 - **Kind:** WALK
 - **Shows:** Hornbill eats fruit, seeds in droppings; burrs on fur; ants with a food parcel.
 - **Child can:** Slider; choose animal.
 - **Teaches:** Animal dispersal (L3, L4 Seed Travellers).
 - **Build:** Scenes. **Size: M**
 - **Reuse:** time-slider engine
 - **Care:** Large seeds need large animals; link to loss of carriers.

5. **Name:** Pods that burst and curl
 - **Kind:** SIM
 - **Shows:** A dry pod twisting and throwing seeds.
 - **Child can:** Wet or dry.
 - **Teaches:** Movement without muscle (L4, L5 Curl Test).
 - **Build:** Bending strip. **Size: S**
 - **Reuse:** mechanics engine
 - **Care:** none

6. **Name:** Where did my dinner come from?
 - **Kind:** WALK
 - **Shows:** A globe with food plants travelling.
 - **Child can:** Pick a food; time slider.
 - **Teaches:** People as seed carriers (L5 outcome 7; chilli 500 years ago).
 - **Build:** Routes on a globe. **Size: M**
 - **Reuse:** Earth globe, time-slider engine
 - **Care:** Credit farmers who bred varieties.

---

### seeds-and-life-cycles.seeds-and-germination — Seeds and germination (L1, L3, L4, L5)
**Verdict:** ★★★ What happens inside a seed under soil is hidden; cutaways and fast-forward show it.

1. **Name:** Open a seed
 - **Kind:** VIEW
 - **Shows:** Bean and grain seeds opened.
 - **Child can:** Cut; tap parts; add iodine.
 - **Teaches:** Seed coat, baby plant, food store (L3 outcome 1; L4 Iodine on a Seed).
 - **Build:** Two meshes. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** none

2. **Name:** Root down, shoot up
 - **Kind:** WALK
 - **Shows:** A bean sprouting under the soil.
 - **Child can:** Slider.
 - **Teaches:** Root first (L1, L3).
 - **Build:** Existing model. **Size: S**
 - **Reuse:** existing model: A bean sprouting from the soil
 - **Care:** none

3. **Name:** The waking curve
 - **Kind:** SIM
 - **Shows:** Thirty seeds on a cloth waking at different times.
 - **Child can:** Water, warmth; count percentage.
 - **Teaches:** Germination percentage; seeds wake at different times (L4 outcomes 1-2).
 - **Build:** Random timers. **Size: M**
 - **Reuse:** plant viewer
 - **Care:** none

4. **Name:** How deep?
 - **Kind:** SIM
 - **Shows:** Tiny and big seeds at three depths.
 - **Child can:** Depth.
 - **Teaches:** Food store limit (L4 outcome 4).
 - **Build:** Soil cutaway. **Size: S**
 - **Reuse:** cutaway viewer, plant viewer
 - **Care:** none

5. **Name:** Two ways up
 - **Kind:** WALK
 - **Shows:** Seed leaves above or below ground.
 - **Child can:** Slider.
 - **Teaches:** Two ways a seedling comes up (L4 outcome 5).
 - **Build:** Two stage models. **Size: S**
 - **Reuse:** plant viewer, time-slider engine
 - **Care:** none

6. **Name:** Dry seed in the freezer
 - **Kind:** SIM
 - **Shows:** Seed cells with ice crystals.
 - **Child can:** Water amount; cold.
 - **Teaches:** Dry seeds survive freezing; the point of no return (L5).
 - **Build:** Cell view with ice. **Size: M**
 - **Reuse:** cell viewer
 - **Care:** none

---

### senses.five-senses — Our senses (L1, L3, L4)
**Verdict:** ★★ Sound inside the ear, nerve signals and bits of smell are invisible and benefit from a model; touch, taste and most tests are better done with real objects.

1. **Name:** Smell travels
 - **Kind:** SIM
 - **Shows:** An orange on a table, tiny scent bits drifting through the air toward a child's nose, with a nose cutaway showing them landing.
 - **Child can:** Move the child nearer or farther; add a draught or a fan; peel the orange for more scent; hold the nose.
 - **Teaches:** "When you smell a thing, a little of it is in your nose" (L1 Smell Steps; L3 flavour is mostly smell). L1 shows bits as dots; L3 adds the taste-with-nose-pinched view.
 - **Build:** Drifting particles with diffusion and wind, nose cutaway, orange mesh. **Size: S**
 - **Reuse:** particle box
 - **Care:** The bits are tiny pieces of the orange, not a magical "smell". Dots are drawn far bigger than real molecules; the screen says so.

2. **Name:** How hearing works
 - **Kind:** SIM
 - **Shows:** A sound wave moving air, hitting the eardrum, three tiny bones, the snail-shaped cochlea and hair cells sending a signal to the brain.
 - **Child can:** Pitch and loudness sliders; follow the wave inside; toggle hair cells to see which part moves for high and low notes.
 - **Teaches:** Path of hearing (L3 outcome 2, "Feel the Sound"). L3 only; L4 reuses it for how signals become pulses.
 - **Build:** Existing ear model, add animated wave and bone motion. **Size: M**
 - **Reuse:** existing model: A human ear, wave/field engine
 - **Care:** Move sizes are tiny in life; label "stretched so you can see". Hair cells do not regrow; say so gently.

3. **Name:** Where is the sound?
 - **Kind:** SIM
 - **Shows:** A head from above with a sound source that moves around it and waves reaching each ear.
 - **Child can:** Drag the source; cover one ear; slow time to see which ear hears first.
 - **Teaches:** Two ears find where a sound comes from (L3 "Point at the Sound").
 - **Build:** Head mesh, wave front, arrival-time bar. **Size: M**
 - **Reuse:** wave/field engine, body viewer
 - **Care:** The tiny time gap is a fraction of a millisecond; show it by slow motion and label it.

4. **Name:** Inside an eye
 - **Kind:** VIEW
 - **Shows:** A cut-open eye with lens, retina, rods and cones.
 - **Child can:** Turn; tap parts; switch to cone colours.
 - **Teaches:** Eyes detect light with rods and cones (L3 outcome 6; "The Blue Mango").
 - **Build:** Use the existing model, add labels. **Size: S**
 - **Reuse:** existing model: Inside an eye
 - **Care:** The image on the retina is upside down and the brain handles it; do not say the brain "flips" it as a trick.

5. **Name:** Fast wires, slow wires
 - **Kind:** SIM
 - **Shows:** A body with nerves to the foot and the hand; pulses race to the brain and back.
 - **Child can:** Stub the toe (two waves, fast then slow), drop a ruler, choose thick fast or thin slow nerves; see a stronger touch as more pulses a second.
 - **Teaches:** Signals take time; reaction time; pulses not bigger signals (L4 outcomes 1-3, Ruler Drop).
 - **Build:** Body outline, pulse particles along splines, brain delay. **Size: M**
 - **Reuse:** body viewer
 - **Care:** Speeds are slowed so the child can see them; label true values. Pain is made by the brain; do not place it "in the toe".

---

### senses.more-senses — More senses than five (L3, L4, L5)
**Verdict:** ★★★ Balance, heat flow and the electric, magnetic and heat senses of other animals are invisible; models are the only way to show them.

1. **Name:** Spinning and dizzy
 - **Kind:** SIM
 - **Shows:** The three canals of an inner ear with fluid, and a head that spins, then stops.
 - **Child can:** Spin the head; stop it and watch the fluid keep turning; tilt the head to move the ear crystals.
 - **Teaches:** Balance sense, dizziness, ear crystals (L3 outcomes 2, Dizzy Timer; L4).
 - **Build:** Ear canal mesh, fluid particles, crystal bodies. **Size: M**
 - **Reuse:** body viewer, particle box
 - **Care:** Canals are curled in three directions; keep them in the right planes. The room does not turn; the fluid does.

2. **Name:** Balance team
 - **Kind:** SIM
 - **Shows:** A standing figure on a floor or blanket with eyes, inner ears and feet each sending information.
 - **Child can:** Switch off eyes, soften the floor, spin the room; watch sway grow; add a fingertip touch.
 - **Teaches:** Balance is a team of three (L4 outcomes 1-2; "Fingertip Lighter than a Tomato").
 - **Build:** Inverted-pendulum figure with three input channels. **Size: M**
 - **Reuse:** body viewer, mechanics engine
 - **Care:** Taking one away raises sway but does not make a fall; show limits.

3. **Name:** The train beside you
 - **Kind:** SIM
 - **Shows:** Two trains at a station window; one begins to move.
 - **Child can:** Choose which train moves; toggle a view of the platform.
 - **Teaches:** Eyes and ears can disagree (L4 outcome 4; car sickness).
 - **Build:** Window view and two moving meshes. **Size: S**
 - **Reuse:** mechanics engine
 - **Care:** Neither sense is "wrong"; the brain is judging.

4. **Name:** The ice race
 - **Kind:** SIM
 - **Shows:** Ice on a steel plate and a wooden board; heat flows as moving atoms.
 - **Child can:** Pick material; set room temperature; see melt speed and the skin's "cold" signal.
 - **Teaches:** Steel feels colder but is not (L3 outcome 3).
 - **Build:** Atom lattice or particles with heat flow. **Size: M**
 - **Reuse:** particle box
 - **Care:** Say the skin senses heat leaving, not temperature.

5. **Name:** A shark's electric sense
 - **Kind:** SIM
 - **Shows:** A shark swimming over sand with a buried flatfish making a faint electric field with field lines.
 - **Child can:** Move the shark; hide or reveal the fish; switch a battery or a wire to test.
 - **Teaches:** Electric field and electroreception (L5 outcome 3).
 - **Build:** Dipole field lines, animal meshes. **Size: M**
 - **Reuse:** wave/field engine
 - **Care:** Fields are very faint and fade fast; the scene exaggerates and says so.

6. **Name:** A compass in a bird
 - **Kind:** SIM
 - **Shows:** The Earth with field lines and a migrating bird or turtle route.
 - **Child can:** Release the animal; shift the field; compare with a compass.
 - **Teaches:** Magnetoreception evidence (L5 outcome 4, "Where is north?").
 - **Build:** Dipole field on a globe, animal path. **Size: M**
 - **Reuse:** Earth globe, wave/field engine
 - **Care:** Nobody has found the sensor; the screen shows two guesses.

7. **Name:** Pit viper's heat eye
 - **Kind:** SIM
 - **Shows:** A warm mouse seen through a heat pit in the dark.
 - **Child can:** Cool the mouse with a cloak; move the snake.
 - **Teaches:** Infrared and heat pits (L4, L5).
 - **Build:** Thermal colour filter. **Size: S**
 - **Reuse:** wave/field engine
 - **Care:** Heat colours are made up; infrared has no colour we can see.

---

### senses.perception — Perception and illusions (L3, L4, L5)
**Verdict:** ★★ Most illusions are flat pictures that work best on paper; only a few depend on real depth, light and viewpoint.

1. **Name:** Bumps or dents
 - **Kind:** SIM
 - **Shows:** A surface with round bumps lit from one side.
 - **Child can:** Move the light to above or below; turn the surface upside down.
 - **Teaches:** The brain assumes light comes from above (L3 Bumps or Dents; L5 Dents and Bumps).
 - **Build:** Lit height-field mesh with a light handle. **Size: S**
 - **Reuse:** light-and-shadow rig
 - **Care:** The shape does not change; only the light.

2. **Name:** The room that tricks size
 - **Kind:** SIM
 - **Shows:** A skewed room (Ames room) with two people of equal height, and a forced perspective photo set.
 - **Child can:** Move the camera to the "one good spot" and away; swap people; hold-the-tank toy.
 - **Teaches:** The brain judges size from clues (L3 outcome 2; challenge "Hold the Water Tank").
 - **Build:** Skewed room mesh with fixed camera point. **Size: M**
 - **Reuse:** mechanics engine
 - **Care:** The trick only works from one point; show the real shape from above.

3. **Name:** The cube that flips
 - **Kind:** VIEW
 - **Shows:** A wire cube and a hollow mask that appear to turn inside out.
 - **Child can:** Turn; toggle depth cues; try a solid cube.
 - **Teaches:** Pictures with two readings; the brain picks one (L4 Count the Flips).
 - **Build:** Wire cube, hollow face mesh. **Size: S**
 - **Reuse:** light-and-shadow rig
 - **Care:** A drawing of a cube is flat; the "3D" is in the head.

---

### sky.birth-of-solar-system — How the solar system was born (L4, L5)
**Verdict:** ★★★ Nobody saw it, it took millions of years and happened in a disc of dust; a controllable simulation is the only way to see why a cloud becomes a flat spinning system.

1. **Name:** The cloud that spun faster
 - **Kind:** SIM
 - **Shows:** A cloud of dots falling in under gravity, shrinking, spinning faster and flattening into a disc with a bright middle.
 - **Child can:** Slider for how much the cloud shrinks; start spin; toggle a skater-arms view; show the plane of the planets today.
 - **Teaches:** The cloud spins faster and goes flat as it shrinks; the planets share one plane (L4 outcomes 1-2; L5 "The spin trade").
 - **Build:** N-body or simple spin-conserving particles, disc and star glow. **Size: M**
 - **Reuse:** particle box, orbit engine
 - **Care:** Real clouds are far larger and slower; say "stretched in time". Do not claim the theory has no open problems (the Sun's slow spin, L5).

2. **Name:** The greedy clump
 - **Kind:** SIM
 - **Shows:** Dust and pebbles in a disc sticking to bigger clumps, which grow faster.
 - **Child can:** Start with one big and one small clump; sliders for stickiness and amount of dust; speed up time; see few winners become planets.
 - **Teaches:** Bigger clumps gather faster (L4 "Greedy Clump"; game "Grow a World"); L5 adds pebbles drifting inward.
 - **Build:** Many-body accretion with merge rules and a gas drag option. **Size: M**
 - **Reuse:** particle box, orbit engine
 - **Care:** Planet growth steps (pebble to planet) are still debated; the scene is one leading idea.

3. **Name:** The frost line
 - **Kind:** SIM
 - **Shows:** A hot-to-cold disc; as the child moves a ruler outward, water first freezes at about 3 AU; rocky bodies inside, icy giants outside.
 - **Child can:** Temperature slider; drag the frost line; add other ices; see which planets form.
 - **Teaches:** Why rocky planets are near and giants far (L5 outcomes 5-6; "Cold Ruler Line", "planet table puzzle"; L4 concept).
 - **Build:** Disc with temperature gradient, material colour by distance. **Size: M**
 - **Reuse:** orbit engine, particle box
 - **Care:** Frost line moved as the disc cooled; there is not just one line. Show multiple lines.

4. **Name:** How the Moon was made
 - **Kind:** WALK
 - **Shows:** A Mars-sized body hitting the young Earth, a ring of debris, and the Moon gathering.
 - **Child can:** Time slider; change impact angle; compare with the evidence cards (rock match).
 - **Teaches:** The leading idea of the giant impact and one other idea (L4 outcome 6).
 - **Build:** Precomputed particle animation, debris ring. **Size: M**
 - **Reuse:** time-slider engine, orbit engine
 - **Care:** Say "leading idea, not proof"; show the other ideas.

5. **Name:** Crater tray
 - **Kind:** SIM
 - **Shows:** A tray of flour and a marble dropped from different heights and angles.
 - **Child can:** Height, size, angle, speed; measure crater and rim.
 - **Teaches:** How impacts make craters; speed matters (L4 "Crater tray"; L5 "Double Drop Crater Test"). Same build as sky.solar-system #5 and sky.moons-asteroids-comets #5.
 - **Build:** Granular particles with impact. **Size: M**
 - **Reuse:** mechanics engine, particle box
 - **Care:** Flour is not rock; real impacts also melt and vaporise.

6. **Name:** A string for 4.6 billion years
 - **Kind:** VIEW
 - **Shows:** A very long strip where one metre is a billion years; marks for the Sun, Earth, first life, dinosaurs, people.
 - **Child can:** Scroll; zoom; tap events; see Bengaluru rocks.
 - **Teaches:** How long 4.6 billion years is (L4 concept, activity "A string").
 - **Build:** Scrolling strip with markers. **Size: S**
 - **Reuse:** scale-walk engine
 - **Care:** Make the human mark so thin that it nearly disappears; say so.

7. **Name:** Atoms that tick
 - **Kind:** SIM
 - **Shows:** Many atoms in a rock; each has a chance of changing; counting what is left gives the age.
 - **Child can:** Time slider; pick the atom; read the half-life.
 - **Teaches:** Radioactive dating (L4 outcome 5; "A clock made of paper squares").
 - **Build:** Random decay particles, bar of remaining. **Size: S**
 - **Reuse:** particle box
 - **Care:** Say it is chance for each atom, steady for many.

---

### sky.exploring-space — Exploring space (L3, L4, L5)
**Verdict:** ★★★ Orbits are falling sideways, which is hard to picture flat; a launch-speed slider shows it at once.

1. **Name:** Falling sideways
 - **Kind:** SIM
 - **Shows:** A tall mountain with a cannon; a ball is fired and curves down or goes round the Earth.
 - **Child can:** Launch speed slider: falls, ellipse, circle, escape; add an air-free toggle.
 - **Teaches:** An orbit is endless falling sideways (L4 outcome 1, "Falling Sideways"; L5 outcome 2).
 - **Build:** Orbit integrator, Earth globe, trail. **Size: M**
 - **Reuse:** orbit engine, Earth globe
 - **Care:** Scale of height is exaggerated; say "Earth looks flatter in real life". Gravity still pulls in orbit.

2. **Name:** Which orbit for which job?
 - **Kind:** SIM
 - **Shows:** Satellites at low, polar, GPS, geostationary heights around the Earth.
 - **Child can:** Pick a job (weather, GPS, survey); see height, lap time and the ground it sees; higher is slower.
 - **Teaches:** Orbit heights and speeds (L4 outcomes 3-4; L5 outcomes 3-4; "Which Orbit?").
 - **Build:** Several orbits and footprints. **Size: M**
 - **Reuse:** orbit engine, Earth globe
 - **Care:** The scene shows true heights; the distances are huge, so the Earth looks small; say so.

3. **Name:** A rocket in stages
 - **Kind:** SIM
 - **Shows:** A rocket with tanks climbing and dropping empty stages.
 - **Child can:** Choose fuel, payload, stages; see speed and height; compare one stage vs three.
 - **Teaches:** Rocket carries fuel to lift fuel; why stages help (L3, L4, "Loaded Balloon Rocket").
 - **Build:** Rocket model with Tsiolkovsky-like rule. **Size: M**
 - **Reuse:** mechanics engine
 - **Care:** Most effort is sideways speed, not height; show the path curving.

4. **Name:** Telescope: light and detail
 - **Kind:** SIM
 - **Shows:** A dish or mirror collecting light and a blurry vs sharp star pair.
 - **Child can:** Width slider; cover half; compare a radio dish.
 - **Teaches:** Bigger collects more light and sees finer detail (L3 Half a Lens; L4 outcome 5).
 - **Build:** Wave interference or a simple blur model. **Size: S**
 - **Reuse:** wave/field engine
 - **Care:** Cover half the lens: picture stays whole but dimmer.

5. **Name:** 40 days to the Moon
 - **Kind:** WALK
 - **Shows:** Chandrayaan-3 raising orbit, going to the Moon, landing.
 - **Child can:** Time slider; click events.
 - **Teaches:** Moon steps and India's missions (L3, L4 "Mission Chain").
 - **Build:** Staged orbit path. **Size: M**
 - **Reuse:** orbit engine, time-slider engine
 - **Care:** Scale shrunk; say so.

6. **Name:** Weigh a planet from a moon
 - **Kind:** SIM
 - **Shows:** A planet and a moon; changing planet mass changes the moon's lap time.
 - **Child can:** Planet mass; moon distance.
 - **Teaches:** A moon's lap tells us the planet's mass (L5 outcome 5; "whirled moon").
 - **Build:** Two-body integrator. **Size: S**
 - **Reuse:** orbit engine
 - **Care:** none

7. **Name:** Three circles find you
 - **Kind:** SIM
 - **Shows:** A phone on a globe with three or four satellites; each draws a circle on the ground.
 - **Child can:** Move the phone; hide a satellite.
 - **Teaches:** How GPS and NavIC fix a place (L5 activity "Three circles").
 - **Build:** Globe with sphere intersections. **Size: M**
 - **Reuse:** Earth globe, orbit engine
 - **Care:** The real system also corrects the clock.

---

### sky.history-of-astronomy — How people learned about the sky (L3, L4, L5)
**Verdict:** ★★★ Changing viewpoints (Earth-centred vs Sun-centred) and shadows from a gnomon are what 3D explains.

1. **Name:** Why Mars loops backwards
 - **Kind:** SIM
 - **Shows:** The Sun, Earth and Mars from above, and the sky from Earth where Mars seems to loop.
 - **Child can:** Switch model: Earth centre with epicycles or Sun centre; run time; trace the loop.
 - **Teaches:** Retrograde motion and two models (L4 outcome 2).
 - **Build:** Orbit view plus sky view. **Size: M**
 - **Reuse:** orbit engine, sky dome
 - **Care:** Both models match; say how they differ in other tests.

2. **Name:** Galileo's Venus
 - **Kind:** SIM
 - **Shows:** Venus around the Sun, with phases and apparent size seen from Earth, versus Venus between us and the Sun.
 - **Child can:** Move Venus; switch model.
 - **Teaches:** Phases of Venus tell against an Earth-centred sky (L4 experiment). 
 - **Build:** Lit sphere and viewer. **Size: M**
 - **Reuse:** light-and-shadow rig, orbit engine
 - **Care:** The Tychonic model also fits; mention.

3. **Name:** Kepler's ellipse
 - **Kind:** SIM
 - **Shows:** A planet on an ellipse; pins and string; equal areas swept.
 - **Child can:** Eccentricity; planet.
 - **Teaches:** Elliptical orbits (L4).
 - **Build:** Ellipse and area wedges. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** Planet orbits are nearly circular.

4. **Name:** A sundial for your city
 - **Kind:** SIM
 - **Shows:** A gnomon and shadow with latitude, plus Jantar Mantar's Samrat Yantra.
 - **Child can:** City slider; month; time.
 - **Teaches:** Shadows give time and north (L3, L4; Zero Shadow Day).
 - **Build:** Sun path and gnomon. **Size: M**
 - **Reuse:** sky dome, light-and-shadow rig
 - **Care:** Sundial time differs from clock time.

5. **Name:** Eratosthenes with two shadows
 - **Kind:** SIM
 - **Shows:** Sticks in two cities on a globe and the angle between shadows.
 - **Child can:** Pick cities.
 - **Teaches:** Measuring the Earth (L3).
 - **Build:** Globe with sun rays. **Size: M**
 - **Reuse:** Earth globe, light-and-shadow rig
 - **Care:** Result approximate.

6. **Name:** A pendulum on a turning Earth
 - **Kind:** SIM
 - **Shows:** A pendulum whose swing plane turns with latitude.
 - **Child can:** Latitude slider.
 - **Teaches:** Foucault (L4 project; steady turn not felt).
 - **Build:** Pendulum on rotating base. **Size: M**
 - **Reuse:** mechanics engine, Earth globe
 - **Care:** none

---

### sky.life-beyond-earth — Life beyond Earth (L3, L4, L5)
**Verdict:** ★★ The habitable zone and the planet-finding dip are good 3D simulations; most of the rest is about microbes and evidence.

1. **Name:** Just right for water
 - **Kind:** SIM
 - **Shows:** A star and planets with a coloured band where water can be liquid.
 - **Child can:** Star brightness; planet distance; add thick air.
 - **Teaches:** Habitable zone depends on the star and air (L4 outcomes 1-2).
 - **Build:** Orbit view, temperature colour. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** Distance is not enough; Venus.

2. **Name:** Planet hunter's graph
 - **Kind:** SIM
 - **Shows:** A star dimming as planets cross.
 - **Child can:** Size and orbit; read the graph.
 - **Teaches:** Transit method (L4 "Planet Hunter's Graph"). Same build as sky.other-worlds #2.
 - **Build:** Light curve. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** none

3. **Name:** Oceans under ice
 - **Kind:** VIEW
 - **Shows:** Europa and Enceladus cut open with ice, ocean, rocky core and plumes.
 - **Child can:** Turn; tide slider.
 - **Teaches:** Where life might live (L3, L4).
 - **Build:** Layered spheres. **Size: M**
 - **Reuse:** cutaway viewer
 - **Care:** Unproven.

4. **Name:** TRAPPIST-1 line-up
 - **Kind:** VIEW
 - **Shows:** Seven planets close to a red dwarf.
 - **Child can:** Play orbits.
 - **Teaches:** Several worlds in the zone (L4).
 - **Build:** Seven orbits. **Size: S**
 - **Reuse:** orbit engine
 - **Care:** none

---

### sky.moon-phases — Moon phases and eclipses (L3, L4, L5)
**Verdict:** ★★★ Phases, tides and eclipses are geometry seen from two viewpoints; moving the Moon and flipping between "from space" and "from Earth" is the only way to see it.

1. **Name:** Make every Moon
 - **Kind:** SIM
 - **Shows:** Sun, Earth and Moon from above, with a second window showing the Moon as seen from Earth's surface (and where it sits in the sky).
 - **Child can:** Drag the Moon round its orbit or step day by day; labels for Amavasya, Purnima, the two pakshas and tithis; see that half is always lit; place yourself on Earth.
 - **Teaches:** Phases in order, the 29.5-day month and tithis (L3 outcomes 1, 5; L5 outcome 1, angle from the Sun). L3 names phases; L5 shows percent lit and the angle rule.
 - **Build:** Lit sphere, two cameras, tithi labels. **Size: M**
 - **Reuse:** light-and-shadow rig, orbit engine, sky dome
 - **Care:** Phases are not Earth's shadow. Sizes and distances are not to scale; the screen says so. Show the Moon's orbit is slightly tilted.

2. **Name:** Why we always see the same face
 - **Kind:** SIM
 - **Shows:** The Moon orbiting with a marked face; a "no spin" mode shows all sides, and a "spins once per orbit" mode shows one side.
 - **Child can:** Spin-rate slider; walk-round-the-chair view; show far side lit.
 - **Teaches:** The Moon does spin, once per orbit, due to tidal locking; the far side is not dark (L3).
 - **Build:** Rotating Moon with marker. **Size: S**
 - **Reuse:** orbit engine, light-and-shadow rig
 - **Care:** Not "does not spin". Libration (L4) shows slightly more than half; add a toggle.

3. **Name:** Eclipse maker
 - **Kind:** SIM
 - **Shows:** The Moon's shadow (dark umbra, pale penumbra, tip) and the Earth's shadow sweeping across; the Moon's tilted orbit and nodes.
 - **Child can:** Moon distance (total vs ring); tilt on or off; month slider with eclipse seasons; see who on Earth sees what; choose solar or lunar; lunar Moon turns red.
 - **Teaches:** Eclipses are shadows; why not every month (Rahu and Ketu as nodes); umbra vs penumbra; saros (L3 outcomes 4-5; L5 outcomes 4-7).
 - **Build:** Shadow cones and ground track on a globe, ring and total rendering, node markers. **Size: L**
 - **Reuse:** light-and-shadow rig, orbit engine, Earth globe
 - **Care:** Safe viewing is shown first (never look at the Sun). Show the tilt exaggerated and say so. Credit Wang Zhenyi and Aryabhata.

4. **Name:** Light a dough Moon
 - **Kind:** SIM
 - **Shows:** A cratered Moon with a movable light and the day-night line (terminator).
 - **Child can:** Drag the light round; watch shadows lengthen along the terminator; full-light vs half-light.
 - **Teaches:** Half Moons show mountains and full Moons hide them; the Moon's day is 14 days (L4 outcomes 1-4; Land at Lunar Dawn).
 - **Build:** Use the existing Moon model with a light handle. **Size: S**
 - **Reuse:** existing model: The Moon, light-and-shadow rig
 - **Care:** Chandrayaan-3 lands at lunar dawn; say why.

5. **Name:** Tides and the Moon
 - **Kind:** SIM
 - **Shows:** Earth with two ocean bulges as the Moon moves, and the Sun's pull.
 - **Child can:** Moon position; day slider; spring vs neap; place yourself.
 - **Teaches:** Two high tides a day; spring tides at new and full Moon (L4 outcome 6).
 - **Build:** Globe with bulge mesh. **Size: M**
 - **Reuse:** Earth globe, orbit engine
 - **Care:** The bulges are very small and drawn bigger; coastlines change the real tide. Say it.

6. **Name:** Moonrise comes later
 - **Kind:** SIM
 - **Shows:** The sky from a place on Earth; the Moon rises about 50 minutes later each night.
 - **Child can:** Day slider; place; horizon view.
 - **Teaches:** A rule for rise and set from the Moon's age (L4 outcome 3; "Moonrise Detective").
 - **Build:** Sky with Moon path. **Size: M**
 - **Reuse:** sky dome
 - **Care:** The Moon looks bigger near the horizon only by illusion (L3 test).

7. **Name:** Earth from the Moon
 - **Kind:** VIEW
 - **Shows:** The sky as seen from the near side of the Moon, with Earth hanging in place and showing phases.
 - **Child can:** Move to near, far side or the edge; time slider.
 - **Teaches:** From the Moon, Earth shows phases and stays put (L3 big question; L5 "Swap Places").
 - **Build:** Moon-surface camera with existing Earth. **Size: S**
 - **Reuse:** sky dome, existing model: The Earth
 - **Care:** Earth stays in one place in the lunar sky because of locking.

---

### sky.moons-asteroids-comets — Moons, asteroids and comets (L3, L5)
**Verdict:** ★★★ Comet tails, meteor showers and impacts depend on direction, speed and time that cannot be seen from the ground.

1. **Name:** A comet's tail
 - **Kind:** SIM
 - **Shows:** A comet on an elongated orbit; ice turns to gas near the Sun; the tail always points away from the Sun.
 - **Child can:** Time slider; comet orbit; Sun wind strength.
 - **Teaches:** Tail points away; comet is ice and dust (L3 outcomes 3-4, "Fan and Tail").
 - **Build:** Orbit with particle tails. **Size: M**
 - **Reuse:** orbit engine, particle box
 - **Care:** A comet has two tails (dust and gas); show both.

2. **Name:** Crossing the dust trail
 - **Kind:** SIM
 - **Shows:** The Earth passing through a comet's dust stream; meteors appear in the sky from one point.
 - **Child can:** Date slider; shower choice (Geminids); sky view.
 - **Teaches:** Meteor showers come from comet dust (L3 outcome 6).
 - **Build:** Orbit plus sky dome particles. **Size: M**
 - **Reuse:** orbit engine, sky dome
 - **Care:** Grains are tiny; trail shown far thicker.

3. **Name:** Why a shooting star glows
 - **Kind:** WALK
 - **Shows:** A grain entering the air at great speed, glowing and burning; a bigger rock reaching the ground.
 - **Child can:** Grain size and speed.
 - **Teaches:** Meteoroid, meteor, meteorite (L3 outcome 5).
 - **Build:** Falling particle with trail. **Size: S**
 - **Reuse:** mechanics engine
 - **Care:** The glow is hot air and burning, not "fire from space".

4. **Name:** Galileo's four dots
 - **Kind:** SIM
 - **Shows:** Jupiter with four moons seen from Earth over nights.
 - **Child can:** Night slider; telescope view or top view.
 - **Teaches:** Moons move round Jupiter, not Earth (L3 "Galileo's Dots").
 - **Build:** Four orbits in sky view. **Size: S**
 - **Reuse:** orbit engine, sky dome
 - **Care:** none

5. **Name:** Crater tray
 - **Kind:** SIM
 - **Shows:** Marble into flour.
 - **Child can:** Drop height, size, angle.
 - **Teaches:** Speed decides crater size (L5 Double Drop Crater Test; L3 craters). Same build as sky.birth-of-solar-system #5.
 - **Build:** Granular particles. **Size: M**
 - **Reuse:** mechanics engine, particle box
 - **Care:** Flour is not rock.

6. **Name:** Three moons cut open
 - **Kind:** VIEW
 - **Shows:** Ganymede, Europa and Titan with core, ocean, ice and thick air.
 - **Child can:** Turn; slice; tap a surprise.
 - **Teaches:** Moons are worlds (L5 outcomes 1-2).
 - **Build:** Layered spheres. **Size: M**
 - **Reuse:** cutaway viewer
 - **Care:** Europa ocean is not seen directly; say how known.

7. **Name:** How empty is the belt?
 - **Kind:** VIEW
 - **Shows:** Asteroids between Mars and Jupiter on a true scale.
 - **Child can:** Fly through.
 - **Teaches:** Space between asteroids is vast (L5).
 - **Build:** Scatter. **Size: S**
 - **Reuse:** scale-walk engine, orbit engine
 - **Care:** Sci-fi pictures show crowded belts; the scene says why that is wrong.

8. **Name:** The day the asteroid came
 - **Kind:** WALK
 - **Shows:** An asteroid striking the turning Earth near Mexico, with Deccan volcanoes as another factor.
 - **Child can:** Time of arrival (which part of Earth faces it); time slider.
 - **Teaches:** Evidence for the end-Cretaceous impact (L5 outcomes 5-6).
 - **Build:** Globe with impact animation. **Size: M**
 - **Reuse:** Earth globe, time-slider engine
 - **Care:** Say scientists argue how much volcanoes mattered.

9. **Name:** Tap it aside
 - **Kind:** SIM
 - **Shows:** An asteroid and a small push.
 - **Child can:** Push early or late.
 - **Teaches:** Early nudge works (L5 challenge).
 - **Build:** Orbit. **Size: S**
 - **Reuse:** orbit engine
 - **Care:** none

---

### sky.other-worlds — Other worlds (L4, L5)
**Verdict:** ★★★ How planets are found, how their air works, and why size matters need adjustable 3D models.

1. **Name:** Two things balance
 - **Kind:** SIM
 - **Shows:** A star and planet both orbiting a shared balance point, with a coin-on-ruler view.
 - **Child can:** Mass sliders; see the star wobble.
 - **Teaches:** Balance point and wobble (L4 outcome 2; "Balance Point Test"; L5 two-ball balance in sky.solar-system).
 - **Build:** Two-body orbit. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** Balance point is empty.

2. **Name:** The dip in starlight
 - **Kind:** SIM
 - **Shows:** A planet crossing its star and a light graph.
 - **Child can:** Planet size, orbit.
 - **Teaches:** Transit (L4; "Dip Count"; L5 "Transit dip"). Same build as sky.life-beyond-earth #2.
 - **Build:** Light curve. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** Only works if orbit is edge-on.

3. **Name:** Goldilocks zone for dim and bright stars
 - **Kind:** SIM
 - **Shows:** Bands for a red dwarf and a bright star.
 - **Child can:** Star type.
 - **Teaches:** Zone moves (L4 outcome 4). Same build as sky.life-beyond-earth #1.
 - **Build:** Orbit bands. **Size: S**
 - **Reuse:** orbit engine
 - **Care:** Air and water matter too.

4. **Name:** Three rocky worlds
 - **Kind:** SIM
 - **Shows:** Venus, Earth, Mars with greenhouse gas bars.
 - **Child can:** Gas slider; distance.
 - **Teaches:** Greenhouse effect (L5 outcomes 1-2).
 - **Build:** Planet cutaway, heat arrows. **Size: M**
 - **Reuse:** particle box, cutaway viewer
 - **Care:** Do not mislead about Earth's warming; show Earth's balance.

5. **Name:** The wind that strips Mars
 - **Kind:** SIM
 - **Shows:** Solar wind against a planet with and without a magnetic field.
 - **Child can:** Field strength; planet size.
 - **Teaches:** Air loss, magnetic field (L5).
 - **Build:** Particles. **Size: M**
 - **Reuse:** particle box, wave/field engine
 - **Care:** Whether a field is needed is debated.

6. **Name:** Small worlds cool first
 - **Kind:** SIM
 - **Shows:** Three ice lumps melting.
 - **Child can:** Size.
 - **Teaches:** Small world loses heat first (L5).
 - **Build:** Heat model. **Size: S**
 - **Reuse:** particle box
 - **Care:** Surface-to-volume.

7. **Name:** A town on the twilight ring
 - **Kind:** VIEW
 - **Shows:** A planet with one face to its star.
 - **Child can:** Walk.
 - **Teaches:** Habitable ring (L4 challenge).
 - **Build:** Globe. **Size: S**
 - **Reuse:** orbit engine, Earth globe
 - **Care:** none

8. **Name:** Reading light from a planet's air
 - **Kind:** SIM
 - **Shows:** Starlight passing through air and dark lines.
 - **Child can:** Gas.
 - **Teaches:** Spectrum shows gas (L5).
 - **Build:** Spectrum. **Size: S**
 - **Reuse:** wave/field engine
 - **Care:** none

---

### sky.solar-system — The solar system (L3, L4, L5)
**Verdict:** ★★★ Scale and motion are the whole story and both are impossible to show on paper; a model with a clear "not to scale" switch is essential.

1. **Name:** The planets go round
 - **Kind:** SIM
 - **Shows:** An orrery of the Sun and eight planets.
 - **Child can:** Speed; pick a planet; compare year lengths; "age on Mars".
 - **Teaches:** Order and years (L3 outcomes 1, 4; L4 outcome 5 rule linking distance and year).
 - **Build:** Eight orbits, labels. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** Not to scale; toggle true distance. Orbits are ellipses.

2. **Name:** True-scale walk
 - **Kind:** WALK
 - **Shows:** The Sun as 14 cm and planets at true distance on a long strip.
 - **Child can:** Scroll; marble Earth and peppercorn Moon.
 - **Teaches:** Distances are huge (L3, L4, L5 "Marble Earth, Peppercorn Moon").
 - **Build:** Strip. **Size: M**
 - **Reuse:** scale-walk engine
 - **Care:** Size and distance cannot both be true in one picture; screen says so.

3. **Name:** Light spreads out
 - **Kind:** SIM
 - **Shows:** A lamp on a window and light on cards at different distances.
 - **Child can:** Distance.
 - **Teaches:** Inverse square (L3 Light Through a Window). Same build as sky.stars-and-galaxies #1.
 - **Build:** Light spread. **Size: S**
 - **Reuse:** light-and-shadow rig
 - **Care:** none

4. **Name:** Rocky or giant, cut open
 - **Kind:** VIEW
 - **Shows:** Planets with layers and density.
 - **Child can:** Cut; weigh Saturn in water.
 - **Teaches:** Rocky and giant differ (L4 outcomes 1-2).
 - **Build:** Layered spheres. **Size: M**
 - **Reuse:** cutaway viewer
 - **Care:** Gas giants have no sharp ground.

5. **Name:** Crater tray
 - **Kind:** SIM
 - **Shows:** Marble in flour.
 - **Child can:** Height; count craters.
 - **Teaches:** Craters give surface age (L4 outcome 3). Same build as sky.birth-of-solar-system #5.
 - **Build:** Granular. **Size: M**
 - **Reuse:** mechanics engine, particle box
 - **Care:** none

6. **Name:** What keeps a planet going round
 - **Kind:** SIM
 - **Shows:** A marble on a funnel or a planet in space.
 - **Child can:** Speed; gravity.
 - **Teaches:** Gravity and orbit (L3 outcome 4).
 - **Build:** Orbit. **Size: S**
 - **Reuse:** orbit engine
 - **Care:** Funnel model is not gravity exactly.

7. **Name:** Two worlds, one balance point
 - **Kind:** SIM
 - **Shows:** Two balls going round a point; Earth and Moon.
 - **Child can:** Mass.
 - **Teaches:** Balance point (L5). Same build as sky.other-worlds #1.
 - **Build:** Two-body. **Size: S**
 - **Reuse:** orbit engine
 - **Care:** none

8. **Name:** Messages that take time
 - **Kind:** SIM
 - **Shows:** A rover and a signal travelling from Earth.
 - **Child can:** Distance.
 - **Teaches:** Light travel time (L4).
 - **Build:** Signal. **Size: S**
 - **Reuse:** orbit engine, scale-walk engine
 - **Care:** none

---

### sky.stargazing — Stargazing (L1, L3, L4, L5)
**Verdict:** ★★★ Constellations are a view from one place and the sky turns because the Earth does; a movable sky and a movable viewpoint teach this.

1. **Name:** Does the Moon follow you?
 - **Kind:** SIM
 - **Shows:** A walker with a near tree, a far hill and the Moon.
 - **Child can:** Walk; see near things slide.
 - **Teaches:** Far things seem to follow (L1).
 - **Build:** Parallax scene. **Size: S**
 - **Reuse:** sky dome
 - **Care:** none

2. **Name:** Saptarishi from the side
 - **Kind:** VIEW
 - **Shows:** The seven stars in true 3D positions.
 - **Child can:** Fly round; see the ladle break apart.
 - **Teaches:** Constellations are not neighbours (L3).
 - **Build:** Star points at true depth. **Size: M**
 - **Reuse:** sky dome
 - **Care:** Distances come from measurements; labelled.

3. **Name:** The turning sky
 - **Kind:** SIM
 - **Shows:** Star trails and the Pole Star at your latitude.
 - **Child can:** Latitude; hour.
 - **Teaches:** Pole Star height equals latitude (L4).
 - **Build:** Dome. **Size: M**
 - **Reuse:** sky dome, Earth globe
 - **Care:** The Earth turns, not the sky.

4. **Name:** Nearby star shifts
 - **Kind:** SIM
 - **Shows:** A near star against far ones as Earth orbits.
 - **Child can:** Month.
 - **Teaches:** Parallax (L4).
 - **Build:** Orbit, sky. **Size: M**
 - **Reuse:** orbit engine, sky dome
 - **Care:** The shift is tiny; exaggerated.

5. **Name:** Year in a room
 - **Kind:** SIM
 - **Shows:** Earth around the Sun with a ring of star cards; which stars are up at night.
 - **Child can:** Month.
 - **Teaches:** Seasonal sky (L4).
 - **Build:** Orbit and view. **Size: M**
 - **Reuse:** orbit engine, sky dome
 - **Care:** none

6. **Name:** Planets along one road
 - **Kind:** SIM
 - **Shows:** The ecliptic band and Venus, Mars positions.
 - **Child can:** Date.
 - **Teaches:** Planets stay near a band; Venus near the Sun (L5).
 - **Build:** Orbit and sky. **Size: M**
 - **Reuse:** orbit engine, sky dome
 - **Care:** none

7. **Name:** Meteor shower from one point
 - **Kind:** SIM
 - **Shows:** Parallel tracks looking like they diverge.
 - **Child can:** Viewpoint.
 - **Teaches:** Radiant (L5). Same build as sky.moons-asteroids-comets #2.
 - **Build:** Tracks. **Size: S**
 - **Reuse:** sky dome
 - **Care:** none

8. **Name:** The Moon's stations
 - **Kind:** SIM
 - **Shows:** The Moon moving through 27 nakshatras.
 - **Child can:** Day slider.
 - **Teaches:** Nakshatras (L3).
 - **Build:** Sky. **Size: M**
 - **Reuse:** sky dome
 - **Care:** Credit Indian astronomers.

9. **Name:** The wandering pole
 - **Kind:** WALK
 - **Shows:** The pole point shifting over thousands of years.
 - **Child can:** Time.
 - **Teaches:** Precession (L4).
 - **Build:** Dome. **Size: S**
 - **Reuse:** sky dome, time-slider engine
 - **Care:** none

---

### sky.stars-and-galaxies — Stars and galaxies (L4, L5)
**Verdict:** ★★★ Star lives last billions of years and the galaxy is seen from inside; only a controllable model and a map can show them.

1. **Name:** The spreading torch
 - **Kind:** SIM
 - **Shows:** A lamp's light on cards at different distances.
 - **Child can:** Distance.
 - **Teaches:** Brightness falls with distance (L4). Same build as sky.solar-system #3.
 - **Build:** Light. **Size: S**
 - **Reuse:** light-and-shadow rig
 - **Care:** none

2. **Name:** Star line-up
 - **Kind:** SIM
 - **Shows:** A chart of real stars by colour and true brightness; pick one to see its size.
 - **Child can:** Select; sort.
 - **Teaches:** Stars fall in groups (L5 Star Lineup).
 - **Build:** Chart plus 3D star. **Size: M**
 - **Reuse:** orbit engine
 - **Care:** Real data.

3. **Name:** A star's life
 - **Kind:** WALK
 - **Shows:** Cloud, star, red giant, white dwarf or supernova.
 - **Child can:** Mass.
 - **Teaches:** Life and death (L4, L5).
 - **Build:** Stages. **Size: M**
 - **Reuse:** time-slider engine, particle box
 - **Care:** Times are stretched.

4. **Name:** Orion from the side
 - **Kind:** VIEW
 - **Shows:** Orion's stars in 3D.
 - **Child can:** Fly.
 - **Teaches:** Constellations are views (L4). Same build as sky.stargazing #2.
 - **Build:** Points. **Size: S**
 - **Reuse:** sky dome
 - **Care:** none

5. **Name:** The Milky Way map
 - **Kind:** VIEW
 - **Shows:** A spiral galaxy with the Sun marked.
 - **Child can:** Zoom.
 - **Teaches:** Where we sit (L5).
 - **Build:** Galaxy disc. **Size: M**
 - **Reuse:** scale-walk engine
 - **Care:** The picture is an artist's map; we cannot step outside.

6. **Name:** How old is this light?
 - **Kind:** SIM
 - **Shows:** A sphere of light growing from Earth.
 - **Child can:** Years slider.
 - **Teaches:** Old light (L4).
 - **Build:** Sphere. **Size: S**
 - **Reuse:** scale-walk engine
 - **Care:** none

---

### sky.sun-moon-stars — Sun, Moon and stars (L1, L2, L3, L4)
**Verdict:** ★★★ The Sun's path, day and night sky, and the three calendars are all motion over time that a slider and a movable sky show.

1. **Name:** The Sun's path and shadows
 - **Kind:** SIM
 - **Shows:** A stick on the ground with the Sun moving and the shadow changing.
 - **Child can:** Time and month.
 - **Teaches:** Sun path and shadow (L2).
 - **Build:** Sky. **Size: M**
 - **Reuse:** sky dome, light-and-shadow rig
 - **Care:** Never look at the Sun.

2. **Name:** Where do stars go by day?
 - **Kind:** SIM
 - **Shows:** The sky with stars and a brightness slider.
 - **Child can:** Sun brightness.
 - **Teaches:** Stars are there by day (L1).
 - **Build:** Sky. **Size: S**
 - **Reuse:** sky dome
 - **Care:** none

3. **Name:** Near lamp, far lamp
 - **Kind:** SIM
 - **Shows:** Two lamps.
 - **Child can:** Distance.
 - **Teaches:** The Sun looks big (L3).
 - **Build:** Lamps. **Size: S**
 - **Reuse:** light-and-shadow rig
 - **Care:** none

4. **Name:** The Moon's month
 - **Kind:** SIM
 - **Shows:** Moon shapes in order.
 - **Child can:** Day.
 - **Teaches:** Phases (L2). Same build as sky.moon-phases #1.
 - **Build:** Lit sphere. **Size: S**
 - **Reuse:** light-and-shadow rig, orbit engine
 - **Care:** Not Earth's shadow.

5. **Name:** Three sky clocks
 - **Kind:** SIM
 - **Shows:** Earth's orbit, Moon months, and a festival calendar.
 - **Child can:** Year; add extra month.
 - **Teaches:** Calendars (L4).
 - **Build:** Orbit. **Size: M**
 - **Reuse:** orbit engine, time-slider engine
 - **Care:** No calendar is "right".

6. **Name:** Sunrise moves along the horizon
 - **Kind:** WALK
 - **Shows:** The horizon with sunrise point over a year.
 - **Child can:** Date.
 - **Teaches:** Solstices (L4).
 - **Build:** Sky. **Size: M**
 - **Reuse:** sky dome, time-slider engine
 - **Care:** none

7. **Name:** The Sun and its planets
 - **Kind:** VIEW
 - **Shows:** The Sun and planets.
 - **Child can:** Turn.
 - **Teaches:** The family (L3).
 - **Build:** Existing. **Size: S**
 - **Reuse:** existing model: The Sun and its planets; existing model: The Moon
 - **Care:** Not to scale.

---

## Batch summary

### 1. Counts

| Item | Count |
|---|---|
| Topics in batch | 31 |
| Rated ★★★ | 22 |
| Rated ★★ | 8 |
| Rated ★ | 1 |
| Rated NONE | 0 |
| Total scenes listed | 173 |
| By kind: SIM / VIEW / WALK | 118 / 29 / 26 |
| By size: S / M / L | 60 / 111 / 2 |

Scenes marked "same build as ..." are listed in each topic that needs them but should be built once. These are: crater tray (3 topics), light spreading with distance (2), transit dip (2), Goldilocks zone (2), balance point (2), meteor radiant (2), constellation depth (2), Moon phases (2), phototropism shoot (2), guard-cell pores (2). Counting each of those once, unique builds are about 150.

### 2. Shared pieces named in Reuse (number of scenes using each)

| Piece | Scenes |
|---|---|
| plant viewer | 47 |
| orbit engine | 38 |
| particle box | 35 |
| time-slider engine | 27 |
| sky dome | 20 |
| mechanics engine | 16 |
| Earth globe | 16 |
| light-and-shadow rig | 16 |
| existing Sketchfab model (15 uses; titles: Inside a flower, A tomato plant, Inside a chloroplast, A plant cell with its chloroplasts, A tree: one thick trunk, Roots of a corn plant, A money plant in a pot, A bean sprouting from the soil, A human ear, Inside an eye, The Moon, The Earth, The Sun and its planets) | 15 |
| cutaway viewer | 12 |
| wave/field engine | 11 |
| cell viewer | 9 |
| plate engine | 6 |
| scale-walk engine | 6 |
| body viewer | 4 |
| molecule viewer | 3 |

The plant viewer, orbit engine and particle box carry most of the batch; building those three well covers about 70% of the scenes.

### 3. Topics that could not be judged well

- No topic was unjudgeable. The digests carry only the first part of each concept list and big-question list (the text is cut), so a few late concepts may have been missed, mainly in: plants.plant-variety (L3 and L4 concepts beyond the list), seeds-and-life-cycles.seeds-and-germination (L5), sky.stargazing (L5), sky.stars-and-galaxies (L4, L5) and sky.history-of-astronomy (L5).
- sky.history-of-astronomy L5 is mostly about whose ideas were set aside; only the "walking drop" test and the Jantar Mantar stone instruments suggest a scene, and the walking drop is not worth a 3D scene. The listed scenes cover L3 and L4.
- senses.perception: most of the illusions (arrow lines, Necker cube, dress, blot) are flat pictures and are best on a screen without 3D; the three scenes are the ones that need real depth or light. The verdict is ★★ with that limit.
- The existing Sketchfab models should each be checked for accuracy and licence/credit before any scene relies on it.
- Later-numbered scenes in the sky topics (sky.history-of-astronomy onward) have shorter "Teaches" and "Care" text than the early ones; a second pass should add per-level changes and sharper misconception notes before building.
