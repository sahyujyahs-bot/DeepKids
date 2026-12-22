/* 3D scenes about caring for the Earth, waste, water, weather and climate, and a few on electricity, light and sound
   (group "planet3"; lists: app/content/3d_sims/batch*.md). Engine and the way a scene is written: 12-sim-engine.js.
   Reuses simMat and simArrow (12-sims-00-shared.js), esGlass (12-sims-earthsound.js), evBox (12-sims-everyday.js), mechText (12-sims-mechanics.js),
   waveDots, waveCurve, waveBeep (12-sims-waves.js) and earthSkin (12-sims-seasons.js).
   The small helpers `p3*` are shared by the scenes in this file. Sizes in the pictures are drawn for the screen, and
   each scene says so. */
// a round post, tank or disc with its centre at [x, y, z]
const p3Cyl = (T, [top, bottom, h], color, [x, y, z], parent, mat) => {
  const m = new T.Mesh(new T.CylinderGeometry(top, bottom, h, 24), mat || simMat(T, color));
  m.position.set(x, y, z);
  parent?.add(m);
  return m;
};
const p3Ball = (T, r, color, [x, y, z], parent, mat) => {
  const m = new T.Mesh(new T.SphereGeometry(r, 24, 16), mat || simMat(T, color));
  m.position.set(x, y, z);
  parent?.add(m);
  return m;
};
// a pipe or wire through a list of points; its path is kept in userData.curve, to move things along it
const p3Pipe = (T, pts, r, color, parent) => {
  const curve = new T.CatmullRomCurve3(
      pts.map((p) => new T.Vector3(...p)),
      false,
      "catmullrom",
      0.1,
    ),
    m = new T.Mesh(new T.TubeGeometry(curve, pts.length * 12, r, 8), simMat(T, color));
  m.userData.curve = curve;
  parent?.add(m);
  return m;
};
// the same "chance" number from 0 to 1 every time, for thing number i (so Start again gives the same picture)
const p3Rand = (i, k = 1) => {
  const v = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453;
  return v - Math.floor(v);
};
const p3Part = (v) => Math.max(0, Math.min(1, v));
// rain over a patch of ground: howMany() of the n drops fall (they stand still for a child who asked for less motion)
const p3Rain = (S, n, [x0, x1], [z0, z1], top, howMany) => {
  const drops = waveDots(S.T, n, 0x9fd0ff, 0.06);
  S.scene.add(drops);
  S.frame((dt, t) => {
    const on = howMany();
    for (let i = 0; i < n; i++) {
      const k = (p3Rand(i, 3) + (S.calm ? 0 : t * 0.9)) % 1;
      drops.userData.put(i, x0 + p3Rand(i, 1) * (x1 - x0), i < on ? top * (1 - k) : -99, z0 + p3Rand(i, 2) * (z1 - z0));
    }
    drops.userData.done();
  });
};
// a clock time in words: 15 -> "3 pm"
const p3Hour = (h) => `${((h + 11) % 12) + 1} ${h % 24 < 12 ? "am" : "pm"}`;

// ---------- caring for our surroundings: rain carries light litter to the drain ----------
SIMS["rain-takes-litter"] = {
  title: "Where does the rain take the litter?",
  run(S) {
    const { T, scene, camera } = S,
      SLOPE = 0.09, // how much the street drops for each step along it
      DRAIN = 2.2, // where the drain's mouth is
      up = (x) => -SLOPE * (x + 4), // the height of the street at x
      road = evBox(T, [6.9, 0.3, 2.8], 0x6f6f78, [-0.75, up(-0.75) - 0.15, 0], scene),
      water = evBox(T, [6.9, 0.02, 2.8], 0x4aa3ea, [-0.75, up(-0.75) + 0.02, 0], scene),
      puddle = evBox(T, [2.6, 0.08, 2.8], 0x3d93e0, [1.4, up(1.6) + 0.08, 0], scene),
      pond = p3Cyl(T, [1.25, 1.25, 0.2], 0x3d93e0, [4.3, -1.3, 0], scene),
      bin = p3Cyl(T, [0.42, 0.34, 0.9], 0x2f8f5b, [-3.4, up(-3.4) + 0.45, -1.75], scene),
      things = [
        { name: "wrapper", light: true, from: -2.5, z: 0.75, starts: 1, slips: true },
        { name: "plastic bag", light: true, from: -1.3, z: -0.7, starts: 2 },
        { name: "paper cup", light: true, from: -3.1, z: -0.2, starts: 3 },
        { name: "pebble", light: false, from: 0.1, z: 0.9 },
      ];
    let rain = 0,
      binOn = false;
    road.rotation.z = water.rotation.z = -Math.atan(SLOPE);
    water.material = esGlass(T, 0.4);
    puddle.material = esGlass(T, 0.55);
    evBox(T, [6.9, 0.5, 1], 0xb9ad98, [-0.75, up(-0.75) - 0.05, -1.9], scene).rotation.z = -Math.atan(SLOPE);
    evBox(T, [0.5, 0.06, 1.6], 0x15171c, [DRAIN, up(DRAIN) + 0.02, 0], scene); // the drain's grille
    p3Pipe(
      T,
      [
        [DRAIN, up(DRAIN) - 0.1, 0],
        [DRAIN + 0.3, -1, 0],
        [3.2, -1.25, 0],
      ],
      0.16,
      0x555b66,
      scene,
    );
    evBox(T, [3.2, 0.3, 3.2], 0x5b7a4a, [4.3, -1.5, 0], scene);
    things[0].mesh = evBox(T, [0.7, 0.06, 0.45], 0xe0453a, [0, 0, 0], scene);
    things[1].mesh = p3Ball(T, 0.34, 0xf2f2f2, [0, 0, 0], scene);
    things[1].mesh.scale.set(1.2, 0.55, 1);
    things[2].mesh = p3Cyl(T, [0.28, 0.2, 0.5], 0xf0e0b0, [0, 0, 0], scene);
    things[2].mesh.rotation.z = Math.PI / 2;
    things[3].mesh = p3Ball(T, 0.3, 0x8a8f98, [0, 0, 0], scene);
    things[3].mesh.scale.y = 0.7;
    for (const th of things) th.tag = S.label(th.name, [0, 0, 0], 0.6);
    S.label("drain", [DRAIN, up(DRAIN) + 1.25, 0], 0.6);
    S.label("pond", [4.5, -1.9, 1.3], 0.6);
    const binTag = S.label("bin", [-3.4, 1.25, -1.75], 0.6);
    camera.position.set(0.4, 3.4, 9.4);
    S.orbit.target.set(0.4, -0.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      let stuck = 0,
        slipped = false;
      things.forEach((th, i) => {
        let [x, y, z] = [th.from, up(th.from) + 0.16, th.z];
        if (th.light && binOn) [x, y, z] = [-3.4, up(-3.4) + 0.95 + i * 0.12, -1.75];
        else if (th.light) {
          const go = p3Part((rain - th.starts) / 3); // how far the water has carried it down the street
          x = th.from + (DRAIN - 0.35 - i * 0.3 - th.from) * go;
          y = up(x) + 0.16;
          if (go === 1 && th.slips && rain >= th.starts + 4) ([x, y, z] = [4.1, -1.1, 0.3]), (slipped = true);
          else if (go === 1) stuck++;
        }
        th.mesh.position.set(x, y, z);
        th.tag.position.set(x, y + 0.5 + (i % 2) * 0.4, z);
        th.tag.visible = !(th.light && binOn);
      });
      const flood = stuck >= 2 ? p3Part((rain - 6) / 4) : 0;
      water.visible = rain > 0;
      water.material.opacity = 0.15 + rain * 0.03;
      puddle.visible = flood > 0;
      puddle.scale.set(0.4 + flood * 0.6, 1 + flood * 3, 1);
      puddle.position.x = DRAIN + 0.25 - (2.6 * puddle.scale.x) / 2;
      pond.scale.y = 1 + rain * 0.12;
      bin.material.color.set(binOn ? 0x2f8f5b : 0x6d7a72);
      binTag.userData.set(binOn ? "bin: 3 things" : "bin: empty");
      S.say(
        rain === 0
          ? `A dry street on a slope. ${binOn ? "The wrapper, bag and cup are in the bin." : "A wrapper, a plastic bag, a paper cup and a pebble lie on it."} Slide the rain.`
          : binOn
            ? "The light things are in the bin, so the rain runs clean into the drain and on to the pond. The pebble is still on the street: water cannot carry heavy things far."
            : `Rain water runs down the slope and carries the light things with it. ${
                flood
                  ? "The bag and cup block the drain, so the street floods. "
                  : stuck
                    ? "They pile up at the mouth of the drain. "
                    : ""
              }${slipped ? "The wrapper slipped through and now floats in the pond. " : ""}The heavy pebble stays. Nobody sees where litter ends up.`,
      );
    };
    S.slider("Rain", [0, 10, 4, 1], "", (v) => ((rain = v), draw()));
    S.toggle("Put light things in the bin", false, (on) => ((binOn = on), draw()));
    p3Rain(S, 80, [-4.2, 2.8], [-1.3, 1.3], 5, () => rain * 8);
  },
};

