# 3D sims master list: batch 07

Topics: materials, me-and-others, microorganisms, mind, motion, nothing-and-forever, order-chaos, patterns-symmetry, planet-earth (38 topics).
Shared pieces are named the same way everywhere: mechanics engine, graph engine, particle box, probability engine, colony engine, spread engine, cell viewer, body viewer, brain viewer, neuron network engine, molecule viewer, plant viewer, Earth globe, terrain engine, map engine, orbit engine, wave/field engine, pattern engine, number viewer, scale ladder.
Lines that start "Reuses scene" are not new builds and are not counted.

---

### materials.what-is-it-made-of — What is it made of?
**Verdict:** ★★ Materials are best understood by cutting open and zooming in, which a photo cannot do; most of the topic is hands-on at home.

1. **Name:** Cut It Open and Zoom In
   - **Kind:** VIEW
   - **Shows:** A paper cup, a cotton shirt, a steel spoon and a wooden stick that can be sliced open. A zoom slider goes from the object to its fibres or grains, to the tiny bricks (atoms) it is built of.
   - **Child can:** Drag a knife line to cut; pinch or slide to zoom; tap a layer to see its name (paper outside, plastic film inside the cup).
   - **Teaches:** One thing can be made of more than one material, and every material is made of the same tiny bricks (Paper Cup Puzzle, Look Closer, "Zoom in: the same tiny bricks"). L1: cup and fibres only, big labels. L3: adds atoms and the word element.
   - **Build:** 4 meshes with cut-away shaders, fibre texture layer, simple atom spheres. Size: M
   - **Reuse:** scale ladder; molecule viewer
   - **Care:** Atom zoom is not to scale between steps; the screen says "each step zooms in a lot more than it looks".
2. **Name:** Journey Backwards
   - **Kind:** WALK
   - **Shows:** A time slider runs an object back to its start: shirt to thread to cotton boll to field; steel spoon to iron ore to hill; plastic bottle to oil well in the ground; diya to clay in a riverbed.
   - **Child can:** Pick an object; drag the slider back; tap each stage to see who works there (hidden hands).
   - **Teaches:** Every made thing starts from the ground, a plant, an animal, the sea or the air (Journey Backwards, Back to the Earth). L1 two stages with pictures; L3 five stages and the words raw material, spin, weave, kiln, furnace.
   - **Build:** 5 small stylised scenes, camera path, labels. Size: M
   - **Reuse:** none (plain scene sequence)
   - **Care:** Name the workers (spinners, miners, potters) and say these stages differ from place to place; India examples first (khadi, Channapatna wood, iron of Agaria people).
3. **Name:** The Grey in a Pencil, in Atoms
   - **Kind:** VIEW
   - **Shows:** Existing Sketchfab model of pencil graphite as atoms.
   - **Child can:** Turn and zoom the model.
   - **Teaches:** Graphite is carbon atoms in layers (L3 "Zoom in", Atom, Element, Carbon).
   - **Build:** Use the existing model. Size: S
   - **Reuse:** existing model: The grey inside a pencil, in atoms
   - **Care:** Check the licence and credit before use.

---

### me-and-others.human-nature — Why people do what they do
**Verdict:** NONE. The experiments (copying, fairness, anchoring) are about people and numbers; paper and people are the right tools, a 3D scene adds nothing.

---

### me-and-others.me-and-others — Me and others
**Verdict:** ★ One idea (seeing the same thing from another seat) is truly 3D; the rest (tastes, kindness, feelings) needs people.

1. **Name:** The Other Chair
   - **Kind:** SIM
   - **Shows:** A table with a jug, a toy and a book seen from four chairs. A small figure sits in each chair.
   - **Child can:** Tap a chair to see what that person sees; first pick the matching picture from four, then check. A second mode moves a hiding object behind a wall for the Hide From the Watchmen game.
   - **Teaches:** What a person sees depends on where they sit, so two true pictures can differ (Other Chair Test, point of view; L3). Ages 6 to 8 get 2 chairs and big pictures; no numbers.
   - **Build:** 5 simple meshes, 4 fixed cameras, picture-match UI. Size: S
   - **Reuse:** none
   - **Care:** Do not say one view is the "real table"; the screen shows all four as equally true.

---

### me-and-others.playing-fair — Playing fair: games and rules
**Verdict:** NONE. Rules, turns and fairness are about people agreeing; seeds, dice and a board are better in hand.

---

### microorganisms.germs — Germs
**Verdict:** ★★★ Germs and the paths they travel are invisible, fast and cannot be done safely at home; a scene can show every path and let the child break the chain.

1. **Name:** Glitter Trail Flat
   - **Kind:** SIM
   - **Shows:** A cutaway flat with a door handle, lift button, tap, kitchen and four people. Touched surfaces glow with a trail that fades as it is passed on.
   - **Child can:** Tap a person to move them; tap a surface to wipe it; press "wash hands" at chosen times; open a window.
   - **Teaches:** Germs reach people who never met the ill person, and the chain can be broken at one place (Glitter Trail, Handshake Chain, Break the chain, Germ Chain). L3 glitter only; L5 adds the five roads (hands, droplets, water and food, mosquito, air).
   - **Build:** Room model, 4 agents, contact-transfer rules, particle trails. Size: M
   - **Reuse:** spread engine
   - **Care:** Glitter fades with each hand, real germs multiply; say so on screen and link to scene 2. Do not blame ill people.
2. **Name:** One Germ Becomes Many
   - **Kind:** SIM
   - **Shows:** A bowl of rice-grain "germs" that double every step on a plate, with a warm/cool switch and a doubling count.
   - **Child can:** Step time; choose warm or cool for the leftover rice; add a lid.
   - **Teaches:** Microbes double, so a few become millions, and warmth speeds this (One Germ Becomes Many, Warm or Cool). Number grows L3 to 2, 4, 8; L5 adds powers.
   - **Build:** Instanced spheres, doubling timer, curve readout. Size: S
   - **Reuse:** colony engine; graph engine
   - **Care:** Real doubling time depends on the microbe and food; the screen says "an example, not every germ".
3. **Name:** Rice and Dal: The Medicine Game
   - **Kind:** SIM
   - **Shows:** A gut-like tube filled with ordinary germs (rice) and a few tough germs (dal). A medicine pulse removes many ordinary ones; survivors then multiply.
   - **Child can:** Give a dose, finish or stop the course early, pause between doses; watch counts.
   - **Teaches:** Medicine does not make germs tough; it removes the ordinary ones and leaves the tough ones to take over (Rice and Dal, resistant, antibiotic). L4 and L5.
   - **Build:** Particle population, kill rule, regrowth, bar chart. Size: M
   - **Reuse:** colony engine; particle box
   - **Care:** Antibiotics act on bacteria, not viruses; add a "virus" toggle where nothing happens.
4. **Name:** Memory Defence
   - **Kind:** WALK
   - **Shows:** Inside a body: germs arrive, walls and patrol cells meet them, antibodies are made, memory cells stay. A second visit shows a faster reply, with and without a vaccine.
   - **Child can:** Slide time; choose first meeting, second meeting, or vaccinated; tap a cell for its job.
   - **Teaches:** The body is faster the second time and a vaccine shows it a harmless likeness first (Memory Cards, Vaccine, immune system). L4 simple defenders; L5 adds antibody, memory cell.
   - **Build:** Cell models, simple agent timeline, labels. Size: L
   - **Reuse:** cell viewer; body viewer
   - **Care:** The defenders are simplified; the screen says the real system has many more kinds of cells.
5. **Name:** One Door or Two: Smoke in a Room
   - **Kind:** SIM
   - **Shows:** A bottle or room with a smoke source; air currents carry it out through one or two openings.
   - **Child can:** Open or close openings, add a fan, move a person.
   - **Teaches:** Fresh air carries germs away; two openings clear the room faster (One Opening or Two, ventilation, droplets and aerosols; L5).
   - **Build:** Particle flow with simple pressure rule. Size: M
   - **Reuse:** particle box
   - **Care:** Flow is a model, not a true air solver; say "smoke shows the idea, real rooms differ".
6. **Name:** Which Illness Is Catching? Two Maps
   - **Kind:** SIM
   - **Shows:** A small town of houses; dice mark ill houses on two maps, one spreading from person to person, one scattered by a cause not caught from others (diabetes).
   - **Child can:** Roll, mark houses, see clusters grow over days, draw a link line.
   - **Teaches:** A catching illness clusters in space and time; one that is not does not (Two Maps Test, infectious and non-infectious; L5).
   - **Build:** Top-down town, agent infection model. Size: S
   - **Reuse:** spread engine; map engine
   - **Care:** Say that not all clusters mean infection (a shared water source); this links to John Snow in scene 7.
7. **Name:** Be John Snow
   - **Kind:** SIM
   - **Shows:** An old city street with a pump, houses and marked cases that the child can plot.
   - **Child can:** Tap houses, add cases, draw the area nearest each pump, remove the pump handle.
   - **Teaches:** Cholera came from one well, not bad air (Be John Snow; L3). Simple dots at L3; distance rule at L5.
   - **Build:** Map plane with extruded buildings, nearest-pump regions. Size: S
   - **Reuse:** map engine
   - **Care:** Credit the local workers who gave Snow his data; state that Snow's map is one case, not the whole proof.
8. **Name:** A Blocked Artery
   - **Kind:** VIEW
   - **Shows:** A cut-open artery with blood flowing and plaque slowly narrowing it; a clot can block it.
   - **Child can:** Slide time or risk (smoking, sugar, salt) and see the narrowing; cut the artery to look inside.
   - **Teaches:** Heart attack and stroke come from a blocked vessel and are not catching (non-infectious diseases, risk factor; L5).
   - **Build:** Tube mesh, flow particles, plaque growth morph. Size: M
   - **Reuse:** body viewer
   - **Care:** Risk raises chance, it does not decide; show it as a chance, not a certainty. Gentle tone.

---

### microorganisms.helpful-microbes — Helpful microbes
**Verdict:** ★★ The living work behind idli, curd and pickles is invisible; a scene shows it. Home tests do the main work.

1. **Name:** Batter Rising
   - **Kind:** SIM
   - **Shows:** A bowl of batter with yeast cells inside, gas bubbles forming, a rising level and a graph.
   - **Child can:** Set warmth, sugar, water, add or remove yeast; step through time.
   - **Teaches:** Yeast eat sugar and make gas, warmth helps, too much heat kills (Yeast Balloon, Winter Batter, fermentation; L4). L5 reads the graph.
   - **Build:** Fluid box, cell sprites, bubble particles, graph. Size: M
   - **Reuse:** colony engine; cell viewer; graph engine
   - **Care:** Yeast are living beings; the labels say "she senses sugar", not "wants", unless the teaching asks the question.
