/* 3D scenes about the sky, gravity and the day, second set: Jupiter's four moons, a star's wobble, a message to Mars,
   the year's stars, the greedy clump, Chandrayaan-3's path, the Moon's one face, the sliding sunrise, the phases of
   Venus, the spinning Sun, sideways and down, a scale in a lift, pins and thread, sunrises on the space station, and
   the day's length on rings (list: app/content/3d_sims/MASTER.md). Engine: 12-sim-engine.js. Pieces from other files:
   DEG, earthSkin, onEarth, dateName and daylight (12-sims-seasons.js); spaceStars, spaceGlow, spaceRing, spaceDots and
   spacePlay (12-sims-space.js); LOOP_MARS and LOOP_MARS_YEAR (12-sims-quantum.js); mechText (12-sims-mechanics.js);
   sunDecl, skyDir, SUN_PLACES, sunSlider and sunDaySlider (12-sims-sunsky.js). */

// ---- Pieces every scene here shares ------------------------------------------------------------------------------------
// a plain ball; one that `glows` shines by itself and needs no light
const sp2Ball = (T, r, color, glows) =>
  new T.Mesh(new T.SphereGeometry(r, 32, 16), glows ? new T.MeshBasicMaterial({ color }) : simMat(T, color, 0.9));
// the Sun for a picture of space: a ball, its glow and its light on everything round it (the stage's own lamp is put out)
const sp2Sun = (S, r, [x, y, z] = [0, 0, 0]) => {
  const g = new S.T.Group();
  g.add(sp2Ball(S.T, r, 0xffc83d, true), spaceGlow(S.T, 0xffb040, r * 4.5), new S.T.PointLight(0xffffff, 8, 0, 0));
  g.position.set(x, y, z);
  S.scene.add(g);
  S.sun.intensity = 0;
  return g;
};
// where the child looks from, what at, and how near and far the view may go. The text panel covers the bottom of the
// picture, so everything is moved up the screen by `lift` (a share of the picture's height)
const sp2View = (S, at, from, near, far, lift = 0.17) => {
  const { Vector3 } = S.T,
    to = new Vector3(...at),
    eye = new Vector3(...from),
    way = to.clone().sub(eye).normalize(),
    up = new Vector3(0, 1, 0).addScaledVector(way, -way.y).normalize(),
    move = up.multiplyScalar(-lift * 2 * eye.distanceTo(to) * Math.tan(Math.PI / 8));
  S.orbit.target.copy(to.add(move));
  S.camera.position.copy(eye.add(move));
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
};
// a place on a level circle of radius r, at angle a going anticlockwise seen from above (the way planets and moons go)
const sp2Round = (r, a) => [r * Math.cos(a), 0, -r * Math.sin(a)];
// a Play button that pushes a slider on: `rate` each second, starting again after `max`
const sp2Run = (S, slider, now, rate, max, on) => {
  const play = spacePlay(S, on);
  S.frame((dt) => {
    if (play.on && !S.calm) slider.set((now() + dt * rate) % max);
  });
};
// Kepler's rule for an oval path stretched by e: from the share of the lap's time gone (as an angle M) to the angle E
// that gives the place. A thing on an oval moves fastest where it is nearest.
const sp2Kepler = (M, e) => {
  let E = M;
  for (let i = 0; i < 30; i++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
  return E;
};
// a place [x, z] on an oval path round a body at [0, 0]: nearest (near) on the left, farthest (far) on the right, M as above;
// turn 1 goes anticlockwise seen from above, -1 clockwise
const sp2Oval = (near, far, M, turn) => {
  const a = (near + far) / 2,
    e = (far - near) / (far + near),
    E = sp2Kepler(M, e);
  return [a * (e - Math.cos(E)), turn * a * Math.sqrt(1 - e * e) * Math.sin(E)];
};
// how many times a thing has come out of the dark into the light by hour t: lit(hour) says whether it is in the light
const sp2Rises = (lit, t) => {
  let n = 0,
    was = lit(0);
  for (let h = 0.01; h <= t; h += 0.01) {
    const is = lit(h);
    if (is && !was) n++;
    was = is;
  }
  return n;
};
const sp2Times = (n, one) => (n === 1 ? `1 ${one}` : `${n} ${one}s`);

// ---- Galileo's four dots (sky.moons-asteroids-comets) -------------------------------------------------------------------
// Jupiter's four big moons: name, days for one lap, how far out it is drawn, colour, and where on its lap it starts.
// The true distances are about 6, 9, 15 and 26 times Jupiter's own radius, so the moons are drawn closer in than they are.
const GALILEO_MOONS = [
  ["Io", 1.77, 1.4, 0xf2d35c, 0.6],
  ["Europa", 3.55, 2.1, 0xf1ece0, 2.4],
  ["Ganymede", 7.15, 3.0, 0xc9b193, 4.1],
  ["Callisto", 16.69, 4.3, 0xa0968a, 5.3],
];
const GALILEO_R = 0.6; // how big Jupiter is drawn
const GALILEO_STRIP = 5.8; // how far in front of Jupiter the "seen from Earth" row is drawn
SIMS["galileo-four-dots"] = {
  title: "Galileo's four dots",
  run(S) {
    const { T, scene } = S,
      stripes = simSkin(T, 64, 64, (g) => {
        ["#c9a27a", "#e8d3b0", "#b9825a", "#ead9bd", "#c08a5e", "#e6cfa8", "#b9825a", "#d8bf9a"].forEach((c, i) => {
          g.fillStyle = c;
          g.fillRect(0, i * 8, 64, 8);
        });
      }),
      jupiter = new T.Mesh(new T.SphereGeometry(GALILEO_R, 32, 16), new T.MeshBasicMaterial({ map: stripes })),
      seen = new T.Mesh(new T.SphereGeometry(GALILEO_R, 32, 16), new T.MeshBasicMaterial({ map: stripes })),
      drops = new T.LineSegments(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ color: 0x9fb4e8, transparent: true, opacity: 0.45 }),
      ),
      moons = GALILEO_MOONS.map(([name, , r, color]) => {
        const m = {
          ball: sp2Ball(T, 0.2, color, true),
          dot: sp2Ball(T, 0.2, color, true),
          name: S.label(name, [0, 0, 0], 0.85),
        };
        scene.add(m.ball, m.dot, spaceRing(T, r, color, 0.45));
        return m;
      });
    drops.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(24), 3));
    drops.frustumCulled = false;
    seen.position.z = GALILEO_STRIP;
    scene.add(
      spaceStars(T, 70),
      jupiter,
      seen,
      drops,
      simRod(T, [-5.6, 0, GALILEO_STRIP], [5.6, 0, GALILEO_STRIP], 0.02, new T.MeshBasicMaterial({ color: 0x5a6a94 })),
    );
    S.label("Jupiter", [0, 0, -0.95], 0.75);
    S.label("Jupiter again", [0, 0, GALILEO_STRIP - 0.95], 0.6);
    S.label("Seen from Earth", [-3.6, 0, GALILEO_STRIP - 0.95], 0.75);
    S.label("Moon dots", [3.7, 0, GALILEO_STRIP - 0.95], 0.75);
    sp2View(S, [0, 0, 1.5], [0, 14, 10], 6, 34);
    let night = 2,
      more = false;
    const draw = () => {
      const at = drops.geometry.attributes.position;
      let left = 0,
        right = 0;
      moons.forEach((m, i) => {
        const [, lap, r, , start] = GALILEO_MOONS[i],
          [x, , z] = sp2Round(r, start + (night / lap) * 6.2832),
          hidden = Math.abs(x) < GALILEO_R; // in front of Jupiter or behind it, the dot is lost in Jupiter's light
        m.ball.position.set(x, 0, z);
        m.name.position.set(x, 0, z - 0.5);
        m.dot.position.set(x, 0, GALILEO_STRIP);
        m.dot.visible = !hidden;
        at.setXYZ(i * 2, x, 0, z);
        at.setXYZ(i * 2 + 1, x, 0, hidden ? z : GALILEO_STRIP);
        if (!hidden) x < 0 ? left++ : right++;
      });
      at.needsUpdate = true;
      const lost = 4 - left - right;
      S.say(
        `Night ${Math.floor(night) + 1}: ${left} dot${left === 1 ? "" : "s"} left of Jupiter, ${right} right${lost ? `, ${lost} hidden` : ""}. ${
          more
            ? "One lap: Io 1.8 days, Europa 3.6, Ganymede 7.2, Callisto 16.7. Simon Marius named them."
            : "Galileo saw this in 1610: moons going round Jupiter. Moons drawn too big and close."
        }`,
      );
    };
    const nightS = S.slider("Night", [0, 17, night, 0.02], "", (v) => {
      night = v;
      draw();
    });
    sp2Run(S, nightS, () => night, 0.5, 17, true);
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
  },
};

