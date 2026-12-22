/* 3D scenes about genes, heredity and the many ways living beings carry on (list: app/content/3d_sims/MASTER.md).
   Engine and the way a scene is written: 12-sim-engine.js. Cells, enzymes, microbes and all other living beings are
   "they" and "who" on screen, never "it". Chance is drawn from heatRand, so the same start gives the same picture. */
const GENE_LETTERS = "ACGT";
const geneCss = (ch) => "#" + DNA_BASE[ch].color.toString(16).padStart(6, "0");
// a number from 0 to 1 that is always the same for the same four whole numbers
const geneHash = (a, b, c, d) => {
  let h =
    Math.imul(a + 1, 374761393) ^ Math.imul(b + 1, 668265263) ^ Math.imul(c + 1, 1274126177) ^ Math.imul(d, 69069);
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
};
// a flat board to draw letters on: geneBoard(S, [wide, high], [x, y, z], pixels across) gives the drawing context g,
// its size in pixels (w, h) and done() to call after drawing
function geneBoard(S, [w, h], [x, y, z], px) {
  const { T } = S,
    cv = document.createElement("canvas"),
    map = new T.CanvasTexture(cv),
    mesh = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map, transparent: true }));
  cv.width = px;
  cv.height = Math.round((px * h) / w);
  map.colorSpace = T.SRGBColorSpace;
  mesh.position.set(x, y, z);
  S.scene.add(mesh);
  return { g: cv.getContext("2d"), w: cv.width, h: cv.height, done: () => (map.needsUpdate = true) };
}
// one DNA letter in its coloured square on a board; frame is the colour of a ring round it (or none)
function geneTile(g, ch, x, y, size, frame) {
  g.fillStyle = geneCss(ch);
  g.beginPath();
  g.roundRect(x + 2, y + 2, size - 4, size - 4, 6);
  g.fill();
  if (frame) {
    g.lineWidth = 5;
    g.strokeStyle = frame;
    g.stroke();
  }
  g.fillStyle = "#10131f";
  g.font = `700 ${Math.round(size * 0.72)}px sans-serif`;
  g.textAlign = "center";
  g.textBaseline = "middle";
  g.fillText(ch, x + size / 2, y + size / 2 + 2);
}
// many small things of one shape, each with its own colour: geneCrowd(S, geometry, most) gives the mesh and
// put(list of [x, y, z, colour, size]) to place them
function geneCrowd(S, geo, most) {
  const { T } = S,
    mesh = new T.InstancedMesh(geo, new T.MeshStandardMaterial({ roughness: 0.7 }), most),
    m = new T.Matrix4(),
    c = new T.Color();
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  return {
    mesh,
    put(list) {
      mesh.count = Math.min(most, list.length);
      for (let i = 0; i < mesh.count; i++) {
        const [x, y, z, colour, size = 1] = list[i];
        mesh.setMatrixAt(i, m.makeScale(size, size, size).setPosition(x, y, z));
        mesh.setColorAt(i, c.set(colour));
      }
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    },
  };
}
// a round bar between two points
function geneBar(T, a, b, r, mat) {
  const va = new T.Vector3(...a),
    vb = new T.Vector3(...b),
    m = new T.Mesh(new T.CylinderGeometry(r, r, va.distanceTo(vb), 10), mat);
  m.position.copy(va).add(vb).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), vb.sub(va).normalize());
  return m;
}
const genePlural = (n, one, many = one + "s") => `${n} ${n === 1 ? one : many}`;

