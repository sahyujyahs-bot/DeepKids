/* 3D scenes about atoms, molecules and crystals (list: app/content/3d_sims/MASTER.md, batches 2, 9 and 10), and the
   atom viewer, molecule viewer and lattice builder that later scenes reuse. Engine and the way a scene is written:
   12-sim-engine.js

   Lengths are in ångströms (1 Å = one ten-millionth of a millimetre) in the molecule and crystal scenes, so real
   bond lengths and angles can be typed in as they are measured.

   WHAT IS HERE TO REUSE
   ELEMENTS               the first 18 elements: { s (symbol), name, color, vdw (how far the electron cloud keeps other
                          molecules away, Å), stable (mass numbers of the stable nuclei, commonest first), joins (how
                          many bonds the atom usually makes, where that is a simple number) }. Add rows as scenes need.
   atomEl(symbol)         one row of ELEMENTS
   atomRnd(seed)          a random number maker that gives the same numbers every time, so "Start again" looks the same
   atomStick(T, a, b, r, mat)   a rod from point a to point b (a bond)
   atomTap(S, targets, fn)      a tap (not a drag) on the picture: fn(hit) gets what was under the finger, or null
   electronCloudSpot(rnd, n, r) one place where an electron of shell n might be found (for a cloud of dots)
   MOLECULES              water, carbon dioxide, methane, ammonia, oxygen, glucose, ethanol: atoms with their real
                          places, bonds [i, j, order], the angle worth showing. Add molecules here.
   moleculeBuild(T, mol)  a molecule as balls and sticks: { group, atoms (one mesh each), reach, size(share) } where
                          size(0) is ball-and-stick and size(1) is space-filling (balls out to the vdw size)
   latticeSalt(n), latticeDiamond(n), latticeIce(nx, ny, nz)
                          the atoms and links of a piece of crystal: { atoms: [{ el, name, about, color, r (drawn
                          small, to see inside), R (true size), p: [x, y, z] }], links: [[i, j, kind]] (kind 0 a bond,
                          1 a thin guide line), tags: [[words, [x, y, z]]] }
   latticeBuild(T, atoms, links)   draws such a piece with two instanced meshes: { group, balls, shown, draw(keep,
                          shift, full) } where keep(atom) says which atoms to draw (for slicing), shift(atom) moves
                          some (for breaking), and full draws the true sizes

   WHAT EVERY PICTURE HERE LEAVES OUT (the scenes say so on screen): atoms have no colour and no hard skin, a bond is
   not a stick but electrons shared or pulled across, electrons are not little planets on tracks, the nucleus is far
   smaller than drawn, and nothing in a real molecule or crystal ever keeps still. */
const ELEMENTS = [
  ["H", "Hydrogen", 0xffffff, 1.2, [1, 2], 1],
  ["He", "Helium", 0xd9ffff, 1.4, [4, 3]],
  ["Li", "Lithium", 0xcc80ff, 1.82, [7, 6]],
  ["Be", "Beryllium", 0xc2ff00, 1.53, [9]],
  ["B", "Boron", 0xffb5b5, 1.92, [11, 10]],
  ["C", "Carbon", 0x5a6070, 1.7, [12, 13], 4],
  ["N", "Nitrogen", 0x4a6cff, 1.55, [14, 15], 3],
  ["O", "Oxygen", 0xff4338, 1.52, [16, 18, 17], 2],
  ["F", "Fluorine", 0x90e050, 1.47, [19]],
  ["Ne", "Neon", 0xb3e3f5, 1.54, [20, 22, 21]],
  ["Na", "Sodium", 0xab5cf2, 2.27, [23]],
  ["Mg", "Magnesium", 0x8aff00, 1.73, [24, 26, 25]],
  ["Al", "Aluminium", 0xbfa6a6, 1.84, [27]],
  ["Si", "Silicon", 0xf0c8a0, 2.1, [28, 29, 30]],
  ["P", "Phosphorus", 0xff8000, 1.8, [31]],
  ["S", "Sulphur", 0xffe030, 1.8, [32, 34, 33, 36]],
  ["Cl", "Chlorine", 0x2fd24a, 1.75, [35, 37]],
  ["Ar", "Argon", 0x80d1e3, 1.88, [40, 36, 38]],
].map(([s, name, color, vdw, stable, joins]) => ({ s, name, color, vdw, stable, joins }));
const atomEl = (s) => ELEMENTS.find((e) => e.s === s);
const atomRnd = (seed) => () => {
  seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
function atomStick(T, a, b, r, mat) {
  const d = b.clone().sub(a),
    rod = new T.Mesh(new T.CylinderGeometry(r, r, d.length(), 12), mat);
  rod.position.copy(a).addScaledVector(d, 0.5);
  rod.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize());
  return rod;
}
// a tap is a press and a release that hardly moved; a drag turns the view instead. targets() gives the things that can be tapped
function atomTap(S, targets, fn) {
  const ray = new S.T.Raycaster(),
    ndc = new S.T.Vector2(),
    el = S.gl.domElement;
  let down = null;
  el.addEventListener("pointerdown", (e) => (down = [e.clientX, e.clientY]));
  el.addEventListener("pointerup", (e) => {
    if (down && Math.hypot(e.clientX - down[0], e.clientY - down[1]) < 8) {
      const r = el.getBoundingClientRect();
      ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      ray.setFromCamera(ndc, S.camera);
      fn(ray.intersectObjects(targets(), false)[0] || null);
    }
    down = null;
  });
}
// Where an electron of shell n (1, 2, 3) might be found: any direction, and a distance from the nucleus drawn from the
// spread that quantum physics gives for a cloud with no gaps in it (chance goes as distance^(2n) x a falling-off, the
// true spread for hydrogen's one electron when n is 1). r is the distance where finding the electron is most likely.
function electronCloudSpot(rnd, n, r) {
  let u = 1;
  for (let i = 0; i < 2 * n + 1; i++) u *= 1 - rnd();
  const d = (-Math.log(u) / (2 * n)) * r,
    y = 2 * rnd() - 1,
    a = 2 * Math.PI * rnd(),
    s = Math.sqrt(1 - y * y);
  return [d * s * Math.cos(a), d * y, d * s * Math.sin(a)];
}

/* the-very-small.atoms and the-very-small.inside-the-atom: build an atom from protons, neutrons and electrons. The
   proton count names the element, protons + neutrons give the mass number, protons - electrons the charge. Which
   nuclei are stable is looked up (ELEMENTS). Electrons are drawn as a cloud of chances to start with; the shell
   picture is a switch, and says that its rings are steps of energy, not tracks. */