// ---- A star that wobbles (sky.other-worlds) -----------------------------------------------------------------------------
const WOBBLE_GAP = 4; // how far apart the star and its planet are drawn
SIMS["star-wobble"] = {
  title: "The star that wobbles",
  run(S) {
    const { T, scene } = S,
      star = new T.Group(),
      planet = sp2Ball(T, 1, 0x5aa9ff),
      starPath = spaceRing(T, 1, 0xffc83d, 0.7),
      planetPath = spaceRing(T, 1, 0x7fb6ff, 0.5),
      white = new T.MeshBasicMaterial({ color: 0xffffff }),
      ruler = new T.Group(),
      coinStar = new T.Mesh(new T.CylinderGeometry(0.7, 0.7, 0.12, 32), new T.MeshBasicMaterial({ color: 0xffc83d })),
      coinPlanet = new T.Mesh(new T.CylinderGeometry(1, 1, 0.12, 32), new T.MeshBasicMaterial({ color: 0x5aa9ff })),
      side = new T.PerspectiveCamera(30, 1, 0.1, 100),
      starName = S.label("Star", [0, 0, 0], 0.8),
      planetName = S.label("Planet", [0, 0, 0], 0.8),
      starPathName = S.label("Star's path", [0, 0, 0], 0.55),
      planetPathName = S.label("Planet's path", [0, 0, 0], 0.55);
    star.add(sp2Ball(T, 0.6, 0xffc83d, true), spaceGlow(T, 0xffb040, 2.6), new T.PointLight(0xffffff, 8, 0, 0));
    S.sun.intensity = 0;
    // coins on a ruler that rests on a pencil: seen only in the small view (its own layer), drawn with no need of light
    ruler.add(
      new T.Mesh(new T.BoxGeometry(6.6, 0.1, 0.9), new T.MeshBasicMaterial({ color: 0xd9c08a })),
      simAt(new T.Mesh(new T.ConeGeometry(0.45, 0.8, 3), new T.MeshBasicMaterial({ color: 0xff7a59 })), 0, -0.47, 0),
      coinStar,
      coinPlanet,
    );
    ruler.traverse((o) => o.layers.set(2));
    side.layers.set(2);
    side.position.set(0, 2.6, 9.5);
    side.lookAt(0, -0.1, 0);
    S.inset(side, "Coins on a ruler", [0.02, 0.58, 0.25]);
    scene.add(
      spaceStars(T, 70),
      star,
      planet,
      starPath,
      planetPath,
      ruler,
      simRod(T, [-0.22, 0, 0], [0.22, 0, 0], 0.03, white),
      simRod(T, [0, 0, -0.22], [0, 0, 0.22], 0.03, white),
    );
    S.label("Balance point", [0, 0, -0.75], 0.62);
    sp2View(S, [-1.6, 0, 0.6], [-1.6, 12.2, 8.2], 5, 30);
    let share = 0.2, // the planet's mass, as a share of the star's
      turn = 0.6,
      hide = false,
      more = false;
    const draw = () => {
      const starOut = (WOBBLE_GAP * share) / (1 + share),
        planetOut = WOBBLE_GAP / (1 + share),
        [sx, , sz] = sp2Round(starOut, turn + Math.PI),
        [px, , pz] = sp2Round(planetOut, turn),
        size = 0.16 + 0.36 * Math.cbrt(share);
      star.position.set(sx, 0, sz);
      planet.position.set(px, 0, pz);
      planet.scale.setScalar(size);
      starPath.scale.setScalar(starOut);
      planetPath.scale.setScalar(planetOut);
      planet.visible = planetPath.visible = planetName.visible = !hide;
      // each name sits on the far side of its body from the balance point, so the names never meet
      starName.position.set(sx - Math.cos(turn) * 1.05, 0, sz + Math.sin(turn) * 1.05);
      planetName.position.set(px + Math.cos(turn) * (size + 0.5), 0, pz - Math.sin(turn) * (size + 0.5));
      // each path is named at the side of its circle, where the two circles and their names stay clear of each other
      const [tx, , tz] = sp2Round(planetOut, turn + Math.PI / 2),
        [ux, , uz] = sp2Round(starOut, turn - Math.PI / 2);
      planetPathName.position.set(tx * 1.08, 0, tz * 1.08 - 0.2);
      starPathName.position.set(ux, 0, uz + 0.45);
      starPathName.visible = starOut > 0.9;
      planetPathName.visible = !hide;
      // the ruler copies the picture: the heavy coin near the pencil, the light coin far from it
      coinStar.position.set(-starOut * 1.4, 0.11, 0);
      coinPlanet.position.set(planetOut * 1.4, 0.11, 0);
      coinPlanet.scale.set(0.25 + 0.45 * Math.sqrt(share), 1, 0.25 + 0.45 * Math.sqrt(share));
      const pct = Math.round(share * 100);
      S.say(
        hide
          ? `The dim planet is hidden, but its star still goes round a small circle. That wobble shows a planet is there, and how heavy.${more ? " A Sun-like star's first planet was found this way in 1995." : ""}`
          : `The planet has ${pct}% of the star's mass. Both circle the balance point: ${
              pct > 85 ? "on nearly equal circles" : "the heavy star on a small circle, the light planet on a big one"
            }. ${
              more
                ? "Jupiter has a thousandth of the Sun's mass, so their balance point is just above the Sun's surface."
                : "Coins on a ruler balance the same way."
            } Sizes not to scale.`,
      );
    };
    S.slider("Planet's mass (share of the star's)", [1, 100, 20, 1], "%", (v) => {
      share = v / 100;
      draw();
    });
    const play = spacePlay(S, true);
    S.toggle("Hide the dim planet", false, (on) => {
      hide = on;
      draw();
    });
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
    S.frame((dt) => {
      if (!play.on || S.calm) return;
      turn += dt * 0.8 * Math.sqrt(1 + share); // more mass in all pulls harder, so the lap is quicker
      draw();
    });
  },
};

// ---- A message to Mars (sky.solar-system) -------------------------------------------------------------------------------
const SIGNAL_AU = 2.2; // how big the Earth's path is drawn
const SIGNAL_MINUTES = 8.32; // minutes light takes to cross one Earth–Sun distance
const SIGNAL_CRORE_KM = 14.96; // one Earth–Sun distance, in crore kilometres
SIMS["signal-to-mars"] = {
  title: "A message to Mars takes time",
  run(S) {
    const { T, scene } = S,
      earth = sp2Ball(T, 0.24, 0x3f8cff),
      mars = sp2Ball(T, 0.19, 0xd4603a),
      pulse = new T.Group(),
      way = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3()]),
        new T.LineBasicMaterial({ color: 0x9fe8b8, transparent: true, opacity: 0.6 }),
      ),
      earthName = S.label("Earth", [0, 0, 0], 0.8),
      marsName = S.label("Mars", [0, 0, 0], 0.8),
      pulseName = S.label("Radio message", [0, 0, 0], 0.65);
    pulse.add(sp2Ball(T, 0.09, 0xb6ffce, true), spaceGlow(T, 0x7dffb0, 0.9));
    way.frustumCulled = false;
    sp2Sun(S, 0.36);
    scene.add(
      spaceStars(T, 70),
      earth,
      mars,
      pulse,
      way,
      spaceRing(T, SIGNAL_AU, 0x3f8cff, 0.6),
      spaceRing(T, SIGNAL_AU * LOOP_MARS, 0xd4603a, 0.6),
    );
    S.label("Sun", [0, 0, -0.8], 0.8);
    S.label("Mars's path", [0, 0, -SIGNAL_AU * LOOP_MARS - 0.45], 0.6);
    S.label("Earth's path", [0, 0, SIGNAL_AU + 0.45], 0.6);
    sp2View(S, [0, 0, 0.2], [0, 12.5, 6.8], 5, 30);
    let months = 5,
      sent = 0,
      going = !S.calm,
      more = false;
    const draw = () => {
      const [ex, , ez] = sp2Round(SIGNAL_AU, (months / 12) * 6.2832),
        [mx, , mz] = sp2Round(SIGNAL_AU * LOOP_MARS, (months / LOOP_MARS_YEAR) * 6.2832),
        gap = Math.hypot(mx - ex, mz - ez) / SIGNAL_AU, // in Earth–Sun distances
        need = gap * SIGNAL_MINUTES,
        k = Math.min(1, sent / need);
      earth.position.set(ex, 0, ez);
      mars.position.set(mx, 0, mz);
      pulse.position.set(ex + (mx - ex) * k, 0, ez + (mz - ez) * k);
      earthName.position.set(ex, 0, ez + 0.75);
      marsName.position.set(mx, 0, mz - 0.7);
      pulseName.position.set(pulse.position.x, 0.5, pulse.position.z);
      pulseName.visible = k > 0.12 && k < 0.88;
      way.geometry.setFromPoints([earth.position, mars.position]);
      S.say(
        `Mars is about ${Math.round(gap * SIGNAL_CRORE_KM)} crore km away. A radio message, as fast as light, still needs about ${Math.round(need)} minutes. ${
          k < 1
            ? `The green dot left ${Math.round(sent)} minutes ago.`
            : `Arrived! A reply takes as long again: ${Math.round(need * 2)} minutes there and back.`
        } ${
          more
            ? "Mangalyaan's orbit burn at Mars (2014) ran by itself: news reached India about 12 minutes later. Real paths are slightly oval, so waits run 3 to 22 minutes."
            : "Planets and Sun drawn far too big."
        }`,
      );
    };
    S.slider("Months go by", [0, 25.6, months, 0.1], "", (v) => {
      months = v;
      draw();
    });
    const sentS = S.slider("Minutes since it was sent", [0, 22, 0, 0.1], "", (v) => {
      sent = v;
      draw();
    });
    S.buttons([
      [
        "📡 Send a message",
        () => {
          sentS.set(0);
          going = true;
        },
      ],
    ]);
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
    S.frame((dt) => {
      if (!going || S.calm) return;
      if (sent >= 22) going = false;
      else sentS.set(Math.min(22, sent + dt * 1.6));
    });
  },
};

// ---- The year's stars (sky.stargazing) ----------------------------------------------------------------------------------
// the twelve star groups along the Sun's path, by their Indian names, in the order the Sun passes in front of them; the
// Sun comes to the first, Mesha, in the middle of April
const YEAR_RASHIS = [
  "Mesha",
  "Vrishabha",
  "Mithuna",
  "Karka",
  "Simha",
  "Kanya",
  "Tula",
  "Vrishchika",
  "Dhanu",
  "Makara",
  "Kumbha",
  "Meena",
];
const YEAR_MESHA = 103; // the day of the year (1 January is 0) when the Sun comes in front of Mesha: 14 April
const YEAR_RING = 4.8; // how far out the star groups are drawn (they are very much farther than that)
const YEAR_PATH = 1.7; // how big the Earth's path is drawn
SIMS["year-of-stars"] = {
  title: "The year in a ring of stars",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(5),
      earth = sp2Ball(T, 0.26, 0x3f8cff),
      looks = simArrow(S, 0x9fd0ff, 0.05),
      glare = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3()]),
        new T.LineBasicMaterial({ color: 0xffd76a, transparent: true, opacity: 0.7 }),
      ),
      specks = [],
      names = YEAR_RASHIS.map((name, k) => {
        const a = ((k + 0.5) / 12) * 6.2832,
          [x, , z] = sp2Round(YEAR_RING + (k % 2 ? 0.5 : 0), a);
        // a few stars for each group, a little way outside its name
        for (let i = 0; i < 5; i++) {
          const [sx, , sz] = sp2Round(YEAR_RING + 0.75 + dice() * 0.5, a + (dice() - 0.5) * 0.36);
          specks.push(sx, (dice() - 0.5) * 0.5, sz);
        }
        return S.label(name, [x, 0, z], 0.75);
      });
    glare.frustumCulled = false;
    sp2Sun(S, 0.4);
    S.label("Sun", [0, 0, 0], 0.65);
    S.label("Far-away stars", [-5.8, 0, -4.9], 0.65);
    const earthName = S.label("Earth", [0, 0, 0], 0.7),
      dayName = S.label("Sun's side", [0, 0, 0], 0.65),
      nightName = S.label("Midnight side", [0, 0, 0], 0.65);
    scene.add(earth, glare, spaceRing(T, YEAR_PATH, 0x3f8cff, 0.6), spaceDots(T, specks, 0.3, 0xffffff));
    sp2View(S, [0, 0, 0], [0, 9.6, 11.5], 6, 32, 0.22);
    let day = 13;
    const draw = () => {
      const along = ((day - YEAR_MESHA + 365) % 365) / 365, // how far the Sun has come along the ring since Mesha
        behind = Math.floor(along * 12),
        facing = (behind + 6) % 12,
        sunWay = along * 6.2832, // the way from the Earth to the Sun
        [ex, , ez] = sp2Round(YEAR_PATH, sunWay + Math.PI),
        [ox, , oz] = sp2Round(1, sunWay + Math.PI),
        [gx, , gz] = sp2Round(YEAR_RING - 0.6, sunWay);
      earth.position.set(ex, 0, ez);
      looks.set(ex + ox * 0.35, 0, ez + oz * 0.35, ox * 1.5, 0, oz * 1.5);
      glare.geometry.setFromPoints([earth.position, new T.Vector3(gx, 0, gz)]);
      // names sit beside what they name, off to one side of the line and the arrow
      earthName.position.set(ex + oz * 0.8, 0, ez - ox * 0.8);
      dayName.position.set(...sp2Round(3.1, sunWay));
      nightName.position.set(ex + ox * 1.1 - oz * 0.6, 0, ez + oz * 1.1 + ox * 0.6);
      names.forEach((sp, k) => {
        const big = k === behind || k === facing ? 1.05 : 0.75;
        sp.userData.tw *= (big * 8) / sp.scale.x;
        sp.scale.set(big * 8, big, 1);
        sp.material.opacity = k === behind || k === facing ? 1 : 0.6;
      });
      S.say(
        `${dateName(day)}: the Sun stands in front of ${YEAR_RASHIS[behind]} (yellow line), so its stars are lost in daylight. At midnight we face ${YEAR_RASHIS[facing]} (blue arrow). The stars stay put; the Earth moves.`,
      );
    };
    const dayS = sunDaySlider(S, "Day of the year", day, (v) => {
      day = v;
      draw();
    });
    sp2Run(S, dayS, () => day, 12, 365, true);
  },
};

