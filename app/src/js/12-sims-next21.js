/* 3D scenes about DNA and RNA, carbon chemistry and parasites (lists: app/content/3d_sims/batch02.md, 05 and 07). Engine
   and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and life4Lift
   (12-sims-life4.js), n18View, n18Dots, n18Disc and n18Frame (12-sims-next18.js), elfChosen (12-sims-earthlife.js). Most
   scenes are drawn flat, facing the child, in a space 10 wide and 5 tall, which n18View puts in the top two thirds of the
   picture. */

// a shape put into the scene
const n21Put = (S, geo, color, at, extra) => {
  const mesh = simShape(S.T, geo, color, at, extra);
  S.scene.add(mesh);
  return mesh;
};
const n21Ball = (S, color, r, at) => n21Put(S, new S.T.SphereGeometry(r, 20, 14), color, at);
// a rod that can be laid again and again between two places in the flat picture: gives { rod, lay(ax, ay, bx, by, z) }
const n21Stick = (S, color, r) => {
  const rod = new S.T.Mesh(new S.T.CylinderGeometry(r, r, 1, 10), simMat(S.T, color, 0.6)),
    a = new S.T.Vector3(),
    b = new S.T.Vector3();
  S.scene.add(rod);
  return { rod, lay: (ax, ay, bx, by, z = -0.1) => simLay(S.T, rod, a.set(ax, ay, z), b.set(bx, by, z)) };
};
// round tokens with a letter on them, always facing the child: gives chip(letters, colour, size), a sprite in the scene
const n21Chips = (S) => {
  const mats = {};
  return (text, color, size) => {
    mats[text + color] ||= new S.T.SpriteMaterial({
      map: simSkin(S.T, 64, 64, (g) => {
        g.fillStyle = color;
        g.beginPath();
        g.arc(32, 32, 30, 0, 7);
        g.fill();
        g.fillStyle = "#10131f";
        g.font = `700 ${text.length > 1 ? 30 : 40}px sans-serif`;
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText(text, 32, 35);
      }),
      depthTest: false,
      transparent: true,
    });
    const sp = new S.T.Sprite(mats[text + color]);
    sp.scale.set(size, size, 1);
    S.scene.add(sp);
    return sp;
  };
};
// a round patch of colour of a given size at a place, behind the things drawn on it
const n21Patch = (S, color, opacity, r, [x, y]) => {
  const disc = n18Disc(S, color, opacity);
  disc.scale.setScalar(r);
  disc.position.set(x, y, -0.3);
  return disc;
};
// shows or hides a list of things
const n21Show = (things, on) => things.forEach((o) => (o.visible = on));

/* ---------- DNA and RNA ---------- */
// the colour of each base in these drawings (real bases have no colour), and who pairs with whom
const N21_BASE = { A: "#7ed99a", T: "#ff8fa3", U: "#ffb454", G: "#ffe066", C: "#6fd3ff" };
const N21_PAIR = { A: "T", T: "A", G: "C", C: "G" };

SIMS["helix-shadow"] = {
  title: "A coil and its shadow: how DNA's shape was found",
  run(S) {
    const { T, scene, camera } = S,
      light = new T.Vector3(3.8, 0, -2.2).normalize(), // the way the light travels
      mid = new T.Vector3(-0.9, 0.3, 0.3),
      sheet = simSheet(T, 4.2, 4.2, 256),
      loop = (r, tall, shift, turns, n) =>
        Array.from({ length: n + 1 }, (_, i) => {
          const a = (i / n) * Math.PI * 2 * turns + shift;
          return [r * Math.cos(a), tall * (i / n - 0.5), r * Math.sin(a)];
        }),
      SHAPES = [
        ["Coil", [loop(0.55, 2.8, 0, 3, 72), loop(0.55, 2.8, 2.4, 3, 72)]],
        [
          "Rod",
          [
            [
              [0, -1.4, 0],
              [0, 0, 0],
              [0, 1.4, 0],
            ],
          ],
        ],
        ["Ring", [loop(0.95, 0, 0, 1, 32)]],
      ],
      mat = simMat(T, 0xffb454, 0.5),
      groups = SHAPES.map(([, lines]) => {
        const g = new T.Group();
        lines.forEach((pts) => g.add(simTube(T, pts, 0.07, mat)));
        g.position.copy(mid);
        scene.add(g);
        return g;
      }),
      lampAt = mid.clone().addScaledVector(light, -2.7),
      q = new T.Quaternion(),
      p = new T.Vector3(),
      shapeTag = life4Name(S, "Coil", [mid.x, mid.y + 2.05, mid.z], 0.6),
      screenTag = life4Name(S, "X-ray picture", [0, 0, 0], 0.6);
    let turn = 0,
      shape = 0,
      xray = false,
      chips = [];
    sheet.mesh.position.copy(mid).addScaledVector(light, 4);
    sheet.mesh.lookAt(mid);
    scene.add(sheet.mesh);
    const across = new T.Vector3(1, 0, 0).applyQuaternion(sheet.mesh.quaternion);
    screenTag.position.copy(sheet.mesh.position).setY(mid.y + 2.6);
    n21Ball(S, 0xffe066, 0.3, lampAt.toArray());
    life4Name(S, "Lamp", [lampAt.x, lampAt.y + 0.7, lampAt.z], 0.5);
    simArrow(S, 0xffe066, 0.05).set(
      lampAt.x + light.x * 0.5,
      lampAt.y,
      lampAt.z + light.z * 0.5,
      light.x * 1.2,
      0,
      light.z * 1.2,
    );
    life4Name(S, "Light", [lampAt.x + light.x, lampAt.y - 0.55, lampAt.z + light.z], 0.5);
    camera.position.set(0, 0.8, 10.5);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 17;
    life4Lift(S);
    const draw = () => {
      const { g, W, H } = sheet,
        k = W / 4.2;
      q.setFromAxisAngle(across, (-turn * Math.PI) / 180);
      groups.forEach((gr, i) => {
        gr.visible = i === shape;
        gr.quaternion.copy(q);
      });
      g.globalAlpha = 1;
      g.fillStyle = xray ? "#0c0f1a" : "#f1ead8";
      g.fillRect(0, 0, W, H);
      if (xray) {
        // the pattern of Photo 51, drawn simply: smudges in an X, the fourth row missing, and a big smudge top and bottom
        const blot = (x, y, r, a) => {
          g.globalAlpha = a;
          g.beginPath();
          g.ellipse(W / 2 + x, H / 2 + y, r * 1.6, r, 0, 0, 7);
          g.fill();
        };
        g.fillStyle = "#e9edf7";
        for (const n of [1, 2, 3, 5])
          for (const sx of [-1, 1]) for (const sy of [-1, 1]) blot(sx * n * 11, sy * n * 17, 7, 0.85 - n * 0.08);
        for (const sy of [-1, 1]) blot(0, sy * 108, 13, 0.9);
      } else {
        g.strokeStyle = "#1b2030";
        g.lineWidth = 9;
        g.lineCap = g.lineJoin = "round";
        for (const pts of SHAPES[shape][1]) {
          g.beginPath();
          pts.forEach(([x, y, z], j) => {
            p.set(x, y, z).applyQuaternion(q);
            g[j ? "lineTo" : "moveTo"](W / 2 + p.dot(across) * k, H / 2 - p.y * k);
          });
          g.stroke();
        }
      }
      sheet.done();
      shapeTag.userData.set(SHAPES[shape][0]);
      screenTag.userData.set(xray ? "X-ray picture" : "Shadow");
      elfChosen(chips, shape);
      S.say(
        xray
          ? "A simple drawing of the X-ray picture Rosalind Franklin and Raymond Gosling took in 1952. An X-ray pattern is not a shadow, but its X also says: a helix."
          : shape === 1
            ? "A rod's shadow is a line, and end on a dot. No X shapes anywhere."
            : shape === 2
              ? "A ring's shadow is a line, and face on a circle. No X shapes: only the coil makes them."
              : turn < 25
                ? "Side on, the coil's shadow is a zigzag of X shapes. Turn the coil: when does the shadow become a ring?"
                : turn < 70
                  ? "The zigzag is squashing. A shadow changes as a shape turns, so one shadow alone can fool you."
                  : "End on, the coil's shadow is a ring, just like a ring's. Only the side view shows the X shapes.",
      );
    };
    S.slider("Turn", [0, 90, 0, 5], "°", (v) => ((turn = v), draw()));
    chips = S.buttons(SHAPES.map(([name], i) => [name, () => ((shape = i), draw())]));
    S.toggle("X-ray", false, (on) => ((xray = on), draw()));
  },
};

