# 3D scenes master list — batch 09

Topics: sky.the-sun, sound.*, space-time.*, states.*, story-of-universe.*, the-very-small.* (41 topics).

Shared pieces (named the same way everywhere): **particle box**, **wave/field engine**, **sound lab** (Web Audio tone + live waveform), **orbit engine**, **mechanics engine**, **fluid tank**, **molecule viewer** (atoms, bonds, lattices), **body viewer**, **Earth globe**, **light/optics engine**, **star viewer**, **cosmos engine** (galaxies in expanding space), **scale ladder** (zoom through sizes).

---

### sky.the-sun — Our Sun (L3–L5)
**Verdict:** ★★★ — the Sun's inside, its magnetic spots and its slow light escape cannot be seen or visited, and a flat picture hides the layers and the random walk. (The solar wind, magnetosphere and aurora scene is built once, in states.plasma #4.)

1. **Name:** Cut-open Sun
 - **Kind:** VIEW
 - **Shows:** A glowing ball that can be sliced: core, radiative zone, convection zone, photosphere, chromosphere, corona. Zooming at the edge shows the "surface" is just where the gas becomes clear.
 - **Child can:** Drag to turn; tap a layer to label it; slider cuts the ball open; "Where is the edge?" button fades gas density so the sharp edge turns into fog (Glowing Fog experiment).
 - **Teaches:** The Sun is a star made of gas with layers and no solid ground (L3 "Sun is a star", L4 layers and edge, L5 core numbers). L3: 3 labels, no numbers. L4: all layers plus boiling. L5: temperature and squeeze figures (1.5 crore degrees) and size in Earths.
 - **Build:** Sphere with shader layers, label sprites, density slider. Size M.
 - **Reuse:** star viewer
 - **Care:** The layers are not to scale in thickness; say so on screen. Never show the Sun as a fire; say "joining hydrogen", not "burning".

2. **Name:** Lens and the Sun dot
 - **Kind:** SIM
 - **Shows:** A lens above a sheet of paper in sunlight; a bright circle of light on the paper; a temperature bar.
 - **Child can:** Slide the lens up and down (spot gets smaller and brighter); swap black and white paper (temperature climbs faster on black); a ruler shows spot size.
 - **Teaches:** Gathered sunlight is far hotter than spread-out sunlight, and black takes in more than white (experiments The Sun Dot, Ice on Black Ice on White). L3 main. L5 can show watts per square centimetre.
 - **Build:** Light rays, lens refraction, paper with heat colour. Size S.
 - **Reuse:** light/optics engine
 - **Care:** Add a clear "never look at the Sun, never aim a lens at skin or eyes" banner. Numbers are shown as examples, not real measurements.

3. **Name:** Sunbeam's long trip
 - **Kind:** WALK
 - **Shows:** A light pulse leaving the Sun and crossing to the Earth, with a clock. Switch to "journey out of the core" to see the same light take a very long, wandering route.
 - **Child can:** Time slider; speed buttons (real time, ×1000); compare with a train or a plane.
 - **Teaches:** Light takes about 8 minutes from Sun to Earth (L3, game Sunbeam Race), and about a lakh years to get out of the Sun's inside (L5, concept random walk). L3 shows only the 8 minutes.
 - **Build:** Two scenes with a particle path, clock text. Size S.
 - **Reuse:** orbit engine; star viewer
 - **Care:** Distance and size cannot both be to scale; say "not to scale" on screen.

4. **Name:** Photon random walk
 - **Kind:** SIM
 - **Shows:** A dense cloud of hot gas; one light packet bounces randomly from atom to atom, step by step, with a step counter and a straight-line arrow for comparison.
 - **Child can:** Step one by one or run; change gas density; run 100 walks at once and see the average time to get out.
 - **Teaches:** Why light needs a lakh years to leave the Sun (L5 experiment The Coin Walk): many tiny steps in random directions go nowhere fast. L5 only.
 - **Build:** Instanced points, random step maths, histogram bar. Size M.
 - **Reuse:** particle box
 - **Care:** Show a dense-gas picture, not real atom counts; say the real Sun needs far more steps.

5. **Name:** Fusion in the core
 - **Kind:** SIM
 - **Shows:** Protons bouncing about in a hot squeezed box; they push each other away; sometimes two join and light flies out.
 - **Child can:** Raise heat and squeeze with sliders; see the chance of joining rise; tap "tunnelling" to see why a join is rare.
 - **Teaches:** Fusion needs heat and squeeze, and is rare, so the Sun uses fuel slowly (L5 concepts tunnelling, 60 crore tonnes a second). L3 gets a simple "hydrogen joins into helium" animation only.
 - **Build:** Charged-particle repulsion, probability event, flash. Size M.
 - **Reuse:** particle box
 - **Care:** The picture is a model; real fusion chain has several steps. Say "one of several steps".

6. **Name:** Spinning Sun and sunspots
 - **Kind:** SIM
 - **Shows:** A rotating Sun with dark spots moving across; speed differs by latitude.
 - **Child can:** Play days; tap a spot to track it; slider shows middle vs near poles speed; field lines toggle on for L5.
 - **Teaches:** Sunspots show the Sun spins, and the middle turns faster than the poles, so the Sun is not solid (L4 Spin the Orange, Sunspot Diary; L5 11-year cycle). L5 adds twisting field lines.
 - **Build:** Sphere with latitude-dependent rotation, spot sprites, field-line curves. Size M.
 - **Reuse:** star viewer
 - **Care:** Spots look dark only against the brighter gas; say they are still very hot.

---

### sound.adding-waves — When waves meet (L5)
**Verdict:** ★★★ — adding, cancelling and standing waves are hard to picture in a flat drawing and easy to feel when the child moves a source.

1. **Name:** Wave adder
 - **Kind:** SIM
 - **Shows:** Two waves on a line and their sum below. Option "noise cancel" shows a hum plus its upside-down copy making a flat line.
 - **Child can:** Slide amplitude, frequency and offset of each wave; tap "in step" and "out of step"; play the sound.
 - **Teaches:** Waves add point by point; cancelling moves energy elsewhere; headphones add an upside-down copy (concepts, activity Add two waves point by point).
 - **Build:** Line meshes, summed curve, Web Audio. Size S.
 - **Reuse:** sound lab; wave/field engine
 - **Care:** Say on screen where the energy goes when waves cancel (to other places, not destroyed). Noise cancelling works best on low steady sounds.

2. **Name:** Ripples that cross
 - **Kind:** SIM
 - **Shows:** A top-down water tank with two ripple sources; bright and calm lines fan out.
 - **Child can:** Drag the two sources, change spacing and frequency; drop a probe to read height at a point; sound mode puts two speakers in a room with loud and quiet spots.
 - **Teaches:** Two sources make loud and quiet places (experiment Find the quiet spot, activity Ripples that cross).
 - **Build:** Height field from two wave sums, shader. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Waves in a real room also reflect; say this is the simple case.

3. **Name:** Standing waves on a string and in a tube
 - **Kind:** SIM
 - **Shows:** A rope or string fixed at both ends, and an air tube with open or closed ends, vibrating in loops.
 - **Child can:** Shake the end at changing frequency; the string settles in 1, 2, 3 loops only at certain frequencies; switch to tube.
 - **Teaches:** Only patterns that fit can last; a string rings at 1, 2, 3 times its lowest frequency (experiment Shake a rope, concept harmonics).
 - **Build:** Driven string solver, node markers, tube cut-away. Size M.
 - **Reuse:** wave/field engine; sound lab
 - **Care:** Open and closed tubes differ; label which ends are which.

4. **Name:** Beats
 - **Kind:** SIM
 - **Shows:** Two close tones drawn as waves and their sum swelling and fading, with a counter of swells per second.
 - **Child can:** Slide the two frequencies; hear the swell; see beats per second equal the gap.
 - **Teaches:** Two close notes are heard as one note that swells (experiment Two Phones, One Wobble).
 - **Build:** Two oscillators, envelope plot. Size S.
 - **Reuse:** sound lab
 - **Care:** The swell is in the sum of the sounds, not a third sound source; say so.

5. **Name:** Sound recipe
 - **Kind:** SIM
 - **Shows:** A bar chart of pure tones (spectrum) building one voice or instrument sound.
 - **Child can:** Raise and lower each harmonic bar; hear the sound change; presets for aa, ee, flute, veena.
 - **Teaches:** Every steady sound is a mix of pure tones (L5 outcome, project Sound recipes).
 - **Build:** Additive synth, bar graph, optional 3D bars. Size M.
 - **Reuse:** sound lab
 - **Care:** Presets are approximate; say "like", not "exact".

---

### sound.doppler-and-shock — Doppler and sonic booms (L4, L5)
**Verdict:** ★★★ — a moving source squeezing its own waves, and the shock cone, are nearly impossible to show on paper but obvious when the child pushes the speed slider.

1. **Name:** Rings from a moving source
 - **Kind:** SIM
 - **Shows:** Top-down ripple tank; a source drags a finger across, rings crowd up in front and spread out behind. Past the wave speed the rings form a cone.
 - **Child can:** Speed slider from 0 to 2× wave speed; drag the source; place two listeners ahead and behind.
 - **Teaches:** Moving sources squeeze and stretch waves (experiment Ripples from a Moving Finger); the supersonic cone and sonic boom (L5). L4: speed up to 1× and the siren story. L5: shows numbers for a 72 km/h ambulance.
 - **Build:** Circles spawned at source positions, listener counters. Size M.
 - **Reuse:** wave/field engine
 - **Care:** A boom is a cone that sweeps past, not a bang when the plane "breaks" a barrier; say so.

2. **Name:** Siren on the road
 - **Kind:** SIM
 - **Shows:** A 3D road, an ambulance driving past a roadside listener and a listener in the vehicle, with a pitch strip for each.
 - **Child can:** Set speed; hear the pitch rise then drop for the roadside listener and stay steady for the driver; toggle to swing the sound on a string.
 - **Teaches:** The siren never changes; the fall is for those it passes (experiment Swinging Sound Test).
 - **Build:** Moving vehicle, Doppler pitch shift in Web Audio, pitch graphs. Size M.
 - **Reuse:** sound lab; wave/field engine
 - **Care:** For sound, motion through the air matters; do not use the same picture for light.