// ---------- Swachh Bharat: the twin-pit toilet ----------
SIMS["twin-pit-toilet"] = {
  title: "The twin-pit toilet",
  run(S) {
    const { T, scene, camera } = S,
      FILL = 4, // years a pit takes to fill ("a few years")
      REST = 2, // years the full pit rests before it is dug out ("a year or two")
      fresh = new T.Color(0x7a6a35),
      manure = new T.Color(0x33251a),
      soak = waveDots(T, 28, 0x6fb7ff, 0.07),
      heap = new T.Mesh(new T.ConeGeometry(0.55, 0.5, 16), simMat(T, 0x33251a, 0.95)),
      pits = [-1.7, 1.7].map((x, i) => {
        p3Cyl(T, [0.9, 0.9, 2.2], 0, [x, -1.3, 0], scene, esGlass(T, 0.22));
        for (let k = 0; k < 5; k++) {
          const ring = new T.Mesh(new T.TorusGeometry(0.9, 0.045, 8, 28, 5.6), simMat(T, 0xb5553a, 0.9));
          ring.rotation.set(Math.PI / 2, 0, k * 0.7);
          ring.position.set(x, -0.35 - k * 0.47, 0);
          scene.add(ring);
        }
        p3Cyl(T, [1, 1, 0.1], 0x8d8d8d, [x, -0.13, 0], scene);
        return {
          x,
          starts: i * FILL,
          fill: p3Cyl(T, [0.8, 0.8, 1], 0x7a6a35, [x, -2, 0], scene),
          pipe: p3Pipe(
            T,
            [
              [0, -0.55, 0],
              [x * 0.45, -0.62, 0],
              [x * 0.62, -0.7, 0],
            ],
            0.1,
            0x888888,
            scene,
          ),
          tag: S.label("", [x * 1.25, -2.75, 0.6], 0.6),
        };
      });
    let years = 0,
      showSoak = true;
    evBox(T, [9, 2.9, 0.5], 0x8a6a45, [0, -1.5, -1.3], scene); // the soil behind the pits
    evBox(T, [9, 0.12, 3], 0x5b8a4a, [0, -0.06, -0.3], scene).material = esGlass(T, 0.5);
    evBox(T, [1.3, 1.9, 1.2], 0xe8d9b8, [0, 0.95, -0.2], scene);
    evBox(T, [1.6, 0.12, 1.5], 0xb4553a, [0, 1.96, -0.2], scene);
    evBox(T, [0.6, 1.3, 0.05], 0x4f7fae, [0, 0.65, 0.42], scene);
    p3Pipe(
      T,
      [
        [0, 0.1, 0],
        [0, -0.3, 0],
        [0, -0.55, 0],
      ],
      0.11,
      0x888888,
      scene,
    );
    evBox(T, [0.42, 0.3, 0.42], 0x666666, [0, -0.55, 0], scene); // the box where the pipe is turned
    heap.position.set(3.7, 0.25, 0.6);
    scene.add(soak, heap);
    S.label("toilet", [0, 2.5, -0.2], 0.6);
    const heapTag = S.label("safe manure", [3.5, 0.95, 0.6], 0.55);
    camera.position.set(0, 0.8, 10.8);
    S.orbit.target.set(0, -0.6, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    // what a pit is doing in a year: filling, resting, or dug out and waiting
    const stateOf = (pit) => {
      const t = years - pit.starts;
      if (t < 0) return { level: 0, kind: "waiting" };
      const y = t % (2 * FILL);
      if (y < FILL) return { level: y / FILL, kind: "in use", ripe: 0 };
      if (y < FILL + REST) return { level: 1 - (0.3 * (y - FILL)) / REST, kind: "resting", ripe: (y - FILL) / REST };
      return { level: 0, kind: "dug out", ripe: 1 };
    };
    const draw = () => {
      const st = pits.map(stateOf),
        using = st.findIndex((s) => s.kind === "in use"),
        other = st[1 - using],
        dugOut = years >= FILL + REST ? Math.floor((years - FILL - REST) / FILL) + 1 : 0; // how many pits have been dug out so far
      pits.forEach((pit, i) => {
        const h = Math.max(0.02, st[i].level * 2);
        pit.fill.scale.y = h;
        pit.fill.position.y = -2.4 + h / 2;
        pit.fill.material.color.copy(fresh).lerp(manure, st[i].ripe || 0);
        pit.pipe.material.color.set(i === using ? 0x3d93e0 : 0x777777);
        pit.tag.userData.set(`pit ${i + 1}: ${st[i].kind}`);
      });
      heap.visible = heapTag.visible = dugOut > 0;
      heap.scale.setScalar(Math.min(1.6, 0.8 + dugOut * 0.25));
      soak.visible = showSoak;
      soak.userData.x = pits[using].x;
      S.say(
        `Year ${years}. One mug of water flushes the toilet into pit ${using + 1}. Water soaks out between the bricks, and the soil filters it. ${
          other.kind === "resting"
            ? `Pit ${2 - using} is full and resting: soil bacteria are turning the waste into dry manure, safe after about a year or two.`
            : other.kind === "dug out"
              ? `Pit ${2 - using} has been dug out: what was in it is now dry, safe manure, like soil, for fields and trees. People who do cleaning work deserve respect and safe tools.`
              : `When this pit is full, after a few years, the family turns the pipe to pit ${2 - using}. (This design does not suit places where ground water is very near the surface.)`
        } (Times are rough.)`,
      );
    };
    S.slider("Years", [0, 12, 5, 0.5], "", (v) => ((years = v), draw()));
    S.toggle("Show water soaking away", true, (on) => ((showSoak = on), draw()));
    S.frame((dt, t) => {
      for (let i = 0; i < 28; i++) {
        const out = (p3Rand(i, 4) + (S.calm ? 0 : t * 0.15)) % 1, // how far the drop has soaked out from the pit
          a = p3Rand(i, 5) * Math.PI - Math.PI / 2 + (i % 2 ? Math.PI : 0);
        soak.userData.put(
          i,
          soak.userData.x + Math.cos(a) * (0.95 + out * 0.8),
          -0.6 - p3Rand(i, 6) * 1.6 - out * 0.3,
          0.3 + Math.sin(a) * 0.3,
          1 - out * 0.6,
        );
      }
      soak.userData.done();
    });
  },
};

// ---------- reduce, reuse, recycle: paper fibres get shorter each round ----------
SIMS["paper-fibres-round"] = {
  title: "Paper fibres, round and round",
  run(S) {
    const { T, scene, camera } = S,
      N = 170,
      SHORTER = 0.76, // each round of soaking and stirring leaves a fibre about this much of its length
      TOO_SHORT = 0.36, // fibres shorter than this wash out of the mill as sludge
      mat = new T.MeshStandardMaterial({ roughness: 0.8 }),
      fibres = new T.InstancedMesh(new T.BoxGeometry(1, 0.035, 0.05), mat, N),
      ball = p3Ball(T, 0.42, 0x9aa3ad, [0, 0, 0], scene),
      bar = evBox(T, [0.4, 1, 0.4], 0x3fb37f, [-3.6, 0, 0], scene),
      m4 = new T.Matrix4(),
      q = new T.Quaternion(),
      v = new T.Vector3(),
      size = new T.Vector3(),
      yAxis = new T.Vector3(0, 1, 0),
      oldCol = new T.Color(0xd9c9a3),
      newCol = new T.Color(0xfff6d8),
      mud = new T.Color(0x8a7a5c);
    let rounds = 0,
      addNew = false;
    evBox(T, [6.2, 0.1, 4], 0x5a6472, [0, -2.2, 0], scene); // the tray the short bits fall into
    evBox(T, [0.5, 2.6, 0.5], 0x2a3342, [-3.6, -0.9, -0.01], scene).material = esGlass(T, 0.25);
    scene.add(fibres);
    S.label("strength", [-3.6, 0.75, 0], 0.55);
    S.label("sludge: bits too short", [0.4, -2.7, 1.6], 0.55);
    const sheetTag = S.label("", [0.3, 1.5, 0], 0.65);
    camera.position.set(-0.3, 4.2, 7.6);
    S.orbit.target.set(-0.3, -0.8, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    const draw = () => {
      let kept = 0,
        grip = 0;
      for (let i = 0; i < N; i++) {
        const isNew = addNew && rounds > 0 && i % 3 === 0, // one fibre in three is swapped for a new long one
          base = 1.1 + p3Rand(i, 1) * 0.9,
          len = isNew ? base : base * SHORTER ** rounds,
          lost = len < TOO_SHORT * (0.6 + p3Rand(i, 7) * 0.8);
        if (!lost) (kept += 1), (grip += len / 1.55);
        v.set(
          (p3Rand(i, 2) - 0.5) * (lost ? 5 : 4.6),
          lost ? -2.1 : (p3Rand(i, 4) - 0.5) * 0.12,
          (p3Rand(i, 3) - 0.5) * (lost ? 3.4 : 3),
        );
        q.setFromAxisAngle(yAxis, p3Rand(i, 5) * Math.PI);
        fibres.setMatrixAt(i, m4.compose(v, q, size.set(len, 1, 1)));
        fibres.setColorAt(i, lost ? mud : isNew ? newCol : oldCol);
      }
      fibres.instanceMatrix.needsUpdate = true;
      fibres.instanceColor.needsUpdate = true;
      const strength = p3Part(((grip / N) * kept) / N),
        torn = strength < 0.2;
      bar.scale.y = Math.max(0.04, strength * 2.5);
      bar.position.y = -2.15 + bar.scale.y / 2;
      bar.material.color.set(torn ? 0xe0584a : strength < 0.5 ? 0xe8b13a : 0x3fb37f);
      ball.position.set(1.3, torn ? -1.75 : 0.42 - (1 - strength) * 0.25, 0.4);
      sheetTag.userData.set(rounds ? `recycled ${rounds} time${rounds > 1 ? "s" : ""}` : "new paper");
      S.say(
        `${rounds ? "" : "Paper is a mat of thin plant fibres that grip each other. "}${
          rounds === 0
            ? "In new paper the fibres are long, so the sheet is strong enough to hold the steel ball."
            : `Each time paper is recycled it is soaked and stirred, and that breaks some fibres. After ${rounds} round${rounds > 1 ? "s" : ""} the fibres are shorter${kept < N ? `, and ${N - kept} of ${N} were too short and washed out as sludge` : ""}. ${
                torn
                  ? "The sheet tears and the ball falls through."
                  : strength < 0.5
                    ? "The sheet is weak."
                    : "The sheet still holds."
              }`
        } ${addNew ? "Mills mix in new long fibres (pale) to keep paper strong." : "A fibre can go round about five to seven times."}${rounds ? "" : " (Fibres are drawn far bigger than they are: a few millimetres long.)"}`,
      );
    };
    S.slider("Times recycled", [0, 8, 2, 1], "", (n) => ((rounds = n), draw()));
    S.toggle("Mix in new fibre", false, (on) => ((addNew = on), draw()));
  },
};

// ---------- sorting waste: mixing is quick, unmixing is slow ----------
SIMS["mix-and-unmix"] = {
  title: "Mixing is quick, unmixing is slow",
  run(S) {
    const { T, scene, camera } = S,
      EACH = 12, // peels, and papers
      MIXED_BY = 3, // shakes that mix the tray fully
      clean = new T.Color(0xf7f4ea),
      soaked = new T.Color(0x9a6b33),
      home = (i) => {
        const k = i % EACH,
          side = i < EACH ? -1 : 1;
        return [side * (0.7 + (k % 3) * 0.95), (Math.floor(k / 3) - 1.5) * 0.85];
      },
      things = [...Array(2 * EACH)].map((_, i) => {
        const wet = i < EACH,
          mesh = wet
            ? p3Ball(T, 0.3, i % 2 ? 0xe8963a : 0x7fb34a, [0, 0, 0], scene)
            : evBox(T, [0.62, 0.05, 0.5], 0xf7f4ea, [0, 0, 0], scene);
        if (wet) mesh.scale.set(1.2, 0.4, 0.8);
        return { wet, mesh, soaksAt: 0.5 + p3Rand(i, 2) * 5 };
      });
    let shakes = 0,
      sortedBack = 0; // how many things the child has put back, one tap each
    evBox(T, [7.4, 0.2, 4.4], 0x3c4658, [0, -0.1, 0], scene);
    evBox(T, [0.06, 0.24, 4.4], 0xffffff, [0, 0, 0], scene);
    for (const [x, z, w, d] of [
      [0, -2.25, 7.5, 0.1],
      [0, 2.25, 7.5, 0.1],
      [-3.75, 0, 0.1, 4.6],
      [3.75, 0, 0.1, 4.6],
    ])
      evBox(T, [w, 0.6, d], 0x65728a, [x, 0.2, z], scene);
    S.label("wet waste", [-1.9, 1.3, -2.2], 0.65);
    S.label("dry waste", [1.9, 1.3, -2.2], 0.65);
    camera.position.set(0, 7.2, 6.8);
    S.orbit.target.set(0, 0, 0.2);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    const draw = () => {
      const mix = p3Part(shakes / MIXED_BY);
      let spoiled = 0;
      things.forEach((th, i) => {
        const [hx, hz] = home(i),
          // every shake throws each thing to a new place; the order of sorting back goes peel, paper, peel, paper…
          back = (i < EACH ? 2 * i : 2 * (i - EACH) + 1) < sortedBack,
          k = back ? 0 : mix,
          mx = (p3Rand(i, shakes + 10) - 0.5) * 6.6,
          mz = (p3Rand(i, shakes + 40) - 0.5) * 3.7;
        th.mesh.position.set(hx + (mx - hx) * k, th.wet ? 0.14 : 0.05 + (i % 4) * 0.03, hz + (mz - hz) * k);
        th.mesh.rotation.y = k * p3Rand(i, 9) * 3;
        if (!th.wet) {
          const wetNow = shakes >= th.soaksAt;
          if (wetNow) spoiled++;
          th.mesh.material.color.copy(wetNow ? soaked : clean);
        }
      });
      const left = 2 * EACH - sortedBack;
      S.say(
        shakes === 0
          ? "Sorted: peels (wet waste) on the left, clean paper (dry waste) on the right. Slide to shake the tray."
          : `${shakes} shake${shakes > 1 ? "s" : ""}, a moment's work, mixed everything. ${
              spoiled
                ? `${spoiled} of ${EACH} papers have soaked up food juice (brown), and a paper mill will not take them. `
                : ""
            }${
              sortedBack === 0
                ? "Now tap to sort them back, one thing each tap."
                : left
                  ? `You have tapped ${sortedBack} times and ${left} things are still mixed.`
                  : `It took ${sortedBack} taps to sort them again, and the soaked paper stays spoiled. Sorting is easiest at the moment you throw.`
            }`,
      );
    };
    const slider = S.slider("Shakes", [0, 10, 3, 1], "", (n) => ((shakes = n), (sortedBack = 0), draw()));
    S.buttons([
      ["Sort one back", () => shakes && sortedBack < 2 * EACH && (sortedBack++, draw())],
      ["Sort again from new", () => slider.set(0)],
    ]);
  },
};

// ---------- water at home: follow the water to the tap, the handpump and the tanker ----------
SIMS["water-to-the-home"] = {
  title: "Follow the water home",
  run(S) {
    const { T, scene, camera } = S,
      FRONT = 2.85, // the cut face of the ground, where the water under the ground can be seen
      ROUTES = {
        Tap: [
          [[-4.4, 3.4, 0], "Rain falls on the hills."],
          [[-4.1, 1.2, 0.5], "The rain runs down in streams."],
          [[-2.5, 0.12, 0.3], "The streams fill a lake or a river."],
          [
            [-0.7, 0.6, 0],
            "At the water works the water is cleaned: mud settles, sand filters it, and a little chlorine kills germs.",
          ],
          [[1.2, 0.15, 0], "Pumps push the clean water along a big pipe."],
          [[1.2, 3, 0], "The pumps lift it into a high tank."],
          [[2.2, 0.1, 0.6], "From the high tank, water runs down pipes under the street by its own weight."],
          [[3.7, 0.9, 0.85], "The tap is the end of a long journey. Many people worked to bring this water."],
        ],
        Handpump: [
          [[-4.4, 3.4, 0], "Rain falls."],
          [[-3.9, 0.05, FRONT], "Some rain soaks into the ground."],
          [[-3.7, -1.2, FRONT], "It sinks down through the soil, which filters it."],
          [[-2.7, -1.4, FRONT], "It fills the gaps between grains of sand and rock. This is groundwater."],
          [[-2.7, 0.95, FRONT - 0.5], "A handpump lifts groundwater up a pipe. Wells and borewells reach it too."],
          [[-0.6, 0.5, 2.1], "Someone carries it home, pot by pot. Water is heavy: one litre is one kilogram."],
        ],
        Tanker: [
          [
            [-0.7, 0.6, 0],
            "Where no pipe reaches, or the taps run dry, a tanker lorry is filled at the works or a borewell.",
          ],
          [[1.6, 0.3, 0.9], "The tanker drives through the streets."],
          [[3, 0.55, 2], "People wait for it with pots and drums."],
          [[0.9, 0.6, 2.1], "The home fills a drum. It must last until the next tanker comes."],
        ],
      },
      lines = {},
      drop = p3Ball(T, 0.2, 0, [0, 0, 0], scene, new T.MeshBasicMaterial({ color: 0x9be0ff }));
    let route = "Tap",
      along = 0;
    evBox(T, [11, 1.9, 5.7], 0x8a6a45, [0, -0.95, 0], scene);
    evBox(T, [11, 0.06, 5.7], 0x6f9a55, [0, 0.03, 0], scene);
    evBox(T, [11, 0.6, 0.04], 0x3d93e0, [0, -1.45, FRONT + 0.02], scene);
    S.label("groundwater", [2.6, -1.45, FRONT + 0.1], 0.55);
    // hill, cloud, lake
    const hill = new T.Mesh(new T.ConeGeometry(1.6, 2.2, 24), simMat(T, 0x4f8a4a, 0.95));
    hill.position.set(-4.4, 1.1, -0.6);
    scene.add(hill);
    for (const [dx, r] of [
      [-0.5, 0.45],
      [0, 0.6],
      [0.55, 0.42],
    ])
      p3Ball(T, r, 0xdfe6f0, [-4.4 + dx, 3.7, 0], scene);
    p3Cyl(T, [1, 1, 0.08], 0x3d93e0, [-2.5, 0.08, 0.3], scene);
    // water works: a building and two round tanks
    evBox(T, [0.9, 0.7, 0.8], 0xd9d2c0, [-0.9, 0.4, -0.6], scene);
    p3Cyl(T, [0.4, 0.4, 0.3], 0x7fb6d9, [-0.9, 0.2, 0.4], scene);
    p3Cyl(T, [0.4, 0.4, 0.3], 0x4aa3ea, [-0.05, 0.2, 0.4], scene);
    // high tank on legs
    p3Cyl(T, [0.6, 0.6, 0.8], 0xc7ccd4, [1.2, 3, 0], scene);
    for (const [dx, dz] of [
      [-0.4, -0.4],
      [0.4, -0.4],
      [-0.4, 0.4],
      [0.4, 0.4],
    ])
      evBox(T, [0.09, 2.6, 0.09], 0x8d949e, [1.2 + dx, 1.3, dz], scene);
    // a home with a tap, a home with a drum, a handpump, a tanker
    evBox(T, [1.3, 1.2, 1.2], 0xe8c9a0, [4.2, 0.6, 0], scene);
    evBox(T, [1.5, 0.12, 1.4], 0xb4553a, [4.2, 1.26, 0], scene);
    evBox(T, [0.1, 0.1, 0.3], 0xd0d4da, [3.7, 0.95, 0.72], scene);
    evBox(T, [1.1, 0.9, 0.9], 0xd9b98f, [-0.1, 0.45, 1.9], scene);
    evBox(T, [1.3, 0.1, 1.1], 0x8a5a3a, [-0.1, 0.95, 1.9], scene);
    p3Cyl(T, [0.22, 0.22, 0.55], 0x3a78c2, [0.9, 0.28, 2.1], scene);
    p3Cyl(T, [0.09, 0.09, 1], 0x4a5563, [-2.7, 0.5, FRONT - 0.5], scene);
    evBox(T, [0.7, 0.09, 0.09], 0x4a5563, [-2.45, 0.95, FRONT - 0.5], scene);
    evBox(T, [1, 0.5, 0.5], 0x2f8fb3, [2.9, 0.45, 2], scene);
    evBox(T, [0.35, 0.42, 0.5], 0xe0c040, [3.62, 0.36, 2], scene);
    S.label("lake", [-2.4, 0.9, -0.7], 0.5);
    S.label("water works", [-0.6, 1.35, 0], 0.5);
    S.label("high tank", [1.2, 3.85, 0], 0.5);
    S.label("tap", [4.2, 1.8, 0.8], 0.5);
    S.label("handpump", [-2.9, 1.4, FRONT], 0.5);
    S.label("tanker", [3.1, 1.15, 2], 0.5);
    for (const [name, stops] of Object.entries(ROUTES))
      lines[name] = p3Pipe(
        T,
        stops.map(([p]) => p),
        0.07,
        0x3db8ff,
        scene,
      );
    camera.position.set(0, 6, 11.6);
    S.orbit.target.set(0, 0.5, 0.8);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    const draw = () => {
      const stops = ROUTES[route],
        at = Math.round(along * (stops.length - 1));
      for (const [name, line] of Object.entries(lines)) line.visible = name === route;
      drop.position.copy(lines[route].userData.curve.getPoint(along));
      S.say(`${route}, step ${at + 1} of ${stops.length}: ${stops[at][1]} (Not to scale.)`);
    };
    S.slider("Follow the water", [0, 1, 0.45, 0.01], "", (u) => ((along = u), draw()));
    S.buttons(Object.keys(ROUTES).map((name) => [name, () => ((route = name), draw())]));
  },
};

// ---------- water: ice on land, ice on the sea ----------
SIMS["ice-land-ice-sea"] = {
  title: "Ice on land, ice on the sea",
  run(S) {
    const { T, scene, camera } = S,
      START = 1.3, // the water level at the start
      RISE = 0.5, // how much the level goes up when all the land ice has melted
      FLOE = 1.3, // the side of the floating block at the start
      sea = evBox(T, [4.7, 1, 2.4], 0x2f7fd0, [-1.15, 0, 0], scene),
      floe = evBox(T, [1, 1, 1], 0xf2fbff, [-1.7, 0, 0], scene),
      cap = evBox(T, [1.9, 1, 1.9], 0xf2fbff, [2.4, 0, 0], scene),
      drips = waveDots(T, 10, 0x9fd0ff, 0.08),
      levelTag = S.label("", [-0.4, 2.9, 1.25], 0.6);
    let seaMelt = 0,
      landMelt = 0;
    sea.material = new T.MeshStandardMaterial({ color: 0x2f7fd0, transparent: true, opacity: 0.6, roughness: 0.2 });
    evBox(T, [7.1, 3.2, 2.5], 0, [0, 1.6, 0], scene).material = esGlass(T, 0.12);
    evBox(T, [2.3, 2.1, 2.4], 0x8a6a45, [2.35, 1.05, 0], scene); // the land
    evBox(T, [7.1, 0.035, 0.03], 0xff5a4a, [0, START, 1.26], scene); // a mark at the starting level
    scene.add(drips);
    S.label("start level", [-2.6, START - 0.3, 1.3], 0.5);
    S.label("floating ice", [-1.7, 3.5, 0], 0.6);
    S.label("ice on land", [2.4, 3.9, 0], 0.6);
    camera.position.set(0, 2.6, 10.2);
    S.orbit.target.set(0, 1.6, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const level = START + RISE * landMelt,
        side = FLOE * Math.cbrt(1 - seaMelt),
        capH = 1.5 * (1 - landMelt),
        up = Math.round(landMelt * 100);
      sea.scale.y = level;
      sea.position.y = level / 2;
      floe.visible = side > 0.05;
      floe.scale.setScalar(Math.max(0.05, side));
      floe.position.y = level - 0.4 * side; // nine tenths of floating ice sits under the water
      cap.visible = capH > 0.03;
      cap.scale.y = Math.max(0.03, capH);
      cap.position.y = 2.1 + capH / 2;
      for (let i = 0; i < 10; i++)
        drips.userData.put(
          i,
          1.12,
          landMelt > 0 && landMelt < 1 ? level + ((i + 0.5) / 10) * (2.1 - level) : -99,
          i % 2 ? 0.6 : -0.5,
        );
      drips.userData.done();
      levelTag.userData.set(up ? "water level: higher" : "water level: the same");
      S.say(
        `${Math.round(seaMelt * 100)}% of the floating ice and ${up}% of the land ice have melted. ${
          up
            ? "Melt water from the land is new water for the sea, so the level rises above the red mark."
            : seaMelt
              ? "The level has not moved: floating ice already pushes aside as much water as it turns into."
              : "Slide to melt each kind of ice and watch the red mark."
        } ${up ? "(Sea water also swells as it warms, which raises the level too.)" : "(In real seas, melting sea ice makes a tiny rise, because the sea is salty and the ice is not.)"}`,
      );
    };
    S.slider("Melt the floating ice", [0, 100, 50, 5], "%", (v) => ((seaMelt = v / 100), draw()));
    S.slider("Melt the land ice", [0, 100, 0, 5], "%", (v) => ((landMelt = v / 100), draw()));
  },
};

// ---------- how scientists study climate: a loop that feeds itself, and why it settles ----------
SIMS["ice-sunlight-loop"] = {
  title: "The ice and sunlight loop",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.4,
      GAIN = 0.45, // in this toy, each time round the loop adds a bit less than half of what the last round added
      RAYS = [8, 19, 30, 41, 52, 63], // where six rays of sunlight land, in degrees from the pole
      globe = p3Ball(
        T,
        R,
        0x2a62b8,
        [0.6, 0, 0],
        scene,
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      capMat = simMat(T, 0xffffff, 0.5),
      cap = new T.Mesh(new T.BufferGeometry(), capMat),
      rays = RAYS.map(() => ({
        sun: simArrow(S, 0xffd24a, 0.05),
        back: simArrow(S, 0xffffff, 0.05),
        warm: p3Ball(T, 0.17, 0xff7a3a, [0, 0, 0], scene),
      })),
      bars = [
        evBox(T, [0.5, 1, 0.5], 0xe8963a, [-3.9, 0, 0], scene),
        evBox(T, [0.5, 1, 0.5], 0xe8963a, [-3.0, 0, 0], scene),
      ],
      capTag = S.label("ice", [-0.9, R + 0.35, 0], 0.6);
    let push = 0,
      rounds = 0,
      loopOn = true;
    globe.rotation.y = 3.3; // India and Asia face the child
    cap.position.copy(globe.position);
    scene.add(cap);
    evBox(T, [1.7, 0.04, 0.6], 0xffffff, [-3.45, -1.2, 0], scene);
    S.label("push", [-3.95, 2.1, 0], 0.5);
    S.label("push + loop", [-3.1, 2.6, 0], 0.5);
    S.label("sunlight", [4.3, 3.1, 0], 0.55);
    camera.position.set(0, 1.2, 10.6);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      // the push, plus what each round of the loop adds: push × (1 + GAIN + GAIN² + …)
      const total = loopOn ? (push * (1 - GAIN ** (rounds + 1))) / (1 - GAIN) : push,
        edge = Math.max(4, Math.min(60, 30 - 7 * total)), // how far the ice reaches from the pole, in degrees
        warmer = push > 0;
      cap.geometry.dispose();
      cap.geometry = new T.SphereGeometry(R + 0.03, 40, 10, 0, Math.PI * 2, 0, edge * DEG);
      rays.forEach((ray, i) => {
        const a = RAYS[i] * DEG,
          [x, y] = [0.6 + R * Math.sin(a), R * Math.cos(a)],
          onIce = RAYS[i] < edge;
        ray.sun.set(x + 2.6, y + 1.1, 0, -2.5, -1.05, 0);
        ray.back.set(x, y, 0, onIce ? 1.5 * Math.sin(a) + 0.5 : 0, onIce ? 1.5 * Math.cos(a) + 0.3 : 0, 0);
        ray.warm.position.set(x, y, 0);
        ray.warm.visible = !onIce;
      });
      [push, total].forEach((v, i) => {
        bars[i].scale.y = Math.max(0.03, Math.abs(v) * 0.75);
        bars[i].position.y = -1.2 + (Math.sign(v) * bars[i].scale.y) / 2;
        bars[i].material.color.set(v < 0 ? 0x5aa9ff : 0xe8963a);
      });
      capTag.userData.set(total > 0 ? "less ice" : total < 0 ? "more ice" : "ice");
      S.say(
        (push === 0
          ? "No push: nothing changes. White ice sends sunlight back to space (white arrows). Dark sea soaks it up (orange dots)."
          : !loopOn
            ? `A small push makes this toy Earth a little ${warmer ? "warmer" : "cooler"}, and with the loop switched off that is all.`
            : `A small push makes this toy Earth a little ${warmer ? "warmer" : "cooler"}. So there is ${warmer ? "less" : "more"} ice, so ${warmer ? "more" : "less"} sunlight is soaked up, so it gets ${warmer ? "warmer" : "cooler"} still: a loop. After ${rounds} time${rounds === 1 ? "" : "s"} round, the change is ${(total / push).toFixed(2)} times the push. Each round adds less, so the loop settles.`) +
          " This is a toy with made-up sizes, not a forecast. The real Earth has many loops: some grow a change, some calm it.",
      );
    };
    S.slider("Push (cooler or warmer)", [-2, 2, 1, 1], "", (v) => ((push = v), draw()));
    S.slider("Times round the loop", [0, 8, 2, 1], "", (v) => ((rounds = v), draw()));
    S.toggle("Ice loop on", true, (on) => ((loopOn = on), draw()));
  },
};

// ---------- forecasting: a hundred runs of the same forecast ----------
SIMS["hundred-forecasts"] = {
  title: "A hundred forecasts",
  run(S) {
    const { T, scene, camera } = S,
      RUNS = 100,
      STEPS = 26,
      TOWN = [3.1, 0.15], // where the town is: x (east) and z
      NEAR = 0.85, // a run that passes this close to the town rains on it
      geo = new T.BufferGeometry(),
      pos = new Float32Array(RUNS * (STEPS - 1) * 6),
      col = new Float32Array(RUNS * (STEPS - 1) * 6),
      wet = new T.Color(0x6fc0ff),
      dry = new T.Color(0xffb04a),
      ring = new T.Mesh(
        new T.RingGeometry(NEAR - 0.06, NEAR, 40).rotateX(-Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0xffffff }),
      ),
      countTag = S.label("", [0, 3.3, 0], 0.75);
    let shown = 25,
      unsure = 2;
    geo.setAttribute("position", new T.BufferAttribute(pos, 3));
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    const lines = new T.LineSegments(geo, new T.LineBasicMaterial({ vertexColors: true }));
    lines.frustumCulled = false;
    evBox(T, [5.4, 0.2, 6], 0x2a62b8, [-3.3, -0.1, 0], scene); // sea
    evBox(T, [6, 0.24, 6], 0x5c9a55, [2.4, -0.1, 0], scene); // land
    for (const [dx, dz, h] of [
      [0, 0, 0.5],
      [0.35, 0.2, 0.35],
      [-0.3, 0.25, 0.3],
    ])
      evBox(T, [0.28, h, 0.28], 0xf0d9a8, [TOWN[0] + dx, h / 2, TOWN[1] + dz], scene);
    ring.position.set(TOWN[0], 0.04, TOWN[1]);
    for (const [dx, r] of [
      [-0.3, 0.3],
      [0, 0.42],
      [0.35, 0.3],
    ])
      p3Ball(T, r, 0xdfe6f0, [-5.2 + dx, 0.9, 0], scene);
    scene.add(lines, ring);
    S.label("rain clouds now", [-4.6, 1.75, 0], 0.55);
    S.label("town", [TOWN[0], 1.05, TOWN[1]], 0.6);
    S.label("sea", [-3.2, 0.3, 2.4], 0.5);
    S.label("land", [3.4, 0.3, 2.4], 0.5);
    camera.position.set(0, 8, 7.4);
    S.orbit.target.set(0, 0, 0.2);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    // one run: the same rules every time; only the start differs, by a tiny bit that grows along the way
    const path = (i, x) => {
      const off = (p3Rand(i, 1) + p3Rand(i, 2) + p3Rand(i, 3) - 1.5) * 0.012 * unsure;
      return 0.5 * Math.sin((x + 5) * 0.45) + off * Math.exp(0.52 * (x + 5));
    };
    const draw = () => {
      let rainy = 0;
      for (let i = 0; i < RUNS; i++) {
        let hit = false;
        for (let k = 0; k < STEPS; k++) {
          const x = -5 + (k / (STEPS - 1)) * 10;
          if (Math.hypot(x - TOWN[0], path(i, x) - TOWN[1]) < NEAR) hit = true;
        }
        if (hit && i < shown) rainy++;
        for (let k = 0; k < STEPS - 1; k++) {
          const x0 = -5 + (k / (STEPS - 1)) * 10,
            x1 = -5 + ((k + 1) / (STEPS - 1)) * 10,
            o = (i * (STEPS - 1) + k) * 6;
          pos.set(
            Math.abs(path(i, x1)) < 2.95 ? [x0, 0.08, path(i, x0), x1, 0.08, path(i, x1)] : [0, 0, 0, 0, 0, 0],
            o,
          ); // a run that leaves the map is cut off there
          (hit ? wet : dry).toArray(col, o);
          (hit ? wet : dry).toArray(col, o + 3);
        }
      }
      geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true;
      geo.setDrawRange(0, shown * (STEPS - 1) * 2);
      countTag.userData.set(`rain in ${rainy} of ${shown} runs`);
      S.say(
        `Nobody can measure all the air exactly. So forecasters run the same weather rules many times, each from a start changed a tiny bit. Blue runs bring rain to the town; orange runs miss. ${
          shown === RUNS
            ? `${rainy} of 100 runs: the forecast says "${rainy}% chance of rain".`
            : `So far, ${rainy} of ${shown}. Show all 100 to read the chance.`
        } (A picture of the method, not real weather data.)`,
      );
    };
    S.slider("Runs shown", [1, RUNS, 25, 1], "", (v) => ((shown = v), draw()));
    S.slider("How unsure the start is", [1, 5, 2, 1], "", (v) => ((unsure = v), draw()));
  },
};