// ---- The greedy clump (sky.birth-of-solar-system) -----------------------------------------------------------------------
const CLUMP_PATH = 4; // how far from the young Sun the two clumps go round
const CLUMP_STEP = 0.5; // the time one step of the sums stands for
const clumpTurn = (r) => 4 * r ** -1.5; // how fast a thing at distance r goes round: nearer the Sun is quicker
// how near a grain must pass to be caught: a bigger clump is a wider target and pulls harder
const clumpReach = (m) => Math.min(1.1, 0.13 * m ** 0.45);
const clumpNew = (grains, equal) => {
  const dice = simRandom(11);
  return {
    steps: 0,
    dust: Array.from({ length: grains }, () => ({ r: 2.4 + 3.4 * dice(), a: dice() * 6.2832, to: -1 })),
    clumps: [
      { a: 0, m: equal ? 3 : 8, got: 0 },
      { a: Math.PI, m: equal ? 3 : 1, got: 0 },
    ],
  };
};
// carry the disc on to a later time: grains drift slowly inwards, and any grain that comes within a clump's reach sticks
const clumpRun = (st, steps) => {
  for (; st.steps < steps; st.steps++) {
    for (const c of st.clumps) c.a += clumpTurn(CLUMP_PATH) * CLUMP_STEP;
    for (const p of st.dust) {
      if (p.to >= 0) continue;
      p.a += clumpTurn(p.r) * CLUMP_STEP;
      p.r -= 0.003 * CLUMP_STEP;
      if (p.r < 1.3) p.to = 2; // drifted in towards the Sun
      st.clumps.forEach((c, i) => {
        if (p.to >= 0) return;
        const dx = p.r * Math.cos(p.a) - CLUMP_PATH * Math.cos(c.a),
          dz = p.r * Math.sin(p.a) - CLUMP_PATH * Math.sin(c.a);
        if (dx * dx + dz * dz < clumpReach(c.m) ** 2) {
          p.to = i;
          c.m += 0.12;
          c.got++;
        }
      });
    }
  }
};
SIMS["greedy-clump"] = {
  title: "The greedy clump",
  run(S) {
    const { T, scene } = S,
      MOST = 450,
      dots = spaceDots(T, new Array(MOST * 3).fill(0), 0.3, 0xffe9c0),
      balls = [sp2Ball(T, 1, 0xc9a27a), sp2Ball(T, 1, 0x9fb7d9)],
      names = [S.label("", [0, 0, 0], 0.85), S.label("", [0, 0, 0], 0.85)];
    dots.frustumCulled = false;
    sp2Sun(S, 0.45);
    scene.add(spaceStars(T, 70), dots, ...balls, spaceRing(T, CLUMP_PATH, 0x8aa0d0, 0.35));
    S.label("Young Sun", [0, 0, -0.95], 0.7);
    S.label("Dust grains", [-3.4, 0, -4.6], 0.8);
    S.label("Clumps' path", [-3.6, 0, 3.2], 0.75);
    sp2View(S, [0, 0, 0.3], [0, 11.8, 8], 6, 32);
    let grains = 300,
      equal = false,
      time = 0,
      st = clumpNew(grains, equal);
    const draw = () => {
      const steps = Math.round(time * 10);
      if (steps < st.steps) st = clumpNew(grains, equal);
      clumpRun(st, steps);
      const at = dots.geometry.attributes.position;
      for (let i = 0; i < MOST; i++) {
        const p = st.dust[i];
        if (p && p.to < 0) at.setXYZ(i, p.r * Math.cos(p.a), 0, p.r * Math.sin(p.a));
        else at.setXYZ(i, 0, 1e4, 0); // caught, drifted away, or not in this disc: out of sight
      }
      at.needsUpdate = true;
      st.clumps.forEach((c, i) => {
        const size = 0.13 * Math.cbrt(c.m),
          [x, z] = [CLUMP_PATH * Math.cos(c.a), CLUMP_PATH * Math.sin(c.a)];
        balls[i].position.set(x, 0, z);
        balls[i].scale.setScalar(size);
        names[i].position.set(x, 0, z - size - 0.5);
        names[i].userData.set(`${equal ? (i ? "Clump 2" : "Clump 1") : i ? "Small clump" : "Big clump"}: +${c.got}`);
      });
      const [a, b] = st.clumps,
        left = st.dust.filter((p) => p.to < 0).length;
      S.say(
        `${
          equal
            ? `Two clumps of the same size have caught ${a.got} and ${b.got} grains: much the same, until luck puts one ahead.`
            : `The big clump has caught ${a.got} grains, the small one ${b.got}. A bigger clump is a wider target and pulls harder, so the gap grows.`
        } ${left ? `${left} grains still loose.` : "The dust is used up."} A leading idea of how planets grew; millions of years squeezed into seconds.`,
      );
    };
    const timeS = S.slider("Time", [0, 100, 0, 0.1], "", (v) => {
      time = v;
      draw();
    });
    S.slider("Grains of dust", [150, 450, grains, 50], "", (v) => {
      grains = v;
      st = clumpNew(grains, equal);
      draw();
    });
    const play = spacePlay(S, true);
    S.toggle("Start them the same size", false, (on) => {
      equal = on;
      st = clumpNew(grains, equal);
      draw();
    });
    timeS.set(S.calm ? 30 : 4);
    S.frame((dt) => {
      if (play.on && !S.calm && time < 100) timeS.set(Math.min(100, time + dt * 4));
    });
  },
};

