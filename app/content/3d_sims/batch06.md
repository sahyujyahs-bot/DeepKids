# Batch 06: 3D scene master list

Batch 06 covers 39 topics: India (4), life chemistry (3), light (14), magnets (5), making things (5), materials (7). Names of shared pieces are used the same way throughout: ray optics bench, colour engine, shadow rig, wave/field engine, particle box, orbit engine, Earth globe, India terrain map, molecule viewer, cell viewer, body viewer, mechanics engine, magnet field engine, thread engine, circuit builder.

A scene marked "(shared)" is the same build as one listed earlier in this batch, set up differently for another topic or level. It is counted in the scene totals but costs almost nothing extra.

---

### india.heritage — Cultural and natural heritage
**Verdict:** NONE. The topic is about culture, who guards what, and who decides; the monument map and the copy-chain test are flat tasks, and a 3D scene would add decoration, not understanding.

### india.national-identity — National symbols, flag, anthem, tigers
**Verdict:** ★ Almost all of it (flag proportions, banknote reading, pugmark tests, the anthem) is flat. One real object is worth turning in the hand.

1. **Name:** The Lion Capital of Sarnath
   - **Kind:** VIEW
   - **Shows:** The four-lion capital with its wheel, bull, horse, elephant and lion on the round base, as the emblem is only ever shown from the front.
   - **Child can:** Drag to turn it all the way round, tap a lion or animal for its name, tap "front view" to see the three lions the emblem shows and find the hidden fourth.
   - **Teaches:** The emblem is a carving seen from one side (L3 outcome: the national emblem and the Emblem Hunt activity); at L5 the carving is about 2,250 years old and was redrawn in 1949, so the picture on a note is a copy of a copy. L3 labels only; L5 adds the carving's age, who redrew it, and what changed.
   - **Build:** Sculpted mesh from photos or a free model, turntable controls, labels. S (if a free licensed scan exists; otherwise M to model it).
   - **Reuse:** none, one-off VIEW.
   - **Care:** Use only a freely licensed scan or an own model, with credit; the screen should say that the 1949 emblem is a drawing made from the carving, not the carving itself.

### india.states-and-features — States of India, six physical divisions, five makers of climate
**Verdict:** ★★ The six land divisions and the five climate makers (altitude, sea, winds, mountains, latitude) are about height and direction; a relief model shows what a flat political map hides.

1. **Name:** Six lands of India
   - **Kind:** VIEW
   - **Shows:** A relief model of India with height drawn up (clearly labelled as stretched), the six physical divisions in six colours, and state borders as a thin overlay.
   - **Child can:** Tap a division to light it and read its name; toggle state lines on and off; tilt and zoom; tap a place to drop a pin and see which division and which state it is in.
   - **Teaches:** State lines and land divisions do not match (L5 outcome on six physical divisions; activity "Six lands of India: sort twelve places"). Plateau, plain, peninsula and delta become shapes with height, not words.
   - **Build:** Height-mapped terrain from free elevation data, region colour map, state outline layer, pins. M.
   - **Reuse:** builds the India terrain map (used again in the next scene and in other India or monsoon topics).
   - **Care:** Heights are exaggerated; the screen shows "height stretched 10 times" with a slider that shows true shape. Borders in disputed areas must follow the Survey of India map as of 2024 and say so.

2. **Name:** Why is Bengaluru cooler than Chennai?
   - **Kind:** SIM
   - **Shows:** The India terrain map with two city pins, and for each pin a thermometer and a small stack of reasons: latitude, height above the sea, distance from the sea, wind and mountains.
   - **Child can:** Pick two cities from a list of pairs (Chennai and Bengaluru, Leh and Delhi, Mumbai and Nagpur); turn each of the five makers on or off with a switch and watch each city's temperature move; drag a monsoon-wind arrow from the sea and see it rise over the Western Ghats and drop its rain.
   - **Teaches:** No one maker explains a place (L5 experiment "The Two Cities Test"; activity "Two cities on the phone"); the child sees that Leh is cold for several reasons at once.
   - **Build:** Terrain, two pins, simple lapse-rate and sea-effect numbers, rising-air animation over a ridge, switches. M.
   - **Reuse:** India terrain map; particle box (rising wind and rain).
   - **Care:** The numbers are a teaching model, not a forecast; the screen says "a simple model of five makers; real weather has more". Do not imply height alone sets temperature.

### india.unity-in-diversity — Faiths, peoples, languages, and a mixed culture
**Verdict:** ★ The Kitchen Passport test (where the plants of one meal were first grown) is the one place a globe helps; the rest is people, language and argument.

1. **Name:** Passport of a plate of sambar and rice
   - **Kind:** WALK
   - **Shows:** The Earth globe with arrows from each plant's first home to India (chilli, tomato and potato from the Americas, rice, mango and brinjal from here or nearby), driven by a time slider showing when each arrived.
   - **Child can:** Drag the time slider back and forward; tap a plant to see its first home and roughly when it came; switch the meal (sambar, dosa and chutney, a pulao).
   - **Teaches:** "Ours" is made over time (L5 experiment "The Kitchen Passport Test"; game "Plate Passport").
   - **Build:** Globe, great-circle arcs, time slider, a list of 10 to 15 plants with first homes. S.
   - **Reuse:** Earth globe.
   - **Care:** Dates and places of first farming are approximate and sometimes argued; the screen shows "about" and a range, and notes that rice and mango were first grown in or near India while the chilli came about 500 years ago.

---

### life-chemistry.energy-currency — ATP, the cell's energy currency (L5)
**Verdict:** ★★★ ATP, the proton dam and ATP synthase are tiny, invisible and move; a flat picture cannot show a rotor spinning as protons flow through it.

1. **Name:** One ATP, spent and recharged
   - **Kind:** SIM
   - **Shows:** An ATP molecule (adenosine and three phosphate groups in a row) in a crowd of water and a "job" molecule.
   - **Child can:** Tap "do a job" to snap off the end phosphate (ATP becomes ADP) and watch the job move; tap "recharge with food energy" to join a phosphate back; a counter shows how many times this one molecule has been used.
   - **Teaches:** ATP is spent and recharged again and again (L5 concepts "Spending ATP", "Recharging"); the same one is reused, a cell holds only seconds' worth. A "coin picture" toggle shows where the coin comparison helps and where it breaks (a coin is not taken apart).
   - **Build:** Ball-and-stick ATP and ADP, phosphate, a job molecule, snap and release animation, counter. S.
   - **Reuse:** builds the molecule viewer (used by many life-chemistry scenes).
   - **Care:** Do not show "a bond that stores energy and pops". The screen says the energy comes from the whole change settling into a calmer state, and that the shapes are simplified.

2. **Name:** Inside a mitochondrion: the dam of protons
   - **Kind:** WALK
   - **Shows:** A cutaway mitochondrion with its folded inner membrane; protons pumped across by the electron chain and flowing back through ATP synthase, whose rotor turns and makes ATP.
   - **Child can:** Slide a "food and oxygen" bar up and down to change how fast the chain pumps; tap a step to pause and read it; tap "block oxygen" to watch the pumping stop and the dam drain; tap ATP synthase to zoom in on the turning rotor.
   - **Teaches:** The chain does not make ATP directly; it raises protons behind a membrane like water behind a dam (L5 concepts on the proton gradient, ATP synthase; activity "The Dam Dance"). Also where the oxygen goes and where the carbon dioxide comes from (breathing vs cellular respiration).
   - **Build:** Cutaway membrane mesh, particle protons, rotor animation, sliders, step labels. L.
   - **Reuse:** cell viewer; molecule viewer; particle box.
   - **Care:** Number of protons and the size of everything are not to scale; the screen says so. Show that about two thirds of the steps are skipped. Do not draw mitochondria as bean-shaped only; add a note that they vary and join up.

3. **Name:** Where the oxygen goes
   - **Kind:** WALK
   - **Shows:** A breath from the nose to a lung air sac, into blood, to a muscle cell, ending at a mitochondrion where it joins protons and electrons to make water; a second trail shows carbon dioxide coming out of the food steps.
   - **Child can:** Drag a time slider along the path; tap a stage to read it; switch between "resting" and "after play" to see the breath rate and blood flow change.
   - **Teaches:** Breathing brings oxygen in, cellular respiration is what cells do with it (L5 outcome; experiment "The Breath Catch-Up Test").
   - **Build:** Simplified body path, zoom steps to cell and organelle, a follow-the-molecule camera. M.
   - **Reuse:** body viewer; cell viewer.
   - **Care:** Say on screen that the path is a diagram with changes of scale at each zoom; the carbon dioxide comes from breaking food, not from the oxygen.

### life-chemistry.enzymes — Enzymes (L4, L5)
**Verdict:** ★★★ Pocket shape, fit, folding and heat damage are all 3D facts; hand-in-glove fit cannot be shown on a flat card.

1. **Name:** The pocket and the molecule that fits
   - **Kind:** SIM
   - **Shows:** An enzyme (amylase at L4, a generic one at L5) with a pocket, and several molecules floating by: starch chain, protein, fat.
   - **Child can:** Drag a molecule towards the pocket; only the right one settles in and the pocket closes round it ("hand in glove"); tap "cut" to split it in two; tap "next" to see the same enzyme take up another.
   - **Teaches:** Each enzyme does one job because of its shape (L4 outcome "explain with the idea of shape why amylase cuts starch but not protein or fat"); the enzyme is not used up (L4 concept). L5 adds the energy hill toggle (next scene) and a cofactor piece (a mineral atom) that the pocket needs.
   - **Build:** Pocket mesh that closes on a match, several substrate shapes, snap logic, cut animation. M.
   - **Reuse:** molecule viewer.
   - **Care:** Lock and key is the older picture; show the pocket changing shape to fit (induced fit) and say so. The picture is much simplified; real enzymes are chains folded into shapes with many weak bonds.

2. **Name:** Amylase eats the starch chain
   - **Kind:** WALK
   - **Shows:** A long chain of glucose beads (starch) with amylase moving along and cutting it into pairs (maltose); a katori of porridge zooms from the spoon to the chain.
   - **Child can:** Slide a time bar; add more enzymes to see the thinning speed up; zoom out to the katori to see the porridge thin.
   - **Teaches:** Chewed rice turns sweet because saliva cuts starch into sugar (L4 concepts and experiments "The Katori Test", "The long chew"); one enzyme cuts many times.
   - **Build:** Bead chain, scissor-style enzyme model, zoom between katori and molecule scale. M.
   - **Reuse:** molecule viewer.
   - **Care:** Zoom steps change scale by millions; show a scale bar. Enzymes are molecules, never "tiny workers with intentions"; the screen language must not say they "want" or "decide".

3. **Name:** Heat, cold and the unfolding enzyme
   - **Kind:** SIM
   - **Shows:** An enzyme chain folded into its pocket shape, a thermometer, and a speed meter for the reaction.
   - **Child can:** Slide the temperature from freezing to boiling; at first the work speeds up, then the chain unfolds and the pocket is lost; slide back down from "cold" and the enzyme starts again, but from "hot" it does not; add acid with a second slider to see the fold change.
   - **Teaches:** Cold slows an enzyme, heat or acid ruin it (L4 outcome; L5 outcome "an enzyme slowed by cold versus an enzyme unfolded by heat"; experiments "The brown apple", "The Resting or Ruined Test"; game "Working, Resting or Ruined").
   - **Build:** Folding chain with weak-bond animation, temperature and acid sliders, speed meter. M.
   - **Reuse:** molecule viewer; particle box.
   - **Care:** An unfolded enzyme has lost its shape, not its atoms; say so. Hot-spring beings' enzymes have a preset showing they stay folded.

4. **Name:** The energy hill
   - **Kind:** SIM
   - **Shows:** A ball of "molecule" on one side of a hill with a lower valley beyond; a second copy of the hill with the enzyme's lowered hill beside it.
   - **Child can:** Push the ball with a slider that stands for heat; toggle the enzyme to lower the hill and see more balls get over; run it backwards to see the change go both ways.
   - **Teaches:** An enzyme lowers the hill and does not add energy; it speeds a change that could already happen and works both ways (L5 concepts on activation energy and direction).
   - **Build:** Terrain curve, many balls with random pushes, toggle. S.
   - **Reuse:** particle box; mechanics engine.
   - **Care:** A hill of energy is a picture, not a real hill; the screen says the height stands for energy, and the ball for a molecule's state.

### life-chemistry.molecules-of-life — Sugars, starch, fats, proteins, nucleic acids (L4, L5)
**Verdict:** ★★★ These are chains and folds of very small things; the same glucose joined two ways, a folding protein, and a fat-water edge are far clearer when turned and changed.

1. **Name:** Build a chain: starch or cellulose
   - **Kind:** SIM
   - **Shows:** Glucose units as beads on a bench, and a chain being built.
   - **Child can:** Drag beads into a chain; choose one link type to make starch (coils into a spiral) or the other to make cellulose (stays straight and bundles into a fibre); tap "iodine" to see iodine slip into the coil and turn it blue-black; tap "take apart" to cut back to glucose.
   - **Teaches:** The same units joined a different way make a food store or a fibre (L4 concepts on starch and cellulose; L5 outcome "starch and cellulose are so different though both are made of glucose"; experiment "The Starch Hunt"; activity "Beads on a string", "Garland chains"). Also why iodine finds starch. L4 shows a bead chain; L5 shows the link type labels and the polymer/monomer words.
   - **Build:** Bead chain with two link geometries, coil physics (can be keyframed), iodine animation. M.
   - **Reuse:** molecule viewer.
   - **Care:** Beads stand for glucose rings; the screen says rings are drawn as beads. Iodine fills the coil, it is not a chemical bond; say so.

2. **Name:** Fold a protein, then undo it
   - **Kind:** SIM
   - **Shows:** A chain of amino acids of twenty colours that folds into a shape.
   - **Child can:** Drag to turn the folded protein; slide heat or acid up to watch the fold loosen and the protein clump; cool it and see that egg white does not refold; choose "egg", "milk and lemon", "curd" to see the examples.
   - **Teaches:** A protein works because of its fold; heat or acid unfolds it (L4 outcome on egg white and milk; L5 experiment "Acid and a protein: why hot milk splits"; project on curd). Also that twenty kinds of unit give an uncountable number of chains.
   - **Build:** Chain mesh with preset folded and unfolded poses and tween, heat and acid sliders, clump animation. M.
   - **Reuse:** molecule viewer (shared with the enzyme heat scene).
   - **Care:** Real folding is not a smooth morph; the screen says the fold is drawn as an example. Never say the protein "tries" or "wants" to fold.