// ---------- weather: a weather station with a wind vane, spinning cups and two rain gauges ----------
SIMS["weather-station"] = {
  title: "A weather station",
  run(S) {
    const { T, scene, camera } = S,
      WINDS = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"],
      MM = 0.032, // drawn height of one millimetre of rain in a gauge
      vane = new T.Group(),
      cups = new T.Group(),
      gusts = [0, 1, 2].map(() => simArrow(S, 0xbfe6ff, 0.08)),
      gauges = [
        [1.5, 0.28],
        [3.1, 0.75],
      ].map(([x, r]) => {
        p3Cyl(T, [r, r, 1.8], 0, [x, 0.9, 1], scene, esGlass(T, 0.22));
        return {
          x,
          fill: p3Cyl(T, [r * 0.94, r * 0.94, 1], 0x3d93e0, [x, 0, 1], scene),
          tag: S.label("", [x, 2.25, 1], 0.55),
        };
      });
    let from = 225,
      speed = 12,
      rain = 20,
      turned = 0;
    p3Cyl(T, [4.6, 4.6, 0.2], 0x5c9a55, [0, -0.1, 0], scene);
    // the wind vane: its arrow points to where the wind comes from
    p3Cyl(T, [0.06, 0.06, 2.6], 0x8d949e, [-2.2, 1.3, 0], scene);
    evBox(T, [0.07, 0.07, 1.7], 0xe04a3a, [0, 0, 0.1], vane);
    const tip = new T.Mesh(new T.ConeGeometry(0.17, 0.45, 14).rotateX(-Math.PI / 2), simMat(T, 0xe04a3a));
    tip.position.z = -0.95;
    evBox(T, [0.04, 0.55, 0.6], 0xe04a3a, [0, 0, 0.85], vane);
    vane.add(tip);
    vane.position.set(-2.2, 2.65, 0);
    for (const [name, dx, dz] of [
      ["N", 0, -1.25],
      ["E", 1.25, 0],
      ["S", 0, 1.25],
      ["W", -1.25, 0],
    ])
      S.label(name, [-2.2 + dx, 0.25, dz], 0.6);
    // three cups on arms: faster wind spins them faster
    p3Cyl(T, [0.05, 0.05, 2], 0x8d949e, [0, 1, -1.2], scene);
    for (let i = 0; i < 3; i++) {
      const arm = new T.Group();
      evBox(T, [0.6, 0.04, 0.04], 0x8d949e, [0.3, 0, 0], arm);
      p3Ball(T, 0.16, 0xf0c040, [0.62, 0, 0], arm).scale.z = 0.6;
      arm.rotation.y = (i * 2 * Math.PI) / 3;
      cups.add(arm);
    }
    cups.position.set(0, 2.05, -1.2);
    scene.add(vane, cups);
    S.label("wind vane", [-2.2, 3.45, 0], 0.55);
    S.label("cups", [0, 2.65, -1.2], 0.55);
    S.label("rain gauges", [2.3, 2.9, 1], 0.55);
    camera.position.set(0.4, 4.4, 10);
    S.orbit.target.set(0.4, 1.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const b = from * DEG,
        [gx, gz] = [-Math.sin(b), Math.cos(b)], // the way the wind blows: away from where it comes from
        len = speed ? 0.7 + speed * 0.05 : 0;
      vane.rotation.y = -b;
      cups.rotation.y = S.calm ? speed * 0.05 : turned;
      gusts.forEach((g, i) =>
        g.set(
          -0.4 - gx * len * 0.5 + (i - 1) * gz * 1.1,
          3.6 + i * 0.25,
          -gz * len * 0.5 - (i - 1) * gx * 1.1,
          gx * len,
          0,
          gz * len,
        ),
      );
      for (const g of gauges) {
        const h = Math.max(0.01, rain * MM);
        g.fill.scale.y = h;
        g.fill.position.y = h / 2;
        g.tag.userData.set(`${rain} mm`);
      }
      S.say(
        `${speed ? `The vane's red arrow points to where the wind comes from: the ${WINDS[from / 45]}${from === 225 ? " (like the monsoon wind over much of India in June)" : ""}. ` : "No wind: the cups stand still, and the vane stays where the last wind left it. "}Faster wind spins the cups faster. ${rain ? `Both rain gauges show ${rain} mm. The wide one caught more water, but over a wider floor, so the depth is the same.` : "No rain today: both gauges are empty."}`,
      );
    };
    S.slider("Wind comes from", [0, 315, 225, 45], "°", (v) => ((from = v), draw()));
    S.slider("Wind speed", [0, 40, 12, 2], " km/h", (v) => ((speed = v), draw()));
    S.slider("Rain today", [0, 50, 20, 5], " mm", (v) => ((rain = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      turned += dt * speed * 0.35;
      cups.rotation.y = turned;
    });
  },
};

// ---------- Earth, our shared home: the air is a very thin skin ----------
SIMS["thin-skin-of-air"] = {
  title: "The thin skin of air",
  run(S) {
    const { T, scene, camera } = S,
      R = 3, // the Earth in the picture
      KM = R / 6371, // one kilometre in the picture
      LAYERS = [
        { km: 12, color: 0x8fd0ff, opacity: 0.5 }, // the weather layer (about 8 km at the poles, about 17 km at the equator)
        { km: 50, color: 0x6fb0ff, opacity: 0.22 },
        { km: 100, color: 0x5a90ff, opacity: 0.1 },
      ],
      shells = LAYERS.map(({ color, opacity }) =>
        p3Ball(
          T,
          1,
          0,
          [0, 0, 0],
          scene,
          new T.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false, side: T.BackSide }),
        ),
      ),
      station = evBox(T, [0.26, 0.07, 0.07], 0xffffff, [0, 0, 0], scene),
      at = (km, deg, stretch) => [
        (R + km * KM * stretch) * Math.sin(deg * DEG),
        (R + km * KM * stretch) * Math.cos(deg * DEG),
        0,
      ],
      tags = [
        S.label("weather: 12 km", [0, 0, 0], 0.7),
        S.label("100 km", [0, 0, 0], 0.7),
        S.label("station: 400 km", [0, 0, 0], 0.7),
      ];
    p3Ball(T, R, 0, [0, 0, 0], scene, new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 })).rotation.y =
      3.3; // India and Asia face the child
    station.material = new T.MeshBasicMaterial({ color: 0xffffff });
    camera.position.set(0, 1.2, 11.5);
    S.orbit.target.set(0, 0.6, 0);
    S.orbit.minDistance = 4.5;
    S.orbit.maxDistance = 18;
    S.slider("Stretch the air", [1, 10, 1, 1], "×", (k) => {
      shells.forEach((sh, i) => sh.scale.setScalar(R + LAYERS[i].km * KM * k));
      station.position.set(...at(400, -28, k));
      station.rotation.z = 28 * DEG;
      tags[0].position.set(...at(450 / k, 74, k));
      tags[1].position.set(...at(100 + 260 / k, 30, k));
      tags[2].position.set(...at(400 + 330 / k, -28, k));
      S.say(
        `${
          k === 1
            ? "This is the true scale. Can you even see the air? About three quarters of all the air, and nearly all the weather, is in the lowest 12 km or so. On a football that would be about as thick as two sheets of paper. A space station flies about 400 km up."
            : `Here the air is drawn ${k} times too thick, so you can see its layers. The air has no sharp edge: it thins and fades. People have agreed to call 100 km up the start of space.`
        } Every living being shares this one thin layer.`,
      );
    });
  },
};

