/* 3D scenes about living things (list: app/content/3d_sims/MASTER.md, batches 8 and 10). Engine and the way a scene is written: 12-sim-engine.js */

// A turn-and-tap viewer: parts of a model that light up and say their name and job when tapped or picked from a list.
// parts: [{ id, name, tag (a shorter name for the floating label, if the name is long), job, objs: [Object3D…], at: [x, y, z] (where the name floats), rank (optional: higher loses a tap when
// two parts are under the finger, so a big jelly does not cover the small parts) }]. A mesh with userData.nopick is never
// tapped (a see-through skin). idle() gives the line to say when nothing is chosen. Returns { only, solid, refresh }.
// a row of buttons; gives back the button elements, so a scene can mark the chosen one
function lifeButtons(S, list) {
  S.buttons(list);
  return [...S.gl.domElement.closest(".fxsim").querySelector(".simctl").lastElementChild.children];
}

function labelledViewer(S, parts, idle, size = 0.45) {
  const { T } = S,
    ray = new T.Raycaster(),
    ndc = new T.Vector2(),
    el = S.gl.domElement,
    tags = new Map(parts.map((p) => [p.id, S.label(p.tag || p.name, p.at, size)])),
    look = new Map(),
    meshesOf = (p) => {
      const l = [];
      p.objs.forEach((o) => o.traverse((m) => m.isMesh && l.push(m)));
      return l;
    },
    matsOf = (p) => [...new Set(meshesOf(p).map((m) => m.material))],
    byMesh = new Map();
  let chosen = null,
    live = new Set(parts.map((p) => p.id)),
    allNames = true,
    down = null;
  for (const p of parts) {
    for (const m of meshesOf(p)) byMesh.set(m, p);
    for (const m of matsOf(p))
      look.set(m, {
        opacity: m.opacity,
        transparent: m.transparent,
        emissive: m.emissive?.clone(),
        power: m.emissiveIntensity,
      });
  }
  const chips = new Map(
    lifeButtons(
      S,
      parts.map((p) => [p.name, () => choose(p.id)]),
    ).map((b, i) => [parts[i].id, b]),
  );
  function paint() {
    for (const p of parts) {
      const on = live.has(p.id),
        lit = chosen === p,
        dim = chosen && !lit;
      p.objs.forEach((o) => (o.visible = on));
      tags.get(p.id).visible = on && (lit || (allNames && !chosen));
      for (const m of matsOf(p)) {
        const was = look.get(m);
        const clear = !!dim || was.transparent;
        if (m.transparent !== clear) {
          m.transparent = clear;
          m.needsUpdate = true; // an opaque material is compiled to ignore its opacity
        }
        m.opacity = dim ? was.opacity * 0.2 : was.opacity;
        if (m.emissive) {
          m.emissive.copy(lit ? m.color : was.emissive);
          m.emissiveIntensity = lit ? 0.55 : was.power;
        }
      }
      chips.get(p.id).style.display = on ? "" : "none";
      chips.get(p.id).textContent = (lit ? "● " : "") + p.name;
    }
    S.say(chosen ? `${chosen.name}. ${chosen.job}` : idle());
  }
  function choose(id) {
    chosen = parts.find((p) => p.id === id && live.has(p.id)) || null;
    paint();
  }
  function tap(e) {
    const r = el.getBoundingClientRect(),
      cand = [...byMesh.keys()].filter((m) => live.has(byMesh.get(m).id) && !m.userData.nopick);
    ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, S.camera);
    const hits = ray.intersectObjects(cand, false).sort((a, b) => {
      const ra = byMesh.get(a.object).rank || 0,
        rb = byMesh.get(b.object).rank || 0;
      return ra - rb || a.distance - b.distance;
    });
    choose(hits[0] ? byMesh.get(hits[0].object).id : null);
  }
  // a tap is a press and a release that hardly moved; a drag turns the view instead
  el.addEventListener("pointerdown", (e) => (down = [e.clientX, e.clientY]));
  el.addEventListener("pointerup", (e) => {
    if (down && Math.hypot(e.clientX - down[0], e.clientY - down[1]) < 8) tap(e);
    down = null;
  });
  S.toggle("Show all names", true, (on) => {
    allNames = on;
    paint();
  });
  return {
    // which parts are shown now (the rest are hidden, with their buttons)
    only(ids) {
      live = new Set(ids);
      if (chosen && !live.has(chosen.id)) chosen = null;
      paint();
    },
    // change how solid a material is drawn (its start look is what faded parts come back to)
    solid(mat, opacity) {
      look.get(mat).opacity = opacity;
      look.get(mat).transparent = true;
      paint();
    },
    refresh: () => !chosen && S.say(idle()),
  };
}