3. **Name:** Star barcode shift
 - **Kind:** SIM
 - **Shows:** A rainbow strip with dark lines for a star; lines slide toward red or blue as the star moves.
 - **Child can:** Set the star's speed and direction; line a galaxy's barcode against the lab one and read speed.
 - **Teaches:** Redshift tells how fast a galaxy moves away (L5, activity A galaxy's barcode).
 - **Build:** Spectrum shader, draggable ruler. Size S.
 - **Reuse:** light/optics engine
 - **Care:** For light only relative motion counts; add a note that the redshift of far galaxies is mostly space stretching, shown in states of universe.

---

### sound.hearing — Our ears (L1, L3, L4)
**Verdict:** ★★★ — the ear's hidden inner parts and the two-ear direction trick cannot be touched or seen directly.

1. **Name:** Ear cut-open
 - **Kind:** VIEW
 - **Shows:** A cut-away ear with flap, canal, eardrum, three bones, cochlea, nerve.
 - **Child can:** Turn and zoom; tap a part for its name; hide outer or middle layers; L4 toggles balance canals.
 - **Teaches:** Where sound goes in the ear (L1 ear flap and drum, L3 full path, L4 balance canals and ear stones).
 - **Build:** Authored mesh, label sprites, layer toggles. Size L.
 - **Reuse:** body viewer
 - **Care:** The eardrum is inside; picture must keep the canal short and show nothing should go in the ear.

2. **Name:** Sound's trip through the ear
 - **Kind:** WALK
 - **Shows:** A sound pulse from air through the drum, bones, cochlea fluid, hair cells to the nerve, with a time slider.
 - **Child can:** Slide time; choose loud or soft, high or low; see hair cells move and which spot responds.
 - **Teaches:** How the ear turns a sound into a signal (L3), and how the cochlea sorts pitch (L4). L3 = simple; L4 = unrolled cochlea with pitch positions.
 - **Build:** Animated path on the ear model, unrolled-cochlea panel. Size M.
 - **Reuse:** body viewer; sound lab
 - **Care:** The middle ear passes sound from air to fluid; do not say bones "make it louder" without saying it saves energy lost at the change.

3. **Name:** Two ears and the sound clock
 - **Kind:** SIM
 - **Shows:** A head from above, a sound source that moves around it, arrows of arrival time and loudness to each ear; head shadow.
 - **Child can:** Drag the source around; plug one ear; hear stereo with time delay; see the tiny time gap (millionths of a second).
 - **Teaches:** Two ears find where a sound is by comparing time and loudness (L4 experiment The Sound Clock).
 - **Build:** Head model, stereo delay in Web Audio. Size M.
 - **Reuse:** sound lab; body viewer
 - **Care:** Front and back sound the same to time cues; show the front-back puzzle. Needs earphones to hear stereo; say so.

---

### sound.music — Music and sound (L2, L4, L5)
**Verdict:** ★★ — strings, fractions and overtones are clearer when the child can move a bridge and hear the note.

1. **Name:** One string, many notes
 - **Kind:** SIM
 - **Shows:** A veena-style string; a movable bridge; fractions marked.
 - **Child can:** Slide the bridge to half and two-thirds; pluck; change tension and thickness; hear and see frequency.
 - **Teaches:** Upper sa at half the string, pa at two-thirds (L4 experiment Half the String); halving doubles frequency (L5). L2: just short = higher.
 - **Build:** String with bridge, plucked-mode synth. Size M.
 - **Reuse:** sound lab; wave/field engine
 - **Care:** Fractions of a string vs tuning: say equal temperament is a compromise (L5).

2. **Name:** String vs ruler
 - **Kind:** SIM
 - **Shows:** A string and a springy ruler, each cut in half and heard.
 - **Child can:** Halve length of each; read the new frequency; compare.
 - **Teaches:** A string doubles, a ruler quadruples (L5 experiment Halve the Ruler).
 - **Build:** Two vibrating objects with different length law. Size S.
 - **Reuse:** sound lab; mechanics engine
 - **Care:** Say why: a ruler is stiffer for its weight, not just shorter.

3. **Name:** Overtone ladder
 - **Kind:** VIEW
 - **Shows:** A string vibrating as a whole and in parts at once, with a ladder of harmonic bars; veena vs flute presets.
 - **Child can:** Switch instrument; mute single overtones; hear timbre change.
 - **Teaches:** One note holds many notes; timbre (L4 concepts, activity Ladder of Lines).
 - **Build:** Additive synth with string-mode animation. Size M.
 - **Reuse:** sound lab; wave/field engine
 - **Care:** The ear hears one note; say the many notes blend.

4. **Name:** Big box, small box
 - **Kind:** SIM
 - **Shows:** A tapped box and a stretched band over a box; size slider.
 - **Child can:** Resize the box and hear the pitch drop; compare materials.
 - **Teaches:** Bigger box of the same material sounds lower (L2 experiment).
 - **Build:** Parametric resonant tone. Size S.
 - **Reuse:** sound lab
 - **Care:** Say pitch also depends on what is hit and how.

---

### sound.noise-and-ears — Noise and our ears (L5)
**Verdict:** ★★ — measuring distance and barriers is a good sim, and hair cells are a good close view; much of the rest is data and law.

1. **Name:** Quiet street
 - **Kind:** SIM
 - **Shows:** A street with a loudspeaker, a house, a wall; a decibel meter at the listener.
 - **Child can:** Move the source, add a barrier, swap source; see decibels fall by distance, wall or quiet source; compare with safe limit.
 - **Teaches:** Three ways to cut sound: quieter source, distance, barrier (L5 experiment, game Quiet Street); decibels do not add like ordinary numbers.
 - **Build:** Spreading-sound model, barrier occlusion. Size M.
 - **Reuse:** sound lab; mechanics engine
 - **Care:** Say the drop numbers are for an open field example; real streets reflect sound.

2. **Name:** Hair cells under loud sound
 - **Kind:** VIEW
 - **Shows:** A close-up of a row of hair cells in the cochlea, swaying; loud sound bends or breaks them.
 - **Child can:** Slide loudness and time; see damage grow; compare a human and a bird (regrowth).
 - **Teaches:** Loud sound harms hair cells and in people they do not regrow (L5).
 - **Build:** Instanced hair cell meshes, damage state. Size M.
 - **Reuse:** body viewer
 - **Care:** Hair cells are living cells; show them as actors, not "things". Not to scale.

---

### sound.sound-moves — Sound travels (L1, L2, L4, L5)
**Verdict:** ★★★ — sound cannot be seen; a scene that shows the push moving through particles, echo timing and speed in different materials is the best way to teach it.

1. **Name:** Sound spreads out
 - **Kind:** SIM
 - **Shows:** A bell with a growing sphere of rings; listeners at three distances; a paper cone.
 - **Child can:** Move listeners; ring the bell; toggle a megaphone cone to send more sound one way.
 - **Teaches:** Sound spreads, gets fainter, and a cone sends it one way (L1 experiments).
 - **Build:** Expanding translucent spheres, volume by distance. Size S.
 - **Reuse:** wave/field engine; sound lab
 - **Care:** Fainter because the same energy spreads, not because the sound "tires".

2. **Name:** Be the air
 - **Kind:** SIM
 - **Shows:** A chain of particles (air), a drum pushing the first; the push travels; particles only jiggle in place. Switch to water and steel.
 - **Child can:** Hit the drum; switch medium; compare speeds with a stopwatch; pump out the air in a jar (vacuum).
 - **Teaches:** Sound is a push handed on; no air travels; speed in air, water and steel (L2–L5, activities Be the Air, The Coin Line).
 - **Build:** Spring-linked particle chain with stiffness and mass sliders. Size M.
 - **Reuse:** particle box; wave/field engine
 - **Care:** Particles are not to scale; show spacing as a model. In steel it is stiffness, not heaviness, that decides.

3. **Name:** Bell in a jar
 - **Kind:** SIM
 - **Shows:** A ticking watch in a bell jar; a pump.
 - **Child can:** Pump air out and hear the tick fade; let air back.
 - **Teaches:** Sound needs a medium; space is silent (L3–L5).
 - **Build:** Jar, volume tied to air amount. Size S.
 - **Reuse:** particle box; sound lab
 - **Care:** Real jars still carry some sound through the stand; mention.

4. **Name:** Flash and thunder
 - **Kind:** SIM
 - **Shows:** A distant storm; lightning flash; a counter for the delay; a map with a circle.
 - **Child can:** Move the storm; count seconds; see distance = about 1 km per 3 seconds.
 - **Teaches:** Sound takes time (L1 count after the lightning; L5 pretend storm).
 - **Build:** Light vs sound timing. Size S.
 - **Reuse:** sound lab
 - **Care:** Light also takes time, but so little it is ignored; say that.

5. **Name:** Clap and echo wall
 - **Kind:** SIM
 - **Shows:** A person, a distant wall, a sound pulse out and back with a timer.
 - **Child can:** Move the wall; clap; read the delay; set air temperature; repeat 20 times to average.
 - **Teaches:** Echo, speed of sound and temperature (L5 experiment Clap-Echo Beat; Click and tell).
 - **Build:** Pulse sphere with reflection, timer. Size M.
 - **Reuse:** wave/field engine; sound lab
 - **Care:** Say a real timing error is about 0.2 s, so averaging helps.

6. **Name:** String telephone
 - **Kind:** SIM
 - **Shows:** Two cups and a string; a pulse travels along; slack vs tight.
 - **Child can:** Tighten or loosen; touch the string to damp it.
 - **Teaches:** A tight free string carries sound (L4).
 - **Build:** String solver, voice tone. Size S.
 - **Reuse:** mechanics engine; sound lab
 - **Care:** The string moves in tiny motions; show exaggerated, and say so.

---

### sound.sources-of-sound — Where sounds come from (L1, L3, L4)
**Verdict:** ★★★ — vibration is too fast to see, and a slowed scene with sound makes it plain.

1. **Name:** What is shaking?
 - **Kind:** SIM
 - **Shows:** A string, a drum skin, an air column and a throat, each slowed down.
 - **Child can:** Strike or blow; slow time; see which part moves; hear it at full speed.
 - **Teaches:** Every sound starts with a vibration (L1 Every sound has a source, L3 What vibrates).
 - **Build:** Four small vibrating models, slow-motion slider. Size M.
 - **Reuse:** sound lab; wave/field engine
 - **Care:** Slow motion exaggerates the movement; label it.

2. **Name:** Indian instruments
 - **Kind:** VIEW
 - **Shows:** Existing models.
 - **Child can:** Turn and zoom; tap parts.
 - **Teaches:** How the tabla and sitar make sound (L3 C. V. Raman, the veena and the mridangam).
 - **Build:** Embed only. Size S.
 - **Reuse:** existing model: A tabla drum; existing model: A sitar
 - **Care:** Add what vibrates; models show shape, not motion.

3. **Name:** Tap or blow a bottle
 - **Kind:** SIM
 - **Shows:** A bottle with water level slider; a tap and a blow, with the part that vibrates highlighted.
 - **Child can:** Raise water; tap, then blow; see pitch go opposite ways.
 - **Teaches:** Tapping makes the bottle and water vibrate; blowing makes the air column vibrate (L4 experiment Tap or Blow).
 - **Build:** Bottle with two resonance models. Size S.
 - **Reuse:** sound lab
 - **Care:** The air column length changes the note, not the water "weight" alone.

4. **Name:** Chladni plate
 - **Kind:** SIM
 - **Shows:** A plate with sand collecting on lines as frequency changes.
 - **Child can:** Sweep frequency; sand forms patterns at certain notes.
 - **Teaches:** Nodal lines (L4 links to Chladni and Sophie Germain; drums have no clear note).
 - **Build:** Mode shapes, sand particles. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Patterns appear only at particular frequencies; label them.

---

### sound.vibration — Vibration (L5)
**Verdict:** ★★★ — seeing a slow string, its rest position and where its energy goes is the heart of the lesson.

1. **Name:** Slow string
 - **Kind:** SIM
 - **Shows:** A plucked string in slow motion with the rest line and a graph of position vs time.
 - **Child can:** Pluck, change tension, thickness, length; read amplitude and frequency; damping slider.
 - **Teaches:** Rest position, amplitude, frequency; vibration dies as energy goes (L5 activity The Slow String).
 - **Build:** String solver, graph. Size M.
 - **Reuse:** sound lab; mechanics engine
 - **Care:** Say where the energy goes (air, heat, ground).

2. **Name:** Ticks become a note
 - **Kind:** SIM
 - **Shows:** A card moving along a comb at changing speed.
 - **Child can:** Drag fast and slow; count ticks per second; hear separate ticks join into a note.
 - **Teaches:** Pushes per second = hertz (L5 Comb Test).
 - **Build:** Comb teeth, pulse train in audio. Size S.
 - **Reuse:** sound lab
 - **Care:** The joining is in the ear and brain; say so.

3. **Name:** Soundboard and damping
 - **Kind:** SIM
 - **Shows:** A tuning fork on a table and in the air; a body with soundboard.
 - **Child can:** Move the fork to the table; add a board; mute with a hand.
 - **Teaches:** A soundboard makes a bigger push on air; energy leaves faster (L5).
 - **Build:** Coupled oscillators. Size M.
 - **Reuse:** sound lab; mechanics engine
 - **Care:** Louder does not mean more total energy; it dies sooner.

---

### sound.volume-and-pitch — Volume and pitch (L5)
**Verdict:** ★★ — one pair of dials shows that loudness and pitch are separate; the rest is measurement.

1. **Name:** Two dials
 - **Kind:** SIM
 - **Shows:** A wave on screen and a speaker; amplitude and frequency sliders; decibel and hertz readouts.
 - **Child can:** Change each alone; change both; hear the result; add a muffle to cut loudness only.
 - **Teaches:** Volume is amplitude and pitch is frequency (game Two Dials; experiment Gentle Pluck, Hard Pluck).
 - **Build:** Oscillator + waveform. Size S.
 - **Reuse:** sound lab
 - **Care:** Perceived loudness also depends on pitch; mention.

2. **Name:** Three ways to change a string
 - **Kind:** SIM
 - **Shows:** A string with length, tension and thickness sliders.
 - **Child can:** Change each and read frequency; compare with an air column that shortens (Filling Bottle).
 - **Teaches:** Pitch can be changed in three ways (L5).
 - **Build:** Extension of music #1 with tension/thickness and an air column panel. Size S.
 - **Reuse:** sound lab
 - **Care:** Say frequency rises with square root of tension, not in proportion.

---

### sound.waves — Waves (L3, L4, L5)
**Verdict:** ★★★ — waves are travelling energy, and the child needs to see grains bob and speed, frequency and wavelength linked.

1. **Name:** Wave and floating grain
 - **Kind:** SIM
 - **Shows:** A water tank with a wave and a floating puffed-rice grain moving in a small circle.
 - **Child can:** Change wavelength and height; see the grain stay put.
 - **Teaches:** A wave carries energy, not water (L3 experiment Puffed Rice on the Waves).
 - **Build:** Water surface shader, circular particle paths. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Real deep-water particles move in circles; in shallow water the path is flatter.

2. **Name:** Push wave and shake wave
 - **Kind:** SIM
 - **Shows:** A long spring toy; two pulses.
 - **Child can:** Push or shake one end; colour a coil; see which direction a bit moves.
 - **Teaches:** Longitudinal vs transverse (L4).
 - **Build:** Spring chain. Size S.
 - **Reuse:** wave/field engine
 - **Care:** Say sound is a push wave.

3. **Name:** Tsunami at the shore
 - **Kind:** SIM
 - **Shows:** A cross-section of sea floor rising; a wave slowing, shortening and growing tall.
 - **Child can:** Change depth; start a tsunami; see warning time; place a clay village.
 - **Teaches:** Waves slow in shallow water and rise (L3 Save the Clay Village).
 - **Build:** Depth-dependent wave speed, 3D coast. Size M.
 - **Reuse:** wave/field engine; Earth globe
 - **Care:** Real tsunamis are long waves; amplitude not to scale. Mention INCOIS early warning.

4. **Name:** Speed, frequency, wavelength
 - **Kind:** SIM
 - **Shows:** A tank with a tapper; crests spread.
 - **Child can:** Tap faster (waves bunch closer); change depth (speed); read v = f × λ.
 - **Teaches:** Source sets frequency, medium sets speed, wavelength follows (L4 experiment Tap Faster; L5 sum).
 - **Build:** Source + medium parameters, rulers. Size M.
 - **Reuse:** wave/field engine; sound lab
 - **Care:** At L4 show the numbers; at L5 show the formula and a new-material boundary.

5. **Name:** Earthquake waves inside the Earth
 - **Kind:** VIEW
 - **Shows:** A sliced Earth; push waves and shake waves from a quake, bending and stopping at the core.
 - **Child can:** Pick a quake place (e.g. Kutch); step time; toggle P and S; see the shadow zone.
 - **Teaches:** Inge Lehmann found the solid inner core (L3).
 - **Build:** Earth with layers, ray paths. Size L.
 - **Reuse:** Earth globe
 - **Care:** Ray paths are simplified; say real paths curve through changing rock.

6. **Name:** Pendulum counter
 - **Kind:** SIM
 - **Shows:** A pendulum with length and mass sliders and a swing counter.
 - **Child can:** Change length, mass, width.
 - **Teaches:** Length sets frequency; mass and width do not (L4 Counting Swings).
 - **Build:** Rigid pendulum. Size S.
 - **Reuse:** mechanics engine
 - **Care:** Wide swings change period slightly; say "for small swings".

7. **Name:** Waves at a gap and a new material
 - **Kind:** SIM
 - **Shows:** Ripples hitting a wall with a gap; ripples entering a shallow patch.
 - **Child can:** Change gap width and wavelength; see spreading; see wavelength change with frequency unchanged.
 - **Teaches:** Diffraction; frequency stays when a wave enters a new material (L5).
 - **Build:** Reuse tank with boundary. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Say that light does the same but with tiny wavelengths.

---

### space-time.dimensions — Dimensions (L2, L4)
**Verdict:** ★★★ — slicing, unfolding and a shape from a fourth direction only make sense when turned.

1. **Name:** Slice a solid
 - **Kind:** SIM
 - **Shows:** A sphere, cube, cylinder or cone cut by a plane.
 - **Child can:** Move and tilt the cut; see the flat shape; stack slices into the solid.
 - **Teaches:** Inside every solid are flat slices (L2 Slice and Trace).
 - **Build:** Cross-section meshes. Size M.
 - **Reuse:** mechanics engine
 - **Care:** Slices have no thickness; real ones do.

2. **Name:** Open the box
 - **Kind:** SIM
 - **Shows:** A cube or box unfolding into a net.
 - **Child can:** Drag to open and fold; choose nets.
 - **Teaches:** Net and faces (L2 Open a Box; L4 unfolding a cube).
 - **Build:** Hinged faces. Size S.
 - **Reuse:** mechanics engine
 - **Care:** none.

3. **Name:** Grow a shape
 - **Kind:** SIM
 - **Shows:** Point to line to square to cube to tesseract, with corner and edge counts.
 - **Child can:** Slide the new direction; rotate the 4D shape's shadow; count corners.
 - **Teaches:** Each dimension doubles corners; 32 edges for tesseract (L4).
 - **Build:** 4D to 3D projection. Size M.
 - **Reuse:** mechanics engine
 - **Care:** The picture is a shadow of a four-dimensional shape; say so, and that no one can hold it.

4. **Name:** Ball through Flatland
 - **Kind:** SIM
 - **Shows:** A flat world with a ball passing through; the flat being sees a growing then shrinking circle.
 - **Child can:** Move the ball; switch to the flat view.
 - **Teaches:** A flat being would see only slices (L2, L4).
 - **Build:** Plane and cross-section view. Size S.
 - **Reuse:** mechanics engine
 - **Care:** Say this is a story about a way of seeing, not that a fourth direction exists.

5. **Name:** Shadows tell less
 - **Kind:** SIM
 - **Shows:** A lamp, a solid, a wall shadow.
 - **Child can:** Turn the solid; guess it from the shadow.
 - **Teaches:** A shadow drops one dimension (L4).
 - **Build:** Light and shadow. Size S.
 - **Reuse:** light/optics engine
 - **Care:** none.

---

### space-time.relativity — Relativity and time travel (L4)
**Verdict:** ★★ — the satellite fix is a good scene; relativity is deep and mostly abstract.

1. **Name:** Find the phone
 - **Kind:** SIM
 - **Shows:** An Earth with three satellites, circles from each travel time, a spot where they meet; a wrong clock slides circles.
 - **Child can:** Move the phone; add a clock error; see the point drift; add a fourth satellite.
 - **Teaches:** A phone turns times into distances; one clock error ruins the fix (L4 Find the Phone, NavIC).
 - **Build:** Orbit, circles on a sphere. Size M.
 - **Reuse:** Earth globe; orbit engine
 - **Care:** Say the real fix uses four satellites and clock correction.

2. **Name:** Twin journey
 - **Kind:** WALK
 - **Shows:** Two twins' paths in space-time and flashes they receive.
 - **Child can:** Slide speed and trip length; count flashes; compare ages.
 - **Teaches:** The travelling twin is younger (L4).
 - **Build:** 2D space-time diagram in 3D. Size M.
 - **Reuse:** orbit engine
 - **Care:** Only one twin turned round; say that is why it is not a contradiction.

---

### space-time.space — What is space? (L2, L4)
**Verdict:** ★★★ — curved space, triangles on a ball and a stretching universe are poor in 2D and easy to explore on a sphere.

1. **Name:** Near and far
 - **Kind:** SIM
 - **Shows:** A bottle at distances; apparent size.
 - **Child can:** Walk away; compare Sun and Moon size.
 - **Teaches:** Far things look smaller (L2).
 - **Build:** Perspective camera. Size S.
 - **Reuse:** light/optics engine
 - **Care:** Say size does not change.

2. **Name:** Mirror tunnel
 - **Kind:** SIM
 - **Shows:** Two parallel mirrors with a row of reflections.
 - **Child can:** Tilt a mirror; count images.
 - **Teaches:** A row of reflections is not infinite space (L2).
 - **Build:** Reflections. Size S.
 - **Reuse:** light/optics engine
 - **Care:** Images fade; that is the light, not space.

3. **Name:** Triangles on a ball
 - **Kind:** SIM
 - **Shows:** A flat plane, a sphere and a saddle; straight lines and triangles drawn on each.
 - **Child can:** Draw triangles; read angle sums; send two ants straight.
 - **Teaches:** Curvature changes geometry (L4).
 - **Build:** Geodesics on three surfaces. Size M.
 - **Reuse:** Earth globe
 - **Care:** The surfaces are 2D examples of a curved space; real space has three directions.

4. **Name:** Ant on a stretching band
 - **Kind:** SIM
 - **Shows:** A band stretches while an ant walks.
 - **Child can:** Change stretch rate; see real distance walked.
 - **Teaches:** Expansion (L4).
 - **Build:** 1D expansion. Size S.
 - **Reuse:** cosmos engine
 - **Care:** Say galaxies mostly are carried by space; not the same as moving through it.

5. **Name:** Heavy mass bends paths
 - **Kind:** SIM
 - **Shows:** A star and a planet; light and planet paths bend; optional grid.
 - **Child can:** Change mass; see orbit and starlight bending.
 - **Teaches:** Gravity as bent space and time (L4).
 - **Build:** Orbit with lensing. Size M.
 - **Reuse:** orbit engine; light/optics engine
 - **Care:** Do not use a rubber sheet that implies "down"; the screen says the sheet misleads.

---

### space-time.time — What is time? (L2, L4)
**Verdict:** ★★ — the light clock is a good scene; the rest is observation and talk.

1. **Name:** Light clock
 - **Kind:** SIM
 - **Shows:** A tick of light bouncing between mirrors, at rest and moving sideways.
 - **Child can:** Move the clock; see the longer path and slower tick.
 - **Teaches:** A moving clock ticks slower (L4).
 - **Build:** Light path geometry. Size M.
 - **Reuse:** light/optics engine
 - **Care:** Everyday speeds give tiny effects; say so.

2. **Name:** Earth day and year
 - **Kind:** SIM
 - **Shows:** Earth spinning and orbiting with a day and year counter; time zones.
 - **Child can:** Speed time; read IST.
 - **Teaches:** A day is one spin; a year is one trip round the Sun (L2).
 - **Build:** Earth with terminator. Size S.
 - **Reuse:** Earth globe; orbit engine
 - **Care:** Tilt and seasons are another lesson; avoid implying distance causes them.

---

### states.crystals — Crystals (L3, L5)
**Verdict:** ★★★ — a crystal's pattern of atoms and the slow growth of a first tiny crystal are far too small and slow to see.

1. **Name:** Grow a salt crystal
 - **Kind:** SIM
 - **Shows:** A dish of salty water with moving particles; as water leaves, particles stick to a seed in a repeating pattern and a cube grows.
 - **Child can:** Drying-speed slider (fast plate, slow glass); swap salt, sugar, phitkari to see cube, slanted block, double pyramid; tap "seed" to start a crystal.
 - **Teaches:** Slow growth makes a few big crystals, fast drying makes many tiny ones; each substance grows its own shape (L3 experiments Fast Plate or Slow Glass, Salt Sugar or Phitkari). L3: fair-test view with counts. L5: particles shown as the two ion kinds taking turns.
 - **Build:** Particle dynamics with sticking rule, three shape presets, crystal mesh growth. Size M.
 - **Reuse:** particle box; molecule viewer
 - **Care:** Real growth is far slower and more varied; say "a model". Shapes are the typical ones, not the only ones.

2. **Name:** Salt lattice and the crack
 - **Kind:** VIEW
 - **Shows:** A block of sodium and chlorine in a cube pattern, with one unit cell highlighted; a tap button cracks it along flat planes.
 - **Child can:** Turn and zoom; tap "unit cell"; hit the crystal and see square pieces; compare with a boiled sweet that breaks in curves.
 - **Teaches:** A repeating pattern gives flat faces and square corners (L3 Crack a Crystal; L5 lattice, cleavage). L3: pieces only. L5: atoms, unit cell, count in a row.
 - **Build:** Instanced spheres on a lattice, cleavage animation. Size M.
 - **Reuse:** molecule viewer
 - **Care:** Atoms are drawn apart so you can see them; in the real crystal they touch. Say so.

3. **Name:** Same atoms, two stacks
 - **Kind:** VIEW
 - **Shows:** Diamond and graphite side by side, and a crystal next to a glass with no pattern.
 - **Child can:** Switch between stackings; tap a layer to slide it (graphite slides, diamond locks); press "glass" to see random placing.
 - **Teaches:** The same atoms stacked differently make different materials; glass is a solid but not a crystal (L5, challenge Slide or lock).
 - **Build:** Two lattices plus a random packing. Size M.
 - **Reuse:** molecule viewer
 - **Care:** What glass really is remains an open question; say so on the screen.

4. **Name:** Light through a pattern
 - **Kind:** SIM
 - **Shows:** A torch shining through a regular mesh (cloth), making a pattern of spots on a wall; the mesh can be swapped for a lattice with X-rays.
 - **Child can:** Change spacing and wavelength; see spots move; try to guess the mesh from the spots.
 - **Teaches:** A wave through a regular pattern makes a pattern of spots, which is how scientists read atom patterns they cannot see (L5, experiment The Cloth and Torch Test).
 - **Build:** Diffraction from a grid, spot shader. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Credit Dorothy Hodgkin, Rosalind Franklin, Kathleen Lonsdale and G. N. Ramachandran by name on screen. Spots are a pattern to be worked out, not a picture.

---

### states.dissolving — Dissolving (L3, L4, L5)
**Verdict:** ★★★ — dissolved material vanishes from sight, so only a particle view shows where it went and why limits exist.

1. **Name:** What dissolving looks like
 - **Kind:** SIM
 - **Shows:** A glass of water particles; a sugar grain or salt crystal; water particles pull pieces off one by one and spread them.
 - **Child can:** Drop sugar or salt; warm or cool; stir; choose lump, grains or powder.
 - **Teaches:** Dissolved things are still there, spread out, still the same weight (L3 Hanger Balance, Lump Grains or Powder; L5 particle view). L3: simple pieces. L5: salt splits into ions, sugar stays whole.
 - **Build:** Particle dynamics with attraction, mass counter. Size M.
 - **Reuse:** particle box; molecule viewer
 - **Care:** Dissolving is not melting; label the difference. Particles are not to scale.

2. **Name:** The full glass
 - **Kind:** SIM
 - **Shows:** A glass that takes spoonfuls until no more dissolves; leftover grains settle.
 - **Child can:** Add spoons of salt, then sugar, in the same water; change water temperature.
 - **Teaches:** Each substance has its own limit; water full of salt still takes sugar (L3 The Full Glass Test).
 - **Build:** Saturation model with settle. Size S.
 - **Reuse:** particle box
 - **Care:** Limits shown are illustrative; say real amounts differ by substance and temperature.

3. **Name:** Like dissolves like
 - **Kind:** SIM
 - **Shows:** A tank with water and oil layers; drops of food colour, turmeric, chilli oil; a drop of soap.
 - **Child can:** Drop each colour and watch which layer it enters; add soap to see one end go to water and one to oil.
 - **Teaches:** Water and oil take different things; why curd eases chilli better than water; soap links both (L4 experiment Water or Oil).
 - **Build:** Two-phase fluid with particle hints, soap molecule. Size M.
 - **Reuse:** particle box; molecule viewer
 - **Care:** Model is simplified; say that almost nothing is completely insoluble.

4. **Name:** Where the fizz hides
 - **Kind:** SIM
 - **Shows:** A bottle of soda with gas particles in the liquid; cap on and cap off.
 - **Child can:** Open the cap; warm or cool the drink; shake.
 - **Teaches:** Gases dissolve under pressure and leave when pressure falls or the drink warms (L4 Fizz and Warmth).
 - **Build:** Bubble nucleation with pressure and temperature. Size M.
 - **Reuse:** particle box; fluid tank
 - **Care:** Gas is invisible inside the sealed bottle; the picture must say the dots are dissolved gas, not bubbles.

5. **Name:** Sieve and evaporate
 - **Kind:** SIM
 - **Shows:** A muddy salt solution passing through a cloth, filter, then a pan evaporating.
 - **Child can:** Choose a method and order for sand, salt, oil; see what is caught.
 - **Teaches:** Each way of separating uses one difference between the parts; a filter cannot catch dissolved salt (L5 The Sand and Salt Rescue).
 - **Build:** Size-based filter, evaporation, planning chain. Size M.
 - **Reuse:** particle box
 - **Care:** Chromatography and reverse osmosis are not covered; say so.

6. **Name:** The torch beam
 - **Kind:** SIM
 - **Shows:** A torch beam through a jar; particle size slider.
 - **Child can:** Switch between solution, colloid, suspension; wait to see settling.
 - **Teaches:** Three kinds of mixture are told apart by torch beam and settling (L4, L5).
 - **Build:** Light scattering by particle size. Size S.
 - **Reuse:** light/optics engine
 - **Care:** Scattering is simplified; a very fine suspension can look like a colloid.

---

### states.evaporation-and-condensation — Evaporation and condensation (L3, L4, L5)
**Verdict:** ★★★ — evaporation and dew are the result of countless invisible particles leaving and landing.

1. **Name:** Leave and land
 - **Kind:** SIM
 - **Shows:** A tumbler or wet cloth with surface water particles; fast ones fly off, some come back.
 - **Child can:** Add or remove a lid; change warmth, wind, surface area, air dampness; see leaving rate vs landing rate and the water level.
 - **Teaches:** Water leaves and lands at the same time; things dry only when more leave than land (L3 Closed Box Test; L5 Wide or Narrow). L3: simple arrows. L5: fastest particles at the surface escape.
 - **Build:** Surface-escape particle model with counters. Size M.
 - **Reuse:** particle box
 - **Care:** The white cloud above a kettle is tiny droplets, not vapour; label it.

2. **Name:** Why it cools
 - **Kind:** SIM
 - **Shows:** Water particles coloured by speed with an average-speed gauge; fast ones leave.
 - **Child can:** Turn evaporation on or off; compare an open tumbler with an oil-lidded one.
 - **Teaches:** Evaporation takes away the fastest particles, so the rest cool (L4 Drop Race; L5 The Oil Lid).
 - **Build:** Speed-coloured particles, temperature as average. Size M.
 - **Reuse:** particle box
 - **Care:** A single particle has no temperature; the gauge is an average.

3. **Name:** Dew point
 - **Kind:** SIM
 - **Shows:** A glass of cold water in a room; vapour particles in the air; fog forming on the glass.
 - **Child can:** Cool the glass, change room warmth and dampness; see relative humidity and dew point.
 - **Teaches:** Air carries only so much vapour, and more when warm (L4 Will It Mist).
 - **Build:** Humidity model. Size M.
 - **Reuse:** particle box
 - **Care:** Numbers are examples; say real rooms vary.

4. **Name:** The water cycle
 - **Kind:** WALK
 - **Shows:** Sea, sun, cloud, rain, river, with a particle zoom at each step.
 - **Child can:** Time slider; tap a step to zoom into particles; pick monsoon.
 - **Teaches:** The water cycle explained with particles (L5).
 - **Build:** Landscape with cloud and rain systems. Size M.
 - **Reuse:** Earth globe; particle box
 - **Care:** Water vapour is invisible; clouds are droplets. Use an Indian coast and monsoon example.

5. **Name:** Fridge loop
 - **Kind:** VIEW
 - **Shows:** A fridge pipe loop with liquid evaporating inside (cold) and condensing at the back (warm).
 - **Child can:** Follow a drop around; toggle heat arrows.
 - **Teaches:** Evaporation takes heat in and condensation gives it out; how fridges and AC move heat (L4).
 - **Build:** Closed loop, heat arrows. Size M.
 - **Reuse:** particle box
 - **Care:** It moves heat; it does not make cold from nothing; the scene says it needs power.

---

### states.expanding-when-hot — Expanding with heat (L3, L4, L5)
**Verdict:** ★★★ — expansion is too small to see in real life, so the scene exaggerates it and shows the cause.

1. **Name:** Jiggle and room
 - **Kind:** SIM
 - **Shows:** A block of particles on springs; heating makes them jiggle harder and sit further apart.
 - **Child can:** Heat and cool slider; solid, liquid, gas switch; compare growth.
 - **Teaches:** Particles do not get bigger; they need more room (L3, L4 activity Shake the seeds). Gases grow most.
 - **Build:** Spring lattice, gas box, size gauge. Size M.
 - **Reuse:** particle box
 - **Care:** Growth is exaggerated; screen says "not to scale".

2. **Name:** Rail, bridge and wire
 - **Kind:** SIM
 - **Shows:** A railway rail, a bridge deck and a hanging wire on a day-night temperature slider.
 - **Child can:** Slide temperature; add or remove expansion gaps; see buckling or sag; steel number gives mm change.
 - **Teaches:** Things grow with length and temperature; engineers leave room (L3 Gap hunt, L4 numbers). L4 shows 12 millionths per degree.
 - **Build:** Linear growth, buckle animation. Size S.
 - **Reuse:** mechanics engine
 - **Care:** Exaggerated; real growth is mm to cm.

3. **Name:** Bimetal and the stuck lid
 - **Kind:** SIM
 - **Shows:** A strip of two metals that bends when heated; a steel lid on a glass jar.
 - **Child can:** Heat the strip and see it bend; run hot water on the lid.
 - **Teaches:** Different materials expand by different amounts (L3 The Stuck Lid, L4 thermostat).
 - **Build:** Differential strain bend. Size S.
 - **Reuse:** mechanics engine
 - **Care:** Hot water needs a grown-up; banner on screen.

4. **Name:** Make a thermometer
 - **Kind:** SIM
 - **Shows:** A bulb and narrow tube with liquid; fixed marks at ice and boiling; test mixture.
 - **Child can:** Choose water, alcohol or mercury; warm or cool; place the halfway mark; see water's odd behaviour below 4 °C.
 - **Teaches:** Thermometer scale needs fixed points and even steps; liquids disagree between points (L5 The Halfway Test; also L3 Straw Thermometer).
 - **Build:** Liquid column, density curves. Size M.
 - **Reuse:** fluid tank
 - **Care:** Mercury is toxic; say so. Water curve shown is real data, not a straight line.

5. **Name:** Heated air in a bottle
 - **Kind:** SIM
 - **Shows:** A bottle with a balloon on top; a hot or cold bowl.
 - **Child can:** Move the bottle between bowls; watch the balloon rise and fall.
 - **Teaches:** Gases take more room when hot; no air was added (L3 experiment).
 - **Build:** Gas volume change. Size S.
 - **Reuse:** particle box
 - **Care:** Warm air in an open balloon is not pressure alone; keep the model simple.

---

### states.floating-and-sinking — Floating and sinking (L2, L4, L5)
**Verdict:** ★★★ — upthrust and displaced water cannot be seen but can be felt through a model of water pushing back.

1. **Name:** Bucket test
 - **Kind:** SIM
 - **Shows:** A bucket of water and kitchen things (rolling pin, coin, orange, peeled orange, rice sack).
 - **Child can:** Guess first; drop; push down and feel the push back as a force arrow.
 - **Teaches:** Weight alone does not decide; water pushes up; air inside helps (L2 The Bucket Test, Orange Test).
 - **Build:** Buoyancy rigid bodies, force arrow. Size M.
 - **Reuse:** fluid tank
 - **Care:** Skin of water can hold a light thing; mark that case separately.

2. **Name:** Boat, load and load line
 - **Kind:** SIM
 - **Shows:** A foil boat or cargo hull in water with the displaced water shown as a ghost.
 - **Child can:** Reshape the hull; add coins; switch fresh and salt water; read the water line.
 - **Teaches:** A floating thing pushes aside water as heavy as itself; a hollow shape floats (L4 Foil Boats, L5 Plimsoll line). L5 shows density numbers.
 - **Build:** Hull volume, displacement and water line. Size M.
 - **Reuse:** fluid tank
 - **Care:** Label the ghost water as a picture of what was pushed aside.

3. **Name:** Density tower
 - **Kind:** SIM
 - **Shows:** A glass with honey, water, oil in layers; items dropped.
 - **Child can:** Pour liquids; drop items; see where each stops.
 - **Teaches:** Liquids float on denser liquids; ice floats on its own water (L4, L5).
 - **Build:** Layered fluid and bodies. Size S.
 - **Reuse:** fluid tank
 - **Care:** none.

4. **Name:** Straw hydrometer
 - **Kind:** SIM
 - **Shows:** A weighted straw standing in water; salt added; a scale.
 - **Child can:** Add salt; read height; compare with milk.
 - **Teaches:** Salty water is denser; a float reads density (L5 The Straw Hydrometer).
 - **Build:** Float with scale. Size S.
 - **Reuse:** fluid tank
 - **Care:** A lactometer reading can mislead, as the lesson says; keep one-number caution.

5. **Name:** Diver and submarine
 - **Kind:** SIM
 - **Shows:** A bottle diver, a submarine with tanks, a fish with a swim bladder.
 - **Child can:** Squeeze the bottle; flood or empty tanks; watch rise or sink.
 - **Teaches:** Changing density makes things rise or sink (L4 Bottle Diver, L5).
 - **Build:** Compressible air volume. Size M.
 - **Reuse:** fluid tank
 - **Care:** none.

---

### states.gas-laws — Squeezing and heating gases (L5)
**Verdict:** ★★★ — gas pressure is particles hitting walls; a counter of hits per second makes it real.

1. **Name:** Syringe push
 - **Kind:** SIM
 - **Shows:** A blocked syringe with particles, a scale reading the push.
 - **Child can:** Push the plunger; change temperature; fast or slow squeeze.
 - **Teaches:** Pressure times volume stays the same; very fast squeezing heats (L5 Squeeze and Scale).
 - **Build:** Piston with particle hits and a pressure gauge. Size M.
 - **Reuse:** particle box
 - **Care:** Say it holds for the same amount of gas at the same temperature.

2. **Name:** Heat a sealed box or a free balloon
 - **Kind:** SIM
 - **Shows:** A rigid box and a balloon heated.
 - **Child can:** Heat in kelvin; switch container type; see push or size rise.
 - **Teaches:** Heated gas pushes harder if blocked, takes room if free (L5 The Slide in the Straw).
 - **Build:** Mode of the same engine. Size S.
 - **Reuse:** particle box
 - **Care:** Banner: never heat a closed container.

3. **Name:** Dalton's hundred
 - **Kind:** SIM
 - **Shows:** A box with air particles in several colours.
 - **Child can:** Hide each gas; change shares.
 - **Teaches:** Each gas pushes by its own share (L5).
 - **Build:** Coloured particles. Size S.
 - **Reuse:** particle box
 - **Care:** none.

---

### states.liquids-up-close — Liquids up close (L3, L4, L5)
**Verdict:** ★★★ — pressure inside water, the skin on water and slow flow cannot be seen in a flat picture.

1. **Name:** Syrup race
 - **Kind:** SIM
 - **Shows:** Water, oil, honey, ketchup on a slope with timers; a particle zoom.
 - **Child can:** Warm or cool; stir ketchup; race.
 - **Teaches:** Viscosity; warm liquids flow more easily (L3, L5).
 - **Build:** Viscous flow. Size M.
 - **Reuse:** particle box
 - **Care:** Gases do the opposite when heated; say so at L5.

2. **Name:** Water's skin
 - **Kind:** SIM
 - **Shows:** A pond surface with a water strider, close-up of molecules at the surface.
 - **Child can:** Add soap; move the strider; count drops on a coin.
 - **Teaches:** Surface tension holds a living insect (L3, L5).
 - **Build:** Surface model with dimples. Size M.
 - **Reuse:** particle box
 - **Care:** The strider is a living being; call her "she/they", never "it".

3. **Name:** Three jets and the dam
 - **Kind:** SIM
 - **Shows:** A bottle or dam wall with holes at three heights; pressure arrows.
 - **Child can:** Open holes; change depth; change shape and width of the tank.
 - **Teaches:** Pressure grows with depth only (L4 Three Jets, Draw the Push).
 - **Build:** Jet paths from depth. Size M.
 - **Reuse:** fluid tank
 - **Care:** Depth only, not amount; say so.

4. **Name:** Joined vessels and hydraulic arm
 - **Kind:** SIM
 - **Shows:** Linked tanks with water; a syringe-driven arm.
 - **Child can:** Raise a tank; push a piston; see levels settle.
 - **Teaches:** Water finds its level; a push goes everywhere in trapped liquid (L4 Same Level, Syringe Arm).
 - **Build:** Connected volumes, hydraulic piston. Size M.
 - **Reuse:** fluid tank
 - **Care:** none.

5. **Name:** Round drops and bubbles
 - **Kind:** SIM
 - **Shows:** A drop on different surfaces; a foam of bubbles meeting at 120°.
 - **Child can:** Change drop size, surface type, soap; join bubbles and read angles.
 - **Teaches:** Surface tension makes drops round; three films meet at 120° (L5).
 - **Build:** Surface-energy simulation, angle readout. Size L.
 - **Reuse:** particle box
 - **Care:** Gravity flattens big puddles; say a raindrop is not tear-shaped.

---

### states.melting-and-solidifying — Melting and solidifying (L2, L4)
**Verdict:** ★★ — the flat-line plateau and salt on ice are clearer with a particle view and a live graph.

1. **Name:** Melt it and watch the plateau
 - **Kind:** SIM
 - **Shows:** A solid lattice of particles with a temperature graph.
 - **Child can:** Heat slowly; see shaking grow, the lattice break, and the flat line; choose ice, wax, ghee, coconut oil.
 - **Teaches:** Melting point differs by substance; heat goes in without raising temperature (L2 race; L4 The Flat Line).
 - **Build:** Lattice with energy input, graph. Size M.
 - **Reuse:** particle box
 - **Care:** Mixtures like ghee soften over a range; say so.

2. **Name:** Salt and ice
 - **Kind:** SIM
 - **Shows:** Ice and brine particles; salt sprinkled in.
 - **Child can:** Add salt or sugar; see temperature fall.
 - **Teaches:** Salt melts ice and makes it colder (L4 Salt Test).
 - **Build:** Equilibrium of freezing and melting rates. Size M.
 - **Reuse:** particle box
 - **Care:** Some details are still taught in simple form; say so.

---

### states.particles — Particles (L3, L4, L5)
**Verdict:** ★★★ — the particle picture is the basic model for all of states of matter, and it is invisible.

1. **Name:** Three crowds
 - **Kind:** SIM
 - **Shows:** A box with particles as solid, liquid, gas.
 - **Child can:** Heat and cool; switch; squeeze.
 - **Teaches:** How particles are arranged and move in each state (L4 Rice Tray Crowds).
 - **Build:** Particle box with three regimes. Size M.
 - **Reuse:** particle box
 - **Care:** It is a model; say it is useful and always a little wrong.

2. **Name:** Colour spreads by itself
 - **Kind:** SIM
 - **Shows:** A drop of colour in still water.
 - **Child can:** Cold, room, warm; add stirring.
 - **Teaches:** Diffusion needs no stirring and is quicker when warm (L5 The Still Water Race).
 - **Build:** Diffusion with colour field. Size M.
 - **Reuse:** particle box
 - **Care:** Diffusion over big distances is very slow; say so.

3. **Name:** Pollen jiggle
 - **Kind:** SIM
 - **Shows:** A big grain buffeted by many invisible small particles.
 - **Child can:** Heat; change grain size.
 - **Teaches:** Brownian motion is evidence of moving particles (L5).
 - **Build:** Random-hit model. Size M.
 - **Reuse:** particle box
 - **Care:** Credit Brown and Einstein by name; the small particles are shown faintly.

4. **Name:** Squeeze test
 - **Kind:** SIM
 - **Shows:** Syringes of air, water, mixed bubbles.
 - **Child can:** Push each.
 - **Teaches:** Air squashes because of gaps (L4).
 - **Build:** Compare gap size. Size S.
 - **Reuse:** particle box
 - **Care:** none.

5. **Name:** Zoom into a drop
 - **Kind:** VIEW
 - **Shows:** A drop to a molecule and an atom.
 - **Child can:** Zoom with a slider.
 - **Teaches:** How many particles in a drop (L4).
 - **Build:** Power-of-ten zoom. Size M.
 - **Reuse:** scale ladder
 - **Care:** Mostly empty is a model; say "not to scale".

---

### states.phase-maps — Phase maps (L5)
**Verdict:** ★★★ — a temperature-pressure map becomes clear when the child moves a pin and sees the state change.

1. **Name:** Map and pin
 - **Kind:** SIM
 - **Shows:** A map with temperature across and pressure up; a pin; a live box of water particles showing the state.
 - **Child can:** Drag the pin; jump to Chennai, Leh, Everest, a pressure cooker; mark triple point, critical point, dry ice.
 - **Teaches:** State depends on heat and pressure; boiling point changes with place (L5 Draw the Map).
 - **Build:** Phase-diagram chart linked to a particle box. Size M.
 - **Reuse:** particle box
 - **Care:** Water's real diagram is not to scale at the sea-level edge; say it is drawn for reading.

2. **Name:** Cold boil
 - **Kind:** SIM
 - **Shows:** A syringe of cold water; plunger pulled.
 - **Child can:** Pull the plunger; watch bubbles form.
 - **Teaches:** Boiling happens when water's own push matches the push on it (L5 The Cold Boil Test).
 - **Build:** Vapour pressure curve. Size S.
 - **Reuse:** particle box
 - **Care:** The water is not hot; say it is still cold to the touch.

---

### states.plasma — Plasma (L4, L5)
**Verdict:** ★★★ — plasma, charges, magnetic fields and aurora cannot be touched or seen directly.

1. **Name:** Gas to plasma ladder
 - **Kind:** SIM
 - **Shows:** A box of atoms; heating knocks electrons off.
 - **Child can:** Heat or add electric push; see the ionised share grow gradually; tap an atom to knock out an electron.
 - **Teaches:** Plasma is a gas of ions and free electrons (L4 Build an atom then knock an electron out; L5 Saha's idea of heat and pressure).
 - **Build:** Atom shells, ionisation probability. Size M.
 - **Reuse:** particle box; molecule viewer
 - **Care:** No sharp line between gas and plasma; screen says so.

2. **Name:** Lamp spectra
 - **Kind:** SIM
 - **Shows:** A CD splitting light from lamps; stripes for glowing gases vs a smooth rainbow for a hot solid.
 - **Child can:** Pick lamp; match mystery stars to their lines.
 - **Teaches:** Light shows what a star is made of (L4 CD Rainbow Test, Spectrum detective).
 - **Build:** Spectral line shader. Size M.
 - **Reuse:** light/optics engine
 - **Care:** Credit Meghnad Saha and Cecilia Payne on screen.

3. **Name:** Charge in a magnetic field
 - **Kind:** SIM
 - **Shows:** A charged particle spiralling along a field line.
 - **Child can:** Change field strength, charge sign, speed.
 - **Teaches:** Charged particles circle field lines and slide along them (L5 Wind a Charge).
 - **Build:** Lorentz force integrator. Size M.
 - **Reuse:** wave/field engine
 - **Care:** none.

4. **Name:** Solar wind, Earth and the aurora
 - **Kind:** SIM
 - **Shows:** The Sun's wind streaming past Earth's magnetic bubble; particles guided to a ring round the poles.
 - **Child can:** Change wind strength; see the ring grow; see why Ladakh sees only tops of the lights.
 - **Teaches:** The Sun's atmosphere reaches Earth; the field steers wind; aurora ring (L4 A Stream Past a Stone; L5 Oval on an Orange). Also serves sky.the-sun L4.
 - **Build:** Field lines, particle streams on the Earth globe. Size L.
 - **Reuse:** Earth globe; star viewer
 - **Care:** Not to scale; screen says so. Aurora from India is rare.

5. **Name:** Magnetic bottle
 - **Kind:** VIEW
 - **Shows:** A ring-shaped fusion machine with plasma held by magnets.
 - **Child can:** Turn; hide the field and watch the plasma leak.
 - **Teaches:** Fusion needs heat, density and time held together (L5).
 - **Build:** Torus with field lines. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Fusion power is not yet working; say so.

---

### states.properties-of-water — Properties of water (L5)
**Verdict:** ★★★ — the molecule's two sides and the open ice pattern explain strange behaviours.

1. **Name:** Water molecule
 - **Kind:** VIEW
 - **Shows:** One molecule with a slightly positive and negative side, and neighbours clinging.
 - **Child can:** Turn; pull two apart; see the bond.
 - **Teaches:** Why water clings and boils late (L5).
 - **Build:** Molecule with charge colouring. Size S.
 - **Reuse:** molecule viewer
 - **Care:** Charges are partial; say so.

2. **Name:** Freeze and swell
 - **Kind:** SIM
 - **Shows:** Liquid water particles locking into open six-sided rings as temperature falls.
 - **Child can:** Cool slowly; compare with coconut oil; see 9 per cent growth.
 - **Teaches:** Ice floats because it is open (L5 Freezing Line Test).
 - **Build:** Ring-forming lattice. Size M.
 - **Reuse:** molecule viewer; particle box
 - **Care:** Very clean water can stay liquid below zero; say so.

3. **Name:** Lake in winter
 - **Kind:** SIM
 - **Shows:** A lake cross-section with temperature layers.
 - **Child can:** Cool the air; watch 4 °C water sink and ice form on top.
 - **Teaches:** Lakes freeze from the top, fish live below (L5).
 - **Build:** Density layers. Size M.
 - **Reuse:** fluid tank
 - **Care:** none.

---

### states.solids-liquids-gases — Solids, liquids and gases (L2, L4, L5)
**Verdict:** ★★ — grains that behave like liquids and the way a gas fills a jar need motion to see.

1. **Name:** One tumbler, three shapes
 - **Kind:** SIM
 - **Shows:** Water poured into a tall thin, short wide and round vessel with volume cubes.
 - **Child can:** Pour; show cubes.
 - **Teaches:** Same amount of water in a new shape (L2).
 - **Build:** Volume conservation. Size S.
 - **Reuse:** fluid tank
 - **Care:** Thin bottle looks like more; screen shows equal volume bars.

2. **Name:** Heap and tilt
 - **Kind:** SIM
 - **Shows:** A tray of rice grains, water beside.
 - **Child can:** Tilt; heap; add water; shake with a marble.
 - **Teaches:** Grains pour but are solid; angle of repose (L4 Tilt and Heap Test).
 - **Build:** Grain physics. Size L.
 - **Reuse:** particle box; mechanics engine
 - **Care:** Say grains behave like each state in different conditions.

3. **Name:** Gas fills the jar
 - **Kind:** SIM
 - **Shows:** Smoke in two jars; air poured upward.
 - **Child can:** Remove the divider; weigh balloons.
 - **Teaches:** A gas fills its space and has mass (L5).
 - **Build:** Gas spread. Size S.
 - **Reuse:** particle box
 - **Care:** none.

---

### states.strange-states — Strange states of matter (L5)
**Verdict:** ★★ — order from crowding and the liquid crystal pixel are good; others are very advanced.

1. **Name:** Crowded rods
 - **Kind:** SIM
 - **Shows:** Sticks in a tray shaken.
 - **Child can:** Add sticks.
 - **Teaches:** Order can come from crowding (L5 Crowded Sticks Test).
 - **Build:** Rod dynamics. Size M.
 - **Reuse:** particle box
 - **Care:** none.

2. **Name:** Liquid crystal pixel
 - **Kind:** SIM
 - **Shows:** A cell between two filters.
 - **Child can:** Turn the voltage.
 - **Teaches:** How a screen makes dark patches.
 - **Build:** Polarisation. Size M.
 - **Reuse:** light/optics engine
 - **Care:** Mention a liquid crystal was found in Bengaluru in 1977.

3. **Name:** Supercooled seed
 - **Kind:** SIM
 - **Shows:** Water below zero; a seed.
 - **Child can:** Drop a seed.
 - **Teaches:** Freezing needs a start.
 - **Build:** Freeze front. Size S.
 - **Reuse:** particle box
 - **Care:** none.

4. **Name:** Cold atoms become one wave
 - **Kind:** WALK
 - **Shows:** Atoms as small waves that overlap and merge.
 - **Child can:** Cool slider.
 - **Teaches:** A Bose-Einstein condensate (L5).
 - **Build:** Wave packets. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Credit Satyendra Nath Bose; picture is a model.

---

### story-of-universe.big-bang — The Big Bang (L4, L5)
**Verdict:** ★★★ — "space itself stretches, with no centre" and the age sum are very hard to picture on paper and easy to feel when the child stretches a model.

1. **Name:** Stretching band, balloon and grid
 - **Kind:** SIM
 - **Shows:** A marked rubber band, a balloon with dots, and a 3D grid of galaxies, all stretching.
 - **Child can:** Stretch with a slider; pick any mark as "home" and see all others move away from it; read each mark's distance and speed; run time backwards to find when all marks were together.
 - **Teaches:** Distance divided by speed gives the same age for every mark; no centre (L4 Stretching Band Clock). L4: band and numbers. L5: switch between "galaxies move through space" and "space stretches" views.
 - **Build:** Scale-factor expansion in 1D, 2D surface and 3D grid. Size M.
 - **Reuse:** cosmos engine
 - **Care:** It was not an explosion at one place in space; the screen says space itself grew, and the balloon is a 2D picture of a 3D space.

2. **Name:** 1,380 crore years timeline
 - **Kind:** WALK
 - **Shows:** A log-time strip from the first minutes (hydrogen, helium), the glowing fog clearing at 3,80,000 years, first stars, the Earth, now.
 - **Child can:** Scrub time; tap a stage for what happened; toggle the people who found each clue.
 - **Teaches:** Order of events and the evidence for each (L4 project A Tape of 1,380 Crore Years; L5 evidence).
 - **Build:** Staged scenes with a log scale slider. Size M.
 - **Reuse:** cosmos engine
 - **Care:** The very first instant is not known; mark it "nobody knows".

3. **Name:** Red shift and the Hubble graph
 - **Kind:** SIM
 - **Shows:** Galaxy barcodes with dark lines shifted toward red; a graph of distance against shift.
 - **Child can:** Pick a galaxy; read its shift; add its point; draw the line; swap the old wrong distance scale for the corrected one and see the age change.
 - **Teaches:** Farther galaxies have more red shift; how a wrong ruler made the universe seem younger than the Earth (L5).
 - **Build:** Spectrum shader, plotting, ladder toggle. Size M.
 - **Reuse:** light/optics engine; cosmos engine
 - **Care:** Credit Lemaître, Leavitt and Payne on screen. Mention that space stretching and motion through space are two pictures.

4. **Name:** Oldest light sky
 - **Kind:** VIEW
 - **Shows:** An all-sky sphere of the oldest light with faint warm and cool patches; a size-of-spots panel.
 - **Child can:** Turn the sky; turn up contrast; see the part-in-a-lakh scale bar.
 - **Teaches:** The leftover glow is smooth with tiny ripples that grew into galaxies (L4, L5).
 - **Build:** Sphere texture from a procedural map. Size M.
 - **Reuse:** cosmos engine
 - **Care:** Colours are false and the ripples are hugely exaggerated; say so.

---

### story-of-universe.black-holes — Black holes (L3, L5)
**Verdict:** ★★★ — gravity, escape and the black hole photograph are best met by changing mass and speed.

1. **Name:** Can it escape?
 - **Kind:** SIM
 - **Shows:** A ball thrown up from a small moon, the Earth, a heavy star and a black hole, with a path trace.
 - **Child can:** Slide launch speed; choose the world; see the ball come back, go on for ever, or never leave.
 - **Teaches:** Escape speed; why light cannot leave a black hole (L3 game Can It Escape?).
 - **Build:** Radial trajectory, simple labels. Size S.
 - **Reuse:** orbit engine
 - **Care:** A real escape needs no engine firing; the throw is a model. Do not call it "sucking".

2. **Name:** Swap the Sun
 - **Kind:** SIM
 - **Shows:** The solar system with the Sun replaced by a black hole of the same mass, squeezable.
 - **Child can:** Squeeze the Sun to a tiny ball; watch Earth's orbit stay the same; bring a spaceship in close.
 - **Teaches:** From far away the pull is the same, so a black hole does not suck things in (L3 activity Swap the Sun).
 - **Build:** Orbit with collapsing sphere. Size S.
 - **Reuse:** orbit engine
 - **Care:** The Sun cannot become a black hole (too light); say so.

3. **Name:** Three endings of a star
 - **Kind:** SIM
 - **Shows:** A dying star core with a mass dial and a result strip: white dwarf, neutron star, black hole.
 - **Child can:** Set core mass; watch what holds the star up; cross the 1.4 Sun line.
 - **Teaches:** Chandrasekhar's limit; what decides the ending (L5 game Three Ends).
 - **Build:** Chart-linked animation. Size M.
 - **Reuse:** star viewer
 - **Care:** Credit Chandrasekhar and the two others left off the story, and mention Eddington's rejection. The rule is not neat; say so.

4. **Name:** Light near a black hole
 - **Kind:** SIM
 - **Shows:** Rays bending past a black hole; a dark shadow and a bright ring of hot gas.
 - **Child can:** Move the viewer; change the black hole's mass; scale the horizon with a city map (3 km per Sun).
 - **Teaches:** Why the photograph shows a shadow and a ring; horizon size from mass (L5 Horizon Rings on Your City Map).
 - **Build:** Ray bending shader, map overlay. Size L.
 - **Reuse:** light/optics engine; orbit engine
 - **Care:** The photograph was made from eight telescopes' data; the scene is a model, and says so.

5. **Name:** Find the unseen partner
 - **Kind:** SIM
 - **Shows:** A star swinging round an unseen centre.
 - **Child can:** Change the hidden mass; watch the wobble speed; try to guess the hidden mass.
 - **Teaches:** How we find what we cannot see (L3 The Hidden Partner; L5 first black hole).
 - **Build:** Binary orbit with the second body hidden. Size M.
 - **Reuse:** orbit engine
 - **Care:** none.

---

### story-of-universe.dark-matter-and-energy — Dark matter and dark energy (L5)
**Verdict:** ★★★ — weighing what cannot be seen is the lesson; a spin sim and a see-saw make it concrete.

1. **Name:** Why the galaxy's edge does not slow
 - **Kind:** SIM
 - **Shows:** A spiral galaxy with stars on orbits and a speed-against-distance graph; beside it, the planets of the solar system.
 - **Child can:** Switch on a hidden halo; slide its mass; compare with planets slowing with distance.
 - **Teaches:** Flat speeds mean unseen matter or a different law (L5, Rubin and Ford).
 - **Build:** N-body orbits with an extra mass, graph. Size M.
 - **Reuse:** orbit engine
 - **Care:** The halo is a guess for an unknown thing; the screen says "what it is, nobody knows" and mentions the rival idea of a changed law of gravity.

2. **Name:** Hidden coins see-saw
 - **Kind:** SIM
 - **Shows:** A see-saw with a board hiding coins.
 - **Child can:** Slide a known weight until it balances; read the hidden amount.
 - **Teaches:** Work out a hidden amount from its effect (L5 experiment).
 - **Build:** Lever with torque. Size S.
 - **Reuse:** mechanics engine
 - **Care:** none.

3. **Name:** Lensing weighs a cluster
 - **Kind:** SIM
 - **Shows:** A distant galaxy's light bent into arcs by a cluster; mass and gas shown separately for the Bullet Cluster.
 - **Child can:** Add mass; see arcs change; toggle visible gas against measured mass.
 - **Teaches:** Gravity bends light, a second way to weigh things (L5, experiment Bending what you see).
 - **Build:** Lens ray tracing, two overlaid maps. Size L.
 - **Reuse:** light/optics engine
 - **Care:** Credit Zwicky and Rubin. Say which parts are measured and which are not known.

---

### story-of-universe.fate-of-universe — How the universe might end (L5)
**Verdict:** ★★ — a growth-curve sim helps, but the lesson is mostly about evidence and honest doubt.

1. **Name:** Three futures from one table
 - **Kind:** SIM
 - **Shows:** A box of galaxies drifting apart; a graph of size against time for three endings.
 - **Child can:** Slide the strength of dark energy (steady, growing, fading); see thinning, tearing or collapse; mark which things are held by gravity and stay together.
 - **Teaches:** Three endings; the single question that decides (L5 Three Futures From One Table).
 - **Build:** Scale-factor curves, galaxy groups bound by gravity. Size M.
 - **Reuse:** cosmos engine
 - **Care:** All three are ideas, tens of thousands of millions of years away; label each "idea, not known". Nothing is destroyed in the thinning.

2. **Name:** The Sun's later life
 - **Kind:** WALK
 - **Shows:** The Sun swelling into a red giant and ending as a white dwarf; the Earth in the picture.
 - **Child can:** Time slider across about 5 thousand million years.
 - **Teaches:** The Sun ends long before the universe does (L5).
 - **Build:** Star growth animation. Size M.
 - **Reuse:** star viewer
 - **Care:** Sizes not to scale; what happens to the Earth is uncertain; say so.

---

### story-of-universe.galaxies-and-big-bang — Galaxies and the Big Bang (L3, L5)
**Verdict:** ★★★ — a galaxy looks different from different angles, and the distance ladder needs moving geometry.

1. **Name:** Tilt the spiral
 - **Kind:** VIEW
 - **Shows:** A spiral galaxy that can be tilted face-on to edge-on; chips for barred, elliptical, irregular.
 - **Child can:** Tilt; swap type; tap for a Galaxy Zoo style quiz.
 - **Teaches:** One galaxy can look like different shapes; the named shapes (L3).
 - **Build:** Instanced star disc. Size M.
 - **Reuse:** cosmos engine
 - **Care:** The shape chart is not a life story; say so at L5.

2. **Name:** Parallax
 - **Kind:** SIM
 - **Shows:** The Earth on its orbit; a near star shifting against far ones in January and July.
 - **Child can:** Move the Earth; change star distance; read the angle.
 - **Teaches:** Rung two of the distance ladder (L5).
 - **Build:** Two views from orbit points. Size M.
 - **Reuse:** orbit engine
 - **Care:** The shift is hugely exaggerated; say so.

3. **Name:** Leavitt's rule
 - **Kind:** SIM
 - **Shows:** Pulsing stars with a brightness curve; a graph of pulse time against true brightness.
 - **Child can:** Choose a star; read its pulse; compare apparent with true brightness to get distance.
 - **Teaches:** A slow pulse means a bright star, so brightness gives distance (L5 Leavitt's Rule on Squared Paper).
 - **Build:** Pulsation animation, graph. Size M.
 - **Reuse:** star viewer
 - **Care:** Credit Henrietta Leavitt and the women computers.

4. **Name:** Looking back
 - **Kind:** WALK
 - **Shows:** A galaxy as it was when light left it, with a time slider.
 - **Child can:** Slide distance; see the age of the light.
 - **Teaches:** Far looks back in time (L3 Old Light).
 - **Build:** Light-travel timeline. Size S.
 - **Reuse:** cosmos engine
 - **Care:** The galaxy has changed since; say so.

(L3's Bindi Balloon is big-bang #1 in balloon mode; not counted twice.)

---

### story-of-universe.galaxies — Galaxies (L3, L5)
**Verdict:** ★★★ — nobody has seen our galaxy from outside; flythroughs give a sense of the view from inside and of the web.

1. **Name:** Milky Way from the inside
 - **Kind:** SIM
 - **Shows:** A disc of stars seen from the Sun's place; the sky with a pale band.
 - **Child can:** Look around; tilt to see the band across the sky; lift above the disc.
 - **Teaches:** Why the Milky Way is a band: we sit inside the disc (L3).
 - **Build:** Star field and dust shader. Size M.
 - **Reuse:** cosmos engine
 - **Care:** The picture is built from maps; nobody has photographed it from outside.

2. **Name:** Our galaxy from outside
 - **Kind:** VIEW
 - **Shows:** Top and side views with the Sun marked; direction to the centre (Jyeshtha, Mula).
 - **Child can:** Turn; step the Sun round once in about 25 crore years; coin scale.
 - **Teaches:** Where we are and how large the galaxy is (L3, If the Solar System Were a Coin).
 - **Build:** Disc model with markers. Size M.
 - **Reuse:** cosmos engine
 - **Care:** Model, not a photograph.

3. **Name:** One engine, four names
 - **Kind:** SIM
 - **Shows:** A bright centre with a torus and jets seen from changing angles.
 - **Child can:** Tilt the whole thing; see quasar, Seyfert, blazar, radio galaxy.
 - **Teaches:** One engine viewed from different sides (L5 One Engine, Four Names).
 - **Build:** Disc, torus, jet shader. Size M.
 - **Reuse:** cosmos engine
 - **Care:** This is one view among others; say it is a simplification.

4. **Name:** Cosmic web flight
 - **Kind:** VIEW
 - **Shows:** Filaments, walls and voids.
 - **Child can:** Fly; show groups, clusters, Laniakea.
 - **Teaches:** Galaxies sit in a web (L5).
 - **Build:** Point cloud. Size L.
 - **Reuse:** cosmos engine
 - **Care:** Where Laniakea ends is disputed; show the border as an idea.

---

### the-very-small.antimatter-guided — Antimatter, step by step (L5)
**Verdict:** ★★ — Same lesson as the-very-small.antimatter (summary, outcomes and concepts match); the same scenes serve both and are listed once, under the-very-small.antimatter.

---

### the-very-small.antimatter — Antimatter (L5)
**Verdict:** ★★ — pair meeting, tracks and the PET scan help; the rest is words and numbers.

1. **Name:** Twin meets twin
 - **Kind:** SIM
 - **Shows:** An electron and positron approach, vanish in a flash; the reverse: light turns into a pair.
 - **Child can:** Fire a pair at each other; send a light packet of rising energy; check the charge total.
 - **Teaches:** Annihilation and pair creation; charge stays the same (L5).
 - **Build:** Event animation with counters. Size M.
 - **Reuse:** particle box
 - **Care:** Say mass becomes light; no extra "magic energy".

2. **Name:** Track that curved the wrong way
 - **Kind:** SIM
 - **Shows:** A cloud chamber with tracks bending in a magnetic field.
 - **Child can:** Reverse the field; pick electrons and positrons; see them curve opposite ways.
 - **Teaches:** How Anderson found the positron in 1932 (L5).
 - **Build:** Curved tracks. Size M.
 - **Reuse:** wave/field engine
 - **Care:** Credit Dirac and Anderson.

3. **Name:** Scan detective
 - **Kind:** SIM
 - **Shows:** A body with busy cells; pairs of lines from opposite gamma rays.
 - **Child can:** Tap clicks; the lines cross at the busy spot.
 - **Teaches:** A PET scan uses positrons to find busy cells (L5).
 - **Build:** Line intersections on a body model. Size M.
 - **Reuse:** body viewer
 - **Care:** Safe medical use only; keep it as an explanation, not a diagnosis.

4. **Name:** The one left over
 - **Kind:** SIM
 - **Shows:** Two colours of beans paired and cancelled.
 - **Child can:** Run pairing; start with one extra.
 - **Teaches:** A tiny leftover is all the matter there is today (L5).
 - **Build:** Pairing animation. Size S.
 - **Reuse:** particle box
 - **Care:** Why there was a leftover is unknown; say so.

---

### the-very-small.atoms — Atoms (L3, L5)
**Verdict:** ★★★ — atoms cannot be seen; scale, scattering and clouds are best learned by interacting.

1. **Name:** Size ladder
 - **Kind:** VIEW
 - **Shows:** A zoom from a sheet of paper to an atom, with a size label each step.
 - **Child can:** Zoom with a slider; cut paper in half repeatedly.
 - **Teaches:** How small an atom is (L3).
 - **Build:** Power-of-ten zoom. Size M.
 - **Reuse:** scale ladder
 - **Care:** Not to scale on screen; say so. Scale bars shown.

2. **Name:** Rutherford marbles
 - **Kind:** SIM
 - **Shows:** A beam of particles aimed at a thin foil; most pass, a few bounce back.
 - **Child can:** Fire; change foil; try plum-pudding atom vs nuclear atom.
 - **Teaches:** A hidden tiny heavy centre (L3 The Hidden Centre; L4 The Hidden Shape).
 - **Build:** Scattering from point charges. Size M.
 - **Reuse:** particle box
 - **Care:** Credit Geiger and Marsden.

3. **Name:** Build an atom
 - **Kind:** SIM
 - **Shows:** Bowls of protons, neutrons and electrons; an atom forms.
 - **Child can:** Add or remove pieces; read the element, charge and isotope.
 - **Teaches:** The count of protons names the atom (L5 Bead Atoms).
 - **Build:** Counter and look-up. Size M.
 - **Reuse:** molecule viewer
 - **Care:** The picture is a model, not a real look.

4. **Name:** Electron cloud
 - **Kind:** SIM
 - **Shows:** Dots appearing one at a time around a nucleus, building a cloud.
 - **Child can:** Run; change shell; see the density map.
 - **Teaches:** Electrons are found in clouds, not on tracks (L3 Pencil Dots).
 - **Build:** Random sample of a density. Size S.
 - **Reuse:** molecule viewer
 - **Care:** The dots show where it might be found, not a path.

5. **Name:** Inside a proton
 - **Kind:** VIEW
 - **Shows:** Three quarks in a proton and a neutron; a neutron turning into a proton.
 - **Child can:** Turn; swap quark.
 - **Teaches:** What quarks are (L5).
 - **Build:** Bead model. Size S.
 - **Reuse:** molecule viewer
 - **Care:** Colours are labels, not real colours.

6. **Name:** An atom up close
 - **Kind:** VIEW
 - **Shows:** Existing model.
 - **Child can:** Turn and zoom.
 - **Teaches:** Parts of an atom.
 - **Build:** Embed. Size S.
 - **Reuse:** existing model: An atom up close
 - **Care:** Add a note that real electrons are clouds, not tiny balls.

---

### the-very-small.balls-and-ripples — Balls and ripples (L3)
**Verdict:** ★★★ — the two-gap test is the best way to feel the puzzle.

1. **Name:** Two-gap test
 - **Kind:** SIM
 - **Shows:** A wall with two gaps and a screen; marbles, ripples, or one electron at a time.
 - **Child can:** Switch the thing; open one or both gaps; watch dots build into stripes.
 - **Teaches:** Balls make two heaps; ripples make stripes; electrons make stripes (L3).
 - **Build:** Dots drawn from interference chance, ripple field. Size M.
 - **Reuse:** wave/field engine
 - **Care:** What is happening is still argued; say so. Not a picture of one electron going through both gaps.

2. **Name:** Bump or pass through
 - **Kind:** SIM
 - **Shows:** Two marbles bump; two pulses on a rope pass through; ripples cross and cancel.
 - **Child can:** Send each.
 - **Teaches:** A ball bumps; ripples pass and add (L3 experiment).
 - **Build:** Collision and pulse. Size S.
 - **Reuse:** wave/field engine; mechanics engine
 - **Care:** none.

---

### the-very-small.inside-the-atom — Inside the atom (L4, L5)
**Verdict:** ★★★ — pictures of the atom and electron clouds are models of the unseeable.

1. **Name:** Pictures of the atom
 - **Kind:** WALK
 - **Shows:** Dalton's ball, Thomson's pudding, Nagaoka's Saturn, Rutherford, Bohr, cloud.
 - **Child can:** Step through; see the evidence for each picture.
 - **Teaches:** Each picture was built to explain one piece of evidence (L5).
 - **Build:** Staged models. Size M.
 - **Reuse:** molecule viewer
 - **Care:** Credit Nagaoka and others; "old pictures were partly right".

2. **Name:** Energy jumps and colour lines
 - **Kind:** SIM
 - **Shows:** Hydrogen energy levels; a jump emits a colour; spectrum strip.
 - **Child can:** Choose a jump; read the colour.
 - **Teaches:** Fixed energies explain a few exact colours (L5 The Crowding Strip).
 - **Build:** Level diagram linked to a spectrum. Size M.
 - **Reuse:** light/optics engine
 - **Care:** Credit Balmer and Bohr.

3. **Name:** Orbital clouds
 - **Kind:** VIEW
 - **Shows:** The shapes of 1s, 2s, 2p clouds with a standing-wave view.
 - **Child can:** Turn; show a path trace vs a cloud.
 - **Teaches:** An orbital is a map of chances, not a path (L4 dot cloud; L5).
 - **Build:** Density rendering. Size L.
 - **Reuse:** molecule viewer
 - **Care:** The map is a probability, not an object; say so.

4. **Name:** Shell filler and salt maker
 - **Kind:** SIM
 - **Shows:** Rings of seeds for the first 18 atoms.
 - **Child can:** Add electrons; see which atoms give or take; make sodium and chlorine into salt.
 - **Teaches:** Outer electron counts predict ions (L5 The Full Shell Test).
 - **Build:** Shell rules, ion pairs. Size M.
 - **Reuse:** molecule viewer
 - **Care:** "Atoms want a full shell" is a shorthand; the screen says so.

5. **Name:** Half-life dice
 - **Kind:** SIM
 - **Shows:** A crowd of atoms that decay by chance.
 - **Child can:** Run; see half remain after one half-life.
 - **Teaches:** What radioactivity is and a safety rule (L4).
 - **Build:** Random decay, graph. Size S.
 - **Reuse:** particle box
 - **Care:** Say a single atom's time cannot be predicted; keep the safety rule on screen.

---

## Batch summary

### 1. Counts

| Item | Count |
|---|---|
| Topics in batch | 40 |
| ★★★ | 29 |
| ★★ | 11 (includes the-very-small.antimatter-guided, which shares its scenes with the-very-small.antimatter) |
| ★ | 0 |
| NONE | 0 |
| Total scenes | 155 |
| SIM / VIEW / WALK | 126 / 20 / 9 |
| Size S / M / L | 50 / 96 / 9 |

Notes on counting: scenes that are the same build in two topics are counted once (the Bindi Balloon is big-bang #1; the solar wind and aurora scene is states.plasma #4 and also serves sky.the-sun; antimatter-guided uses the antimatter scenes). Some scenes in different topics are very close in build (for example sound.music #1 and sound.volume-and-pitch #2, or the Rutherford scatter in atoms #2 serving inside-the-atom L4); building the engine once will make later ones cost less than the size shown.

### 2. Shared pieces named in Reuse (scenes using each)

| Shared piece | Scenes |
|---|---|
| particle box | 41 |
| sound lab | 25 |
| wave/field engine | 24 |
| mechanics engine | 15 |
| light/optics engine | 14 |
| molecule viewer | 14 |
| cosmos engine | 12 |
| orbit engine | 11 |
| fluid tank | 11 |
| star viewer | 7 |
| Earth globe | 7 |
| body viewer | 5 |
| existing Sketchfab models (tabla, sitar, atom up close) | 3 |
| scale ladder | 2 |

(A scene that names two pieces is counted under both.)

### 3. Topics that could not be judged well

- **sky.the-sun L5** and **story-of-universe.fate-of-universe, galaxies-and-big-bang L5, dark-matter-and-energy**: the digest cut some concept and outcome lists short, so a few later ideas (for example neutrinos, helioseismology, the hidden-sound-waves tap test) are not given scenes. Check the full unit before building.
- **sound.noise-and-ears, sound.music L5, sound.hearing L4 (masking, tinnitus)**: much of the content is measurement, law and talk; only the scenes listed seemed worth building, so a few ideas (masking, scale counting, rhythm cycles) are left as flat or 2D.
- **the-very-small.antimatter-guided**: its digest matches the-very-small.antimatter exactly, so it gets no scenes of its own.
- **states.strange-states, states.plasma L5**: advanced and partly unsettled; the scenes are simple stand-ins and need careful wording of what is and is not known.