// ---------- rhythms of nature: leaves that "sleep", and flowers that open at their own hours ----------
SIMS["sleeping-leaves-clock"] = {
  title: "Sleeping leaves and a flower clock",
  run(S) {
    const { T, scene, camera } = S,
      DARK_DAY = 25.5, // hours one round of the bean's own clock takes in steady dark: a little off 24 (here, a little slow)
      FLOWERS = [
        { name: "lotus", color: 0xf29ac0, opens: 5, shuts: 14, x: -2.9, z: 0.6 },
        { name: "four o'clock", color: 0xd63a8a, opens: 16, shuts: 7, x: -1.5, z: 2.2 },
        { name: "jasmine", color: 0xffffff, opens: 18, shuts: 8, x: 1.5, z: 2.2 },
        { name: "pavazhamalli", color: 0xffe9d0, opens: 20, shuts: 5, x: 2.9, z: 0.6 },
      ],
      // how open a flower is at hour h, if it opens at a and shuts at b (taking an hour and a half each way)
      openAt = (h, a, b) => {
        const since = (h - a + 48) % 24,
          lasts = (b - a + 24) % 24;
        return since < lasts ? p3Part(Math.min(since, lasts - since) / 1.5) : 0;
      },
      leafMat = simMat(T, 0x4fa34a, 0.8),
      leaves = [
        [1.3, 0],
        [1.3, Math.PI],
        [2.1, Math.PI / 2],
        [2.1, -Math.PI / 2],
      ].map(([y, turn]) => {
        const pivot = new T.Group(),
          arm = new T.Group();
        p3Ball(T, 0.5, 0, [0.75, 0, 0], arm, leafMat).scale.set(1.5, 0.08, 0.9);
        pivot.position.y = y;
        pivot.rotation.y = turn;
        pivot.add(arm);
        scene.add(pivot);
        return arm;
      }),
      sun = p3Ball(T, 0.45, 0, [0, 0, 0], scene, new T.MeshBasicMaterial({ color: 0xffd24a })),
      moon = p3Ball(T, 0.32, 0, [0, 0, 0], scene, new T.MeshBasicMaterial({ color: 0xdfe3ea })),
      box = evBox(T, [2.9, 3.3, 2.3], 0, [0, 1.65, 0], scene),
      timeTag = S.label("", [0, 4.3, 0], 0.75),
      boxTag = S.label("dark box", [0, 3.6, 0], 0.55);
    let hour = 9,
      dark = false;
    box.material = new T.MeshBasicMaterial({ color: 0x05070f, transparent: true, opacity: 0.35, depthWrite: false });
    p3Cyl(T, [4.4, 4.4, 0.2], 0x3f6f3a, [0, -0.1, 0.4], scene);
    p3Cyl(T, [0.5, 0.38, 0.6], 0xb5653a, [0, 0.3, 0], scene);
    p3Cyl(T, [0.06, 0.07, 2], 0x5f9a4a, [0, 1.4, 0], scene);
    S.label("bean plant", [0, -0.45, 1], 0.55);
    for (const f of FLOWERS) {
      p3Cyl(T, [0.04, 0.04, 0.9], 0x5f9a4a, [f.x, 0.45, f.z], scene);
      p3Ball(T, 0.15, 0xf2c94c, [f.x, 0.93, f.z], scene);
      f.petals = [0, 1, 2, 3, 4, 5].map((i) => {
        const pivot = new T.Group(),
          tilt = new T.Group();
        p3Ball(T, 0.3, f.color, [0, 0.42, 0], tilt).scale.set(0.65, 1.5, 0.25);
        pivot.position.set(f.x, 0.9, f.z);
        pivot.rotation.y = (i * Math.PI) / 3;
        pivot.add(tilt);
        scene.add(pivot);
        return tilt;
      });
      S.label(f.name, [f.x, -0.25 - (Math.abs(f.x) < 2 ? 0.45 : 0), f.z + 0.5], 0.5);
    }
    camera.position.set(0, 3, 9);
    S.orbit.target.set(0, 1.75, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      const h = hour % 24,
        sunUp = Math.max(0, Math.sin((Math.PI * (h - 6)) / 12)),
        a = (Math.PI * ((h + 18) % 12)) / 12, // how far across the sky the Sun (by day) or the Moon (by night) has gone
        inSky = [-5 * Math.cos(a), 0.4 + 4.6 * Math.sin(a), -3],
        ownHour = dark ? (hour * 24) / DARK_DAY : hour, // the hour the bean's own clock has reached
        up = 0.5 + 0.5 * Math.cos((2 * Math.PI * (ownHour - 13)) / 24),
        late = Math.round(hour - ownHour),
        open = FLOWERS.filter((f) => openAt(h, f.opens, f.shuts) > 0.5).map((f) => f.name);
      const day = h >= 6 && h < 18;
      sun.visible = day;
      moon.visible = !day;
      (day ? sun : moon).position.set(...inSky);
      S.sun.position.set(inSky[0], inSky[1], 4);
      S.sun.intensity = 0.15 + 1.9 * sunUp;
      S.ambient.intensity = 0.6 + 0.6 * sunUp;
      for (const arm of leaves) arm.rotation.z = 0.2 - 1.45 * (1 - up);
      for (const f of FLOWERS) for (const tilt of f.petals) tilt.rotation.x = 0.12 + 1.15 * openAt(h, f.opens, f.shuts);
      box.visible = boxTag.visible = dark;
      timeTag.userData.set(`Day ${Math.floor(hour / 24) + 1}, ${p3Hour(h)}`);
      S.say(
        `The bean's leaves ${up > 0.7 ? "are spread out flat" : up < 0.3 ? "hang down: the 'sleep' of leaves" : "are on the move"}. ${
          open.length ? `Open now: ${open.join(", ")}.` : "No flower here is open now."
        } ${
          dark
            ? `In the dark box the bean still keeps time, with a clock inside their own cells. With no morning light to set it, the clock drifts: ${late ? `about ${late} hour${late > 1 ? "s" : ""} late by now` : "only a little so far"}.`
            : "Each flower opens when their own visitors are about: bees by day, moths by night."
        } (Hours are rough, and differ with place and season.)`,
      );
    };
    S.slider("Hours gone by", [0, 71, 9, 1], "", (v) => ((hour = v), draw()));
    S.toggle("Bean in a dark box", false, (on) => ((dark = on), draw()));
  },
};