3. **Name:** Oil, water and soap: the cell's skin
   - **Kind:** SIM
   - **Shows:** A tank with water and oil molecules, and two-ended molecules (phospholipids with a water-loving head and an oil-loving tail).
   - **Child can:** Shake the tank; oil droplets merge and sit apart; add phospholipids and watch them swing their heads to the water and form a droplet shell or a sheet with two layers; add soap to the oil-and-water scene to see it mix.
   - **Teaches:** Fats and oils do not mix with water, and two-ended molecules build the skin of every cell (L4 concepts on fats; L5 activity "Oil, water and soap", concept "Lipids build the thin skin around every cell").
   - **Build:** Particle simulation with attraction rules, head and tail shapes, a shake control. M.
   - **Reuse:** particle box; molecule viewer; cell viewer (a membrane cross-section).
   - **Care:** Water is drawn as sparse particles to keep the phone fast; the screen says there is far more water than shown. Do not say molecules "know" which end is which.

4. **Name:** The double helix and what it reads
   - **Kind:** VIEW
   - **Shows:** A DNA double helix with four colours of bases, zoom from a cell nucleus, and a protein-making step shown as a strip being read.
   - **Child can:** Turn it; tap a base to see its pair; zoom out through chromosome, nucleus and cell; tap "read" to follow how a stretch of code gives a chain of amino acids.
   - **Teaches:** Nucleic acids are chains whose order holds the instructions for proteins (L5 outcome "following instructions in DNA"; concept that a banyan and a bacterium read the same code). Not needed at L4.
   - **Build:** Helix mesh, base-pair colours, a read-and-translate animation. M.
   - **Reuse:** molecule viewer; cell viewer.
   - **Care:** DNA is a molecule of a living being, never called "it" in text for children; the screen language should say "the DNA of a cell holds..." and avoid "blueprint". Not a "code that decides everything": say a cell and its surroundings use it.

---
### light.colour — Colour (L1, L3, L4, L5)
**Verdict:** ★★★ Mixing, splitting, scattering and colour sensors are all about light paths and what reaches the eye; one sim with a switch between "lights" and "paints" teaches what a flat page cannot.

1. **Name:** Paint pots
   - **Kind:** SIM
   - **Shows:** Three pots (red, yellow, blue) and a mixing dish; a second tab with cyan, magenta and yellow.
   - **Child can:** Tip drops from pots into the dish and see the mix colour; add all three to get dark brown; tap "try to unmix" and see that it cannot be done; tap "what the paint does to light" to show white light going in, some colours soaked up, the rest bounced to an eye.
   - **Teaches:** Two paints make a new colour; mixed paint is darker (L1 outcomes, experiment "The Colour Mixing Test", game "Colour Sums"). L4 adds that filters, inks and paints take colours away from white light; L5 swaps to cyan, magenta and yellow and says why those are the opposites of red, green and blue lights.
   - **Build:** Mixing dish, colour maths by subtractive mixing, drop animation, a light-path overlay. M.
   - **Reuse:** builds the colour engine (used by all colour scenes).
   - **Care:** Red, yellow and blue are a children's simplification; real printing uses cyan, magenta and yellow. The L1 screen says "these three make many colours, but not all" and the L5 screen explains the better set. Do not let the child believe paint mixing makes light.

2. **Name:** Sunlight, a prism and a raindrop
   - **Kind:** SIM
   - **Shows:** A beam of white sunlight hitting a glass prism, a water glass and a single raindrop, each splitting the light into colours.
   - **Child can:** Drag the beam angle; swap prism, glass and raindrop; move the viewer to find where the rainbow shows (Sun behind, rain in front); tap "two bounces" to see the double rainbow; swap in a colour wheel and spin it to turn colours back to near white.
   - **Teaches:** Sunlight is many colours mixed (L3 outcomes, experiments "The Water Prism", "Newton's Wheel", concepts "How a rainbow is made", "Where to stand"); each viewer sees their own rainbow. L4 and L5 show the angle numbers (about 42 degrees) and that violet bends most.
   - **Build:** Refraction of three or more wavelengths through prism and sphere, raindrop path with one and two bounces, an eye position control. L.
   - **Reuse:** builds the ray optics bench (used in every light scene below); colour engine.
   - **Care:** A rainbow is not an object at a place; it moves with the viewer. The screen says so. Seven colours is a custom; draw the bands smooth with no edges.

3. **Name:** Torches on a wall
   - **Kind:** SIM
   - **Shows:** A dark room, a white wall, three torches (red, green, blue) and a pencil standing in front.
   - **Child can:** Switch each torch on and off and move it; see the overlap colours (red and green make yellow, and so on, all three white); see the pencil's two coloured shadows; swap the wall to coloured paper and see colours vanish.
   - **Teaches:** Coloured lights add (L4 outcomes, experiment "Two Torches, Two Shadows", challenge "Eight Looks From Three Torches", game "Add or Take Away?"); why a thing can look bright in one coloured light and dark in another; three kinds of colour sensor in the eye are why three lights can make a screen.
   - **Build:** Additive colour on a wall with simple lighting, pencil shadow, torch drag. M.
   - **Reuse:** colour engine; shadow rig.
   - **Care:** There is no yellow light; the yellow is made in the eye from red and green sensors. Add a small "what the eye sensors get" bar and say so. Screen colours are only an imitation of real light.

4. **Name:** A sky in a bottle
   - **Kind:** SIM
   - **Shows:** A side view of the air from the Sun to a viewer, a small bottle of milky water with a torch, and the sky above.
   - **Child can:** Slide the Sun from noon to sunset and watch the light's path through the air lengthen, the blue scatter out and the sky turn red near the Sun; tap the bottle to see blue from the side and orange from the end; slide the "size of the scatterer" from air molecule to water drop and see white appear (clouds).
   - **Teaches:** Air scatters blue much more than red; at sunset light crosses more air (L5 outcomes and experiment "The Long Path Test"); bigger drops scatter all colours alike so clouds are white. At L3 only the sky colour changing; at L5 the wavelength relation.
   - **Build:** Atmosphere layer, scattering of coloured light rays by size, Sun angle slider, bottle model. M.
   - **Reuse:** colour engine; particle box.
   - **Care:** The sky is not blue "because it reflects the sea". Do not show violet missing without saying that the eye and the Sun's output also matter. Distances and the atmosphere's thickness are not to scale; say so.