2. **Name:** Milk to Curd
   - **Kind:** WALK
   - **Shows:** Milk with a few curd bacteria; as they multiply, milk sugar turns to acid and the milk thickens.
   - **Child can:** Choose starter amount (none, drop, spoon), warmth, time.
   - **Teaches:** The bacteria set the curd and need warmth and starter (Curd Test; L4).
   - **Build:** Milk volume, bacteria sprites, acid and thickness meters. Size: S
   - **Reuse:** colony engine
   - **Care:** Say pasteurised milk has few microbes, so the starter matters.
3. **Name:** Salt, Sugar and Dry: Why Food Keeps
   - **Kind:** SIM
   - **Shows:** A microbe cell in a drop of dal water. Salt or sugar slider pulls water out through the cell skin; the cell shrivels and stops growing.
   - **Child can:** Slide salt and sugar amount; remove water (dry); watch growth rate.
   - **Teaches:** Free water is what microbes need, so salt, sugar and drying keep food (Salt Ladder, Thick or Thin, Free water, Osmosis; L5).
   - **Build:** Cell model, water particles, semi-permeable boundary. Size: M
   - **Reuse:** cell viewer; particle box
   - **Care:** Show that some microbes survive (spores) and that the amount matters; do not call preserved food always safe.

---

### microorganisms.microbes-everywhere — Microbes are everywhere
**Verdict:** ★★★ Microbes are too small to see and the size gap is the heart of the topic; only a scale scene can show it.

1. **Name:** Size Ladder
   - **Kind:** VIEW
   - **Shows:** A zoom from a hair down to a yeast cell, a bacterium, a virus and a molecule, on a log scale with a ruler.
   - **Child can:** Slide zoom; tap an item for its size in micrometres or nanometres; compare two items side by side.
   - **Teaches:** How small each microbe is and how they differ (How Small, size ladder; L2 to L5). L2 big pictures; L4 numbers and units.
   - **Build:** Log-zoom camera, 7 models, ruler. Size: M
   - **Reuse:** scale ladder
   - **Care:** Scale cannot be true in one picture; the screen says each step is bigger than the last.
2. **Name:** Doubling Crowd
   - **Kind:** SIM
   - **Shows:** One bacterium that divides every 20 minutes, filling a dish; a counter shows how many.
   - **Child can:** Step time; choose different doubling times; add a nutrient limit.
   - **Teaches:** Doubling makes a few into millions (Doubling Test; L4; also used by germs scene 2).
   - **Build:** Instanced cells, divide rule, counter. Size: S
   - **Reuse:** colony engine
   - **Care:** Real growth stops when food runs out; the limit toggle shows it.
3. **Name:** Bread Mould Garden
   - **Kind:** WALK
   - **Shows:** A spore lands on bread; threads (hyphae) spread, a fuzzy mat forms, new spores rise.
   - **Child can:** Slide time; change damp and warm; zoom to threads.
   - **Teaches:** Where mould comes from and how fungi grow (How bread mould grows; L4).
   - **Build:** Branching thread growth, bread block, spore particles. Size: M
   - **Reuse:** colony engine
   - **Care:** Safety: the scene is the safe way; the lesson uses a sealed bag only.
4. **Name:** The Microscope Limit
   - **Kind:** SIM
   - **Shows:** A slide with a hair, yeast, a bacterium and a virus; a light microscope view and an electron microscope view.
   - **Child can:** Raise magnification; switch instrument; focus.
   - **Teaches:** Each microscope has a limit; light cannot show a virus (Leeuwenhoek, water-drop lens; L4).
   - **Build:** Lens blur model, resolution threshold, two views. Size: M
   - **Reuse:** scale ladder; wave/field engine
   - **Care:** Resolution simplified to a size cut-off; say "light waves are too coarse for something this small".
5. **Name:** Lands on a Body
   - **Kind:** VIEW
   - **Shows:** A body with skin split into dry, damp and oily lands, a mouth and a gut; tapping a region shows who lives there.
   - **Child can:** Tap regions; switch child or grown-up skin; see helper versus trouble in the wrong place.
   - **Teaches:** Different body places hold different microbes (Three Lands Test, resident, microbiome; L5).
   - **Build:** Body mesh with regions, popup cell cards. Size: M
   - **Reuse:** body viewer
   - **Care:** Say "mostly harmless" and "same microbe can help in one place, harm in another".
6. **Name:** Hold the Space
   - **Kind:** SIM
   - **Shows:** A gut wall covered with resident microbes; a newcomer lands on it and tries to settle.
   - **Child can:** Set how full the wall is; drop newcomers; give an antibiotic that clears residents.
   - **Teaches:** Residents keep newcomers out; an antibiotic leaves room (Hold the Space, dice game; L5).
   - **Build:** Grid surface, settle rule, antibiotic. Size: S
   - **Reuse:** colony engine
   - **Care:** Say this is a model; real gut communities are far more complex.

---

### microorganisms.parasites — Parasites
**Verdict:** ★★★ Life cycles pass through several bodies in order, which a time-based scene shows better than a diagram.

1. **Name:** Louse and Comb
   - **Kind:** SIM
   - **Shows:** A hair shaft with a louse gripping it and eggs glued on; a comb with a gap slider moves through.
   - **Child can:** Change the comb gap; drag the comb; zoom to the louse claw.
   - **Teaches:** A fine-tooth comb catches lice and eggs (Comb Test; L3).
   - **Build:** Hair strands, louse model, comb collision. Size: M
   - **Reuse:** scale ladder
   - **Care:** Lice are living beings; keep the tone kind, not disgust.
2. **Name:** Malaria Journey
   - **Kind:** WALK
   - **Shows:** A mosquito bites a person; the parasite goes to the liver, the blood, fever waves, then back into a new mosquito.
   - **Child can:** Slide time; add a net, cover water, or a fan; see the chain break.
   - **Teaches:** Malaria needs both a mosquito and a person; nets break the path (Malaria Journey, Ronald Ross; L3, L4 fever waves).
   - **Build:** Two body views, mosquito, parasite stages, fever graph. Size: L
   - **Reuse:** body viewer; graph engine; spread engine
   - **Care:** Say the mosquito who bites is female and also a living being with her own life; Ross used help from Indian assistants (e.g. Mahomed Bux): credit.
3. **Name:** Guinea Worm and the Cloth Filter
   - **Kind:** WALK
   - **Shows:** A step well; tiny water animals (copepods) swallow larvae; a person drinks; the worm grows and comes out of the foot.
   - **Child can:** Slide time; add layers of cloth to a pot; choose mesh size.
   - **Teaches:** Filters hold back things bigger than their gaps; breaking one step ends the cycle (Sari Filter Test, Guinea worm; L4).
   - **Build:** Well scene, 3 stages, sieve with particle sizes. Size: L
   - **Reuse:** none (sieve scene reused by viruses)
   - **Care:** A Guinea worm is nearly gone: say this is a success of ordinary people (Carter Center, health workers).
4. **Name:** Life Cycle Wheel
   - **Kind:** WALK
   - **Shows:** A wheel for each cycle (liver fluke and snail, tapeworm, filaria, scabies mite) with stages around the rim.
   - **Child can:** Pick a parasite; drag around the wheel; tap a stage; "cut" one link.
   - **Teaches:** Each parasite has a weakest link (Make a Life-Cycle Wheel, Order the Journey; L4).
   - **Build:** One data-driven wheel, 4 cycles of stage models. Size: M
   - **Reuse:** none
   - **Care:** Stages differ in real size; say "not to scale".
5. **Name:** The Odds Gates
   - **Kind:** SIM
   - **Shows:** Thousands of eggs fall through 5 gates; each gate lets a few pass.
   - **Child can:** Set how many pass each gate; count the adults at the end.
   - **Teaches:** Odds multiply, so a parasite needs many eggs (Odds Gates; L4).
   - **Build:** Funnel, particles, counters. Size: S
   - **Reuse:** probability engine
   - **Care:** Say this is not waste, it is how a fragile journey continues.
6. **Name:** The Pond Race
   - **Kind:** SIM
   - **Shows:** A pond of snails with several protection types and a parasite that matches the most common type; eight generations.
   - **Child can:** Set starting mix; step generations; add a rare type.
   - **Teaches:** The commonest type is attacked most, so no type stays the best (Pond Race, Red Queen; L5).
   - **Build:** Population model with frequency graph. Size: M
   - **Reuse:** probability engine; graph engine
   - **Care:** Simple model of one gene; say real hosts and parasites have many.

---

### microorganisms.viruses — Viruses
**Verdict:** ★★★ A virus is far below sight and the way it takes over a cell is only a process, which a walkthrough shows.

1. **Name:** Virus Up Close
   - **Kind:** VIEW
   - **Shows:** A virus with a protein coat, spikes and instructions (RNA or DNA) inside; a size ladder beside a hair and a bacterium.
   - **Child can:** Turn, cut open, label parts; switch virus types (cold virus, phage).
   - **Teaches:** A virus is instructions in a coat (L4).
   - **Build:** Icosahedron coat, spikes, genome strand. Size: M
   - **Reuse:** molecule viewer; scale ladder
   - **Care:** Use "they" for viruses; it is a model, shapes vary.
2. **Name:** Key and Lock
   - **Kind:** SIM
   - **Shows:** Several cell types with receptor shapes and several viruses with spike shapes.
   - **Child can:** Drag a virus to a cell; match turns it green or red.
   - **Teaches:** A virus enters only cells that fit (Key and Lock; L4).
   - **Build:** Shape-matching 3D parts. Size: M
   - **Reuse:** cell viewer
   - **Care:** Fit is one step; real entry has several steps.
3. **Name:** The Takeover
   - **Kind:** WALK
   - **Shows:** A virus enters a cell; its instructions are read by the cell's ribosomes, new virus parts are built, then burst, bud or hide.
   - **Child can:** Slide time; pick burst, bud or hide; toggle interferon alarm (L5).
   - **Teaches:** The cell builds the virus (Factory Test; L4, L5).
   - **Build:** Cell interior with ribosome swarm, assembly animation. Size: L
   - **Reuse:** cell viewer
   - **Care:** Cells and ribosomes are not "it"; the scene must not show the virus as an intelligent attacker.
4. **Name:** Fold It Wrong
   - **Kind:** SIM
   - **Shows:** A string of protein; one misfolded copy tilts neighbours into the same wrong shape.
   - **Child can:** Start a misfold; step time; compare normal and prion.
   - **Teaches:** A prion passes a shape and no genes (Fold It Wrong; L5).
   - **Build:** Chain of beads with fold states. Size: M
   - **Reuse:** molecule viewer
   - **Care:** Prions are a rare idea, not a virus; say which parts science is sure about.