SIMS["gene-to-rna"] = {
  title: "Copy one gene into RNA",
  run(S) {
    const { T } = S,
      chip = n21Chips(S),
      TOP = "CTATGGCATCAG", // the gene is letters 2 to 7
      xOf = (i) => -4.55 + i * 0.4,
      top = [...TOP].map((c) => chip(c, N21_BASE[c], 0.36)),
      low = [...TOP].map((c) => chip(N21_PAIR[c], N21_BASE[N21_PAIR[c]], 0.36)),
      rna = [...TOP.slice(2, 8)].map((c) => chip(c === "T" ? "U" : c, N21_BASE[c === "T" ? "U" : c], 0.36)),
      copier = n21Patch(S, 0xffffff, 0.3, 0.55, [0, 0.6]),
      copierTag = life4Name(S, "Copier", [0, 1.75, 0], 0.55),
      rnaTag = life4Name(S, "RNA copy", [0, 0, 0], 0.55);
    let t = 0.4,
      on = true;
    n21Patch(S, 0xb388eb, 0.22, 2.35, [-2.35, 0.05]);
    n21Put(S, new T.TorusGeometry(2.35, 0.05, 8, 64, Math.PI * 2 - 0.24), 0xb388eb, [-2.35, 0.05, -0.3]).rotation.z =
      -0.3;
    n21Patch(S, 0x8a7bd8, 0.5, 0.95, [3, -0.5]);
    n21Patch(S, 0x8a7bd8, 0.5, 0.6, [3, -1.35]);
    life4Name(S, "Nucleus", [-2.35, -1.5, 0], 0.6);
    life4Name(S, "DNA", [-0.75, 1.05, 0], 0.55);
    life4Name(S, "Door", [0.3, -0.4, 0], 0.55);
    life4Name(S, "Ribosome", [3, 0.8, 0], 0.55);
    life4Name(S, "Inside a cell", [2.9, 2.4, 0], 0.55);
    n18View(S);
    const draw = () => {
      const k = on ? t : 0,
        open = simEase(k, 0, 0.15) * (1 - simEase(k, 0.62, 0.75)),
        built = Math.floor(simSpan(k, 0.15, 0.55) * 6 + 0.001),
        drop = simEase(k, 0.58, 0.72),
        leave = simEase(k, 0.72, 1),
        y = simMix(0.55, -0.91, drop),
        dx = leave * (3 - xOf(4.5));
      top.forEach((c, i) => c.position.set(xOf(i), 0.55 + (i > 1 && i < 8 ? 0.62 * open : 0), 0));
      low.forEach((c, i) => c.position.set(xOf(i), 0.15, 0));
      rna.forEach((c, i) => {
        c.visible = i < built;
        c.position.set(xOf(i + 2) + dx, y, 0.2);
      });
      copier.visible = copierTag.visible = k > 0.15 && k < 0.58;
      copier.position.x = copierTag.position.x = xOf(Math.min(built, 5) + 2);
      rnaTag.visible = built > 0;
      rnaTag.position.set(xOf(4.5) + dx, (y > 0.3 ? 0.15 : y) - 0.55, 0);
      S.say(
        !on
          ? "This gene is switched off, so no copy is made. Every cell keeps most of her genes off most of the time."
          : k < 0.15
            ? "The DNA opens at one gene. A real gene has thousands of letters; this drawing shows six."
            : k < 0.58
              ? "A copier made of proteins builds RNA letter by letter along one strand: C pairs with G, and RNA uses U where DNA has T."
              : k < 0.98
                ? "The RNA copy leaves by a door in the nucleus. The DNA closes again and stays safe inside."
                : "The copy reaches a ribosome, who will read the recipe. Bacteria have no nucleus: their ribosomes start reading at once.",
      );
    };
    S.slider("Time", [0, 1, t, 0.01], "", (v) => ((t = v), draw()));
    S.toggle("Gene on", true, (v) => ((on = v), draw()));
  },
};

// the pieces (amino acids) that the three-letter words of the next scene stand for, each with a colour for the drawing
const N21_WORDS = {
  AUG: ["Met", 0xff8fa3],
  GCA: ["Ala", 0x7ed99a],
  AAG: ["Lys", 0x6fd3ff],
  UCU: ["Ser", 0xffe066],
  UGG: ["Trp", 0xb388eb],
  CAA: ["Gln", 0xffb454],
  AGU: ["Ser", 0xffe066],
  CUG: ["Leu", 0x4fb0c6],
  GGC: ["Gly", 0xffffff],
  AAA: ["Lys", 0x6fd3ff],
  GUC: ["Val", 0xe8663d],
  UGA: ["Stop", 0],
};
SIMS["three-letter-words"] = {
  title: "The ribosome reads three letters at a time",
  run(S) {
    const chip = n21Chips(S),
      RNA = "AUGGCAAAGUCUGA",
      letters = [...RNA].map((c) => chip(c, N21_BASE[c], 0.46)),
      big = n21Patch(S, 0x8a7bd8, 0.45, 1.15, [0, -0.35]),
      small = n21Patch(S, 0x8a7bd8, 0.6, 0.8, [0, -1.35]),
      beads = [0, 1, 2, 3].map(() => n21Ball(S, 0xffffff, 0.3, [0, 0, 0])),
      links = [0, 1, 2].map(() => n21Stick(S, 0xcfd6e4, 0.06)),
      carrier = n21Stick(S, 0x7ed99a, 0.09),
      names = beads.map(() => life4Name(S, "Met", [0, 0, 0], 0.55)),
      riboTag = life4Name(S, "Ribosome", [0, -2.4, 0], 0.55),
      carrierTag = life4Name(S, "Carrier", [0, -0.05, 0], 0.5);
    let start = 0,
      read = 2;
    life4Name(S, "RNA", [-4.45, -1.6, 0], 0.55);
    life4Name(S, "Protein chain", [0, 2.5, 0], 0.6);
    n18View(S);
    const draw = () => {
      const xOf = (i) => -4.3 + i * 0.58 + 0.16 * Math.floor((i - start) / 3),
        words = [0, 1, 2, 3].map((j) => RNA.slice(start + j * 3, start + j * 3 + 3)),
        stop = words.findIndex((w) => N21_WORDS[w][0] === "Stop"),
        stopped = stop >= 0 && stop < read,
        n = stopped ? stop : read,
        at = Math.max(0, stopped ? stop : read - 1),
        cx = xOf(start + at * 3 + 1);
      letters.forEach((c, i) => c.position.set(xOf(i), -0.95, 0));
      big.position.x = small.position.x = riboTag.position.x = cx;
      beads.forEach((b, j) => {
        const back = n - 1 - j;
        b.visible = names[j].visible = j < n;
        b.position.set(cx - 0.85 * back, stopped || back ? 1.3 : 0.45, 0);
        b.material.color.set(N21_WORDS[words[j]][1]);
        names[j].position.set(b.position.x, b.position.y + 0.55, 0);
        names[j].userData.set(N21_WORDS[words[j]][0]);
      });
      links.forEach((l, j) => {
        l.rod.visible = j + 1 < n;
        l.lay(beads[j].position.x, beads[j].position.y, beads[j + 1].position.x, beads[j + 1].position.y);
      });
      carrier.rod.visible = carrierTag.visible = read > 0 && !stopped;
      carrier.lay(cx, -0.6, cx, 0.2);
      carrierTag.position.x = cx + 0.95;
      const late = start
        ? `Starting ${start === 1 ? "one letter" : "two letters"} late, every word is new, so the chain is new. `
        : "";
      S.say(
        read === 0
          ? "Three RNA letters make one word, and each word means one piece of a protein. Har Gobind Khorana helped work out all 64 words. Slide Read."
          : stopped
            ? `${late}UGA means stop: no piece comes, and the chain is let go.`
            : late
              ? `${late}Now ${words[at]} brings ${N21_WORDS[words[at]][0]}.`
              : [
                  `The ribosome reads ${words[at]}. A carrier brings the piece that word means, ${N21_WORDS[words[at]][0]}.`,
                  "Helper proteins loaded each carrier with the right piece beforehand. They keep the code: nothing in the letters themselves does.",
                  "The chain is drawn straight. A real chain folds up into a shape as it grows.",
                  "Four words, four pieces. Venki Ramakrishnan, born in Chidambaram, helped show how the ribosome is built.",
                ][at],
      );
    };
    S.slider("Start at", [1, 3, 1, 1], "", (v) => ((start = v - 1), draw()));
    S.slider("Read", [0, 4, read, 1], " words", (v) => ((read = v), draw()));
  },
};

