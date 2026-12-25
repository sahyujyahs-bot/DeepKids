/* 3D scenes about the very small, space and light in space: the two-gap test, light as dots and stripes, half-life,
   a four-direction cube, a triangle on a ball, a galaxy's spin, fireflies in step, sunlight thinning, satellite heights,
   a planet's dip in starlight, stars by day and Mars looping back (list: app/content/3d_sims, batches 6 and 8 to 10).
   Engine: 12-sim-engine.js. Borrowed pieces: mechText (12-sims-mechanics.js), spaceDice, spaceDots, spaceStars, spaceGlow
   and spacePlay (12-sims-space.js), earthSkin, onEarth, DEG, EARTH_KM and EARTH_GM (12-sims-seasons.js). */

// ---- Pieces the scenes here share --------------------------------------------------------------------------------------
// the colour the eye sees for light of a wavelength (in nanometres), as [red, green, blue] from 0 to 1 (a rough match)
const quantumHue = (nm) => {
  const k = (a, b) => Math.max(0, Math.min(1, (nm - a) / (b - a)));
  return nm < 490
    ? [0.5 * (1 - k(400, 440)), k(440, 490), 1]
    : nm < 580
      ? [k(510, 580), 1, 1 - k(490, 510)]
      : [1, 1 - k(580, 645), 0];
};
const quantumCss = ([r, g, b], a = 1) =>
  `rgba(${Math.round(r * 255)},${Math.round(g * 255)},${Math.round(b * 255)},${a})`;

// ---- The two-gap bench: a source, a wall with two gaps and a screen ------------------------------------------------------
const GAP_Z = 0.6; // each gap is this far to the side of the middle of the wall
const GAP_FAR = 4; // from the wall to the screen
const GAP_SOURCE = -3.5; // where the source stands (the wall is at 0)
const GAP_HALF = 3; // half the width of the screen
const GAP_BALL = (GAP_Z * (GAP_FAR - GAP_SOURCE)) / -GAP_SOURCE; // where a ball going straight through a gap lands
// how much arrives at a place z on the screen (0 to 1). kind: "balls" (straight through), "waves" (the two fans of
// ripples add and cancel) or "watched" (each gap's fan counted alone, so nothing cancels); open: which gaps are open;
// wave: the length of one ripple
const gapChance = (z, open, wave, kind) => {
  const gaps = [-GAP_Z, GAP_Z].filter((_, i) => open[i]),
    k = (2 * Math.PI) / wave;
  if (kind === "balls")
    return gaps.reduce((s, g) => s + Math.exp(-((z - Math.sign(g) * GAP_BALL) ** 2) / (2 * 0.25 ** 2)), 0);
  let re = 0,
    im = 0,
    alone = 0;
  for (const g of gaps) {
    const r = Math.hypot(GAP_FAR, z - g),
      fan = Math.exp(-((z - g) ** 2) / (2 * 1.5 ** 2)) / Math.sqrt(r / GAP_FAR);
    re += Math.cos(k * r) * fan;
    im += Math.sin(k * r) * fan;
    alone += fan * fan;
  }
  return (kind === "watched" ? alone : re * re + im * im) / 4;
};
// builds the bench and gives its state st: change st.kind ("balls", "waves", "quanta"), st.open, st.watch, st.wave,
// st.rate (how many a second), st.colour ([r, g, b] of a dot) and st.ripples (draw the ripple picture on the floor), then
// call st.clear(); st.send(n) lands n at once; st.landed counts the dots. told() is called when the count changes.
function gapBench(S, say) {
  const { T, scene, camera } = S,
    dice = spaceDice(11),
    st = {
      kind: "quanta",
      open: [true, true],
      watch: false,
      wave: 0.3,
      rate: 40,
      colour: [0.6, 1, 0.7],
      ripples: false,
      sourceName: "Electron gun",
      dotsName: "Dots: electrons",
      gapName: "Gap",
    },
    screen = simSheet(T, GAP_HALF * 2, 3, 384),
    floor = simSheet(T, 8, GAP_HALF * 2, 160),
    pixels = floor.g.createImageData(floor.W, floor.H),
    wallColour = 0x8f7a5c,
    wallAt = (z0, z1, color = wallColour) =>
      simShape(T, new T.BoxGeometry(0.14, 0.9, z1 - z0), color, [0, 0.45, (z0 + z1) / 2]),
    shutters = [-GAP_Z, GAP_Z].map((z) => wallAt(z - 0.16, z + 0.16, 0xd9534f)),
    eyes = [-GAP_Z, GAP_Z].map((z) =>
      simShape(T, new T.BoxGeometry(0.3, 0.3, 0.3), 0x7fe0ff, [0.2, 1.1, z], { emissive: 0x2a7fa0 }),
    ),
    source = simShape(T, new T.CylinderGeometry(0.28, 0.34, 0.5, 20), 0xc9ced8, [GAP_SOURCE, 0.3, 0]),
    marbles = Array.from({ length: 12 }, () =>
      simShape(T, new T.SphereGeometry(0.11, 12, 8), 0xff9d3c, [GAP_SOURCE, 0.35, 0]),
    ),
    flights = []; // marbles on their way: { ball, z (where it lands), t }
  let owed = 0,
    flash = 0;
  screen.mesh.rotation.y = -Math.PI / 2;
  screen.mesh.position.set(GAP_FAR, 1.7, 0);
  floor.mesh.rotation.x = -Math.PI / 2;
  floor.mesh.position.y = 0.02;
  source.rotation.z = Math.PI / 2;
  const ground = simShape(T, new T.BoxGeometry(8.4, 0.2, GAP_HALF * 2 + 0.4), 0x1b2238, [0, -0.1, 0]);
  scene.add(ground, floor.mesh, screen.mesh, source, ...shutters, ...eyes, ...marbles);
  scene.add(wallAt(-GAP_HALF, -GAP_Z - 0.16), wallAt(-GAP_Z + 0.16, GAP_Z - 0.16), wallAt(GAP_Z + 0.16, GAP_HALF));
  S.label("Screen", [GAP_FAR, 3.95, 0], 0.95);
  S.label("Wall", [0, 0.45, -2.2], 0.85);
  const sourceTag = S.label("", [GAP_SOURCE, 1.0, 0], 0.8),
    dotsTag = S.label("", [GAP_FAR, 0.15, 0], 0.8),
    gapTags = [-GAP_Z, GAP_Z].map((z) => S.label("Gap", [0, 1.1, z], 0.75)),
    detector = S.label("Detector", [0.2, 1.9, 0], 0.8),
    marbleTag = S.label("Marble", [GAP_SOURCE + 2, 0.9, 0], 0.75),
    rippleTag = S.label("Water ripples", [-1.6, 0.3, -2.6], 0.8),
    unseen = S.label("Unseen path", [3, 0.2, 2.1], 0.75),
    count = mechText(S, [-4, 4.6, 0], 0.008, 1, true);
  camera.position.set(-9.6, 9.4, 2.8);
  S.orbit.target.set(0.5, -1.0, 0);
  S.orbit.minDistance = 5;
  S.orbit.maxDistance = 18;
  S.orbit.maxPolarAngle = Math.PI * 0.48;
  S.ambient.intensity = 1.5;
  const told = () => {
    count.set(st.kind === "waves" ? [] : [`Landed: ${st.landed}`]);
    say();
  };
  const how = () => (st.kind === "balls" ? "balls" : st.kind === "quanta" && st.watch ? "watched" : "waves"),
    zToPx = (z) => ((z + GAP_HALF) / (GAP_HALF * 2)) * screen.W;
  // the ripple picture on the floor at a moment t: straight crests come to the wall, and a fan spreads from each open gap
  const drawRipples = (t) => {
    const k = (2 * Math.PI) / st.wave,
      gaps = [-GAP_Z, GAP_Z].filter((_, i) => st.open[i]),
      d = pixels.data;
    for (let r = 0, p = 0; r < floor.H; r++) {
      const z = -GAP_HALF + ((r + 0.5) / floor.H) * GAP_HALF * 2;
      for (let c = 0; c < floor.W; c++, p += 4) {
        const x = -4 + ((c + 0.5) / floor.W) * 8;
        let v = 0;
        if (x < 0) v = Math.cos(k * x - t) * 0.6;
        else
          for (const g of gaps)
            v += Math.cos(k * Math.hypot(x, z - g) - t) / Math.sqrt(Math.hypot(x, z - g) + 0.25) / 2;
        const lit = Math.max(0, Math.min(1, 0.5 + v * 0.6));
        d[p] = 20 + lit * 150;
        d[p + 1] = 50 + lit * 180;
        d[p + 2] = 110 + lit * 145;
        d[p + 3] = 255;
      }
    }
    floor.g.putImageData(pixels, 0, 0);
    floor.done();
  };
  const land = (z) => {
    screen.g.fillStyle = quantumCss(st.colour, 0.85);
    screen.g.beginPath();
    screen.g.arc(zToPx(z), 8 + dice() * (screen.H - 16), 3.4, 0, 6.3);
    screen.g.fill();
    st.landed++;
  };
  // one more leaves the source: where it will land is drawn by chance from how much arrives at each place
  const sendOne = (fly) => {
    if (!st.open[0] && !st.open[1]) return;
    let z;
    do z = (dice() * 2 - 1) * GAP_HALF;
    while (dice() > gapChance(z, st.open, st.wave, how()));
    const ball = fly && st.kind === "balls" && marbles.find((m) => !flights.some((f) => f.ball === m));
    if (ball) flights.push({ ball, z, t: 0 });
    else land(z);
  };
  st.send = (n) => {
    for (let i = 0; i < n; i++) sendOne(false);
    screen.done();
    told();
  };
  st.clear = () => {
    const g = screen.g;
    st.landed = 0;
    owed = 0;
    flights.length = 0;
    g.fillStyle = "#0b1020";
    g.fillRect(0, 0, screen.W, screen.H);
    if (st.kind === "waves")
      for (let x = 0; x < screen.W; x++) {
        // ripples do not land as dots: the screen shows how strongly the water moves at each place
        const lit = gapChance((x / screen.W) * 2 * GAP_HALF - GAP_HALF, st.open, st.wave, "waves");
        g.fillStyle = quantumCss([0.35 + lit * 0.65, 0.6 + lit * 0.4, 1], Math.min(1, lit * 1.6));
        g.fillRect(x, 0, 1, screen.H);
      }
    g.strokeStyle = "#5b6788";
    g.lineWidth = 4;
    g.strokeRect(2, 2, screen.W - 4, screen.H - 4);
    screen.done();
    shutters.forEach((m, i) => (m.visible = !st.open[i]));
    gapTags.forEach((tag, i) => tag.userData.set(st.open[i] ? st.gapName : "Shut"));
    sourceTag.userData.set(st.sourceName);
    dotsTag.userData.set(st.dotsName);
    dotsTag.visible = st.kind !== "waves";
    marbleTag.visible = st.kind === "balls";
    rippleTag.visible = st.kind === "waves" || st.ripples;
    detector.visible = st.kind === "quanta" && st.watch;
    eyes.forEach((m) => (m.visible = st.kind === "quanta" && st.watch));
    floor.mesh.visible = st.kind === "waves" || st.ripples;
    marbles.forEach((m) => (m.visible = false));
    unseen.visible = st.kind === "quanta" && !st.ripples;
    if (floor.mesh.visible) drawRipples(0);
    told();
  };
  S.frame((dt, t) => {
    if (S.calm) return;
    if (floor.mesh.visible) drawRipples(t * 5);
    flash = Math.max(0, flash - dt * 6);
    source.scale.setScalar(1 + flash * 0.25);
    const before = st.landed;
    if (st.kind !== "waves") {
      owed = Math.min(owed + st.rate * dt, 40);
      for (; owed >= 1; owed--) sendOne(true), (flash = 1);
    }
    for (let i = flights.length - 1; i >= 0; i--) {
      const f = flights[i],
        gap = Math.sign(f.z) * GAP_Z;
      f.t += dt * 1.6;
      // straight from the source to the gap, then straight on to where it lands
      const x = GAP_SOURCE + f.t * (GAP_FAR - GAP_SOURCE);
      f.ball.visible = true;
      f.ball.position.set(x, 0.35, x < 0 ? gap * (1 - x / GAP_SOURCE) : gap + (f.z - gap) * (x / GAP_FAR));
      if (f.t >= 1) {
        f.ball.visible = false;
        flights.splice(i, 1);
        land(f.z);
      }
    }
    if (st.landed !== before) screen.done(), told();
  });
  return st;
}
const gapsOpenWords = (open) => (open[0] && open[1] ? "both gaps" : open[0] || open[1] ? "one gap" : "no gap");

