# 3D scene master list: batch 10

Topics: the-very-small (8), waste (3), water (6), weather (9), what-is-life (5), what-is-real (3). Total 34.

Shared piece names used throughout: particle box, wave/field engine, molecule viewer, cell viewer, plant viewer, body viewer, Earth globe, orbit engine, mechanics engine, air-parcel engine, water tray engine, ground cutaway, terrain viewer, scale-zoom engine, nucleus builder, ray optics engine, time-slider walk engine.

---

### the-very-small.light-as-particles — Light comes in packets
**Verdict:** ★★ Photons, hot glow and knocked-out electrons are invisible and are best shown by a child moving the colour and brightness.

1. **Name:** Knock-out Plate
- **Kind:** SIM
- **Shows:** A metal plate with a lamp beside it. Light arrives as separate small packets. Electrons sit in the metal and some fly off when a packet hits.
- **Child can:** Slide the lamp colour from red to violet; slide brightness (number of packets per second); tap "one packet" to fire a single one. A counter shows electrons freed.
- **Teaches:** One packet frees one electron, and only if the packet's colour carries enough energy. Bright red frees none; dim violet frees some (Lenard, Einstein; glow-sticker test, Knock-out game). L5. At L5 a number for energy per packet is shown beside the colour.
- **Build:** Plate, electron spheres, photon packets, colour/brightness sliders, counter. M.
- **Reuse:** particle box
- **Care:** Draw photons as packets of energy, not as tiny bullets with a size; say on screen "a model". Do not show a tiny delay for dim light (there is none).

2. **Name:** Hot Iron Glow
- **Kind:** SIM
- **Shows:** A glowing iron bar and, beside it, a plot of how much light of each colour it gives out, with a peak.
- **Child can:** Slide temperature from dull red to white-blue; the bar's colour and the peak move. Toggle "old wave sum" to see the curve climbing to endless ultraviolet, and Planck's curve turning down.
- **Teaches:** The colour of a glow tells the temperature; the old wave sums failed; steps of energy fixed it (glow ladder; Planck 1900). L5; younger levels would only see colour change.
- **Build:** Glowing mesh with blackbody colour ramp, 2D plot overlay, slider. S.
- **Reuse:** wave/field engine
- **Care:** Most of the glow is infrared we cannot see; mark the invisible range on the plot.

3. **Name:** Light Bounces Off an Electron
- **Kind:** SIM
- **Shows:** A packet of light hits a still electron; the electron recoils and the packet leaves with a longer wavelength.
- **Child can:** Drag the angle at which the packet bounces; see the electron's speed and the packet's new colour change. Compare with a marble hitting a marble.
- **Teaches:** A packet carries momentum and bounces like a ball (Compton, 1923; One marble hits another). L5.
- **Build:** Two spheres, collision rule, wavelength colour shift, angle control. S.
- **Reuse:** mechanics engine
- **Care:** The shift is tiny for visible light; the screen says the size is exaggerated.

---

### the-very-small.light-wave-or-packet — Is light a ripple or a shower of packets?
**Verdict:** ★★★ Light adding to light to make darkness, and dots building stripes, can only be understood by watching them happen.

1. **Name:** Ripple Tank Two-Slit
- **Kind:** SIM
- **Shows:** A top-down water-ripple tank with a barrier and two slits, and a screen at the far side showing stripes.
- **Child can:** Slide slit gap, slit spacing and wavelength (colour); close one slit; watch crests and troughs add and cancel.
- **Teaches:** Waves from two slits add in some places and cancel in others, so light plus light can make darkness (Young; two-finger slit; soap film). L4. Higher levels see the formula for stripe spacing.
- **Build:** Wave height-field grid, barrier, screen strip, sliders. M.
- **Reuse:** wave/field engine
- **Care:** Say it is a water-wave picture of a light pattern, not light itself.

2. **Name:** Dots Build the Stripes
- **Kind:** SIM
- **Shows:** A dark screen where single flashes land one at a time and slowly form stripes.
- **Child can:** Slide light level from very dim to bright; run, pause, speed up; reset. At very dim levels each dot lands in a place nobody can predict.
- **Teaches:** Each packet lands in one spot, and the pattern appears only after many (rice camera; grainy photos). L4, also L5.
- **Build:** Probability map from the wave pattern, random dot sampling, counter. S.
- **Reuse:** wave/field engine
- **Care:** Do not draw a packet travelling as a ball along one path through one slit.

3. **Name:** One Lamp, Many Lamps
- **Kind:** VIEW
- **Shows:** A far lamp seen through a fine cloth grid, becoming a cross of coloured spots.
- **Child can:** Change mesh fineness and lamp colour; spots move apart for finer cloth and for redder light.
- **Teaches:** Light bends round small gaps and each colour spreads by a different amount (experiment: far lamp through cloth). L4.
- **Build:** Grid texture, 2D diffraction image on a plane, two sliders. S.
- **Reuse:** wave/field engine
- **Care:** None.

---

### the-very-small.molecules — Molecules
**Verdict:** ★★★ Shape, bonding and bumping of molecules are invisible and three-dimensional, and a flat picture hides the shapes.

1. **Name:** Clay Ball Molecule Builder
- **Kind:** SIM
- **Shows:** Atoms as coloured balls (H, O, C, N) with the right number of bond stubs each. Finished molecules rotate.
- **Child can:** Drag atoms and snap them together; the builder refuses extra bonds; shows the formula. Presets: H2O, O2, CO2, CH4.
- **Teaches:** Each atom makes a set number of joins, and no atom is made or lost in a reaction (clay molecules; Molecule Pairs). L4. L5 shows bond angles.
- **Build:** Atom prefabs, snap rules, formula label. M.
- **Reuse:** molecule viewer
- **Care:** Balls and sticks are a model; the screen says electrons, not sticks, do the joining.

2. **Name:** Same Atoms, Two Molecules
- **Kind:** VIEW
- **Shows:** Ethanol and dimethyl ether side by side, same C2H6O, different joins; toggle to overlay the atoms.
- **Child can:** Rotate, tap an atom to highlight its neighbours, flip between the two.
- **Teaches:** The same atoms joined differently make different substances (Same Atoms, Two Molecules). L4.
- **Build:** Two molecule models with highlight. S.
- **Reuse:** molecule viewer
- **Care:** None.

3. **Name:** Water Dome and Soap
- **Kind:** SIM
- **Shows:** A cut-away of a water drop on a coin: bent water molecules with small + and - ends holding on to each other, a skin at the top.
- **Child can:** Add drops until the dome bursts; add a soap molecule (two-ended) and watch the skin loosen; see the pepper run away.
- **Teaches:** Water molecules hold each other, and soap breaks the hold (Drops on a Coin; Pepper Runs Away; Floating Clip). L4.
- **Build:** Few hundred molecule sprites with attraction, drop surface, soap sprites. L.
- **Reuse:** particle box, molecule viewer
- **Care:** A real drop holds about 22-digit numbers of molecules; the screen shows a tiny sample and says so.

4. **Name:** Ice Takes More Room
- **Kind:** SIM
- **Shows:** A box of water molecules that lock into an open six-sided pattern when cooled.
- **Child can:** Slide temperature down through freezing; molecules slow and lock; a gauge shows the space they take.
- **Teaches:** Ice floats because the locked pattern is open (Ice Takes More Room). L4.
- **Build:** Particle simulation with bonding rule, lattice snap. M.
- **Reuse:** particle box, molecule viewer
- **Care:** Real water also has liquid-state structure; say "simplified".

5. **Name:** Salt Is Not a Molecule
- **Kind:** VIEW
- **Shows:** A salt crystal made of repeating sodium and chlorine, next to a metal and a diamond lattice.
- **Child can:** Zoom from a grain of salt to the lattice, rotate, compare with a water molecule.
- **Teaches:** Not everything is made of molecules (Salt Cubes). L4.
- **Build:** Lattice generator, zoom steps. S.
- **Reuse:** molecule viewer, scale-zoom engine
- **Care:** Say the balls show charged atoms, not colours seen in real life.

6. **Name:** Spread the Points
- **Kind:** SIM
- **Shows:** A sphere with 2, 3, 4 dots that push each other apart and settle into a line, triangle, pyramid.
- **Child can:** Choose how many dots (electron groups); mark some as lone pairs; watch the dots settle; swap to atoms to see methane, ammonia, water, CO2.
- **Teaches:** Electron groups spread as far apart as they can, giving shapes (paper-ball dots). L5.
- **Build:** Repulsion solver on a sphere, molecule overlay. M.
- **Reuse:** molecule viewer
- **Care:** Say the shape is an average of fast wiggles; add a wiggle toggle.

7. **Name:** Bump and React
- **Kind:** SIM
- **Shows:** A box of molecules flying at hundreds of metres a second, bumping billions of times, with an energy hill the reacting bumps must climb.
- **Child can:** Slide temperature and an enzyme toggle; count bumps against reactions; see that only rare hard bumps react.
- **Teaches:** Nearly all bumps do nothing; heat and enzymes change the share that react (Roll the marble up the energy hill; Hill, Aim, Go; rice turns sweet). L5.
- **Build:** 2D-in-3D collision box, energy hill plot, enzyme prefab. M.
- **Reuse:** particle box, molecule viewer
- **Care:** Real speeds and counts cannot be shown at scale; the screen says it is slowed and thinned.