SIMS["two-metres-speck"] = {
  title: "Two metres of DNA in a speck",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(21),
      STAGES = [
        [
          "1. A cell",
          "50 in a row: 1 mm",
          "A cell of your body, far too small to see. Her nucleus is the round part inside. Each step of this zoom is drawn far bigger than the step before.",
        ],
        [
          "2. Her nucleus",
          "150 in a row: 1 mm",
          "The nucleus holds 46 threads of DNA, 2 metres in all. If the nucleus were a cricket ball, the thread would be about 14 km long.",
        ],
        [
          "3. A chromosome",
          "200 in a row: 1 mm",
          "One thread, wound up tight: a chromosome. She looks like this only when the cell is about to divide. At other times the thread lies looser.",
        ],
        [
          "4. Spools",
          "100,000 in 1 mm",
          "The thread is wound round tiny protein spools, then coiled again and again. That is how 2 metres fits without tangling.",
        ],
        [
          "5. The helix",
          "500,000 in 1 mm",
          "The thread herself: a twisted ladder, the double helix. One human cell holds about 600 crore rungs. Real atoms have no colours.",
        ],
      ],
      groups = STAGES.map(() => {
        const g = new T.Group();
        scene.add(g);
        return g;
      }),
      patch = (i, color, opacity, r, at) => groups[i].add(n21Patch(S, color, opacity, r, at)),
      ring = (i, r, [x, y]) =>
        groups[i].add(
          simAt(
            new T.Mesh(new T.RingGeometry(r, r + 0.07, 40), new T.MeshBasicMaterial({ color: 0xffe066 })),
            x,
            y,
            0.3,
          ),
        ),
      yellow = simMat(T, 0xffe066, 0.5),
      tags = [
        [life4Name(S, "Cell", [-1.3, -1.1, 0], 0.55), life4Name(S, "Nucleus", [0.5, 1.45, 0], 0.55)],
        [life4Name(S, "46 DNA threads", [0, -2.35, 0], 0.55)],
        [life4Name(S, "Chromosome", [-2.1, 0.9, 0], 0.55), life4Name(S, "Wound-up DNA", [0, -2.2, 0], 0.55)],
        [life4Name(S, "Spool", [-3.2, 0.75, 0], 0.55), life4Name(S, "DNA thread", [0.8, 1.45, 0], 0.55)],
        [life4Name(S, "Rail", [-3.6, 1.35, 0], 0.55), life4Name(S, "Rung: 2 bases", [0, -1.3, 0], 0.55)],
      ],
      title = S.label("", [-2.8, 2.45, 0], 0.8),
      size = life4Name(S, "150 in a row: 1 mm", [2.7, 2.45, 0], 0.55),
      next = life4Name(S, "Next zoom", [0, 0, 0], 0.5),
      // where the next zoom goes in: the place, how wide, and where its name sits
      NEXT = [
        [0.5, 0.35, 0.72, 2.1, 0.2],
        [0.3, 0.3, 0.4, 1.9, 0.15],
        [0.38, 1.0, 0.42, 2, 0.85],
        [-2.4, -0.1, 0.4, -2.4, -1.05],
      ];
    // a cell and her nucleus
    patch(0, 0x4fb0c6, 0.35, 2, [0, 0]);
    patch(0, 0xb388eb, 0.85, 0.6, [0.5, 0.35]);
    for (let i = 0; i < 7; i++) patch(0, 0xffb454, 0.7, 0.14, [-1.3 + rnd() * 2.4, -1.3 + rnd() * 2.2]);
    // the nucleus and her 46 threads
    patch(1, 0xb388eb, 0.3, 2, [0, 0]);
    for (let i = 0; i < 46; i++) {
      const a = rnd() * 6.28,
        r = Math.sqrt(rnd()) * 1.7,
        b = rnd() * 3.14,
        [x, y] = [r * Math.cos(a), r * Math.sin(a)];
      groups[1].add(
        simRod(
          T,
          [x - 0.17 * Math.cos(b), y - 0.17 * Math.sin(b), 0],
          [x + 0.17 * Math.cos(b), y + 0.17 * Math.sin(b), 0],
          0.045,
          yellow,
        ),
      );
    }
    // one chromosome
    for (const lean of [-0.33, 0.33]) {
      const arm = new T.Mesh(new T.CapsuleGeometry(0.27, 2.7, 6, 14), yellow);
      arm.rotation.z = lean;
      groups[2].add(arm);
    }
    // the thread on her spools
    const thread = [[-4.6, 0, 0]];
    for (let i = 0; i < 5; i++) {
      const [sx, sy] = [-3.2 + i * 1.6, i % 2 ? 0.35 : -0.35];
      groups[3].add(simShape(T, new T.SphereGeometry(0.42, 20, 14), 0xb388eb, [sx, sy, 0]));
      for (let j = 0; j <= 10; j++)
        thread.push([sx - 0.5 * Math.cos(j * 1.05), sy + 0.5 * Math.sin(j * 1.05), 0.03 * (j - 5)]);
    }
    thread.push([4.6, 0, 0]);
    groups[3].add(simTube(T, thread, 0.05, yellow, 300));
    // the double helix
    for (const shift of [0, Math.PI])
      groups[4].add(
        simTube(
          T,
          Array.from({ length: 41 }, (_, i) => {
            const x = -4 + i * 0.2;
            return [x, 0.8 * Math.sin(x * 1.5 + shift), 0.8 * Math.cos(x * 1.5 + shift)];
          }),
          0.08,
          yellow,
          160,
        ),
      );
    for (let i = 0; i < 19; i++) {
      const x = -3.8 + i * 0.42,
        [y, z] = [0.8 * Math.sin(x * 1.5), 0.8 * Math.cos(x * 1.5)],
        pair = ["AT", "GC", "TA", "CG"][i % 4];
      groups[4].add(
        simRod(T, [x, y, z], [x, 0, 0], 0.055, simMat(T, N21_BASE[pair[0]], 0.5)),
        simRod(T, [x, 0, 0], [x, -y, -z], 0.055, simMat(T, N21_BASE[pair[1]], 0.5)),
      );
    }
    NEXT.forEach(([x, y, r], i) => ring(i, r, [x, y]));
    n18View(S);
    S.slider("Zoom in", [1, 5, 1, 1], "", (v) => {
      const i = v - 1;
      groups.forEach((g, j) => (g.visible = j === i));
      tags.forEach((list, j) => n21Show(list, j === i));
      title.userData.set(STAGES[i][0]);
      size.userData.set(STAGES[i][1]);
      next.visible = i < 4;
      if (i < 4) next.position.set(NEXT[i][3], NEXT[i][4], 0);
      S.say(STAGES[i][2]);
    });
  },
};

