/* 3D scenes about what happens inside cells: the rooms of a cell, a protein's journey, cell division, DNA and enzymes
   (list: app/content/3d_sims/batch08.md and batch10.md). Engine and the way a scene is written: 12-sim-engine.js. The
   turn-and-tap viewer and the small drawing helpers (labelledViewer, lifeMat, lifeMesh, lifeMito, lifeDna) are in
   12-sims-life.js; bodyTube, bodyAlong and bodyRandom are in 12-sims-body.js; atomStick is in 12-sims-atoms.js.
   A cell is "she", and DNA, RNA and enzymes are never "it" in the words a child reads. */

const cellsClamp = (x) => Math.max(0, Math.min(1, x));
// how far through a stage that lasts from a to b the time t is (0 to 1), with a soft start and stop
const cellsSpan = (t, a, b) => {
  const u = cellsClamp((t - a) / (b - a));
  return u * u * (3 - 2 * u);
};
// A walk through time: a slider from 0 to 100 and a "Next step" button that plays the next step to its end (in one jump
// for a child who asked for less motion). stops: the times at which the steps begin. draw(t) redraws the picture.
function cellsWalk(S, stops, draw) {
  let t = 0,
    goal = null,
    own = false;
  const sl = S.slider("Time", [0, 100, 0, 1], "", (v) => {
      t = v;
      if (!own) goal = null;
      draw(v);
    }),
    go = (v) => {
      own = true;
      sl.set(v);
      own = false;
    };
  S.buttons([
    [
      "Next step ▶",
      () => {
        const k = cellsStep(stops, t);
        goal = t >= 99.5 ? 0 : k + 2 < stops.length ? stops[k + 2] - 1 : 100; // the end of the step after this one
        if (S.calm || goal < t) {
          go(goal);
          goal = null;
        }
      },
    ],
  ]);
  S.frame((dt) => {
    if (goal === null) return;
    const v = Math.min(goal, t + dt * 12);
    go(v);
    if (v >= goal) goal = null;
  });
  return { redraw: () => draw(t) };
}
// which step a time belongs to
const cellsStep = (stops, t) => stops.reduce((k, s, i) => (t >= s ? i : k), 0);

// An animal cell cut in half, with her rooms: used by the two scenes below. Gives the groups to name, the places a
// protein passes, crowd(v) (how many small things are shown, 0 to 100) and move(t) (the small things drifting).
function cellsBuild(S) {
  const { T, scene } = S,
    rnd = bodyRandom(23),
    R = 2.6,
    NUC = new T.Vector3(-0.7, 0.3, -1.0),
    GOLGI = new T.Vector3(1.3, -0.75, -0.5),
    HUB = new T.Vector3(0.3, -0.2, -0.7),
    LYSO = new T.Vector3(-0.2, -1.7, -0.5),
    GATE = new T.Vector3(1.9, -1.75, -0.3),
    group = (...l) => {
      const g = new T.Group();
      g.add(...l);
      scene.add(g);
      return g;
    },
    // a free spot in the jelly: inside the half ball, clear of the nucleus, the rough ER and the Golgi body
    spot = () => {
      for (;;) {
        const p = new T.Vector3(rnd() * 2 - 1, rnd() * 2 - 1, -0.1 - rnd() * 0.8).multiplyScalar(R - 0.3);
        if (p.length() < R - 0.4 && p.distanceTo(NUC) > (p.x > NUC.x ? 1.8 : 1.2) && p.distanceTo(GOLGI) > 0.8)
          return p;
      }
    };
  S.ambient.intensity = 1.6;
  S.sun.intensity = 1.6;

  const skinMat = lifeMat(T, 0xf2a7c3, 0.25, { side: T.DoubleSide }),
    shell = new T.Mesh(new T.SphereGeometry(R, 48, 32, Math.PI, Math.PI), skinMat),
    rim = new T.Mesh(new T.TorusGeometry(R, 0.06, 8, 64), lifeMat(T, 0xe0708f)),
    membrane = group(shell, rim);
  shell.userData.nopick = true;

  // the nucleus: a see-through ball with the DNA thread inside and little doors (pores) in her skin
  const poreMat = lifeMat(T, 0x25235e),
    doorWay = new T.Vector3(0.31, 0, 0.95),
    pores = [doorWay.clone()];
  while (pores.length < 14) {
    const d = new T.Vector3(rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 0.9 + 0.1).normalize();
    if (pores.every((q) => q.distanceTo(d) > 0.4)) pores.push(d);
  }
  const nucleus = group(
    new T.Mesh(new T.SphereGeometry(0.95, 32, 20), lifeMat(T, 0x6f6bd6, 0.55, { emissive: 0x000000 })),
    lifeDna(T, 0.5),
    ...pores.map((d) =>
      lifeMesh(T, new T.SphereGeometry(0.08, 10, 8), poreMat, d.clone().multiplyScalar(0.93).toArray()),
    ),
  );
  nucleus.position.copy(NUC);

  // rough ER: folded sheets wrapped round one side of the nucleus, dotted with ribosomes
  const erMat = lifeMat(T, 0x35b5a4, 0.9, { side: T.DoubleSide, emissive: 0x000000 }),
    sheets = [1.15, 1.35, 1.55].map(
      (r) =>
        new T.Mesh(new T.SphereGeometry(r, 24, 10, 0.75 * Math.PI, 0.5 * Math.PI, 0.3 * Math.PI, 0.4 * Math.PI), erMat),
    ),
    dotGeo = new T.SphereGeometry(0.04, 6, 4),
    erDots = new T.InstancedMesh(dotGeo, lifeMat(T, 0x7a3b12), 150),
    dummy = new T.Object3D();
  for (let i = 0; i < 150; i++) {
    const phi = (0.75 + rnd() * 0.5) * Math.PI,
      th = (0.3 + rnd() * 0.4) * Math.PI,
      r = [1.15, 1.35, 1.55][i % 3] + 0.03;
    dummy.position.set(-r * Math.cos(phi) * Math.sin(th), r * Math.cos(th), r * Math.sin(phi) * Math.sin(th));
    dummy.updateMatrix();
    erDots.setMatrixAt(i, dummy.matrix);
  }
  const er = group(...sheets, erDots);
  er.position.copy(NUC);

  // Golgi body: a stack of flat curved bags
  const golgiMat = lifeMat(T, 0xf2b84b, 1, { emissive: 0x000000 }),
    golgi = group(
      ...[0, 1, 2, 3, 4].map((k) => {
        const w = 0.62 - k * 0.05,
          bag = bodyTube(
            T,
            [
              [-w, 0.13, 0],
              [0, 0, 0],
              [w, 0.13, 0],
            ],
            0.065,
            golgiMat,
          );
        bag.position.y = 0.34 - k * 0.17;
        bag.scale.z = 4.5;
        return bag;
      }),
    );
  golgi.position.copy(GOLGI);

  const mitos = group(
      ...Array.from({ length: 22 }, () => lifeMito(T, spot().toArray(), [rnd() * 3, rnd() * 3, rnd() * 3], 0.95)),
    ),
    lysoMat = lifeMat(T, 0x9ccc3c, 1, { emissive: 0x000000 }),
    lysoGeo = new T.SphereGeometry(0.17, 16, 12),
    lysos = group(
      ...Array.from({ length: 10 }, (_, i) => lifeMesh(T, lysoGeo, lysoMat, (i ? spot() : LYSO).toArray())),
    );

  // tracks from near the middle out to the membrane, and little bags riding along them
  const trackMat = lifeMat(T, 0xdfe8ff, 1, { emissive: 0x000000 }),
    ends = [GATE.clone()];
  while (ends.length < 12) {
    const d = new T.Vector3(rnd() * 2 - 1, rnd() * 2 - 1, -rnd() * 0.9).normalize().multiplyScalar(R - 0.05);
    if (ends.every((q) => q.distanceTo(d) > 1.1)) ends.push(d);
  }
  const tracks = group(...ends.map((e) => atomStick(T, HUB, e, 0.022, trackMat))),
    bagMat = lifeMat(T, 0x9fe3ff, 0.85, { emissive: 0x000000 }),
    bagGeo = new T.SphereGeometry(0.1, 12, 10),
    bags = group(...Array.from({ length: 26 }, () => new T.Mesh(bagGeo, bagMat))),
    bagPhase = bags.children.map(() => rnd()),
    ribosomes = new T.InstancedMesh(dotGeo, lifeMat(T, 0xb5651d, 1, { emissive: 0x000000 }), 700);
  for (let i = 0; i < 700; i++) {
    dummy.position.copy(spot());
    dummy.updateMatrix();
    ribosomes.setMatrixAt(i, dummy.matrix);
  }
  scene.add(ribosomes);
  const mitoHome = mitos.children.map((m) => m.position.clone());
  return {
    NUC,
    GOLGI,
    LYSO,
    GATE,
    door: NUC.clone().addScaledVector(doorWay, 0.95),
    erEdge: NUC.clone().add(new T.Vector3(1.1, 0, 1.1)),
    rooms: { membrane, nucleus, er, golgi, mitos, lysos, tracks, bags, ribosomes },
    crowd(v) {
      const show = (g, lo, hi) => g.children.forEach((o, i) => (o.visible = i < lo + ((hi - lo) * v) / 100));
      show(mitos, 5, 22);
      show(lysos, 3, 10);
      show(bags, 6, 26);
      ribosomes.count = Math.round(60 + 6.4 * v);
    },
    // little bags ride outwards along the tracks, and the mitochondria drift (a real cell never holds still)
    move(t) {
      bags.children.forEach((b, i) => {
        const u = (bagPhase[i] + t * 0.05) % 1;
        b.position.lerpVectors(HUB, ends[i % ends.length], 0.12 + 0.85 * u);
      });
      mitos.children.forEach((m, i) =>
        m.position.set(
          mitoHome[i].x + Math.sin(t * 0.7 + i) * 0.05,
          mitoHome[i].y + Math.cos(t * 0.6 + i * 2) * 0.05,
          mitoHome[i].z,
        ),
      );
    },
  };
}