5. **Name:** How many colour sensors?
   - **Kind:** VIEW
   - **Shows:** Eyes of a person, a dog, a bee, a bird and a mantis shrimp as sensor charts, and the same flower or the same sari shown through each animal's sensors.
   - **Child can:** Tap an animal; the view of the scene changes; add or remove one kind of sensor to see how the picture changes.
   - **Teaches:** Different animals have different sensor kinds; more kinds does not simply mean more colours (L5 outcomes; activity "More sensors, more colours?"; L1 big question about the bee's flower).
   - **Build:** Filters on a textured scene driven by a sensor table, simple 3D flower and scene, animal icons. M.
   - **Reuse:** colour engine; plant viewer (a 3D flower).
   - **Care:** We cannot know what an animal sees; the screen says these are guesses from the sensors, not photographs of the animal's view.

### light.how-we-see — How we see (L3, L4)
**Verdict:** ★★★ Light going into an eye, the lens, the upside-down picture and depth from two eyes are all things the child cannot see from outside; a 3D eye and bench are the best way in.

1. **Name:** Inside your eye
   - **Kind:** VIEW
   - **Shows:** The Sketchfab model "Inside your eye": cornea, iris, pupil, lens, retina, optic nerve.
   - **Child can:** Turn, cut open, tap parts for names; slide light level up and down and watch the pupil shrink and widen.
   - **Teaches:** The main parts of the eye and what each does (L3 outcome; experiment "Watch Your Pupils Change"). L4 adds the lens and the sharp spot (fovea).
   - **Build:** existing model: Inside your eye, plus a pupil slider if the mesh allows; else just labels. S.
   - **Reuse:** existing model: Inside your eye.
   - **Care:** Check the model's licence and credit. Sizes in a model of an eye are not to scale; the blind spot is not shown.

2. **Name:** The path of the light
   - **Kind:** SIM
   - **Shows:** A lamp, a mango and an eye in a dark room, with arrows of light.
   - **Child can:** Switch the lamp on or off, move the mango, block the path with a hand, and see arrows go from lamp to mango to eye; try the old idea that the eye sends rays out and see that it fails in the dark.
   - **Teaches:** We see only when light comes into our eyes; light bounces off things in every direction (L3 outcomes; experiments "The Dark Box", "Break the Light's Journey"; game "Light Chain").
   - **Build:** Rays from a source, diffuse bounce, an eye target, a block. S.
   - **Reuse:** ray optics bench.
   - **Care:** Light does not travel as a few arrows; the screen says arrows are only a way to draw some of the paths.

3. **Name:** The lens makes a picture
   - **Kind:** SIM
   - **Shows:** A window or candle, a lens, and a screen (a retina) behind it; rays from the top and bottom of the object.
   - **Child can:** Slide the object's distance; the picture goes blurry; change the lens thickness (as the eye does) until it is sharp; tap "short sight" or "long sight" to see the picture land in front or behind the retina, and add spectacles to fix it.
   - **Teaches:** A lens makes a sharp picture; the picture is upside down; the eye lens changes shape to focus near and far (L4 outcomes; experiment "A Lens Makes a Window Picture"). L5 refraction topic reuses it with dioptres.
   - **Build:** Thin-lens ray model with a thickness slider, a retina screen, two spectacle lenses. M.
   - **Reuse:** ray optics bench.
   - **Care:** A real eye's lens is only part of the focusing (the cornea does most); the screen says "this is a simple lens model". Do not call the upside-down picture a flaw; the brain turns it round.

4. **Name:** Two eyes and depth
   - **Kind:** SIM
   - **Shows:** A view from above of a head with two eyes, and a near pencil and a far pencil; two small panes showing each eye's picture.
   - **Child can:** Close one eye with a switch; move the pencils nearer and further; watch the two pictures shift against each other (parallax); drag the eye gap wider.
   - **Teaches:** Two eyes build depth from two slightly different pictures (L4 outcomes; experiment "Near Pencil, Far Pencil"; activity "Hole in Your Hand").
   - **Build:** Two cameras, side-by-side panes, draggable objects. S.
   - **Reuse:** ray optics bench.
   - **Care:** Depth is also read from size and overlap with one eye; the screen says people with one eye still judge distance.

5. **Name:** Where animals' eyes sit
   - **Kind:** VIEW
   - **Shows:** Top views of a hawk, a hen, a hunter such as a cat, and a grazing animal such as a goat, with each one's field of view drawn as a cone and the overlap zone coloured.
   - **Child can:** Turn the head; tap an animal; see its blind zone behind and its depth zone ahead.
   - **Teaches:** Where eyes sit shows how an animal lives (L4 outcome on hunters and hunted; game "Seeing Detectives").
   - **Build:** Simple head meshes with flat cones. S.
   - **Reuse:** ray optics bench.
   - **Care:** Fields of view are approximate; the screen says so. No animal is "better"; the screen should say each suits its life.

### light.invisible-light — Invisible light (L4, L5)
**Verdict:** ★★ The family of waves is one idea best felt by stretching a wavelength; but most uses (remote control, X-ray, UV) are flat. The aperture and dish scenes need to be moved.

1. **Name:** One wave, many names
   - **Kind:** SIM
   - **Shows:** A travelling wave in 3D with a ruler for its length, and a strip of the spectrum underneath with a marker.
   - **Child can:** Slide the wavelength from the size of a building (radio) to a bacterium (UV) to an atom (X-ray); watch colour, energy per packet and "what it does" change; tap "shake a rope" to see why a shorter wave needs a faster shake.
   - **Teaches:** Visible light, infrared, ultraviolet, X-rays and radio waves differ only in wavelength (L4 outcomes; experiment "Shake a Rope"; game "Spectrum Road"). L5 names the seven parts.
   - **Build:** Wave mesh with adjustable wavelength, scale ruler with familiar objects, spectrum bar with labels. M.
   - **Reuse:** builds the wave/field engine (used by every wave scene).
   - **Care:** The spectrum has no edge where "visible" ends; the screen draws a fade and says so. The colours shown for non-visible bands are only labels.

2. **Name:** Why a radio dish must be so big
   - **Kind:** SIM
   - **Shows:** A wave coming through an opening onto a screen, with the blur patch drawn behind it; two small dots in the sky to tell apart.
   - **Child can:** Slide the opening width and the wavelength; watch the blur grow when the opening is narrow or the wavelength is long; try to separate the two dots; switch to "visible", "infrared", "radio" presets.
   - **Teaches:** A narrower opening gives a blurrier view; longer waves need wider openings, so radio dishes are huge (L5 outcomes; experiments "The Wide Window Test", "The Distance Test"; challenge "Gather more light").
   - **Build:** Single-opening diffraction pattern, a blur-patch overlay, two-point-source separation test. M.
   - **Reuse:** wave/field engine.
   - **Care:** The formula is for a circular opening; show the number but say the pictures are simple. Don't claim the dots "really merge".

3. **Name:** Dishes that act as one telescope
   - **Kind:** SIM
   - **Shows:** A ground with up to 30 dishes (the Giant Metrewave Radio Telescope near Pune as a starting layout), a sky source, and a sharpness meter.
   - **Child can:** Drag dishes further apart or add more; watch the combined view sharpen along the spread; rotate the array to see the sky turn.
   - **Teaches:** Separate dishes far apart can work as one very wide telescope (L5 outcome on interferometry; India's telescopes named in the digest).
   - **Build:** Dish meshes, phase-sum simulation of two or more dishes with a simple output image, preset of GMRT. L.
   - **Reuse:** wave/field engine.
   - **Care:** The output image is a simplified simulation; the screen says so. Credit the people the lesson names (for example Jocelyn Bell, who found the first pulsar) in the on-screen notes.

4. **Name:** Which light gets through the air?
   - **Kind:** VIEW
   - **Shows:** A side view of the atmosphere with arrows for each kind of light from space, stopping at different heights, and telescopes on a mountain, on the ground and in orbit.
   - **Child can:** Tap each kind of light and see how far down it reaches; drag a telescope up a mountain and see what it can then detect.
   - **Teaches:** Some telescopes work from the ground, some from dry mountains, some only from space (L5 outcome; the ozone layer in L4).
   - **Build:** Layered atmosphere, a few arrow tracks. S.
   - **Reuse:** Earth globe (limb view).
   - **Care:** Heights are drawn stretched; the screen says so. The ozone layer is not a hole to fall through.

### light.lasers — Lasers (L4, L5)
**Verdict:** ★★★ Waves in step, stimulated emission, population inversion and standing waves between two mirrors are all invisible and abstract; a moving 3D scene teaches what words cannot.

1. **Name:** Waves that add and cancel
   - **Kind:** SIM
   - **Shows:** Two sets of ripples on a water tray from two points, and a line of detectors across the far edge.
   - **Child can:** Drag the gap between the sources, change the wavelength, shift one source's timing (in step or out of step) and watch bright and dark bands appear and move.
   - **Teaches:** Waves add where in step and cancel where not; light added to light can make darkness (L4 outcomes; activity "Ripples that meet"; L5 big question "where has the light gone").
   - **Build:** Two-source ripple surface, interference pattern on a screen plane, phase slider. M.
   - **Reuse:** wave/field engine.
   - **Care:** The pattern is of water waves as a model of light waves; the screen says so. Where the waves cancel, the energy is moved to the bright bands, not lost.

2. **Name:** Inside a laser
   - **Kind:** SIM
   - **Shows:** A tube of atoms between two mirrors, with some atoms excited; a passing wave sets off a copy; a pump arrow lifts atoms.
   - **Child can:** Turn the pump up and down; with two levels only, see the best result is half and half; switch to three levels and watch more atoms pile up in the upper step; tap "light in" to see the copying build up as the wave bounces between the mirrors; open the right-hand mirror a little to let the beam out.
   - **Teaches:** A laser needs more atoms up than down (L5 outcome on inversion, concepts on three levels and mirrors); laser light is one colour, in step and in one direction (L4 outcome); how masers did it first with microwaves.
   - **Build:** Atom particles with energy levels, wave pulse bouncing, pump and mirror controls, three-level toggle. L.
   - **Reuse:** particle box; wave/field engine.
   - **Care:** Atoms and waves are drawn as small balls and sheets, which they are not. Say "this is a picture of the idea; the real thing is quantum and cannot be drawn". Show the activity "Beans on steps" as a side panel.

3. **Name:** The rope that fits
   - **Kind:** SIM
   - **Shows:** A rope fixed at both ends that the child shakes, with the shapes that settle steady.
   - **Child can:** Drag the shake rate; find the rates where the rope settles into one, two or three humps; change the rope's length; compare with a guitar string.
   - **Teaches:** Only certain waves fit between two ends, as a laser's two mirrors choose their light (L5 experiment "The Rope That Fits Test"; project on a one-string instrument; challenge "Tune the rope").
   - **Build:** Standing wave on a string with a driver. S.
   - **Reuse:** wave/field engine.
   - **Care:** The far end does not move; say it fixes the shape, as the L5 big question notes.

4. **Name:** A torch and a laser spreading
   - **Kind:** SIM
   - **Shows:** A torch, a laser and a wall at a slider distance.
   - **Child can:** Move the wall; watch the torch spot spread and dim; add a narrow tube or a colour filter to the torch and see the cost in brightness; compare with the laser's small spot.
   - **Teaches:** A torch beam spreads; making it narrow or one colour throws light away; laser light stays together (L4 outcomes; experiment "The Spreading Spot Test").
   - **Build:** Cone of light, spot size and brightness readout. S.
   - **Reuse:** ray optics bench.
   - **Care:** A laser also spreads a little; show a small cone. Eye safety banner: never look into a laser or point one at any living being, however weak it looks.

### light.light-carries-messages — Light carries messages (L4, L5)
**Verdict:** ★★ Total internal reflection and a cable crossing the sea are best seen; the blink code and Morse parts are flat tasks.

1. **Name:** Light trapped in glass
   - **Kind:** SIM
   - **Shows:** A glass thread (fibre) with a bright core and a cladding, and a water jet or a tumbler wall.
   - **Child can:** Aim a beam in at different angles; watch it leave at a steep angle and be trapped at a shallow one; bend the fibre; touch a wet finger to a tumbler wall and see the mirror break; widen the core and watch a flash smear.
   - **Teaches:** Light stays inside glass by total internal reflection (L4 experiment "Light in a water jet"; L5 experiments "The Silver Wall Test", "The Clear Ruler Test"); why a cladding and a thin core are needed.
   - **Build:** Ray tracing in a bent tube with critical-angle logic, a smear display for wide cores. M.
   - **Reuse:** ray optics bench.
   - **Care:** Light in a fibre is infrared and invisible; the screen says the colour shown is for the child to see. Do not say light "bounces off a mirror inside": no silver is there.

2. **Name:** A phone call crosses the sea
   - **Kind:** WALK
   - **Shows:** A globe with a route from Chennai to New York: phone, mobile tower, city fibre, a landing station, an undersea cable with amplifiers, and back up again; a signal strength bar that halves every 15 km and is topped up.
   - **Child can:** Slide along the route; tap each stage to see what the message is made of there (air, current, numbers, radio, light); turn off the amplifiers to see the signal fade away; switch to a satellite route and see the delay.
   - **Teaches:** A message changes form along its path; a light signal fades by the same fraction each kilometre (L5 outcomes; activity "The Fade Staircase", "Draw a message's journey"; project "The Delay Diary").
   - **Build:** Earth globe with cable route, stage cards, fading signal graph, amplifier markers. M.
   - **Reuse:** Earth globe.
   - **Care:** Cable routes are shown as one example and are simplified; say that many cables run in many places. Credit the people who made fibre optics work, with both sides of the credit debate noted.

3. **Name:** Seeing the horizon: why signal fires climbed hills
   - **Kind:** SIM
   - **Shows:** A curved Earth with two hilltops, a signal lamp on one and an observer on the other.
   - **Child can:** Raise the lamp and the observer; find the height at which they can see each other over the curve; add a tall lighthouse.
   - **Teaches:** Light goes in straight lines, so sender and receiver must see each other (L4 concept on beacons, horizon and line of sight; activity "Straight-line cards").
   - **Build:** Circle Earth with exaggerated curve, line-of-sight test. S.
   - **Reuse:** Earth globe.
   - **Care:** The curve is exaggerated by the scale; the screen says so. Refraction by air extends the range a little.

### light.light-fingerprints — Light fingerprints, spectra (L5)
**Verdict:** ★★ A spectroscope and energy steps in atoms are the idea; the line patterns are flat once learned, but the move from atom steps to lines to the Sun is best shown as a working instrument.

1. **Name:** A spectroscope bench
   - **Kind:** SIM
   - **Shows:** A lamp, a slit, a grating (an old disc) and a screen; a row of lamps and gas tubes to choose from.
   - **Child can:** Pick a bulb, a candle, a sodium lamp, a neon tube or the Sun; widen or narrow the slit; see a smooth band or separate lines; swap a cooler gas in front of a glowing source and see dark lines appear in the same places.
   - **Teaches:** Glowing solids give a smooth band, thin gases give separate lines, a cooler gas takes away the same lines; each element has its own pattern (L5 outcomes; experiments "The Disc Spectrum Survey", "Does the width of the slit matter?"; game "Name That Fingerprint"). How Cecilia Payne and Meghnad Saha found what stars are made of.
   - **Build:** Grating dispersion with preset line lists for six elements, slit width blur, a source selector. M.
   - **Reuse:** ray optics bench; colour engine.
   - **Care:** Line positions must be correct (use real wavelength tables). Screen colours of lines are only on-screen approximations of real light.

2. **Name:** Steps inside an atom
   - **Kind:** SIM
   - **Shows:** A hydrogen-like atom drawn as a small nucleus with three or four energy steps, and an electron that can be lifted or dropped.
   - **Child can:** Hit the atom with energy (heat or light); watch the electron jump up and fall to a lower step, sending out a bit of light of one colour; see the matching line appear on a spectrum strip; add energy of the wrong size and see nothing happens.
   - **Teaches:** The lines come from fixed steps of energy inside each atom (L5 concepts; activity "Line-maker beans").
   - **Build:** Energy-level diagram with an atom view, jump animation, spectrum strip. M.
   - **Reuse:** particle box.
   - **Care:** The planet-like picture of electrons is wrong in detail; the screen says the steps are real and the orbit picture is only a help. Do not show a tiny solar system.

### light.light-in-space — Light in the solar system (L4)
**Verdict:** ★★★ Distance, brightness, phases, earthshine and why empty space looks black are all spatial, and a flat picture invites the wrong ideas on all of them.

1. **Name:** Sunlight thins with distance
   - **Kind:** SIM
   - **Shows:** The Sun with a window of light that spreads to an area at each planet; squares counted at each distance.
   - **Child can:** Slide a card from Mercury to Neptune; the same beam covers 4 squares at twice the distance, 9 at three times; read the sunlight strength and the travel time of light in minutes and hours.
   - **Teaches:** Twice as far, a quarter as bright (L4 outcome); how much sunlight each planet receives and how long light takes to arrive (activity "A planet string").
   - **Build:** Sun, planet markers on a scaled line, a spreading cone with grid, readouts. M.
   - **Reuse:** orbit engine; ray optics bench.
   - **Care:** Distances and sizes cannot both be true in one picture; the screen says "distances to scale, sizes not". Do not suggest that sunlight "gets used up".

2. **Name:** Half lit, always
   - **Kind:** SIM
   - **Shows:** The Sun, the Earth, the Moon, and Venus, each with a lit half and a dark half, plus a small panel showing what Earth sees.
   - **Child can:** Drag the Moon or Venus around its orbit and watch the view from Earth change from new to full, crescents to gibbous; toggle the view from the Sun to see the half lit side.
   - **Teaches:** Half of every world is lit; we see only part of it; Venus shows phases (L4 concepts). Earthshine as light that has bounced twice.
   - **Build:** Orbits, lit-sphere shaders, an Earth-view camera, an earthshine toggle. M.
   - **Reuse:** orbit engine.
   - **Care:** The phases are not caused by Earth's shadow, and the screen must say so (an eclipse is different). Not to scale in size and distance; say so on screen.

3. **Name:** Light you can only see when it's sent to your eye
   - **Kind:** SIM
   - **Shows:** A dark room with a beam of torch light crossing it; a ball in the beam; a smoke or chalk-dust control.
   - **Child can:** Switch the torch; see no beam in clean air; add dust and see the beam; put the ball in and see it light up; move the eye to see from the side or head-on.
   - **Teaches:** Light is seen only when something sends it to the eye, so space between the Sun and the Moon looks black (L4 experiment "The Ball in the Beam Test").
   - **Build:** Volumetric beam with dust scattering, a ball, a camera. S.
   - **Reuse:** ray optics bench; particle box.
   - **Care:** Space has some dust and gas, and the Sun's light is there; the screen says "the beam is there but you cannot see it from here".

4. **Name:** Sunlight crossing the solar system
   - **Kind:** WALK
   - **Shows:** A pulse of light leaving the Sun and passing each planet at its true travel time, with a clock.
   - **Child can:** Play, pause and change speed; tap a planet to read the time light takes to reach it.
   - **Teaches:** Sunlight takes minutes to hours to cross the solar system (L4 concept; also the L3 what-is-light scenes).
   - **Build:** Orbit engine with a moving pulse and clock. S.
   - **Reuse:** orbit engine.
   - **Care:** Planet sizes are not to scale; say so.

### light.light-sources — Light sources (L1, L2)
**Verdict:** ★★ The Moon is not a lamp is the key mistake; a little 3D space scene fixes it better than a flat picture. The rest is hands-on.

1. **Name:** Light maker or not?
   - **Kind:** SIM
   - **Shows:** A dark room with a torch, a lamp, a diya, a steel spoon, a mirror, the Moon in a window, a phone screen and a firefly.
   - **Child can:** Switch the room light off; tap each thing to see whether it still glows; turn the torch on to see the spoon shine back; sort into "makes its own light" and "only sends light back".
   - **Teaches:** A light source makes its own light; shiny things only send it back (L1 outcomes; experiment "Light Maker or Not?"; game "Yellow Paper, Dark Paper").
   - **Build:** A room scene with toggled lights and reflective items. S.
   - **Reuse:** shadow rig.
   - **Care:** Never show the child looking at the Sun; the Sun appears as a card, not a scene. Do not imply a screen is not a source.

2. **Name:** How moonlight reaches the floor
   - **Kind:** SIM
   - **Shows:** The Sun, the Moon and an Earth window with a room and its floor; arrows of light in two bounces.
   - **Child can:** Drag the Moon through the sky; the lit side faces the Sun; light goes from Sun to Moon to floor; make the Moon dark grey rock or white paper; slide the albedo and see the floor brighten.
   - **Teaches:** The Moon is not a light source; it sends back sunlight (L2 outcome; experiments "The Paper Moon Test"; activity "Arrows of Light").
   - **Build:** Sun, Moon, an Earth-side room, lit hemisphere shader, a two-bounce ray path. M.
   - **Reuse:** orbit engine; ray optics bench.
   - **Care:** Sizes and distances are not to scale. The Moon sends back only about one tenth of the sunlight; show that.

---
### light.light-tricks — Light as a wave: diffraction, interference, holograms (L5)
**Verdict:** ★★ Spreading after a gap and fringes are wave facts that move and add; a live ripple-to-light scene is much clearer than a drawing. The hologram and stage-trick parts are not worth a scene.

1. **Name:** The gap and the wave
   - **Kind:** SIM
   - **Shows:** A wave of one colour meeting a barrier with a gap, and a screen behind showing the spread.
   - **Child can:** Narrow or widen the gap; change the colour (red spreads more than violet); swap the gap for a cloth weave (fine, coarse) and see the cross of spots grow wider for a finer weave; make the gap many gaps (a grating) and see each colour go its own way.
   - **Teaches:** A narrower gap spreads light more; red spreads more than blue; many evenly spaced gaps send each colour in a sharp direction (L5 outcomes; experiments "The Cloth Window Test", "The Red and Blue Lamp Test"; game "The Spread Cards"; also why a disc shows rainbows).
   - **Build:** Single and multiple slit diffraction patterns on a screen, wavelength and gap sliders, a weave preset. M.
   - **Reuse:** wave/field engine.
   - **Care:** This is a model; pattern shown is for ideal slits. Say so.

2. **Name:** Two openings, one lamp
   - **Kind:** SIM
   - **Shows:** A lamp, a card with two openings and a screen with bright and dark bands; photons landing one at a time as dots can be switched on.
   - **Child can:** Move the openings closer or farther; change colour; switch to two separate torches and see the bands vanish; switch to one dot at a time and watch the pattern build up.
   - **Teaches:** Waves add where in step and cancel where not (L5 concepts on Young's test; activity "Two Torches Never Cancel"); the one-photon-at-a-time version is raised in the L5 big question.
   - **Build:** Two-slit pattern with a dot-by-dot mode. M.
   - **Reuse:** wave/field engine (shared with the what-is-light double-slit scene).
   - **Care:** Do not draw each photon as a tiny ball choosing a slit; the screen says "the dots land where the pattern allows, and we do not know which opening each used".

3. **Name:** A colour that moves with the angle
   - **Kind:** SIM
   - **Shows:** A thin film (soap film or peacock feather barb) lit by a lamp, seen by a movable eye.
   - **Child can:** Tilt the film; change its thickness; see the colour change as light from the front and back surfaces add or cancel for different colours; swap to a feather or a disc.
   - **Teaches:** Many living beings make colour from layers, not pigment, and the colour changes with the viewing angle (L5 outcomes; project "The Colour That Moves Diary").
   - **Build:** Thin-film interference colour by angle and thickness, simple feather mesh. M.
   - **Reuse:** wave/field engine; colour engine.
   - **Care:** Only the main colour is shown; real films show higher orders. Say so.

### light.living-light — Living light (L3, L4, L5)
**Verdict:** ★★★ Deep-sea light, flashing together and bacteria counting a crowd are all things a child cannot watch at home; there is a lot of room for scenes here.

1. **Name:** Dive into the dark sea
   - **Kind:** WALK
   - **Shows:** A vertical column of sea from the surface to 2,000 metres, with the sun colours fading with depth (red first, blue last), and glowing animals at different depths.
   - **Child can:** Slide the depth; watch the light fade to blue and then dark; switch on a "my own lamp" light; tap animals that glow and see what each uses its glow for (talk, catch food, hide, scare off an attacker).
   - **Teaches:** Most deep-sea beings make light, mostly blue because blue travels furthest in sea water (L3 concepts "The deep sea", "Four jobs for light"; L4 outcome on blue light; L5 concept that on land few do).
   - **Build:** Depth column with fading colour, a handful of animal meshes, labels. L (animals), M with the existing model.
   - **Reuse:** existing model: Deep-sea anglerfish (for the VIEW below); colour engine; particle box.
   - **Care:** Animal models must be drawn from real specimens; show the sea life as living beings with names, not as monsters. Depths for colours are approximate; say so.

2. **Name:** The anglerfish up close
   - **Kind:** VIEW
   - **Shows:** The Sketchfab model "Deep-sea anglerfish".
   - **Child can:** Turn it, tap the lure, jaws, eye and body; switch on the lure's glow.
   - **Teaches:** One way a being uses living light: a lure to catch food (L3 concepts; challenge "Invent a Deep-Sea Creature").
   - **Build:** existing model: Deep-sea anglerfish. Add a glow overlay if the model allows. S.
   - **Reuse:** existing model: Deep-sea anglerfish.
   - **Care:** Check the model's licence and credit. The model is not to scale; say its real size (a few centimetres to a hand). Bacteria in the lure are a partner, not a possession.

3. **Name:** Fireflies flashing together
   - **Kind:** SIM
   - **Shows:** A tree at night with many fireflies, each with its own flash clock.
   - **Child can:** Slide how strongly each firefly is nudged by its neighbours' flashes; slide the starting spread of timing; watch some fireflies drift into step with no leader; add a "trickster" that flashes at the wrong time.
   - **Teaches:** A crowd can agree without anyone in charge (L4 concepts "Fireflies that flash together"; game "Flash Together"; challenge "Fireflies in Step").
   - **Build:** Many points with a phase clock and coupling rule, glow particles. M.
   - **Reuse:** particle box.
   - **Care:** Not every firefly species synchronises; the screen says some kinds do and some do not. Do not show fireflies as lamps that are "told" to flash.

4. **Name:** Belly lights: the vanishing fish
   - **Kind:** SIM
   - **Shows:** A fish seen from below against the faint blue light from above; the fish has lights on its belly.
   - **Child can:** Slide the belly lights' brightness up and down; a hunter below sees the fish stand out when lights are off, or vanish when matched; change depth to change the brightness of the background.
   - **Teaches:** Belly lights (counter-illumination) are a way to hide (L3 activity "The Vanishing Fish", concept "Four jobs").
   - **Build:** Fish silhouette, background gradient, brightness match readout. S.
   - **Reuse:** colour engine.
   - **Care:** A real fish adjusts brightness by itself; do not suggest it chooses by sums. Say it is a model.

5. **Name:** Bacteria that count the crowd
   - **Kind:** SIM
   - **Shows:** A flask of glowing bacteria that each release a signal molecule.
   - **Child can:** Slide the number of bacteria; watch the signal molecules build up in the water; at a certain crowd size all switch on and glow together; add a squid and see the light organ.
   - **Teaches:** A crowd can switch on a glow that one bacterium cannot (L4 outcome on glowing bacteria that count each other; activity "The Crowd and the Signal").
   - **Build:** Particle bacteria, signal molecules, threshold glow. M.
   - **Reuse:** particle box; cell viewer.
   - **Care:** Bacteria do not "count" in any thinking way; say the crowd's signal level triggers a change in each one.

6. **Name:** Which glow? Lamp on, lamp off
   - **Kind:** SIM
   - **Shows:** Three objects: a highlighter line, a glow-in-the-dark star, and a glowing living thing, in a dim room with a UV or blue lamp.
   - **Child can:** Switch the lamp on and off; the highlighter glows only when lit, the star glows on after, the living glow needs no lamp; move the wavelength of the lamp and see which glows brighter; see why the glow has a longer wavelength than the light that feeds it.
   - **Teaches:** Fluorescence, phosphorescence and bioluminescence look alike; one test tells them apart (L5 outcomes; experiment "Three Kinds of Glow"; game "Which Glow?" at L4).
   - **Build:** Room, three materials with different decay rules, a lamp and wavelength slider. M.
   - **Reuse:** colour engine.
   - **Care:** UV lamps are not safe to point at the eyes; the screen says so. Phosphorescence "stored" light can fade at different rates; real values vary.

### light.reflection — Reflection (L3, L4)
**Verdict:** ★★★ Mirrors and the paths of light need angles and views that move; this is a core ray-optics topic with plenty to do.

1. **Name:** Bounce the beam
   - **Kind:** SIM
   - **Shows:** A torch, a mirror, a wall, a normal line and two arcs for the angles; a viewing eye.
   - **Child can:** Drag the torch and the mirror; the beam bounces off at the same angle it came in; move the eye to see where the image seems to be, behind the mirror at the same distance; write mirror text.
   - **Teaches:** Light leaves a mirror at the same angle it arrives; a mirror makes an image that seems to be behind it (L3 outcomes; experiment "Catch the Beam"; activities "How Big a Mirror Do You Need?", "Sunlight Postman").
   - **Build:** Reflection rays with draggable mirror, a virtual image drawn as a ghost, angle readout. M.
   - **Reuse:** ray optics bench.
   - **Care:** The image is not behind the mirror in any real sense; show it as a dotted ghost. A mirror does not swap left and right; it swaps front and back; the screen says this.

2. **Name:** Two mirrors, many toys
   - **Kind:** SIM
   - **Shows:** Two mirrors hinged at a slider angle and a toy between them, with all the images drawn.
   - **Child can:** Close the angle from 180 to 30 degrees and count the images; place the toy; look into the corner to see the endless corridor at 0 degrees; tap "kaleidoscope" to see a pattern.
   - **Teaches:** The number of images from two mirrors depends on their angle (L3 experiment "How Many of Me?"; project "Make a Kaleidoscope").
   - **Build:** Image formation by repeated reflection with an angle slider. M.
   - **Reuse:** ray optics bench.
   - **Care:** Two parallel mirrors do not give an endless corridor in real life (the images dim and curve); the screen shows the fade and says the endless picture is an idea.

3. **Name:** Smooth or rough?
   - **Kind:** SIM
   - **Shows:** A magnified surface with bumps and parallel rays arriving; a toggle between smooth, rough and polished.
   - **Child can:** Zoom in; slide the bump size; tilt the surface to a low angle (a road at night, wet or dry); watch every surface turn into a mirror at a low angle; add wax, water or tape to fill the dents.
   - **Teaches:** A rough surface still obeys the rule of reflection at each bump, and scatters light everywhere (L4 outcomes, concepts; experiments "Where Does the Bounce Go?", "Make a Dull Thing Shine"; also used in properties L1 "why a smooth thing shines").
   - **Build:** Height-field surface with rays, bump slider, view angle. M.
   - **Reuse:** ray optics bench.
   - **Care:** The bump size must be compared with the wavelength; the screen says a surface counts as smooth only if bumps are much smaller than the wave.

4. **Name:** Periscope and corner reflector
   - **Kind:** SIM
   - **Shows:** A milk-carton periscope with two mirrors, and a second scene with two mirrors at a right angle sending a beam straight back.
   - **Child can:** Tilt each mirror; follow the beam up and across; look through the periscope over a wall; swap in a corner reflector and send a beam in from any direction to see it return along the same line.
   - **Teaches:** Two bounces turn the beam twice; a corner reflector sends light straight back (L4 outcomes; project "Milk-Carton Periscope"; experiment "Send It Straight Back"; activity "Dusk Reflector Hunt").
   - **Build:** Two flat mirrors, tilt controls, rays, corner geometry. S.
   - **Reuse:** ray optics bench.
   - **Care:** None beyond keeping the right angle between the mirrors exact in the corner case.

5. **Name:** Bowl mirror: gather or spread
   - **Kind:** SIM
   - **Shows:** A curved mirror (the inside of a steel katori and the back of it) and parallel rays.
   - **Child can:** Switch between inside and back; slide the curvature; watch parallel rays meet at a focus or spread; place an object and see the image flip or stay upright.
   - **Teaches:** Curved mirrors gather or spread light (L4 concepts; activity "Steel Katori Beam"; challenge "Wide-View Shop Mirror"); same idea behind reflecting telescopes.
   - **Build:** Curved mirror rays with focus point, object and image. M.
   - **Reuse:** ray optics bench.
   - **Care:** A simple circular mirror has a blur (spherical aberration) away from the axis; the screen says the rays are drawn near the axis.

### light.refraction — Refraction (L3, L4, L5)
**Verdict:** ★★★ Bending, total internal reflection and lenses at every age are about angles and shapes; a ray bench with sliders is the right tool and the child can then reuse it for eyes, telescopes and fibres.

1. **Name:** The broken pencil and the shallow pool
   - **Kind:** SIM
   - **Shows:** A glass of water with a pencil, a coin on the bottom and an eye you can move.
   - **Child can:** Move the eye; the pencil looks bent only above the surface line; the coin looks shallower; add more water; swap the water for oil or honey.
   - **Teaches:** Refraction is light bending going from one see-through material into another; things in water are not where they seem (L3 outcomes; experiments "The Broken Pencil", "The Appearing Coin"; challenge "Spear the Coin" where the child learns to aim at where it actually is).
   - **Build:** Tank with refracted rays from the pencil to the eye, a draggable eye. M.
   - **Reuse:** ray optics bench.
   - **Care:** The pencil is not bent; the ray path is. Show both: the real pencil and the apparent one.

2. **Name:** The rule of the bend
   - **Kind:** SIM
   - **Shows:** A beam entering a block of air, water, glass or diamond, with the normal line and two angles shown on a protractor.
   - **Child can:** Slide the angle in; choose the material (refractive index); watch the angle out change; push the angle until the beam cannot leave (total internal reflection); switch to a fish looking up through the round window of the water surface.
   - **Teaches:** Light bends toward the normal when it slows and away when it speeds; the bigger the refractive index, the bigger the bend; total internal reflection (L4 outcomes; experiment "Measure the Bend"; activities "The Water Mirror"; L5 big question on the fish's window). L5 adds the lifeguard's quickest path.
   - **Build:** Snell's law rays at an interface, protractor, material list, fish-window preset. M.
   - **Reuse:** ray optics bench.
   - **Care:** Light does not "decide" the quickest path; say it is what the rule gives. Show angles measured from the normal, not from the surface.

3. **Name:** Make a lens
   - **Kind:** SIM
   - **Shows:** A lens whose front and back curves can be changed, a far torch, and a screen.
   - **Child can:** Slide the curve to be more or less round; watch the focus move nearer for a rounder lens; change the lens material; drop in an object and see where the picture lands; flip to a hollow lens to see rays spread; read the power in dioptres at L5.
   - **Teaches:** The more sharply a lens curves, the nearer it brings light to a focus (L5 outcomes; experiment "The Water Lens Rule Test"; L4 concepts "bulging and hollow lenses"; L3 water-drop magnifier). Powers of two lenses add. The eye in light.how-we-see shows the same bench.
   - **Build:** Thick-lens ray model with two surface curves, focal length and power readouts. M.
   - **Reuse:** ray optics bench (shared with light.how-we-see scene 3).
   - **Care:** The L3 version must keep the words simple; the thin-lens rule is only a good model near the axis. Show spectacle powers as a tool, not a diagnosis.

4. **Name:** Telescope and microscope from two lenses
   - **Kind:** SIM
   - **Shows:** Two lenses on a rail, an object far or near, and the final picture.
   - **Child can:** Slide each lens; find where the far view appears upside down and larger; swap one lens for a very small strong one to get a microscope; see the limit around 200 nanometres.
   - **Teaches:** Two lenses make a telescope or a microscope (L4 project "Two-Lens Telescope"; L5 challenge "Build a two-lens telescope", concepts on drop microscope and the 200 nm limit).
   - **Build:** Two-lens ray model on a rail with magnification readout. M.
   - **Reuse:** ray optics bench.
   - **Care:** Who invented the telescope is argued; the screen says so and does not name one person. Chromatic blur is shown as a toggle for L5.

5. **Name:** The shimmering road
   - **Kind:** SIM
   - **Shows:** A hot road with layers of warm and cool air, and a ray from the sky heading down.
   - **Child can:** Slide the road's temperature; watch the ray curve gently upwards through layers and reach the eye, making a patch of sky look like water on the road; move the eye lower or higher.
   - **Teaches:** Mirages are light bending a little at a time through air layers (L4 concept "Mirages and shimmering roads"; activity "Shimmer Watch").
   - **Build:** Layered refractive index, curved ray, a road. S.
   - **Reuse:** ray optics bench.
   - **Care:** It is not a reflection from water; the screen says the bending is smooth.

6. **Name:** A galaxy in a wine glass: gravity's lens
   - **Kind:** SIM
   - **Shows:** A distant star, a heavy galaxy in the middle, and an observer, with light bent round the mass.
   - **Child can:** Drag the heavy galaxy across the line; see a ring or arcs of the far star; change the mass.
   - **Teaches:** Gravity bends light too (L3 concept and activity "A Galaxy in a Wine Glass").
   - **Build:** Simple lensing deflection map with an image of arcs. M.
   - **Reuse:** orbit engine; ray optics bench.
   - **Care:** Gravitational lensing is not the same as lens refraction; the screen says "it looks similar but the cause is different: space is bent". Keep it a nice-to-have.

### light.shadows — Shadows (L2, L4, L5)
**Verdict:** ★★★ The Sun's height, the day and the season, tilt of a sundial and eclipses all need a lamp or Sun that moves in space; the shadow rig and a sky scene tell it in ways a flat chart cannot.

1. **Name:** Toy, torch and wall
   - **Kind:** SIM
   - **Shows:** A torch, a toy and a wall; the shadow it casts.
   - **Child can:** Drag the toy toward the torch (shadow grows) or toward the wall (shrinks); add a second torch to count two shadows; change the torch size to see sharp or fuzzy edges; make a shadow puppet from a card shape.
   - **Teaches:** A shadow needs a light, a blocker and a surface; nearer the light, bigger shadow (L2 outcomes; experiments "Near or Far", "Two Lights"; activities "Make a Card Shadow Puppet"). L4 adds that sunlight gives a shadow of the same size as the thing.
   - **Build:** Lamp, blocker, wall, shadow render, a second lamp. S.
   - **Reuse:** builds the shadow rig (used by the next scenes).
   - **Care:** Show the shadow as absence of light (the rays are blocked); the rays are drawn lightly so the child sees why the shadow forms.

2. **Name:** The Sun's height and the shadow's length
   - **Kind:** SIM
   - **Shows:** A stick on the ground under a Sun on a dial, with its shadow and a shadow-length number; a small Earth globe showing the position.
   - **Child can:** Slide the time of day; slide the day of the year; slide the latitude (pick Chennai, Delhi, Leh, Dibrugarh); watch the noon shadow shorten, point east or west or flip, and vanish on a zero-shadow day; read the Sun's height angle; draw a scale triangle.
   - **Teaches:** A low light makes a long shadow; shadows point west in the morning and east in the evening; the shortest shadow marks local noon; zero-shadow days between the tropics (L4 concepts; L5 outcomes on shadow number, the Sun's height angle, and the noon Sun at five Indian towns; experiment "Two sticks, one number"). L2 uses only the time slider.
   - **Build:** Sun position from latitude, day and time; stick shadow; globe inset; angle and shadow-number readouts. M.
   - **Reuse:** shadow rig; Earth globe; orbit engine.
   - **Care:** The Sun's height is changed by the Earth's tilt, not distance; the screen says so. Never look at the Sun; the Sun is drawn as a marker.

3. **Name:** A sundial that keeps even time
   - **Kind:** SIM
   - **Shows:** A flat dial with a stick (gnomon) on it, which can be upright or tilted; the hours marked as shadow lines.
   - **Child can:** Tilt the stick to point at the Pole Star; watch hour lines spread evenly only when the tilt equals the latitude; move to Chennai and Jaipur and see the tilt change; slide the date and see the dial run ahead or behind a clock (up to about 16 minutes).
   - **Teaches:** A tilted stick makes an even clock; the tilt equals latitude; a sundial and a clock differ by the equation of time and by longitude (L5 outcomes; project "A paper sundial against your watch"; activity "One clock or two?").
   - **Build:** Sundial with tilt control, latitude and date sliders, an hour-line readout. M.
   - **Reuse:** shadow rig; Earth globe.
   - **Care:** Say clearly that Indian Standard Time is set by one longitude; Dibrugarh and Dwarka differ by about an hour and three quarters by the sun. Give both views on whether India should have two times (the digest lists it).

4. **Name:** Samrat Yantra of Jaipur
   - **Kind:** VIEW
   - **Shows:** A model of the great stone sundial at Jantar Mantar with its steps, the long tilted edge and the curved scales.
   - **Child can:** Turn it; slide the time and watch the shadow cross the scale; tap a part to read its name and use.
   - **Teaches:** A bigger sundial reads smaller pieces of time (L5 concept; Jaipur example), and that people built instruments to measure the sky.
   - **Build:** Hand-built mesh of the steps and quadrants, a shadow from a Sun slider. M.
   - **Reuse:** shadow rig.
   - **Care:** Credit Maharaja Jai Singh II and the builders; the real instrument has many more scales; the screen says this is a simple model.

5. **Name:** Eclipse shadows
   - **Kind:** SIM
   - **Shows:** The Sun, the Earth and the Moon with the Moon's shadow cone (dark umbra and paler penumbra) and the Earth's shadow cone.
   - **Child can:** Drag the Moon along its orbit; see when its shadow touches the Earth (solar eclipse) and when the Moon enters Earth's shadow (lunar eclipse); see why most months have no eclipse because the Moon's path is tilted; switch between "side view" and "view from the ground".
   - **Teaches:** An eclipse is a shadow (L4 outcome; activity "Eclipses on a table: a torch, an orange and a marble"). Safe eclipse watching.
   - **Build:** Light cones, umbra and penumbra, a tilted lunar orbit, ground view. L.
   - **Reuse:** orbit engine; shadow rig.
   - **Care:** The Earth-Moon sizes and distances cannot both be to scale; say so. Phases are not caused by the Earth's shadow; make this clear next to the lunar eclipse. Warn: never look at the Sun, even in an eclipse, without proper eclipse glasses.

### light.transparent-opaque — Transparent, translucent and opaque (L2, L3, L4)
**Verdict:** ★★ Layers, scattering and polarising filters are things light does inside a material; the inside is hidden, so a see-inside view helps.

1. **Name:** Layers and light
   - **Kind:** SIM
   - **Shows:** A torch, a stack of sheets (paper, tissue, polythene) and a screen; a bar showing how much light is left.
   - **Child can:** Add layers one at a time; watch the share of light fall by the same fraction at each layer (a half, a quarter, an eighth); swap the material; see a drawing behind a pile fade from sight while the glow stays.
   - **Teaches:** More layers let less light through; each layer takes the same share (L2 outcomes; experiments "The Layer Test", "The Milk Cloud"; L4 outcome on fading in steps).
   - **Build:** A stack with per-layer transmission and a light meter. S.
   - **Reuse:** ray optics bench.
   - **Care:** Light that is stopped becomes heat or is scattered; the screen says it is not "used up".

2. **Name:** The four fates of light
   - **Kind:** SIM
   - **Shows:** A slab of material with light arriving; each ray can bounce, be soaked up, be scattered inside or pass on, shown in four colours; a zoom to the inside showing many tiny edges.
   - **Child can:** Switch the slab between clear glass, frosted glass, paper, metal and sugar crystals; fill the tiny gaps with oil or water and see the scattering drop; pile up clear crystals and see them turn white.
   - **Teaches:** Translucent things scatter light at many tiny edges; filling the gaps makes them clearer; a heap of clear crystals looks white (L3 concept and experiment "The Oil Spot Window"; L4 outcomes and activity "Ten Light Balls").
   - **Build:** Slab with random scatterers, rays with interaction outcomes, a refractive-index setting. M.
   - **Reuse:** particle box; ray optics bench.
   - **Care:** Share of light adds to all of it; show the four shares always summing to 100.

3. **Name:** The marble that vanishes in honey
   - **Kind:** SIM
   - **Shows:** A clear marble in a liquid whose refractive index can be changed, with a pattern behind it.
   - **Child can:** Slide the liquid's refractive index; watch the marble's edge fade as the index matches the marble's; swap marble and liquid (diamond in honey does not vanish).
   - **Teaches:** We see a clear thing only where it bends or bounces light at its edges (L4 outcomes; experiment "The Vanishing Glass"; challenge "Vanish the Marble").
   - **Build:** A refracting sphere rendered with an index slider, a background pattern. M.
   - **Reuse:** ray optics bench.
   - **Care:** The marble does not disappear in real life unless the match is exact; the screen says close match makes a faint outline.

4. **Name:** Two gates for light
   - **Kind:** SIM
   - **Shows:** A light wave vibrating in many directions, two polarising filters in a row, and a screen.
   - **Child can:** Rotate the second filter; see the light dim to nothing at a right angle and return at parallel; add a third filter between them and see light come back; look at glare and a phone screen through the filter.
   - **Teaches:** Two see-through filters together can make darkness (L4 outcome and experiment "Two Gates for Light"; concepts on polarised light all around us).
   - **Build:** Wave with a direction of vibration, filters, brightness readout. M.
   - **Reuse:** wave/field engine.
   - **Care:** Draw the wave's direction as a picture of the idea; say real light is a field, not a rope. Be gentle with the three-filter result, which surprises people; explain it.

### light.what-is-light — What is light? (L3, L4, L5)
**Verdict:** ★★★ The speed of light, light as a wave of fields, photons and the light-year are all too big, too small or too fast to see; a few moving scenes are the best way to meet them.

1. **Name:** The 8-minute wait
   - **Kind:** WALK
   - **Shows:** A pulse of light leaving the Sun for the Earth, the Moon and then a star, with a running clock; a ruler of how far light goes in a second, a minute, a year.
   - **Child can:** Press go; set speed to 1x, 10x or "slow to a walk"; see the pulse reach the Moon in about a second, the Earth in about 8 minutes, Jupiter in about 40; tap a star to read how old its light is; place their house at the Moon.
   - **Teaches:** Light takes time; looking far is looking back in time (L3 outcomes; activity "The 8-Minute Wait"; "Old Starlight Walk"; game "How Old Is This Light?").
   - **Build:** Scaled line with pulse, clock and a few markers. S.
   - **Reuse:** orbit engine.
   - **Care:** Distances and body sizes are not to scale together; say so. Do not say light "flies like a ball".

2. **Name:** Rømer's late moon
   - **Kind:** SIM
   - **Shows:** The Sun, the Earth in orbit, Jupiter and its moon Io going in and out of Jupiter's shadow, and a clock on Earth.
   - **Child can:** Run time forward; the Earth's distance from Jupiter changes; Io's eclipse times arrive earlier when the Earth is closer and later when farther; read the total delay (about 16 minutes across the orbit).
   - **Teaches:** How Rømer found that light is not instant (L3 outcomes; activity "The Late Moon").
   - **Build:** Orbits with scaled distances, eclipse timing, a clock. M.
   - **Reuse:** orbit engine.
   - **Care:** The orbits are drawn with true proportions but the bodies are enlarged; say so. Credit Rømer, and note Fizeau and Galileo's attempts.

3. **Name:** A wave of electric and magnetic fields
   - **Kind:** SIM
   - **Shows:** A light wave travelling through space drawn as arrows of electric field (up and down) and magnetic field (sideways), at right angles to each other and to the direction of travel.
   - **Child can:** Turn it; slide the wavelength to move from radio to light to X-ray; switch to a polarised or unpolarised view; see a charge shaken at one end and the wave leaving.
   - **Teaches:** Maxwell found that light is a wave of electric and magnetic fields (L5 outcome); Hertz and J. C. Bose made such waves and showed they act like light; light needs no material to travel in (L3 and L5). Links to the wave scene in light.invisible-light.
   - **Build:** Field arrows on a travelling wave, shaken charge, view controls. M.
   - **Reuse:** wave/field engine.
   - **Care:** The arrows are a picture of field strength at points, not of things that move; the screen says "we cannot say what a field is made of" as the digest does.

4. **Name:** One photon at a time through two slits
   - **Kind:** SIM
   - **Shows:** A card with two openings and a screen that collects light dots.
   - **Child can:** Reduce the lamp until single dots arrive; watch the bands build up over many dots; close one opening and watch the bands vanish; ask the scene "which opening?" and see the pattern change when it is checked.
   - **Teaches:** Light shows both wave and particle behaviour (L5 outcomes; photon grain project); the same pattern as the interference scene, one packet at a time.
   - **Build:** Dot-by-dot accumulation with a probability pattern. S (on top of the two-slit scene).
   - **Reuse:** wave/field engine (shared with light.light-tricks scene 2).
   - **Care:** Do not show a ball going through one opening. Say what science does not know: what light is "really" like. Do not claim the child's eyes cause the result.

5. **Name:** Light knocks electrons out
   - **Kind:** SIM
   - **Shows:** A metal plate with electrons, a lamp of adjustable colour and brightness, and a meter.
   - **Child can:** Slide the colour (wavelength) and brightness; electrons come out only when the colour is blue enough, however bright a red lamp is; a bright blue lamp gives more electrons, a dim blue lamp fewer but just as fast.
   - **Teaches:** Light arrives in packets, and a blue packet carries more energy than a red one (L5 outcome; L3 glow star test).
   - **Build:** Plate with electron emission by energy threshold, meter, sliders. M.
   - **Reuse:** particle box; colour engine.
   - **Care:** Pictures of electrons as balls are a model. Say it is the starting evidence for photons, not the whole story.

6. **Name:** The tail that points away
   - **Kind:** SIM
   - **Shows:** A comet near the Sun with a dust tail and a gas tail, and a solar-sail spacecraft.
   - **Child can:** Slide the comet along its orbit; watch the tail always point away from the Sun, growing near and shrinking far; add a mirror sail to a spacecraft and see sunlight push it.
   - **Teaches:** Light gives a tiny push (L4 outcome; activity "Comet Tail Model"; concept "Sailing on sunlight").
   - **Build:** Comet orbit with tail directions, a sail spacecraft with force readout. M.
   - **Reuse:** orbit engine.
   - **Care:** The tail points away from the Sun, not behind the comet's path; this is the common error. Also solar wind plays a part; say so.

(The scene "Sunlight thins with distance" in light.light-in-space, scene 1, also serves the L4 "Light spreads out and gets thinner" and "Torch Spread" experiment in this topic; no separate build.)

---
### magnets.compass-and-earth — The Earth as a magnet (L4, L5)
**Verdict:** ★★★ The Earth's field wraps round a globe, dips into the ground, and comes from liquid iron deep down; none of that can be shown on a flat page.

1. **Name:** The Earth's field and the dipping needle
   - **Kind:** SIM
   - **Shows:** A globe with field loops round it and a small compass and dip needle that can be placed anywhere.
   - **Child can:** Drag the compass to any place (Chennai, Delhi, the Arctic, the Equator, Antarctica); read how strongly it points and how steeply the needle dips; toggle the field loops on or off; see the Arctic pole labelled as a magnetic south pole by a magnet's own rules.
   - **Teaches:** The Earth's field needs three numbers: strength, direction along the ground and dip (L5 concepts; activity "The tilt globe"); the needle turns but is not dragged north (L4 experiment "The Floating Needle Test").
   - **Build:** Globe, dipole field lines and a compass probe with a 3D needle. M.
   - **Reuse:** builds the magnet field engine (used by all magnet scenes); Earth globe.
   - **Care:** The Earth's field is not a perfect bar magnet and is only a hundred times weaker than a fridge magnet; the screen says field lines are a way of drawing, and the real field has bumps. The true north vs magnetic north gap is shown with a separate toggle.

2. **Name:** What fools a compass?
   - **Kind:** SIM
   - **Shows:** A room plan seen in 3D with a compass, a steel almirah, a magnet, a coil with a switch and the Earth's field as a faint background arrow.
   - **Child can:** Drag the compass around; place steel, a magnet or the coil; watch the needle turn to point along the sum of all the fields; switch the coil on and move it to cancel a steel plate's effect; turn a toy ship in a circle and read the compass errors.
   - **Teaches:** A compass shows the sum of every field at its spot (L5 outcomes; experiments "The Home Field Map", "The Table of Errors"; challenge "A compass that tells the truth beside a steel almirah"; L4 activity "Steel hunt").
   - **Build:** Vector field sum over a plane with a draggable probe, needle. M.
   - **Reuse:** magnet field engine.
   - **Care:** Vector sum is a simplification of the field of steel (induced magnetism); the screen says iron shapes the field in ways that are only roughly drawn.

3. **Name:** The churning iron inside
   - **Kind:** WALK
   - **Shows:** A cutaway Earth with a solid iron inner core, a liquid iron outer core with rising and sinking flows, and the field outside; a time slider to show the field wander and flip over thousands of years.
   - **Child can:** Slide along time; watch the pole wander; use a "flip" button to see the field weaken and reverse; slide down into the Earth and read the layers.
   - **Teaches:** The field exists only while the iron churns (L5 big question; L4 concept "the Earth's field is made by liquid iron deep inside", "reversals"); also why the compass in your hand points as it does.
   - **Build:** Cutaway sphere, flow lines in the outer core, field loop animation. L.
   - **Reuse:** magnet field engine; Earth globe.
   - **Care:** The motions are illustrative; real flows are turbulent and not fully known. The screen says "science still argues about the details". The scale of the layers should be to scale (and say it is).

4. **Name:** Stripes in the sea floor
   - **Kind:** WALK
   - **Shows:** A mid-ocean ridge with new rock forming and moving away on each side, and the rock's recorded field direction coloured as stripes.
   - **Child can:** Slide time forward; new stripes form in the middle; when the Earth's field flips the colour reverses; match the stripes on both sides.
   - **Teaches:** Rocks keep the direction of the field from the day they cooled (L4 concepts; activity "Stripes in the rock").
   - **Build:** Terrain strip with growing stripes, a flip toggle. M.
   - **Reuse:** magnet field engine; Earth globe.
   - **Care:** Time scales are not even; the screen shows rough ages. Credit the scientists the lesson names.

5. **Name:** The shield and the lights
   - **Kind:** SIM
   - **Shows:** The Earth with its field loops, a stream of charged particles from the Sun, and a green ring of aurora at each pole.
   - **Child can:** Slide the strength of the solar wind; watch the field bend it round; see the aurora brighten and move; turn the field off to see what happens.
   - **Teaches:** The field shields us and makes auroras (L5 concept "out into space where the Sun shakes it"; L3 magnets topic activity "Draw an Aurora").
   - **Build:** Particles guided by a dipole field, aurora ring. M.
   - **Reuse:** magnet field engine; Earth globe; particle box.
   - **Care:** Distances are squashed; the screen says so. The aurora is made when particles hit the air, not by the field itself.

### magnets.electricity-from-magnets — Magnets make electricity (L4, L5)
**Verdict:** ★★★ A magnet moving in a coil, a spinning loop and a push-back you can feel are all about change in a field; the child needs to move things and see the meter.

1. **Name:** Magnet through a coil
   - **Kind:** SIM
   - **Shows:** A bar magnet, a coil with a meter or an LED, and field loops through the coil.
   - **Child can:** Push the magnet in and pull it out; hold it still; move the coil instead; change the number of turns, the speed and the magnet's strength; watch the meter swing one way and then the other.
   - **Teaches:** Only a changing field makes a current; it does not matter which one moves; faster, more turns and a stronger magnet each give a larger push (L4 concepts; experiment "The Spun Motor Test"; activity "Coil and magnet with a meter"). L5 names the idea induction and Lenz's law.
   - **Build:** Magnet and coil with field-through-loop calculation, a meter, sliders. M.
   - **Reuse:** magnet field engine; circuit builder.
   - **Care:** The field is a drawing; say so. Emphasise that the magnet's strength alone gives nothing.

2. **Name:** A spinning loop is a generator
   - **Kind:** SIM
   - **Shows:** A loop between two magnet poles with a handle, a bulb or meter, a graph of voltage over time, and a torque arrow for the force you must push against.
   - **Child can:** Turn the handle by drag; the lamp lights when turning; close or open the circuit and feel (through the arrow) the extra push needed when the lamp is on; spin faster or slower; swap between a loop and a bicycle dynamo.
   - **Teaches:** A loop turning in a field gives a current that flows one way and then the other; the current pushes back, which is why it is harder to turn (L4 concepts; L5 outcomes on Lenz's law; experiments "The Stiff Shaft", "The Push-Back Test").
   - **Build:** Rotating loop, sine graph, torque indicator, drag-to-turn control. M.
   - **Reuse:** magnet field engine; circuit builder.
   - **Care:** Energy is not made; the screen shows where the turning energy goes (to the lamp). Say that a motor and a generator are the same machine run two ways.

3. **Name:** From the Sun to your lamp
   - **Kind:** WALK
   - **Shows:** A power station (steam or water turbine) joined to a generator, then the wires to a street pole and a home lamp, with an energy chain label.
   - **Child can:** Switch the source (coal, water, wind, solar for the generator comparison); step along the chain; see the turbine and generator turn; flip the lamp on at the end and see the "extra load" felt at the turbine.
   - **Teaches:** A generator passes on energy; it does not make it (L4 outcome; activities "Act it out", "The grey box on the pole"; challenge "Power for a made-up hill village").
   - **Build:** Cutaway turbine and generator, a line of poles, a home. M.
   - **Reuse:** circuit builder; magnet field engine.
   - **Care:** Do not show energy as a thing that is made or used up; it is changed. India's grid mix varies by region; use a neutral example and say so.

4. **Name:** The slow fall
   - **Kind:** SIM
   - **Shows:** A strong magnet dropped into a copper or aluminium pipe and a plastic pipe of the same size, with swirls of current drawn in the metal.
   - **Child can:** Drop the magnet down each pipe; slow it with a thicker wall; see the swirls (eddy currents) and the push-back.
   - **Teaches:** The current pushes back against the movement that makes it (L4 activity "The slow fall"; L5 Lenz's law).
   - **Build:** Falling body with a drag term that depends on the pipe material, swirls drawn as rings. S.
   - **Reuse:** mechanics engine; magnet field engine.
   - **Care:** Do not draw the swirls as little moving balls; they are a way to draw induced currents. Done as an optional extra.

### magnets.electromagnets — Electricity makes magnets (L4, L5)
**Verdict:** ★★★ A wire's circular field, a coil adding turns, and the sideways force on a current are three-dimensional by nature; the right-hand rules need a 3D view.

1. **Name:** Ørsted's wire
   - **Kind:** SIM
   - **Shows:** A wire with a compass ring around it and a cell and switch.
   - **Child can:** Switch the current on; the needles turn into circles around the wire; reverse the cell and the circle reverses; slide the current and the distance; show the right-hand grip rule with a 3D hand.
   - **Teaches:** A current makes a magnetic field that goes round the wire (L4 concepts; L5 concepts on Ørsted's surprise and the grip rule; activity "Ørsted's test").
   - **Build:** Wire, ring of needles, field strength by distance, a hand model for the rule. M.
   - **Reuse:** magnet field engine; circuit builder.
   - **Care:** The field is drawn as loops and needles; it does not "flow". Direction in the grip rule uses conventional current; say so.

2. **Name:** Nail and coil electromagnet
   - **Kind:** SIM
   - **Shows:** A nail with wire wrapped round it, a cell, a pile of pins, and inside the nail a picture of tiny magnets.
   - **Child can:** Wind more turns, add cells, pull the iron core in and out; watch the number of pins lifted rise; switch off and see the pins fall; push the current up until all the nail's small magnets are lined up and the pull stops growing; reverse the cell and swap the poles.
   - **Teaches:** More turns, more current and an iron core each make an electromagnet stronger; there is a ceiling; it can be switched off (L4 concepts; experiments "The Nail Magnet Test", "Turn the cell round"; challenge "The scrap-yard crane").
   - **Build:** Coil with count controls, pin pile with lift, a nail interior of aligned arrows, pull-vs-current graph. M.
   - **Reuse:** magnet field engine; circuit builder; particle box (the tiny magnets).
   - **Care:** The tiny magnets are drawn as arrows (domains); the screen says real domains are regions of many atoms. A real electromagnet gets hot.

3. **Name:** The jumping foil
   - **Kind:** SIM
   - **Shows:** A loose foil strip carrying a current between two magnet poles, with the force arrow.
   - **Child can:** Switch the current on; the strip moves sideways, neither towards the magnet nor away; reverse the current or the magnet and see it swap; turn the strip to run along the field and see no push; add a second magnet; slide the current.
   - **Teaches:** The force on a current in a magnetic field is at right angles to both (L5 outcomes and experiments "The Jumping Foil Test", "How big is the push?"; game "Jump Duel"). Size grows with the current, field strength and length in the field.
   - **Build:** Strip, field arrows, a force arrow computed from a cross product, hand model for the rule. M.
   - **Reuse:** magnet field engine; mechanics engine.
   - **Care:** The "left-hand rule" depends on a human choice of how to name charges; the screen says it is a way to remember the direction. Use conventional current direction and say so.

4. **Name:** A loop that turns: the motor
   - **Kind:** SIM
   - **Shows:** A loop of wire in a field, with a split ring (commutator) and brushes.
   - **Child can:** Press go; watch the loop turn half a turn then swap the current direction so it keeps going; stop the swap and see it stop; add a second loop.
   - **Teaches:** The force turns a loop; the current must swap each half turn (L5 activity "A paper motor"; project "A motor hunt").
   - **Build:** Rotating loop with a switching contact, torque arrows. M.
   - **Reuse:** magnet field engine; circuit builder.
   - **Care:** None beyond the simple direction rule.

### magnets.magnets-and-materials — Magnets and magnetic materials (L3, L4, L5)
**Verdict:** ★★★ The idea that iron holds tiny lined-up magnets and a nail can be made a magnet and lose it is best seen inside the material; plus Newton's third law with two floating bodies.

1. **Name:** The domain dance
   - **Kind:** SIM
   - **Shows:** A cutaway of a nail (and of a piece of wood for comparison) filled with tiny arrow-magnets in patches (domains); a bar magnet near it.
   - **Child can:** Stroke the nail with a magnet and see the patches line up; hammer or heat it and see them scatter; cut the magnet in two and see each piece keep both poles; switch between soft iron (forgets quickly) and hard steel (keeps) and between aluminium and iron; push the lining-up until it runs out (saturation).
   - **Teaches:** Iron's tiny magnets line up; making and losing a magnet; breaking a magnet gives two magnets (L3 concepts "Domains", "Making a magnet, and breaking one"; activity "Heat Takes the Magnet Away"; L4 concepts "Soft and hard magnetic materials", "A piece of iron can only be magnetised so far"; L5 "Being magnetic is something many atoms do together").
   - **Build:** Grid of arrows in patches with a drive field and a temperature slider, a materials switch. M.
   - **Reuse:** particle box (arrows variant); magnet field engine.
   - **Care:** Domains are patches of many atoms; the screen says arrows stand for regions, and the real picture is quantum. Do not say each atom in a wooden spoon "points" and cancels; wood gives only a faint response (diamagnetic).

2. **Name:** Rafts: the nail pulls back
   - **Kind:** SIM
   - **Shows:** A magnet on one raft and a nail on another, floating on a water tray, with force arrows.
   - **Child can:** Release them; see both rafts move toward each other, the lighter more; change the raft masses; add a second nail; tap "show the forces" to see two equal arrows.
   - **Teaches:** A pull has two ends: the nail pulls the magnet with an equal force, but the lighter one moves more (L4 outcomes; experiment "Rafts on the Water"; game "Who Moves More?").
   - **Build:** Two bodies with a force law and drag, force arrows. S.
   - **Reuse:** mechanics engine; magnet field engine.
   - **Care:** Water drag is simplified; the screen says so. The force law is a model of a short pull, not an exact field.

3. **Name:** The hanging V
   - **Kind:** SIM
   - **Shows:** Two nails hung from one end of a magnet; each becomes a small magnet with the same pole at its free end.
   - **Child can:** Slide the magnet strength; watch the nails spread into a V; remove the magnet and see them fall together; flip the magnet.
   - **Teaches:** A nail near a magnet becomes a magnet; like poles at the free ends push the nails apart (L4 outcomes; experiment "The Hanging V").
   - **Build:** Two hanging bodies with induced poles. S.
   - **Reuse:** mechanics engine; magnet field engine.
   - **Care:** The nail is only a magnet while near; show the poles fade when the magnet leaves.

### magnets.poles — Magnet poles and the field (L3, L4, L5)
**Verdict:** ★★★ Attract and repel, the field, and the way two magnets add or cancel are three-dimensional and invisible; the field explorer is the most useful single scene in magnets.

1. **Name:** Two magnets, push and pull
   - **Kind:** SIM
   - **Shows:** Two bar magnets on floats, the poles coloured, and a lever to cut a magnet in two.
   - **Child can:** Drag one magnet near the other; unlike poles pull, like poles push and the pushed magnet turns round; cut a magnet and see two new magnets with a pole at each end; try a plain iron bar (attracted by both ends).
   - **Teaches:** Every magnet has two poles; unlike poles attract; a pushed magnet turns round; cutting gives two magnets (L3 outcomes; experiment "Magnet Boats"; game "Pole Dominoes"). The Earth's north is a magnetic south pole.
   - **Build:** Two magnets on a plane with dipole forces and torques. M.
   - **Reuse:** mechanics engine; magnet field engine.
   - **Care:** Name poles by the colours; say "north-seeking" end and note the Earth's Arctic pole is a magnetic south pole.

2. **Name:** The field explorer
   - **Kind:** SIM
   - **Shows:** A bar or horseshoe magnet, a small compass and a cloud of iron filings; the field drawn as loops or arrows.
   - **Child can:** Walk the compass round the magnet to draw its field; switch between filings, field arrows and field loops; slide a second magnet in to see fields add or cancel; move a paper clip and see how far it jumps; plot strength against distance; put a sheet of paper, steel or aluminium between and see what blocks.
   - **Teaches:** The magnetic field reaches across gaps, is strongest at the poles, fades fast with distance, adds and cancels (L4 concepts and experiments "Walk the Compass", "The Fading Pull", "Add or Cancel?"). L5 asks "what the filings show and what they leave out".
   - **Build:** Dipole field with filings, compass, clip, shield materials, a distance graph. L.
   - **Reuse:** magnet field engine (the main build); particle box (filings).
   - **Care:** Field lines are a drawing tool, and the field has none; the screen says so at L5 with a button that shows the field as arrows on a grid. Filings show the direction only.

3. **Name:** The bumpy fridge magnet
   - **Kind:** VIEW
   - **Shows:** A fridge-magnet strip with its many stripes of poles, shown beside a bar magnet.
   - **Child can:** Slide a small iron plate across both; see the field near the strip and why it holds on one side only; unroll the pattern.
   - **Teaches:** Bendy fridge magnets have many poles (L3 concepts and experiment "The Bumpy Slide"); a fridge magnet grips on one side only (L4 activity).
   - **Build:** Alternating pole stripes with field visualisation. S.
   - **Reuse:** magnet field engine.
   - **Care:** None.

---

### making-things.biomimicry — Copying living things (L3, L5)
**Verdict:** ★★ Feet that cling, mounds that cool and legs that walk are small structures whose shape matters; a few views and sims help, but much (Velcro, kingfisher beak, silk) is told by photos.

1. **Name:** Zoom in on a gecko's toes
   - **Kind:** VIEW
   - **Shows:** A gecko's foot, zooming through toe pads, rows of tiny hairs (setae) and the finest tips, with a scale bar.
   - **Child can:** Zoom step by step; tap each level to read its size; press a toe against a wall and see the tips touch; peel it off at an angle and see it let go.
   - **Teaches:** A gecko sticks with a very large number of tiny hairs, and lets go by changing the angle (L3 concepts "How a gecko sticks", "How a gecko lets go"; activity "Gecko Toe Prints").
   - **Build:** Staged meshes at four scales, a peel animation. M.
   - **Reuse:** none, one-off VIEW.
   - **Care:** The pull between atoms is a faint effect that adds up; do not say the gecko uses glue or suction. Say the pictures are drawn from electron microscope views.

2. **Name:** The termite mound's air
   - **Kind:** SIM
   - **Shows:** A cutaway termite mound with chimneys, tunnels and a cool cellar, and arrows of air.
   - **Child can:** Slide the outside temperature from morning to noon; watch warm air rise up the middle and cool air sink in the sides; open and close chimneys; compare with a simple solid wall.
   - **Teaches:** A termite mound stays cool by moving air through it (L3 concepts; experiment "Keep the Ice: Walls Like a Termite Mound"); buildings that copy the idea (L3).
   - **Build:** Cutaway mesh, particle air with a simple buoyancy rule, chimney controls. M.
   - **Reuse:** particle box.
   - **Care:** The airflow of real mounds is still being studied; the screen says it is one simple model. Termites build with no one in charge; do not say a "queen plans" the mound.

3. **Name:** Three feet stand, four feet rock
   - **Kind:** SIM
   - **Shows:** A six-legged walker over rough ground, and a stool with three or four legs on a bumpy floor.
   - **Child can:** Switch the walker between a tripod gait (two groups of three) and walking one leg at a time; see the support triangle under it; add a fourth leg to a stool on an uneven floor and see it rock; change the ground roughness.
   - **Teaches:** Three feet always stand firm; an insect walks with two sets of three (L5 concepts; experiment "The Wobble Test"; challenge "The stool that never rocks").
   - **Build:** Legged body with a support polygon and a balance test, stool test. M.
   - **Reuse:** mechanics engine.
   - **Care:** Cockroaches use more than one gait; show only a main one and say so.

4. **Name:** Make it twice as big
   - **Kind:** SIM
   - **Shows:** A small cube-framed animal that can be scaled up, with its weight and the strength of its legs shown as bars.
   - **Child can:** Slide the scale from 1 to 10; weight grows eight times for double size, leg strength only four times; see a flea and an elephant; see the legs buckle when scaled too far.
   - **Teaches:** A bigger body is weaker for its weight, so a small design cannot just be enlarged (L5 experiment "Doubling the size").
   - **Build:** Scaled model with weight and strength bars, buckle animation. S.
   - **Reuse:** mechanics engine.
   - **Care:** Real animals change shape as they grow bigger; the screen says so.

5. **Name:** Water on a lotus leaf
   - **Kind:** SIM
   - **Shows:** A water drop on a smooth leaf and on a bumpy (lotus) surface, with dust on both.
   - **Child can:** Switch the bump size; tilt the surface; watch the drop stay round and roll off, carrying dust; make the surface flat and see the drop spread.
   - **Teaches:** Why a lotus leaf stays clean (L3 concept and experiment "The Leaf That Water Can't Wet").
   - **Build:** Drop on a surface with contact angle by roughness. S.
   - **Reuse:** particle box.
   - **Care:** Drops are drawn as a simple model; real wetting is complicated. Say so.

6. **Name:** The kingfisher's beak
   - **Kind:** VIEW
   - **Shows:** The Sketchfab models "A kingfisher" and "A kingfisher's skull and beak".
   - **Child can:** Turn each; tap the beak; compare its shape with the bullet train's nose in a split view.
   - **Teaches:** The same shape solves the same problem in different beings (L3 concepts; experiment "Splash Like a Kingfisher").
   - **Build:** existing model: A kingfisher; A kingfisher's skull and beak. S.
   - **Reuse:** existing model: A kingfisher; A kingfisher's skull and beak.
   - **Care:** Check licences and credit the maker.

### making-things.cloth — Cloth (L5)
**Verdict:** ★★ Weave, knit and twist are 3D patterns of one thread; the child cannot see how a thread goes over and under inside a cloth without zooming in.

1. **Name:** Weave a cloth
   - **Kind:** SIM
   - **Shows:** A loom frame with warp threads and a weft thread passing over and under; a zoom to the crossing.
   - **Child can:** Choose the pattern (plain, twill); lift or lower threads to make a design; pull the cloth along each direction (along the threads and on the slant) and see it stretch; cut an edge and see it fray; add a selvage.
   - **Teaches:** Weaving is warp and weft over and under; woven cloth stretches little along threads and more on the slant; a cut edge frays (L5 concepts; experiments "Woven or Knitted", "The Fray Test"; activity "Paper Ikat", project "The Chindi Coaster").
   - **Build:** Thread paths as tubes with a simple stretch model, pattern grid. M.
   - **Reuse:** builds the thread engine (used by the next two scenes).
   - **Care:** The spacing of threads is drawn very wide; the screen says real cloth has far more per centimetre. Do not name one pattern as the "right" one; name regional cloths from the digest when cards allow.

2. **Name:** Loops of a knit
   - **Kind:** VIEW
   - **Shows:** A knitted piece made from one thread in loops, with a pull-the-thread unravel.
   - **Child can:** Pull on the cloth in two directions and see it stretch more than a woven one; pull the loose end and watch the whole row unravel; follow the single thread.
   - **Teaches:** A knit is one thread in loops, so it stretches (L5 concepts; experiment "Woven or Knitted"; big question about the unravelled sweater).
   - **Build:** Loop mesh and an unravel animation. M.
   - **Reuse:** thread engine.
   - **Care:** None, except to say the loops are simplified.

3. **Name:** From fibre to yarn
   - **Kind:** SIM
   - **Shows:** A fluffy bundle of short fibres being drawn out and twisted into a thread, and two threads plied together.
   - **Child can:** Pull and twist with a slider; see the fibres grip each other; undo the twist and see it fall apart; ply two threads in the opposite direction and see it hold.
   - **Teaches:** A thread is held by twist, not glue (L5 concepts; activity "Take a Thread Apart"; big question "What holds millions of threads together?").
   - **Build:** Fibre bundle with twist, plying. M.
   - **Reuse:** thread engine.
   - **Care:** Real spinning draws fibres in stages; the screen shows one simplified step.

### making-things.design-and-build — Design and build (L3, L5)
**Verdict:** ★★ Floating, balance and load paths are best met by testing again and again; a quick sim lets a child fail many times before building the real thing, though the real build is the lesson.

1. **Name:** Will the foil boat float?
   - **Kind:** SIM
   - **Shows:** A boat shape made from a foil sheet in a water tank, with coins to load it and a line showing how much water it pushes aside.
   - **Child can:** Change the boat's shape (flat, tall sides, wide); add coins one by one and place them; watch where it tips and where it sinks; see the pushed-aside water volume.
   - **Teaches:** A boat floats because it pushes aside enough water; the shape decides (L3 concepts "Why a boat floats", "Spread the Load"; experiment "The Foil Boat"). Also used in materials.sorting-materials L1 (steel katori floats, steel spoon sinks).
   - **Build:** A simple buoyancy and tipping model on a shaped hull, coins, water line. M.
   - **Reuse:** mechanics engine.
   - **Care:** It is a simple model; the screen says the real boat test is the lesson.

2. **Name:** How far can a tube lean?
   - **Kind:** SIM
   - **Shows:** A paper tube stood on a table, with a plumb line from its centre of weight and the foot area marked.
   - **Child can:** Tilt the tube; watch the plumb line move toward the edge of its base; fall when it passes; tape on a wide base; load the top with a katori; change the tube's height or width.
   - **Teaches:** A wide base lets a thing lean further before it tips (L5 experiment "The Tube Stand Test"; challenge "The narrow-table challenge"; game "Which Tips First?").
   - **Build:** A rigid body tilting about its base edge with a centre of mass marker. S.
   - **Reuse:** mechanics engine.
   - **Care:** Say the stand is about the base and the table together (the big question).

3. **Name:** Flat sheet or tube?
   - **Kind:** SIM
   - **Shows:** A flat sheet and a rolled tube of the same paper bridging a gap, with a load added on top.
   - **Child can:** Slide the load; watch the sheet sag and fold while the tube carries more; add rings to the tube; see where the tube crumples first.
   - **Teaches:** Shape makes a stiffer thing (L5 activity "A flat sheet and a tube"; experiment "Rings on the tube"; same idea as properties L1 "The Paper Bridge").
   - **Build:** A beam-bending model with a rolled cross-section. M.
   - **Reuse:** mechanics engine (shared with materials.properties scene 1).
   - **Care:** It is a model of a beam; the screen says to test with real paper.

### making-things.houses-and-shelter — Houses and shelter (L3)
**Verdict:** ★★ The triangle frame and a house shaken by wind or earthquake are about forces that cannot be seen; a push-and-shake sim is clearer than a drawing.

1. **Name:** Push the frame
   - **Kind:** SIM
   - **Shows:** A four-bar square frame and a triangle frame, both with hinged corners, standing on the ground.
   - **Child can:** Push or drag the top corner; the square leans over into a diamond and the triangle stays put; add a diagonal bar to the square and see it firm up.
   - **Teaches:** A triangle keeps its shape (L3 outcomes; experiment "The Push Test"; activity "Triangle Hunt").
   - **Build:** Hinged-bar frames with a drag and a diagonal toggle. S.
   - **Reuse:** mechanics engine.
   - **Care:** Frames in real buildings have stiff joints and walls; the screen says the corners here are hinges so the child can see the idea.

2. **Name:** Wind and earthquake shake
   - **Kind:** SIM
   - **Shows:** A small house or tower on a shaking table or in a wind, with options for walls, braces, a heavy roof and a broad base.
   - **Child can:** Switch wind or earthquake on and slide the strength; choose frame types (square, braced, triangle); add a flood, stilts or a plinth; see which stand and which lean or fall.
   - **Teaches:** Wind and earthquakes push sideways; a braced frame holds (L3 concept; challenges "The Tower That Stands in the Fan's Wind", "The Flood-Proof House").
   - **Build:** Rigid-body structure with joints, a shaker, a wind force. M.
   - **Reuse:** mechanics engine.
   - **Care:** Not a safety guide for building real homes; the screen says to ask an engineer for real houses. Include local building types (bamboo, mud, stone, brick) as options in different regions.

3. **Name:** How steep must a roof be?
   - **Kind:** SIM
   - **Shows:** A roof of tiles at a slider angle under rain, with a gutter.
   - **Child can:** Slide the roof angle; watch the water shed or pool; flip the tile overlap and see leaks.
   - **Teaches:** A steeper roof sheds rain faster; tiles overlap downhill (L3 experiments "Rain on the Roof", "Which Way Should the Tiles Overlap?").
   - **Build:** Slope with droplet particles and tile layers. S.
   - **Reuse:** particle box.
   - **Care:** A very steep roof is worse in wind; say there is a trade-off.

### making-things.paper — Paper (L4)
**Verdict:** ★ The mat of fibres and the papermaking steps are worth one scene; the rest is hands-on.

1. **Name:** Inside a sheet of paper
   - **Kind:** VIEW
   - **Shows:** A zoom from a page to a mat of crossing fibres (cellulose), with fibres mostly lined along one direction.
   - **Child can:** Zoom in; tear the sheet along and across the fibre direction and see a straight or a crooked tear; add water and see fibres slip; add a drop of ink and see it spread along fibres (and stop on sized paper).
   - **Teaches:** Paper is a mat of plant fibres held without glue; paper has a grain (L4 concepts; activities "Tear and look", "A drop on each page"; also used in materials.properties L4 "Which way does it tear?").
   - **Build:** Fibre mat mesh at two scales, a tear tool and an ink-drop effect. M.
   - **Reuse:** thread engine.
   - **Care:** Scale changes are large; show a bar. The picture is of one kind of paper; say fibres differ by plant.

2. **Name:** From pulp to sheet
   - **Kind:** WALK
   - **Shows:** A tub of pulp, a screen being lifted, water draining, fibres settling and pressing, and drying.
   - **Child can:** Step through; beat the pulp (fibres fray); lift the screen; press and dry; compare cloth, grass and wood fibre.
   - **Teaches:** Papermaking separates fibres, drains them on a screen, and the fibres hold each other (L4 concepts; experiment "The Two Sheets Test"; Kagzi papermakers of Sanganer, and Cai Lun).
   - **Build:** Staged animations of tub, screen and press. M.
   - **Reuse:** particle box; thread engine.
   - **Care:** Credit the Kagzi papermakers; do not show wood as the only source.

---

### materials.magnetic-materials — What a magnet attracts (L3, L4)
**Verdict:** ★★ The inside picture of iron (domains) and eddy currents in aluminium are the parts that need a scene; the sorting tests are hands-on.

1. **Name:** Why only iron? (shared)
   - **Kind:** SIM
   - **Shows:** The same domain picture as magnets.magnets-and-materials scene 1, with iron, steel, aluminium, copper, brass and wood in a pick list.
   - **Child can:** Choose a material and bring a magnet near; see iron's patches line up and aluminium's do not; heat iron until it forgets.
   - **Teaches:** Which materials a magnet attracts and why only some do (L3 concepts; experiment "The Great Magnet Test"; activity "Be the Atoms: the Domain Dance"; "Heat can stop a material being magnetic").
   - **Build:** same scene, new material list and L3 text. S (extra).
   - **Reuse:** particle box; magnet field engine.
   - **Care:** Same as the domain scene: arrows stand for patches.

2. **Name:** The can that follows a magnet
   - **Kind:** SIM
   - **Shows:** A magnet moving past a still aluminium can, a copper plate, a steel plate and a plastic plate, with swirls of current in the metal and a push-back arrow.
   - **Child can:** Hold a magnet still (nothing); swish it past (the can rolls after it); swing it as a pendulum over four plates and see which stops it fastest; switch a slot in the plate to break the swirls.
   - **Teaches:** A moving magnet pushes on aluminium because it makes swirls of current (L4 concepts "Eddy currents", "The swirls push back"; experiments "The Can That Follows", "The Pendulum That Stops"; how a recycling centre sorts metal; induction stove).
   - **Build:** Moving magnet near plates with a drag force depending on material, swirls drawn as rings, a pendulum. M.
   - **Reuse:** magnet field engine; mechanics engine.
   - **Care:** Swirl drawing is a model; say so. Same as the slow-fall scene: it does not mean aluminium is magnetic in the usual way.

### materials.natural-and-made — Natural and made materials (L2)
**Verdict:** NONE. Sorting, burying scraps and melting sugar are hands-on; a scene of sand turning into glass would be a video, not a sim.

### materials.properties — Properties of materials (L1 to L4)
**Verdict:** ★★ Shape-stiffness, grain and the same atoms in diamond and pencil lead are the places where a hidden inside or a load matters; the rest is touch and test.

1. **Name:** Stiff by shape
   - **Kind:** SIM
   - **Shows:** A strip of paper bridging a gap, shown flat, folded or rolled, and a bar of layered paper and paste.
   - **Child can:** Switch the shape; add weight; watch the sag; switch to a layered bar and compare it with its parts.
   - **Teaches:** Shape, not only material, makes a thing stiff (L1 experiment "The Paper Bridge"; L4 concepts "Shape makes a stiffer thing"; "Stiff, strong and tough are different"; L4 "Paper and paste" composite in using-materials).
   - **Build:** same beam-bending model as the design-and-build tube scene, with a layered option. S (extra).
   - **Reuse:** mechanics engine (shared with making-things.design-and-build scene 3).
   - **Care:** Beam maths is a model; the screen says the child should test it. Stiff, strong and tough must be shown as three different bars.

2. **Name:** The grain of paper, wood and cloth (shared)
   - **Kind:** VIEW
   - **Shows:** The fibre mat of making-things.paper scene 1, with wood bundles, bamboo, and cloth weave added.
   - **Child can:** Tear, split or stretch each material along and across; see crossed layers (plywood) cancel the direction.
   - **Teaches:** A property can have a direction (L4 outcomes; experiments "Which Way Does It Tear?", "The Tailor's Trick"; activity "Plywood Edge Detective").
   - **Build:** same scene, new materials. S (extra).
   - **Reuse:** thread engine.
   - **Care:** Fibre sizes are drawn bigger than real.

3. **Name:** Same atoms, diamond and pencil lead
   - **Kind:** VIEW
   - **Shows:** A diamond lattice and a graphite sheet stack made of carbon atoms, side by side.
   - **Child can:** Turn each; slide a sheet of graphite over another with a drag; try to push a layer of the diamond; see the atom bonds.
   - **Teaches:** The same atoms can give very different properties (L3 concept "Same atoms, different properties: diamond and pencil lead"; big question).
   - **Build:** Two lattices with a slide interaction. M.
   - **Reuse:** molecule viewer.
   - **Care:** Draw atoms and bonds as a model; say so. The L3 text must stay simple: sheets slide, a diamond locks.

### materials.separating-mixtures — Separating mixtures (L4)
**Verdict:** ★★ The level of grains and particles explains why sieves, filters and evaporation work and why salt in water cannot be picked out.

1. **Name:** The separation bench
   - **Kind:** SIM
   - **Shows:** A heap of mixed grains (mustard, rava, salt, sand, iron filings, mud) and tools: hand, sieve with a size slider, fan, magnet, filter paper, a jar of water.
   - **Child can:** Choose a mixture and a tool; see what is kept and what goes through; vary the sieve hole size; blow air for winnowing; pour into water for settling and decanting; read which difference (size, weight, magnetism) the method uses.
   - **Teaches:** Every method uses one difference between the parts (L4 outcomes; activity "Sieve, winnow and pour"; game "The Right Difference"; challenges "Four things in one bowl").
   - **Build:** Grains with rigid-body physics, tools, a filter. M.
   - **Reuse:** particle box; mechanics engine.
   - **Care:** Perfect separation does not exist; the screen shows some leftover and says so.

2. **Name:** Where did the salt go?
   - **Kind:** SIM
   - **Shows:** A zoomed-in view of salt dissolving into water: grains breaking into single pieces among water molecules, then water leaving as vapour.
   - **Child can:** Stir; heat; watch the salt pieces spread out and become unseen; boil off the water and see the salt pieces gather back into crystals; compare with a mustard seed that stays whole.
   - **Teaches:** A mixture can look gone but is still there (L4 outcomes; experiment "The mud, salt and water test"; project "A salt pan on your windowsill"). Also the L2 and L3 sugar and salt questions elsewhere.
   - **Build:** Particle simulation of dissolving and evaporating, scale bar. M.
   - **Reuse:** particle box; molecule viewer.
   - **Care:** Particle sizes and the amount of water shown are not to scale; the screen says so. Dissolved salt is separated pieces, not "melted".

### materials.sorting-materials — Sorting materials (L1, L3, L4)
**Verdict:** ★ The key ideas are choosing a rule, a question key and a map of two numbers; those are table and card tasks. One floating test helps at L1.

1. **Name:** Does the steel katori float? (shared)
   - **Kind:** SIM
   - **Shows:** The foil-boat water tank of making-things.design-and-build scene 1, with a steel spoon and a steel katori.
   - **Child can:** Drop the spoon (sinks) and the katori (floats); squash the katori into a ball and watch it sink; see the air inside as part of the thing.
   - **Teaches:** A thing's shape and the air in it matter as well as the material (L1 experiment "The Sink or Float Sort"; challenge "A Raft for a Small Toy").
   - **Build:** same scene, new objects. S (extra).
   - **Reuse:** mechanics engine.
   - **Care:** Say a model; do the real test with a katori and a spoon.

### materials.testing-materials — Testing materials (L2, L3, L4)
**Verdict:** ★ Testing is mostly tables and repeats done by hand; two scenes help: how a strip stretches and springs back, and why repeats of one test vary.

1. **Name:** Stretch and let go
   - **Kind:** SIM
   - **Shows:** A strip of rubber, cloth, plastic packet and paper hanging with a bottle load and a ruler.
   - **Child can:** Add weight; see each strip stretch; remove the weight and see which return (elastic) and which stay long; keep adding until one snaps.
   - **Teaches:** Elastic materials spring back; others stay stretched (L2 outcomes; experiment "The Stretch Test"; activities "Stretch and Let Go", "The Bottle Lift").
   - **Build:** Spring model with a yield point per material, load and ruler. S.
   - **Reuse:** mechanics engine.
   - **Care:** Numbers are from a model; the screen says do the real test with real strips.

2. **Name:** Ten drops, ten answers
   - **Kind:** SIM
   - **Shows:** Four balls dropped from the same height onto a floor and a plot of each bounce height as a dot.
   - **Child can:** Drop a ball once or many times; watch the dots spread; compare two balls and see the overlap; change how many drops.
   - **Teaches:** The same test gives a different number every time; compare the gap with the wobble (L4 concepts; experiment "The Bounce Test"; game "Real or Luck?").
   - **Build:** Bouncing balls with small random variation, dot plot. S.
   - **Reuse:** mechanics engine.
   - **Care:** The wobble in this scene is made up by the program; the screen must say so, and tell the child to do the real test, which has real causes of wobble.

### materials.using-materials — Using the right material (L1 to L4)
**Verdict:** ★★ Friction on a tilting board and heat through a spoon are things that happen at a scale below sight; the tilt scene works from L2, and heat flow shows why metal carries heat.

1. **Name:** Tilt the board
   - **Kind:** SIM
   - **Shows:** A board with strips of rubber, plastic, cloth, sandpaper and steel, and a katori on each, which can be tilted.
   - **Child can:** Raise the board slowly; each katori slides at its own angle; note the angle; add weight to the katori and see the angle stay the same; zoom in on the contact to see the bumps interlock.
   - **Teaches:** Friction: why rubber grips and plastic slips (L2 outcomes; experiment "The Tilt Test"; challenge "The Slipperiest Slide for a Matchbox").
   - **Build:** A tilting plane with a friction coefficient per material, a zoom to rough surfaces. S.
   - **Reuse:** mechanics engine.
   - **Care:** Say a heavier katori grips with the same angle (a common surprise) and that the numbers are model values.

2. **Name:** Heat goes along a spoon
   - **Kind:** SIM
   - **Shows:** Four spoons (steel, copper, wood, plastic) with a hot cup at one end and a pat of butter on each, and a zoom to the atoms.
   - **Child can:** Start the heat; watch the butter drop off the metal spoons first; zoom into the atoms of the metal and see them shaking and passing the shaking along, with free electrons helping.
   - **Teaches:** Metals carry heat well, wood and plastic poorly, which is why a pan has a wooden handle (L3 outcomes; experiment "The Hot Spoon Race"; activity "Be the Atoms").
   - **Build:** Spoon rods with a heat diffusion model and a lattice view. M.
   - **Reuse:** particle box.
   - **Care:** Atoms shake and do not travel along the spoon; show each stay put. Electrons' role is told simply.

3. **Name:** Why the matka cools the water
   - **Kind:** SIM
   - **Shows:** A cross-section of a clay pot wall with water seeping through and evaporating on the outside; heat leaves with it.
   - **Child can:** Slide the air dryness and the wind; watch cooler water; swap clay for steel or glazed clay and see no seep.
   - **Teaches:** Evaporation takes heat away (L3 experiment "The Matka Mystery"; project "Build a Clay Pot Cooler").
   - **Build:** Porous wall with evaporating particles and a temperature gauge. M.
   - **Reuse:** particle box.
   - **Care:** In humid air the cooling is much weaker; the screen shows this.

4. **Name:** Why mixed metal is harder (an alloy)
   - **Kind:** SIM
   - **Shows:** Layers of identical metal atoms that slide over each other, and then layers with a few bigger or smaller atoms mixed in.
   - **Child can:** Push the top layer; the pure metal slides easily; add other atoms and the slide jams; hammer the metal and see more jams.
   - **Teaches:** Alloys are harder than pure metals because other atoms block sliding (L4 concept "Alloys: why mixing metals makes them harder"; also the coin alloys in magnets L5).
   - **Build:** 2D-in-3D atom layers with a slip model. M.
   - **Reuse:** molecule viewer; particle box.
   - **Care:** It is a picture of one effect; real hardening has several. Do not say atoms are balls with colour.

---
## Batch summary

### 1. Counts

| Item | Count |
|---|---|
| Topics in batch | 39 |
| Rated ★★★ | 17 |
| Rated ★★ | 15 |
| Rated ★ | 5 |
| Rated NONE | 2 |
| Total scenes listed | 129 (3 are marked "(shared)": same build as another scene, so about 126 distinct builds) |
| Scenes by kind | SIM 101, VIEW 16, WALK 12 |
| Scenes by size | S 40, M 81, L 8 |

The two NONE topics are india.heritage and materials.natural-and-made. The five ★ topics are india.national-identity, india.unity-in-diversity, making-things.paper, materials.sorting-materials and materials.testing-materials.

The eight L scenes are: the mitochondrion (energy-currency 2), the sunlight, prism and raindrop bench (light.colour 2), dishes as one telescope (invisible-light 3), inside a laser (lasers 2), the deep-sea dive (living-light 1), eclipse shadows (shadows 5), the churning iron inside the Earth (compass-and-earth 3) and the field explorer (poles 2).

### 2. Shared pieces named in Reuse (number of scenes in this batch that use each)

| Shared piece | Scenes using it |
|---|---|
| particle box | 28 |
| ray optics bench | 25 |
| magnet field engine | 21 |
| mechanics engine | 20 |
| wave/field engine | 12 |
| molecule viewer | 12 |
| colour engine | 11 |
| orbit engine | 10 |
| Earth globe | 10 |
| shadow rig | 7 |
| thread engine | 6 |
| circuit builder | 6 |
| cell viewer | 5 |
| India terrain map | 2 |
| body viewer | 1 |
| plant viewer | 1 |
| existing Sketchfab models | 4 scenes (Inside your eye; Deep-sea anglerfish; A kingfisher; A kingfisher's skull and beak) |

Notes for the builders: the first scene that uses each piece is the one that builds it (ray optics bench: light.colour scene 2; colour engine: light.colour scene 1; molecule viewer: energy-currency scene 1; wave/field engine: invisible-light scene 1; shadow rig: light.shadows scene 1; magnet field engine: compass-and-earth scene 1; thread engine: making-things.cloth scene 1). The Sketchfab models listed in the digests that are not used because they do not fit a scene here: "A standing mirror", "A magnifying glass" (a small VIEW could be added to light.refraction), "The Sun and its planets", "A magnet and its magnetic field" and "A horseshoe magnet and its field" (the field explorer builds its own, and these could be used as quick VIEW alternatives), "An umbrella", "A pan with a wooden handle" and "Clay pots" (none needed).

### 3. Topics that could not be judged well

- **india.heritage, india.unity-in-diversity, india.national-identity, india.states-and-features:** these are mostly about people, history and argument; the digests are cut short, so a monument or crop scene might have been missed. The ratings are low on purpose.
- **materials.sorting-materials:** the L3 and L4 lessons range widely (periodic table, star types, plastics codes, lumping and splitting). Only the floating test is clearly 3D; a "map of two numbers" is a 2D plot. If the owner wants a periodic-table or star-map scene, it belongs in the chemistry or space batches.
- **Digest text is truncated** in several lines (outcomes, concepts and big questions end mid-sentence), so a few concepts near the end of long lists may have been missed, for example in light.colour L5 and light.living-light L3.
- **Possible overlaps with other batches** (not checked): sunlight and Earth, Sun and Moon, eclipses and phases (orbit engine scenes), the eye and lens scenes (body or optics topics), and the deep-sea and glow scenes. The builders should merge any duplicates when the batch lists are joined.