/* ---------- carbon ---------- */
// how far apart two directions are, going the short way round
const n21Apart = (a, b) => {
  const d = Math.abs(a - b) % (Math.PI * 2);
  return Math.min(d, Math.PI * 2 - d);
};
SIMS["five-carbons"] = {
  title: "Five carbons: how many skeletons?",
  run(S) {
    const chip = n21Chips(S),
      cs = [1, 2, 3, 4, 5].map((n) => chip("C" + n, "#aeb6c6", 0.78)),
      hs = Array.from({ length: 12 }, () => chip("H", "#ffffff", 0.4)),
      bonds = [0, 1, 2, 3].map(() => n21Stick(S, 0xcfd6e4, 0.07)),
      title = S.label("", [-2.8, 2.45, 0], 0.8),
      boilTag = life4Name(S, "Boils at 36 °C", [2.9, 2.45, 0], 0.6),
      KINDS = {
        5: ["A straight row", 36, "a straight row (a bent row is still a row)"],
        4: ["A row with a branch", 28, "a row of four with one branch"],
        3: ["A cross", 10, "a cross, with one carbon holding the other four"],
      };
    let j4 = 2,
      j5 = 4;
    life4Name(S, "C carbon, H hydrogen", [-2.6, -2.35, 0], 0.5);
    life4Name(S, "Drawn flat", [3.7, -2.35, 0], 0.5);
    n18View(S);
    const draw = () => {
      // carbon 2 holds 1, carbon 3 holds 2, and the child chooses who 4 and 5 hold
      const par = [-1, 0, 1, j4 - 1, j5 - 1],
        nb = par.map(() => []),
        at = [];
      par.forEach((p, i) => p >= 0 && (nb[p].push(i), nb[i].push(p)));
      // the longest row of carbons: walk to the carbon farthest from carbon 1, then to the one farthest from that
      const walk = (from) => {
        const prev = { [from]: -1 },
          order = [from],
          path = [];
        for (const n of order) for (const m of nb[n]) if (!(m in prev)) (prev[m] = n), order.push(m);
        for (let n = order[order.length - 1]; n >= 0; n = prev[n]) path.push(n);
        return path;
      };
      const row = walk(walk(0)[0]),
        [name, boils, words] = KINDS[row.length];
      row.forEach((n, k) => (at[n] = [(k - (row.length - 1) / 2) * 1.45, k % 2 ? -0.15 : -0.7]));
      par
        .map((_, n) => n)
        .filter((n) => !at[n])
        .forEach((n, k) => (at[n] = [at[nb[n][0]][0], at[nb[n][0]][1] + (k ? -1.4 : 1.4)]));
      cs.forEach((c, n) => c.position.set(at[n][0], at[n][1], 0));
      bonds.forEach((b, i) => b.lay(...at[i + 1], ...at[par[i + 1]]));
      // each carbon has four joins: the ones no carbon uses hold a hydrogen, in the emptiest direction left
      let h = 0;
      at.forEach(([x, y], n) => {
        const used = nb[n].map((m) => Math.atan2(at[m][1] - y, at[m][0] - x));
        for (let free = 4 - nb[n].length; free > 0; free--) {
          let best = 0,
            room = -1;
          for (let c = 0; c < 12; c++) {
            const a = (c * Math.PI) / 6,
              r = Math.min(...used.map((u) => n21Apart(u, a)));
            if (r > room + 0.01) (room = r), (best = a);
          }
          used.push(best);
          hs[h++].position.set(x + 0.58 * Math.cos(best), y + 0.58 * Math.sin(best), 0);
        }
      });
      title.userData.set(name);
      boilTag.userData.set(`Boils at ${boils} °C`);
      S.say(
        `C4 holds C${j4} and C5 holds C${j5}: ${words}. The same 5 carbons and 12 hydrogens make three skeletons, and three different liquids.`,
      );
    };
    S.slider("C4 holds C", [1, 3, j4, 1], "", (v) => ((j4 = v), draw()));
    S.slider("C5 holds C", [1, 4, j5, 1], "", (v) => ((j5 = v), draw()));
  },
};

SIMS["rings-join"] = {
  title: "Glucose rings join: starch and cotton",
  run(S) {
    const { T, scene } = S,
      grey = simMat(T, 0xaeb6c6, 0.5),
      rings = Array.from({ length: 8 }, () => {
        const g = new T.Group();
        g.add(
          new T.Mesh(new T.TorusGeometry(0.4, 0.07, 8, 6), grey),
          simShape(T, new T.SphereGeometry(0.13, 14, 10), 0xff4338, [0.2, 0.346, 0]),
        );
        scene.add(g);
        return g;
      }),
      joins = Array.from({ length: 7 }, () => n21Stick(S, 0xff4338, 0.06)),
      drops = n18Dots(S, 0x6fd3ff, 0.15, 8),
      kindTag = life4Name(S, "Cellulose: straight", [3.1, 2.4, 0], 0.48),
      ringTag = life4Name(S, "Glucose ring", [0, 0, 0], 0.55),
      joinTag = life4Name(S, "Join", [0, 0, 0], 0.55),
      waterTag = life4Name(S, "Water let go: 3", [1.2, -2.1, 0], 0.55);
    let n = 4,
      starch = true,
      chips = [];
    life4Name(S, "Red: oxygen", [3.8, -2.1, 0], 0.5);
    n18View(S);
    const draw = () => {
      // starch winds inwards in a curl, each ring one step further round; cellulose lies in a straight row
      let turn = (150 * Math.PI) / 180;
      const at = rings.map((_, i) => {
        const r = 1.6 - 0.09 * i,
          spot = starch
            ? [-0.6 + r * Math.cos(turn), 0.15 + r * Math.sin(turn), turn - Math.PI / 2]
            : [-4 + i * 1.14, 0.35, 0];
        turn -= 1.05 / r;
        return spot;
      });
      rings.forEach((g, i) => {
        g.visible = i < n;
        g.position.set(at[i][0], at[i][1], 0);
        g.rotation.set(!starch && i % 2 ? Math.PI : 0, 0, at[i][2]);
      });
      joins.forEach((j, i) => {
        const [ax, ay] = at[i],
          [bx, by] = at[i + 1],
          d = Math.hypot(bx - ax, by - ay) / 0.4;
        j.rod.visible = i + 1 < n;
        j.lay(ax + (bx - ax) / d, ay + (by - ay) / d, bx - (bx - ax) / d, by - (by - ay) / d);
      });
      drops.put(Array.from({ length: n - 1 }, (_, i) => [-4.3 + i * 0.42, -2.1, 0]));
      kindTag.userData.set(starch ? "Starch: curls" : "Cellulose: straight");
      ringTag.position.set(-3.6, starch ? 1.65 : 1.2, 0);
      joinTag.visible = n > 1;
      joinTag.position.set(starch ? -0.6 : -3.43, starch ? 0.15 : -0.5, 0);
      waterTag.userData.set(`Water let go: ${n - 1}`);
      elfChosen(chips, starch ? 0 : 1);
      S.say(
        `${n} ${n > 1 ? "rings" : "ring"}, ${n - 1} ${n === 2 ? "join" : "joins"}: each join lets go of one water. ${
          starch
            ? "In starch every ring faces the same way, so the chain curls: rice, potato, atta."
            : "In cellulose every second ring is flipped, so the chain runs straight: cotton, paper, wood."
        }${n === 8 ? " Real chains have thousands of rings." : ""}`,
      );
    };
    S.slider("Rings", [1, 8, n, 1], "", (v) => ((n = v), draw()));
    chips = S.buttons([
      ["Starch", () => ((starch = true), draw())],
      ["Cellulose", () => ((starch = false), draw())],
    ]);
    draw();
  },
};

SIMS["acid-meets-alcohol"] = {
  title: "Families: an acid and an alcohol make an ester",
  run(S) {
    const chip = n21Chips(S),
      LOOK = { C: ["#aeb6c6", 0.62], O: ["#ff7a6b", 0.58], H: ["#ffffff", 0.4] },
      // each atom: letter, where the atom starts, and "a" (alcohol), "b" (acid) or where an atom that leaves ends up
      ATOMS = [
        ["C", -3.4, 0, "a"],
        ["C", -2.4, 0, "a"],
        ["O", -1.5, 0, "a"],
        ["H", -0.9, 0, [-0.3, 1.6]],
        ["H", -3.4, 0.6, "a"],
        ["H", -3.4, -0.6, "a"],
        ["H", -4, 0, "a"],
        ["H", -2.4, 0.6, "a"],
        ["H", -2.4, -0.6, "a"],
        ["C", 2.9, 0, "b"],
        ["C", 1.9, 0, "b"],
        ["O", 1.9, 1, "b"],
        ["O", 1, 0, [-0.8, 1.9]],
        ["H", 0.4, 0, [-1.3, 1.6]],
        ["H", 2.9, 0.6, "b"],
        ["H", 2.9, -0.6, "b"],
        ["H", 3.5, 0, "b"],
      ],
      // each join: the two atoms, when the join is there ("old" before joining, "new" after), and a shift for a double join
      BONDS = [
        [0, 1],
        [1, 2],
        [2, 3, "old"],
        [0, 4],
        [0, 5],
        [0, 6],
        [1, 7],
        [1, 8],
        [9, 10],
        [10, 11, "", -0.08],
        [10, 11, "", 0.08],
        [10, 12, "old"],
        [12, 13],
        [9, 14],
        [9, 15],
        [9, 16],
        [2, 10, "new"],
        [3, 12, "new"],
      ],
      atoms = ATOMS.map(([s]) => chip(s, ...LOOK[s])),
      sticks = BONDS.map(() => n21Stick(S, 0xcfd6e4, 0.06)),
      before = [n21Patch(S, 0x6fd3ff, 0.3, 0.75, [0, 0]), n21Patch(S, 0xffe066, 0.3, 1.1, [0, 0])],
      after = [n21Patch(S, 0x7ed99a, 0.3, 1, [0, 0]), n21Patch(S, 0x6fd3ff, 0.3, 0.8, [0, 0])],
      beforeTags = ["Alcohol", "-OH group", "Acid", "-COOH group"].map((w) => life4Name(S, w, [0, 0, 0], 0.55)),
      afterTags = [
        life4Name(S, "Ester", [1.9, 1.55, 0], 0.6),
        life4Name(S, "Ester link", [0.5, -0.9, 0], 0.55),
        life4Name(S, "Water", [-0.8, 2.5, 0], 0.55),
      ];
    n18View(S);
    S.slider("Join", [0, 1, 0, 0.02], "", (k) => {
      const at = ATOMS.map(([, x, y, part]) =>
          part === "a" ? [x + 1.5 * k, y] : part === "b" ? [x - k, y] : [simMix(x, part[0], k), simMix(y, part[1], k)],
        ),
        joined = k >= 0.5;
      atoms.forEach((a, i) => a.position.set(at[i][0], at[i][1], 0));
      sticks.forEach((s, i) => {
        const [a, b, when, shift = 0] = BONDS[i];
        s.rod.visible = !when || (when === "new") === joined;
        s.lay(at[a][0] + shift, at[a][1], at[b][0] + shift, at[b][1]);
      });
      before[0].position.set((at[2][0] + at[3][0]) / 2, (at[2][1] + at[3][1]) / 2, -0.3);
      before[1].position.set(at[10][0] - 0.25, 0.3, -0.3);
      after[0].position.set(at[10][0] - 0.3, 0.33, -0.3);
      after[1].position.set(at[12][0], at[12][1] - 0.1, -0.3);
      [
        [-3 + 1.5 * k, 1.3],
        [-1.5 + 1.5 * k, -0.85],
        [3.1 - k, 1.4],
        [1.7 - k, -0.85],
      ].forEach(([x, y], i) => beforeTags[i].position.set(x, y, 0));
      n21Show([...before, ...beforeTags], !joined);
      n21Show([...after, ...afterTags], joined);
      S.say(
        k < 0.15
          ? "Ethanol carries an -OH group: that makes an alcohol. Ethanoic acid, the acid of vinegar, carries -COOH. Slide to bring them together."
          : k < 0.5
            ? "The two groups meet. The acid's -OH and one H of the alcohol are about to leave."
            : k < 0.9
              ? "They leave together as one molecule of water, and the two skeletons join."
              : "An ester, ethyl ethanoate, with a sweet fruity smell. Many fruit smells, and all fats and oils, are esters. Real joining is slow and needs heat.",
      );
    });
  },
};