SIMS["copy-of-a-copy"] = {
  title: "A copy of a copy of a copy",
  run(S) {
    const { T, scene, camera, orbit } = S,
      N = 12,
      ROWS = 7,
      CELL = 40,
      LEFT = 150,
      ORIGINAL = "ATGGCTTACGAT",
      board = geneBoard(S, [8, 5.6], [0, 0, 0], 640),
      enzyme = lifeMesh(T, new T.TorusGeometry(0.34, 0.09, 12, 28), lifeMat(T, 0xc9a2ff), [0, 0, 0.12]),
      checker = lifeMesh(T, new T.SphereGeometry(0.16, 16, 12), lifeMat(T, 0x59e07a), [0, 0, 0.2]),
      name = S.label("copying enzyme", [0, 0, 0.3], 0.5);
    scene.add(enzyme, checker);
    camera.position.set(0, -1.6, 8.5);
    orbit.target.set(0, 0, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 12;
    let copies = 3,
      check = false,
      seed = 7,
      slips = [];
    const deal = () => {
      const rand = heatRand(seed);
      slips = Array.from({ length: ROWS - 1 }, () =>
        Array.from({ length: N }, () => ({
          hit: rand() < 1 / 8,
          jump: 1 + Math.floor(rand() * 3),
          caught: rand() < 0.9,
        })),
      );
    };
    const draw = () => {
      const { g, w, h } = board,
        rows = [ORIGINAL.split("")];
      let caught = 0;
      for (let c = 1; c <= copies; c++)
        rows.push(
          rows[c - 1].map((ch, i) => {
            const s = slips[c - 1][i];
            if (!s.hit) return ch;
            if (check && s.caught) return caught++, ch;
            return GENE_LETTERS[(GENE_LETTERS.indexOf(ch) + s.jump) % 4];
          }),
        );
      g.clearRect(0, 0, w, h);
      rows.forEach((row, r) => {
        const y = r * 64 + 12;
        g.fillStyle = "#fff";
        g.font = "600 27px sans-serif";
        g.textAlign = "left";
        g.textBaseline = "middle";
        g.fillText(r ? `Copy ${r}` : "Original", 8, y + CELL / 2 + 2);
        row.forEach((ch, i) => {
          const s = r && slips[r - 1][i],
            mended = s && s.hit && check && s.caught;
          geneTile(g, ch, LEFT + i * CELL, y, CELL, ch !== ORIGINAL[i] ? "#fff" : mended ? "#59e07a" : null);
        });
      });
      board.done();
      const y = 2.8 - ((copies * 64 + 12 + CELL / 2) / 448) * 5.6,
        x = ((LEFT + N * CELL - CELL / 2) / 640 - 0.5) * 8,
        changed = rows[copies].filter((ch, i) => ch !== ORIGINAL[i]).length;
      enzyme.position.set(x, y, 0.12);
      checker.position.set(x + 0.36, y + 0.3, 0.2);
      checker.visible = check;
      name.position.set(x - 1.3, y - 0.55, 0.3);
      name.userData.set(check ? "enzyme and checker" : "copying enzyme");
      name.visible = enzyme.visible = copies > 0;
      S.say(
        (copies
          ? `Each copy is made from the copy before. ${genePlural(changed, "letter is", "letters are")} now changed (white frames), and every later copy carries the change.`
          : "The original line of DNA letters. Slide to copy it, then to copy the copy.") +
          (check
            ? ` The checker put right ${genePlural(caught, "slip")} (green frames).`
            : copies
              ? " Turn the checker on and compare."
              : "") +
          " Slips are made far more common here. A real cell slips about once in a lakh letters, and checking and repair fix nearly all of those.",
      );
    };
    deal();
    S.slider("Copies made", [0, ROWS - 1, 3, 1], "", (v) => ((copies = v), draw()));
    S.toggle("Checker on", false, (on) => ((check = on), draw()));
    S.buttons([["New slips", () => (seed++, deal(), draw())]]);
  },
};

SIMS["cat-patches"] = {
  title: "Why the cat has patches",
  run(S) {
    const { T, scene, camera, orbit } = S,
      ORANGE = 0xf08a24,
      BLACK = 0x2b2522,
      crowd = geneCrowd(S, new T.BoxGeometry(1, 1, 1), 3072),
      title = S.label("", [0, 1.95, 0], 0.42),
      inCat = (x, y) => {
        const oval = (cx, cy, rx, ry) => ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1,
          ear = (cx) => y > 2.3 && y < 2.86 && Math.abs(x - cx) < 0.24 * ((2.86 - y) / 0.56),
          t = Math.max(0, Math.min(1, ((x - 0.85) * -0.5 + (y - 1.6) * 1) / 1.25));
        return (
          oval(1.95, 1.4, 1.2, 0.62) ||
          oval(3.22, 2.0, 0.5, 0.45) ||
          ear(2.95) ||
          ear(3.48) ||
          (y > 0.28 && y < 1.2 && [1.0, 1.42, 2.3, 2.72].some((l) => x > l && x < l + 0.28)) ||
          Math.hypot(x - (0.85 - 0.5 * t), y - (1.6 + t)) < 0.13
        );
      };
    scene.add(lifeMesh(T, new T.PlaneGeometry(4.5, 3.4), lifeMat(T, 0xf1ead8), [0, 0, -0.12]));
    camera.position.set(0.5, 0.2, 5);
    orbit.target.set(0, 0.1, 0);
    orbit.minDistance = 3;
    orbit.maxDistance = 9;
    let stage = 4,
      seed = 3,
      male = false;
    // which X stays open in a cell: chosen by chance at stage 1, then kept by both daughter cells at every division
    // (a daughter sometimes slips one place sideways, as growing cells jostle)
    const orangeOpen = (s, i, j) => {
      if (s <= 1) return geneHash(i, j, 1, seed) < 0.5;
      const slip = (a, b, most) => {
        const u = geneHash(a, b, s, seed);
        return Math.max(0, Math.min(most, (a + (u < 0.15 ? -1 : u > 0.85 ? 1 : 0)) >> 1));
      };
      return orangeOpen(s - 1, slip(i, j, (4 << (s - 1)) - 1), slip(j, i + 99, (3 << (s - 1)) - 1));
    };
    const draw = () => {
      const W = 4 << stage,
        H = 3 << stage,
        c = 4 / W,
        list = [];
      for (let i = 0; i < W; i++)
        for (let j = 0; j < H; j++) {
          const x = (i + 0.5) * c,
            y = (j + 0.5) * c;
          if (stage >= 3 ? !inCat(x, y) : ((x - 2) / 1.2) ** 2 + ((y - 1.5) / 1.15) ** 2 >= 1 && stage > 0) continue;
          const colour = male
            ? seed % 2
              ? ORANGE
              : BLACK
            : stage === 0
              ? 0xb9b3c6
              : orangeOpen(stage, i, j)
                ? ORANGE
                : BLACK;
          list.push([x - 2, y - 1.5, 0, colour, c * 0.92]);
        }
      crowd.put(list);
      title.userData.set(stage >= 3 ? "the kitten's coat" : stage ? "a tiny ball of cells" : "the first few cells");
      S.say(
        male
          ? `This kitten has one X chromosome, with the ${seed % 2 ? "orange" : "black"} fur instruction. Every cell reads that one X, so the coat is one colour. That is why tortoiseshell cats are almost always female. (A rare male has two X and a Y.)`
          : stage === 0
            ? "Every cell of this kitten-to-be has two X chromosomes: one with the orange fur instruction, one with the black. No cell has chosen yet (grey)."
            : stage < 3
              ? "Each cell has shut one X, by chance. Orange cells kept the orange X open, dark cells the black X. When a cell divides, both new cells keep her choice."
              : "Each patch grew from one early cell, who passed her choice of open X to all her daughter cells. Chance makes a new pattern for every kitten. (Drawn as flat squares; real coats are more tangled.)",
      );
    };
    S.slider("Cell divisions", [0, 4, 4, 1], "", (v) => ((stage = v), draw()));
    S.buttons([["New kitten", () => (seed++, draw())]]);
    S.toggle("One X only (most males)", false, (on) => ((male = on), draw()));
  },
};

SIMS["melanin-sunshade"] = {
  title: "Melanin, the skin's own sunshade",
  run(S) {
    const { T, scene, camera, orbit } = S,
      ORDER = [3, 7, 0, 5, 9, 1, 6, 2, 8, 4], // which ray a little more melanin stops next
      cellMat = lifeMat(T, 0xf6d9c4, 0.4),
      capMat = lifeMat(T, 0x3a2414, 1),
      parcelMat = lifeMat(T, 0x3a2414),
      rayMat = new T.MeshBasicMaterial({ color: 0xc08bff }),
      cytMat = lifeMat(T, 0x35a79c),
      nuclei = [],
      caps = [],
      parcels = [],
      rays = ORDER.map((_, i) => {
        const r = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), rayMat);
        r.position.x = Math.floor(i / 2) - 2 + (i % 2 ? 0.13 : -0.13);
        scene.add(r);
        return r;
      });
    for (let k = -2; k <= 2; k++) {
      const nucleus = lifeMesh(T, new T.SphereGeometry(0.2, 20, 14), lifeMat(T, 0x7a74e0), [k, 0.7, 0]),
        cap = lifeMesh(T, new T.SphereGeometry(0.33, 24, 10, 0, Math.PI * 2, 0, Math.PI / 2), capMat, [k, 0.76, 0]);
      nuclei.push(nucleus);
      caps.push(cap);
      scene.add(nucleus, cap, lifeMesh(T, new T.BoxGeometry(0.94, 0.94, 0.94), cellMat, [k, 0.9, 0]));
      if (k)
        scene.add(
          lifeMesh(T, new T.BoxGeometry(0.94, 0.8, 0.94), cellMat, [k, -0.02, 0]),
          lifeMesh(T, new T.SphereGeometry(0.17, 16, 12), lifeMat(T, 0x7a74e0), [k, -0.05, 0]),
        );
    }
    // the melanocyte: a cell in the bottom layer whose long arms reach up between the skin cells
    scene.add(
      lifeMesh(T, new T.SphereGeometry(0.4, 24, 16), cytMat, [0, -0.05, 0]),
      lifeMesh(T, new T.BoxGeometry(5.2, 0.7, 1.1), lifeMat(T, 0xd7a5a8), [0, -0.82, 0]),
    );
    for (const [ax, ay] of [
      [-1.5, 1.2],
      [-0.5, 1.3],
      [0.5, 1.3],
      [1.5, 1.2],
    ]) {
      scene.add(geneBar(T, [0, -0.05, 0.5], [ax, ay, 0.5], 0.06, cytMat));
      for (let p = 1; p <= 3; p++) {
        const dot = lifeMesh(T, new T.SphereGeometry(0.08, 10, 8), parcelMat, [
          (ax * p) / 3.4,
          -0.05 + ((ay + 0.05) * p) / 3.4,
          0.6,
        ]);
        parcels.push(dot);
        scene.add(dot);
      }
    }
    S.label("UV light from the Sun", [0, 3.2, 0], 0.62);
    S.label("melanocyte", [0, -0.82, 0.6], 0.4);
    S.label("skin cells, DNA inside", [0, 1.62, 0.5], 0.6);
    camera.position.set(0.6, 1.9, 6.6);
    orbit.target.set(0, 1, 0);
    orbit.minDistance = 3.5;
    orbit.maxDistance = 11;
    S.slider("Melanin made", [0, 10, 5, 1], "", (v) => {
      const stopped = Math.round(v * 0.9);
      caps.forEach((c) => ((c.visible = v > 0), c.scale.setScalar(0.45 + 0.055 * v)));
      parcels.forEach((p, i) => (p.visible = (i % 3) * 3.3 < v));
      rays.forEach((r, i) => {
        const len = ORDER[i] < stopped ? 2.24 - 0.33 * (0.45 + 0.055 * v) : 2.1;
        r.scale.y = len;
        r.position.y = 3 - len / 2;
      });
      nuclei.forEach((n, k) => {
        const hit = [0, 1].some((e) => ORDER[k * 2 + e] >= stopped);
        n.material.emissive.set(hit ? 0xff2a2a : 0x000000);
        n.material.emissiveIntensity = hit ? 0.8 : 0;
      });
      S.say(
        (v === 0
          ? "No melanin is made, as in albinism. The melanocyte is alive and working, but one step in making melanin does not work. All 10 rays here reach the DNA (red glow), so this skin needs shade and cover."
          : `The melanocyte (green) is making ${v < 4 ? "a little" : v < 8 ? "some" : "lots of"} melanin and passing dark parcels along their arms. The parcels sit like caps over each cell's DNA and soak up UV light. Here ${10 - stopped} of 10 rays still reach the DNA (red glow).`) +
          " Skin of every shade has about the same number of melanocytes: what differs is how busy they are. Not to scale.",
      );
    });
  },
};