// ---- Chandrayaan-3's forty days (sky.exploring-space) -------------------------------------------------------------------
const CHANDRA_MOON = 9; // how far from the Earth the Moon is drawn (in life it is 30 Earth-widths away, far more)
const CHANDRA_NEAR = 0.62; // the nearest point of every oval round the Earth, where the engine fired
// the ovals round the Earth: from day, to day, the farthest point, and the laps drawn (the real craft made more laps)
const CHANDRA_OVALS = [
  [0, 1, 1.6, 1],
  [1, 3, 2.1, 2],
  [3, 4, 2.6, 1],
  [4, 6, 3.2, 1],
  [6, 11, 4, 2],
  [11, 18, 5, 2],
];
// the paths round the Moon: from day, to day, the nearest and farthest points, and the laps drawn
const CHANDRA_LOOPS = [
  [22, 24, 0.66, 2.1, 1],
  [24, 27, 0.66, 1.5, 2],
  [27, 30, 0.66, 1, 2],
  [30, 34, 0.66, 0.66, 3],
  [34, 39.5, 0.57, 0.57, 3],
];
const CHANDRA_MOON_R = 0.45; // how big the Moon is drawn
// where the craft is on a day of its trip (day 0 is the launch, 14 July 2023; day 40 the landing, 23 August), as [x, z]
const chandraSpot = (day) => {
  if (day < 18) {
    const [d0, d1, far, laps] = CHANDRA_OVALS.find((o) => day < o[1]);
    return sp2Oval(CHANDRA_NEAR, far, ((day - d0) / (d1 - d0)) * laps * 6.2832, -1);
  }
  const start = CHANDRA_MOON - CHANDRA_LOOPS[0][2];
  if (day < 22) return sp2Oval(CHANDRA_NEAR, start, ((day - 18) / 4) * Math.PI, -1); // half an oval, out to the Moon
  if (day < 39.5) {
    const [d0, d1, near, far, laps] = CHANDRA_LOOPS.find((o) => day < o[1]),
      [x, z] = sp2Oval(near, far, ((day - d0) / (d1 - d0)) * laps * 6.2832, 1);
    return [CHANDRA_MOON + x, z];
  }
  // the landing: three quarters of a lap, coming down to the ground at the bottom of the picture
  const k = Math.min(1, (day - 39.5) / 0.5),
    r = 0.57 + (CHANDRA_MOON_R - 0.57) * k;
  return [CHANDRA_MOON - r * Math.cos(k * 4.7124), -r * Math.sin(k * 4.7124)];
};
const CHANDRA_STORY = [
  [1, "14 July 2023: India's LVM3 rocket lifts Chandrayaan-3 from Sriharikota into a long oval round the Earth."],
  [
    18,
    "The craft is fastest near the Earth. There its engine fires and the oval grows longer: five burns, far less fuel than flying straight.",
  ],
  [
    22,
    "1 August: one more burn reaches out to the Moon. The craft coasts for four days, slowing as the Earth pulls it back.",
  ],
  [
    34,
    "5 August: the engine fires against the motion and the Moon's pull catches the craft. More burns shrink its path to a low circle.",
  ],
  [39.5, "17 August: the lander Vikram, with the rover Pragyan, parts from the rest and lowers its path."],
  [39.99, "23 August: Vikram brakes hard and comes down, steering itself."],
  [
    41,
    "23 August 2023: Vikram stands near the Moon's south pole, where no craft had landed before. Pragyan rolls out.",
  ],
];
SIMS["chandrayaan-path"] = {
  title: "Chandrayaan-3: forty days to the Moon",
  run(S) {
    const { T, scene } = S,
      DOTS = 12000,
      pts = new Float32Array(DOTS * 3),
      path = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffd76a })),
      craft = new T.Group(),
      earth = new T.Mesh(new T.SphereGeometry(0.5, 32, 16), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      craftName = S.label("Chandrayaan-3", [0, 0, 0], 0.7),
      spotName = S.label("Landing place", [CHANDRA_MOON, 0, CHANDRA_MOON_R + 0.35], 0.34),
      earthName = S.label("Earth", [-1.55, 0, 0], 0.7),
      pathName = S.label("Its path", [0, 0, 0], 0.55);
    for (let i = 0; i < DOTS; i++) {
      const [x, z] = chandraSpot((i / (DOTS - 1)) * 40);
      pts.set([x, 0, z], i * 3);
    }
    path.geometry.setAttribute("position", new T.BufferAttribute(pts, 3));
    path.frustumCulled = false;
    craft.add(sp2Ball(T, 0.07, 0xffffff, true), spaceGlow(T, 0xffe08a, 0.7));
    S.sun.position.set(-6, 8, 6);
    S.ambient.intensity = 0.5;
    scene.add(
      spaceStars(T, 80),
      path,
      craft,
      earth,
      simAt(sp2Ball(T, CHANDRA_MOON_R, 0xbdbdbd), CHANDRA_MOON, 0, 0),
      simAt(sp2Ball(T, 0.05, 0xff5a4f, true), CHANDRA_MOON, 0, CHANDRA_MOON_R),
    );
    const moonName = S.label("Moon far away ➜", [CHANDRA_MOON, 0, 0.9], 0.7);
    let day = 0,
      part = -1,
      more = false;
    const draw = () => {
      const [x, z] = chandraSpot(day),
        // which part of the trip: 0 round the Earth, 1 crossing, 2 round the Moon. The view moves when the part changes.
        now = day < 18 ? 0 : day < 22 ? 1 : 2;
      if (now !== part) {
        part = now;
        if (part === 0) sp2View(S, [2.1, 0, 0], [2.1, 9.6, 2.4], 2, 40);
        if (part === 1) sp2View(S, [4.6, 0, 0], [4.6, 13, 3], 2, 40);
        if (part === 2) sp2View(S, [CHANDRA_MOON - 0.5, 0, 0], [CHANDRA_MOON - 0.5, 5.6, 1.4], 2, 40);
        craft.scale.setScalar(part === 2 ? 0.5 : 1);
        moonName.userData.set(["Moon far away ➜", "Moon (too near)", "Moon"][part]);
        for (const sp of [craftName, moonName]) {
          const size = part === 2 ? 0.34 : 0.7;
          sp.userData.tw *= (size * 8) / sp.scale.x;
          sp.scale.set(size * 8, size, 1);
        }
        moonName.position.z = part === 2 ? -0.2 : 0.9;
        spotName.visible = part === 2;
        earthName.visible = part !== 2;
      }
      craft.position.set(x, 0, z);
      craftName.position.set(x, 0, z + (part === 2 ? -0.2 : 0.45));
      pathName.visible = part < 2 && day > 7;
      const [px, pz] = chandraSpot(day * 0.55);
      pathName.position.set(px, 0, pz + 0.4);
      path.geometry.setDrawRange(0, Math.max(2, Math.round((day / 40) * (DOTS - 1)) + 1));
      S.say(
        `Day ${Math.floor(day)}. ${CHANDRA_STORY.find((s) => day < s[0])[1]} ${
          more
            ? "ISRO's team, led by P. Veeramuthuvel, studied why Chandrayaan-2's lander crashed in 2019 and changed the landing plan. Fewer laps drawn than flown."
            : "Not to scale."
        }`,
      );
    };
    const dayS = S.slider("Day of the trip", [0, 40, 2.4, 0.01], "", (v) => {
      day = v;
      draw();
    });
    S.buttons([
      ["Launch", () => dayS.set(0)],
      ["Longer ovals", () => dayS.set(8.5)],
      ["To the Moon", () => dayS.set(20)],
      ["Caught", () => dayS.set(23)],
      ["Landing", () => dayS.set(40)],
    ]);
    const play = spacePlay(S, true);
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
    S.frame((dt) => {
      if (play.on && !S.calm && day < 40) dayS.set(Math.min(40, day + dt * (day > 39 ? 0.12 : 0.9)));
    });
  },
};

// ---- The Moon's one face (sky.moon-phases) ------------------------------------------------------------------------------
const FACE_TRIP = 27.3; // days the Moon takes to go once round the Earth
const FACE_PATH = 3.2; // how far from the Earth the Moon is drawn
SIMS["moon-same-face"] = {
  title: "Why we always see the same face",
  run(S) {
    const { T, scene } = S,
      // the Moon's skin: grey all over, dark seas and a red flag on the side we know, and craters on the far side
      skin = simSkin(T, 512, 256, (g) => {
        g.fillStyle = "#c9c9c9";
        g.fillRect(0, 0, 512, 256);
        g.fillStyle = "#77797f";
        for (const [x, y, r] of [
          [215, 95, 30],
          [262, 80, 24],
          [290, 120, 28],
          [236, 150, 20],
          [300, 170, 14],
        ]) {
          g.beginPath();
          g.arc(x, y, r, 0, 7);
          g.fill();
        }
        g.strokeStyle = "#8e8e93";
        g.lineWidth = 4;
        for (const [x, y, r] of [
          [40, 70, 16],
          [470, 150, 20],
          [90, 170, 12],
          [430, 60, 10],
          [20, 200, 9],
          [130, 90, 8],
          [400, 200, 12],
        ]) {
          g.beginPath();
          g.arc(x, y, r, 0, 7);
          g.stroke();
        }
        g.fillStyle = "#ff3b30";
        g.beginPath();
        g.arc(256, 128, 22, 0, 7);
        g.fill();
      }),
      moon = new T.Mesh(new T.SphereGeometry(0.55, 32, 16), simMat(T, 0xffffff, 1, { map: skin })),
      earth = new T.Mesh(new T.SphereGeometry(0.9, 32, 16), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      eye = new T.PerspectiveCamera(22, 1, 0.1, 100),
      moonName = S.label("Moon", [0, 0, 0], 0.8),
      flagName = S.label("Red flag", [0, 0, 0], 0.6);
    S.sun.position.set(-12, 0, 0);
    S.ambient.intensity = 0.22;
    for (const z of [-2.4, 0, 2.4])
      scene.add(new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(-6.4, 0, z), 1.7, 0xffc83d, 0.45, 0.25));
    scene.add(spaceStars(T, 70), moon, earth, spaceRing(T, FACE_PATH, 0x8aa0d0, 0.5));
    S.label("Earth", [0, 0, -1.3], 0.8);
    S.label("Sunlight", [-5.6, 0, -3.3], 0.65);
    S.label("Moon's path", [0, 0, FACE_PATH + 0.5], 0.55);
    S.inset(eye, "From Earth", [0.75, 0.6, 0.22]);
    sp2View(S, [1.6, 0, 0.2], [1.6, 12.6, 9.6], 5, 32);
    let day = 4,
      spins = 1;
    const draw = () => {
      const a = (day / FACE_TRIP) * 6.2832,
        [x, , z] = sp2Round(FACE_PATH, a);
      moon.position.set(x, 0, z);
      // the flag is at the middle of the skin, which looks along the ball's own +x: half a turn makes it look at the Earth at the start
      moon.rotation.y = a * spins + Math.PI;
      moonName.position.set(x * 1.24, 0, z * 1.24);
      // the flag is on the middle of the Moon's skin, which faces along the ball's own +x
      flagName.position.set(x + Math.cos(moon.rotation.y) * 1.25, 0.2, z - Math.sin(moon.rotation.y) * 1.25);
      eye.position.set(x * 0.25, 0, z * 0.25);
      eye.lookAt(moon.position);
      const flagLit = Math.cos(a * spins) > 0.15; // the flag's side looks towards the Sun (on the left)
      S.say(
        `Day ${Math.floor(day)} of the trip. ${
          spins === 1
            ? "The Moon spins once a trip, so the red flag always faces Earth: we never see the far side."
            : spins === 0
              ? "This Moon does not spin: the flag points one way in space, so Earth would see every side."
              : `This Moon spins ${spins} times a trip, so Earth would see every side.`
        } ${flagLit ? "The flag's side is in sunlight now." : "The far side is in sunlight now: it is not a dark side."} The real Moon spins once a trip. Not to scale.`,
      );
    };
    const dayS = S.slider("Day of the trip", [0, FACE_TRIP, day, 0.05], "", (v) => {
      day = v;
      draw();
    });
    S.slider("Spins for each trip", [0, 2, 1, 0.5], "", (v) => {
      spins = v;
      draw();
    });
    sp2Run(S, dayS, () => day, 2.2, FACE_TRIP, true);
  },
};