// ---------- the tiny computer inside things: a washing machine follows its list ----------
SIMS["washing-machine-list"] = {
  title: "The washing machine's list",
  run(S) {
    const { T, scene, camera } = S,
      LINES = [
        "Wait: door shut?",
        "Fill until FULL",
        "Wash: turn drum",
        "Drain until EMPTY",
        "Spin fast",
        "Beep! Done",
      ],
      X = 1.6, // where the machine stands
      R = 0.82, // the round window
      door = new T.Group(),
      drum = new T.Group(),
      water = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0x3d93e0 })),
      spill = p3Cyl(T, [1.9, 1.9, 0.04], 0x3d93e0, [X, 0.02, 1.3], scene),
      panel = mechText(S, [0, 0, 0], 0.0105, 6, true),
      doorTag = S.label("", [X, -0.4, 1], 0.55),
      waterTag = S.label("", [X, -0.95, 1], 0.55);
    let ticks = 0,
      doorShut = true,
      sensorOk = true,
      line = 0;
    evBox(T, [2.6, 3.3, 2], 0xeef1f4, [X, 1.65, 0], scene);
    const hole = new T.Mesh(new T.CircleGeometry(R + 0.05, 40), new T.MeshBasicMaterial({ color: 0x10141c }));
    hole.position.set(X, 1.6, 1.01);
    for (let i = 0; i < 3; i++) evBox(T, [1.5, 0.07, 0.02], 0x9aa3ad, [0, 0, 0], drum).rotation.z = (i * Math.PI) / 3;
    drum.position.set(X, 1.6, 1.02);
    water.position.set(X, 1.6, 1.04);
    const ring = new T.Mesh(new T.TorusGeometry(R + 0.08, 0.08, 10, 40), simMat(T, 0x8d949e, 0.4));
    ring.position.x = R + 0.1;
    door.add(ring);
    p3Cyl(T, [R, R, 0.02], 0, [R + 0.1, 0, 0], door, esGlass(T, 0.25)).rotation.x = Math.PI / 2;
    door.position.set(X - R - 0.1, 1.6, 1.1);
    evBox(T, [1.1, 0.06, 0.8], 0x2f8f5b, [X, 3.33, 0], scene); // the board the chip sits on
    evBox(T, [0.45, 0.12, 0.45], 0x15171c, [X, 3.42, 0], scene);
    scene.add(hole, drum, water, door);
    S.label("chip", [X, 3.95, 0], 0.6);
    camera.position.set(0.3, 2.2, 8.8);
    S.orbit.target.set(0.3, 1.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const draw = () => {
      let level = 0; // how much water is in the drum: 0.5 is "full", 1 is over the top
      line = 0;
      for (let k = 0; k < ticks; k++) {
        if (line === 0) line = doorShut ? 1 : 0;
        else if (line === 1) {
          level = Math.min(1, level + 0.5);
          if (sensorOk) line = 2;
        } else if (line === 3) (level = 0), (line = 4);
        else if (line < 5) line++;
      }
      const top = -R + 2 * R * level * 0.9,
        half = Math.acos(Math.max(-1, Math.min(1, -top / R))),
        shape = new T.Shape().absarc(0, 0, R, -Math.PI / 2 - half, -Math.PI / 2 + half, false),
        flood = line === 1 && level === 1;
      water.geometry.dispose();
      water.geometry = new T.ExtrudeGeometry(shape, { depth: 0.01, bevelEnabled: false });
      water.visible = level > 0;
      spill.visible = flood;
      door.rotation.y = doorShut ? 0 : -1.9;
      doorTag.userData.set(`door sensor: ${doorShut ? "SHUT" : "OPEN"}`);
      waterTag.userData.set(
        `water sensor: ${!sensorOk ? "broken" : level >= 0.5 ? "FULL" : level ? "not full" : "EMPTY"}`,
      );
      panel.set(LINES.map((t, i) => `${i === line ? ">" : "  "} ${i + 1} ${t}`));
      S.say(
        [
          doorShut
            ? "The chip reads its list from the top. Line 1: it asks the door sensor, which says SHUT, so it may go on. Slide the clock."
            : "Line 1: the chip asks the door sensor. It says OPEN, so the chip waits, and it will wait for ever. Shut the door.",
          !sensorOk
            ? `Line 2: the chip fills and keeps asking the water sensor. The sensor is broken and never says FULL, so the chip keeps filling${flood ? " and water spills on the floor" : ""}. A chip cannot see: it believes its sensors.`
            : "Line 2: the chip opens the water valve and keeps asking the water sensor: is it FULL yet?",
          "Line 3: the sensor said FULL, so the chip shut the valve. Now it turns the drum to wash.",
          "Line 4: the chip opens the drain and waits for the water sensor to say EMPTY.",
          "Line 5: the chip spins the drum fast, to fling water out of the clothes.",
          "Line 6: beep! The list is done. The chip did just what its list said, in order, and nothing else.",
        ][line] +
          (line === 5 || !sensorOk ? " (A real machine's list has thousands of lines, with safety checks.)" : ""),
      );
    };
    S.slider("Clock ticks", [0, 7, 2, 1], "", (v) => ((ticks = v), draw()));
    S.toggle("Door shut", true, (on) => ((doorShut = on), draw()));
    S.toggle("Water sensor works", true, (on) => ((sensorOk = on), draw()));
    S.frame((dt) => {
      if (!S.calm) drum.rotation.z += dt * (line === 2 ? 2 : line === 4 ? 14 : 0);
    });
  },
};