- *Reuses scene* Guinea Worm sieve ("Three Filters Test") with virus-size particles; *Reuses scene* Memory Defence (germs 4) for vaccine kinds; *Reuses scene* Size Ladder (microbes-everywhere 1).

---

### mind.brain-and-nerves — Brain and nerves
**Verdict:** ★★★ Neurons, pulses and the brain's shape are inside a head and a body; a flat picture cannot show a message travelling or the brain's parts.

1. **Name:** A Message Along a Nerve
   - **Kind:** SIM
   - **Shows:** One neuron with dendrites, cell body, axon with myelin, and a synapse gap; a pulse runs along it.
   - **Child can:** Fire the neuron; slide myelin on or off and axon width; watch the gap release chemical messengers.
   - **Teaches:** A pulse travels at 1 to 100 m/s, faster with myelin, and crosses a gap by chemical (L4); all-or-nothing spike and the Dominoes for a Spike activity (L5).
   - **Build:** Neuron mesh, pulse shader, synapse particles, speed readout. Size: M
   - **Reuse:** cell viewer; neuron network engine
   - **Care:** Pulse is electrochemical, not like a wire current; say so.
2. **Name:** Reflex Arc
   - **Kind:** WALK
   - **Shows:** A hand touching a hot tawa; message goes up a sensory nerve to the spinal cord, and straight back to a muscle, with a slower path to the brain.
   - **Child can:** Touch the tawa; slide time; show reflex or chosen path.
   - **Teaches:** A reflex does not wait for the brain; it is faster (Reflex, Learnt or Chosen; L4).
   - **Build:** Arm and spine model, route lines, timer. Size: M
   - **Reuse:** body viewer
   - **Care:** The brain can hold back some reflexes; do not say it has no part.
3. **Name:** Brain Parts
   - **Kind:** VIEW
   - **Shows:** A 3D brain with cerebrum lobes, cerebellum and brain stem; skull, three coverings and fluid layers peel back.
   - **Child can:** Peel layers; tap a part for its main jobs; cut a slice.
   - **Teaches:** The three main parts and their jobs (L4 names; L5 protection, cortex, localisation).
   - **Build:** Segmented brain mesh, layer peel, labels. Size: L
   - **Reuse:** brain viewer
   - **Care:** Say parts work together; "the brain uses only 10%" is a myth. No existing model listed: build.
4. **Name:** The Brain Learns
   - **Kind:** SIM
   - **Shows:** A small web of neurons; practising an action thickens the links used; unused links thin.
   - **Child can:** Practise a task (tap); wait days; compare mirror drawing early and late.
   - **Teaches:** Practice changes the brain at any age (Mirror Star Test, plasticity, pruning; L5).
   - **Build:** Node graph with weights, practice rule. Size: M
   - **Reuse:** neuron network engine
   - **Care:** Simple model of strengthening; real change has many parts.
5. **Name:** The Pupil Reflex
   - **Kind:** SIM
   - **Shows:** A big eye; the pupil narrows in bright light, widens in dim.
   - **Child can:** Slide light; see the nerve path highlighted.
   - **Teaches:** A reflex you can watch (Pupil Test; L4).
   - **Build:** Eye mesh, pupil animation. Size: S
   - **Reuse:** body viewer
   - **Care:** none

---

### mind.brain-habits — Habits, rewards and the storytelling brain
**Verdict:** ★★ Showing which parts of the brain are busy when a habit forms and what dopamine signals helps, but the main work is the child's own tests.

1. **Name:** A Habit Moves In
   - **Kind:** WALK
   - **Shows:** A brain slice; a new action first lights the front deciding part; with repeats, activity moves to deeper habit parts.
   - **Child can:** Repeat an action 1, 10, 100 times; add a cue; change the reward.
   - **Teaches:** Repeating moves an action from deciding to automatic; a cue, an action and a reward (Habit Loops, Colour Word Race; L4).
   - **Build:** Brain slice with 3 regions, activity glow timeline. Size: M
   - **Reuse:** brain viewer
   - **Care:** Say regions are simplified; habit is not fixed, and not a "21 days" rule.
2. **Name:** Dopamine Says "Better Than Expected"
   - **Kind:** SIM
   - **Shows:** A dopamine cell and a graph; a cue then a reward arrives early, on time, late, or not at all.
   - **Child can:** Change when and how big the reward is; see the cell firing.
   - **Teaches:** Dopamine signals surprise and wanting more than liking (Star Envelope; L4).
   - **Build:** Cell model, firing-rate graph. Size: S
   - **Reuse:** neuron network engine; graph engine
   - **Care:** Do not say dopamine is the "pleasure chemical"; the screen says it mostly drives wanting.
3. **Name:** Networks Light Up
   - **Kind:** VIEW
   - **Shows:** A brain with the default network, focus network and salience network shown as coloured regions; rest, hard task and practised task.
   - **Child can:** Pick a state; see which regions glow brighter.
   - **Teaches:** A resting brain is busy; practised tasks leave room for the mind to wander (Beep and Check; L5).
   - **Build:** Brain mesh with network overlays. Size: M
   - **Reuse:** brain viewer
   - **Care:** Scans show blood use, not thoughts; networks are blurred regions, so the screen says this.

---

### mind.brains-and-computers — Brains and computers
**Verdict:** ★ A neural network is easy to show as a stack of nodes, but a flat 2D diagram and the bean activity do most of the teaching.

1. **Name:** Mango Machine
   - **Kind:** SIM
   - **Shows:** One artificial neuron with inputs (colour, softness, smell), weight sliders and a threshold; mangoes arrive and the child corrects it.
   - **Child can:** Tap right or wrong; watch weights nudge; set weights by hand.
   - **Teaches:** A perceptron learns by nudging weights after each mistake (Mango Machine; L5).
   - **Build:** Node, weights, training loop with 20 mangoes. Size: S
   - **Reuse:** neuron network engine
   - **Care:** Say "knowing" is not shown; the beans do sums only.
2. **Name:** Layers of Features
   - **Kind:** VIEW
   - **Shows:** A 3D stack of layers: edges, then parts, then whole shapes, for a drawn digit or a mango.
   - **Child can:** Draw or pick an image; look at each layer; try a sticker to fool the net.
   - **Teaches:** Layers pick out small features first and bigger patterns later; a network can be fooled (L5).
   - **Build:** Layered grid viewer, small pre-trained net run in browser. Size: M
   - **Reuse:** neuron network engine
   - **Care:** No AI at run time, just a small fixed net; say networks are unlike living brains.

---

### mind.brains-that-struggle — When brains struggle
**Verdict:** ★ One scene about spare routes is useful; the rest is about people and needs care, not 3D.

1. **Name:** Lost Links
   - **Kind:** SIM
   - **Shows:** A network of neurons with a message path; the child removes links and sees how many can go before the message stops.
   - **Child can:** Tap links to remove; add a spare route; slide age.
   - **Teaches:** A brain can lose many cells before trouble shows (Lost Links Test; L5).
   - **Build:** Node graph with path search. Size: S
   - **Reuse:** neuron network engine
   - **Care:** Illness is not blamed on the person; the screen says this models one idea only. Do not rank brains.

---

### mind.sense-of-self — A sense of self
**Verdict:** ★ The cell membrane and the mirror test can be shown in 3D; the rest is inner experience.

1. **Name:** A Gate, Not a Wall
   - **Kind:** SIM
   - **Shows:** A cell with a membrane, channels and pumps; molecules arrive.
   - **Child can:** Close all gates (cell dies), open selective gates, add a pump.
   - **Teaches:** A cell keeps an inside different from the outside while letting things pass (Cucumber Edge Test; L4).
   - **Build:** Membrane patch with channels, particle flow. Size: M
   - **Reuse:** cell viewer; particle box
   - **Care:** Bacteria and cells are living beings, not "it"; use "she/they" in the text.
2. **Name:** The Mirror Mark Test
   - **Kind:** SIM
   - **Shows:** A room with a mirror; an animal (child, chimp, elephant, magpie, cleaner fish) with a mark on the body.
   - **Child can:** Place a mark; see whether the animal touches the mark; step through the four steps from "who is that?" to "that is me".
   - **Teaches:** What the mirror test shows and does not (L5).
   - **Build:** Planar reflection, 5 animal models, scripted behaviour. Size: M
   - **Reuse:** none
   - **Care:** Failing is not "no self"; add the dog smell test. Behaviour is from published studies, not invented; credit Gallup and others.

---

### mind.thinking-and-memory — Thinking and memory
**Verdict:** ★ A walk through a house to place things in memory fits 3D; the rest uses the child's own tests.

1. **Name:** Memory Walk
   - **Kind:** SIM
   - **Shows:** A small home with six places along a route; items can be placed at each place, then hidden.
   - **Child can:** Place 6 items; walk the route; recall in order; compare with no route.
   - **Teaches:** Linking things to places helps recall (Memory Walk Through Your Home; L3).
   - **Build:** Small home model, route, item cards. Size: M
   - **Reuse:** none
   - **Care:** Say the method works for many people; results differ.
- *Reuses scene* The Brain Learns (brain-and-nerves 4) for "practice strengthens links" at L3 and L5.

---

### mind.thinking-without-brains — Does thinking need a brain?
**Verdict:** ★★ Showing how cells without nerves find food and mazes is a strong use of a moving scene.

1. **Name:** Run and Tumble
   - **Kind:** SIM
   - **Shows:** A swimming bacterium in a gradient of food; the flagella spin and she tumbles at random.
   - **Child can:** Toggle sensing on or off; move the food; slide how long the memory lasts.
   - **Teaches:** A bacterium compares now with a moment ago and finds food (Run and Tumble; L5).
   - **Build:** Bacterium model, gradient field, random turn rule. Size: M
   - **Reuse:** cell viewer; particle box
   - **Care:** Say whether she "decides" is an open question; do not claim a brain.
2. **Name:** Slime Mould Maze
   - **Kind:** SIM
   - **Shows:** A slime mould with tubes on a maze or map of six hamlets with food spots; short tubes thicken, long ones fade.
   - **Child can:** Place food; block a road; step time.
   - **Teaches:** A single cell with no brain finds a short path and a good network (The race of the pulses, Roads for six hamlets; L5).
   - **Build:** Tube network simulation with flow rule. Size: M
   - **Reuse:** map engine
   - **Care:** It is a model of the published rule; say nobody is in charge.