// ---- Sunrise slides along the horizon (sky.sun-moon-stars) --------------------------------------------------------------
const RISE_FAR = 6.6; // how far away the horizon is drawn
// how many degrees north of east the Sun comes up (south, when the number is less than 0)
const riseNorth = (lat, dec) => Math.asin(simClamp(Math.sin(dec * DEG) / Math.cos(lat * DEG), -1, 1)) / DEG;
SIMS["sunrise-moves"] = {
  title: "Sunrise slides along the horizon",
  run(S) {
    const { T, scene } = S,
      sky = new T.Mesh(
        new T.SphereGeometry(60, 24, 16),
        new T.MeshBasicMaterial({
          side: T.BackSide,
          map: simSkin(T, 8, 256, (g) => {
            const fade = g.createLinearGradient(0, 0, 0, 256);
            fade.addColorStop(0, "#16264f");
            fade.addColorStop(0.38, "#3d5c9c");
            fade.addColorStop(0.48, "#f2a35e");
            fade.addColorStop(0.5, "#ffd9a0");
            fade.addColorStop(0.51, "#3a4a3a");
            fade.addColorStop(1, "#27352a");
            g.fillStyle = fade;
            g.fillRect(0, 0, 8, 256);
          }),
        }),
      ),
      sun = new T.Group(),
      arc = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0xffe08a })),
      dark = simMat(T, 0x2a3327, 1),
      posts = [-1, 0, 1].map(() =>
        simRod(T, [0, 0, 0], [0, 0.7, 0], 0.05, new T.MeshBasicMaterial({ color: 0xffffff })),
      ),
      postNames = ["21 Dec post", "East post", "21 Jun post"].map((t) => S.label(t, [0, 0, 0], 0.55)),
      sunName = S.label("Sunrise", [0, 0, 0], 0.7),
      roadName = S.label("Sun's road today", [0, 0, 0], 0.6);
    sun.add(sp2Ball(T, 0.32, 0xffe27a, true), spaceGlow(T, 0xffb040, 2.2));
    scene.add(
      sky,
      sun,
      arc,
      ...posts,
      simAt(
        new T.Mesh(new T.CylinderGeometry(RISE_FAR - 0.2, RISE_FAR - 0.2, 0.1, 64), simMat(T, 0x4a6a3c, 1)),
        0,
        -0.05,
        0,
      ),
      // things on the skyline to remember the place by: a house, a tree and a water tank
      simAt(new T.Mesh(new T.BoxGeometry(0.5, 0.5, 0.8), dark), 6.2, 0.25, 4.6),
      simAt(new T.Mesh(new T.ConeGeometry(0.4, 0.5, 4), dark), 6.2, 0.7, 4.6),
      simAt(new T.Mesh(new T.SphereGeometry(0.45, 12, 8), dark), 6, 1, -1.6),
      simRod(T, [6, 0, -1.6], [6, 0.8, -1.6], 0.07, dark),
      simRod(T, [5.9, 0, -4.6], [5.9, 1.1, -4.6], 0.06, dark),
      simAt(new T.Mesh(new T.CylinderGeometry(0.3, 0.3, 0.35, 12), dark), 5.9, 1.25, -4.6),
    );
    S.label("North", [3, 0.5, -5.6], 0.6);
    S.label("South", [3, 0.5, 5.6], 0.6);
    S.label("House", [6.2, 2, 4.6], 0.55);
    S.label("Tree", [6, 2.1, -1.6], 0.55);
    S.label("Water tank", [5.9, 2, -4.6], 0.55);
    S.ambient.intensity = 1.6;
    sp2View(S, [5, 1.3, 0], [-5.5, 2.6, 0], 4, 16, 0.2);
    let day = 171,
      place = 1;
    const spot = (north) => [RISE_FAR * Math.cos(north * DEG), 0, -RISE_FAR * Math.sin(north * DEG)];
    const draw = () => {
      const { name, lat } = SUN_PLACES[place],
        dec = sunDecl(day),
        north = riseNorth(lat, dec),
        half = daylight(lat, dec) / 2,
        [x, , z] = spot(north),
        path = [];
      // the Sun's road across the sky on this day, from rising to setting
      for (let i = 0; i <= 40; i++) path.push(skyDir(lat, dec, -half + (i / 20) * half).map((v) => v * RISE_FAR));
      simReshape(arc, simPipe(T, path, 0.03, 80));
      sun.position.set(x, 0.12, z);
      sunName.position.set(x, -0.45, z);
      roadName.position.set(...path[5]);
      roadName.position.y += 0.5;
      [-SUN_TILT, 0, SUN_TILT].forEach((d, i) => {
        const [px, , pz] = spot(riseNorth(lat, d));
        posts[i].position.set(px * 0.97, 0.35, pz * 0.97);
        postNames[i].position.set(px * 0.97, 1.15, pz * 0.97);
      });
      const way =
          Math.abs(north) < 1.5
            ? "almost exactly in the east"
            : `${Math.round(Math.abs(north))}° ${north > 0 ? "north" : "south"} of east`,
        sliding = sunDecl(day + 1) > dec ? "sliding north (Uttarayana)" : "sliding back south (Dakshinayana)";
      S.say(
        `${dateName(day)}, ${name}: facing east, the Sun comes up ${way}. Its rising point is ${sliding}. It turns back at the two posts (solstices), because the Earth leans. Never look at the Sun.`,
      );
    };
    const dayS = sunDaySlider(S, "Day of the year", day, (v) => {
      day = v;
      draw();
    });
    S.buttons(
      SUN_PLACES.map((p, i) => [
        p.name,
        () => {
          place = i;
          draw();
        },
      ]),
    );
    sp2Run(S, dayS, () => day, 14, 365, false);
  },
};

// ---- Galileo's Venus (sky.history-of-astronomy) -------------------------------------------------------------------------
const VENUS_EARTH = 5; // how far from the Sun the Earth is drawn
const VENUS_PATH = 0.723 * VENUS_EARTH; // Venus's path, to the same scale
SIMS["venus-phases"] = {
  title: "Galileo's Venus",
  run(S) {
    const { T, scene } = S,
      venus = sp2Ball(T, 0.26, 0xf4ecd8),
      earth = simAt(sp2Ball(T, 0.28, 0x3f8cff), VENUS_EARTH, 0, 0),
      sunPath = spaceRing(T, VENUS_PATH, 0xf4ecd8, 0.55),
      oldPath = simAt(spaceRing(T, VENUS_EARTH * 0.3, 0xf4ecd8, 0.55), VENUS_EARTH * 0.5, 0, 0),
      scope = new T.PerspectiveCamera(24, 1, 0.1, 100),
      venusName = S.label("Venus", [0, 0, 0], 0.8),
      pathName = S.label("Venus's path", [0, 0, -VENUS_PATH + 0.7], 0.55);
    sp2Sun(S, 0.5);
    S.ambient.intensity = 0.06;
    const earthPath = spaceRing(T, VENUS_EARTH, 0x3f8cff, 0.35);
    for (const ring of [sunPath, oldPath, earthPath]) ring.layers.set(1); // the paths are not things a telescope would show
    scene.add(venus, earth, sunPath, oldPath, earthPath);
    S.label("Sun", [0, 0, -1], 0.8);
    S.label("Earth (held still)", [VENUS_EARTH, 0, 0.9], 0.7);
    S.label("Earth's path", [2.6, 0, -VENUS_EARTH * 0.87 - 0.45], 0.55);
    S.inset(scope, "Through a telescope", [0.02, 0.58, 0.25]);
    sp2View(S, [0.2, 0, 0.5], [0.2, 12.5, 8.4], 5, 32);
    scope.position.set(VENUS_EARTH - 0.3, 0, 0);
    let turn = 150,
      old = false;
    const draw = () => {
      const a = turn * DEG,
        [x, , z] = old ? sp2Round(VENUS_EARTH * 0.3, a) : sp2Round(VENUS_PATH, a),
        vx = x + (old ? VENUS_EARTH * 0.5 : 0),
        // the angle at Venus between the way to the Sun and the way to the Earth decides how much of the lit half we see
        toSun = Math.hypot(vx, z),
        toEarth = Math.hypot(VENUS_EARTH - vx, z),
        lit = (1 + (-vx * (VENUS_EARTH - vx) + z * z) / (toSun * toEarth)) / 2;
      venus.position.set(vx, 0, z);
      venusName.position.set(vx, 0, z - 0.7);
      sunPath.visible = !old;
      oldPath.visible = old;
      pathName.userData.set(old ? "Old path" : "Venus's path");
      pathName.position.set(old ? VENUS_EARTH * 0.5 : 0, 0, old ? -VENUS_EARTH * 0.3 - 0.5 : -VENUS_PATH + 0.7);
      scope.lookAt(venus.position);
      const shape =
          lit < 0.06
            ? "dark, with its lit side turned away"
            : lit < 0.42
              ? "a crescent"
              : lit < 0.58
                ? "half lit"
                : lit < 0.94
                  ? "more than half lit"
                  : "almost fully lit",
        size =
          toEarth < 2.6
            ? "big, because Venus is near"
            : toEarth > 6.5
              ? "small, because Venus is far beyond the Sun"
              : "middling in size";
      S.say(
        old
          ? `The old idea: Venus rides a small circle between Earth and Sun, so we could only see it dark or as a crescent, never full. Galileo saw it nearly full in 1610, so Venus goes round the Sun. (Tycho Brahe's picture fits too.)`
          : `Through the telescope Venus is ${shape}, ${size}. Like the Moon it shows phases, and looks smallest when fullest: just what Galileo saw in 1610. Not to scale.`,
      );
    };
    const turnS = S.slider("Venus on its path", [0, 360, turn, 1], "°", (v) => {
      turn = v;
      draw();
    });
    sp2Run(S, turnS, () => turn, 22, 360, false);
    S.toggle("The old Earth-centred picture", false, (on) => {
      old = on;
      draw();
    });
  },
};