const SUPER = "⁰¹²³⁴⁵⁶⁷⁸⁹";
const atomSuper = (n) => [...String(n)].map((c) => SUPER[c]).join("");
// where the k-th ball of a nucleus sits: a spiral that fills a ball from the middle out, so a new one lands on the outside
const nucleonSpot = (k, r) => {
  const d = r * 0.85 * Math.cbrt((k + 0.5) / 0.64),
    y = 1 - 2 * (((k + 0.5) * 0.56984) % 1),
    a = 2 * Math.PI * (((k + 0.5) * 0.754878) % 1),
    s = Math.sqrt(1 - y * y);
  return [d * s * Math.cos(a), d * y, d * s * Math.sin(a)];
};
SIMS["atom-builder"] = {
  title: "Build an atom",
  run(S) {
    const { T, scene, camera } = S,
      PER = 170, // dots drawn for each electron
      SHELL_R = [0.9, 1.6, 2.3],
      NUCLEON = 0.17,
      ball = new T.SphereGeometry(1, 16, 12),
      protons = new T.InstancedMesh(ball, new T.MeshStandardMaterial({ color: 0xff5a4d, roughness: 0.5 }), 18),
      neutrons = new T.InstancedMesh(ball, new T.MeshStandardMaterial({ color: 0x9aa3b5, roughness: 0.5 }), 22),
      beads = new T.InstancedMesh(ball, new T.MeshStandardMaterial({ color: 0x4db8ff, roughness: 0.4 }), 18),
      rings = SHELL_R.map(
        (r) => new T.Mesh(new T.TorusGeometry(r + 0.2, 0.014, 6, 96), new T.MeshBasicMaterial({ color: 0x8aa0d0 })),
      ),
      dots = new Float32Array(18 * PER * 3),
      dotShell = new Uint8Array(18 * PER),
      cloud = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ color: 0x6fd0ff, size: 0.09, transparent: true, opacity: 0.85 }),
      ),
      dummy = new T.Object3D(),
      twinkle = atomRnd(5),
      title = S.label("", [0, 3.5, 0], 1),
      chargeTag = S.label("", [0, 2.85, 0], 0.9),
      cloudTag = S.label("", [0, -3.45, 0], 0.8);
    S.label("nucleus", [0, -1.05, 0], 0.6);
    cloud.geometry.setAttribute("position", new T.BufferAttribute(dots, 3));
    for (const m of [protons, neutrons, beads, cloud]) m.frustumCulled = false;
    scene.add(protons, neutrons, beads, cloud, ...rings);
    S.orbit.target.set(0, 0, 0);
    camera.position.set(0, 0.6, 9.6);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 26;
    let p = 6,
      n = 6,
      e = 6,
      shells = false,
      numbers = false;
    const put = (mesh, i, [x, y, z], r) => {
      dummy.position.set(x, y, z);
      dummy.scale.setScalar(r);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);
    };
    // how many electrons are in each shell: 2, then 8, then 8 (true for the first 18 elements)
    const filled = () => [Math.min(e, 2), Math.min(Math.max(e - 2, 0), 8), Math.max(e - 10, 0)];
    const tell = () => {
      const el = ELEMENTS[p - 1],
        mass = p + n,
        q = p - e,
        fill = filled(),
        sign = q > 0 ? "+" : "−",
        size = Math.abs(q),
        nucleus =
          p === 1 && n === 0
            ? "This is ordinary hydrogen, the only atom with no neutron at all."
            : n === 0
              ? "No nucleus like this exists: protons push each other apart, and with no neutrons nothing can hold them together."
              : el.stable.includes(mass)
                ? `${el.name}-${mass} is a stable nucleus, found in nature.`
                : `${el.name}-${mass} is not stable: a nucleus like this breaks down by itself (it is radioactive), and some mixes cannot hold together at all.${p === 6 && n === 8 ? " Carbon-14 is used to find the age of old wood and bone." : ""}`,
        charge =
          q === 0
            ? "Charge 0: as many electrons (−) as protons (+), so this is a neutral atom."
            : q > 0
              ? `Charge ${size}+: ${size} fewer electron${size > 1 ? "s" : ""} than protons. An atom with a charge is called an ion.${e ? "" : " With no electrons at all, this is a bare nucleus."}`
              : `Charge ${size}−: ${size} more electron${size > 1 ? "s" : ""} than protons. An atom with a charge is called an ion.${q < -1 ? " An atom by itself cannot hold this many extra electrons: they push each other away, and the extra ones fly off." : ""}`,
        picture = !e
          ? ""
          : shells
            ? " Electrons drawn in shells: a handy way to count them (2 in the first shell, then 8, then 8). The rings are not tracks: electrons do not go round like planets. A ring stands for a step of energy."
            : " Electrons drawn as a cloud: nobody can say where an electron is, only where it is likely to be found. Each dot is one place an electron might turn up. Thick cloud: often found there.",
        more = numbers
          ? ` In symbols: ${atomSuper(mass)}${el.s}${q ? (size > 1 ? atomSuper(size) : "") + (q > 0 ? "⁺" : "⁻") : ""}. Atomic number (protons) ${p}, mass number ${mass}. Electrons in each shell: ${fill.filter((c) => c).join(", ") || "none"}. Atoms of one element with different numbers of neutrons are called isotopes. Not drawn: more protons pull the cloud in closer.`
          : "";
      title.userData.set(`${el.name}-${mass}`);
      chargeTag.userData.set(q ? `charge ${size}${sign} (an ion)` : "charge 0");
      cloudTag.userData.set(!e ? "no electrons" : shells ? "electron shells" : "electron cloud");
      S.say(
        `${p} proton${p > 1 ? "s" : ""}: this is ${el.name.toLowerCase()} (${el.s}). The number of protons alone decides the element. Mass number ${mass}: ${p} proton${p > 1 ? "s" : ""} + ${n} neutron${n === 1 ? "" : "s"} (electrons are far too light to count). ${nucleus} ${charge}${picture}${more} Red: protons (+). Grey: neutrons (no charge). Blue: electrons (−). A model: the real nucleus is thousands of times smaller than drawn, and nothing here is really a little coloured ball.`,
      );
    };
    const paint = () => {
      const total = p + n,
        fill = filled(),
        rnd = atomRnd(11);
      let ip = 0,
        ineu = 0,
        id = 0,
        ib = 0;
      // protons and neutrons mixed evenly through the nucleus
      for (let k = 0; k < total; k++) {
        const isProton = Math.floor(((k + 1) * p) / total) > Math.floor((k * p) / total);
        put(isProton ? protons : neutrons, isProton ? ip++ : ineu++, nucleonSpot(k, NUCLEON), NUCLEON);
      }
      protons.count = p;
      neutrons.count = n;
      fill.forEach((count, s) => {
        for (let i = 0; i < count * PER; i++, id++) {
          dots.set(electronCloudSpot(rnd, s + 1, SHELL_R[s]), id * 3);
          dotShell[id] = s;
        }
        for (let i = 0; i < count; i++) {
          const a = (2 * Math.PI * i) / count + Math.PI / 2;
          put(beads, ib++, [(SHELL_R[s] + 0.2) * Math.cos(a), (SHELL_R[s] + 0.2) * Math.sin(a), 0], 0.13);
        }
        rings[s].visible = shells && (count > 0 || s === 0);
      });
      beads.count = e;
      cloud.geometry.setDrawRange(0, e * PER);
      cloud.geometry.attributes.position.needsUpdate = true;
      for (const m of [protons, neutrons, beads]) m.instanceMatrix.needsUpdate = true;
      cloud.visible = !shells;
      beads.visible = shells;
      tell();
    };
    const pSlide = S.slider("Protons", [1, 18, 6, 1], "", (v) => {
      p = v;
      paint();
    });
    const nSlide = S.slider("Neutrons", [0, 22, 6, 1], "", (v) => {
      n = v;
      paint();
    });
    const eSlide = S.slider("Electrons", [0, 18, 6, 1], "", (v) => {
      e = v;
      paint();
    });
    S.buttons([
      ["Neutral atom", () => eSlide.set(p)],
      ["Stable nucleus", () => nSlide.set(ELEMENTS[p - 1].stable[0] - p)],
      [
        "Next element",
        () => {
          pSlide.set((p % 18) + 1);
          nSlide.set(ELEMENTS[p - 1].stable[0] - p);
          eSlide.set(p);
        },
      ],
    ]);
    S.toggle("Draw shells", false, (on) => {
      shells = on;
      paint();
    });
    S.toggle("Show the numbers", false, (on) => {
      numbers = on;
      tell();
    });
    // the cloud twinkles: a few dots at a time jump to new places, because each look finds the electron somewhere new
    S.frame(() => {
      if (S.calm || shells || !e) return;
      for (let i = 0; i < 40; i++) {
        const k = Math.floor(twinkle() * e * PER);
        dots.set(electronCloudSpot(twinkle, dotShell[k] + 1, SHELL_R[dotShell[k]]), k * 3);
      }
      cloud.geometry.attributes.position.needsUpdate = true;
    });
  },
};

/* THE MOLECULE VIEWER. Atoms are given as [symbol, x, y, z] in ångströms and bonds as [i, j, order]; angle is
   [i, middle atom, k, words] for the angle worth showing. Bond lengths and angles are the measured ones. Glucose is
   beta-D-glucopyranose in its chair shape (the handedness is checked: carbons 1 to 5 are R, R, S, S, R). */