SIMS["two-gap-test"] = {
  title: "The two-gap test",
  run(S) {
    const say = () => {
      const both = st.open[0] && st.open[1],
        none = !st.open[0] && !st.open[1];
      S.say(
        none
          ? "Both gaps are shut, so nothing reaches the screen. Open a gap."
          : st.kind === "balls"
            ? `Marbles go straight through ${gapsOpenWords(st.open)} and pile up ${both ? "in two heaps, one behind each gap" : "in one heap behind the open gap"}. No stripes.`
            : st.kind === "waves"
              ? both
                ? "Ripples spread from both gaps and cross. Crest meets crest: strong (bright). Crest meets trough: still (dark). That makes stripes."
                : "One gap makes one fan of ripples. Nothing crosses, so there are no stripes."
              : st.watch
                ? "A detector notes which gap each electron used, and the stripes vanish! A machine is enough. Why, scientists still argue."
                : both
                  ? "Each electron lands as one dot, yet the dots build stripes like ripples. Nobody has seen the way there. (Not to scale.)"
                  : "One gap open: the electrons make one wide band, no stripes. Open both gaps again.",
      );
    };
    const st = gapBench(S, say),
      pick = (kind, colour, sourceName, dotsName) => () => {
        Object.assign(st, { kind, colour, sourceName, dotsName });
        st.clear();
        if (S.calm) st.send(300);
      };
    S.buttons([
      ["Marbles", pick("balls", [1, 0.65, 0.25], "Marble gun", "Dots: marbles")],
      ["Ripples", pick("waves", [0.6, 0.8, 1], "Wave maker", "")],
      ["Electrons", pick("quanta", [0.6, 1, 0.7], "Electron gun", "Dots: electrons")],
    ]);
    S.slider("How many each second", [1, 200, 40, 1], "", (v) => (st.rate = v));
    const gap = (i) => (on) => {
      st.open[i] = on;
      st.clear();
    };
    S.toggle("Left gap open", true, gap(0));
    S.toggle("Right gap open", true, gap(1));
    S.toggle("Detector at the gaps (electrons)", false, (on) => {
      st.watch = on;
      st.clear();
    });
    S.buttons([
      ["Send 200", () => st.send(200)],
      ["Clear the screen", () => st.clear()],
    ]);
    st.send(250);
  },
};

SIMS["light-dots-stripes"] = {
  title: "Light: dots that build stripes",
  run(S) {
    let nm = 650;
    const say = () => {
      const both = st.open[0] && st.open[1];
      S.say(
        !st.open[0] && !st.open[1]
          ? "Both slits are shut, so no light reaches the screen. Open a slit."
          : st.ripples
            ? "The floor shows a water-ripple picture of the pattern. It is not light itself, and no packet rides along it like a ball."
            : !both
              ? "One slit: a wide band, no stripes. Light now lands where the dark stripes were: with two slits, light plus light made darkness."
              : st.landed < 400
                ? "Very dim light lands as single dots (packets called photons). Nobody can say where the next one lands. Turn the brightness up."
                : `Thousands of dots build bright and dark stripes, as waves do. ${nm > 600 ? "Red has longer waves: wider stripes." : nm < 480 ? "Blue and violet have shorter waves: closer stripes." : "Try red and violet."} (Slits drawn far too big.)`,
      );
    };
    const st = gapBench(S, say);
    Object.assign(st, { sourceName: "Lamp", dotsName: "Dots of light", gapName: "Slit" });
    S.slider("Brightness (dots each second)", [1, 300, 4, 1], "", (v) => (st.rate = v));
    S.slider("Colour (wavelength)", [400, 700, 650, 10], " nm", (v) => {
      nm = v;
      st.wave = (0.3 * v) / 550;
      st.colour = quantumHue(v);
      st.clear();
      if (S.calm) st.send(60);
    });
    const slit = (i) => (on) => {
      st.open[i] = on;
      st.clear();
    };
    S.toggle("Left slit open", true, slit(0));
    S.toggle("Right slit open", true, slit(1));
    S.toggle("Show a ripple picture", false, (on) => {
      st.ripples = on;
      st.clear();
    });
    S.buttons([
      ["Send 1000", () => st.send(1000)],
      ["Clear the screen", () => st.clear()],
    ]);
    st.send(60);
  },
};