// ---- The spinning Sun and its spots (sky.the-sun) -----------------------------------------------------------------------
const SPOT_SUN = 3; // how big the Sun is drawn
// degrees the Sun's gas turns in a day at a latitude: about 25 days a turn at the middle, about 35 near the poles
const spotTurn = (lat) => 14.71 - 2.4 * Math.sin(lat * DEG) ** 2 - 1.79 * Math.sin(lat * DEG) ** 4;
// the marks that ride on the Sun: latitude, and whether it is a real kind of spot (spots keep to the middle belt) or a
// marker put there to show how the gas near the poles moves
const SPOT_MARKS = [-70, -30, -15, 0, 15, 30, 70];
SIMS["sunspot-spin"] = {
  title: "The spinning Sun and its spots",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(3),
      ball = new T.Mesh(
        new T.SphereGeometry(SPOT_SUN, 48, 32),
        new T.MeshBasicMaterial({
          map: simSkin(T, 512, 256, (g) => {
            g.fillStyle = "#ffab2e";
            g.fillRect(0, 0, 512, 256);
            for (let i = 0; i < 2600; i++) {
              g.fillStyle = dice() > 0.5 ? "rgba(255,225,130,.5)" : "rgba(235,120,20,.45)";
              g.beginPath();
              g.arc(dice() * 512, dice() * 256, 1.5 + dice() * 2, 0, 7);
              g.fill();
            }
          }),
        }),
      ),
      marks = SPOT_MARKS.map((lat) => {
        const pivot = new T.Group(),
          real = Math.abs(lat) < 45,
          mark = new T.Group();
        mark.add(
          new T.Mesh(
            new T.CircleGeometry(real ? 0.3 : 0.26, 24),
            new T.MeshBasicMaterial({ color: real ? 0x7a3a10 : 0xffffff }),
          ),
          simAt(
            new T.Mesh(
              new T.CircleGeometry(real ? 0.16 : 0.13, 24),
              new T.MeshBasicMaterial({ color: real ? 0x1c0d05 : 0x2a6bff }),
            ),
            0,
            0,
            0.01,
          ),
        );
        mark.position.set(0, SPOT_SUN * 1.005 * Math.sin(lat * DEG), SPOT_SUN * 1.005 * Math.cos(lat * DEG));
        mark.rotation.x = -lat * DEG;
        pivot.add(mark);
        scene.add(pivot);
        return pivot;
      });
    S.sun.intensity = 0;
    scene.add(ball, spaceGlow(T, 0xff9a30, SPOT_SUN * 3.1), spaceStars(T, 70));
    const spotName = S.label("Sunspot", [0, 0, 0], 0.75),
      markName = S.label("Blue pole marker", [0, 0, 0], 0.65);
    S.label("Sun (hot gas)", [-4.4, 3.6, 0], 0.7);
    sp2View(S, [0, 0, 0], [0, 1.6, 14.5], 5, 28);
    let day = 0.5,
      solid = false,
      more = false;
    const draw = () => {
      const turned = (lat) => spotTurn(solid ? 0 : lat) * day;
      marks.forEach((pivot, i) => (pivot.rotation.y = turned(SPOT_MARKS[i]) * DEG));
      ball.rotation.y = turned(0) * DEG;
      // a name is shown only while its mark is on the side facing the child
      [
        [spotName, 0, 0, 1.9],
        [markName, 70, 0.55, 0],
      ].forEach(([sp, lat, up, side]) => {
        const a = turned(lat) * DEG;
        sp.visible = Math.cos(a) > 0.2;
        sp.position.set(
          SPOT_SUN * 1.03 * Math.cos(lat * DEG) * Math.sin(a) + side,
          SPOT_SUN * 1.03 * Math.sin(lat * DEG) + up,
          SPOT_SUN * 1.03 * Math.cos(lat * DEG) * Math.cos(a),
        );
      });
      const turns = (lat) => (turned(lat) / 360).toFixed(2);
      S.say(
        solid
          ? `Day ${Math.floor(day)}. A solid ball turns all together, so the marks stay in one line. The real Sun does not. Never look at the Sun.`
          : `Day ${Math.floor(day)}. The middle spot has turned ${turns(0)} of a lap, the pole marker only ${turns(70)}. The Sun is gas: its middle turns in about 25 days, near the poles about 35. ${
              more
                ? "Real spots keep to the middle belt, so blue markers stand in for other ways of measuring. This winds up the Sun's magnetism; spots rise and fall about every 11 years."
                : "Spots look dark only beside brighter gas; they are still hot."
            } Never look at the Sun.`,
      );
    };
    const dayS = S.slider("Days", [0, 60, day, 0.1], "", (v) => {
      day = v;
      draw();
    });
    sp2Run(S, dayS, () => day, 0.7, 60, true);
    S.toggle("Turn like a solid ball", false, (on) => {
      solid = on;
      draw();
    });
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
  },
};

// ---- Sideways and down (gravity.falling) --------------------------------------------------------------------------------
const SIDE_G = 9.8; // how hard the Earth pulls, in metres per second per second
const SIDE_TABLE = 1.25; // the height of the table, in metres: a fall from it takes about half a second
const SIDE_SCALE = 3; // drawn units for each metre
const SIDE_FALL = Math.sqrt((2 * SIDE_TABLE) / SIDE_G); // seconds the fall takes
SIMS["sideways-and-down"] = {
  title: "Sideways and down",
  run(S) {
    const { T, scene } = S,
      top = SIDE_TABLE * SIDE_SCALE,
      wood = simMat(T, 0xb98a5a, 0.8),
      balls = [sp2Ball(T, 0.17, 0xff5a4f), sp2Ball(T, 0.17, 0x4aa3ff)],
      ghosts = [0xff5a4f, 0x4aa3ff].map((color) =>
        [0, 1, 2, 3, 4, 5].map(() => {
          const g = new T.Mesh(
            new T.SphereGeometry(0.17, 16, 8),
            new T.MeshBasicMaterial({ color, transparent: true, opacity: 0.4 }),
          );
          scene.add(g);
          return g;
        }),
      ),
      levels = new T.LineSegments(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.55 }),
      ),
      down = [simArrow(S, 0xffd76a, 0.05), simArrow(S, 0xffd76a, 0.05)],
      across = simArrow(S, 0x7dffb0, 0.05),
      names = [S.label("Dropped (red)", [0, 0, 0], 0.6), S.label("Pushed (blue)", [0, 0, 0], 0.6)],
      downName = S.label("Falling speed", [0, 0, 0], 0.5),
      acrossName = S.label("Sideways speed", [0, 0, 0], 0.5);
    levels.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(36), 3));
    levels.frustumCulled = false;
    scene.add(
      ...balls,
      levels,
      simAt(new T.Mesh(new T.BoxGeometry(2.4, 0.16, 1.6), wood), -1.2, top - 0.25, 0),
      simRod(T, [-2.2, 0, 0.6], [-2.2, top - 0.3, 0.6], 0.08, wood),
      simRod(T, [-0.2, 0, 0.6], [-0.2, top - 0.3, 0.6], 0.08, wood),
      simRod(T, [-2.2, 0, -0.6], [-2.2, top - 0.3, -0.6], 0.08, wood),
      simRod(T, [-0.2, 0, -0.6], [-0.2, top - 0.3, -0.6], 0.08, wood),
      simAt(new T.Mesh(new T.BoxGeometry(11, 0.1, 3), simMat(T, 0x55606e, 1)), 2.6, -0.22, 0),
    );
    S.label("Table", [-1.2, 2.2, 0.7], 0.55);
    S.label("Floor", [-3.4, 0.45, 0.9], 0.55);
    S.label("Faint balls: every 0.1 s", [5.6, 3.7, 0.7], 0.55);
    sp2View(S, [2.3, 1.7, 0], [2.3, 2.4, 10.2], 5, 24);
    let time = 0.22,
      speed = 2,
      numbers = false;
    // where each ball is at a time: both fall alike; only the blue one also goes sideways
    const spot = (who, t) => {
      const fell = 0.5 * SIDE_G * Math.min(t, SIDE_FALL) ** 2;
      return [0.2 + (who ? speed * Math.min(t, SIDE_FALL) * SIDE_SCALE : 0), top - fell * SIDE_SCALE, who ? -0.3 : 0.3];
    };
    const draw = () => {
      const at = levels.geometry.attributes.position;
      balls.forEach((b, who) => {
        b.position.set(...spot(who, time));
        ghosts[who].forEach((g, i) => {
          g.position.set(...spot(who, i * 0.1));
          g.visible = i * 0.1 < time - 0.02; // a flash picture is left behind every tenth of a second
        });
        const [x, y, z] = spot(who, time),
          falling = time < SIDE_FALL ? SIDE_G * time * 0.12 : 0;
        down[who].set(x, y, z, 0, -falling, 0);
        names[who].position.set(x + (who ? 0.9 : -1.4), y + (who ? 0.6 : 0.1), z);
      });
      // a level line joins the two flash pictures taken at the same moment
      for (let i = 0; i < 6; i++) {
        const [ax, ay, az] = spot(0, i * 0.1),
          [bx, by, bz] = i * 0.1 < time - 0.02 ? spot(1, i * 0.1) : [ax, ay, az];
        at.setXYZ(i * 2, ax, ay, az);
        at.setXYZ(i * 2 + 1, bx, by, bz);
      }
      at.needsUpdate = true;
      const [bx, by, bz] = spot(1, time);
      across.set(bx, by, bz, time < SIDE_FALL ? speed * 0.3 : 0, 0, 0);
      downName.position.set(spot(0, time)[0] + 1.3, spot(0, time)[1] - 0.4, 0.3);
      acrossName.position.set(bx + (time < SIDE_FALL ? speed * 0.3 : 0) + 1.1, by, bz);
      const fell = Math.round(50 * SIDE_G * Math.min(time, SIDE_FALL) ** 2);
      S.say(
        `${
          time >= SIDE_FALL
            ? "One thud: both balls reach the floor together."
            : `After ${time.toFixed(2)} s both balls have fallen ${fell} cm, always level (white lines).`
        } Going sideways does not slow the fall. ${
          numbers
            ? "Fallen after each tenth of a second: 5, 20, 44 and 78 cm. Twice the time, four times the fall."
            : "Green arrow: sideways speed, steady. Yellow arrows: falling speed, growing."
        } No air; time slowed.`,
      );
    };
    const timeS = S.slider("Time (seconds)", [0, 0.52, time, 0.01], "", (v) => {
      time = v;
      draw();
    });
    S.slider("Sideways push", [0.5, 4, speed, 0.5], " m/s", (v) => {
      speed = v;
      draw();
    });
    sp2Run(S, timeS, () => time, 0.13, 0.7, true);
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      draw();
    });
  },
};