// moves the view so that what the scene shows sits in the top two thirds of the picture, clear of the text panel (names
// are sized once, by life4Lift); for a scene that puts the camera back when the child changes the view
const lifeLift = (S) => {
  const { camera, orbit, T } = S,
    d = camera.position.distanceTo(orbit.target);
  camera.lookAt(orbit.target);
  const up = new T.Vector3(0, 1, 0).applyQuaternion(camera.quaternion).multiplyScalar(-0.145 * d);
  camera.position.add(up);
  orbit.target.add(up);
};
const lifeMat = (T, color, opacity = 1, extra = {}) =>
  new T.MeshStandardMaterial({ color, roughness: 0.65, transparent: opacity < 1, opacity, ...extra });
const lifeMesh = (T, geo, mat, [x, y, z], [sx, sy, sz] = [1, 1, 1]) => {
  const m = new T.Mesh(geo, mat);
  m.position.set(x, y, z);
  m.scale.set(sx, sy, sz);
  return m;
};
// a small coil of thread: the DNA inside a nucleus
const lifeDna = (T, r) => {
  const pts = [];
  for (let i = 0; i < 36; i++) {
    const a = i * 0.9;
    pts.push(new T.Vector3(Math.sin(a * 1.3) * r, Math.cos(a * 0.8) * r * 0.8, Math.sin(a * 0.7 + 1) * r));
  }
  return new T.Mesh(
    new T.TubeGeometry(new T.CatmullRomCurve3(pts), 120, r * 0.07, 6),
    lifeMat(T, 0xfff3b0, 1, { emissive: 0x887733 }),
  );
};
const lifeNucleus = (T, pos, r) => {
  const g = new T.Group(),
    nucleolus = lifeMesh(T, new T.SphereGeometry(r * 0.32, 20, 12), lifeMat(T, 0x2b2a7d), [r * 0.25, r * 0.1, 0]);
  g.add(
    lifeMesh(T, new T.SphereGeometry(r, 32, 20), lifeMat(T, 0x6f6bd6, 0.55, { emissive: 0x000000 }), [0, 0, 0]),
    lifeDna(T, r * 0.55),
    nucleolus,
  );
  g.position.set(...pos);
  return g;
};
const lifeMito = (T, pos, turn, size = 1) => {
  const g = new T.Group();
  g.add(
    new T.Mesh(new T.CapsuleGeometry(0.17, 0.5, 6, 14), lifeMat(T, 0xf0742f, 0.65, { emissive: 0x000000 })),
    new T.Mesh(new T.CapsuleGeometry(0.1, 0.42, 6, 10), lifeMat(T, 0x8c2a14)),
  );
  g.position.set(...pos);
  g.rotation.set(turn[0], turn[1], turn[2]);
  g.scale.setScalar(size);
  return g;
};
const lifeChloroplast = (T, pos, turn) => {
  const g = new T.Group();
  g.add(
    lifeMesh(
      T,
      new T.SphereGeometry(0.2, 18, 12),
      lifeMat(T, 0x37b24d, 0.8, { emissive: 0x000000 }),
      [0, 0, 0],
      [1.9, 1, 1],
    ),
    lifeMesh(T, new T.SphereGeometry(0.2, 12, 8), lifeMat(T, 0x1b6b2b), [0, 0, 0], [1.4, 0.55, 0.55]),
  );
  g.position.set(...pos);
  g.rotation.set(turn[0], turn[1], turn[2]);
  return g;
};