SIMS["cell-rooms"] = {
  title: "Inside a cell: the rooms",
  run(S) {
    const cell = cellsBuild(S),
      r = cell.rooms;
    S.camera.position.set(0.6, 1.6, 8.2);
    S.orbit.target.set(0, 0, -0.4);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    let crowd = 25;
    const viewer = labelledViewer(
      S,
      [
        {
          id: "nuc",
          name: "Nucleus",
          job: "A room with a double skin that holds the DNA (the pale thread). Copies of single genes go out through the little doors, called pores. She is more a library than a boss: signals from the rest of the cell say which genes to copy.",
          objs: [r.nucleus],
          at: [-1.5, 1.55, -1],
        },
        {
          id: "er",
          name: "Rough ER",
          job: "A maze of flat folded bags. The dots on them are ribosomes. A protein built there is fed inside the bag, where the chain is folded and checked.",
          objs: [r.er],
          at: [0.9, 1.5, -0.4],
        },
        {
          id: "golgi",
          name: "Golgi body",
          tag: "Golgi",
          job: "A stack of flat bags. Here each protein gets a label, like a postal address, and is sent on: to the membrane, to a lysosome, or out of the cell.",
          objs: [r.golgi],
          at: [1.75, -0.05, -0.3],
        },
        {
          id: "mito",
          name: "Mitochondria",
          job: "Rooms with two skins, where the cell uses oxygen to get energy out of food. They do other work too, and long ago their ancestors were free-living bacteria.",
          objs: [r.mitos],
          at: [-1.7, -0.75, -0.3],
        },
        {
          id: "lyso",
          name: "Lysosomes",
          job: "Small bags of strong juice that break down worn-out parts and swallowed germs, so the building blocks can be used again.",
          objs: [r.lysos],
          at: [-0.2, -2.1, -0.4],
        },
        {
          id: "ribo",
          name: "Ribosomes",
          job: "The brown dots. Each one builds proteins by reading a copy of a gene. Some float free and some sit on the rough ER. A real cell has lakhs of them.",
          objs: [r.ribosomes],
          at: [-0.2, 2.2, -0.3],
        },
        {
          id: "tracks",
          name: "Tracks and bags",
          tag: "Tracks",
          job: "Thin tracks made of protein. Tiny walking proteins pull little bags (the blue bubbles) along them, a little like a person pulling a cart along a rope.",
          objs: [r.tracks, r.bags],
          at: [1.7, -1.8, 0],
        },
        {
          id: "skin",
          name: "Cell membrane",
          tag: "Membrane",
          job: "The thin skin round the whole cell. She lets some things in and out and keeps the rest where they are. Each room inside has a skin like this too.",
          objs: [r.membrane],
          at: [2.0, 2.0, -0.6],
        },
      ],
      () =>
        (crowd < 60
          ? "An animal cell cut in half. Tap a room, or pick one below. This tidy picture has far too few parts: slide Crowding up."
          : "Nearer the truth: a real cell is packed, and everything in her moves and bumps all the time. People call a cell a city of rooms, but no city is alive: she senses, repairs herself and changes.") +
        " The parts are drawn bigger and fewer than they are.",
    );
    S.slider("Crowding", [0, 100, 25, 5], "%", (v) => {
      crowd = v;
      cell.crowd(v);
      viewer.refresh();
    });
    cell.move(0);
    S.frame((dt, t) => S.calm || cell.move(t));
  },
};