const MOLECULES = [
  {
    name: "Water",
    formula: "H₂O",
    atoms: [
      ["O", 0, 0.2, 0],
      ["H", 0.757, -0.386, 0],
      ["H", -0.757, -0.386, 0],
    ],
    bonds: [
      [0, 1],
      [0, 2],
    ],
    angle: [1, 0, 2, "104.5°"],
    says: "One oxygen atom joined to two hydrogen atoms. The molecule is bent, at about 104.5°. Why bent? Oxygen also has two pairs of electrons that are in no join. They are not drawn, but they take up room and push the two joins towards each other.",
  },
  {
    name: "Carbon dioxide",
    formula: "CO₂",
    atoms: [
      ["C", 0, 0, 0],
      ["O", 1.16, 0, 0],
      ["O", -1.16, 0, 0],
    ],
    bonds: [
      [0, 1, 2],
      [0, 2, 2],
    ],
    angle: [1, 0, 2, "180°"],
    says: "The gas you breathe out, and that plants take in. Straight as a rod: 180°. Each oxygen is held by a double join (two shared pairs of electrons), drawn as two sticks. The carbon has no spare pairs here, so the two oxygens get as far from each other as they can.",
  },
  {
    name: "Methane",
    formula: "CH₄",
    atoms: [
      ["C", 0, 0, 0],
      ["H", 0.63, 0.63, 0.63],
      ["H", 0.63, -0.63, -0.63],
      ["H", -0.63, 0.63, -0.63],
      ["H", -0.63, -0.63, 0.63],
    ],
    bonds: [
      [0, 1],
      [0, 2],
      [0, 3],
      [0, 4],
    ],
    angle: [1, 0, 2, "109.5°"],
    says: "The main gas in gobar gas. Four hydrogens round one carbon, as far from each other as they can get: the four corners of a tetrahedron (a pyramid with four faces), 109.5° between any two joins. On flat paper it is drawn as a cross with 90° corners. Turn it and see that this is not its shape.",
  },
  {
    name: "Ammonia",
    formula: "NH₃",
    atoms: [
      ["N", 0, 0.28, 0],
      ["H", 0.938, -0.1, 0],
      ["H", -0.469, -0.1, 0.812],
      ["H", -0.469, -0.1, -0.812],
    ],
    bonds: [
      [0, 1],
      [0, 2],
      [0, 3],
    ],
    angle: [1, 0, 2, "107°"],
    says: "A gas with a sharp smell, used to make fertiliser. A low pyramid, about 107° between joins. Nitrogen has one pair of electrons in no join, sitting on top (not drawn), and it pushes the three hydrogens down.",
  },
  {
    name: "Oxygen",
    formula: "O₂",
    atoms: [
      ["O", 0.605, 0, 0],
      ["O", -0.605, 0, 0],
    ],
    bonds: [[0, 1, 2]],
    says: "The oxygen in the air is pairs of oxygen atoms, held by a double join. Two atoms can only make a straight line, so there is no angle here.",
  },
  {
    name: "Glucose",
    formula: "C₆H₁₂O₆",
    // prettier-ignore
    atoms: [["C", -1.41, 0.24, -0.05], ["C", -0.74, -0.22, 1.24], ["C", 0.73, 0.21, 1.26], ["C", 1.44, -0.23, -0.02], ["C", 0.66, 0.25, -1.24], ["O", -0.69, -0.25, -1.19], ["H", -1.42, 1.34, -0.08], ["O", -2.74, -0.25, -0.09], ["H", -3.22, 0.1, 0.67], ["H", -0.79, -1.32, 1.3], ["O", -1.41, 0.35, 2.35], ["H", -0.99, 0.03, 3.15], ["H", 0.78, 1.31, 1.35], ["O", 1.37, -0.38, 2.38], ["H", 2.29, -0.09, 2.4], ["H", 1.52, -1.33, -0.04], ["O", 2.75, 0.33, -0.05], ["H", 3.19, 0.04, -0.85], ["H", 0.64, 1.35, -1.26], ["C", 1.34, -0.27, -2.5], ["O", 0.71, 0.26, -3.66], ["H", 1.27, -1.36, -2.53], ["H", 2.39, 0.04, -2.5], ["H", 1.16, -0.09, -4.44]],
    // prettier-ignore
    bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 6], [0, 7], [7, 8], [1, 9], [1, 10], [10, 11], [2, 12], [2, 13], [13, 14], [3, 15], [3, 16], [16, 17], [4, 18], [4, 19], [19, 20], [19, 21], [19, 22], [20, 23]],
    says: "The sugar that plants make from air, water and sunlight, and that your cells use for energy. 24 atoms: a ring of five carbons and one oxygen, puckered like a chair, not flat. Round every carbon the joins are about 109° apart, as in methane.",
  },
  {
    name: "Ethanol",
    formula: "C₂H₆O",
    // prettier-ignore
    atoms: [["C", -1, -0.18, 0], ["C", 0.51, -0.18, 0], ["O", 0.95, 1.18, 0], ["H", 1.92, 1.14, 0], ["H", 0.89, -0.71, 0.88], ["H", 0.89, -0.71, -0.88], ["H", -1.38, -1.2, 0], ["H", -1.38, 0.33, -0.88], ["H", -1.38, 0.33, 0.88]],
    // prettier-ignore
    bonds: [[0, 1], [1, 2], [2, 3], [1, 4], [1, 5], [0, 6], [0, 7], [0, 8]],
    angle: [0, 1, 2, "108°"],
    says: "The alcohol in hand sanitiser. Two carbons in a row, then an oxygen that holds one hydrogen. The same nine atoms can also be joined another way, with the oxygen in the middle, and that makes a different substance.",
  },
];
function moleculeBuild(T, mol) {
  const group = new T.Group(),
    ball = new T.SphereGeometry(1, 28, 18),
    rodMat = new T.MeshStandardMaterial({ color: 0xcfd6e4, roughness: 0.6 }),
    spots = mol.atoms.map(([, x, y, z]) => new T.Vector3(x, y, z)),
    atoms = mol.atoms.map(([s], i) => {
      const m = new T.Mesh(ball, new T.MeshStandardMaterial({ color: atomEl(s).color, roughness: 0.4 }));
      m.position.copy(spots[i]);
      group.add(m);
      return m;
    });
  for (const [i, j, order = 1] of mol.bonds) {
    if (order === 1) {
      group.add(atomStick(T, spots[i], spots[j], 0.09, rodMat));
      continue;
    }
    // a double bond: two thinner sticks side by side
    const along = spots[j].clone().sub(spots[i]).normalize(),
      side = new T.Vector3(0, 0, 1).cross(along);
    if (side.lengthSq() < 0.01) side.set(0, 1, 0).cross(along);
    side.normalize().multiplyScalar(0.13);
    for (const s of [1, -1])
      group.add(
        atomStick(
          T,
          spots[i].clone().addScaledVector(side, s),
          spots[j].clone().addScaledVector(side, s),
          0.065,
          rodMat,
        ),
      );
  }
  return {
    group,
    atoms,
    reach: Math.max(...spots.map((p) => p.length())), // from the middle to the centre of the farthest atom
    // 0 = small balls, to see the joins; 1 = out to where the electron cloud keeps other molecules away
    size(share) {
      atoms.forEach((m, i) => m.scale.setScalar(atomEl(mol.atoms[i][0]).vdw * (0.22 + 0.78 * share)));
    },
  };
}
/* the-very-small.molecules and chemistry.bonds: seven molecules to turn, in their true shapes */
SIMS["molecule-shapes"] = {
  title: "Turn a molecule and see its shape",
  run(S) {
    const { T, scene, camera } = S,
      tags = Array.from({ length: 24 }, () => S.label("", [0, 0, 0], 0.4)),
      angleTag = S.label("", [0, 0, 0], 0.5),
      arcLine = new Float32Array(25 * 3),
      arc = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffd84a }));
    arc.geometry.setAttribute("position", new T.BufferAttribute(arcLine, 3));
    arc.frustumCulled = false;
    scene.add(arc);
    let mol = MOLECULES[0],
      built = null,
      share = 0,
      names = true,
      chosen = -1;
    const elOf = (i) => atomEl(mol.atoms[i][0]);
    const tell = () => {
      let about = "";
      if (chosen >= 0) {
        const el = elOf(chosen),
          count = {};
        for (const [i, j] of mol.bonds)
          if (i === chosen || j === chosen) {
            const other = elOf(i === chosen ? j : i).name.toLowerCase();
            count[other] = (count[other] || 0) + 1;
          }
        about = ` You tapped ${/^[AO]/.test(el.name) ? "an" : "a"} ${el.name.toLowerCase()} atom (${el.s}), joined here to ${Object.entries(
          count,
        )
          .map(([name, c]) => `${c} ${name}`)
          .join(
            " and ",
          )}. In molecules, ${el.name.toLowerCase()} nearly always makes ${el.joins} join${el.joins > 1 ? "s" : ""} (a double join counts as two).`;
      }
      S.say(
        `${mol.name}, ${mol.formula}. ${mol.says}${about} ${
          share < 0.5
            ? "This is the ball-and-stick picture: good for seeing which atom is joined to which, and the angles. There are no sticks: a join is a pair of electrons shared by two atoms."
            : "This is the space-filling picture: each ball reaches out to where the atom's electron cloud keeps other molecules away, so joined atoms overlap. It is closer to the room a molecule really takes."
        } The colours are a code chemists agreed on: white hydrogen, red oxygen, dark grey carbon, blue nitrogen. Real atoms have no colour and no hard skin: each is a fuzzy cloud of electrons round a tiny nucleus. And a real molecule never keeps still: it shakes and tumbles all the time.`,
      );
    };
    const paint = () => {
      built.size(share);
      built.atoms.forEach((m, i) => {
        m.material.emissive.set(i === chosen ? 0xffd84a : 0);
        m.material.emissiveIntensity = 0.45;
      });
      const small = mol.atoms.length <= 5;
      tags.forEach((tag, i) => {
        // one-letter symbols are hidden in the space-filling picture, where they would show through from behind
        tag.visible = i < mol.atoms.length && ((names && (small || share < 0.5)) || i === chosen);
        if (!tag.visible) return;
        const el = elOf(i),
          spot = built.atoms[i].position,
          word = small || i === chosen,
          joined = mol.bonds.filter(([a, b]) => a === i || b === i),
          size = word ? 0.4 : 0.85;
        tag.scale.set(size * 8, size, 1);
        tag.userData.set("");
        tag.userData.set(word ? el.name.toLowerCase() : el.s);
        // the name of an atom at the end of a join sits just beyond it; any other name or symbol sits on its atom
        tag.position.copy(spot);
        if (small && joined.length === 1)
          tag.position.addScaledVector(
            spot
              .clone()
              .sub(built.atoms[joined[0][0] === i ? joined[0][1] : joined[0][0]].position)
              .normalize(),
            built.atoms[i].scale.x + 0.32,
          );
      });
      arc.visible = angleTag.visible = !!mol.angle && share < 0.4;
      // the camera stands back as the atoms grow, so the whole molecule stays in the picture
      camera.position.setLength(2.7 * (built.reach + 0.75 + share));
    };
    const show = (m) => {
      if (built) {
        scene.remove(built.group);
        built.group.traverse((o) => {
          o.geometry?.dispose();
          o.material?.dispose();
        });
      }
      mol = m;
      built = moleculeBuild(T, mol);
      scene.add(built.group);
      chosen = -1;
      if (mol.angle) {
        // the arc between two joins, drawn by swinging the first join round to the second
        const [i, mid, k, words] = mol.angle,
          c = built.atoms[mid].position,
          u = built.atoms[i].position.clone().sub(c).normalize(),
          v = built.atoms[k].position.clone().sub(c).normalize(),
          axis = u.clone().cross(v),
          turn = u.angleTo(v);
        if (axis.lengthSq() < 1e-6) axis.set(0, 0, 1);
        axis.normalize();
        for (let s = 0; s <= 24; s++)
          arcLine.set(
            u
              .clone()
              .applyAxisAngle(axis, (turn * s) / 24)
              .multiplyScalar(0.62)
              .add(c)
              .toArray(),
            s * 3,
          );
        arc.geometry.attributes.position.needsUpdate = true;
        angleTag.position.copy(u.applyAxisAngle(axis, turn / 2).multiplyScalar(0.95)).add(c);
        angleTag.userData.set(words);
      }
      S.orbit.target.set(0, 0, 0);
      camera.position.set(0.25, 0.3, 1);
      S.orbit.minDistance = built.reach + 1;
      S.orbit.maxDistance = (built.reach + 2) * 7;
      chips.forEach((b, i) => (b.textContent = (MOLECULES[i] === mol ? "● " : "") + MOLECULES[i].name));
      paint();
      tell();
    };
    const chips = lifeButtons(
      S,
      MOLECULES.map((m) => [m.name, () => show(m)]),
    );
    show(mol);
    const size = S.slider("Atom size", [0, 100, 0, 5], "%", (v) => {
      share = v / 100;
      paint();
      tell();
    });
    S.buttons([
      ["Ball and stick", () => size.set(0)],
      ["Space-filling", () => size.set(100)],
    ]);
    S.toggle("Show names", true, (on) => {
      names = on;
      paint();
    });
    atomTap(
      S,
      () => built.atoms,
      (hit) => {
        chosen = hit ? built.atoms.indexOf(hit.object) : -1;
        paint();
        tell();
      },
    );
    // the molecule turns slowly by itself until the child takes hold of it
    S.orbit.autoRotate = !S.calm;
    S.orbit.autoRotateSpeed = 1.5;
    S.gl.domElement.addEventListener("pointerdown", () => (S.orbit.autoRotate = false));
  },
};