SIMS["cell-viewer"] = {
  title: "Turn a cell and meet its parts",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.2,
      W = 3,
      H = 2,
      D = 2.3,
      inset = 0.2,
      boxAt = (size, pos, mat) => lifeMesh(T, new T.BoxGeometry(...size), mat, pos),
      nopick = (m) => ((m.userData.nopick = true), m);
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.6;
    S.sun.position.set(4, 8, 6);

    // ANIMAL CELL: a ball with a wedge cut out, so we can look inside (the wedge is the front right)
    const cut = [Math.PI, 1.5 * Math.PI],
      skinMat = lifeMat(T, 0xf2a7c3, 0.22, { side: T.DoubleSide }),
      shell = nopick(new T.Mesh(new T.SphereGeometry(R, 48, 32, ...cut), skinMat)),
      volume = new T.Mesh(
        new T.SphereGeometry(R * 0.97, 24, 16, ...cut),
        new T.MeshBasicMaterial({ side: T.DoubleSide, visible: false }),
      ),
      jelly = lifeMat(T, 0xffc7dd, 0.5, { side: T.DoubleSide }),
      lipMat = lifeMat(T, 0xe0708f),
      faces = [Math.PI / 2, Math.PI].map((phi) => {
        const turn = Math.atan2(-Math.sin(phi), -Math.cos(phi));
        const face = new T.Mesh(new T.CircleGeometry(R, 40, -Math.PI / 2, Math.PI), jelly),
          lip = new T.Mesh(new T.TorusGeometry(R, 0.05, 8, 48, Math.PI), lipMat);
        lip.rotation.z = -Math.PI / 2;
        face.rotation.y = lip.rotation.y = turn;
        return [face, lip];
      }),
      aNuc = lifeNucleus(T, [-0.5, 0.2, -0.7], 0.75),
      aMito = [
        [[-1.3, -0.9, 0.3], [0.3, 0.5, 1.2], 1],
        [[0.8, -0.5, -1.2], [1.1, 0.2, 0.4], 1],
        [[-0.4, 0.9, 0.6], [0.2, 1.4, 0.7], 1],
        [[1.1, 0.8, -0.5], [0.8, 0.3, 0.2], 1],
        [[0.3, -1.2, -0.3], [0.2, 0.8, 1.5], 1],
        [[-0.2, -0.3, 0.9], [1.4, 0.6, 0.1], 1],
        [[0.9, -0.2, -0.15], [0.4, 1.0, 0.9], 1],
      ].map(([p, t, s]) => lifeMito(T, p, t, s));
    const animal = new T.Group();
    animal.add(shell, volume, ...faces.flat(), aNuc, ...aMito);

    // PLANT CELL: a box with two walls cut away
    const wallMat = lifeMat(T, 0x7bbf6a, 0.4),
      innerMat = lifeMat(T, 0xf3e08a, 0.3),
      rodMat = lifeMat(T, 0xe0b800),
      Wi = W - inset,
      Hi = H - inset,
      Di = D - inset,
      walls = [
        boxAt([2 * W, 2 * H, 0.2], [0, 0, -D], wallMat),
        boxAt([0.2, 2 * H, 2 * D], [-W, 0, 0], wallMat),
        boxAt([2 * W, 0.2, 2 * D], [0, H, 0], wallMat),
        boxAt([2 * W, 0.2, 2 * D], [0, -H, 0], wallMat),
      ],
      innerSkin = [
        boxAt([2 * Wi, 2 * Hi, 0.04], [0, 0, -Di], innerMat),
        boxAt([0.04, 2 * Hi, 2 * Di], [-Wi, 0, 0], innerMat),
        boxAt([2 * Wi, 0.04, 2 * Di], [0, Hi, 0], innerMat),
        boxAt([2 * Wi, 0.04, 2 * Di], [0, -Hi, 0], innerMat),
      ].map(nopick),
      rods = [
        [
          [2 * Wi, 0.07, 0.07],
          [0, Hi, Di],
        ],
        [
          [2 * Wi, 0.07, 0.07],
          [0, -Hi, Di],
        ],
        [
          [0.07, 2 * Hi, 0.07],
          [-Wi, 0, Di],
        ],
        [
          [0.07, 2 * Hi, 0.07],
          [Wi, 0, Di],
        ],
        [
          [0.07, 0.07, 2 * Di],
          [Wi, Hi, 0],
        ],
        [
          [0.07, 0.07, 2 * Di],
          [Wi, -Hi, 0],
        ],
        [
          [0.07, 2 * Hi, 0.07],
          [Wi, 0, -Di],
        ],
      ].map(([s, p]) => boxAt(s, p, rodMat)),
      pVolume = new T.Mesh(
        new T.BoxGeometry(2 * Wi, 2 * Hi, 2 * Di),
        new T.MeshBasicMaterial({ side: T.DoubleSide, visible: false }),
      ),
      vacuole = lifeMesh(
        T,
        new T.SphereGeometry(1, 40, 24),
        lifeMat(T, 0x6fb7ff, 0.45, { emissive: 0x000000 }),
        [-0.4, -0.2, -0.2],
        [1.7, 1, 1.2],
      ),
      pChloro = [
        [
          [-2.6, 0.9, -1.0],
          [0, 0.4, 0.3],
        ],
        [
          [-2.5, -0.9, 0.6],
          [0.3, 1.2, 0],
        ],
        [
          [-1.0, 1.4, -1.6],
          [0, 0, 0.1],
        ],
        [
          [0.8, -1.5, -1.0],
          [0.2, 0.3, 0],
        ],
        [
          [2.2, 1.0, -0.6],
          [0.5, 0.8, 0.2],
        ],
        [
          [-0.3, -1.55, 0.8],
          [0, 1.0, 0],
        ],
        [
          [1.9, -1.3, 0.9],
          [0.1, 0.2, 0.3],
        ],
        [
          [2.3, 0.1, -1.7],
          [0, 0.5, 0.6],
        ],
      ].map(([p, t]) => lifeChloroplast(T, p, t)),
      pNuc = lifeNucleus(T, [2.0, -0.9, -1.4], 0.5),
      pMito = [
        [[1.6, 1.3, 0.5], [0.4, 0.2, 1.2], 0.8],
        [[-2.4, 0.2, 1.3], [1.0, 0.5, 0.2], 0.8],
        [[1.2, -0.3, -1.8], [0.2, 1.0, 0.7], 0.8],
      ].map(([p, t, s]) => lifeMito(T, p, t, s));
    const plant = new T.Group();
    plant.add(...walls, ...innerSkin, ...rods, pVolume, vacuole, ...pChloro, pNuc, ...pMito);
    scene.add(animal, plant);
    // small parts drift a little (they are always moving in a real cell)
    const drift = [...aMito, ...pMito, ...pChloro].map((o) => [o, o.position.clone()]);

    const aSet = ["a-skin", "a-jelly", "a-nuc", "a-mito"],
      pSet = ["p-wall", "p-skin", "p-jelly", "p-vac", "p-chloro", "p-nuc", "p-mito"],
      parts = [
        {
          id: "a-skin",
          name: "Cell membrane",
          tag: "Membrane",
          job: "The very thin skin round the cell. It holds the watery inside in, and lets some things pass in and out.",
          objs: [shell, ...faces.map((f) => f[1])],
          at: [-2.0, 1.1, 1.3],
        },
        {
          id: "a-jelly",
          name: "Cytoplasm (jelly)",
          tag: "Cytoplasm",
          job: "The watery jelly inside the cell. The other parts float in it, and much of the cell's work happens here.",
          objs: [volume, ...faces.map((f) => f[0])],
          at: [0.9, -1.9, 1.0],
          rank: 1,
        },
        {
          id: "a-nuc",
          name: "Nucleus",
          job: "Holds the instructions, called DNA, that the cell uses to live, grow and split in two. The white thread here stands for the DNA.",
          objs: [aNuc],
          at: [-0.5, 1.7, -0.7],
        },
        {
          id: "a-mito",
          name: "Mitochondria",
          job: "Little parts that help the cell get energy out of food, using oxygen. A real cell can have hundreds.",
          objs: aMito,
          at: [-1.3, -1.5, 0.3],
        },
        {
          id: "p-wall",
          name: "Cell wall",
          job: "A stiff box outside the membrane. It gives the plant cell straight edges and helps the plant stand up.",
          objs: walls,
          at: [-3, 2.5, -2.3],
        },
        {
          id: "p-skin",
          name: "Cell membrane",
          tag: "Membrane",
          job: "The thin skin just inside the wall. It holds the cell's watery inside in, and decides what passes in and out. Tap the yellow edges to find it.",
          objs: [...innerSkin, ...rods],
          at: [-3.3, -2.5, 2.3],
        },
        {
          id: "p-jelly",
          name: "Cytoplasm (jelly)",
          tag: "Cytoplasm",
          job: "The watery jelly in a thin layer round the big vacuole. The other parts float in it.",
          objs: [pVolume],
          at: [0.6, -2.4, 1.6],
          rank: 1,
        },
        {
          id: "p-vac",
          name: "Big vacuole",
          job: "A big bag of watery juice. When it is full it pushes outwards and keeps the cell firm, like air in a tyre.",
          objs: [vacuole],
          at: [-0.4, 0.2, 0.5],
        },
        {
          id: "p-chloro",
          name: "Chloroplasts",
          job: "Little green parts that catch sunlight and use it to make sugar, the plant's food. Animal cells have none.",
          objs: pChloro,
          at: [-2.5, -0.1, 0.6],
        },
        {
          id: "p-nuc",
          name: "Nucleus",
          job: "Holds the instructions, called DNA, that the cell uses to live, grow and split in two. The white thread here stands for the DNA.",
          objs: [pNuc],
          at: [2.0, -0.2, -1.4],
        },
        {
          id: "p-mito",
          name: "Mitochondria",
          job: "Plant cells have these too. They help the cell get energy out of food, using oxygen, day and night.",
          objs: pMito,
          at: [2.8, 2.2, 0.3],
        },
      ];
    let kind = "animal",
      ready = false;
    const note = " Parts are drawn bigger, fewer and tidier than real.",
      views = {
        animal: { cam: [5.2, 3.4, 6.4], ids: aSet },
        plant: { cam: [6.2, 3.8, 7.8], ids: pSet },
      };
    let viewer;
    const show = (k) => {
      kind = k;
      kinds[0].textContent = (k === "animal" ? "● " : "") + "Animal cell";
      kinds[1].textContent = (k === "plant" ? "● " : "") + "Plant cell";
      animal.visible = k === "animal";
      plant.visible = k === "plant";
      camera.position.set(...views[k].cam);
      S.orbit.target.set(0, 0, 0);
      if (ready) lifeLift(S);
      viewer?.only(views[k].ids);
    };
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 16;
    const kinds = lifeButtons(S, [
      ["Animal cell", () => show("animal")],
      ["Plant cell", () => show("plant")],
    ]);
    viewer = labelledViewer(
      S,
      parts,
      () =>
        (kind === "animal"
          ? "An animal cell, like those in you, cut open. Tap a part or pick one below."
          : "A plant cell, like those in a mango tree, cut open: it has a wall, chloroplasts and a big vacuole. Tap a part below.") +
        note,
      0.7,
    );
    S.slider("Skin and wall: see-through to solid", [0, 100, 40, 5], "%", (v) => {
      viewer?.solid(skinMat, 0.04 + v * 0.006);
      viewer?.solid(wallMat, 0.08 + v * 0.008);
      viewer?.solid(innerMat, 0.08 + v * 0.006);
    });
    show("animal");
    S.frame((dt, t) => {
      if (S.calm) return;
      drift.forEach(([o, home], i) =>
        o.position.set(home.x + Math.sin(t * 0.7 + i) * 0.05, home.y + Math.cos(t * 0.6 + i * 2) * 0.05, home.z),
      );
    });
    life4Lift(S);
    ready = true;
  },
};