SIMS["protein-route"] = {
  title: "A protein's journey through the cell",
  run(S) {
    const { T, scene } = S,
      cell = cellsBuild(S),
      STOPS = [0, 14, 30, 50, 64, 80],
      gene = cell.NUC.clone().add(new T.Vector3(0.1, -0.1, 0.55)),
      inER = cell.NUC.clone().add(new T.Vector3(0.85, 0, 0.85)),
      golgiIn = cell.GOLGI.clone().add(new T.Vector3(0, 0.5, 0.3)),
      golgiOut = cell.GOLGI.clone().add(new T.Vector3(0, -0.55, 0.3)),
      outside = cell.GATE.clone().multiplyScalar(1.22),
      at = new T.Vector3(),
      glow = (color) => lifeMat(T, color, 1, { emissive: color, emissiveIntensity: 0.5 }),
      mrna = bodyTube(
        T,
        [
          [-0.3, 0, 0],
          [-0.15, 0.09, 0],
          [0, -0.09, 0],
          [0.15, 0.09, 0],
          [0.3, 0, 0],
        ],
        0.045,
        glow(0xff8c42),
      ),
      chain = Array.from({ length: 6 }, () => new T.Mesh(new T.SphereGeometry(0.09, 12, 8), glow(0xffe066))),
      blob = new T.Mesh(new T.SphereGeometry(0.19, 16, 12), glow(0xffe066)),
      bag = new T.Mesh(new T.SphereGeometry(0.33, 20, 14), lifeMat(T, 0x9fe3ff, 0.4)),
      tag = new T.Mesh(new T.ConeGeometry(0.09, 0.2, 8), glow(0x52e08a)),
      name = S.label("", [0, 0, 0], 0.5);
    let toLyso = false;
    cell.crowd(20);
    cell.move(0);
    cell.rooms.ribosomes.visible = false;
    scene.add(mrna, ...chain, blob, bag, tag);
    S.label("Nucleus", [-1.5, 1.55, -1], 0.42);
    S.label("Rough ER", [0.9, 1.5, -0.4], 0.42);
    S.label("Golgi", [2.1, -0.3, -0.3], 0.42);
    S.label("Lysosome", [-1.0, -2.0, -0.4], 0.42);
    S.label("Outside", [2.6, -2.5, -0.3], 0.42);
    S.camera.position.set(0.6, 1.2, 8);
    S.orbit.target.set(0, -0.2, -0.4);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;

    const SAY = [
        "This cell sits in a gland beside your mouth. In her nucleus, one gene is copied into messenger RNA (orange). The DNA stays in the nucleus.",
        "The RNA copy leaves through a pore, a little door in the skin of the nucleus, and travels to a ribosome on the rough ER.",
        "The ribosome reads the copy and joins building blocks into a chain. The chain is fed into the rough ER and folds into a shape.",
        "A little bag pinches off the rough ER and carries the folded protein to the Golgi body.",
        "In the Golgi body the protein gets a label, like a postal address. The label says where to go.",
      ],
      draw = (t) => {
        const k = cellsStep(STOPS, t),
          made = cellsSpan(t, 2, 14),
          grown = cellsSpan(t, 30, 42),
          fold = cellsSpan(t, 42, 50),
          post = cellsSpan(t, 80, 93),
          land = cellsSpan(t, 93, 100),
          end = toLyso ? cell.LYSO : cell.GATE;
        // the RNA copy: made beside the DNA, out through the pore, to the ribosome; read there, then no longer shown
        bodyAlong(at, [gene, cell.door, cell.erEdge], cellsSpan(t, 14, 30));
        mrna.position.copy(at);
        mrna.scale.setScalar(Math.max(0.01, 1.3 * made));
        mrna.visible = t >= 2 && t < 50;
        // the chain grows bead by bead into the rough ER, then folds up into one lump
        chain.forEach((b, i) => {
          b.visible = k === 2 && grown * 6 > i && fold < 1;
          b.position.lerpVectors(cell.erEdge, inER, ((i + 1) / 6) * grown).lerp(inER, fold);
          b.position.y += Math.sin(i * 2) * 0.1 * (1 - fold);
        });
        // the folded protein, in a bag: to the Golgi body, through it, and on to where the label says
        if (t < 64) at.lerpVectors(inER, golgiIn, cellsSpan(t, 50, 64));
        else if (t < 80) at.lerpVectors(golgiIn, golgiOut, cellsSpan(t, 64, 80));
        else at.lerpVectors(golgiOut, end, post).lerp(toLyso ? end : outside, land);
        blob.position.copy(at);
        blob.visible = t >= 42;
        bag.position.copy(at);
        bag.visible = t >= 50 && (t < 64 || t >= 79) && land < 0.2;
        tag.position.copy(at).add(new T.Vector3(0.2, 0.24, 0));
        tag.visible = t >= 72 && land < 0.6;
        tag.material.color.set(toLyso ? 0xff6ad5 : 0x52e08a);
        tag.material.emissive.copy(tag.material.color);
        name.position.copy(k === 2 ? inER : k < 2 ? mrna.position : at).add(new T.Vector3(0, 0.55, 0.2));
        name.userData.set(
          k < 2
            ? "RNA copy"
            : k === 2
              ? fold > 0.5
                ? "Folded protein"
                : "Chain growing"
              : k === 3
                ? "In a bag"
                : k === 4
                  ? t < 72
                    ? "In the Golgi"
                    : "Label added"
                  : land < 0.5
                    ? "On a track"
                    : toLyso
                      ? "At work here"
                      : "Out of the cell",
        );
        name.visible = t >= 2;
        S.say(
          (k < 5
            ? SAY[k] +
              (k !== 2
                ? ""
                : toLyso
                  ? " This protein is an enzyme who digests worn-out parts."
                  : " This protein is amylase, an enzyme who cuts starch.")
            : toLyso
              ? "The label says lysosome. A bag carries the protein along a track to a lysosome, where enzymes like this one break down worn-out parts."
              : "The label says out. A bag carries the protein along a track to the membrane, the bag joins the membrane, and amylase is let out into your saliva.") +
            (k === 0 || k === 5
              ? " A real cell makes thousands of kinds of protein at once, and everything is drawn far bigger than true."
              : ""),
        );
      };
    const walk = cellsWalk(S, STOPS, draw),
      picks = lifeButtons(S, [
        ["Label: out", () => choose(false)],
        ["Label: lysosome", () => choose(true)],
      ]);
    function choose(lyso) {
      toLyso = lyso;
      picks[0].textContent = (lyso ? "" : "● ") + "Label: out";
      picks[1].textContent = (lyso ? "● " : "") + "Label: lysosome";
      walk.redraw();
    }
    choose(false);
    S.frame((dt, t) => S.calm || cell.move(t));
  },
};