// the eight places of the lesson's game Carbon Trail. Each: name, where, colour, the ways out as [place, what happens],
// and which way each face of the die (1 to 6) gives
const N21_TRAIL = [
  [
    "Air",
    [0, 1.75],
    0x6fd3ff,
    [
      [1, "A leaf takes you in."],
      [7, "You dissolve in sea water."],
    ],
    [0, 0, 0, 0, 1, 1],
  ],
  [
    "Leaf",
    [-2.3, 0.75],
    0x7ed99a,
    [
      [2, "The plant joins you into starch or cellulose."],
      [0, "The plant uses the glucose for energy and gives you out."],
      [3, "A caterpillar eats the leaf."],
    ],
    [0, 0, 0, 1, 1, 2],
  ],
  [
    "Plant body",
    [-4, -0.8],
    0x4f9d5d,
    [
      [3, "An animal eats you."],
      [4, "The plant dies and falls."],
      [0, "The wood is burnt."],
      [5, "A swamp buries you for millions of years."],
    ],
    [0, 0, 1, 1, 2, 3],
  ],
  [
    "Animal body",
    [-1.6, -1],
    0xffb454,
    [
      [0, "The animal uses you for energy and breathes you out."],
      [4, "You leave in dung."],
      [3, "You are built into muscle or bone, and stay."],
    ],
    [0, 0, 0, 0, 1, 2],
  ],
  [
    "Soil",
    [0.8, -0.6],
    0xb0764a,
    [
      [0, "Microbes eat you and breathe you out."],
      [4, "You stay in the soil."],
      [5, "You are buried deeper and deeper."],
    ],
    [0, 0, 0, 0, 1, 2],
  ],
  [
    "Underground",
    [2.2, -1.7],
    0x8a8f9c,
    [
      [5, "You lie in coal, oil or gas. Nothing happens for millions of years."],
      [0, "People pump you up and burn you as fuel."],
      [6, "People pump you up and make plastic."],
    ],
    [0, 0, 0, 1, 2, 0],
  ],
  [
    "Plastic",
    [4.1, -0.9],
    0xff8fa3,
    [
      [6, "No microbe can cut your long chain, so you stay."],
      [0, "The plastic is burnt."],
      [6, "The plastic is recycled into a new thing."],
    ],
    [0, 0, 0, 0, 1, 2],
  ],
  [
    "Sea",
    [3.6, 1],
    0x4a8cff,
    [
      [0, "You leave the water."],
      [1, "A tiny sea plant takes you in."],
      [7, "A sea animal builds you into a shell, and you stay."],
    ],
    [0, 0, 1, 1, 2, 2],
  ],
];
SIMS["carbon-dice"] = {
  title: "Carbon Trail: roll the die",
  run(S) {
    const discs = N21_TRAIL.map(([name, at, color]) => {
        life4Name(S, name, [at[0], at[1] - 0.78, 0], 0.5);
        return n21Patch(S, color, 1, 0.5, at);
      }),
      atom = n21Chips(S)("C", "#ffffff", 0.62),
      arrow = simArrow(S, 0xffffff, 0.05),
      seen = S.label("", [-3.6, 2.4, 0], 0.7),
      rolled = S.label("", [3.4, 2.4, 0], 0.7);
    let game = 1,
      n = 3,
      slider = null;
    n18View(S);
    const draw = () => {
      // the same twelve rolls every time for one game, so that sliding back and forth tells one story
      const rnd = simRandom(game * 7919),
        path = [0],
        dice = [],
        told = [];
      for (let i = 0; i < 12; i++) {
        const [, , , ways, faces] = N21_TRAIL[path[i]],
          die = Math.floor(rnd() * 6);
        dice.push(die + 1);
        told.push(ways[faces[die]][1]);
        path.push(ways[faces[die]][0]);
      }
      const here = path[n],
        from = path[Math.max(0, n - 1)],
        [ax, ay] = N21_TRAIL[from][1],
        [bx, by] = N21_TRAIL[here][1],
        d = Math.hypot(bx - ax, by - ay) || 1,
        been = new Set(path.slice(0, n + 1));
      discs.forEach((disc, i) => (disc.material.opacity = been.has(i) ? 1 : 0.35));
      atom.position.set(bx, by, 0.2);
      arrow.set(
        ax + ((bx - ax) / d) * 0.55,
        ay + ((by - ay) / d) * 0.55,
        0.1,
        ((bx - ax) / d) * (d - 1.1),
        ((by - ay) / d) * (d - 1.1),
        0,
      );
      arrow.g.visible = arrow.g.visible && here !== from;
      seen.userData.set(`Places: ${been.size} of 8`);
      rolled.userData.set(n ? `Rolled: ${dice[n - 1]}` : "Roll the die");
      S.say(
        n
          ? `Roll ${n}, in ${N21_TRAIL[from][0]}: a ${dice[n - 1]}. ${told[n - 1]}${here === from ? "" : ` You go to ${N21_TRAIL[here][0]}.`}`
          : "You are one carbon atom, in a molecule of carbon dioxide in the air. Press Roll: the die decides where you go next.",
      );
    };
    slider = S.slider("Rolls", [0, 12, n, 1], "", (v) => ((n = v), draw()));
    S.buttons([
      ["Roll", () => slider.set(Math.min(12, n + 1))],
      ["New game", () => (game++, slider.set(0))],
    ]);
  },
};