// a stream of tiny dots moving along paths (light, gases, water, sugar). pathOf(i) gives the points of dot i; how many dots
// show is set with count(k), so a slider changes how thick the stream is. Dots stand still when the child asked for less motion.
function lifeFlow(S, { color, size = 0.2, pathOf, max = 48, speed = 0.18 }) {
  const { T } = S,
    paths = Array.from({ length: max }, (_, i) => pathOf(i).map((p) => new T.Vector3(...p))),
    phase = Array.from({ length: max }, () => Math.random()),
    pos = new Float32Array(max * 3),
    geo = new T.BufferGeometry(),
    dot = document.createElement("canvas"),
    g = dot.getContext("2d");
  dot.width = dot.height = 32;
  g.fillStyle = "#fff";
  g.beginPath();
  g.arc(16, 16, 14, 0, 7);
  g.fill();
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  geo.setDrawRange(0, 0);
  const pts = new T.Points(
    geo,
    new T.PointsMaterial({
      color,
      size,
      map: new T.CanvasTexture(dot),
      transparent: true,
      alphaTest: 0.3,
      depthTest: false,
    }),
  );
  pts.renderOrder = 5;
  pts.frustumCulled = false;
  S.scene.add(pts);
  const place = (t) => {
    for (let i = 0; i < max; i++) {
      const u = (phase[i] + (S.calm ? 0 : t * speed)) % 1,
        path = paths[i],
        at = u * (path.length - 1),
        k = Math.min(Math.floor(at), path.length - 2),
        a = path[k],
        b = path[k + 1],
        f = at - k;
      pos[i * 3] = a.x + (b.x - a.x) * f;
      pos[i * 3 + 1] = a.y + (b.y - a.y) * f;
      pos[i * 3 + 2] = a.z + (b.z - a.z) * f;
    }
    geo.attributes.position.needsUpdate = true;
  };
  return {
    count: (k) => geo.setDrawRange(0, Math.max(0, Math.min(max, Math.round(k)))),
    place,
    obj: pts,
  };
}