SIMS["mitosis-walk"] = {
  title: "One cell becomes two",
  run(S) {
    const { T, scene } = S,
      STOPS = [0, 8, 26, 44, 60, 78],
      NAMES = ["Before", "Copying", "Winding up", "Lining up", "Pulling apart", "Two cells"],
      // four chromosomes: where each lies loose in the nucleus, where each lines up, how long, and a colour to follow
      CHROMS = [
        { home: [-0.4, 0.38, 0], row: 0.95, len: 0.75, color: 0xff6b6b },
        { home: [0.4, 0.3, 0.1], row: 0.32, len: 0.75, color: 0x5b9bff },
        { home: [-0.3, -0.4, 0.1], row: -0.32, len: 0.5, color: 0xffb347 },
        { home: [0.35, -0.42, -0.1], row: -0.95, len: 0.5, color: 0x4fd1c5 },
      ],
      skin = lifeMat(T, 0xf2a7c3, 0.22, { depthWrite: false }),
      halves = [-1, 1].map(() => new T.Mesh(new T.SphereGeometry(1, 40, 28), skin)),
      wallMat = lifeMat(T, 0x7bbf6a, 0.2, { depthWrite: false }),
      box = new T.Mesh(new T.BoxGeometry(5, 3.2, 2.2), wallMat),
      edges = new T.LineSegments(new T.EdgesGeometry(box.geometry), new T.LineBasicMaterial({ color: 0x9fe08a })),
      plate = new T.Mesh(new T.BoxGeometry(0.14, 3.2, 2.2), lifeMat(T, 0x9fe08a, 0.9)),
      nucMat = lifeMat(T, 0x6f6bd6, 0.35, { depthWrite: false }),
      newMat = lifeMat(T, 0x6f6bd6, 0.35, { depthWrite: false }),
      nuc = new T.Mesh(new T.SphereGeometry(1.05, 32, 20), nucMat),
      newNucs = [-1, 1].map(() => new T.Mesh(new T.SphereGeometry(0.9, 28, 18), newMat)),
      // each chromosome is a thread, and after copying a thread and her twin
      threads = CHROMS.flatMap((c, k) =>
        [-1, 1].map((side) => {
          const m = new T.Mesh(
            new T.BufferGeometry(),
            lifeMat(T, c.color, 1, { emissive: c.color, emissiveIntensity: 0.25 }),
          );
          m.userData = { c, k, side };
          return m;
        }),
      ),
      spindleGeo = new T.BufferGeometry(),
      spindle = new T.LineSegments(spindleGeo, new T.LineBasicMaterial({ color: 0xffffff, transparent: true })),
      stage = S.label("", [0, 2.45, 0], 0.62),
      nucName = S.label("Nucleus", [0, 1.3, 0], 0.42),
      threadName = S.label("Spindle fibres", [0, -2.0, 0], 0.42),
      wallName = S.label("New wall", [0, -1.9, 0], 0.42),
      mid = new T.Vector3(),
      rest = new T.Vector3();
    let plant = false;
    spindleGeo.setAttribute("position", new T.BufferAttribute(new Float32Array(8 * 6), 3));
    box.add(edges);
    scene.add(...halves, box, plate, nuc, ...newNucs, ...threads, spindle);
    S.ambient.intensity = 1.5;
    S.camera.position.set(0, 0.6, 7.7);
    S.orbit.target.set(0, 0.1, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;

    const draw = (t) => {
      const k = cellsStep(STOPS, t),
        copy = cellsSpan(t, 8, 24),
        loosen = cellsSpan(t, 80, 94),
        wind = cellsSpan(t, 26, 42) * (1 - loosen),
        line = cellsSpan(t, 44, 56),
        pull = cellsSpan(t, 60, 76),
        born = cellsSpan(t, 78, 90),
        split = cellsSpan(t, 84, 100),
        apart = 1.3 * pull + 0.35 * split, // how far each set has gone from the middle
        pole = 1.7 + 0.3 * pull,
        seg = spindleGeo.attributes.position;
      threads.forEach((m, n) => {
        const { c, side } = m.userData,
          pts = [];
        mid.set(c.home[0] * (1 - line), c.home[1] + (c.row - c.home[1]) * line, c.home[2] * (1 - line));
        mid.y *= 1 - 0.35 * pull;
        mid.lerp(rest.set(c.home[0] * 0.8, c.home[1] * 0.8, c.home[2]), loosen); // loose again in the new nucleus
        mid.x += side * (0.09 * copy * (1 - wind) + apart);
        for (let j = 0; j <= 8; j++) {
          const u = j / 8 - 0.5,
            loose = [Math.sin(u * 9 + m.userData.k * 2) * 0.28, u * 0.9, Math.cos(u * 7 + m.userData.k) * 0.22],
            tight = [side * u * 0.3 - side * Math.abs(u) * 0.5 * pull, u * c.len, 0];
          pts.push(
            new T.Vector3(
              mid.x + loose[0] + (tight[0] - loose[0]) * wind,
              mid.y + loose[1] + (tight[1] - loose[1]) * wind,
              mid.z + loose[2] + (tight[2] - loose[2]) * wind + side * 0.04 * (1 - wind),
            ),
          );
        }
        m.geometry.dispose();
        m.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(pts), 16, 0.035 + 0.06 * wind, 6);
        m.visible = side < 0 || copy > 0.05; // the twin appears as the DNA is copied
        seg.setXYZ(n * 2, side * pole, 0, 0);
        seg.setXYZ(n * 2 + 1, mid.x, mid.y, mid.z);
      });
      seg.needsUpdate = true;
      spindle.material.opacity = line * (1 - born);
      spindle.visible = threadName.visible = spindle.material.opacity > 0.05;
      nucMat.opacity = 0.35 * (1 - cellsSpan(t, 30, 42));
      nuc.visible = nucName.visible = nucMat.opacity > 0.03;
      newMat.opacity = 0.35 * born;
      newNucs.forEach((m, i) => {
        m.visible = born > 0.05;
        m.position.x = (i ? 1 : -1) * apart;
      });
      // an animal cell stretches and pinches in two; a plant cell keeps her box and builds a wall across the middle
      halves.forEach((h, i) => {
        h.visible = !plant;
        h.position.x = (i ? 1 : -1) * (0.3 * pull + 1.45 * split);
        h.scale.setScalar(2.1 - 0.42 * split);
      });
      box.visible = plant;
      plate.visible = wallName.visible = plant && split > 0.02;
      plate.scale.set(1, Math.max(0.01, split), Math.max(0.01, split));
      stage.userData.set(`${k + 1}. ${NAMES[k]}`);
      S.say(
        [
          "A cell before she divides. Her DNA lies loose in the nucleus, like thin thread. Only 4 chromosomes are drawn, each in a colour of her own. You have 46 in most of your cells.",
          "First she copies all her DNA. Each thread now has a twin, joined to her. There are still 4 chromosomes, each one doubled.",
          "Each chromosome winds up tight, and the joined twins look like an X. The wall of the nucleus breaks down.",
          "The chromosomes line up across the middle of the cell. Thin threads called spindle fibres reach them from both ends.",
          "The spindle fibres pull each X apart. One twin goes to each end, so each end gets one full set of 4.",
          (plant
            ? "Two new nuclei form. A plant cell has a stiff wall and cannot pinch, so she builds a new wall from the middle outwards, called a cell plate."
            : "Two new nuclei form. The animal cell pinches in the middle, like a balloon squeezed by a thread.") +
            " One cell has become two daughter cells, each with the full set. A real cell is far more crowded than this drawing, and these steps take her about an hour.",
        ][k],
      );
    };
    const walk = cellsWalk(S, STOPS, draw),
      kinds = lifeButtons(S, [
        ["Animal cell", () => show(false)],
        ["Plant cell", () => show(true)],
      ]);
    function show(p) {
      plant = p;
      kinds[0].textContent = (p ? "" : "● ") + "Animal cell";
      kinds[1].textContent = (p ? "● " : "") + "Plant cell";
      walk.redraw();
    }
    show(false);
  },
};