/* ---------- parasites ---------- */
SIMS["louse-and-comb"] = {
  title: "The louse, her egg and the comb",
  run(S) {
    const { T, scene } = S,
      MM = 0.85, // one millimetre in the picture
      teeth = n18Dots(S, 0xffb454, 0.21, 40),
      back = n21Put(S, new T.BoxGeometry(0.42, 4.5, 0.05), 0xffb454, [0, 0.05, 0.12], {
        transparent: true,
        opacity: 0.3,
      }),
      louse = new T.Group(),
      tan = simMat(T, 0xc9a26b, 0.6),
      egg = n21Ball(S, 0xf3ead2, 1, [0, -0.78, 0.1]),
      combTag = life4Name(S, "Comb gap: 1.5 mm", [0, 2.55, 0], 0.55),
      louseTag = life4Name(S, "Louse: 1 mm wide", [0, 1.1, 0], 0.5),
      eggTag = life4Name(S, "Egg: 0.3 mm wide", [0, -1.3, 0], 0.5);
    let gap = 1.5,
      sweep = 0.25;
    for (const y of [1.5, 0.7, -0.1, -0.9, -1.7])
      scene.add(simRod(T, [-4.5, y, -0.1], [4.9, y, -0.1], 0.03, simMat(T, 0x9b7653)));
    n21Put(S, new T.BoxGeometry(0.5, 4.4, 0.3), 0xd9a47a, [-4.75, -0.1, -0.1]);
    louse.add(
      simShape(T, new T.SphereGeometry(1, 20, 14), 0xc9a26b, [0, 0, 0]),
      simShape(T, new T.SphereGeometry(0.2, 14, 10), 0xc9a26b, [1.1, 0, 0]),
    );
    louse.children[0].scale.set(1, 0.42, 0.3);
    for (const x of [-0.45, 0, 0.45])
      for (const side of [-1, 1]) louse.add(simRod(T, [x, 0, 0], [x + 0.15, side * 0.62, 0], 0.035, tan));
    louse.position.set(0, 0.7, 0.1);
    scene.add(louse);
    egg.scale.set(0.34, 0.13, 0.13);
    life4Name(S, "Scalp", [-4.3, -2.45, 0], 0.5);
    life4Name(S, "Hair", [4.2, 1.85, 0], 0.5);
    life4Name(S, "Drawn much bigger", [3.3, -2.45, 0], 0.5);
    n18View(S);
    const draw = () => {
      const pitch = (gap + 0.5) * MM,
        x = -4.2 + sweep * 7.6,
        gotLouse = gap < 1,
        gotEgg = gap < 0.3;
      teeth.put(Array.from({ length: Math.floor(4.15 / pitch) + 1 }, (_, i) => [x, -2 + i * pitch, 0.15]));
      louse.position.x = gotLouse ? Math.max(-0.3, x + 1.25) : -0.3;
      egg.position.x = gotEgg ? Math.max(-3.5, x + 0.56) : -3.5;
      back.position.x = combTag.position.x = x;
      combTag.userData.set(`Comb gap: ${gap} mm`);
      louseTag.position.x = louse.position.x + 2.6;
      eggTag.position.x = egg.position.x + 0.9;
      S.say(
        gotEgg
          ? "A fine lice comb, eer kolli in Tamil: gaps too small even for the egg. Lice come when heads touch, never from dirt."
          : gotLouse
            ? `Gaps of ${gap} mm catch the louse and sweep her out. Her egg, glued to the hair and only 0.3 mm wide, still slips through.`
            : `Gaps of ${gap} mm: the louse, about 1 mm wide, slips between the teeth, and so does her egg. She is a small animal who lives only on people's heads.`,
      );
    };
    S.slider("Gap", [0.2, 2, gap, 0.1], " mm", (v) => ((gap = v), draw()));
    S.slider("Sweep", [0, 1, sweep, 0.01], "", (v) => ((sweep = v), draw()));
  },
};

SIMS["claw-on-a-hair"] = {
  title: "How a louse holds on: claw and thumb",
  run(S) {
    const { T, scene } = S,
      tan = simMat(T, 0xc9a26b, 0.6),
      HAIR = [0.6, 0.2],
      hinge = [HAIR[0] + Math.cos(3.49), HAIR[1] + Math.sin(3.49)],
      claw = new T.Group(),
      hair = n21Patch(S, 0x9b7653, 1, 0.8, HAIR),
      pullArrow = simArrow(S, 0xffffff, 0.06),
      hairTag = life4Name(S, "Hair, cut across", [0, 0, 0], 0.5),
      pullTag = life4Name(S, "Pull", [0, 0, 0], 0.5);
    let grip = 1,
      pull = 4;
    // the claw: a hook from the hinge over the top of the hair and down the far side
    claw.add(
      simTube(
        T,
        Array.from({ length: 25 }, (_, i) => {
          const a = 3.49 - (i / 24) * 4.1;
          return [HAIR[0] + Math.cos(a) - hinge[0], HAIR[1] + Math.sin(a) - hinge[1], 0];
        }),
        0.13,
        tan,
      ),
    );
    claw.position.set(hinge[0], hinge[1], 0);
    scene.add(
      claw,
      simRod(T, [-4.4, -1.65, 0], [0.9, -0.98, 0], 0.3, tan),
      simRod(T, [-0.7, -1.15, 0], [hinge[0], hinge[1], 0], 0.16, tan),
    );
    n21Ball(S, 0xc9a26b, 0.24, [0.97, -0.75, 0]);
    life4Name(S, "Claw", [-0.9, 1.35, 0], 0.55);
    life4Name(S, "Thumb", [1.9, -1.15, 0], 0.55);
    life4Name(S, "Leg", [-3.2, -0.85, 0], 0.55);
    life4Name(S, "One of six legs", [-2.6, -2.4, 0], 0.5);
    n18View(S);
    const draw = () => {
      const holds = grip >= 0.8,
        x = HAIR[0] + (holds ? 0 : pull * 0.2);
      claw.rotation.z = (1 - grip) * 0.8;
      hair.position.x = hairTag.position.x = x;
      hairTag.position.y = holds ? 2 : 1.4;
      pullArrow.set(x + 0.9, HAIR[1], 0.1, pull * 0.1, 0, 0);
      pullTag.visible = pull > 0;
      pullTag.position.set(x + 1.2 + pull * 0.05, HAIR[1] + 0.5, 0);
      S.say(
        holds
          ? "Claw and thumb close in a ring round one hair, like your fingers round a rope. Washing, wind and shaking pull, but she stays on."
          : pull
            ? "With the claw open, the pull carries the hair away. A louse who falls off dies in a day or two, so she holds tight."
            : "The claw is open, and nothing is pulling. Slide Pull, then close the grip.",
      );
    };
    S.slider("Grip", [0, 1, grip, 0.05], "", (v) => ((grip = v), draw()));
    S.slider("Pull", [0, 10, pull, 1], "", (v) => ((pull = v), draw()));
  },
};

SIMS["cloth-filter"] = {
  title: "Guinea worm and the folded cloth",
  run(S) {
    const { T, scene } = S,
      MM = 0.7, // one millimetre in the picture
      rnd = simRandom(5),
      threads = n18Dots(S, 0xf3ead2, 0.09, 120),
      // ten copepods of different sizes (in mm); three carry baby worms
      pods = Array.from({ length: 10 }, (_, i) => {
        const g = new T.Group(),
          size = 0.3 + rnd() * 0.9;
        g.add(
          simShape(T, new T.SphereGeometry(1, 16, 12), 0xffb454, [0, 0, 0]),
          simRod(T, [0, 0, 0], [0, -0.75, 0], 0.05, simMat(T, 0xffb454)),
        );
        if (i % 4 === 1) g.add(simShape(T, new T.SphereGeometry(0.3, 10, 8), 0xe8402f, [0, 0.1, 0.4]));
        g.children[0].scale.set(0.5, 0.6, 0.5);
        g.scale.setScalar(size * MM);
        scene.add(g);
        return { g, size, x: -2 + i * 0.44 + (rnd() - 0.5) * 0.1, lift: rnd() };
      }),
      podTag = life4Name(S, "Copepod", [0, 0, 0], 0.5),
      wormTag = life4Name(S, "Baby worms in her", [0, 0, 0], 0.5),
      gapTag = life4Name(S, "Gaps: 0.0 mm", [-3.7, 0.25, 0], 0.5),
      potTag = life4Name(S, "In the pot: 10", [0, -1.85, 0], 0.55),
      heldTag = life4Name(S, "Held back: 10", [0, 2.5, 0], 0.55);
    let folds = 1,
      weave = 0.8;
    scene.add(
      simTube(
        T,
        [
          [-2.35, 0.1, 0],
          [-2.75, -1, 0],
          [-2.1, -2.25, 0],
          [2.1, -2.25, 0],
          [2.75, -1, 0],
          [2.35, 0.1, 0],
        ],
        0.09,
        simMat(T, 0xb0764a),
      ),
    );
    n21Patch(S, 0x4a8cff, 0.3, 1, [0, -1.15]).scale.set(2.35, 1, 1);
    life4Name(S, "Pot", [-3.3, -1.9, 0], 0.55);
    life4Name(S, "Cloth, cut across", [-3.8, 0.8, 0], 0.5);
    n18View(S);
    const draw = () => {
      const pitch = (weave + 0.2) * MM,
        gap = folds ? Math.max(0, (weave + 0.2) / folds - 0.2) : 99,
        top = 0.3 + 0.16 * Math.max(0, folds - 1),
        dots = [];
      for (let l = 0; l < folds; l++)
        for (let x = -2.3 + (pitch * l) / folds; x <= 2.3; x += pitch) dots.push([x, 0.3 + 0.16 * l, 0]);
      threads.put(dots);
      let through = 0;
      pods.forEach((p) => {
        const passes = p.size < gap;
        through += passes;
        p.g.position.set(p.x, passes ? -0.6 - p.lift * 0.6 : top + 0.3 + p.size * 0.3 + p.lift * 0.5, 0.1);
      });
      podTag.position.set(pods[0].g.position.x - 1.25, pods[0].g.position.y + 0.2, 0);
      wormTag.position.set(pods[9].g.position.x + 1.75, pods[9].g.position.y + 0.15, 0);
      gapTag.userData.set(folds ? `Gaps: ${gap.toFixed(1)} mm` : "No cloth");
      potTag.userData.set(`In the pot: ${through}`);
      heldTag.userData.set(`Held back: ${10 - through}`);
      S.say(
        !folds
          ? "No cloth: every copepod falls into the pot, and some carry baby Guinea worms inside. Add a fold of cloth."
          : through
            ? `${folds > 1 ? `${folds} folds: threads of one layer lie over the gaps of the next, leaving` : "1 fold:"} gaps of about ${gap.toFixed(1)} mm. ${through < 10 ? "Smaller copepods" : "All the copepods"} still get through.`
            : "No copepod gets through. Families filtering water like this, with village health workers, ended Guinea worm in India by 2000.",
      );
    };
    S.slider("Folds", [0, 4, folds, 1], "", (v) => ((folds = v), draw()));
    S.slider("Weave gap", [0.4, 1.6, weave, 0.1], " mm", (v) => ((weave = v), draw()));
  },
};