// ---- Half-life: a crowd of unstable nuclei ------------------------------------------------------------------------------
const HALF_COLS = 20; // nuclei in one row of the tray
const HALF_SPAN = 6; // how many half-lives the graph has room for
SIMS["half-life-box"] = {
  title: "Half and half again",
  run(S) {
    const { T, scene, camera } = S,
      most = 300,
      fresh = new T.Color(0xffc83d),
      changed = new T.Color(0x5b6aa6),
      tray = new T.Group(),
      balls = new T.InstancedMesh(new T.SphereGeometry(0.14, 12, 8), new T.MeshBasicMaterial(), most),
      ring = new T.Mesh(new T.TorusGeometry(0.24, 0.045, 8, 24), new T.MeshBasicMaterial({ color: 0xff5fa2 })),
      graph = simSheet(T, 8.6, 3.8, 512),
      hud = mechText(S, [-4, 5, 0], 0.009, 2, true),
      spot = (i) => [((i % HALF_COLS) - (HALF_COLS - 1) / 2) * 0.37, 0.16, (Math.floor(i / HALF_COLS) - 7) * 0.37],
      m4 = new T.Matrix4();
    let dice = spaceDice(5),
      n = most,
      alive = [],
      left = 0,
      time = 0, // in half-lives
      halfLife = 3,
      shake = false,
      history = [];
    ring.rotation.x = Math.PI / 2;
    tray.add(balls, ring, simShape(T, new T.BoxGeometry(7.8, 0.1, 5.9), 0x1b2238, [0, -0.05, 0]));
    graph.mesh.position.set(0.5, 2.9, -3.4);
    graph.mesh.rotation.x = -0.35;
    scene.add(tray, graph.mesh);
    const watchName = S.label("Watch this one", [0, 0.8, 0], 0.8);
    S.label("Yellow: waiting", [-2.4, 0.2, -2.95], 0.7);
    S.label("Dark: changed", [2.4, 0.2, -2.95], 0.7);
    S.label("Nuclei left", [0.5, 5.1, -3.8], 0.8);
    S.label("Dashed: exact", [5.6, 3.7, -3.4], 0.65);
    S.label("Gold: crowd", [5.6, 2.9, -3.4], 0.65);
    camera.position.set(0, 7.8, 12);
    S.orbit.target.set(0, 0.3, -0.3);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.48;
    const draw = () => {
      const g = graph.g,
        [x0, y0, w, h] = [58, 26, graph.W - 74, graph.H - 70],
        px = (t) => x0 + (t / HALF_SPAN) * w,
        py = (c) => y0 + h - (c / n) * h;
      for (let i = 0; i < n; i++) balls.setColorAt(i, alive[i] ? fresh : changed);
      balls.instanceColor.needsUpdate = true;
      g.clearRect(0, 0, graph.W, graph.H);
      g.fillStyle = "rgba(8,14,32,.82)";
      g.fillRect(0, 0, graph.W, graph.H);
      g.font = "600 17px sans-serif";
      g.textAlign = "center";
      g.lineWidth = 1;
      for (let k = 0; k <= HALF_SPAN; k++) {
        g.strokeStyle = "rgba(255,255,255,.22)";
        g.beginPath();
        g.moveTo(px(k), y0);
        g.lineTo(px(k), y0 + h);
        g.stroke();
        g.fillStyle = "#cfd8f5";
        g.fillText(k, px(k), y0 + h + 19);
      }
      g.fillText("time, counted in half-lives", x0 + w / 2, graph.H - 6);
      g.textAlign = "right";
      [
        [1, "all"],
        [0.5, "half"],
        [0.25, "¼"],
      ].forEach(([f, word]) => {
        g.beginPath();
        g.moveTo(x0, py(n * f));
        g.lineTo(x0 + w, py(n * f));
        g.stroke();
        g.fillText(word, x0 - 6, py(n * f) + 6);
      });
      // the dashed line is exact halving; the bright line is what this crowd really did
      g.setLineDash([6, 6]);
      g.strokeStyle = "#8fb4ff";
      g.lineWidth = 2;
      g.beginPath();
      for (let t = 0; t <= HALF_SPAN; t += 0.1) g.lineTo(px(t), py(n * 0.5 ** t));
      g.stroke();
      g.setLineDash([]);
      g.strokeStyle = "#ffc83d";
      g.lineWidth = 3.5;
      g.beginPath();
      history.forEach(([t, c]) => g.lineTo(px(t), py(c)));
      g.stroke();
      graph.done();
      hud.set([`Left: ${left} of ${n}`, `Time: ${time.toFixed(1)} half-lives`]);
      const w0 = alive[watch()];
      ring.material.color.set(w0 ? 0xff5fa2 : 0x8a93b8);
      watchName.userData.set(w0 ? "Watch this one" : "Changed!");
      S.say(
        time >= HALF_SPAN
          ? `After ${HALF_SPAN} half-lives, ${left} of ${n} are left. Press "Again": it halves on time once more, but different nuclei go first.`
          : `${shake ? "Shaking changes nothing. " : ""}Nobody can say when one nucleus will change, yet each half-life about half of those left do. (A model: real nuclei are not balls.)`,
      );
    };
    const watch = () => Math.min(n - 1, 7 * HALF_COLS + 9) % n;
    // time moves on by dt half-lives: each nucleus still unchanged has the same chance, whatever happened before
    const step = (dt) => {
      const chance = 1 - 0.5 ** dt;
      for (let i = 0; i < n; i++) if (alive[i] && dice() < chance) (alive[i] = false), left--;
      time += dt;
      history.push([time, left]);
    };
    const restart = () => {
      dice = spaceDice(5 + n);
      alive = Array(n).fill(true);
      left = n;
      time = 0;
      history = [[0, n]];
      balls.count = n;
      for (let i = 0; i < n; i++) balls.setMatrixAt(i, m4.makeTranslation(...spot(i)));
      balls.instanceMatrix.needsUpdate = true;
      const [x, , z] = spot(watch());
      ring.position.set(x, 0.16, z);
      watchName.position.set(x, 0.85, z);
      if (S.calm) step(1);
      draw();
    };
    S.slider("Half-life", [1, 10, 3, 0.5], " s", (v) => (halfLife = v));
    S.slider("Start with", [20, most, most, 20], " nuclei", (v) => {
      n = v;
      restart();
    });
    const play = spacePlay(S, true);
    S.buttons([
      [
        "One half-life on",
        () => {
          if (time < HALF_SPAN) step(Math.min(1, HALF_SPAN - time));
          draw();
        },
      ],
      ["Again", restart],
    ]);
    S.toggle("Shake harder", false, (on) => {
      shake = on;
      draw();
    });
    S.frame((dt, t) => {
      const amp = S.calm ? 0 : shake ? 0.09 : 0.012;
      tray.position.set(Math.sin(t * 43) * amp, 0, Math.cos(t * 37) * amp);
      if (!play.on || time >= HALF_SPAN) return;
      step(Math.min(dt / halfLife, HALF_SPAN - time));
      draw();
    });
  },
};