// The four bases of DNA: who each pairs with, a colour for the drawing, how much of the rung each takes (A and G are the
// bigger ones) and the full name.
const DNA_BASE = {
  A: { pair: "T", color: 0x37b24d, len: 0.6, name: "adenine" },
  T: { pair: "A", color: 0xe8564f, len: 0.4, name: "thymine" },
  G: { pair: "C", color: 0xf2b01e, len: 0.6, name: "guanine" },
  C: { pair: "G", color: 0x3f8cff, len: 0.4, name: "cytosine" },
};
const DNA_HALF = 0.75; // half the width of the ladder
const DNA_NOTE = " This is a drawing of the idea: real DNA is made of atoms, with no colours and no letters on them.";
// the letters drawn on the bases, each made once for a scene
function dnaLetters(T) {
  const made = {};
  return (ch) => {
    if (!made[ch]) {
      const c = document.createElement("canvas"),
        g = c.getContext("2d");
      c.width = c.height = 64;
      g.font = "700 50px sans-serif";
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.lineWidth = 7;
      g.strokeStyle = "rgba(5,8,20,.9)";
      g.fillStyle = "#fff";
      g.strokeText(ch, 32, 35);
      g.fillText(ch, 32, 35);
      made[ch] = new T.SpriteMaterial({ map: new T.CanvasTexture(c), depthTest: false, transparent: true });
    }
    return made[ch];
  };
}
// one base: a bar with a letter, reaching from the rail (at the group's own place) towards the middle of the ladder.
// side is -1 for the left rail and 1 for the right one.
function dnaBase(T, letters, ch, side, color = DNA_BASE[ch]?.color) {
  const len = (DNA_BASE[ch]?.len || 0.4) * 2 * DNA_HALF,
    g = new T.Group(),
    bar = new T.Mesh(new T.BoxGeometry(len - 0.03, 0.26, 0.26), lifeMat(T, color, 1, { emissive: 0x000000 })),
    sp = new T.Sprite(letters(ch));
  bar.position.x = sp.position.x = (-side * len) / 2;
  sp.scale.setScalar(0.36);
  sp.renderOrder = 8;
  g.add(bar, sp);
  g.userData.bar = bar;
  return g;
}
// a rail of the ladder drawn again through new points
function dnaRail(T, mesh, pts) {
  mesh.geometry.dispose();
  mesh.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(pts), pts.length * 3, 0.1, 8);
}

SIMS["dna-ladder"] = {
  title: "Build the DNA ladder and twist it",
  run(S) {
    const { T, scene } = S,
      LEFT = "GATTACAGCTAG",
      N = LEFT.length,
      letters = dnaLetters(T),
      railMat = lifeMat(T, 0xaab8d8),
      rails = [-1, 1].map(() => new T.Mesh(new T.BufferGeometry(), railMat)),
      yOf = (i) => (i - (N - 1) / 2) * 0.44,
      rungs = [...LEFT].map((ch, i) => {
        const g = new T.Group(),
          l = dnaBase(T, letters, ch, -1),
          r = dnaBase(T, letters, DNA_BASE[ch].pair, 1);
        l.position.x = -DNA_HALF;
        r.position.x = DNA_HALF;
        g.add(l, r);
        g.position.y = yOf(i);
        g.userData.right = r;
        return g;
      }),
      ghost = dnaBase(T, letters, "?", 1, 0xffffff),
      railName = S.label("Rail", [0, 0, 0], 0.42),
      pairName = S.label("Base pair", [0, 0, 0], 0.42);
    let built = 7,
      twist = 0,
      names = false,
      last = "";
    ghost.userData.bar.material.transparent = true;
    ghost.userData.bar.material.opacity = 0.35;
    scene.add(...rails, ...rungs, ghost);
    S.ambient.intensity = 1.5;
    S.camera.position.set(0, 0.4, 7.4);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;

    const look = () => {
      const turn = (twist / 100) * ((36 * Math.PI) / 180); // real DNA turns about 36 degrees from one rung to the next
      rungs.forEach((g, i) => {
        g.rotation.y = i * turn;
        g.userData.right.visible = i < built;
      });
      ghost.visible = built < N;
      if (built < N) {
        ghost.position.set(DNA_HALF * Math.cos(built * turn), yOf(built), -DNA_HALF * Math.sin(built * turn));
        ghost.rotation.y = built * turn;
      }
      rails.forEach((m, k) => {
        const pts = [];
        for (let i = -0.5; i <= N - 0.5; i += 0.5) {
          const a = i * turn,
            s = k ? 1 : -1;
          pts.push(new T.Vector3(s * DNA_HALF * Math.cos(a), yOf(i), -s * DNA_HALF * Math.sin(a)));
        }
        dnaRail(T, m, pts);
      });
      railName.position.set(-DNA_HALF - 0.75, yOf(N - 1) + 0.1, 0);
      pairName.position.set(DNA_HALF + 1.05, yOf(0), 0);
      const want = LEFT[built],
        todo =
          built < N
            ? `Rung ${built + 1} of ${N}: which base pairs with ${want}? Pick below.`
            : "The ladder is whole. Each side spells out the other: A with T, G with C.",
        shape =
          twist < 15
            ? " Slide Twist up to see the true shape."
            : " This twisted shape is called a double helix. Slide Twist to 0 to lay the ladder flat.";
      S.say(
        (last ? last + " " : "") +
          todo +
          shape +
          (names
            ? " The rails are chains of sugar and phosphate. The rungs are pairs of bases, small flat groups of atoms: A is adenine, T is thymine, G is guanine, C is cytosine. There is one full turn for about every 10 rungs. A and G are the bigger bases, so a big one always meets a small one and every rung is the same width. Real DNA is about 2 nanometres wide (a hair is about 40,000 times wider), and has one wide and one narrow groove, left out here."
            : DNA_NOTE),
      );
    };
    lifeButtons(
      S,
      [..."ATGC"].map((ch) => [
        ch,
        () => {
          const want = LEFT[built];
          if (built >= N) last = "";
          else if (DNA_BASE[want].pair === ch) {
            built++;
            last = `Yes: ${want} pairs with ${ch}.`;
          } else {
            const big = DNA_BASE[want].len > 0.5,
              bigToo = DNA_BASE[ch].len > 0.5;
            last = `${ch} does not fit ${want}: ${
              big && bigToo
                ? "both are big bases, too wide for the rung."
                : !big && !bigToo
                  ? "both are small bases, too short to meet."
                  : "the size is right, but their edges do not match."
            }`;
          }
          look();
        },
      ]),
    );
    S.slider("Twist", [0, 100, 100, 5], "%", (v) => {
      twist = v;
      look();
    });
    S.toggle("Names and sizes", false, (on) => {
      names = on;
      railName.userData.set(on ? "Sugar-phosphate rail" : "Rail");
      look();
    });
  },
};