// four journeys, each of five stages. Each: button, the being's name, then stages as [name, what happens there, how people
// break the link to the next stage] (the last link, back to the first stage, is not one people cut)
const N21_CYCLES = [
  [
    "Fluke",
    "Liver fluke",
    [
      [
        "Cow's liver",
        "The grown fluke lives in the liver of a cow or buffalo. Her eggs leave in the dung.",
        "a vet's medicine clears the flukes from the herd",
      ],
      [
        "Eggs in dung",
        "If the dung falls in or near water, each egg hatches into a tiny swimmer.",
        "dung is kept out of ponds",
      ],
      [
        "Inside a snail",
        "The swimmer burrows into a pond snail. Inside her, one young fluke makes many copies.",
        "wet patches are drained, so fewer snails live there",
      ],
      [
        "On wet grass",
        "New swimmers leave the snail and form tough cysts on grass or water plants.",
        "cattle graze away from the pond's edge",
      ],
      ["Cow eats grass", "A cow eats the plant. The cyst opens, and the young fluke travels to her liver."],
    ],
  ],
  [
    "Tapeworm",
    "Pork tapeworm",
    [
      [
        "Grown, in gut",
        "The grown tapeworm lives in a person's gut. Her eggs leave in the stool.",
        "a doctor's medicine clears the worm",
      ],
      [
        "Eggs on soil",
        "Where there is no toilet, eggs lie on the ground. They can also pass on unwashed hands.",
        "toilets keep the eggs off the ground",
      ],
      ["Pig eats eggs", "A pig rooting in the soil swallows the eggs.", "pigs are kept in clean pens"],
      [
        "Cysts in meat",
        "The young worms settle in the pig's muscles as small cysts.",
        "pork is cooked right through, which kills the cysts",
      ],
      ["Person eats", "A person eats pork that is not cooked through. A cyst grows into a tapeworm."],
    ],
  ],
  [
    "Filaria",
    "Filaria worm",
    [
      [
        "In lymph tubes",
        "Grown worms live for years in a person's lymph vessels and make millions of baby worms.",
        "everyone takes the yearly tablets, which clear the baby worms",
      ],
      [
        "Babies in blood",
        "The baby worms swim in the blood, mostly at night.",
        "a bed net keeps the night-biting mosquito away",
      ],
      [
        "Mosquito drinks",
        "A Culex mosquito bites at night and drinks some baby worms with the blood.",
        "blocked drains are cleared, so fewer Culex mosquitoes hatch",
      ],
      [
        "Grows in her",
        "Inside the mosquito the young worms grow for about two weeks.",
        "window mesh and nets stop her next bite",
      ],
      ["Her next bite", "At her next bite the young worms slip into a new person's skin."],
    ],
  ],
  [
    "Mite",
    "Scabies mite",
    [
      [
        "Mite digs in",
        "A mother mite, too small to see, digs a shallow tunnel in the top layer of skin.",
        "a doctor's cream stops the mother mites",
      ],
      [
        "Eggs in tunnel",
        "She lays two or three eggs a day in her tunnel.",
        "a second round of cream a week later catches those who hatch",
      ],
      [
        "Young hatch",
        "The young hatch in three or four days and climb to the surface.",
        "the cream goes on the whole body, not only where it itches",
      ],
      [
        "Grown mites",
        "In about two weeks they are grown. The itch is worst at night.",
        "the whole family is treated on the same day",
      ],
      ["Skin to skin", "A mite walks across when skin touches skin for a while."],
    ],
  ],
];
SIMS["journey-wheel"] = {
  title: "The journey wheel: find the weakest link",
  run(S) {
    const { T, scene } = S,
      R = 1.7,
      spot = (j, r = R) => {
        const a = Math.PI / 2 - (j * Math.PI * 2) / 5;
        return [r * Math.cos(a), 0.1 + r * Math.sin(a)];
      },
      stops = [0, 1, 2, 3, 4].map((j) => n21Patch(S, 0x6fd3ff, 1, 0.3, spot(j))),
      stopTags = [0, 1, 2, 3, 4].map((j) => {
        const [x, y] = spot(j);
        return life4Name(S, "2. Babies in blood", j ? [x + Math.sign(x) * 1.8, y, 0] : [0, y + 0.62, 0], 0.5);
      }),
      who = n21Ball(S, 0xffe066, 0.2, [0, 0, 0.2]),
      whoTag = S.label("", [0, 0.1, 0], 0.7),
      cross = [0.8, -0.8].map((lean) => {
        const bar = n21Put(S, new T.BoxGeometry(0.7, 0.13, 0.1), 0xe8402f, [0, 0, 0.3]);
        bar.rotation.z = lean;
        return bar;
      }),
      cutTag = life4Name(S, "Link cut", [0, 0, 0], 0.5);
    let kind = 0,
      j = 0.6,
      cut = 0,
      chips = [];
    scene.add(simAt(new T.Mesh(new T.TorusGeometry(R, 0.03, 6, 72), simMat(T, 0xcfd6e4)), 0, 0.1, -0.2));
    n18View(S);
    const draw = () => {
      const [, name, stages] = N21_CYCLES[kind],
        at = cut ? Math.min(j, cut - 0.58) : j,
        stopped = cut > 0 && j > cut - 0.58,
        near = Math.round(at) % 5,
        [x, y] = spot(at),
        [cx, cy] = spot(cut - 0.5),
        [tx, ty] = spot(cut - 0.5, R + 0.75);
      stops.forEach((s, i) => s.scale.setScalar(i === near ? 0.42 : 0.3));
      stopTags.forEach((t, i) => t.userData.set(`${i + 1}. ${stages[i][0]}`));
      who.position.set(x, y, 0.2);
      whoTag.userData.set(name);
      n21Show([...cross, cutTag], cut > 0);
      cross.forEach((bar) => bar.position.set(cx, cy, 0.3));
      cutTag.position.set(tx, ty, 0);
      elfChosen(chips, kind);
      S.say(
        stopped
          ? `Link ${cut} is cut: ${stages[cut - 1][2]}. The journey stops here, so no young ones grow up. One cut link is enough.`
          : `Stage ${near + 1}: ${stages[near][1]}${cut ? "" : " Slide Cut link to break the journey."}`,
      );
    };
    chips = S.buttons(N21_CYCLES.map(([button], i) => [button, () => ((kind = i), draw())]));
    S.slider("Journey", [0, 5, j, 0.05], "", (v) => ((j = v), draw()));
    S.slider("Cut link", [0, 4, cut, 1], "", (v) => ((cut = v), draw()));
  },
};