/* THE LATTICE BUILDER: pieces of three crystals, with the measured spacings. */
// table salt: sodium and chloride ions take turns along every row, 2.82 Å apart. Sizes are the sizes of the ions (a
// sodium ion is much smaller than a chloride ion), which touch in the real crystal.
function latticeSalt(n) {
  const D = 2.82,
    h = (n - 1) / 2,
    atoms = [],
    links = [],
    at = (i, j, k) => i + n * (j + n * k);
  for (let k = 0; k < n; k++)
    for (let j = 0; j < n; j++)
      for (let i = 0; i < n; i++) {
        const sodium = (i + j + k) % 2 === 0;
        atoms.push({
          el: sodium ? "Na" : "Cl",
          name: sodium ? "sodium ion" : "chloride ion",
          about: sodium
            ? "A sodium ion (Na⁺): a sodium atom that has given one electron away, so it carries a plus charge. Its six nearest neighbours are all chloride ions."
            : "A chloride ion (Cl⁻): a chlorine atom that has taken one extra electron, so it carries a minus charge. Its six nearest neighbours are all sodium ions.",
          color: atomEl(sodium ? "Na" : "Cl").color,
          r: (sodium ? 1.02 : 1.81) * 0.42,
          R: sodium ? 1.02 : 1.81,
          p: [(i - h) * D, (j - h) * D, (k - h) * D],
        });
        if (i + 1 < n) links.push([at(i, j, k), at(i + 1, j, k), 1]);
        if (j + 1 < n) links.push([at(i, j, k), at(i, j + 1, k), 1]);
        if (k + 1 < n) links.push([at(i, j, k), at(i, j, k + 1), 1]);
      }
  // the names go over the two back top corners, which are of different kinds when n is even
  return {
    atoms,
    links,
    tags: [
      [(n - 1) % 2 ? "chloride ion −" : "sodium ion +", [-h * D, h * D + 2, -h * D]],
      ["sodium ion +", [h * D, h * D + 2, -h * D]],
    ],
  };
}
// diamond: carbon atoms 1.545 Å apart, each joined to four others (cube edge 3.567 Å, n cubes each way)
function latticeDiamond(n) {
  const A = 3.567,
    FCC = [
      [0, 0, 0],
      [0, 0.5, 0.5],
      [0.5, 0, 0.5],
      [0.5, 0.5, 0],
    ],
    spots = [],
    links = [],
    joined = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < 1.6;
  for (let i = 0; i <= n; i++)
    for (let j = 0; j <= n; j++)
      for (let k = 0; k <= n; k++)
        for (const [fx, fy, fz] of FCC)
          for (const o of [0, 0.25]) {
            const f = [i + fx + o, j + fy + o, k + fz + o];
            if (Math.max(...f) <= n + 1e-6) spots.push(f.map((v) => (v - n / 2) * A));
          }
  // an atom at a corner of the piece whose neighbours all fall outside it is left out
  const atoms = spots
    .filter((p) => spots.some((o) => o !== p && joined(o, p)))
    .map((p) => ({
      el: "C",
      name: "carbon atom",
      about:
        "A carbon atom, joined to four other carbon atoms by strong joins (shared pairs of electrons) that point to the four corners of a tetrahedron. Atoms at the edge of this piece show fewer joins only because the picture stops there.",
      color: atomEl("C").color,
      r: 0.36,
      R: 0.77,
      p,
    }));
  atoms.forEach((a, i) => {
    for (let j = i + 1; j < atoms.length; j++) if (joined(a.p, atoms[j].p)) links.push([i, j, 0]);
  });
  return { atoms, links, tags: [["carbon atom", [(-n / 2) * A, (n / 2) * A + 1.3, (-n / 2) * A]]] };
}
// ordinary ice: every water molecule holds four neighbours, oxygen to oxygen 2.76 Å, in six-sided rings (cell 4.50 Å
// across, 7.35 Å along the tunnels, which run towards the viewer). Each oxygen keeps its own two hydrogens close and
// each link between two oxygens holds exactly one hydrogen (the "ice rules"). Real ice obeys these rules in a jumbled
// way; here the molecules are set in one tidy order that obeys them.
function latticeIce(nx, ny, nz) {
  const A = 4.5,
    C = 7.35,
    BASE = [
      [1 / 3, 2 / 3, 0],
      [2 / 3, 1 / 3, 0.5],
      [1 / 3, 2 / 3, 0.375],
      [2 / 3, 1 / 3, 0.875],
    ],
    all = [], // every oxygen, with one more cell all round so that the ones at the edge know where their neighbours would be
    atoms = [],
    links = [];
  for (let i = -1; i <= nx; i++)
    for (let j = -1; j <= ny; j++)
      for (let k = -1; k <= nz; k++)
        for (const [fa, fb, fc] of BASE) {
          const a = i + fa,
            b = j + fb;
          all.push({
            p: [
              (a - b / 2 - nx / 4) * A,
              ((b * Math.sqrt(3)) / 2 - (ny * Math.sqrt(3)) / 4) * A,
              (k + fc - nz / 2) * C,
            ],
            real: i >= 0 && i < nx && j >= 0 && j < ny && k >= 0 && k < nz,
          });
        }
  for (const o of all)
    if (o.real) {
      o.at = atoms.length;
      atoms.push({
        el: "O",
        name: "oxygen atom",
        about:
          "The oxygen atom of one water molecule. Its own two hydrogens sit close (thick sticks). Two more hydrogens, from neighbouring molecules, point at it from further off (thin lines).",
        color: atomEl("O").color,
        r: 0.42,
        R: 1.52,
        p: o.p,
      });
    }
  for (const o of all) {
    if (!o.real) continue;
    for (const nb of all) {
      const d = [nb.p[0] - o.p[0], nb.p[1] - o.p[1], nb.p[2] - o.p[2]],
        len = Math.hypot(...d);
      if (nb === o || len > 2.9) continue;
      // which of the two oxygens keeps the hydrogen of this link: the lower one of a link along the tunnel; for a slanting
      // link the upper one in one direction out of three, the lower one in the other two. That gives every oxygen two.
      let mine;
      if (Math.hypot(d[0], d[1]) < 0.5) mine = d[2] > 0;
      else {
        const up = d[2] > 0,
          m = Math.round(((Math.atan2(up ? d[1] : -d[1], up ? d[0] : -d[0]) * 180) / Math.PI - 30) / 60);
        mine = (((m % 3) + 3) % 3 === 0) !== up;
      }
      if (!mine) continue;
      const h = atoms.length;
      atoms.push({
        el: "H",
        name: "hydrogen atom",
        about:
          "A hydrogen atom. It belongs to one water molecule (thick stick) and is pulled gently towards the oxygen of the next molecule (thin line). That gentle pull is called a hydrogen bond, and it is what holds ice together.",
        color: atomEl("H").color,
        r: 0.27,
        R: 1.2,
        p: o.p.map((v, x) => v + (d[x] / len) * 0.99),
      });
      links.push([o.at, h, 0]);
      if (nb.real) links.push([h, nb.at, 1]);
    }
  }
  const top = atoms.reduce((a, b) => (b.el === "O" && b.p[1] > a.p[1] ? b : a));
  return { atoms, links, tags: [["one water molecule", [top.p[0], top.p[1] + 2.2, top.p[2]]]] };
}
function latticeBuild(T, atoms, links) {
  const group = new T.Group(),
    balls = new T.InstancedMesh(
      new T.SphereGeometry(1, 20, 14),
      new T.MeshStandardMaterial({ roughness: 0.45 }),
      atoms.length,
    ),
    rods = new T.InstancedMesh(
      new T.CylinderGeometry(1, 1, 1, 8),
      new T.MeshStandardMaterial({ roughness: 0.7 }),
      Math.max(links.length, 1),
    ),
    dummy = new T.Object3D(),
    UP = new T.Vector3(0, 1, 0),
    tint = new T.Color(),
    now = atoms.map(() => new T.Vector3()),
    shown = atoms.map(() => true),
    d = new T.Vector3();
  atoms.forEach((a, i) => balls.setColorAt(i, tint.set(a.color)));
  links.forEach(([, , kind], k) => rods.setColorAt(k, tint.set(kind ? 0x8fa3c8 : 0xcfd6e4)));
  balls.frustumCulled = rods.frustumCulled = false;
  rods.count = links.length;
  group.add(balls, rods);
  return {
    group,
    balls,
    shown,
    // keep(atom): is this atom drawn; shift(atom): [dx, dy, dz] to move it by, or nothing; full: true sizes
    draw(keep, shift, full) {
      atoms.forEach((a, i) => {
        const s = shift(a);
        now[i].set(a.p[0] + s[0], a.p[1] + s[1], a.p[2] + s[2]);
        shown[i] = keep(a);
        dummy.position.copy(now[i]);
        dummy.quaternion.identity();
        dummy.scale.setScalar(shown[i] ? (full ? a.R : a.r) : 1e-4);
        dummy.updateMatrix();
        balls.setMatrixAt(i, dummy.matrix);
      });
      links.forEach(([i, j, kind], k) => {
        const len = d.copy(now[j]).sub(now[i]).length(),
          rest = Math.hypot(
            atoms[j].p[0] - atoms[i].p[0],
            atoms[j].p[1] - atoms[i].p[1],
            atoms[j].p[2] - atoms[i].p[2],
          ),
          // a link is not drawn to a hidden atom, nor across a break
          r = shown[i] && shown[j] && Math.abs(len - rest) < 0.05 ? (kind ? 0.035 : 0.09) : 1e-4;
        dummy.position.copy(now[i]).addScaledVector(d, 0.5);
        dummy.quaternion.setFromUnitVectors(UP, d.normalize());
        dummy.scale.set(r, len, r);
        dummy.updateMatrix();
        rods.setMatrixAt(k, dummy.matrix);
      });
      balls.instanceMatrix.needsUpdate = rods.instanceMatrix.needsUpdate = true;
      balls.boundingSphere = null; // worked out again at the next tap, now that atoms have moved
    },
  };
}
/* states.crystals: salt, diamond and ice to turn and slice, and why salt breaks along flat faces */
const CRYSTALS = [
  {
    name: "Salt",
    make: () => latticeSalt(6),
    view: [0.75, 0.55, 1.45],
    says: "Table salt (sodium chloride): sodium ions (purple, small, +) and chloride ions (green, big, −) take turns along every row, in all three directions. Plus and minus pull on each other, and each ion is held by all six neighbours of the other kind. There are no separate salt molecules, and the thin lines are only there to show the pattern. The same pattern, repeated, makes a cube, which is why grains of salt are tiny cubes.",
    apart:
      "The ions are drawn small and apart so you can see inside. In a real crystal they touch: switch on Full-size atoms.",
  },
  {
    name: "Diamond",
    make: () => latticeDiamond(2),
    view: [0.6, 0.45, 1.5],
    says: "Diamond: carbon atoms and nothing else. Each one is joined to four others by strong joins, on and on in every direction, so the whole crystal is one giant network and not separate molecules. To scratch a diamond you must break those joins, which is why diamond is the hardest natural material known. Pencil graphite is also only carbon, stacked in sheets that slide.",
    apart:
      "The atoms are drawn small so you can see the joins. Switch on Full-size atoms to see how they fill the space.",
  },
  {
    name: "Ice",
    make: () => latticeIce(3, 3, 2),
    view: [0.1, 0.08, 1.35],
    says: "Ice: whole water molecules (one red oxygen with two white hydrogens), each holding four neighbours at arm's length. Every hydrogen points at the oxygen of the next molecule (thin lines). That locks the molecules into six-sided rings with empty tunnels through them: you are looking down the tunnels. In liquid water the molecules are not locked open like this and sit closer, so ice is lighter for its size, and floats. The six-sided rings are why snowflakes have six arms.",
    apart:
      "The atoms are drawn small so you can see the rings. In real ice the molecules face in jumbled directions; here they are drawn in one tidy order.",
  },
];
SIMS["crystal-lattices"] = {
  title: "Inside three crystals: salt, diamond, ice",
  run(S) {
    const { T, scene, camera } = S,
      tags = [S.label("", [0, 0, 0], 1), S.label("", [0, 0, 0], 1)],
      mark = S.label("", [0, 0, 0], 1);
    let kind = CRYSTALS[0],
      piece = null,
      lat = null,
      cut = 0,
      full = false,
      knock = 0, // where the knock is wanted: 0 whole, 1 broken
      c = 0, // how far the break has got
      chosen = null;
    const tell = () =>
      S.say(
        chosen
          ? `${chosen.about} Tap an empty place to go back.`
          : `${
              kind.name === "Salt" && knock
                ? "A knock has pushed the top part one step sideways. Now plus sits over plus and minus over minus. Like charges push each other away, so the crystal splits there, along a flat layer. That is why a salt crystal breaks into pieces with flat faces and square corners, and never bends."
                : kind.says
            } ${full ? "These are the true sizes: neighbouring atoms touch." : kind.apart}${cut ? " The front has been sliced away: the same pattern goes on inside, layer after layer." : ""} You see ${piece.atoms.length} atoms. A real crystal the size of a grain of salt holds about a million million million, in the same pattern all the way through. The colours are a code: real atoms have no colour and no hard skin.`,
      );
    const paint = () => {
      const zs = piece.atoms.map((a) => a.p[2]),
        back = Math.min(...zs),
        front = Math.max(...zs),
        edge = front - cut * (front - back) + 0.01,
        salt = kind.name === "Salt",
        // a knock: first the top half slides one ion along, then the two halves push apart
        slide = Math.min(c, 0.5) * 2 * 2.82,
        gap = Math.max(c - 0.5, 0) * 2.4;
      lat.draw(
        (a) => a.p[2] <= edge,
        (a) => (salt ? (a.p[1] > 0 ? [slide, gap, 0] : [0, -gap, 0]) : [0, 0, 0]),
        full,
      );
    };
    const show = (k) => {
      if (lat) {
        scene.remove(lat.group);
        lat.group.traverse((o) => {
          o.geometry?.dispose();
          o.material?.dispose();
        });
      }
      kind = k;
      piece = kind.make();
      lat = latticeBuild(T, piece.atoms, piece.links);
      scene.add(lat.group);
      chosen = null;
      mark.visible = false;
      const reach = Math.max(...piece.atoms.map((a) => Math.hypot(...a.p))) + 1,
        far = reach * 1.5;
      tags.forEach((sp, i) => {
        sp.visible = !!piece.tags[i];
        if (!sp.visible) return;
        // long names are written on a bigger card, so the letters come out the same height
        const size = reach * 0.14 * Math.max(1, piece.tags[i][0].length / 12);
        sp.scale.set(size * 8, size, 1);
        sp.userData.set("");
        sp.userData.set(piece.tags[i][0]);
        sp.position.set(...piece.tags[i][1]);
      });
      mark.scale.set(reach * 1.12, reach * 0.14, 1);
      S.orbit.target.set(0, 0, 0);
      camera.position.set(...kind.view.map((v) => v * far));
      S.orbit.minDistance = reach * 0.6;
      S.orbit.maxDistance = far * 3;
      chips.forEach((b, i) => (b.textContent = (CRYSTALS[i] === kind ? "● " : "") + CRYSTALS[i].name));
      knockChip.style.display = kind.name === "Salt" ? "" : "none";
      paint();
      tell();
    };
    const chips = lifeButtons(
      S,
      CRYSTALS.map((k) => [k.name, () => show(k)]),
    );
    S.slider("Slice away", [0, 90, 0, 5], "%", (v) => {
      cut = v / 100;
      if (lat) {
        paint();
        tell();
      }
    });
    S.toggle("Full-size atoms", false, (on) => {
      full = on;
      if (lat) {
        paint();
        tell();
      }
    });
    const knockChip = S.toggle("Knock the salt", false, (on) => {
      knock = on ? 1 : 0;
      if (!lat) return;
      if (S.calm) {
        c = knock;
        paint();
      }
      tell();
    });
    show(kind);
    atomTap(
      S,
      () => [lat.balls],
      (hit) => {
        chosen = hit && lat.shown[hit.instanceId] ? piece.atoms[hit.instanceId] : null;
        mark.visible = !!chosen;
        if (chosen) {
          mark.userData.set(chosen.name);
          mark.position.set(chosen.p[0], chosen.p[1] + chosen.R + 1, chosen.p[2]);
        }
        tell();
      },
    );
    S.frame((dt) => {
      if (c === knock) return;
      c = knock > c ? Math.min(knock, c + dt / 1.8) : Math.max(knock, c - dt / 1.8);
      paint();
    });
  },
};