SIMS["dna-copy"] = {
  title: "Unzip and copy: how DNA is copied",
  run(S) {
    const { T, scene } = S,
      LEFT = "ATGCCGTAGC",
      N = LEFT.length,
      GAP = 1.3, // how far each old strand moves aside
      STOPS = [0, 6, 50, 94],
      letters = dnaLetters(T),
      oldMat = lifeMat(T, 0x8fa3c8, 1, { emissive: 0x4466cc, emissiveIntensity: 0 }),
      newMat = lifeMat(T, 0xfff0b0),
      yOf = (i) => ((N - 1) / 2 - i) * 0.5,
      rail = (mat) => new T.Mesh(new T.BufferGeometry(), mat),
      oldRails = [rail(oldMat), rail(oldMat)],
      newRails = [rail(newMat), rail(newMat)],
      // on each rung: the old left base and her old partner, and the two new partners that come in
      rungs = [...LEFT].map((ch, i) => {
        const pair = DNA_BASE[ch].pair,
          bases = {
            oldL: dnaBase(T, letters, ch, -1),
            oldR: dnaBase(T, letters, pair, 1),
            newL: dnaBase(T, letters, pair, 1),
            newR: dnaBase(T, letters, ch, -1),
          };
        Object.values(bases).forEach((b) => {
          b.position.y = yOf(i);
          b.userData.bar.material.transparent = true;
          scene.add(b);
        });
        return bases;
      }),
      names = [
        S.label("Old", [-GAP - DNA_HALF - 0.3, yOf(N - 1) - 0.55, 0], 0.42),
        S.label("New", [-GAP + DNA_HALF + 0.1, yOf(N - 1) - 0.55, 0], 0.42),
        S.label("New", [GAP - DNA_HALF - 0.1, yOf(N - 1) - 0.55, 0], 0.42),
        S.label("Old", [GAP + DNA_HALF + 0.3, yOf(N - 1) - 0.55, 0], 0.42),
      ];
    let mark = false,
      walk;
    scene.add(...oldRails, ...newRails);
    S.ambient.intensity = 1.5;
    S.camera.position.set(0, 0, 8.4);
    S.orbit.target.set(0, -0.1, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;

    const draw = (t) => {
      const front = (t / 100) * (N + 2.6) - 0.3, // how far down the ladder the unzipping has got
        open = (i) => cellsSpan(front - i, 0, 1),
        made = (i) => cellsSpan(front - i, 1.4, 2.4),
        k = cellsStep(STOPS, t);
      rungs.forEach((b, i) => {
        const o = open(i),
          m = made(i);
        b.oldL.position.x = -DNA_HALF - o * GAP;
        b.oldR.position.x = DNA_HALF + o * GAP;
        // each new base drifts in from the front and settles against the partner
        b.newL.position.set(DNA_HALF - GAP, yOf(i), 1.6 * (1 - m));
        b.newR.position.set(-DNA_HALF + GAP, yOf(i), 1.6 * (1 - m));
        for (const nb of [b.newL, b.newR]) {
          nb.visible = m > 0.02;
          nb.userData.bar.material.opacity = m * (mark ? 0.45 : 1);
        }
      });
      oldRails.forEach((m, s) => {
        const pts = [];
        for (let i = -0.5; i <= N - 0.5; i += 0.5)
          pts.push(new T.Vector3((s ? 1 : -1) * (DNA_HALF + open(i) * GAP), yOf(i), 0));
        dnaRail(T, m, pts);
      });
      newRails.forEach((m, s) => {
        const pts = [];
        for (let i = -0.5; i <= N - 0.5; i += 0.5)
          if (made(i + 0.3) > 0.6) pts.push(new T.Vector3((s ? 1 : -1) * (GAP - DNA_HALF), yOf(i), 0));
        m.visible = pts.length > 1;
        if (m.visible) dnaRail(T, m, pts);
      });
      names.forEach((n) => (n.visible = t >= 94));
      S.say(
        [
          "One DNA ladder, drawn untwisted so that you can read the letters. A pairs only with T, and G only with C, so each side spells out the other.",
          "The ladder unzips down the middle. On each half, new bases settle against their partners: a T where there is an A, a C where there is a G.",
          "Each half rebuilds the half that is missing. New rails (pale gold) join the new bases into a strand.",
          "Two ladders, each the same as the first. Each has one old strand and one new one. In a real cell a team of enzymes does the unzipping and the building, starting in thousands of places at once. That is left out here.",
        ][k] + (mark && k ? " The glowing blue strands are the old ones." : ""),
      );
    };
    walk = cellsWalk(S, STOPS, draw);
    S.toggle("Glow the old strands", false, (on) => {
      mark = on;
      oldMat.emissiveIntensity = on ? 0.9 : 0;
      walk?.redraw();
    });
  },
};

// starch drawn as a chain of six-sided beads, one for each glucose unit, joined by short links
function enzGlucose(T, n, mat, linkMat) {
  const g = new T.Group(),
    geo = new T.CylinderGeometry(0.23, 0.23, 0.14, 6);
  for (let i = 0; i < n; i++) {
    const b = lifeMesh(T, geo, mat, [i * 0.5, 0, 0]);
    b.rotation.x = Math.PI / 2;
    g.add(b);
    if (i) g.add(lifeMesh(T, new T.BoxGeometry(0.16, 0.07, 0.07), linkMat, [i * 0.5 - 0.25, 0, 0]));
  }
  return g;
}

SIMS["enzyme-fit"] = {
  title: "The enzyme and the molecule that fits",
  run(S) {
    const { T, scene } = S,
      rnd = bodyRandom(5),
      STOPS = [0, 30, 48, 62],
      bodyMat = lifeMat(T, 0x5a4bd1, 1, { emissive: 0x000000 }),
      lipMat = lifeMat(T, 0xb3a6ff, 1, { emissive: 0x000000 }),
      lump = (mat, n, [cx, cy, cz], [sx, sy, sz], r) => {
        const g = new T.Group();
        for (let i = 0; i < n; i++)
          g.add(
            lifeMesh(T, new T.SphereGeometry(r * (0.85 + rnd() * 0.3), 16, 12), mat, [
              (rnd() * 2 - 1) * sx,
              (rnd() * 2 - 1) * sy,
              (rnd() * 2 - 1) * sz,
            ]),
          );
        g.position.set(cx, cy, cz);
        return g;
      },
      // amylase: a lumpy folded ball with a groove across the front (the pocket) between an upper and a lower lip
      back = lump(bodyMat, 30, [0, 0, -0.75], [1.35, 1.2, 0.35], 0.55),
      lips = [1, -1].map((s) => lump(lipMat, 12, [0, s * 1.12, 0], [1.3, 0.22, 0.3], 0.36)),
      calcium = lifeMesh(
        T,
        new T.SphereGeometry(0.2, 16, 12),
        lifeMat(T, 0x52e08a, 1, { emissive: 0x1c8a4a }),
        [-1.0, 1.5, 0.25],
      ),
      sugar = lifeMat(T, 0xfff1c9),
      link = lifeMat(T, 0xc9a45c),
      long = enzGlucose(T, 6, sugar, link),
      pairBit = enzGlucose(T, 2, sugar, link),
      bond = new T.Mesh(new T.BoxGeometry(0.16, 0.07, 0.07), link),
      protein = new T.Group(),
      fat = new T.Group(),
      pocketName = S.label("Pocket", [2.15, -0.45, 0.5], 0.42),
      molName = S.label("", [0, 0, 0], 0.45),
      pairName = S.label("Maltose (a pair)", [0, 0, 0], 0.42),
      calciumName = S.label("Calcium", [-1.9, 1.85, 0.3], 0.42),
      MOLS = {
        starch: { name: "Starch chain", from: "rice" },
        protein: { name: "Protein chain", from: "dal" },
        fat: { name: "Fat", from: "ghee" },
      };
    [0xff8fa3, 0x8fd3ff, 0xffd166, 0xb39ddb, 0x8fd3ff, 0xff8fa3, 0xffd166, 0xb39ddb, 0x8fd3ff].forEach((c, i) =>
      protein.add(
        lifeMesh(T, new T.SphereGeometry(0.19, 14, 10), lifeMat(T, c), [(i - 4) * 0.33, i % 2 ? 0.16 : -0.16, 0]),
      ),
    );
    const fatMat = lifeMat(T, 0xffe08a);
    fat.add(lifeMesh(T, new T.CapsuleGeometry(0.13, 0.75, 6, 10), fatMat, [-0.95, 0, 0]));
    [0.42, 0, -0.42].forEach((y) => {
      const tail = lifeMesh(T, new T.CapsuleGeometry(0.1, 1.5, 6, 10), fatMat, [0, y, 0]);
      tail.rotation.z = Math.PI / 2;
      fat.add(tail);
    });
    scene.add(back, ...lips, calcium, long, pairBit, bond, protein, fat);
    S.ambient.intensity = 1.5;
    S.camera.position.set(0.6, 1.2, 7.6);
    S.orbit.target.set(0, 0.1, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;

    let kind = "starch",
      helper = false,
      shake = 0,
      now = 0;
    const far = new T.Vector3(0.5, 2.05, 1.2),
      bump = new T.Vector3(0.2, 0.1, 1.25),
      away = new T.Vector3(2.2, -1.9, 1.8),
      seat = new T.Vector3(0, 0, 0.32),
      at = new T.Vector3(),
      draw = (t) => {
        now = t;
        const k = cellsStep(STOPS, t),
          starch = kind === "starch",
          come = cellsSpan(t, 0, 30),
          close = starch ? cellsSpan(t, 30, 46) * (1 - cellsSpan(t, 64, 76)) : 0,
          cut = starch ? cellsSpan(t, 48, 58) : 0,
          leave = cellsSpan(t, starch ? 68 : 52, 100),
          wob = Math.sin(shake * 9) * 0.05;
        // the lips close round the right molecule (the glove taking the shape of the hand)
        lips.forEach((l, i) => {
          const s = i ? -1 : 1;
          l.position.y = s * (1.12 - 0.26 * close);
          l.rotation.x = s * 0.35 * close;
          l.position.z = 0.12 * close;
        });
        long.visible = pairBit.visible = starch;
        bond.visible = starch && cut < 0.5;
        protein.visible = kind === "protein";
        fat.visible = kind === "fat";
        pairName.visible = starch && cut > 0.5;
        if (starch) {
          // the chain settles into the pocket; after the cut the pair drifts one way and the rest of the chain the other
          at.lerpVectors(far, seat, come);
          long.position.set(at.x - 2.25 - 2.2 * leave, at.y + wob + 1.6 * leave, at.z + 1.2 * leave);
          pairBit.position.set(at.x + 0.75 + 1.4 * leave, at.y - wob + 1.9 * leave, at.z + 1.2 * leave);
          bond.position.set(at.x + 0.5, at.y, at.z);
          bond.scale.x = 1 - cut;
          // squeezed in the closed pocket, the chain is bent a little at the link that will break
          long.rotation.z = 0.1 * close * (1 - cut);
          pairBit.rotation.z = -0.25 * close * (1 - cut);
          molName.position.set(long.position.x + 1.2, long.position.y + 0.75, long.position.z);
          pairName.position.set(pairBit.position.x + 0.3, pairBit.position.y + 0.6, pairBit.position.z);
        } else {
          // the wrong shape bumps against the pocket, does not settle, and drifts away
          const mol = kind === "protein" ? protein : fat;
          at.lerpVectors(far, bump, come).lerp(away, leave);
          mol.position.set(at.x, at.y + wob * (k ? 2 : 1), at.z);
          // lying across the groove, never down in it
          mol.rotation.z = 0.75 * come + 0.2 * Math.sin(shake * 5) * (k ? 1 : 0.3) + 0.6 * leave;
          molName.position.set(at.x, at.y + 0.85, at.z);
        }
        molName.userData.set(MOLS[kind].name);
        pocketName.visible = close < 0.5;
        const m = MOLS[kind],
          rest = helper
            ? " The green ball is a calcium atom that amylase holds: without calcium the fold is not steady. Many enzymes need a helper like this."
            : "";
        S.say(
          (starch
            ? [
                `Molecules in your mouth bump about by chance. Here a starch chain from ${m.from} meets amylase, an enzyme in your saliva. Each bead is one sugar unit. The picture is much simplified: amylase is a chain of about 500 building blocks folded into a lumpy shape.`,
                "The chain fits the pocket, and the pocket closes round the chain, like a glove taking the shape of a hand. A stiff lock and key is the older, simpler picture.",
                "The closing bends and strains one link of the chain, and the link breaks.",
                "The pocket opens and a pair of sugar units, called maltose, drifts away. Amylase is not used up: the same enzyme is ready to cut again, thousands of times. Real amylase also leaves some pieces longer than a pair.",
              ][k]
            : k === 0
              ? `Now a ${kind === "fat" ? "fat molecule" : "protein chain"} from ${m.from} bumps into amylase.`
              : `The shape does not fit the pocket, so the pocket does not close and nothing is cut. ${kind === "fat" ? "Fats are cut by other enzymes, called lipases." : "Proteins are cut by other enzymes, called proteases."} Each enzyme does one job because of shape.`) +
            rest,
        );
      };
    const walk = cellsWalk(S, STOPS, draw),
      picks = lifeButtons(
        S,
        Object.keys(MOLS).map((id) => [MOLS[id].name, () => choose(id)]),
      );
    function choose(id) {
      kind = id;
      picks.forEach(
        (b, i) => (b.textContent = (Object.keys(MOLS)[i] === id ? "● " : "") + Object.values(MOLS)[i].name),
      );
      walk.redraw();
    }
    choose("starch");
    S.toggle("Helper atom", false, (on) => {
      helper = on;
      calcium.visible = calciumName.visible = on;
      walk.redraw();
    });
    S.label("Amylase", [0, -2.3, 0], 0.5);
    // molecules never hold still: a small tremble (not for a child who asked for less motion)
    S.frame((dt) => {
      if (S.calm) return;
      shake += dt;
      draw(now);
    });
  },
};

SIMS["enzyme-heat"] = {
  title: "Resting or ruined: an enzyme in cold, heat and acid",
  run(S) {
    const { T, scene } = S,
      N = 72,
      POCKET = new T.Vector3(0, 0.45, 0.9).normalize(),
      folded = [],
      loose = [],
      stray = [],
      beads = new T.InstancedMesh(new T.SphereGeometry(0.21, 12, 8), lifeMat(T, 0xffffff), N),
      dummy = new T.Object3D(),
      tint = new T.Color();
    // the chain folded into a lumpy ball with a dent (the pocket), the same chain shaken loose, and which way each bead
    // strays as the fold begins to give
    for (let j = 0; j < N; j++) {
      const u = (j + 0.5) / N,
        polar = Math.acos(1 - 2 * u),
        az = 5 * 2 * Math.PI * u,
        dir = new T.Vector3(Math.cos(polar), Math.sin(polar) * Math.cos(az), Math.sin(polar) * Math.sin(az)),
        dent = dir.dot(POCKET) > 0.8;
      folded.push(dir.clone().multiplyScalar((dent ? 0.7 : 1.38) * (1 + 0.1 * Math.sin(j * 2.3))));
      loose.push(
        new T.Vector3(
          (u - 0.5) * 5.6,
          0.9 * Math.sin(u * 11) + 0.35 * Math.sin(u * 29) - 0.2,
          0.7 * Math.cos(u * 8) + 0.3 * Math.sin(u * 23),
        ),
      );
      stray.push(new T.Vector3(Math.sin(j * 5.1), Math.sin(j * 3.7 + 1), Math.sin(j * 7.3 + 2)));
      beads.setColorAt(j, tint.set(dent ? 0xffd166 : 0x7c6cf0));
    }
    const sugar = lifeMat(T, 0xfff1c9),
      link = lifeMat(T, 0xc9a45c),
      starch = enzGlucose(T, 4, sugar, link),
      pairs = Array.from({ length: 6 }, () => enzGlucose(T, 2, sugar, link)),
      // a bar for how fast the starch is being cut, and a thermometer
      barFrame = lifeMesh(T, new T.BoxGeometry(0.42, 3.2, 0.2), lifeMat(T, 0xffffff, 0.15), [-3.5, 0, 0]),
      barFill = new T.Mesh(new T.BoxGeometry(0.38, 3.2, 0.22), lifeMat(T, 0x52e08a, 1, { emissive: 0x1c6b3a })),
      tube = lifeMesh(T, new T.CylinderGeometry(0.1, 0.1, 3.2, 12), lifeMat(T, 0xffffff, 0.25), [3.5, 0.2, 0]),
      bulb = lifeMesh(T, new T.SphereGeometry(0.24, 16, 12), lifeMat(T, 0xff5544), [3.5, -1.6, 0]),
      mercury = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 3.2, 12), bulb.material),
      tempName = S.label("", [3.4, 2.15, 0], 0.42),
      state = S.label("", [0, 2.8, 0], 0.6),
      pocketName = S.label("Pocket", [-2.1, -0.5, 0.8], 0.42);
    scene.add(beads, starch, ...pairs, barFrame, barFill, tube, bulb, mercury);
    S.label("Speed", [-3.5, -2.0, 0], 0.42);
    S.ambient.intensity = 1.5;
    S.camera.position.set(0, 0.8, 8.8);
    S.orbit.target.set(0, 0.25, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;

    // Each enzyme: the temperature where the work is fastest, how far above it the work falls to nothing, where the fold
    // begins to shake loose, and where the shape is lost for good. Below the best temperature the work doubles for about
    // every 10 degrees of warming, as molecules move and meet faster.
    const KINDS = {
      saliva: { best: 37, fall: 23, shaky: [43, 60], ruin: 60 },
      spring: { best: 72, fall: 45, shaky: [96, 150], ruin: 200 },
    };
    let temp = 37,
      acid = 0,
      hot = false,
      ruined = "", // "heat" or "acid" once the shape is lost
      numbers = false,
      speed = 1,
      shaky = 0,
      clock = 0;
    const place = () => {
        const jig = S.calm ? 0 : 0.012 + 0.0011 * temp;
        for (let j = 0; j < N; j++) {
          if (ruined) dummy.position.copy(loose[j]);
          else
            dummy.position
              .copy(folded[j])
              .multiplyScalar(1 + 0.35 * shaky)
              .addScaledVector(stray[j], 0.5 * shaky);
          dummy.position.x += Math.sin(clock * 13 + j * 1.7) * jig;
          dummy.position.y += Math.cos(clock * 11 + j * 2.9) * jig;
          dummy.updateMatrix();
          beads.setMatrixAt(j, dummy.matrix);
        }
        beads.instanceMatrix.needsUpdate = true;
        // pairs of sugar units leave the pocket to the left and right, more of them the faster the work goes
        const shown = Math.ceil(speed * 6 - 0.05);
        pairs.forEach((p, i) => {
          const u = (i / 6 + (S.calm ? 0.45 : clock * 0.25 * speed)) % 1;
          p.visible = i < shown;
          p.position.set((i % 2 ? -1 : 1) * (0.9 + 1.3 * u) - 0.25, 0.95 + 0.5 * u + 0.3 * (i % 3), 1.3);
        });
      },
      look = () => {
        const kd = KINDS[hot ? "spring" : "saliva"],
          ph = 7 - acid * 0.5;
        if (temp >= kd.ruin) ruined = "heat";
        else if (acid >= 7 && !ruined) ruined = "acid";
        const heatShake = cellsSpan(temp, ...kd.shaky),
          warmth =
            temp <= kd.best ? Math.pow(2, (temp - kd.best) / 10) : 1 - cellsSpan(temp, kd.best, kd.best + kd.fall);
        shaky = ruined ? 1 : Math.max(heatShake, cellsSpan(acid, 3, 7));
        speed = ruined ? 0 : warmth * Math.exp(-(((ph - 7) / 1.3) ** 2));
        barFill.scale.y = Math.max(speed, 0.01);
        barFill.position.set(-3.5, -1.6 + 1.6 * Math.max(speed, 0.01), 0);
        mercury.scale.y = Math.max(temp / 100, 0.01);
        mercury.position.set(3.5, -1.4 + 1.6 * Math.max(temp / 100, 0.01), 0);
        bulb.material.color.setHSL(0.62 - 0.62 * (temp / 100), 0.85, 0.55);
        tempName.userData.set(`${temp} °C`);
        pocketName.visible = shaky < 0.3;
        // with the pocket whole, a starch chain sits in it; with the pocket gone, the chain floats by uncut
        starch.position.set(...(ruined ? [-0.75, 1.75, 1.3] : [-0.75, 0.7, 1.3]));
        const cold = temp < kd.best - 10 && acid < 3,
          pct = Math.round(speed * 100),
          tail = numbers ? ` (pH ${ph.toFixed(1)}; water is 7, stomach acid about 2)` : "";
        state.userData.set(ruined ? "Ruined" : shaky > 0.05 ? "Losing shape" : cold ? "Resting" : "Working");
        S.say(
          (ruined
            ? `Ruined. ${ruined === "heat" ? "The heat" : "The strong acid"} has shaken the folded chain loose, and the pocket is gone. Every atom is still there: only the shape is lost. ${ruined === "heat" ? "Cooling" : "Taking the acid away"} does not bring the shape back. Press Fresh enzyme to try again.`
            : acid >= 3
              ? `Acid changes the shape too. The fold is loosening, and the work is at ${pct}% of the best speed.${hot ? "" : " In the strong acid of your stomach, amylase stops. Pepsin, a stomach enzyme who works only in strong acid, cuts proteins there."}`
              : heatShake > 0.05
                ? `Too hot. The fold is starting to shake loose, and the work is down to ${pct}% of the best speed. A little hotter and the shape is lost for good.`
                : cold
                  ? `Cold${hot ? " for this enzyme" : ""}. Molecules move slowly and meet less often, so the work is at ${pct}% of the best speed. The enzyme is resting, not broken: warm up and the work comes back.${hot ? "" : " This is one reason food keeps in a fridge."}`
                  : `${hot ? "This enzyme from a hot-spring bacterium" : "Amylase from your saliva"} is cutting starch at ${pct}% of the best speed. ${hot ? "This enzyme works best near 70 °C and stays folded even near boiling. Such bacteria live in hot springs, as at Manikaran in Himachal Pradesh." : "This enzyme works best at about the warmth inside your body, 37 °C."} The yellow beads line the pocket. A real enzyme is a far longer chain, folded more tightly.`) +
            tail,
        );
        place();
      };
    S.slider("Temperature", [0, 100, 37, 1], " °C", (v) => {
      temp = v;
      look();
    });
    S.slider("Acid", [0, 10, 0, 1], "", (v) => {
      acid = v;
      look();
    });
    S.buttons([
      [
        "Fresh enzyme",
        () => {
          ruined = "";
          look();
        },
      ],
    ]);
    S.toggle("Hot-spring enzyme", false, (on) => {
      hot = on;
      ruined = "";
      look();
    });
    S.toggle("pH numbers", false, (on) => {
      numbers = on;
      look();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};