3. **Name:** The Turned Sprout
   - **Kind:** WALK
   - **Shows:** A moong sprout turned sideways; the root tip senses gravity and bends down over a day.
   - **Child can:** Slide time; turn the pot; zoom to the root cap.
   - **Teaches:** Plants sense and respond without a brain (Turned Sprout Test; L5).
   - **Build:** Sprout mesh with bending growth. Size: S
   - **Reuse:** plant viewer
   - **Care:** Say we still argue whether this is "thinking".

---

### motion.describing-motion — Describing motion
**Verdict:** ★★★ Position, velocity and acceleration are best learned by moving a thing and watching live graphs; no flat picture does this.

1. **Name:** Motion Lab
   - **Kind:** SIM
   - **Shows:** A track with a car; a strobe leaves dots at equal times; live graphs of position, velocity and acceleration.
   - **Child can:** Set a starting speed and push; switch graphs; read slope and area.
   - **Teaches:** Steady motion, speeding up and slowing down on dots and graphs (Dot Trail, distance-time and velocity-time graphs; L4 dots; L5 slope and area).
   - **Build:** Car, strobe dots, three linked graphs. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** The existing PhET Moving Man covers part; build ours to link dots, graphs and Indian settings.
2. **Name:** Tilting Water
   - **Kind:** SIM
   - **Shows:** A tumbler of water on a towel on a table; a hand pulls it.
   - **Child can:** Drag the towel with different speeds; pull steadily, start, stop, turn.
   - **Teaches:** The water tilts only when speed changes (Tilting Water; L4).
   - **Build:** Cart with simple tilting-surface model, accelerometer readout. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Water surface is a simple tilt model, not full fluid; say so.
3. **Name:** Where Is It? Coordinates
   - **Kind:** VIEW
   - **Shows:** A sticker on a line, a sheet and in a room with axes.
   - **Child can:** Move the sticker; change the reference point; see the numbers change.
   - **Teaches:** Position needs a reference point; 1 number on a line, 2 on a plane, 3 in space (Where is the coin, Find My Sticker; L4, L5).
   - **Build:** Axes, draggable point. Size: S
   - **Reuse:** number viewer
   - **Care:** none
4. **Name:** Falling Nuts
   - **Kind:** SIM
   - **Shows:** A string with 4 nuts dropped onto a plate; clicks sound at each hit.
   - **Child can:** Space the nuts equally or 1:3:5:7; drop; compare the beat.
   - **Teaches:** Falling things cover 1, 3, 5, 7 parts in equal times (Falling String Test; L5).
   - **Build:** 4 balls, plate, sound. Size: S
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Air resistance is off; say so.
5. **Name:** The Rolling Dot
   - **Kind:** SIM
   - **Shows:** A wheel rolling on the ground with a dot on its rim; the dot's path is traced.
   - **Child can:** Change the dot's place (rim, middle); roll.
   - **Teaches:** The same motion gives different paths for different watchers; the path is arches (Wheel and the Arches; L5).
   - **Build:** Wheel and path trace. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none