// ---- Grow a shape: point, line, square, cube, and the shadow of a four-direction cube --------------------------------------
const GROW_NAMES = ["Point", "Line", "Square", "Cube", "Tesseract's shadow"];
const growCorners = (d) => 2 ** d;
const growEdges = (d) => (d * 2 ** d) / 2;
SIMS["grow-a-shape"] = {
  title: "Grow a shape, one direction at a time",
  run(S) {
    const { T, scene, camera } = S,
      shape = new T.Group(),
      corners = Array.from({ length: 16 }, () => simShape(T, new T.SphereGeometry(0.1, 14, 10), 0xffffff, [0, 0, 0])),
      edges = [],
      hud = mechText(S, [-3, 3, 0], 0.009, 3, true),
      up = new T.Vector3(0, 1, 0),
      v = new T.Vector3(),
      tags = ["Old shape: blue", "Copy: green", "New edges: orange", "Corner"].map((t) => S.label(t, [0, 0, 0], 0.7));
    for (let a = 0; a < 16; a++)
      for (let j = 0; j < 4; j++)
        if (!(a & (1 << j))) {
          const rod = simShape(T, new T.CylinderGeometry(0.035, 0.035, 1, 8), 0xffffff, [0, 0, 0]);
          edges.push({ a, b: a | (1 << j), j, rod });
          shape.add(rod);
        }
    shape.add(...corners);
    scene.add(shape);
    camera.position.set(3.6, 2.2, 8.6);
    S.orbit.target.set(0, -1.1, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 18;
    let dims = 4,
      slide = 1,
      turn = 30;
    // where corner number a sits: its bits say which way it lies along each direction. The newest direction is only
    // `slide` of the way grown. The fourth direction cannot be drawn, so it is shown the way a lamp casts a shadow:
    // corners further along it are drawn smaller and nearer the middle.
    const place = (a) => {
      const p = [0, 1, 2, 3].map((j) => (j >= dims ? 0 : (a & (1 << j) ? 1 : -1) * (j === dims - 1 ? slide : 1)));
      const t = dims === 4 ? turn * DEG : 0,
        [x, w] = [p[0] * Math.cos(t) - p[3] * Math.sin(t), p[0] * Math.sin(t) + p[3] * Math.cos(t)],
        f = 3 / (3 - w);
      return new T.Vector3(x * f, p[1] * f, p[2] * f);
    };
    const draw = () => {
      const top = 1 << dims,
        full = slide > 0.05 ? dims : Math.max(0, dims - 1),
        at = corners.map((_, a) => place(a));
      corners.forEach((c, a) => {
        c.visible = a < top;
        c.position.copy(at[a]);
        c.material.color.set(dims && a & (1 << (dims - 1)) ? 0x5fe0c0 : 0xffffff);
      });
      for (const { a, b, j, rod } of edges) {
        rod.visible = b < top && (j < dims - 1 || slide > 0.02);
        if (!rod.visible) continue;
        v.subVectors(at[b], at[a]);
        rod.position.addVectors(at[a], at[b]).multiplyScalar(0.5);
        rod.scale.y = v.length();
        rod.quaternion.setFromUnitVectors(up, v.normalize());
        rod.material.color.set(j === dims - 1 ? 0xffa23c : a & (1 << (dims - 1)) ? 0x5fe0c0 : 0x9db8ff);
      }
      hud.set([GROW_NAMES[full], `Corners: ${growCorners(full)}`, `Edges: ${growEdges(full)}`]);
      // names ride on the old shape, its copy and one new edge; with no direction grown yet only a corner is named
      const half = (on) => {
          const pts = at.filter((_, a) => a < top && !!(a & (1 << (dims - 1))) === on);
          return pts.reduce((m, p) => m.add(p), new T.Vector3()).multiplyScalar(1 / pts.length);
        },
        [oldAt, copyAt] = dims ? [half(false), half(true)] : [at[0], at[0]],
        grown = dims > 0 && slide > 0.3;
      // the two names move apart as the child sees the two shapes (to the side when they differ only in depth)
      const [right, high] = [0, 1].map((c) => new T.Vector3().setFromMatrixColumn(camera.matrixWorld, c)),
        gap = v.subVectors(oldAt, copyAt),
        away = right.multiplyScalar(gap.dot(right)).addScaledVector(high, gap.dot(high));
      away.length() < 0.5 ? away.set(1, 0, 0) : away.normalize();
      away.multiplyScalar(1.7);
      tags[0].position.copy(oldAt).add(away);
      tags[1].position.copy(copyAt).sub(away);
      tags[2].position
        .addVectors(at[0], at[1 << (dims - 1)] ?? at[0])
        .multiplyScalar(0.5)
        .add({ x: -1.7, y: 0, z: 0 });
      tags[3].position.copy(at[0]).add({ x: 0.6, y: -0.5, z: 0 });
      tags[0].visible = tags[1].visible = grown && dims > 1;
      tags[2].visible = grown;
      tags[3].visible = !grown || dims < 2;
      const was = Math.max(0, dims - 1);
      S.say(
        dims === 0
          ? "A point: no direction to move in. Slide it along a new direction and it draws a line."
          : `Slide the ${GROW_NAMES[was].toLowerCase()} along a new direction: old shape plus its copy plus new edges makes ${growEdges(was)} + ${growEdges(was)} + ${growCorners(was)} = ${growEdges(dims)} edges.${dims === 4 ? " A shadow only: the real four-direction cube cannot be held." : ""}`,
      );
    };
    S.slider("Slide along the new direction", [0, 1, 1, 0.05], "", (s) => {
      slide = s;
      draw();
    });
    const turner = S.slider("Turn through the 4th direction", [0, 360, 30, 1], "°", (a) => {
      turn = a;
      draw();
    });
    S.slider("Directions (dimensions)", [0, 4, 4, 1], "", (d) => {
      dims = d;
      draw();
    });
    const play = spacePlay(S, true);
    S.frame((dt) => {
      if (play.on && dims === 4) turner.set((turn + dt * 24) % 360);
    });
  },
};

// ---- A triangle on a ball ------------------------------------------------------------------------------------------------
const BALL_R = 2.5;
// a point on the ball: lat degrees up from the middle line, lon degrees round (0 faces the child)
const ballSpot = (T, lat, lon, r = BALL_R) =>
  new T.Vector3(
    Math.cos(lat * DEG) * Math.sin(lon * DEG) * r,
    Math.sin(lat * DEG) * r,
    Math.cos(lat * DEG) * Math.cos(lon * DEG) * r,
  );
SIMS["triangle-on-a-ball"] = {
  title: "A triangle on a ball",
  run(S) {
    const { T, scene, camera } = S,
      ball = simShape(T, new T.SphereGeometry(BALL_R, 48, 32), 0x2e5fa8, [0, 0, 0]),
      grid = new T.LineSegments(
        new T.WireframeGeometry(new T.SphereGeometry(BALL_R * 1.002, 12, 8)),
        new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.16 }),
      ),
      sides = [0xffc83d, 0xffc83d, 0xff7a59].map(
        (c) => new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: c })),
      ),
      walkers = [0, 1].map(() =>
        simShape(T, new T.SphereGeometry(0.14, 16, 12), 0xffffff, [0, 0, 0], { emissive: 0x888888 }),
      ),
      names = [
        S.label("Corner: 90°", [0, 0, 0], 0.7),
        S.label("Corner: 90°", [0, 0, 0], 0.7),
        S.label("", [0, BALL_R + 0.9, 0], 0.7),
      ],
      walkerNames = [S.label("Walker", [0, 0, 0], 0.7), S.label("Walker", [0, 0, 0], 0.7)],
      startName = S.label("Middle line", [0, 0, 0], 0.7),
      hud = mechText(S, [-3, 3.4, 0], 0.009, 3, true);
    scene.add(ball, grid, ...sides, ...walkers);
    S.label("Ball", [BALL_R + 0.9, -1.9, 0], 0.8);
    camera.position.set(0, 3.2, 11.6);
    S.orbit.target.set(0, -0.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    let gap = 90,
      walked = 30;
    const tube = (pts) => new T.TubeGeometry(new T.CatmullRomCurve3(pts), 48, 0.045, 6),
      line = (fn) => tube(Array.from({ length: 25 }, (_, i) => fn(i / 24)));
    const draw = () => {
      const lons = [-gap / 2, gap / 2],
        lat = (walked / 100) * 90,
        // how far apart the walkers are now, measured along the ball, against how far apart they started
        apart =
          Math.acos(Math.min(1, Math.sin(lat * DEG) ** 2 + Math.cos(lat * DEG) ** 2 * Math.cos(gap * DEG))) /
          (gap * DEG);
      sides.forEach((m) => m.geometry.dispose());
      sides[0].geometry = line((k) => ballSpot(T, k * 90, lons[0], BALL_R * 1.004));
      sides[1].geometry = line((k) => ballSpot(T, k * 90, lons[1], BALL_R * 1.004));
      sides[2].geometry = line((k) => ballSpot(T, 0, lons[0] + k * gap, BALL_R * 1.004));
      walkers.forEach((w, i) => w.position.copy(ballSpot(T, lat, lons[i], BALL_R + 0.12)));
      // two close names would sit on each other: then one name speaks for both
      const near = gap < 40;
      names.slice(0, 2).forEach((n, i) => {
        n.position.copy(ballSpot(T, -14, near ? 0 : lons[i] * 1.05, BALL_R + 0.3));
        n.userData.set(near ? "Corners: 90°" : "Corner: 90°");
      });
      walkerNames.forEach((n, i) => {
        n.position.copy(ballSpot(T, lat, near ? 0 : lons[i], BALL_R + 0.5));
        n.position.add({ x: near ? 0 : i ? 1.3 : -1.3, y: 0.6, z: 0 });
        n.userData.set(near ? "Walkers" : "Walker");
      });
      names[1].visible = walkerNames[1].visible = !near;
      startName.position.copy(ballSpot(T, -26, 0, BALL_R + 0.2));
      names[2].userData.set(`Pole: ${gap}°`);
      hud.set([
        `90° + 90° + ${gap}° = ${180 + gap}°`,
        "On flat paper: always 180°",
        `Walkers' gap: ${Math.round(apart * 100)}% of the start`,
      ]);
      S.say(
        `Two walkers start on the middle line, both facing north, and walk straight. On a ball they meet at the pole! The corners add to ${180 + gap}°, not flat paper's 180°. (A ball's skin is only an example.)`,
      );
    };
    S.slider("Gap between the walkers", [10, 180, 90, 5], "°", (v) => {
      gap = v;
      draw();
    });
    const walk = S.slider("Walk north", [0, 100, 30, 1], "%", (v) => {
      walked = v;
      draw();
    });
    const play = spacePlay(S, true);
    S.frame((dt) => {
      if (play.on) walk.set((walked + dt * 12) % 100);
    });
  },
};

// ---- Why the edge of a galaxy does not slow down --------------------------------------------------------------------------
const GALAXY_EDGE = 10; // how far out the stars reach, in the picture's own units of distance
const GALAXY_MEASURED = 220; // km each second: about what is measured right across a big spiral galaxy
// the speed (km each second) a star needs to stay on a circle at distance r: from the matter we can see (stars and gas,
// packed towards the middle) and, added to it, `halo` times a wide round cloud of unseen matter
const galaxySpeed = (r, halo) =>
  Math.sqrt((211680 * r) / (r + 1.2) ** 2 + halo * 226 ** 2 * (1 - (3 / r) * Math.atan(r / 3)));