// ---- A scale in a lift (gravity.weight-and-mass) ------------------------------------------------------------------------
const LIFT_G = 9.8; // newtons the Earth pulls on each kilogram
const LIFT_ARROW = 0.13; // drawn units for each newton of an arrow
SIMS["lift-scale"] = {
  title: "A spring scale in a lift",
  run(S) {
    const { T, scene } = S,
      cabin = new T.Group(),
      frame = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(3.2, 4.4, 2.4)),
        new T.LineBasicMaterial({ color: 0xcfd8f0 }),
      ),
      spring = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xd0d6e2, 0.4, { metalness: 0.6 })),
      bag = new T.Mesh(new T.BoxGeometry(0.62, 0.7, 0.45), simMat(T, 0xe8dcc0, 0.9)),
      pullUp = simArrow(S, 0x7dffb0, 0.07),
      pullDown = simArrow(S, 0xffd76a, 0.07),
      marks = [0, 1, 2, 3, 4, 5].map(() => {
        const m = new T.Mesh(new T.BoxGeometry(0.5, 0.08, 0.3), new T.MeshBasicMaterial({ color: 0x7f8db5 }));
        scene.add(m);
        return m;
      }),
      upName = S.label("", [0, 0, 0], 0.7),
      downName = S.label("Gravity 9.8 N", [0, 0, 0], 0.7),
      bagName = S.label("1 kg bag of rice", [0, 0, 0], 0.55);
    frame.position.y = 2.2;
    cabin.add(
      frame,
      spring,
      bag,
      simAt(new T.Mesh(new T.BoxGeometry(3.2, 0.14, 2.4), simMat(T, 0x6b7388, 0.8)), 0, 0, 0),
      simAt(new T.Mesh(new T.BoxGeometry(3.2, 4.4, 0.06), simMat(T, 0x39425c, 1)), 0, 2.2, -1.2),
      simAt(new T.Mesh(new T.BoxGeometry(0.7, 0.1, 0.3), simMat(T, 0x9aa3b8, 0.5)), 0, 4.36, 0),
    );
    scene.add(
      cabin,
      simRod(T, [0, 4.4, 0], [0, 9, 0], 0.03, new T.MeshBasicMaterial({ color: 0x9aa3b8 })),
      simRod(T, [-2.3, -3, -0.4], [-2.3, 9, -0.4], 0.05, new T.MeshBasicMaterial({ color: 0x5a6a94 })),
    );
    S.label("Spring scale", [0, 4.85, 0.6], 0.6);
    S.label("Lift", [-1.9, 0.45, 1.2], 0.6);
    S.label("Moving marks", [-3, 5.2, -0.4], 0.5);
    sp2View(S, [0, 2.3, 0], [2.4, 3.4, 12.8], 5, 28);
    let gain = 0, // how fast the lift's upward speed is growing, in metres per second each second (less than 0: downward)
      speed = 0, // the lift's speed, upward
      gone = 0; // how far the lift has gone, to move the marks on the wall
    const draw = () => {
      const reads = Math.max(0, LIFT_G + gain), // newtons the spring holds the bag up with
        len = 0.7 + reads * 0.12,
        bagY = 4.3 - len - 0.35,
        coil = [];
      for (let i = 0; i <= 80; i++)
        coil.push([Math.cos(i * 0.9) * 0.13, 4.3 - (i / 80) * len, Math.sin(i * 0.9) * 0.13]);
      simReshape(spring, simPipe(T, coil, 0.022, 160));
      bag.position.set(0, bagY, 0);
      pullUp.set(0.5, bagY, 0.4, 0, reads * LIFT_ARROW, 0);
      pullDown.set(-0.5, bagY, 0.4, 0, -LIFT_G * LIFT_ARROW, 0);
      upName.userData.set(`Spring ${reads.toFixed(1)} N`);
      upName.position.set(1.7, bagY + Math.max(0.3, reads * LIFT_ARROW * 0.6), 0.4);
      downName.position.set(-1.9, bagY - 0.7, 0.4);
      bagName.position.set(1.2, bagY - 0.8, 0.6);
      marks.forEach((m, i) => m.position.set(-2.3, ((((i * 2 - gone) % 12) + 12) % 12) - 3, -0.4));
      const moving =
        Math.abs(speed) < 0.05 ? "" : ` Lift going ${speed > 0 ? "up" : "down"} at ${Math.abs(speed).toFixed(1)} m/s.`;
      S.say(
        `${
          gain <= -LIFT_G + 0.05
            ? "Cable cut (a toy bag rides here): lift, scale and bag fall together, so the spring holds nothing and reads 0. Astronauts in orbit float the same way."
            : Math.abs(gain) < 0.05
              ? "Standing still or at steady speed: the spring pulls up as hard as gravity pulls down. It reads 9.8 N."
              : gain > 0
                ? `Speeding up: the spring must pull harder, ${reads.toFixed(1)} N. The bag is not heavier; gravity is still 9.8 N.`
                : `Speeding down: the spring holds with only ${reads.toFixed(1)} N, less than gravity's 9.8 N.`
        } Green arrow: spring pulls up. Yellow arrow: gravity pulls down.${moving}`,
      );
    };
    const gainS = S.slider("Speed gained each second (up +)", [-9.8, 5, 0, 0.2], " m/s", (v) => {
      gain = v;
      draw();
    });
    S.buttons([
      [
        "Stop",
        () => {
          speed = 0;
          gainS.set(0);
        },
      ],
      ["Start up", () => gainS.set(3)],
      ["Start down", () => gainS.set(-3)],
      ["Cut cable", () => gainS.set(-9.8)],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      speed = simClamp(speed + gain * dt, -14, 14);
      gone += speed * dt;
      if (Math.abs(speed) > 0.01) draw();
    });
  },
};

// ---- Two pins and a loop of thread (gravity.orbits) ---------------------------------------------------------------------
const PINS_LOOP = 8; // the length of the loop of thread, in drawn units; one unit stands for 3 cm, so the loop is 24 cm
SIMS["pins-thread-ellipse"] = {
  title: "Two pins and a loop of thread",
  run(S) {
    const { T, scene } = S,
      thread = new T.MeshBasicMaterial({ color: 0xffffff }),
      rods = [0, 1, 2].map(() => new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 6), thread)),
      pins = [0, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 0.5, 12), simMat(T, 0xe94f4f, 0.4))),
      drawn = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0x33415c })),
      whole = new T.LineLoop(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ color: 0x33415c, transparent: true, opacity: 0.35 }),
      ),
      pencil = new T.Group(),
      sun = new T.Group(),
      planet = sp2Ball(T, 0.2, 0x3f8cff),
      pinNames = [S.label("Pin", [0, 0, 0], 0.6), S.label("Pin", [0, 0, 0], 0.6)],
      threadName = S.label("Thread (24 cm)", [0, 0, 0], 0.7),
      penName = S.label("Pencil", [0, 0, 0], 0.65),
      lineName = S.label("Pencil line", [0, 0, 0], 0.55);
    S.label("Paper", [-3.6, 4.1, 0.1], 0.6);
    pencil.add(
      simAt(new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1.5, 8), simMat(T, 0xf2b632, 0.6)), 0, 0, 0.95),
      simAt(new T.Mesh(new T.ConeGeometry(0.09, 0.25, 8), simMat(T, 0x2b2b2b, 0.6)), 0, 0, 0.1),
    );
    pencil.children[0].rotation.x = Math.PI / 2;
    pencil.children[1].rotation.x = -Math.PI / 2;
    pencil.rotation.set(-0.8, 0.5, 0); // the pencil leans, so that it can be seen from the front
    sun.add(sp2Ball(T, 0.3, 0xffc83d, true), spaceGlow(T, 0xffb040, 1.4));
    whole.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(128 * 3), 3));
    whole.frustumCulled = false;
    for (const p of pins) p.rotation.x = Math.PI / 2;
    scene.add(
      ...rods,
      ...pins,
      drawn,
      whole,
      pencil,
      sun,
      planet,
      simAt(new T.Mesh(new T.BoxGeometry(9.4, 9.4, 0.2), simMat(T, 0xf3ead7, 0.9)), 0, 0, -0.12),
    );
    sp2View(S, [0, 0, 0], [0, -2.3, 15.4], 5, 30);
    let apart = 6, // cm between the pins
      round = 60,
      sky = false;
    const draw = () => {
      const c = apart / 6,
        a = PINS_LOOP / 2 - c,
        b = Math.sqrt(a * a - c * c),
        // the pencil goes round evenly; a planet follows Kepler's rule and is quickest when nearest the Sun
        E = sky ? sp2Kepler(round * DEG, c / a) : round * DEG,
        P = new T.Vector3(a * Math.cos(E), b * Math.sin(E), 0.06),
        F = [new T.Vector3(c, 0, 0.06), new T.Vector3(-c, 0, 0.06)],
        at = whole.geometry.attributes.position,
        line = [];
      for (let i = 0; i < 128; i++)
        at.setXYZ(i, a * Math.cos((i / 128) * 6.2832), b * Math.sin((i / 128) * 6.2832), 0.01);
      at.needsUpdate = true;
      for (let i = 0; i <= 64; i++) line.push([a * Math.cos((i / 64) * E), b * Math.sin((i / 64) * E), 0.02]);
      simReshape(drawn, simPipe(T, line, 0.035, 128));
      drawn.visible = E > 0.02;
      simLay(T, rods[0], F[0], P);
      simLay(T, rods[1], P, F[1]);
      simLay(T, rods[2], F[1], F[0]);
      pins.forEach((p, i) => {
        p.position.set(F[i].x, 0, 0.25);
        pinNames[i].position.set(F[i].x + (i ? 0.5 : -0.5), i ? 0.7 : -0.7, 0.3);
        pinNames[i].userData.set(sky ? (i ? "Empty spot" : "Sun") : "Pin");
      });
      pencil.position.copy(P);
      // names sit on the outside of the oval, away from the thread
      const out = new T.Vector3(P.x / a, P.y / b, 0).normalize();
      penName.position.set(P.x + out.x * 0.9, P.y + out.y * 0.9, 0.3);
      penName.userData.set(sky ? "Planet" : "Pencil");
      lineName.visible = E > 1.4;
      lineName.userData.set(sky ? "Planet's path" : "Pencil line");
      lineName.position.set(a * Math.cos(E / 2) * 1.12, b * Math.sin(E / 2) * 1.16 + 0.15, 0.3);
      threadName.visible = !sky;
      threadName.position.set((F[0].x + P.x) / 2, (F[0].y + P.y) / 2 + 0.55, 0.3);
      planet.position.copy(P);
      sun.position.set(c, 0, 0.3);
      pencil.visible = pins[0].visible = !sky;
      sun.visible = planet.visible = sky;
      const [d1, d2] = [P.distanceTo(F[0]) * 3, P.distanceTo(F[1]) * 3];
      S.say(
        sky
          ? `A planet's path is this same ellipse: the Sun at one pin, nothing at the other. It moves fastest when nearest the Sun. ${apart < 1.1 ? "Now it is almost a circle, like real paths." : "Real paths are rounder: slide the pins close."} Gravity holds a planet, not thread.`
          : `Pins ${apart} cm apart. The two thread pieces add up to ${d1.toFixed(1)} + ${d2.toFixed(1)} = ${(d1 + d2).toFixed(1)} cm wherever the pencil goes, so it draws an ellipse. ${apart < 0.3 ? "Pins together: a circle." : "Farther pins make a thinner oval."}`,
      );
    };
    S.slider("Pins apart", [0, 10.5, apart, 0.5], " cm", (v) => {
      apart = v;
      draw();
    });
    const roundS = S.slider("Go round", [0, 360, round, 1], "°", (v) => {
      round = v;
      draw();
    });
    sp2Run(S, roundS, () => round, 40, 360, true);
    S.toggle("Make it a planet's path", false, (on) => {
      sky = on;
      draw();
    });
  },
};