// ---------- where we use electricity: from the power station to the fan ----------
SIMS["station-to-fan"] = {
  title: "From the power station to my fan",
  run(S) {
    const { T, scene, camera } = S,
      STOPS = [
        [
          [-4.6, 2.4, 0],
          "A power station makes mains electricity. At Idukki in Kerala, falling water turns its machines.",
        ],
        [[-2.7, 3.5, 0], "Tall towers carry it across the land on thick wires. Never go near these wires."],
        [[-0.9, 3.5, 0], "The wires run for many kilometres, over fields and hills."],
        [
          [0.8, 2.6, 0],
          "A transformer near your street makes the electricity weaker, to suit homes. It can still kill.",
        ],
        [[2.2, 2.9, 0.2], "A wire comes to the house and passes through a meter."],
        [[3.5, 2.45, 0.2], "Wires inside the wall lead to the switch and the fan. Switch on!"],
      ],
      wire = p3Pipe(
        T,
        STOPS.map(([p]) => p),
        0.045,
        0xe8c24a,
        scene,
      ),
      dot = p3Ball(T, 0.17, 0, [0, 0, 0], scene, new T.MeshBasicMaterial({ color: 0xfff27a })),
      gap = p3Ball(T, 0.2, 0, [-1.8, 3.5, 0], scene, new T.MeshBasicMaterial({ color: 0xff4a3a })),
      gapTag = S.label("break in the line", [-1.8, 4.15, 0], 0.55),
      fan = new T.Group(),
      hand = new T.Group(),
      bulb = p3Ball(T, 0.15, 0, [4.4, 2.3, 0.2], scene, new T.MeshBasicMaterial()),
      torch = p3Ball(T, 0.1, 0, [3.98, 0.86, 0.5], scene, new T.MeshBasicMaterial());
    let along = 0,
      cut = false;
    evBox(T, [11.6, 0.2, 3.4], 0x5c8a4a, [0, -0.1, 0], scene);
    evBox(T, [1.7, 1.7, 1.5], 0x8fa3b8, [-4.6, 0.85, 0], scene);
    p3Cyl(T, [0.2, 0.28, 1.3], 0xb9c2cc, [-5.1, 2.3, -0.3], scene);
    evBox(T, [0.1, 0.8, 0.1], 0x6d7785, [-4.6, 2.05, 0], scene);
    for (const x of [-2.7, -0.9]) {
      evBox(T, [0.14, 3.5, 0.14], 0x8d949e, [x, 1.75, 0], scene);
      evBox(T, [0.1, 0.1, 1.1], 0x8d949e, [x, 3.3, 0], scene);
      evBox(T, [0.5, 0.08, 0.5], 0x8d949e, [x, 0.04, 0], scene);
    }
    evBox(T, [0.12, 2.6, 0.12], 0x6b5a45, [0.8, 1.3, 0], scene);
    evBox(T, [0.5, 0.6, 0.4], 0x6d7785, [0.8, 1.9, 0.26], scene);
    // the house, open at the front
    evBox(T, [2.8, 0.1, 1.9], 0xc9b99a, [3.5, 0.05, 0], scene);
    evBox(T, [2.8, 2.7, 0.1], 0xe8d9b8, [3.5, 1.4, -0.95], scene);
    evBox(T, [0.1, 2.7, 1.9], 0xdccdac, [2.15, 1.4, 0], scene);
    evBox(T, [0.1, 2.7, 1.9], 0xdccdac, [4.85, 1.4, 0], scene);
    evBox(T, [3.1, 0.12, 2.2], 0xb4553a, [3.5, 2.8, 0], scene);
    evBox(T, [0.05, 0.3, 0.05], 0x555555, [3.5, 2.6, 0.2], scene);
    for (let i = 0; i < 3; i++) {
      const arm = new T.Group();
      evBox(T, [0.7, 0.03, 0.2], 0x7a5a3a, [0.42, 0, 0], arm);
      arm.rotation.y = (i * 2 * Math.PI) / 3;
      fan.add(arm);
    }
    fan.position.set(3.5, 2.45, 0.2);
    p3Cyl(T, [0.32, 0.32, 0.04], 0xffffff, [2.75, 1.7, -0.88], scene).rotation.x = Math.PI / 2;
    evBox(T, [0.04, 0.24, 0.02], 0x15171c, [0, 0.11, 0], hand);
    hand.position.set(2.75, 1.7, -0.84);
    evBox(T, [0.9, 0.7, 0.5], 0x8a5a3a, [4.25, 0.4, 0.5], scene);
    p3Cyl(T, [0.08, 0.08, 0.45], 0xd0453a, [4.25, 0.86, 0.5], scene).rotation.z = Math.PI / 2;
    scene.add(fan, hand);
    S.label("power station", [-4.4, 3.45, 0], 0.55);
    S.label("transformer", [0.8, 3.15, 0], 0.5);
    S.label("fan", [3.5, 3.3, 0.2], 0.55);
    S.label("clock", [2.75, 1.2, -0.8], 0.45);
    S.label("torch", [4.25, 1.25, 0.6], 0.45);
    camera.position.set(-0.3, 2.8, 11);
    S.orbit.target.set(-0.3, 1.6, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    const draw = () => {
      const at = Math.round(along * (STOPS.length - 1));
      dot.position.copy(wire.userData.curve.getPoint(along));
      dot.visible = !cut;
      gap.visible = gapTag.visible = cut;
      wire.material.color.set(cut ? 0x666b73 : 0xe8c24a);
      bulb.material.color.set(cut ? 0x3a3f47 : 0xfff2a0);
      torch.material.color.set(cut ? 0xfff2a0 : 0x3a3f47);
      S.say(
        cut
          ? "Power cut! Somewhere the path is broken, so no mains electricity reaches the house. The fan and the bulb stop. The torch and the wall clock keep working: they carry their own cells."
          : `Step ${at + 1} of ${STOPS.length}: ${STOPS[at][1]} ${at === STOPS.length - 1 ? "The dot only shows the path: nothing travels all that way. The wire is already full of tiny charges, and the station's push passes along them." : "(Not to scale.)"}`,
      );
    };
    S.slider("Follow the wire", [0, 1, 0.3, 0.01], "", (u) => ((along = u), draw()));
    S.toggle("Power cut", false, (on) => ((cut = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      if (!cut) fan.rotation.y += dt * 9;
      hand.rotation.z -= dt * 0.8;
    });
  },
};

// ---------- light sources: which things make their own light? ----------
SIMS["light-maker-or-not"] = {
  title: "Light maker or not?",
  run(S) {
    const { T, scene, camera } = S,
      glow = (color) => new T.MeshBasicMaterial({ color }),
      shiny = new T.MeshPhongMaterial({ color: 0xc9d2da, shininess: 120, specular: 0xffffff }),
      torchLamp = new T.SpotLight(0xfff6d0, 0, 0, 0.55, 0.5, 0),
      diyaLamp = new T.PointLight(0xffa040, 0, 0, 2),
      phoneLamp = new T.PointLight(0xa0c8ff, 0, 0, 2),
      flyLamp = new T.PointLight(0xd8ff5a, 0.5, 0, 2),
      beam = new T.Mesh(
        new T.ConeGeometry(0.95, 2.6, 24, 1, true).rotateZ(Math.PI / 2),
        new T.MeshBasicMaterial({
          color: 0xfff6d0,
          transparent: true,
          opacity: 0.13,
          depthWrite: false,
          side: T.DoubleSide,
        }),
      ),
      lamp = p3Ball(T, 0.2, 0, [0, 4.35, 0], scene, glow(0)),
      torchTip = p3Cyl(T, [0.2, 0.14, 0.12], 0, [-2.2, 1.3, 0.2], scene, glow(0)),
      flame = new T.Mesh(new T.ConeGeometry(0.08, 0.3, 12), glow(0xffb030)),
      screen = evBox(T, [0.4, 0.72, 0.02], 0, [2.6, 1.52, 0.27], scene),
      fly = p3Ball(T, 0.07, 0, [-2.9, 3.1, -0.6], scene, glow(0xd8ff5a)),
      on = { torch: true, diya: false, phone: false };
    let room = 0.2;
    // the room: these walls only show when light falls on them
    evBox(T, [8.2, 0.2, 4.4], 0x9a8468, [0, -0.1, 0], scene);
    evBox(T, [8.2, 4.7, 0.2], 0xd9cfc0, [0, 2.35, -2.1], scene);
    evBox(T, [0.2, 4.7, 4.4], 0xcfc4b3, [-4.1, 2.35, 0], scene);
    evBox(T, [0.2, 4.7, 4.4], 0xcfc4b3, [4.1, 2.35, 0], scene);
    evBox(T, [6.6, 1.1, 1.3], 0x7a5236, [0, 0.55, 0.1], scene);
    // window with the night sky and the Moon
    evBox(T, [1.8, 1.6, 0.04], 0, [2.5, 3.1, -1.98], scene).material = glow(0x0b1634);
    const moon = new T.Mesh(new T.CircleGeometry(0.32, 32), glow(0xe9e6d6));
    moon.position.set(2.7, 3.3, -1.94);
    // torch
    p3Cyl(T, [0.12, 0.12, 0.7], 0xd0453a, [-2.6, 1.3, 0.2], scene).rotation.z = Math.PI / 2;
    torchTip.rotation.z = -Math.PI / 2;
    torchLamp.position.set(-2.15, 1.35, 0.2);
    torchLamp.target.position.set(0.6, 1.6, 0);
    beam.position.set(-0.85, 1.36, 0.2);
    // diya, spoon in a steel tumbler, mirror, phone
    p3Ball(T, 0.24, 0xb5653a, [-1.2, 1.2, 0.3], scene).scale.y = 0.5;
    flame.position.set(-1.2, 1.44, 0.3);
    diyaLamp.position.set(-1.2, 1.6, 0.4);
    p3Cyl(T, [0.2, 0.16, 0.36], 0, [0.1, 1.29, 0.2], scene, shiny);
    evBox(T, [0.07, 0.7, 0.04], 0, [0.1, 1.7, 0.2], scene).material = shiny;
    p3Ball(T, 0.2, 0, [0.1, 2.15, 0.2], scene, shiny).scale.set(0.8, 1.15, 0.3);
    evBox(T, [0.85, 1.05, 0.06], 0x5a3a22, [1.35, 1.64, 0.1], scene).rotation.y = -0.45;
    const glass = new T.Mesh(new T.PlaneGeometry(0.68, 0.88), shiny);
    glass.position.set(1.33, 1.64, 0.15);
    glass.rotation.y = -0.45;
    evBox(T, [0.48, 0.82, 0.05], 0x15171c, [2.6, 1.52, 0.24], scene);
    screen.material = glow(0);
    phoneLamp.position.set(2.6, 1.6, 0.7);
    flyLamp.position.copy(fly.position);
    scene.add(moon, torchLamp, torchLamp.target, beam, flame, diyaLamp, glass, phoneLamp, flyLamp);
    for (const [name, x, y, z] of [
      ["torch", -2.7, 0.75, 0.8],
      ["diya", -1.2, 0.75, 0.8],
      ["spoon", 0.1, 0.75, 0.8],
      ["mirror", 1.35, 0.75, 0.8],
      ["phone", 2.6, 0.75, 0.8],
      ["firefly", -2.9, 3.5, -0.6],
      ["Moon", 2.5, 4.2, -1.9],
    ])
      S.label(name, [x, y, z], 0.5);
    camera.position.set(0, 2.5, 9.4);
    S.orbit.target.set(0, 2.1, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 12;
    const draw = () => {
      const makers = [
          "the firefly",
          on.torch && "the torch",
          on.diya && "the diya flame",
          on.phone && "the phone screen",
          room > 0 && "the room lamp",
        ].filter(Boolean),
        lit = makers.length > 1;
      S.ambient.intensity = 0.012 + room * 0.9;
      S.sun.intensity = room * 1.3;
      lamp.material.color.setScalar(0.08 + room * 0.92);
      torchLamp.intensity = on.torch ? 5 : 0;
      torchTip.material.color.set(on.torch ? 0xfff6d0 : 0x22262c);
      beam.visible = on.torch;
      flame.visible = on.diya;
      diyaLamp.intensity = on.diya ? 2.2 : 0;
      screen.material.color.set(on.phone ? 0xa8d4ff : 0x05070a);
      phoneLamp.intensity = on.phone ? 1 : 0;
      S.say(
        `Making light now: ${makers.join(", ")}. ${
          lit
            ? "The steel spoon, the mirror and the walls make no light. You see them because they send some of that light back to your eyes."
            : "The spoon and the mirror are still on the table, but they make no light, so in the dark you cannot see them. The firefly makes light inside their own body."
        } The Moon makes no light either: it sends back the Sun's light.`,
      );
    };
    S.slider("Room lamp", [0, 1, 0.2, 0.1], "", (v) => ((room = v), draw()));
    for (const [label, key] of [
      ["Torch", "torch"],
      ["Diya", "diya"],
      ["Phone screen", "phone"],
    ])
      S.toggle(label, on[key], (isOn) => ((on[key] = isOn), draw()));
    S.frame((dt, t) => {
      const pulse = S.calm ? 1 : 0.55 + 0.45 * Math.sin(t * 3);
      fly.scale.setScalar(0.7 + pulse * 0.6);
      flyLamp.intensity = 0.5 * pulse;
    });
  },
};

// ---------- volume and pitch: one string, changed four ways ----------
SIMS["string-four-ways"] = {
  title: "One string: loud or soft, high or low",
  run(S) {
    const { T, scene, camera } = S,
      BASE = { len: 60, pull: 4, thick: 0.4, hz: 220 }, // a string like this gives about 220 Hz; other pitches are worked out from it
      CM = 0.085, // drawn length of one centimetre
      X0 = -3.9, // the fixed end
      EDGE = 4.2, // the table's edge, where the string bends down to the bottle
      Y = 1, // how high the string runs above the table
      bridge = evBox(T, [0.12, 1.1, 1], 0xe8963a, [0, 0, 0], scene),
      still = evBox(T, [1, 0.04, 0.04], 0xf2e6c0, [0, Y, 0], scene),
      fill = p3Cyl(T, [0.3, 0.3, 1], 0x3d93e0, [EDGE + 0.1, 0, 0], scene),
      swing = [1, -1].map(() => waveCurve(T, 60, 0xf2e6c0, 0.04, 0.45)),
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true),
      set = { ...BASE, pluck: 4 };
    let string = null,
      note = "";
    evBox(T, [8.6, 0.3, 1.7], 0x8a5a3a, [0, -0.15, 0], scene);
    evBox(T, [0.12, 1.1, 1], 0x5a3a22, [X0, 0.5, 0], scene);
    evBox(T, [0.12, 1.1, 1], 0x5a3a22, [EDGE, 0.5, 0], scene);
    evBox(T, [0.04, 2, 0.04], 0xf2e6c0, [EDGE + 0.1, Y - 1, 0], scene);
    p3Cyl(T, [0.34, 0.34, 1.3], 0, [EDGE + 0.1, -1.65, 0], scene, esGlass(T, 0.25));
    scene.add(...swing);
    const bridgeTag = S.label("bridge", [0, 1.55, 0], 0.55);
    S.label("bottle of water", [EDGE - 0.6, -2.6, 0], 0.55);
    camera.position.set(0.2, 2, 9.4);
    S.orbit.target.set(0.2, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    const hz = () => BASE.hz * (BASE.len / set.len) * Math.sqrt(set.pull / BASE.pull) * (BASE.thick / set.thick),
      end = () => X0 + set.len * CM,
      shape = (x, how) => Y + how * set.pluck * 0.09 * Math.sin((Math.PI * (x - X0)) / (set.len * CM));
    const draw = () => {
      const f = Math.round(hz()),
        width = 0.03 + set.thick * 0.14;
      if (string?.userData.width !== width) {
        if (string) scene.remove(string), string.geometry.dispose(), string.material.dispose();
        string = waveCurve(T, 60, 0xf2e6c0, width);
        string.userData.width = width;
        scene.add(string);
      }
      bridge.position.set(end(), 0.5, 0);
      bridgeTag.position.x = end() + 0.9;
      still.scale.set(EDGE + 0.1 - end(), width / 0.04, 1);
      still.position.x = (EDGE + 0.1 + end()) / 2;
      fill.scale.y = 0.13 * set.pull;
      fill.position.y = -2.28 + fill.scale.y / 2;
      swing.forEach((line, i) => line.userData.put(X0, end(), (x) => shape(x, i ? -1 : 1)));
      if (S.calm) string.userData.put(X0, end(), (x) => shape(x, 1));
      panel.set([`Pitch: ${f} Hz`, `Loudness: ${set.pluck < 4 ? "soft" : set.pluck < 8 ? "medium" : "loud"}`]);
      S.say(
        `This string shakes to and fro ${f} times a second: ${f} hertz (drawn in slow motion). Pluck harder: a wider swing and a louder sound, but the same pitch. Shorter, tighter or thinner: a higher pitch. Four times the pull gives only twice the pitch.${note}`,
      );
    };
    S.slider("Pluck (soft to hard)", [1, 10, 4, 1], "", (v) => ((set.pluck = v), draw()));
    S.slider("Length", [30, 90, 60, 5], " cm", (v) => ((set.len = v), draw()));
    S.slider("Pull (bottles of water)", [1, 9, 4, 1], "", (v) => ((set.pull = v), draw()));
    S.slider("Thickness", [0.2, 0.8, 0.4, 0.1], " mm", (v) => ((set.thick = v), draw()));
    S.buttons([
      [
        "🔊 Hear it",
        () => {
          note =
            (waveBeep([{ freq: hz(), vol: set.pluck / 10 }], 1.2) ? "" : WAVE_NO_SOUND) +
            (hz() < 130
              ? " (A phone's small speaker can hardly play a note this low.)"
              : " (Our ears also hear some pitches as louder than others.)");
          draw();
        },
      ],
    ]);
    S.frame((dt, t) => {
      if (S.calm) return;
      const swingNow = Math.cos((2 * Math.PI * t * hz()) / 110);
      string.userData.put(X0, end(), (x) => shape(x, swingNow));
    });
  },
};