SIMS["galaxy-edge-speed"] = {
  title: "Why a galaxy's edge does not slow down",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(3),
      n = 520,
      k = 0.31, // picture units for each unit of distance
      stars = Array.from({ length: n }, () => ({
        r: 0.4 + (GALAXY_EDGE - 0.4) * dice() ** 1.5,
        a: dice() * 6.2832,
        y: (dice() - 0.5) * 0.12,
      })),
      dots = spaceDots(T, new Float32Array(n * 3), 0.2, 0xdfe6ff),
      pos = dots.geometry.attributes.position.array,
      marks = [2, GALAXY_EDGE].map((r) => ({
        r,
        a: 0,
        ball: simShape(T, new T.SphereGeometry(0.13, 14, 10), 0xffc83d, [0, 0, 0], { emissive: 0xaa7a10 }),
      })),
      names = [S.label("Inner star", [0, 0, 0], 0.75), S.label("Edge star", [0, 0, 0], 0.75)],
      cloud = new T.Mesh(
        new T.SphereGeometry(GALAXY_EDGE * k * 1.25, 32, 20),
        new T.MeshBasicMaterial({ color: 0x9a6cff, transparent: true, opacity: 0, depthWrite: false }),
      ),
      cloudName = S.label("Unseen matter", [-3.6, 2.0, 0.5], 0.75),
      graph = simSheet(T, 8.6, 3.6, 512),
      hud = mechText(S, [-4, 6, 0], 0.009, 2, true);
    let halo = 0;
    graph.mesh.position.set(0, 2.5, -3.8);
    graph.mesh.rotation.x = -0.3;
    graph.mesh.scale.setScalar(0.75);
    scene.add(dots, cloud, graph.mesh, spaceGlow(T, 0xffe2a8, 1.6), ...marks.map((m) => m.ball));
    S.label("Galaxy middle", [0, -0.4, 1.2], 0.7);
    S.label("Stars", [-2.4, 0.4, 1.4], 0.75);
    S.label("Star speeds", [0, 4.9, -3.8], 0.8);
    S.label("Gold: worked out", [-2.2, 4.2, -3.8], 0.75);
    S.label("White: measured", [2.2, 4.2, -3.8], 0.75);
    camera.position.set(0, 7.6, 12.8);
    S.orbit.target.set(0, 0.2, -0.4);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const put = () => {
      stars.forEach((s, i) => pos.set([Math.cos(s.a) * s.r * k, s.y, -Math.sin(s.a) * s.r * k], i * 3));
      dots.geometry.attributes.position.needsUpdate = true;
      marks.forEach((m, i) => {
        m.ball.position.set(Math.cos(m.a) * m.r * k, 0, -Math.sin(m.a) * m.r * k);
        names[i].position.copy(m.ball.position).y += 0.5;
      });
    };
    const draw = () => {
      const g = graph.g,
        [x0, y0, w, h] = [62, 30, graph.W - 80, graph.H - 78],
        px = (r) => x0 + (r / GALAXY_EDGE) * w,
        py = (v) => y0 + h - (v / 320) * h,
        curve = (hl) => {
          g.beginPath();
          for (let r = 0.3; r <= GALAXY_EDGE; r += 0.1) g.lineTo(px(r), py(galaxySpeed(r, hl)));
          g.stroke();
        },
        edge = Math.round(galaxySpeed(GALAXY_EDGE, halo));
      g.clearRect(0, 0, graph.W, graph.H);
      g.fillStyle = "rgba(8,14,32,.82)";
      g.fillRect(0, 0, graph.W, graph.H);
      g.strokeStyle = "rgba(255,255,255,.5)";
      g.lineWidth = 2;
      g.strokeRect(x0, y0, w, h);
      g.font = "600 17px sans-serif";
      g.fillStyle = "#cfd8f5";
      g.textAlign = "center";
      g.fillText("middle  →  distance from the middle  →  edge", x0 + w / 2, graph.H - 8);
      g.textAlign = "right";
      g.fillText("fast", x0 - 6, y0 + 14);
      g.fillText("slow", x0 - 6, y0 + h);
      g.strokeStyle = "#ffc83d";
      g.lineWidth = 4;
      curve(halo);
      g.fillStyle = "#fff";
      for (let r = 1.5; r <= GALAXY_EDGE; r += 0.85) {
        g.beginPath();
        g.arc(px(r), py(GALAXY_MEASURED + Math.sin(r * 5) * 6), 5, 0, 6.3);
        g.fill();
      }
      graph.done();
      cloud.material.opacity = Math.min(0.3, halo * 0.16);
      cloudName.visible = halo > 0;
      hud.set([`Edge star: ${edge} km each second`, `Measured: about ${GALAXY_MEASURED}`]);
      S.say(
        halo === 0
          ? "Counting only the stars and gas we see, far stars should go slower. Yet Vera Rubin and Kent Ford measured: the edge does not slow! Slide in unseen matter."
          : Math.abs(edge - GALAXY_MEASURED) < 12
            ? "The line fits. Unseen 'dark matter' is one answer, but nobody knows what it is. Another idea, MOND, changes gravity where it is very weak."
            : edge < GALAXY_MEASURED
              ? "Unseen matter pulls harder, so far stars must go faster to stay on their paths. Not enough yet: keep sliding."
              : "Too much: now the far stars would go faster than measured. Slide back.",
      );
    };
    S.slider("Unseen matter", [0, 150, 0, 5], "%", (v) => {
      halo = v / 100;
      draw();
    });
    put();
    S.frame((dt) => {
      if (S.calm) return;
      // each star keeps the speed that holds it on its circle; turned into an angle, with time speeded up enormously
      for (const s of stars.concat(marks)) s.a += (galaxySpeed(s.r, halo) / s.r) * dt * 0.004;
      put();
    });
  },
};