8. **Name:** Mirror Molecules and the Football
- **Kind:** VIEW
- **Shows:** A left-hand and right-hand molecule that cannot be laid over each other, and the 12 pentagon / 20 hexagon carbon cage.
- **Child can:** Rotate, try to overlay, flip a mirror; spin the cage and count pentagons.
- **Teaches:** Same joins, mirror shapes differ; carbon can close into a cage (L5 concepts).
- **Build:** Two chiral models, buckyball mesh, mirror plane. S.
- **Reuse:** molecule viewer
- **Care:** None.

9. **Name:** Key and Sensor (Folded Protein)
- **Kind:** SIM
- **Shows:** A folded protein with a pocket, and chilli molecule that fits it, versus a molecule that does not.
- **Child can:** Drag molecules to the pocket; only the right shape locks in.
- **Teaches:** Shape decides what a protein does (Key and sensor; enzyme). L5.
- **Build:** Protein mesh with pocket, snap rules. S.
- **Reuse:** molecule viewer
- **Care:** Real proteins flex; say the lock is not rigid.

---

### the-very-small.nucleus — The nucleus
**Verdict:** ★★★ Half-life chance, decay chains and the nuclear hill are invisible and need a child to run them.

1. **Name:** Box of Marked Squares (Half-life)
- **Kind:** SIM
- **Shows:** A box of a few hundred glowing nuclei. Each flips to its new kind at random.
- **Child can:** Start; tap "shake harder", change the starting number, pick a half-life; watch the crowd halve on time and one nucleus be unpredictable. A graph builds beside.
- **Teaches:** Nobody can predict one nucleus, yet the crowd keeps exact time (Half and Half Again; Shake Harder, Start Smaller). L4, L5.
- **Build:** Random decay per tick, count plot, sliders. S.
- **Reuse:** particle box
- **Care:** Shaking does not change half-life; make the screen show that.

2. **Name:** Isotope Beads
- **Kind:** SIM
- **Shows:** A nucleus of protons and neutrons that child adds to; chart shows which are stable.
- **Child can:** Add or remove protons and neutrons; a label shows element, isotope, stable or not.
- **Teaches:** Element set by protons; isotopes differ in neutrons (Isotope Beads, carbon-12 and carbon-14). L4, L5.
- **Build:** Nucleus sphere cluster, nuclide lookup table. M.
- **Reuse:** nucleus builder
- **Care:** Nuclei are not tiny balls packed like marbles; say "a model".

3. **Name:** Alpha, Beta, Gamma Stopper
- **Kind:** SIM
- **Shows:** A source firing three kinds of rays at a paper sheet, aluminium and thick lead.
- **Child can:** Drag the barrier in; change source; see which rays pass.
- **Teaches:** Three kinds of radiation with different stopping (alpha, beta, gamma). L4.
- **Build:** Ray emitters, barrier planes, counters. S.
- **Reuse:** particle box
- **Care:** Say gamma is light, alpha and beta are particles.

4. **Name:** Walk the Decay Chain
- **Kind:** WALK
- **Shows:** A map of elements by protons and neutrons; one nucleus steps down alpha and beta decays from protactinium to lead.
- **Child can:** Press step, watch the nucleus change kind; slider scrubs time.
- **Teaches:** A radioactive change turns one element into another (Walk the Chain). L4; L5 adds which side of the stable band decays which way.
- **Build:** Nuclide chart, animated nucleus, decay rules. M.
- **Reuse:** nucleus builder, time-slider walk engine
- **Care:** None.

5. **Name:** Chain Reaction Controller
- **Kind:** SIM
- **Shows:** Uranium atoms, neutrons and control rods in a reactor core.
- **Child can:** Slide control rods in and out; add slow-down water; watch neutrons multiply, steady or fade. Goal: stay steady at one.
- **Teaches:** A chain stays steady if each split gives one more split (Hold the Chain; Steady at One; slow neutrons). L4, L5; L5 adds India's three-stage plan labels.
- **Build:** Neutron particles, absorb/split rules, rods, moderator. L.
- **Reuse:** particle box, nucleus builder
- **Care:** An ordinary reactor cannot explode like a bomb; say so. Show a measured, fair view of power-station arguments.

6. **Name:** The Binding Energy Hill
- **Kind:** SIM
- **Shows:** A curve of energy per particle with a top near iron; nuclei sit on it and roll left or right.
- **Child can:** Drag a nucleus along the curve; fuse small nuclei or split big ones and see energy given out.
- **Teaches:** Fusion of small and fission of big nuclei both release energy; the Sun shines by fusion (Draw the Hill). L4 (simple), L5.
- **Build:** 3D hill mesh from data, rolling marble, merge/split animation. M.
- **Reuse:** nucleus builder, mechanics engine
- **Care:** None.

7. **Name:** Touching Pairs and Pushing Pairs
- **Kind:** SIM
- **Shows:** Coins (nucleons) in clusters, with touching pairs highlighted and pushing pairs (protons) as arcs.
- **Child can:** Drag shapes (line, ring, block); counts update; add more until the pushes win.
- **Teaches:** Why a nucleus cannot grow for ever; neutrons add hold without push (Touching Count; Line, Ring, Triangle or Block). L5.
- **Build:** Cluster editor, pair counter, score bars. S.
- **Reuse:** nucleus builder
- **Care:** The counting model is a teaching device; mention the strong force.

8. **Name:** Tunnel Out
- **Kind:** SIM
- **Shows:** A wave pulse inside a barrier that leaks a little to the outside.
- **Child can:** Raise or thin the wall; watch the leak chance change.
- **Teaches:** An alpha particle gets through a wall it cannot climb (L5 concept). L5.
- **Build:** 1D wave packet drawn in 3D, wall slider. M.
- **Reuse:** wave/field engine
- **Care:** Tunnelling is not a ball digging; say it is a wave model.

---

### the-very-small.particle-zoo — The particle zoo
**Verdict:** ★★ Counting quark charges and seeing tracks is clearer in 3D, but much of the topic is facts.

1. **Name:** Build a Proton from Quarks
- **Kind:** SIM
- **Shows:** Slots for three quarks, charge tally, proton and neutron outlines.
- **Child can:** Drag up and down quarks in; total charge and mass show; wrong combos wobble.
- **Teaches:** Fractions of charge add to whole numbers (Build It From Quarks; Build the Atom Race). L5.
- **Build:** Three coloured spheres, snap slots, tally. S.
- **Reuse:** nucleus builder
- **Care:** Say quarks are never found alone; show a gluon haze, not hard balls.

2. **Name:** Where Does the Proton's Weight Come From?
- **Kind:** VIEW
- **Shows:** A proton as a buzzing cloud with three tiny quark spheres; a scale bar splits mass between quarks (~1%) and energy.
- **Child can:** Toggle "quarks only", "with field energy"; see bar change.
- **Teaches:** Most mass is energy inside (packet and teaspoons). L5.
- **Build:** Jittering cloud, bar overlay. S.
- **Reuse:** particle box
- **Care:** Buzzing cloud is a picture, not a measured motion.

3. **Name:** Read the Traces
- **Kind:** SIM
- **Shows:** A collider detector in cutaway with curved tracks in a magnetic field.
- **Child can:** Pick a particle, see its curve; tracks bend by charge and momentum; match print to particle.
- **Teaches:** How hidden particles are identified (Read the traces; colliders; Higgs). L5.
- **Build:** Cylinder detector, helix paths, selector. M.
- **Reuse:** mechanics engine
- **Care:** Tracks are drawn from computer data; say so.

4. **Name:** A Rope as a Field
- **Kind:** SIM
- **Shows:** A long rope; a flick makes a ripple, two flicks make two ripples.
- **Child can:** Flick at either end; count ripples; see ripples pass through each other.
- **Teaches:** A particle is a ripple in a field (A rope as a field). L5.
- **Build:** String wave simulation. S.
- **Reuse:** wave/field engine
- **Care:** Say a real field fills space; the rope is an analogy.

---

### the-very-small.quantum — The strange quantum world
**Verdict:** ★ The core ideas (chance, Bell game) are number and card games; 3D helps only a little.

1. **Name:** Ramp or Staircase
- **Kind:** SIM
- **Shows:** A ball on a smooth ramp and on a staircase; on the staircase it rests only at steps.
- **Child can:** Drop the ball; choose heights; see allowed values.
- **Teaches:** Counted amounts (quantum); why steps are unseen. L5.
- **Build:** Two models, ball physics. S.
- **Reuse:** mechanics engine
- **Care:** Real quantum steps are energy levels, not heights in space.

2. **Name:** Pair of Labs (Three-in-Four Game)
- **Kind:** SIM
- **Shows:** A source in the middle, two labs apart; each lab picks one of three settings and gets a yes or no.
- **Child can:** Choose a "plan" (pre-fixed answers) and run many rounds; scoreboard shows 75% ceiling; switch to the quantum pair that beats it.
- **Teaches:** No fixed plan can win more than 3 in 4; nature scores above (Three-in-Four Game; Bell). L5.
- **Build:** Source, two stations, scoreboard. M.
- **Reuse:** particle box
- **Care:** Show clearly that entanglement cannot send a message; no faster-than-light signal.

3. **Name:** Dots Build the Stripes (shared)
- **Kind:** SIM
- **Shows:** Single arrivals building a wave-like stripe pattern.
- **Child can:** As in light-wave-or-packet scene 2, with atoms or electrons as an option.
- **Teaches:** Single arrivals add up to a pattern (Build a striped pattern one dot at a time). L5.
- **Build:** Reuse as is. S.
- **Reuse:** wave/field engine
- **Care:** Do not show a path through one slit.