// the snails and flukes of the pond race after each of eight generations, from the share of each kind of snail at the
// start. A fluke fits one kind of snail. Flukes who fit a common kind find more snails and have more young; snails whom
// many flukes fit have fewer young. Gives [{ snails, flukes }, …], each a list of shares that add up to 1
const n21Pond = (snails) => {
  const share = (list) => list.map((v) => v / list.reduce((a, b) => a + b, 0)),
    out = [{ snails, flukes: snails }];
  for (let g = 0; g < 8; g++) {
    const { snails: s, flukes: f } = out[g],
      flukes = share(f.map((v, i) => v * s[i] + 0.02));
    out.push({ flukes, snails: share(s.map((v, i) => v * (1 - 0.8 * flukes[i]))) });
  }
  return out;
};
SIMS["pond-race"] = {
  title: "The pond race: why no kind stays the safest",
  run(S) {
    const { T, scene } = S,
      KINDS = [
        ["Red", 0xff6b5e, "#ff6b5e"],
        ["Green", 0x7ed99a, "#7ed99a"],
        ["Yellow", 0xffe066, "#ffe066"],
        ["Blue", 0x6fd3ff, "#6fd3ff"],
      ],
      mats = KINDS.map(([, color]) => simMat(T, color, 0.5)),
      shells = Array.from({ length: 12 }, (_, i) => {
        const [x, y] = [-4 + (i % 4) * 0.95, 1 - Math.floor(i / 4) * 0.95];
        scene.add(simAt(simShape(T, new T.SphereGeometry(0.2, 12, 8), 0xcfd6e4, [0, 0, 0]), x + 0.24, y - 0.2, 0));
        const shell = simAt(new T.Mesh(new T.SphereGeometry(0.3, 20, 14), mats[0]), x, y, 0);
        scene.add(shell);
        return shell;
      }),
      sheet = simSheet(T, 4.4, 2.7, 440, true),
      chip = n21Chips(S),
      flukeTag = life4Name(S, "Flukes fit: Yellow", [2.6, -1.75, 0], 0.5);
    let gen = 2,
      red = 8,
      rare = false,
      counts = [];
    n21Patch(S, 0x4a8cff, 0.22, 1, [-2.55, 0.05]).scale.set(2.2, 1.65, 1);
    simAt(sheet.mesh, 2.6, 0.45, 0);
    scene.add(sheet.mesh);
    life4Name(S, "12 pond snails", [-2.55, 2.1, 0], 0.55);
    life4Name(S, "Share of each kind", [2.6, 2.1, 0], 0.55);
    life4Name(S, "Count", [-3.9, -1.95, 0], 0.5);
    life4Name(S, "Model: one gene", [2.6, -2.4, 0], 0.5);
    n18View(S);
    const draw = () => {
      const rest = 12 - red - rare,
        start = [red, Math.ceil((rest * 2) / 3), Math.floor(rest / 3), +rare].map((v) => v / 12),
        race = n21Pond(start),
        now = race[gen],
        { g, W, H } = sheet,
        // whole snails for the picture: each kind's share of 12, with the left-over places going to the biggest shares
        whole = now.snails.map((v) => Math.floor(v * 12)),
        order = now.snails.map((v, i) => [v * 12 - whole[i], i]).sort((a, b) => b[0] - a[0]);
      for (let i = 0; whole.reduce((a, b) => a + b, 0) < 12; i++) whole[order[i % 4][1]]++;
      const list = whole.flatMap((count, kind) => Array(count).fill(kind)),
        top = (shares) => shares.indexOf(Math.max(...shares));
      shells.forEach((shell, i) => (shell.material = mats[list[i]]));
      scene.remove(...counts);
      counts = whole.map((count, i) => simAt(chip(String(count), KINDS[i][2], 0.55), -2.6 + i * 0.75, -1.95, 0));
      counts[3].visible = rare;
      flukeTag.userData.set(`Flukes fit: ${KINDS[top(now.flukes)][0]}`);
      // the graph: the share of each kind of snail, generation by generation, with a line at "now"
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(10,14,30,.75)";
      g.fillRect(0, 0, W, H);
      g.lineWidth = 6;
      g.lineJoin = "round";
      KINDS.forEach(([, , ink], kind) => {
        if (kind === 3 && !rare) return;
        g.strokeStyle = ink;
        g.beginPath();
        race.forEach((r, i) =>
          g[i ? "lineTo" : "moveTo"](20 + (i * (W - 40)) / 8, H - 14 - r.snails[kind] * (H - 28) * 1.15),
        );
        g.stroke();
      });
      g.fillStyle = "#ffffff";
      g.fillRect(18 + (gen * (W - 40)) / 8, 0, 4, H);
      sheet.done();
      S.say(
        gen === 0
          ? `At the start ${red} of the 12 snails are red, so the flukes who fit red snails find the most homes. Step through the generations.`
          : `Generation ${gen}: most flukes fit ${KINDS[top(now.flukes)][0].toLowerCase()} snails, so those snails have fewer young. ${KINDS[top(now.snails)][0]} snails are the commonest now. Being rare is the safest, for a while.`,
      );
    };
    S.slider("Generation", [0, 8, gen, 1], "", (v) => ((gen = v), draw()));
    S.slider("Red at start", [4, 10, red, 1], "", (v) => ((red = v), draw()));
    S.toggle("Rare kind", false, (v) => ((rare = v), draw()));
  },
};

SIMS["night-worms"] = {
  title: "Filaria: baby worms who keep time",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(9),
      worms = n18Dots(S, 0xff8fa3, 0.09, 24),
      homes = Array.from({ length: 24 }, () => [rnd(), rnd()]),
      sky = n21Ball(S, 0xffe066, 0.32, [-4.2, 2.05, 0]),
      skyTag = life4Name(S, "Day", [-3.3, 2.05, 0], 0.55),
      clock = S.label("", [0.3, 2.4, 0], 0.8),
      mosquito = new T.Group(),
      mosquitoTag = life4Name(S, "Culex mosquito", [2.3, 1.75, 0], 0.5),
      grey = simMat(T, 0xcfd6e4, 0.6);
    n18Frame(S, [-2.8, -0.75], [3.4, 2.5], 0.05, 0xb388eb);
    n18Frame(S, [2.3, -0.3], [4.2, 1.2], 0.05, 0xe8402f);
    scene.add(simRod(T, [0.2, 0.55, 0], [4.4, 0.55, 0], 0.06, simMat(T, 0xd9a47a)));
    mosquito.add(
      simShape(T, new T.SphereGeometry(1, 14, 10), 0xcfd6e4, [0, 0.45, 0]),
      simRod(T, [0.3, 0.4, 0], [0.5, 0, 0], 0.025, grey),
      simRod(T, [-0.1, 0.4, 0], [-0.35, 0, 0], 0.025, grey),
      simRod(T, [0.1, 0.4, 0], [0.15, 0, 0], 0.025, grey),
      simRod(T, [0.42, 0.45, 0], [0.62, -0.05, 0], 0.02, grey),
    );
    mosquito.children[0].scale.set(0.45, 0.13, 0.13);
    mosquito.position.set(2.3, 0.62, 0.1);
    scene.add(mosquito);
    life4Name(S, "Deep in the lungs", [-2.8, 0.85, 0], 0.5);
    life4Name(S, "Blood under skin", [2.3, -1.25, 0], 0.5);
    life4Name(S, "Skin", [4.4, 0.9, 0], 0.5);
    life4Name(S, "Pink: baby worms", [-2.8, -2.35, 0], 0.5);
    life4Name(S, "1 dot = very many", [2.6, -2.35, 0], 0.5);
    n18View(S);
    S.slider("Hour", [0, 24, 22, 1], "", (h) => {
      const fromMidnight = Math.min(h, 24 - h),
        share = 0.04 + 0.92 * Math.exp(-((fromMidnight / 3.2) ** 2)),
        out = Math.round(24 * share),
        night = h >= 19 || h <= 5,
        time =
          h % 24 === 0
            ? "Midnight"
            : h === 12
              ? "Noon"
              : `${h % 12} ${h < 12 ? "in the morning" : h < 16 ? "in the afternoon" : h < 19 ? "in the evening" : "at night"}`;
      worms.put(
        homes.map(([a, b], i) => (i < out ? [0.45 + a * 3.7, -0.72 + b * 0.85, 0] : [-4.3 + a * 3, -1.8 + b * 2.1, 0])),
      );
      sky.material.color.set(night ? 0xdfe6ff : 0xffe066);
      skyTag.userData.set(night ? "Night" : "Day");
      clock.userData.set(time);
      mosquito.visible = mosquitoTag.visible = night;
      S.say(
        out > 13
          ? `${time}: most baby worms are in the blood under the skin, just when the Culex mosquito bites. So blood tests for filaria are done at night.`
          : out < 5
            ? `${time}: nearly all the baby worms wait deep in the blood vessels of the lungs. No Culex mosquito is biting now.`
            : `${time}: the baby worms are on the move. How they keep time with the person's day and night is still being studied.`,
      );
    });
  },
};