// ---- Fireflies falling into step --------------------------------------------------------------------------------------------
SIMS["fireflies-in-step"] = {
  title: "Fireflies flashing together",
  run(S) {
    const { T, scene, camera } = S,
      n = 70,
      flies = new T.InstancedMesh(new T.SphereGeometry(0.075, 10, 8), new T.MeshBasicMaterial(), n),
      hud = mechText(S, [-4, 6, 0], 0.009, 1, true),
      m4 = new T.Matrix4(),
      col = new T.Color();
    let dice = spaceDice(21),
      nudge = 0,
      bugs = [],
      together = 0;
    scene.add(
      flies,
      simShape(T, new T.CylinderGeometry(0.28, 0.42, 2.6, 12), 0x4a3524, [0, 1.3, 0]),
      simShape(T, new T.SphereGeometry(2, 24, 16), 0x16321f, [0, 4, 0]),
      simShape(T, new T.SphereGeometry(1.5, 24, 16), 0x183823, [-1.5, 3.3, 0.3]),
      simShape(T, new T.SphereGeometry(1.5, 24, 16), 0x142e1c, [1.5, 3.4, -0.2]),
      simShape(T, new T.CylinderGeometry(7, 7, 0.2, 40), 0x0f1c14, [0, -0.1, 0]),
      spaceStars(T, 40),
    );
    S.ambient.intensity = 0.5;
    S.sun.intensity = 0.5;
    const flyName = S.label("Firefly", [0, 0, 0], 0.85);
    S.label("Tree", [0, 1.9, 0.6], 0.85);
    S.label("Bright: flashing", [-2.7, 7.2, 0], 0.75);
    S.label("Dim: waiting", [2.7, 7.2, 0], 0.75);
    camera.position.set(0, 3.4, 13);
    S.orbit.target.set(0, 2.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.52;
    // every firefly has their own clock: `at` is where the clock is in its round (a flash at 0), `pace` how fast it runs
    const mix = () => {
      dice = spaceDice(21);
      bugs = Array.from({ length: n }, () => {
        const a = dice() * 6.2832,
          u = dice() * 2 - 1,
          r = 2.3 + dice() * 0.9,
          s = Math.sqrt(1 - u * u);
        return {
          p: [Math.cos(a) * s * r * 1.35, 3.7 + u * r * 0.8, Math.sin(a) * s * r],
          at: dice() * 6.2832,
          pace: 3.9 * (1 + 0.15 * spaceBell(dice)),
        };
      });
      flyName.position.set(...bugs.reduce((a, b) => (b.p[2] > a.p[2] ? b : a)).p).y += 0.5;
      show();
    };
    const show = () => {
      let [cx, cy] = [0, 0];
      bugs.forEach((b, i) => {
        const glow = Math.max(0, Math.cos(b.at)) ** 6;
        flies.setMatrixAt(i, m4.makeScale(1 + glow * 1.6, 1 + glow * 1.6, 1 + glow * 1.6).setPosition(...b.p));
        flies.setColorAt(i, col.setRGB(0.1 + glow * 0.75, 0.14 + glow * 0.86, 0.05 + glow * 0.25));
        cx += Math.cos(b.at) / n;
        cy += Math.sin(b.at) / n;
      });
      flies.instanceMatrix.needsUpdate = true;
      flies.instanceColor.needsUpdate = true;
      together = Math.hypot(cx, cy);
      hud.set([`In step: ${Math.round(together * 100)}%`]);
      S.say(
        nudge === 0
          ? "Each firefly flashes by their own clock, so the tree twinkles in no order. Slide the nudge up: each one then shifts their clock towards the flashes they see."
          : together > 0.8
            ? "The whole tree flashes together, with no leader! Each firefly only nudged their own clock. Only some kinds of fireflies do this."
            : "Each firefly shifts their clock a little towards the flashes they see. Wait: do they fall into step? A weak nudge may not be enough.",
      );
      return [cx, cy];
    };
    // time moves on: each clock runs at its own pace, and is pulled towards the crowd's flash by the nudge
    const step = (dt) => {
      const [cx, cy] = show(),
        crowd = Math.atan2(cy, cx);
      for (const b of bugs) b.at += (b.pace + nudge * 3 * together * Math.sin(crowd - b.at)) * dt;
    };
    S.slider("Nudge from others' flashes", [0, 1, 0, 0.05], "", (v) => {
      nudge = v;
      if (bugs.length) show();
    });
    S.buttons([
      ["Mix them up", mix],
      ["A moment on", () => (step(0.12), show())],
    ]);
    mix();
    S.frame((dt) => {
      if (!S.calm) step(dt);
    });
  },
};

// ---- Sunlight thins with distance ---------------------------------------------------------------------------------------------
const THIN_SUN_X = -5; // where the Sun is drawn
const THIN_MINUTES = 8.32; // minutes sunlight takes to reach the Earth
// how far from the Sun a distance d (in Earth distances) is drawn: squeezed, so that Mercury and Neptune both fit
const thinDrawn = (d) => 1.1 + 8.4 * (d / 30) ** 0.42;
SIMS["sunlight-thins"] = {
  title: "Sunlight thins as it spreads",
  run(S) {
    const { T, scene, camera } = S,
      far = thinDrawn(30),
      side = 0.17, // half the width of the beam for each unit drawn from the Sun
      beam = new T.Mesh(
        new T.ConeGeometry(far * side * Math.SQRT2, far, 4, 1, true, Math.PI / 4),
        new T.MeshBasicMaterial({
          color: 0xffd24a,
          transparent: true,
          opacity: 0.16,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      card = simSheet(T, 1, 1, 256),
      hud = mechText(S, [-5, 4, 0], 0.009, 3, true),
      cardName = S.label("", [0, 0, 0], 0.8),
      redName = S.label("Red square", [0, 0, 0], 0.75);
    beam.rotation.z = Math.PI / 2;
    beam.position.set(THIN_SUN_X + far / 2, 0, 0);
    card.mesh.rotation.y = -Math.PI / 2;
    scene.add(
      beam,
      card.mesh,
      simShape(T, new T.SphereGeometry(0.55, 32, 20), 0xffc83d, [THIN_SUN_X, 0, 0], { emissive: 0xffa800 }),
    );
    const glow = spaceGlow(T, 0xffd27a, 3);
    glow.position.set(THIN_SUN_X, 0, 0);
    scene.add(glow);
    S.label("Sun", [THIN_SUN_X, 1.0, 0], 0.85);
    S.label("Sunlight", [THIN_SUN_X + far * 0.42, 1.5, 0], 0.8);
    S.label("Planets", [THIN_SUN_X + 3.4, -1.65, 0], 0.7);
    ORRERY_PLANETS.forEach((p) => {
      scene.add(simShape(T, new T.SphereGeometry(0.1, 12, 8), p.color, [THIN_SUN_X + thinDrawn(p.a), -2.1, 0]));
      if (["Earth", "Jupiter", "Neptune"].includes(p.name))
        S.label(p.name, [THIN_SUN_X + thinDrawn(p.a), -2.6, 0], 0.7);
    });
    camera.position.set(-11, 3.4, 10.5);
    S.orbit.target.set(0.4, -1.8, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = (d) => {
      const g = card.g,
        x = thinDrawn(d),
        cell = card.W / d,
        near = ORRERY_PLANETS.find((p) => Math.abs(p.a - d) / p.a < 0.06),
        mins = THIN_MINUTES * d,
        took = mins < 60 ? `${Math.round(mins)} min` : `${Math.floor(mins / 60)} h ${Math.round(mins % 60)} min`,
        strength =
          d < 1
            ? `${+(1 / (d * d)).toFixed(1)}× Earth's`
            : d === 1
              ? "as on Earth"
              : `1/${Math.round(d * d)} of Earth's`;
      card.mesh.position.set(THIN_SUN_X + x, 0, 0);
      card.mesh.scale.set(x * side * 2, x * side * 2, 1);
      cardName.position.set(THIN_SUN_X + x, x * side + 0.4, 0);
      cardName.userData.set(near ? `At ${near.name}` : "Card");
      // the red square sits in the card's top corner on the +z side; its name stands just outside that corner
      redName.position.set(THIN_SUN_X + x, x * side - 0.1, x * side + 1.3);
      redName.visible = d >= 1;
      // the card is d squares wide and d squares tall; one square is the size the beam had at the Earth's distance
      g.fillStyle = quantumCss([1, 0.86, 0.4], Math.min(1, 0.22 + 0.78 / d ** 1.2));
      g.clearRect(0, 0, card.W, card.H);
      g.fillRect(0, 0, card.W, card.H);
      g.strokeStyle = "rgba(40,30,0,.8)";
      g.lineWidth = d > 12 ? 1 : 3;
      g.beginPath();
      for (let p = 0; p <= card.W + 1; p += cell)
        g.moveTo(p, 0), g.lineTo(p, card.H), g.moveTo(0, p), g.lineTo(card.W, p);
      g.stroke();
      if (d >= 1) {
        g.strokeStyle = "#d1341f";
        g.lineWidth = Math.max(2, Math.min(8, cell / 5));
        g.strokeRect(card.W - cell - 1, 1, cell, cell);
      }
      card.done();
      hud.set([`${d}× as far as Earth`, `Sunlight: ${strength}`, `Light takes ${took}`]);
      S.say(
        d < 1
          ? `Nearer than Earth, the same light is squeezed into less than one square: ${+(1 / (d * d)).toFixed(1)} times as strong. (Distances squeezed; not to scale.)`
          : `At ${d} times Earth's distance, the light of 1 square (red) covers ${+(d * d).toFixed(1)} square${d === 1 ? "" : "s"}, so each gets less: twice as far, a quarter as bright. Spread out, not used up. (Not to scale.)`,
      );
    };
    const dist = S.slider("Distance from the Sun (Earth = 1)", [0.4, 30, 2, 0.1], "×", draw);
    S.buttons(
      ["Mercury", "Earth", "Mars", "Jupiter", "Saturn", "Neptune"].map((name) => [
        name,
        () => dist.set(+ORRERY_PLANETS.find((p) => p.name === name).a.toFixed(1)),
      ]),
    );
  },
};

// ---- How high a satellite flies, and how long one lap takes ------------------------------------------------------------------
const ORBIT_DAY = 86164; // seconds the Earth takes to turn once against the stars
const ORBIT_GEO = 35786; // km above the ground where one lap takes exactly that long
const ORBIT_HOUR = 1; // seconds of watching for each hour of real time
const orbitLap = (h) => 2 * Math.PI * Math.sqrt((EARTH_KM + h) ** 3 / EARTH_GM); // seconds for one lap at height h km
SIMS["orbit-heights"] = {
  title: "Which height for which job?",
  run(S) {
    const { T, scene, camera } = S,
      earth = new T.Mesh(
        new T.SphereGeometry(1, 48, 32),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      pin = simShape(T, new T.SphereGeometry(0.09, 10, 8), 0xff3b3b, [0, 0, 0], { emissive: 0xaa0000 }),
      arm = new T.Group(),
      sat = simShape(T, new T.BoxGeometry(0.4, 0.28, 0.28), 0xe8e8f0, [0, 0, 0]),
      wings = simShape(T, new T.BoxGeometry(0.08, 0.03, 1.2), 0x3d6fd6, [0, 0, 0]),
      path = spaceRing(T, 1, 0xffffff, 0.7),
      hud = mechText(S, [-8, 8, 0], 0.014, 3, true),
      satName = S.label("Satellite", [0, 0, 0], 0.95),
      pinName = S.label("Dish in India", [0, 0, 0], 0.95),
      over = onEarth(T, 0, 78, 1), // the place on the middle line straight south of the dish
      v = new T.Vector3();
    let height = 400;
    pin.position.copy(onEarth(T, 21, 78, 1));
    earth.add(pin);
    sat.add(wings);
    arm.add(sat, path);
    scene.add(earth, arm, spaceStars(T, 60));
    [
      [400, 0x7fe0ff],
      [20200, 0xffc83d],
      [ORBIT_GEO, 0xff8fb0],
    ].forEach(([h, c], i) => {
      scene.add(spaceRing(T, 1 + h / EARTH_KM, c, 0.35));
      const r = 1 + h / EARTH_KM;
      S.label(["Low (blue)", "GPS (yellow)", "TV (pink)"][i], i ? [0, 0, -r] : [r + 1.6, 0, 0], 0.95);
    });
    S.label("Earth", [0, 0, 1.7], 0.95);
    camera.position.set(0, 14, 13.5);
    S.orbit.target.set(0, 0, 3.4);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 40;
    const draw = () => {
      const r = 1 + height / EARTH_KM,
        lap = orbitLap(height),
        hrs = lap / 3600,
        time = hrs < 2 ? `${Math.floor(hrs)} h ${Math.round((hrs % 1) * 60)} min` : `${hrs.toFixed(1)} hours`,
        kmh = Math.round((Math.sqrt(EARTH_GM / (EARTH_KM + height)) * 3600) / 100) * 100;
      sat.position.copy(over).multiplyScalar(r);
      sat.lookAt(0, 0, 0);
      path.scale.setScalar(r);
      hud.set([
        `Height: ${height.toLocaleString("en-IN")} km`,
        `One lap: ${time}`,
        `Speed: ${kmh.toLocaleString("en-IN")} km an hour`,
      ]);
      S.say(
        (height < 2000
          ? "Low orbit (blue): the space station and Earth-watching satellites. A lap takes about 1½ hours, so the ground below keeps changing."
          : Math.abs(height - 20200) < 1500
            ? "About 20,000 km up (yellow): navigation satellites such as GPS, two laps a day."
            : Math.abs(height - ORBIT_GEO) < 500
              ? "At 36,000 km (pink) one lap takes a day, like the Earth's turn, so the satellite hangs over one spot and a dish can point at it. India's INSAT and GSAT sit here."
              : height > ORBIT_GEO
                ? "Above the pink ring a lap takes longer than a day, so the satellite slowly falls behind the ground."
                : "Higher is slower, and each lap is longer too.") + " (Satellite drawn far too big.)",
      );
    };
    const high = S.slider("Height above the ground", [200, 40000, 400, 100], " km", (h) => {
      height = h;
      draw();
    });
    S.buttons([
      ["Space station", () => high.set(400)],
      ["GPS", () => high.set(20200)],
      [
        "TV and weather",
        () => {
          arm.rotation.y = earth.rotation.y; // put it above India's line, where the dish can see it
          high.set(35800);
        },
      ],
    ]);
    const play = spacePlay(S, true);
    S.frame((dt) => {
      if (play.on) {
        // the pink ring's height is where the two turns match; one step off it on the slider is drawn as matching too
        const lap = Math.abs(height - ORBIT_GEO) < 60 ? ORBIT_DAY : orbitLap(height);
        earth.rotation.y += (dt * 2 * Math.PI * 3600) / ORBIT_HOUR / ORBIT_DAY;
        arm.rotation.y += (dt * 2 * Math.PI * 3600) / ORBIT_HOUR / lap;
      }
      satName.position.copy(sat.getWorldPosition(v)).z -= 0.9;
      pinName.position.copy(pin.getWorldPosition(v)).multiplyScalar(1.9);
    });
  },
};

// ---- The dip in a star's light when a planet crosses ---------------------------------------------------------------------------
const DIP_STAR = 1.5; // how big the star is drawn (from middle to edge)
const DIP_PATH = 4.5; // how far from the star the planet's path is drawn (far too near)
const DIP_SUN_EARTHS = 109; // a star like the Sun is this many Earths wide
// the share of a star's face (radius R) hidden by a planet's disc (radius r) whose middle is seen d from the star's middle
const dipHidden = (d, R, r) => {
  if (d >= R + r) return 0;
  if (d <= R - r) return (r * r) / (R * R);
  const a = Math.acos((d * d + r * r - R * R) / (2 * d * r)),
    b = Math.acos((d * d + R * R - r * r) / (2 * d * R));
  return (r * r * (a - Math.sin(2 * a) / 2) + R * R * (b - Math.sin(2 * b) / 2)) / (Math.PI * R * R);
};
SIMS["starlight-dip"] = {
  title: "The dip in a star's light",
  run(S) {
    const { T, scene, camera } = S,
      star = new T.Mesh(new T.SphereGeometry(DIP_STAR, 48, 32), new T.MeshBasicMaterial({ color: 0xffd35a })),
      planet = new T.Mesh(new T.SphereGeometry(1, 24, 16), new T.MeshBasicMaterial({ color: 0x11131c })),
      tilted = new T.Group(),
      graph = simSheet(T, 8.4, 3.1, 512),
      hud = mechText(S, [-4, 5, 0], 0.009, 2, true),
      name = S.label("Planet", [0, 0, 0], 0.8),
      nowName = S.label("Now", [0, 0, 0], 0.7),
      eye = new T.PerspectiveCamera(14, 1, 0.1, 100),
      v = new T.Vector3();
    let place = -25,
      earths = 11,
      tilt = 0;
    tilted.add(planet, spaceRing(T, DIP_PATH, 0x9db8ff, 0.6));
    graph.mesh.position.set(0, -3.6, 0);
    graph.mesh.scale.setScalar(0.85);
    scene.add(star, tilted, graph.mesh, spaceGlow(T, 0xffc060, 5.5));
    S.label("Star", [0, DIP_STAR + 0.5, 0], 0.85);
    S.label("Planet's path", [-DIP_PATH * 0.95, 0.5, 0], 0.8);
    S.label("Star's light", [-2.9, -1.9, 0], 0.8);
    eye.position.set(0, 0, 16);
    eye.lookAt(0, 0, 0);
    S.inset(eye, "From Earth", [0.69, 0.5, 0.28]);
    camera.position.set(0, 3.2, 16);
    S.orbit.target.set(0, -2.7, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    // how much of the star's light reaches us (1 = all) when the planet is `deg` round its path; 0 is straight in front
    const light = (deg) => {
      const r = (DIP_STAR * earths) / DIP_SUN_EARTHS,
        [x, y, front] = [
          Math.sin(deg * DEG) * DIP_PATH,
          Math.cos(deg * DEG) * Math.sin(tilt * DEG) * DIP_PATH,
          Math.cos(deg * DEG) > 0,
        ];
      return front ? 1 - dipHidden(Math.hypot(x, y), DIP_STAR, r) : 1;
    };
    const draw = () => {
      const g = graph.g,
        r = (DIP_STAR * earths) / DIP_SUN_EARTHS,
        deep = (earths / DIP_SUN_EARTHS) ** 2,
        [x0, y0, w, h] = [20, 40, graph.W - 40, graph.H - 84],
        px = (deg) => x0 + ((deg + 60) / 120) * w,
        py = (l) => y0 + 12 + ((1 - l) / deep) * (h - 24),
        now = light(place),
        misses = light(0) === 1;
      tilted.rotation.x = -tilt * DEG;
      planet.scale.setScalar(r);
      planet.position.set(Math.sin(place * DEG) * DIP_PATH, 0, Math.cos(place * DEG) * DIP_PATH);
      name.position.copy(planet.getWorldPosition(v)).y += 0.6 + r;
      g.clearRect(0, 0, graph.W, graph.H);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.fillRect(0, 0, graph.W, graph.H);
      g.font = "600 18px sans-serif";
      g.fillStyle = "#cfd8f5";
      g.textAlign = "center";
      g.fillText("The star's light, measured as the planet passes", graph.W / 2, 24);
      g.fillText(
        `graph stretched: the dip is 1 part in ${Math.round(1 / deep).toLocaleString("en-IN")}`,
        graph.W / 2,
        graph.H - 12,
      );
      g.strokeStyle = "#ffc83d";
      g.lineWidth = 4;
      g.beginPath();
      for (let deg = -60; deg <= 60; deg += 0.5) g.lineTo(px(deg), py(light(deg)));
      g.stroke();
      if (Math.abs(place) <= 60) {
        g.fillStyle = "#fff";
        g.beginPath();
        g.arc(px(place), py(now), 8, 0, 6.3);
        g.fill();
      }
      graph.done();
      const [sc, at] = [graph.mesh.scale.x, graph.mesh.position];
      nowName.visible = Math.abs(place) <= 60;
      nowName.position.set(
        at.x + (px(place) / graph.W - 0.5) * 8.4 * sc,
        at.y + (0.5 - py(now) / graph.H) * 3.1 * sc + 0.55,
        0,
      );
      hud.set([
        `Light now: ${(now * 100).toFixed(earths < 4 ? 3 : 2)}%`,
        `Planet: ${earths} Earth${earths > 1 ? "s" : ""} wide`,
      ]);
      S.say(
        misses
          ? "The planet passes above or below the star's face, so no dip! This way of finding planets works only when we see the path almost edge-on."
          : `The star dims when the planet crosses its face. Wider planets hide more: Earth-wide, 1 part in 12,000; Jupiter-wide (11 Earths), about 1 in 100. (Path drawn far too small.)`,
      );
    };
    const mover = S.slider("Planet's place on the path", [-180, 180, -25, 1], "°", (d) => {
      place = d;
      draw();
    });
    S.slider("Planet's width (Earth = 1)", [1, 20, 11, 1], "", (w) => {
      earths = w;
      draw();
    });
    S.slider("Tilt of the path", [0, 30, 0, 1], "°", (t) => {
      tilt = t;
      draw();
    });
    const play = spacePlay(S, true);
    S.frame((dt) => {
      if (play.on) mover.set(((place + 180 + dt * (Math.abs(place) < 40 ? 9 : 60)) % 360) - 180);
    });
  },
};

// ---- Where do the stars go by day? ------------------------------------------------------------------------------------------
SIMS["stars-by-day"] = {
  title: "Where do the stars go by day?",
  run(S) {
    const { T, scene, camera } = S,
      sky = new T.Mesh(
        new T.SphereGeometry(34, 32, 20),
        new T.MeshBasicMaterial({ color: 0x05081a, side: T.BackSide }),
      ),
      stars = spaceStars(T, 30),
      sun = new T.Mesh(new T.SphereGeometry(1.1, 24, 16), new T.MeshBasicMaterial({ color: 0xffe27a })),
      glow = spaceGlow(T, 0xffe6a0, 7),
      moon = new T.Mesh(new T.SphereGeometry(1.14, 24, 16), new T.MeshBasicMaterial({ color: 0x0a0c14 })),
      sunName = S.label("Sun", [0, 0, 0], 1.3),
      starsName = S.label("Stars", [-5.5, 8.6, -9], 1.2),
      night = new T.Color(0x05081a),
      day = new T.Color(0x6db7ee),
      v = new T.Vector3();
    let hour = 12,
      covered = false;
    stars.material.size = 0.7;
    scene.add(
      sky,
      stars,
      sun,
      glow,
      moon,
      simShape(T, new T.CylinderGeometry(33, 33, 0.2, 48), 0x2f5a35, [0, -0.1, 0]),
      simShape(T, new T.BoxGeometry(2.2, 1.6, 1.8), 0xd9a066, [-2.4, 0.8, 0]),
      simShape(T, new T.ConeGeometry(1.9, 1.1, 4), 0x9c3d2e, [-2.4, 2.15, 0]),
      simShape(T, new T.CylinderGeometry(0.16, 0.2, 1.6, 10), 0x5a3d26, [2.6, 0.8, 0.4]),
      simShape(T, new T.SphereGeometry(1.1, 16, 12), 0x2f7d3a, [2.6, 2.3, 0.4]),
    );
    scene.children.find((m) => m.geometry?.type === "ConeGeometry").rotation.y = Math.PI / 4;
    S.label("House", [-2.4, 3.6, 0], 0.9);
    S.label("Tree", [2.6, 4.3, 0.4], 0.9);
    S.label("Ground", [-5.2, 0.7, 1], 0.9);
    camera.position.set(0, 1.2, 14);
    S.orbit.target.set(0, 2.7, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.62;
    const draw = () => {
      // the Sun rises at 6 on the left, is highest at 12 and sets at 18 on the right (a simple day)
      const a = ((hour - 6) / 12) * Math.PI,
        up = Math.sin(a),
        lit = Math.max(0, Math.min(1, (up + 0.12) / 0.3)),
        bright = covered && up > 0 ? 0.06 : lit;
      sun.position.set(-Math.cos(a) * 13, up * 11, -9);
      glow.position.copy(sun.position);
      glow.scale.setScalar(covered ? 4.5 : 7);
      // the Moon is drawn just in front of the Sun, on the line from the child's eye
      moon.position.copy(sun.position).lerp(v.set(0, 1.8, 13), 0.03);
      moon.visible = covered && up > 0;
      sunName.position.copy(sun.position).y += 1.9;
      sunName.userData.set(moon.visible ? "Moon on the Sun" : "Sun");
      sun.visible = glow.visible = sunName.visible = up > -0.08;
      sky.material.color.copy(night).lerp(day, bright);
      stars.material.opacity = Math.max(0, 1 - bright * 1.6);
      starsName.visible = stars.material.opacity > 0.3;
      S.ambient.intensity = 0.25 + bright * 1.2;
      S.sun.intensity = bright * 2;
      S.sun.position.copy(sun.position);
      S.say(
        moon.visible
          ? "The Moon covers the Sun for a few minutes (an eclipse). The sky goes dark and stars show at midday! They were there all along."
          : bright > 0.6
            ? "Day. The stars are still there, but the Sun makes the whole sky so bright that their small light is lost. Never look straight at the Sun."
            : bright > 0.05
              ? "The sky is half bright. Only the brightest stars still show."
              : "Night. The Sun is below the ground, so the sky is dark and the stars show. (Really they wheel slowly; here they are held still.)",
      );
    };
    S.slider("Time of day", [0, 24, 12, 0.25], " h", (h) => {
      hour = h;
      draw();
    });
    S.toggle("Moon covers the Sun", false, (on) => {
      covered = on;
      draw();
    });
  },
};

// ---- Why Mars loops backwards ---------------------------------------------------------------------------------------------------
const LOOP_AU = 1.8; // how big the Earth's path is drawn
const LOOP_MARS = 1.524; // Mars's distance from the Sun, in Earth distances
const LOOP_MARS_YEAR = 22.57; // months Mars takes for one lap (the Earth takes 12)
const LOOP_MONTHS = 10; // the months the scene covers; the Earth passes Mars in the middle of them
// where the Earth and Mars are (seen from above, [x, z] each) t months into the scene
const loopSpots = (t) => {
  const e = ((t - LOOP_MONTHS / 2) / 12) * 2 * Math.PI,
    m = ((t - LOOP_MONTHS / 2) / LOOP_MARS_YEAR) * 2 * Math.PI;
  return [
    [Math.cos(e) * LOOP_AU, -Math.sin(e) * LOOP_AU],
    [Math.cos(m) * LOOP_AU * LOOP_MARS, -Math.sin(m) * LOOP_AU * LOOP_MARS],
  ];
};
// the direction in which Mars is seen from the Earth among the far stars, in degrees, at each tenth of a month
const loopSky = () => {
  const out = [];
  for (let i = 0; i <= LOOP_MONTHS * 10; i++) {
    const [[ex, ez], [mx, mz]] = loopSpots(i / 10);
    let a = Math.atan2(-(mz - ez), mx - ex) / DEG;
    while (out.length && a - out[out.length - 1] > 180) a -= 360;
    while (out.length && a - out[out.length - 1] < -180) a += 360;
    out.push(a);
  }
  return out;
};
SIMS["mars-loops-back"] = {
  title: "Why Mars seems to go backwards",
  run(S) {
    const { T, scene, camera } = S,
      skyAt = loopSky(),
      [lo, hi] = [Math.min(...skyAt), Math.max(...skyAt)],
      dice = spaceDice(9),
      sun = simShape(T, new T.SphereGeometry(0.3, 24, 16), 0xffc83d, [0, 0, 0], { emissive: 0xffa800 }),
      earth = simShape(T, new T.SphereGeometry(0.16, 20, 14), 0x3f86e8, [0, 0, 0]),
      mars = simShape(T, new T.SphereGeometry(0.13, 20, 14), 0xe2603a, [0, 0, 0]),
      pathE = spaceRing(T, LOOP_AU, 0x7fa8ff, 0.6),
      pathM = spaceRing(T, LOOP_AU * LOOP_MARS, 0xff9a7a, 0.6),
      small = spaceRing(T, LOOP_AU, 0xffffff, 0.5),
      sight = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3()]),
        new T.LineBasicMaterial({ color: 0xffffff }),
      ),
      trail = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xe2603a })),
      strip = simSheet(T, 8.6, 3.4, 512),
      starsAt = Array.from({ length: 60 }, () => [dice() * 512, dice() * 180]),
      names = ["Sun", "Earth", "Mars"].map((n) => S.label(n, [0, 0, 0], 0.8)),
      sightName = S.label("Line of sight", [0, 0, 0], 0.7),
      smallName = S.label("Small circle", [0, 0, 0], 0.7);
    let t = 2.5,
      old = false;
    strip.mesh.position.set(0, 2.7, -4.2);
    strip.mesh.rotation.x = -0.35;
    strip.mesh.scale.setScalar(0.72);
    scene.add(sun, earth, mars, pathE, pathM, small, sight, trail, strip.mesh);
    const pathNames = [
      S.label("Earth's path", [-LOOP_AU * 0.9 - 1.1, 0, -LOOP_AU * 0.5], 0.7),
      S.label("Mars's path", [LOOP_AU * LOOP_MARS * 0.75 + 1.3, 0, -LOOP_AU * LOOP_MARS * 0.75 - 0.4], 0.7),
    ];
    const stripName = S.label("Mars among the stars", [0, 4.6, -4.2], 0.8);
    camera.position.set(0, 9.2, 12.4);
    S.orbit.target.set(0, 0.9, 0.7);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const [[ex, ez], [mx, mz]] = loopSpots(t),
        // in the old picture the Earth stands still in the middle, and everything is drawn as seen from the Earth
        [ox, oz] = old ? [ex, ez] : [0, 0],
        i = Math.round(t * 10),
        back = skyAt[Math.min(i + 1, skyAt.length - 1)] < skyAt[Math.max(i - 1, 0)],
        g = strip.g,
        px = (a) => 40 + ((a - lo) / (hi - lo)) * (strip.W - 80),
        py = (k) => 34 + (k / (skyAt.length - 1)) * (strip.H - 74);
      sun.position.set(-ox, 0, -oz);
      earth.position.set(ex - ox, 0, ez - oz);
      mars.position.set(mx - ox, 0, mz - oz);
      pathE.position.set(0, 0, 0);
      small.visible = trail.visible = old;
      // old picture: Mars rides a small circle whose middle goes round the Earth on a big circle
      small.position.set(mx, 0, mz);
      if (old) {
        trail.geometry.dispose();
        trail.geometry = new T.BufferGeometry().setFromPoints(
          Array.from({ length: i + 1 }, (_, k) => {
            const [[ax, az], [bx, bz]] = loopSpots(k / 10);
            return new T.Vector3(bx - ax, 0.02, bz - az);
          }),
        );
      }
      stripName.userData.set(back ? "Mars: backwards!" : "Mars: forwards");
      pathNames[0].userData.set(old ? "Sun's path" : "Earth's path");
      pathNames[1].userData.set(old ? "Big circle" : "Mars's path");
      smallName.visible = old;
      smallName.position.set(mx, 0.3, mz - LOOP_AU * 1.1);
      const dir = mars.position.clone().sub(earth.position).normalize();
      sightName.position.copy(earth.position).addScaledVector(dir, 3.8).add({ x: 0, y: 0.3, z: 0 });
      sight.geometry.setFromPoints([earth.position, earth.position.clone().addScaledVector(dir, 6)]);
      [sun, earth, mars].forEach((m, k) =>
        names[k].position.copy(m.position).add({ x: [0, -0.9, 0.9][k], y: 0.55, z: 0 }),
      );
      g.clearRect(0, 0, strip.W, strip.H);
      g.fillStyle = "#070b1c";
      g.fillRect(0, 0, strip.W, strip.H);
      g.fillStyle = "#cfd8f5";
      for (const [x, y] of starsAt) g.fillRect(x, y, 2, 2);
      g.font = "600 18px sans-serif";
      g.textAlign = "center";
      g.fillText(`Mars among the far stars: going ${back ? "BACKWARDS ←" : "forwards →"}`, strip.W / 2, 22);
      g.fillText(`Month ${t.toFixed(1)} (each month is drawn a little lower)`, strip.W / 2, strip.H - 10);
      g.strokeStyle = "#e2603a";
      g.lineWidth = 3;
      g.beginPath();
      for (let k = 0; k <= i; k++) g.lineTo(px(skyAt[k]), py(k));
      g.stroke();
      g.fillStyle = "#ff8a5c";
      g.beginPath();
      g.arc(px(skyAt[i]), py(i), 8, 0, 6.3);
      g.fill();
      strip.done();
      S.say(
        old
          ? "The old picture: Earth stands still, the Sun circles us, and Mars rides a small circle on a big one. It makes the very same loop! Other tests, like the shapes of Venus Galileo saw, told them apart."
          : back
            ? "The Earth, on the inside lane, overtakes Mars. So against the far stars Mars seems to slide backwards, like a slower bus seen from a faster one. Mars never turns round."
            : "Both planets go the same way round the Sun. The strip shows where we see Mars among the far stars. Watch as the faster Earth catches up. (Not to scale.)",
      );
    };
    const months = S.slider("Months", [0, LOOP_MONTHS, 2.5, 0.1], "", (m) => {
      t = m;
      draw();
    });
    S.toggle("Old picture: Earth in the middle", false, (on) => {
      old = on;
      pathM.visible = true;
      draw();
    });
    const play = spacePlay(S, true);
    S.frame((dt) => {
      if (play.on) months.set(+((t + dt * 0.5) % LOOP_MONTHS).toFixed(2));
    });
  },
};