/* states.dissolving: a crumb of salt in water. A small simulation written for this scene (the particle box of
   12-sims-matter.js treats all particles alike, so it cannot hold a solid crystal inside a liquid). What is worked
   out: every water molecule and every freed ion wanders by chance knocks (faster in warm water); an ion can leave the
   crystal only where water molecules touch it, and leaves the more easily the fewer neighbours hold it (corners, then
   edges, then faces); a freed ion gathers water molecules round it, turned the right way (oxygen towards sodium, a
   hydrogen towards chloride); and the water can only hold so many ions for its amount, so when water is taken away the
   ions go back into a crystal. How fast things go with temperature follows the usual rule for knocks that must be
   hard enough (about 17 kJ for each mole), which makes dissolving about 6 times faster at 90 °C than at 5 °C. */
SIMS["salt-dissolving"] = {
  title: "Where does the salt go?",
  run(S) {
    const { T, scene, camera } = S,
      W = 8,
      H = 5.6,
      D = 4.4,
      STEP = 0.5, // from one ion to the next in the crystal
      SIZE = [4, 3, 4], // ions along x, y, z
      NW = 200, // water molecules drawn
      HOLDS = 80, // ions that the full glass of water can hold
      R_ION = [0.18, 0.32], // sodium, chloride
      LOOSE = [1, 1, 1, 1, 0.3, 0.07, 0], // how easily an ion leaves, by how many neighbours hold it
      SLOTS = [
        [1, 0, 0],
        [-0.33, 0.94, 0],
        [-0.33, -0.47, 0.82],
      ].map((v) => new T.Vector3(...v)),
      UP = new T.Vector3(0, 1, 0),
      ARM = [new T.Vector3(0.79, 0.61, 0), new T.Vector3(-0.79, 0.61, 0)], // from the oxygen to each hydrogen (104.5° apart)
      rnd = atomRnd(3),
      gauss = () => Math.sqrt(-2 * Math.log(1 - rnd())) * Math.cos(2 * Math.PI * rnd()),
      sites = [],
      ions = [],
      wp = [],
      wq = [],
      whost = new Int16Array(NW).fill(-1),
      ball = new T.SphereGeometry(1, 16, 12),
      ionMesh = new T.InstancedMesh(ball, new T.MeshStandardMaterial({ roughness: 0.45 }), 48),
      oxy = new T.InstancedMesh(ball, new T.MeshStandardMaterial({ color: 0xff4338, roughness: 0.5 }), NW),
      hyd = new T.InstancedMesh(ball, new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.5 }), NW * 2),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(W, H, D)),
        new T.LineBasicMaterial({ color: 0xa9c0f0, transparent: true, opacity: 0.75 }),
      ),
      pool = new T.Mesh(
        new T.BoxGeometry(W, 1, D),
        new T.MeshBasicMaterial({ color: 0x3aa0ff, transparent: true, opacity: 0.14, depthWrite: false }),
      ),
      floor = new T.Mesh(new T.BoxGeometry(W + 0.3, 0.16, D + 0.3), new T.MeshStandardMaterial({ color: 0x5b6680 })),
      dummy = new T.Object3D(),
      tint = new T.Color(),
      v = new T.Vector3(),
      to = new T.Vector3(),
      q = new T.Quaternion(),
      count = S.label("", [0, H + 0.8, 0], 1.7);
    const siteAt = (i, j, k) =>
      i < 0 || j < 0 || k < 0 || i >= SIZE[0] || j >= SIZE[1] || k >= SIZE[2]
        ? null
        : sites[i + SIZE[0] * (j + SIZE[1] * k)];
    for (let k = 0; k < SIZE[2]; k++)
      for (let j = 0; j < SIZE[1]; j++)
        for (let i = 0; i < SIZE[0]; i++) {
          const pos = new T.Vector3(
            (i - (SIZE[0] - 1) / 2) * STEP,
            R_ION[1] + j * STEP,
            (k - (SIZE[2] - 1) / 2) * STEP,
          );
          sites.push({ i, j, k, pos, kind: (i + j + k) % 2, ion: ions.length, claimed: false });
          ions.push({
            kind: (i + j + k) % 2,
            pos: pos.clone(),
            free: false,
            back: -1,
            shell: [],
            turn: new T.Quaternion(),
          });
        }
    ions.forEach((ion, i) => ionMesh.setColorAt(i, tint.set(atomEl(ion.kind ? "Cl" : "Na").color)));
    const heart = new T.Vector3(0, R_ION[1] + ((SIZE[1] - 1) / 2) * STEP, 0);
    for (let w = 0; w < NW; w++) {
      // spread through the glass, but not inside the crystal
      do v.set((rnd() - 0.5) * (W - 0.6), 0.3 + rnd() * (H - 0.6), (rnd() - 0.5) * (D - 0.6));
      while (Math.abs(v.x) < 1.4 && v.y < 1.9 && Math.abs(v.z) < 1.4);
      wp.push(v.clone());
      wq.push(new T.Quaternion().setFromAxisAngle(UP, rnd() * 6.28));
    }
    glass.position.y = H / 2;
    floor.position.y = -0.09;
    for (const m of [ionMesh, oxy, hyd]) m.frustumCulled = false;
    scene.add(glass, pool, floor, ionMesh, oxy, hyd);
    S.orbit.target.set(0, H / 2 - 0.2, 0);
    camera.position.set(0, 4.6, 12.2);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 24;
    let temp = 25,
      level = 1,
      nVis = NW,
      wait = 0,
      since = 1,
      said = "";
    // how many neighbours hold the ion at this place (the glass floor counts as one: no water gets under the crystal)
    const held = (s) => {
      let c = s.j === 0 ? 1 : 0;
      for (const [a, b, d] of [
        [1, 0, 0],
        [-1, 0, 0],
        [0, 1, 0],
        [0, -1, 0],
        [0, 0, 1],
        [0, 0, -1],
      ])
        if (siteAt(s.i + a, s.j + b, s.k + d)?.ion >= 0) c++;
      return c;
    };
    const letGo = (ion) => {
      for (const w of ion.shell) whost[w] = -1;
      ion.shell = [];
    };
    const freeCount = () => ions.reduce((c, ion) => c + (ion.free ? 1 : 0), 0);
    const step = (dt) => {
      const speed = Math.exp(-2050 * (1 / (273 + temp) - 1 / 298)), // 1 at 25 °C
        top = level * H,
        sw = Math.sqrt(2 * 0.3 * speed * dt),
        si = sw * 0.75,
        nFree = freeCount();
      // water molecules: the ones holding an ion stay round it, turned the right way; the rest wander and tumble
      for (let w = 0; w < nVis; w++) {
        const p = wp[w],
          ion = ions[whost[w]];
        if (ion) {
          v.copy(SLOTS[ion.shell.indexOf(w)]).applyQuaternion(ion.turn);
          p.lerp(
            to
              .copy(v)
              .multiplyScalar(R_ION[ion.kind] + 0.27)
              .add(ion.pos),
            Math.min(1, dt * 6),
          );
          if (ion.kind) wq[w].setFromUnitVectors(ARM[0], v.negate());
          else wq[w].setFromUnitVectors(UP, v);
          continue;
        }
        p.x += gauss() * sw;
        p.y += gauss() * sw;
        p.z += gauss() * sw;
        wq[w].multiply(q.set(gauss() * sw * 1.5, gauss() * sw * 1.5, gauss() * sw * 1.5, 1).normalize()).normalize();
        for (const o of ions) {
          const min = R_ION[o.kind] + 0.2;
          if (v.copy(p).sub(o.pos).lengthSq() < min * min) p.copy(o.pos).addScaledVector(v.normalize(), min);
        }
        for (let u = 0; u < w; u++)
          if (!ions[whost[u]] && v.copy(p).sub(wp[u]).lengthSq() < 0.14) {
            const push = (0.375 - v.length()) / 2;
            p.addScaledVector(v.normalize(), push);
            wp[u].addScaledVector(v, -push);
          }
        p.x = Math.max(-W / 2 + 0.25, Math.min(W / 2 - 0.25, p.x));
        p.z = Math.max(-D / 2 + 0.25, Math.min(D / 2 - 0.25, p.z));
        p.y = Math.max(0.22, Math.min(Math.max(top - 0.2, 0.22), p.y));
      }
      ions.forEach((ion, n) => {
        if (!ion.free) return;
        const r = R_ION[ion.kind];
        if (ion.back >= 0) {
          // going back into the crystal: pulled to an empty place of its own kind
          const s = sites[ion.back],
            far = v.copy(s.pos).sub(ion.pos).length();
          if (far < 2 * dt + 0.02) {
            ion.pos.copy(s.pos);
            ion.free = s.claimed = false;
            ion.back = -1;
            s.ion = n;
          } else ion.pos.addScaledVector(v.normalize(), 2 * dt);
          return;
        }
        ion.pos.x += gauss() * si;
        ion.pos.y += gauss() * si;
        ion.pos.z += gauss() * si;
        ion.turn.multiply(q.set(gauss() * si, gauss() * si, gauss() * si, 1).normalize()).normalize();
        for (const o of ions) {
          // ions do not pass through each other; two loose ones keep their coats of water apart
          const min = r + R_ION[o.kind] + (o.free ? 0.45 : 0.02);
          if (o !== ion && v.copy(ion.pos).sub(o.pos).lengthSq() < min * min)
            ion.pos.copy(o.pos).addScaledVector(v.lengthSq() ? v.normalize() : v.set(0, 1, 0), min);
        }
        ion.pos.x = Math.max(-W / 2 + 0.6, Math.min(W / 2 - 0.6, ion.pos.x));
        ion.pos.z = Math.max(-D / 2 + 0.6, Math.min(D / 2 - 0.6, ion.pos.z));
        ion.pos.y = Math.max(r, Math.min(Math.max(top - 0.6, r), ion.pos.y));
        // gather a coat of up to three water molecules from those that come near
        if (ion.shell.length < 3)
          for (let w = 0; w < nVis; w++)
            if (whost[w] < 0 && wp[w].distanceToSquared(ion.pos) < 0.8) {
              whost[w] = n;
              ion.shell.push(w);
              break;
            }
      });
      if (nFree < HOLDS * level - 0.5) {
        // the water can hold more: ions leave where water touches them
        for (const s of sites) {
          if (s.ion < 0 || s.pos.y > top) continue;
          const chance = 1.1 * speed * LOOSE[held(s)] * dt;
          if (!chance || rnd() > chance) continue;
          let touching = 0;
          for (let w = 0; w < nVis; w++) if (whost[w] < 0 && wp[w].distanceToSquared(s.pos) < 0.7) touching++;
          if (touching < 2) continue;
          const ion = ions[s.ion];
          ion.free = true;
          ion.pos.addScaledVector(v.copy(s.pos).sub(heart).normalize(), 0.1);
          s.ion = -1;
        }
      } else if (nFree - ions.filter((ion) => ion.back >= 0).length > HOLDS * level + 0.5) {
        // too crowded: one more ion is pulled back, to the empty place where the most neighbours would hold it
        let best = null,
          score = -1;
        for (const s of sites) {
          if (s.ion >= 0 || s.claimed) continue;
          const sc = held(s) - s.pos.distanceTo(heart) * 0.1;
          if (held(s) && sc > score) [best, score] = [s, sc];
        }
        let who = null,
          near = 1e9;
        for (const ion of ions)
          if (best && ion.free && ion.back < 0 && ion.kind === best.kind && ion.pos.distanceToSquared(best.pos) < near)
            [who, near] = [ion, ion.pos.distanceToSquared(best.pos)];
        if (who) {
          who.back = sites.indexOf(best);
          best.claimed = true;
          letGo(who);
        }
      }
    };
    const draw = () => {
      ions.forEach((ion, i) => {
        dummy.position.copy(ion.pos);
        dummy.scale.setScalar(R_ION[ion.kind]);
        dummy.updateMatrix();
        ionMesh.setMatrixAt(i, dummy.matrix);
      });
      for (let w = 0; w < NW; w++) {
        const on = w < nVis;
        dummy.position.copy(wp[w]);
        dummy.scale.setScalar(on ? 0.2 : 1e-4);
        dummy.updateMatrix();
        oxy.setMatrixAt(w, dummy.matrix);
        ARM.forEach((arm, k) => {
          dummy.position.copy(arm).applyQuaternion(wq[w]).multiplyScalar(0.2).add(wp[w]);
          dummy.scale.setScalar(on ? 0.12 : 1e-4);
          dummy.updateMatrix();
          hyd.setMatrixAt(w * 2 + k, dummy.matrix);
        });
      }
      ionMesh.instanceMatrix.needsUpdate = oxy.instanceMatrix.needsUpdate = hyd.instanceMatrix.needsUpdate = true;
      pool.visible = level > 0.005;
      pool.scale.y = Math.max(level * H, 0.01);
      pool.position.y = (level * H) / 2;
    };
    const tell = () => {
      const nFree = freeCount(),
        phase =
          level < 0.005
            ? nFree
              ? "drying"
              : "dry"
            : level < 0.995
              ? "drying"
              : nFree === ions.length
                ? "gone"
                : nFree
                  ? "going"
                  : "start",
        heat = level < 0.995 ? "" : temp >= 45 ? "warm" : temp <= 15 ? "cold" : "";
      count.userData.set(`loose: ${nFree} · in crystal: ${ions.length - nFree}`);
      if (phase + heat === said) return;
      said = phase + heat;
      S.say(
        `${
          {
            start:
              "A crumb of salt in water. Water molecules (red oxygen, two white hydrogens) keep knocking into the crystal.",
            going:
              "Dissolving. Water molecules keep knocking into the crystal. A water molecule is a little minus at its red oxygen end and a little plus at its white hydrogen ends, so it clings to the ions: oxygen towards sodium (purple, +), hydrogen towards chloride (green, −). Together they tug ions free, from the corners and edges first, and each freed ion drifts off wearing a coat of water.",
            gone: `The crystal is gone from sight. But read the count: all ${ions.length} ions are still there, loose, spread through the water, each in a coat of water. They are too small and too spread out to see, but you could taste them, and the water is heavier by exactly the weight of the salt. This is dissolving, not melting: melting needs only heat, and no water.`,
            drying:
              "The water is leaving as a gas (evaporating). The ions cannot leave with it. Crowded into less water, plus and minus ions pull each other back into a crystal.",
            dry: `All the water has gone, and every one of the ${ions.length} ions is back in a crystal. Nothing was lost. This is how salt is got from sea water in the salt pans of Gujarat and Tamil Nadu. (In a real dish you would get many small crystals, not one tidy block.)`,
          }[phase]
        }${heat === "warm" ? " Warm water: the molecules move faster and knock harder, so the ions come away sooner." : heat === "cold" ? " Cold water: slower molecules and gentler knocks. The salt still dissolves, only more slowly." : ""} A model, not to scale: a real crumb of salt has millions of millions of ions, and real water molecules are packed so close that they touch. Most are left out here so you can see in. Sugar dissolves too, but as whole molecules; salt comes apart into its two kinds of ion.`,
      );
    };
    // for a still picture: the next few moments in one go
    const moment = () => {
      for (let i = 0; i < 90; i++) step(1 / 30);
    };
    S.slider("Water temperature", [5, 90, 25, 5], " °C", (t) => {
      temp = t;
      wait = 0.25;
    });
    S.slider("Water left", [0, 100, 100, 5], "%", (pc) => {
      const next = Math.round((NW * pc) / 100);
      level = pc / 100;
      // water that evaporates lets go of its ion; water poured back comes in anywhere
      for (let w = next; w < nVis; w++)
        if (whost[w] >= 0) {
          const ion = ions[whost[w]];
          ion.shell.splice(ion.shell.indexOf(w), 1);
          whost[w] = -1;
        }
      for (let w = nVis; w < next; w++)
        wp[w].set((rnd() - 0.5) * (W - 0.6), 0.3 + rnd() * (level * H - 0.5), (rnd() - 0.5) * (D - 0.6));
      nVis = next;
      wait = 0.25;
    });
    if (S.calm) S.buttons([["Next moment", moment]]);
    // the scene opens a few moments after the salt went in, with the first ions already leaving
    for (let i = 0; i < 75; i++) step(1 / 30);
    S.frame((dt) => {
      if (!S.calm) step(Math.min(dt, 1 / 30));
      else if (wait > 0 && (wait -= dt) <= 0) moment();
      draw();
      if ((since += dt) > 0.4) {
        since = 0;
        tell();
      }
    });
    draw();
    tell();
  },
};