// ---- Sixteen sunrises (day-night-seasons.day-and-night) -----------------------------------------------------------------
const STATION_EARTH = 3; // how big the Earth is drawn
const STATION_PATH = STATION_EARTH * (1 + 400 / 6371); // the station flies about 400 km up: drawn to the same scale
const STATION_LAP = 92 / 60; // hours for one lap
const STATION_TILT = 51.6 * DEG; // how far the station's path leans from the equator
const STATION_CITY = [12.97, 77.6]; // Bengaluru
// the station's place at an hour: it starts just before it comes out of the Earth's shadow. The Sun is far off to the left.
const stationSpot = (h) => {
  const a = Math.PI + Math.asin(STATION_EARTH / STATION_PATH) - 0.03 + (h / STATION_LAP) * 6.2832;
  return [
    -STATION_PATH * Math.cos(a),
    STATION_PATH * Math.sin(a) * Math.sin(STATION_TILT),
    STATION_PATH * Math.sin(a) * Math.cos(STATION_TILT),
  ];
};
// in sunlight unless it is behind the Earth, inside the Earth's shadow
const stationLit = (h) => {
  const [x, y, z] = stationSpot(h);
  return x < 0 || Math.hypot(y, z) > STATION_EARTH;
};
SIMS["sixteen-sunrises"] = {
  title: "Sixteen sunrises in one day",
  run(S) {
    const { T, scene } = S,
      earth = new T.Mesh(new T.SphereGeometry(STATION_EARTH, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      city = sp2Ball(T, 0.09, 0xff5fa2, true),
      station = new T.Group(),
      glow = spaceGlow(T, 0xffe08a, 1.3),
      ring = [],
      stationName = S.label("Station", [0, 0, 0], 0.7),
      cityName = S.label("Bengaluru", [0, 0, 0], 0.65),
      // how far the Earth has turned by an hour: a quarter turn in six hours
      turnAt = (h) => (h + 3) * 15 * DEG,
      cityLit = (h) => {
        const p = onEarth(T, ...STATION_CITY, 1).applyAxisAngle(new T.Vector3(0, 1, 0), turnAt(h) + cityTurn);
        return p.x < 0;
      },
      // the turn that puts Bengaluru where night ends (the back of the picture) three hours into the scene
      home = onEarth(T, ...STATION_CITY, 1),
      cityTurn = Math.atan2(home.z, home.x);
    for (let i = 0; i < 128; i++) {
      const [x, y, z] = stationSpot((i / 128) * STATION_LAP);
      ring.push(new T.Vector3(x, y, z));
    }
    station.add(
      new T.Mesh(new T.BoxGeometry(0.16, 0.08, 0.08), new T.MeshBasicMaterial({ color: 0xffffff })),
      new T.Mesh(new T.BoxGeometry(0.05, 0.02, 0.4), new T.MeshBasicMaterial({ color: 0x6fb0ff })),
      glow,
    );
    city.position.copy(onEarth(T, ...STATION_CITY, STATION_EARTH * 1.01));
    earth.add(city);
    S.sun.position.set(-12, 0, 0);
    S.ambient.intensity = 0.3;
    for (const y of [-2, 0, 2])
      scene.add(new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(-6.4, y, 0), 1.6, 0xffc83d, 0.45, 0.25));
    scene.add(
      spaceStars(T, 70),
      earth,
      station,
      new T.LineLoop(
        new T.BufferGeometry().setFromPoints(ring),
        new T.LineBasicMaterial({ color: 0xcfd8f0, transparent: true, opacity: 0.55 }),
      ),
    );
    S.label("Sunlight", [-5.4, 2.9, 0], 0.7);
    S.label("Earth", [0, -0.2, STATION_EARTH + 0.5], 0.8);
    S.label("Day side", [-2, 1.5, STATION_EARTH * 0.6], 0.55);
    S.label("Night side", [2.1, 1.5, STATION_EARTH * 0.6], 0.55);
    S.label(
      "Station's path",
      [0, STATION_PATH * Math.sin(STATION_TILT) + 0.6, STATION_PATH * Math.cos(STATION_TILT) + 0.3],
      0.6,
    );
    sp2View(S, [-0.4, 0, 0], [1.5, 3.8, 14.4], 5, 30);
    let hour = 0.3,
      more = false;
    const draw = () => {
      const [x, y, z] = stationSpot(hour),
        lit = stationLit(hour);
      earth.rotation.y = turnAt(hour) + cityTurn;
      station.position.set(x, y, z);
      glow.material.color.set(lit ? 0xffe08a : 0x5b6f9c);
      stationName.position.set(x * 1.12, y * 1.12 + 0.3, z * 1.12);
      stationName.userData.set(lit ? "Station: day" : "Station: night");
      const c = onEarth(T, ...STATION_CITY, STATION_EARTH * 1.2).applyAxisAngle(
        new T.Vector3(0, 1, 0),
        earth.rotation.y,
      );
      cityName.position.copy(c);
      cityName.visible = c.z > -0.5;
      const rises = sp2Rises(stationLit, hour),
        cityRises = sp2Rises(cityLit, hour);
      S.say(
        `${Math.floor(hour)} h ${String(Math.round((hour % 1) * 60) % 60).padStart(2, "0")} min: the station has seen ${sp2Times(rises, "sunrise")}; Bengaluru, riding the turning Earth, ${cityRises ? sp2Times(cityRises, "sunrise") : "none yet"}. The station goes round in about 92 minutes: an hour of day, half an hour of night. ${
          more
            ? "In 24 hours the crew see 15 or 16 sunrises. Shubhanshu Shukla of India lived there for about two and a half weeks in 2025."
            : "Station drawn too big; its height is to scale."
        }`,
      );
    };
    const hourS = S.slider("Hours", [0, 24, hour, 0.01], " h", (v) => {
      hour = v;
      draw();
    });
    sp2Run(S, hourS, () => hour, 0.22, 24, true);
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
  },
};

// ---- The day's length on rings (day-night-seasons.seasons) --------------------------------------------------------------
const RINGS_EARTH = 3; // how big the Earth is drawn
const RINGS_LON = 78; // the line of longitude through the middle of India, which the three Indian places lie near
// name and latitude
const RINGS_PLACES = [
  ["Arctic", 80],
  ["Srinagar", 34.1],
  ["Nagpur", 21.1],
  ["Kochi", 10],
];
SIMS["day-length-rings"] = {
  title: "The length of the day, on rings",
  run(S) {
    const { T, scene } = S,
      lean = new T.Group(),
      earth = new T.Mesh(new T.SphereGeometry(RINGS_EARTH, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      gold = new T.MeshBasicMaterial({ color: 0xffd23f }),
      blue = new T.MeshBasicMaterial({ color: 0x3550a8 }),
      places = RINGS_PLACES.map(([name, lat]) => {
        const p = {
          lat,
          name,
          day: new T.Mesh(new T.BufferGeometry(), gold),
          night: new T.Mesh(new T.BufferGeometry(), blue),
          dot: sp2Ball(T, 0.1, 0xffffff, true),
          label: S.label(name, [0, 0, 0], 0.6),
        };
        p.dot.position.copy(onEarth(T, lat, RINGS_LON, RINGS_EARTH * 1.02));
        earth.add(p.dot);
        lean.add(p.day, p.night);
        return p;
      }),
      home = onEarth(T, 0, RINGS_LON, 1),
      noonTurn = Math.atan2(home.z, home.x) - Math.PI, // the turn that puts India on the side facing the Sun
      // a part of a place's ring, between two hours of its day (noon faces the Sun, on the left)
      arc = (lat, from, to) => {
        const pts = [],
          r = RINGS_EARTH * 1.02;
        for (let i = 0; i <= 48; i++) {
          const a = Math.PI + (from + ((to - from) * i) / 48 - 12) * 15 * DEG;
          pts.push([
            r * Math.cos(lat * DEG) * Math.cos(a),
            r * Math.sin(lat * DEG),
            -r * Math.cos(lat * DEG) * Math.sin(a),
          ]);
        }
        return simPipe(T, pts, 0.035, 96);
      };
    lean.add(
      earth,
      simRod(
        T,
        [0, -RINGS_EARTH - 0.6, 0],
        [0, RINGS_EARTH + 0.6, 0],
        0.03,
        new T.MeshBasicMaterial({ color: 0xffffff }),
      ),
    );
    S.sun.position.set(-12, 0, 0);
    S.ambient.intensity = 0.16;
    for (const y of [-2, 0, 2])
      scene.add(new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(-6.6, y, 0), 1.6, 0xffc83d, 0.45, 0.25));
    scene.add(spaceStars(T, 70), lean);
    S.label("Sunlight", [-5.6, 2.9, 0], 0.7);
    const axisName = S.label("Earth's axis", [0, 0, 0], 0.55);
    sp2View(S, [-0.4, 0, 0], [0.6, 2.4, 14.2], 5, 30);
    let day = 171,
      hour = 9;
    const draw = () => {
      const dec = sunDecl(day);
      lean.rotation.z = dec * DEG;
      axisName.position.set(
        -Math.sin(dec * DEG) * (RINGS_EARTH + 0.9) - 1.7,
        Math.cos(dec * DEG) * (RINGS_EARTH + 0.9) - 0.2,
        0,
      ); // only the part of the Earth's lean that points at the Sun matters for the day's length
      earth.rotation.y = noonTurn + (hour - 12) * 15 * DEG;
      const hours = places.map((p) => {
        const light = daylight(p.lat, dec);
        simReshape(p.day, arc(p.lat, 12 - light / 2, 12 + light / 2));
        simReshape(p.night, arc(p.lat, 12 + light / 2, 36 - light / 2));
        p.day.visible = light > 0.05;
        p.night.visible = light < 23.95;
        p.label.userData.set(`${p.name} ${light.toFixed(1)} h`);
        p.label.position
          .set(0.9, RINGS_EARTH * Math.sin(p.lat * DEG) + 0.32, RINGS_EARTH * 1.03 * Math.cos(p.lat * DEG))
          .applyAxisAngle(new T.Vector3(0, 0, 1), dec * DEG);
        return light;
      });
      S.say(
        `${dateName(day)}: each place rides its own ring once a day. Gold is day, blue is night. ${
          Math.abs(dec) < 2
            ? "Today every ring is cut in half: 12 hours of light everywhere."
            : `The ${dec > 0 ? "north" : "south"} end leans to the Sun, so northern rings have ${dec > 0 ? "more gold: long days" : "more blue: short days"}.`
        } Kochi ${hours[3].toFixed(1)} hours; the Arctic ${hours[0].toFixed(0)} hours. (Counted from the Sun's middle at the horizon.)`,
      );
    };
    sunDaySlider(S, "Day of the year", day, (v) => {
      day = v;
      draw();
    });
    const hourS = sunSlider(S, "Sun time in India", [0, 24, hour, 0.1], earthClock, (v) => {
      hour = v;
      draw();
    });
    sp2Run(S, hourS, () => hour, 1.5, 24, true);
  },
};