---

### the-very-small.unfinished-theories — Unfinished theories
**Verdict:** ★★ A size ladder and a bending sheet help, but the theories are mostly ideas and honest doubt.

1. **Name:** Dip in a Sheet
- **Kind:** SIM
- **Shows:** A stretched sheet with a heavy ball in the middle and a marble rolling round.
- **Child can:** Change the mass of the centre; roll marbles at different speeds; paths curve more.
- **Teaches:** Mass changes the way things move (A dip in a sheet; hidden bump). L5.
- **Build:** Height-field sheet, rolling marble. S.
- **Reuse:** mechanics engine
- **Care:** Sheet is a poor picture: gravity bends space and time together, and a sheet needs gravity to pull the marble. Say so on screen.

2. **Name:** The Long Ladder of Sizes
- **Kind:** WALK
- **Shows:** A zoom from the universe down through stars, people, atoms to the Planck length.
- **Child can:** Slide down the scale; each step is labelled with a number; tap for a card from the game.
- **Teaches:** Where each theory rules, and why no machine reaches the Planck length (Dots Test; Size Ladder; wall strip). L5.
- **Build:** Staged zoom, labels, powers-of-ten scale. M.
- **Reuse:** scale-zoom engine, time-slider walk engine
- **Care:** Scale and distance cannot both be true; the screen says "not to scale between steps".

3. **Name:** Vibrating Strings
- **Kind:** VIEW
- **Shows:** A tiny loop and line vibrating in different modes, each drawn as a different particle.
- **Child can:** Pick a mode; see its pitch; toggle "no test so far" label.
- **Teaches:** What string theory proposes, and that it is untested. L5.
- **Build:** String mode viewer. S.
- **Reuse:** wave/field engine
- **Care:** Mark it clearly as an idea, not a finding.

---

### the-very-small.waves-of-matter — Particles that behave like waves
**Verdict:** ★★★ Electrons making stripes, wavelengths, tunnelling and uncertainty are invisible and need a child to adjust them.

1. **Name:** Electrons One at a Time
- **Kind:** SIM
- **Shows:** An electron gun, a wall with two slits, a detector screen filling with dots.
- **Child can:** Fire one or many; slide slit gap and electron speed; add a "which slit" detector and watch stripes vanish; slide gap smaller to see the streak get wider.
- **Teaches:** Dots build stripes; finding the slit removes stripes (Squeeze the gap; Dice and dots; steady adjustable slit). L5.
- **Build:** Wave pattern sampler, which-path toggle, detector. M.
- **Reuse:** wave/field engine
- **Care:** Show no path through slits; no "mind needed" for the detector.

2. **Name:** The Wavelength Ladder
- **Kind:** SIM
- **Shows:** Objects from electron to molecule to cricket ball with a wavelength bar.
- **Child can:** Pick object, slide speed; wavelength number and "stripe size" change.
- **Teaches:** Every moving thing has a wavelength; a cricket ball's is too small to see (wavelength ladder). L5.
- **Build:** Log scale bar, objects. S.
- **Reuse:** scale-zoom engine
- **Care:** None.

3. **Name:** Wave Packet and Uncertainty
- **Kind:** SIM
- **Shows:** A short bump and a long steady wave, with position and pitch rulers.
- **Child can:** Squeeze the bump; pitch spreads; stretch it; pitch sharpens.
- **Teaches:** Position and motion cannot both be sharp; a wave property, not clumsy measuring (short bump or steady wave). L5.
- **Build:** 1D wave drawn as ribbon, Fourier readout. M.
- **Reuse:** wave/field engine
- **Care:** Not about disturbing by measuring.

4. **Name:** Tunnel Through the Wall
- **Kind:** SIM
- **Shows:** A wave hitting a barrier and some passing.
- **Child can:** Wall height and thickness sliders; chance reading.
- **Teaches:** Tunnelling in the Sun and phone memory. L5.
- **Build:** Reuse of nucleus tunnel scene. S.
- **Reuse:** wave/field engine
- **Care:** Not a ball digging through.

---

### waste.compost-and-disposal — Compost and disposal
**Verdict:** ★★ The unseen microbes, air and heat in a compost pot and the layers of a dump are clearer in cutaway.

1. **Name:** Compost Pot Cutaway
- **Kind:** WALK
- **Shows:** A cutaway pot over weeks: peels, dry paper, microbes, worms, warmth, smell.
- **Child can:** Time slider; sliders for greens versus browns, air (stir), water; see smell and heat change.
- **Teaches:** Air, water and dry browns decide an earth smell versus a bad smell (Peels Alone or Peels with Paper; Stir or Leave). L3.
- **Build:** Cutaway jar, microbe sprites, mix sliders, heat colour. M.
- **Reuse:** time-slider walk engine, particle box
- **Care:** Microbes are drawn bigger than life; say so. Livings are "she/he/they", not "it".

2. **Name:** Under the Dump
- **Kind:** VIEW
- **Shows:** A layered dump cross-section with trapped waste, methane bubbles and leachate.
- **Child can:** Switch between open dump, covered landfill and lined landfill; toggle air/no air; see slow rot.
- **Teaches:** Why food and paper rot slowly in a dump; harms to soil, water, air (Where Does Our Garbage Go?; Dump That Does Not Leak). L3, L5.
- **Build:** Cross-section mesh, animated layers. M.
- **Reuse:** ground cutaway
- **Care:** None.

3. **Name:** Where Did the Peel Go?
- **Kind:** WALK
- **Shows:** One banana peel's atoms following four routes: compost, dump, burn, bury.
- **Child can:** Choose route; time slider; atoms are tagged (carbon, hydrogen) and tracked to soil, air or plants.
- **Teaches:** Atoms are not destroyed; burning does not destroy waste (Where Did the Peel Go?). L5.
- **Build:** Atom sprites with route paths. M.
- **Reuse:** time-slider walk engine, molecule viewer
- **Care:** Atoms are not marked identities; the screen says "same kinds of atoms, not the same ones".

---

### waste.reduce-reuse-recycle — Reduce, reuse, recycle
**Verdict:** ★★ The molecular reason a peel rots and plastic does not, and the shortening of paper fibre, are invisible.

1. **Name:** Microbe Scissors
- **Kind:** SIM
- **Shows:** A microbe with enzyme scissors, a peel molecule chain and a plastic chain.
- **Child can:** Drag the enzyme to each; it cuts the peel but cannot grip the plastic.
- **Teaches:** Enzymes fit some shapes only (Microbe Scissors). L3.
- **Build:** Chain models, enzyme pocket, snap. S.
- **Reuse:** molecule viewer
- **Care:** Say a few microbes do grip some plastics; show it as slow.