6. **Name:** Two Watchers
   - **Kind:** SIM
   - **Shows:** A train carriage with a ball dropped inside; one camera on the platform, one inside.
   - **Child can:** Switch camera; change train speed; drop the ball.
   - **Teaches:** The path depends on the watcher; there is no single "real" path (frame of reference; L4 to L5; reused by Newton's laws).
   - **Build:** Train, ball, two cameras with path trace. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Say both pictures are right.

---

### motion.kinds-of-motion — Rolling, sliding, spinning, swinging and bouncing
**Verdict:** ★★ Young children gain from seeing each motion and a path from two sides, but most work is with the body and real things.

1. **Name:** Keys From Two Sides
   - **Kind:** VIEW
   - **Shows:** Keys swung round on a string; a top camera sees a circle, a side camera sees back-and-forth.
   - **Child can:** Switch camera; drag to orbit freely.
   - **Teaches:** One round motion can look back and forth from the side (Round or Back and Forth; L2).
   - **Build:** Rotating key on string, 2 cameras. Size: S
   - **Reuse:** none
   - **Care:** Link to the Earth seen from far away.
2. **Name:** Roll or Slide
   - **Kind:** SIM
   - **Shows:** A steel dabba pushed along a floor, rolling on its side or sliding on its flat end.
   - **Child can:** Choose roll or slide; set the push; compare distance.
   - **Teaches:** Rolling goes further than sliding (Roll or Slide Test; L1).
   - **Build:** Two shapes with friction settings. Size: S
   - **Reuse:** mechanics engine
   - **Care:** Say it is a model with fixed friction numbers.
3. **Name:** Squash and Spring
   - **Kind:** SIM
   - **Shows:** A rubber ball and a dough ball dropped; slow motion shows squashing.
   - **Child can:** Pick ball; slow down time; change floor.
   - **Teaches:** A thing bounces when it squashes and springs back (Bounce Test; L1).
   - **Build:** Soft-body deformation, slow motion. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Say the deformation is exaggerated to show the idea.

---

### motion.momentum — Momentum and things that are conserved
**Verdict:** ★★★ Collisions are over in an instant and conservation is invisible; a scene can slow them and show totals.

1. **Name:** Coin Train
   - **Kind:** SIM
   - **Shows:** A row of 5 touching coins or steel balls; one is flicked in.
   - **Child can:** Choose how many coins hit; change masses; see which leave.
   - **Teaches:** Momentum passes along (Coin Train Test; L4).
   - **Build:** 1D collision physics, momentum bars. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Say ideal elastic balls; real coins lose energy.
2. **Name:** Collision Lab
   - **Kind:** SIM
   - **Shows:** Two carts on a track with a momentum and energy ledger beside them.
   - **Child can:** Set mass, speed, direction, sticky or bounciness (0 to 1); read plus and minus.
   - **Teaches:** Total momentum stays the same; movement energy turns into heat and sound in sticky hits (Momentum ledger, bounciness; L5).
   - **Build:** 1D collision with ledger. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Heat is a bar, not shown by the physics; say it.
3. **Name:** Carrom Corner
   - **Kind:** SIM
   - **Shows:** A carrom board with a striker and coins.
   - **Child can:** Aim a glancing hit; change masses; see arrows split.
   - **Teaches:** Equal coins leave at a right angle; momentum has direction (Coin Corner; L4, L5).
   - **Build:** 2D collision on board. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Right angle holds only for equal masses and bouncy hits.
4. **Name:** Recoil and Rocket
   - **Kind:** SIM
   - **Shows:** A cart with a spring and a throwing cannon; a rocket in space with gas particles.
   - **Child can:** Fire; change load; toggle air.
   - **Teaches:** Pushing something forward pushes you back; a rocket needs no air (Balloon Rocket, recoil; L4).
   - **Build:** Cart, gas particles. Size: M
   - **Reuse:** mechanics engine; particle box
   - **Care:** none
5. **Name:** Crumple Zone
   - **Kind:** SIM
   - **Shows:** A toy car with clay passenger hitting a wall; stop time and force graph.
   - **Child can:** Change belt, crumple length and speed; replay.
   - **Teaches:** A longer stop means a smaller force (Crash test; L4).
   - **Build:** Car, passenger, force graph. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Use a clay toy passenger, not a person.
- *Reuses scene* Spin Stool (spinning 5) for angular momentum.

---

### motion.newtons-laws — Newton's laws
**Verdict:** ★★★ Forces and changes of motion are the core of physics, and a scene lets a child change one thing at a time.

1. **Name:** Coin and Card
   - **Kind:** SIM
   - **Shows:** A coin on a card on a glass; flick the card.
   - **Child can:** Set flick speed and coin weight.
   - **Teaches:** Inertia (L3).
   - **Build:** Rigid bodies. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none
2. **Name:** Friction Floor
   - **Kind:** SIM
   - **Shows:** A ball rolling on towel, doormat, bare floor and ice.
   - **Child can:** Pick the floor; set friction down to zero.
   - **Teaches:** Things stop because of friction (How Far Will It Roll; L3).
   - **Build:** Floor materials, friction slider. Size: S
   - **Reuse:** mechanics engine
   - **Care:** Say that no friction at all is only a model on Earth.
3. **Name:** Hanging Bag Cart
   - **Kind:** SIM
   - **Shows:** A cart on a table pulled by a hanging bag through a pulley.
   - **Child can:** Change the bag's weight and the cart load; read acceleration and time.
   - **Teaches:** Second law: force and mass decide acceleration (Hanging Bag Cart; L4).
   - **Build:** Cart, pulley, graph. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Say the thread is massless in the model.
4. **Name:** Fall Together
   - **Kind:** SIM
   - **Shows:** A book and a sheet of paper dropped; a switch removes the air; the Moon with a hammer and feather.
   - **Child can:** Toggle air; change planets.
   - **Teaches:** All things fall together without air (Book and Paper; L4).
   - **Build:** Drop with drag. Size: S
   - **Reuse:** mechanics engine
   - **Care:** Say air is the reason paper falls slowly.
5. **Name:** Lift Scale
   - **Kind:** SIM
   - **Shows:** A person on a scale inside a lift.
   - **Child can:** Start, stop, change speed.
   - **Teaches:** The reading changes only when speed changes (Lift Scale; L4).
   - **Build:** Lift, scale, accelerometer. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Weight and the scale reading are different; label both.
6. **Name:** Pair Pushers
   - **Kind:** SIM
   - **Shows:** Two skaters on ice pushing each other, with force arrows.
   - **Child can:** Change masses; push.
   - **Teaches:** Pushes come in pairs, equal and opposite, on two different things (Two cars, one band; Say both sentences; L5; also cause-and-effect L4).
   - **Build:** Two bodies, arrows. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Do not mark one force as "first"; both arrows appear together.
7. **Name:** Balloon and Rocket
   - **Kind:** SIM
   - **Shows:** An open balloon on a thread track; a closed balloon; a rocket in space.
   - **Child can:** Open or close; add load; toggle air.
   - **Teaches:** Air thrown back pushes the balloon forward; a rocket needs no air (Balloon Track; L5).
   - **Build:** Gas particles, thread track. Size: M
   - **Reuse:** mechanics engine; particle box
   - **Care:** Air does not push on air; say so.
- *Reuses scene* Two Watchers (describing-motion 6) for the Walking Drop and marble on a tray.

---

### motion.physics-of-sport — Physics of sport
**Verdict:** ★★★ Throws, spin and swing in the air cannot be seen well in a field; a scene can slow them and show air.

1. **Name:** Throw Lab
   - **Kind:** SIM
   - **Shows:** A thrower and a ball; the path, range and angle readout.
   - **Child can:** Set angle, speed, release height, air or no air, planet.
   - **Teaches:** Best angle is 45 with no air and lower with real throws; 30 and 60 go equally far (Throw Test; L3, L5).
   - **Build:** Projectile with drag. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Say the sums leave out the thrower's body.
2. **Name:** Curve Ball
   - **Kind:** SIM
   - **Shows:** A ball kicked off-centre, with spin axis and curving path.
   - **Child can:** Set kick point and speed; watch spin and curve.
   - **Teaches:** A spinning ball curves (Not in the Middle; L3, L5).
   - **Build:** Spin, side force. Size: M
   - **Reuse:** mechanics engine
   - **Care:** The side force is simplified.
3. **Name:** Cricket Bends
   - **Kind:** SIM
   - **Shows:** A pitch; a ball with seam; swing, drift and turn shown separately.
   - **Child can:** Set seam angle, speed, ball age, spin.
   - **Teaches:** Three ways a cricket ball bends (L5).
   - **Build:** Pitch, ball, air-flow arrows. Size: L
   - **Reuse:** mechanics engine; wave/field engine
   - **Care:** Cause of swing is still argued; the screen says "one leading explanation".
4. **Name:** Tilt Until It Slips
   - **Kind:** SIM
   - **Shows:** A shoe on a tilting tray.
   - **Child can:** Tilt; change sole.
   - **Teaches:** Grip number (L5).
   - **Build:** Tilt and friction. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none
- *Reuses scene* Squash and Spring (kinds-of-motion 3) with a surface choice for the Bounce Test (L3).

---

### motion.speed — Fast and slow
**Verdict:** ★★ Races, relative speed and rivers are easy to try with moving things in a scene; many ideas are also done by walking.

1. **Name:** Step Race
   - **Kind:** SIM
   - **Shows:** Two walkers in a lane with a clap clock.
   - **Child can:** Set step length, step rate and head start; fair start line.
   - **Teaches:** Speed depends on step length and how often; a head start wins a short race only (Step Race, Head-Start Race; L2).
   - **Build:** Two figures, lane. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none
2. **Name:** Meeting Point
   - **Kind:** SIM
   - **Shows:** Two walkers or trains approaching each other with a tape on the floor and a gap readout.
   - **Child can:** Set speeds and start gap; place the tape; run.
   - **Teaches:** Relative speed and where they meet (Meeting Point; L5).
   - **Build:** Two movers, distance-time lines. Size: S
   - **Reuse:** mechanics engine; graph engine
   - **Care:** none
3. **Name:** River Crossing
   - **Kind:** SIM
   - **Shows:** A boat crossing a river with a current; paths seen from the bank.
   - **Child can:** Aim the boat; set current; compare ground and water speed.
   - **Teaches:** A boat has two speeds at once (Paper River; L5).
   - **Build:** River flow, boat. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
4. **Name:** Light Travel Times
   - **Kind:** WALK
   - **Shows:** A pulse of light from Earth to the Moon, Sun and a planet next to a train, a plane and a spacecraft.
   - **Child can:** Slide distance; race things; slow time to 1000 times.
   - **Teaches:** A ladder of speeds, with light the fastest (L4).
   - **Build:** Scaled space scene. Size: M
   - **Reuse:** orbit engine
   - **Care:** Distances are not to scale with planet sizes; say so.

---

---

### motion.spinning — Spinning
**Verdict:** ★★★ Tops, whirling and turning effects depend on forces and axes that cannot be seen; a scene shows them as arrows the child can change.

1. **Name:** Spinning Top
   - **Kind:** SIM
   - **Shows:** A top on a floor with its axis drawn as an arrow, a wobbling tip and a friction patch.
   - **Child can:** Set spin speed, move the weight between middle and edge, change the floor; watch the lean turn slowly round (precession) and the top fall as it slows.
   - **Teaches:** Why a spinning top stays up, why weight near the edge keeps a spin going and why every top falls in the end (Coin Top, Spinning Coin, Longest-spinning Top; L3).
   - **Build:** Rigid body with angular momentum, axis arrow, friction at tip. Size: L
   - **Reuse:** mechanics engine
   - **Care:** The full reason a top stays up is hard; the screen says this is a simple model and does not show the maths. Link to PhET Torque for older children.
2. **Name:** Whirler
   - **Kind:** SIM
   - **Shows:** A sock on a string whirled in a circle, a string-pull meter and the straight path after release.
   - **Child can:** Set speed, string length and mass; press cut to release; compare turns per second.
   - **Teaches:** A circle needs a pull towards the middle all the time; double the speed needs four times the pull; without it the thing flies off straight (Whirler, Feel the Pull; L4).
   - **Build:** Circular motion with tension, tangent arrow, graph. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Do not show a real "outward force"; the felt push is the body's own inertia, and the screen says so (answers "is centrifugal force real?").
3. **Name:** Coins on the Turntable
   - **Kind:** SIM
   - **Shows:** Coins of two masses at different distances on a turntable; a grip bar on each.
   - **Child can:** Raise the turntable speed; move coins; change the surface.
   - **Teaches:** The outer coin slides first, and a heavy and light coin slide off together; same idea as a banked road (Coins on the Turntable; L4).
   - **Build:** Friction threshold, circular motion. Size: S
   - **Reuse:** mechanics engine
   - **Care:** Say that the heavy and light coin go together only if friction scales with weight.
4. **Name:** Balance Bar
   - **Kind:** SIM
   - **Shows:** A hanger or ruler on a pivot with pegs or coins that can be moved; turning arrows at each peg.
   - **Child can:** Drag pegs along the bar, add weight, push at different distances from a door hinge.
   - **Teaches:** Turning effect equals force times distance from the pivot; a long lever or spanner helps and costs more path (Hanger and Pegs Balance; L5).
   - **Build:** Lever with torque arrows. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
5. **Name:** Spin Stool
   - **Kind:** SIM
   - **Shows:** A person on a stool holding two weights, with a spin readout.
   - **Child can:** Pull the weights in or push them out; add a push.
   - **Teaches:** Pulling mass in speeds up the spin and nobody pushes (swivel-chair spin, angular momentum; L5, also motion.momentum L5).
   - **Build:** Rotation with changing moment of inertia. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Friction is switched off so the effect is clean; say so.
6. **Name:** Bucket and Loop
   - **Kind:** SIM
   - **Shows:** A bucket of water whirled in a vertical circle; a marble inside a kadai.
   - **Child can:** Set speed; set the marble height.
   - **Teaches:** Water stays in only above a speed (Water Stays Up, Marble in the Kadai; L4).
   - **Build:** Vertical circle with particles. Size: M
   - **Reuse:** mechanics engine; particle box
   - **Care:** none
7. **Name:** Spinning Earth
   - **Kind:** VIEW
   - **Shows:** The Earth with an exaggerated bulge at the Equator, a swinging Foucault pendulum and winds curving.
   - **Child can:** Set latitude; speed up days; pick pole, India or Equator.
   - **Teaches:** The spinning Earth bulges, turns a pendulum and bends winds (L5; Moon slows spin).
   - **Build:** Globe, pendulum, wind arrows. Size: L
   - **Reuse:** Earth globe; orbit engine
   - **Care:** Bulge is exaggerated and the screen says by how much.
8. **Name:** Rolling Race
   - **Kind:** SIM
   - **Shows:** A ring and a solid disc rolling down a ramp.
   - **Child can:** Pick shapes, change mass and slope.
   - **Teaches:** Where the weight sits changes how a thing rolls (Rolling Race: ring or solid; L3).
   - **Build:** Rolling bodies. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none

---

### motion.swings-and-pendulums — Swings and pendulums
**Verdict:** ★★★ A pendulum is easy to change one thing at a time, and its swap of height and speed cannot be seen on paper.

1. **Name:** Pendulum Lab
   - **Kind:** SIM
   - **Shows:** A pendulum with stopwatch, a period readout and a length-period graph.
   - **Child can:** Set length, bob weight, start angle and the planet (Earth, Moon, Mars, mountain, equator).
   - **Teaches:** Length (and gravity) set the period; weight and small width do not; four times the length doubles the period (Swing Test, One-Second Pendulum, Four-Times test; L3, L5).
   - **Build:** Pendulum, timer over ten swings, graph. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Wide swings take slightly longer, so show it, not hide it.
2. **Name:** Peg Test
   - **Kind:** SIM
   - **Shows:** A bob, a movable peg and height and speed energy bars.
   - **Child can:** Move the peg, release from different heights.
   - **Teaches:** A bob swings back to the height it started from; height energy turns to movement energy and back (Peg Test, Marble in a Bowl; L4).
   - **Build:** Pendulum with constraint, energy bars. Size: M
   - **Reuse:** mechanics engine; graph engine
   - **Care:** Air drag small so it climbs to "almost" the same height; say so.
3. **Name:** Pumping a Swing
   - **Kind:** SIM
   - **Shows:** A child on a swing with a helper.
   - **Child can:** Push at chosen moments; make the child crouch and stand; change drag.
   - **Teaches:** Pushes at the right moment add up (resonance); pumping adds energy (Push at the Right Time, Pump the Pendulum; L3, L4).
   - **Build:** Driven swing with body model. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
4. **Name:** Pendulum Wave
   - **Kind:** VIEW
   - **Shows:** Fifteen pendulums of slightly different lengths.
   - **Child can:** Start; slow time; change length steps.
   - **Teaches:** Length decides beat, so beats drift in and out of step (A Pendulum Wave; L3).
   - **Build:** 15 pendulums. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none
5. **Name:** Clocks That Fall into Step
   - **Kind:** SIM
   - **Shows:** Two pendulum clocks hung on one beam.
   - **Child can:** Make the beam stiff or loose; start them out of step.
   - **Teaches:** Coupled swingers fall into step with nobody in charge (L5; Two Pendulums Share a String, L3).
   - **Build:** Coupled oscillators. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
6. **Name:** Inside a Pendulum Clock
   - **Kind:** VIEW
   - **Shows:** A pendulum with an anchor escapement, toothed wheel and falling weight.
   - **Child can:** Swing the pendulum; add or remove the weight; change length to see it run fast or slow.
   - **Teaches:** A clock has a beat-keeper, a counter and an energy supply; heat lengthens the rod (L5).
   - **Build:** Gear and anchor mesh. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
7. **Name:** Sand Patterns
   - **Kind:** SIM
   - **Shows:** A funnel pendulum that can swing in two directions, drawing a trace.
   - **Child can:** Set the two lengths.
   - **Teaches:** Two swings make looped figures (Pendulum Pictures in Salt; L3, L5).
   - **Build:** Two-axis pendulum, trace. Size: S
   - **Reuse:** mechanics engine
   - **Care:** none

---

### nothing-and-forever.infinity — Infinity
**Verdict:** ★★ The endless lodge and the endless zoom need movement to be felt; the counting and sorting is better on paper.

1. **Name:** Number Line Forever
   - **Kind:** VIEW
   - **Shows:** A number line with markers for thousand, lakh and crore and old Indian big-number names.
   - **Child can:** Pan right without end; zoom out; the counter jumps by tens.
   - **Teaches:** There is no biggest number; very many is not infinite (Walk the Number Line, Old Indian Ladder; L3).
   - **Build:** Log zoom. Size: S
   - **Reuse:** number viewer
   - **Care:** none
2. **Name:** The Endless Lodge
   - **Kind:** SIM
   - **Shows:** A corridor of rooms stretching to the horizon, each with a guest.
   - **Child can:** Add one guest, then a bus of endless guests; watch everyone shift.
   - **Teaches:** A full lodge can take more guests, so infinite is unlike finite (Act Out the Endless Lodge; L5).
   - **Build:** Instanced rooms, shift animation. Size: M
   - **Reuse:** number viewer
   - **Care:** Say this is a thought experiment, not a real hotel.
3. **Name:** Pair Them Off
   - **Kind:** SIM
   - **Shows:** Two rows (all numbers, even numbers) joined by lines; a queue that zig-zags through all fractions.
   - **Child can:** Draw pairs; step the queue.
   - **Teaches:** Pairing compares sizes without counting; evens and fractions are as many as counting numbers (L5).
   - **Build:** Pairing lines, grid walk. Size: S
   - **Reuse:** number viewer
   - **Care:** Say endless decimals cannot be paired (diagonal trick, on paper).
4. **Name:** Mirror Tunnel
   - **Kind:** VIEW
   - **Shows:** Two mirrors facing each other with a lamp between.
   - **Child can:** Tilt a mirror; count reflections.
   - **Teaches:** Reflections seem endless but fade; is anything real infinite? (Mirror Tunnel; L3).
   - **Build:** Mirror recursion up to a limit. Size: S
   - **Reuse:** none
   - **Care:** Say real mirrors lose light, so they do end.
5. **Name:** Halving Strip
   - **Kind:** SIM
   - **Shows:** A strip of length 1 cut in half repeatedly, the pieces stacked.
   - **Child can:** Halve again; see the total.
   - **Teaches:** Endless pieces can add up to a finite total (L5; Zeno in describing-motion L5).
   - **Build:** Strip. Size: S
   - **Reuse:** number viewer
   - **Care:** none

---

### nothing-and-forever.zero — Zero
**Verdict:** ★ Place value with beans and bowls is a hands-on job; the vacuum idea gains from a scene.

1. **Name:** Katori Abacus
   - **Kind:** SIM
   - **Shows:** Bowls for ones, tens, hundreds with beans; a number display.
   - **Child can:** Drop beans; leave a bowl empty; compare 205 and 52.
   - **Teaches:** A zero holds an empty place (katori abacus, missing zero test; L3).
   - **Build:** 4 bowls, bean counts. Size: S
   - **Reuse:** number viewer
   - **Care:** none
2. **Name:** Pump and Walls
   - **Kind:** SIM
   - **Shows:** A glass chamber with gas particles and a pump.
   - **Child can:** Pump; cool; add a wall leak.
   - **Teaches:** Pumping gets close to empty, never fully; even empty space holds light and fields (Pump and Walls, vacuum, absolute zero; L5).
   - **Build:** Particle chamber with leakage and background glow. Size: M
   - **Reuse:** particle box
   - **Care:** Zero-point motion is not shown as stillness; say motion does not stop at absolute zero.

---

### order-chaos.cause-and-effect — Cause and effect
**Verdict:** ★★ A chain of pushes is best seen as it happens and rebuilt by the child.

1. **Name:** Domino Line
   - **Kind:** SIM
   - **Shows:** A line of dominoes with a gap slider, one missing domino and a bell at the end.
   - **Child can:** Set gap, add or remove one domino, push the first; slow time.
   - **Teaches:** A push passes along a line and stops at a wide gap (Domino Gap Test; L2).
   - **Build:** Rigid dominoes. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
2. **Name:** Chain Machine Builder
   - **Kind:** SIM
   - **Shows:** A tabletop with ramps, balls, dominoes and a bell.
   - **Child can:** Place parts and press go; aim to ring the bell with one push.
   - **Teaches:** A chain of causes; one effect can have many causes (Chain Reaction Machine; L2, L4).
   - **Build:** Parts palette, physics, saving. Size: L
   - **Reuse:** mechanics engine
   - **Care:** none
- *Reuses scene* Coin Train (momentum 1) for the Coin Chain and *Pair Pushers* (newtons-laws 6) for the Two Rubber Bands Test.

---

### order-chaos.chance — Chance
**Verdict:** ★ Many tosses are quicker in a scene, but the child's own tosses teach more.

1. **Name:** Toss Lab
   - **Kind:** SIM
   - **Shows:** A coin, a die, two dice and a bottle cap tossed in 3D, with a tally graph.
   - **Child can:** Toss one or a hundred; pick the object; compare predicted and real counts; scatter rice on a square.
   - **Teaches:** One toss is unknown, many tosses settle; a coin has no memory (Coin Test, Six Test, Bottle Cap test, Two dice; L2, L4).
   - **Build:** Rigid tossing, tally histogram. Size: M
   - **Reuse:** probability engine; mechanics engine; graph engine
   - **Care:** Bottle cap odds depend on its shape; the screen says it is a model of one cap.
2. **Name:** Coin Machine
   - **Kind:** SIM
   - **Shows:** A machine that launches a coin with set speed and spin.
   - **Child can:** Set launch values to the same or slightly different numbers.
   - **Teaches:** Identical launches give the same result, so chance comes from what we cannot measure (L4 big question).
   - **Build:** Coin physics. Size: S
   - **Reuse:** mechanics engine
   - **Care:** Say whether nature is truly random is open.

---

### order-chaos.counting-ways — Counting the ways
**Verdict:** ★ Two ideas (shuffles and Pascal's triangle) are shown well with moving cards and balls; the rest is counting.

1. **Name:** Riffle Shuffle
   - **Kind:** SIM
   - **Shows:** A deck of 10 numbered cards shuffled.
   - **Child can:** Shuffle 1 to 8 times; count rising runs.
   - **Teaches:** One shuffle leaves most of the order (Shuffle Fingerprint Test; L5).
   - **Build:** Cards, shuffle model. Size: M
   - **Reuse:** probability engine
   - **Care:** Real hands shuffle unevenly; say so.
2. **Name:** Meru Prastara Board
   - **Kind:** SIM
   - **Shows:** A pegboard where balls fall into bins, with a Meru triangle of counts.
   - **Child can:** Drop 1 to 1000 balls; change rows.
   - **Teaches:** Counting ways makes the middle most likely (Meru Prastara; L5).
   - **Build:** Peg physics, histogram. Size: M
   - **Reuse:** probability engine
   - **Care:** Credit Pingala and Halayudha.

---

### order-chaos.entropy — Entropy
**Verdict:** ★★★ Why mixing is one-way depends on counting hidden arrangements; a scene with many particles shows what a drawing cannot.

1. **Name:** Mixing Box
   - **Kind:** SIM
   - **Shows:** A box with a wall; blue and red particles on two sides; remove the wall.
   - **Child can:** Set particle count (4 to 4,000); remove the wall; reverse time.
   - **Teaches:** With few particles they return to neat; with many they never do (Die and Coins Test, Ink Drop; L4).
   - **Build:** Particle box, order meter. Size: M
   - **Reuse:** particle box; graph engine
   - **Care:** Entropy is not just "disorder"; the screen says so.
2. **Name:** Hot and Cold Blocks
   - **Kind:** SIM
   - **Shows:** Two blocks of jiggling particles touching.
   - **Child can:** Set temperatures; touch.
   - **Teaches:** Heat spreads from hot to cold by chance (L4).
   - **Build:** Particles with energy exchange. Size: M
   - **Reuse:** particle box
   - **Care:** none
3. **Name:** Backwards Movie
   - **Kind:** WALK
   - **Shows:** A cup of tea mixing, an egg breaking, a ball bouncing, played forwards and back.
   - **Child can:** Reverse; guess which is real.
   - **Teaches:** Some films look wrong in reverse (L4).
   - **Build:** Three scripted clips. Size: S
   - **Reuse:** none
   - **Care:** Bouncing ball in reverse looks possible; use that on purpose.
4. **Name:** Coins Drift to Mix
   - **Kind:** SIM
   - **Shows:** A row of coins flipped one at a time by a die.
   - **Child can:** Step; add coins.
   - **Teaches:** A neat row drifts to a mixed one with nothing pushing it (L4).
   - **Build:** Coin row. Size: S
   - **Reuse:** probability engine
   - **Care:** none

---

### order-chaos.order-and-chaos — Order and chaos
**Verdict:** ★★★ Chaos is a feeling for how tiny differences grow; a scene can run two copies side by side.

1. **Name:** Dome and Bowl
   - **Kind:** SIM
   - **Shows:** A marble on an upturned kadai and in a bowl.
   - **Child can:** Release the marble from slightly different places; trails shown.
   - **Teaches:** Same rule, predictable or not (Dome and Bowl; L4).
   - **Build:** Surface physics, trails. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
2. **Name:** Double Pendulum Twins
   - **Kind:** SIM
   - **Shows:** Two double pendulums started almost the same.
   - **Child can:** Set the small difference; run.
   - **Teaches:** Tiny differences double and grow (butterfly effect; L4).
   - **Build:** Double pendulum. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
3. **Name:** Lorenz Butterfly
   - **Kind:** VIEW
   - **Shows:** A 3D path that never repeats.
   - **Child can:** Start two paths.
   - **Teaches:** Chaos has a shape (L4).
   - **Build:** Lorenz path. Size: S
   - **Reuse:** none
   - **Care:** A butterfly does not cause a storm; say so.
4. **Name:** Flock Without a Leader
   - **Kind:** SIM
   - **Shows:** Birds with three simple rules.
   - **Child can:** Set rules.
   - **Teaches:** Order grows with no leader (L4).
   - **Build:** Boids. Size: M
   - **Reuse:** none
   - **Care:** Real flocks are different.
5. **Name:** Leaf or Ball
   - **Kind:** SIM
   - **Shows:** A paper ball and a flat leaf falling.
   - **Child can:** Drop many times.
   - **Teaches:** A flat leaf lands elsewhere each time (L2).
   - **Build:** Fall with air model. Size: M
   - **Reuse:** mechanics engine
   - **Care:** Flutter is a simplified model, not a real air solver.

---

### order-chaos.zero-sum — Zero-sum and win-win
**Verdict:** NONE. Payoffs and choices are about people; chana, cards and a table do it better than a scene.

---

### patterns-symmetry.fractals-and-spirals — Fractals and spirals
**Verdict:** ★★★ Zooming into repeats and growing spirals need movement and sliders; a still picture hides the rule.

1. **Name:** Fractal Builder
   - **Kind:** SIM
   - **Shows:** A tree, fern, Koch curve, Sierpinski triangle and dragon curve drawn in 3D space, built step by step.
   - **Child can:** Slide the number of steps, branch angle and shrink ratio; turn on the chaos game (a die picks the next dot).
   - **Teaches:** One rule repeated gives a fractal; branches get thinner by a rule (Draw a Fractal Tree, Grow a Koch Curve, Chaos Game; L3 picture only, L4 ratios).
   - **Build:** Recursive geometry, instancing, 5 presets. Size: M
   - **Reuse:** pattern engine
   - **Care:** Real fractals repeat only over a limited range of sizes; the screen stops zooming at a limit and says so.
2. **Name:** Coast Ruler
   - **Kind:** SIM
   - **Shows:** A crinkly coast outline (India's coast as one choice) with a ruler walking along it, or a grid of boxes laid over it.
   - **Child can:** Shorten the ruler or box size; read the total length and box count.
   - **Teaches:** A coast has no single length and gets longer with a shorter ruler; box counting gives a roughness number between 1 and 2 (How Long Is the Coast, How Rough Is Your Coast; L3 ruler, L4 box count). Used by landforms L4 (Torn Coast Test).
   - **Build:** Coast polyline, ruler walker, box counter and log graph. Size: M
   - **Reuse:** pattern engine; map engine
   - **Care:** Use an official outline and note both published lengths of India's coast; say a shorter ruler stops being useful at the size of a pebble.
3. **Name:** Sunflower Packing
   - **Kind:** SIM
   - **Shows:** A sunflower or pineapple head, seeds added one at a time at a turn angle.
   - **Child can:** Set the angle between seeds (137.5 or others); count spirals each way.
   - **Teaches:** Only the golden angle packs seeds with no gaps and no rays; spiral counts are Fibonacci numbers (Count the Pineapple Spirals, Be a Sunflower; L3, L4).
   - **Build:** Seed placement, spiral highlights. Size: M
   - **Reuse:** plant viewer; pattern engine
   - **Care:** Do not say the plant knows the number; the screen says the pattern follows from where the next gap is.
4. **Name:** Shell Grower
   - **Kind:** SIM
   - **Shows:** A snail shell built by adding rings around a tube.
   - **Child can:** Slide growth rate and opening size; compare equal-gap and growing-gap spirals.
   - **Teaches:** Adding the same fraction each turn keeps the shape (Grow a Shell Spiral, Equal Gaps or Growing Gaps; L3, L4).
   - **Build:** Parametric shell mesh. Size: M
   - **Reuse:** pattern engine
   - **Care:** The snail is a living being who builds the shell from the inside; say she never leaves it.
5. **Name:** Stick and Wander
   - **Kind:** SIM
   - **Shows:** A seed with random walkers that stick when they touch it, forming branches.
   - **Child can:** Release many walkers; change stickiness.
   - **Teaches:** Branching with no plan: the tips that stick out grow fastest (Stick and Wander, snowflake arms; L3, L4).
   - **Build:** Random walkers on a grid. Size: M
   - **Reuse:** particle box; pattern engine
   - **Care:** none
6. **Name:** Leaf Staircase
   - **Kind:** SIM
   - **Shows:** A stem with leaves placed at an angle each time, seen from above.
   - **Child can:** Slide the angle; compare to 1/2, 1/3, 2/5 and the golden angle.
   - **Teaches:** Leaves turn by a fraction so none shade each other (Leaf Staircase; L4).
   - **Build:** Stem and leaves. Size: S
   - **Reuse:** plant viewer; pattern engine
   - **Care:** none

---

### patterns-symmetry.symmetry-in-nature — Symmetry in nature
**Verdict:** ★★★ Mirror, turn and flip are moves, and moves are better shown than drawn.

1. **Name:** Mirror Butterfly
   - **Kind:** SIM
   - **Shows:** Half a butterfly, a mirror and the whole seen in it.
   - **Child can:** Drag the mirror; fold a leaf or face; tap to see the other half.
   - **Teaches:** Symmetry is two halves that match, but never exactly (Mirror Test; L1).
   - **Build:** Reflection plane, butterfly mesh. Size: S
   - **Reuse:** pattern engine
   - **Care:** Say real bodies only nearly match.
2. **Name:** Fold or Turn
   - **Kind:** SIM
   - **Shows:** Shapes (leaf, star, flower, kolam) with fold lines and a turning wheel.
   - **Child can:** Fold along lines; turn and count how many times it looks the same.
   - **Teaches:** Line and rotational symmetry, order (Fold or Turn, Turn Snap; L3).
   - **Build:** Shapes, fold and rotate. Size: M
   - **Reuse:** pattern engine
   - **Care:** none
3. **Name:** Two Mirrors
   - **Kind:** SIM
   - **Shows:** Two mirrors with an object between them.
   - **Child can:** Change the angle; count copies; draw a kolam with four quarters.
   - **Teaches:** Copies equal 360 divided by the angle (Two Mirrors, Kolam; L3, L4).
   - **Build:** Mirror reflections, drawing grid. Size: M
   - **Reuse:** pattern engine
   - **Care:** none
4. **Name:** Snowflake Grower
   - **Kind:** SIM
   - **Shows:** A six-sided ice crystal that grows arms.
   - **Child can:** Set temperature and wetness; watch the six arms grow together.
   - **Teaches:** Six matching arms because water molecules join in sixes and arms grow in the same air (Snowflake; L3).
   - **Build:** Growth rule. Size: M
   - **Reuse:** pattern engine; molecule viewer
   - **Care:** In real air no two snowflakes match perfectly; the screen shows small random differences.
5. **Name:** Bubble Raft
   - **Kind:** SIM
   - **Shows:** A tray of bubbles pressed together.
   - **Child can:** Add or remove bubbles; shake.
   - **Teaches:** Crowded bubbles become six-sided in the middle (Bubble Raft; L3).
   - **Build:** 2D packing. Size: M
   - **Reuse:** particle box
   - **Care:** Edge bubbles stay lopsided; show them.
6. **Name:** Fit-Back Count
   - **Kind:** SIM
   - **Shows:** Square, triangle, hexagon and a scalene triangle with an outline.
   - **Child can:** Flip and turn into the outline; count fits.
   - **Teaches:** A regular shape with n sides fits back 2 times n ways (Fit-Back Count; L4).
   - **Build:** Shapes, outline. Size: S
   - **Reuse:** pattern engine
   - **Care:** none
7. **Name:** Left and Right Hands
   - **Kind:** VIEW
   - **Shows:** Two gloves, hands and a pair of amino-acid models that mirror each other.
   - **Child can:** Turn, try to overlay.
   - **Teaches:** Mirror twins cannot be turned into each other (handedness; L3, L4).
   - **Build:** Hand and molecule meshes. Size: M
   - **Reuse:** molecule viewer
   - **Care:** Say life uses mostly one form; why is still not known.
8. **Name:** The Pushed Strip
   - **Kind:** SIM
   - **Shows:** A thin strip pushed end to end.
   - **Child can:** Press; add a tiny nudge.
   - **Teaches:** An even push bends one way or the other (Pushed Strip, symmetry breaking; L4).
   - **Build:** Beam buckling. Size: M
   - **Reuse:** mechanics engine
   - **Care:** none
9. **Name:** Cut Across a Flower and a Fruit
   - **Kind:** VIEW
   - **Shows:** A flower and fruits (okra, lemon) cut across.
   - **Child can:** Slice; turn; count.
   - **Teaches:** Radial and side-to-side symmetry (Cut Across and Count; L3).
   - **Build:** Cut-away meshes. Size: M
   - **Reuse:** plant viewer
   - **Care:** none

---

### planet-earth.earth-shared-home — Earth, our shared home
**Verdict:** ★★ Seeing the whole Earth, its thin air and joined ocean needs a globe; the debates are for discussion.

1. **Name:** Vanishing Borders
   - **Kind:** VIEW
   - **Shows:** The Earth by day and night from orbit with border lines that can be switched off.
   - **Child can:** Zoom; toggle borders, night lights, clouds.
   - **Teaches:** From space, borders are not visible (Vanishing Borders Test; L5).
   - **Build:** Globe, textures. Size: M
   - **Reuse:** Earth globe
   - **Care:** Draw India's border as officially shown by Survey of India; note that maps disagree on some lines.
2. **Name:** One Air, One Ocean
   - **Kind:** SIM
   - **Shows:** Winds and currents carrying a puff of smoke and a set of floating toys round the globe.
   - **Child can:** Drop a puff or a toy; speed days.
   - **Teaches:** What goes up in one place comes down in another (L5).
   - **Build:** Flow-field on globe. Size: M
   - **Reuse:** Earth globe; particle box
   - **Care:** A flow-field is a typical case, not a forecast.
3. **Name:** A Thin Skin
   - **Kind:** VIEW
   - **Shows:** The Earth as a ball with the air layer as a skin.
   - **Child can:** Zoom; compare the Kármán line.
   - **Teaches:** Air is a very thin layer (L5).
   - **Build:** Shells on globe. Size: S
   - **Reuse:** Earth globe; scale ladder
   - **Care:** Edge of air is gradual, not a line.

---

### planet-earth.landforms — Landforms of India and the world
**Verdict:** ★★★ Mountains and plains are huge and slow; a 3D terrain with a time slider is the only way a child can see them.

1. **Name:** India Relief
   - **Kind:** VIEW
   - **Shows:** India's land with height exaggeration, six physical divisions coloured, coasts and islands.
   - **Child can:** Tilt; slide exaggeration; raise the sea; tap a division.
   - **Teaches:** Six landforms and divisions; height from sea level (L4, L5).
   - **Build:** Height-map terrain, labels. Size: L
   - **Reuse:** terrain engine; Earth globe
   - **Care:** Exaggeration is shown on screen.
2. **Name:** Himalaya Rising
   - **Kind:** WALK
   - **Shows:** India's plate moving north into Asia; sea floor folding up.
   - **Child can:** Slide millions of years; cut a cross-section.
   - **Teaches:** The Himalaya is young and rising (L4, L5; rocks L4 Push and fold).
   - **Build:** Plate animation, folding layers. Size: L
   - **Reuse:** terrain engine; Earth globe
   - **Care:** Speed is a few centimetres a year; the clock on screen shows it.
3. **Name:** River Builder
   - **Kind:** SIM
   - **Shows:** A tray of land with rain, a river, silt and a delta.
   - **Child can:** Change rain, slope, cover; step years.
   - **Teaches:** Weathering, erosion, deposition (River drops its silt; L4, L5; soil tilted tray).
   - **Build:** Heightfield erosion. Size: L
   - **Reuse:** terrain engine
   - **Care:** Simplified erosion model.
4. **Name:** Deccan Lava
   - **Kind:** WALK
   - **Shows:** Layers of lava covering a land.
   - **Child can:** Slide time.
   - **Teaches:** Lava made the Deccan plateau and black soil (L5).
   - **Build:** Layer build-up. Size: S
   - **Reuse:** terrain engine
   - **Care:** none
5. **Name:** Where on Earth? Latitude, Longitude and the Clock
   - **Kind:** SIM
   - **Shows:** A globe with grid lines and the Sun's light.
   - **Child can:** Tap a point; read its latitude and longitude; see local time.
   - **Teaches:** Finding India on the world map; one clock for India (L5).
   - **Build:** Globe grid, day-night line. Size: M
   - **Reuse:** Earth globe
   - **Care:** Say time zones are agreements.
- *Reuses scene* Coast Ruler (fractals 2) for the Torn Coast Test.

---

### planet-earth.maps-and-directions — Maps and directions
**Verdict:** ★★★ Maps turn a 3D world into a flat picture, and seeing both side by side is the lesson.

1. **Name:** Bird's-Eye Room
   - **Kind:** SIM
   - **Shows:** A 3D room that can be seen from above.
   - **Child can:** Drag the camera overhead; place symbols and a key; add a north arrow; turn the map.
   - **Teaches:** A map is a view from above (L3).
   - **Build:** Room with top-down toggle. Size: M
   - **Reuse:** map engine
   - **Care:** none
2. **Name:** Sun Compass
   - **Kind:** SIM
   - **Shows:** A house, the Sun moving, a person turning.
   - **Child can:** Set time; turn the person; read directions.
   - **Teaches:** East is where the Sun rises; left and right change when you turn (L3).
   - **Build:** Sun path. Size: S
   - **Reuse:** Earth globe
   - **Care:** Sun rises exactly east only on two days.
3. **Name:** Hidden Hills Box
   - **Kind:** SIM
   - **Shows:** A closed box with holes; a stick measures the height.
   - **Child can:** Poke a stick; draw a map; reveal.
   - **Teaches:** A map of hidden things is measured and guessed (Hidden Hills; L4).
   - **Build:** Hidden hills. Size: M
   - **Reuse:** terrain engine
   - **Care:** Gaps can hide features.
4. **Name:** Contour Hill
   - **Kind:** VIEW
   - **Shows:** A hill sliced into layers with contour lines.
   - **Child can:** Slide water level.
   - **Teaches:** Contour lines show height; close lines mean steep (L4).
   - **Build:** Heightfield contours. Size: M
   - **Reuse:** terrain engine
   - **Care:** none
5. **Name:** Three Distances
   - **Kind:** SIM
   - **Shows:** A hidden coin; circles from three points; GPS satellites.
   - **Child can:** Add distances; place a satellite.
   - **Teaches:** Three distances fix a place (Three Distances, GPS; L4).
   - **Build:** Circles and spheres. Size: M
   - **Reuse:** Earth globe; map engine
   - **Care:** Phone uses signal timing; small time errors become big place errors.
6. **Name:** Triangle on a Ball
   - **Kind:** SIM
   - **Shows:** A ball with a triangle.
   - **Child can:** Draw three right angles.
   - **Teaches:** No flat map can keep everything true (Three Right Angles Test; L5).
   - **Build:** Sphere drawing. Size: M
   - **Reuse:** Earth globe
   - **Care:** none
7. **Name:** Flatten the Globe
   - **Kind:** SIM
   - **Shows:** A globe unrolled into Mercator, equal-area and compromise maps.
   - **Child can:** Switch map; drag Greenland and Africa.
   - **Teaches:** Each map keeps one thing true (L5).
   - **Build:** Projection shaders. Size: L
   - **Reuse:** Earth globe; map engine
   - **Care:** Credit Peters and Mercator; say no map is wrong.

---

### planet-earth.rocks — Rocks
**Verdict:** ★★ The slow journey of a rock and the way layers form is a time story; hand tests need real stones.

1. **Name:** Pebble Tumbler
   - **Kind:** SIM
   - **Shows:** A shaken tiffin with chalk, salt and stone.
   - **Child can:** Shake; change time.
   - **Teaches:** Sharp rocks wear into pebbles then sand (Tiffin Test; L2).
   - **Build:** Shape erosion. Size: M
   - **Reuse:** terrain engine
   - **Care:** none
2. **Name:** Rock Cycle
   - **Kind:** WALK
   - **Shows:** A cutaway of rock turning from one kind to another.
   - **Child can:** Move a rock along arrows; add heat, pressure, rain.
   - **Teaches:** Any rock can become any other (L4).
   - **Build:** Cutaway scene. Size: L
   - **Reuse:** terrain engine
   - **Care:** none
3. **Name:** Layers and Fossils
   - **Kind:** WALK
   - **Shows:** Mud layers burying a leaf or shell.
   - **Child can:** Set burial speed; tilt layers.
   - **Teaches:** Fossils form with quick burial; the oldest layer is at the bottom (Buried Print Test; L4).
   - **Build:** Layer build-up. Size: M
   - **Reuse:** terrain engine
   - **Care:** Most beings leave none.
4. **Name:** Cooling Crystals
   - **Kind:** SIM
   - **Shows:** Hot melt cooling into crystals.
   - **Child can:** Set cooling speed.
   - **Teaches:** Slow cooling gives big crystals (L4).
   - **Build:** Crystal growth. Size: S
   - **Reuse:** molecule viewer
   - **Care:** none
- *Reuses scene* Himalaya Rising (landforms 2) for Push and fold.

---

### planet-earth.soil-and-crops — Soil and crops
**Verdict:** ★★★ What happens under the ground and in tiny gaps cannot be seen; a cutaway shows it.

1. **Name:** Soil Jar
   - **Kind:** SIM
   - **Shows:** A jar of water with sand, silt and clay settling.
   - **Child can:** Shake; set mix.
   - **Teaches:** Soil is rock grains and layers settle by size (Soil Jar; L3).
   - **Build:** Settling grains. Size: S
   - **Reuse:** particle box
   - **Care:** none
2. **Name:** Under the Field
   - **Kind:** VIEW
   - **Shows:** A cutaway of a field with layers, roots and worms.
   - **Child can:** Slice; tap; slide time.
   - **Teaches:** Soil is made of grains, humus, air, water and life (L3, L4).
   - **Build:** Cutaway. Size: M
   - **Reuse:** plant viewer
   - **Care:** none
3. **Name:** Water in the Gaps
   - **Kind:** SIM
   - **Shows:** Water in gravel, sand and fine soil.
   - **Child can:** Switch soil; add mulch.
   - **Teaches:** Water climbs fine soil slowly (Water Climb; L4).
   - **Build:** Pore model. Size: M
   - **Reuse:** particle box
   - **Care:** none
4. **Name:** Bean and Bacteria
   - **Kind:** WALK
   - **Shows:** A bean root with nodules.
   - **Child can:** Slide time.
   - **Teaches:** Beans and bacteria give soil nitrogen (L4).
   - **Build:** Nodule cutaway. Size: M
   - **Reuse:** plant viewer; cell viewer
   - **Care:** Neither partner is "in charge".
- *Reuses scene* River Builder (landforms 3) for the Tilted Tray Rain Test, bare versus covered soil.

---

## Batch summary

### 1. Counts
| Item | Count |
|---|---|
| Topics in batch | 39 |
| ★★★ | 18 |
| ★★ | 10 |
| ★ | 8 |
| NONE | 3 (human-nature, playing-fair, zero-sum) |
| Total scenes (new builds) | 152 |
| SIM / VIEW / WALK | 110 / 24 / 18 |
| Size S / M / L | 46 / 92 / 14 |

Scenes marked "Reuses scene" are not counted. Two scenes are used by several topics and should be built once: Two Watchers (describing-motion 6, used by newtons-laws) and Coast Ruler (fractals 2, used by landforms). The Guinea Worm sieve (parasites 3) is also used for the viruses Three Filters Test.

### 2. Shared pieces named in Reuse (scenes in this batch using each)
| Piece | Scenes |
|---|---|
| mechanics engine | 48 |
| graph engine | 17 |
| particle box | 16 |
| Earth globe | 11 |
| pattern engine | 11 |
| cell viewer | 9 |
| terrain engine | 9 |
| colony engine | 7 |
| map engine | 7 |
| scale ladder | 6 |
| molecule viewer | 6 |
| body viewer | 6 |
| probability engine | 6 |
| neuron network engine | 6 |
| plant viewer | 6 |
| number viewer | 6 |
| spread engine | 3 |
| brain viewer | 3 |
| wave/field engine | 2 |
| orbit engine | 2 |
| existing model (Sketchfab): "The grey inside a pencil, in atoms" | 1 |
| none (stand-alone) | 11 |

### 3. Topics that were hard to judge, and weak spots in this file
- **mind.sense-of-self, mind.brains-that-struggle, mind.brain-habits:** mostly about inner life and illness; I gave only the scenes that show a body or brain part honestly. Any brain-viewer scene needs a careful note that regions are simplified and that people are not ranked.
- **me-and-others.human-nature, playing-fair, order-chaos.zero-sum:** rated NONE; the learning is in people, games and paper. A reviewer may disagree for zero-sum (a trading-market scene is possible but not needed).
- **planet-earth.earth-shared-home:** border drawing in India is a policy question; the scene must use the official Survey of India outline and say that maps disagree on some lines.
- **Terseness:** the sections from order-chaos.entropy onward and in planet-earth (maps, rocks, soil, earth-shared-home) are shorter than the earlier ones. Their Teaches lines name the concept and levels but say little about what changes by level; Build sizes are rough. They need a second pass before building.
- **Existing models:** only one Sketchfab model appeared in this batch's digests (pencil graphite, materials). The licence and credit need checking.
- **Big builds:** Takeover (viruses), Malaria Journey and Guinea Worm (parasites), Brain Parts (brain-and-nerves), Memory Defence (germs), Spinning Top, India Relief, River Builder and Flatten the Globe are the large (L) ones.