// a simple flower on a stalk whose petal colour can change: gives { g, petal } (the group and the petal material)
function geneFlower(T) {
  const g = new T.Group(),
    petal = lifeMat(T, 0xffffff);
  g.add(
    lifeMesh(T, new T.CylinderGeometry(0.035, 0.035, 0.8, 8), lifeMat(T, 0x3f9a4a), [0, -0.4, -0.05]),
    lifeMesh(T, new T.SphereGeometry(0.1, 14, 10), lifeMat(T, 0xf2c230), [0, 0, 0.06]),
  );
  for (let i = 0; i < 5; i++) {
    const a = (i / 5) * Math.PI * 2 + Math.PI / 2;
    g.add(
      lifeMesh(T, new T.SphereGeometry(0.2, 14, 10), petal, [Math.cos(a) * 0.22, Math.sin(a) * 0.22, 0], [1, 1, 0.3]),
    );
  }
  return { g, petal };
}
SIMS["hidden-copy"] = {
  title: "The hidden copy",
  run(S) {
    const { T, scene, camera, orbit } = S,
      PURPLE = 0xa24be0,
      WHITE = 0xf7f3ea,
      KINDS = ["PP", "Pw", "ww"],
      // a plant drawn with its two cards under it
      plant = (x, y) => {
        const f = geneFlower(T),
          cards = [-0.2, 0.2].map((dx) =>
            lifeMesh(T, new T.BoxGeometry(0.32, 0.4, 0.05), lifeMat(T, WHITE), [dx, -1.05, 0]),
          );
        f.g.add(...cards);
        f.g.position.set(x, y, 0);
        scene.add(f.g);
        return (pair) => {
          f.petal.color.set(pair.includes("P") ? PURPLE : WHITE);
          cards.forEach((c, i) => c.material.color.set(pair[i] === "P" ? PURPLE : WHITE));
        };
      },
      parents = [plant(-1.5, 1.9), plant(1.5, 1.9)],
      young = [-2.25, -0.75, 0.75, 2.25].map((x) => plant(x, -0.55)),
      tally = S.label("", [0, -2.35, 0], 1);
    S.label("Parent 1", [-1.5, 2.65, 0], 0.45);
    S.label("Parent 2", [1.5, 2.65, 0], 0.45);
    S.label("4 ways the cards can meet", [0, 0.3, 0], 0.75);
    camera.position.set(0, 0.1, 7.2);
    orbit.target.set(0, 0.1, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 11;
    let kind = [1, 1],
      grown = 40,
      seed = 7;
    const draw = () => {
      const [a, b] = kind.map((k) => KINDS[k]),
        rand = heatRand(seed);
      parents[0](a);
      parents[1](b);
      young.forEach((set, i) => set(a[i >> 1] + b[i & 1]));
      let white = 0;
      for (let n = 0; n < grown; n++)
        if (a[Math.floor(rand() * 2)] === "w" && b[Math.floor(rand() * 2)] === "w") white++;
      tally.userData.set(`Of ${grown} young: ${grown - white} purple, ${white} white`);
      const hidden = kind.filter((k) => k === 1).length;
      S.say(
        "Each pea plant holds two cards for flower colour and gives one, by chance, to each young plant. One purple card makes the flower purple; only two white cards make white. " +
          (hidden === 2
            ? "Both parents are purple, yet each hides a white card, so about 1 young in 4 is white."
            : hidden === 1
              ? "One parent here hides a white card behind a purple one."
              : "Neither parent here hides a card.") +
          " Gregor Mendel counted this in peas. Most features, in peas and people, come from many genes together, not one pair.",
      );
    };
    S.slider("Young grown", [4, 200, 40, 4], "", (v) => ((grown = v), draw()));
    S.buttons([
      ["Change parent 1", () => ((kind[0] = (kind[0] + 1) % 3), draw())],
      ["Change parent 2", () => ((kind[1] = (kind[1] + 1) % 3), draw())],
      ["Grow again", () => (seed++, draw())],
    ]);
  },
};

// empties a group that is drawn afresh at every change
function geneClear(group) {
  group.traverse((o) => o.geometry?.dispose());
  group.clear();
}

SIMS["bean-hill"] = {
  title: "The bean hill",
  run(S) {
    const { T, scene, camera, orbit } = S,
      pegs = geneCrowd(S, new T.SphereGeometry(0.5, 10, 8), 60),
      balls = geneCrowd(S, new T.SphereGeometry(0.5, 10, 8), 300),
      path = new T.Group(),
      pathMat = lifeMat(T, 0xffd21f),
      top = S.label("", [0, 3.6, 0], 0.8);
    scene.add(path, lifeMesh(T, new T.BoxGeometry(7, 0.12, 0.8), lifeMat(T, 0x8a6a4a), [0, -2.92, 0]));
    camera.position.set(0, 0.4, 9.4);
    orbit.target.set(0, 0.3, 0);
    orbit.minDistance = 5;
    orbit.maxDistance = 14;
    let rows = 6,
      count = 100,
      seed = 4;
    const draw = () => {
      const rand = heatRand(seed),
        dx = Math.min(0.8, 6.4 / (rows + 1)),
        dy = Math.min(dx * 0.7, 0.3),
        bins = Array(rows + 1).fill(0),
        pegList = [],
        ballList = [],
        way = [[0, 3.2, 0.3]];
      for (let r = 0; r < rows; r++)
        for (let k = 0; k <= r; k++) pegList.push([(k - r / 2) * dx, 3 - r * dy, 0, 0xcfd6e6, dx * 0.22]);
      for (let b = 0; b < count; b++) {
        let k = 0;
        for (let r = 0; r < rows; r++) {
          const right = rand() < 0.5;
          if (right) k++;
          // the last ball's way down is drawn, to show one run of left and right
          if (b === count - 1) way.push([(k - (r + 1) / 2) * dx, 3 - (r + 0.5) * dy, 0.3]);
        }
        bins[k]++;
      }
      const most = Math.max(...bins),
        room = 3 - rows * dy + 2.55,
        size = Math.min(dx / 4.2, room / Math.ceil(most / 4));
      bins.forEach((n, k) => {
        for (let i = 0; i < n; i++)
          ballList.push([
            (k - rows / 2) * dx + ((i % 4) - 1.5) * size,
            -2.86 + (Math.floor(i / 4) + 0.5) * size,
            0,
            0xc4503a,
            size,
          ]);
      });
      pegs.put(pegList);
      balls.put(ballList);
      geneClear(path);
      way.slice(1).forEach((p, i) => path.add(geneBar(T, way[i], p, 0.035, pathMat)));
      const mid = bins.filter((_, k) => Math.abs(k - rows / 2) <= 1).reduce((a, b) => a + b, 0);
      top.userData.set(`${count} beans, ${genePlural(rows, "row")} of pegs`);
      S.say(
        `Each bean hits ${genePlural(rows, "peg")} and goes left or right by chance each time (yellow: one bean's way down). ` +
          (rows < 3
            ? `With so few pegs there are only ${rows + 1} places to land: ${bins.join(", ")}.`
            : `${mid} of ${count} landed in the middle ${rows % 2 ? "two" : "three"} of the ${rows + 1} places, and only ${bins[0] + bins[rows]} at the two far ends.`) +
          " Thirty real beans make the same hump of lengths, because many small things each nudge a bean a little. The pegboard is a likeness, not how genes work.",
      );
    };
    S.slider("Rows of pegs", [1, 10, 6, 1], "", (v) => ((rows = v), draw()));
    S.slider("Beans dropped", [10, 300, 100, 10], "", (v) => ((count = v), draw()));
    S.buttons([["Drop again", () => (seed++, draw())]]);
  },
};

SIMS["handful-test"] = {
  title: "The handful that travels",
  run(S) {
    const { T, scene, camera, orbit } = S,
      KINDS = [0x9a2f25, 0xf2e2b0, 0x2e2a2a, 0x4caf50, 0xff7a3c, 0xb98a5e, 0xffd21f, 0x4a90d9],
      SPOTS = [
        [-1.3, -1.25],
        [1.3, -1.25],
        [-1.3, 1.45],
        [1.3, 1.45],
      ],
      seeds = geneCrowd(S, new T.SphereGeometry(0.5, 10, 8), 420),
      names = SPOTS.map(([x, z]) => S.label("", [x, 0.25, z - 1.2], 0.4)),
      bowls = SPOTS.map(([x, z]) =>
        lifeMesh(T, new T.CylinderGeometry(1.05, 0.9, 0.16, 36), lifeMat(T, 0xb9c2cf), [x, -0.1, z]),
      );
    scene.add(...bowls);
    camera.position.set(0, 6.9, 3.2);
    orbit.target.set(0, 0, 0.1);
    orbit.minDistance = 5;
    orbit.maxDistance = 13;
    let trips = 3,
      hand = 8,
      seed = 4;
    const draw = () => {
      const rand = heatRand(seed),
        list = [],
        counts = [];
      let bowl = KINDS.flatMap((_, k) => Array(5).fill(k));
      for (let s = 0; s <= trips; s++) {
        if (s) {
          // a handful taken with eyes shut; each traveller's children then fill a new bowl (5 for each)
          const pool = [...bowl],
            took = [];
          for (let i = 0; i < hand && pool.length; i++) took.push(pool.splice(Math.floor(rand() * pool.length), 1)[0]);
          bowl = took.sort((a, b) => a - b).flatMap((k) => Array(5).fill(k));
        }
        const [x, z] = SPOTS[s],
          size = Math.min(0.24, 1.5 / Math.sqrt(bowl.length));
        bowl.forEach((k, i) => {
          const r = 0.86 * Math.sqrt((i + 0.5) / bowl.length),
            a = i * 2.39996;
          list.push([x + Math.cos(a) * r, 0.05, z + Math.sin(a) * r, KINDS[k], size]);
        });
        counts.push(new Set(bowl).size);
      }
      seeds.put(list);
      SPOTS.forEach((_, s) => {
        bowls[s].visible = names[s].visible = s <= trips;
        if (s <= trips) names[s].userData.set(`${s ? "Stop " + s : "Home"}: ${genePlural(counts[s], "kind")}`);
      });
      S.say(
        (trips
          ? `A handful of ${hand} seeds, taken with eyes shut, travels on, and their children fill the next bowl. After ${genePlural(trips, "journey")}: ${genePlural(counts[trips], "kind")} of the 8. No new kind appears; some are only left behind.`
          : "The home bowl holds 8 kinds of seed, 5 of each. Slide to send a small handful on a journey.") +
          " Human DNA shows this pattern: most variety in Africa, a little less at each long step away. All people alive are close cousins. Real groups also mixed and moved back, which the model leaves out.",
      );
    };
    S.slider("Handful size", [4, 20, 8, 1], "", (v) => ((hand = v), draw()));
    S.slider("Journeys", [0, 3, 3, 1], "", (v) => ((trips = v), draw()));
    S.buttons([["New handfuls", () => (seed++, draw())]]);
  },
};

SIMS["guide-race"] = {
  title: "How long must the guide be?",
  run(S) {
    const { T, scene, camera, orbit } = S,
      COLS = 20,
      ROWS = 12,
      CELL = 32,
      TARGET = 87,
      board = geneBoard(S, [8, 4.8], [0, 0, 0], COLS * CELL),
      cas9 = lifeMesh(T, new T.SphereGeometry(0.5, 24, 16), lifeMat(T, 0x9fb7ff, 0.45), [0, 0, 0.25], [1, 0.8, 0.5]),
      guideName = S.label("", [0, 2.85, 0], 0.5),
      casName = S.label("Cas9", [0, 0, 0.6], 0.42);
    scene.add(cas9);
    camera.position.set(0, -1.2, 8);
    orbit.target.set(0, 0.2, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 12;
    let len = 2,
      seed = 21,
      strand = "";
    const deal = () => {
      const rand = heatRand(seed);
      strand = Array.from({ length: COLS * ROWS }, () => GENE_LETTERS[Math.floor(rand() * 4)]).join("");
    };
    const draw = () => {
      const { g, w, h } = board,
        guide = strand.slice(TARGET, TARGET + len),
        mark = Array(strand.length).fill(0);
      let places = 0;
      for (let p = 0; p + len <= strand.length; p++)
        if (strand.startsWith(guide, p)) {
          places++;
          for (let i = p; i < p + len; i++) if (mark[i] !== 2) mark[i] = p === TARGET ? 2 : 1;
        }
      g.clearRect(0, 0, w, h);
      [...strand].forEach((ch, i) => {
        g.globalAlpha = mark[i] ? 1 : 0.4;
        geneTile(
          g,
          ch,
          (i % COLS) * CELL,
          Math.floor(i / COLS) * CELL,
          CELL,
          mark[i] === 2 ? "#59e07a" : mark[i] ? "#ffffff" : null,
        );
      });
      g.globalAlpha = 1;
      board.done();
      const x = (((TARGET % COLS) + len / 2) / COLS - 0.5) * 8,
        y = (0.5 - (Math.floor(TARGET / COLS) + 0.5) / ROWS) * 4.8;
      cas9.position.set(x, y, 0.25);
      cas9.scale.x = 0.5 + len * 0.4;
      casName.position.set(x, y - 0.75, 0.6);
      guideName.userData.set(`Guide: ${guide}`);
      S.say(
        `Cas9 cuts wherever the letters of the guide match. This guide of ${genePlural(len, "letter")} matches ${genePlural(places, "place")} on a strand of 240 letters. ` +
          (places > 1
            ? `Only one (green) is the place we want. The other ${places - 1} (white) ${places > 2 ? "are" : "is"} off-target: Cas9 would cut there too.`
            : "Now only the place we want matches.") +
          " Human DNA has about 300 crore letters, so a real guide is about 20 letters long. Even then a tool sometimes cuts in a wrong place, so laboratories check.",
      );
    };
    deal();
    S.slider("Guide length", [1, 10, 2, 1], " letters", (v) => ((len = v), draw()));
    S.buttons([["New strand", () => (seed++, deal(), draw())]]);
  },
};

SIMS["take-away-a-dot"] = {
  title: "Take away a dot",
  run(S) {
    const { T, scene, camera, orbit } = S,
      N = 30,
      rand = heatRand(12),
      spread = heatRand(5),
      at = Array.from({ length: N }, () =>
        new T.Vector3(spread() - 0.5, spread() - 0.5, spread() - 0.5).multiplyScalar(4),
      ),
      deg = Array(N).fill(0),
      edges = [],
      // a newcomer joins a dot that already has many lines more often than one with few: this rule grows hubs
      busy = (n) => {
        const weight = deg.slice(0, n).map((d) => d ** 1.5 + 1);
        let u = rand() * weight.reduce((a, b) => a + b, 0);
        for (let i = 0; i < n; i++) if ((u -= weight[i]) < 0) return i;
        return n - 1;
      },
      join = (a, b) => {
        if (a === b || edges.some(([c, d]) => (c === a && d === b) || (c === b && d === a))) return;
        edges.push([a, b]);
        deg[a]++;
        deg[b]++;
      };
    for (let i = 1; i < N; i++) join(i, busy(i));
    for (let i = 0; i < 10; i++) join(Math.floor(rand() * N), busy(N));
    // spread the dots out: every pair pushes apart, every line pulls its two ends together
    const push = new T.Vector3();
    for (let step = 0; step < 220; step++) {
      const move = at.map(() => new T.Vector3());
      for (let a = 0; a < N; a++)
        for (let b = a + 1; b < N; b++) {
          push.copy(at[a]).sub(at[b]);
          const d = Math.max(0.2, push.length());
          push.multiplyScalar(0.6 / (d * d * d));
          move[a].add(push);
          move[b].sub(push);
        }
      for (const [a, b] of edges) {
        push.copy(at[b]).sub(at[a]).multiplyScalar(0.25);
        move[a].add(push);
        move[b].sub(push);
      }
      at.forEach((p, i) => p.add(move[i].clampLength(0, 0.3)).multiplyScalar(0.985));
    }
    const far = Math.max(...at.map((p) => p.length()));
    at.forEach((p) => p.multiplyScalar(3 / far));
    const hub = deg.indexOf(Math.max(...deg)),
      group = new T.Group(),
      inMat = lifeMat(T, 0x4fd1c5),
      outMat = lifeMat(T, 0xff9d3c),
      lineMat = lifeMat(T, 0xb8c4e0),
      hubName = S.label("biggest hub", [at[hub].x, at[hub].y + 0.55, at[hub].z], 0.42);
    scene.add(group);
    camera.position.set(0, 1, 7.6);
    orbit.target.set(0, 0, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 13;
    orbit.autoRotate = !S.calm;
    orbit.autoRotateSpeed = 1.2;
    let lost = 3,
      noHub = false,
      seed = 6;
    const draw = () => {
      const pick = heatRand(seed),
        order = at.map((_, i) => i).filter((i) => i !== hub),
        gone = new Set(noHub ? [hub] : []),
        team = Array(N).fill(-1);
      for (let i = 0; i < lost; i++) gone.add(order.splice(Math.floor(pick() * order.length), 1)[0]);
      // who is joined to whom: walk along the lines from each dot not yet given a team
      const sizes = [];
      for (let s = 0; s < N; s++) {
        if (gone.has(s) || team[s] >= 0) continue;
        const todo = [s];
        let n = 0;
        team[s] = sizes.length;
        while (todo.length) {
          const a = todo.pop();
          n++;
          for (const [c, d] of edges) {
            const b = c === a ? d : d === a ? c : -1;
            if (b >= 0 && !gone.has(b) && team[b] < 0) (team[b] = sizes.length), todo.push(b);
          }
        }
        sizes.push(n);
      }
      const best = sizes.indexOf(Math.max(...sizes)),
        left = N - gone.size;
      geneClear(group);
      at.forEach((p, i) => {
        if (!gone.has(i))
          group.add(
            lifeMesh(
              T,
              new T.SphereGeometry(0.11 + 0.06 * Math.sqrt(deg[i]), 14, 10),
              team[i] === best ? inMat : outMat,
              [p.x, p.y, p.z],
            ),
          );
      });
      for (const [a, b] of edges)
        if (!gone.has(a) && !gone.has(b)) group.add(geneBar(T, at[a].toArray(), at[b].toArray(), 0.018, lineMat));
      hubName.visible = !noHub;
      S.say(
        `${N} dots. The biggest hub has ${deg[hub]} lines; most dots have 1 or 2. ` +
          (gone.size
            ? `${noHub ? "The biggest hub" : ""}${noHub && lost ? " and " : ""}${lost ? genePlural(lost, "dot") + " picked by chance" : ""} ${gone.size > 1 ? "are" : "is"} gone. Of the ${left} dots left, ${sizes[best]} are still joined in one group (green)${left - sizes[best] ? ` and ${left - sizes[best]} are cut off (orange)` : ""}. `
            : "All are joined in one group (green). ") +
          "Chance mostly hits small dots, so little breaks. Losing a hub breaks a lot. Some networks in living cells look like this and some do not: this is one view.",
      );
    };
    S.slider("Dots lost by chance", [0, 10, 3, 1], "", (v) => ((lost = v), draw()));
    S.toggle("Take away the biggest hub", false, (on) => ((noHub = on), draw()));
    S.buttons([["New chance picks", () => (seed++, draw())]]);
  },
};

SIMS["backbone-bend"] = {
  title: "How many pieces make a bendy backbone?",
  run(S) {
    const { T, scene, camera, orbit } = S,
      LONG = 6,
      TILT = 20, // the most one joint tilts here, in degrees (made up for the model)
      chain = new T.Group(),
      boneMat = lifeMat(T, 0xf3ead2),
      padMat = lifeMat(T, 0x58b4f0),
      top = S.label("", [0, 2.5, 0], 0.75);
    scene.add(chain);
    camera.position.set(0, 0.3, 7.6);
    orbit.target.set(0, 0.2, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 13;
    let pieces = 4,
      bend = 1;
    const draw = () => {
      const each = Math.min(TILT, 270 / Math.max(1, pieces - 1)) * bend,
        turn = each * (pieces - 1),
        len = LONG / pieces,
        pts = [[0, 0]];
      for (let i = 0; i < pieces; i++) {
        const a = ((turn / 2 - each * i) * Math.PI) / 180,
          [x, y] = pts[i];
        pts.push([x + Math.cos(a) * len, y + Math.sin(a) * len]);
      }
      const xs = pts.map((p) => p[0]),
        ys = pts.map((p) => p[1]),
        cx = (Math.min(...xs) + Math.max(...xs)) / 2,
        cy = (Math.min(...ys) + Math.max(...ys)) / 2,
        spot = ([x, y], f, [u, v]) => [x + (u - x) * f - cx, y + (v - y) * f - cy, 0];
      geneClear(chain);
      for (let i = 0; i < pieces; i++) {
        chain.add(geneBar(T, spot(pts[i], 0.06, pts[i + 1]), spot(pts[i], 0.94, pts[i + 1]), 0.26, boneMat));
        if (i) chain.add(lifeMesh(T, new T.SphereGeometry(0.2, 14, 10), padMat, spot(pts[i], 0, pts[i])));
      }
      top.userData.set(`${genePlural(pieces, "piece")}, ${genePlural(pieces - 1, "joint")}`);
      S.say(
        (pieces === 1
          ? "One long piece has no joint, so the chain cannot bend at all."
          : `Each joint (blue pad) tilts only a little, but ${genePlural(pieces - 1, "small tilt")} add up: the two ends now point ${Math.round(turn)}° apart.`) +
          " The chain stays the same length: only the number of pieces changes. Your own backbone is a chain of 33 small bones, the vertebrae. (The tilt of a joint here is made up.)",
      );
    };
    S.slider("Pieces", [1, 24, 4, 1], "", (v) => ((pieces = v), draw()));
    S.slider("Bend", [0, 100, 100, 5], "%", (v) => ((bend = v / 100), draw()));
  },
};

SIMS["sleeping-grip"] = {
  title: "The sleeping grip",
  run(S) {
    const { T, scene, camera, orbit } = S,
      leg = new T.Group(),
      legMat = lifeMat(T, 0xe8b13a),
      cordMat = lifeMat(T, 0xe5383b),
      brown = lifeMat(T, 0x6b4a36),
      dark = lifeMat(T, 0x2a2326),
      names = ["ankle", "tendon", "toes"].map((t) => S.label(t, [0, 0, 0], 0.42)),
      branch = lifeMesh(T, new T.CylinderGeometry(0.36, 0.36, 4.4, 24), lifeMat(T, 0x7a5a3c), [0, 0, 0]);
    branch.rotation.x = Math.PI / 2;
    scene.add(branch, leg);
    camera.position.set(1.3, 1.8, 6.2);
    orbit.target.set(0, 1.35, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 12;
    S.slider("Squat", [0, 100, 70, 5], "%", (v) => {
      const s = v / 100,
        d = 2 - 1.15 * s,
        B = [0, 0.42],
        H = [0, 0.42 + d],
        A = [-Math.sqrt(1.1025 - (d / 2) ** 2), 0.42 + d / 2],
        mix = (o, c) => [o[0] + (c[0] - o[0]) * s, o[1] + (c[1] - o[1]) * s],
        P1 = mix([0.42, 0.46], [0.37, 0.2]),
        P2 = mix([0.85, 0.52], [0.33, -0.25]),
        body = [H[0] + 0.3, H[1] + 0.4];
      geneClear(leg);
      leg.add(
        geneBar(T, [...B, 0], [...A, 0], 0.08, legMat),
        geneBar(T, [...A, 0], [...H, 0], 0.11, legMat),
        lifeMesh(T, new T.SphereGeometry(0.14, 12, 10), legMat, [...A, 0]),
        lifeMesh(T, new T.SphereGeometry(1, 28, 20), brown, [...body, 0], [1, 0.66, 0.62]),
        lifeMesh(T, new T.SphereGeometry(0.36, 20, 14), dark, [body[0] + 0.95, body[1] + 0.5, 0]),
        lifeMesh(T, new T.BoxGeometry(0.9, 0.1, 0.5), dark, [body[0] - 1.25, body[1] - 0.05, 0]),
      );
      const beak = lifeMesh(T, new T.ConeGeometry(0.1, 0.36, 10), legMat, [body[0] + 1.42, body[1] + 0.46, 0]);
      beak.rotation.z = -Math.PI / 2;
      leg.add(beak);
      // three toes forward and one back, each of two small bones
      for (const [dir, z] of [
        [1, -0.2],
        [1, 0],
        [1, 0.2],
        [-1, 0],
      ]) {
        const fan = dir > 0 ? z * 0.6 : 0;
        leg.add(
          geneBar(T, [...B, z * 0.3], [P1[0] * dir, P1[1], z + fan * 0.5], 0.065, legMat),
          geneBar(T, [P1[0] * dir, P1[1], z + fan * 0.5], [P2[0] * dir, P2[1], z + fan], 0.055, legMat),
        );
      }
      // the tendon: a cord from the muscle on the shin, round the back of the ankle, down the leg and under the toes
      const cord = [
        [A[0] * 0.55 - 0.16, A[1] + (H[1] - A[1]) * 0.45, 0.14],
        [A[0] - 0.2, A[1], 0.14],
        [B[0] - 0.13, B[1] + 0.06, 0.14],
        [P1[0], P1[1] - 0.03, 0.14],
        [P2[0], P2[1], 0.14],
      ];
      cord.slice(1).forEach((p, i) => leg.add(geneBar(T, cord[i], p, 0.04, cordMat)));
      names[0].position.set(A[0] - 0.75, A[1] + 0.1, 0);
      names[1].position.set(A[0] / 2 - 0.9, (A[1] + B[1]) / 2 - 0.1, 0);
      names[2].position.set(1.3, -0.05, 0);
      S.say(
        (s < 0.3
          ? "The myna stands tall. Her ankle is nearly straight, the tendon (red cord) is slack and her toes are open."
          : s < 0.7
            ? "As she squats, her ankle bends. The tendon (red cord) runs round the back of the ankle, so the bend pulls the cord and her toes begin to close."
            : "She squats to sleep. The bent ankle pulls the tendon (red cord) tight and her toes close round the branch by themselves. Her own weight keeps them shut.") +
          " Tiny bumps under the tendon may also lock the toes; scientists argue about how much. Try it: bend your wrist back and feel your fingers curl.",
      );
    });
  },
};

SIMS["ant-road"] = {
  title: "The ant road: choosing with no leader",
  run(S) {
    const { T, scene, camera, orbit } = S,
      NEST = [-2.8, 0, 0],
      DROPS = [
        [2.4, 0, -1.5],
        [2.4, 0, 1.5],
      ],
      roads = DROPS.map((d, k) => {
        const turn = Math.atan2(d[2], d[0] - NEST[0]),
          ants = geneCrowd(S, new T.SphereGeometry(0.5, 10, 8).scale(1.9, 0.7, 0.8).rotateY(-turn), 30),
          scent = lifeMesh(T, new T.BoxGeometry(Math.hypot(d[0] - NEST[0], d[2]), 0.02, 1), lifeMat(T, 0xb06cf0, 0.7), [
            (d[0] + NEST[0]) / 2,
            0,
            d[2] / 2,
          ]),
          drop = lifeMesh(T, new T.SphereGeometry(0.42, 24, 12), lifeMat(T, 0xffffff, 0.85), d, [1, 0.25, 1]);
        scent.rotation.y = -turn;
        scene.add(scent, drop);
        return { ants, scent, drop, name: S.label("", [d[0] - 0.1, 0.3, d[2] + (k ? 0.75 : -0.75)], 0.4) };
      });
    scene.add(
      lifeMesh(T, new T.BoxGeometry(7.6, 0.1, 5.2), lifeMat(T, 0xeadfc6), [0, -0.08, 0]),
      lifeMesh(T, new T.CylinderGeometry(0.3, 0.3, 0.06, 20), lifeMat(T, 0x3a2a20), [NEST[0], 0, 0]),
    );
    S.label("nest", [NEST[0] + 0.1, 0.3, -0.6], 0.42);
    camera.position.set(0, 7.4, 4.4);
    orbit.target.set(0, 0, 0.2);
    orbit.minDistance = 5;
    orbit.maxDistance = 13;
    let minute = 12,
      sugar = [2, 8],
      seed = 3,
      out = [1, 1],
      clock = 0;
    const place = () =>
      roads.forEach(({ ants }, k) => {
        const d = DROPS[k],
          side = [-d[2], d[0] - NEST[0]].map((n) => (n / Math.hypot(d[2], d[0] - NEST[0])) * 0.09);
        ants.put(
          Array.from({ length: out[k] }, (_, i) => {
            const home = i % 2, // every second ant is walking home
              u = (((i + 0.5) / out[k] + (home ? -clock : clock) * 0.06) % 1) + 1,
              f = 0.06 + 0.86 * (u % 1),
              way = home ? -1 : 1;
            return [NEST[0] + (d[0] - NEST[0]) * f + side[0] * way, 0.07, d[2] * f + side[1] * way, 0x2a1c14, 0.15];
          }),
        );
      });
    const draw = () => {
      const rand = heatRand(seed),
        smell = [0, 0];
      out = [1, 1];
      for (let m = 1; m <= minute; m++) {
        // each ant leaving the nest follows the stronger scent more often; scent fades a little every minute
        const pull = smell.map((s) => (4 + s) ** 2),
          all = Math.min(26, Math.round(2 + smell[0] + smell[1])),
          first = Math.max(0, Math.min(all, Math.round((all * pull[0]) / (pull[0] + pull[1]) + (rand() - 0.5) * 2)));
        out = [first, all - first];
        out.forEach((n, k) => (smell[k] = smell[k] * 0.85 + n * sugar[k] * 0.04));
      }
      roads.forEach(({ scent, drop, name }, k) => {
        scent.scale.z = Math.min(0.5, 0.03 + smell[k] * 0.012);
        scent.visible = minute > 0;
        drop.material.color.setHSL(0.1, 0.9, 0.95 - sugar[k] * 0.045);
        name.userData.set(`drop ${k + 1}: ${out[k]} ${out[k] === 1 ? "ant" : "ants"}`);
      });
      place();
      const sweet = (k) => (sugar[k] < 4 ? "weak" : sugar[k] < 8 ? "medium" : "strong");
      S.say(
        (minute
          ? `Minute ${minute}: ${genePlural(out[0], "ant")} on the road to drop 1 (${sweet(0)} sugar) and ${out[1]} on the road to drop 2 (${sweet(1)} sugar).`
          : "One ant has found each sugar drop. Slide the minutes.") +
          " No ant tastes both drops or gives orders. Each ant only follows scent (purple), and an ant coming home from sweeter sugar lays more scent." +
          (sugar[0] === sugar[1] ? " With equal drops, chance decides." : "") +
          " (A made-up model: watch real ants to test it.)",
      );
    };
    S.slider("Minutes", [0, 30, 12, 1], "", (v) => ((minute = v), draw()));
    S.slider("Sugar in drop 1", [1, 10, 2, 1], "", (v) => ((sugar[0] = v), draw()));
    S.slider("Sugar in drop 2", [1, 10, 8, 1], "", (v) => ((sugar[1] = v), draw()));
    S.buttons([["New chances", () => (seed++, draw())]]);
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

const GENE_PIECES = [
  {
    name: "Mint: node",
    bud: [0, 0.95, 0.12],
    note: "This piece of mint stem has nodes, the places where leaves join. A bud sits at each node, so roots and new shoots grow.",
  },
  {
    name: "Mint: no node",
    note: "This piece of mint stem was cut between two nodes. With no bud, no cells are ready to make roots or shoots, and the piece slowly goes soft.",
  },
  {
    name: "Potato: eye",
    bud: [0.12, 0.62, 0.3],
    note: "A potato is a swollen underground stem, and each eye is a bud. The piece with an eye sends up a shoot and feeds her from the stored starch.",
  },
  {
    name: "Potato: no eye",
    note: "This piece of potato has plenty of stored food but no eye, so no bud. Nothing grows.",
  },
  {
    name: "Carrot top",
    bud: [0, 0.45, 0.1],
    note: "New leaves grow from the buds in the bit of stem at the crown. The orange part is a root with no buds, so no new carrot forms.",
  },
];
SIMS["which-piece-grows"] = {
  title: "Which piece grows?",
  run(S) {
    const { T, scene, camera, orbit } = S,
      piece = new T.Group(),
      green = lifeMat(T, 0x4caf50),
      rootMat = lifeMat(T, 0xfaf6e6),
      budMat = lifeMat(T, 0xd7ff3a, 1, { emissive: 0x99bb00 }),
      fill = lifeMat(T, 0x4f9fe0, 0.85, { side: T.DoubleSide }),
      budName = S.label("bud", [0, 0, 0], 0.42),
      top = S.label("", [0, 2.75, 0], 0.8);
    scene.add(
      piece,
      lifeMesh(T, new T.CylinderGeometry(1.25, 1.05, 1.7, 32, 1, false, Math.PI / 2, Math.PI), fill, [0, -0.55, 0]),
      lifeMesh(
        T,
        new T.CylinderGeometry(1.3, 1.1, 1.8, 32, 1, true),
        lifeMat(T, 0xdfeaf5, 0.16, { side: T.DoubleSide }),
        [0, -0.55, 0],
      ),
    );
    camera.position.set(0.8, 1.2, 7.4);
    orbit.target.set(0, 0.7, 0);
    orbit.minDistance = 4;
    orbit.maxDistance = 12;
    let which = 0,
      day = 14;
    const leaf = (x, y, z, size, turn) => {
      const l = lifeMesh(T, new T.SphereGeometry(0.3, 14, 10), green, [x, y, z], [size, size * 0.45, size * 0.12]);
      l.rotation.z = turn;
      return l;
    };
    const draw = () => {
      const p = GENE_PIECES[which],
        g = p.bud ? Math.max(0, Math.min(1, (day - 3) / 15)) : 0,
        roots = (x, y, n, long) => {
          for (let i = 0; i < n; i++) {
            const lean = (i - (n - 1) / 2) * 0.22;
            piece.add(
              geneBar(
                T,
                [x, y, 0.15],
                [x + lean * long * 1.6, y - long * (1 - Math.abs(lean) * 0.5), 0.15 + (i % 2) * 0.2],
                0.022,
                rootMat,
              ),
            );
          }
        };
      geneClear(piece);
      fill.color.set(which > 1 && which < 4 ? 0x7a5636 : 0x4f9fe0);
      if (which < 2) {
        const stem = lifeMat(T, 0x4caf50);
        if (!p.bud) stem.color.lerp(new T.Color(0x8a6a3a), day / 21);
        piece.add(geneBar(T, [0, -0.75, 0.1], [0, which ? 1.0 : 1.35, 0.1], 0.055, stem));
        if (p.bud) {
          for (const y of [-0.2, 0.95]) piece.add(lifeMesh(T, new T.SphereGeometry(0.085, 12, 10), stem, [0, y, 0.1]));
          piece.add(leaf(-0.32, 1.05, 0.1, 1, 0.5), leaf(0.32, 1.05, 0.1, 1, -0.5));
          for (const d of [-1, 1]) {
            piece.add(geneBar(T, [0, 0.95, 0.12], [d * 0.45 * g, 0.95 + 0.75 * g, 0.2], 0.035, green));
            if (g > 0.1) piece.add(leaf(d * (0.45 * g + 0.15), 0.95 + 0.8 * g, 0.2, g, d * -0.9));
          }
          if (g) roots(0, -0.2, 5, g * 0.9);
        }
      } else if (which < 4) {
        piece.add(lifeMesh(T, new T.SphereGeometry(0.75, 24, 16), lifeMat(T, 0xcfa56c), [0, 0.2, 0], [1, 0.62, 0.7]));
        if (p.bud) {
          piece.add(geneBar(T, p.bud, [0.12, 0.62 + 1.5 * g, 0.3], 0.05, lifeMat(T, 0x6f9a4a)));
          if (g > 0.1) piece.add(leaf(-0.2, 0.62 + 1.4 * g, 0.3, g, 0.6), leaf(0.44, 0.62 + 1.5 * g, 0.3, g, -0.6));
          if (g) roots(0, -0.15, 5, g * 0.8);
        }
      } else {
        piece.add(lifeMesh(T, new T.CylinderGeometry(0.5, 0.42, 0.4, 24), lifeMat(T, 0xf0802a), [0, 0.22, 0]));
        for (let i = 0; i < 5; i++) {
          const lean = (i - 2) * 0.3 * g;
          piece.add(geneBar(T, [0, 0.42, 0.05], [lean, 0.45 + 1.5 * g, 0.05], 0.03, green));
          if (g > 0.1) piece.add(leaf(lean, 0.5 + 1.5 * g, 0.05, g * 0.8, Math.PI / 2 - lean));
        }
        if (g) roots(0, 0.02, 3, g * 0.3);
      }
      budName.visible = !!p.bud;
      if (p.bud) {
        piece.add(lifeMesh(T, new T.SphereGeometry(0.09, 12, 10), budMat, p.bud));
        budName.position.set(p.bud[0] + 0.75, p.bud[1], p.bud[2]);
      }
      top.userData.set(`${p.name}, day ${day}`);
      S.say(
        `Day ${day}. ${p.note}` +
          (p.bud && day < 4 ? " For the first few days nothing shows." : "") +
          " Even with a bud, a real piece sometimes rots instead, so try several. (The days are rough.)",
      );
    };
    S.slider("Days", [0, 21, 14, 1], "", (v) => ((day = v), draw()));
    S.buttons(GENE_PIECES.map((p, i) => [p.name, () => ((which = i), draw())]));
  },
};

SIMS["batter-rising"] = {
  title: "Idli batter rising",
  run(S) {
    const { T, scene, camera, orbit } = S,
      R = 1.5,
      rand = heatRand(9),
      spots = Array.from({ length: 200 }, () => [Math.sqrt(rand()) * (R - 0.2), rand() * Math.PI * 2, rand(), rand()]),
      bubbles = geneCrowd(S, new T.SphereGeometry(0.5, 10, 8), 140),
      microbes = geneCrowd(S, new T.SphereGeometry(0.5, 8, 6), 60),
      batter = lifeMesh(T, new T.CylinderGeometry(R - 0.06, R - 0.06, 1, 40), lifeMat(T, 0xfff3d6, 0.5), [0, 0, 0]),
      mark = lifeMesh(T, new T.TorusGeometry(R + 0.02, 0.03, 8, 48), lifeMat(T, 0xe5383b), [0, -0.3, 0]),
      level = S.label("", [0, 2.35, 0], 0.8);
    mark.rotation.x = Math.PI / 2;
    scene.add(
      batter,
      mark,
      lifeMesh(
        T,
        new T.CylinderGeometry(R, R, 3.6, 40, 1, true, Math.PI / 2, Math.PI),
        lifeMat(T, 0xb9c2cf, 1, { side: T.DoubleSide, metalness: 0.5, roughness: 0.35 }),
        [0, 0, 0],
      ),
      lifeMesh(T, new T.CylinderGeometry(R, R, 0.08, 40), lifeMat(T, 0x9aa5b4), [0, -1.84, 0]),
    );
    S.label("evening level", [0, -0.3, R + 0.1], 0.36);
    camera.position.set(0, 1.6, 7.8);
    orbit.target.set(0, 0.1, 0);
    orbit.minDistance = 4.5;
    orbit.maxDistance = 13;
    let warm = 30,
      hours = 8;
    const draw = () => {
      // how fast the microbes work: slow in the cold, fastest when warm, none once the heat kills them (a rough sketch)
      const speed = warm > 50 ? 0 : warm > 35 ? (50 - warm) / 15 : 0.03 + 0.97 * (Math.max(0, warm - 4) / 31) ** 2,
        rise = Math.min(1, (speed * hours) / 10),
        high = 1.5 * (1 + 0.9 * rise),
        at = ([r, a, u], lift) => [Math.cos(a) * r, -1.8 + 0.08 + u * (high - 0.16) + lift, Math.sin(a) * r];
      batter.scale.y = high;
      batter.position.y = -1.8 + high / 2;
      bubbles.put(
        spots.slice(0, Math.round(rise * 140)).map((s) => [...at(s, 0), 0xffffff, 0.08 + 0.16 * s[3] * (0.4 + rise)]),
      );
      microbes.put(
        spots
          .slice(140, 140 + Math.round(12 + 48 * rise))
          .map((s) => [...at(s, 0), warm > 50 ? 0x8d8d8d : 0x3fae5a, 0.09]),
      );
      level.userData.set(
        rise < 0.05
          ? "hardly risen"
          : rise > 0.85
            ? "nearly double"
            : `risen by about ${Math.round((rise * 90) / 10) * 10}%`,
      );
      S.say(
        `${hours} hours at ${warm}°C. ` +
          (warm > 50
            ? "This is too hot: most of the microbes die (grey), so no gas is made and the batter stays flat."
            : warm < 12
              ? "In the cold the microbes are alive, but they eat and grow very slowly, so there is hardly any gas."
              : "The bacteria and yeasts living in the batter (green, drawn far too big) eat sugars from the rice and dal and give off gas. The sticky batter traps the bubbles and rises.") +
          " They work fastest at around 30 to 40 degrees. (The speeds are a rough sketch: your own batter is the real test.)",
      );
    };
    S.slider("Hours", [0, 12, 8, 1], " h", (v) => ((hours = v), draw()));
    S.slider("Warmth", [5, 60, 30, 1], "°C", (v) => ((warm = v), draw()));
  },
};