2. **Name:** Paper Fibres Round and Round
- **Kind:** WALK
- **Shows:** Paper as a mat of fibres; each recycling round the fibres shorten and the mat weakens.
- **Child can:** Press "recycle" and see strength drop; stop at five rounds.
- **Teaches:** Paper cannot be recycled for ever (Paper's Second Life). L4.
- **Build:** Fibre mat with cut rule, strength bar. S.
- **Reuse:** time-slider walk engine
- **Care:** None.

3. **Name:** Plastic Breaks Up, Not Away
- **Kind:** WALK
- **Shows:** A bag crumbling to microplastics and travelling to soil, river and sea.
- **Child can:** Time slider; zoom into pieces.
- **Teaches:** Plastic breaks into smaller pieces, not away (microplastic paper model). L3.
- **Build:** Fragmentation animation, zoom. S.
- **Reuse:** scale-zoom engine
- **Care:** Do not show harm without evidence; label as a model.

---

### waste.sorting-waste — Sorting waste
**Verdict:** ★ Mostly sorting games and tests; one scene on mixing is worth building.

1. **Name:** Mixing Is Quick, Unmixing Is Slow
- **Kind:** SIM
- **Shows:** A tank of two coloured kinds of grains.
- **Child can:** Shake to mix; try to sort back by tapping; watch how long it takes.
- **Teaches:** Mixing takes a second, unmixing hours (sugar in tea; sorting at the source). L3.
- **Build:** Grains in a box. S.
- **Reuse:** particle box
- **Care:** None.

---

### water.rainwater-harvesting — Rainwater harvesting
**Verdict:** ★★★ Roof catchment, ground soaking and stepwells are cut-away and three-dimensional.

1. **Name:** Rooftop System
- **Kind:** SIM
- **Shows:** A house with roof, gutter, first-flush, filter and tank.
- **Child can:** Set roof size and rain in mm; litres counter; open the first-flush; see tank fill and overflow.
- **Teaches:** One mm on one square metre is one litre; the five parts (Build a whole rooftop system; Catch the most). L3.
- **Build:** House mesh, water particles, tank gauge. M.
- **Reuse:** water tray engine
- **Care:** None.

2. **Name:** Ground Drinks Rain
- **Kind:** SIM
- **Shows:** A cutaway of sand, clay and hard rock with rain on top and a water table and a well.
- **Child can:** Switch ground; add a recharge well; slide rain; watch the water table rise.
- **Teaches:** Soaking refills wells; ground types differ (A water table in a jar; Fast water, slow water). L3.
- **Build:** Voxel grid with permeability. M.
- **Reuse:** ground cutaway
- **Care:** None.

3. **Name:** Flood and Dry on One Rain
- **Kind:** SIM
- **Shows:** A hillside and courtyard under the same storm; bare or covered.
- **Child can:** Cover with leaves or paving; slide rain; compare run-off and soaking.
- **Teaches:** Hard ground makes rain run fast; the same city floods and runs dry (Chennai 2015/2019; yard that does not flood). L3.
- **Build:** Heightfield water flow with absorbing patches. L.
- **Reuse:** water tray engine
- **Care:** None.

4. **Name:** Stepwell, Johad, Eri, Kund
- **Kind:** WALK
- **Shows:** Four traditional systems through the year.
- **Child can:** Season slider; water level rises and falls; tap to label parts.
- **Teaches:** Each kind suits a place (A stepwell in a tub; year of hours). L3.
- **Build:** Four modelled structures with water plane. L.
- **Reuse:** time-slider walk engine, ground cutaway
- **Care:** Credit the builders; avoid placing them as museum relics.

---

### water.rivers — Journey of a river
**Verdict:** ★★★ Erosion, meanders and deltas happen over time and in 3D.

1. **Name:** The Tray River
- **Kind:** SIM
- **Shows:** A sand tray with flowing water that cuts a channel and drops a small delta.
- **Child can:** Tilt the tray; pour more or less; add rocks; watch erosion and deposit.
- **Teaches:** Slope drives flow; water carries sand and drops it where it slows (The Tray River; Throw, don't go). L5.
- **Build:** Heightfield erosion sim. L.
- **Reuse:** water tray engine
- **Care:** Real rivers have more factors than slope; say it is a tray model.

2. **Name:** Meander and Ox-bow
- **Kind:** WALK
- **Shows:** A river bend moving over years, cutting outside and building inside, then cutting off an ox-bow lake.
- **Child can:** Time slider.
- **Teaches:** Rivers swing side to side. L5.
- **Build:** Planform curve model. M.
- **Reuse:** time-slider walk engine, terrain viewer
- **Care:** None.

3. **Name:** The Godavari From Hills to Sea
- **Kind:** WALK
- **Shows:** Fly-over of the Godavari: spring, gorge, plains, delta, with elevation exaggerated.
- **Child can:** Slide along the river; see height and distance.
- **Teaches:** Rivers follow the slope; nearer sea is not the river's way (Godavari on a string). L5.
- **Build:** Real terrain data, path camera. L.
- **Reuse:** terrain viewer, time-slider walk engine
- **Care:** Vertical scale exaggerated; say so on screen.

4. **Name:** India's Rivers on the Land
- **Kind:** VIEW
- **Shows:** An India relief map with Himalayan and peninsular rivers.
- **Child can:** Tap a river; its basin lights up; toggle snow-fed and rain-fed.
- **Teaches:** How rivers feed plains and peninsula. L5.
- **Build:** Terrain mesh, river lines. M.
- **Reuse:** terrain viewer
- **Care:** None.

5. **Name:** Dam on the Tray River
- **Kind:** SIM
- **Shows:** A small dam on the tray river, with a flood.
- **Child can:** Raise the dam; see water stored and the town upstream flooded and downstream dry.
- **Teaches:** What a dam gives and takes (Hold the water, keep the village). L5.
- **Build:** Tray river with dam block. S.
- **Reuse:** water tray engine
- **Care:** Show both sides; do not decide for the child.

---

### water.saving-water — Cleaning and saving water
**Verdict:** ★★ Settling and the plant's flow are clearer as scenes; leaks and sums are better done with a tap.

1. **Name:** Why Mud Sinks, and Phitkari
- **Kind:** SIM
- **Shows:** A glass with sand, silt and clay particles settling at different speeds; phitkari clumps clay.
- **Child can:** Shake; add phitkari; time slider.
- **Teaches:** Big bits sink fast, clay stays up; phitkari clumps (Shake the Mud; Phitkari Test). L3.
- **Build:** Particle settling with clump rule. M.
- **Reuse:** particle box
- **Care:** Say clay is heavier than water, and falls very slowly.

2. **Name:** City Water Plant Walk
- **Kind:** WALK
- **Shows:** Water through clump, settle, sand filter, chlorine.
- **Child can:** Follow a drop; step through; see what each stage removes.
- **Teaches:** How a city cleans water; clear is not safe. L3.
- **Build:** Plant mesh with particles. M.
- **Reuse:** time-slider walk engine
- **Care:** None.

3. **Name:** Tank Chain (Eri)
- **Kind:** SIM
- **Shows:** A chain of village tanks across a slope; one overflows into the next.
- **Child can:** Rain slider; open sluices; share water.
- **Teaches:** Tanks in a chain (The Tank Chain). L5.
- **Build:** Terraced heightfield tanks. M.
- **Reuse:** water tray engine
- **Care:** None.

---

### water.water-at-home — Water at home
**Verdict:** ★ L1 is hands-on measuring; one scene helps follow the water to the tap.

1. **Name:** Follow the Water to the Tap
- **Kind:** WALK
- **Shows:** A cloud over a hill, a lake, treatment works, pipes, an overhead tank and a tap; also a handpump and tanker.
- **Child can:** Tap a source to see its route; step along the pipe.
- **Teaches:** The tap is the end of a long journey; not every home has one (Follow the water). L1.
- **Build:** Small town model, route lines. M.
- **Reuse:** time-slider walk engine
- **Care:** Include homes with handpumps and water carriers, not only taps.

---

### water.water-cycle — The water cycle
**Verdict:** ★★★ A cycle with sea, sky, ground and time is a classic case a flat picture cannot run.

1. **Name:** The Water Cycle World
- **Kind:** SIM
- **Shows:** A sea, mountain, river, cloud and rain with sun overhead.
- **Child can:** Slide Sun strength; place a mountain; see evaporation, clouds, rain, river back to sea; toggle salt.
- **Teaches:** The whole cycle; rain is fresh though the sea is salty (Sea in a Bowl; Make a Monsoon). L3.
- **Build:** Landscape, particle clouds, rain, flow. L.
- **Reuse:** terrain viewer, air-parcel engine
- **Care:** Not one neat circle; show many routes and waiting times.

2. **Name:** Evaporate and Condense Box
- **Kind:** SIM
- **Shows:** Water molecules leaving a surface and returning on a cold tumbler.
- **Child can:** Warm or cool the water and the glass; fan on or off.
- **Teaches:** What decides how fast water leaves (Evaporation Race; Cold Tumbler). L3.
- **Build:** Molecule sprites with surface rule. M.
- **Reuse:** particle box
- **Care:** Real molecule counts and speeds cannot be shown.

3. **Name:** Stores and Waiting Times
- **Kind:** SIM
- **Shows:** Tanks for sea, ice, groundwater, air with pipes whose widths match flows.
- **Child can:** Change a flow; see waiting time = store divided by flow.
- **Teaches:** Residence time (Earth in a bottle; How long does a drop stay?). L5.
- **Build:** Tank and pipe diagram on a globe. M.
- **Reuse:** Earth globe
- **Care:** Not to scale between stores; say so.

4. **Name:** The Leaf Pump
- **Kind:** VIEW
- **Shows:** A leaf cut away with stomata opening and water vapour leaving.
- **Child can:** Open or close stomata; sunlight slider.
- **Teaches:** Plants move water into air (Leaf Pump Test). L3, L5.
- **Build:** Leaf mesh with stomata. M.
- **Reuse:** plant viewer
- **Care:** None.

5. **Name:** A Drop of Water, Zoomed (existing)
- **Kind:** VIEW
- **Shows:** A water drop zoomed in a million times.
- **Child can:** Orbit and zoom.
- **Teaches:** Water is molecules.
- **Build:** Embed. S.
- **Reuse:** existing model: A drop of water, zoomed in a million times
- **Care:** Credit the model's author.

6. **Name:** Inside a Snowflake (existing)
- **Kind:** VIEW
- **Shows:** Ice crystal shape.
- **Child can:** Orbit and zoom.
- **Teaches:** Water forms ice crystals; ties to rain, hail, snow.
- **Build:** Embed. S.
- **Reuse:** existing model: Inside a snowflake: the shape of ice
- **Care:** Credit the model's author.

---

### water.water-sources-and-uses — Water: sources and uses
**Verdict:** ★★ Salt, ice and groundwater ideas benefit from scenes; L1 is hands-on.

1. **Name:** Rain on Four Grounds
- **Kind:** SIM
- **Shows:** Four patches: sand, clay, soil, rock under rain, with run-off and soak-in.
- **Child can:** Slide rain; compare.
- **Teaches:** Rain soaks, runs off or dries (Rain on Four Grounds; A Well in a Jar). L3.
- **Build:** Reuse of ground cutaway. S.
- **Reuse:** ground cutaway
- **Care:** None.

2. **Name:** Freeze the Sea
- **Kind:** SIM
- **Shows:** Salty water as water and salt particles; as it freezes, ice crystals leave salt behind.
- **Child can:** Slide temperature; see ice forming and salt squeezed out.
- **Teaches:** Freezing and evaporation leave salt behind (Freeze the Sea). L5.
- **Build:** Particle freezing with salt exclusion. M.
- **Reuse:** particle box, molecule viewer
- **Care:** Sea ice keeps some brine; say "most".

3. **Name:** Salt Water and a Living Cell
- **Kind:** SIM
- **Shows:** A potato cell with membrane; water moves through toward the salty side.
- **Child can:** Slide outside salt; see the cell swell or shrink.
- **Teaches:** Osmosis (Potato Test). L5.
- **Build:** Cell membrane with water flow. M.
- **Reuse:** cell viewer, particle box
- **Care:** Water moves both ways; show a net movement.

4. **Name:** Ice on Land, Ice on Sea
- **Kind:** SIM
- **Shows:** A glass with floating ice and a heap of land ice.
- **Child can:** Melt each; sea level gauge.
- **Teaches:** Only melting land ice raises sea level (Ice on Land, Ice on Sea). L5.
- **Build:** Tank with water level. S.
- **Reuse:** water tray engine
- **Care:** Real sea ice melting has small effects; say so.

5. **Name:** Where Fresh Meets Salt
- **Kind:** SIM
- **Shows:** An estuary or island with a fresh water layer on salt water.
- **Child can:** Pump from top or bottom; watch the layers mix.
- **Teaches:** Fresh floats on salt (The Island Well; Chilika). L5.
- **Build:** Two-layer fluid. M.
- **Reuse:** water tray engine
- **Care:** None.

6. **Name:** One Litre Earth
- **Kind:** VIEW
- **Shows:** A litre bottle split into salty, ice, groundwater, and a spoon for rivers and lakes.
- **Child can:** Tap each part.
- **Teaches:** How little is drinkable. L5.
- **Build:** Bottle with levels. S.
- **Reuse:** Earth globe
- **Care:** Volumes are to scale; the globe is not.

7. **Name:** An Old Village Well (existing)
- **Kind:** VIEW
- **Shows:** A hand-dug well.
- **Child can:** Orbit.
- **Teaches:** How people reached groundwater.
- **Build:** Embed. S.
- **Reuse:** existing model: An old village well
- **Care:** Credit the author.

---

### weather.climate-change — Climate and climate change
**Verdict:** ★★★ Why Sun spread, mountains and the gases that hold heat shape climate is spatial and invisible.

1. **Name:** The Slanting Torch on a Globe
- **Kind:** SIM
- **Shows:** A globe with a torch beam covering squares; at the equator the beam is direct, at the poles it is spread thin.
- **Child can:** Slide latitude; tilt the page; see squares covered and heat per square.
- **Teaches:** Latitude sets how much Sun a place gets (Slanting Torch). L4.
- **Build:** Globe, light cone, counter. S.
- **Reuse:** Earth globe
- **Care:** Seasons are not caused by distance from the Sun; this scene is about latitude only.

2. **Name:** Five Things That Shape a Climate
- **Kind:** SIM
- **Shows:** An India relief map with wind, sea and mountains; markers for Kochi, Leh, Delhi, Chennai.
- **Child can:** Toggle latitude, sea, height, mountains, wind; each changes the temperature and rain bars for a place.
- **Teaches:** The five causes together (Find the Cause; rain shadow model). L4.
- **Build:** Terrain mesh, wind arrows, place bars. L.
- **Reuse:** terrain viewer, air-parcel engine
- **Care:** Simplified numbers; say "typical, not exact".

3. **Name:** Heat In, Heat Out
- **Kind:** SIM
- **Shows:** Earth with yellow sunlight arrows in, red infrared arrows out, and a thin band of gas molecules that absorb and re-send infrared.
- **Child can:** Slide the amount of greenhouse gas; see arrows trapped; temperature gauge settles at a balance.
- **Teaches:** Temperature settles where heat out equals heat in; a few gases slow heat leaving (Ice Under a Blanket; Eunice Foote). L5.
- **Build:** Globe, arrow particles, gas layer, balance gauge. M.
- **Reuse:** Earth globe, particle box
- **Care:** Gases do not make heat; the screen says so. Not a forecast of temperature.

4. **Name:** One Gas Molecule's Day
- **Kind:** VIEW
- **Shows:** A carbon dioxide molecule shaking as it takes in infrared, then sending it out in every direction; nitrogen does not.
- **Child can:** Fire infrared at each molecule type.
- **Teaches:** Why some gases catch infrared and others do not (L5 concept). L5.
- **Build:** Molecule models with vibration. S.
- **Reuse:** molecule viewer
- **Care:** None.

5. **Name:** Carbon Goes Round
- **Kind:** WALK
- **Shows:** Carbon through air, plants, sea, rocks and burning of coal.
- **Child can:** Time slider through millions of years versus a few hundred; toggle burning.
- **Teaches:** Buried carbon returned fast. L5.
- **Build:** Box-and-flow diagram in 3D. M.
- **Reuse:** time-slider walk engine
- **Care:** Not to scale in time; say so.

---

### weather.climate-science — How scientists study climate
**Verdict:** ★★ Feedback loops and the model grid are clearer when moved by the child; the rest is ideas and records.

1. **Name:** Ice and Sunlight Loop
- **Kind:** SIM
- **Shows:** A polar cap on a globe reflecting sunlight; as it melts, dark sea absorbs more.
- **Child can:** Push the temperature slightly; watch the loop grow, then stop (damping loop).
- **Teaches:** An amplifying loop and a damping loop (Ice Strip Model; dark and light ice). L5.
- **Build:** Globe with ice mask, toy energy model. M.
- **Reuse:** Earth globe
- **Care:** It is a toy loop, not a forecast; say so.

2. **Name:** Climate Model Boxes
- **Kind:** SIM
- **Shows:** The Earth cut into boxes with numbers exchanged between neighbours.
- **Child can:** Change box size; toggle sea, ice, cloud.
- **Teaches:** What a model is, and what it can and cannot do. L5.
- **Build:** Grid over globe, colour fields. M.
- **Reuse:** Earth globe
- **Care:** Shares code with weather model boxes.

3. **Name:** Ice Core Layers
- **Kind:** VIEW
- **Shows:** A core of ice with layers and bubbles; tap bubbles for old air.
- **Child can:** Slide down the core; read years and gas.
- **Teaches:** Ice keeps old air (diary in a glass; ice core). L5.
- **Build:** Layered cylinder with labels. S.
- **Reuse:** ground cutaway
- **Care:** None.

---

### weather.clouds-and-rain — Clouds and rain
**Verdict:** ★★★ Tiny drops, rising air and the growth of raindrops are invisible and need motion.

1. **Name:** Tiny Drops, Big Drops
- **Kind:** SIM
- **Shows:** Drops of different sizes in rising air; tiny ones hang, big ones fall.
- **Child can:** Slide drop size and updraught speed.
- **Teaches:** Why a cloud stays up (Mist in the Torch Beam; Same Paper, Three Shapes). L2, L3, L4.
- **Build:** Drops with drag. S.
- **Reuse:** particle box
- **Care:** Real drops are far tinier; say so.

2. **Name:** The Growing Raindrop
- **Kind:** SIM
- **Shows:** A falling big drop sweeping up smaller ones; the window race where big drops swallow small ones.
- **Child can:** Drop it from a cloud; watch it grow and break.
- **Teaches:** Rain starts when drops join (Growing Raindrop; Make a Raindrop). L2, L4.
- **Build:** Collision-merge particles. M.
- **Reuse:** particle box
- **Care:** Real raindrop is a bun shape; show the bun.

3. **Name:** Rising Air and Cloud Base
- **Kind:** SIM
- **Shows:** A parcel of air rising over a hot patch, a hill, or meeting other air, with temperature and dew point readings.
- **Child can:** Choose lift type; slide ground temperature and moisture; see where the cloud starts.
- **Teaches:** Air cools as it rises and cloud begins at the dew-point height (Dew Line Test; Rising Air). L3, L4.
- **Build:** Parcel with temperature gauge, cloud mesh. M.
- **Reuse:** air-parcel engine
- **Care:** Air cools by spreading, not by being far from the ground.

4. **Name:** Sky Ladder (Cloud Types)
- **Kind:** VIEW
- **Shows:** Ten kinds of cloud at their true heights over a plain.
- **Child can:** Slide up; tap a cloud for name, height, rain.
- **Teaches:** Name clouds by shape and height (Sky Ladder; Name That Cloud). L3, L4.
- **Build:** Volumetric cloud models. M.
- **Reuse:** air-parcel engine
- **Care:** Heights vary by place; say "typical".

5. **Name:** A Drop Forms on a Speck
- **Kind:** VIEW
- **Shows:** A speck of dust, salt, pollen or bacterium gathering water into a drop.
- **Child can:** Zoom; change speck; cool the air.
- **Teaches:** Drops need a seed (L3, L4 concepts). L3, L4.
- **Build:** Zoom sprite scene. S.
- **Reuse:** scale-zoom engine
- **Care:** Bacteria are living beings; text calls them "she/he", not "it".

6. **Name:** Salt Stays Behind
- **Kind:** SIM
- **Shows:** Salty coloured water, heated; only water vapour rises; salt stays.
- **Child can:** Heat; collect.
- **Teaches:** Rain is not salty (Clean Rain Test). L3.
- **Build:** Particle box with salt rule. S.
- **Reuse:** particle box
- **Care:** None.

---

### weather.forecasting — Forecasting the weather
**Verdict:** ★★ The weather model and chaos are visible only as moving pictures; sayings and keeping score are best on paper.

1. **Name:** Boxes in the Sky
- **Kind:** SIM
- **Shows:** The air over India cut into boxes with four numbers in each.
- **Child can:** Slide box size; fill a gap in the map (The gap guess); step the model forward.
- **Teaches:** How a weather model works (Fit the boxes). L5.
- **Build:** 3D grid over terrain. M.
- **Reuse:** terrain viewer, air-parcel engine
- **Care:** Says it is a picture of the method.

2. **Name:** Two Marbles Fork
- **Kind:** SIM
- **Shows:** Two marbles starting a finger apart on a hill with a fork.
- **Child can:** Drop; tiny shifts change the end.
- **Teaches:** Tiny differences grow, so forecasts fail after about two weeks (Forks Test). L5.
- **Build:** Physics marbles on a curved track. S.
- **Reuse:** mechanics engine
- **Care:** Chaos is not chance; the screen says the same rules gave different ends.

3. **Name:** Seventy Out of a Hundred
- **Kind:** SIM
- **Shows:** A hundred small runs of the same forecast.
- **Child can:** Run; count the runs with rain; see 70%.
- **Teaches:** What a chance forecast means (Six Out of Ten; Make the Call). L3, L5.
- **Build:** Ensemble of paths with small noise. M.
- **Reuse:** terrain viewer
- **Care:** None.

4. **Name:** How the Sky Is Watched
- **Kind:** VIEW
- **Shows:** Stations, balloons, radar and satellites on two kinds of path.
- **Child can:** Toggle each; see coverage and gaps.
- **Teaches:** Where measurements are and are not (L5 concepts). L5.
- **Build:** Earth with satellite orbits. M.
- **Reuse:** Earth globe, orbit engine
- **Care:** Not to scale in height.

5. **Name:** Watch the Clouds Travel
- **Kind:** WALK
- **Shows:** A satellite film of cloud moving over India.
- **Child can:** Time slider; tap a city.
- **Teaches:** Weather moves (satellite film). L3.
- **Build:** Image sequence draped on globe. S.
- **Reuse:** Earth globe, time-slider walk engine
- **Care:** Use public domain imagery with credit.

---

### weather.ice-ages — Ice ages and Earth's long cycles
**Verdict:** ★★★ Tilt, wobble, stretching orbit and sea level are slow and spatial.

1. **Name:** Three Slow Wobbles
- **Kind:** SIM
- **Shows:** The Earth on its path with tilt, axis swing and stretching.
- **Child can:** Slide each cycle (41,000; 26,000; ~100,000 years); watch summer strength at a latitude.
- **Teaches:** Milankovitch cycles (The wobbling top). L5.
- **Build:** Orbit, axis, insolation plot. L.
- **Reuse:** orbit engine, Earth globe
- **Care:** Seasons are due to tilt, not distance; the stretch is exaggerated for viewing; say so.

2. **Name:** Lower the Sea
- **Kind:** SIM
- **Shows:** India and Sri Lanka with a sea level slider to -120 m.
- **Child can:** Slide sea level; the land bridge appears.
- **Teaches:** Water locked in ice lowered the sea (Lower the sea). L5.
- **Build:** Bathymetry mesh with water plane. M.
- **Reuse:** terrain viewer
- **Care:** Coasts changed; use the best data.

3. **Name:** When Does Snow Pile Grow?
- **Kind:** SIM
- **Shows:** A hillside gathering snow in winter and losing some in summer.
- **Child can:** Slide cooler or warmer summers; ten years run.
- **Teaches:** Ice sheet grows when summer cannot melt winter's snow (Ten winters and ten summers). L5.
- **Build:** Snow depth field, yearly steps. S.
- **Reuse:** time-slider walk engine
- **Care:** None.

4. **Name:** The Tumbler Ice Core
- **Kind:** VIEW
- **Shows:** A core of ice layers, years, dust and air bubbles.
- **Child can:** Drill; read what each layer tells.
- **Teaches:** Ice keeps a record (Tumbler Ice Core). L5.
- **Build:** Layer cylinder. S.
- **Reuse:** ground cutaway
- **Care:** None.

5. **Name:** Ice Carves a Valley
- **Kind:** WALK
- **Shows:** A river valley turning to a U-shaped valley after a glacier passes, leaving boulders.
- **Child can:** Time slider.
- **Teaches:** Signs ice left (erratics, moraine). L5.
- **Build:** Terrain morph. M.
- **Reuse:** terrain viewer, time-slider walk engine
- **Care:** None.

---

### weather.monsoon-and-oceans — The monsoon and the oceans
**Verdict:** ★★★ A wind that reverses with the season, mountains taking rain, and the Pacific swing are large moving systems.

1. **Name:** Land and Sea Make the Monsoon Wind
- **Kind:** SIM
- **Shows:** India's land and the Indian Ocean with heat, rising air and winds.
- **Child can:** Season slider; wind reverses; moisture builds.
- **Teaches:** Land warms faster than sea; wind reverses (Land and Sea Bowls; Walk the wind). L4.
- **Build:** Terrain, wind arrows, moisture. L.
- **Reuse:** terrain viewer, air-parcel engine
- **Care:** Scientists differ on whether it is a giant sea breeze; add a note; the Coriolis turn is shown.

2. **Name:** Wet Side, Dry Side
- **Kind:** SIM
- **Shows:** Moist air climbing the Western Ghats.
- **Child can:** Slide hill height and moisture.
- **Teaches:** Windward side wet, other side dry. L4.
- **Build:** Cross-section with parcel. M.
- **Reuse:** air-parcel engine
- **Care:** None.

3. **Name:** The Monsoon Marches North
- **Kind:** WALK
- **Shows:** Onset over five weeks with active spells and breaks.
- **Child can:** Date slider; tap place.
- **Teaches:** Two branches and timing. L4.
- **Build:** Map with date. M.
- **Reuse:** terrain viewer, time-slider walk engine
- **Care:** Show a typical year.

4. **Name:** The Pacific See-Saw
- **Kind:** SIM
- **Shows:** A Pacific cross-section with trade winds, warm pool, thermocline, upwelling and air loop.
- **Child can:** Slide wind strength; El Niño and La Niña; connect to India's rain.
- **Teaches:** A small change grows; air link to the monsoon (Trade Wind Tray; El Niño map). L5.
- **Build:** Ocean cross-section, air loop. L.
- **Reuse:** water tray engine, air-parcel engine
- **Care:** Not every El Niño fails the monsoon; say so.

5. **Name:** Time a Bump (Kelvin wave)
- **Kind:** SIM
- **Shows:** A wave crossing a tray; speed depends on depth.
- **Child can:** Slide depth; press a bump.
- **Teaches:** Waves under the sea carry the signal (Time a bump). L5.
- **Build:** Water tray with wave. S.
- **Reuse:** water tray engine, wave/field engine
- **Care:** None.

6. **Name:** Indian Ocean Currents Turn Round
- **Kind:** WALK
- **Shows:** Northern Indian Ocean currents reversing with the monsoon and the Dipole.
- **Child can:** Season slider; Dipole toggle.
- **Teaches:** Ocean as heat store and its link to rain. L4, L5.
- **Build:** Arrow field on globe. M.
- **Reuse:** Earth globe, time-slider walk engine
- **Care:** None.

---

### weather.natural-events — Nature's events
**Verdict:** ★★★ Cyclone, surge, flood and slope slip happen in space and time and cannot be made safely at home.

1. **Name:** Inside a Cyclone
- **Kind:** SIM
- **Shows:** A cyclone from above and in cut-away, over warm sea.
- **Child can:** Warm or cool the sea; see eye, wall of cloud, wind, rain.
- **Teaches:** Energy from warm water; three dangers (L4 concepts). L4.
- **Build:** Spiral particle field. L.
- **Reuse:** air-parcel engine, Earth globe
- **Care:** Not a forecast; show warnings and shelters beside it.

2. **Name:** Storm Surge at the Coast
- **Kind:** SIM
- **Shows:** A coast with village, mangroves, a cyclone shelter.
- **Child can:** Slide surge height; add mangroves; move to the shelter.
- **Teaches:** Preparation and warning; compare Odisha 1999 and 2013. L4.
- **Build:** Heightfield coast. L.
- **Reuse:** water tray engine, terrain viewer
- **Care:** Sensitive: lives were lost; no fear effects.

3. **Name:** Sponge Hill Flood
- **Kind:** SIM
- **Shows:** A hill and town in a storm; bare slope versus trees.
- **Child can:** Slide rain; add trees; pave.
- **Teaches:** Soil and trees slow water; roads speed it (Sponge Hill Test; Slow the flood). L4.
- **Build:** Run-off on terrain. M.
- **Reuse:** water tray engine
- **Care:** Same scene as rainwater-harvesting scene 3 where possible.

4. **Name:** When Does a Wet Slope Slip?
- **Kind:** SIM
- **Shows:** A slope of grains that gets wetter.
- **Child can:** Slide steepness and wetness; four signs appear.
- **Teaches:** Water adds weight and loosens grip (hill in a tray). L4.
- **Build:** Granular slope. M.
- **Reuse:** mechanics engine
- **Care:** None.

---

### weather.weather — Weather
**Verdict:** ★★ Measuring weather is mostly hands-on, but the molecule view of temperature, humidity and pressure helps older children.

1. **Name:** Shake the Box
- **Kind:** SIM
- **Shows:** A box of air molecules with temperature and pressure gauges.
- **Child can:** Heat; compress; add water vapour.
- **Teaches:** Temperature is average speed; pressure is the push (Shake the Box). L4.
- **Build:** Particle box with gauges. M.
- **Reuse:** particle box
- **Care:** One molecule has no temperature.

2. **Name:** Full Air, Dew Point
- **Kind:** SIM
- **Shows:** Air with a limit of water vapour; cooling makes drops.
- **Child can:** Slide temperature and vapour.
- **Teaches:** Relative humidity and dew point (Cold Tumbler Test; Drying Race). L4.
- **Build:** Particle box with condensation. M.
- **Reuse:** particle box
- **Care:** None.

3. **Name:** Hill Town and Plain
- **Kind:** SIM
- **Shows:** Air rising up a hill, spreading and cooling.
- **Child can:** Slide height.
- **Teaches:** Why hill towns are cooler (Hill Town Detectives). L4.
- **Build:** Parcel on a slope. S.
- **Reuse:** air-parcel engine
- **Care:** Sun is not closer on plains.

4. **Name:** Sun or Shade Thermometer
- **Kind:** SIM
- **Shows:** Thermometers in sun, shade and a screen.
- **Child can:** Move; read.
- **Teaches:** A thermometer shows its own temperature (Sun or Shade). L3.
- **Build:** Thermometer models. S.
- **Reuse:** particle box
- **Care:** None.

5. **Name:** Wind Vane and Gauge Station
- **Kind:** VIEW
- **Shows:** A weather station with rain gauge, vane, anemometer.
- **Child can:** Turn the wind; pour rain; widths.
- **Teaches:** Gauge width does not change depth. L3.
- **Build:** Station model. S.
- **Reuse:** mechanics engine
- **Care:** None.

---

### weather.wind-and-air — Wind and air
**Verdict:** ★★★ Convection loops, breezes, turning winds and kite lift are invisible airflows.

1. **Name:** Sea Breeze by Day, Land Breeze by Night
- **Kind:** SIM
- **Shows:** A coast cross-section with a loop of air.
- **Child can:** Time-of-day slider.
- **Teaches:** Wind loop and return flow (Breeze in a Box). L3, L5.
- **Build:** Cross-section air flow. M.
- **Reuse:** air-parcel engine
- **Care:** Hot air does not "rise" alone; heavier air pushes under it.

2. **Name:** The Ice Corner Loop
- **Kind:** SIM
- **Shows:** A tank with dye and an ice corner making a slow loop.
- **Child can:** Add ice or heat.
- **Teaches:** The loop (Ice Corner Test; Open Fridge). L3, L5.
- **Build:** Fluid tank. L.
- **Reuse:** water tray engine
- **Care:** None.

3. **Name:** Warm Air Needs More Room
- **Kind:** SIM
- **Shows:** Air in a bottle with a balloon.
- **Child can:** Heat or cool.
- **Teaches:** Hot air expands and is lighter (Balloon on the Bottle). L5.
- **Build:** Particle box. S.
- **Reuse:** particle box
- **Care:** None.

4. **Name:** Turning Winds
- **Kind:** SIM
- **Shows:** A turning plate and a globe where a straight wind curves.
- **Child can:** Spin; throw.
- **Teaches:** Winds that travel far are turned (A line that curves). L5.
- **Build:** Rotating frame. M.
- **Reuse:** Earth globe
- **Care:** Coriolis is not a force pushing sideways; say "turning under".

5. **Name:** Great Loops of the Globe
- **Kind:** VIEW
- **Shows:** Hadley cells, trade winds, rain belt.
- **Child can:** Season slider; tap to label.
- **Teaches:** Rain belt moves (Hadley cell). L5.
- **Build:** Globe with arrows. M.
- **Reuse:** Earth globe
- **Care:** Say the real pattern is messier.

6. **Name:** How a Kite Flies
- **Kind:** SIM
- **Shows:** Air flowing around a kite; tension on a string.
- **Child can:** Angle and wind speed.
- **Teaches:** Moving air holds a kite (The Thread Kite). L3.
- **Build:** Flow lines. M.
- **Reuse:** mechanics engine
- **Care:** Safety note on manja.

7. **Name:** Windmill Weightlifter
- **Kind:** SIM
- **Shows:** A windmill lifting a load.
- **Child can:** Wind speed; blades.
- **Teaches:** Wind turbines. L3.
- **Build:** Blades with torque. M.
- **Reuse:** mechanics engine
- **Care:** None.

---

### what-is-life.cells-divide — Cells divide
**Verdict:** ★★★ Division of chromosomes happens over time in 3D and cannot be seen at home.

1. **Name:** Mitosis Dance
- **Kind:** WALK
- **Shows:** A cell copying, lining up, pulling apart, pinching (animal) or building a wall (plant).
- **Child can:** Time slider; switch animal/plant.
- **Teaches:** Order of cell division (Paper Chromosomes). L4.
- **Build:** Cell with chromosomes animation. L.
- **Reuse:** cell viewer, time-slider walk engine
- **Care:** Cells are she/he/they, not "it".

2. **Name:** Two Dances: Mitosis and Meiosis
- **Kind:** WALK
- **Shows:** Both side by side; meiosis halves and crosses over.
- **Child can:** Step; choose pairs.
- **Teaches:** Half the chromosomes in egg and sperm (Two Dances; Double Trouble). L5.
- **Build:** Extra rules. L.
- **Reuse:** cell viewer, time-slider walk engine
- **Care:** Real division is messier.

3. **Name:** The Shuffle
- **Kind:** SIM
- **Shows:** 23 pairs, each choice flips.
- **Child can:** Shuffle and count.
- **Teaches:** Over 8 million kinds from shuffling alone (Shuffle Test). L5.
- **Build:** Chromosome sets. S.
- **Reuse:** cell viewer
- **Care:** Crossing over makes more.

4. **Name:** Fold and Count
- **Kind:** SIM
- **Shows:** Cells doubling.
- **Child can:** Press double; see 1, 2, 4... to trillions.
- **Teaches:** Doubling (Fold and Count; Count the Doublings). L4, L5.
- **Build:** Counter. S.
- **Reuse:** cell viewer
- **Care:** None.

5. **Name:** Where a Root Grows
- **Kind:** VIEW
- **Shows:** A root tip with dividing zone and dots.
- **Child can:** Cut tip; see growth stop.
- **Teaches:** Growth at the tip (Cut the Tip). L4.
- **Build:** Root mesh. M.
- **Reuse:** plant viewer
- **Care:** None.

6. **Name:** Paddle to Hand
- **Kind:** WALK
- **Shows:** A hand developing, with cells between fingers dying on time.
- **Child can:** Time slider.
- **Teaches:** Programmed cell death. L5.
- **Build:** Hand mesh morph. M.
- **Reuse:** body viewer, time-slider walk engine
- **Care:** None.

---

### what-is-life.cells — Cells
**Verdict:** ★★★ Cells are too small to see, and scale, size and inner parts are best shown in 3D.

1. **Name:** Size Ladder: From You to a Cell
- **Kind:** WALK
- **Shows:** Zoom in by tens from a person to a cell.
- **Child can:** Slide down.
- **Teaches:** How small cells are (Size Ladder). L3.
- **Build:** Scale stages. M.
- **Reuse:** scale-zoom engine
- **Care:** None.

2. **Name:** An Animal Cell (existing)
- **Kind:** VIEW
- **Shows:** Animal cell.
- **Child can:** Orbit.
- **Teaches:** Parts. L3, L4.
- **Build:** Embed. S.
- **Reuse:** existing model: An animal cell, like the ones in you
- **Care:** Credit.

3. **Name:** A Plant Cell (existing)
- **Kind:** VIEW
- **Shows:** Plant cell.
- **Child can:** Orbit.
- **Teaches:** Wall, chloroplast, vacuole. L3, L4.
- **Build:** Embed. S.
- **Reuse:** existing model: A plant cell, like the ones in a mango tree
- **Care:** Credit.

4. **Name:** Potato in Salt Water
- **Kind:** SIM
- **Shows:** A cell with membrane and water flowing.
- **Child can:** Salt slider.
- **Teaches:** Osmosis (Potato Strips; Raisin Swell). L4.
- **Build:** Reuse from water. S.
- **Reuse:** cell viewer, particle box
- **Care:** Both ways.

5. **Name:** Why Cells Stay Small
- **Kind:** SIM
- **Shows:** A cube cell growing.
- **Child can:** Grow; see surface versus inside.
- **Teaches:** Surface and inside (Ice Race). L4.
- **Build:** Cube with ratio. S.
- **Reuse:** cell viewer
- **Care:** None.

6. **Name:** Run and Tumble
- **Kind:** SIM
- **Shows:** A bacterium swimming toward food.
- **Child can:** Place food.
- **Teaches:** Sensing and choosing (Run and Tumble). L3.
- **Build:** Chemotaxis. M.
- **Reuse:** cell viewer
- **Care:** Say "scientists argue about choosing".

7. **Name:** Hay Pond Swimmers
- **Kind:** VIEW
- **Shows:** Amoeba, paramecium, euglena.
- **Child can:** Tap each.
- **Teaches:** One cell does everything (Hay Pond). L4.
- **Build:** Three models. M.
- **Reuse:** cell viewer
- **Care:** None.

8. **Name:** Microbe Map of Your Body
- **Kind:** VIEW
- **Shows:** Body with where microbes live; teeth coat.
- **Child can:** Tap place.
- **Teaches:** Microbes and cells (Where Would You Live?). L5.
- **Build:** Body model. M.
- **Reuse:** body viewer, cell viewer
- **Care:** Microbes are she/he/they.

---

### what-is-life.edge-of-life — The edge of life
**Verdict:** ★★ The virus life cycle and copying mistakes benefit from scenes; the rest is testing and argument.

1. **Name:** A Day in the Life of a Virus
- **Kind:** WALK
- **Shows:** A virus attaching, entering, copying, releasing.
- **Child can:** Step; toggle soap.
- **Teaches:** How a cell copies a virus (Act it out). L3, L5.
- **Build:** Cell and virus models. L.
- **Reuse:** cell viewer, time-slider walk engine
- **Care:** Virus is not "it".

2. **Name:** A Virus (existing)
- **Kind:** VIEW
- **Shows:** Virus.
- **Child can:** Orbit.
- **Teaches:** Parts. L5.
- **Build:** Embed. S.
- **Reuse:** existing model: A virus
- **Care:** Credit.

3. **Name:** A Water Bear (existing)
- **Kind:** VIEW
- **Shows:** Water bear.
- **Child can:** Orbit.
- **Teaches:** Dormant, alive but resting. L3.
- **Build:** Embed. S.
- **Reuse:** existing model: A water bear up close
- **Care:** Credit.

4. **Name:** The Copying Chain
- **Kind:** SIM
- **Shows:** Copies with mistakes.
- **Child can:** Copy and select.
- **Teaches:** Evolution needs copying (Copying Chain). L5.
- **Build:** Rule system. S.
- **Reuse:** particle box
- **Care:** None.

5. **Name:** Soap and the Fatty Coat
- **Kind:** SIM
- **Shows:** Soap breaking fat coat.
- **Child can:** Add soap.
- **Teaches:** Why soap inactivates some viruses. L5.
- **Build:** Envelope. M.
- **Reuse:** molecule viewer
- **Care:** Some viruses lack the coat.

6. **Name:** Walk the Scale of a Virus
- **Kind:** WALK
- **Shows:** Virus against cell, bacterium, hair.
- **Child can:** Slider.
- **Teaches:** Virus size. L5.
- **Build:** Scale stages. S.
- **Reuse:** scale-zoom engine
- **Care:** None.

---

### what-is-life.inside-a-cell — Inside a cell
**Verdict:** ★★★ Organelles and their work are invisible and move.

1. **Name:** Cell City Tour
- **Kind:** VIEW
- **Shows:** A cell with rooms.
- **Child can:** Fly in.
- **Teaches:** Organelles (Cell City). L4, L5.
- **Build:** Full cell model. L.
- **Reuse:** cell viewer
- **Care:** Cell is not a factory; "city picture" noted.

2. **Name:** Recipe to Protein
- **Kind:** WALK
- **Shows:** DNA to messenger copy to ribosome to protein.
- **Child can:** Step.
- **Teaches:** Copy, carry, build (Copy Walk). L4.
- **Build:** Molecule models. L.
- **Reuse:** molecule viewer, time-slider walk engine
- **Care:** None.

3. **Name:** A Protein's Route
- **Kind:** WALK
- **Shows:** ER to Golgi to vesicle.
- **Child can:** Choose label.
- **Teaches:** Protein finds place (Label Post). L4, L5.
- **Build:** Membrane models. L.
- **Reuse:** cell viewer, time-slider walk engine
- **Care:** None.

4. **Name:** Mitochondria Power
- **Kind:** WALK
- **Shows:** Food and oxygen to energy.
- **Child can:** Slide oxygen.
- **Teaches:** Energy (Power Cards). L4.
- **Build:** Mitochondrion. M.
- **Reuse:** cell viewer
- **Care:** None.

5. **Name:** Drift or Walk?
- **Kind:** SIM
- **Shows:** Molecule wandering.
- **Child can:** Distance.
- **Teaches:** Diffusion (Coin Walk). L5.
- **Build:** Random walk. S.
- **Reuse:** particle box
- **Care:** None.

6. **Name:** Motor Proteins on Tracks
- **Kind:** SIM
- **Shows:** Motor stepping.
- **Child can:** Load cargo.
- **Teaches:** Cargo (Thread Line). L5.
- **Build:** Walker. M.
- **Reuse:** cell viewer
- **Care:** None.

7. **Name:** Bacterium Beside Your Cell
- **Kind:** VIEW
- **Shows:** Size and parts.
- **Child can:** Toggle.
- **Teaches:** Compare (true scale plate). L5.
- **Build:** Two models. M.
- **Reuse:** cell viewer, scale-zoom engine
- **Care:** None.

8. **Name:** Two Rooms Were Bacteria
- **Kind:** WALK
- **Shows:** Engulfing.
- **Child can:** Step.
- **Teaches:** Endosymbiosis. L4, L5.
- **Build:** Animation. M.
- **Reuse:** cell viewer, time-slider walk engine
- **Care:** Say evidence, not certainty on all details.

9. **Name:** Beetroot Heat
- **Kind:** SIM
- **Shows:** Membrane damaged.
- **Child can:** Heat.
- **Teaches:** Membrane keeps red in (Beetroot Test). L4.
- **Build:** Membrane. S.
- **Reuse:** cell viewer
- **Care:** None.

---

### what-is-life.signs-of-life — Signs of life
**Verdict:** ★ Learning is by looking, sorting and trying with real things; two scenes add value.

1. **Name:** A Bean Seed Waking Up (existing)
- **Kind:** VIEW
- **Shows:** Seed waking.
- **Child can:** Orbit.
- **Teaches:** Dormant seeds are alive. L3, L4.
- **Build:** Embed. S.
- **Reuse:** existing model: A bean seed waking up
- **Care:** Credit.

2. **Name:** Plants Move Time-lapse
- **Kind:** WALK
- **Shows:** Shoot to light, shy plant, sleeping leaves.
- **Child can:** Time slider.
- **Teaches:** Plants move (Potato Maze; Catch a Plant Moving). L2, L3.
- **Build:** Plant animations. M.
- **Reuse:** plant viewer, time-slider walk engine
- **Care:** None.

---

### what-is-real.consciousness — Consciousness
**Verdict:** NONE; the lessons are tests with hands, senses and questions.

---

### what-is-real.other-minds — Other minds
**Verdict:** NONE; about evidence and argument with no spatial idea.

---

### what-is-real.perception-and-reality — Perception and reality
**Verdict:** ★★ The Shadow Screen is a real 3D idea; the rest is optics.

1. **Name:** The Shadow Screen
- **Kind:** SIM
- **Shows:** An object lit in front of a cloth.
- **Child can:** Rotate; second view.
- **Teaches:** Shadow loses information (Shadow Screen). L4.
- **Build:** Shadow. M.
- **Reuse:** ray optics engine
- **Care:** None.

2. **Name:** The Coin That Comes Back
- **Kind:** SIM
- **Shows:** Bending at water.
- **Child can:** Water depth.
- **Teaches:** Refraction. L4.
- **Build:** Rays. S.
- **Reuse:** ray optics engine
- **Care:** None.

3. **Name:** Pinhole Box
- **Kind:** SIM
- **Shows:** Upside-down image.
- **Child can:** Hole size.
- **Teaches:** Light and image (pinhole). L4.
- **Build:** Box. S.
- **Reuse:** ray optics engine
- **Care:** None.

4. **Name:** Table at Two Sizes
- **Kind:** WALK
- **Shows:** Zoom into table.
- **Child can:** Slider.
- **Teaches:** Solid and mostly empty are two sizes. L4.
- **Build:** Zoom. S.
- **Reuse:** scale-zoom engine
- **Care:** Atoms are not tiny planets; say so.

---

## Batch summary

### 1. Counts

| Item | Count |
|---|---|
| Topics in batch | 34 |
| ★★★ | 16 |
| ★★ | 12 |
| ★ | 4 |
| NONE | 2 |
| Total scenes | 151 (8 of them are existing Sketchfab models to embed) |
| By kind: SIM / VIEW / WALK | 92 / 31 / 28 |
| By size: S / M / L | 62 / 69 / 20 |

### 2. Shared pieces named in Reuse (scenes using each)

| Shared piece | Scenes |
|---|---|
| particle box | 26 |
| time-slider walk engine | 24 |
| cell viewer | 18 |
| molecule viewer | 15 |
| Earth globe | 13 |
| wave/field engine | 12 |
| water tray engine | 12 |
| terrain viewer | 12 |
| air-parcel engine | 11 |
| mechanics engine | 10 |
| scale-zoom engine | 9 |
| existing model (Sketchfab) | 8 |
| nucleus builder | 6 |
| ground cutaway | 6 |
| plant viewer | 3 |
| ray optics engine | 3 |
| orbit engine | 2 |
| body viewer | 2 |

Some scenes name two pieces, so the column adds to more than 151. Several scenes repeat across topics (for example Dots Build the Stripes, Tunnel Through the Wall, Rooftop and ground cutaway, Sponge Hill Flood, osmosis in a potato cell) and should be built once.

### 3. Topics hard to judge
- the-very-small.quantum: the digest holds only the L5 lesson, and its main games (Bell test, measurement) are about numbers and arguments. Rated ★, with 3D help in doubt.
- the-very-small.unfinished-theories: much is honest doubt rather than shapes; only the size ladder and the sheet are clear scenes.
- what-is-real.consciousness and what-is-real.other-minds: rated NONE; a scene about senses of other animals could go under perception-and-reality later, but the digest does not ask for one.
- what-is-life.signs-of-life: the L1 to L4 lessons are hands-on with real seeds and sprouts; rated ★ and should be revisited once the plant viewer exists.
- Digest fields were cut mid-sentence in several places, so later concepts and big questions of some lessons (for example weather.weather L4, wind-and-air L5) could not be read in full.
- Later sections of this file (weather.weather onward) are written more briefly than the earlier ones; a second pass should add detail to Care and Teaches before building.