SIMS["leaf-kitchen"] = {
  title: "A leaf making sugar",
  run(S) {
    const { T, scene, camera } = S,
      rnd = (a, b) => a + Math.random() * (b - a),
      gaps = [-1.5, 1.5],
      Z = 1.62,
      N = 48,
      box = (size, pos, color, opacity = 1) => lifeMesh(T, new T.BoxGeometry(...size), lifeMat(T, color, opacity), pos),
      tube = (a, b, r, color) => {
        const len = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]),
          m = new T.Mesh(new T.CylinderGeometry(r, r, len, 10), lifeMat(T, color, 0.85));
        m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2);
        m.quaternion.setFromUnitVectors(
          new T.Vector3(0, 1, 0),
          new T.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]).normalize(),
        );
        return m;
      };
    S.sun.position.set(-4, 7, 8);
    // the leaf, cut open: top skin, packed green layer, loose layer with air gaps, bottom skin with two little doors
    const topSkin = box([6, 0.1, 3], [0, 0.65, 0], 0xa7d98c),
      palisade = box([6, 0.55, 3], [0, 0.325, 0], 0x2f8f3e),
      spongy = box([6, 0.65, 3], [0, -0.275, 0], 0x6fbf5a),
      lowSkin = [
        [-3, -1.7],
        [-1.3, 1.3],
        [1.7, 3],
      ].map(([a, b]) => box([b - a, 0.1, 3], [(a + b) / 2, -0.65, 0], 0xa7d98c)),
      guards = gaps.flatMap((x) =>
        [-0.24, 0.24].map((d) =>
          lifeMesh(
            T,
            new T.SphereGeometry(0.15, 14, 10),
            lifeMat(T, 0x1f7a3a, 1, { emissive: 0x000000 }),
            [x + d, -0.65, 1.5],
            [1, 0.8, 1.4],
          ),
        ),
      ),
      airGaps = Array.from({ length: 12 }, (_, i) =>
        lifeMesh(
          T,
          new T.SphereGeometry(0.12, 10, 8),
          lifeMat(T, 0x2d6b34, 1, { emissive: 0x000000 }),
          [-2.6 + i * 0.48 + rnd(-0.1, 0.1), -0.3 + rnd(-0.12, 0.12), 1.5],
          [1.6, 1, 0.3],
        ),
      ),
      water = [
        tube([3.5, -3.4, Z - 0.05], [3.5, -0.3, Z - 0.05], 0.09, 0x4fa8ff),
        tube([3.5, -0.3, Z - 0.05], [-2.8, -0.3, Z - 0.05], 0.09, 0x4fa8ff),
      ],
      sugarPipe = [
        tube([-2.2, 0.0, Z - 0.05], [3.95, 0.0, Z - 0.05], 0.07, 0xc98a1a),
        tube([3.95, 0.0, Z - 0.05], [3.95, -3.4, Z - 0.05], 0.07, 0xc98a1a),
      ],
      chlorosMat = lifeMat(T, 0x37b24d, 1, { emissive: 0x000000 }),
      chloros = new T.InstancedMesh(new T.SphereGeometry(0.2, 12, 8), chlorosMat, 44),
      glueDummy = new T.Object3D();
    for (let i = 0; i < 44; i++) {
      glueDummy.position.set(-2.75 + (i % 22) * 0.25, 0.2 + Math.floor(i / 22) * 0.25 + rnd(-0.03, 0.03), 1.5);
      glueDummy.scale.set(1, 0.6, 0.7);
      glueDummy.updateMatrix();
      chloros.setMatrixAt(i, glueDummy.matrix);
    }
    scene.add(topSkin, palisade, spongy, ...lowSkin, ...guards, ...airGaps, ...water, ...sugarPipe, chloros);

    // the sun, a bar for how fast sugar is being made, and the labels
    const sun = new T.Mesh(new T.SphereGeometry(0.6, 24, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      barFrame = box([0.5, 4, 0.2], [-4.8, -0.5, 1.5], 0xffffff, 0.15),
      barFill = new T.Mesh(new T.BoxGeometry(0.46, 4, 0.22), lifeMat(T, 0xffd23d, 1, { emissive: 0x6b5200 }));
    sun.position.set(-4, 4.4, 1.6);
    scene.add(sun, barFrame, barFill);
    const sunName = life4Name(S, "Sunlight", [-4, 3.5, 1.6], 0.5);
    life4Name(S, "Sugar made", [-4.7, -3.0, 1.5], 0.5);
    life4Name(S, "Water in", [2.4, -2.4, Z], 0.5);
    life4Name(S, "Sugar out", [4.9, -2.0, Z], 0.5);
    life4Name(S, "Leaf, cut open", [0.4, 2.6, Z], 0.5);
    const dayIn = life4Name(S, "CO₂ in", [-1.5, -3.7, Z], 0.5),
      dayOut = life4Name(S, "Oxygen out", [1.5, -3.7, Z], 0.5),
      nightIn = life4Name(S, "Oxygen in", [-1.5, -3.7, Z], 0.5),
      nightOut = life4Name(S, "CO₂ out", [1.5, -3.7, Z], 0.5);

    // the dots: light comes down onto the leaf; carbon dioxide goes in and oxygen out by the little doors; water comes up
    // from the roots; sugar goes down to the rest of the plant. Oxygen in and carbon dioxide out is the leaf's own breathing.
    const doorPath = (i, down, zz) => {
        const gx = gaps[i % 2],
          x = rnd(-1.8, 1.8),
          line = [
            [gx + rnd(-0.6, 0.6), -3.2, zz],
            [gx, -0.65, zz],
            [gx * 0.6, -0.15, zz],
            [x, 0.3, zz],
          ];
        return down ? line.reverse() : line;
      },
      flows = {
        light: lifeFlow(S, {
          color: 0xfff4a8,
          size: 0.3,
          pathOf: () => {
            const x = rnd(-2.6, 2.6);
            return [
              [-4 + (x + 4) * 0.05, 4.4, Z + 0.1],
              [x, 0.7, Z + 0.1],
              [x, 0.3, Z + 0.1],
            ];
          },
        }),
        co2In: lifeFlow(S, { color: 0x9aa3b5, size: 0.3, pathOf: (i) => doorPath(i, false, Z + 0.1) }),
        o2Out: lifeFlow(S, { color: 0xff5d6c, size: 0.3, pathOf: (i) => doorPath(i, true, Z + 0.25) }),
        o2In: lifeFlow(S, { color: 0xff5d6c, size: 0.3, max: 14, pathOf: (i) => doorPath(i, false, Z + 0.4) }),
        co2Out: lifeFlow(S, { color: 0x9aa3b5, size: 0.3, max: 14, pathOf: (i) => doorPath(i, true, Z + 0.55) }),
        water: lifeFlow(S, {
          color: 0x4fa8ff,
          size: 0.28,
          pathOf: () => {
            const x = rnd(-2, 2);
            return [
              [3.5, -3.4, Z + 0.05],
              [3.5, -0.3, Z + 0.05],
              [x, -0.3, Z + 0.05],
              [x, 0.3, Z + 0.05],
            ];
          },
        }),
        sugar: lifeFlow(S, {
          color: 0xffd23d,
          size: 0.34,
          pathOf: () => [
            [rnd(-2, 2), 0.3, Z + 0.05],
            [rnd(-1, 2), 0.0, Z + 0.05],
            [3.95, 0.0, Z + 0.05],
            [3.95, -3.4, Z + 0.05],
          ],
        }),
      };
    camera.position.set(0.5, 4.2, 14.2);
    S.orbit.target.set(0.3, 0.2, 1.2);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 24;

    let light = 80,
      wet = 80,
      night = false,
      viewer;
    const look = () => {
      const day = !night,
        rate = day ? Math.min(light, wet) / 100 : 0;
      flows.light.count(day ? (light / 100) * N : 0);
      flows.water.count((wet / 100) * N * (day ? 1 : 0.3));
      flows.co2In.count(rate * N);
      flows.o2Out.count(rate * N);
      flows.sugar.count(rate * N);
      flows.o2In.count(night ? 14 : 4);
      flows.co2Out.count(night ? 14 : 4);
      sun.visible = sunName.visible = day;
      dayIn.visible = dayOut.visible = day;
      nightIn.visible = nightOut.visible = night;
      barFill.scale.y = Math.max(rate, 0.01);
      barFill.position.set(-4.8, -2.5 + 2 * Math.max(rate, 0.01), 1.5);
      chlorosMat.color.setRGB(0.12 + 0.2 * rate, 0.35 + 0.65 * rate, 0.15 + 0.1 * rate);
      S.ambient.intensity = day ? 0.5 + 0.9 * (light / 100) : 0.3;
      S.sun.intensity = day ? 0.4 + 1.6 * (light / 100) : 0.15;
      viewer?.refresh();
    };
    const idle = () => {
      if (night)
        return "Night: no light, so no sugar. The leaf still breathes, day and night: a little oxygen in, carbon dioxide out. Dots are drawn far too big.";
      const pct = Math.round(Math.min(light, wet)),
        why =
          light === wet
            ? "Light and water match."
            : light < wet
              ? "Light is holding it back: more light, more sugar."
              : "Water is holding it back: more water, more sugar.";
      return `Sugar being made: ${pct}% of this leaf's most. ${why} The oxygen comes from the water, the sugar's carbon from carbon dioxide (CO₂).`;
    };
    S.slider("Sunlight", [0, 100, 80, 5], "%", (v) => {
      light = v;
      look();
    });
    S.slider("Water from the roots", [0, 100, 80, 5], "%", (v) => {
      wet = v;
      look();
    });
    S.toggle("Night", false, (on) => {
      night = on;
      look();
    });
    viewer = labelledViewer(
      S,
      [
        {
          id: "chloro",
          name: "Chloroplasts",
          job: "Tiny green parts full of chlorophyll. They catch sunlight, and this is where the sugar is made. A leaf has millions.",
          objs: [chloros],
          at: [-1.6, 1.6, Z],
        },
        {
          id: "doors",
          name: "Stomata (little doors)",
          tag: "Stomata",
          job: "Tiny holes mostly under the leaf. Each opens to let carbon dioxide in and oxygen out. Some water also escapes through them.",
          objs: guards,
          at: [1.5, -1.4, Z],
        },
        {
          id: "pipes",
          name: "Veins (pipes)",
          tag: "Veins",
          job: "Thin pipes. Blue ones carry water up from the roots into the leaf. Gold ones carry the sugar away to the rest of the plant.",
          objs: [...water, ...sugarPipe],
          at: [-0.4, -1.2, Z + 0.3],
        },
        {
          id: "palisade",
          name: "Packed green layer",
          tag: "Green layer",
          job: "The top layer of the leaf, packed with chloroplasts, where most of the sunlight is caught.",
          objs: [palisade],
          at: [2.0, 1.6, Z],
        },
        {
          id: "spongy",
          name: "Loose layer",
          job: "A loose layer with air gaps, so carbon dioxide can spread to every cell.",
          objs: [spongy, ...airGaps],
          at: [-0.2, -2.1, Z],
        },
        {
          id: "skin",
          name: "Leaf skin",
          job: "A thin skin on the top and bottom that protects the leaf and keeps water in. Light passes through the top skin. The leaf is drawn much thicker than a real one.",
          objs: [topSkin, ...lowSkin],
          at: [-2.9, 1.2, Z],
        },
      ],
      idle,
      0.55,
    );
    look();
    S.frame((dt, t) => {
      for (const f of Object.values(flows)) f.place(t);
      sun.scale.setScalar(1 + (S.calm ? 0 : 0.04 * Math.sin(t * 2)));
    });
    life4Lift(S);
  },
};
